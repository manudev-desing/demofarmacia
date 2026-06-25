-- Farmacia - Seed Data
-- Demo data for testing and presentation
-- Run: sqlite3 farmacia.db < seed.sql

-- Users (password: "farmacia123" for all)
INSERT INTO usuario (nombre, rol, turno, activo, password_hash) VALUES
('Admin Principal', 'administrador', 'completo', 1, 'a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3'),
('Laura Farmaceutica', 'farmaceutico', 'mañana', 1, 'a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3'),
('Carlos Farmaceutico', 'farmaceutico', 'tarde', 1, 'a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3'),
('Mario Auxiliar', 'auxiliar', 'mañana', 1, 'a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3');

-- Categories
INSERT INTO categoria (nombre, descripcion) VALUES
('Analgésicos', 'Medicamentos para el alivio del dolor'),
('Antibióticos', 'Medicamentos para infecciones bacterianas'),
('Antihipertensivos', 'Medicamentos para presión arterial'),
('Antiinflamatorios', 'Medicamentos para reducir inflamación'),
('Vitaminas', 'Suplementos vitamínicos y minerales');

-- Providers
INSERT INTO proveedor (nombre, contacto, telefono, direccion) VALUES
('Droguería Boliviana S.A.', 'Juan Mercado', '3-3425678', 'Av. Cañoto 456, Santa Cruz'),
('Farmacéutica Santa Cruz', 'María Rojas', '3-5512345', 'Calle Libertad 890, Santa Cruz'),
('Importadora Médica Ltda.', 'Pedro Soliz', '3-6678901', 'Av. Banzer 234, Santa Cruz');

-- Clients
INSERT INTO cliente (nombre, documento, telefono) VALUES
('Ana García', '7845123', '75501234'),
('Roberto Méndez', '6321456', '76001234'),
('Patricia Vargas', '4589632', '78901234');

-- Products (mix of normal, low-stock, near-expiry, and controlled)
INSERT INTO producto (nombre, descripcion, precio_venta, precio_compra, stock_actual, stock_minimo, fecha_vencimiento, lote, presentacion, ubicacion, es_controlado, id_categoria) VALUES
('Paracetamol 500mg', 'Analgésico y antipirético', 8.50, 5.20, 45, 10, '2027-12-31', 'L-PAR-2025001', 'Caja x 20 tabletas', 'Estante A-1', 0, 1),
('Ibuprofeno 400mg', 'Antiinflamatorio no esteroideo', 12.00, 7.50, 30, 10, '2027-06-15', 'L-IBU-2025001', 'Caja x 10 tabletas', 'Estante A-2', 0, 1),
('Amoxicilina 500mg', 'Antibiótico de amplio espectro', 25.00, 18.00, 4, 10, '2026-09-01', 'L-AMX-2025003', 'Caja x 14 cápsulas', 'Estante B-1', 0, 2),
('Azitromicina 500mg', 'Antibiótico macrólido', 35.00, 25.00, 8, 5, '2026-08-20', 'L-AZI-2025001', 'Caja x 3 tabletas', 'Estante B-2', 0, 2),
('Enalapril 10mg', 'Antihipertensivo IECA', 18.00, 12.00, 3, 10, '2027-03-10', 'L-ENA-2025002', 'Caja x 30 tabletas', 'Estante C-1', 0, 3),
('Losartán 50mg', 'Antihipertensivo ARA II', 22.00, 15.00, 12, 10, '2027-05-20', 'L-LOS-2025001', 'Caja x 30 tabletas', 'Estante C-2', 0, 3),
('Diclofenac 50mg', 'Antiinflamatorio', 10.00, 6.00, 25, 10, '2026-12-15', 'L-DIC-2025004', 'Caja x 20 tabletas', 'Estante D-1', 0, 4),
('Dexametasona 4mg', 'Corticoide antiinflamatorio', 15.00, 9.00, 6, 5, '2026-07-30', 'L-DEX-2025001', 'Caja x 10 tabletas', 'Estante D-2', 0, 4),
('Vitamina C 1000mg', 'Suplemento vitamínico', 20.00, 12.00, 40, 15, '2028-01-15', 'L-VTC-2025001', 'Frasco x 30 tabletas efervescentes', 'Estante E-1', 0, 5),
('Complejo B', 'Suplemento multivitamínico', 28.00, 18.00, 20, 10, '2027-08-01', 'L-CJB-2025002', 'Frasco x 60 cápsulas', 'Estante E-2', 0, 5),
('Tramadol 50mg', 'Analgésico opioide - CONTROLADO', 45.00, 30.00, 15, 5, '2026-11-01', 'L-TRM-2025005', 'Caja x 10 tabletas', 'Estante F-1', 1, 1),
('Ceftriaxona 1g', 'Antibiótico inyectable', 55.00, 38.00, 2, 5, '2026-06-25', 'L-CEF-2025002', 'Frasco ampolla', 'Refrigerador R-1', 0, 2),
('Omeprazol 20mg', 'Protector gástrico', 15.00, 9.00, 18, 10, '2027-04-20', 'L-OME-2025006', 'Caja x 14 cápsulas', 'Estante G-1', 0, 1),
('Clonazepam 2mg', 'Ansiolítico - CONTROLADO', 32.00, 20.00, 7, 5, '2026-07-01', 'L-CLO-2025003', 'Caja x 30 tabletas', 'Estante F-2', 1, 1),
('Metformina 850mg', 'Antidiabético', 16.00, 10.00, 22, 10, '2027-09-15', 'L-MET-2025001', 'Caja x 30 tabletas', 'Estante C-3', 0, 3),
('Dipirona 500mg', 'Analgésico y antipirético', 6.00, 3.50, 0, 10, '2027-01-01', 'L-DIP-2025001', 'Caja x 10 comprimidos', 'Estante A-3', 0, 1),
('Aspirina 100mg', 'Antiagregante plaquetario', 9.50, 5.50, 50, 15, '2026-06-22', 'L-ASP-2025002', 'Caja x 30 comprimidos', 'Estante A-4', 0, 1);

-- Sales
INSERT INTO venta (fecha, total, tipo_comprobante, id_usuario, id_cliente) VALUES
('2026-06-19 09:15:00', 52.00, 'CI', 2, NULL),
('2026-06-19 11:30:00', 85.00, 'CI', 2, 1),
('2026-06-19 14:45:00', 120.00, 'CI', 3, NULL),
('2026-06-18 10:00:00', 36.00, 'CI', 2, NULL),
('2026-06-18 16:20:00', 68.50, 'CI', 3, 2);

-- Sale details
INSERT INTO detalle_venta (id_venta, id_producto, cantidad, precio_unitario, subtotal) VALUES
(1, 1, 4, 8.50, 34.00),
(1, 7, 1, 10.00, 10.00),
(1, 16, 2, 6.00, 12.00),
(2, 5, 3, 18.00, 54.00),
(2, 11, 1, 45.00, 45.00),
(2, 9, 2, 20.00, 40.00),
(3, 3, 1, 25.00, 25.00),
(3, 6, 2, 22.00, 44.00),
(3, 8, 1, 15.00, 15.00),
(3, 13, 1, 15.00, 15.00),
(3, 15, 1, 16.00, 16.00),
(4, 1, 2, 8.50, 17.00),
(4, 16, 1, 6.00, 6.00),
(4, 17, 1, 9.50, 9.50),
(5, 7, 1, 10.00, 10.00),
(5, 9, 1, 20.00, 20.00),
(5, 12, 1, 55.00, 55.00);

-- Purchases (for inventory entries)
INSERT INTO compra (fecha, total, nro_factura, id_proveedor, id_usuario) VALUES
('2026-06-18 08:00:00', 1500.00, 'FAC-001234', 1, 1),
('2026-06-15 09:30:00', 850.00, 'FAC-004567', 2, 1);

-- Purchase details
INSERT INTO detalle_compra (id_compra, id_producto, cantidad, precio_unitario, subtotal) VALUES
(1, 1, 50, 5.20, 260.00),
(1, 3, 30, 18.00, 540.00),
(1, 7, 20, 6.00, 120.00),
(1, 9, 15, 12.00, 180.00),
(1, 17, 60, 5.50, 330.00),
(2, 2, 20, 7.50, 150.00),
(2, 5, 10, 12.00, 120.00),
(2, 6, 15, 15.00, 225.00),
(2, 13, 25, 9.00, 225.00);

-- Inventory movements (sales = salida, purchases = entrada)
INSERT INTO inventario (id_producto, tipo_movimiento, cantidad, fecha, motivo, id_usuario) VALUES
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
(7, 'salida', 1, '2026-06-19 11:30:00', 'Venta #2', 2),
(3, 'salida', 1, '2026-06-19 14:45:00', 'Venta #3', 3),
(6, 'salida', 2, '2026-06-19 14:45:00', 'Venta #3', 3),
(1, 'salida', 2, '2026-06-18 10:00:00', 'Venta #4', 2),
(7, 'salida', 1, '2026-06-18 16:20:00', 'Venta #5', 3),
(9, 'salida', 1, '2026-06-18 16:20:00', 'Venta #5', 3),
(12, 'salida', 1, '2026-06-18 16:20:00', 'Venta #5', 3),
(2, 'ajuste', -2, '2026-06-17 12:00:00', 'Conteo físico detectó diferencia', 1);

-- Expiry alerts (auto-generated entries for near-expiry products)
INSERT INTO alerta_vencimiento (id_producto, fecha_vencimiento, dias_restantes, estado) VALUES
(12, '2026-06-25', 6, 'pendiente'),
(17, '2026-06-22', 3, 'pendiente'),
(14, '2026-07-01', 12, 'pendiente'),
(8, '2026-07-30', 41, 'pendiente');

-- Controlled substances records
INSERT INTO sustancia_controlada (id_venta, id_producto, nro_receta, documento_paciente, medico_prescriptor) VALUES
(2, 11, 'REC-2026-0042', '7845123', 'Dr. Ricardo Antelo Mérida'),
(3, 14, 'REC-2026-0089', '4589632', 'Dra. Carmen Flores Vaca');
