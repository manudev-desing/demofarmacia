# Sistema de Gestión para Farmacia Integración del Norte

![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-3.x-black?logo=flask)
![SQLite](https://img.shields.io/badge/SQLite-3-blue?logo=sqlite)
![JavaScript](https://img.shields.io/badge/JavaScript-Vanilla-yellow?logo=javascript)

## Descripción del proyecto

Sistema integral de gestión farmacéutica desarrollado para la **Farmacia Integración del Norte**. La aplicación permite administrar inventario, ventas, compras, proveedores, clientes, empleados y reportes mediante una interfaz web moderna.

El backend expone una API REST construida con Flask y SQLite que maneja 12 tablas interrelacionadas y 22 endpoints funcionales. El frontend es una SPA vanilla con dashboard de 8 KPIs, gráficos interactivos (Chart.js), gestión CRUD completa para cada entidad y autenticación con tokens.

Proyecto académico para la materia **Sistemas de Información II** de la Universidad Privada Domingo Savio, desarrollado bajo la metodología ágil Scrum.

## Tecnologías

| Componente | Tecnología |
|------------|-----------|
| Backend | Python 3.13, Flask, flask-cors |
| Base de datos | SQLite |
| Frontend | HTML5, CSS3, JavaScript (vanilla), Chart.js |
| Autenticación | Token-based (SHA-256) |
| Metodología | Scrum |

## Estructura del proyecto

```
Farmacia/
├── backend/
│   ├── app.py              # API REST principal (Flask)
│   ├── schema.sql           # Esquema de base de datos (12 tablas)
│   ├── seed_db.py           # Script de carga de datos iniciales
│   ├── test_app.py          # Tests unitarios con pytest
│   └── requirements.txt     # Dependencias Python
├── frontend/
│   ├── index.html           # SPA principal
│   ├── app.js               # Lógica del frontend (API calls, dashboard, CRUD)
│   └── style.css            # Estilos responsivos
├── Docs/
│   ├── scrum/               # Documentación Scrum (roles, historias, sprints)
│   ├── sections/            # Secciones del informe técnico
│   ├── diagrama_*.png       # Diagramas UML (clases, secuencia, actividad, etc.)
│   └── *.pptx, *.docx       # Presentaciones e informes generados
├── run_dev.bat              # Script de inicio rápido (Windows)
├── .gitignore
└── README.md
```

## Instalación y ejecución

### Requisitos
- Python 3.10 o superior
- pip (gestor de paquetes de Python)
- Navegador web moderno

### Paso 1: Clonar el repositorio

```bash
git clone https://github.com/manudev-desing/demofarmacia.git
cd Farmacia
```

### Paso 2: Instalar dependencias

```bash
pip install -r backend/requirements.txt
```

### Paso 3: Inicializar la base de datos

```bash
cd backend
python seed_db.py
```

Este comando crea `farmacia.db` con las 12 tablas y carga datos de prueba (usuarios, productos, proveedores, etc.).

### Paso 4: Iniciar el servidor

```bash
cd backend
python app.py
```

El servidor se inicia en `http://localhost:5000`.

### Alternativa rápida (Windows)

Ejecutar `run_dev.bat` desde la raíz del proyecto. Este script instala dependencias, inicia el backend y abre el navegador automáticamente.

### Credenciales de prueba

| Rol | Usuario | Contraseña |
|-----|---------|------------|
| Administrador | `Admin Principal` | `farmacia123` |

### Ejecutar tests

```bash
cd backend
pytest test_app.py -v
```

## Funcionalidades principales

- **Dashboard** con 8 KPIs: valor inventario, productos bajo stock, ventas del mes, margen de ganancia, total clientes, total proveedores, productos próximos a vencer y comparativa anual
- **Gestión de productos**: CRUD con control de stock, precios, categorías y fechas de vencimiento
- **Gestión de ventas**: registro de ventas con cálculo automático de totales y actualización de inventario
- **Gestión de compras**: registro de compras a proveedores con entrada automática al stock
- **Gestión de proveedores y clientes**: CRUD completo con información de contacto
- **Gestión de empleados**: registro del personal de la farmacia
- **Reportes**: filtros por fecha, tipo de movimiento y exportación de datos
- **Autenticación**: login/logout con tokens, roles de usuario (admin, empleado)

## Base de datos

El sistema utiliza 12 tablas relacionales en SQLite:

`usuarios`, `roles`, `productos`, `categorias`, `proveedores`, `clientes`, `empleados`, `ventas`, `detalle_ventas`, `compras`, `detalle_compras`, `lotes`

## Equipo

| Nombre | Rol |
|--------|-----|
| Delsy Noelia Cuellar Chung | Product Owner / Frontend |
| Freddy Emmanuel Ponce | Scrum Master / Backend |

## Información académica

**Universidad Privada Domingo Savio**  
Materia: Sistemas de Información II  
Docente: Requena Llorentty Jimmy Nataniel  
Semestre II / 2025

## Licencia

Este proyecto tiene fines exclusivamente académicos. Todos los derechos reservados © 2025.
