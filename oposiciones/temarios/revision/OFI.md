# Revisión OFI (21-12-2026)

Sin norma en el BOE: revisión de coherencia interna y contraste con las plantillas del banco. support.microsoft.com está bloqueado: las marcas [MS] no se han vuelto a comprobar.

## Cambios
| Ubicación | Antes -> después | Motivo |
|---|---|---|
| texto §6.1 y §6.5 | Ctrl + E como búsqueda, contradiciendo §6.4 (seleccionar todo) -> aviso y se recomienda Ctrl + F (no verificado) | coherencia |
| texto §9.2 | "Aumentar sangría Ctrl + M [MS]", contradiciendo §9.1 -> aviso (no verificado) | coherencia |
| texto §5.7 y audio ep1 | Windows + L "5 veces" -> 4 (Q0152, Q0269, Q0720, Q0862) | banco |
| preguntas OFI-N038 | distractor "Ctrl + Mayús + A" (podría poner mayúsculas) -> "Alt + F3" | una sola respuesta correcta |
| preguntas OFI-N039 | Q0576 citada como plantilla -> pregunta oficial (sin plantilla) | banco |
| practicos.md supuesto 8 | "los números de texto se cuentan" -> "los campos de texto se cuentan" | errata |

## Comprobado sin cambios
- preguntas.json (112): respuesta, explicación y unicidad de la respuesta.
- tarjetas.json (215), audio.json (10 episodios) y mapa.md: coherentes con texto.md.
- practicos.md: recalculados los resultados de los supuestos 5 a 8.

## Sin verificar
- Atajos y rutas de Microsoft y de los navegadores, en especial las variantes en español (Ctrl + E, Ctrl + M, Ctrl + D, Ctrl + S, Ctrl + K, Ctrl + G).
- Las ya marcadas "(no verificado)" en el módulo.

## Banco oficial: respuestas sospechosas (no cambiadas)
- Q1154: con 3 bits, plantilla "Cien"; son 8.
- Q1155: velocidad de la CPU, plantilla "Minutos"; son hercios.
- Q1135: "Word no puede ejecutarse en dispositivos móviles"; sí puede (Q1064, misma pregunta, da "entrada/salida").
- Q0907: opciones ilegibles por la extracción; la fórmula esperable sería ="***"&EXTRAE(F2;4;4)&"**". Conviene cotejar con el cuadernillo original.
- Q0762: da como falsa "no puede contener puntos", que es una regla real de Access; la sospechosa de ser falsa es la de las comillas dobles (no verificado).
- Q0784: "no es regla básica", plantilla "Todas son ciertas"; las opciones a y c no son reglas y b sí.
- Q0746: Ctrl + Alt + < para reducir fuente (no verificado).
- Q0737: gateway como "acceso de una máquina a la red local", definición discutible.
