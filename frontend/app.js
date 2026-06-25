/* ============================================================
   Farmacia — App.js
   Pharmacy management SPA — vanilla JS
   ============================================================ */

(function () {
  'use strict';

  // --- Config ---
  const API = 'http://localhost:5000/api';
  const TOKEN_KEY = 'farmacia_token';
  const USER_KEY = 'farmacia_user';

  // --- State ---
  let token = localStorage.getItem(TOKEN_KEY) || null;
  let user = JSON.parse(localStorage.getItem(USER_KEY) || 'null');
  let dashboardTimer = null;
  let saleCart = [];
  let chartExpiry = null;
  let chartSales = null;
  let isRegisterMode = false;

  // --- DOM refs (lazy) ---
  const $ = (s) => document.querySelector(s);
  const $$ = (s) => document.querySelectorAll(s);

  // ============================================================
  //  API CLIENT
  // ============================================================
  async function api(path, opts = {}) {
    const headers = { 'Content-Type': 'application/json' };
    if (token) headers['Authorization'] = 'Bearer ' + token;

    const res = await fetch(API + path, { headers, ...opts });
    const data = await res.json().catch(() => null);

    if (!res.ok) {
      if (res.status === 401 && path !== '/login') { logout(); throw new Error('Sesión expirada'); }
      throw new Error(data?.error || data?.message || `Error ${res.status}`);
    }
    return data;
  }

  function apiGet(path) { return api(path); }
  function apiPost(path, body) { return api(path, { method: 'POST', body: JSON.stringify(body) }); }

  // ============================================================
  //  AUTH
  // ============================================================
  function login(username, password) {
    return apiPost('/login', { nombre: username, password }).then(data => {
      token = data.token;
      user = data.usuario;
      localStorage.setItem(TOKEN_KEY, token);
      localStorage.setItem(USER_KEY, JSON.stringify(user));
      showApp();
    });
  }

  function register(nombre, password, turno) {
    return apiPost('/register', { nombre, password, turno }).then(data => {
      token = data.token;
      user = data.usuario;
      localStorage.setItem(TOKEN_KEY, token);
      localStorage.setItem(USER_KEY, JSON.stringify(user));
      showApp();
    });
  }

  function logout() {
    token = null; user = null;
    localStorage.removeItem(TOKEN_KEY);
    localStorage.removeItem(USER_KEY);
    if (dashboardTimer) clearInterval(dashboardTimer);
    hideApp();
  }

  // ============================================================
  //  UI: SHOW / HIDE
  // ============================================================
  function showApp() {
    $('#login-screen').style.display = 'none';
    $('#app').style.display = 'block';
    $('#nav-user-name').textContent = user?.nombre || '';
    navigate(location.hash || '#dashboard');
  }

  function hideApp() {
    $('#app').style.display = 'none';
    $('#login-screen').style.display = 'flex';
    $('#login-form').reset();
    $('#login-error').style.display = 'none';
  }

  // ============================================================
  //  ROUTER
  // ============================================================
  function navigate(hash) {
    const route = (hash || '#dashboard').replace('#', '') || 'dashboard';
    // Update active nav link
    $$('.nav-links a').forEach(a => {
      a.classList.toggle('active', a.dataset.route === route);
    });
    // Show matching section, hide others
    $$('.section').forEach(s => s.classList.remove('active'));
    const section = $('#section-' + route);
    if (section) section.classList.add('active');
    // Load section data
    loadSection(route);
  }

  function loadSection(route) {
    switch (route) {
      case 'dashboard': loadDashboard(); break;
      case 'productos': loadProductos(); break;
      case 'ventas': loadVentas(); break;
      case 'inventario': loadInventario(); break;
      case 'compras': loadCompras(); break;
    }
  }

  window.addEventListener('hashchange', () => navigate(location.hash));

  // ============================================================
  //  UTILS
  // ============================================================
  function formatCurrency(n) { return 'Bs. ' + Number(n || 0).toFixed(2); }
  function formatDate(d) { if (!d) return '-'; const dt = new Date(d); return dt.toLocaleDateString('es-VE'); }
  function formatDateTime(d) { if (!d) return '-'; const dt = new Date(d); return dt.toLocaleString('es-VE'); }
  function daysUntil(dateStr) {
    if (!dateStr) return null;
    return Math.ceil((new Date(dateStr) - new Date()) / (1000 * 60 * 60 * 24));
  }

  // --- Toast ---
  function showToast(msg, type) {
    const t = document.createElement('div');
    t.className = 'toast toast-' + type;
    t.textContent = msg;
    document.body.appendChild(t);
    setTimeout(() => t.remove(), 3000);
  }

  // --- Alert Banner ---
  function showAlert(msg, type) {
    const banner = $('#alert-banner');
    banner.className = 'alert-banner alert-' + type;
    $('#alert-msg').textContent = msg;
  }
  function hideAlert() { $('#alert-banner').className = 'alert-banner'; }

  // --- Render table helper ---
  function renderTable(tbodyId, rows, emptyId) {
    const tbody = $('#' + tbodyId);
    const empty = emptyId ? $('#' + emptyId) : null;
    if (!tbody) return;
    if (!rows.length) {
      tbody.innerHTML = '';
      if (empty) empty.style.display = 'block';
      return;
    }
    if (empty) empty.style.display = 'none';
    tbody.innerHTML = rows.join('');
  }

  // ============================================================
  //  DASHBOARD
  // ============================================================
  async function loadDashboard() {
    // Start auto-refresh if not already
    if (dashboardTimer) clearInterval(dashboardTimer);
    dashboardTimer = setInterval(loadDashboard, 60000);

    $('#dashboard-time').textContent = 'Actualizado: ' + new Date().toLocaleTimeString('es-VE');

    // Load dashboard: kpis + expiry alerts in parallel; top products from kpis
    try {
      const [kpis, expiry] = await Promise.all([
        apiGet('/dashboard/kpis'),
        apiGet('/productos/vencimientos')
      ]);
      renderKPIs(kpis);
      renderExpiryAlerts(expiry);
      renderTopProducts(kpis.top_10_vendidos || []);
      renderExpiryChart(expiry);
      renderSalesChart(kpis.top_10_vendidos || []);
    } catch (err) {
      console.error('Dashboard error:', err);
      showAlert('Error al cargar dashboard: ' + err.message, 'danger');
    }
  }

  function renderKPIs(kpis) {
    const grid = $('#kpi-grid');
    if (!kpis) {
      grid.innerHTML = '<div class="kpi-card"><div class="kpi-label">Error</div><div class="kpi-value">-</div></div>';
      return;
    }
    grid.innerHTML = [
      { label: 'Total Productos', value: kpis.total_productos ?? '-', sub: 'registrados en catálogo' },
      { label: 'Bajo Stock', value: kpis.productos_bajo_stock ?? '-', sub: 'bajo nivel mínimo' },
      { label: 'Vencidos', value: kpis.productos_vencidos ?? '-', sub: 'productos vencidos' },
      { label: 'Ventas Hoy', value: kpis.ventas_hoy ?? '-', sub: 'transacciones del día' }
    ].map(k => `<div class="kpi-card">
      <div class="kpi-label">${k.label}</div>
      <div class="kpi-value">${k.value}</div>
      <div class="kpi-sub">${k.sub}</div>
    </div>`).join('');
  }

  function renderExpiryAlerts(items) {
    if (!items || !items.length) {
      renderTable('expiry-tbody', [], 'expiry-empty');
      return;
    }
    const rows = items.map(p => {
      const days = daysUntil(p.fecha_vencimiento);
      let rowClass = '', badge = '';
      if (days === null) { rowClass = ''; badge = ''; }
      else if (days < 0) { rowClass = 'row-expired'; badge = '<span class="badge badge-red">VENCIDO</span>'; }
      else if (days === 0) { rowClass = 'row-expired'; badge = '<span class="badge badge-red">Vence hoy</span>'; }
      else if (days <= 7) { rowClass = 'row-expired'; badge = '<span class="badge badge-red">' + days + 'd</span>'; }
      else if (days <= 30) { rowClass = 'row-warning'; badge = '<span class="badge badge-orange">' + days + 'd</span>'; }
      else { badge = '<span class="badge badge-green">' + days + 'd</span>'; }

      return `<tr class="${rowClass}">
        <td>${p.nombre || p.id_producto}</td>
        <td>${p.lote || '-'}</td>
        <td>${p.stock_actual ?? '-'}</td>
        <td>${formatDate(p.fecha_vencimiento)}</td>
        <td>${badge}</td>
      </tr>`;
    });
    renderTable('expiry-tbody', rows, 'expiry-empty');
    // Show banner if critical items exist
    const urgent = items.filter(p => {
      const d = daysUntil(p.fecha_vencimiento);
      return d !== null && d <= 0;
    });
    if (urgent.length) {
      showAlert(`⚠️ ${urgent.length} producto(s) vencido(s) o que vencen hoy. Revise el inventario.`, 'danger');
    } else {
      hideAlert();
    }
  }

  function renderTopProducts(items) {
    if (!items || !items.length) {
      renderTable('top-products-tbody', [], 'top-products-empty');
      return;
    }
    const rows = items.map((p, i) => `<tr>
      <td class="text-muted">${i + 1}</td>
      <td>${p.nombre || p.id_producto}</td>
      <td>${p.total_vendido ?? '-'}</td>
      <td>${p.stock_actual ?? '-'}</td>
    </tr>`);
    renderTable('top-products-tbody', rows, 'top-products-empty');
  }

  // --- Charts ---
  function renderExpiryChart(items) {
    const canvas = $('#chart-vencimientos');
    if (!canvas) return;
    if (chartExpiry) chartExpiry.destroy();

    const now = new Date();
    const buckets = { vencido: 0, semana: 0, mes: 0, ok: 0 };
    const colors = { vencido: '#dc2626', semana: '#ea580c', mes: '#f59e0b', ok: '#16a34a' };
    const labels = { vencido: 'Vencido', semana: '≤7 días', mes: '≤30 días', ok: '>30 días' };

    (items || []).forEach(p => {
      if (!p.fecha_vencimiento) { buckets.ok++; return; }
      const days = daysUntil(p.fecha_vencimiento);
      if (days === null) { buckets.ok++; }
      else if (days < 0) { buckets.vencido++; }
      else if (days <= 7) { buckets.semana++; }
      else if (days <= 30) { buckets.mes++; }
      else { buckets.ok++; }
    });

    const keys = ['vencido', 'semana', 'mes', 'ok'];
    chartExpiry = new Chart(canvas, {
      type: 'bar',
      data: {
        labels: keys.map(k => labels[k]),
        datasets: [{
          label: 'Productos',
          data: keys.map(k => buckets[k]),
          backgroundColor: keys.map(k => colors[k]),
          borderRadius: 4
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: { legend: { display: false } },
        scales: {
          y: { beginAtZero: true, ticks: { stepSize: 1 } }
        }
      }
    });
  }

  function renderSalesChart(items) {
    const canvas = $('#chart-ventas');
    if (!canvas) return;
    if (chartSales) chartSales.destroy();

    const top5 = (items || []).slice(0, 5);
    if (!top5.length) return;

    chartSales = new Chart(canvas, {
      type: 'bar',
      data: {
        labels: top5.map(p => p.nombre || p.id_producto),
        datasets: [{
          label: 'Unidades vendidas',
          data: top5.map(p => p.total_vendido || 0),
          backgroundColor: '#16a34a',
          borderRadius: 4
        }]
      },
      options: {
        indexAxis: 'y',
        responsive: true,
        maintainAspectRatio: false,
        plugins: { legend: { display: false } },
        scales: {
          x: { beginAtZero: true, ticks: { stepSize: 1 } }
        }
      }
    });
  }

  // ============================================================
  //  PRODUCTOS
  // ============================================================
  async function loadProductos() {
    try {
      const [productos, categorias] = await Promise.all([
        apiGet('/productos'),
        apiGet('/categorias')
      ]);
      // Fill category filter
      const catSelect = $('#product-category-filter');
      catSelect.innerHTML = '<option value="">Todas las categorías</option>' +
        (categorias || []).map(c => `<option value="${c.id_categoria}">${c.nombre}</option>`).join('');

      window._productosCache = productos || [];
      renderProductos(window._productosCache);
    } catch (err) {
      console.error('Productos error:', err);
      showAlert('Error al cargar productos: ' + err.message, 'danger');
    }
  }

  function renderProductos(items) {
    if (!items.length) {
      renderTable('productos-tbody', [], 'productos-empty');
      return;
    }
    const rows = items.map(p => {
      const days = daysUntil(p.fecha_vencimiento);
      let rowClass = '';
      if (days !== null && days < 0) rowClass = 'row-expired';
      else if (days !== null && days <= 7) rowClass = 'row-warning';

      let stockBadge = '';
      if (p.stock_actual <= 0) stockBadge = ' <span class="badge badge-red">Agotado</span>';
      else if (p.stock_actual <= (p.stock_minimo || 5)) stockBadge = ' <span class="badge badge-orange">Bajo</span>';

      return `<tr class="${rowClass}">
        <td class="text-muted">${p.id_producto}</td>
        <td>${p.nombre}</td>
        <td>${p.categoria || '-'}</td>
        <td>${formatCurrency(p.precio_venta)}</td>
        <td>${p.stock_actual}${stockBadge}</td>
        <td>${p.lote || '-'}</td>
        <td>${formatDate(p.fecha_vencimiento)}</td>
      </tr>`;
    });
    renderTable('productos-tbody', rows, 'productos-empty');
  }

  function filterProductos() {
    const search = ($('#product-search').value || '').toLowerCase();
    const cat = $('#product-category-filter').value;
    const stockFilter = $('#product-stock-filter').value;
    let items = window._productosCache || [];

    if (search) items = items.filter(p => (p.nombre || '').toLowerCase().includes(search) || (p.lote || '').toLowerCase().includes(search));
    if (cat) items = items.filter(p => p.id_categoria == cat);
    if (stockFilter === 'low') items = items.filter(p => p.stock_actual > 0 && p.stock_actual <= (p.stock_minimo || 5));
    else if (stockFilter === 'expired') items = items.filter(p => daysUntil(p.fecha_vencimiento) !== null && daysUntil(p.fecha_vencimiento) < 0);
    else if (stockFilter === 'normal') items = items.filter(p => p.stock_actual > (p.stock_minimo || 5) && (daysUntil(p.fecha_vencimiento) === null || daysUntil(p.fecha_vencimiento) >= 0));

    renderProductos(items);
  }

  // ============================================================
  //  VENTAS
  // ============================================================
  async function loadVentas() {
    try {
      const [productos, clientes, ventas] = await Promise.all([
        apiGet('/productos'),
        apiGet('/clientes'),
        apiGet('/ventas')
      ]);
      // Fill product select
      const pSelect = $('#sale-product');
      pSelect.innerHTML = '<option value="">Seleccione producto</option>' +
        (productos || []).map(p => `<option value="${p.id_producto}" data-precio="${p.precio_venta}" data-nombre="${p.nombre}">${p.nombre} (Stock: ${p.stock_actual})</option>`).join('');
      // Fill cliente select
      const cSelect = $('#sale-cliente');
      cSelect.innerHTML = '<option value="">Cliente (opcional)</option>' +
        (clientes || []).map(c => `<option value="${c.id_cliente}">${c.nombre || c.documento || c.id_cliente}</option>`).join('');
      // Cache productos for cart
      window._ventaProductos = productos || [];
      // Render recent sales
      renderRecentSales(ventas);
    } catch (err) {
      console.error('Ventas error:', err);
      showAlert('Error al cargar ventas: ' + err.message, 'danger');
    }
  }

  function addToCart() {
    const sel = $('#sale-product');
    const id = sel.value;
    if (!id) { showToast('Seleccione un producto', 'error'); return; }
    const opt = sel.selectedOptions[0];
    const nombre = opt.dataset.nombre;
    const precio = parseFloat(opt.dataset.precio);
    const qty = parseInt($('#sale-qty').value) || 1;
    // Check if already in cart
    const existing = saleCart.find(i => i.id_producto == id);
    if (existing) {
      existing.cantidad += qty;
      existing.subtotal = existing.cantidad * existing.precio;
    } else {
      saleCart.push({ id_producto: parseInt(id), nombre, precio, cantidad: qty, subtotal: precio * qty });
    }
    renderCart();
  }

  function removeFromCart(idx) {
    saleCart.splice(idx, 1);
    renderCart();
  }

  function renderCart() {
    const tbody = $('#cart-tbody');
    const totalEl = $('#cart-total');
    const totalAmt = $('#cart-total-amount');

    if (!saleCart.length) {
      tbody.innerHTML = '<tr><td colspan="5" class="text-muted" style="text-align:center">Carrito vacío</td></tr>';
      totalEl.style.display = 'none';
      return;
    }

    tbody.innerHTML = saleCart.map((item, i) => `<tr>
      <td>${item.nombre}</td>
      <td>${formatCurrency(item.precio)}</td>
      <td><input type="number" value="${item.cantidad}" min="1" data-idx="${i}" class="cart-qty-input"></td>
      <td>${formatCurrency(item.subtotal)}</td>
      <td><button class="btn btn-sm btn-outline cart-remove" data-idx="${i}" style="color:var(--red)">✕</button></td>
    </tr>`).join('');

    const total = saleCart.reduce((s, i) => s + i.subtotal, 0);
    totalEl.style.display = 'flex';
    totalAmt.textContent = formatCurrency(total);
  }

  function renderRecentSales(ventas) {
    if (!ventas || !ventas.length) {
      renderTable('ventas-tbody', []);
      return;
    }
    const rows = ventas.map(v => `<tr>
      <td class="text-muted">${v.id_venta}</td>
      <td>${formatDateTime(v.fecha)}</td>
      <td>${formatCurrency(v.total)}</td>
      <td>${v.usuario_nombre || v.id_usuario}</td>
      <td><span class="badge badge-blue">${v.tipo_comprobante || 'CI'}</span></td>
    </tr>`);
    renderTable('ventas-tbody', rows);
  }

  async function completeSale() {
    if (!saleCart.length) { showToast('Carrito vacío', 'error'); return; }
    const id_cliente = $('#sale-cliente').value || null;
    try {
      await apiPost('/ventas', {
        id_cliente: id_cliente ? parseInt(id_cliente) : null,
        items: saleCart.map(i => ({ id_producto: i.id_producto, cantidad: i.cantidad, precio_unitario: i.precio }))
      });
      showToast('Venta registrada exitosamente', 'success');
      saleCart = [];
      renderCart();
      loadVentas(); // refresh
    } catch (err) {
      showToast('Error: ' + err.message, 'error');
    }
  }

  // ============================================================
  //  INVENTARIO
  // ============================================================
  async function loadInventario() {
    try {
      const movs = await apiGet('/inventario');
      if (!movs || !movs.length) {
        renderTable('inventario-tbody', [], 'inventario-empty');
        return;
      }
      const tipoBadges = { entrada: 'badge-green', salida: 'badge-red', ajuste: 'badge-orange', baja: 'badge-red' };
      const rows = movs.map(m => `<tr>
        <td class="text-muted">${m.id_movimiento}</td>
        <td>${m.producto_nombre || m.id_producto}</td>
        <td><span class="badge ${tipoBadges[m.tipo_movimiento] || 'badge-blue'}">${m.tipo_movimiento}</span></td>
        <td>${m.cantidad}</td>
        <td>${formatDateTime(m.fecha)}</td>
        <td>${m.motivo || '-'}</td>
        <td>${m.usuario_nombre || m.id_usuario}</td>
      </tr>`);
      renderTable('inventario-tbody', rows, 'inventario-empty');
    } catch (err) {
      console.error('Inventario error:', err);
      showAlert('Error al cargar inventario: ' + err.message, 'danger');
    }
  }

  // ============================================================
  //  COMPRAS
  // ============================================================
  async function loadCompras() {
    try {
      const [productos, proveedores] = await Promise.all([
        apiGet('/productos'),
        apiGet('/proveedores')
      ]);
      // Fill proveedor select
      const provSelect = $('#compra-proveedor');
      provSelect.innerHTML = '<option value="">Seleccione proveedor</option>' +
        (proveedores || []).map(p => `<option value="${p.id_proveedor}">${p.nombre}</option>`).join('');
      // Fill all compra-producto selects
      const prodOpts = '<option value="">Seleccione producto</option>' +
        (productos || []).map(p => `<option value="${p.id_producto}" data-precio="${p.precio_compra || ''}">${p.nombre}</option>`).join('');
      $$('.compra-producto-select').forEach(s => { s.innerHTML = prodOpts; });
      window._compraProductos = productos || [];
    } catch (err) {
      console.error('Compras error:', err);
      showAlert('Error al cargar compras: ' + err.message, 'danger');
    }
  }

  function addCompraRow() {
    const container = $('#compra-items');
    const row = document.createElement('div');
    row.className = 'form-row compra-row';
    row.style.marginBottom = 'var(--space-3)';
    const prodOpts = '<option value="">Seleccione producto</option>' +
      (window._compraProductos || []).map(p => `<option value="${p.id_producto}" data-precio="${p.precio_compra || ''}">${p.nombre}</option>`).join('');
    row.innerHTML = `
      <div class="form-group">
        <select class="compra-producto-select">${prodOpts}</select>
      </div>
      <div class="form-group">
        <input type="number" class="compra-qty" value="1" min="1" placeholder="Cantidad">
      </div>
      <div class="form-group">
        <input type="number" class="compra-price" step="0.01" placeholder="Precio unit.">
      </div>
      <div style="display:flex;align-items:flex-end">
        <button class="btn btn-sm btn-red compra-remove-row">✕</button>
      </div>`;
    container.appendChild(row);
  }

  function removeCompraRow(btn) {
    const rows = $$('.compra-row');
    if (rows.length <= 1) return;
    btn.closest('.compra-row').remove();
  }

  async function saveCompra() {
    const id_proveedor = $('#compra-proveedor').value;
    const factura = $('#compra-factura').value;
    if (!id_proveedor) { showToast('Seleccione un proveedor', 'error'); return; }

    const rows = $$('.compra-row');
    const items = [];
    for (const row of rows) {
      const sel = row.querySelector('.compra-producto-select');
      const qty = row.querySelector('.compra-qty');
      const price = row.querySelector('.compra-price');
      if (!sel.value || !qty.value || !price.value) continue;
      items.push({
        id_producto: parseInt(sel.value),
        cantidad: parseInt(qty.value),
        precio_unitario: parseFloat(price.value)
      });
    }
    if (!items.length) { showToast('Agregue al menos un producto', 'error'); return; }

    try {
      await apiPost('/compras', { id_proveedor: parseInt(id_proveedor), nro_factura: factura || null, items });
      showToast('Compra registrada exitosamente', 'success');
      // Reset form
      $('#compra-factura').value = '';
      $('#compra-proveedor').value = '';
      // Reset all rows except first
      const allRows = $$('.compra-row');
      for (let i = allRows.length - 1; i > 0; i--) allRows[i].remove();
      const first = allRows[0];
      if (first) {
        first.querySelector('.compra-producto-select').value = '';
        first.querySelector('.compra-qty').value = '1';
        first.querySelector('.compra-price').value = '';
      }
    } catch (err) {
      showToast('Error: ' + err.message, 'error');
    }
  }

  // ============================================================
  //  EVENT BINDINGS
  // ============================================================
  function bindEvents() {
    // Login / Register form
    let isRegisterMode = false;
    const loginForm = $('#login-form');
    const passwordGroup = $('#login-password-group');
    const turnoGroup = $('#register-turno-group');
    const toggleLink = $('#toggle-register');
    const loginBtn = $('#login-btn');
    const errEl = $('#login-error');

    loginForm.addEventListener('submit', async (e) => {
      e.preventDefault();
      loginBtn.textContent = isRegisterMode ? 'Registrando...' : 'Ingresando...';
      loginBtn.disabled = true;
      errEl.style.display = 'none';
      try {
        if (isRegisterMode) {
          await register(
            $('#username').value,
            $('#password').value,
            $('#register-turno').value
          );
        } else {
          await login($('#username').value, $('#password').value);
        }
      } catch (err) {
        errEl.textContent = err.message; errEl.style.display = 'block';
      } finally {
        loginBtn.textContent = isRegisterMode ? 'Registrarse' : 'Ingresar';
        loginBtn.disabled = false;
      }
    });

    toggleLink.addEventListener('click', (e) => {
      e.preventDefault();
      isRegisterMode = !isRegisterMode;
      passwordGroup.style.display = isRegisterMode ? 'none' : 'block';
      turnoGroup.style.display = isRegisterMode ? 'block' : 'none';
      loginBtn.textContent = isRegisterMode ? 'Registrarse' : 'Ingresar';
      toggleLink.textContent = isRegisterMode ? '¿Ya tiene cuenta? Ingresar' : '¿No tiene cuenta? Registrarse';
      errEl.style.display = 'none';
    });

    // Logout
    $('#logout-btn').addEventListener('click', logout);

    // Alert close
    $('#alert-close').addEventListener('click', hideAlert);

    // Product search / filter
    $('#product-search').addEventListener('input', filterProductos);
    $('#product-category-filter').addEventListener('change', filterProductos);
    $('#product-stock-filter').addEventListener('change', filterProductos);

    // Sale: add to cart
    $('#btn-add-to-cart').addEventListener('click', addToCart);
    // Sale: complete
    $('#btn-complete-sale').addEventListener('click', completeSale);
    // Cart: quantity change & remove (delegation)
    $('#cart-tbody').addEventListener('input', (e) => {
      if (!e.target.classList.contains('cart-qty-input')) return;
      const idx = parseInt(e.target.dataset.idx);
      const qty = parseInt(e.target.value) || 1;
      saleCart[idx].cantidad = qty;
      saleCart[idx].subtotal = qty * saleCart[idx].precio;
      renderCart();
    });
    $('#cart-tbody').addEventListener('click', (e) => {
      if (!e.target.classList.contains('cart-remove')) return;
      const idx = parseInt(e.target.dataset.idx);
      removeFromCart(idx);
    });

    // Compra: add row
    $('#btn-add-compra-row').addEventListener('click', addCompraRow);
    // Compra: remove row (delegation)
    $('#compra-items').addEventListener('click', (e) => {
      if (!e.target.classList.contains('compra-remove-row')) return;
      removeCompraRow(e.target);
    });
    // Compra: save
    $('#btn-save-compra').addEventListener('click', saveCompra);

    // Productos: new product button (placeholder)
    $('#btn-new-product').addEventListener('click', () => {
      showToast('Funcionalidad en desarrollo', 'error');
    });
  }

  // ============================================================
  //  INIT
  // ============================================================
  function init() {
    bindEvents();
    if (token && user) {
      showApp();
    } else {
      hideApp();
    }
  }

  // Start
  init();

})();
