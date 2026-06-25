-- Farmacia - Database Schema
-- Generated: 2026-06-19
-- SQLite 3

PRAGMA foreign_keys = ON;

-- ============================================================
-- 1. categoria
-- ============================================================
CREATE TABLE categoria (
    id_categoria INTEGER PRIMARY KEY,
    nombre       TEXT NOT NULL UNIQUE,
    descripcion  TEXT
);

-- ============================================================
-- 2. producto
-- ============================================================
CREATE TABLE producto (
    id_producto       INTEGER PRIMARY KEY,
    nombre            TEXT    NOT NULL UNIQUE,
    descripcion       TEXT,
    precio_venta      REAL    NOT NULL CHECK (precio_venta > 0),
    precio_compra     REAL    CHECK (precio_compra > 0),
    stock_actual      INTEGER DEFAULT 0 CHECK (stock_actual >= 0),
    stock_minimo      INTEGER DEFAULT 5 CHECK (stock_minimo >= 0),
    fecha_vencimiento DATE,
    lote              TEXT,
    presentacion      TEXT,
    ubicacion         TEXT,
    es_controlado     INTEGER DEFAULT 0 CHECK (es_controlado IN (0, 1)),
    id_categoria      INTEGER,
    FOREIGN KEY (id_categoria) REFERENCES categoria(id_categoria)
);

-- ============================================================
-- 3. usuario
-- ============================================================
CREATE TABLE usuario (
    id_usuario    INTEGER PRIMARY KEY,
    nombre        TEXT    NOT NULL,
    rol           TEXT    NOT NULL CHECK (rol IN ('administrador', 'farmaceutico', 'auxiliar')),
    turno         TEXT    CHECK (turno IN ('mañana', 'tarde', 'completo')),
    activo        INTEGER DEFAULT 1 CHECK (activo IN (0, 1)),
    password_hash TEXT    NOT NULL
);

-- ============================================================
-- 4. cliente
-- ============================================================
CREATE TABLE cliente (
    id_cliente INTEGER PRIMARY KEY,
    nombre     TEXT    NOT NULL,
    documento  TEXT UNIQUE,
    telefono   TEXT
);

-- ============================================================
-- 5. proveedor
-- ============================================================
CREATE TABLE proveedor (
    id_proveedor INTEGER PRIMARY KEY,
    nombre       TEXT    NOT NULL UNIQUE,
    contacto     TEXT,
    telefono     TEXT,
    direccion    TEXT
);

-- ============================================================
-- 6. venta
-- ============================================================
CREATE TABLE venta (
    id_venta         INTEGER PRIMARY KEY,
    fecha            DATETIME DEFAULT CURRENT_TIMESTAMP,
    total            REAL    CHECK (total > 0),
    tipo_comprobante TEXT    DEFAULT 'CI' CHECK (tipo_comprobante IN ('CI', 'factura', 'nota')),
    id_usuario       INTEGER NOT NULL,
    id_cliente       INTEGER,
    FOREIGN KEY (id_usuario) REFERENCES usuario(id_usuario),
    FOREIGN KEY (id_cliente) REFERENCES cliente(id_cliente)
);

-- ============================================================
-- 7. detalle_venta
-- ============================================================
CREATE TABLE detalle_venta (
    id_detalle_venta INTEGER PRIMARY KEY,
    id_venta         INTEGER NOT NULL,
    id_producto      INTEGER NOT NULL,
    cantidad         INTEGER NOT NULL CHECK (cantidad > 0),
    precio_unitario  REAL    NOT NULL CHECK (precio_unitario > 0),
    subtotal         REAL    CHECK (subtotal >= 0),
    FOREIGN KEY (id_venta)    REFERENCES venta(id_venta)       ON DELETE CASCADE,
    FOREIGN KEY (id_producto) REFERENCES producto(id_producto)
);

-- ============================================================
-- 8. compra
-- ============================================================
CREATE TABLE compra (
    id_compra    INTEGER PRIMARY KEY,
    fecha        DATETIME DEFAULT CURRENT_TIMESTAMP,
    total        REAL    CHECK (total > 0),
    nro_factura  TEXT    UNIQUE,
    id_proveedor INTEGER NOT NULL,
    id_usuario   INTEGER NOT NULL,
    FOREIGN KEY (id_proveedor) REFERENCES proveedor(id_proveedor),
    FOREIGN KEY (id_usuario)   REFERENCES usuario(id_usuario)
);

-- ============================================================
-- 9. detalle_compra
-- ============================================================
CREATE TABLE detalle_compra (
    id_detalle_compra INTEGER PRIMARY KEY,
    id_compra         INTEGER NOT NULL,
    id_producto       INTEGER NOT NULL,
    cantidad          INTEGER NOT NULL CHECK (cantidad > 0),
    precio_unitario   REAL    NOT NULL CHECK (precio_unitario > 0),
    subtotal          REAL    CHECK (subtotal >= 0),
    FOREIGN KEY (id_compra)   REFERENCES compra(id_compra)       ON DELETE CASCADE,
    FOREIGN KEY (id_producto) REFERENCES producto(id_producto)
);

-- ============================================================
-- 10. inventario
-- ============================================================
CREATE TABLE inventario (
    id_movimiento  INTEGER PRIMARY KEY,
    id_producto    INTEGER NOT NULL,
    tipo_movimiento TEXT   NOT NULL CHECK (tipo_movimiento IN ('entrada', 'salida', 'ajuste', 'baja')),
    cantidad       INTEGER NOT NULL,
    fecha          DATETIME DEFAULT CURRENT_TIMESTAMP,
    motivo         TEXT,
    id_usuario     INTEGER NOT NULL,
    FOREIGN KEY (id_producto) REFERENCES producto(id_producto),
    FOREIGN KEY (id_usuario)  REFERENCES usuario(id_usuario)
);

-- ============================================================
-- 11. alerta_vencimiento
-- ============================================================
CREATE TABLE alerta_vencimiento (
    id_alerta         INTEGER PRIMARY KEY,
    id_producto       INTEGER NOT NULL,
    fecha_vencimiento DATE    NOT NULL,
    dias_restantes    INTEGER,
    estado            TEXT    DEFAULT 'pendiente' CHECK (estado IN ('pendiente', 'atendida')),
    fecha_generacion  DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (id_producto) REFERENCES producto(id_producto)
);

-- ============================================================
-- 12. sustancia_controlada
-- ============================================================
CREATE TABLE sustancia_controlada (
    id_registro         INTEGER PRIMARY KEY,
    id_venta            INTEGER NOT NULL,
    id_producto         INTEGER NOT NULL,
    nro_receta          TEXT    NOT NULL,
    documento_paciente  TEXT    NOT NULL,
    medico_prescriptor  TEXT    NOT NULL,
    fecha_dispensacion  DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (id_venta)    REFERENCES venta(id_venta),
    FOREIGN KEY (id_producto) REFERENCES producto(id_producto)
);

-- ============================================================
-- Indexes
-- ============================================================
CREATE INDEX idx_producto_nombre        ON producto (nombre);
CREATE INDEX idx_venta_fecha            ON venta (fecha);
CREATE INDEX idx_alerta_vencimiento_estado ON alerta_vencimiento (estado);
