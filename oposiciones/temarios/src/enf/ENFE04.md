@@TEMA 104 | Estadística descriptiva e inferencial
@@TEXTO
## 1. Variables y escalas de medida

La **estadística descriptiva** resume los datos de una muestra. La **inferencial** extrae conclusiones sobre la población.

| Tipo de variable | Subtipo | Ejemplo |
|---|---|---|
| **Cualitativa** | **Nominal**: categorías sin orden | Grupo sanguíneo, sexo |
| | **Ordinal**: categorías **con orden** | Estadio de una úlcera, dolor leve-moderado-intenso |
| **Cuantitativa** | **Discreta**: números enteros | Número de hijos, de caídas |
| | **Continua**: cualquier valor | Peso, glucemia, temperatura |

> **Trampa típica:** en 2024 el tribunal consideró la escala de **Glasgow** una variable **cuantitativa discreta**. Muchos manuales la tratan como **ordinal**, porque la distancia entre puntos no es igual. Conozca las dos posturas.

La variable **independiente** es la causa o la exposición y la **dependiente**, el efecto que se mide. Una variable **de confusión** se relaciona con las dos y falsea la asociación: el café parece causar cáncer de pulmón porque quien toma más café suele fumar más.

## 2. Medidas de tendencia central, posición y dispersión

**Tendencia central:**

- **Media:** suma dividida entre el número de casos. **Sensible** a los valores extremos.
- **Mediana:** valor central con los datos ordenados. **No** le afectan los extremos. Es la mejor si la distribución es asimétrica.
- **Moda:** valor que más se repite. La única que sirve con variables nominales.

*Ejemplo:* estancias de 2, 3, 3, 4 y 18 días. Media, 6. Mediana, 3. Moda, 3. La mediana describe mejor al paciente típico.

**Posición:** **percentiles** (100 partes), **deciles** (10) y **cuartiles** (4). El percentil 50 es la mediana y también el segundo cuartil. Un niño en el percentil 90 de peso pesa más que el 90 % de los niños de su edad.

**Dispersión:**

| Medida | Qué es |
|---|---|
| Rango o recorrido | Máximo menos mínimo |
| **Varianza** | Media de las desviaciones respecto a la media, elevadas al cuadrado |
| **Desviación típica** | Raíz cuadrada de la varianza. Está en las **mismas unidades** que la variable |
| **Coeficiente de variación** | Desviación típica entre media, en %. **Sin unidades**: compara variables distintas |
| Rango intercuartílico | Percentil 75 menos percentil 25. Acompaña a la mediana |

## 3. Distribuciones: la normal y las demás

La **distribución normal** o campana de **Gauss** es continua, simétrica y **asintótica** al eje. En ella **media, mediana y moda coinciden** (decir lo contrario era la opción falsa en 2023).

| Intervalo | Porcentaje de casos |
|---|---|
| Media ± 1 desviación típica | **68 %** |
| Media ± 2 (1,96) | **95 %** |
| Media ± 3 (2,58 para el 99 %) | **99,7 %** |

La normal **tipificada** tiene media 0 y desviación típica 1. El valor **Z** indica a cuántas desviaciones típicas está un dato de la media.

**Asimetría o sesgo:**

- **A la derecha o positiva:** cola a la derecha. **Moda < mediana < media**.
- **A la izquierda o negativa:** cola a la izquierda. **Media < mediana < moda** (2019).

*Truco:* la **media se va hacia la cola**, porque los extremos la arrastran.

**Curtosis:** grado de apuntamiento. Leptocúrtica (muy apuntada), mesocúrtica (normal) y platicúrtica (plana).

**Otras distribuciones:** **binomial** (éxito o fracaso), **Poisson** (sucesos raros), **t de Student** (muestras pequeñas) y **chi-cuadrado**.

## 4. Representación gráfica

| Gráfico | Para |
|---|---|
| Barras y **sectores** | Cualitativas y discretas |
| **Histograma** y polígono de frecuencias | Cuantitativas **continuas** |
| **Caja y bigotes** | Mediana, cuartiles y valores extremos |
| **Nube de puntos** | Relación entre dos cuantitativas |
| Líneas | Evolución en el tiempo |

En el diagrama de barras hay espacio entre ellas. En el histograma van **juntas**.

## 5. Inferencia e intervalos de confianza

El **error estándar** es la desviación típica dividida entre la raíz del tamaño de la muestra. Mide la precisión de la estimación: cuanto **mayor es la muestra, menor** es el error.

**Intervalo de confianza (IC) del 95 % = media ± 1,96 × error estándar.** Es el rango en el que se espera encontrar el **verdadero valor de la población** con esa confianza. No es el rango en el que está el 95 % de los pacientes.

| Si... | El intervalo... |
|---|---|
| Sube la **confianza** del 95 al 99 % | Se hace **más ancho** (diciembre de 2026) |
| Aumenta la **muestra** | Se hace más estrecho |
| Aumenta la variabilidad | Se hace más ancho |

**Significación a través del intervalo:** si compara **medias** (diferencia) y el intervalo **incluye el 0**, no hay diferencia significativa. Si es un **riesgo relativo u odds ratio** e **incluye el 1**, tampoco.

## 6. Contraste de hipótesis

Se plantea una **hipótesis nula (H₀)**, que afirma que no hay diferencias, y se calcula la probabilidad de obtener lo observado si fuera cierta: el valor **p**.

- **p < 0,05:** se **rechaza** H₀. La diferencia es estadísticamente significativa.
- **p ≥ 0,05:** **no se rechaza** H₀. No significa que se haya demostrado que son iguales.

*Ejemplo de examen:* dos apósitos, p = 0,02 con α = 0,05. Se rechaza H₀ y hay diferencias significativas.

| | H₀ es cierta | H₀ es falsa |
|---|---|---|
| **Se rechaza H₀** | **Error tipo I (α)**: falso positivo | Acierto. **Potencia (1 − β)** |
| **No se rechaza H₀** | Acierto (1 − α) | **Error tipo II (β)**: falso negativo |

> **Trampa típica:** rechazar la nula siendo cierta es error **tipo I**. Un truco: el tipo I es ver algo que no existe. El tipo II, no ver algo que sí existe.

Lo significativo no siempre es importante. La **significación clínica** la decide el tamaño del efecto.

**Error aleatorio y sistemático.** El **aleatorio** se debe al azar y **disminuye al aumentar la muestra**. El **sistemático o sesgo** se debe a un fallo del diseño y **no** mejora con más casos.

## 7. Qué prueba elegir

| Comparación | Paramétrica | No paramétrica |
|---|---|---|
| Dos cualitativas | — | **Chi-cuadrado**. Si hay pocos casos, **Fisher** |
| Dos medias **independientes** | **t de Student** | **U de Mann-Whitney** |
| Dos medias **apareadas** (antes y después) | t de Student apareada | **Wilcoxon** |
| **Tres o más** grupos independientes | **ANOVA** | **Kruskal-Wallis** |
| Tres o más medidas repetidas | ANOVA de medidas repetidas | **Friedman** |
| Relación entre dos cuantitativas | Correlación de **Pearson** | **Spearman** |
| Predecir una cuantitativa | Regresión lineal | |
| Predecir una dicotómica | | Regresión **logística** |
| **Supervivencia** | | **Kaplan-Meier**. Se compara con log-rank |

Las **paramétricas** exigen distribución normal y varianzas parecidas. Con muestras pequeñas (menos de 30) y sin normalidad se usan las no paramétricas. La normalidad se comprueba con **Kolmogorov-Smirnov** o **Shapiro-Wilk**.

*Ejemplo de 2023:* 21 diabéticos repartidos en **cuatro** grupos independientes de ejercicio, midiendo glucemia. Son más de dos grupos y pocos casos: **Kruskal-Wallis**.

El coeficiente de correlación **r de Pearson** va de **−1 a +1**. El signo indica el sentido y el valor absoluto, la fuerza. Un r de −0,9 es más fuerte que uno de +0,5. **Correlación no implica causalidad**.

## Para recordar

- Media: sensible a extremos. Mediana: resistente.
- Sesgo a la izquierda: media < mediana < moda.
- Normal: 68, 95 y 99,7 %.
- Desviación típica: raíz de la varianza.
- Más confianza, intervalo más ancho. Más muestra, más estrecho.
- RR u OR con el 1 dentro: no significativo.
- p < 0,05: se rechaza la nula.
- Tipo I: falso positivo. Tipo II: falso negativo.
- Tres o más grupos: ANOVA o Kruskal-Wallis.
- Antes y después sin normalidad: Wilcoxon.
- Supervivencia: Kaplan-Meier.
@@TARJETAS
[1]
¿Qué tipo de variable es el estadio de una úlcera? | Cualitativa ordinal | Tipos de variables | b
¿Cómo clasificó el tribunal la escala de Glasgow? | Como cuantitativa discreta | Examen de Sacyl de 1-12-2024 | t
¿Qué es una variable de confusión? | La que se relaciona con la exposición y con el efecto y falsea la asociación | Variables | c
[2]
¿A qué medida afectan más los valores extremos? | A la media | Tendencia central | b
¿Qué medida central sirve con variables nominales? | La moda | Tendencia central | c
¿Qué percentil coincide con la mediana? | El 50 | Medidas de posición | b
¿Qué medida compara la dispersión de variables con unidades distintas? | El coeficiente de variación | Medidas de dispersión | c
[3]
¿Qué porcentaje queda entre la media ± 1 desviación típica? | El 68 % | Distribución normal | c
¿Qué orden tienen las medidas en un sesgo a la izquierda? | Media, mediana y moda, de menor a mayor | Examen de Sacyl de 12-5-2019 | c
¿Coinciden media, mediana y moda en la distribución normal? | Sí | Distribución normal | b
[4]
¿Qué gráfico corresponde a una variable continua? | El histograma | Representación gráfica | b
¿Qué representa el diagrama de caja y bigotes? | La mediana, los cuartiles y los valores extremos | Representación gráfica | c
[5]
¿Qué ocurre con el intervalo si la confianza sube del 95 al 99 %? | Se hace más ancho | Examen de Sacyl de 19-12-2026 | c
¿Qué ocurre con el intervalo si aumenta la muestra? | Se hace más estrecho | Intervalos de confianza | c
¿Es significativo un riesgo relativo con intervalo de 0,8 a 1,6? | No, porque incluye el 1 | Intervalos de confianza | t
[6]
¿Qué error se comete al rechazar una hipótesis nula cierta? | Error tipo I | Contraste de hipótesis | b
¿Qué es la potencia de un estudio? | La probabilidad de detectar una diferencia que existe, 1 − β | Contraste de hipótesis | c
¿Qué se concluye con p = 0,02 y α = 0,05? | Se rechaza la hipótesis nula | Examen de Sacyl de 17-10-2026 | b
¿Disminuye el sesgo al aumentar la muestra? | No. Disminuye el error aleatorio | Tipos de error | t
[7]
¿Qué prueba compara dos variables cualitativas? | Chi-cuadrado | Pruebas estadísticas | b
¿Qué prueba no paramétrica compara tres o más grupos independientes? | Kruskal-Wallis | Examen de Sacyl de 22-10-2023 | c
¿Qué prueba no paramétrica compara datos apareados? | Wilcoxon | Pruebas estadísticas | c
¿Para qué sirve Kaplan-Meier? | Para analizar la supervivencia | Examen de Sacyl de 16-4-2023 | c
¿Entre qué valores va la r de Pearson? | Entre −1 y +1 | Correlación | b
@@MAPA
# Estadística
## Variables
### Cualitativas
- Nominal
- Ordinal
### Cuantitativas
- Discreta
- Continua
## Descriptiva
- Media
- Mediana
- Moda
- Desviación típica
- Percentiles
## Normal
- 68, 95 y 99,7 %
- Simétrica
- Sesgo derecha e izquierda
## Inferencia
- Error estándar
- Intervalo de confianza
- Valor p
### Errores
- Tipo I: falso positivo
- Tipo II: falso negativo
- Potencia
## Pruebas
- Chi-cuadrado
- t de Student
- ANOVA
- Mann-Whitney
- Wilcoxon
- Kruskal-Wallis
- Pearson y Spearman
- Kaplan-Meier
@@AUDIO Estadística sin miedo
A: Vamos con estadística. Pocas fórmulas y muchas ideas.
B: Si en una planta un paciente está dieciocho días y los demás tres, ¿qué media doy?
A: Mejor la mediana. La media se deja arrastrar por los extremos.
B: Y si el sesgo es a la izquierda, ¿quién queda primero?
A: La media, luego la mediana y al final la moda. La media siempre se va hacia la cola.
B: Un intervalo de confianza del noventa y nueve por ciento es más estrecho, porque es más preciso.
A: Al revés. Para estar más seguro necesita un intervalo más ancho. Lo preguntaron en diciembre de 2026.
B: Error tipo uno y tipo dos, siempre los cambio.
A: Tipo uno, ver un fantasma: rechaza la nula y era cierta. Tipo dos, no ver el coche que viene.
B: Tengo cuatro grupos pequeños, sin normalidad.
A: Kruskal-Wallis. Con normalidad, ANOVA. Con solo dos grupos, Mann-Whitney o t de Student.
B: Tres ideas para llevarme.
A: Más confianza, más ancho. Tipo uno, falso positivo. Y tres o más grupos, ANOVA o Kruskal-Wallis.
@@PREG
Q!: En una distribución con asimetría positiva o a la derecha se cumple que:
+ Moda < mediana < media.
- Media < mediana < moda.
- Media = mediana = moda.
- Mediana < moda < media.
C: Distribuciones de frecuencias
E: La media se desplaza hacia la cola, que está a la derecha. El segundo orden es el de la asimetría negativa.
Q!: El intervalo de confianza al 95 % de un riesgo relativo es 0,85-1,40. Se concluye que:
+ La asociación no es estadísticamente significativa.
- La exposición es un factor de riesgo significativo.
- La exposición es un factor protector significativo.
- El tamaño de la muestra es excesivo.
C: Intervalos de confianza
E: El intervalo incluye el 1, que indica ausencia de asociación.
Q!: Para comparar la tensión arterial media de los mismos pacientes antes y después de un programa de ejercicio, con distribución normal, se usa:
+ La t de Student para datos apareados.
- La U de Mann-Whitney.
- La prueba de chi-cuadrado.
- El ANOVA de un factor.
C: Pruebas estadísticas
E: Son dos medidas de las mismas personas. Mann-Whitney es para grupos independientes y chi-cuadrado, para cualitativas.
Q: No detectar una diferencia que realmente existe es un error:
+ Tipo II.
- Tipo I.
- Sistemático.
- De confusión.
C: Contraste de hipótesis
E: Se acepta una hipótesis nula que es falsa. Su probabilidad es β.
Q: Los días de ingreso de cinco pacientes son 1, 2, 2, 5 y 15. La mediana es:
+ 2.
- 5.
- 3.
- 15.
C: Medidas de tendencia central
E: Ordenados los datos, el valor central es el tercero, 2. La media es 5.
Q: En una distribución normal, aproximadamente el 95 % de los valores está entre la media y:
+ ± 1,96 desviaciones típicas.
- ± 1 desviación típica.
- ± 0,5 desviaciones típicas.
- ± 3 desviaciones típicas.
C: Distribución normal
E: Con una desviación se abarca el 68 % y con tres, el 99,7 %.
Q: El grupo sanguíneo es una variable:
+ Cualitativa nominal.
- Cualitativa ordinal.
- Cuantitativa discreta.
- Cuantitativa continua.
C: Tipos de variables
E: Son categorías sin orden entre ellas.
Q!: ¿Qué coeficiente de correlación indica una relación lineal más fuerte?
+ −0,90.
- +0,60.
- +0,10.
- −0,30.
C: Correlación de Pearson
E: La fuerza la da el valor absoluto. El signo solo indica el sentido.
Q: La desviación típica es:
+ La raíz cuadrada de la varianza.
- El cuadrado de la varianza.
- La diferencia entre el máximo y el mínimo.
- El valor que más se repite.
C: Medidas de dispersión
E: La diferencia entre extremos es el rango y el valor más repetido, la moda.
Q: Para estudiar si existe relación entre ser fumador (sí o no) y tener flebitis (sí o no) se utiliza:
+ Chi-cuadrado.
- t de Student.
- Correlación de Pearson.
- Kruskal-Wallis.
C: Pruebas estadísticas
E: Son dos variables cualitativas. Las demás requieren al menos una cuantitativa u ordinal.
Q: Aumentar el tamaño de la muestra reduce:
+ El error aleatorio.
- El sesgo de selección.
- La variable de confusión.
- El error sistemático.
C: Tipos de error
E: Los sesgos son fallos del diseño y persisten aunque haya más casos.
