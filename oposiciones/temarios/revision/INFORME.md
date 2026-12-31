# Informe de la revisión cruzada del temario contra el BOE

Fecha: 21-12-2026. Alcance: los 24 módulos comunes (texto, tarjetas, mapa, audio y preguntas nuevas) de Sacyl Auxiliar, Sacyl Administrativo, JCyL Auxiliar y Ayto. Salamanca Auxiliar (123 temas).

Fuente que manda: texto consolidado del BOE (API de datos abiertos) y BOCYL. Apoyo: los códigos del BOE en .md de Drive (lista en `oposiciones/fuentes/codigos_boe_drive.json`, 117 ficheros). Detalle por módulo en `revision/<MÓDULO>.md`.

## Resultado
- Unas 150 correcciones aplicadas, siempre con el cambio mínimo y la norma que lo respalda.
- PDF por tema y aplicación de estudio regenerados con las correcciones.
- Corregido un fallo del extractor del BOE que, en algunos artículos, cogía una versión antigua en vez de la vigente (afectaba a los anexos de artículos literales).

## Cambios de fondo que conviene conocer
- Salamanca **no** es municipio de gran población (Título X LBRL); el texto lo dice ya así.
- Art. 45 LBRL: vacío desde la Ley 27/2013; retirado de los anexos.
- Traslado por violencia de género: la cita correcta es el art. 42 de la Ley 2/2007 del Estatuto del Empleado Público de CyL (se citaba el art. 54, que trata de retribuciones).
- Seguridad Social: cifras de 2026 (100 % con 36 años y 6 meses; complemento de solidaridad).
- ISO 9001: la edición 2026 se publicó el 16-9-2026; se mantiene el contenido de 2015 con aviso, porque es lo que piden las bases.
- RDL 42/2026 (permiso por nacimiento de 20 semanas): pendiente de convalidación (votación prevista el 22-12-2026). Si se deroga, hay que volver a 19 semanas en TREBEP, ESTAT y SS.

## Plantillas oficiales que no cuadran con la ley vigente
No se ha tocado el banco oficial: se avisa en el temario de cuál es la respuesta correcta hoy.

| Pregunta | Examen | Plantilla | Ley vigente |
|---|---|---|---|
| Q1151 | Sacyl Adm. PI 2023 | reposición 20 días | un mes (art. 124.1 Ley 39/2015) |
| Q1126 | Sacyl Adm. PI 2023 | 75 % del específico | 50 % (art. 69.5 Ley 2/2007 CyL) |
| Q1128 | Sacyl Adm. PI 2023 | c (es un derecho) | d (deber del art. 19 Ley 55/2003) |
| Q1138 | Sacyl Adm. PI 2023 | entidad gestora | servicio común (art. 74 LGSS) |
| Q1142 | Sacyl PI 2023 | videovigilancia 2 meses | un mes (art. 22.3 LO 3/2018) |
| Q1143 | Sacyl PI 2023 | c | a (art. 3 LO 3/2018) |
| Q1146 | Sacyl PI 2023 | b | d (art. 12 D 101/2005) |
| Q1161 | Sacyl Adm. PI 2023 | Gerente Regional | Junta a propuesta del Consejero (art. 5.5 Ley 8/2010) |
| Q0759 | Sacyl Aux. | reparación y mantenimiento | conservación y mantenimiento (art. 232.1.c LCSP) |
| Q0261, Q1209 | JCyL 2016, Ayto. | Comisionado / CTBG | Comisión de Transparencia (Ley 3/2015 CyL) |
| Q0201 | JCyL 2016 | 54 eurodiputados | 61 (Decisión UE 2023/2061) |
| Q1033 | 2022 | solidaridad, subsidiariedad y proporcionalidad | solo subsidiariedad y proporcionalidad (art. 5.1 TUE) |
| Q0136, Q1013 | JCyL | Comisión Interconsejerías | órgano sustituido |
| Q1154, Q1155, Q1135, Q0784 | Sacyl/JCyL (ofimática) | plantillas erróneas | ver `revision/OFI.md` |

Obsoletas (norma derogada): Q0260 (LO 15/1999), Q0222 (Decreto 83/2008). Q0961 depende del RDL 42/2026.

## Pendiente de comprobar
- Algunos decretos del BOCYL (17/2026, 20/2026, 42/2016, 2/2026, 7/2013, 12/2024).
- Nombres de menús y atajos de Office (support.microsoft.com bloqueado en este entorno); llevan la marca "(no verificado)".

## Bancos de preguntas: oficiales y nuevas, separadas
- **Oficiales** (1.227, ya salidas en examen): en la aplicación, "Hacer tests"; en los PDF, "Preguntas oficiales".
- **Nuevas de práctica** (más de 1.200, nunca salidas): en la aplicación, "Practicar" de cada tema; en los PDF, "Preguntas de práctica (no oficiales)". Están redactadas imitando el estilo y la dificultad de las oficiales del mismo módulo.
