# Encargo: módulos de Policía Local (Ayto. Salamanca)

Sigue `temarios/ENCARGO_MODULOS.md` con estos cambios.

## Lector
Opositor de 20-23 años a Agente de Policía Local del Ayto. de Salamanca. Estudia en papel, con audio y con tests. Español claro y directo; ejemplos de patrulla, de atestado y de calle en Salamanca.

## Convocatoria
`pl-ayto` en `temarios/mapa_temarios.json` (bases BOP Salamanca 8-10-2024, rectificadas 28 y 31-10-2024; 49 temas: grupo A temas 1-21, grupo B 22-44, grupo C 45-49 tras la 2.ª rectificación del BOP de 31-10-2024, que suprimió el tema de historia, geografía y callejero). En `temas.json` usa la clave `"pl-ayto"` y el número de tema 1-49 (no A1/B1).
Examen: primer ejercicio 50 preguntas tipo test + 10 de reserva, 60 min, 4 opciones, error resta 1/3 (en el test del supuesto práctico, 1/4); segundo ejercicio: supuesto práctico (35-60 min) con preguntas y redacción. Pruebas físicas y psicotécnicas aparte.

## Material
- Banco oficial PL: `datos/banco/preguntas_pl.json` (exámenes 2025, turno libre y movilidad, 110 preguntas con plantilla). Mira cómo pregunta este tribunal: mucho artículo literal, plazos, cifras y casos de calle.
- Textos de bases y exámenes: `/mnt/project-files/oposiciones/texto/ayto-salamanca-policia/` (2020, 2021-22, 2023, 2025; incluye enunciados y criterios del segundo ejercicio). No copies listas de aspirantes, nombres ni DNI.
- Normas: API del BOE y BOCYL como en el encargo general. Ordenanzas de Salamanca: web municipal (www.aytosalamanca.es, sede) y BOP de Salamanca (sede.diputaciondesalamanca.gob.es); cita el BOP de la versión vigente.
- Material de la academia online de ABE (carpeta de Drive privada): NO lo uses ni lo copies.

## Entregas extra
- `preguntas.json`: 15-25 nuevas por tema, con el estilo de las oficiales de 2025 (mismo tipo de enunciado, misma dificultad; incluye casos prácticos cortos de calle). Campo `"temas": {"pl-ayto": N}`.
- En los módulos penales, de tráfico, seguridad ciudadana y ordenanzas añade `practicos.md`: 3-5 supuestos prácticos tipo segundo ejercicio con solución razonada (tipificación, artículos, actuación policial, diligencias).
- Ya existen módulos comunes (CE, AGE, LOCAL, EACYL, FUENTES, LPAC, TREBEP, LRJSP, PRL, CAL, IGUAL): si tu encargo es uno de ellos, NO reescribas el texto; añade a `temas.json` la clave `pl-ayto`, añade secciones nuevas al final de `texto.md` solo para lo que el epígrafe PL pida y falte, y añade tarjetas y preguntas con `"temas":{"pl-ayto":N}`.
