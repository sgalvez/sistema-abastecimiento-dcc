# Sistema de Abastecimiento de Insumos

PMO académica del proyecto ficticio del diplomado. Reúne la planificación incremental, el Kanban y la simulación del cierre del primer sprint.

- [Presentación de la Tarea 4](https://sgalvez.github.io/sistema-abastecimiento-dcc/presentacion/)
- [PMO en GitHub Pages](https://sgalvez.github.io/sistema-abastecimiento-dcc/)
- [GitHub Project](https://github.com/users/sgalvez/projects/4)
- [Plan incremental](https://github.com/users/sgalvez/projects/4/views/2)
- [Calendario incremental](https://github.com/users/sgalvez/projects/4/views/3)
- [Cierre sin incidencias](simulacion/cierre_sprint_1.md)
- [Datos de Tarea 4](simulacion/tarea_4.json)

## Gráficos de la Tarea 4

![Kanban con 22 pendientes, 0 en curso y 4 terminados. Burndown diario del plan y la simulación, de 413,33 a 0 HH. Velocidad de S1 de 22 PF previstos y 22 aceptados.](simulacion/indicadores-t4.svg)

[Kanban en Insights](https://github.com/users/sgalvez/projects/4/insights/1) · [Burndown en Insights](https://github.com/users/sgalvez/projects/4/insights/2) · [Velocidad en Insights](https://github.com/users/sgalvez/projects/4/insights/3)

[Ver el panel en tamaño completo](simulacion/indicadores-t4.svg) · [Consultar los cortes diarios del escenario T4](simulacion/tarea_4.json)

## Base de comparación

Replanificación inicial de la Tarea 3 (V2): 26 actividades, 138,5 PF funcionales y 24% adicional para estimar calidad. Cinco personas, 2.602,12 horas-hombre y $43.278.480 CLP de costo interno. Precio: $54.098.100 CLP. La T3 entregada se conserva y las mejoras se abordan en T4.

S1: 7–22 diciembre de 2026, 88 HL de ventana. S2: 23 diciembre–7 enero, 72 HL. S3–S8 conservan 80 HL. MVP: 4 febrero de 2027; fin: 2 abril de 2027. Se excluyen fines de semana y feriados y se consideran medias jornadas de 24/31 de diciembre.

El Project usa el campo nativo Sprint y tiene 18 actividades marcadas No trivial. S1 contiene navegación, roles, catálogo y solicitud; las tres últimas son no triviales. Las cuatro se cierran como simulación académica, no como acreditación de software implementado. El burndown usa fechas simuladas, no las marcas de cierre de GitHub.

## Escenarios separados

La PMO abre en el cierre simulado de la Tarea 4. El selector permite volver al cierre de referencia sin incidencias: 22 PF aceptados, 413,33 HH y $6.874.560 CLP en S1.

Tarea 4 aplica tres incidencias según la aclaración comunicada por el equipo: roles cuesta 25% más, catálogo usa 40% menos de esfuerzo y solicitud recibe 16 HH de apoyo. El costo total queda en $43.310.232 CLP (+$31.752); S1 ocupa 391,76 HH. Las fechas se mantienen. Las 16 HH y su asignación son supuestos explícitos. El enunciado publicado conserva cuatro casos; la adaptación está documentada en la bitácora.

El laboratorio permite explorar incidencias, importar/exportar escenarios y guardar una simulación en el navegador. No modifica GitHub ni el Excel. El 80% de productividad permanece como observación. La holgura agregada no acredita disponibilidad de una especialidad.

## Código y comprobaciones

Sitio estático en `docs/`, sin servicios externos ni credenciales. Publicación desde `main/docs`. Datos en `docs/data/`. No se publican grabaciones, transcripciones ni presentaciones docentes.

`node --test tests/engine.test.mjs` comprueba costos, esfuerzo, cortes e importación de escenarios. Para servir localmente: `python -m http.server 8000 --directory docs`.
