# 3. Planificación ágil – Scrum (criterio 4.1.3)

**Duración:** 4 semanas (semanas 15 a 18 de la asignatura), organizadas en un Sprint 0 de análisis y 3 sprints de una semana.
**Herramientas:** GitHub (repositorio), GitKraken (ramas y commits del equipo), WhatsApp/Discord (seguimiento diario).

> ⚠️ **Ajustar antes de entregar:** la asignación de roles y de responsables es una propuesta. Cámbienla para que refleje **quién hizo realmente cada parte**, porque en la defensa individual cada uno debe explicar su propio aporte.

---

## 3.1 Roles y responsabilidades

| Integrante | Rol | Responsabilidades | Partes del sistema a cargo |
|---|---|---|---|
| **Byron Ulloa** | **Líder de Proyecto** / Scrum Master + Desarrollador | Coordinar al equipo, dirigir las reuniones de seguimiento, supervisar el cumplimiento de tareas, comunicarse con el docente, administrar el repositorio e integrar los cambios | `seguridad.py`, `main.py` (menús e integración), repositorio GitHub |
| **Camilo Sáez** | Product Owner + Desarrollador | Priorizar el Product Backlog, validar que los requerimientos respondan al caso, diseñar la base de datos | `db.py`, `modelos.py`, `DestinoService`, `PaqueteService` |
| **Joaquín Mellado** | Desarrollador + QA (pruebas) | Ejecutar y documentar las pruebas, elaborar los diagramas BPMN, consolidar el informe | `ReservaService`, guion de pruebas, BPMN, informe técnico |

**Líder de Proyecto (según la guía):** coordina actividades, gestiona reuniones de seguimiento, supervisa tareas y mantiene la comunicación con el docente.

---

## 3.2 Product Backlog (priorizado)

Estimación en **puntos de historia** (1 = muy simple · 8 = complejo).

| ID | Historia de usuario | Criterio de aceptación | Req. | Prioridad | Pts | Estado |
|---|---|---|---|---|---|---|
| HU01 | Como **equipo**, queremos que la base de datos y sus tablas se creen automáticamente, para guardar la información de forma permanente. | Al ejecutar `main.py` por primera vez se crea `viajes_aventura.db` con las 5 tablas. | RNF10 – RNF12 | Alta | 3 | ✅ Hecho |
| HU02 | Como **cliente**, quiero registrarme con una contraseña segura, para tener mi propia cuenta. | Rechaza email inválido, contraseña débil y email repetido; guarda la contraseña como hash bcrypt. | RF09, RF11, RNF01 – RNF02 | Alta | 5 | ✅ Hecho |
| HU03 | Como **usuario**, quiero iniciar sesión y ver solo las opciones de mi rol, para usar el sistema de forma segura. | Con credenciales correctas muestra el menú del rol; tras 3 fallos el sistema se cierra. | RF10, RF16, RNF03 – RNF05, RNF07 | Alta | 5 | ✅ Hecho |
| HU04 | Como **administrador**, quiero registrar, listar, modificar y eliminar destinos, para mantener actualizada la oferta. | CRUD completo; no permite costo ≤ 0 ni eliminar un destino que esté en un paquete. | RF01 – RF04 | Alta | 5 | ✅ Hecho |
| HU05 | Como **administrador**, quiero crear paquetes con varios destinos, fechas y cupos, para ofrecer viajes completos. | Valida nombre, fechas DD-MM-AAAA (término ≥ inicio), cupos > 0 y al menos un destino. | RF05 – RF06 | Alta | 8 | ✅ Hecho |
| HU06 | Como **administrador**, quiero que el costo del paquete se calcule solo, para evitar errores manuales. | El costo por persona es igual a la suma de los costos de los destinos. | RF07 | Alta | 2 | ✅ Hecho |
| HU07 | Como **cliente**, quiero ver los paquetes con sus destinos, costo y cupos disponibles, para elegir mi viaje. | Lista cada paquete con destinos, costo por persona y cupos disponibles/totales. | RF08 | Alta | 3 | ✅ Hecho |
| HU08 | Como **cliente**, quiero reservar un paquete para varias personas, para asegurar mi viaje. | Calcula el total, rechaza si no hay cupos suficientes y guarda la reserva en la BD. | RF12 – RF14 | Alta | 5 | ✅ Hecho |
| HU09 | Como **cliente**, quiero consultar mi historial de reservas, para hacer seguimiento. | Muestra las reservas del usuario conectado con paquete, personas, total y fecha. | RF15 | Alta | 2 | ✅ Hecho |
| HU10 | Como **equipo**, queremos validar todos los datos ingresados, para evitar errores y datos inconsistentes. | Ningún dato inválido cierra el programa; siempre se muestra un mensaje claro. | RNF09, RNF14 | Alta | 3 | ✅ Hecho |
| HU11 | Como **equipo**, queremos el informe técnico con requerimientos, diagramas UML/BPMN, planificación y justificación del uso de IA. | Informe completo subido al AAI antes del plazo. | 4.1.1 – 4.1.5 | Alta | 8 | 🔄 En curso |
| HU12 | Como **cliente**, quiero cancelar una reserva propia. | Solo se cancelan reservas del usuario conectado y se liberan los cupos. | RF17 | Media | 3 | ⏳ Pendiente |
| HU13 | Como **administrador**, quiero modificar y eliminar paquetes sin reservas. | No permite eliminar paquetes con reservas. | RF18 | Media | 3 | ⏳ Pendiente |
| HU14 | Como **administrador**, quiero ver todas las reservas del sistema. | Lista las reservas de todos los usuarios. | RF19 | Baja | 2 | ⏳ Pendiente |

---

## 3.3 Sprint Backlog

| Sprint | Semana | Objetivo del sprint | Historias / tareas | Responsable(s) | Entregable |
|---|---|---|---|---|---|
| **Sprint 0** | 15 | Análisis y diseño | Formar equipo y definir roles · levantar requerimientos · diagramas de casos de uso, clases y BPMN · crear repositorio en GitHub | Todo el equipo | Requerimientos, diagramas preliminares y repositorio |
| **Sprint 1** | 16 | Base del sistema y acceso seguro | HU01 base de datos · HU02 registro · HU03 login y roles · HU10 validaciones | Camilo (HU01) · Byron (HU02, HU03, HU10) | Registro e inicio de sesión funcionando |
| **Sprint 2** | 17 | Destinos, paquetes y reservas | HU04 CRUD de destinos · HU05 – HU06 paquetes y costo · HU07 disponibilidad · HU08 reservas · HU09 historial | Camilo (HU04 – HU07) · Joaquín (HU08, HU09) · Byron (integración en `main.py`) | Flujo completo de reserva funcionando |
| **Sprint 3** | 18 | Pruebas, corrección y entrega | Pruebas en vivo y corrección de errores · documentación final · tabla de uso de IA · HU11 informe técnico · ensayo de la defensa individual | Joaquín (pruebas, informe) · Byron (correcciones, revisión final) · Camilo (diagramas finales) | Código final en GitHub + informe técnico en el AAI |

---

## 3.4 Ceremonias y seguimiento

| Ceremonia | Frecuencia | Cómo se hace |
|---|---|---|
| **Sprint Planning** | Inicio de cada semana | El equipo elige las historias del backlog para la semana y las reparte. |
| **Daily** | Diaria (mensaje corto) | Cada uno responde: ¿qué hice?, ¿qué haré?, ¿tengo algún bloqueo? |
| **Sprint Review** | Fin de cada semana | Demo del sistema funcionando; el Product Owner revisa los criterios de aceptación. |
| **Retrospectiva** | Fin de cada semana | 10 minutos: qué funcionó, qué mejorar. |

**Tablero:** columnas *Por hacer · En progreso · En revisión · Hecho* (GitKraken Boards o GitHub Projects).

**Definición de "Hecho":** la historia cumple su criterio de aceptación, fue probada en la consola, está en GitHub (rama `main`/`master`) y no deja errores al ejecutar `main.py`.

---

## 3.5 Riesgos identificados

| Riesgo | Impacto | Mitigación |
|---|---|---|
| Código copiado con errores de sintaxis o sangría (por ejemplo, desde una IA) | Alto | Ejecutar y probar después de cada cambio; revisar antes de hacer commit. |
| Entornos virtuales incompatibles entre integrantes | Medio | No subir `.venv` a GitHub; cada integrante crea el suyo e instala `requirements.txt`. |
| Conflictos al trabajar varios en el mismo archivo | Medio | Una rama por tarea en GitKraken y revisión del líder antes de unir. |
| Entrega a última hora | Alto | Subir el informe al AAI con anticipación. |
