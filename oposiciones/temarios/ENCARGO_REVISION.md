# Encargo: revisión cruzada de módulos contra la norma vigente

Trabajas en /home/user/normas-municipales/oposiciones. Revisas los módulos que se te asignan en `temarios/modulos/<MÓDULO>/` (texto.md, tarjetas.json, preguntas.json, audio.json).

## Fuentes (en este orden)
1. **Texto consolidado vigente del BOE** (manda siempre): `curl -s -m 120 -H 'Accept: application/xml' https://www.boe.es/datosabiertos/api/legislacion-consolidada/id/<BOE-ID>/texto -o /tmp/<x>.xml` y `python3 tools/boe_parse.py /tmp/<x>.xml /tmp/<x>.json` (bloque `a<N>` = artículo N). Ids: `python3 tools/vigencia.py boe "<número>"`. BOCYL: `python3 tools/vigencia.py bocyl "<título>"`.
2. **Códigos del BOE en .md del Drive de ABE** (lista con enlaces en `fuentes/codigos_boe_drive.json`; léelos con la herramienta de Google Drive `read_file_content` por id; son muy grandes, el resultado se guarda en un fichero y lo filtras con python/grep). Útiles: 435 Auxiliar AGE, 442 Administrativo AGE, 437 CSACE materias comunes, 481/489 Secretaría local, 019 Régimen Local, 031 Contratos, 029 Administración Electrónica, 003 Función Pública, 200 Violencia de Género, 173 Ciberseguridad, BOCYL-D-17042002. Son una foto con fecha: si difieren del BOE consolidado, manda el BOE y anótalo.
3. No uses Jurisprudenciator (cupo agotado). EUR-Lex y support.microsoft.com están bloqueados.

## Qué revisar
- Toda cifra, plazo, órgano, porcentaje, mayoría y número de artículo de texto.md, tarjetas.json y preguntas.json (respuesta correcta incluida). Prioriza lo que más se pregunta y todo lo marcado "(no verificado)": intenta verificarlo con los códigos del Drive y, si lo consigues, quita la marca y cita la fuente.
- Que ninguna norma citada esté derogada sin decirlo.
- Que las preguntas tengan una sola respuesta correcta y la explicación cuadre.

## Cómo corregir
- Corrige directamente con cambios mínimos (no reescribas secciones enteras ni cambies los títulos `## `, que otros ficheros usan como clave). Mantén los JSON válidos (valídalos con json.load al acabar).
- Anota cada cambio en `temarios/revision/<MÓDULO>.md`: ubicación, antes → después, norma y artículo que lo justifican. Anota también lo comprobado sin cambios (una línea por bloque) y lo que siga sin poder verificarse.
- Si una respuesta del banco oficial (`datos/banco/preguntas_oficiales.json`, campo id Qxxxx) no cuadra con la ley vigente, NO la cambies: anótala en el .md de revisión.
- No hagas commits ni lances subagentes. Escribe solo en tus módulos y en sus ficheros de revisión.

Devuelve: por módulo, nº de comprobaciones, nº de correcciones (las 5 más importantes con antes → después), lo que siga sin verificar y discrepancias del banco oficial.
