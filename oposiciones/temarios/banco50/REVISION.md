# Encargo: segunda revisión de las preguntas nuevas contra el BOE

Para cada módulo asignado, revisa en `modulos/<MOD>/preguntas.json` TODAS las preguntas con `"origen":"nueva"` (ids <MOD>-B### y <MOD>-R###). No toques las demás.

Para cada una:
1. Identifica la norma y el artículo que la resuelven. Las normas del módulo y su identificador BOE están en `modulos/<MOD>/temas.json` (campo `anexo`) y en `modulos/<MOD>/texto.md`.
2. Lee el texto vigente con `python3 tools/boe_art.py <BOE-ID> <artículo>` (p. ej. `python3 tools/boe_art.py BOE-A-2015-10565 21`, o `"382 bis"`; `--titulos` lista los bloques). Los textos ya bajados están en /tmp/boe_full; si falta uno, el script lo baja con reintentos (la conexión al BOE se corta a menudo: si falla, reintenta más tarde; si tras varios intentos no hay forma, márcala como abajo).
3. Comprueba que la opción marcada como correcta es la única correcta según el texto vigente y que la cita es exacta (artículo y apartado).
4. Escribe en la pregunta:
   - `"url"`: la URL de consulta que da boe_art.py (https://www.boe.es/buscar/act.php?id=<ID>#<bloque>).
   - `"revision"`: `"BOE 2026-12-28: correcta"` o `"BOE 2026-12-28: corregida"` (si cambiaste algo) o `"sin fuente BOE: <motivo>"` (ofimática, doctrina, normas técnicas, normas autonómicas que no estén en el BOE consolidado, planes municipales…). Para estas, si hay una URL oficial clara en texto.md, ponla en `url`.
5. Si la pregunta es errónea: corrígela (enunciado, opciones, correcta, cita, explicación). Si no tiene arreglo limpio, elimínala.
6. Si ves que `texto.md` contradice el BOE vigente, NO lo cambies: anótalo en `banco50/revision/<MOD>.md` con el artículo y la URL.

Al final, escribe `banco50/revision/<MOD>.md` con: total revisadas, correctas, corregidas (id y qué cambió), eliminadas (id y por qué), sin fuente BOE, y discrepancias del texto. Valida que el JSON carga. No toques otros archivos ni hagas commits. Usa tu propio directorio temporal.
