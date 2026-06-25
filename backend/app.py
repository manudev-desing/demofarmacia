"""
Farmacia - Pharmacy Management REST API
Flask + sqlite3, no ORM, simple token auth.
ponytail: keep it simple, works for academic context.
"""
import sqlite3
import hashlib
import jwt
from datetime import datetime, date, timedelta, timezone
from functools import wraps
from flask import Flask, request, jsonify, g, send_from_directory
from flask_cors import CORS

app = Flask(__name__)
CORS(app, supports_credentials=True)

DB_PATH = 'farmacia.db'
# ponytail: fixed secret for academic context (no cross-restart password persistence otherwise)
SECRET_KEY = 'farmacia-2026-upds-sis-ii'

# ---------------------------------------------------------------------------
# DB helpers
# ---------------------------------------------------------------------------

def get_db():
    if 'db' not in g:
        g.db = sqlite3.connect(DB_PATH)
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db

@app.teardown_appcontext
def close_db(exception):
    db = g.pop('db', None)
    if db:
        db.close()

def init_db():
    db = sqlite3.connect(DB_PATH)
    db.executescript(open('schema.sql', encoding='utf-8').read())
    db.commit()
    db.close()

def query(sql, params=(), one=False):
    cur = get_db().execute(sql, params)
    rows = cur.fetchall()
    return rows[0] if one and rows else None if one else rows

def execute(sql, params=()):
    db = get_db()
    cur = db.execute(sql, params)
    db.commit()
    return cur

# ---------------------------------------------------------------------------
# Auth helpers
# ---------------------------------------------------------------------------

JWT_EXPIRY_HOURS = 24

def hash_password(password):
    salt = SECRET_KEY[:16]
    return hashlib.sha256((salt + password).encode()).hexdigest()

def check_password(password, hashed):
    return hash_password(password) == hashed

def generate_token(user_id, rol):
    payload = {
        'user_id': user_id,
        'rol': rol,
        'exp': datetime.now(timezone.utc) + timedelta(hours=JWT_EXPIRY_HOURS)
    }
    return jwt.encode(payload, SECRET_KEY, algorithm='HS256')

def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        if not token:
            return jsonify({'error': 'No autorizado'}), 401
        try:
            payload = jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
        except jwt.ExpiredSignatureError:
            return jsonify({'error': 'Token expirado'}), 401
        except jwt.InvalidTokenError:
            return jsonify({'error': 'Token inválido'}), 401
        g.user_id = payload['user_id']
        g.user_rol = payload['rol']
        return f(*args, **kwargs)
    return decorated

def role_required(*roles):
    def decorator(f):
        @wraps(f)
        def decorated(*args, **kwargs):
            if g.get('user_rol') not in roles:
                return jsonify({'error': 'Acceso denegado'}), 403
            return f(*args, **kwargs)
        return decorated
    return decorator

def admin_required(f):
    return login_required(role_required('administrador')(f))

def row_to_dict(row):
    return dict(row) if row else None

def rows_to_list(rows):
    return [dict(r) for r in rows]

# ---------------------------------------------------------------------------
# Error handler
# ---------------------------------------------------------------------------

@app.errorhandler(Exception)
def handle_exception(e):
    if isinstance(e, sqlite3.Error):
        return jsonify({'error': f'Error de base de datos: {str(e)}'}), 500
    return jsonify({'error': str(e)}), 500

# ---------------------------------------------------------------------------
# Auth routes
# ---------------------------------------------------------------------------

@app.route('/api/login', methods=['POST'])
def login():
    data = request.get_json() or {}
    nombre = data.get('nombre', '').strip()
    password = data.get('password', '')
    if not nombre or not password:
        return jsonify({'error': 'Nombre y password requeridos'}), 400
    user = query("SELECT * FROM usuario WHERE nombre = ? AND activo = 1", [nombre], one=True)
    if not user or not check_password(password, user['password_hash']):
        return jsonify({'error': 'Credenciales inválidas'}), 401
    token = generate_token(user['id_usuario'], user['rol'])
    return jsonify({'token': token, 'usuario': row_to_dict(user)})

@app.route('/api/register', methods=['POST'])
def register():
    data = request.get_json() or {}
    nombre = data.get('nombre', '').strip()
    password = data.get('password', '').strip()
    turno = data.get('turno', '').strip()
    if not nombre:
        return jsonify({'error': 'Nombre requerido'}), 400
    if len(password) < 6:
        return jsonify({'error': 'Password debe tener al menos 6 caracteres'}), 400
    existing = query("SELECT * FROM usuario WHERE nombre = ?", [nombre], one=True)
    if existing:
        return jsonify({'error': 'Usuario ya existe'}), 409
    cur = execute("""INSERT INTO usuario (nombre, rol, turno, password_hash, activo)
                      VALUES (?, 'farmaceutico', ?, ?, 1)""",
                  [nombre, turno or None, hash_password(password)])
    user = query("SELECT * FROM usuario WHERE id_usuario = ?", [cur.lastrowid], one=True)
    token = generate_token(user['id_usuario'], user['rol'])
    return jsonify({'token': token, 'usuario': row_to_dict(user)}), 201

@app.route('/api/logout', methods=['POST'])
@login_required
def logout():
    return jsonify({'ok': True})

# ---------------------------------------------------------------------------
# Categorias
# ---------------------------------------------------------------------------

@app.route('/api/categorias', methods=['GET'])
@login_required
def get_categorias():
    rows = query("SELECT * FROM categoria ORDER BY nombre")
    return jsonify(rows_to_list(rows))

@app.route('/api/categorias', methods=['POST'])
@admin_required
def create_categoria():
    data = request.get_json() or {}
    nombre = data.get('nombre', '').strip()
    if not nombre:
        return jsonify({'error': 'Nombre requerido'}), 400
    cur = execute("INSERT INTO categoria (nombre, descripcion) VALUES (?, ?)",
                  [nombre, data.get('descripcion', '')])
    return jsonify({'id_categoria': cur.lastrowid}), 201

# ---------------------------------------------------------------------------
# Productos
# ---------------------------------------------------------------------------

@app.route('/api/productos', methods=['GET'])
@login_required
def get_productos():
    sql = """SELECT p.*, c.nombre as categoria_nombre
             FROM producto p
             LEFT JOIN categoria c ON p.id_categoria = c.id_categoria
             WHERE 1=1"""
    params = []

    search = request.args.get('search', '').strip()
    if search:
        sql += " AND p.nombre LIKE ?"
        params.append(f'%{search}%')

    categoria = request.args.get('categoria', '').strip()
    if categoria:
        sql += " AND p.id_categoria = ?"
        params.append(int(categoria))

    if request.args.get('bajo_stock') == 'true':
        sql += " AND p.stock_actual <= p.stock_minimo"

    if request.args.get('proximo_vencer') == 'true':
        sql += " AND p.fecha_vencimiento IS NOT NULL AND p.fecha_vencimiento <= date('now', '+30 days')"

    sql += " ORDER BY p.nombre"
    rows = query(sql, params)
    return jsonify(rows_to_list(rows))

@app.route('/api/productos/<int:id>', methods=['GET'])
@login_required
def get_producto(id):
    row = query("""SELECT p.*, c.nombre as categoria_nombre
                   FROM producto p
                   LEFT JOIN categoria c ON p.id_categoria = c.id_categoria
                   WHERE p.id_producto = ?""", [id], one=True)
    if not row:
        return jsonify({'error': 'Producto no encontrado'}), 404
    return jsonify(row_to_dict(row))

@app.route('/api/productos', methods=['POST'])
@admin_required
def create_producto():
    data = request.get_json() or {}
    required = ['nombre']
    for field in required:
        if not data.get(field, '').strip():
            return jsonify({'error': f'Campo requerido: {field}'}), 400

    cur = execute("""INSERT INTO producto
        (nombre, descripcion, precio_venta, precio_compra, stock_actual, stock_minimo,
         fecha_vencimiento, lote, presentacion, ubicacion, es_controlado, id_categoria)
        VALUES (?,?,?,?,?,?,?,?,?,?,?,?)""", [
        data['nombre'],
        data.get('descripcion', ''),
        data.get('precio_venta', 0),
        data.get('precio_compra', 0),
        data.get('stock_actual', 0),
        data.get('stock_minimo', 5),
        data.get('fecha_vencimiento'),
        data.get('lote'),
        data.get('presentacion'),
        data.get('ubicacion'),
        1 if data.get('es_controlado') else 0,
        data.get('id_categoria')
    ])
    return jsonify({'id_producto': cur.lastrowid}), 201

@app.route('/api/productos/<int:id>', methods=['PUT'])
@admin_required
def update_producto(id):
    existing = query("SELECT * FROM producto WHERE id_producto = ?", [id], one=True)
    if not existing:
        return jsonify({'error': 'Producto no encontrado'}), 404
    data = request.get_json() or {}
    execute("""UPDATE producto SET
        nombre=?, descripcion=?, precio_venta=?, precio_compra=?,
        stock_actual=?, stock_minimo=?, fecha_vencimiento=?, lote=?,
        presentacion=?, ubicacion=?, es_controlado=?, id_categoria=?
        WHERE id_producto=?""", [
        data.get('nombre', existing['nombre']),
        data.get('descripcion', existing['descripcion']),
        data.get('precio_venta', existing['precio_venta']),
        data.get('precio_compra', existing['precio_compra']),
        data.get('stock_actual', existing['stock_actual']),
        data.get('stock_minimo', existing['stock_minimo']),
        data.get('fecha_vencimiento', existing['fecha_vencimiento']),
        data.get('lote', existing['lote']),
        data.get('presentacion', existing['presentacion']),
        data.get('ubicacion', existing['ubicacion']),
        1 if data.get('es_controlado') else existing['es_controlado'],
        data.get('id_categoria', existing['id_categoria']),
        id
    ])
    return jsonify({'ok': True})

@app.route('/api/productos/vencimientos', methods=['GET'])
@login_required
def productos_vencimientos():
    rows = query("""SELECT p.*, c.nombre as categoria_nombre,
                    julianday(p.fecha_vencimiento) - julianday('now') as dias_restantes
                    FROM producto p
                    LEFT JOIN categoria c ON p.id_categoria = c.id_categoria
                    WHERE p.fecha_vencimiento IS NOT NULL
                    ORDER BY p.fecha_vencimiento""")
    return jsonify(rows_to_list(rows))

# ---------------------------------------------------------------------------
# Ventas (critical business logic)
# ---------------------------------------------------------------------------

@app.route('/api/ventas', methods=['GET'])
@login_required
def get_ventas():
    sql = """SELECT v.*, u.nombre as usuario_nombre
             FROM venta v
             JOIN usuario u ON v.id_usuario = u.id_usuario
             WHERE 1=1"""
    params = []
    desde = request.args.get('desde', '').strip()
    hasta = request.args.get('hasta', '').strip()
    if desde:
        sql += " AND v.fecha >= ?"
        params.append(desde)
    if hasta:
        sql += " AND v.fecha <= ?"
        params.append(hasta + ' 23:59:59')
    sql += " ORDER BY v.fecha DESC LIMIT 200"
    return jsonify(rows_to_list(query(sql, params)))

@app.route('/api/ventas/<int:id>', methods=['GET'])
@login_required
def get_venta(id):
    venta = query("""SELECT v.*, u.nombre as usuario_nombre
                     FROM venta v
                     JOIN usuario u ON v.id_usuario = u.id_usuario
                     WHERE v.id_venta = ?""", [id], one=True)
    if not venta:
        return jsonify({'error': 'Venta no encontrada'}), 404
    detalles = query("""SELECT dv.*, p.nombre as producto_nombre
                        FROM detalle_venta dv
                        JOIN producto p ON dv.id_producto = p.id_producto
                        WHERE dv.id_venta = ?""", [id])
    result = row_to_dict(venta)
    result['detalles'] = rows_to_list(detalles)
    return jsonify(result)

@app.route('/api/ventas', methods=['POST'])
@login_required
def create_venta():
    data = request.get_json() or {}
    items = data.get('items', [])
    if not items:
        return jsonify({'error': 'Se requiere al menos un producto'}), 400

    tipo_comprobante = data.get('tipo_comprobante', 'CI')
    id_cliente = data.get('id_cliente')

    # ── 1. Validate stock ──
    for item in items:
        prod = query("SELECT * FROM producto WHERE id_producto = ?",
                     [item['id_producto']], one=True)
        if not prod:
            return jsonify({'error': f"Producto ID {item['id_producto']} no encontrado"}), 400
        if prod['stock_actual'] < item['cantidad']:
            return jsonify({'error': f"Stock insuficiente para '{prod['nombre']}': disponible {prod['stock_actual']}, solicitado {item['cantidad']}"}), 400
        item['_producto'] = prod  # cache for later steps

    # ── 2. Calculate totals ──
    total = 0
    for item in items:
        prod = item['_producto']
        precio = item.get('precio_unitario', prod['precio_venta'])
        subtotal = precio * item['cantidad']
        item['precio_unitario'] = precio
        item['subtotal'] = subtotal
        total += subtotal

    # ── 3. Validate controlled substances ──
    for item in items:
        prod = item['_producto']
        if prod['es_controlado']:
            receta = item.get('receta') or data.get('receta')
            if not receta:
                return jsonify({'error': f"Producto controlado '{prod['nombre']}' requiere datos de receta"}), 400
            required_fields = ['nro_receta', 'documento_paciente', 'medico_prescriptor']
            for f in required_fields:
                if not receta.get(f, '').strip():
                    return jsonify({'error': f"Receta: campo '{f}' requerido para '{prod['nombre']}'"}), 400
            item['_receta'] = receta

    # ── 4. Create venta ──
    cur = execute("""INSERT INTO venta (total, tipo_comprobante, id_usuario, id_cliente)
                     VALUES (?, ?, ?, ?)""",
                  [total, tipo_comprobante, g.user_id, id_cliente])
    id_venta = cur.lastrowid

    # ── 5. Create detalle_venta, update stock, create inventario salida ──
    for item in items:
        prod = item['_producto']
        execute("""INSERT INTO detalle_venta (id_venta, id_producto, cantidad, precio_unitario, subtotal)
                   VALUES (?, ?, ?, ?, ?)""",
                [id_venta, prod['id_producto'], item['cantidad'],
                 item['precio_unitario'], item['subtotal']])

        # Decrement stock
        execute("UPDATE producto SET stock_actual = stock_actual - ? WHERE id_producto = ?",
                [item['cantidad'], prod['id_producto']])

        # Inventario salida
        execute("""INSERT INTO inventario (id_producto, tipo_movimiento, cantidad, motivo, id_usuario)
                   VALUES (?, 'salida', ?, ?, ?)""",
                [prod['id_producto'], item['cantidad'], f"Venta #{id_venta}", g.user_id])

        # Controlled substance record
        if prod['es_controlado']:
            receta = item.get('_receta', {})
            execute("""INSERT INTO sustancia_controlada
                       (id_venta, id_producto, nro_receta, documento_paciente, medico_prescriptor)
                       VALUES (?, ?, ?, ?, ?)""",
                    [id_venta, prod['id_producto'],
                     receta['nro_receta'], receta['documento_paciente'],
                     receta['medico_prescriptor']])

    # ── 6. Check expiry alerts (≤30 days) ──
    today = date.today()
    cutoff = today + timedelta(days=30)
    for item in items:
        prod = item['_producto']
        if prod['fecha_vencimiento']:
            try:
                venc = datetime.strptime(prod['fecha_vencimiento'], '%Y-%m-%d').date()
            except (ValueError, TypeError):
                continue
            dias = (venc - today).days
            if 0 <= dias <= 30:
                existing = query(
                    "SELECT * FROM alerta_vencimiento WHERE id_producto = ? AND estado = 'pendiente' AND fecha_vencimiento = ?",
                    [prod['id_producto'], prod['fecha_vencimiento']], one=True)
                if not existing:
                    execute("""INSERT INTO alerta_vencimiento
                               (id_producto, fecha_vencimiento, dias_restantes)
                               VALUES (?, ?, ?)""",
                            [prod['id_producto'], prod['fecha_vencimiento'], dias])

    return jsonify({'id_venta': id_venta, 'total': total}), 201

# ---------------------------------------------------------------------------
# Compras
# ---------------------------------------------------------------------------

@app.route('/api/compras', methods=['GET'])
@login_required
def get_compras():
    sql = """SELECT c.*, u.nombre as usuario_nombre, p.nombre as proveedor_nombre
             FROM compra c
             JOIN usuario u ON c.id_usuario = u.id_usuario
             JOIN proveedor p ON c.id_proveedor = p.id_proveedor
             ORDER BY c.fecha DESC LIMIT 200"""
    return jsonify(rows_to_list(query(sql)))

@app.route('/api/compras', methods=['POST'])
@login_required
def create_compra():
    data = request.get_json() or {}
    items = data.get('items', [])
    if not items:
        return jsonify({'error': 'Se requiere al menos un producto'}), 400

    id_proveedor = data.get('id_proveedor')
    nro_factura = data.get('nro_factura')
    if not id_proveedor:
        return jsonify({'error': 'Proveedor requerido'}), 400
    prov = query("SELECT * FROM proveedor WHERE id_proveedor = ?", [id_proveedor], one=True)
    if not prov:
        return jsonify({'error': 'Proveedor no encontrado'}), 400

    # Validate products exist
    for item in items:
        prod = query("SELECT * FROM producto WHERE id_producto = ?",
                     [item['id_producto']], one=True)
        if not prod:
            return jsonify({'error': f"Producto ID {item['id_producto']} no encontrado"}), 400
        item['_producto'] = prod

    # Calculate totals
    total = 0
    for item in items:
        precio = item.get('precio_unitario', item['_producto']['precio_compra'] or 0)
        subtotal = precio * item['cantidad']
        item['precio_unitario'] = precio
        item['subtotal'] = subtotal
        total += subtotal

    # Create compra
    cur = execute("""INSERT INTO compra (total, nro_factura, id_proveedor, id_usuario)
                     VALUES (?, ?, ?, ?)""",
                  [total, nro_factura, id_proveedor, g.user_id])
    id_compra = cur.lastrowid

    # Details + stock increment + inventario entrada
    for item in items:
        prod = item['_producto']
        execute("""INSERT INTO detalle_compra (id_compra, id_producto, cantidad, precio_unitario, subtotal)
                   VALUES (?, ?, ?, ?, ?)""",
                [id_compra, prod['id_producto'], item['cantidad'],
                 item['precio_unitario'], item['subtotal']])

        execute("UPDATE producto SET stock_actual = stock_actual + ? WHERE id_producto = ?",
                [item['cantidad'], prod['id_producto']])

        execute("""INSERT INTO inventario (id_producto, tipo_movimiento, cantidad, motivo, id_usuario)
                   VALUES (?, 'entrada', ?, ?, ?)""",
                [prod['id_producto'], item['cantidad'], f"Compra #{id_compra}", g.user_id])

    return jsonify({'id_compra': id_compra, 'total': total}), 201

# ---------------------------------------------------------------------------
# Inventario
# ---------------------------------------------------------------------------

@app.route('/api/inventario', methods=['GET'])
@login_required
def get_inventario():
    sql = """SELECT i.*, p.nombre as producto_nombre, u.nombre as usuario_nombre
             FROM inventario i
             JOIN producto p ON i.id_producto = p.id_producto
             JOIN usuario u ON i.id_usuario = u.id_usuario
             ORDER BY i.fecha DESC LIMIT 500"""
    return jsonify(rows_to_list(query(sql)))

@app.route('/api/inventario/producto/<int:id>', methods=['GET'])
@login_required
def get_inventario_producto(id):
    rows = query("""SELECT i.*, p.nombre as producto_nombre
                    FROM inventario i
                    JOIN producto p ON i.id_producto = p.id_producto
                    WHERE i.id_producto = ?
                    ORDER BY i.fecha DESC""", [id])
    return jsonify(rows_to_list(rows))

@app.route('/api/inventario/ajuste', methods=['POST'])
@admin_required
def ajuste_inventario():
    data = request.get_json() or {}
    id_producto = data.get('id_producto')
    cantidad = data.get('cantidad', 0)
    motivo = data.get('motivo', 'Ajuste manual')
    if not id_producto or cantidad == 0:
        return jsonify({'error': 'id_producto y cantidad (no cero) requeridos'}), 400

    prod = query("SELECT * FROM producto WHERE id_producto = ?", [id_producto], one=True)
    if not prod:
        return jsonify({'error': 'Producto no encontrado'}), 404

    execute("UPDATE producto SET stock_actual = stock_actual + ? WHERE id_producto = ?",
            [cantidad, id_producto])
    execute("""INSERT INTO inventario (id_producto, tipo_movimiento, cantidad, motivo, id_usuario)
               VALUES (?, 'ajuste', ?, ?, ?)""",
            [id_producto, cantidad, motivo, g.user_id])

    return jsonify({'ok': True})

# ---------------------------------------------------------------------------
# Dashboard
# ---------------------------------------------------------------------------

@app.route('/api/dashboard/kpis', methods=['GET'])
@login_required
def dashboard_kpis():
    today = date.today().isoformat()

    total_productos = query("SELECT COUNT(*) as n FROM producto", one=True)['n']
    bajo_stock = query("SELECT COUNT(*) as n FROM producto WHERE stock_actual <= stock_minimo", one=True)['n']
    vencidos = query("SELECT COUNT(*) as n FROM producto WHERE fecha_vencimiento IS NOT NULL AND fecha_vencimiento < date('now')", one=True)['n']
    por_vencer = query("SELECT COUNT(*) as n FROM producto WHERE fecha_vencimiento IS NOT NULL AND fecha_vencimiento BETWEEN date('now') AND date('now', '+30 days')", one=True)['n']

    ventas_hoy = query("SELECT COUNT(*) as n, COALESCE(SUM(total), 0) as monto FROM venta WHERE date(fecha) = ?", [today], one=True)

    compras_mes = query("SELECT COUNT(*) as n FROM compra WHERE strftime('%Y-%m', fecha) = strftime('%Y-%m', 'now')", one=True)['n']

    top_10 = query("""SELECT p.nombre, SUM(dv.cantidad) as total_vendido
                      FROM detalle_venta dv
                      JOIN producto p ON dv.id_producto = p.id_producto
                      JOIN venta v ON dv.id_venta = v.id_venta
                      WHERE v.fecha >= datetime('now', '-30 days')
                      GROUP BY dv.id_producto
                      ORDER BY total_vendido DESC LIMIT 10""")

    return jsonify({
        'total_productos': total_productos,
        'productos_bajo_stock': bajo_stock,
        'productos_vencidos': vencidos,
        'productos_por_vencer_30dias': por_vencer,
        'ventas_hoy': ventas_hoy['n'],
        'ventas_hoy_monto': ventas_hoy['monto'],
        'compras_mes': compras_mes,
        'top_10_vendidos': rows_to_list(top_10)
    })

# ---------------------------------------------------------------------------
# Reportes
# ---------------------------------------------------------------------------

@app.route('/api/reportes/ventas', methods=['GET'])
@login_required
def reportes_ventas():
    desde = request.args.get('desde', '').strip()
    hasta = request.args.get('hasta', '').strip()
    sql = """SELECT v.*, u.nombre as usuario_nombre
             FROM venta v
             JOIN usuario u ON v.id_usuario = u.id_usuario
             WHERE 1=1"""
    params = []
    if desde:
        sql += " AND v.fecha >= ?"
        params.append(desde)
    if hasta:
        sql += " AND v.fecha <= ?"
        params.append(hasta + ' 23:59:59')
    sql += " ORDER BY v.fecha DESC"
    rows = query(sql, params)
    # Enrich with detalles
    result = []
    for v in rows:
        venta_dict = dict(v)
        detalles = query("""SELECT dv.*, p.nombre as producto_nombre
                            FROM detalle_venta dv
                            JOIN producto p ON dv.id_producto = p.id_producto
                            WHERE dv.id_venta = ?""", [v['id_venta']])
        venta_dict['detalles'] = rows_to_list(detalles)
        result.append(venta_dict)
    return jsonify(result)

@app.route('/api/reportes/stock-minimo', methods=['GET'])
@login_required
def reportes_stock_minimo():
    rows = query("""SELECT p.*, c.nombre as categoria_nombre
                    FROM producto p
                    LEFT JOIN categoria c ON p.id_categoria = c.id_categoria
                    WHERE p.stock_actual <= p.stock_minimo
                    ORDER BY (p.stock_minimo - p.stock_actual) DESC""")
    return jsonify(rows_to_list(rows))

# ---------------------------------------------------------------------------
# Usuarios
# ---------------------------------------------------------------------------

@app.route('/api/usuarios', methods=['GET'])
@admin_required
def get_usuarios():
    rows = query("SELECT id_usuario, nombre, rol, turno, activo FROM usuario ORDER BY nombre")
    return jsonify(rows_to_list(rows))

@app.route('/api/usuarios', methods=['POST'])
@admin_required
def create_usuario():
    data = request.get_json() or {}
    nombre = data.get('nombre', '').strip()
    password = data.get('password', '').strip()
    if not nombre or not password:
        return jsonify({'error': 'Nombre y password requeridos'}), 400
    existing = query("SELECT * FROM usuario WHERE nombre = ?", [nombre], one=True)
    if existing:
        return jsonify({'error': 'Usuario ya existe'}), 409
    cur = execute("""INSERT INTO usuario (nombre, rol, turno, password_hash)
                     VALUES (?, ?, ?, ?)""",
                  [nombre, data.get('rol', 'farmaceutico'),
                   data.get('turno', ''), hash_password(password)])
    return jsonify({'id_usuario': cur.lastrowid, 'nombre': nombre}), 201

# ---------------------------------------------------------------------------
# Clientes y Proveedores (read-only for farmaceuticos)
# ---------------------------------------------------------------------------

@app.route('/api/clientes', methods=['GET'])
@login_required
def get_clientes():
    rows = query("SELECT * FROM cliente ORDER BY nombre")
    return jsonify(rows_to_list(rows))

@app.route('/api/proveedores', methods=['GET'])
@login_required
def get_proveedores():
    rows = query("SELECT * FROM proveedor ORDER BY nombre")
    return jsonify(rows_to_list(rows))

# ---------------------------------------------------------------------------
# Static frontend (dev mode)
# ---------------------------------------------------------------------------

import os as _os
FRONTEND_DIR = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', 'frontend')

@app.route('/')
def serve_index():
    return send_from_directory(FRONTEND_DIR, 'index.html')

@app.route('/<path:path>')
def serve_static(path):
    file_path = _os.path.join(FRONTEND_DIR, path)
    if _os.path.isfile(file_path):
        return send_from_directory(FRONTEND_DIR, path)
    return jsonify({'error': 'Not found'}), 404

# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

if __name__ == '__main__':
    import os
    if not os.path.exists(DB_PATH):
        init_db()
        # Bootstrap: create admin user if no users exist
        with app.app_context():
            count = query("SELECT COUNT(*) as n FROM usuario", one=True)
            if count and count['n'] == 0:
                pw = hash_password('farmacia123')
                execute("INSERT INTO usuario (nombre, rol, turno, activo, password_hash) VALUES (?,?,?,?,?)",
                        ['Admin Principal', 'administrador', 'completo', 1, pw])
                execute("INSERT INTO usuario (nombre, rol, turno, activo, password_hash) VALUES (?,?,?,?,?)",
                        ['Laura Farmaceutica', 'farmaceutico', 'mañana', 1, pw])
                get_db().commit()
    app.run(debug=True, port=5000)
