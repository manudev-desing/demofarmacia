# MoSCoW Prioritization - Product Backlog

> **Project:** Pharmacy Management System (Academic)
> **Duration:** 3 sprints
> **Context:** MoSCoW framework. Must Have = 30-40% of total backlog.

---

## Must Have (core system, fails without these)

System cannot function. No workaround. These ship first.

| Story | Rationale |
|-------|-----------|
| Login / Authentication | Access control foundation. Every other feature requires identity. |
| Registrar Venta (Record Sale) | Core pharmacy operation. Primary source of truth for transactions. |
| Consultar Medicamento (Search Medication) | Needed during sales. Cashier cannot complete a sale without looking up drugs. |
| Gestionar Inventario (Manage Inventory) | All stock operations depend on inventory state. |
| Generar Alerta de Vencimiento (Expiry Alert) | Prevents dispensing expired medication. Legal + safety critical. |
| Dashboard with Basic KPIs | Gives management visibility into daily operations. |
| Registrar Entrada de Productos (Record Product Intake) | Feeds inventory. Without intake, stock goes to zero. |

## Should Have (important, deferrable)

Product works without these. Adds quality, control, or efficiency.

| Story | Rationale |
|-------|-----------|
| Generar Reporte de Stock Mínimo (Low Stock Report) | Prevents stockouts. Manual review of shelves works as fallback. |
| Generar Reporte de Ventas (Sales Report) | Business decisions need data. Can export raw data manually in a pinch. |
| Gestionar Compras (Manage Purchases) | Procurement workflow. Purchase orders can be done outside system initially. |
| Gestionar Usuarios (Manage Users) | Role management. Admin can edit DB directly for 3 sprints. |
| Product Catalog Management | Centralized drug info. Pharmacist manual entry acceptable short term. |
| Provider Management | Supplier directory. Paper records work for this scope. |

## Could Have (desirable, if time allows)

Would be nice. Zero impact on core operations if missing.

| Story | Rationale |
|-------|-----------|
| Registrar Sustancia Controlada (Controlled Substance Log) | Legal compliance. Manual logbook acceptable for academic project. |
| Client Management | CRM feature. Pharmacy already works without patient records. |
| Category Management UI | Taxonomy admin. Categories can be seeded via DB migration. |
| Advanced Reports / Filters | Nice-to-have analytics. Basic dashboard covers MVP needs. |
| Data Export (CSV/Excel) | Convenience. Copy-paste from browser works. |

## Won't Have (explicitly out of scope)

Not building this semester. Recognized as valuable but deferred.

| Story | Rationale |
|-------|-----------|
| Facturacion Electronica (Electronic Invoicing) | Requires external tax authority API integration. Scope too large. |
| Barcode Scanner Support | Hardware dependency. Not available in classroom environment. |
| Mobile App | Native mobile out of scope. Web responsive if time permits. |
| Multi-branch Support | Single pharmacy only. No multi-site requirements. |
| Advanced Analytics / ML Predictions | Predictive models not part of course objectives. |

---

## Summary

| Category | Count | % of Backlog |
|----------|-------|--------------|
| Must Have | 7 | ~37% |
| Should Have | 6 | ~32% |
| Could Have | 5 | ~26% |
| Won't Have | 5 | Replaced by items above in backlog |

**Total active scope (Must + Should):** ~69% of backlog.
**MVP cut line:** After all Must Have items ship, sprint 2 begins Should Have items.
**Drop dead:** If sprint 3 pressure hits, cut Could Have items first.

---

## Prioritization Decision Log

| Decision | Rationale |
|----------|-----------|
| Why is Gestionar Usuarios "Should Have" not "Must Have"? | Admin can manage users via direct DB access for the project duration. Not a daily dependency. |
| Why is Sustancia Controlada "Could Have" not "Should Have"? | Academic project. Physical logbook satisfies legal requirement. |
| Why is Facturacion Electronica "Won't Have"? | External API integration with SUNAT/Hacienda is a full sprint by itself. Not viable. |

---

*Last updated: 2026-06-19*
