# Encargo: módulos de Secundaria, especialidad Dibujo (0590-009), Castilla y León

Sigue `temarios/ENCARGO_MODULOS.md` con estos cambios.

## Lectora
Opositora joven, licenciada/graduada en Bellas Artes, a Profesorado de Secundaria (Dibujo) en Castilla y León. Domina la práctica artística; necesita temas bien estructurados para escribir en 2 horas, con rigor académico y conexión con el aula.

## Convocatoria
`sec-dibujo` en `temarios/mapa_temarios.json` (72 temas, Orden de 9-9-1993; convocatoria de referencia ORDEN EDU/2/2026, BOCYL 14-1-2026). En `temas.json` usa la clave `"sec-dibujo"` y el nº de tema.
Prueba: primera prueba = parte práctica (4 puntos: dos ejercicios artísticos sobre una misma forma con distintas intenciones; problemas del temario; plano de taller con perspectiva y normas) + tema escrito (6 puntos, 2 horas, 1 a elegir entre 4 sacados al azar). Segunda prueba = programación didáctica y unidad didáctica.
Fuentes: `/mnt/project-files/oposiciones/fuentes/INVENTARIO_SECUNDARIA.md`, `/mnt/project-files/oposiciones/texto/secundaria-dibujo/` (temario, convocatorias, decretos de currículo 39/2022 y 40/2022, resumen de criterios de los tribunales 2023-2026).

## Qué cambia en las entregas
1. `texto.md`: una sección `## N. Tema X. <título>` por cada tema del temario (no mezcles temas), escrita como el tema que se desarrollaría en el examen: índice, introducción (justificación y relación con el currículo LOMLOE de CyL: materias, competencias específicas y saberes básicos concretos de los Decretos 39/2022/40/2022), desarrollo por epígrafes, ejemplos de obras y autores (con fechas), aplicación didáctica en el aula, conclusión y bibliografía básica real (libros y autores existentes; si dudas de una referencia, no la pongas). 2.500-3.500 palabras por tema. Recuadros `> **Para el examen:** ...` con lo que más valora el tribunal (criterios publicados: conocimiento científico, estructura, actualización, conexión didáctica). Cierra con `## Para recordar`.
   En los módulos de geometría (DNORMA, DGEOPL, DDESCR, DAXOCO) incluye además construcciones paso a paso numeradas y, cuando ayude, figuras en SVG en línea dentro del Markdown (`<svg ...>` sencillo y correcto).
2. `temas.json`: `"anexo": []` (no hay BOE literal); `secciones` = la sección del tema y, si quieres, `Para recordar`.
3. `tarjetas.json`: 15-20 por tema (conceptos, autores, obras, fechas, definiciones, construcciones).
4. `mapa.md` y `audio.json` como en el encargo general (un episodio por tema o por dos temas cortos).
5. `preguntas.json`: 8-12 por tema, tipo test de autoevaluación (no hay test en esta oposición; márcalas `"probable": false` salvo los temas que salieron en sorteos publicados).
6. `practicos.md` en los módulos de geometría y de técnicas/diseño: 3-5 ejercicios tipo parte práctica con enunciado, solución razonada paso a paso y criterios de corrección.
No copies texto de academias ni de temarios comerciales; redacta con fuentes académicas y oficiales. No inventes datos: lo dudoso, "(no verificado)".
