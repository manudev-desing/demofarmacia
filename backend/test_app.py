"""
pytest unit tests for Farmacia Flask API.
Uses temporary SQLite database — never touches real farmacia.db.
"""
import sys
import os
import tempfile
import json

import pytest

# Ensure backend dir is importable and CWD-relative paths resolve
_backend_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _backend_dir)

import app as app_module


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------

@pytest.fixture(scope='function')
def client():
    """Create isolated test app with temp DB, schema, and minimal seed data."""
    # Temp DB file (named, not :memory: — each sqlite3.connect would be separate DB)
    tmp = tempfile.NamedTemporaryFile(suffix='.db', prefix='farmacia_test_', delete=False)
    db_path = tmp.name
    tmp.close()

    old_db_path = app_module.DB_PATH
    app_module.DB_PATH = db_path

    old_cwd = os.getcwd()
    os.chdir(_backend_dir)  # init_db() reads schema.sql via relative path
    try:
        # Initialize schema in temp DB
        app_module.init_db()

        # Seed minimal test data
        with app_module.app.app_context():
            # Users: one admin, one farmaceutico
            app_module.execute(
                "INSERT INTO usuario (nombre, rol, turno, activo, password_hash) VALUES (?,?,?,?,?)",
                ['Admin Test', 'administrador', 'completo', 1, app_module.hash_password('admin123')]
            )
            app_module.execute(
                "INSERT INTO usuario (nombre, rol, turno, activo, password_hash) VALUES (?,?,?,?,?)",
                ['Farm Test', 'farmaceutico', 'mañana', 1, app_module.hash_password('farm123')]
            )
            app_module.execute(
                "INSERT INTO usuario (nombre, rol, turno, activo, password_hash) VALUES (?,?,?,?,?)",
                ['Aux Test', 'auxiliar', 'tarde', 1, app_module.hash_password('aux123')]
            )

            # Categoria
            app_module.execute(
                "INSERT INTO categoria (nombre, descripcion) VALUES (?,?)",
                ['Analgésicos', 'Medicamentos para el dolor']
            )

            # Producto regular (id=1): Paracetamol
            app_module.execute(
                """INSERT INTO producto (nombre, descripcion, precio_venta, precio_compra,
                   stock_actual, stock_minimo, fecha_vencimiento, lote, es_controlado, id_categoria)
                   VALUES (?,?,?,?,?,?,?,?,?,?)""",
                ['Paracetamol 500mg', 'Analgésico y antipirético', 5.0, 3.0, 100, 10,
                 '2027-06-01', 'L001', 0, 1]
            )

            # Producto controlado (id=2): Morfina
            app_module.execute(
                """INSERT INTO producto (nombre, descripcion, precio_venta, precio_compra,
                   stock_actual, stock_minimo, es_controlado, id_categoria)
                   VALUES (?,?,?,?,?,?,?,?)""",
                ['Morfina 10mg', 'Analgésico opioide controlado', 50.0, 30.0, 20, 5, 1, 1]
            )

            # Proveedor
            app_module.execute(
                "INSERT INTO proveedor (nombre, contacto, telefono) VALUES (?,?,?)",
                ['Proveedor Test', 'Contacto Test', '555-0001']
            )

            # Cliente
            app_module.execute(
                "INSERT INTO cliente (nombre, documento, telefono) VALUES (?,?,?)",
                ['Cliente Test', '12345678', '555-0002']
            )

            app_module.get_db().commit()

    finally:
        os.chdir(old_cwd)

    # Yield test client
    with app_module.app.test_client() as tc:
        yield tc

    # Cleanup
    app_module.DB_PATH = old_db_path
    try:
        os.unlink(db_path)
    except OSError:
        pass


# ---------------------------------------------------------------------------
# Auth helpers
# ---------------------------------------------------------------------------

def _login(client, nombre='Farm Test', password='farm123'):
    """Login and return auth token."""
    resp = client.post('/api/login', json={'nombre': nombre, 'password': password})
    assert resp.status_code == 200, f"Login failed: {resp.get_json()}"
    return resp.get_json()['token']


def _login_admin(client):
    """Login as admin, return token."""
    return _login(client, 'Admin Test', 'admin123')


# ============================================================================
# 1. LOGIN — valid 200, invalid 401, missing 400
# ============================================================================

def test_login_valid_credentials(client):
    """Valid credentials return 200 with token and usuario."""
    resp = client.post('/api/login', json={'nombre': 'Farm Test', 'password': 'farm123'})
    assert resp.status_code == 200, "Valid login should return 200"
    data = resp.get_json()
    assert 'token' in data, "Response missing 'token'"
    assert 'usuario' in data, "Response missing 'usuario'"
    assert data['usuario']['nombre'] == 'Farm Test', "Usuario nombre mismatch"


def test_login_invalid_password(client):
    """Wrong password returns 401."""
    resp = client.post('/api/login', json={'nombre': 'Farm Test', 'password': 'wrong'})
    assert resp.status_code == 401, "Wrong password should return 401"


def test_login_nonexistent_user(client):
    """Non-existent user returns 401."""
    resp = client.post('/api/login', json={'nombre': 'NoExiste', 'password': 'x'})
    assert resp.status_code == 401, "Non-existent user should return 401"


def test_login_missing_fields(client):
    """Empty or missing fields return 400."""
    resp = client.post('/api/login', json={'nombre': '', 'password': ''})
    assert resp.status_code == 400, "Empty fields should return 400"

    resp = client.post('/api/login', json={})
    assert resp.status_code == 400, "Missing JSON body should return 400"


# ============================================================================
# 2. GET /api/productos — list + unauthorized 401
# ============================================================================

def test_get_productos_unauthorized(client):
    """Request without token returns 401."""
    resp = client.get('/api/productos')
    assert resp.status_code == 401, "Unauthenticated GET /api/productos should return 401"


def test_get_productos_authorized(client):
    """Valid token returns product list."""
    token = _login(client)
    resp = client.get('/api/productos', headers={'Authorization': f'Bearer {token}'})
    assert resp.status_code == 200, "Authorized GET /api/productos should return 200"
    data = resp.get_json()
    assert isinstance(data, list), "Response should be a list"
    assert len(data) == 2, f"Expected 2 seeded products, got {len(data)}"


# ============================================================================
# 3. GET /api/productos/vencimientos — returns list
# ============================================================================

def test_get_vencimientos(client):
    """Returns products with expiry dates."""
    token = _login(client)
    resp = client.get('/api/productos/vencimientos',
                      headers={'Authorization': f'Bearer {token}'})
    assert resp.status_code == 200, "GET vencimientos should return 200"
    data = resp.get_json()
    assert isinstance(data, list), "Response should be a list"
    # Paracetamol has fecha_vencimiento set, should appear
    assert len(data) >= 1, "Expected at least 1 product with vencimiento"


# ============================================================================
# 4. POST /api/ventas — valid 201, insufficient stock 400, controlled no receta 400
# ============================================================================

def test_create_venta_valid(client):
    """Valid sale returns 201 and total is correct."""
    token = _login(client)
    resp = client.post('/api/ventas',
                       json={'items': [{'id_producto': 1, 'cantidad': 2}]},
                       headers={'Authorization': f'Bearer {token}'})
    assert resp.status_code == 201, f"Expected 201, got {resp.status_code}: {resp.get_json()}"
    data = resp.get_json()
    assert 'id_venta' in data, "Response missing 'id_venta'"
    assert data['total'] == 10.0, f"Total should be 2*5.0=10.0, got {data['total']}"


def test_create_venta_insufficient_stock(client):
    """Requesting more than available stock returns 400."""
    token = _login(client)
    resp = client.post('/api/ventas',
                       json={'items': [{'id_producto': 1, 'cantidad': 9999}]},
                       headers={'Authorization': f'Bearer {token}'})
    assert resp.status_code == 400, "Insufficient stock should return 400"
    assert 'Stock insuficiente' in resp.get_json()['error'], \
        "Error message should mention stock insufficiency"


def test_create_venta_controlled_no_receta(client):
    """Controlled substance without receta returns 400."""
    token = _login(client)
    resp = client.post('/api/ventas',
                       json={'items': [{'id_producto': 2, 'cantidad': 1}]},
                       headers={'Authorization': f'Bearer {token}'})
    assert resp.status_code == 400, "Controlled substance without receta should return 400"
    error_msg = resp.get_json()['error'].lower()
    assert 'receta' in error_msg, "Error should mention 'receta'"


def test_create_venta_controlled_with_receta(client):
    """Controlled substance with valid receta returns 201."""
    token = _login(client)
    resp = client.post('/api/ventas',
                       json={
                           'items': [{'id_producto': 2, 'cantidad': 1}],
                           'receta': {
                               'nro_receta': 'R-001',
                               'documento_paciente': 'DNI-123',
                               'medico_prescriptor': 'Dr. Garcia'
                           }
                       },
                       headers={'Authorization': f'Bearer {token}'})
    assert resp.status_code == 201, \
        f"Controlled sale with receta should return 201, got {resp.status_code}: {resp.get_json()}"


# ============================================================================
# 5. POST /api/compras — valid 201, stock increments
# ============================================================================

def test_create_compra_valid(client):
    """Valid purchase returns 201."""
    token = _login(client)
    resp = client.post('/api/compras',
                       json={'id_proveedor': 1,
                             'items': [{'id_producto': 1, 'cantidad': 10}]},
                       headers={'Authorization': f'Bearer {token}'})
    assert resp.status_code == 201, \
        f"Valid purchase should return 201, got {resp.status_code}: {resp.get_json()}"
    data = resp.get_json()
    assert 'id_compra' in data, "Response missing 'id_compra'"


def test_create_compra_stock_increments(client):
    """After purchase, product stock increases by purchased amount."""
    token = _login(client)

    # Read initial stock
    r = client.get('/api/productos', headers={'Authorization': f'Bearer {token}'})
    products = r.get_json()
    initial = [p['stock_actual'] for p in products if p['id_producto'] == 1][0]

    # Make purchase of 5 units
    client.post('/api/compras',
                json={'id_proveedor': 1,
                      'items': [{'id_producto': 1, 'cantidad': 5}]},
                headers={'Authorization': f'Bearer {token}'})

    # Verify stock increased
    r = client.get('/api/productos', headers={'Authorization': f'Bearer {token}'})
    new_stock = [p['stock_actual'] for p in r.get_json() if p['id_producto'] == 1][0]
    assert new_stock == initial + 5, \
        f"Stock should be {initial}+5={initial+5}, got {new_stock}"


# ============================================================================
# 6. GET /api/dashboard/kpis — all 8 fields
# ============================================================================

def test_dashboard_kpis_all_fields(client):
    """Dashboard returns all 8 KPI fields with correct types."""
    token = _login(client)
    resp = client.get('/api/dashboard/kpis',
                      headers={'Authorization': f'Bearer {token}'})
    assert resp.status_code == 200, "Dashboard should return 200"
    data = resp.get_json()

    required = {
        'total_productos': int,
        'productos_bajo_stock': int,
        'productos_vencidos': int,
        'productos_por_vencer_30dias': int,
        'ventas_hoy': int,
        'ventas_hoy_monto': (int, float),
        'compras_mes': int,
        'top_10_vendidos': list,
    }
    for field, expected_type in required.items():
        assert field in data, f"KPI response missing field: '{field}'"
        assert isinstance(data[field], expected_type), \
            f"Field '{field}' should be {expected_type}, got {type(data[field])}"


# ============================================================================
# 7. Admin-only routes — non-admin 403 on POST /api/productos
# ============================================================================

def test_non_admin_cannot_create_producto(client):
    """Farmaceutico (non-admin) gets 403 on POST /api/productos."""
    token = _login(client)  # Farm Test = farmaceutico
    resp = client.post('/api/productos',
                       json={'nombre': 'Test Product'},
                       headers={'Authorization': f'Bearer {token}'})
    assert resp.status_code == 403, \
        f"Non-admin should get 403, got {resp.status_code}: {resp.get_json()}"


def test_admin_can_create_producto(client):
    """Admin can POST /api/productos → 201."""
    token = _login_admin(client)
    resp = client.post('/api/productos',
                        json={'nombre': 'Ibuprofeno 400mg', 'precio_venta': 8.0, 'precio_compra': 5.0},
                        headers={'Authorization': f'Bearer {token}'})
    assert resp.status_code == 201, \
        f"Admin should create product (201), got {resp.status_code}: {resp.get_json()}"


# ============================================================================
# 8. GET /api/inventario — returns history, shows movements after sale
# ============================================================================

def test_get_inventario_returns_list(client):
    """GET /api/inventario returns a list (empty initially)."""
    token = _login(client)
    resp = client.get('/api/inventario',
                      headers={'Authorization': f'Bearer {token}'})
    assert resp.status_code == 200, "GET inventario should return 200"
    assert isinstance(resp.get_json(), list), "Response should be a list"


def test_inventario_records_salida_after_venta(client):
    """After a sale, inventario contains a 'salida' movement with correct cantidad."""
    token = _login(client)

    # Make a sale of 3 units of product 1
    client.post('/api/ventas',
                json={'items': [{'id_producto': 1, 'cantidad': 3}]},
                headers={'Authorization': f'Bearer {token}'})

    # Check inventario
    resp = client.get('/api/inventario',
                      headers={'Authorization': f'Bearer {token}'})
    data = resp.get_json()
    salidas = [m for m in data if m['tipo_movimiento'] == 'salida']
    assert len(salidas) >= 1, "Expected at least 1 'salida' movement after sale"
    assert salidas[0]['cantidad'] == 3, \
        f"Salida cantidad should be 3, got {salidas[0]['cantidad']}"


# ============================================================================
# 9. Clientes y Proveedores
# ============================================================================

def test_get_clientes(client):
    """GET /api/clientes returns list."""
    token = _login(client)
    resp = client.get('/api/clientes',
                      headers={'Authorization': f'Bearer {token}'})
    assert resp.status_code == 200, "Should return 200"
    data = resp.get_json()
    assert isinstance(data, list), "Response should be a list"
    assert len(data) == 1, "Should have 1 seeded client"


def test_get_proveedores(client):
    """GET /api/proveedores returns list and can be used by farmaceutico."""
    token = _login(client)
    resp = client.get('/api/proveedores',
                      headers={'Authorization': f'Bearer {token}'})
    assert resp.status_code == 200, "Should return 200"
    data = resp.get_json()
    assert isinstance(data, list), "Response should be a list"
    assert len(data) == 1, "Should have 1 seeded proveedor"
    assert data[0]['nombre'] == 'Proveedor Test'


# ============================================================================
# 10. POST /api/register — creates user, rejects duplicates and short passwords
# ============================================================================

def test_register_creates_user(client):
    """POST /api/register with valid data returns 201 + token + usuario."""
    resp = client.post('/api/register', json={
        'nombre': 'Nuevo Farm',
        'password': 'newpass123',
        'turno': 'mañana'
    })
    assert resp.status_code == 201, f"Expected 201, got {resp.status_code}: {resp.get_json()}"
    data = resp.get_json()
    assert 'token' in data, "Response missing token"
    assert 'usuario' in data, "Response missing usuario"
    assert data['usuario']['nombre'] == 'Nuevo Farm'
    assert data['usuario']['rol'] == 'farmaceutico', "Default role should be farmaceutico"


def test_register_duplicate_rejected(client):
    """Registering same nombre twice returns 409."""
    client.post('/api/register', json={'nombre': 'DupUser', 'password': 'pass123456'})
    resp = client.post('/api/register', json={'nombre': 'DupUser', 'password': 'pass123456'})
    assert resp.status_code == 409, f"Expected 409, got {resp.status_code}: {resp.get_json()}"
    assert 'ya existe' in resp.get_json()['error'].lower()


def test_register_short_password(client):
    """Password < 6 chars returns 400."""
    resp = client.post('/api/register', json={'nombre': 'ShortPass', 'password': 'abc'})
    assert resp.status_code == 400, f"Expected 400, got {resp.status_code}: {resp.get_json()}"
    assert '6' in resp.get_json()['error']


# ============================================================================
# 11. JWT token — valid token works, expired token rejected
# ============================================================================

def test_jwt_token_valid(client):
    """Login returns valid JWT that accesses protected route."""
    resp = client.post('/api/login', json={'nombre': 'Farm Test', 'password': 'farm123'})
    token = resp.get_json()['token']
    # Use token on protected route
    r = client.get('/api/productos', headers={'Authorization': f'Bearer {token}'})
    assert r.status_code == 200, f"Valid JWT should access products, got {r.status_code}"


def test_jwt_token_expired(client):
    """Expired JWT token returns 401."""
    import jwt as _jwt
    from datetime import datetime, timedelta, timezone
    expired = _jwt.encode(
        {'user_id': 1, 'rol': 'farmaceutico',
         'exp': datetime.now(timezone.utc) - timedelta(hours=1)},
        app_module.SECRET_KEY, algorithm='HS256'
    )
    r = client.get('/api/productos', headers={'Authorization': f'Bearer {expired}'})
    assert r.status_code == 401, f"Expired token should return 401, got {r.status_code}"
    assert 'expirado' in r.get_json()['error'].lower()


# ============================================================================
# 12. Role-based access — auxiliar access + role_required blocks wrong role
# ============================================================================

def _login_aux(client):
    """Login as auxiliar, return token."""
    return _login(client, 'Aux Test', 'aux123')


def test_auxiliar_role_access(client):
    """Auxiliar can access login_required routes but not admin routes."""
    token = _login_aux(client)
    # Auxiliar can access productos (login_required only)
    r = client.get('/api/productos', headers={'Authorization': f'Bearer {token}'})
    assert r.status_code == 200, f"Auxiliar should access productos, got {r.status_code}"
    # Auxiliar cannot access admin routes
    r = client.post('/api/productos',
                    json={'nombre': 'Test'},
                    headers={'Authorization': f'Bearer {token}'})
    assert r.status_code == 403, f"Auxiliar should be blocked from admin route, got {r.status_code}"


def test_role_required_blocks_wrong_role(client):
    """Farmaceutico trying admin-only route gets 403."""
    token = _login(client)  # Farm Test = farmaceutico
    r = client.post('/api/productos',
                    json={'nombre': 'Test'},
                    headers={'Authorization': f'Bearer {token}'})
    assert r.status_code == 403, "Farmaceutico should get 403 on admin route"
    assert 'Acceso denegado' in r.get_json()['error']

