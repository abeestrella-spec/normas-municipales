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
