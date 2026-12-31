# Bombero y Operador de sala

- `../datos/banco/preguntas_caidas_bomberos.json`: preguntas que ya cayeron en examen, con convocatoria, número y respuesta de la plantilla. Se regenera con `tools/banco_bomberos.py` y `tools/temas_bomberos.py`.
- `modulos/<MÓDULO>/preguntas.json`: preguntas nuevas, de estilo similar (`oficial: false`). Los dos bancos no se mezclan.
- `mapa_bomberos.json`: qué módulo cubre cada tema (`tools/mapa_bomberos.py`).
- `tools/build_bomberos.py`: PDF por tema.
- `tools/app_bomberos.py`: datos para la app (`../app/data/bomberos.json`, `bloques-bom.json` y `temario/`).
- `revision/BOMBEROS.md`: qué se ha comprobado y qué no.
- `../analisis/PESOS_BOMBEROS.md`: preguntas por tema.

Bombero 2019 y Salamanca 2023, ejercicio 2, vienen de páginas escaneadas; las erratas localizadas se corrigen en `../datos/banco/correcciones_ocr_bomberos.json`. Las preguntas de Madrid ciudad 2024 proceden de un recopilador, no de la web oficial. La plantilla de Operador 2018 es la provisional.

Los documentos operativos del CBCM se publican con licencia CC BY-NC-SA 4.0: citar la fuente y no usar con fines comerciales.

## Tests psicotécnicos y entrevista

`temarios/tools/psico_bomberos.py` genera `app/data/psico-bom.json`: dos tests de aptitudes de Salamanca, tres cuestionarios de la
Comunidad de Madrid, el cuestionario de personalidad y la entrevista. Lo escrito a mano está en `temarios/psico/`.
`temarios/tools/pdf_psico_bomberos.py <carpeta>` los pasa a PDF. No se copian cuestionarios oficiales.

## Principado de Asturias

`asturias-bombero` tiene el tema 0 (requisitos, plazo, pruebas físicas y baremo) y los 37 del programa. Los módulos comunes se enlazan con `tools/enlazar_asturias.py`; los propios empiezan casi todos por `AS`. No hay cuestionarios anteriores localizados, así que todas las preguntas son nuevas y pesan igual por tema.

- PLAQUIMPA: texto no localizado; el tema 10 solo recoge lo que dice de él el PLATERPA.
- "Masas forestales prioritarias" (tema 13): sin lista oficial localizada.
- TUNEL cita el RD 635/2006; ventilación, respiración y táctica son conocimiento técnico general, igual que EXPLO, AEREO, GASCO y SOCOR. Sin revisión cruzada.
