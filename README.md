# Sistema de Abastecimiento de Insumos — DCC

Proyecto ficticio del Taller de Gestión de Proyectos de TI (CC73J).

- [Kanban](https://github.com/users/sgalvez/projects/4/views/1): avance de las actividades.
- [Plan incremental](https://github.com/users/sgalvez/projects/4/views/2): las 26 actividades agrupadas en ocho sprints.
- [Calendario incremental](https://github.com/users/sgalvez/projects/4/views/3): fechas de los sprints y hito del MVP.
- [MVP: 4 de febrero de 2027](https://github.com/sgalvez/sistema-abastecimiento-dcc/milestone/1).
- [Cierre y burndown del sprint 1](simulacion/cierre_sprint_1.md).

## Planificación vigente en la Tarea 3

Las 26 actividades provienen de la Tarea 3 V3 replanificada: ocho incrementos, 138,5 PF funcionales y 171,74 PF ajustados. Costo interno: $43.278.480 CLP. Oferta: $54.098.100 CLP. Esfuerzo: 2.602,12 horas-hombre.

Equipo de cinco personas experimentadas; React, Django y PostgreSQL. Calidad: ajuste global del 24%. La disponibilidad del 80% es una observación y no altera el cálculo.

Solicitud de insumos pasa a S1. S1 dispone de 88 HL y va del 7 al 22 de diciembre de 2026; S2 dispone de 72 HL y va del 23 de diciembre al 7 de enero de 2027. S3–S8 conservan 80 HL y sus fechas. El MVP sigue el 4 de febrero y el cierre el 2 de abril de 2027.

Los [datos de esta planificación](pmo/data/plan_t3_v3.json) están preparados para la PMO de GitHub Pages. Incluyen las 26 actividades y las 18 clasificadas como no triviales. En S1 hay tres actividades no triviales; accesos y roles es un componente derivado, no un post-it funcional original.

El Project usa el campo nativo **Sprint**, pero sus asignaciones y fechas todavía corresponden a la planificación anterior. Debe sincronizarse con esta revisión antes de usarlo como representación del nuevo plan. Las fechas son ventanas del incremento, no compromisos individuales de comienzo y término de cada actividad.

## Simulación anterior, pendiente de recalcular

En el escenario anterior, el sprint 1 se considera terminado el **21 de diciembre de 2026**, con sus tres actividades aceptadas, 319,39 horas-hombre y $5.312.160 CLP de costo. Las otras 23 actividades siguen pendientes. No se aplican incidencias ni variaciones de costo o esfuerzo.

El burndown supone avance uniforme en los diez días laborables, excluyendo el 8 de diciembre y los fines de semana. La aceptación de las tres actividades ocurre al cierre. Los archivos de `simulacion/` contienen los datos y explican este supuesto; no constituyen evidencia de software implementado o probado. Los cierres automáticos de GitHub registran la fecha de la operación, no la fecha académica de la simulación.

## Trabajo posterior

La Tarea 3 V3 ya incorpora la replanificación. Quedan por sincronizar el Project y la simulación de S1 con esta base antes de aplicar las incidencias de Tarea 4. El archivo de datos distingue el plan nuevo del avance simulado anterior para impedir comparaciones entre versiones distintas.

La PMO para GitHub Pages aún no está publicada. Su base de planificación está preparada; falta construir la página y conectar sus vistas de Kanban, plan incremental, burndown y velocidad.
