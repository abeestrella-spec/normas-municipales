# Centro de oposiciones de Castilla y León

Material y herramientas para preparar, por este orden:
1. **Auxiliar y Administrativo**: Sacyl, Junta de Castilla y León y Ayuntamiento de Salamanca.
2. **Agente de Policía Local** (Ayuntamiento de Salamanca).
3. **Profesor de Secundaria, Bellas Artes**.
4. (Más adelante) Bombero.

## Qué hay

| Carpeta | Contenido |
|---|---|
| `datos/programas/` | Temarios oficiales vigentes en JSON |
| `datos/banco/preguntas_oficiales.json` | 1.227 preguntas de 13 exámenes oficiales (1.004 con respuesta oficial), con su tema en cada programa |
| `analisis/` | Peso de cada tema y artículos más repetidos (`ANALISIS_PESOS.md`) |
| `fuentes/` | Texto de convocatorias, cuestionarios y plantillas oficiales; `INVENTARIO.md` dice de dónde sale cada uno |
| `verificaciones/` | Vigencia de normas comprobada en el BOE (`VIGENCIA.md`) y registro de consultas |
| `tools/vigencia.py` | Consulta BOE (vigencia y texto de artículos) y BOCYL (órdenes y decretos) |
| `centro/` | Material de estudio por oposición (en construcción) |

Los PDF originales están en la carpeta compartida del proyecto, no en el repositorio.

## Agentes

Definidos en `.claude/agents/` en la raíz del repositorio; se invocan por su nombre:

| Agente | Modelo | Para qué |
|---|---|---|
| `opo-haiku-drive` | Haiku | Leer Drive y lo exportado de NotebookLM |
| `opo-haiku-repos` | Haiku | Buscar en este repositorio |
| `opo-opus` | Opus | Temarios, bancos de preguntas, pesos, preguntas probables, tarjetas, guiones de audio |
| `opo-sonnet` | Sonnet | Dudas y revisión de materiales, con consulta a BOE y BOCYL |

## Comprobar una norma

```bash
python3 oposiciones/tools/vigencia.py boe "39/2015"
python3 oposiciones/tools/vigencia.py articulo BOE-A-2015-10565 39
python3 oposiciones/tools/vigencia.py bocyl "SAN/1378/2026"
```

## Reglas

- Ninguna cita de ley de memoria: siempre contra el texto vigente.
- El material de academias de pago es de uso privado: no se copia aquí.
- Nada de listados con nombres o DNI de aspirantes.
