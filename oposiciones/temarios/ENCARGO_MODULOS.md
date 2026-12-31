# Encargo: redactar un módulo del temario (Auxiliar / Administrativo, Castilla y León)

Lectores: una opositora de 54 años, fisioterapeuta, sin formación jurídica; estudia en papel y con audio. Español claro, frases cortas, ejemplos de la vida real (un centro de salud, una oficina de registro, un ayuntamiento).

## Qué tienes
- `temarios/mapa_temarios.json`: para tu módulo, la lista de temas de cada convocatoria que cubre (`convocatorias.<conv>[].modulos`), con su epígrafe literal. Convocatorias: sacyl-aux (Orden SAN/1378/2026), sacyl-adm (SAN/1399/2025), jcyl-aux (programa 2024/25), ayto-aux (Ayto. Salamanca, bases 2019).
- `datos/banco/preguntas_oficiales.json`: 1.227 preguntas oficiales; cada una lleva `modulos` y `tema` por convocatoria. Mira cómo pregunta el tribunal y qué artículos se repiten.
- `analisis/ANALISIS_PESOS.md` y `analisis/pesos.json`: peso de cada tema.
- `fuentes/texto/`: textos de bases y exámenes; `fuentes/texto/jcyl/eclap-auxiliar-temario/` tiene los temas oficiales ECLAP 1-9 de la Junta.
- `temarios/src/sacyl-aux-11.md`: tema modelo ya aprobado por ABE (estilo y nivel a imitar).
- Texto legal vigente: `curl -s -m 120 -H 'Accept: application/xml' https://www.boe.es/datosabiertos/api/legislacion-consolidada/id/<BOE-ID>/texto -o /tmp/<x>.xml` y `python3 tools/boe_parse.py /tmp/<x>.xml /tmp/<x>.json` (bloques `a<N>` = artículo N, campo `p` = párrafos). Para localizar el id: `python3 tools/vigencia.py boe "<número o título>"`. BOCYL: `python3 tools/vigencia.py bocyl "<título>"`. El BOE consolida también muchas leyes de Castilla y León.

## Reglas
1. Todo plazo, cifra, órgano o requisito sale del texto vigente del BOE/BOCYL, nunca de memoria. Si no puedes comprobar algo, escribe "(no verificado)" a su lado.
2. Cubre TODOS los epígrafes de todos los temas que caen en tu módulo. Si un epígrafe menciona algo que ya no existe o ha cambiado de nombre (p. ej. "Consejería de Sanidad y Bienestar Social"), explícalo con la situación actual.
3. No uses material de academias de pago ni datos personales de nadie.
4. Escribe solo dentro de `temarios/modulos/<MÓDULO>/`. No hagas commits.

## Qué entregas, por módulo, en `temarios/modulos/<MÓDULO>/`
1. `texto.md` — el desarrollo. Secciones `## N. Título` (sin `#` de nivel 1). Extensión orientativa: 1.500-2.500 palabras por tema que cubre, sin repetir. Recuadros `> **Trampa típica:** ...` donde el tribunal suele pillar. Tablas para plazos y comparaciones. Cierra con `## Para recordar` (10-15 puntos).
2. `temas.json` — cómo se reparte el texto entre los temas:
   `{"<conv>": {"<nº tema>": {"secciones": ["2. Título exacto de la sección", ...], "anexo": [{"boe": "BOE-A-2015-10565", "articulos": "3-12,29-33"}], "audio": ["ep1"]}}}`
   Cada tema de tu módulo en cada convocatoria debe aparecer. `anexo` = artículos que conviene imprimir literalmente (los más preguntados), máximo ~40 por tema; vacío si no aplica (ofimática).
3. `tarjetas.json` — tarjetas de repaso: `[{"id":"LPAC-001","pregunta":"...","respuesta":"...","cita":"art. 30.2 Ley 39/2015","seccion":"3. ...","nivel":"basico|clave|trampa"}]`. Entre 15 y 25 por tema cubierto. Prioriza lo que ha salido en examen.
4. `mapa.md` — mapa mental en Markdown para markmap: `# <Módulo>`, ramas `## `, sub-ramas `### `, hojas con `- `. Máximo ~120 nodos, palabras clave, no frases largas.
5. `audio.json` — guiones de resumen en audio a dos voces: `{"personajes":{"A":"Lucía, preparadora","B":"Marcos, opositor"},"episodios":[{"id":"ep1","titulo":"...","temas":{"sacyl-aux":[11]},"lineas":[{"p":"A","t":"..."},{"p":"B","t":"..."}]}]}`. Un episodio de 6-8 minutos (900-1.200 palabras) por cada tema o grupo pequeño de temas; lenguaje oral, B hace las preguntas que haría un opositor y comete algún error típico que A corrige; cierra con "tres ideas para llevarse". Todo tema de tu módulo debe tener al menos un episodio.
6. `preguntas.json` — 10-20 preguntas nuevas tipo test por tema, NO oficiales, sobre lo que más cae y lo que tiene menos preguntas oficiales: `[{"id":"LPAC-N001","enunciado":"...","opciones":{"a":"","b":"","c":"","d":""},"correcta":"a","cita":"art. ... ","explicacion":"por qué es la buena y por qué fallan las otras","temas":{"sacyl-aux":11},"probable":true}]`.

Al terminar, valida que los JSON cargan (`python3 -c "import json;json.load(open(...))"`) y devuelve: módulos hechos, palabras de cada texto.md, nº de tarjetas/episodios/preguntas, y cualquier dato que no hayas podido verificar.
