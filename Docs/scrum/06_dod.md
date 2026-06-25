# Definition of Done (DoD)

Every user story must satisfy **all** criteria below before marking Done.

---

## Checklist

- [ ] **1. Código versionado en GitHub**
  Commit with descriptive message. Branch merged to `main`.

- [ ] **2. Pruebas unitarias básicas pasando**
  pytest backend. Minimum 3 test cases per endpoint. All green.

- [ ] **3. Código revisado por al menos 1 compañero**
  PR created, reviewed, approved. No self-merge.

- [ ] **4. Funcionalidad demostrada al Product Owner**
  Live demo. PO explicit sign-off.

- [ ] **5. Documentación actualizada**
  API endpoints documented. README updated if behavior changed.

- [ ] **6. Criterios de aceptación cumplidos**
  All acceptance criteria from story verified, pass.

- [ ] **7. Sin errores de linter/formateo**
  Code style consistent. No linter warnings.

- [ ] **8. Datos de prueba coherentes**
  Seed data reflects realistic pharmacy scenarios.

---

## Verification Process

| # | Who verifies | How |
|---|-------------|-----|
| 1 | Developer | Git log, PR merged on GitHub |
| 2 | Developer + Reviewer | `pytest` output, CI if configured |
| 3 | Reviewer | GitHub PR approval |
| 4 | PO | Live demo session |
| 5 | Developer | Review docs files |
| 6 | Reviewer | Compare implementation vs acceptance criteria |
| 7 | Reviewer | Run linter (`ruff`, `prettier`, etc.) |
| 8 | Developer | Check seed data covers story context |

---

## Trello Template Checklist

Copy to each story card:

```
Definition of Done:
[ ] Committed to main with desc msg
[ ] pytest passes (3+ tests per endpoint)
[ ] PR reviewed and approved
[ ] Demo'd to PO, sign-off given
[ ] Docs updated (API + README)
[ ] Acceptance criteria met
[ ] Linter clean
[ ] Seed data realistic
```

---

*Last updated: 2026-06-19*
