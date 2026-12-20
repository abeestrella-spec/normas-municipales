# Supuestos prácticos de Word y Excel (módulo OFI)

Diez supuestos para practicar **con el ordenador delante**. Siguen el estilo de los exámenes oficiales:
- **Sacyl y Junta** preguntan el supuesto **en forma de test** (¿qué ruta?, ¿qué fórmula?), con penalización de **-1/4** por error.
- **Ayuntamiento de Salamanca** hace un **ejercicio práctico en el ordenador** (tercer ejercicio de 2022: Word 40 %, Excel 40 %, administración electrónica 20 %, 60 minutos). Los supuestos 1, 2, 3, 6, 8 y 9 se inspiran en ese examen.

Rutas para **Microsoft 365 en español**. Entre corchetes, el nombre en la versión 2013 cuando cambia. Marcas: **[PO]** = coincide con una plantilla oficial; **(no verificado)** = no comprobado en la ayuda oficial en esta sesión. Los datos de pacientes y ventas son **inventados**.

---

## Supuesto 1 (Word). Dar formato a un reglamento

**Enunciado.** En el Registro del Ayuntamiento te pasan un borrador de reglamento de 3 páginas. Debes dejarlo así:
1. Todo el texto en **Arial 12**, **interlineado 1,5**, **sangría de primera línea de 2 cm**, **justificado**, espaciado **anterior 12 pto** y **posterior 24 pto**.
2. Márgenes predefinidos **Moderado**.
3. **Borde de página**: triple línea fina solo a la **izquierda y derecha**.
4. **Marca de agua** con el texto **EXAMEN**, Arial 60, color automático **semitransparente**, distribución **horizontal**.

**Datos.** Documento `REGLAMENTO.docx` en la carpeta MATERIAL. Hay que guardarlo como `EJERCICIOWORD.docx` en la carpeta EXAMEN.

**Solución paso a paso.**
1. **Ctrl + E** (versión española; no verificado) o Inicio > Edición > Seleccionar > **Seleccionar todo**.
2. Inicio > Fuente: **Arial**, **12**.
3. Abrir el cuadro **Párrafo** (iniciador del grupo Párrafo en Inicio): ficha **Sangría y espacio**:
   - Alineación: **Justificada**.
   - Sangría **Especial: Primera línea**, **En: 2 cm**.
   - Espaciado **Anterior: 12 pto**, **Posterior: 24 pto**.
   - Interlineado: **1,5 líneas**. Aceptar.
4. **Disposición > Configurar página > Márgenes > Moderado**.
5. **Diseño > Fondo de página > Bordes de página** > ficha **Borde de página**: Valor **Personalizado**, Estilo **triple línea**; en la **Vista previa** hacer clic para quitar el borde de arriba y el de abajo y dejar solo izquierda y derecha. Aceptar.
6. **Diseño > Fondo de página > Marca de agua > Marcas de agua personalizadas** > **Marca de agua de texto**: Texto **EXAMEN**, Fuente **Arial**, Tamaño **60**, Color **Automático**, marcar **Semitransparente**, Distribución **Horizontal**. Aceptar [PO: la marca de agua está en Diseño].
7. **Archivo > Guardar como** (F12) > carpeta EXAMEN > nombre `EJERCICIOWORD` > tipo **Documento de Word (.docx)**.

**Errores frecuentes.**
- Buscar la marca de agua en **Insertar** o en **Disposición**: está en **Diseño** [PO, 2 veces].
- Poner la sangría con la **tecla Tab** o con espacios: no es una sangría de primera línea y el corrector lo nota.
- Confundir **interlineado** (espacio entre líneas) con **espaciado** (espacio antes y después del párrafo).
- Hacer los márgenes con la regla "a ojo" en lugar de elegir **Moderado**.
- Guardar en la carpeta equivocada o con otro nombre: en el Ayuntamiento **solo se corrige lo que está en EXAMEN**.

---

## Supuesto 2 (Word). Pies distintos en páginas pares e impares, nota, hipervínculo y tabla de contenido

**Enunciado.** Sobre el documento del supuesto 1:
1. En las páginas **impares**, número de página en el **pie**, **centrado**, en **números romanos** y dentro de un **círculo**.
2. En las páginas **pares**, el texto "ADMINISTRACIÓN ELECTRÓNICA" en el **encabezado**, alineado a la **derecha**.
3. Una **nota al final** en la palabra "PROPUESTA" del título, con el texto en negrita "Elaborada por la Comisión Técnica de Administración Digital."
4. Un **hipervínculo** en "Dirección electrónica" a `https://www.aytosalamanca.gob.es`.
5. Estilo **Título 1** a los capítulos y **Título 2** a los artículos.
6. Al principio, en **página independiente**, una **tabla de contenido** con formato **Sencillo**, número de página a la derecha con **puntos** de relleno y **dos niveles**.

**Solución paso a paso.**
1. **Doble clic en el margen inferior** de la página 1 para abrir el pie [PO]. En la ficha **Encabezado y pie de página**, marcar **Páginas pares e impares diferentes**.
2. En el pie de una página impar: **Número de página > Final de página >** elegir un diseño de **círculo** centrado. Después **Número de página > Formato del número de página** > Formato **I, II, III...** Aceptar.
3. Ir al encabezado de una página **par**: escribir ADMINISTRACIÓN ELECTRÓNICA y alinear a la derecha (Inicio > Alinear a la derecha). **Cerrar encabezado y pie de página**.
4. Poner el cursor detrás de "PROPUESTA" > **Referencias > Notas al pie > Insertar nota al final** (Ctrl + Alt + D [MS]). Escribir el texto y ponerlo en **negrita**.
5. Seleccionar "Dirección electrónica" > **Insertar > Vínculos > Vínculo** > Dirección: `https://www.aytosalamanca.gob.es` > Aceptar.
6. Poner el cursor en cada título de capítulo > Inicio > Estilos > **Título 1**; cada artículo > **Título 2**. Si el estilo cambia el espaciado, volver a poner 12/24 en Párrafo (o **modificar el estilo**: clic derecho sobre el estilo > Modificar).
7. Cursor al principio del documento > **Insertar > Salto de página** (o Ctrl + Intro) y subir a la página en blanco.
8. **Referencias > Tabla de contenido > Tabla de contenido personalizada**: Formatos **Sencillo**, marcar **Mostrar números de página** y **Alinear números de página a la derecha**, Carácter de relleno **.......**, Mostrar niveles **2**. Aceptar.
9. Al terminar todos los cambios: clic en la tabla > **Actualizar tabla > Actualizar toda la tabla** (o F9).

**Errores frecuentes.**
- No marcar **Páginas pares e impares diferentes**: lo que pones en una página sale en todas.
- Escribir el número de página "a mano": no se actualiza. Hay que insertar el **campo** Número de página [PO].
- Usar **nota al pie** cuando piden **nota al final** (o al revés).
- Crear la tabla de contenido **sin aplicar los estilos Título 1 y 2**: sale vacía o incompleta.
- Olvidar **actualizar** la tabla al final, con números de página desfasados.

---

## Supuesto 3 (Word). Tabulaciones, convertir texto en tabla y una página horizontal

**Enunciado.**
1. En las líneas "Dirección electrónica: aytosalamanca.gob.es", "Titular: Ayuntamiento de Salamanca"..., aplicar una **tabulación izquierda a 3 cm** para el concepto y una **derecha a 16 cm con relleno de guion bajo** para el valor.
2. Convertir en tabla el texto "Serán canales de acceso: / Acceso electrónico. / Atención presencial. / Atención telefónica." con **3 columnas de 5 cm**; la **fila superior** ocupa las 3 columnas y va **centrada en horizontal y vertical**; la **fila inferior** sombreada en gris con letra **blanca**; la tabla **centrada** en la página.
3. Poner en **horizontal** solo las páginas del Capítulo I, con **alineación vertical centrada**.

**Solución paso a paso.**
1. Escribir cada línea así: **Tab** + concepto + **Tab** + valor. Seleccionar las líneas > cuadro **Párrafo > Tabulaciones**:
   - Posición **3 cm**, Alineación **Izquierda**, Relleno **Ninguno** > **Fijar**.
   - Posición **16 cm**, Alineación **Derecha**, Relleno **4 ____** (guion bajo) > **Fijar** > Aceptar.
2. Tabla:
   - Escribir el título en una línea y los tres canales en la siguiente separados por **tabulaciones**. Seleccionar > **Insertar > Tabla > Convertir texto en tabla** > 3 columnas, separar en **Tabulaciones**.
   - Seleccionar la tabla > ficha **Disposición** (de tabla) > **Ancho: 5 cm**.
   - Seleccionar la fila superior > Disposición > **Combinar celdas** > **Alinear en el centro** (el botón central de los nueve de Alineación).
   - Seleccionar la fila inferior > **Diseño de tabla > Sombreado** > gris; Inicio > Color de fuente > **blanco**.
   - Seleccionar la tabla > Inicio > **Centrar** (o Disposición > Propiedades > Tabla > Alineación **Centro**).
3. Página horizontal en medio de un documento vertical:
   - Seleccionar desde el título hasta el final del Capítulo I.
   - **Disposición > Configurar página** (iniciador) > ficha **Márgenes** > Orientación **Horizontal** > **Aplicar a: Texto seleccionado**. Word crea solo los **saltos de sección**.
   - En la ficha **Diseño** de ese cuadro: **Alineación vertical: Centrada** > Aplicar a: **Esta sección**.

**Errores frecuentes.**
- Alinear con la barra espaciadora: al cambiar la fuente se descuadra todo.
- Elegir tabulación **izquierda** a 16 cm: el texto no queda pegado al margen derecho.
- Usar **Disposición > Orientación** sin seleccionar el texto: gira **todo** el documento. Hace falta una **sección** propia (saltos de sección "Página siguiente").
- Buscar Combinar celdas en Insertar: está en la ficha contextual **Disposición** de la tabla [en 2013, Herramientas de tabla > Presentación] [PO].

---

## Supuesto 4 (Word). Cartas de citación con combinar correspondencia

**Enunciado.** El centro de salud debe enviar 120 cartas de citación para la campaña de vacunación. Tienes la carta modelo en Word y la lista de pacientes en Excel (`citas.xlsx`, hoja "Citas", columnas: Nombre, Apellidos, Dirección, CP, Localidad, Fecha, Hora, Sexo). Quieres que la carta diga "Estimado" o "Estimada" según el sexo.

**Solución paso a paso.**
1. Abrir la carta modelo > **Correspondencia > Iniciar combinación de correspondencia > Cartas**.
2. **Seleccionar destinatarios > Usar una lista existente** > `citas.xlsx` > hoja **Citas$** > marcar "La primera fila de datos contiene encabezados de columna".
3. (Opcional) **Editar lista de destinatarios** para filtrar o desmarcar a quien no debe recibirla.
4. Situar el cursor donde va la dirección > **Bloque de direcciones**, o **Insertar campo combinado** > «Nombre» «Apellidos», «Dirección», «CP» «Localidad».
5. Saludo según el sexo: **Reglas > Si... Entonces... Si no...**: Campo **Sexo**, Comparación **Igual a**, Comparar con **M**; Insertar este texto **Estimada**; De lo contrario **Estimado**.
6. En el texto: "le citamos el día «Fecha» a las «Hora»".
7. **Vista previa de resultados** y pasar por varios registros con las flechas para **comprobar que los campos se rellenan bien** [PO].
8. **Finalizar y combinar > Editar documentos individuales** (crea un documento con las 120 cartas) o **Imprimir documentos**.

**Errores frecuentes.**
- Pensar que hacen falta "dos cartas": hace falta **una carta modelo y una base de datos** (origen de datos) [PO].
- Escribir los signos « » a mano: no es un campo, no se rellena.
- Fechas que salen como 45667 o en formato americano: es el número de serie de Excel; se corrige con un **modificador de campo** (`\@ "dd/MM/yyyy"`) o dando formato de texto en el Excel (no verificado el método recomendado).
- Saltarse la **vista previa** y descubrir el error con las 120 cartas impresas.

---

## Supuesto 5 (Excel). Lista de espera: contar, promediar y porcentajes

**Enunciado.** La hoja "Espera" recoge 10 pacientes de consultas externas. Calcula lo que se pide.

**Datos.**

| | A | B | C | D | E |
|---|---|---|---|---|---|
| 1 | Código | Servicio | Prioridad | Espera (días) | % sobre total |
| 2 | P-001 | Traumatología | PREFERENTE | 35 | |
| 3 | P-002 | Oftalmología | ORDINARIA | 92 | |
| 4 | P-003 | Traumatología | ORDINARIA | 120 | |
| 5 | P-004 | Dermatología | PREFERENTE | 18 | |
| 6 | P-005 | Oftalmología | PREFERENTE | 40 | |
| 7 | P-006 | Cardiología | ORDINARIA | 75 | |
| 8 | P-007 | Traumatología | PREFERENTE | 22 | |
| 9 | P-008 | Dermatología | ORDINARIA | 64 | |
| 10 | P-009 | Cardiología | PREFERENTE | 15 | |
| 11 | P-010 | Oftalmología | ORDINARIA | 58 | |
| 12 | | | **TOTAL** | | |

**Preguntas y solución.**

| # | Qué se pide | Fórmula | Resultado |
|---|---|---|---|
| 1 | Total de días en D12 | `=SUMA(D2:D11)` | 539 |
| 2 | Número de pacientes PREFERENTES | `=CONTAR.SI(C2:C11;"PREFERENTE")` [PO: misma estructura] | 5 |
| 3 | Espera media | `=PROMEDIO(D2:D11)` [PO] | 53,9 |
| 4 | Espera media de los preferentes | `=PROMEDIO.SI(C2:C11;"PREFERENTE";D2:D11)` | 26 |
| 5 | Pacientes de Traumatología con más de 30 días | `=CONTAR.SI.CONJUNTO(B2:B11;"Traumatología";D2:D11;">30")` [PO: misma estructura] | 2 |
| 6 | Días de espera sumados de Oftalmología | `=SUMAR.SI(B2:B11;"Oftalmología";D2:D11)` | 190 |
| 7 | % de cada paciente sobre el total, en E2, para arrastrar hasta E11 | `=D2/$D$12` y formato Porcentaje [PO: `=F12/$F$21`] | E2 = 6,49 % |
| 8 | Puesto de P-001 ordenando de mayor a menor espera | `=JERARQUIA.EQV(D2;$D$2:$D$11)` [PO] | 7 |
| 9 | En F2, "REVISAR" si espera más de 60 días; si no, "EN PLAZO" | `=SI(D2>60;"REVISAR";"EN PLAZO")` | EN PLAZO |
| 10 | Sombrear en gris las esperas mayores de 60 | Seleccionar D2:D11 > Inicio > **Formato condicional > Resaltar reglas de celdas > Es mayor que** > 60 > formato con relleno gris [PO] | Se sombrean 4 celdas (92, 120, 75, 64) |

**Errores frecuentes.**
- Separar los argumentos con **coma**: `=CONTAR.SI(C2:C11,"PREFERENTE")` da error en Excel en español [PO].
- Poner el texto con comillas simples o sin comillas: `"PREFERENTE"` va entre **comillas dobles** [PO].
- Escribir `=MEDIA(...)`: esa función **no existe**; da **#¿NOMBRE?**.
- En el porcentaje, usar `=D2/D12` y arrastrar: en E3 sale `=D3/D13` (celda vacía) → **#¡DIV/0!**. El total debe ir **absoluto** (`$D$12`).
- En SUMAR.SI.CONJUNTO, poner el rango de suma al final como en SUMAR.SI: en .CONJUNTO **va primero** [PO].
- En el criterio "mayor que", escribir `>30` sin comillas: el criterio con operador va **entre comillas** `">30"`; si se compara con una celda, se une con &: `">"&G1` [PO].

---

## Supuesto 6 (Excel). Códigos, comisiones y totales con funciones de texto, búsqueda y lógicas

**Enunciado** (inspirado en el Ayuntamiento de Salamanca 2022). En la hoja VENTAS:
1. Columna **REFERENCIA** con formato **PPP-MM**: tres primeras letras de la provincia en **mayúsculas**, un guion y el **número del mes** de la fecha.
2. Columna **COMISIÓN**: el porcentaje de cada provincia según la hoja PARAMETROS.
3. Columna **COBRO**: venta más comisión, con **dos decimales sin redondeo**.
4. Columna **TOTAL**: si el cobro supera el **umbral** de PARAMETROS, se suma el **plus**; si no, queda igual.
5. Dar el nombre **CUANTIAS** al rango de ventas y formato **moneda con 3 decimales** y símbolo €.

**Datos.**

Hoja VENTAS:

| | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|
| 1 | FECHA | PROVINCIA | VENTA | REFERENCIA | COMISIÓN | COBRO | TOTAL |
| 2 | 15/03/2026 | Salamanca | 980,00 | | | | |
| 3 | 07/11/2026 | Ávila | 455,55 | | | | |

Hoja PARAMETROS: A2:B6 = Ávila 2 % · Burgos 3 % · León 2,5 % · Salamanca 4 % · Zamora 1,5 %. **E2** = Umbral 1.000 €. **E3** = Plus 50 €.

**Solución paso a paso.**
1. D2: `=MAYUSC(IZQUIERDA(B2;3))&"-"&MES(A2)` → **SAL-3**; en D3 → **ÁVI-11**. (Misma idea que la pregunta oficial `=MAYUSC(IZQUIERDA(B29;2)&"-"&A29)` [PO].)
2. E2: `=BUSCARV(B2;PARAMETROS!$A$2:$B$6;2;FALSO)` → 4 %. La referencia a otra hoja lleva **!** [PO] y el rango va en **absoluto** para poder arrastrar. Con BUSCARX: `=BUSCARX(B2;PARAMETROS!$A$2:$A$6;PARAMETROS!$B$2:$B$6)`.
3. F2: `=TRUNCAR(C2*(1+E2);2)` → 980 × 1,04 = **1.019,20**; F3 → 455,55 × 1,02 = 464,661 → **464,66** (TRUNCAR corta; REDONDEAR daría 464,66 también aquí, pero con 464,666 daría 464,67).
4. G2: `=SI(F2>PARAMETROS!$E$2;F2+PARAMETROS!$E$3;F2)` → **1.069,20**; G3 → **464,66**.
5. Seleccionar C2:C3 (todos los datos numéricos) > escribir **CUANTIAS** en el **Cuadro de nombres** y pulsar Intro (o Fórmulas > Definir nombre). Después **Ctrl + 1** > Número > **Moneda** > Posiciones decimales **3** > Símbolo **€**.
6. Copiar D2:G2 hacia abajo con **doble clic en el controlador de relleno** [PO].

**Errores frecuentes.**
- `=MAYUSC(IZQUIERDA(B2;3);"-";MES(A2))`: MAYUSC solo admite **un** argumento [PO, caso de `=EXTRAE(MAYUSC(B23;1;2))`]. Se une con **&** o con CONCATENAR.
- BUSCARV **sin FALSO**: hace coincidencia aproximada y, si la lista no está ordenada, devuelve una provincia equivocada.
- Rango de búsqueda **relativo** (`PARAMETROS!A2:B6`): al arrastrar se desplaza y aparece **#N/A**.
- Usar REDONDEAR cuando piden "sin redondeo": la función es **TRUNCAR**.
- Escribir el umbral (1000) dentro de la fórmula: si cambia el parámetro, la fórmula queda mal. Se referencia la celda **$E$2**.

---

## Supuesto 7 (Excel). Ordenar, filtrar, subtotales y ver la hoja cómodamente

**Enunciado.** Con la tabla del supuesto 5:
1. Ordenar por **Servicio** (A-Z) y, dentro de cada servicio, por **Espera** de mayor a menor.
2. Obtener la **espera mínima** por servicio con **subtotales**. Después, la **máxima** y el **número de pacientes**.
3. Mostrar solo los **3 pacientes con más espera**.
4. Que la fila de títulos **siempre se vea** al bajar por la hoja.
5. Ver a la vez este libro y el libro "Espera_2025" en dos mitades de la pantalla.

**Solución paso a paso.**
1. Clic dentro de los datos > **Datos > Ordenar** > "Mis datos tienen encabezados" > Ordenar por **Servicio**, **A a Z** > **Agregar nivel** > Luego por **Espera (días)**, **De mayor a menor** > Aceptar.
2. **Datos > Esquema > Subtotal** > **Para cada cambio en: Servicio** > **Usar función: Mín** > **Agregar subtotal a: Espera (días)** > Aceptar [PO]. Resultado: Cardiología 15, Dermatología 18, Oftalmología 40, Traumatología 22. Para la máxima, repetir con **Máx** (Cardiología 75, Dermatología 64, Oftalmología 92, Traumatología 120) [PO]; para el número, **Cuenta** (2, 2, 3, 3) [PO]. Para añadir un segundo subtotal sin borrar el primero, desmarcar "Reemplazar subtotales actuales" (no verificado el rótulo exacto). Los botones **1, 2, 3** de la izquierda contraen el esquema.
3. Quitar los subtotales (Subtotal > **Quitar todos**) > **Datos > Filtro** > flecha de Espera > **Filtros de número > Diez mejores** > **Superiores 3 elementos** > Aceptar.
4. **Vista > Inmovilizar > Inmovilizar fila superior** [PO].
5. Abrir los dos libros > **Vista > Ventana > Organizar todo > Vertical** > Aceptar [PO].

**Errores frecuentes.**
- Hacer subtotales **sin ordenar antes**: Excel crea un subtotal cada vez que cambia el servicio y salen grupos repetidos [PO].
- Elegir en "Para cada cambio en" el campo numérico (Espera) en vez del que agrupa (Servicio).
- Confundir **Inmovilizar** (la fila se ve en pantalla) con **Imprimir títulos** (la fila sale en cada página impresa) [PO].
- Para fijar las **dos** primeras filas, seleccionar la fila 2: hay que seleccionar la **fila 3** [PO].
- Pensar que el filtro borra filas: solo las **oculta**.

---

## Supuesto 8 (Excel). Tabla dinámica y gráfico

**Enunciado.** Con la tabla del supuesto 5 (sin subtotales):
1. Crear una tabla dinámica en una hoja nueva llamada TABLA1 con el **promedio de espera** por **servicio** (filas) y **prioridad** (columnas).
2. Quitar los **totales generales**.
3. Mostrar "-" en lugar de los errores.
4. Crear un **gráfico circular 3D** con el **número de pacientes por servicio**, mostrando **solo el porcentaje**, leyenda **abajo** y **sin título**.
5. En otra tabla con las ventas del supuesto 6, mostrar los cobros **agrupados por año y mes** y con un **filtro por provincia**.

**Solución paso a paso.**
1. Clic dentro de los datos > **Insertar > Tabla dinámica** > comprobar el rango A1:D11 > **Nueva hoja de cálculo** > Aceptar [PO]. Renombrar la hoja (doble clic en la pestaña) como **TABLA1**. En el panel de campos [PO]:
   - **Filas**: Servicio. **Columnas**: Prioridad. **Valores**: Espera (días).
   - Clic en "Suma de Espera" > **Configuración de campo de valor** > **Promedio**.

   Resultado:

   | Servicio | ORDINARIA | PREFERENTE | Total general |
   |---|---|---|---|
   | Cardiología | 75 | 15 | 45 |
   | Dermatología | 64 | 18 | 41 |
   | Oftalmología | 75 | 40 | 63,33 |
   | Traumatología | 120 | 28,5 | 59 |
   | **Total general** | 81,8 | 26 | 53,9 |

2. **Diseño > Totales generales > Desactivado para filas y columnas**, o clic derecho en "Total general" > **Quitar total general** [PO: ambas valen].
3. Clic derecho en la tabla > **Opciones de tabla dinámica** > ficha **Diseño y formato** > marcar **Para valores erróneos, mostrar:** y escribir **-** [PO].
4. Crear otra tabla dinámica con Servicio en **Filas** y Código en **Valores** (sale **Cuenta de Código**). Clic en la tabla > **Análisis de tabla dinámica > Gráfico dinámico** > **Circular > Circular 3D**. Después: **+ Elementos de gráfico** > desmarcar **Título**; **Leyenda > Abajo**; **Etiquetas de datos > Más opciones** > marcar **Porcentaje** y desmarcar **Valor**.
5. Tabla dinámica de VENTAS: **Filas**: FECHA (Excel 365 suele agrupar sola por años y meses; si no, clic derecho en una fecha > **Agrupar** > **Años** y **Meses**); **Valores**: Suma de COBRO; **Filtros**: PROVINCIA.
6. Si cambian los datos de origen: **Análisis de tabla dinámica > Actualizar**.

**Errores frecuentes.**
- Dejar la **Suma** en lugar del **Promedio**: los números de texto se cuentan y los numéricos se suman por defecto.
- Intercambiar áreas: lo que va "arriba" es **Columnas**; lo que va "a la izquierda" es **Filas** [PO].
- Borrar las columnas del total general seleccionándolas y pulsando Supr: Excel no deja modificar una parte de la tabla dinámica.
- Elegir **Tabla de datos** en vez de **Etiquetas de datos** para ver los valores en el gráfico [PO].
- Esperar que la tabla se actualice sola al cambiar los datos: hay que pulsar **Actualizar**.
- Para un **campo calculado** (p. ej., "Coste día estancia" = Coste / Días): **Análisis de tabla dinámica > Cálculos > Campos, elementos y conjuntos > Campo calculado** [PO]; no se hace desde "Configuración de campo de valor".

---

## Supuesto 9 (Excel). Preparar la hoja para imprimir, lista desplegable y protección

**Enunciado.** La hoja MISVENTAS tiene 300 filas y 10 columnas. Debes:
1. Imprimir en la primera página solo las **40 primeras filas** y las columnas **A a E**.
2. Que la **fila 1** (títulos) salga en **todas las páginas**.
3. Imprimir las **letras de columna y números de fila**.
4. Poner en el **pie**, a la derecha, "Página X de Y".
5. Que las gráficas salgan en una **página distinta** de la tabla.
6. En la columna PROVINCIA, una **lista desplegable** con las 9 provincias de Castilla y León.
7. **Proteger la hoja** con contraseña, pero dejando que se pueda escribir en la columna PROVINCIA.

**Solución paso a paso.**
1. Seleccionar **A1:E40** > **Disposición de página > Área de impresión > Establecer área de impresión**. (Si se quiere todo pero con salto tras la fila 40 y la columna E: seleccionar F41 > **Saltos > Insertar salto de página**.)
2. **Disposición de página > Imprimir títulos** > ficha **Hoja** > **Repetir filas en extremo superior: $1:$1** [PO].
3. En la misma ficha, marcar **Encabezados de filas y columnas** [PO].
4. En el mismo cuadro, ficha **Encabezado y pie de página** > **Personalizar pie de página** > **Sección derecha**: escribir "Página ", botón **Número de página** (`&[Página]`), " de ", botón **Número de páginas** (`&[Páginas]`) [PO].
5. Seleccionar la primera fila de las gráficas > **Disposición de página > Saltos > Insertar salto de página** [PO]. Comprobar con **Vista > Ver saltos de página** [PO].
6. Escribir las provincias en un rango (por ejemplo, PARAMETROS!H2:H10) > seleccionar la columna PROVINCIA > **Datos > Validación de datos > Configuración > Permitir: Lista > Origen: =PARAMETROS!$H$2:$H$10** > Aceptar [PO].
7. Seleccionar la columna PROVINCIA > **Ctrl + 1 > Proteger** > desmarcar **Bloqueada** > Aceptar. Después **Revisar > Proteger hoja** > contraseña > Aceptar y repetir la contraseña [PO].

**Errores frecuentes.**
- Escribir `$1;$1` (con punto y coma) en lugar de **`$1:$1`** [PO].
- Buscar "Imprimir títulos" en Archivo > Imprimir: está en **Disposición de página** [en 2013 "Diseño de página"].
- Usar **Inmovilizar** para que la fila salga en papel: Inmovilizar solo afecta a la pantalla.
- Proteger la hoja **antes** de desbloquear las celdas editables: ninguna celda queda libre.
- Buscar la validación en **Revisar** o **Fórmulas**: está en **Datos** [PO]. Y la protección está en **Revisar**, no en Datos [PO].

---

## Supuesto 10 (Excel). Diagnosticar errores y cruzar datos con INDICE y COINCIDIR

**Enunciado.** Un compañero te pasa una hoja con estas fórmulas que fallan. Explica el error y corrígelo. Después, obtén el dato del cruce entre una provincia y un mes.

**Datos y solución.**

| Celda | Fórmula | Muestra | Por qué | Corrección |
|---|---|---|---|---|
| H16 | `=K2+G2` (K2 contiene el texto "pendiente") | **#¡VALOR!** | Tipo de argumento no válido: suma un texto [PO] | Poner un número en K2 o `=SI.ERROR(K2+G2;0)` |
| H17 | `=D5/E5` (E5 vacía) | **#¡DIV/0!** | División entre cero o celda vacía | `=SI(E5=0;"";D5/E5)` |
| H18 | `=BUSCARV("Segovia";A2:C10;3;FALSO)` | **#N/A** | Segovia no está en la primera columna | Añadir el dato o `=SI.ERROR(...;"No encontrado")` |
| H19 | `=SUMAA(D2:D10)` | **#¿NOMBRE?** | Nombre de función mal escrito | `=SUMA(D2:D10)` |
| H20 | `=Hoja3!B4` y se borró esa fila | **#¡REF!** | Referencia no válida | Rehacer la referencia |
| C5 | 1.250.000,00 € en una columna estrecha | **#####** | La columna es demasiado estrecha | Doble clic en el borde del encabezado de la columna (autoajustar) |

**Ver qué celdas intervienen en una fórmula** [PO]: seleccionar la celda > **Fórmulas > Auditoría de fórmulas > Rastrear precedentes** (flechas azules). **Quitar flechas** para borrarlas. **Mostrar fórmulas** (Ctrl + `) para ver todas las fórmulas a la vez.

**Cruce de fila y columna** [PO]. Tabla E2:M19: en la columna E las provincias y en la fila 2 los meses. En P3 escribes la provincia y en Q3 el mes. En R4:
`=INDICE(E2:M19;COINCIDIR(P3;E2:E19;0);COINCIDIR(Q3;E2:M2;0))`
- El primer COINCIDIR da la **fila** de la provincia; el segundo, la **columna** del mes; INDICE devuelve el valor del cruce.
- Alternativa con BUSCARV: `=BUSCARV(P3;E2:M19;COINCIDIR(Q3;E2:M2;0);FALSO)` [PO, misma estructura].

**Errores frecuentes.**
- Confundir las definiciones: **#¡VALOR!** = argumentos no válidos; **#¡NULO!** = no hay intersección; **#¿NOMBRE?** = nombre desconocido; **#¡NUM!** = número no válido [PO].
- Usar COINCIDIR sin el **0** final: hace coincidencia aproximada y exige la lista ordenada.
- Pensar que **#####** es un error de la fórmula: solo falta **anchura** de columna.
- Tapar todos los errores con SI.ERROR sin revisar la causa: puede ocultar datos mal metidos.
