# Encargo: Dibujo (Secundaria 0590-009), 30 preguntas de test y 20 cortas por tema

Para cada módulo asignado:
- `banco50/plan_dib.json`: preguntas de TEST nuevas que hacen falta por sección.
- `banco50/plan_dib_cortas.json`: preguntas CORTAS que hacen falta por sección.

Fuente: `modulos/<MOD>/texto.md` (temas desarrollados). Cada pregunta debe resolverse con la sección indicada. No inventes autores, obras, fechas ni datos: si dudas, no hagas la pregunta. No uses material de academia.

## Test → `banco50/<MOD>.json`
Lista JSON: {"id":"<MOD>-B001","enunciado":"...","opciones":{"a":"...","b":"...","c":"...","d":"..."},"correcta":"a|b|c|d","cita":"autor, obra o norma de referencia","explicacion":"1-2 frases","seccion":"<título exacto de plan_dib.json>","probable":false}
- Nivel de opositor de Secundaria: conceptos, autores, obras, procedimientos de trazado, normas UNE/ISO, currículo (Decretos 39/2022 y 40/2022 de CyL).
- Respuesta correcta repartida por igual entre a/b/c/d; opciones de longitud parecida (que la correcta no sea la más larga); "señale la incorrecta" como mucho el 15 %.
- No repitas las de `modulos/<MOD>/preguntas.json`.

## Cortas → `banco50/<MOD>.cortas.json`
Lista JSON: {"id":"<MOD>-C001","pregunta":"...","respuesta":"respuesta modelo de 80 a 180 palabras, como se escribiría en el examen","claves":["3 a 5 ideas que el tribunal buscaría"],"seccion":"<título exacto de plan_dib_cortas.json>"}
- Tipos: definir y relacionar un concepto, comparar dos autores o estilos, explicar un procedimiento de trazado paso a paso, comentar una obra, proponer una actividad de aula ligada al currículo, justificar una decisión didáctica.
- La respuesta modelo usa vocabulario técnico preciso y cita autores, obras o normas cuando aporta.

Reglas: exactamente lo pedido por sección (o más). Valida con python que los JSON cargan y que los recuentos por sección cumplen ambos planes. Usa tu propio directorio temporal /tmp/dib_<MOD>. No toques otros archivos ni hagas commits.
