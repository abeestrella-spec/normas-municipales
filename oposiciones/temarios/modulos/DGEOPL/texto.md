## 1. Tema 33. Construcciones geométricas fundamentales. Ángulos en la circunferencia, potencia, eje y centro radical, arco capaz

### Índice
1. Introducción: justificación y relación con el currículo.
2. Fundamentos: elementos, lugar geométrico e instrumentos.
3. Construcciones fundamentales (mediatriz, bisectriz, perpendiculares, paralelas, ángulos, división de segmentos, proporcionalidad, sección áurea).
4. Ángulos en la circunferencia.
5. El arco capaz.
6. Potencia de un punto respecto a una circunferencia.
7. Eje radical y centro radical.
8. Aplicaciones en el arte, la arquitectura y la técnica.
9. Aplicación didáctica.
10. Conclusión y bibliografía.

### 1.1. Introducción

Toda la geometría plana del dibujo técnico descansa en unas pocas construcciones hechas con **regla y compás**. Euclides las ordenó en sus *Elementos* (hacia el 300 a. C.) y siguen siendo el "abecedario" con el que se resuelven tangencias, polígonos, cónicas y sistemas de representación. Este tema reúne ese abecedario y tres herramientas más potentes: los **ángulos en la circunferencia**, que conducen al **arco capaz**, y la **potencia**, que conduce al **eje y centro radical**, clave de los problemas de tangencias de Apolonio (tema 38).

**Currículo de Castilla y León.**
- **EPVA 1.º ESO** (Decreto 39/2022): "Introducción a la geometría plana. Lugares geométricos. Trazados geométricos básicos" y "Proporcionalidad. Teorema de Thales".
- **Dibujo Técnico I** (Decreto 40/2022), bloque A *Fundamentos geométricos*: "Orígenes de la geometría. Thales, Pitágoras, Euclides, Hipatia de Alejandría"; "Elementos básicos en geometría. Operaciones gráficas con segmentos y ángulos. Circunferencia y círculo. Distancias"; "Concepto de lugar geométrico. Aplicaciones de los lugares geométricos a las construcciones fundamentales: **Mediatriz, Bisectriz y Arco Capaz**"; "Proporcionalidad, equivalencia y semejanza". Criterios 1.1 (relación matemáticas-dibujo geométrico "desde la perspectiva de género y la diversidad cultural") y 2.1 (solucionar gráficamente cálculos matemáticos).
- **Dibujo Técnico II**, bloque A: "**Potencia de un punto respecto a una circunferencia. Eje radical y centro radical. Aplicaciones en tangencias**". Criterio 2.3: "Resolver tangencias aplicando los conceptos de potencia".
- **Dibujo Técnico Aplicado a las Artes Plásticas y al Diseño I**: "Trazados fundamentales en el plano. Lugares geométricos".

> **Para el examen:** el decreto cita a **Hipatia de Alejandría** (h. 355/370-415) entre los orígenes de la geometría: nómbrala en la introducción con su comentario a las *Cónicas* de Apolonio, y conecta con el criterio 1.1 ("perspectiva de género"). Es un detalle de actualización curricular que el tribunal agradece.

### 1.2. Fundamentos

- **Elementos primitivos**: punto, recta y plano (no se definen; Euclides los describe: "punto es lo que no tiene partes").
- **Lugar geométrico**: conjunto de todos los puntos que cumplen una propiedad, y solo ellos. Lugares básicos: la circunferencia (puntos a distancia r de un centro), la mediatriz (equidistantes de dos puntos), la bisectriz (equidistantes de dos rectas), las paralelas a una recta a distancia dada, el arco capaz (puntos desde los que se ve un segmento bajo un ángulo dado).
- **Instrumentos**: regla (sin graduar en la geometría clásica), compás, escuadra y cartabón (que permiten trazar paralelas y perpendiculares y ángulos de 15° en 15°), transportador (solo para medir, no para construir en sentido euclídeo).
- **Constructibilidad**: con regla y compás se construyen los números que se obtienen con sumas, productos, cocientes y raíces cuadradas. Por eso son imposibles los tres problemas clásicos griegos: duplicación del cubo, trisección del ángulo (demostradas por P. Wantzel en 1837) y cuadratura del círculo (F. Lindemann, 1882, al probar que π es trascendente). Mascheroni (*Geometria del compasso*, 1797) demostró que todo lo construible con regla y compás se construye solo con compás (resultado anticipado por Georg Mohr en 1672).

### 1.3. Construcciones fundamentales

**1) Mediatriz de un segmento AB** (lugar de puntos equidistantes de A y B).
1. Con centro en A y radio mayor que la mitad de AB, trazar un arco a ambos lados.
2. Con el mismo radio y centro en B, otro arco que corte al anterior en C y D.
3. La recta CD es la mediatriz: perpendicular a AB por su punto medio.

**2) Bisectriz de un ángulo de vértice V.**
1. Con centro en V, arco que corta los lados en A y B.
2. Con centro en A y en B, arcos de igual radio que se cortan en C.
3. VC es la bisectriz. Si el vértice está fuera del papel: trazar paralelas a los lados a igual distancia hacia dentro y hallar la bisectriz del nuevo ángulo, o usar dos secantes y las bisectrices de los cuatro ángulos que forman.

**3) Perpendicular a una recta r por un punto P** (de la recta o exterior): con centro en P, arco que corta a r en A y B; la mediatriz de AB pasa por P. Por un extremo de un segmento: arco capaz de 90° o "regla del 3-4-5" (triángulo rectángulo de lados proporcionales a 3, 4 y 5, como hacían los "tensadores de cuerda" egipcios, según la tradición transmitida por Demócrito; dato tradicional no verificado).

**4) Paralela a r por P**: con escuadra y cartabón, o con compás (rombo o arcos iguales).

**5) Transporte de un ángulo**: arco con centro en el vértice; se lleva la misma cuerda sobre un arco igual en la nueva posición.

**6) División de un segmento en n partes iguales (teorema de Tales).**
1. Por el extremo A trazar una semirrecta auxiliar con cualquier ángulo.
2. Llevar sobre ella n segmentos iguales arbitrarios.
3. Unir el último punto con B.
4. Paralelas a esa recta por los demás puntos dividen AB en n partes iguales.
El mismo procedimiento divide un segmento en partes **proporcionales** a segmentos dados.

**7) Proporcionalidad**:
- **Cuarta proporcional** x a tres segmentos a, b, c (a/b = c/x): sobre los lados de un ángulo, llevar a y b en uno, c en el otro; unir extremos de a y c; paralela por el de b.
- **Tercera proporcional** (a/b = b/x): caso particular con c = b.
- **Media proporcional** x = √(a·b): llevar a y b consecutivos sobre una recta; semicircunferencia de diámetro a + b; perpendicular por el punto de unión; su altura es x (teorema de la altura). Alternativa: teorema del cateto.

**8) Sección áurea de un segmento AB** (división en media y extrema razón: AB/AC = AC/CB = φ ≈ 1,618).
1. En B, levantar la perpendicular y llevar BD = AB/2.
2. Unir A con D.
3. Con centro en D y radio DB, arco que corta AD en E.
4. Con centro en A y radio AE, arco que corta AB en C. AC es el segmento áureo de AB.
Se usa en el pentágono (tema 34), en el rectángulo áureo y en sistemas de proporción (Modulor de Le Corbusier, 1948). Luca Pacioli la llamó "divina proporción" (*De divina proportione*, 1509, con ilustraciones de poliedros de Leonardo da Vinci).

> **Trampa típica:** confundir el segmento áureo de AB (la parte mayor, AC ≈ 0,618·AB) con el segmento del que AB es áureo (≈ 1,618·AB). Lee bien el enunciado: "hallar el segmento áureo de" frente a "AB es el segmento áureo de".

### 1.4. Ángulos en la circunferencia

| Ángulo | Vértice | Medida |
|---|---|---|
| **Central** | En el centro | Igual al arco que abarca |
| **Inscrito** | Sobre la circunferencia, lados secantes | **Mitad** del arco que abarca |
| **Semiinscrito** | Sobre la circunferencia, un lado tangente y otro secante | Mitad del arco que abarca |
| **Interior** | Dentro del círculo | Semisuma de los arcos que abarcan sus lados y sus prolongaciones |
| **Exterior** | Fuera del círculo (lados secantes o tangentes) | Semidiferencia de los arcos que abarca |

**Consecuencias**:
1. Todos los ángulos inscritos que abarcan el mismo arco son **iguales**.
2. El ángulo inscrito en una semicircunferencia es **recto** (teorema atribuido a Tales de Mileto, s. VI a. C.).
3. En un cuadrilátero inscrito, los ángulos opuestos son **suplementarios**.

<svg xmlns="http://www.w3.org/2000/svg" width="300" height="230" viewBox="0 0 300 230">
  <circle cx="150" cy="110" r="90" fill="none" stroke="black" stroke-width="1.5"/>
  <circle cx="150" cy="110" r="2.5" fill="black"/>
  <line x1="78" y1="164" x2="222" y2="164" stroke="black" stroke-width="1"/>
  <line x1="150" y1="110" x2="78" y2="164" stroke="black" stroke-width="1"/>
  <line x1="150" y1="110" x2="222" y2="164" stroke="black" stroke-width="1"/>
  <line x1="150" y1="20" x2="78" y2="164" stroke="black" stroke-width="1" stroke-dasharray="4,3"/>
  <line x1="150" y1="20" x2="222" y2="164" stroke="black" stroke-width="1" stroke-dasharray="4,3"/>
  <g font-size="12" font-family="sans-serif">
    <text x="62" y="178">A</text><text x="226" y="178">B</text><text x="156" y="106">O</text><text x="145" y="14">V</text>
    <text x="10" y="222">Fig. 1. Central AOB = 2 × inscrito AVB (mismo arco AB)</text>
  </g>
</svg>

### 1.5. El arco capaz

**Definición.** Arco capaz de un segmento AB bajo un ángulo α es el **lugar geométrico de los puntos del plano desde los que se ve AB bajo el ángulo α**. Está formado por dos arcos de circunferencia simétricos respecto a AB. Es consecuencia directa de la igualdad de los ángulos inscritos.

**Construcción (pasos).**
1. Trazar la **mediatriz** de AB.
2. En el extremo A, construir un ángulo α con AB, hacia el lado contrario a donde se quiere el arco.
3. Trazar por A la **perpendicular** al lado del ángulo construido en el paso 2.
4. Esa perpendicular corta a la mediatriz en **O**, centro del arco capaz.
5. Con centro en O y radio OA, trazar el arco por encima de AB (del lado opuesto al ángulo): es el arco capaz. Su simétrico respecto a AB completa el lugar.

Justificación: la recta del paso 2 es **tangente** a la circunferencia en A (es perpendicular al radio OA); el ángulo semiinscrito formado por la tangente y la cuerda AB vale α, y por tanto también todos los ángulos inscritos que abarcan el arco AB.

<svg xmlns="http://www.w3.org/2000/svg" width="320" height="250" viewBox="0 0 320 250">
  <line x1="90" y1="170" x2="230" y2="170" stroke="black" stroke-width="2"/>
  <line x1="160" y1="20" x2="160" y2="235" stroke="black" stroke-width="0.7" stroke-dasharray="10,3,2,3"/>
  <line x1="90" y1="170" x2="190" y2="230" stroke="black" stroke-width="0.8"/>
  <line x1="90" y1="170" x2="160" y2="53" stroke="black" stroke-width="0.8" stroke-dasharray="4,3"/>
  <path d="M 90 170 A 136 136 0 1 1 230 170" fill="none" stroke="black" stroke-width="1.5"/>
  <circle cx="160" cy="53" r="2.5" fill="black"/>
  <g font-size="12" font-family="sans-serif">
    <text x="74" y="175">A</text><text x="234" y="175">B</text><text x="166" y="52">O</text>
    <text x="118" y="196">α</text>
    <text x="10" y="248">Fig. 2. Arco capaz: tangente en A con ángulo α, perpendicular y mediatriz</text>
  </g>
</svg>

> **Trampa típica:** el centro O no está "a la altura" que uno espera: para α = 90° coincide con el punto medio de AB (el arco capaz es una semicircunferencia); para α < 90° queda del mismo lado que el arco; para α > 90°, del lado opuesto.

**Aplicaciones**:
- Construcción de **triángulos** dados un lado, el ángulo opuesto y otro dato (altura, mediana, otro lado).
- Trazado de **tangentes** desde un punto exterior (arco capaz de 90° sobre el segmento que une el punto y el centro).
- **Problema de Snellius-Pothenot** (topografía): situar un punto desde el que se ven tres puntos conocidos bajo ángulos dados (intersección de dos arcos capaces).
- Visuales en teatros, estadios y museos: desde qué posiciones se ve un escenario o un cuadro bajo un ángulo mínimo.
- Fotografía: lugar de puntos desde los que una fachada "llena" el encuadre con un objetivo de ángulo de visión dado.

### 1.6. Potencia de un punto respecto a una circunferencia

**Definición.** Si por un punto P se traza cualquier recta secante que corta a la circunferencia en A y B, el producto **PA · PB es constante**, sea cual sea la secante. Ese valor es la **potencia de P** respecto a la circunferencia:

**Pot(P) = PA · PB = d² − r²**, donde d es la distancia de P al centro y r el radio.

- **P exterior**: potencia **positiva**; además, Pot(P) = **PT²**, siendo PT el segmento de tangente desde P.
- **P sobre la circunferencia**: potencia **nula**.
- **P interior**: potencia **negativa** (los segmentos tienen sentidos opuestos); su valor absoluto es el cuadrado de la semicuerda mínima por P (la perpendicular al diámetro por P).

**Construcción gráfica de la potencia de un punto exterior**: trazar la tangente desde P (arco capaz de 90° sobre PO); el cuadrado de PT es la potencia; gráficamente se opera con el **segmento PT** (raíz de la potencia).

**Utilidad**: la potencia convierte un problema de tangencia en un problema de **media proporcional**. Si se buscan circunferencias que pasan por A y B y son tangentes a una recta r, el punto P = AB ∩ r cumple PT² = PA·PB, luego PT es la media proporcional entre PA y PB, que sabemos construir.

### 1.7. Eje radical y centro radical

**Eje radical de dos circunferencias**: lugar geométrico de los puntos que tienen **igual potencia** respecto a ambas. Es una **recta perpendicular a la línea de centros**.

| Posición relativa | Eje radical |
|---|---|
| Secantes | La recta que pasa por los dos puntos de intersección (cuerda común) |
| Tangentes | La tangente común en el punto de contacto |
| Exteriores o interiores (no se cortan) | Se construye con una circunferencia auxiliar |
| Concéntricas | No existe (o es la recta impropia) |

**Construcción cuando no se cortan (pasos).**
1. Trazar una circunferencia auxiliar que corte a las dos dadas.
2. Trazar las dos cuerdas comunes (ejes radicales de la auxiliar con cada una).
3. Su intersección **P** tiene igual potencia respecto a las tres circunferencias: es un punto del eje radical buscado.
4. Por P, trazar la **perpendicular a la línea de centros**: es el eje radical.
(Se puede repetir con otra auxiliar para obtener un segundo punto y comprobar.)

Propiedad útil: el eje radical pasa por los **puntos medios de los segmentos de tangente común** a ambas circunferencias, ya que desde cada punto medio los dos segmentos de tangente son iguales.

**Centro radical de tres circunferencias**: punto que tiene igual potencia respecto a las tres. Es la intersección de los tres ejes radicales (que concurren). Si los tres centros están alineados, los ejes son paralelos y el centro radical es impropio. Si el centro radical es exterior a las tres circunferencias, es el centro de la **circunferencia ortogonal** a las tres (su radio es la longitud de tangente común).

**Haz de circunferencias coaxiales**: familia de circunferencias con el mismo eje radical dos a dos (haces de circunferencias secantes, tangentes o no secantes, con sus puntos límite, de Poncelet). Aparecen en la inversión (tema 35) y en los **problemas de Apolonio** (tema 38).

### 1.8. Aplicaciones en el arte, la arquitectura y la técnica

- **Trazado regulador**: los maestros góticos trazaban plantas, alzados y rosetones con regla, compás y cuerda; el cuaderno de **Villard de Honnecourt** (h. 1220-1240) conserva dibujos de construcciones geométricas para canteros.
- **Arte islámico**: las lacerías de la Alhambra (s. XIV) y de la arquitectura mudéjar de Castilla y León (techumbres de lazo) parten de redes de circunferencias y bisectrices.
- **Renacimiento**: Alberto Durero, *Underweysung der Messung* (1525), manual de construcciones geométricas para artistas.
- **Diseño gráfico**: retículas y logotipos construidos con circunferencias y proporción áurea (Kimberly Elam analiza ejemplos en *La geometría del diseño*).
- **Técnica**: el arco capaz en topografía y navegación; la potencia y el eje radical en el diseño de mecanismos y trazado de tangencias en CAD (comandos de "círculo tangente, tangente, radio").

### 1.9. Aplicación didáctica

**Situación de aprendizaje (Dibujo Técnico I): "Geometría con cuerda y estaca".** En el patio, el alumnado reproduce las construcciones fundamentales a gran escala con cuerda y tiza, como los antiguos agrimensores: mediatriz para "repartir" un terreno entre dos fuentes, bisectriz para equidistar de dos muros, triángulo 3-4-5 para el ángulo recto. Después:
1. Pasa las construcciones a lámina con regla y compás, justificando cada paso (criterio 2.1).
2. Usa GeoGebra para comprobar que el producto PA·PB permanece constante al mover la secante (potencia) y que todos los ángulos inscritos sobre AB miden lo mismo (arco capaz).
3. Reto: "¿Desde qué puntos del patio se ve la portería bajo 30°?" (arco capaz real).
4. Investigación breve sobre Hipatia, Euclides y las geómetras actuales (criterio 1.1, perspectiva de género).
**Evaluación**: rúbrica de precisión, limpieza, justificación verbal del lugar geométrico. **Diversidad**: plantillas de pasos con imágenes; compases de seguridad o adaptados; para altas capacidades, demostrar que el eje radical es recta.

### 1.10. Conclusión

Las construcciones fundamentales son la base de toda la geometría métrica del plano. El arco capaz y la potencia muestran cómo unas propiedades sencillas de la circunferencia resuelven problemas aparentemente difíciles, y enlazan el dibujo con la demostración matemática y con aplicaciones reales en topografía, arquitectura y diseño.

**Bibliografía básica**
- Euclides. *Elementos*. Trad. M.ª L. Puertas Castaños. Madrid: Gredos, 1991-1996 (3 vols.).
- Puig Adam, P. *Curso de geometría métrica*. Madrid (2 tomos).
- Courant, R. y Robbins, H. *¿Qué son las matemáticas?* México: Fondo de Cultura Económica.
- Rodríguez de Abajo, F. J. y Álvarez Bengoa, V. *Dibujo técnico*. San Sebastián: Donostiarra.
- Elam, K. *La geometría del diseño*. Barcelona: Gustavo Gili.
- Boyer, C. B. *Historia de la matemática*. Madrid: Alianza.

---

## 2. Tema 34. Los polígonos. Propiedades y construcciones

### Índice
1. Introducción y relación con el currículo.
2. Definiciones y clasificación de los polígonos.
3. Propiedades generales (ángulos, diagonales).
4. Triángulos: clasificación, rectas y puntos notables, construcción.
5. Cuadriláteros: clasificación, propiedades y construcción.
6. Polígonos regulares: propiedades y constructibilidad.
7. Construcción de polígonos regulares inscritos en una circunferencia.
8. Construcción de polígonos regulares dado el lado.
9. Polígonos estrellados.
10. Polígonos en el arte, la naturaleza y el diseño: redes y teselaciones.
11. Aplicación didáctica.
12. Conclusión y bibliografía.

### 2.1. Introducción

El polígono es la forma básica de la geometría plana construida: del triángulo, la figura rígida por excelencia que sostiene puentes y cubiertas, al hexágono de los panales y de las baldosas hidráulicas. En Dibujo, los polígonos son contenido instrumental (base de redes modulares, teselaciones, poliedros y sistemas de representación) y contenido estético (rosetones, lacerías, op-art).

**Currículo de CyL.**
- **EPVA 1.º ESO**: "Figuras planas, Polígonos. Clasificación y construcción". **3.º ESO**: "Transformaciones geométricas en el plano... Módulos y redes modulares"; criterio 1.4: analizar formas geométricas del patrimonio, "especialmente el de Castilla y León".
- **Dibujo Técnico I**: "Resolución gráfica de triángulos, cuadriláteros y polígonos regulares. Propiedades y métodos de construcción"; criterio 2.2: "Trazar gráficamente construcciones poligonales basándose en sus propiedades y mostrando interés por la precisión, claridad y limpieza".
- **Dibujo Técnico Aplicado a las Artes Plásticas y al Diseño I**: "Construcciones poligonales. Aplicación en el diseño"; criterio 2.1: "Dibujar formas poligonales sencillas en el plano". El decreto propone incluso una situación de aprendizaje con el **rosetón** de un edificio emblemático de la comunidad (polígonos, tangencias, simetrías).

> **Para el examen:** el ejemplo del rosetón está en el propio Decreto 40/2022 (orientaciones de Dibujo Técnico Aplicado). Úsalo en la aplicación didáctica con un caso concreto de Castilla y León: el rosetón de la catedral de León o el de la fachada de Santa María la Real de Sasamón (identificación del rosetón concreto, no verificada: elige uno que conozcas y hayas visto).

### 2.2. Definiciones y clasificación

**Polígono**: porción de plano limitada por una línea poligonal cerrada (segmentos consecutivos no alineados). Elementos: lados, vértices, ángulos interiores y exteriores, diagonales, perímetro. En los regulares: centro, radio (de la circunferencia circunscrita), apotema (radio de la inscrita), ángulo central.

| Criterio | Clases |
|---|---|
| Nº de lados | Triángulo (3), cuadrilátero (4), pentágono (5), hexágono (6), heptágono (7), octógono (8), eneágono (9), decágono (10), endecágono (11), dodecágono (12)... |
| Lados y ángulos | **Regular** (lados y ángulos iguales) / **irregular** |
| Forma | **Convexo** (todos los ángulos interiores < 180°) / **cóncavo** (alguno > 180°) |
| Contorno | **Simple** / **estrellado** (lados que se cortan) |
| Relación con la circunferencia | **Inscrito** (vértices en la circunferencia) / **circunscrito** (lados tangentes) |

### 2.3. Propiedades generales

- **Suma de ángulos interiores** de un polígono de n lados: **(n − 2) · 180°**.
- **Ángulo interior** de un polígono regular: (n − 2) · 180° / n (triángulo 60°, cuadrado 90°, pentágono 108°, hexágono 120°, octógono 135°).
- **Ángulo central** del regular: **360° / n**.
- **Suma de ángulos exteriores**: 360° en todo polígono convexo.
- **Número de diagonales**: **n (n − 3) / 2** (pentágono 5, hexágono 9).

### 2.4. Triángulos

**Clasificación**: por sus lados (equilátero, isósceles, escaleno) y por sus ángulos (acutángulo, rectángulo, obtusángulo). **Propiedades**: suma 180°; un lado es menor que la suma de los otros dos (desigualdad triangular); a mayor lado se opone mayor ángulo.

**Rectas y puntos notables**:

| Rectas | Punto de corte | Propiedad |
|---|---|---|
| Mediatrices | **Circuncentro** | Centro de la circunferencia circunscrita |
| Bisectrices | **Incentro** | Centro de la circunferencia inscrita |
| Alturas | **Ortocentro** | Su triángulo pedal es el órtico |
| Medianas | **Baricentro** | Centro de gravedad; divide cada mediana en razón 2:1 |

**Recta de Euler**: el ortocentro, el baricentro y el circuncentro están alineados (Euler, 1765), con el baricentro entre ambos a 1/3 de la distancia desde el circuncentro. **Circunferencia de los nueve puntos** (o de Feuerbach, 1822): pasa por los pies de las alturas, los puntos medios de los lados y los puntos medios de los segmentos que unen el ortocentro con los vértices.

> **Trampa típica:** confundir incentro (bisectrices, circunferencia **inscrita**) y circuncentro (mediatrices, **circunscrita**). En un triángulo rectángulo el circuncentro está en el **punto medio de la hipotenusa** (arco capaz de 90°); en un obtusángulo, fuera del triángulo.

**Construcción de triángulos**: se construye un triángulo cuando se conocen **tres datos independientes** (al menos un lado). Casos:
1. Tres lados: arcos desde los extremos de uno de ellos.
2. Dos lados y el ángulo comprendido, o un lado y dos ángulos: directo.
3. **Un lado, el ángulo opuesto y otro dato** (altura, mediana, radio...): el vértice está en el **arco capaz** del lado bajo el ángulo, y en el lugar geométrico que da el otro dato (paralela a la distancia de la altura; circunferencia centrada en el punto medio con radio la mediana).

**Pasos: triángulo dado el lado a = BC, el ángulo opuesto A y la altura hₐ.**
1. Dibujar BC.
2. Construir el arco capaz de BC bajo el ángulo A (tema 33).
3. Trazar una paralela a BC a la distancia hₐ.
4. Los puntos de corte de la paralela con el arco capaz son las soluciones para el vértice A (0, 1 o 2 soluciones simétricas).
5. Unir A con B y C.

### 2.5. Cuadriláteros

| Grupo | Tipos | Propiedades destacables |
|---|---|---|
| **Paralelogramos** (lados opuestos paralelos) | Cuadrado, rectángulo, rombo, romboide | Diagonales se cortan en su punto medio. En rombo y cuadrado son perpendiculares; en rectángulo y cuadrado, iguales. |
| **Trapecios** (dos lados paralelos) | Rectángulo, isósceles, escaleno | La paralela media es la semisuma de las bases. |
| **Trapezoides** (ningún lado paralelo) | Simétrico (deltoide o cometa) y asimétrico | El deltoide tiene diagonales perpendiculares. |

- **Cuadrilátero inscriptible**: si sus ángulos opuestos son **suplementarios** (suman 180°).
- **Cuadrilátero circunscriptible** (teorema de Pitot): si la suma de dos lados opuestos es **igual** a la de los otros dos.
Para construir un cuadrilátero se necesitan **cinco datos** (por ejemplo, descomponiéndolo en dos triángulos por una diagonal).

### 2.6. Polígonos regulares: propiedades y constructibilidad

Todo polígono regular es inscriptible y circunscriptible en circunferencias concéntricas. Se construyen **exactamente** con regla y compás el triángulo, el cuadrado, el pentágono y los que se obtienen de ellos duplicando lados (hexágono, octógono, decágono, dodecágono...), el pentadecágono (combinando triángulo y pentágono, ya en Euclides, libro IV) y otros. **Carl Friedrich Gauss** demostró en 1796 que el **heptadecágono** (17 lados) es construible, y estableció la condición suficiente, completada por Wantzel (1837): un polígono regular de n lados es construible si y solo si n es una potencia de 2 multiplicada por **primos de Fermat distintos** (3, 5, 17, 257, 65.537). Por eso el **heptágono** (7) y el **eneágono** (9 = 3·3) **no** son construibles exactamente: se trazan por métodos aproximados.

> **Trampa típica:** decir que el eneágono es construible "porque 9 es múltiplo de 3". El primo de Fermat no puede repetirse: 9 = 3², luego el eneágono no es construible con regla y compás. Lo que es imposible es trisecar el ángulo de 120°.

### 2.7. Polígonos regulares inscritos en una circunferencia (radio r)

**Triángulo, hexágono y dodecágono.**
1. Trazar dos diámetros perpendiculares AB (vertical) y CD (horizontal).
2. Con centro en A y radio r, arco que corta la circunferencia en dos puntos: con B forman el **triángulo equilátero**.
3. El lado del **hexágono** es igual al radio: llevar r seis veces sobre la circunferencia.
4. Con centro en A, B, C y D y radio r se obtienen los 12 vértices del **dodecágono**.

**Cuadrado y octógono.** Los extremos de dos diámetros perpendiculares son el cuadrado; las bisectrices de los ángulos rectos dan los otros cuatro vértices del octógono.

**Pentágono y decágono (construcción exacta, atribuida a Ptolomeo).**
1. Diámetros perpendiculares AB (horizontal) y CD (vertical); centro O.
2. Hallar el punto medio M del radio OB.
3. Con centro en M y radio MC, arco que corta el radio OA en N.
4. **CN es el lado del pentágono** inscrito; **ON es el lado del decágono** inscrito.
5. Llevar CN cinco veces sobre la circunferencia desde C.

<svg xmlns="http://www.w3.org/2000/svg" width="300" height="260" viewBox="0 0 300 260">
  <circle cx="150" cy="120" r="100" fill="none" stroke="black" stroke-width="1.5"/>
  <line x1="50" y1="120" x2="250" y2="120" stroke="black" stroke-width="0.7" stroke-dasharray="10,3,2,3"/>
  <line x1="150" y1="20" x2="150" y2="220" stroke="black" stroke-width="0.7" stroke-dasharray="10,3,2,3"/>
  <path d="M 150 20 A 111.8 111.8 0 0 0 88.2 120" fill="none" stroke="black" stroke-width="0.8"/>
  <line x1="150" y1="20" x2="88.2" y2="120" stroke="black" stroke-width="1.5"/>
  <polygon points="150,20 245.1,89.1 208.8,200.9 91.2,200.9 54.9,89.1" fill="none" stroke="black" stroke-width="2"/>
  <circle cx="200" cy="120" r="2.5" fill="black"/>
  <g font-size="12" font-family="sans-serif">
    <text x="146" y="14">C</text><text x="38" y="124">A</text><text x="254" y="124">B</text>
    <text x="200" y="136">M</text><text x="82" y="136">N</text><text x="152" y="136">O</text>
    <text x="10" y="250">Fig. 3. Pentágono inscrito: arco de centro M y radio MC; CN = lado</text>
  </g>
</svg>

**Heptágono (aproximado).** El lado del heptágono es, con muy buena aproximación, la **mitad del lado del triángulo equilátero** inscrito (r·√3/2 ≈ 0,866 r frente al valor exacto ≈ 0,868 r).
1. Con centro en un extremo del diámetro, arco de radio r que corta la circunferencia en P y Q.
2. La cuerda PQ es el lado del triángulo; su mitad (de P al punto medio de PQ) es el lado del heptágono.
3. Llevarlo siete veces.

**Eneágono (aproximado)**: entre las construcciones de los manuales, una muy difundida parte de los diámetros perpendiculares y arcos de radio r desde un extremo, obteniendo el lado como un segmento auxiliar; su precisión depende del método (no verificado: compruébalo dibujándolo y midiendo en GeoGebra).

**Método general aproximado (cualquier n).**
1. Dividir el diámetro vertical AB en n partes iguales (Tales).
2. Con centro en A y en B y radio AB, arcos que se cortan en P (y P').
3. Unir P con la **segunda** división del diámetro y prolongar hasta cortar la circunferencia en C.
4. AC es, aproximadamente, el lado del polígono de n lados.
El error crece con n; es aceptable hasta unos 10-12 lados y conviene **compensarlo** repartiendo la diferencia al cerrar.

### 2.8. Polígonos regulares dado el lado AB

**Hexágono**: el lado es igual al radio; con centro en A y en B, radio AB, se halla el centro O; se completa la circunferencia y se lleva el lado.

**Cuadrado y octógono**: perpendiculares en A y B. Para el octógono: mediatriz de AB; sobre ella, el punto a distancia AB/2 del punto medio es el centro del cuadrado de lado AB; con centro en él y radio hasta A se corta la mediatriz en O, centro del octógono.

**Pentágono dado el lado (exacto, por la sección áurea).**
1. Levantar en B la perpendicular BQ = AB.
2. Hallar el punto medio M de AB.
3. Con centro en M y radio MQ, arco que corta la prolongación de AB en P: **AP = diagonal del pentágono** (AP = AB · φ).
4. Con centros en A y en B y radio AP (la diagonal), trazar dos arcos que se cortan en el vértice opuesto **D**.
5. Con centro en B y radio AB, y con centro en D y radio AB, arcos que se cortan en **C**; del mismo modo, desde A y D, se obtiene **E**.
6. Unir A-B-C-D-E.

**Método general dado el lado (aproximado)**: mediatriz de AB; con centro en A, radio AB, arco que corta la mediatriz en el punto 6 (centro del hexágono de lado AB); el centro del cuadrado (punto 4) se obtiene a la distancia AB/2; la distancia 4-6 se lleva sucesivamente sobre la mediatriz para obtener los centros de los polígonos de 7, 8, 9... lados. Es aproximado salvo para 4, 6 y 8 (el 8 se construye además exactamente como se ha dicho).

### 2.9. Polígonos estrellados

Se obtienen uniendo los vértices de un polígono regular de n lados de **p en p**. Se representan {n/p} (notación de Schläfli). Es un estrellado **verdadero** cuando **n y p son primos entre sí** y 1 < p < n/2. Ejemplos: pentágono estrellado o **pentagrama** {5/2}; heptágonos {7/2} y {7/3}; octógono {8/3}; decágono {10/3}; dodecágono {12/5}. El **hexagrama** (estrella de seis puntas) no es un estrellado verdadero sino la superposición de dos triángulos ("falso estrellado"). El número de estrellados verdaderos de n lados es (φ(n) − 2)/2, donde φ es la función de Euler (fórmula de comprobación).

El pentagrama fue símbolo de la escuela pitagórica; en él cada diagonal corta a las otras en razón áurea.


### 2.9 bis. Equivalencia de polígonos

Dos figuras son **equivalentes** cuando tienen la **misma área**, aunque su forma sea distinta. Es contenido de Dibujo Técnico I ("Proporcionalidad, equivalencia y semejanza") y ha salido en la parte práctica de Castilla y León (2026, turno 5: cuadrado equivalente a una figura afín de una circunferencia; resumen no verificado). Construcciones básicas:

1. **Triángulo equivalente a un polígono** (reducción de lados): en el polígono ABCDE, por el vértice C se traza la paralela a la diagonal BD hasta cortar en C' la prolongación de ED más allá de D. El triángulo BDC' tiene la misma área que BDC (misma base BD y misma altura, porque C y C' están en una paralela a BD), luego el cuadrilátero ABC'E tiene un lado menos que el pentágono y la misma área. Se repite hasta llegar a un triángulo.
2. **Rectángulo equivalente a un triángulo**: base igual a la del triángulo y altura mitad.
3. **Cuadrado equivalente a un rectángulo** de lados a y b: su lado es la **media proporcional** √(a·b) (tema 33): se llevan a y b seguidos, semicircunferencia sobre a + b y perpendicular en el punto de unión.
4. **Cuadrado equivalente a un círculo**: no es construible exactamente (Lindemann, 1882); se usan rectificaciones aproximadas de la circunferencia (método de Kochanski, 1685) y el lado es la media proporcional entre el radio y la semicircunferencia rectificada.
5. **Cuadrado equivalente a una elipse**: el área de la elipse es π·a·b, que es la del círculo de radio √(a·b); se obtiene ese radio como media proporcional y se procede como en el paso 4. Por la afinidad (tema 37), la razón de áreas entre una figura y su afín ortogonal es la razón de afinidad.

**Semejanza**: dos polígonos son semejantes si tienen los ángulos iguales y los lados proporcionales; se construyen por **homotecia** (tema 35), por radiación desde un vértice o desde un punto interior, o por coordenadas. La razón de áreas es el cuadrado de la razón de semejanza.

> **Trampa típica:** creer que "equivalente" significa "igual" o "semejante". Igual = misma forma y tamaño; semejante = misma forma; equivalente = misma área.

### 2.10. Polígonos en el arte, la naturaleza y el diseño

- **Teselaciones regulares**: solo tres polígonos regulares recubren el plano por sí solos: **triángulo, cuadrado y hexágono** (sus ángulos dividen 360°). **Johannes Kepler** estudió las teselaciones semirregulares en *Harmonices Mundi* (1619): hay **ocho**.
- **Arte islámico y mudéjar**: lacerías a partir de polígonos estrellados (Alhambra, s. XIV; techumbres mudéjares de Castilla y León).
- **Gótico**: rosetones con simetría de orden 8, 12, 16 (catedral de León, vidrieras del s. XIII).
- **Siglo XX**: Josef Albers, *Homenaje al cuadrado* (serie desde 1950); Victor Vasarely y el op-art; M. C. Escher, teselaciones a partir de polígonos deformados (tras visitar la Alhambra en 1922 y 1936).
- **Naturaleza**: panal hexagonal (máxima superficie con mínimo perímetro, conjetura del panal demostrada por Thomas Hales en 1999); columnas basálticas.
- **Diseño**: tornillería hexagonal, señales de tráfico (octógono de STOP, triángulo de peligro), logotipos, packaging.

### 2.11. Aplicación didáctica

**Situación de aprendizaje (Dibujo Técnico Aplicado I o 3.º ESO): "El rosetón de mi ciudad".**
1. Visita (presencial o virtual) a un edificio de Castilla y León con rosetón o techumbre de lazo; fotografía y croquis.
2. Análisis de la estructura: ¿qué polígono regular la genera? ¿cuántos ejes de simetría tiene?
3. Construcción exacta con regla y compás del polígono base (criterio 2.2) y del estrellado correspondiente.
4. Rediseño creativo del rosetón con color (técnicas secas) o en software vectorial (bloque D), aplicando tangencias (tema 38).
5. Exposición en el centro con fichas que expliquen la construcción (comunicación, CCL).
**Evaluación**: exactitud de la construcción, identificación de propiedades, creatividad. **Diversidad**: plantillas de circunferencias divididas; uso de GeoGebra; ampliación con la demostración de Gauss para alumnado de altas capacidades.

### 2.12. Conclusión

Los polígonos combinan como pocos contenidos el rigor (propiedades, constructibilidad) con la belleza (rosetones, lacerías, teselas). Saber construirlos con exactitud, y saber cuándo una construcción es solo aproximada, es una competencia propia del profesor de Dibujo, que puede convertir el aula en un taller donde la matemática se vuelve diseño.

**Bibliografía básica**
- Euclides. *Elementos*, libros I y IV. Madrid: Gredos.
- Puig Adam, P. *Curso de geometría métrica*. Madrid.
- Ghyka, M. C. *Estética de las proporciones en la naturaleza y en las artes*. Barcelona: Poseidón.
- Pedoe, D. *La geometría en el arte*. Barcelona: Gustavo Gili, 1979.
- Wong, W. *Fundamentos del diseño bi- y tri-dimensional*. Barcelona: Gustavo Gili.
- Rodríguez de Abajo, F. J. y Álvarez Bengoa, V. *Dibujo técnico*. San Sebastián: Donostiarra.

---

## 3. Tema 35. Transformaciones geométricas en el plano. Giros, traslaciones, homotecia e inversión

### Índice
1. Introducción y relación con el currículo.
2. Concepto y clasificación de las transformaciones geométricas.
3. Movimientos (isometrías): traslación, giro y simetrías; producto de movimientos.
4. Homotecia y semejanza.
5. Inversión.
6. Aplicaciones: módulos, redes, frisos y mosaicos; tangencias; mecanismos.
7. Transformaciones en el arte.
8. Aplicación didáctica.
9. Conclusión y bibliografía.

### 3.1. Introducción

Una transformación geométrica es una **regla que asocia a cada punto del plano otro punto** (su homólogo o transformado). Pensar en términos de transformaciones cambia la forma de mirar la geometría: en lugar de estudiar figuras aisladas, estudiamos **qué propiedades se conservan** cuando las movemos, las ampliamos o las "deformamos". Felix Klein, en su **Programa de Erlangen (1872)**, propuso clasificar las geometrías precisamente por el grupo de transformaciones que dejan invariantes sus propiedades: la geometría métrica (movimientos), la de semejanza, la afín, la proyectiva...

**Currículo de CyL.**
- **EPVA 1.º ESO**: "Movimientos en el plano: Simetrías y Traslaciones". **3.º ESO**: "Transformaciones geométricas en el plano: Simetrías, traslaciones y giros. Módulos y redes modulares".
- **Dibujo Técnico I**: "Transformaciones geométricas elementales: Traslación, giros, simetría y homotecia. Aplicaciones". Criterio 2.1: "Solucionar gráficamente cálculos matemáticos y **transformaciones básicas**".
- **Dibujo Técnico II**: criterio 2.1, "Construir figuras planas aplicando transformaciones geométricas y valorando su utilidad en los sistemas de representación".
- **Dibujo Técnico Aplicado a las Artes Plásticas y al Diseño II**: "Módulo y redes modulares. Composiciones modulares en el diseño gráfico..." y "Transformaciones geométricas. Aplicación en la creación de mosaicos...".
- La inversión no aparece expresamente en el currículo de Bachillerato: es contenido del temario de oposición, útil para resolver tangencias (Apolonio) y como cultura geométrica del profesorado.

> **Para el examen:** deja claro desde el índice que la inversión es "ampliación" respecto al currículo de Bachillerato, y justifícala por su utilidad (tangencias, mecanismos, geometría no euclídea en Escher). El tribunal valora la actualización y la conexión didáctica, no solo la lista de construcciones.

### 3.2. Concepto y clasificación

**Elementos**: punto original y homólogo (A → A'), **elementos dobles** (que se transforman en sí mismos), **invariantes** (propiedades que se conservan).

| Grupo | Conservan | Transformaciones |
|---|---|---|
| **Isométricas** (movimientos) | Forma y tamaño (distancias y ángulos) | Traslación, giro, simetría central, simetría axial |
| **Isomórficas** (semejanzas) | Forma (ángulos, proporciones); no el tamaño | Homotecia, semejanza |
| **Anamórficas** | Cambian la forma | Afinidad, homología (tema 37), inversión, equivalencia |

Los movimientos pueden ser **directos** (conservan el sentido de giro de la figura: traslación, giro) o **inversos** (lo invierten: simetría axial).

### 3.3. Movimientos

**A) Traslación.** Definida por un **vector** v (módulo, dirección y sentido). Cada punto A se transforma en A' con AA' = v.
- Propiedades: las rectas homólogas son **paralelas**; no hay puntos dobles (salvo el vector nulo); las rectas paralelas a v son dobles.
- Construcción: por cada vértice, paralela a v y se lleva su módulo con el compás.

**B) Giro (rotación).** Definido por un **centro** O, un **ángulo** α y un **sentido** (positivo el antihorario). OA = OA' y el ángulo AOA' = α.
- Propiedades: el único punto doble es O; el ángulo entre una recta y su homóloga es α.
- **Construcción (pasos)**: 1) unir O con cada vértice; 2) construir el ángulo α en el sentido dado; 3) llevar la distancia OA con el compás sobre el nuevo lado; 4) repetir y unir.
- **Hallar el centro de un giro** dados un segmento AB y su homólogo A'B' (de igual longitud): el centro es la intersección de las **mediatrices de AA' y de BB'** (si fueran paralelas, el movimiento sería una traslación).

**C) Simetría central** (respecto a un punto O): giro de 180°. A y A' están alineados con O y equidistan de él.

**D) Simetría axial** (respecto a un eje e): el eje es la **mediatriz** de cada segmento AA'. Es un movimiento **inverso**. Los puntos del eje son dobles.

**Producto (composición) de movimientos**:
- Dos simetrías axiales de **ejes paralelos** = **traslación** de vector perpendicular a los ejes y módulo **el doble** de su distancia.
- Dos simetrías axiales de **ejes concurrentes** = **giro** con centro en el punto de corte y ángulo **el doble** del que forman los ejes.
- Todo movimiento del plano es producto de, como máximo, tres simetrías axiales; aparece así la **simetría con deslizamiento** (simetría axial seguida de traslación paralela al eje), cuarta isometría básica, que genera las huellas al caminar.

> **Trampa típica:** decir que dos simetrías axiales de ejes que forman 30° equivalen a un giro de 30°. El giro es de **60°** (el doble). Y con ejes paralelos a 2 cm, la traslación es de **4 cm**.

### 3.4. Homotecia y semejanza

**Homotecia** de centro O y razón k: a cada punto A le corresponde A' alineado con O tal que **OA' = k · OA** (segmentos orientados).
- **k > 0**: homotecia **directa** (A y A' del mismo lado de O). **k < 0**: **inversa** (a lados opuestos). |k| > 1 amplía, |k| < 1 reduce; k = 1 identidad; k = −1 simetría central.
- Propiedades: rectas homólogas **paralelas**; ángulos iguales; las longitudes se multiplican por |k| y las áreas por k².
- **Construcción (pasos)**: 1) unir O con cada vértice y prolongar; 2) llevar OA' = k · OA (con Tales si k es fraccionario); 3) aprovechar el paralelismo: una vez obtenido A', basta trazar por él paralelas a los lados.

**Centros de homotecia de dos circunferencias**: dos circunferencias de radios r₁ y r₂ son siempre homotéticas, con dos centros sobre la línea de centros: el **exterior** (razón +r₂/r₁) y el **interior** (razón −r₂/r₁). Por el exterior pasan las tangentes comunes exteriores y por el interior las interiores: es un método rápido para trazarlas (tema 38). Para hallarlos: trazar dos radios paralelos (del mismo sentido para el exterior, de sentido contrario para el interior) y unir sus extremos; la recta corta a la línea de centros en el centro de homotecia.

**Semejanza**: producto de una homotecia y un movimiento. Dos figuras semejantes tienen ángulos iguales y lados proporcionales. Toda escala (tema 36) es una semejanza; el **pantógrafo** (Christoph Scheiner, siglo XVII) materializa la homotecia.

### 3.5. Inversión

**Definición.** Inversión de centro O y potencia k (k ≠ 0): a cada punto A (distinto de O) le corresponde A' alineado con O tal que **OA · OA' = k**.
- **k > 0** (inversión positiva): A y A' del mismo lado de O. Los puntos de la circunferencia de centro O y radio √k son **dobles**: es la **circunferencia de inversión** (o de autoinversión).
- **k < 0** (negativa): A y A' a ambos lados de O; no hay puntos dobles reales (equivale a una inversión positiva seguida de simetría central).
- El centro O no tiene homólogo en el plano (se corresponde con el punto del infinito).

**Construcción del inverso de un punto** respecto a la circunferencia de inversión (centro O, radio r, k = r²):
- **P exterior**: 1) trazar las tangentes desde P (arco capaz de 90° sobre OP); 2) unir los puntos de tangencia T₁T₂; 3) la cuerda corta a OP en **P'**. (Por el teorema del cateto en el triángulo rectángulo OTP: OT² = OP · OP'.)
- **P interior**: 1) perpendicular a OP por P, que corta a la circunferencia en T; 2) tangente en T; 3) su corte con la recta OP es **P'**.
- **Método general con un par conocido** (A, A'): los pares de puntos inversos B, B' son tales que A, A', B, B' son **concíclicos** (están en una misma circunferencia, ortogonal a la de inversión si es positiva). Basta trazar una circunferencia por A, A' y B, que corta a OB en B'.

**Propiedades fundamentales.**

| Figura original | Figura inversa |
|---|---|
| Recta que pasa por O | Ella misma (doble, no punto a punto) |
| Recta que no pasa por O | Circunferencia que pasa por O (su centro está en la perpendicular desde O a la recta) |
| Circunferencia que pasa por O | Recta que no pasa por O (perpendicular al diámetro que pasa por O) |
| Circunferencia que no pasa por O | Circunferencia que no pasa por O (homotética de la original con centro de homotecia O) |
| Circunferencia ortogonal a la de inversión | Ella misma (doble) |

- La inversión es **conforme**: conserva los ángulos (en valor absoluto), y por tanto las **tangencias**. Si dos curvas son tangentes, sus inversas también lo son.
- Historia: estudiada por Jakob Steiner (hacia 1824), Ludwig Magnus (1831) y Lord Kelvin (1845) para problemas de electrostática; Liouville (1847) demostró su papel en las transformaciones conformes del espacio (fechas según historias generales de la matemática; no verificadas en fuente primaria).

**Aplicaciones**:
1. **Tangencias de Apolonio** (tema 38): invirtiendo con centro en el punto de tangencia de dos circunferencias, o en uno de los puntos dados, las circunferencias que pasan por ese punto se convierten en rectas y el problema se simplifica.
2. **Cadena de Steiner**: anillo de circunferencias tangentes entre dos circunferencias no concéntricas; por inversión se reduce al caso concéntrico.
3. **Mecanismos**: el **inversor de Peaucellier-Lipkin** (Peaucellier, 1864; Lipkin, 1871) transforma un movimiento circular en rectilíneo exacto, porque la inversa de una circunferencia que pasa por el centro es una recta.
4. **Geometría hiperbólica**: en el modelo del disco de Poincaré, las "rectas" son arcos ortogonales al borde y las simetrías son inversiones. M. C. Escher, tras conocer una figura de H. S. M. Coxeter, creó la serie *Límite circular* (*Circle Limit I-IV*, 1958-1960).

### 3.6. Aplicaciones: módulos, redes, frisos y mosaicos

- **Módulo**: forma básica que se repite. **Red modular**: estructura (triangular, cuadrada, hexagonal y sus derivadas) sobre la que se organiza el módulo mediante traslaciones, giros y simetrías.
- **Frisos**: repetición en una dirección; existen **7 tipos** según sus simetrías.
- **Mosaicos (teselaciones periódicas)**: hay **17 grupos cristalográficos planos**, clasificados por Evgraf Fedorov (1891) y redescubiertos por George Pólya (1924). Se suele afirmar que la Alhambra contiene los 17; es una afirmación discutida por los especialistas (no verificado).
- **Aplicaciones de diseño**: papel pintado, textiles, azulejería, packaging, identidad visual con variaciones de un logotipo (giro, simetría, homotecia).


### 3.6 bis. Resolver problemas con transformaciones

Las transformaciones no son solo un contenido: son un **método de resolución**. Tres ejemplos clásicos, muy adecuados para Dibujo Técnico I:

**1) Problema de Herón (camino mínimo por reflexión).** Dados dos puntos A y B del mismo lado de una recta r, hallar el punto P de r tal que AP + PB sea mínimo (el recorrido de un rayo de luz que se refleja en un espejo, o el de quien va del punto A al río r y luego a casa, B).
1. Hallar A', simétrico de A respecto a r.
2. Unir A' con B; su corte con r es **P**.
3. Justificación: AP = A'P, y el camino A'PB es recto, luego mínimo. Además, los ángulos de "incidencia" y "reflexión" resultan iguales.

**2) Triángulo equilátero con un vértice dado A y los otros dos sobre dos rectas r y s (giro).**
1. Girar la recta r 60° alrededor de A: se obtiene r'.
2. El corte de r' con s es el vértice C (porque C es el girado de un punto B de r).
3. Deshacer el giro: B es el punto de r cuyo girado es C. (Dos soluciones, según el sentido del giro.)

**3) Inscribir un cuadrado en un triángulo (homotecia).**
1. Dibujar un cuadrado cualquiera con un lado sobre la base del triángulo y un vértice en otro lado.
2. Unir el vértice del triángulo opuesto a ese lado (centro de homotecia) con el cuarto vértice del cuadrado auxiliar y prolongar hasta el tercer lado: es un vértice del cuadrado buscado.
3. Completar por paralelas.
Es una idea muy potente para el aula: **resolver primero un problema "parecido" y luego ampliarlo o reducirlo**.

> **Trampa típica:** al girar una recta, girar solo un punto. Una recta se gira tomando dos de sus puntos (o el pie de la perpendicular desde el centro, que facilita la construcción: la recta girada es perpendicular al radio girado).

### 3.7. Transformaciones en el arte

- **Mosaicos nazaríes** de la Alhambra (s. XIV) y **azulejería** andalusí y mudéjar.
- **M. C. Escher**: *Day and Night* (1938), *Reptiles* (1943), *Metamorphosis II* (1939-1940); sus cuadernos de "división regular del plano" sistematizan traslaciones, giros y simetrías con deslizamiento. Doris Schattschneider los estudió en *Visions of Symmetry* (1990).
- **Arte cinético y óptico**: Victor Vasarely (series *Vega*, desde finales de los 60) aplica deformaciones de redes.
- **Arte contemporáneo español**: Eusebio Sempere y el arte geométrico (años 60-70) trabaja con repeticiones y progresiones de líneas (ejemplo orientativo).
- **Homotecia en la pintura**: la perspectiva central hace que objetos iguales a distintas distancias sean homotéticos respecto al punto principal (Piero della Francesca, *La flagelación*, h. 1455-1460, fecha discutida).

### 3.8. Aplicación didáctica

**Situación de aprendizaje (3.º ESO): "Teselas a lo Escher para el instituto".**
1. Observación de mosaicos de la Alhambra, de suelos hidráulicos del entorno y de obras de Escher; identificación de traslaciones, giros y simetrías.
2. Construcción de una red (cuadrada o hexagonal) y modificación de un lado por traslación o giro (técnica del "mordisco y pegado").
3. Transformación del módulo en una figura (animal, objeto de Castilla y León).
4. Teselado en papel A3 o con software vectorial (repetición con transformaciones), color y exposición.
En **Dibujo Técnico I** se amplía con el análisis algebraico: producto de simetrías, centro de un giro, homotecia para hacer variantes de un logotipo. En **Dibujo Técnico II**, GeoGebra para explorar la inversión de rectas y circunferencias y comprobar que conserva tangencias. **Evaluación**: corrección de la transformación, creatividad, presentación. **Diversidad**: plantillas de red; pares cooperativos; retos de los 17 grupos para altas capacidades.

> **Para el examen:** organiza el desarrollo por grupos (isometrías, semejanzas, anamórficas) y para cada transformación da siempre los mismos cuatro elementos: definición con sus datos, propiedades invariantes, construcción paso a paso y una aplicación. Esa regularidad hace el tema fácil de seguir para el tribunal y suma en el criterio de estructura.

**Instrumentos de evaluación sugeridos**: rúbrica de la teselación (corrección geométrica, creatividad, acabado), ejercicios de identificación de transformaciones en obras de arte y cuestionario en GeoGebra sobre la inversión.

### 3.9. Conclusión

Las transformaciones geométricas conectan el dibujo con la estructura profunda de la geometría (Klein) y con algunas de las imágenes más poderosas del arte (la Alhambra, Escher). Permiten resolver problemas complejos reduciéndolos a otros más simples (la inversión en tangencias) y son el fundamento del diseño modular y de los sistemas de representación.

**Bibliografía básica**
- Coxeter, H. S. M. *Fundamentos de geometría*. México: Limusa.
- Courant, R. y Robbins, H. *¿Qué son las matemáticas?* México: Fondo de Cultura Económica.
- Puig Adam, P. *Curso de geometría métrica*. Madrid.
- Schattschneider, D. *Visions of Symmetry: Notebooks, Periodic Drawings, and Related Work of M. C. Escher*. Nueva York: W. H. Freeman, 1990.
- Wong, W. *Fundamentos del diseño bi- y tri-dimensional*. Barcelona: Gustavo Gili.
- Taibo Fernández, Á. *Geometría descriptiva y sus aplicaciones*. Madrid: Tébar Flores.

---

## 4. Tema 37. Geometría proyectiva. Homografía: homología, afinidad

### Índice
1. Introducción y relación con el currículo.
2. Origen y desarrollo histórico de la geometría proyectiva.
3. Fundamentos: elementos impropios, operaciones de proyección y sección, formas fundamentales.
4. Razón doble y cuaterna armónica. Teoremas de Desargues y Pascal.
5. Proyectividad y homografía.
6. La homología plana: elementos, propiedades, construcciones.
7. La afinidad: elementos, propiedades, construcciones.
8. Casos particulares y relación entre transformaciones.
9. Aplicaciones en los sistemas de representación y en el arte.
10. Aplicación didáctica.
11. Conclusión y bibliografía.

### 4.1. Introducción

La geometría proyectiva estudia las propiedades de las figuras que **se conservan al proyectarlas y cortarlas**, es decir, al hacer lo que hace el ojo, la cámara o el pintor que traza una perspectiva. En ella las distancias y los ángulos dejan de ser invariantes, pero se conservan la **alineación**, la **incidencia** y la **razón doble**. Es la geometría que da fundamento a todos los sistemas de representación del dibujo técnico.

**Currículo de CyL.**
- **Dibujo Técnico I**, bloque B *Geometría proyectiva*: "Fundamentos de la geometría proyectiva. Tipos de proyección".
- **Dibujo Técnico II**, bloque A: "Transformaciones geométricas: **homología y afinidad**. Aplicación para la resolución de problemas en los sistemas de representación". Criterio 2.2: "Relacionar las transformaciones homológicas con sus aplicaciones a la geometría plana y a los sistemas de representación, valorando la rapidez y exactitud en los trazados que proporciona su utilización".
- En la parte práctica de Castilla y León de 2026 se pidió hallar un triángulo homólogo con centro, eje, recta límite y un par de puntos dados, y un cuadrado equivalente a la figura afín de una circunferencia (resumen de enunciados no verificado).

> **Para el examen:** vincula siempre la teoría con los sistemas de representación (criterio 2.2): abatimientos en diédrico (afinidad), secciones de prismas (afinidad) y de pirámides (homología), perspectiva cónica (homología). Es lo que diferencia un tema "de matemáticas" de un tema "de Dibujo".

### 4.2. Origen y desarrollo histórico

- **Antigüedad**: Euclides (*Óptica*) y Apolonio de Perga (*Cónicas*, h. 200 a. C.); Papo de Alejandría (s. IV) enuncia resultados proyectivos (teorema del hexágono de Papo).
- **Renacimiento**: la perspectiva de los pintores. Filippo Brunelleschi (experimento del Baptisterio, h. 1415-1420), Leon Battista Alberti (*De pictura*, 1435), Piero della Francesca (*De prospectiva pingendi*, h. 1474), Durero (*Underweysung der Messung*, 1525).
- **Siglo XVII**: **Girard Desargues** (*Brouillon project...*, 1639) introduce los puntos del infinito y la involución; **Blaise Pascal** (*Essai pour les coniques*, 1640) enuncia el teorema del hexágono inscrito en una cónica.
- **Siglos XVIII-XIX**: **Gaspard Monge** (*Géométrie descriptive*, 1799); su discípulo **Jean-Victor Poncelet** escribe, tras su cautiverio en Rusia, el *Traité des propriétés projectives des figures* (1822), acta de nacimiento de la geometría proyectiva moderna. Siguen Jakob Steiner, Michel Chasles (razón doble) y Karl G. C. von Staudt (*Geometrie der Lage*, 1847), que la funda sin recurrir a la medida. **Felix Klein** (1872) la sitúa como geometría general de la que derivan la afín y la métrica.

### 4.3. Fundamentos

**Elementos impropios.** Se completa el plano euclídeo con un **punto del infinito** (impropio) para cada dirección: dos rectas paralelas se cortan en su punto impropio común. Los puntos impropios de un plano forman la **recta impropia**. Así, dos rectas de un plano **siempre** se cortan, y se suprimen las excepciones: es el "principio de continuidad" de Poncelet.

**Operaciones fundamentales**:
- **Proyectar** una figura desde un punto (centro de proyección) = unirla con él mediante rectas o planos.
- **Cortar** (seccionar) = intersecar esas rectas o planos con un plano o recta.
Si el centro es propio, la proyección es **cónica o central**; si es impropio, **cilíndrica o paralela** (ortogonal u oblicua).

**Formas fundamentales**:
- De **primera categoría**: serie rectilínea (puntos de una recta), haz de rectas (rectas de un plano por un punto), haz de planos (planos por una recta).
- De **segunda categoría**: forma plana (puntos y rectas de un plano), radiación (rectas y planos por un punto).
- De **tercera categoría**: el espacio.

**Principio de dualidad**: en el plano, toda proposición proyectiva sigue siendo cierta si se intercambian "punto" y "recta" (y "estar en" por "pasar por"). Ejemplo: Pascal (hexágono inscrito) y Brianchon (1806, hexágono circunscrito).

### 4.4. Razón doble y teoremas clásicos

**Razón doble** de cuatro puntos alineados A, B, C, D: (ABCD) = (CA/CB) : (DA/DB). Es el **invariante proyectivo fundamental**: se conserva en toda proyección y sección. Cuando vale **−1** se dice que los cuatro puntos forman una **cuaterna armónica** (D es el conjugado armónico de C respecto a A y B). Construcción del conjugado armónico con el **cuadrivértice completo** (solo con regla).

**Teorema de Desargues**: si dos triángulos están en perspectiva desde un punto (las rectas que unen vértices homólogos concurren), los lados homólogos se cortan en tres puntos **alineados** (y recíprocamente). Ese punto es el futuro **centro** de homología y esa recta el **eje**: el teorema de Desargues es la base de la homología plana.

**Teorema de Pascal**: los tres pares de lados opuestos de un hexágono inscrito en una cónica se cortan en tres puntos alineados (recta de Pascal).

### 4.5. Proyectividad y homografía

Una **proyectividad** entre dos formas es una correspondencia biunívoca que **conserva la razón doble**. Si las dos formas están superpuestas (en el mismo plano), se llama **homografía**. Una **perspectividad** es la proyectividad más simple: la que se obtiene por una sola proyección y sección. Se demuestra que una proyectividad entre series queda determinada por **tres pares** de elementos homólogos, y una homografía plana por **cuatro pares** de puntos (sin tres alineados).

Las **homologías** son las homografías planas que tienen un punto doble (centro) y una recta de puntos dobles (eje). Se obtienen, por ejemplo, al proyectar desde un punto una figura plana sobre otro plano y abatir uno sobre otro alrededor de su recta de intersección.

### 4.6. La homología plana

**Definición.** Transformación del plano en sí mismo definida por:
- un **centro** O (punto doble),
- un **eje** e (recta de puntos dobles),
- un par de puntos homólogos A → A' (alineados con O), o bien el centro, el eje y una recta límite.

**Propiedades**:
1. Dos puntos homólogos están **alineados con el centro**.
2. Dos rectas homólogas se cortan **en el eje**.
3. Las rectas que pasan por el centro son dobles.
4. La **razón de homología** (razón doble de O, del punto de corte con el eje y de un par homólogo) es constante.

**Rectas límite** (RL y RL'): son las rectas **homólogas de la recta impropia** de cada figura.
- **RL'** es la recta de la segunda figura homóloga de la recta del infinito de la primera; **RL** es la recta de la primera figura cuya homóloga es la recta del infinito de la segunda.
- Ambas son **paralelas al eje**.
- **Propiedad clave**: la distancia del **centro** a una recta límite es igual a la distancia del **eje** a la otra.

**Construcción del homólogo de un punto P** (dados O, e, A, A'):
1. Unir A con P y prolongar hasta cortar el eje en M (punto doble).
2. Unir M con A': es la recta homóloga de AP.
3. Unir O con P; su corte con MA' es **P'**.
4. Si AP fuera paralela al eje, MA' sería paralela al eje por A'. Si P estuviera alineado con O y A, se usa otro punto auxiliar ya transformado.

**Construcción de las rectas límite** (dados O, e, A, A'):
1. Trazar por A una recta r cualquiera, que corta al eje en E; su homóloga es r' = EA'.
2. Trazar por O una paralela a r: corta a r' en un punto L' (homólogo del punto impropio de r).
3. **RL'** es la paralela al eje por L'.
4. **RL** se obtiene por la propiedad de distancias (o análogamente, trazando por O la paralela a r' hasta cortar a r).

<svg xmlns="http://www.w3.org/2000/svg" width="440" height="270" viewBox="-20 0 440 270">
  <line x1="-20" y1="230" x2="420" y2="230" stroke="black" stroke-width="1.5"/>
  <circle cx="60" cy="40" r="3" fill="black"/>
  <polygon points="140,120 210,150 180,90" fill="none" stroke="black" stroke-width="1.5"/>
  <polygon points="172,152 249.3,178.8 248.6,118.6" fill="none" stroke="black" stroke-width="2.5"/>
  <line x1="60" y1="40" x2="172" y2="152" stroke="black" stroke-width="0.6" stroke-dasharray="3,3"/>
  <line x1="60" y1="40" x2="249.3" y2="178.8" stroke="black" stroke-width="0.6" stroke-dasharray="3,3"/>
  <line x1="60" y1="40" x2="248.6" y2="118.6" stroke="black" stroke-width="0.6" stroke-dasharray="3,3"/>
  <line x1="210" y1="150" x2="250" y2="230" stroke="black" stroke-width="0.6" stroke-dasharray="6,3"/>
  <line x1="249.3" y1="178.8" x2="250" y2="230" stroke="black" stroke-width="0.6" stroke-dasharray="6,3"/>
  <line x1="140" y1="120" x2="-6.8" y2="230" stroke="black" stroke-width="0.6" stroke-dasharray="6,3"/>
  <line x1="172" y1="152" x2="-6.8" y2="230" stroke="black" stroke-width="0.6" stroke-dasharray="6,3"/>
  <circle cx="250" cy="230" r="2.5" fill="black"/><circle cx="-6.8" cy="230" r="2.5" fill="black"/>
  <g font-size="12" font-family="sans-serif">
    <text x="45" y="34">O</text><text x="400" y="224">e</text>
    <text x="126" y="116">A</text><text x="214" y="148">B</text><text x="176" y="84">C</text>
    <text x="160" y="168">A'</text><text x="254" y="190">B'</text><text x="254" y="116">C'</text>
    <text x="-15" y="262">Fig. 4. Homología: A, A' alineados con O; los lados AC y A'C', BC y B'C' se cortan en el eje e</text>
  </g>
</svg>

**Transformación de una circunferencia por homología**: la figura homóloga es una **cónica**:
- si la circunferencia **no corta** a la recta límite de su figura (RL), resulta una **elipse**;
- si es **tangente**, una **parábola**;
- si es **secante**, una **hipérbola**.
Es la explicación proyectiva de que las cónicas sean "perspectivas" de la circunferencia (tema 39).

**Tipos de homología**: según la razón, la posición del centro y del eje; **homología involutiva** (razón −1: la transformación aplicada dos veces da la identidad; se conserva la "armonía"), entre otras.

### 4.7. La afinidad

**Definición.** Homología con **centro impropio**: los puntos homólogos se unen por rectas **paralelas** a una dirección dada. Elementos: **eje** e, **dirección** de afinidad d y un par de puntos afines A → A' (o la razón).

**Razón de afinidad**: k = A'A₀ / AA₀, siendo A₀ el punto en que la recta AA' corta al eje (segmentos orientados). Es constante.

**Propiedades**:
1. Puntos afines alineados según la dirección de afinidad.
2. Rectas afines se cortan en el eje.
3. **Conserva el paralelismo** (y por tanto, no hay rectas límite propias: son impropias).
4. Conserva la razón simple de tres puntos alineados (el punto medio se transforma en el punto medio).
5. Las áreas quedan multiplicadas por |k|.

**Tipos**: **ortogonal** (dirección perpendicular al eje) u **oblicua**. La **simetría axial** es una afinidad ortogonal de razón −1.

**Construcción del afín de un punto P** (dados e, A, A'):
1. Unir A con P hasta cortar el eje en M.
2. Unir M con A'.
3. Por P, paralela a la dirección AA': corta a MA' en **P'**.

**La elipse como figura afín de la circunferencia (pasos).**
1. Dibujar la circunferencia de diámetro igual al eje mayor 2a y su diámetro horizontal como eje de afinidad (afinidad ortogonal).
2. La razón es k = b/a.
3. Para cada punto P de la circunferencia, bajar la perpendicular al eje y reducir su distancia al eje en la razón k (con un par afín conocido: el extremo del diámetro vertical se transforma en el extremo del eje menor).
4. Unir los puntos obtenidos a mano alzada o con plantilla.
Los diámetros perpendiculares de la circunferencia se transforman en **diámetros conjugados** de la elipse, y las tangentes en tangentes: es la vía para trazar elipses a partir de diámetros conjugados en perspectiva caballera e isométrica.

### 4.8. Casos particulares y relación entre transformaciones

| Centro | Eje | Transformación resultante |
|---|---|---|
| Propio | Propio | **Homología** general |
| Impropio | Propio | **Afinidad** (homológica) |
| Propio | Impropio | **Homotecia** |
| Impropio | Impropio | **Traslación** |

Esta tabla muestra la jerarquía de Klein: la homología (proyectiva) contiene como casos particulares la afinidad (geometría afín) y la homotecia y traslación (geometría de semejanza y métrica).


### 4.8 bis. Problemas típicos de homología y afinidad

**1) Hallar el eje y la razón de una afinidad** dados la dirección y dos pares de puntos afines A-A' y B-B': las rectas AB y A'B' se cortan en un punto del eje; si se dispone de otro par, otra intersección; el eje es la recta que los une. La razón se mide con A₀ (corte de AA' con el eje): k = A₀A'/A₀A.

**2) Transformar un cuadrado en un rombo o un rectángulo en un paralelogramo** dado el eje y un par de vértices: aplicación directa de la construcción del punto afín; útil en diseño (deformaciones de módulos y tipografías "oblicuas").

**3) Hallar los ejes de una elipse dados dos diámetros conjugados** (método de Rytz o por afinidad): se considera la elipse afín de su circunferencia principal; en la práctica, por el método de Rytz: girar 90° uno de los semidiámetros alrededor del centro, unir su extremo con el del otro semidiámetro, y con centro en el punto medio de ese segmento trazar la circunferencia que pasa por el centro de la elipse; las rectas que unen el centro con los cortes de esa circunferencia con la recta anterior dan las direcciones de los ejes, y las distancias de esos cortes al extremo del semidiámetro no girado dan los semiejes, cruzados: el semieje en la dirección del corte A mide la distancia al corte B, y viceversa (comprobado numéricamente con a = 3, b = 1; redacción propia del procedimiento clásico; contrástalo dibujándolo).

**4) Homología que transforma un cuadrilátero en un cuadrado**: se elige como RL la recta que une los puntos de concurso de los lados opuestos del cuadrilátero (sus "puntos de fuga") y el centro de modo que vea esos puntos bajo 90° (arco capaz). Es la base de la **restitución perspectiva**: obtener la forma real de una fachada a partir de una fotografía, algo que hoy hacen los programas de fotogrametría y de edición de imagen ("corrección de perspectiva").

**5) Sección de una pirámide por un plano proyectante (diédrico)**: la base y la sección son homológicas con centro en el vértice y eje en la traza del plano secante sobre el plano de la base; conocido un vértice de la sección, los demás se obtienen sin intersecar arista por arista.

> **Trampa típica:** aplicar homología a la sección de un prisma. En el prisma las aristas son paralelas (centro impropio): la relación es **afinidad**, no homología.

### 4.9. Aplicaciones en los sistemas de representación y en el arte

**Sistemas de representación:**
- **Diédrico**: la proyección de una figura plana y su **abatimiento** sobre un plano de proyección son figuras **afines** (eje = charnela o traza del plano, dirección perpendicular a ella).
- **Secciones planas de prismas y cilindros**: la sección y la base son **afines** (eje = intersección del plano de la base con el de la sección; dirección = la de las aristas).
- **Secciones planas de pirámides y conos**: la sección y la base son **homológicas** (centro = vértice de la pirámide; eje = intersección de ambos planos).
- **Perspectiva cónica**: la figura en el plano geometral y su perspectiva son homológicas (centro = el punto de vista proyectado; eje = la línea de tierra), lo que permite construir perspectivas por homología.
- **Perspectiva caballera e isométrica**: las circunferencias se transforman en elipses por afinidad.

**Arte:**
- **Anamorfosis**: la calavera de *Los embajadores* de Hans Holbein el Joven (1533, National Gallery de Londres) solo se ve bien desde un punto de vista oblicuo: es una transformación proyectiva de una imagen.
- **Quadratura barroca**: Andrea Pozzo, bóveda de San Ignacio en Roma (1685-1694), y su tratado *Perspectiva pictorum et architectorum* (1693).
- **Arte contemporáneo**: las anamorfosis urbanas de Felice Varini (formas que solo se recomponen desde un punto) y el arte callejero 3D en pavimentos (Julian Beever) son aplicaciones directas de la homología.

### 4.10. Aplicación didáctica

**Situación de aprendizaje (Dibujo Técnico II): "La sombra que miente".**
1. Con una linterna (centro propio) y con el sol (centro impropio), proyectar la sombra de un triángulo de alambre sobre el suelo: observar que los lados del triángulo y de su sombra se cortan en la recta del suelo bajo el triángulo (eje). Así se descubren la homología y la afinidad.
2. Formalización: centro, eje, pares homólogos, rectas límite. Láminas de construcción.
3. GeoGebra: arrastrar la circunferencia para que corte, toque o no toque la recta límite y ver aparecer hipérbola, parábola o elipse.
4. Aplicación: sección de una pirámide en diédrico resuelta por homología (criterio 2.2) y diseño de una anamorfosis para el pasillo del centro (proyecto interdisciplinar con Matemáticas y EPVA).
**Evaluación**: precisión, justificación de las propiedades usadas, creatividad en la anamorfosis. **Diversidad**: modelos físicos de linterna y alambre; fichas guiadas paso a paso.

### 4.11. Conclusión

La homología y la afinidad son la "gramática" proyectiva de los sistemas de representación. Entenderlas permite resolver con rapidez y exactitud secciones, abatimientos y perspectivas, y explicar fenómenos visuales como las sombras, la perspectiva y las anamorfosis. Es, quizá, el tema donde mejor se ve la unidad entre geometría, técnica y arte.

**Bibliografía básica**
- Izquierdo Asensi, F. *Geometría descriptiva*. Madrid.
- Taibo Fernández, Á. *Geometría descriptiva y sus aplicaciones*. Madrid: Tébar Flores.
- Rodríguez de Abajo, F. J. *Geometría descriptiva. Tomo I: Sistema diédrico*. San Sebastián: Donostiarra.
- Courant, R. y Robbins, H. *¿Qué son las matemáticas?* (cap. "Geometría proyectiva"). México: FCE.
- Panofsky, E. *La perspectiva como forma simbólica*. Barcelona: Tusquets.
- Kemp, M. *La ciencia del arte. La óptica en el arte occidental de Brunelleschi a Seurat*. Madrid: Akal.

---

## 5. Tema 38. Tangencias y enlaces. Aplicaciones

### Índice
1. Introducción y relación con el currículo.
2. Fundamentos: definiciones y propiedades de la tangencia.
3. Lugares geométricos de los centros.
4. Rectas tangentes a circunferencias.
5. Circunferencias tangentes: casos básicos.
6. Los problemas de Apolonio: métodos de potencia, dilatación e inversión.
7. Enlaces.
8. Aplicaciones: arcos arquitectónicos, diseño de piezas, tipografía y logotipos, trazado viario.
9. Aplicación didáctica.
10. Conclusión y bibliografía.

### 5.1. Introducción

Dos líneas son **tangentes** cuando tienen un punto común y, en él, la misma dirección: pasan de una a otra sin "esquina". Los **enlaces** son sucesiones de arcos y rectas tangentes entre sí que forman una línea continua y suave. Están en casi todo lo que diseñamos: el perfil de una llave inglesa, el contorno de un logotipo, la letra "S" de una tipografía, el trazado de una autovía o la rosca de un arco de herradura. Resolver una tangencia exige localizar **dos cosas**: el **centro** de la circunferencia y los **puntos de tangencia**, y el currículo pide expresamente que ambos se indiquen en el trazado.

**Currículo de CyL.**
- **EPVA 3.º ESO**: "Tangencias y enlaces. Curvas técnicas. Su uso en el diseño". En el bloque correspondiente del currículo, criterio relativo a usar "repeticiones, giros, simetrías de módulos, tangencias y enlaces, en sus diseños".
- **Dibujo Técnico I**: "Tangencias básicas y enlaces. Curvas técnicas". Criterio 2.3: "Resolver gráficamente tangencias y trazar curvas aplicando sus propiedades con rigor en su ejecución. **Indicando gráficamente la construcción auxiliar utilizada. Los puntos de enlace y la relación entre sus elementos**".
- **Dibujo Técnico II**: "Potencia de un punto respecto a una circunferencia. Eje radical y centro radical. Aplicaciones en tangencias". Criterio 2.3: "Resolver tangencias aplicando los conceptos de potencia".
- **Dibujo Técnico Aplicado a las Artes Plásticas y al Diseño I**: "Resolución de problemas de tangencias básicas. Curvas técnicas y enlaces" y criterio 2.1 ("resolver tangencias básicas y simetrías aplicadas al diseño de formas").

> **Para el examen:** cita literalmente el final del criterio 2.3 de Dibujo Técnico I (indicar construcción auxiliar y puntos de enlace). Es exactamente lo que el tribunal mira en la parte práctica: centros y puntos de tangencia **marcados**.

### 5.2. Fundamentos

**Propiedades básicas** (todas se deducen de la simetría de la circunferencia):
1. La recta tangente a una circunferencia es **perpendicular al radio** en el punto de tangencia.
2. Si dos circunferencias son tangentes, el punto de tangencia está **alineado con los centros**.
3. Dos circunferencias tangentes **exteriores**: distancia entre centros = r₁ + r₂. **Interiores**: distancia = |r₁ − r₂|.
4. Desde un punto exterior se pueden trazar **dos** tangentes a una circunferencia, de igual longitud, simétricas respecto a la recta que une el punto con el centro.

### 5.3. Lugares geométricos de los centros

| Condición | Lugar de los centros |
|---|---|
| Pasar por dos puntos A y B | Mediatriz de AB |
| Tangente a una recta r en un punto T | Perpendicular a r en T |
| Tangente a una recta con radio dado ρ | Paralelas a r a distancia ρ |
| Tangente a dos rectas que se cortan | Bisectrices de los ángulos que forman |
| Tangente a dos rectas paralelas | Paralela media |
| Tangente a una circunferencia (centro O, radio R) en un punto T | Recta OT |
| Tangente a una circunferencia con radio dado ρ | Circunferencias concéntricas de radio R + ρ (exterior) y |R − ρ| (interior) |

Casi todos los problemas se resuelven **cruzando dos lugares geométricos**.

### 5.4. Rectas tangentes a circunferencias

**A) Tangente en un punto T de la circunferencia**: perpendicular al radio OT por T.

**B) Tangentes desde un punto exterior P (pasos).**
1. Unir P con el centro O y hallar el punto medio M de OP.
2. Trazar la circunferencia de centro M y radio MO (arco capaz de 90° sobre OP).
3. Corta a la circunferencia dada en T₁ y T₂: son los **puntos de tangencia** (porque los ángulos OT₁P y OT₂P son rectos).
4. Las rectas PT₁ y PT₂ son las tangentes.

**C) Tangentes comunes exteriores a dos circunferencias (r₁ > r₂).**
1. Con centro O₁, trazar una circunferencia auxiliar de radio **r₁ − r₂**.
2. Trazar desde O₂ las tangentes a esa auxiliar (método B): puntos de tangencia A y B.
3. Unir O₁ con A y prolongar hasta la circunferencia mayor: T₁. Por O₂, paralela a O₁A hasta la menor: T₂.
4. T₁T₂ es una tangente exterior; la otra, simétrica.

**D) Tangentes comunes interiores**: igual, con circunferencia auxiliar de radio **r₁ + r₂**; los puntos de tangencia de la menor se toman en sentido contrario. Solo existen si las circunferencias son exteriores.

Alternativa rápida: por los **centros de homotecia** (tema 35): las tangentes exteriores pasan por el centro de homotecia exterior, y las interiores por el interior.

### 5.5. Circunferencias tangentes: casos básicos

**1) Tangente a una recta r en un punto T y que pase por un punto P.**
1. Perpendicular a r en T (lugar de centros).
2. Mediatriz de TP (lugar de centros).
3. Su intersección es el centro O; radio OT.

**2) Tangente a dos rectas que se cortan, con radio dado ρ.**
1. Paralelas a cada recta a distancia ρ.
2. Su intersección (en el ángulo deseado) es el centro.
3. Perpendiculares desde el centro a cada recta: puntos de tangencia.

**3) Inscrita en un triángulo**: centro en el **incentro** (bisectrices); radio, la distancia a un lado. Las **exinscritas** tienen el centro en la intersección de una bisectriz interior con dos exteriores.

**4) Tangente a una circunferencia en un punto T y que pase por un punto P**: centro en la intersección de la recta OT con la mediatriz de TP.

**5) Tangente a una recta y a una circunferencia en un punto T de esta**: la tangente a la circunferencia en T corta a la recta en un punto; la bisectriz del ángulo que forman corta a la recta OT en el centro buscado (dos soluciones).

### 5.6. Los problemas de Apolonio

**Apolonio de Perga** (h. 262-190 a. C.) planteó en su tratado *Sobre las tangencias* (perdido; lo conocemos por Papo de Alejandría) el problema general: **trazar las circunferencias tangentes a tres elementos dados**, cada uno de los cuales puede ser un punto (P), una recta (R) o una circunferencia (C). Hay **diez casos**: PPP, PPR, PRR, RRR, PPC, PRC, RRC, PCC, RCC y CCC. François Viète publicó en 1600 una reconstrucción (*Apollonius Gallus*). El caso CCC puede tener hasta **ocho** soluciones.

**Métodos de resolución:**
1. **Potencia (eje y centro radical)**: reduce el problema a hallar puntos de tangencia mediante la media proporcional o el centro radical.
2. **Dilatación (o reducción)**: se aumentan o disminuyen los radios de las circunferencias dadas (y se desplazan las rectas) en la misma cantidad, hasta convertir una circunferencia en un punto. Ejemplo: RRC → PRR al reducir la circunferencia a su centro y desplazar las rectas paralelamente el valor de su radio.
3. **Inversión**: se invierte desde un punto adecuado para convertir circunferencias en rectas (tema 35).
4. **Homotecia** y **simetría**: PRR → PPR tomando el simétrico del punto respecto a la bisectriz de las rectas.

**Caso PPR por potencia (pasos).** Datos: puntos A y B, recta r (A y B del mismo lado, AB no paralela a r).
1. Prolongar AB hasta cortar a r en **P** (P tiene la misma potencia respecto a todas las circunferencias que pasan por A y B: es punto de su eje radical común).
2. Calcular el segmento de tangente PT = √(PA · PB): trazar una circunferencia auxiliar cualquiera que pase por A y B y la tangente desde P a ella (o media proporcional entre PA y PB).
3. Llevar PT sobre r a ambos lados de P: **T₁ y T₂** son los puntos de tangencia.
4. Los centros están en la mediatriz de AB y en las perpendiculares a r por T₁ y T₂.
5. Dos soluciones. (Si AB es paralela a r, el punto de tangencia está en la mediatriz de AB y hay una solución.)

<svg xmlns="http://www.w3.org/2000/svg" width="380" height="250" viewBox="0 0 380 250">
  <line x1="10" y1="210" x2="370" y2="210" stroke="black" stroke-width="1.5"/>
  <circle cx="190" cy="110" r="3" fill="black"/>
  <circle cx="230" cy="150" r="3" fill="black"/>
  <line x1="130" y1="50" x2="290" y2="210" stroke="black" stroke-width="0.7" stroke-dasharray="4,3"/>
  <circle cx="290" cy="210" r="3" fill="black"/>
  <circle cx="180.5" cy="210" r="2.5" fill="black"/>
  <line x1="180.5" y1="210" x2="180.5" y2="100" stroke="black" stroke-width="0.6" stroke-dasharray="2,2"/>
  <line x1="250" y1="90" x2="160" y2="180" stroke="black" stroke-width="0.6" stroke-dasharray="8,3,2,3"/>
  <circle cx="180.5" cy="159.5" r="50.5" fill="none" stroke="black" stroke-width="1.5"/>
  <g font-size="12" font-family="sans-serif">
    <text x="176" y="106">A</text><text x="236" y="148">B</text><text x="294" y="226">P</text>
    <text x="166" y="226">T₁</text><text x="350" y="204">r</text>
    <text x="10" y="244">Fig. 5. Caso PPR: PT₁² = PA·PB; centro en la perpendicular a r por T₁ y en la mediatriz de AB</text>
  </g>
</svg>

**Caso PPC por eje radical**: una circunferencia auxiliar por A y B que corte a la dada; la cuerda común y la recta AB se cortan en el **centro radical** P; las tangentes desde P a la circunferencia dada dan los puntos de tangencia T₁ y T₂; los centros están en la mediatriz de AB y en las rectas OT₁ y OT₂.


**Caso RRC por dilatación (pasos).** Datos: rectas r y s que se cortan, y una circunferencia de centro O y radio ρ; se buscan circunferencias tangentes exteriormente a la circunferencia y a las dos rectas.
1. **Dilatar**: trazar paralelas r' y s' a r y s, a distancia ρ, alejándose de O (para tangencia exterior). La circunferencia se reduce a su centro O.
2. Resolver el problema reducido PRR: circunferencias que pasan por O y son tangentes a r' y s'. Su centro está en la bisectriz de r' y s' (que es la misma que la de r y s).
3. PRR se convierte en PPR: hallar O', simétrico de O respecto a la bisectriz (también está en la solución).
4. Resolver PPR (O, O', r') por potencia como se ha visto.
5. **Deshacer la dilatación**: las soluciones buscadas tienen los mismos centros y radio igual al obtenido menos ρ.
Para tangencia interior, las paralelas se trazan hacia O y el radio se aumenta en ρ.

**Caso CCC**: se dilata hasta reducir la circunferencia menor a un punto (PCC) y se resuelve por potencia o por inversión. Con circunferencias exteriores entre sí hay hasta **ocho** soluciones, combinando tangencias exteriores e interiores.

**Errores frecuentes en tangencias** (útiles en la corrección):
1. No marcar centros ni puntos de tangencia (el criterio 2.3 lo exige).
2. Trazar el arco "a ojo" entre puntos que no son de tangencia: aparece un pico o un escalón.
3. Confundir R + ρ con R − ρ en los enlaces interiores.
4. Olvidar soluciones o dibujar soluciones que no cumplen la condición pedida (exterior/interior).
5. Borrar las construcciones auxiliares, que el tribunal quiere ver (líneas finas).

> **Trampa típica:** olvidar soluciones. En PPR hay dos; en RRC y CCC, varias, según que las tangencias sean exteriores o interiores. En el examen, indica el número de soluciones y razona por qué dibujas solo las pedidas.

### 5.7. Enlaces

Un **enlace** une dos líneas mediante un arco tangente a ambas (o enlaza una serie de puntos con arcos). Reglas: localizar centro y **puntos de enlace**, y trazar primero los arcos y después las rectas (los arcos se ajustan peor a mano).

**1) Enlace de dos rectas que se cortan mediante un arco de radio ρ**: caso 2 del apartado 5.5.

**2) Enlace de una recta y una circunferencia (centro O, radio R) con arco de radio ρ.**
1. Paralela a la recta a distancia ρ.
2. Circunferencia concéntrica de radio R + ρ (enlace exterior) o |R − ρ| (interior).
3. La intersección es el centro O₁ del arco.
4. Puntos de enlace: el pie de la perpendicular desde O₁ a la recta y la intersección de la recta OO₁ con la circunferencia.

**3) Enlace de dos circunferencias (O₁, R₁) y (O₂, R₂) con arco de radio ρ.**
- **Exterior** (el arco envuelve "por fuera" sin contener las circunferencias): centro en la intersección de las circunferencias de centros O₁ y O₂ y radios R₁ + ρ y R₂ + ρ.
- **Interior** (el arco las contiene): radios ρ − R₁ y ρ − R₂.
- Puntos de enlace en las rectas que unen el centro del arco con O₁ y O₂.

**4) Enlace de una sucesión de puntos con arcos** (línea de arcos tangentes, "curva de varios centros"): cada nuevo centro está sobre la recta que une el centro anterior con el último punto de enlace.

### 5.8. Aplicaciones

**Arcos arquitectónicos** (excelente puente con la Historia del Arte y el patrimonio de Castilla y León):

| Arco | Construcción | Ejemplo |
|---|---|---|
| De medio punto | Semicircunferencia de diámetro la luz | Románico: San Martín de Frómista (h. 1066-1100) |
| Apuntado (equilátero) | Dos arcos de radio igual a la luz con centros en los arranques | Gótico: catedral de Burgos (iniciada 1221) |
| De herradura | Arco mayor que la semicircunferencia (centro por encima de la línea de arranques) | Iglesia visigoda de San Pedro de la Nave (Zamora, finales s. VII); mezquita de Córdoba (desde 785) |
| Carpanel (tres o más centros) | Enlace de arcos tangentes; óvalo cortado | Puentes y portadas renacentistas |
| Conopial | Cuatro arcos, dos cóncavos y dos convexos, enlazados | Gótico tardío isabelino: San Juan de los Reyes (Toledo), colegio de San Gregorio (Valladolid, h. 1488-1496) |
| Rebajado | Arco de circunferencia menor que la semicircunferencia | Puentes y dinteles |

**Diseño de piezas**: perfiles de llaves, bielas, levas, palancas; en CAD, los comandos de "empalme" (*fillet*) y "círculo tangente-tangente-radio" automatizan estos enlaces.

**Tipografía y logotipos**: las letras se dibujan con curvas (hoy curvas de Bézier, con continuidad de tangente equivalente a un enlace); logotipos construidos con arcos tangentes (ejemplos clásicos de construcción con retícula de circunferencias, analizados por Kimberly Elam).

**Trazado viario y ferroviario**: enlaces entre rectas y arcos de radio constante; entre ambos se intercala una **curva de transición** (clotoide, cuya curvatura crece linealmente) para evitar el salto brusco de curvatura (aplicación de la tangencia y de la continuidad de curvatura).

**Ornamentación**: rosetones, rejería, forja y lacería; enlaces en la arquitectura modernista (Gaudí, Casa Batlló, 1904-1906; Horta, Hotel Tassel, 1893-1894).

### 5.9. Aplicación didáctica

**Situación de aprendizaje (Dibujo Técnico I / Dibujo Técnico Aplicado I): "Diseña el logotipo del departamento" o "Reconstruye una portada".**
1. Análisis de un logotipo o de una portada de iglesia de Castilla y León: identificación de rectas, arcos, centros y puntos de enlace.
2. Fichas graduadas de tangencias básicas (lugares geométricos) con justificación escrita.
3. Reto Apolonio para Dibujo Técnico II: PPR y PPC por potencia, comprobados en GeoGebra.
4. Diseño de un logotipo propio con al menos tres enlaces distintos, primero a mano (regla y compás) y luego en software vectorial (bloque D: curvas de Bézier y continuidad de tangencia).
5. Corte en vinilo o grabado láser del logotipo (taller, si el centro dispone de él) como producto final.
**Evaluación**: centros y puntos de enlace marcados (criterio 2.3), limpieza, coherencia gráfica, creatividad. **Diversidad**: plantillas con centros marcados; compases de bigotera; para altas capacidades, el caso CCC por inversión.

### 5.10. Conclusión

Las tangencias y enlaces son el lugar donde la geometría se convierte en forma fluida. Resolverlas exige pensar en lugares geométricos y, en los casos de Apolonio, en potencia, dilatación e inversión; aplicarlas lleva al alumnado a la arquitectura, al diseño industrial, a la tipografía y a la obra pública. Su enseñanza combina rigor y creatividad, como pide el currículo.

**Bibliografía básica**
- Rodríguez de Abajo, F. J. y Álvarez Bengoa, V. *Dibujo técnico*. San Sebastián: Donostiarra.
- Puig Adam, P. *Curso de geometría métrica*. Madrid.
- Courant, R. y Robbins, H. *¿Qué son las matemáticas?* México: FCE.
- Elam, K. *La geometría del diseño*. Barcelona: Gustavo Gili.
- Ching, F. D. K. *Diccionario visual de arquitectura*. Barcelona: Gustavo Gili.

---

## 6. Tema 39. Curvas cónicas. Curvas técnicas

### Índice
1. Introducción y relación con el currículo.
2. Las cónicas como secciones del cono: historia y teorema de Dandelin.
3. Definiciones métricas y elementos comunes.
4. La elipse: propiedades, trazado y tangentes.
5. La hipérbola: propiedades, trazado y tangentes.
6. La parábola: propiedades, trazado y tangentes.
7. Intersección de una recta con una cónica; las cónicas como figuras homológicas.
8. Curvas técnicas: óvalos, ovoides y espirales.
9. Curvas cíclicas, evolvente y hélice.
10. Aplicaciones en arte, arquitectura, ciencia y técnica.
11. Aplicación didáctica.
12. Conclusión y bibliografía.

### 6.1. Introducción

Las **cónicas** (elipse, hipérbola y parábola) son las curvas que se obtienen al cortar un cono con un plano. Se estudian desde la Grecia clásica y aparecen en las órbitas de los planetas, en las trayectorias de los proyectiles, en los faros y en las antenas. Las **curvas técnicas** (óvalos, ovoides, espirales, cicloides, evolventes, hélices) son curvas construidas, con frecuencia por enlaces de arcos o por generación mecánica, muy usadas en arquitectura, mecánica y diseño.

**Currículo de CyL.**
- **EPVA 3.º ESO**: "Tangencias y enlaces. **Curvas técnicas**. Su uso en el diseño".
- **Dibujo Técnico I**: "Tangencias básicas y enlaces. Curvas técnicas"; criterio 2.3 (trazar curvas aplicando sus propiedades). En el sistema axonométrico: "Aplicación del óvalo isométrico como representación simplificada de formas circulares".
- **Dibujo Técnico II**: "**Curvas cónicas: elipse, hipérbola y parábola. Propiedades y métodos de construcción. Rectas tangentes e intersección con una recta. Trazado con y sin herramientas digitales**". Criterio 2.4: "Trazar curvas cónicas, sus rectas tangentes e intersecciones de rectas aplicando propiedades y métodos de construcción, mostrando interés por la precisión".
- **Dibujo Técnico Aplicado a las Artes Plásticas y al Diseño I**: "Resolución de problemas de tangencias básicas. Curvas técnicas y enlaces".

> **Para el examen:** distingue con claridad **óvalo** (curva técnica de arcos de circunferencia, con dos ejes de simetría) y **elipse** (cónica, curva de curvatura continuamente variable). Es el error conceptual más frecuente y un buen modo de mostrar rigor.

### 6.2. Las cónicas como secciones del cono

**Historia.** **Menecmo** (s. IV a. C.) las descubrió al buscar la duplicación del cubo; **Apolonio de Perga** (*Cónicas*, 8 libros, h. 200 a. C.) les dio los nombres de **elipse** (defecto), **parábola** (igualdad) e **hipérbola** (exceso) y las obtuvo todas de un mismo cono variando el plano. **Hipatia de Alejandría** escribió un comentario a las *Cónicas* (perdido). Johannes **Kepler** (*Astronomia nova*, 1609) demostró que las órbitas planetarias son elipses con el Sol en un foco e introdujo el término *focus*. **Galileo** (*Discorsi*, 1638) probó que la trayectoria de un proyectil (sin rozamiento) es una parábola.

**Secciones de una superficie cónica de revolución** (semiángulo en el vértice α) por un plano que forma un ángulo β con el eje (sin pasar por el vértice):
- **β = 90°**: circunferencia.
- **β > α**: **elipse** (el plano corta a todas las generatrices).
- **β = α**: **parábola** (el plano es paralelo a una generatriz).
- **β < α**: **hipérbola** (el plano corta a las dos hojas del cono; es paralelo a dos generatrices).
Si el plano pasa por el vértice se obtienen cónicas degeneradas (un punto, una recta, dos rectas).

**Teorema de Dandelin (1822).** Las esferas inscritas en el cono y tangentes al plano secante lo tocan en los **focos** de la cónica; los planos de las circunferencias de tangencia de las esferas con el cono cortan al plano secante según las **directrices**. Este teorema une la definición como sección con las definiciones métricas.

### 6.3. Definiciones métricas y elementos comunes

**Definición por foco y directriz**: una cónica es el lugar de los puntos P cuya razón entre la distancia a un punto fijo (foco F) y a una recta fija (directriz d) es constante: PF / d(P, d) = **e** (excentricidad). **e < 1** elipse; **e = 1** parábola; **e > 1** hipérbola (la circunferencia es el caso límite e = 0).

**Elementos**: ejes (real o mayor 2a; imaginario o menor 2b), vértices, centro, focos (distancia focal 2c), radios vectores (segmentos que unen un punto con los focos), **circunferencia principal** (centro O, radio a; lugar de los pies de las perpendiculares desde los focos a las tangentes) y **circunferencias focales** (centro en un foco, radio 2a; lugar de los simétricos del otro foco respecto a las tangentes). En la parábola, la circunferencia principal es la tangente en el vértice y la focal es la directriz.

### 6.4. La elipse

**Definición**: lugar de los puntos cuya **suma** de distancias a los focos es constante e igual al eje mayor: PF + PF' = 2a. Relación: **a² = b² + c²**. Excentricidad e = c/a.

**Hallar los focos dados los ejes**: con centro en un extremo C del eje menor y radio a, arco que corta al eje mayor en F y F'.

**Trazado por puntos (definición focal).**
1. Dibujar los ejes y los focos.
2. Tomar un punto N cualquiera del eje mayor entre los focos.
3. Con centro en F y radio AN, y con centro en F' y radio NB (A y B, vértices), arcos que se cortan en cuatro puntos de la elipse (intercambiando los focos).
4. Repetir con otros puntos N y unir a mano alzada o con plantilla de curvas.

**Trazado por afinidad (circunferencias concéntricas)**: circunferencias de centro O y radios a y b; un radio cualquiera las corta en M (mayor) y N (menor); la paralela al eje menor por M y la paralela al eje mayor por N se cortan en un punto de la elipse.

**Método del jardinero**: cuerda de longitud 2a fija en los focos, lápiz tensándola (aplicación directa de la definición, útil en el patio o en obra).

**Tangente en un punto P**: es la **bisectriz exterior** del ángulo formado por los radios vectores PF y PF'. (Propiedad óptica: un rayo que sale de un foco se refleja en la elipse y pasa por el otro; "salas de los susurros".)

**Tangentes desde un punto exterior Q (pasos).**
1. Trazar la circunferencia focal de F' (centro F', radio 2a).
2. Trazar la circunferencia de centro Q y radio QF.
3. Se cortan en M y N (simétricos de F respecto a las tangentes buscadas).
4. Las tangentes son las **mediatrices** de FM y FN.
5. Los puntos de tangencia están en F'M y F'N.

**Diámetros conjugados**: cada diámetro tiene su conjugado (el que pasa por los puntos medios de las cuerdas paralelas al primero). Con un par de diámetros conjugados se traza la elipse por afinidad o por haces proyectivos (método del paralelogramo); es el caso habitual en perspectiva.

### 6.5. La hipérbola

**Definición**: lugar de los puntos cuya **diferencia** de distancias a los focos es constante: |PF − PF'| = 2a. Relación: **c² = a² + b²**. Tiene dos ramas y dos **asíntotas** (rectas a las que se acerca sin tocarlas), que son las diagonales del rectángulo de lados 2a y 2b. Si a = b, la hipérbola es **equilátera** (asíntotas perpendiculares).

**Trazado por puntos**: tomar N en el eje real **fuera** del segmento FF'; con centros en F y F' y radios AN y BN, arcos que se cortan en puntos de la curva.

**Tangente en un punto**: **bisectriz interior** del ángulo de los radios vectores. **Tangentes desde un punto exterior**: como en la elipse, con la circunferencia focal (centro F', radio 2a) y la de centro Q y radio QF.

### 6.6. La parábola

**Definición**: lugar de los puntos que **equidistan del foco F y de la directriz d**: PF = d(P, d). Elementos: eje (perpendicular a d por F), vértice V (punto medio entre F y la directriz), **parámetro** p (distancia del foco a la directriz).

**Trazado por puntos.**
1. Trazar paralelas a la directriz a distancias d₁, d₂, d₃...
2. Con centro en F y radio igual a cada distancia, cortar la paralela correspondiente.
3. Unir los puntos simétricos respecto al eje.

**Trazado por haces proyectivos (envolvente de tangentes)**: dividir en partes iguales dos segmentos tangentes concurrentes y unir 1-1', 2-2'...: las rectas envuelven un arco de parábola (técnica del "hilo tensado" y de muchas obras de arte de hilos).

**Tangente en un punto P**: **bisectriz** del ángulo formado por el radio vector PF y la perpendicular desde P a la directriz. Propiedad óptica: los rayos paralelos al eje se reflejan pasando por el foco (antenas parabólicas, hornos solares, faros).

### 6.7. Intersección de una recta con una cónica; las cónicas como figuras homológicas

**Intersección recta-cónica** (sin dibujar la curva): los puntos de intersección son centros de circunferencias que pasan por un foco y son tangentes a la circunferencia focal del otro foco (o a la directriz en la parábola), con centro sobre la recta dada. Se reduce así a un problema de **Apolonio** (caso PPC o PPR): se toma el simétrico del foco respecto a la recta y se resuelve por potencia (tema 38). Es el método que pide el criterio 2.4 de Dibujo Técnico II.

**Las cónicas como homológicas de la circunferencia**: toda cónica es la figura homóloga de una circunferencia (tema 37). Según que la circunferencia no corte, sea tangente o corte a la recta límite, se obtiene una elipse, una parábola o una hipérbola. Por eso en perspectiva cónica una circunferencia se ve como elipse (y nunca como óvalo, aunque en el aula se aproxime por óvalos).

### 6.8. Curvas técnicas: óvalos, ovoides y espirales

**Óvalo**: curva cerrada y plana formada por **cuatro arcos de circunferencia** enlazados, con **dos ejes de simetría**.

**Óvalo dados los dos ejes AB (mayor) y CD (menor) (pasos).**
1. Dibujar los ejes perpendiculares en su punto medio O.
2. Con centro en O y radio OA, arco que corta la prolongación de OC en E.
3. Con centro en C y radio CE, arco que corta el segmento AC en F.
4. La **mediatriz de AF** corta al eje mayor en O₁ y a la prolongación del menor en O₂.
5. Hallar O₃ y O₄ simétricos de O₁ y O₂ respecto a O.
6. Unir O₂ con O₁ y O₃, y O₄ con O₁ y O₃, y prolongar: en esas rectas están los puntos de enlace.
7. Trazar los arcos de centros O₁ y O₃ (pequeños) y O₂ y O₄ (grandes) entre los puntos de enlace.

**Óvalo dado el eje mayor**: dividirlo en tres partes iguales; circunferencias con centro en los puntos de división y radio un tercio, que se cortan en los otros dos centros; unir y trazar los arcos mayores.

**Óvalo isométrico**: representación simplificada de la circunferencia en perspectiva isométrica, construida a partir del rombo en que se transforma el cuadrado circunscrito (centros en los vértices de ángulo obtuso y en las intersecciones de las alturas del rombo).

**Ovoide**: curva cerrada de arcos de circunferencia con **un solo eje de simetría**. Dado el eje menor CD:
1. Circunferencia de diámetro CD y centro O; diámetro perpendicular, extremo E.
2. Rectas CE y DE prolongadas.
3. Con centros en C y D y radio CD, arcos que cortan esas rectas en F y G.
4. Con centro en E y radio EF, arco FG.

**Espirales**: curvas planas abiertas que dan vueltas alrededor de un punto alejándose de él.
- **Espiral de dos, tres o más centros** (falsas espirales o volutas): arcos enlazados con centros en los vértices de un segmento o de un polígono, con radios que crecen en el lado del polígono en cada cuarto de vuelta. Base de la **voluta jónica** descrita por Vitruvio (*De architectura*, s. I a. C.).
- **Espiral de Arquímedes** (*Sobre las espirales*, s. III a. C.): r = a·θ; el radio crece uniformemente con el ángulo. Trazado: dividir una circunferencia en 12 sectores y su radio en 12 partes; el punto k está en el radio k a la distancia k/12. Aplicación: levas, surcos de un disco de vinilo.
- **Espiral logarítmica** (Jacob Bernoulli la llamó *spira mirabilis*, s. XVII): el ángulo con el radio es constante; aparece en conchas (nautilus) y en el crecimiento de muchas formas naturales. La **espiral áurea**, de arcos de cuarto de circunferencia en rectángulos áureos sucesivos, es una aproximación por arcos.

### 6.9. Curvas cíclicas, evolvente y hélice

**Cicloide**: curva que describe un punto de una circunferencia que **rueda sin deslizar** sobre una recta (la válvula de una rueda de bicicleta). Trazado:
1. Dibujar la circunferencia generatriz y rectificar su longitud 2πr sobre la recta base.
2. Dividir la circunferencia y el segmento rectificado en 12 partes iguales.
3. Levantar perpendiculares por las divisiones del segmento hasta la línea de centros: posiciones sucesivas del centro.
4. Por las divisiones de la circunferencia, trazar paralelas a la base.
5. Con centro en cada posición del centro y radio r, cortar la paralela correspondiente: puntos de la cicloide.
Christiaan Huygens demostró (1673) que la cicloide es **tautócrona** y Johann Bernoulli planteó en 1696 el problema de la **braquistócrona**, cuya solución es también la cicloide.

- **Epicicloide**: la circunferencia rueda por el **exterior** de otra. **Hipocicloide**: por el **interior**. Aplicaciones: perfiles de engranajes cicloidales, el espirógrafo.
- **Evolvente de circunferencia**: curva que describe el extremo de un hilo tenso que se desenrolla de una circunferencia. Trazado: dividir la circunferencia en partes iguales, trazar las tangentes en cada división y llevar sobre cada una la longitud rectificada del arco correspondiente. Es el **perfil de los dientes de la mayoría de los engranajes** actuales.
- **Hélice cilíndrica**: curva alabeada (no plana) que describe un punto que gira alrededor de un eje y avanza a la vez paralelo a él de forma uniforme. **Paso**: avance en una vuelta. En el desarrollo del cilindro, la hélice es una recta. Aplicaciones: roscas, muelles, escaleras de caracol (la escalera de Bramante en el Vaticano, h. 1505), columnas salomónicas. **Hélice cónica**: sobre un cono.
- **Catenaria**: forma que adopta una cadena colgada de sus extremos; Galileo la creyó una parábola; Huygens, Leibniz y Johann Bernoulli hallaron su ecuación en 1691. Invertida, es la forma ideal de un arco que trabaja solo a compresión (Gaudí, maquetas polifuniculares de la Colonia Güell, desde 1898).

### 6.10. Aplicaciones

- **Arquitectura**: arcos catenarios y parabólicos de Gaudí (Colegio de las Teresianas, 1888-1890); torre de Shújov en Moscú (hiperboloide de una hoja, 1920-1922); hiperboloides de Eduardo Torroja en el **Hipódromo de la Zarzuela** (Madrid, 1935-1941); paraboloides hiperbólicos de **Félix Candela** (restaurante Los Manantiales, Xochimilco, 1958), superficies que contienen hipérbolas y parábolas; *Gateway Arch* de Saint Louis (Eero Saarinen, 1963-1965), catenaria ponderada. La **plaza de San Pedro** de Bernini (1656-1667) es un **óvalo** y no una elipse (la columnata se traza con arcos de circunferencia: el ejemplo perfecto de la diferencia).
- **Ciencia y técnica**: órbitas (Kepler), balística (Galileo), faros y antenas parabólicas, litotricia extracorpórea (reflector elíptico que concentra en un foco las ondas generadas en el otro), torres de refrigeración hiperbólicas, sistemas de navegación hiperbólica (LORAN), engranajes de evolvente, levas de espiral de Arquímedes.
- **Arte**: la elipse en la perspectiva de cualquier forma circular (cuencos de Zurbarán, Cézanne y la "deformación" de las elipses de sus bodegones), el arte de hilos tensos que genera envolventes parabólicas, las curvas en la escultura constructivista (Naum Gabo, *Linear Construction*, 1942-1943) y en la obra de Antoine Pevsner.

### 6.11. Aplicación didáctica

**Situación de aprendizaje (Dibujo Técnico II): "Cónicas en mi ciudad".**
1. Experiencia inicial: linterna sobre la pared (el cono de luz cortado por el plano de la pared da circunferencia, elipse, parábola o hipérbola según la inclinación) y cortes de un cono de poliestireno o plastilina.
2. Trazado de las tres cónicas por puntos a partir de su definición, con tangentes (criterio 2.4), y comprobación en GeoGebra ("trazado con y sin herramientas digitales", como dice el decreto).
3. Método del jardinero en el patio: elipse de 6 m con cuerda y estacas.
4. Rastreo fotográfico de cónicas y curvas técnicas en el entorno (puentes, fuentes, chorros de agua, platos en perspectiva, la plaza Mayor de Salamanca o los arcos de un claustro) y análisis: ¿óvalo o elipse? ¿catenaria o parábola?
5. Diseño de un objeto (una lámpara, una pieza de mobiliario urbano) basado en una curva técnica, con plano acotado (conexión con el tema 31).
**Evaluación**: precisión de los trazados, uso correcto de las propiedades, calidad del análisis fotográfico. **Diversidad**: plantillas de curvas y GeoGebra para quien tenga dificultades motrices; para altas capacidades, demostración del teorema de Dandelin con un modelo 3D.

### 6.12. Conclusión

Las cónicas son el ejemplo más antiguo y fecundo de cómo una construcción geométrica pura (cortar un cono) acaba explicando el universo (Kepler) y fundamentando la técnica (antenas, faros, engranajes). Las curvas técnicas, por su parte, muestran la inventiva del dibujo para resolver con regla y compás formas que el diseño, la arquitectura y la mecánica necesitan. Juntas ofrecen al alumnado una experiencia completa de la geometría como lenguaje de la forma.

**Bibliografía básica**
- Lockwood, E. H. *A Book of Curves*. Cambridge: Cambridge University Press, 1961.
- Izquierdo Asensi, F. *Geometría descriptiva*. Madrid.
- Rodríguez de Abajo, F. J. y Álvarez Bengoa, V. *Dibujo técnico*. San Sebastián: Donostiarra.
- Courant, R. y Robbins, H. *¿Qué son las matemáticas?* México: FCE.
- Boyer, C. B. *Historia de la matemática*. Madrid: Alianza.
- Pedoe, D. *La geometría en el arte*. Barcelona: Gustavo Gili, 1979.

---

## 7. Para recordar

1. Lugar geométrico: mediatriz (equidistan de dos puntos), bisectriz (de dos rectas), **arco capaz** (ven un segmento bajo un ángulo dado).
2. Ángulo **inscrito** = mitad del central que abarca el mismo arco; inscrito en una semicircunferencia = 90° (Tales).
3. Arco capaz: mediatriz de AB + tangente en A con ángulo α + perpendicular a ella por A → centro O.
4. **Potencia**: PA·PB = d² − r² = PT²; positiva fuera, nula sobre, negativa dentro.
5. **Eje radical**: igual potencia respecto a dos circunferencias; perpendicular a la línea de centros. **Centro radical**: corte de los tres ejes.
6. Polígonos: suma de ángulos (n − 2)·180°; diagonales n(n − 3)/2; construibles si n = 2ᵏ·(primos de Fermat distintos) — Gauss 1796 (17 lados), Wantzel 1837; heptágono y eneágono, solo aproximados.
7. Pentágono inscrito (Ptolomeo): punto medio M del radio, arco de radio MC → CN lado del pentágono y ON lado del decágono. Dado el lado: diagonal = lado × φ.
8. Estrellado {n/p} verdadero si n y p son primos entre sí; el hexagrama es falso estrellado.
9. Dos simetrías axiales: ejes paralelos → **traslación** (doble de la distancia); ejes concurrentes → **giro** (doble del ángulo).
10. Homotecia: OA' = k·OA; rectas homólogas paralelas; áreas × k². Dos circunferencias tienen dos centros de homotecia.
11. **Inversión**: OA·OA' = k; recta que no pasa por O ↔ circunferencia que pasa por O; conserva ángulos y tangencias (Peaucellier, 1864).
12. **Homología**: puntos homólogos alineados con el centro; rectas homólogas se cortan en el eje; rectas límite paralelas al eje; distancia centro-RL = distancia eje-RL'.
13. **Afinidad** = homología de centro impropio; conserva el paralelismo; la elipse es afín de la circunferencia. Abatimientos y secciones de prismas: afinidad; secciones de pirámides y perspectiva cónica: homología.
14. Tangencias: tangente ⟂ radio; punto de tangencia alineado con los centros; marcar **centros y puntos de enlace**. Apolonio: 10 casos, métodos de potencia, dilatación e inversión.
15. Cónicas: elipse PF + PF' = 2a (a² = b² + c²); hipérbola |PF − PF'| = 2a (c² = a² + b²); parábola PF = d(P, directriz). Tangente: bisectriz exterior (elipse), interior (hipérbola). **Óvalo ≠ elipse**.
