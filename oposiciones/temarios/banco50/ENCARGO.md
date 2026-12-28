# Encargo: preguntas nuevas para el banco de 50 por tema

Para cada módulo que se te asigne, lee `banco50/plan.json`: dice, por sección del módulo, cuántas preguntas nuevas hacen falta.

Fuentes (en este orden):
1. `modulos/<MOD>/texto.md`: es el texto ya revisado contra el BOE. Cada pregunta debe poder resolverse con la sección indicada.
2. Si una sección resume una norma, puedes precisar con el BOE (artículo exacto), pero no contradigas el texto. Si ves un error en el texto, no lo corrijas: anótalo en `banco50/<MOD>.avisos.md`.
3. Estilo: imita los exámenes reales de `../datos/banco/preguntas_oficiales.json` y `../datos/banco/preguntas_pl.json` (enunciado corto, 4 opciones de longitud parecida, distractores plausibles con plazos, órganos y cifras cercanos, alguna "señale la incorrecta" (no más del 15 %), algún supuesto breve). Mira 20-30 de la misma materia antes de empezar.
4. No repitas ni parafrasees de cerca las de `modulos/<MOD>/preguntas.json` ni entre tus propias preguntas. Cubre todos los artículos y datos de la sección, no solo los fáciles.

Salida: `banco50/<MOD>.json`, una lista JSON de objetos:
{"id":"<MOD>-B001","enunciado":"...","opciones":{"a":"...","b":"...","c":"...","d":"..."},"correcta":"a|b|c|d","cita":"art. X Ley Y/AAAA","explicacion":"1-2 frases","seccion":"<título exacto de la sección, tal cual aparece en plan.json>","probable":false}

Reglas:
- Exactamente el número pedido por sección (o más, nunca menos).
- La respuesta correcta repartida casi por igual entre a, b, c y d.
- Una sola opción correcta; nada de "todas son correctas" salvo que sea raro y exacto.
- Cita concreta (artículo y norma); en Ofimática, la función o menú del programa.
- Español claro, sin faltas. Sin datos inventados: si dudas de un dato, no hagas esa pregunta.
- Valida con python que el JSON carga y que los recuentos por sección cumplen el plan antes de terminar.
- No toques ningún otro archivo del repositorio.
