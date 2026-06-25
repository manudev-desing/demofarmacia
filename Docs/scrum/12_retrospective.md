# Sprint 1 Retrospective

**Proyecto:** Farmacia Integración del Norte
**Universidad:** Universidad Privada Domingo Savio
**Materia:** Sistemas de Información II

---

## Información General

| Campo | Detalle |
|-------|---------|
| **Sprint** | Sprint 1 — Fundaciones |
| **Duración** | 2 semanas (10 días hábiles) |
| **Fecha de Retrospectiva** | 24 de junio de 2026 |
| **Facilitador** | Freddy Emmanuel Ponce (Scrum Master) |
| **Participantes** | Delsy Noelia Cuellar Chung, Freddy Emmanuel Ponce |
| **Duración de la reunión** | 45 minutos |

---

## Start Doing (Comenzar a Hacer)

### 1. Daily Standup de 5 minutos
El equipo trabajó de forma independiente durante el sprint, sincronizándose solo 2-3 veces por semana por mensajes. Esto provocó que Delsy avanzara con componentes frontend que luego requerían ajustes porque la API aún no tenía ciertos endpoints. Una daily de 5 minutos cada día hábil (presencial o vía WhatsApp) permitiría detectar estos desajustes a tiempo y re-planificar el orden de las tareas.

### 2. Code Review antes de fusionar a main
Durante el sprint, cada miembro fusionó sus ramas directamente a `main` sin revisión del otro. Aunque el equipo es pequeño (2 personas), el code review cruzado habría detectado problemas de integración más temprano y mejorado la calidad del código compartido. Se propone usar Pull Requests con approval obligatorio del compañero antes de mergear.

### 3. Escribir pruebas antes del desarrollo (TDD ligero)
Las pruebas se escribieron al final de cada historia. Esto llevó a que algunas decisiones de diseño quedaran fijas sin considerar casos borde que las pruebas luego revelaban. Para el Sprint 2, se propone redactar los casos de prueba antes de codificar cada endpoint, partiendo de los criterios de aceptación de la historia.

### 4. Documentar decisiones técnicas a medida que se toman
Varias decisiones de diseño (formato de respuesta JSON, estructura de errores, nombres de endpoints) se tomaron sobre la marcha y no quedaron registradas. Al integrar frontend con backend, Delsy tuvo que preguntar a Freddy qué campos esperar en cada respuesta. Llevar un registro breve en un documento compartido evitaría estas interrupciones.

---

## Stop Doing (Dejar de Hacer)

### 1. Trabajar en el mismo archivo sin coordinación previa
Hubo al menos dos incidentes donde ambos miembros modificaron el mismo archivo (app.py y style.css) casi al mismo tiempo, generando conflictos de merge que tomaron tiempo resolver. Se acuerda avisar antes de tocar archivos compartidos o, mejor aún, dividir las responsabilidades por archivo desde el principio.

### 2. Saltarse las pruebas cuando se atrasa el cronograma
A mitad del sprint, al ver que HU-01 (Registrar Venta) estaba tomando más tiempo del estimado, Freddy omitió escribir 2 de los 8 tests planificados para alcanzar la fecha límite. Las pruebas faltantes se completaron después, pero esto va contra la Definition of Done acordada. Para el próximo sprint, si hay riesgo de incumplir, se prefiere reducir alcance antes que sacrificar calidad.

### 3. Asumir interpretaciones sin consultar al otro
En dos ocasiones, un miembro asumió cómo funcionaría cierta parte del sistema (formato de fechas, estructura de respuesta de API) y desarrolló en base a esa suposición, solo para descubrir después que la otra persona había implementado algo distinto. Preguntar antes de codificar ahorra horas de retrabajo.

---

## Continue Doing (Seguir Haciendo)

### 1. División clara frontend/backend por persona
La separación Delsy (frontend) / Freddy (backend) funcionó muy bien. Cada uno se especializó en su área, reduciendo la fricción y permitiendo avance paralelo. Delsy pudo maquetar las interfaces mientras Freddy construía la API, y la integración final fue directa gracias a los endpoints REST bien definidos.

### 2. Comunicación por WhatsApp para decisiones rápidas
Aunque el equipo no hizo dailies formales, la comunicación por WhatsApp fue fluida y respondieron en menos de 30 minutos generalmente. Este canal funcionó para resolver dudas rápidas, compartir avances y reportar bloqueos. Se mantiene como canal principal, complementado con la daily formal.

### 3. Uso de Trello para seguimiento de tareas
El tablero Trello se actualizó consistentemente durante el sprint. Cada tarea del sprint backlog se reflejó como tarjeta con checklist de subtareas. Esto permitió visualizar el progreso en cualquier momento y saber qué estaba haciendo cada uno sin necesidad de preguntar.

### 4. Reuniones de planificación detalladas
El Sprint Planning tomó 2 horas pero valió la pena. Las estimaciones con Planning Poker fueron precisas (desviación de solo 1 hora real contra estimada). La división de historias en tareas con horas asignadas facilitó el seguimiento diario y evitó sorpresas al final del sprint.

### 5. Cumplimiento del alcance comprometido
El equipo entregó el 100% de las historias planificadas (26 SP de 26 SP). Ninguna historia quedó fuera. Este compromiso con el sprint goal es un hábito que se debe preservar, incluso si implica ajustar horas personales para alcanzar los objetivos.

---

## Action Items (Plan de Acción)

| # | Acción | Responsable | Fecha Límite |
|---|--------|-------------|--------------|
| 1 | Implementar daily standup de 5 minutos a las 9:00 AM (presencial o WhatsApp) | Freddy (SM) | Inicio Sprint 2 (25/06) |
| 2 | Crear política de ramas: feature branch → PR → approval → merge a main | Freddy (SM) | 26/06/2026 |
| 3 | Redactar template de Pull Request con checklist de DoD y criterios de aceptación | Delsy (PO) | 27/06/2026 |

---

## Team Health Check

| Aspecto | Puntuación (1-5) | Comentario |
|---------|------------------|------------|
| Moral del equipo | 5 | Satisfechos con el resultado, motivados para el Sprint 2 |
| Comunicación | 3 | Buena pero mejorable — las dailies formales ayudarán |
| Claridad de objetivos | 5 | Sprint goal claro, historias bien definidas |
| Calidad del código | 4 | Bueno en general, las pruebas faltantes fueron el punto débil |
| Cumplimiento de plazos | 5 | 100% de entrega, dentro del tiempo estimado |
| Aprendizaje técnico | 4 | Curva de aprendizaje en Flask y Chart.js superada |
| **Promedio** | **4.3** | |

---

## Notas Adicionales

- El equipo coincide en que la carga de trabajo fue intensa pero manejable. Para un equipo de 2 estudiantes con otras materias, 78 horas en 2 semanas representa un ritmo exigente pero sostenible.
- Se identificó que la integración frontend-backend toma más tiempo del previsto. Para el Sprint 2, se recomienda que Delsy y Freddy trabajen juntos en la integración durante al menos una sesión de 2 horas a mitad del sprint.
- El dashboard con Chart.js fue la parte más gratificante del sprint. Delsy aprendió la librería desde cero y logró un resultado visualmente atractivo que impresionó en la demo.

---

*Documento elaborado como parte del proyecto final de la materia Sistemas de Información II, Universidad Privada Domingo Savio.*
