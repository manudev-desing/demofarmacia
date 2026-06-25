"""Seed database using app's hashing function. Enhanced for Actividad 5 rubric."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))

from app import app, get_db, init_db, hash_password, SECRET_KEY as _orig_secret

def seed():
    init_db()  # ponytail: ensure schema exists before seeding
    with app.app_context():
        db = get_db()
        
        # Users (password: farmacia123)
        pw = hash_password('farmacia123')
        db.execute("INSERT INTO usuario (nombre, rol, turno, activo, password_hash) VALUES (?,?,?,?,?)",
                   ['Admin Principal', 'administrador', 'completo', 1, pw])
        db.execute("INSERT INTO usuario (nombre, rol, turno, activo, password_hash) VALUES (?,?,?,?,?)",
                   ['Laura Farmaceutica', 'farmaceutico', 'mañana', 1, pw])
        db.execute("INSERT INTO usuario (nombre, rol, turno, activo, password_hash) VALUES (?,?,?,?,?)",
                   ['Carlos Farmaceutico', 'farmaceutico', 'tarde', 1, pw])
        db.execute("INSERT INTO usuario (nombre, rol, turno, activo, password_hash) VALUES (?,?,?,?,?)",
                   ['Mario Auxiliar', 'auxiliar', 'mañana', 1, pw])
        
        # Categories
        cats = [
            ('Analgésicos', 'Medicamentos para el alivio del dolor'),
            ('Antibióticos', 'Medicamentos para infecciones bacterianas'),
            ('Antihipertensivos', 'Medicamentos para presión arterial'),
            ('Antiinflamatorios', 'Medicamentos para reducir inflamación'),
            ('Vitaminas', 'Suplementos vitamínicos y minerales'),
        ]
        db.executemany("INSERT INTO categoria (nombre, descripcion) VALUES (?,?)", cats)
        
        # Providers
        provs = [
            ('Droguería Boliviana S.A.', 'Juan Mercado', '3-3425678', 'Av. Cañoto 456, Santa Cruz'),
            ('Farmacéutica Santa Cruz', 'María Rojas', '3-5512345', 'Calle Libertad 890, Santa Cruz'),
            ('Importadora Médica Ltda.', 'Pedro Soliz', '3-6678901', 'Av. Banzer 234, Santa Cruz'),
        ]
        db.executemany("INSERT INTO proveedor (nombre, contacto, telefono, direccion) VALUES (?,?,?,?)", provs)
        
        # Clients
        clients = [
            ('Ana García', '7845123', '75501234'),
            ('Roberto Méndez', '6321456', '76001234'),
            ('Patricia Vargas', '4589632', '78901234'),
        ]
        db.executemany("INSERT INTO cliente (nombre, documento, telefono) VALUES (?,?,?)", clients)
        
        # Products (17 LATAM products with realistic pharmacy data)
        products = [
            ('Paracetamol 500mg', 'Analgésico y antipirético', 8.50, 5.20, 45, 10, '2027-12-31', 'L-PAR-001', 'Caja x 20 tabletas', 'Estante A-1', 0, 1),
            ('Ibuprofeno 400mg', 'Antiinflamatorio no esteroideo', 12.00, 7.50, 30, 10, '2027-06-15', 'L-IBU-001', 'Caja x 10 tabletas', 'Estante A-2', 0, 1),
            ('Amoxicilina 500mg', 'Antibiótico de amplio espectro', 25.00, 18.00, 4, 10, '2026-09-01', 'L-AMX-001', 'Caja x 14 cápsulas', 'Estante B-1', 0, 2),
            ('Azitromicina 500mg', 'Antibiótico macrólido', 35.00, 25.00, 8, 5, '2026-08-20', 'L-AZI-001', 'Caja x 3 tabletas', 'Estante B-2', 0, 2),
            ('Enalapril 10mg', 'Antihipertensivo IECA', 18.00, 12.00, 3, 10, '2027-03-10', 'L-ENA-001', 'Caja x 30 tabletas', 'Estante C-1', 0, 3),
            ('Losartán 50mg', 'Antihipertensivo ARA II', 22.00, 15.00, 12, 10, '2027-05-20', 'L-LOS-001', 'Caja x 30 tabletas', 'Estante C-2', 0, 3),
            ('Diclofenac 50mg', 'Antiinflamatorio', 10.00, 6.00, 25, 10, '2026-12-15', 'L-DIC-001', 'Caja x 20 tabletas', 'Estante D-1', 0, 4),
            ('Dexametasona 4mg', 'Corticoide antiinflamatorio', 15.00, 9.00, 6, 5, '2026-07-30', 'L-DEX-001', 'Caja x 10 tabletas', 'Estante D-2', 0, 4),
            ('Vitamina C 1000mg', 'Suplemento vitamínico', 20.00, 12.00, 40, 15, '2028-01-15', 'L-VTC-001', 'Frasco x 30 tabletas efervescentes', 'Estante E-1', 0, 5),
            ('Complejo B', 'Suplemento multivitamínico', 28.00, 18.00, 20, 10, '2027-08-01', 'L-CJB-001', 'Frasco x 60 cápsulas', 'Estante E-2', 0, 5),
            ('Tramadol 50mg', 'Analgésico opioide - CONTROLADO', 45.00, 30.00, 15, 5, '2026-11-01', 'L-TRM-001', 'Caja x 10 tabletas', 'Estante F-1', 1, 1),
            ('Ceftriaxona 1g', 'Antibiótico inyectable', 55.00, 38.00, 2, 5, '2026-06-25', 'L-CEF-001', 'Frasco ampolla', 'Refrigerador R-1', 0, 2),
            ('Omeprazol 20mg', 'Protector gástrico', 15.00, 9.00, 18, 10, '2027-04-20', 'L-OME-001', 'Caja x 14 cápsulas', 'Estante G-1', 0, 1),
            ('Clonazepam 2mg', 'Ansiolítico - CONTROLADO', 32.00, 20.00, 7, 5, '2026-07-01', 'L-CLO-001', 'Caja x 30 tabletas', 'Estante F-2', 1, 1),
            ('Metformina 850mg', 'Antidiabético', 16.00, 10.00, 22, 10, '2027-09-15', 'L-MET-001', 'Caja x 30 tabletas', 'Estante C-3', 0, 3),
            ('Dipirona 500mg', 'Analgésico y antipirético', 6.00, 3.50, 0, 10, '2027-01-01', 'L-DIP-001', 'Caja x 10 comprimidos', 'Estante A-3', 0, 1),
            ('Aspirina 100mg', 'Antiagregante plaquetario', 9.50, 5.50, 50, 15, '2026-06-22', 'L-ASP-001', 'Caja x 30 comprimidos', 'Estante A-4', 0, 1),
        ]
        db.executemany("""INSERT INTO producto (nombre, descripcion, precio_venta, precio_compra,
                       stock_actual, stock_minimo, fecha_vencimiento, lote, presentacion, ubicacion,
                       es_controlado, id_categoria) VALUES (?,?,?,?,?,?,?,?,?,?,?,?)""", products)
        
        # Purchases (compras)
        db.execute("INSERT INTO compra (fecha, total, nro_factura, id_proveedor, id_usuario) VALUES (?,?,?,?,?)",
                   ['2026-06-18 08:00:00', 1500.00, 'FAC-001234', 1, 1])
        db.execute("INSERT INTO compra (fecha, total, nro_factura, id_proveedor, id_usuario) VALUES (?,?,?,?,?)",
                   ['2026-06-15 09:30:00', 850.00, 'FAC-004567', 2, 1])
        
        # Purchase details
        det_compra = [
            (1, 1, 50, 5.20, 260.00), (1, 3, 30, 18.00, 540.00),
            (1, 7, 20, 6.00, 120.00), (1, 9, 15, 12.00, 180.00),
            (1, 17, 60, 5.50, 330.00),
            (2, 2, 20, 7.50, 150.00), (2, 5, 10, 12.00, 120.00),
            (2, 6, 15, 15.00, 225.00), (2, 13, 25, 9.00, 225.00),
        ]
        db.executemany("INSERT INTO detalle_compra (id_compra, id_producto, cantidad, precio_unitario, subtotal) VALUES (?,?,?,?,?)", det_compra)
        
        # Sales (ventas) - 5 ventas con diferentes escenarios
        db.execute("INSERT INTO venta (fecha, total, tipo_comprobante, id_usuario, id_cliente) VALUES (?,?,?,?,?)",
                   ['2026-06-19 09:15:00', 52.00, 'CI', 2, None])
        db.execute("INSERT INTO venta (fecha, total, tipo_comprobante, id_usuario, id_cliente) VALUES (?,?,?,?,?)",
                   ['2026-06-19 11:30:00', 139.00, 'CI', 2, 1])
        db.execute("INSERT INTO venta (fecha, total, tipo_comprobante, id_usuario, id_cliente) VALUES (?,?,?,?,?)",
                   ['2026-06-19 14:45:00', 141.00, 'CI', 3, None])
        db.execute("INSERT INTO venta (fecha, total, tipo_comprobante, id_usuario, id_cliente) VALUES (?,?,?,?,?)",
                   ['2026-06-18 10:00:00', 36.00, 'CI', 2, None])
        db.execute("INSERT INTO venta (fecha, total, tipo_comprobante, id_usuario, id_cliente) VALUES (?,?,?,?,?)",
                   ['2026-06-18 16:20:00', 87.50, 'CI', 3, 2])
        
        # Sale details (17 line items)
        det_venta = [
            (1, 1, 4, 8.50, 34.00), (1, 7, 1, 10.00, 10.00), (1, 16, 2, 6.00, 12.00),
            (2, 5, 3, 18.00, 54.00), (2, 11, 1, 45.00, 45.00), (2, 9, 2, 20.00, 40.00),
            (3, 3, 1, 25.00, 25.00), (3, 6, 2, 22.00, 44.00), (3, 8, 1, 15.00, 15.00),
            (3, 13, 1, 15.00, 15.00), (3, 15, 1, 16.00, 16.00), (4, 1, 2, 8.50, 17.00),
            (4, 16, 1, 6.00, 6.00), (4, 17, 1, 9.50, 9.50),
            (5, 7, 1, 10.00, 10.00), (5, 9, 1, 20.00, 20.00), (5, 12, 1, 55.00, 55.00),
        ]
        db.executemany("INSERT INTO detalle_venta (id_venta, id_producto, cantidad, precio_unitario, subtotal) VALUES (?,?,?,?,?)", det_venta)
        
        # Sustancias controladas (2 registros para Tramadol venta #2 y Clonazepam simulado)
        db.execute("INSERT INTO sustancia_controlada (id_venta, id_producto, nro_receta, documento_paciente, medico_prescriptor) VALUES (?,?,?,?,?)",
                   [2, 11, 'REC-2026-0042', '7845123', 'Dr. Ricardo Antelo Mérida'])
        db.execute("INSERT INTO sustancia_controlada (id_venta, id_producto, nro_receta, documento_paciente, medico_prescriptor) VALUES (?,?,?,?,?)",
                   [3, 14, 'REC-2026-0089', '4589632', 'Dra. Carmen Flores Vaca'])
        
        # Inventory movements (entradas por compras + salidas por ventas + ajustes)
        invs = [
            (1, 'entrada', 50, '2026-06-18 08:00:00', 'Compra FAC-001234', 1),
            (3, 'entrada', 30, '2026-06-18 08:00:00', 'Compra FAC-001234', 1),
            (7, 'entrada', 20, '2026-06-18 08:00:00', 'Compra FAC-001234', 1),
            (9, 'entrada', 15, '2026-06-18 08:00:00', 'Compra FAC-001234', 1),
            (17, 'entrada', 60, '2026-06-18 08:00:00', 'Compra FAC-001234', 1),
            (2, 'entrada', 20, '2026-06-15 09:30:00', 'Compra FAC-004567', 1),
            (5, 'entrada', 10, '2026-06-15 09:30:00', 'Compra FAC-004567', 1),
            (6, 'entrada', 15, '2026-06-15 09:30:00', 'Compra FAC-004567', 1),
            (13, 'entrada', 25, '2026-06-15 09:30:00', 'Compra FAC-004567', 1),
            (1, 'salida', 4, '2026-06-19 09:15:00', 'Venta #1', 2),
            (7, 'salida', 1, '2026-06-19 09:15:00', 'Venta #1', 2),
            (16, 'salida', 2, '2026-06-19 09:15:00', 'Venta #1', 2),
            (5, 'salida', 3, '2026-06-19 11:30:00', 'Venta #2', 2),
            (11, 'salida', 1, '2026-06-19 11:30:00', 'Venta #2', 2),
            (9, 'salida', 2, '2026-06-19 11:30:00', 'Venta #2', 2),
            (3, 'salida', 1, '2026-06-19 14:45:00', 'Venta #3', 3),
            (6, 'salida', 2, '2026-06-19 14:45:00', 'Venta #3', 3),
            (8, 'salida', 1, '2026-06-19 14:45:00', 'Venta #3', 3),
            (13, 'salida', 1, '2026-06-19 14:45:00', 'Venta #3', 3),
            (15, 'salida', 1, '2026-06-19 14:45:00', 'Venta #3', 3),
            (2, 'ajuste', -2, '2026-06-17 12:00:00', 'Conteo físico detectó diferencia', 1),
        ]
        db.executemany("INSERT INTO inventario (id_producto, tipo_movimiento, cantidad, fecha, motivo, id_usuario) VALUES (?,?,?,?,?,?)", invs)
        
        # Expiry alerts
        alerts = [
            (12, '2026-06-25', 6, 'pendiente'),
            (17, '2026-06-22', 3, 'pendiente'),
            (14, '2026-07-01', 12, 'pendiente'),
            (8, '2026-07-30', 41, 'pendiente'),
        ]
        db.executemany("INSERT INTO alerta_vencimiento (id_producto, fecha_vencimiento, dias_restantes, estado) VALUES (?,?,?,?)", alerts)
        
        db.commit()
        
        # Count records for verification
        counts = {}
        for table in ['usuario','categoria','proveedor','cliente','producto','venta',
                       'detalle_venta','compra','detalle_compra','inventario',
                       'alerta_vencimiento','sustancia_controlada']:
            cur = db.execute(f"SELECT COUNT(*) FROM {table}")
            counts[table] = cur.fetchone()[0]
        
        total = sum(counts.values())
        print(f"DB seeded: {counts}")
        print(f"Total records: {total} (50+ required for rubric: {'OK' if total >= 50 else 'FAIL'})")
        print("Login: Admin Principal / farmacia123 (administrador)")
        print("Login: Laura Farmaceutica / farmacia123 (farmaceutico)")
        print("Login: Mario Auxiliar / farmacia123 (auxiliar)")

if __name__ == '__main__':
    seed()
