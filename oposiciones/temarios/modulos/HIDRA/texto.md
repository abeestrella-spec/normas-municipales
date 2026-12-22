## 1. El agua: lo básico

| Propiedad | Dato |
|---|---|
| **Densidad** | **1 kg/l**, o 1.000 kg/m³. El agua es **incompresible** a efectos prácticos |
| **Peso específico** | Densidad por gravedad (9,8 m/s²): 1 kgf/l |
| **Viscosidad** | Resistencia de unas capas a deslizar sobre otras. En los líquidos **baja al calentarse** |

Para evaporar agua hay dos caminos: **subir la temperatura** o **bajar la presión**. El segundo es el que provoca la **cavitación**.

## 2. Presión, caudal y velocidad

- **Presión:** fuerza por superficie. **1 bar ≈ 1 kg/cm² ≈ 10 metros de columna de agua**.
- **Caudal:** volumen por tiempo (l/min).
- **Velocidad:** 1 m/s son **3,6 km/h**. En la manguera va a unos 1 a 9 m/s. Al salir de la lanza, a unos 125 a 135 km/h.

| Presión | Dónde está su cero |
|---|---|
| **Absoluta** | En el vacío total |
| **Relativa o manométrica** | En la presión **atmosférica** |

Relativa = absoluta menos atmosférica. El **manómetro** mide la relativa. El **barómetro** mide la atmosférica, que es una presión absoluta (cayó en 2023).

## 3. Continuidad y Bernoulli

**Continuidad:** el caudal es el mismo en toda la manguera. **Q = S × v**. En lo estrecho, el agua corre **más**.

| Comparación, mismo caudal | Velocidad |
|---|---|
| 25 mm frente a 70 mm | **7,8 veces** mayor |
| 25 mm frente a 45 mm | **3,2 veces** mayor |
| 45 mm frente a 70 mm | **2,4 veces** mayor |

**Bernoulli:** sin pérdidas, la suma de tres energías es **constante**: **altura**, **presión** y **velocidad** (cinética). Si una sube, otra baja. Altura más presión se llama altura **piezométrica**.

## 4. Laminar o turbulento

**Reynolds** compara fuerzas de **inercia** con fuerzas **viscosas**. No tiene unidades.

| Número de Reynolds | Régimen |
|---|---|
| Menos de **2.300** | **Laminar**: ordenado |
| De 2.300 a 4.000 | Transición |
| Más de **4.000** | **Turbulento** |

En nuestras mangueras va de **40.000 a 600.000**: **siempre turbulento**. Cayó en 2026.

## 5. Pérdida de carga

Es la energía que se gasta en **rozamiento**. Solo existe si el agua **se mueve**.

- **Lineal:** a lo largo de la manguera.
- **Singular:** en válvulas, codos, reducciones y bifurcaciones. Suele despreciarse.

| Factor | Efecto |
|---|---|
| **Longitud** | Proporcional |
| **Velocidad** | Al **cuadrado** |
| **Diámetro** | Inversa, a la **quinta** potencia |
| Rugosidad y viscosidad | También influyen |

> **Trampa típica:** el agua **no va más despacio** al avanzar. Lo que baja es la **presión**.

**Tabla oficial: pérdida en bar por cada tramo de 20 m**

| Diámetro | 100 l/min | 150 | 230 | 360 | 475 | 550 |
|---|---|---|---|---|---|---|
| **25 mm** | 0,7 | 1,5 | 3,8 | 8,2 | | |
| **45 mm** | 0,1 | 0,1 | **0,3** | 0,6 | 0,9 | 1,2 |
| **70 mm** | | | | | 0,1 | 0,1 |

| Diámetro | 750 l/min | 950 | 1.400 | 1.900 | 2.500 | 3.000 |
|---|---|---|---|---|---|---|
| **45 mm** | 2,3 | 3,3 | 6,6 | | | |
| **70 mm** | 0,3 | 0,5 | 0,9 | 1,5 | 2,8 | 4,0 |

## 6. Ecuación de línea

La fórmula que más vas a usar:

**PB = PL + AG + PC**

| Letra | Qué es |
|---|---|
| **PB** | Presión en **bomba** |
| **PL** | Presión en **lanza** (6 o 7 bar) |
| **AG** | **Altura geométrica**. Positiva si la lanza está más alta que la bomba |
| **PC** | **Pérdidas de carga** |

**Ejemplo resuelto.** Lanza de 6 bar con 230 l/min. Tres tramos de 45 mm. La lanza está 10 metros más alta.

1. PL = 6 bar.
2. AG = 10 metros = 1 bar.
3. PC = 3 tramos × 0,3 = 0,9 bar.
4. **PB = 7,9 bar.**

Si la lanza estuviera 10 metros **más baja**, serían 6 − 1 + 0,9 = **5,9 bar**.

Con un tendido muy sinuoso y caudales altos, se añaden **1 o 2 bar**.

## 7. Bombas

| Grupo | Cómo funciona | Tipos |
|---|---|---|
| **Volumétricas** | Empujan con cámaras. **Poco caudal**, mucha presión | Pistón, membrana, engranajes |
| **Rotodinámicas** | Un **rodete** da velocidad, que se convierte en presión | Centrífuga, axial, heliocentrífuga |

| Rotodinámica | El agua sale |
|---|---|
| **Centrífuga** | **Perpendicular** al eje |
| **Axial** | **Paralela** al eje |
| **Heliocentrífuga** | En un ángulo intermedio |

La de bomberos es la **centrífuga**. Sus piezas: el **rodete**, con álabes, y la **carcasa**, en forma de **voluta**. El rodete da velocidad y la voluta la transforma en **presión**.

| | Baja presión ("presión normal") | Alta presión |
|---|---|---|
| Valor | Hasta **12 a 16 bar** | Unos **40 bar** o más |
| Caudal | Grande | Pequeño |

La norma es la **UNE-EN 1028**.

**Curva de la bomba:** relaciona **presión y caudal**. Hay una por cada régimen de giro.

## 8. Cavitación

La presión absoluta baja por debajo de la **presión de vapor**. El agua se hace **burbujas**, que luego estallan al llegar a una zona de más presión.

- Se **forman** a la **entrada** del rodete, donde hay menos presión.
- **Colapsan** sobre todo a la **salida**.
- Daños: "bocados" en el metal, ruido y vibración. Hasta unos 1.000 bar en un punto.

**Cuándo hay más riesgo:** al aspirar, con la válvula del tanque cerrada o la entrada obstruida, y en bombeo en serie.

**Qué hacer:** **bajar revoluciones** y **reducir el caudal**, por ejemplo cerrando lanzas.

## 9. Aspiración y cebado

Quien sube el agua es la **presión atmosférica**. Hacen falta **mangotes**, **válvula de pie** (con antirretorno) y **dos cuerdas**.

| Ayuda a aspirar | Perjudica |
|---|---|
| Más presión atmosférica | Más caudal |
| Mangote más ancho | Más altura y más longitud |
| | Agua más **caliente** |
| | Rugosidad, curvas y obstrucciones |

**Manovacuómetro de entrada:** norma general, no bajar de **−0,8 bar**. El CBCM recomienda **−0,7 bar**.

> **Trampa típica:** −0,8 es la norma general y −0,7 es la recomendación del CBCM.

En la práctica, la altura máxima de aspiración es de **6 a 7 metros** (cayó en 2019).

**Cebado:** llenar de agua la bomba vacía. La centrífuga **no puede** hacer el vacío por sí sola. Lo hace el **cebador**, que es una bomba **volumétrica**.

## 10. Curva de la instalación y bombeo en serie

- **Curva que sube rápido:** instalación exigente. Pide **más** presión para el mismo caudal.
- **Curva que sube despacio:** instalación mejor.
- **Lanza más alta:** toda la curva se desplaza hacia arriba.
- **Punto de funcionamiento:** el **cruce** entre la curva de la bomba y la de la instalación.

**Bombas en serie:** la salida de una va a la **aspiración** de la otra. El **caudal es el mismo** y las **presiones se suman**. Cayó en 2026.

## 11. La lanza

Controla la **apertura**, el **caudal** y el **efecto**. El CBCM la divide en **5 bloques**:

| Bloque | Piezas |
|---|---|
| 1 | Racor de giro libre y filtro |
| 2 | Empuñadura |
| 3 | Apertura y cierre, y cuerpo principal |
| 4 | Corona selectora de **caudal** y tubo de descarga |
| 5 | Deflector, manguito de **efectos**, bumper y corona dentada |

- Maneral: **adelante cierra**, **atrás abre**.
- Selector de caudal: a la **izquierda aumenta**, y al final está la limpieza o **FLUSH**.
- Efecto: a la **derecha**, chorro sólido. A la **izquierda**, cortina.

**Norma UNE-EN 15182:** chorro **recto** o **pulverizado**. El pulverizado estrecho tiene un mínimo de **30°** y el ancho, un mínimo de **100°**.

| Tipo de lanza | Caudal |
|---|---|
| 1 | Cambia con el chorro |
| 2 | Constante |
| **3** | Constante y **seleccionable**. La más frecuente |
| 4.1 | Presión constante |
| 4.2 | Seleccionable, a presión constante |

- **PN:** máxima presión de trabajo aceptable. **PR:** presión de referencia, hoy **6 bar**.
- Las mixtas son PN16, con un caudal máximo de 1.000 l/min. Las de alta presión, PN40.

**Reacción en lanza:** es la **tercera ley de Newton**. Fr = 0,22563 × caudal × √PL, en newtons. Con 150 l/min a 7 bar se nota una fuerza de unos 10 kg.

## 12. Espumas

**Espuma = agua + espumógeno + aire.** Con solo agua y espumógeno hay **espumante**.

Actúa por **sofocación** y **refrigeración**.

| | Clase A | Clase B |
|---|---|---|
| Fuego | Sólidos con brasa | Líquidos |
| Comportamiento | Óleo-**fílico**: entra en el material | Óleo-**fóbico**: repele el combustible |
| Viscosidad | Poca | Mucha |

- **AFFF:** forma una película acuosa. Para líquidos **no polares** (hidrocarburos).
- **AR:** resistente al alcohol. Para líquidos **polares**.
- **Tasa de aplicación:** caudal de espumante por **metro cuadrado**.
- El **proporcionador** mezcla. Los portátiles aspiran por efecto **Venturi**.

| Expansión | Relación | Lanza |
|---|---|---|
| **Baja** | Hasta **20:1** | 6 a 7 bar. Compacta, llega más lejos |
| **Media** | De **20:1 a 200:1** | 3 a 4 bar. Ligera, la mueve el viento |
| **Alta** | De **200:1 a 2.000:1** | |

> **Ojo con la norma citada:** en 2023, en la Comunidad de Madrid, preguntaron la baja expansión según la **UNE 23603** y la respuesta fue "entre 3 y 30". El temario de 2026 dice hasta 20:1.

## 13. Otros datos que ya cayeron

- Un caballo de vapor son **735,5 W**.
- 1 atm = 101,325 kPa = 760 mm Hg = 10,32 m.c.a. = 14,7 psi.
- La **segunda ley de Newton** define la fuerza: es proporcional a la aceleración.
- El **humectante** reduce la tensión superficial y hace que el agua penetre más.
- Por la norma de lanzas, el alcance **efectivo** es menor que el máximo.

## Para recordar

- PB = PL + AG + PC. Diez metros, un bar.
- Estrecho, rápido. Rápido, más pérdida.
- Serie: mismo caudal, presiones sumadas.
- Cavita: baja revoluciones y cierra lanzas.
- Espuma: agua, espumógeno y aire.
