## 1. Tema 48. Sistema axonométrico ortogonal. Isométrica. Dimétrica. Trimétrica. Escalas gráficas y reducciones

### Índice
1. Introducción: justificación y relación con el currículo.
2. Los sistemas de representación y el lugar de la axonometría.
3. Fundamentos del sistema axonométrico ortogonal: triedro, plano del cuadro y triángulo de trazas.
4. Coeficientes de reducción: definición, relación fundamental y obtención gráfica.
5. Tipos: isométrica, dimétrica y trimétrica. Perspectivas normalizadas.
6. Escalas gráficas y reducciones: escala axonométrica, escala isométrica, dibujo isométrico.
7. Perspectiva y dibujo isométrico de la circunferencia: elipse y óvalo.
8. Historia y aplicaciones en el arte, la arquitectura y la técnica.
9. Aplicación didáctica.
10. Conclusión y bibliografía.

### 1.1. Introducción

La axonometría es el sistema que permite "ver" una pieza de un solo golpe de vista, con sus tres dimensiones, y a la vez **medir** sobre el dibujo. Esa doble condición, intuitiva y métrica, la convierte en el lenguaje habitual de los catálogos técnicos, las instrucciones de montaje, la ilustración de patentes y el dibujo arquitectónico de vanguardia. Para el profesorado de Dibujo es además el puente didáctico entre el sistema diédrico, abstracto, y la percepción espacial del alumnado.

Este tema estudia la **axonometría ortogonal** (proyección cilíndrica ortogonal sobre un plano oblicuo a los tres ejes), sus tres variantes según la inclinación de los ejes (**isométrica, dimétrica y trimétrica**) y el problema central de las **medidas**: cómo se reducen las longitudes y cómo se construyen las escalas gráficas que permiten dibujar sin calcular.

**Currículo de Castilla y León.**
- **EPVA, 3.º ESO** (Decreto 39/2022): saber básico "Formas tridimensionales en el plano. Las proyecciones. Los sistemas de representación" y criterio **7.4**: "comprendiendo y practicando los procesos de construcción de perspectivas isométricas y caballeras aplicadas a volúmenes elementales".
- **Dibujo Técnico I** (Decreto 40/2022), bloque B *Geometría proyectiva*: "Sistema axonométrico, ortogonal y oblicuo. Perspectivas isométrica y caballera. **Disposición de los ejes y uso de los coeficientes de reducción**. Elementos básicos: punto, recta, plano. Aplicación del óvalo isométrico como representación simplificada de formas circulares". Criterios **3.4** ("Definir elementos y figuras planas en sistemas axonométricos") y **3.5** ("seleccionando la axonometría adecuada, disponiendo la posición de los ejes en función de la importancia relativa de las caras que se deseen mostrar y utilizando en su caso los coeficientes de reducción determinados").
- **Dibujo Técnico II**: "Sistema axonométrico, ortogonal y oblicuo. Representación de figuras y sólidos"; criterio 3.4 ("Recrear la realidad tridimensional mediante la representación de sólidos en perspectivas axonométrica y cónica").
- **Dibujo Técnico Aplicado a las Artes Plásticas y al Diseño I**: "Sistema axonométrico, ortogonal y oblicuo. Perspectivas isométrica y caballera. Disposición de los ejes y uso de los coeficientes de reducción"; criterios 3.4 y 3.5 (diseño de envases en isométrica o caballera). **DTAAPD II**: criterio 3.1, "Dibujar, en las perspectivas isométrica y caballera, formas volumétricas incorporando curvas".

> **Para el examen:** cita el criterio 3.5 de Dibujo Técnico I casi literal ("disponer los ejes en función de la importancia relativa de las caras"): demuestra que conoces el decreto y justifica por qué una dimétrica o una trimétrica pueden ser mejores que la isométrica para una pieza concreta. Recuerda además que la isométrica aparece en **todas** las partes prácticas publicadas de Castilla y León (2024: isométrica 3:2 con coeficiente; 2026: isométrica 1:1 sin coeficiente; resumen no verificado contra el PDF): domina las escalas.

### 1.2. Los sistemas de representación y el lugar de la axonometría

Un **sistema de representación** establece una correspondencia biunívoca entre los elementos del espacio y sus imágenes en el plano, de modo que el dibujo permite reconstruir el objeto (reversibilidad). Se clasifican por el tipo de proyección:

| Proyección | Sistemas | ¿Se mide directamente? |
|---|---|---|
| Cilíndrica ortogonal sobre varios planos | Diédrico, planos acotados | Sí, en verdadera magnitud si el elemento es paralelo al plano |
| Cilíndrica ortogonal sobre un plano oblicuo a los ejes | **Axonometría ortogonal** (isométrica, dimétrica, trimétrica) | Sí, aplicando coeficientes de reducción |
| Cilíndrica oblicua | Axonometría oblicua (caballera, militar) | Sí, con coeficiente en el eje oblicuo |
| Cónica o central | Perspectiva cónica | No directamente (las medidas se deforman con la distancia) |

La norma internacional de referencia es la serie **ISO 5456** (*Dibujos técnicos. Métodos de proyección*): la parte 3 trata las representaciones axonométricas y la parte 4 la proyección central; en España se adoptó como UNE-EN ISO 5456 (año de las versiones vigentes, no verificado). En la clasificación de ISO 5456-3 la axonometría es una **proyección paralela sobre un único plano**, que muestra el objeto con sus tres dimensiones.

La axonometría es un sistema "de medida" y "perspectivo" a la vez (DTAAPD I, criterio 3.1: "distinguiendo los sistemas de medida de los sistemas perspectivos"). Conserva el **paralelismo** (rectas paralelas en el espacio se proyectan paralelas) y la **razón simple** (el punto medio de un segmento se proyecta en el punto medio de su proyección), pero no las longitudes ni los ángulos.

### 1.3. Fundamentos del sistema axonométrico ortogonal

**Elementos.**
- **Triedro de referencia**: tres planos perpendiculares entre sí (XOY, XOZ, YOZ) que se cortan en los ejes OX, OY, OZ, con origen O. El objeto se refiere a él por sus coordenadas (x, y, z).
- **Plano del cuadro o de proyección** (π): plano oblicuo a los tres ejes, sobre el que se proyecta.
- **Dirección de proyección**: perpendicular a π (por eso la axonometría es *ortogonal*).
- **Triángulo de trazas** (o fundamental): el plano π corta a los tres ejes en los puntos X, Y, Z; el triángulo XYZ tiene por lados las trazas de π con los planos coordenados.
- **Proyecciones**: cada punto P del espacio se define por su proyección directa P' y por una proyección secundaria, normalmente la de su proyección sobre el plano XOY (P'₁). Sin la secundaria, una sola proyección no determina el punto (tema 49).

**Propiedades del triángulo de trazas** (fig. 1).
1. Es siempre **acutángulo**: sus ángulos son agudos porque los tres ejes son perpendiculares entre sí.
2. Las proyecciones de los ejes son las **alturas** del triángulo, y la proyección del origen O' es su **ortocentro**. Razón: el eje OZ es perpendicular al plano XOY, que contiene el lado XY; al proyectar ortogonalmente sobre π, la proyección de OZ resulta perpendicular a XY (teorema de las tres perpendiculares).
3. Por tanto, los ángulos entre las proyecciones de los ejes son **obtusos** (entre 90° y 180°) y suman 360°.
4. Cada lado del triángulo es la traza de π con un plano coordenado: XY con XOY, XZ con XOZ, YZ con YOZ.

<svg xmlns="http://www.w3.org/2000/svg" width="330" height="294" viewBox="0 0 330 294">
  <line x1="40.0" y1="210.0" x2="290.0" y2="210.0" stroke="black" stroke-width="1.5"/>
  <line x1="290.0" y1="210.0" x2="120.0" y2="30.0" stroke="black" stroke-width="1.5"/>
  <line x1="120.0" y1="30.0" x2="40.0" y2="210.0" stroke="black" stroke-width="1.5"/>
  <line x1="120.0" y1="134.4" x2="172.1" y2="85.2" stroke="black" stroke-width="0.7" stroke-dasharray="4,3"/>
  <line x1="120.0" y1="134.4" x2="81.2" y2="117.2" stroke="black" stroke-width="0.7" stroke-dasharray="4,3"/>
  <line x1="120.0" y1="134.4" x2="120.0" y2="210.0" stroke="black" stroke-width="0.7" stroke-dasharray="4,3"/>
  <line x1="120.0" y1="134.4" x2="40.0" y2="210.0" stroke="black" stroke-width="1.2"/>
  <line x1="120.0" y1="134.4" x2="290.0" y2="210.0" stroke="black" stroke-width="1.2"/>
  <line x1="120.0" y1="134.4" x2="120.0" y2="30.0" stroke="black" stroke-width="1.2"/>
  <circle cx="120.0" cy="134.4" r="2.5" fill="black"/>
  <text x="26" y="224" font-size="12" font-family="sans-serif">X</text>
  <text x="294" y="224" font-size="12" font-family="sans-serif">Y</text>
  <text x="116" y="24" font-size="12" font-family="sans-serif">Z</text>
  <text x="126" y="138" font-size="12" font-family="sans-serif">O'</text>
  <text x="8" y="254" font-size="11" font-family="sans-serif">Fig. 1. Triángulo de trazas XYZ: los ejes O'X, O'Y, O'Z</text>
  <text x="8" y="267" font-size="11" font-family="sans-serif">son sus alturas</text>
</svg>

**Construcción 1. Situar los ejes a partir del triángulo de trazas.**
1. Dibujar el triángulo XYZ (acutángulo).
2. Trazar dos de sus alturas; su intersección es O'.
3. Las semirrectas O'X, O'Y, O'Z son los ejes axonométricos.

**Construcción 2 (inversa). Hallar el triángulo de trazas a partir de los ejes dados.**
1. Dibujar los tres ejes desde O' (ángulos obtusos).
2. Por un punto Z elegido en el eje O'Z, trazar la perpendicular a O'Z: corta a las prolongaciones de O'X y O'Y en X e Y.
3. Comprobar que YZ ⊥ O'X y XZ ⊥ O'Y.

> **Trampa típica:** decir que las proyecciones de los ejes son las *medianas* o las *bisectrices* del triángulo de trazas. Son las **alturas**, y O' es el **ortocentro** (no el baricentro ni el incentro). Solo en la isométrica coinciden todos esos puntos, porque el triángulo es equilátero.

### 1.4. Coeficientes de reducción

Un segmento paralelo a un eje se proyecta acortado, porque el eje está inclinado respecto al plano del cuadro. Si el eje OX forma con π un ángulo α, un segmento de longitud L sobre él se proyecta con longitud L·cos α. El **coeficiente de reducción** del eje es:

> cₓ = cos αₓ  (lo mismo para c_y y c_z)

**Relación fundamental.** Si n₁, n₂, n₃ son los cosenos directores de la normal a π respecto a los ejes, se cumple n₁² + n₂² + n₃² = 1. Como cada coeficiente es el seno del ángulo que forma el eje con esa normal (cᵢ² = 1 − nᵢ²), resulta:

> **cₓ² + c_y² + c_z² = 2**

De aquí se deducen los valores de los tipos (tabla del apartado 1.5) y una comprobación rápida de cualquier problema: si al calcular los coeficientes no suman 2 sus cuadrados, hay un error.

**Relación entre ángulos de los ejes y coeficientes.** El ángulo θ entre las proyecciones de dos ejes cumple cos θₓᵧ = −nₓ·nᵧ / (cₓ·cᵧ). Así se pasa de los ángulos que da un enunciado a los coeficientes, o al revés. Ejemplo trimétrico: si la normal a π tiene la dirección (1, 2, 3), los coeficientes son 0,964, 0,845 y 0,598 (la suma de cuadrados es 2) y los ángulos entre ejes valen ≈ 100,1°, 148,1° y 111,8° (suman 360°); cálculo propio de comprobación.

**Construcción 3. Obtener gráficamente los coeficientes (abatimiento de las caras del triedro).** Para hallar la escala de los ejes X e Y:
1. Tomar el lado XY del triángulo de trazas como charnela.
2. Abatir sobre π el triángulo rectángulo OXY: el vértice abatido O₀ está en la **semicircunferencia de diámetro XY** (el ángulo en O es recto, arco capaz de 90°) y sobre la **recta O'Z**, prolongación de la altura, porque el abatimiento se hace perpendicular a la charnela.
3. Los segmentos O₀X y O₀Y son los ejes en verdadera magnitud. Sobre ellos se llevan las medidas reales (1, 2, 3... cm).
4. Se devuelven a los ejes axonométricos O'X y O'Y con rectas **perpendiculares a XY** (paralelas a O₀O'): es una afinidad de eje XY.
5. Repetir con otro lado (por ejemplo YZ) para la escala del eje Z.
Resultado: tres **escalas axonométricas** gráficas, una por eje.

> **Para el examen:** explica que la construcción 3 es una **afinidad ortogonal** entre la cara abatida y su proyección, con eje la traza; enlaza así con el tema 37 (homología y afinidad) y demuestras visión de conjunto del temario.

### 1.5. Tipos: isométrica, dimétrica y trimétrica

Según cuántos ejes forman el mismo ángulo con el plano del cuadro:

| Tipo | Coeficientes | Ángulos entre ejes | Triángulo de trazas | Comentario |
|---|---|---|---|---|
| **Isométrica** | Los tres iguales: c = √(2/3) ≈ **0,816** | 120°, 120°, 120° | Equilátero | Cada eje forma 35°16' con π; la más usada |
| **Dimétrica** | Dos iguales y uno distinto | Dos ángulos iguales | Isósceles | Permite destacar una cara |
| **Trimétrica** | Los tres distintos | Tres ángulos distintos | Escaleno | La más "natural", la más laboriosa |

**Isométrica.** Al ser c² · 3 = 2, c = √(2/3) ≈ 0,8165. El ángulo de cada eje con π es arccos 0,8165 ≈ 35,26° (35°16'). Disposición habitual: eje Z vertical y ejes X e Y a 30° con la horizontal (ángulos de 120° entre ellos), trazables con el cartabón. Las tres caras visibles del cubo se ven igual, lo que resta jerarquía pero simplifica el trazado.

**Dimétrica normalizada (ISO 5456-3).** Eje Z vertical; los otros dos ejes forman con la horizontal ángulos de aproximadamente **7°** y **42°** (exactamente 7°10' y 41°25'); las proporciones de los coeficientes son **1 : 1 : ½**, con la reducción a la mitad en el eje de 42°. Comprobación: si dos coeficientes valen c y el tercero c/2, entonces 2c² + c²/4 = 2, c ≈ 0,943 y c/2 ≈ 0,471; con esos valores, la fórmula de los ángulos da 97,2° entre Z y el eje de 7° y 131,4° entre Z y el eje de 42° (cálculo propio). Muestra casi de frente la cara principal y deja la lateral como apoyo: muy útil cuando una cara concentra la información.

**Trimétrica.** Coeficientes y ángulos libres (dentro de la condición c² sumados = 2). La elige quien quiere evitar coincidencias visuales (aristas alineadas, diagonales que se superponen), por ejemplo en ilustración técnica de calidad.

**Criterio de elección (criterio 3.5 de DT I).**
1. Identificar la cara con más información (agujeros, curvas, rótulos).
2. Si hay una cara dominante, dimétrica con esa cara menos reducida; si las tres son equivalentes, isométrica.
3. Comprobar que ninguna diagonal ni arista importante queda alineada con la dirección de proyección (en isométrica, la diagonal del cubo se proyecta en un punto: el cubo se ve como hexágono regular y pierde lectura).

> **Trampa típica:** creer que en la isométrica los ejes X e Y forman 30° entre sí. Forman **120°** entre ellos; los 30° son con la **horizontal** del papel.

> **Trampa típica (videojuegos):** la llamada "perspectiva isométrica" de muchos videojuegos usa líneas con pendiente 1:2 (≈ 26,57° con la horizontal) porque se dibuja mejor en píxeles. Técnicamente es una **dimétrica**, no una isométrica.

### 1.6. Escalas gráficas y reducciones

En axonometría intervienen dos factores que no deben confundirse:
1. La **escala del dibujo** (E), como en cualquier plano: 1:1, 3:2, 1:2... (tema 36).
2. El **coeficiente de reducción** del eje (c), propio del sistema.

La medida que se lleva sobre el eje es: **L dibujada = L real × E × c**.

Ejemplo: arista de 40 mm, isométrica a escala 3:2 con coeficiente: 40 × 1,5 × 0,816 ≈ **49,0 mm**. Sin coeficiente (dibujo isométrico) a la misma escala: 40 × 1,5 = 60 mm.

**Perspectiva isométrica frente a dibujo isométrico.**
- **Perspectiva isométrica** (con reducción): se aplica 0,816 a todas las medidas paralelas a los ejes. Es la proyección exacta.
- **Dibujo isométrico** (sin reducción): se miden las longitudes reales sobre los ejes. La figura es semejante a la perspectiva, pero **ampliada** en la razón 1/0,816 ≈ **1,225** (un 22,5 % mayor). Es lo habitual en el croquis y en el aula, porque ahorra cálculo; los enunciados deben decir cuál piden ("sin coeficiente de reducción", "aplicando el coeficiente").

**Construcción 4. Escala isométrica gráfica** (fig. 2).
1. Trazar una horizontal y, desde un punto O, una recta a **45°** y otra a **30°** con ella.
2. Sobre la recta de 45° llevar la escala real (por ejemplo, en milímetros o centímetros).
3. Desde cada división, trazar **perpendiculares a la horizontal** (verticales) hasta cortar la recta de 30°.
4. Las divisiones de la recta de 30° forman la escala isométrica: cada unidad mide 0,816 de la real.
Justificación: un punto a distancia L sobre la recta de 45° tiene abscisa L·cos 45°; su vertical corta a la de 30° a la distancia L·cos 45° / cos 30° = L·0,7071/0,8660 = 0,8165·L.

<svg xmlns="http://www.w3.org/2000/svg" width="300" height="284" viewBox="0 0 300 284">
  <line x1="30.0" y1="200.0" x2="212.6" y2="200.0" stroke="black" stroke-width="0.7"/>
  <line x1="30.0" y1="200.0" x2="192.6" y2="37.4" stroke="black" stroke-width="1.5"/>
  <line x1="30.0" y1="200.0" x2="192.6" y2="106.1" stroke="black" stroke-width="1.5"/>
  <line x1="46.3" y1="183.7" x2="46.3" y2="190.6" stroke="black" stroke-width="0.6" stroke-dasharray="3,2"/>
  <circle cx="46.3" cy="183.7" r="1.5" fill="black"/>
  <circle cx="46.3" cy="190.6" r="1.5" fill="black"/>
  <line x1="62.5" y1="167.5" x2="62.5" y2="181.2" stroke="black" stroke-width="0.6" stroke-dasharray="3,2"/>
  <circle cx="62.5" cy="167.5" r="1.5" fill="black"/>
  <circle cx="62.5" cy="181.2" r="1.5" fill="black"/>
  <line x1="78.8" y1="151.2" x2="78.8" y2="171.8" stroke="black" stroke-width="0.6" stroke-dasharray="3,2"/>
  <circle cx="78.8" cy="151.2" r="1.5" fill="black"/>
  <circle cx="78.8" cy="171.8" r="1.5" fill="black"/>
  <line x1="95.1" y1="134.9" x2="95.1" y2="162.4" stroke="black" stroke-width="0.6" stroke-dasharray="3,2"/>
  <circle cx="95.1" cy="134.9" r="1.5" fill="black"/>
  <circle cx="95.1" cy="162.4" r="1.5" fill="black"/>
  <line x1="111.3" y1="118.7" x2="111.3" y2="153.1" stroke="black" stroke-width="0.6" stroke-dasharray="3,2"/>
  <circle cx="111.3" cy="118.7" r="1.5" fill="black"/>
  <circle cx="111.3" cy="153.1" r="1.5" fill="black"/>
  <line x1="127.6" y1="102.4" x2="127.6" y2="143.7" stroke="black" stroke-width="0.6" stroke-dasharray="3,2"/>
  <circle cx="127.6" cy="102.4" r="1.5" fill="black"/>
  <circle cx="127.6" cy="143.7" r="1.5" fill="black"/>
  <line x1="143.8" y1="86.2" x2="143.8" y2="134.3" stroke="black" stroke-width="0.6" stroke-dasharray="3,2"/>
  <circle cx="143.8" cy="86.2" r="1.5" fill="black"/>
  <circle cx="143.8" cy="134.3" r="1.5" fill="black"/>
  <line x1="160.1" y1="69.9" x2="160.1" y2="124.9" stroke="black" stroke-width="0.6" stroke-dasharray="3,2"/>
  <circle cx="160.1" cy="69.9" r="1.5" fill="black"/>
  <circle cx="160.1" cy="124.9" r="1.5" fill="black"/>
  <line x1="176.4" y1="53.6" x2="176.4" y2="115.5" stroke="black" stroke-width="0.6" stroke-dasharray="3,2"/>
  <circle cx="176.4" cy="53.6" r="1.5" fill="black"/>
  <circle cx="176.4" cy="115.5" r="1.5" fill="black"/>
  <line x1="192.6" y1="37.4" x2="192.6" y2="106.1" stroke="black" stroke-width="0.6" stroke-dasharray="3,2"/>
  <circle cx="192.6" cy="37.4" r="1.5" fill="black"/>
  <circle cx="192.6" cy="106.1" r="1.5" fill="black"/>
  <text x="133" y="33" font-size="10" font-family="sans-serif">verdadera magnitud (45°)</text>
  <text x="153" y="124" font-size="10" font-family="sans-serif">escala isométrica (30°)</text>
  <text x="20" y="214" font-size="12" font-family="sans-serif">O</text>
  <text x="8" y="244" font-size="11" font-family="sans-serif">Fig. 2. Escala isométrica: proyectar en vertical de</text>
  <text x="8" y="257" font-size="11" font-family="sans-serif">la recta a 45° a la de 30°</text>
</svg>

**Construcción 5. Escala de reducción cualquiera (Tales).** Para un coeficiente c = p/q (por ejemplo 2/3 o ½):
1. Desde un punto O trazar dos rectas: r (medidas reales) y s (medidas reducidas), con cualquier ángulo entre ellas.
2. Llevar sobre r, con la regla, q unidades (punto A) y sobre s, p unidades (punto B).
3. Unir A con B.
4. Para cualquier longitud real L llevada sobre r desde O, la paralela a AB por su extremo corta a s en L·p/q (teorema de Tales: OB/OA = p/q).
En la práctica: es la división de un segmento en partes proporcionales del tema 33. Para coeficientes irracionales (0,943, 0,471) se usa la construcción 3 o se calcula con la calculadora (permitida en la prueba práctica de 2026, no programable; no verificado).

**Escala gráfica del dibujo.** Cuando además se pide una escala no 1:1, conviene construir **una sola escala combinada** (escala × coeficiente) para cada eje: se gana tiempo y se evita multiplicar cada cota.

> **Para el examen:** en el práctico, escribe en una esquina, en línea fina, "Isométrica E 3:2 con c = 0,816 → factor 1,225" y la escala gráfica construida. El tribunal valora la **claridad del proceso** (15 % en 2026, no verificado) y ve que dominas la diferencia entre escala y coeficiente.

### 1.7. La circunferencia en axonometría ortogonal: elipse y óvalo

Una circunferencia situada en un plano coordenado se proyecta como **elipse**:
- **Eje mayor**: perpendicular a la proyección del eje coordenado *perpendicular* a ese plano (para una circunferencia horizontal, en XOY, el eje mayor es horizontal, perpendicular a O'Z). Mide el **diámetro verdadero** en la perspectiva con reducción, porque el diámetro paralelo a π no se reduce.
- **Eje menor**: sobre la dirección de esa proyección del eje perpendicular. En la isométrica mide D·(1/√3) ≈ 0,577·D en perspectiva.
- En el **dibujo isométrico** (ampliado 1,225): eje mayor ≈ 1,22·D y eje menor ≈ 0,71·D.

**Construcción 6. Elipse exacta por ocho puntos (afinidad).**
1. Dibujar el cuadrado circunscrito a la circunferencia en axonometría (un rombo en isométrica) y sus medianas: dan 4 puntos de tangencia (puntos medios de los lados).
2. Trazar las diagonales del rombo.
3. En verdadera magnitud, la circunferencia corta a las diagonales del cuadrado a 0,707·r del centro en cada dirección. Se obtiene llevando sobre un lado (en escala del eje) la distancia r·√2/2 desde el centro del lado y trazando paralelas al otro eje: cortan a las diagonales en otros 4 puntos.
4. Unir los 8 puntos a mano o con plantilla de curvas.

**Construcción 7. Óvalo isométrico de cuatro centros** (fig. 3; sustituto aproximado de la elipse, citado expresamente en DT I).
1. Dibujar el rombo (lado = diámetro en dibujo isométrico) con ángulos de 120° y 60°.
2. Los vértices de **120°** (O₁ y O₂) son centros de los arcos mayores.
3. Unir cada vértice de 120° con los puntos medios de los dos lados opuestos; estas rectas cortan a la **diagonal mayor** en O₃ y O₄, centros de los arcos menores.
4. Arcos mayores: centro O₁ (y O₂), radio O₁ hasta el punto medio de los lados opuestos.
5. Arcos menores: centro O₃ (y O₄), hasta los mismos puntos medios, que son los puntos de enlace (tangencia).
Comprobación: las rectas O₁-punto medio son perpendiculares a los lados (el triángulo que forman los dos vértices de 120° y uno de 60° es equilátero, y esas rectas son sus medianas), así que los arcos son tangentes al rombo en sus puntos medios.

<svg xmlns="http://www.w3.org/2000/svg" width="320" height="304" viewBox="0 0 320 304">
  <line x1="160.0" y1="60.0" x2="263.9" y2="120.0" stroke="black" stroke-width="1.2"/>
  <line x1="263.9" y1="120.0" x2="160.0" y2="180.0" stroke="black" stroke-width="1.2"/>
  <line x1="160.0" y1="180.0" x2="56.1" y2="120.0" stroke="black" stroke-width="1.2"/>
  <line x1="56.1" y1="120.0" x2="160.0" y2="60.0" stroke="black" stroke-width="1.2"/>
  <line x1="56.1" y1="120.0" x2="263.9" y2="120.0" stroke="black" stroke-width="0.6" stroke-dasharray="8,3,2,3"/>
  <line x1="160.0" y1="60.0" x2="160.0" y2="180.0" stroke="black" stroke-width="0.6" stroke-dasharray="8,3,2,3"/>
  <line x1="160.0" y1="60.0" x2="108.0" y2="150.0" stroke="black" stroke-width="0.6" stroke-dasharray="3,2"/>
  <line x1="160.0" y1="60.0" x2="212.0" y2="150.0" stroke="black" stroke-width="0.6" stroke-dasharray="3,2"/>
  <line x1="160.0" y1="180.0" x2="108.0" y2="90.0" stroke="black" stroke-width="0.6" stroke-dasharray="3,2"/>
  <line x1="160.0" y1="180.0" x2="212.0" y2="90.0" stroke="black" stroke-width="0.6" stroke-dasharray="3,2"/>
  <path d="M 212.0 150.0 A 103.9 103.9 0 0 1 108.0 150.0" fill="none" stroke="black" stroke-width="2"/>
  <path d="M 108.0 90.0 A 103.9 103.9 0 0 1 212.0 90.0" fill="none" stroke="black" stroke-width="2"/>
  <path d="M 108.0 150.0 A 34.6 34.6 0 0 1 108.0 90.0" fill="none" stroke="black" stroke-width="2"/>
  <path d="M 212.0 90.0 A 34.6 34.6 0 0 1 212.0 150.0" fill="none" stroke="black" stroke-width="2"/>
  <circle cx="160.0" cy="60.0" r="2.2" fill="black"/>
  <circle cx="160.0" cy="180.0" r="2.2" fill="black"/>
  <circle cx="125.4" cy="120.0" r="2.2" fill="black"/>
  <circle cx="194.6" cy="120.0" r="2.2" fill="black"/>
  <text x="165" y="57" font-size="12" font-family="sans-serif">O1</text>
  <text x="165" y="193" font-size="12" font-family="sans-serif">O2</text>
  <text x="119" y="114" font-size="12" font-family="sans-serif">O3</text>
  <text x="189" y="114" font-size="12" font-family="sans-serif">O4</text>
  <text x="8" y="264" font-size="11" font-family="sans-serif">Fig. 3. Óvalo isométrico de cuatro centros inscrito en</text>
  <text x="8" y="277" font-size="11" font-family="sans-serif">el rombo</text>
</svg>

> **Trampa típica:** usar el óvalo en una dimétrica o trimétrica. El óvalo de cuatro centros solo funciona en el rombo isométrico (ángulos de 60° y 120°); en las demás, elipse por puntos o por ejes conocidos.

### 1.8. Historia y aplicaciones en el arte, la arquitectura y la técnica

- **Antecedentes no científicos**: la pintura china de rollo usa proyecciones paralelas oblicuas que permiten "recorrer" la escena sin punto de vista fijo (p. ej. *A lo largo del río durante el festival Qingming*, atribuida a Zhang Zeduan, s. XII). Las ilustraciones de máquinas del Renacimiento (Agricola, *De re metallica*, 1556) mezclan vistas paralelas y cónicas.
- **Formalización**: **William Farish** presentó en Cambridge el método de la *isometrical perspective* (publicado en 1822) para dibujar máquinas e instrumentos de laboratorio. **Julius Weisbach** generalizó el método a las proyecciones dimétricas y trimétricas hacia 1844 (no verificado). La geometría descriptiva de **Gaspard Monge** (*Géométrie descriptive*, 1799) había dado el marco proyectivo.
- **Vanguardias**: El Lissitzky (*Proun*, 1919-1923) y De Stijl (**Theo van Doesburg** y **Cornelis van Eesteren**, axonometrías de la *Maison particulière*, 1923) usan la axonometría como manifiesto: un espacio sin punto de vista privilegiado, frente a la perspectiva renacentista. En la segunda mitad del siglo, James Stirling o Peter Eisenman la convierten en herramienta de proyecto.
- **Figuras imposibles**: la proyección paralela no indica la profundidad; de esa ambigüedad nacen el triángulo de **Oscar Reutersvärd** (1934) y de **Lionel y Roger Penrose** (1958), y obras de **M. C. Escher** como *Belvedere* (1958) o *Cascada* (1961). Es un excelente recurso para hablar de percepción visual (tema 1).
- **Técnica**: catálogos de despiece, manuales de montaje, planos de tuberías (isométricas de tubería), modelado CAD (las vistas "isométricas" por defecto de los programas), infografía y videojuegos.

### 1.9. Aplicación didáctica

**Situación de aprendizaje (DTAAPD I, criterio 3.5; DT I, criterio 3.5): "Diseña el envase de un producto local".** Contexto: una cooperativa de la provincia necesita un envase para queso o legumbres con indicación geográfica.
1. Fase de análisis: el alumnado toma medidas de envases reales y los dibuja en **papel de trama isométrica** (dibujo isométrico sin reducción).
2. Fase técnica: compara en una lámina el mismo prisma en isométrica con coeficiente, sin coeficiente y en dimétrica normalizada; justifica por escrito cuál muestra mejor la cara con la marca (criterio 3.5: "importancia relativa de las caras").
3. Fase de curvas: tapa cilíndrica con óvalo isométrico y comparación con la elipse por 8 puntos (error del óvalo).
4. Fase digital: modelado en un programa de CAD libre o en línea y obtención automática de vistas axonométricas; impresión 3D en colaboración con Tecnología (situación propuesta en el propio Decreto 40/2022 para Dibujo Técnico).
5. Producto: desarrollo del envase, axonometría y presentación oral.

**Evaluación**: rúbrica con precisión de escalas, elección razonada del tipo de axonometría, limpieza y defensa oral. **Atención a la diversidad**: plantillas de ejes y escalas impresas, uso de multicubos para quien necesita manipular; para el alumnado de altas capacidades, demostrar la relación c² sumados = 2 o programar las fórmulas en una hoja de cálculo.

**Conexión con otros temas**: diédrico (tema 41, vistas como punto de partida), normalización (temas 31-32, perspectivas normalizadas en el plano de taller), afinidad (tema 37, abatimientos), percepción (tema 1, figuras imposibles).

### 1.10. Conclusión

La axonometría ortogonal combina el rigor métrico de la proyección cilíndrica con una imagen intuitiva del objeto. Todo el sistema se apoya en un único hecho geométrico, el triángulo de trazas y sus alturas, y en una relación numérica, la suma de los cuadrados de los coeficientes igual a 2. Dominar las escalas y la diferencia entre perspectiva y dibujo isométrico es imprescindible tanto para la parte práctica de la oposición como para enseñar en ESO y Bachillerato.

**Bibliografía básica**
- Izquierdo Asensi, F. *Geometría descriptiva*. Madrid: Paraninfo (varias ediciones).
- Taibo Fernández, A. *Geometría descriptiva y sus aplicaciones*. Madrid: Tébar Flores (2 tomos).
- Rodríguez de Abajo, F. J. y Álvarez Bengoa, V. *Dibujo técnico*. San Sebastián: Donostiarra.
- Ching, F. D. K. *Manual de dibujo arquitectónico*. Barcelona: Gustavo Gili.
- Scolari, M. *Oblique Drawing: A History of Anti-Perspective*. Cambridge (MA): MIT Press, 2012.
- Norma ISO 5456-3, *Technical drawings. Projection methods. Part 3: Axonometric representations* (adoptada como UNE-EN ISO 5456-3).

---

## 2. Tema 49. Sistema axonométrico ortogonal. Punto, recta y plano. Intersecciones. Representación de figuras planas y de sólidos

### Índice
1. Introducción: justificación y relación con el currículo.
2. Fundamentos operativos: proyección directa, proyección secundaria y coordenadas.
3. El punto: representación y posiciones.
4. La recta: determinación, trazas y posiciones particulares.
5. El plano: trazas y posiciones particulares.
6. Relaciones de pertenencia y paralelismo.
7. Intersecciones: plano con plano y recta con plano.
8. Representación de figuras planas.
9. Representación de sólidos: métodos, secciones y visibilidad.
10. Aplicaciones, aplicación didáctica, conclusión y bibliografía.

### 2.1. Introducción

El tema 48 explicó *cómo se mide* en axonometría ortogonal. Este tema explica *cómo se razona*: cómo se representan los elementos geométricos básicos (punto, recta y plano), cómo se resuelven sus relaciones (pertenencia, paralelismo, intersección) y cómo se dibujan figuras planas y sólidos. La idea clave es que, a diferencia del diédrico, la axonometría trabaja con **una sola imagen**, por lo que necesita una **proyección secundaria** para que el dibujo sea reversible.

**Currículo de Castilla y León.**
- **Dibujo Técnico I** (Decreto 40/2022): "Sistema axonométrico, ortogonal y oblicuo [...]. **Elementos básicos: punto, recta, plano**"; criterio **3.4**: "Definir elementos y figuras planas en sistemas axonométricos valorando su importancia como métodos de representación espacial"; criterio **3.5**: dibujar perspectivas "a partir de piezas reales o definidas por sus proyecciones ortogonales".
- **Dibujo Técnico II**: "Sistema axonométrico, ortogonal y oblicuo. **Representación de figuras y sólidos**"; criterio 3.4 ("representación de sólidos en perspectivas axonométrica y cónica").
- **DTAAPD I**: "Elementos básicos: punto, recta, plano. El óvalo isométrico como representación simplificada de formas circulares"; **DTAAPD II**: "Representación de la circunferencia y de sólidos sencillos en perspectivas isométrica y caballera. Aplicación al diseño de formas tridimensionales".
- **EPVA 3.º ESO**, criterio 7.4: perspectivas isométricas "aplicadas a volúmenes elementales".

> **Para el examen:** organiza el tema como un "diédrico en una sola imagen": punto → recta → plano → relaciones → aplicaciones. El tribunal valora la estructura (30 % en 2026, no verificado) y esta secuencia es la lógica del propio Decreto 40/2022 (elementos básicos en DT I; figuras y sólidos en DT II).

### 2.2. Fundamentos operativos

**Por qué hace falta una proyección secundaria.** Todos los puntos de una recta perpendicular al plano del cuadro tienen la misma proyección axonométrica. Para distinguirlos se añade la proyección de cada punto sobre un plano coordenado (casi siempre el horizontal XOY), y después se proyecta también axonométricamente. Así cada punto P queda definido por el par **(P', P'₁)**:
- **P'**: proyección axonométrica directa del punto.
- **P'₁**: proyección axonométrica de su proyección ortogonal P₁ sobre XOY (proyección secundaria o "planta").
- P' y P'₁ están siempre en una **paralela al eje O'Z** (la "línea de referencia" del punto), y la distancia entre ellas es la cota z reducida.

Equivale a las dos proyecciones del diédrico: P'₁ hace de planta y la vertical P'₁P' sustituye a la línea de referencia.

**Coordenadas.** Un punto P(x, y, z) se dibuja así (fig. 4):
1. Llevar x (reducida) sobre O'X y y (reducida) sobre O'Y.
2. Por esos puntos, paralelas a O'Y y a O'X: se cortan en P'₁.
3. Por P'₁, paralela a O'Z, y llevar sobre ella z reducida: se obtiene P'.
"Reducida" significa multiplicada por el coeficiente del eje (o medida con la escala axonométrica del tema 48); en dibujo isométrico se usan las medidas reales.

<svg xmlns="http://www.w3.org/2000/svg" width="340" height="314" viewBox="0 0 340 314">
  <line x1="170.0" y1="170.0" x2="60.9" y2="233.0" stroke="black" stroke-width="0.8"/>
  <line x1="170.0" y1="170.0" x2="279.1" y2="233.0" stroke="black" stroke-width="0.8"/>
  <line x1="170.0" y1="170.0" x2="170.0" y2="51.0" stroke="black" stroke-width="0.8"/>
  <text x="49" y="243" font-size="12" font-family="sans-serif">X</text>
  <text x="283" y="243" font-size="12" font-family="sans-serif">Y</text>
  <text x="174" y="51" font-size="12" font-family="sans-serif">Z</text>
  <text x="176" y="166" font-size="12" font-family="sans-serif">O'</text>
  <line x1="139.7" y1="187.5" x2="236.7" y2="243.5" stroke="black" stroke-width="0.7" stroke-dasharray="3,2"/>
  <line x1="267.0" y1="226.0" x2="236.7" y2="243.5" stroke="black" stroke-width="0.7" stroke-dasharray="3,2"/>
  <line x1="236.7" y1="243.5" x2="236.7" y2="173.5" stroke="black" stroke-width="1" stroke-dasharray="5,2"/>
  <line x1="170.0" y1="170.0" x2="236.7" y2="243.5" stroke="black" stroke-width="0.6" stroke-dasharray="2,2"/>
  <circle cx="236.7" cy="173.5" r="2.5" fill="black"/>
  <circle cx="236.7" cy="243.5" r="2" fill="black"/>
  <text x="243" y="170" font-size="12" font-family="sans-serif">P'</text>
  <text x="243" y="256" font-size="12" font-family="sans-serif">P'1</text>
  <text x="130" y="200" font-size="10" font-family="sans-serif">x</text>
  <text x="271" y="238" font-size="10" font-family="sans-serif">y</text>
  <text x="8" y="274" font-size="11" font-family="sans-serif">Fig. 4. Punto: proyección directa P' y secundaria P'1 en la</text>
  <text x="8" y="287" font-size="11" font-family="sans-serif">misma vertical</text>
</svg>

Se pueden usar también las proyecciones secundarias sobre XOZ (P'₂) y YOZ (P'₃). Con P' y una cualquiera de ellas el punto queda determinado; con las tres se tienen las "tres vistas" dentro de la perspectiva, muy útiles en piezas complejas.

### 2.3. El punto: posiciones

| Posición | Condición | Representación |
|---|---|---|
| En el espacio (primer octante) | x, y, z > 0 | P' por encima de P'₁ |
| En el plano XOY | z = 0 | P' y P'₁ coinciden |
| En el plano XOZ | y = 0 | P'₁ sobre el eje O'X |
| En el plano YOZ | x = 0 | P'₁ sobre el eje O'Y |
| En un eje (p. ej. OZ) | x = y = 0 | P'₁ en O', P' sobre O'Z |
| En el origen | x = y = z = 0 | P' = P'₁ = O' |

Si una coordenada es negativa, se lleva sobre la prolongación del semieje correspondiente; P' queda por debajo de P'₁ si z < 0.

> **Trampa típica:** dibujar P' solo, sin P'₁, y dar por representado el punto. Una sola proyección axonométrica corresponde a infinitos puntos del espacio (todos los de su proyectante). Sin proyección secundaria el dibujo no es reversible.

### 2.4. La recta: determinación, trazas y posiciones

**Determinación.** Una recta r se define por dos puntos (A', A'₁) y (B', B'₁): su proyección directa r' es A'B' y su proyección secundaria r'₁ es A'₁B'₁.

**Trazas.** Son los puntos donde la recta corta a los planos coordenados (fig. 5):
- **Traza horizontal H** (con XOY): está en la intersección de r' con r'₁, porque un punto de XOY coincide con su proyección horizontal.
- **Traza con XOZ (V)**: r'₁ corta al eje O'X en un punto; por él se traza la paralela a O'Z hasta cortar a r'. 
- **Traza con YOZ (W)**: r'₁ corta al eje O'Y; paralela a O'Z hasta r'.
En la fig. 5 la recta entra en el primer octante por YOZ (W) y sale por XOY (H); su tercera traza queda fuera del triedro visible. Una recta corta como máximo a dos de las caras del primer octante.

<svg xmlns="http://www.w3.org/2000/svg" width="340" height="324" viewBox="0 0 340 324">
  <line x1="170.0" y1="165.0" x2="48.8" y2="235.0" stroke="black" stroke-width="0.8"/>
  <line x1="170.0" y1="165.0" x2="285.2" y2="231.5" stroke="black" stroke-width="0.8"/>
  <line x1="170.0" y1="165.0" x2="170.0" y2="32.0" stroke="black" stroke-width="0.8"/>
  <text x="37" y="245" font-size="12" font-family="sans-serif">X</text>
  <text x="289" y="242" font-size="12" font-family="sans-serif">Y</text>
  <text x="174" y="32" font-size="12" font-family="sans-serif">Z</text>
  <text x="176" y="161" font-size="12" font-family="sans-serif">O'</text>
  <line x1="247.6" y1="81.0" x2="104.7" y2="257.7" stroke="black" stroke-width="1.8"/>
  <line x1="247.6" y1="209.8" x2="117.5" y2="242.0" stroke="black" stroke-width="1"/>
  <line x1="247.6" y1="81.0" x2="247.6" y2="209.8" stroke="black" stroke-width="0.7" stroke-dasharray="3,2"/>
  <line x1="230.6" y1="102.0" x2="230.6" y2="214.0" stroke="black" stroke-width="0.7" stroke-dasharray="3,2"/>
  <line x1="145.8" y1="207.0" x2="145.8" y2="235.0" stroke="black" stroke-width="0.7" stroke-dasharray="3,2"/>
  <circle cx="117.5" cy="242.0" r="2.5" fill="black"/>
  <circle cx="247.6" cy="81.0" r="2.5" fill="black"/>
  <circle cx="230.6" cy="102.0" r="2" fill="black"/>
  <circle cx="145.8" cy="207.0" r="2" fill="black"/>
  <text x="237" y="100" font-size="12" font-family="sans-serif">A'</text>
  <text x="152" y="205" font-size="12" font-family="sans-serif">B'</text>
  <text x="209" y="226" font-size="10" font-family="sans-serif">A'1</text>
  <text x="140" y="249" font-size="10" font-family="sans-serif">B'1</text>
  <text x="123" y="254" font-size="12" font-family="sans-serif">H</text>
  <text x="254" y="77" font-size="12" font-family="sans-serif">W</text>
  <text x="109" y="258" font-size="12" font-family="sans-serif">r</text>
  <text x="254" y="222" font-size="12" font-family="sans-serif">r1</text>
  <text x="8" y="284" font-size="11" font-family="sans-serif">Fig. 5. Recta r, su proyección r1 en XOY y sus trazas H (en</text>
  <text x="8" y="297" font-size="11" font-family="sans-serif">XOY) y W (en YOZ)</text>
</svg>

**Posiciones particulares.**
| Recta | Proyección directa r' | Proyección secundaria r'₁ |
|---|---|---|
| Paralela a OX | Paralela a O'X | Paralela a O'X |
| Vertical (paralela a OZ) | Paralela a O'Z | Un punto |
| Horizontal (paralela a XOY) | Paralela a r'₁ | Cualquier dirección |
| Contenida en XOY | Coincide con r'₁ | — |
| Frontal (paralela a XOZ) | Cualquier dirección | Paralela a O'X |
| De perfil (paralela a YOZ) | Cualquier dirección | Paralela a O'Y |
| Perpendicular al plano del cuadro | Un punto | Recta |

> **Trampa típica:** pensar que una recta horizontal tiene r' horizontal en el papel. En axonometría "horizontal" significa paralela al plano XOY: su proyección directa es **paralela a r'₁**, con la dirección que sea.

### 2.5. El plano: trazas y posiciones

Un plano α corta a los planos coordenados según tres rectas, sus **trazas**: h (con XOY), v (con XOZ) y w (con YOZ). Dos trazas se cortan siempre en un eje. Si α corta a los tres ejes en X₁, Y₁ y Z₁, sus trazas forman el triángulo X₁Y₁Z₁ (fig. 6). Un plano también se define, como en el espacio, por tres puntos no alineados, dos rectas que se cortan o una recta y un punto exterior; en ese caso se obtienen las trazas a partir de las trazas de dos rectas suyas.

**Posiciones particulares.**
| Plano | Trazas |
|---|---|
| Paralelo a XOY (horizontal) | v ∥ O'X y w ∥ O'Y, que se cortan sobre O'Z; no tiene traza h |
| Proyectante vertical (perpendicular a XOY) | v y w paralelas a O'Z; h cualquiera |
| Paralelo a un eje (p. ej. OX) | h y v paralelas a O'X |
| Que pasa por un eje (p. ej. OZ) | h pasa por O'; las otras dos trazas se confunden con O'Z |
| Que pasa por el origen | Las tres trazas pasan por O': se define con una recta y un punto, no con sus trazas |
| Paralelo al plano del cuadro | Trazas paralelas a los lados del triángulo fundamental |

### 2.6. Pertenencia y paralelismo

- **Punto en recta**: P' en r' y P'₁ en r'₁ (en la misma vertical).
- **Recta en plano**: sus trazas están sobre las trazas homónimas del plano (H sobre h, V sobre v...). Alternativa: la recta pasa por dos puntos del plano.
- **Punto en plano**: el punto está en una recta del plano. Procedimiento: por P'₁ trazar r'₁ cualquiera (por ejemplo paralela a O'X) que corte a h en H; dibujar la recta del plano que pasa por H con esa proyección; P' debe estar en ella.
- **Rectas paralelas**: proyecciones directas paralelas y proyecciones secundarias paralelas (la proyección cilíndrica conserva el paralelismo).
- **Planos paralelos**: trazas homónimas paralelas.
- **Recta paralela a un plano**: es paralela a una recta del plano.

> **Para el examen:** explica que todas estas propiedades se derivan de que la proyección cilíndrica es una **afinidad** del espacio sobre el plano: conserva incidencia, paralelismo y razón simple. Es la "actualización científica" que distingue un tema de nivel.

### 2.7. Intersecciones

**Construcción 1. Intersección de dos planos α y β dados por sus trazas** (fig. 6).
1. Hallar el punto 1, intersección de las trazas horizontales hα y hβ.
2. Hallar el punto 2, intersección de las trazas vα y vβ (o de wα y wβ).
3. La recta 1-2 es la intersección i (proyección directa).
4. Su proyección secundaria i'₁: une el punto 1 (que está en XOY y es su propia proyección) con la proyección horizontal del punto 2, que está en el eje O'X.

<svg xmlns="http://www.w3.org/2000/svg" width="340" height="334" viewBox="0 0 340 334">
  <line x1="170.0" y1="170.0" x2="67.2" y2="229.4" stroke="black" stroke-width="0.8"/>
  <line x1="170.0" y1="170.0" x2="310.7" y2="251.2" stroke="black" stroke-width="0.8"/>
  <line x1="170.0" y1="170.0" x2="170.0" y2="32.5" stroke="black" stroke-width="0.8"/>
  <text x="55" y="239" font-size="12" font-family="sans-serif">X</text>
  <text x="315" y="261" font-size="12" font-family="sans-serif">Y</text>
  <text x="174" y="32" font-size="12" font-family="sans-serif">Z</text>
  <text x="176" y="166" font-size="12" font-family="sans-serif">O'</text>
  <line x1="83.4" y1="220.0" x2="267.4" y2="226.2" stroke="black" stroke-width="1.3"/>
  <line x1="267.4" y1="226.2" x2="170.0" y2="82.5" stroke="black" stroke-width="1.3"/>
  <line x1="170.0" y1="82.5" x2="83.4" y2="220.0" stroke="black" stroke-width="1.3"/>
  <line x1="132.1" y1="191.9" x2="299.9" y2="245.0" stroke="black" stroke-width="1.3" stroke-dasharray="6,3"/>
  <line x1="299.9" y1="245.0" x2="170.0" y2="45.0" stroke="black" stroke-width="1.3" stroke-dasharray="6,3"/>
  <line x1="170.0" y1="45.0" x2="132.1" y2="191.9" stroke="black" stroke-width="1.3" stroke-dasharray="6,3"/>
  <line x1="237.5" y1="225.2" x2="153.6" y2="108.5" stroke="black" stroke-width="2.2"/>
  <circle cx="237.5" cy="225.2" r="2.5" fill="black"/>
  <circle cx="153.6" cy="108.5" r="2.5" fill="black"/>
  <text x="241" y="239" font-size="12" font-family="sans-serif">1</text>
  <text x="142" y="107" font-size="12" font-family="sans-serif">2</text>
  <text x="69" y="220" font-size="12" font-family="sans-serif">α</text>
  <text x="304" y="257" font-size="12" font-family="sans-serif">β</text>
  <text x="8" y="294" font-size="11" font-family="sans-serif">Fig. 6. Intersección de los planos α y β: unir los cortes</text>
  <text x="8" y="307" font-size="11" font-family="sans-serif">de sus trazas</text>
</svg>

**Casos especiales.**
- Si dos trazas homónimas son paralelas, la intersección es paralela a ellas y pasa por el corte de otro par.
- Si las trazas no se cortan dentro del papel, se usa un **plano auxiliar** (por ejemplo horizontal, z = k): corta a α y a β según rectas horizontales paralelas a sus trazas h; su corte da un punto de la intersección.

**Construcción 2. Intersección de una recta r con un plano α.**
1. Por r se hace pasar un plano auxiliar **proyectante vertical** π: su traza horizontal es r'₁ y sus otras trazas son paralelas a O'Z.
2. Intersección de π con α: el punto 1 es el corte de r'₁ con hα; el punto 2 es el corte de vα con la vertical trazada por el punto donde r'₁ corta a O'X.
3. La recta 1-2 es la intersección i de π y α.
4. El punto I, donde i corta a r', es la intersección buscada. Su proyección secundaria está en r'₁, en la vertical de I.
5. Visibilidad: la parte de r "detrás" del plano se dibuja discontinua.

**Construcción 3. Sección de un prisma recto de base en XOY por un plano α.** Para cada arista vertical de pie P'₁:
1. Por P'₁, paralela a O'X hasta cortar a hα en M.
2. Por M, paralela a vα: es la intersección de α con el plano y = cte que contiene la arista.
3. Su corte con la arista vertical da el vértice de la sección.
4. Unir los vértices en orden y comprobar: los lados de la sección y los lados de la base se cortan sobre hα (afinidad de eje hα, dirección O'Z).

> **Trampa típica:** unir los puntos de la sección sin comprobar la afinidad. Si el lado de la sección y el lado correspondiente de la base no se cortan sobre la traza horizontal del plano, hay un error.

### 2.8. Representación de figuras planas

**En un plano coordenado.** Dos métodos:
1. **Coordenadas**: cada vértice se lleva con sus dos coordenadas reducidas. Es el más seguro en el examen.
2. **Abatimiento**: se abate el plano coordenado sobre el plano del cuadro (tema 48, construcción 3), se dibuja la figura en verdadera magnitud y se devuelve a la perspectiva por **afinidad** (eje: el lado del triángulo de trazas; dirección: perpendicular a él). Es más elegante y permite dibujar figuras complejas (polígonos regulares, tangencias) sin calcular coordenadas.

**En un plano cualquiera α.** Se abate α sobre un plano coordenado (por ejemplo, sobre XOY alrededor de hα), se dibuja la figura en verdadera magnitud y se vuelve a levantar con la afinidad de eje hα; o bien se sitúan los vértices como puntos del plano (apartado 2.6).

**La circunferencia.** En un plano coordenado se proyecta según una **elipse** cuyo eje mayor es perpendicular a la proyección del eje perpendicular a ese plano (tema 48). Métodos: ocho puntos del cuadrado circunscrito, afinidad desde la circunferencia abatida, o, en isométrica, el óvalo de cuatro centros.

**Polígono regular inscrito.** Se construye el polígono en el abatimiento de la circunferencia y se lleva por afinidad, o bien se toman los puntos de la elipse que corresponden a los vértices.

### 2.9. Representación de sólidos

**Métodos para pasar de las vistas a la axonometría.**
1. **Método de coordenadas**: se acotan los vértices en las vistas diédricas y se llevan uno a uno. Riguroso, lento.
2. **Método del prisma envolvente ("caja")**: se dibuja el paralelepípedo que contiene la pieza con sus medidas máximas, y se va "tallando": se trazan los planos de corte paralelos a las caras, se restan volúmenes y se añaden detalles. Es el método más usado en el práctico de piezas.
3. **Método de las vistas o directo**: se colocan las vistas abatidas junto a los ejes (planta sobre XOY abatido, alzado sobre XOZ abatido) y se trazan paralelas a los ejes desde cada punto; sus cortes dan la perspectiva. Útil para piezas con muchas curvas.
4. **Superposición de secciones**: para superficies de revolución o formas orgánicas, se dibujan secciones paralelas (como curvas de nivel) y se envuelven.

**Sólidos elementales.**
- **Prisma y pirámide**: base por coordenadas o abatimiento; aristas laterales paralelas a O'Z si son rectos; vértice de la pirámide sobre la vertical del centro de la base.
- **Cilindro**: dos elipses (bases) y las dos generatrices de contorno, tangentes a ambas elipses y paralelas al eje.
- **Cono**: elipse de la base y tangentes desde el vértice a la elipse.
- **Esfera**: en axonometría **ortogonal** su contorno aparente es una **circunferencia** (el cilindro proyectante es tangente a la esfera según un círculo máximo paralelo al cuadro). En perspectiva con reducción su radio es el real R; en dibujo isométrico, 1,225·R. Dentro se dibujan las elipses de los círculos máximos coordenados.
- **Poliedros regulares**: se apoyan en el cubo (el tetraedro se inscribe uniendo vértices alternos del cubo; el octaedro tiene sus vértices en los centros de las caras del cubo).

**Visibilidad.** Se suponen el observador mirando desde el lado positivo de los ejes y el objeto opaco. Una arista es oculta si queda detrás de una cara visible. En el contorno aparente, las aristas son siempre vistas. En el examen, si el enunciado pide ocultas, se dibujan con trazo discontinuo fino (norma ISO 128, temas 31-32).

**Secciones planas de sólidos.** Para el prisma, construcción 3. Para la pirámide, el método de la recta-plano aplicado a cada arista o, mejor, la **homología** entre base y sección (centro: el vértice; eje: hα).

**Piezas con cortes (perspectiva seccionada).** En el plano de taller se pide a menudo la isométrica con un corte al cuarto: se eliminan dos cuartos simétricos de la pieza con planos paralelos a los coordenados y se rayan las superficies cortadas con rayado a 60° o paralelo a una diagonal, cambiando la dirección de rayado en cada cara (convención habitual; norma ISO 128-50, no verificado el número de parte vigente).

> **Para el examen:** en el práctico de isométrica a partir de vistas, empieza siempre por la **caja envolvente** en línea fina, numera los vértices clave en las vistas y en la perspectiva y deja las líneas auxiliares. Así se ve el método (técnicas, 20 % en 2026, no verificado) y el tribunal puede puntuar aunque haya un error de una cota.

### 2.10. Aplicaciones en la técnica y el arte

- **Ingeniería**: isométricas de tuberías (planos de instalaciones), despieces explosionados (*exploded views*) de catálogos de recambios, documentación de patentes.
- **Arquitectura**: axonometrías seccionadas que muestran la planta y el volumen a la vez; dibujo de detalles constructivos.
- **Arte y diseño**: ilustración técnica, infografía de prensa, juegos de construcción y videojuegos; el arte óptico y las figuras imposibles (Escher, Reutersvärd) juegan precisamente con la falta de una proyección secundaria que fije la profundidad.

### 2.11. Aplicación didáctica

**Situación de aprendizaje (DT II, criterio 3.4; DT I, criterio 3.4): "Del plano a la pieza y vuelta".**
1. Cada grupo recibe una pieza impresa en 3D o tallada en espuma (en colaboración con Tecnología) y dibuja sus vistas diédricas.
2. Intercambia las vistas con otro grupo, que debe dibujar la isométrica por el método de la caja sin ver la pieza.
3. Comparación con la pieza real: análisis de errores (aristas ocultas, curvas mal resueltas).
4. Ejercicio de "sección": un plano oblicuo dado por sus trazas corta la pieza; resolución con la construcción 3 y comprobación con software de geometría dinámica 3D.
5. Autoevaluación con lista de control de visibilidad y de pertenencia.

**Atención a la diversidad**: plantillas de ejes y escalas; piezas manipulables; para quien avanza más, secciones por planos cualesquiera y homología. **Evaluación**: rúbrica con exactitud de coordenadas, método visible, visibilidad y limpieza (criterio 3.7 de DT I: "Valorar el rigor gráfico del proceso").

### 2.12. Conclusión

La axonometría ortogonal no es solo un modo de "dibujar en perspectiva": es un sistema completo, con elementos, relaciones e intersecciones propios, equivalente al diédrico gracias a la proyección secundaria. Su dominio permite representar piezas a partir de sus vistas, cortarlas por planos y resolver su visibilidad, y es la base de la documentación gráfica técnica y de la representación espacial en el aula.

**Bibliografía básica**
- Izquierdo Asensi, F. *Geometría descriptiva*. Madrid: Paraninfo.
- Taibo Fernández, A. *Geometría descriptiva y sus aplicaciones*. Madrid: Tébar Flores.
- Rodríguez de Abajo, F. J. y Álvarez Bengoa, V. *Dibujo técnico*. San Sebastián: Donostiarra.
- Ching, F. D. K. *Manual de dibujo arquitectónico*. Barcelona: Gustavo Gili.
- Monge, G. *Géométrie descriptive*. París, 1799 (hay ediciones facsímiles).

---

## 3. Tema 50. Sistema axonométrico oblicuo. Fundamentos. Escalas gráficas y reducciones. Representación de figuras planas y de sólidos

### Índice
1. Introducción: justificación y relación con el currículo.
2. Fundamentos: proyección cilíndrica oblicua y teorema de Pohlke.
3. Perspectiva caballera: elementos, ángulo y coeficiente de reducción.
4. Perspectiva militar o planimétrica.
5. Escalas gráficas y reducciones.
6. Representación de figuras planas: polígonos y circunferencia (ocho puntos, diámetros conjugados, construcción de Rytz).
7. Representación de sólidos y criterios de orientación.
8. Historia y aplicaciones en el arte, la arquitectura y el diseño.
9. Aplicación didáctica.
10. Conclusión y bibliografía.

### 3.1. Introducción

La axonometría oblicua es la forma más rápida de dar volumen a un objeto: se dibuja una de sus caras **tal como es**, en verdadera magnitud, y se le añade la profundidad con un eje inclinado. Es la perspectiva "de cuaderno", la que el alumnado intuye antes de estudiar ningún sistema, y la que usan el diseñador de muebles, el arquitecto que quiere enseñar una planta con volumen y el ilustrador que necesita claridad sin el coste de la cónica.

**Currículo de Castilla y León.**
- **EPVA 3.º ESO** (Decreto 39/2022), criterio **7.4**: "comprendiendo y practicando los procesos de construcción de perspectivas isométricas y **caballeras** aplicadas a volúmenes elementales".
- **Dibujo Técnico I** (Decreto 40/2022): "Sistema axonométrico, ortogonal y **oblicuo**. Perspectivas isométrica y **caballera**. Disposición de los ejes y uso de los coeficientes de reducción". Criterios 3.4 y 3.5.
- **Dibujo Técnico II**: "Sistema axonométrico, ortogonal y oblicuo. Representación de figuras y sólidos".
- **DTAAPD I**: "Perspectivas isométrica y caballera. Iniciación al diseño de packaging"; criterio **3.5**: "Diseñar envases sencillos, representándolos en perspectiva isométrica o caballera". **DTAAPD II**: "Representación de la circunferencia y de sólidos sencillos en perspectivas isométrica y caballera"; criterio 3.1.

> **Para el examen:** el decreto nombra solo la **caballera**; la **militar** no aparece por su nombre. Explícala como la otra variante clásica del sistema oblicuo y justifica su interés en arquitectura y urbanismo: así cubres el epígrafe completo del temario de 1993 y lo conectas con el currículo vigente.

### 3.2. Fundamentos

**Definición.** La axonometría oblicua es una **proyección cilíndrica oblicua** del objeto, referido a un triedro trirrectángulo, sobre un plano del cuadro. En la práctica el plano del cuadro se hace coincidir con (o se toma paralelo a) uno de los planos coordenados:
- Si es el plano **vertical XOZ**: **perspectiva caballera**. Las caras frontales se ven en verdadera magnitud.
- Si es el plano **horizontal XOY**: **perspectiva militar** (o planimétrica, aérea, "de pájaro"). La planta se ve en verdadera magnitud.

**Consecuencias de la proyección paralela** (iguales que en la ortogonal): se conservan el paralelismo y la razón simple; los segmentos paralelos se reducen en la misma proporción; una figura contenida en un plano paralelo al cuadro se proyecta **igual** a sí misma.

**Teorema fundamental (Pohlke).** "Tres segmentos cualesquiera de un plano que parten de un mismo punto, y que no están los tres sobre una recta, pueden considerarse la proyección paralela de tres segmentos iguales y perpendiculares entre sí". Lo enunció **Karl Pohlke** en 1853 y lo publicó en su *Darstellende Geometrie* (1860); la primera demostración general se atribuye a **Hermann Amandus Schwarz** (1864). Consecuencia práctica: cualquier terna de ejes y coeficientes elegida libremente es una axonometría válida (oblicua en general). La ortogonal es el caso particular en que la dirección de proyección es perpendicular al cuadro, y por eso allí los ejes y coeficientes **no son libres** (deben cumplir c² sumados = 2, tema 48).

> **Trampa típica:** aplicar a la caballera la relación cₓ² + c_y² + c_z² = 2. Esa ecuación solo vale en la axonometría **ortogonal**. En la caballera, cₓ = c_z = 1 y c_y es libre.

### 3.3. Perspectiva caballera

**Elementos** (fig. 7).
- Ejes **O'X** (horizontal) y **O'Z** (vertical), perpendiculares entre sí y sin reducción (cₓ = c_z = 1), porque están contenidos en el plano del cuadro.
- Eje **O'Y**, proyección del eje perpendicular al cuadro: forma con O'X un ángulo **φ** elegido libremente (habitualmente 135°, es decir, 45° con la horizontal; también 120° o 150°).
- **Coeficiente de reducción c** en el eje Y: si los rayos proyectantes forman un ángulo β con el plano del cuadro, un segmento perpendicular al cuadro de longitud L se proyecta con longitud L·cot β. Por tanto **c = cot β**:
  - β = 45° → c = 1 (caballera "pura": el cubo parece alargado).
  - β ≈ 63,4° → c = ½ (la llamada perspectiva de gabinete o *cabinet*).
  - Valores escolares habituales: c = ½, 2/3, ¾.
- **Independencia**: el ángulo φ depende de la dirección de la proyección del rayo sobre el cuadro; el coeficiente c, de su inclinación. Por eso se eligen por separado.

<svg xmlns="http://www.w3.org/2000/svg" width="330" height="294" viewBox="0 0 330 294">
  <line x1="60.0" y1="210.0" x2="228.0" y2="210.0" stroke="black" stroke-width="0.7"/>
  <line x1="60.0" y1="210.0" x2="60.0" y2="24.0" stroke="black" stroke-width="0.7"/>
  <line x1="60.0" y1="210.0" x2="140.6" y2="129.4" stroke="black" stroke-width="0.7"/>
  <text x="230" y="222" font-size="12" font-family="sans-serif">X</text>
  <text x="64" y="24" font-size="12" font-family="sans-serif">Z</text>
  <text x="145" y="129" font-size="12" font-family="sans-serif">Y</text>
  <text x="48" y="222" font-size="12" font-family="sans-serif">O</text>
  <polygon points="60.0,210.0 180.0,210.0 180.0,90.0 60.0,90.0" fill="none" stroke="black" stroke-width="1.8"/>
  <line x1="60.0" y1="90.0" x2="102.4" y2="47.6" stroke="black" stroke-width="1.8"/>
  <line x1="180.0" y1="90.0" x2="222.4" y2="47.6" stroke="black" stroke-width="1.8"/>
  <line x1="180.0" y1="210.0" x2="222.4" y2="167.6" stroke="black" stroke-width="1.8"/>
  <line x1="102.4" y1="47.6" x2="222.4" y2="47.6" stroke="black" stroke-width="1.8"/>
  <line x1="222.4" y1="47.6" x2="222.4" y2="167.6" stroke="black" stroke-width="1.8"/>
  <line x1="60.0" y1="210.0" x2="102.4" y2="167.6" stroke="black" stroke-width="0.8" stroke-dasharray="4,3"/>
  <line x1="102.4" y1="167.6" x2="222.4" y2="167.6" stroke="black" stroke-width="0.8" stroke-dasharray="4,3"/>
  <line x1="102.4" y1="167.6" x2="102.4" y2="47.6" stroke="black" stroke-width="0.8" stroke-dasharray="4,3"/>
  <text x="110" y="224" font-size="10" font-family="sans-serif">100</text>
  <text x="207" y="199" font-size="10" font-family="sans-serif">50 (c = 1/2)</text>
  <text x="8" y="254" font-size="11" font-family="sans-serif">Fig. 7. Cubo de 100 mm en perspectiva caballera: cara</text>
  <text x="8" y="267" font-size="11" font-family="sans-serif">frontal en verdadera magnitud, eje Y a 45° con c = 1/2</text>
</svg>

**Normas.** ISO 5456-3 recoge, entre las representaciones oblicuas, la **cavalier** (eje oblicuo a 45° y escala 1:1:1) y la **cabinet** (eje a 45° y escala ½ en el eje oblicuo), además de la planimétrica (parámetros normalizados exactos, no verificados en el texto de la norma).

**Elección de la orientación** (criterio 3.5 de DT I, "importancia relativa de las caras").
1. Poner de frente la cara con **más información o con curvas**: las circunferencias frontales se dibujan con compás.
2. Poner en el eje Y la dimensión **menor** de la pieza, para que la deformación se note menos.
3. Elegir el sentido del eje Y (arriba-derecha, arriba-izquierda, abajo) según las caras que deban verse.

> **Trampa típica:** confundir el ángulo de 45° del eje Y con el ángulo β de los rayos. Con el eje a 45° se puede dibujar cualquier coeficiente; c = 1 solo se obtiene con rayos a 45° del cuadro.

### 3.4. Perspectiva militar

**Elementos** (fig. 9).
- El plano del cuadro es **horizontal** (XOY): los ejes O'X y O'Y forman **90°** y no se reducen. La planta se dibuja **en verdadera magnitud**, girada el ángulo que convenga (30°/60° o 45°/45° con la horizontal del papel, por comodidad con escuadra y cartabón).
- El eje **O'Z** se dibuja, por convenio, **vertical**. Su coeficiente puede ser 1 (alturas reales) o reducido (por ejemplo ⅔ o ½) para atenuar la sensación de alargamiento.
- Se distinguen la **vista desde arriba** (habitual) y la **vista desde abajo** (contrapicado), con la que **Auguste Choisy** mostró en su *Histoire de l'architecture* (1899) a la vez la planta y el sistema estructural de los edificios.

**Usos.** Urbanismo, jardines, planos de evacuación, interiores (la planta se aprovecha tal cual y se "levantan" los muebles y tabiques), diagramas de arquitectura.

<svg xmlns="http://www.w3.org/2000/svg" width="330" height="314" viewBox="0 0 330 314">
  <polygon points="150.0,137.0 240.1,85.0 207.6,28.7 117.5,80.7" fill="none" stroke="black" stroke-width="1.8"/>
  <line x1="150.0" y1="215.0" x2="240.1" y2="163.0" stroke="black" stroke-width="1.8"/>
  <line x1="150.0" y1="215.0" x2="117.5" y2="158.7" stroke="black" stroke-width="1.8"/>
  <line x1="150.0" y1="215.0" x2="150.0" y2="137.0" stroke="black" stroke-width="1.8"/>
  <line x1="240.1" y1="163.0" x2="240.1" y2="85.0" stroke="black" stroke-width="1.8"/>
  <line x1="117.5" y1="158.7" x2="117.5" y2="80.7" stroke="black" stroke-width="1.8"/>
  <line x1="240.1" y1="163.0" x2="207.6" y2="106.7" stroke="black" stroke-width="0.8" stroke-dasharray="4,3"/>
  <line x1="207.6" y1="106.7" x2="117.5" y2="158.7" stroke="black" stroke-width="0.8" stroke-dasharray="4,3"/>
  <line x1="207.6" y1="106.7" x2="207.6" y2="28.7" stroke="black" stroke-width="0.8" stroke-dasharray="4,3"/>
  <text x="140" y="231" font-size="10" font-family="sans-serif">90°</text>
  <text x="201" y="203" font-size="10" font-family="sans-serif">80</text>
  <text x="112" y="201" font-size="10" font-family="sans-serif">50</text>
  <text x="130" y="176" font-size="10" font-family="sans-serif">60</text>
  <line x1="150.0" y1="215.0" x2="210.0" y2="215.0" stroke="black" stroke-width="0.5" stroke-dasharray="2,2"/>
  <text x="212" y="219" font-size="10" font-family="sans-serif">30°</text>
  <text x="8" y="274" font-size="11" font-family="sans-serif">Fig. 9. Perspectiva militar: la planta (80 × 50) en</text>
  <text x="8" y="287" font-size="11" font-family="sans-serif">verdadera magnitud girada 30°/60°, alturas verticales con</text>
  <text x="8" y="300" font-size="11" font-family="sans-serif">coeficiente 1</text>
</svg>

> **Trampa típica:** decir que en la militar "la planta se deforma". Es al revés: la planta está **en verdadera magnitud**; lo que se deforma son las caras verticales.

### 3.5. Escalas gráficas y reducciones

Igual que en el tema 48, la medida dibujada es **L real × escala × coeficiente**, y solo el eje oblicuo (Y en caballera, Z si se reduce en militar) lleva coeficiente distinto de 1.

**Construcción 1. Escala de reducción para c = p/q (Tales).**
1. Trazar la escala real sobre una recta r desde O.
2. Por O, recta auxiliar s; llevar sobre r q unidades (A) y sobre s p unidades (B).
3. Unir A con B; paralelas a AB por cada división de r dan las divisiones reducidas sobre s.

**Construcción 2. Coeficiente a partir de la dirección de los rayos.** Si se da el ángulo β que forman los rayos con el cuadro (abatimiento del triángulo proyectante):
1. Dibujar una recta π que representa el plano del cuadro y, perpendicular a ella por un punto O, el segmento OP = L (profundidad real).
2. Por P, trazar la recta que forma el ángulo β con la recta π (el rayo proyectante abatido); corta a π en P'.
3. OP' es la profundidad proyectada: OP' = L·cot β, es decir, c = OP'/OP.
Ejemplo: β = 63,43° (tan β = 2) da c = ½; β = 45° da c = 1.

**Construcción 3. Coeficiente dado como ángulo de reducción.** En muchos libros escolares el coeficiente se da mediante un ángulo de reducción: sobre el eje real se lleva la medida y se proyecta con rectas que forman un ángulo dado con él sobre el eje oblicuo dibujado. Es la misma operación de Tales con una dirección de proyección fija.

**Escala combinada.** Cuando el dibujo va a escala (por ejemplo 2:1) y con c = ⅔, el eje Y tendrá el factor 2 × ⅔ = 4/3: conviene construir una sola escala gráfica para ese eje.

> **Para el examen:** escribe siempre en la lámina "Caballera, φ = 135°, c = ½" y deja la escala de reducción a la vista. Es el equivalente oblicuo de la escala isométrica y demuestra método.

### 3.6. Representación de figuras planas

**En planos paralelos al cuadro** (frontales en caballera, horizontales en militar): verdadera magnitud. Se dibujan directamente con sus medidas reales, compás incluido.

**En los otros planos coordenados** (horizontales y de perfil en caballera): la figura queda deformada por una **afinidad** (oblicua): las medidas paralelas a X o Z se mantienen y las paralelas a Y se multiplican por c. Métodos:
1. **Coordenadas**: cada vértice con x (real) e y (reducida).
2. **Afinidad**: abatir el plano sobre el cuadro, dibujar la figura en verdadera magnitud y llevarla a la perspectiva trazando paralelas al eje Y y reduciendo con c.

**La circunferencia en un plano horizontal o de perfil.** Se proyecta según una **elipse**, inscrita en el paralelogramo en que se transforma el cuadrado circunscrito.

**Construcción 4. Elipse por ocho puntos** (fig. 8).
1. Dibujar en perspectiva el cuadrado circunscrito (paralelogramo) con sus medianas y diagonales.
2. Los cuatro puntos medios de los lados son puntos de tangencia de la elipse.
3. Sobre la arista frontal del paralelogramo (que está en verdadera magnitud) dibujar una semicircunferencia de radio r con centro en su punto medio; las rectas a 45° desde el centro la cortan en puntos cuya proyección sobre la arista está a **r·√2/2 ≈ 0,707·r** del centro.
4. Por esos dos puntos de la arista, paralelas al eje Y: cortan a las diagonales en otros cuatro puntos de la elipse.
5. Unir los ocho puntos a mano alzada o con plantilla, respetando la tangencia en los puntos medios.

<svg xmlns="http://www.w3.org/2000/svg" width="330" height="304" viewBox="0 0 330 304">
  <polygon points="40.0,165.0 200.0,165.0 256.6,108.4 96.6,108.4" fill="none" stroke="black" stroke-width="1.2"/>
  <line x1="40.0" y1="165.0" x2="256.6" y2="108.4" stroke="black" stroke-width="0.6" stroke-dasharray="3,2"/>
  <line x1="200.0" y1="165.0" x2="96.6" y2="108.4" stroke="black" stroke-width="0.6" stroke-dasharray="3,2"/>
  <line x1="120.0" y1="165.0" x2="176.6" y2="108.4" stroke="black" stroke-width="0.6" stroke-dasharray="8,3,2,3"/>
  <line x1="68.3" y1="136.7" x2="228.3" y2="136.7" stroke="black" stroke-width="0.6" stroke-dasharray="8,3,2,3"/>
  <path d="M 40.0 165.0 A 80.0 80.0 0 0 0 200.0 165.0" fill="none" stroke="black" stroke-width="0.6" stroke-dasharray="2,2"/>
  <line x1="120.0" y1="165.0" x2="63.4" y2="221.6" stroke="black" stroke-width="0.5" stroke-dasharray="2,2"/>
  <line x1="63.4" y1="221.6" x2="63.4" y2="165.0" stroke="black" stroke-width="0.5" stroke-dasharray="2,2"/>
  <line x1="63.4" y1="165.0" x2="120.0" y2="108.4" stroke="black" stroke-width="0.5" stroke-dasharray="3,2"/>
  <line x1="120.0" y1="165.0" x2="176.6" y2="221.6" stroke="black" stroke-width="0.5" stroke-dasharray="2,2"/>
  <line x1="176.6" y1="221.6" x2="176.6" y2="165.0" stroke="black" stroke-width="0.5" stroke-dasharray="2,2"/>
  <line x1="176.6" y1="165.0" x2="233.1" y2="108.4" stroke="black" stroke-width="0.5" stroke-dasharray="3,2"/>
  <polyline points="228.3,136.7 229.2,135.7 230.1,134.7 230.8,133.8 231.4,132.8 232.0,131.8 232.4,130.8 232.8,129.9 233.0,128.9 233.1,128.0 233.1,127.0 233.1,126.1 232.9,125.2 232.6,124.3 232.2,123.4 231.7,122.6 231.1,121.7 230.4,120.9 229.6,120.1 228.7,119.3 227.7,118.5 226.7,117.8 225.5,117.1 224.2,116.4 222.8,115.7 221.4,115.0 219.8,114.4 218.2,113.8 216.5,113.3 214.7,112.7 212.8,112.2 210.8,111.7 208.8,111.3 206.7,110.9 204.5,110.5 202.2,110.1 199.9,109.8 197.5,109.5 195.1,109.3 192.6,109.0 190.0,108.9 187.4,108.7 184.8,108.6 182.1,108.5 179.3,108.4 176.6,108.4 173.8,108.4 170.9,108.5 168.1,108.6 165.2,108.7 162.2,108.9 159.3,109.0 156.4,109.3 153.4,109.5 150.5,109.8 147.5,110.1 144.5,110.5 141.6,110.9 138.6,111.3 135.7,111.7 132.8,112.2 129.9,112.7 127.0,113.3 124.1,113.8 121.3,114.4 118.5,115.0 115.8,115.7 113.1,116.4 110.4,117.1 107.8,117.8 105.2,118.5 102.7,119.3 100.2,120.1 97.8,120.9 95.4,121.7 93.1,122.6 90.9,123.4 88.8,124.3 86.7,125.2 84.7,126.1 82.8,127.0 80.9,128.0 79.2,128.9 77.5,129.9 75.9,130.8 74.4,131.8 73.0,132.8 71.7,133.8 70.5,134.7 69.3,135.7 68.3,136.7 67.3,137.7 66.5,138.7 65.8,139.7 65.1,140.7 64.6,141.6 64.2,142.6 63.8,143.6 63.6,144.5 63.5,145.5 63.4,146.4 63.5,147.3 63.7,148.2 64.0,149.1 64.4,150.0 64.9,150.9 65.5,151.7 66.1,152.5 66.9,153.3 67.8,154.1 68.8,154.9 69.9,155.6 71.1,156.4 72.4,157.1 73.7,157.7 75.2,158.4 76.7,159.0 78.4,159.6 80.1,160.2 81.9,160.7 83.8,161.2 85.8,161.7 87.8,162.1 89.9,162.6 92.1,162.9 94.3,163.3 96.7,163.6 99.0,163.9 101.5,164.2 104.0,164.4 106.5,164.6 109.1,164.7 111.8,164.8 114.5,164.9 117.2,165.0 120.0,165.0 122.8,165.0 125.6,164.9 128.5,164.8 131.4,164.7 134.3,164.6 137.3,164.4 140.2,164.2 143.1,163.9 146.1,163.6 149.1,163.3 152.0,162.9 155.0,162.6 157.9,162.1 160.9,161.7 163.8,161.2 166.7,160.7 169.6,160.2 172.4,159.6 175.2,159.0 178.0,158.4 180.8,157.7 183.5,157.1 186.2,156.4 188.8,155.6 191.4,154.9 193.9,154.1 196.4,153.3 198.8,152.5 201.1,151.7 203.4,150.9 205.6,150.0 207.8,149.1 209.9,148.2 211.9,147.3 213.8,146.4 215.6,145.5 217.4,144.5 219.1,143.6 220.7,142.6 222.2,141.6 223.6,140.7 224.9,139.7 226.1,138.7 227.2,137.7 228.3,136.7" fill="none" stroke="black" stroke-width="2"/>
  <circle cx="228.3" cy="136.7" r="2.4" fill="black"/>
  <circle cx="224.9" cy="116.7" r="2.4" fill="black"/>
  <circle cx="176.6" cy="108.4" r="2.4" fill="black"/>
  <circle cx="111.7" cy="116.7" r="2.4" fill="black"/>
  <circle cx="68.3" cy="136.7" r="2.4" fill="black"/>
  <circle cx="71.7" cy="156.7" r="2.4" fill="black"/>
  <circle cx="120.0" cy="165.0" r="2.4" fill="black"/>
  <circle cx="184.9" cy="156.7" r="2.4" fill="black"/>
  <text x="8" y="264" font-size="11" font-family="sans-serif">Fig. 8. Circunferencia horizontal en caballera (c = 1/2):</text>
  <text x="8" y="277" font-size="11" font-family="sans-serif">4 puntos medios + 4 puntos en diagonales a 0,707·r; el</text>
  <text x="8" y="290" font-size="11" font-family="sans-serif">semicírculo bajo la arista frontal da esa distancia</text>
</svg>

**Diámetros conjugados.** Las medianas del paralelogramo son **diámetros conjugados** de la elipse, no sus ejes (en la caballera el paralelogramo no es un rombo ni un rectángulo, así que sus medianas no son perpendiculares). Si se necesitan los ejes (para trazar la elipse con precisión o con el método de la tira de papel), se usa la construcción de Rytz.

**Construcción 5. Ejes de la elipse a partir de dos semidiámetros conjugados OP y OQ (Rytz).**
1. Girar OP 90° alrededor del centro O: se obtiene P'.
2. Unir P' con Q y hallar el punto medio M del segmento P'Q.
3. Con centro M y radio MO, trazar una circunferencia que corta a la recta P'Q en U y V.
4. Las rectas OU y OV son las direcciones de los **ejes**.
5. Longitudes: el semieje que está sobre OU mide **QV** y el que está sobre OV mide **QU** (las distancias se cruzan). Comprobado con un caso numérico (a = 3, b = 2).

> **Trampa típica:** dibujar la elipse de una circunferencia horizontal en caballera con un óvalo de cuatro centros "como en isométrica". El óvalo solo es una buena aproximación en el rombo isométrico; en caballera da errores apreciables. Usa los ocho puntos o Rytz.

**Planos cualesquiera.** Se trabaja como en la axonometría ortogonal: trazas sobre los planos coordenados, pertenencia y paralelismo (tema 49), con la ventaja de que el plano frontal no deforma.

### 3.7. Representación de sólidos

**Procedimiento general (método de la caja).**
1. Elegir orientación: cara principal de frente, menor dimensión en profundidad.
2. Dibujar la caja envolvente con las medidas reales en X y Z y reducidas en Y.
3. Trazar las caras frontales en verdadera magnitud (incluidas circunferencias y arcos con compás).
4. "Trasladar" la cara frontal en profundidad: cada punto se desplaza paralelo a O'Y la distancia reducida. Las caras frontales posteriores son **iguales y paralelas** a las delanteras.
5. Unir y resolver la visibilidad.

**Sólidos de revolución.**
- **Cilindro con el eje perpendicular al cuadro**: dos circunferencias iguales (con compás) desplazadas c·h en la dirección de O'Y, y las dos generatrices de contorno, **tangentes comunes** a ambas circunferencias y paralelas al eje Y. Es la orientación más rápida: por eso las piezas con agujeros se ponen con los ejes de los agujeros perpendiculares al cuadro.
- **Cilindro de eje vertical**: dos elipses (bases horizontales) y generatrices verticales tangentes.
- **Cono**: base (circunferencia o elipse) y tangentes desde el vértice.
- **Esfera**: en axonometría oblicua su contorno aparente **no es una circunferencia**, sino una elipse (el cilindro proyectante oblicuo corta al cuadro en una elipse). Es una diferencia importante con la ortogonal; por eso la caballera no se usa para objetos esféricos.

**Piezas a partir de vistas.** Se toman las medidas del alzado (si va de frente) y la profundidad de la planta o del perfil, reducida. El alzado completo se copia tal cual: gran ventaja en piezas de perfil complicado.

> **Para el examen:** si el práctico deja elegir el sistema, una pieza con muchos agujeros paralelos o un perfil curvo complejo se resuelve antes y mejor en caballera (curvas con compás). Razónalo por escrito: el tribunal valora la elección del sistema (criterio 3.1 de DT I: "seleccionando el sistema adecuado al objetivo previsto").

### 3.8. Historia y aplicaciones

- **Tradición oriental**: la pintura china de rollo emplea proyecciones paralelas oblicuas que permiten un recorrido continuo sin punto de vista único; en Japón, los *emaki* de la época Heian muestran interiores en vista oblicua "sin techo" (*fukinuki yatai*). **David Hockney** analizó este modo de mirar en la película *A Day on the Grand Canal with the Emperor of China* (1988).
- **Ingeniería militar**: los nombres "caballera" y "militar" proceden, según la explicación tradicional, de la fortificación de los siglos XVI-XVIII: el *caballero* era una plataforma elevada desde la que se dominaba la obra, y la vista militar mostraba los planos de las plazas fuertes con volumen (etimología no verificada).
- **Arquitectura moderna**: Choisy (1899), las vanguardias (De Stijl, constructivismo) y el movimiento moderno usan la proyección paralela como alternativa a la perspectiva cónica. **Massimo Scolari** estudió esta tradición como "antiperspectiva" (*Oblique Drawing*, 2012).
- **Diseño y cómic**: mobiliario, packaging, planos de evacuación, juegos y videojuegos de vista cenital oblicua.

### 3.9. Aplicación didáctica

**Situación de aprendizaje (DTAAPD I, criterio 3.5; EPVA 3.º, criterio 7.4): "Mi barrio en militar, mi objeto en caballera".**
1. **EPVA 3.º ESO**: el alumnado dibuja en caballera (c = ½) un objeto cotidiano formado por prismas y cilindros (un altavoz, una caja de pinturas), con la cara principal de frente.
2. **Bachillerato**: a partir del plano catastral de una manzana del entorno (planta en verdadera magnitud), se construye una perspectiva militar de los volúmenes; se compara el efecto con c_z = 1 y c_z = ⅔.
3. Reto de envase (DTAAPD I): un estuche con tapa cilíndrica; se razona qué cara poner de frente para que las circunferencias se tracen con compás.
4. Comparación con la isométrica: tabla de ventajas e inconvenientes (rapidez, deformación, curvas).

**Atención a la diversidad**: papel cuadriculado y plantillas de 45° para quien necesite apoyo; para el alumnado avanzado, demostración gráfica del teorema de Pohlke con geometría dinámica. **Evaluación**: rúbrica con orientación razonada, exactitud de coeficientes, curvas y limpieza.

### 3.10. Conclusión

La axonometría oblicua sacrifica la naturalidad de la imagen a cambio de rapidez y de verdadera magnitud en una cara (caballera) o en la planta (militar). El teorema de Pohlke garantiza su validez con ejes y coeficientes libres, lo que la hace muy flexible. Saber elegir orientación, coeficiente y método para las curvas es lo que convierte una caballera escolar en un dibujo técnico riguroso.

**Bibliografía básica**
- Izquierdo Asensi, F. *Geometría descriptiva*. Madrid: Paraninfo.
- Taibo Fernández, A. *Geometría descriptiva y sus aplicaciones*. Madrid: Tébar Flores.
- Rodríguez de Abajo, F. J. y Álvarez Bengoa, V. *Dibujo técnico*. San Sebastián: Donostiarra.
- Scolari, M. *Oblique Drawing: A History of Anti-Perspective*. Cambridge (MA): MIT Press, 2012.
- Ching, F. D. K. *Manual de dibujo arquitectónico*. Barcelona: Gustavo Gili.

---

## 4. Tema 51. Sombras propias y arrojadas en los distintos sistemas de representación

### Índice
1. Introducción: justificación y relación con el currículo.
2. Fundamentos: la luz, los focos y los tipos de sombra.
3. Principios geométricos comunes a todos los sistemas.
4. Sombras de sólidos: separatriz y contorno de sombra arrojada.
5. Sombras en el sistema diédrico.
6. Sombras en axonometría (ortogonal y oblicua).
7. Sombras en perspectiva cónica: luz paralela y foco puntual.
8. La sombra en el arte y la arquitectura.
9. Aplicación didáctica.
10. Conclusión y bibliografía.

### 4.1. Introducción

La sombra es, a la vez, un fenómeno físico, un problema geométrico y un recurso expresivo. Para el dibujo técnico es una **proyección**: la sombra de un punto es la proyección del punto desde el foco de luz sobre la superficie que la recibe. Esta idea convierte el estudio de las sombras en una aplicación directa de los sistemas de representación: lo que el tema 40 llamó *centro de proyección* es aquí el foco luminoso, y lo que llamó *plano de proyección* es aquí el suelo, la pared o cualquier superficie.

Para el dibujo artístico, la sombra modela el volumen (claroscuro), sitúa los objetos en el espacio (la sombra arrojada "ancla" el objeto al suelo) y crea atmósfera. El tema une así los dos mundos de la especialidad.

**Currículo de Castilla y León.**
- **EPVA 3.º ESO** (Decreto 39/2022): "El volumen y el espacio. **Luces y sombras, claroscuro**"; "Incidencia de la luz en la percepción visual".
- **Dibujo Artístico I** (Decreto 40/2022), bloque D *La luz, el claroscuro y el color*: "La luz y el volumen. La luz y las sombras como definidoras de las formas"; "Valoración tonal y claroscuro. **Sombras propias y proyectadas**"; "Tipos de luz y de iluminación. Luces suaves o duras; directas o rebotadas; frontales, laterales y contraluces". **Dibujo Artístico II**: "Incidencia de la luz en los objetos y espacios y su representación. El sombreado y la mancha".
- **DTAAPD II**: "Aplicaciones de la perspectiva cónica, frontal, oblicua y de cuadro inclinado, al diseño de espacios y objetos. **Representación de luces y sombras**"; criterio **3.2**: "Diseñar espacios o escenografías aplicando la perspectiva cónica, representando las luces y sombras de los objetos contenidos".
- **Dibujo Técnico I y II** no nombran las sombras de forma expresa; se conectan con la representación de sólidos (DT II, criterio 3.4) y con el rigor gráfico (criterio 3.7 de DT I).

> **Para el examen:** destaca que el decreto usa la expresión **"sombras propias y proyectadas"** (Dibujo Artístico I): "proyectada" es sinónimo de "arrojada". Este es el tema más interdisciplinar del bloque de geometría: une Dibujo Técnico, Dibujo Artístico y DTAAPD; el tribunal valora esa conexión (importancia del tema y conexión didáctica).

### 4.2. Fundamentos

**Focos luminosos.**
| Foco | Rayos | Modelo de proyección | Ejemplos |
|---|---|---|---|
| **Impropio** (en el infinito) | Paralelos | Proyección cilíndrica | El Sol (a efectos prácticos) |
| **Propio o puntual** (a distancia finita) | Divergentes desde un punto | Proyección cónica o central | Vela, bombilla, farola |
| **Extenso** (con superficie) | Desde muchos puntos | Varias proyecciones superpuestas | Ventana, cielo nublado, lámpara con pantalla |

**Tipos de sombra.**
- **Sombra propia**: parte de la superficie de un cuerpo que no recibe luz porque está orientada en sentido contrario al foco.
- **Sombra arrojada o proyectada**: zona de otra superficie (o del propio cuerpo) a la que no llega la luz porque el cuerpo se interpone. Si cae sobre el mismo cuerpo se llama **autoarrojada**.
- **Separatriz** (línea de separación o de sombra propia): línea que separa en el cuerpo la parte iluminada de la sombra propia. Es el lugar de los puntos en que los rayos son **tangentes** a la superficie.
- **Contorno de la sombra arrojada**: es la sombra de la separatriz.
- **Umbra y penumbra**: con un foco extenso, la zona que no recibe luz de ningún punto del foco (umbra) está rodeada por otra que recibe luz de una parte (penumbra). En dibujo técnico se trabaja con focos puntuales o impropios, sin penumbra; en dibujo artístico, la penumbra y la dureza del borde informan del tipo de luz (DA I: "luces suaves o duras").

**Gradación tonal del claroscuro (análisis clásico de un cuerpo curvo, de la luz a la sombra).** Brillo o luz máxima, luz, medio tono (penumbra), separatriz o "línea de terminador", sombra propia, **luz reflejada** (rebote del entorno dentro de la sombra propia), y sombra arrojada, más oscura cerca del objeto. Leonardo da Vinci distinguió la *ombra primitiva* (propia) de la *ombra derivativa* (arrojada) en sus notas recopiladas en el *Trattato della pittura* (publicado en 1651).

### 4.3. Principios geométricos comunes

1. **Sombra de un punto**: intersección del rayo luminoso que pasa por el punto con la superficie que recibe la sombra. Se resuelve como una **intersección recta-superficie**.
2. **Sombra de una recta sobre un plano**: intersección del **plano de luz** (plano que contiene la recta y los rayos que la tocan) con el plano receptor. En la práctica: se unen las sombras de dos de sus puntos.
3. **La sombra de una recta pasa por la traza de la recta con el plano receptor**: si un segmento toca el suelo en A₁, su sombra sobre el suelo parte de A₁.
4. **Con luz paralela**, la sombra de un segmento sobre un plano **paralelo** a él es un segmento **paralelo e igual**; la sombra de una figura plana paralela al plano receptor es **igual** a la figura.
5. **Con luz paralela**, las sombras de rectas paralelas sobre un mismo plano son paralelas. Las sombras de las rectas **verticales** sobre el suelo son paralelas a la **proyección horizontal del rayo**.
6. **Con foco puntual**, las sombras de las verticales sobre el suelo **convergen** en el pie del foco (F₁) y la sombra de una figura paralela al plano receptor es **semejante** (homotecia de centro el foco).
7. **Sombra sobre varias superficies**: la sombra de una recta se **quiebra** en la arista común de dos planos receptores; el punto de quiebre está en esa arista.
8. **Rayo inverso o sombra virtual**: si el rayo de un punto corta antes a un plano que no está en el campo (por ejemplo, al suelo prolongado detrás de una pared), esa "sombra virtual" sirve como punto auxiliar para trazar la sombra real que cae sobre la pared.

> **Trampa típica:** buscar primero la sombra arrojada y después la propia. El orden correcto en sólidos es: **separatriz** (sombra propia) → sombra arrojada como **sombra de la separatriz**. En poliedros, se puede invertir: la envolvente de las sombras de los vértices da el contorno de la arrojada, y las aristas cuyas sombras forman ese contorno son la separatriz.

### 4.4. Sombras de sólidos

**Poliedros (luz paralela sobre el suelo).**
1. Hallar la sombra de cada vértice.
2. El contorno de la sombra arrojada es el **polígono convexo envolvente** de esas sombras y de la base apoyada.
3. Las aristas del sólido cuyas sombras forman el contorno son la **separatriz**; las caras situadas al otro lado son sombra propia.
4. Comprobación: una cara está iluminada si el foco está en el mismo semiespacio que su normal exterior.

**Prisma recto con base en el suelo**: las sombras de las aristas verticales son paralelas a la proyección horizontal del rayo; la sombra de la cara superior es igual a ella y trasladada.

**Pirámide**: se halla la sombra del vértice; las tangentes desde ella a la base dan el contorno de la arrojada; las aristas que van del vértice a los puntos de tangencia forman la separatriz.

**Cilindro de eje vertical**: el **plano de luz tangente** al cilindro (paralelo al eje y a los rayos) lo toca según dos generatrices: son la separatriz. Sobre el suelo, la arrojada es la base y la sombra de la base superior (circunferencia igual, trasladada) unidas por las tangentes comunes.

**Cono**: sombra del vértice sobre el plano de la base; tangentes desde ella a la base; las generatrices que pasan por los puntos de tangencia son la separatriz. Si la sombra del vértice cae **dentro** de la base, el cono está totalmente iluminado (o totalmente en sombra si la luz llega desde abajo).

**Esfera**: la separatriz es el **círculo máximo perpendicular a los rayos** (luz paralela). Su proyección y la sombra arrojada sobre un plano son, en general, elipses. Con foco puntual la separatriz es un círculo menor (el cono de luz tangente toca la esfera en una circunferencia que no es máxima).

### 4.5. Sombras en el sistema diédrico

**Dirección de luz convencional.** Por convenio se toma un rayo paralelo a la **diagonal del cubo** cuyas caras son paralelas a los planos de proyección: sus dos proyecciones forman **45°** con la línea de tierra (en el alzado, r₂ desciende hacia la derecha; en la planta, r₁ asciende hacia la línea de tierra, también hacia la derecha). El rayo real forma con el plano horizontal un ángulo de unos **35°16'**, el mismo que la diagonal del cubo con su base (cálculo: arctan (1/√2)).

**Construcción 1. Sombra de un punto P sobre los planos de proyección** (fig. 11).
1. Trazar por P₁ y P₂ las proyecciones r₁ y r₂ del rayo (a 45°).
2. Hallar las trazas del rayo: la vertical (donde r₁ corta a la LT, subiendo hasta r₂) y la horizontal (donde r₂ corta a la LT, bajando hasta r₁).
3. La **sombra real** es la primera traza que alcanza el rayo. Con luz convencional:
   - si la cota c es mayor que el alejamiento a, la sombra está en el **plano vertical**, desplazada a la derecha y hacia abajo una distancia igual a **a**;
   - si a > c, está en el **plano horizontal**, desplazada a la derecha y hacia la LT una distancia igual a **c**.
4. La otra traza es la sombra virtual (útil como auxiliar).

<svg xmlns="http://www.w3.org/2000/svg" width="320" height="284" viewBox="0 0 320 284">
  <line x1="20.0" y1="150.0" x2="300.0" y2="150.0" stroke="black" stroke-width="1.2"/>
  <line x1="20.0" y1="154.0" x2="40.0" y2="154.0" stroke="black" stroke-width="1"/>
  <line x1="280.0" y1="154.0" x2="300.0" y2="154.0" stroke="black" stroke-width="1"/>
  <line x1="90.0" y1="80.0" x2="90.0" y2="190.0" stroke="black" stroke-width="0.5" stroke-dasharray="2,2"/>
  <circle cx="90.0" cy="80.0" r="2.5" fill="black"/>
  <circle cx="90.0" cy="190.0" r="2.5" fill="black"/>
  <text x="68" y="78" font-size="12" font-family="sans-serif">P2</text>
  <text x="68" y="202" font-size="12" font-family="sans-serif">P1</text>
  <line x1="90.0" y1="80.0" x2="190.0" y2="180.0" stroke="black" stroke-width="0.9"/>
  <line x1="90.0" y1="190.0" x2="190.0" y2="90.0" stroke="black" stroke-width="0.9"/>
  <line x1="130.0" y1="150.0" x2="130.0" y2="120.0" stroke="black" stroke-width="0.6" stroke-dasharray="3,2"/>
  <circle cx="130.0" cy="120.0" r="3.2" fill="black"/>
  <text x="136" y="118" font-size="12" font-family="sans-serif">Sv</text>
  <line x1="160.0" y1="150.0" x2="160.0" y2="120.0" stroke="black" stroke-width="0.6" stroke-dasharray="3,2"/>
  <circle cx="160.0" cy="120.0" r="3" fill="white" stroke="black"/>
  <text x="166" y="116" font-size="10" font-family="sans-serif">(Sh virtual)</text>
  <text x="192" y="190" font-size="12" font-family="sans-serif">r2</text>
  <text x="194" y="90" font-size="12" font-family="sans-serif">r1</text>
  <text x="285" y="144" font-size="10" font-family="sans-serif">LT</text>
  <text x="80" y="115" font-size="10" font-family="sans-serif">c</text>
  <text x="78" y="174" font-size="10" font-family="sans-serif">a</text>
  <text x="8" y="244" font-size="11" font-family="sans-serif">Fig. 11. Diédrico, luz convencional (proyecciones del</text>
  <text x="8" y="257" font-size="11" font-family="sans-serif">rayo a 45°): como c > a, la sombra está en el PV,</text>
  <text x="8" y="270" font-size="11" font-family="sans-serif">desplazada a la derecha y hacia abajo la medida del</text>
  <text x="8" y="283" font-size="11" font-family="sans-serif">alejamiento a</text>
</svg>

**Sombra de una recta y de una figura**: sombras de sus puntos; si la sombra cae en parte sobre el PH y en parte sobre el PV, se quiebra en la LT (principio 7), y se usan sombras virtuales para hallar el punto de quiebre.

**Sombras de sólidos en diédrico**: prismas y pirámides apoyados en el PH, cilindros y conos, con la separatriz obtenida por planos tangentes paralelos a los rayos. En arquitectura clásica esta disciplina se llamó **esciagrafía**: el estudio de las sombras en alzados para dar relieve a cornisas, nichos y columnas.

### 4.6. Sombras en axonometría

**Datos.** La dirección de la luz se da por un rayo **l** (proyección axonométrica directa) y su proyección secundaria **l₁** sobre el plano XOY (fig. 10). Con foco puntual, por el foco **F** y su proyección **F₁** sobre el suelo.

**Construcción 2. Sombra de un punto A sobre el plano XOY.**
1. Por A', paralela a l.
2. Por A'₁, paralela a l₁.
3. Su intersección S es la sombra de A sobre el suelo.
(Con foco puntual: recta F'A' y recta F'₁A'₁; su corte.)

**Construcción 3. Sombra de un cubo apoyado en el suelo (luz paralela).**
1. Sombras de los cuatro vértices superiores (construcción 2).
2. Envolvente convexa de esas sombras y de la base: contorno de la arrojada.
3. Separatriz: aristas cuyas sombras forman el contorno; caras de sombra propia: las orientadas en sentido contrario a la luz (en la fig. 10, la cara x = a).
4. Visibilidad: la parte de la sombra arrojada oculta por el cubo no se ve.

<svg xmlns="http://www.w3.org/2000/svg" width="340" height="329" viewBox="0 0 340 329">
  <line x1="170.0" y1="135.0" x2="60.4" y2="198.2" stroke="black" stroke-width="0.8"/>
  <line x1="170.0" y1="135.0" x2="319.4" y2="221.2" stroke="black" stroke-width="0.8"/>
  <line x1="170.0" y1="135.0" x2="170.0" y2="20.0" stroke="black" stroke-width="0.8"/>
  <text x="48" y="208" font-size="12" font-family="sans-serif">X</text>
  <text x="323" y="231" font-size="12" font-family="sans-serif">Y</text>
  <text x="174" y="20" font-size="12" font-family="sans-serif">Z</text>
  <text x="176" y="131" font-size="12" font-family="sans-serif">O'</text>
  <polygon points="224.8,172.4 141.8,193.5 82.0,228.0 141.8,262.5 224.8,241.4 284.5,206.9" fill="#bbbbbb" stroke="black" stroke-width="0.8"/>
  <polygon points="224.8,103.4 165.0,137.9 224.8,172.4 284.5,137.9" fill="#ffffff" stroke="black" stroke-width="1.6"/>
  <polygon points="165.0,206.9 224.8,241.4 224.8,172.4 165.0,137.9" fill="#777777" stroke="black" stroke-width="1.6"/>
  <polygon points="224.8,241.4 284.5,206.9 284.5,137.9 224.8,172.4" fill="#ffffff" stroke="black" stroke-width="1.6"/>
  <line x1="165.0" y1="137.9" x2="82.0" y2="228.0" stroke="black" stroke-width="0.7" stroke-dasharray="4,2"/>
  <line x1="165.0" y1="206.9" x2="82.0" y2="228.0" stroke="black" stroke-width="0.7" stroke-dasharray="4,2"/>
  <circle cx="82.0" cy="228.0" r="2" fill="black"/>
  <text x="86" y="240" font-size="12" font-family="sans-serif">S</text>
  <text x="151" y="134" font-size="12" font-family="sans-serif">A</text>
  <line x1="320.0" y1="20.0" x2="270.2" y2="74.1" stroke="black" stroke-width="1.2"/>
  <text x="274" y="78" font-size="12" font-family="sans-serif">l</text>
  <line x1="320.0" y1="85.0" x2="270.2" y2="97.7" stroke="black" stroke-width="1.2" stroke-dasharray="6,2"/>
  <text x="274" y="102" font-size="12" font-family="sans-serif">l1</text>
  <text x="8" y="289" font-size="11" font-family="sans-serif">Fig. 10. Sombras de un cubo en isométrica con luz paralela</text>
  <text x="8" y="302" font-size="11" font-family="sans-serif">(rayo l y su proyección l1): sombra propia en gris oscuro,</text>
  <text x="8" y="315" font-size="11" font-family="sans-serif">arrojada en gris claro</text>
</svg>

**Sombra sobre un plano vertical (pared XOZ o YOZ).** La sombra de un punto sobre la pared: por A'₁ paralela a l₁ hasta cortar la traza de la pared con el suelo (punto de quiebre); desde ahí, paralela a O'Z hasta cortar la recta por A' paralela a l. La sombra de una vertical sobre una pared vertical es **vertical**.

**En axonometría oblicua** (caballera, militar) el procedimiento es idéntico: el sistema conserva el paralelismo, y la luz se define igualmente por l y l₁.

> **Para el examen:** en el práctico, indica la dirección de la luz con l y l₁ en una esquina y dibuja la sombra propia con un rayado o una mancha **distinta** de la arrojada (en 2026 se pedía el resultado sin color: usa rayados de distinta densidad; no verificado si el tribunal admite grafito tonal en el ejercicio técnico).

### 4.7. Sombras en perspectiva cónica

En cónica los rayos paralelos **no** se ven paralelos: concurren en su punto de fuga. Por eso hay que distinguir varios casos.

**Luz paralela (sol).** Se dan el punto de fuga de los rayos **L** y el punto de fuga de sus proyecciones horizontales **L₁**, que está en la línea del horizonte, en la vertical de L.

| Posición del sol | Punto L | Sombras sobre el suelo |
|---|---|---|
| **De frente** (delante del observador, detrás del cuadro; contraluz) | Por **encima** del horizonte | Vienen **hacia el observador**, se alejan de L₁ |
| **Detrás del observador** | Por **debajo** del horizonte | Se **alejan** del observador, hacia L₁ |
| **Lateral** (rayos paralelos al cuadro) | No hay punto de fuga: los rayos se dibujan paralelos con su inclinación real | Paralelas a la línea de tierra |

**Construcción 4. Sombra de un poste vertical AA₁ con luz paralela en cónica** (fig. 12).
1. Unir L₁ con el pie A₁ y prolongar (dirección de la sombra sobre el suelo).
2. Unir L con el extremo A y prolongar.
3. Su intersección S es la sombra de A. El segmento A₁S es la sombra del poste.
Con el sol detrás del observador: unir A₁ con L₁ (la sombra va hacia el horizonte) y A con L (L bajo el horizonte); se cortan entre A₁ y L₁.

<svg xmlns="http://www.w3.org/2000/svg" width="340" height="349" viewBox="0 0 340 349">
  <line x1="10.0" y1="130.0" x2="330.0" y2="130.0" stroke="black" stroke-width="0.8"/>
  <text x="15" y="126" font-size="10" font-family="sans-serif">LH</text>
  <line x1="140.0" y1="230.0" x2="140.0" y2="185.0" stroke="black" stroke-width="2.2"/>
  <line x1="300.0" y1="10.0" x2="44.0" y2="290.0" stroke="black" stroke-width="0.6" stroke-dasharray="4,2"/>
  <line x1="300.0" y1="130.0" x2="44.0" y2="290.0" stroke="black" stroke-width="0.6" stroke-dasharray="4,2"/>
  <line x1="300.0" y1="130.0" x2="300.0" y2="10.0" stroke="black" stroke-width="0.5" stroke-dasharray="2,2"/>
  <line x1="140" y1="230" x2="44.0" y2="290.0" stroke="#777777" stroke-width="5"/>
  <circle cx="300.0" cy="10.0" r="2.5" fill="black"/>
  <circle cx="300.0" cy="130.0" r="2.5" fill="black"/>
  <circle cx="44.0" cy="290.0" r="2.5" fill="black"/>
  <text x="306" y="10" font-size="12" font-family="sans-serif">L</text>
  <text x="306" y="144" font-size="12" font-family="sans-serif">L1</text>
  <text x="126" y="185" font-size="12" font-family="sans-serif">A</text>
  <text x="146" y="226" font-size="12" font-family="sans-serif">A1</text>
  <text x="30" y="300" font-size="12" font-family="sans-serif">S</text>
  <text x="8" y="309" font-size="11" font-family="sans-serif">Fig. 12. Cónica con el sol de frente (detrás del cuadro):</text>
  <text x="8" y="322" font-size="11" font-family="sans-serif">L, fuga de los rayos, sobre el horizonte; L1, fuga de sus</text>
  <text x="8" y="335" font-size="11" font-family="sans-serif">proyecciones, en LH. La sombra A1S viene hacia el</text>
  <text x="8" y="348" font-size="11" font-family="sans-serif">observador</text>
</svg>

**Foco puntual (farola, vela).** Se dan el foco **F** y su pie **F₁** (proyección sobre el suelo), ambos en perspectiva. **Construcción 5**: recta F₁A₁ (dirección de la sombra) y recta FA; su corte es S (fig. 13). La sombra de las verticales converge en F₁: es la luz de las escenas nocturnas y de interiores.

<svg xmlns="http://www.w3.org/2000/svg" width="340" height="284" viewBox="0 0 340 284">
  <line x1="70.0" y1="25.0" x2="70.0" y2="185.0" stroke="black" stroke-width="0.7" stroke-dasharray="3,2"/>
  <line x1="190.0" y1="200.0" x2="190.0" y2="120.0" stroke="black" stroke-width="2.2"/>
  <line x1="70.0" y1="25.0" x2="310.0" y2="215.0" stroke="black" stroke-width="0.6" stroke-dasharray="4,2"/>
  <line x1="70.0" y1="185.0" x2="310.0" y2="215.0" stroke="black" stroke-width="0.6" stroke-dasharray="4,2"/>
  <line x1="190" y1="200" x2="310.0" y2="215.0" stroke="#777777" stroke-width="5"/>
  <circle cx="70.0" cy="25.0" r="4" fill="black"/>
  <circle cx="70.0" cy="185.0" r="2.5" fill="black"/>
  <circle cx="310.0" cy="215.0" r="2.5" fill="black"/>
  <text x="78" y="25" font-size="12" font-family="sans-serif">F</text>
  <text x="50" y="189" font-size="12" font-family="sans-serif">F1</text>
  <text x="176" y="120" font-size="12" font-family="sans-serif">A</text>
  <text x="184" y="216" font-size="12" font-family="sans-serif">A1</text>
  <text x="314" y="209" font-size="12" font-family="sans-serif">S</text>
  <text x="8" y="244" font-size="11" font-family="sans-serif">Fig. 13. Foco puntual F (una farola) y su pie F1 en el</text>
  <text x="8" y="257" font-size="11" font-family="sans-serif">suelo: la sombra del poste AA1 está en la recta F1A1, hasta</text>
  <text x="8" y="270" font-size="11" font-family="sans-serif">el corte con el rayo FA</text>
</svg>

**Sombra que sube por una pared.** La sombra sobre el suelo avanza hasta el pie de la pared (punto de quiebre Q); allí cambia de plano: con luz paralela, la sombra de una vertical sobre una pared vertical es vertical; sube desde Q hasta cortar la recta LA. Sobre un plano inclinado (rampa, tejado) se usa el plano de luz que contiene la arista: su intersección con el plano inclinado es la dirección de la sombra.

**Sombras de sólidos en cónica.** Igual que en axonometría (sombras de los vértices, envolvente), pero con L y L₁ en lugar de direcciones paralelas. Para un cubo con luz paralela: las sombras de las aristas verticales fugan en L₁; las sombras de las aristas horizontales paralelas al suelo son **paralelas** a ellas en el espacio, por lo que en el dibujo fugan en el **mismo punto de fuga** que la arista que las produce.

> **Trampa típica:** dibujar en cónica las sombras de los postes **paralelas entre sí** con luz solar. Solo son paralelas si el sol es lateral (rayos paralelos al cuadro); en los demás casos convergen en L₁.

> **Trampa típica:** situar L por encima del horizonte cuando el sol está a la espalda del observador. Con el sol detrás, el punto de fuga de los rayos queda **por debajo** del horizonte.

### 4.8. La sombra en el arte y la arquitectura

- **Origen mítico de la pintura**: Plinio el Viejo (*Historia natural*, libro XXXV) cuenta que la hija del alfarero Butades de Sición trazó el contorno de la sombra de su amado en la pared. **Victor I. Stoichita** construye su *Breve historia de la sombra* (1997) a partir de este mito.
- **Renacimiento**: Leonardo estudia de forma sistemática la luz y la sombra; Masaccio introduce la luz unificada en los frescos de la capilla Brancacci (h. 1425-1427), con sombras arrojadas coherentes con la ventana real de la capilla.
- **Barroco**: el tenebrismo de **Caravaggio** (*La vocación de san Mateo*, 1599-1600) usa un foco lateral fuerte como recurso narrativo; **Georges de La Tour** pinta con la llama de una vela como foco puntual (*La Magdalena penitente*, h. 1640); **Joseph Wright of Derby**, *Experimento con un pájaro en una bomba de aire* (1768).
- **Siglo XX**: las sombras largas y contradictorias de **Giorgio de Chirico** (*Misterio y melancolía de una calle*, 1914) crean inquietud; **Edward Hopper** (*Early Sunday Morning*, 1930) construye la soledad con luz rasante. **Ernst Gombrich** dedicó a la sombra arrojada la exposición y el libro *Shadows* (Londres, National Gallery, 1995); **Michael Baxandall** estudió la percepción de la sombra en *Las sombras y el Siglo de las Luces* (1995).
- **Arquitectura**: Le Corbusier definió la arquitectura como "el juego sabio, correcto y magnífico de los volúmenes bajo la luz" (*Vers une architecture*, 1923). Los estudios de soleamiento y sombras son hoy parte del proyecto urbano.

### 4.9. Aplicación didáctica

**Situación de aprendizaje (DTAAPD II, criterio 3.2; Dibujo Artístico I, bloque D): "Escenografía con luz".** En colaboración con el departamento de Música o con el grupo de teatro del centro:
1. Construcción de una maqueta sencilla de escenografía con volúmenes blancos (cubos, cilindros, una escalera).
2. Fotografía con un foco puntual (linterna) y con luz paralela aproximada (luz solar en el patio); observación de la convergencia o el paralelismo de las sombras.
3. Lámina técnica: perspectiva cónica de la maqueta con las sombras construidas (L, L₁ o F, F₁), comparada con la fotografía.
4. Lámina artística: la misma escena en claroscuro con grafito o carboncillo, analizando brillo, medio tono, separatriz, luz reflejada y sombra arrojada.
5. Exposición y coevaluación.

**Atención a la diversidad**: modelos físicos y linternas para el aprendizaje manipulativo; plantillas con L y L₁ marcados; para el alumnado avanzado, sombras sobre planos inclinados y sombras de la esfera. **Evaluación**: rúbrica con exactitud de la construcción, coherencia entre luz y sombras en ambas láminas y reflexión escrita (criterio 3.2: "reflexionando sobre el proceso realizado").

### 4.10. Conclusión

Todas las sombras se reducen a un principio: la sombra de un punto es la intersección del rayo luminoso con la superficie receptora. Con luz paralela es una proyección cilíndrica; con foco puntual, una proyección central. Ese principio se aplica igual en diédrico, en axonometría y en cónica, cambiando solo el modo de representar los rayos. Dominarlo permite al profesorado unir el rigor del dibujo técnico con la expresividad del claroscuro.

**Bibliografía básica**
- Izquierdo Asensi, F. *Geometría descriptiva*. Madrid: Paraninfo (capítulo de sombras).
- Rodríguez de Abajo, F. J. y Revilla Blanco, A. *Tratado de perspectiva*. San Sebastián: Donostiarra.
- Gombrich, E. H. *Shadows: The Depiction of Cast Shadows in Western Art*. Londres: National Gallery Publications, 1995.
- Baxandall, M. *Las sombras y el Siglo de las Luces*. Madrid: Visor, 1997.
- Stoichita, V. I. *Breve historia de la sombra*. Madrid: Siruela, 1999.
- Leonardo da Vinci. *Tratado de la pintura*. Madrid: Akal (varias ediciones).

---

## 5. Tema 52. Sistema cónico. Fundamentos. Punto, recta y plano. Métodos perspectivos

### Índice
1. Introducción: justificación y relación con el currículo.
2. Origen y desarrollo histórico de la perspectiva lineal.
3. Fundamentos: la proyección central y los elementos del sistema.
4. Propiedades proyectivas de la perspectiva.
5. El punto.
6. La recta: traza y punto de fuga; posiciones particulares.
7. El plano: traza y línea de fuga; pertenencia e intersección.
8. Métodos perspectivos: trazas y fugas, rayos visuales (del arquitecto), puntos de distancia, puntos métricos, abatimiento del geometral (homología) y cuadrícula.
9. Tipos de perspectiva y elección de los parámetros.
10. Aplicación didáctica, conclusión y bibliografía.

### 5.1. Introducción

La perspectiva cónica es el sistema que más se parece a la visión humana y a la fotografía: representa los objetos tal como los vería un observador situado en un punto concreto. Por eso es el sistema de la pintura desde el Renacimiento, de la arquitectura cuando quiere convencer y del cómic, el cine y los videojuegos cuando quieren sumergir al espectador. Su contrapartida es que **no permite medir directamente**: las magnitudes se deforman con la distancia.

Este tema estudia sus fundamentos (proyección central, elementos), la representación de los elementos geométricos básicos y los **métodos perspectivos**, es decir, los procedimientos para construir una perspectiva a partir de la planta y el alzado. El tema 53 aplicará todo ello a intersecciones, figuras planas y sólidos.

**Currículo de Castilla y León.**
- **EPVA 3.º ESO** (Decreto 39/2022), criterio **7.4**: "representando espacios interiores o exteriores mediante perspectivas cónicas".
- **Dibujo Técnico I** (Decreto 40/2022): "**Sistema cónico: fundamentos y elementos del sistema. Perspectiva frontal y oblicua**"; criterio **3.6**: "Dibujar elementos en el espacio empleando la perspectiva cónica, adaptando y organizando sus conocimientos, destrezas y actitudes para resolver con creatividad y eficacia una producción técnico-artística propia". El decreto propone una situación de aprendizaje: "rediseñar el aula mediante la realización de una perspectiva cónica".
- **Dibujo Técnico II**: "Perspectiva cónica. Representación de sólidos y formas tridimensionales a partir de sus vistas".
- **DTAAPD I**: "Sistema cónico: fundamentos y elementos del sistema. Perspectiva frontal y oblicua"; "La perspectiva cónica, frontal y oblicua en el cómic y en la ilustración"; criterios **3.6** ("valorando el método seleccionado, considerando la orientación de las caras principales respecto al plano de cuadro y la repercusión de la posición del punto de vista sobre el resultado final") y **3.7** (ilustraciones o viñetas). **DTAAPD II**: "perspectiva cónica, frontal, oblicua y de cuadro inclinado".
- **Dibujo Artístico II**: "La perspectiva. La perspectiva cónica y el dibujo artístico. **La elección del punto de vista**".

> **Para el examen:** el criterio 3.6 de DTAAPD I es casi un guion del tema: "método seleccionado", "orientación de las caras principales respecto al plano de cuadro" (frontal u oblicua) y "repercusión de la posición del punto de vista". Organiza el apartado de métodos con esas tres ideas y cítalo.

### 5.2. Origen y desarrollo histórico

- **Antigüedad**: Euclides estudia en la *Óptica* (h. 300 a. C.) el cono visual y el tamaño aparente en función del ángulo. Vitruvio menciona la *scaenographia* (*De architectura*, s. I a. C.). La pintura romana (Pompeya) consigue efectos de profundidad sin un punto de fuga único.
- **Primer Renacimiento**: **Filippo Brunelleschi** hace en Florencia, hacia 1413-1425 (fecha discutida), su experimento con una tablilla que representaba el baptisterio, vista a través de un orificio y reflejada en un espejo (relato de su biógrafo Antonio Manetti). **Masaccio** aplica la perspectiva de un punto en la *Trinidad* de Santa Maria Novella (h. 1425-1427). **Leon Battista Alberti** la codifica en *De pictura* (1435; versión italiana, 1436): el cuadro como "ventana abierta", la pirámide visual y la **construcción legítima** (*costruzione legittima*) del pavimento en cuadrícula.
- **Desarrollo**: **Piero della Francesca**, *De prospectiva pingendi* (h. 1470-1480; fecha no verificada); **Leonardo da Vinci** (perspectiva lineal, de los colores y de la disminución de la nitidez, o perspectiva aérea); **Alberto Durero**, *Underweysung der Messung* (1525), con sus máquinas de dibujar; **Vignola**, *Le due regole della prospettiva pratica* (1583, edición de Egnazio Danti); **Guidobaldo del Monte**, *Perspectivae libri sex* (1600), que generaliza el punto de fuga para rectas en cualquier dirección.
- **Geometría proyectiva**: **Girard Desargues** (1636-1639) introduce los puntos del infinito; **Brook Taylor** (*Linear Perspective*, 1715) define puntos y líneas de fuga de forma general; **Johann Heinrich Lambert** (*Die freye Perspektive*, 1759) resuelve problemas directamente sobre el cuadro; **Jean-Victor Poncelet** (*Traité des propriétés projectives des figures*, 1822) funda la geometría proyectiva moderna.
- **Interpretación cultural**: **Erwin Panofsky** (*La perspectiva como "forma simbólica"*, 1927) la presenta como una construcción cultural, no como una verdad natural; el arte del siglo XX (cubismo, De Chirico, Escher) la cuestiona o la manipula.

### 5.3. Fundamentos y elementos del sistema

**Definición.** El sistema cónico es una **proyección central**: el centro de proyección es el **punto de vista** (el ojo del observador) y el plano de proyección es el **plano del cuadro**. La perspectiva de un punto es la intersección con el cuadro de la recta (rayo visual) que une el punto con el ojo.

**Elementos** (fig. 14).
| Elemento | Definición |
|---|---|
| **Plano del cuadro (PC)** | Plano vertical sobre el que se proyecta; es el dibujo |
| **Plano geometral (PG)** | Plano horizontal del suelo, sobre el que se apoyan los objetos |
| **Línea de tierra (LT)** | Intersección del cuadro y el geometral |
| **Punto de vista (V)** | Centro de proyección: el ojo del observador |
| **Punto principal (P)** | Proyección ortogonal de V sobre el cuadro |
| **Distancia principal (d)** | Distancia VP del ojo al cuadro |
| **Plano del horizonte** | Plano horizontal que pasa por V |
| **Línea del horizonte (LH)** | Intersección del plano del horizonte con el cuadro; contiene a P |
| **Altura del horizonte (h)** | Distancia entre LT y LH: la altura del ojo sobre el suelo |
| **Punto de estación o pie del observador (V₁)** | Proyección de V sobre el geometral |
| **Puntos de distancia (D, D')** | Puntos de LH a distancia d de P |
| **Círculo de distancia** | Circunferencia de centro P y radio d en el cuadro |
| **Plano de desaparición o neutro** | Plano paralelo al cuadro por V; sus puntos se proyectan en el infinito |
| **Cono visual** | Cono de vértice V y eje VP que contiene lo que se dibuja sin deformación molesta |

**El cono visual.** Por convenio se limita a una abertura total de unos **60°** (30° a cada lado del eje VP); los objetos fuera de él aparecen deformados en el dibujo, aunque la construcción sea correcta. Ese convenio se traduce en una regla práctica: el objeto debe caber en un círculo de radio aproximadamente d·tan 30° ≈ 0,58·d alrededor de P.

<svg xmlns="http://www.w3.org/2000/svg" width="340" height="454" viewBox="0 0 340 454">
  <text x="8" y="16" font-size="11" font-family="sans-serif">Planta</text>
  <line x1="20.0" y1="50.0" x2="320.0" y2="50.0" stroke="black" stroke-width="1.2"/>
  <text x="290" y="44" font-size="10" font-family="sans-serif">PC</text>
  <circle cx="170.0" cy="140.0" r="2.5" fill="black"/>
  <text x="176" y="154" font-size="10" font-family="sans-serif">V (en planta)</text>
  <line x1="170.0" y1="50.0" x2="170.0" y2="140.0" stroke="black" stroke-width="0.6" stroke-dasharray="4,2"/>
  <text x="174" y="100" font-size="11" font-family="sans-serif">d</text>
  <line x1="170.0" y1="140.0" x2="118.0" y2="50.0" stroke="black" stroke-width="0.6"/>
  <line x1="170.0" y1="140.0" x2="222.0" y2="50.0" stroke="black" stroke-width="0.6"/>
  <text x="178" y="128" font-size="10" font-family="sans-serif">60°</text>
  <circle cx="170.0" cy="50.0" r="2" fill="black"/>
  <text x="174" y="44" font-size="10" font-family="sans-serif">P</text>
  <text x="8" y="214" font-size="11" font-family="sans-serif">Cuadro (plano del dibujo)</text>
  <line x1="10.0" y1="270.0" x2="330.0" y2="270.0" stroke="black" stroke-width="1"/>
  <line x1="10.0" y1="350.0" x2="330.0" y2="350.0" stroke="black" stroke-width="1.2"/>
  <text x="300" y="266" font-size="10" font-family="sans-serif">LH</text>
  <text x="300" y="346" font-size="10" font-family="sans-serif">LT</text>
  <circle cx="170.0" cy="270.0" r="2.5" fill="black"/>
  <circle cx="80.0" cy="270.0" r="2.5" fill="black"/>
  <circle cx="260.0" cy="270.0" r="2.5" fill="black"/>
  <text x="174" y="264" font-size="12" font-family="sans-serif">P</text>
  <text x="76" y="264" font-size="12" font-family="sans-serif">D'</text>
  <text x="256" y="264" font-size="12" font-family="sans-serif">D</text>
  <circle cx="170" cy="270" r="90" fill="none" stroke="black" stroke-width="0.6" stroke-dasharray="3,3"/>
  <line x1="40.0" y1="270.0" x2="40.0" y2="350.0" stroke="black" stroke-width="0.6"/>
  <line x1="36.0" y1="270.0" x2="44.0" y2="270.0" stroke="black" stroke-width="0.6"/>
  <line x1="36.0" y1="350.0" x2="44.0" y2="350.0" stroke="black" stroke-width="0.6"/>
  <text x="46" y="314" font-size="11" font-family="sans-serif">h</text>
  <text x="8" y="414" font-size="11" font-family="sans-serif">Fig. 14. Elementos del sistema cónico: en planta, punto de</text>
  <text x="8" y="427" font-size="11" font-family="sans-serif">vista V, distancia principal d y cono visual de 60°; en el</text>
  <text x="8" y="440" font-size="11" font-family="sans-serif">cuadro, LT, LH, punto principal P, puntos de distancia D y</text>
  <text x="8" y="453" font-size="11" font-family="sans-serif">D' y círculo de distancia</text>
</svg>

> **Trampa típica:** confundir el **punto principal** P (en el cuadro, sobre la LH) con el **punto de vista** V (el ojo, fuera del cuadro). P es la proyección de V; las perpendiculares al cuadro fugan en P, no en V.

### 5.4. Propiedades proyectivas

La proyección central:
- **Conserva** la incidencia (un punto de una recta se proyecta en la proyección de la recta), la alineación y la **razón doble** de cuatro puntos alineados.
- **No conserva** el paralelismo (salvo para rectas paralelas al cuadro), las longitudes, los ángulos ni la **razón simple**: el punto medio de un segmento en profundidad no se proyecta en el punto medio de su perspectiva. Por eso, para dividir en perspectiva se usan las diagonales o rectas auxiliares paralelas al cuadro (tema 53).
- Transforma cada plano en el cuadro mediante una **homología** (tema 37): el geometral abatido y su perspectiva son homológicos con **eje la LT**, **centro el punto de vista abatido** y **recta límite la LH**. Esta relación fundamenta el método del abatimiento (apartado 5.8.5).

### 5.5. El punto

Un punto A del espacio se representa por su perspectiva **A'** y por la perspectiva **A'₁** de su proyección sobre el geometral (su "pie"). Ambas están en la **misma vertical**, porque la recta AA₁ es vertical (paralela al cuadro) y se proyecta vertical.

| Posición | Perspectiva |
|---|---|
| En el geometral | A' = A'₁, por debajo de la LH |
| A la altura del ojo | A' sobre la LH |
| Por encima del ojo | A' por encima de la LH |
| En el cuadro | Se ve en verdadera posición; la altura sobre LT es la real |
| En el plano neutro | Perspectiva en el infinito |
| Detrás del observador | Perspectiva "virtual", invertida (no se dibuja en la práctica) |

La altura aparente de un punto respecto a A'₁ disminuye al alejarse del cuadro, y todos los puntos muy lejanos del geometral se acercan a la LH.

### 5.6. La recta

Una recta queda determinada en perspectiva por dos puntos notables:
- **Traza (T)**: punto donde la recta corta al cuadro (está en verdadera posición).
- **Punto de fuga (F)**: perspectiva de su punto del infinito; es la intersección con el cuadro de la **paralela a la recta trazada por el punto de vista**.
La perspectiva de la recta es la recta **TF**. Consecuencia clave: **todas las rectas paralelas tienen el mismo punto de fuga.**

**Posiciones particulares.**
| Recta | Punto de fuga |
|---|---|
| Perpendicular al cuadro | **P** (punto principal) |
| Horizontal | Sobre la **LH** |
| Horizontal a 45° con el cuadro | **D** o **D'** (puntos de distancia) |
| Paralela al cuadro (frontal) | No tiene: se dibuja paralela a sí misma |
| Vertical | No tiene: se dibuja vertical |
| Inclinada contenida en un plano vertical | En la **vertical del punto de fuga de su proyección horizontal**: por encima de la LH si asciende al alejarse, por debajo si desciende |
| Paralela a la LT | Paralela a la LT |

**Distancia de un punto de fuga a P.** Si una horizontal forma un ángulo α con el cuadro, su punto de fuga está en la LH a la distancia **PF = d·cot α** de P. Para α = 45°, PF = d (punto de distancia). Para una inclinada que sube con pendiente β, su punto de fuga está por encima de la LH a la distancia (VF₁)·tan β de su fuga horizontal F₁.

> **Trampa típica:** decir que la perspectiva de una recta pasa por P "porque todas las rectas fugan en P". Solo fugan en P las **perpendiculares** al cuadro. Las horizontales oblicuas fugan en otros puntos de la LH.

### 5.7. El plano

Un plano se determina por su **traza** (intersección con el cuadro) y su **línea de fuga** (intersección con el cuadro del plano paralelo trazado por el punto de vista). Traza y línea de fuga son **paralelas**.

| Plano | Línea de fuga |
|---|---|
| Horizontal | La **LH** |
| Vertical | Una **vertical** |
| Perpendicular al cuadro | Pasa por **P** |
| Paralelo al cuadro | No tiene (se representa en verdadera forma, reducida) |
| Inclinado (tejado, rampa) | Una recta oblicua que corta la vertical del punto de fuga de sus horizontales |

**Pertenencia.** Una recta está en un plano si su traza está en la traza del plano y su punto de fuga en la línea de fuga del plano. **Intersección de planos**: la recta que une el punto común de sus trazas con el punto común de sus líneas de fuga (que es el punto de fuga de la intersección). **Planos paralelos**: misma línea de fuga.

> **Para el examen:** resume punto, recta y plano con una tabla de tres columnas (elemento / elemento "real" en el cuadro / elemento "del infinito"): punto-traza-fuga, recta-traza-punto de fuga, plano-traza-línea de fuga. Muestra estructura y dominio proyectivo.

### 5.8. Métodos perspectivos

**5.8.1. Método de trazas y fugas (directo).** Cada arista del objeto se dibuja uniendo su traza con su punto de fuga. Requiere conocer las trazas (a menudo, prolongando aristas hasta el cuadro) y los puntos de fuga (con el ángulo de cada dirección). Es la base de los demás.

**5.8.2. Método de los rayos visuales o "del arquitecto".** Parte de la planta del objeto, colocada sobre el geometral junto a la traza del cuadro, y del punto de estación V₁.
1. Dibujar la planta, la traza del cuadro (recta) y V₁ a la distancia d.
2. Puntos de fuga: por V₁, paralelas a las direcciones principales de la planta hasta cortar la traza del cuadro; se llevan esos puntos a la LH del dibujo.
3. Rayos visuales en planta: unir V₁ con cada vértice; sus cortes con la traza del cuadro dan la **posición horizontal** de cada vértice en la perspectiva.
4. Bajar esas posiciones al dibujo con verticales.
5. Alturas: solo se miden en verdadera magnitud **sobre el cuadro**. Si una arista toca el cuadro, sus alturas se llevan allí; si no, se prolonga una cara hasta el cuadro (**línea de alturas**) y se lleva la altura hacia la fuga correspondiente.
6. Unir los vértices con sus puntos de fuga y comprobar.
Es el método más usado en arquitectura y el más seguro para el práctico.

**5.8.3. Método de los puntos de distancia (perspectiva frontal)** (fig. 15).
1. Situar la LT, la LH, P y D (PD = d).
2. Llevar sobre la LT el lado frontal AB del cuadrado (verdadera magnitud) y unir A y B con P (perpendiculares al cuadro).
3. Unir A con D: es la diagonal a 45°; corta a BP en C.
4. Por C, paralela a la LT hasta AP: se obtiene el cuarto vértice.
5. Para situar un punto a una profundidad p sobre la recta AP: llevar p sobre la LT desde A **hacia el lado contrario a D** y unir esa marca con D; el corte con AP es el punto (la diagonal a 45° "convierte" anchura en profundidad).
Si D queda fuera del papel, se usan **puntos de distancia reducidos** (D/2, D/3): se lleva también la mitad o la tercera parte de la medida.

<svg xmlns="http://www.w3.org/2000/svg" width="340" height="274" viewBox="0 0 340 274">
  <line x1="10.0" y1="80.0" x2="330.0" y2="80.0" stroke="black" stroke-width="1"/>
  <line x1="10.0" y1="200.0" x2="330.0" y2="200.0" stroke="black" stroke-width="1.2"/>
  <text x="12" y="76" font-size="10" font-family="sans-serif">LH</text>
  <text x="300" y="214" font-size="10" font-family="sans-serif">LT</text>
  <line x1="120.0" y1="200.0" x2="170.0" y2="80.0" stroke="black" stroke-width="0.6" stroke-dasharray="4,2"/>
  <line x1="220.0" y1="200.0" x2="170.0" y2="80.0" stroke="black" stroke-width="0.6" stroke-dasharray="4,2"/>
  <line x1="120.0" y1="200.0" x2="320.0" y2="80.0" stroke="black" stroke-width="0.6" stroke-dasharray="4,2"/>
  <polygon points="120.0,200.0 220.0,200.0 200.0,152.0 140.0,152.0" fill="none" stroke="black" stroke-width="2"/>
  <line x1="145.0" y1="200.0" x2="155.0" y2="152.0" stroke="black" stroke-width="0.5"/>
  <line x1="170.0" y1="200.0" x2="170.0" y2="152.0" stroke="black" stroke-width="0.5"/>
  <line x1="195.0" y1="200.0" x2="185.0" y2="152.0" stroke="black" stroke-width="0.5"/>
  <line x1="127.1" y1="182.9" x2="212.9" y2="182.9" stroke="black" stroke-width="0.5"/>
  <line x1="132.5" y1="170.0" x2="207.5" y2="170.0" stroke="black" stroke-width="0.5"/>
  <line x1="136.7" y1="160.0" x2="203.3" y2="160.0" stroke="black" stroke-width="0.5"/>
  <circle cx="170.0" cy="80.0" r="2.5" fill="black"/>
  <circle cx="320.0" cy="80.0" r="2.5" fill="black"/>
  <text x="174" y="74" font-size="12" font-family="sans-serif">P</text>
  <text x="314" y="74" font-size="12" font-family="sans-serif">D</text>
  <text x="108" y="214" font-size="12" font-family="sans-serif">A</text>
  <text x="224" y="214" font-size="12" font-family="sans-serif">B</text>
  <text x="206" y="150" font-size="12" font-family="sans-serif">C</text>
  <text x="120" y="150" font-size="12" font-family="sans-serif">D1</text>
  <text x="8" y="234" font-size="11" font-family="sans-serif">Fig. 15. Perspectiva frontal de un cuadrado con un lado en</text>
  <text x="8" y="247" font-size="11" font-family="sans-serif">LT: las perpendiculares al cuadro fugan en P y la diagonal</text>
  <text x="8" y="260" font-size="11" font-family="sans-serif">en D; la diagonal da la profundidad y las filas de la</text>
  <text x="8" y="273" font-size="11" font-family="sans-serif">cuadrícula</text>
</svg>

**5.8.4. Método de los puntos métricos o de medida (perspectiva oblicua)** (fig. 16). Para cada dirección horizontal con fuga F existe un **punto métrico M** sobre la LH tal que **FM = FV** (la distancia real del punto de fuga al ojo).
1. Obtener M: con el punto de vista abatido **Vo** (en la vertical de P, a distancia d de la LH), arco de centro F y radio FVo hasta cortar la LH. M queda del lado de P.
2. Para llevar longitudes reales sobre una recta TF que parte de su traza T en la LT: medirlas sobre la LT a partir de T, **hacia el lado de F**.
3. Unir cada marca con M: los cortes con TF son los puntos buscados.
Justificación: el triángulo formado por T, el punto real y su marca en la LT es isósceles, y su base es paralela a la dirección VM. Comprobado numéricamente para la figura (cálculo propio).

<svg xmlns="http://www.w3.org/2000/svg" width="340" height="284" viewBox="0 0 340 284">
  <line x1="5.0" y1="60.0" x2="335.0" y2="60.0" stroke="black" stroke-width="1"/>
  <line x1="5.0" y1="200.0" x2="335.0" y2="200.0" stroke="black" stroke-width="1.2"/>
  <text x="5" y="56" font-size="10" font-family="sans-serif">LH</text>
  <text x="5" y="214" font-size="10" font-family="sans-serif">LT</text>
  <line x1="140.0" y1="200.0" x2="305.7" y2="60.0" stroke="black" stroke-width="1"/>
  <circle cx="305.7" cy="60.0" r="2.5" fill="black"/>
  <circle cx="79.0" cy="60.0" r="2.5" fill="black"/>
  <circle cx="120.0" cy="60.0" r="2" fill="black"/>
  <text x="302" y="54" font-size="12" font-family="sans-serif">F</text>
  <text x="75" y="54" font-size="12" font-family="sans-serif">M</text>
  <text x="122" y="54" font-size="12" font-family="sans-serif">P</text>
  <circle cx="120.0" cy="190.0" r="2" fill="black"/>
  <text x="98" y="194" font-size="12" font-family="sans-serif">Vo</text>
  <line x1="305.7" y1="60.0" x2="120.0" y2="190.0" stroke="black" stroke-width="0.5" stroke-dasharray="2,2"/>
  <path d="M 120.0 190.0 A 226.6 226.6 0 0 1 79.0 60.0" fill="none" stroke="black" stroke-width="0.5" stroke-dasharray="2,2"/>
  <line x1="79.0" y1="60.0" x2="180.0" y2="200.0" stroke="black" stroke-width="0.5" stroke-dasharray="4,2"/>
  <circle cx="180.0" cy="200.0" r="2" fill="black"/>
  <circle cx="164.9" cy="179.0" r="2.5" fill="black"/>
  <text x="174" y="214" font-size="10" font-family="sans-serif">40</text>
  <line x1="79.0" y1="60.0" x2="220.0" y2="200.0" stroke="black" stroke-width="0.5" stroke-dasharray="4,2"/>
  <circle cx="220.0" cy="200.0" r="2" fill="black"/>
  <circle cx="183.2" cy="163.5" r="2.5" fill="black"/>
  <text x="214" y="214" font-size="10" font-family="sans-serif">80</text>
  <line x1="140.0" y1="200.0" x2="183.2" y2="163.5" stroke="black" stroke-width="2.4"/>
  <text x="128" y="214" font-size="12" font-family="sans-serif">T</text>
  <text x="155" y="175" font-size="12" font-family="sans-serif">1</text>
  <text x="173" y="159" font-size="12" font-family="sans-serif">2</text>
  <text x="8" y="244" font-size="11" font-family="sans-serif">Fig. 16. Punto métrico M de las horizontales que fugan en F</text>
  <text x="8" y="257" font-size="11" font-family="sans-serif">(FM = FV, obtenido con el punto de vista abatido Vo): las</text>
  <text x="8" y="270" font-size="11" font-family="sans-serif">longitudes reales llevadas sobre LT desde T se trasladan a</text>
  <text x="8" y="283" font-size="11" font-family="sans-serif">la recta TF uniéndolas con M</text>
</svg>

**5.8.5. Método del abatimiento del geometral (homología).** Se abate el geometral sobre el cuadro alrededor de la LT y se usa la homología de eje LT, centro Vo (punto de vista abatido) y recta límite LH. Cada punto de la planta abatida se lleva a la perspectiva:
1. Recta que une el punto con Vo (rayo).
2. Recta auxiliar del punto (por ejemplo, perpendicular a la LT) hasta la LT, y de ahí a su fuga (P).
3. El corte de ambas es la perspectiva.
Permite dibujar cualquier figura plana del geometral, incluidas curvas, sin calcular fugas.

**5.8.6. Método de la cuadrícula.** Se construye en perspectiva una cuadrícula del geometral (con puntos de distancia o métricos) y se "pasa" la planta, también cuadriculada, casilla a casilla. Es la **construcción legítima** de Alberti y el método intuitivo para el aula y para el dibujo artístico. La misma idea con una cuadrícula vertical permite situar alturas.

**Comparación.**
| Método | Necesita | Ventaja | Inconveniente |
|---|---|---|---|
| Rayos visuales | Planta y punto de estación | Seguro, general | Ocupa mucho papel |
| Puntos de distancia | P y D | Rápido en frontal | Solo frontales y diagonales a 45° |
| Puntos métricos | F y M | Mide sobre la LT | Un M por dirección |
| Abatimiento (homología) | Vo | Curvas y figuras libres | Construcción densa |
| Cuadrícula | Cuadrícula en perspectiva | Intuitivo | Aproximado en detalles |

> **Trampa típica:** medir las alturas de un objeto alejado del cuadro directamente en el dibujo. Las alturas solo están en verdadera magnitud **en el plano del cuadro**; para el resto hay que llevarlas desde una línea de alturas hacia el punto de fuga.

### 5.9. Tipos de perspectiva y elección de los parámetros

**Según la posición del objeto respecto al cuadro:**
- **Frontal o paralela**: una familia de caras paralela al cuadro; las aristas de profundidad fugan en **P**. Un solo punto de fuga para las direcciones principales. Interiores, calles, escenografías (*Última Cena* de Leonardo, 1495-1498).
- **Oblicua o angular**: aristas verticales paralelas al cuadro y caras oblicuas; **dos puntos de fuga** en la LH. Exteriores de edificios, objetos.
- **De cuadro inclinado**: el cuadro no es vertical; **tres puntos de fuga** (las verticales también fugan). Vistas de pájaro (verticales fugan hacia abajo) o de rana (hacia arriba).

**Elección de los parámetros** (DTAAPD I, criterio 3.6: "la repercusión de la posición del punto de vista").
- **Altura del horizonte**: a la altura de los ojos (≈ 1,60-1,70 m) da una vista natural; baja, monumentaliza (vista de rana); alta, muestra la planta (vista de pájaro).
- **Distancia principal**: pequeña, perspectiva forzada y deformada en los bordes; grande, perspectiva suave, casi axonométrica.
- **Ángulo del objeto con el cuadro** en la oblicua: 30°/60° destaca una fachada; 45°/45° da simetría, a veces monótona.
- **Situación del punto principal**: centrado, composición estática; desplazado, más dinámica.

**Referentes**: la *Escuela de Atenas* de Rafael (1509-1511), perspectiva frontal con P entre Platón y Aristóteles; *Las Meninas* de Velázquez (1656), cuyo punto de fuga se sitúa en la puerta del fondo, junto a la figura de José Nieto; el cómic y el cine usan los tres tipos y los ángulos extremos con intención narrativa (DTAAPD I, criterio 3.7).

### 5.10. Aplicación didáctica

**Situación de aprendizaje (DT I, criterio 3.6; propuesta del propio Decreto 40/2022): "Rediseña tu aula".**
1. Toma de datos: planta del aula a escala con cinta métrica; altura del ojo de cada alumno.
2. Experimento de Brunelleschi y Alberti: dibujar sobre una ventana o sobre un acetato lo que se ve por un visor fijo; comprobar que las aristas paralelas convergen.
3. Perspectiva frontal del aula por puntos de distancia; perspectiva oblicua de una nueva distribución de mobiliario por el método del arquitecto.
4. Comparación con una fotografía tomada desde el mismo punto (relación entre distancia principal y focal de la cámara).
5. Presentación y votación de las propuestas (convivencia, aprovechamiento del espacio).
**Diversidad**: plantillas con LH y puntos de fuga; visores y acetatos; para quien avanza, cuadro inclinado y restitución de una fotografía. **Evaluación**: rúbrica con exactitud del método, coherencia de alturas y fugas, elección razonada de parámetros y presentación.

### 5.11. Conclusión

La perspectiva cónica es una proyección central con unos pocos elementos (cuadro, geometral, punto de vista) y una idea poderosa, el punto de fuga, que convierte el paralelismo del espacio en concurrencia en el dibujo. Sus métodos (rayos visuales, distancias, puntos métricos, homología, cuadrícula) son caminos distintos para lo mismo, y la elección del punto de vista es a la vez una decisión técnica y expresiva, como subraya el currículo.

**Bibliografía básica**
- Alberti, L. B. *De la pintura y otros escritos sobre arte*. Madrid: Tecnos.
- Panofsky, E. *La perspectiva como "forma simbólica"*. Barcelona: Tusquets.
- Kemp, M. *The Science of Art: Optical Themes in Western Art from Brunelleschi to Seurat*. New Haven: Yale University Press, 1990.
- Andersen, K. *The Geometry of an Art: The History of the Mathematical Theory of Perspective from Alberti to Monge*. Nueva York: Springer, 2007.
- Rodríguez de Abajo, F. J. y Revilla Blanco, A. *Tratado de perspectiva*. San Sebastián: Donostiarra.
- Izquierdo Asensi, F. *Geometría descriptiva*. Madrid: Paraninfo.

---

## 6. Tema 53. Perspectiva cónica. Intersecciones. Figuras planas y sólidos

### Índice
1. Introducción: justificación y relación con el currículo.
2. Recursos operativos: líneas de alturas, división y repetición en profundidad.
3. Intersecciones: recta con plano, plano con plano, recta con sólido.
4. Figuras planas en el geometral, en planos verticales y en planos inclinados.
5. La circunferencia en perspectiva: cónicas y método de los ocho puntos.
6. Sólidos: poliedros, cuerpos de revolución y la esfera.
7. Formas arquitectónicas: escaleras, cubiertas, arcos y reflejos.
8. Perspectiva de cuadro inclinado.
9. La perspectiva en el arte: de Uccello a Escher.
10. Aplicación didáctica, conclusión y bibliografía.

### 6.1. Introducción

Una vez conocidos los elementos del sistema cónico y sus métodos (tema 52), este tema los aplica a los problemas que aparecen al representar objetos reales: dónde corta una recta a un plano, cómo se dibuja una figura en un suelo, en una fachada o en un tejado, cómo se transforma una circunferencia, cómo se representan sólidos y espacios arquitectónicos. Es el tema más "práctico" del sistema y el que conecta directamente con la ilustración, la escenografía y el proyecto arquitectónico.

**Currículo de Castilla y León.**
- **Dibujo Técnico II** (Decreto 40/2022): "Perspectiva cónica. **Representación de sólidos y formas tridimensionales a partir de sus vistas**"; criterio **3.4**: "Recrear la realidad tridimensional mediante la representación de sólidos en perspectivas axonométrica y cónica".
- **Dibujo Técnico I**: "Sistema cónico [...]. Perspectiva frontal y oblicua"; criterio 3.6.
- **DTAAPD I**, criterio **3.6**: "Representar perspectivas cónicas de formas tridimensionales a partir de espacios del entorno o definidas por sus proyecciones ortogonales"; criterio 3.7 (ilustraciones y viñetas). **DTAAPD II**: "Aplicaciones de la perspectiva cónica, frontal, oblicua y de cuadro inclinado, al diseño de espacios y objetos. Representación de luces y sombras"; criterio **3.2** (espacios y escenografías).
- **EPVA 3.º ESO**, criterio 7.4 (espacios interiores y exteriores en cónica). **Dibujo Artístico II**: "La perspectiva cónica y el dibujo artístico. La elección del punto de vista".

> **Para el examen:** el decreto insiste en la perspectiva "**a partir de sus vistas**" (DT II) o "**definidas por sus proyecciones ortogonales**" (DTAAPD I). Dedica un apartado al paso de las vistas a la cónica por el método del arquitecto y relaciónalo con la segunda prueba (una unidad didáctica de perspectiva en 2.º de Bachillerato).

### 6.2. Recursos operativos

**Línea de alturas (escala de alturas).** En perspectiva las alturas solo se ven en verdadera magnitud **en el cuadro**. Procedimiento para levantar una altura z en un punto A'₁ del geometral:
1. Unir A'₁ con un punto de fuga cualquiera F de la LH y prolongar hasta la LT: punto T.
2. En T, levantar la vertical y llevar la altura real z (a la escala del dibujo): punto T'.
3. Unir T' con F.
4. La vertical por A'₁ corta a T'F en A', que está a la altura z.
Se puede usar una única línea de alturas para toda la escena con cualquier punto de la LH como fuga (todas las horizontales de una misma altura fugan en la LH).

> **Trampa típica:** llevar la altura de un objeto lejano medida "a ojo" sobre su vertical. La altura se reduce con la distancia; siempre hay que pasar por una línea de alturas en el cuadro.

**Regla del horizonte.** La LH corta a todos los objetos verticales apoyados en el geometral a la **altura del ojo**. Si el horizonte está a 1,60 m, toda persona de 1,60 m de pie en el suelo tiene los ojos sobre la LH, esté cerca o lejos. Es la comprobación más rápida de coherencia de escala en ilustración.

**División de un segmento en profundidad.** La razón simple no se conserva. Para dividir en partes iguales un segmento horizontal A'B' que fuga en F:
1. Trazar por A' una paralela a la LT (recta frontal, que sí conserva medidas).
2. Llevar en ella n partes iguales arbitrarias y unir la última con B' hasta cortar la LH en un punto auxiliar F'.
3. Unir F' con cada división: los cortes con A'B' dividen el segmento en n partes iguales en el espacio.
Justificación: las rectas auxiliares son paralelas en el espacio (fugan en el mismo F'), y se aplica Tales.

**Repetición de intervalos iguales (método de la diagonal)** (fig. 19). Dados dos postes iguales consecutivos (1 y 2) a lo largo de una recta que fuga en F:
1. Unir los puntos medios de los postes con F (recta de media altura).
2. Unir la cabeza del poste 1 con el punto medio del poste 2 y prolongar hasta la recta del suelo: es el pie del poste 3.
3. Repetir. Los intervalos resultantes son iguales en el espacio (comprobado numéricamente en la figura: las inversas de las distancias a F crecen en progresión aritmética).
Sirve para columnatas, ventanas, baldosas, traviesas de una vía.

<svg xmlns="http://www.w3.org/2000/svg" width="340" height="274" viewBox="0 0 340 274">
  <line x1="5.0" y1="70.0" x2="335.0" y2="70.0" stroke="black" stroke-width="1"/>
  <text x="8" y="66" font-size="10" font-family="sans-serif">LH</text>
  <line x1="40.0" y1="200.0" x2="320.0" y2="70.0" stroke="black" stroke-width="0.5" stroke-dasharray="4,2"/>
  <line x1="40.0" y1="90.0" x2="320.0" y2="70.0" stroke="black" stroke-width="0.5" stroke-dasharray="4,2"/>
  <circle cx="320.0" cy="70.0" r="2.5" fill="black"/>
  <text x="316" y="64" font-size="12" font-family="sans-serif">F</text>
  <line x1="40.0" y1="145.0" x2="320.0" y2="70.0" stroke="black" stroke-width="0.5" stroke-dasharray="2,2"/>
  <line x1="40.0" y1="90.0" x2="152.0" y2="148.0" stroke="black" stroke-width="0.5" stroke-dasharray="3,2"/>
  <line x1="110.0" y1="85.0" x2="180.0" y2="135.0" stroke="black" stroke-width="0.5" stroke-dasharray="3,2"/>
  <line x1="152.0" y1="82.0" x2="200.0" y2="125.7" stroke="black" stroke-width="0.5" stroke-dasharray="3,2"/>
  <line x1="180.0" y1="80.0" x2="215.0" y2="118.8" stroke="black" stroke-width="0.5" stroke-dasharray="3,2"/>
  <line x1="40.0" y1="200.0" x2="40.0" y2="90.0" stroke="black" stroke-width="2.2"/>
  <line x1="110.0" y1="167.5" x2="110.0" y2="85.0" stroke="black" stroke-width="2.2"/>
  <line x1="152.0" y1="148.0" x2="152.0" y2="82.0" stroke="black" stroke-width="2.2"/>
  <line x1="180.0" y1="135.0" x2="180.0" y2="80.0" stroke="black" stroke-width="2.2"/>
  <line x1="200.0" y1="125.7" x2="200.0" y2="78.6" stroke="black" stroke-width="2.2"/>
  <line x1="215.0" y1="118.8" x2="215.0" y2="77.5" stroke="black" stroke-width="2.2"/>
  <text x="36" y="214" font-size="12" font-family="sans-serif">1</text>
  <text x="106" y="182" font-size="12" font-family="sans-serif">2</text>
  <text x="8" y="234" font-size="11" font-family="sans-serif">Fig. 19. Repetición de intervalos iguales en profundidad:</text>
  <text x="8" y="247" font-size="11" font-family="sans-serif">la recta que une la cabeza de un poste con el punto medio</text>
  <text x="8" y="260" font-size="11" font-family="sans-serif">del siguiente corta la recta del suelo en el pie del</text>
  <text x="8" y="273" font-size="11" font-family="sans-serif">tercero</text>
</svg>

**Centro de un rectángulo en perspectiva.** Es el cruce de sus diagonales en perspectiva (la incidencia sí se conserva). Para dividir una fachada en dos mitades, se trazan sus diagonales y por su corte la vertical.

### 6.3. Intersecciones

En perspectiva, como en cualquier sistema, las intersecciones se resuelven con **planos auxiliares**. La diferencia es que cada elemento se representa por su traza y su fuga (rectas) o su traza y su línea de fuga (planos).

**Construcción 1. Intersección de dos planos.** Si α y β se dan por traza y línea de fuga:
1. Punto común de sus trazas: T (traza de la intersección).
2. Punto común de sus líneas de fuga: F (fuga de la intersección).
3. La recta TF es la intersección.
Caso frecuente: dos faldones de un tejado; la limatesa (intersección) fuga en el corte de sus líneas de fuga.

**Construcción 2. Intersección de una recta r con un plano α.**
1. Por r se hace pasar un plano auxiliar β: su traza pasa por la traza de r y su línea de fuga por la fuga de r (la elección más cómoda es el plano vertical que contiene a r: su traza es vertical y su línea de fuga es la vertical por la fuga de la proyección horizontal de r).
2. Se halla la intersección i de α y β (construcción 1).
3. El punto común de r e i es la intersección buscada.

**Construcción 3. Recta con un sólido.** Se usa un plano auxiliar que contenga a la recta (normalmente vertical, por su proyección sobre el geometral r'₁): se halla la sección del sólido por ese plano y se cortan sus lados con la recta. Puntos de entrada y salida; visibilidad.

**Sección de un prisma o una pirámide por un plano.** Arista a arista (construcción 2), o bien usando que la sección y la base son homológicas (pirámide) o afines (prisma) en el espacio; en perspectiva se conserva la incidencia, así que se comprueba que los lados de la sección y los de la base se cortan sobre la recta común del plano secante con el plano de la base.

**Intersección de sólidos (penetraciones).** Planos auxiliares que corten a ambos sólidos según figuras sencillas (rectas o circunferencias); los puntos comunes de esas secciones son puntos de la línea de intersección. Ejemplo arquitectónico: la intersección de dos bóvedas de cañón (arista de una bóveda de arista).

### 6.4. Figuras planas

**En el geometral.** Cuatro caminos (tema 52): rayos visuales desde la planta; puntos de distancia (frontal); puntos métricos (oblicua); abatimiento del geometral con la homología (eje LT, centro Vo, recta límite LH). Para polígonos regulares conviene inscribirlos en su cuadrado o rectángulo envolvente, dibujar este en perspectiva y llevar los vértices por coordenadas o por diagonales.

**En planos verticales (fachadas).** Un plano vertical tiene por línea de fuga una vertical que pasa por la fuga de sus horizontales. Se puede abatir sobre el cuadro, o más sencillo: la fachada se dibuja con sus horizontales hacia su punto de fuga y sus verticales verticales, llevando alturas con la línea de alturas y anchuras con el punto métrico de su dirección horizontal.

**En planos frontales (paralelos al cuadro).** Las figuras se ven **semejantes** a la real, reducidas en la razón d/(d + p), donde p es su distancia al cuadro. Una circunferencia frontal se ve como circunferencia.

**En planos inclinados (rampas, faldones, tapas abiertas).** Su línea de fuga es una recta oblicua. Procedimiento: las horizontales del plano fugan en un punto F de la LH; las rectas de máxima pendiente fugan en un punto F' de la vertical de la fuga de su proyección horizontal (por encima de la LH si suben al alejarse; tema 52). La línea de fuga del plano es FF'. Las figuras se construyen con esas dos familias de rectas.

> **Para el examen:** al hablar de planos inclinados, cita el caso del **tejado a dos aguas en perspectiva oblicua**: los dos faldones tienen fugas de máxima pendiente en la misma vertical, una por encima y otra por debajo de la LH, simétricas si las pendientes son iguales. Es un ejercicio clásico y un buen ejemplo didáctico.

### 6.5. La circunferencia en perspectiva

**Qué curva resulta.** La perspectiva de una circunferencia es una **cónica**, porque el cono de rayos visuales que pasa por ella es un cono de base circular cortado por el plano del cuadro:
| Relación de la circunferencia con el plano neutro (el paralelo al cuadro por el ojo) | Perspectiva |
|---|---|
| Totalmente delante del plano neutro (caso normal) | **Elipse** (circunferencia si es paralela al cuadro) |
| Tangente al plano neutro | **Parábola** |
| Cortada por el plano neutro | **Hipérbola** |
En la práctica de la ilustración solo aparecen elipses.

**Construcción 4. Circunferencia horizontal por ocho puntos** (fig. 18).
1. Dibujar en perspectiva el cuadrado circunscrito (por puntos de distancia o métricos) y sus diagonales y medianas. El corte de las diagonales es la perspectiva O' del centro.
2. Las medianas cortan a los lados en cuatro puntos de tangencia.
3. Sobre el lado frontal (o sobre la LT), marcar los puntos a ±r·√2/2 ≈ ±0,707·r del punto medio (semicircunferencia auxiliar o triángulo rectángulo isósceles) y llevarlos en profundidad hacia el punto de fuga correspondiente.
4. Esas rectas cortan a las diagonales en otros cuatro puntos.
5. Trazar la elipse por los ocho puntos, tangente a los lados en los puntos medios.

<svg xmlns="http://www.w3.org/2000/svg" width="340" height="294" viewBox="0 0 340 294">
  <line x1="5.0" y1="60.0" x2="335.0" y2="60.0" stroke="black" stroke-width="1"/>
  <line x1="5.0" y1="180.0" x2="335.0" y2="180.0" stroke="black" stroke-width="1.2"/>
  <text x="8" y="56" font-size="10" font-family="sans-serif">LH</text>
  <text x="8" y="194" font-size="10" font-family="sans-serif">LT</text>
  <circle cx="170.0" cy="60.0" r="2" fill="black"/>
  <text x="174" y="54" font-size="12" font-family="sans-serif">P</text>
  <polygon points="101.1,174.8 238.9,174.8 208.6,124.4 131.4,124.4" fill="none" stroke="black" stroke-width="1.2"/>
  <line x1="101.1" y1="174.8" x2="208.6" y2="124.4" stroke="black" stroke-width="0.5" stroke-dasharray="3,2"/>
  <line x1="238.9" y1="174.8" x2="131.4" y2="124.4" stroke="black" stroke-width="0.5" stroke-dasharray="3,2"/>
  <line x1="170.0" y1="174.8" x2="170.0" y2="124.4" stroke="black" stroke-width="0.5" stroke-dasharray="8,3,2,3"/>
  <line x1="120.5" y1="142.5" x2="219.5" y2="142.5" stroke="black" stroke-width="0.5" stroke-dasharray="8,3,2,3"/>
  <line x1="121.3" y1="174.8" x2="142.7" y2="124.4" stroke="black" stroke-width="0.5" stroke-dasharray="3,2"/>
  <line x1="218.7" y1="174.8" x2="197.3" y2="124.4" stroke="black" stroke-width="0.5" stroke-dasharray="3,2"/>
  <polyline points="219.5,142.5 219.0,141.7 218.4,140.9 217.8,140.1 217.2,139.4 216.5,138.7 215.7,137.9 215.0,137.2 214.2,136.6 213.3,135.9 212.4,135.3 211.5,134.6 210.6,134.0 209.6,133.4 208.6,132.9 207.6,132.3 206.5,131.8 205.5,131.3 204.4,130.8 203.2,130.3 202.1,129.9 201.0,129.4 199.8,129.0 198.6,128.6 197.4,128.2 196.2,127.9 194.9,127.5 193.7,127.2 192.4,126.9 191.2,126.6 189.9,126.3 188.6,126.1 187.3,125.9 186.0,125.6 184.7,125.4 183.4,125.3 182.1,125.1 180.7,124.9 179.4,124.8 178.1,124.7 176.7,124.6 175.4,124.5 174.0,124.5 172.7,124.4 171.3,124.4 170.0,124.4 168.7,124.4 167.3,124.4 166.0,124.5 164.6,124.5 163.3,124.6 161.9,124.7 160.6,124.8 159.3,124.9 157.9,125.1 156.6,125.3 155.3,125.4 154.0,125.6 152.7,125.9 151.4,126.1 150.1,126.3 148.8,126.6 147.6,126.9 146.3,127.2 145.1,127.5 143.8,127.9 142.6,128.2 141.4,128.6 140.2,129.0 139.0,129.4 137.9,129.9 136.8,130.3 135.6,130.8 134.5,131.3 133.5,131.8 132.4,132.3 131.4,132.9 130.4,133.4 129.4,134.0 128.5,134.6 127.6,135.3 126.7,135.9 125.8,136.6 125.0,137.2 124.3,137.9 123.5,138.7 122.8,139.4 122.2,140.1 121.6,140.9 121.0,141.7 120.5,142.5 120.0,143.3 119.6,144.2 119.3,145.0 119.0,145.9 118.7,146.7 118.6,147.6 118.5,148.5 118.4,149.4 118.4,150.4 118.5,151.3 118.7,152.2 118.9,153.2 119.3,154.1 119.6,155.1 120.1,156.0 120.7,156.9 121.3,157.9 122.0,158.8 122.8,159.8 123.7,160.7 124.7,161.6 125.7,162.5 126.9,163.4 128.1,164.3 129.4,165.2 130.8,166.0 132.3,166.8 133.9,167.6 135.6,168.3 137.3,169.1 139.1,169.8 141.0,170.4 142.9,171.0 144.9,171.6 147.0,172.1 149.1,172.6 151.3,173.1 153.5,173.5 155.8,173.8 158.1,174.1 160.5,174.3 162.8,174.5 165.2,174.7 167.6,174.8 170.0,174.8 172.4,174.8 174.8,174.7 177.2,174.5 179.5,174.3 181.9,174.1 184.2,173.8 186.5,173.5 188.7,173.1 190.9,172.6 193.0,172.1 195.1,171.6 197.1,171.0 199.0,170.4 200.9,169.8 202.7,169.1 204.4,168.3 206.1,167.6 207.7,166.8 209.2,166.0 210.6,165.2 211.9,164.3 213.1,163.4 214.3,162.5 215.3,161.6 216.3,160.7 217.2,159.8 218.0,158.8 218.7,157.9 219.3,156.9 219.9,156.0 220.4,155.1 220.7,154.1 221.1,153.2 221.3,152.2 221.5,151.3 221.6,150.4 221.6,149.4 221.5,148.5 221.4,147.6 221.3,146.7 221.0,145.9 220.7,145.0 220.4,144.2 220.0,143.3 219.5,142.5" fill="none" stroke="black" stroke-width="2"/>
  <circle cx="219.5" cy="142.5" r="2.4" fill="black"/>
  <circle cx="199.2" cy="128.8" r="2.4" fill="black"/>
  <circle cx="170.0" cy="124.4" r="2.4" fill="black"/>
  <circle cx="140.8" cy="128.8" r="2.4" fill="black"/>
  <circle cx="120.5" cy="142.5" r="2.4" fill="black"/>
  <circle cx="126.3" cy="163.0" r="2.4" fill="black"/>
  <circle cx="170.0" cy="174.8" r="2.4" fill="black"/>
  <circle cx="213.7" cy="163.0" r="2.4" fill="black"/>
  <circle cx="170.0" cy="142.5" r="3" fill="black"/>
  <text x="176" y="138" font-size="12" font-family="sans-serif">O'</text>
  <line x1="50.0" y1="149.6" x2="290.0" y2="149.6" stroke="black" stroke-width="0.6" stroke-dasharray="1,2"/>
  <text x="262" y="146" font-size="9" font-family="sans-serif">centro de la elipse</text>
  <text x="8" y="254" font-size="11" font-family="sans-serif">Fig. 18. Circunferencia horizontal en perspectiva frontal</text>
  <text x="8" y="267" font-size="11" font-family="sans-serif">por ocho puntos: O', perspectiva del centro, no coincide</text>
  <text x="8" y="280" font-size="11" font-family="sans-serif">con el centro de la elipse (más cerca del observador)</text>
</svg>

> **Trampa típica:** creer que la perspectiva del centro de la circunferencia es el centro de la elipse. **No lo es**: la perspectiva del centro (O') queda **más lejos del observador** que el centro geométrico de la elipse, porque la mitad cercana de la circunferencia se ve mayor que la lejana. Tampoco el eje mayor de la elipse es la perspectiva de un diámetro.

**Circunferencias en planos verticales** (arcos, ruedas, ventanas circulares): mismo método con el cuadrado circunscrito en la fachada. **Circunferencias en el plano del cuadro o paralelas a él**: circunferencias (con compás).

### 6.6. Sólidos

**Procedimiento general a partir de las vistas (método del arquitecto, tema 52).**
1. Situar la planta respecto a la traza del cuadro (ángulo de las caras principales: frontal u oblicua, criterio 3.6 de DTAAPD I) y el punto de estación V₁ dentro de un cono visual de unos 60°.
2. Hallar los puntos de fuga de las direcciones horizontales principales.
3. Rayos visuales desde V₁ a los vértices de la planta; posiciones horizontales en el cuadro.
4. Alturas con la línea de alturas (o con la arista que toca el cuadro).
5. Unir vértices y resolver la visibilidad.

**Construcción 5. Cubo en perspectiva oblicua con una arista vertical en el cuadro** (fig. 17).
1. Arista vertical en el cuadro: su pie T en la LT y su altura real (es verdadera magnitud).
2. Unir T y el extremo superior con F₁ y con F₂ (caras a 30° y 60° con el cuadro: PF₁ = d·cot 30°, PF₂ = d·cot 60°).
3. Anchuras con los puntos métricos M₁ y M₂ (o por rayos visuales desde la planta).
4. Aristas verticales por los vértices obtenidos; cerrar la cara superior hacia los puntos de fuga.
5. Comprobación: las aristas paralelas concurren en su punto de fuga (en la figura, verificado por cálculo de colinealidad).

<svg xmlns="http://www.w3.org/2000/svg" width="560" height="254" viewBox="0 0 560 254">
  <line x1="5.0" y1="40.0" x2="555.0" y2="40.0" stroke="black" stroke-width="1"/>
  <line x1="5.0" y1="182.5" x2="555.0" y2="182.5" stroke="black" stroke-width="1.2"/>
  <text x="8" y="36" font-size="10" font-family="sans-serif">LH</text>
  <text x="8" y="196" font-size="10" font-family="sans-serif">LT</text>
  <line x1="155.0" y1="182.5" x2="429.8" y2="40.0" stroke="black" stroke-width="0.4" stroke-dasharray="3,3"/>
  <line x1="155.0" y1="182.5" x2="83.4" y2="40.0" stroke="black" stroke-width="0.4" stroke-dasharray="3,3"/>
  <line x1="155.0" y1="111.2" x2="429.8" y2="40.0" stroke="black" stroke-width="0.4" stroke-dasharray="3,3"/>
  <line x1="155.0" y1="111.2" x2="83.4" y2="40.0" stroke="black" stroke-width="0.4" stroke-dasharray="3,3"/>
  <line x1="207.7" y1="155.2" x2="83.4" y2="40.0" stroke="black" stroke-width="0.4" stroke-dasharray="3,3"/>
  <line x1="134.1" y1="141.0" x2="429.8" y2="40.0" stroke="black" stroke-width="0.4" stroke-dasharray="3,3"/>
  <line x1="155.0" y1="182.5" x2="207.7" y2="155.2" stroke="black" stroke-width="2"/>
  <line x1="155.0" y1="182.5" x2="134.1" y2="141.0" stroke="black" stroke-width="2"/>
  <line x1="155.0" y1="182.5" x2="155.0" y2="111.2" stroke="black" stroke-width="2"/>
  <line x1="207.7" y1="155.2" x2="207.7" y2="97.6" stroke="black" stroke-width="2"/>
  <line x1="134.1" y1="141.0" x2="134.1" y2="90.5" stroke="black" stroke-width="2"/>
  <line x1="155.0" y1="111.2" x2="207.7" y2="97.6" stroke="black" stroke-width="2"/>
  <line x1="155.0" y1="111.2" x2="134.1" y2="90.5" stroke="black" stroke-width="2"/>
  <line x1="207.7" y1="97.6" x2="176.7" y2="83.2" stroke="black" stroke-width="2"/>
  <line x1="134.1" y1="90.5" x2="176.7" y2="83.2" stroke="black" stroke-width="2"/>
  <line x1="207.7" y1="155.2" x2="176.7" y2="126.4" stroke="black" stroke-width="0.8" stroke-dasharray="4,3"/>
  <line x1="134.1" y1="141.0" x2="176.7" y2="126.4" stroke="black" stroke-width="0.8" stroke-dasharray="4,3"/>
  <line x1="176.7" y1="126.4" x2="176.7" y2="83.2" stroke="black" stroke-width="0.8" stroke-dasharray="4,3"/>
  <circle cx="429.8" cy="40.0" r="2.5" fill="black"/>
  <circle cx="83.4" cy="40.0" r="2.5" fill="black"/>
  <circle cx="170.0" cy="40.0" r="2" fill="black"/>
  <text x="422" y="34" font-size="12" font-family="sans-serif">F1</text>
  <text x="75" y="34" font-size="12" font-family="sans-serif">F2</text>
  <text x="172" y="34" font-size="12" font-family="sans-serif">P</text>
  <text x="151" y="196" font-size="12" font-family="sans-serif">T</text>
  <text x="8" y="214" font-size="11" font-family="sans-serif">Fig. 17. Perspectiva oblicua de un cubo con una arista vertical en el cuadro (en ella, altura</text>
  <text x="8" y="227" font-size="11" font-family="sans-serif">real): aristas horizontales hacia F1 y F2 (ángulos de 30° y 60° con el cuadro), las verticales se</text>
  <text x="8" y="240" font-size="11" font-family="sans-serif">mantienen verticales</text>
</svg>

**Pirámide**: base por cualquiera de los métodos; vértice sobre la vertical de la perspectiva del centro de la base (cruce de diagonales), con su altura llevada desde la línea de alturas.

**Cilindro de eje vertical**: dos elipses (bases) construidas por ocho puntos con sus cuadrados circunscritos, y las generatrices de contorno, verticales y tangentes a ambas elipses. Ojo: las generatrices de contorno no pasan por los extremos del "diámetro horizontal" de la circunferencia real.

**Cono**: base y tangentes desde el vértice a la elipse.

**Esfera**: su contorno aparente es la intersección del cono visual tangente con el cuadro, en general una **elipse** alargada hacia fuera del punto principal; solo es una circunferencia si el centro de la esfera está en el rayo principal VP. Es la causa de la deformación de las columnas y esferas en los bordes de una perspectiva con distancia corta.

### 6.7. Formas arquitectónicas

- **Escaleras**: los peldaños se construyen con la línea de pendiente (recta inclinada que une las aristas de los peldaños), que fuga en la vertical del punto de fuga de su proyección horizontal; las huellas son horizontales y las tabicas verticales.
- **Cubiertas**: faldones (planos inclinados), limatesas y limahoyas (intersecciones de planos), aleros.
- **Arcos y bóvedas**: arcos de medio punto como semicircunferencias en planos verticales (ocho puntos o cuadrícula); bóvedas de cañón como cilindros.
- **Reflejos en el agua o en un suelo pulido**: el reflejo de un punto A está en la vertical de A, a la misma distancia **por debajo** del plano reflectante que A por encima (simetría respecto al plano horizontal). En perspectiva, se mide desde el pie de A en el plano del agua, y el reflejo fuga en los mismos puntos que el objeto. **En un espejo vertical**, simetría respecto al plano del espejo: se usan diagonales para llevar la profundidad simétrica.
- **Sombras**: con L, L₁ o F, F₁ (tema 51).

### 6.8. Perspectiva de cuadro inclinado

Si el cuadro no es vertical (el observador mira hacia arriba o hacia abajo), las verticales dejan de ser paralelas al cuadro y fugan en un **tercer punto de fuga** (por debajo de la LH en la vista de pájaro, por encima en la de rana). Los tres puntos de fuga de tres direcciones perpendiculares forman un **triángulo acutángulo** cuyo **ortocentro es el punto principal** P: la misma propiedad que el triángulo de trazas de la axonometría ortogonal (tema 48), lo que muestra el parentesco entre ambos sistemas (la axonometría es el caso límite de la cónica con el ojo en el infinito).

> **Para el examen:** esta relación entre el triángulo de fugas de la cónica de cuadro inclinado y el triángulo de trazas de la axonometría es un "puente" entre temas que el tribunal aprecia como dominio global de la geometría descriptiva.

### 6.9. La perspectiva en el arte

- **Paolo Uccello**, estudios de un cáliz y del *mazzocchio* (h. 1450), sólidos de revolución construidos punto a punto; según Vasari, Uccello estaba obsesionado con la "dolce prospettiva".
- **Piero della Francesca**, *Flagelación de Cristo* (h. 1455-1460, fecha discutida): arquitectura en perspectiva construida con rigor matemático y pavimento en cuadrícula.
- **Alberto Durero**, grabados del *Underweysung der Messung* (1525), como el dibujante del laúd con el hilo como rayo visual.
- **Hans Vredeman de Vries**, *Perspective* (1604-1605), repertorio de arquitecturas para pintores.
- **Andrea Pozzo**, techo de San Ignacio en Roma (1685-1694), *quadratura* calculada para un punto de vista marcado en el suelo; tratado *Perspectiva pictorum et architectorum* (1693-1700).
- **M. C. Escher**, *Relatividad* (1953) y *Arriba y abajo* (1947), juegos con varios sistemas de fugas; **David Hockney**, fotocollages como *Pearblossom Hwy.* (1986), que cuestionan el punto de vista único.

### 6.10. Aplicación didáctica

**Situación de aprendizaje (DTAAPD II, criterio 3.2; DT II, criterio 3.4): "Una calle de mi ciudad".**
1. Fotografía de una calle o plaza del entorno (por ejemplo, una plaza porticada castellana) y búsqueda de la LH y los puntos de fuga sobre la foto (restitución intuitiva).
2. A partir de un plano sencillo de la plaza (planta y alzado de una fachada), perspectiva frontal y oblicua por el método del arquitecto.
3. Repetición de arcos o soportales con el método de la diagonal; arcos de medio punto por ocho puntos.
4. Reflejos en el pavimento mojado y sombras con el sol de tarde (tema 51).
5. Versión artística: viñeta de cómic con un punto de vista expresivo (picado o contrapicado, cuadro inclinado; DTAAPD I, criterio 3.7).
**Diversidad**: plantillas con puntos de fuga y cuadrículas; trabajo por parejas; para quien avanza, cuadro inclinado y circunferencias en planos inclinados. **Evaluación**: rúbrica con exactitud de fugas y alturas, coherencia de escala (regla del horizonte), calidad del trazado y creatividad en la viñeta.

### 6.11. Conclusión

La perspectiva cónica permite representar cualquier forma con la apariencia que tendría para un observador, siempre que se respeten unos principios: alturas desde el cuadro, divisiones con rectas auxiliares, circunferencias como cónicas construidas por puntos, intersecciones con planos auxiliares. Dominarla da al profesorado de Dibujo una herramienta que une el rigor geométrico con la tradición pictórica y con los lenguajes actuales de la ilustración, el cómic y el diseño de espacios.

**Bibliografía básica**
- Rodríguez de Abajo, F. J. y Revilla Blanco, A. *Tratado de perspectiva*. San Sebastián: Donostiarra.
- Izquierdo Asensi, F. *Geometría descriptiva*. Madrid: Paraninfo.
- Kemp, M. *The Science of Art*. New Haven: Yale University Press, 1990.
- Field, J. V. *The Invention of Infinity: Mathematics and Art in the Renaissance*. Oxford: Oxford University Press, 1997.
- Durero, A. *De la medida*. Madrid: Akal, 2000.
- Ching, F. D. K. *Manual de dibujo arquitectónico*. Barcelona: Gustavo Gili.

---

## 7. Para recordar

1. **Axonometría ortogonal**: los ejes son las **alturas** del triángulo de trazas y O' es su **ortocentro**; el triángulo es siempre acutángulo y los ángulos entre ejes, obtusos.
2. **Coeficientes**: c = cos del ángulo del eje con el cuadro; en la ortogonal, **cₓ² + c_y² + c_z² = 2**. Isométrica: c = √(2/3) ≈ **0,816**, ejes a 120°.
3. **Dimétrica normalizada** (ISO 5456-3): ejes a ≈ 7° y 42° con la horizontal, proporciones 1 : 1 : ½ (la mitad en el eje de 42°).
4. **Medida dibujada = medida real × escala × coeficiente**. Dibujo isométrico (sin coeficiente) = perspectiva isométrica ampliada 1,225 veces.
5. **Escala isométrica**: recta a 45° (real) y a 30° (isométrica), con proyección vertical entre ellas.
6. **Óvalo isométrico**: centros en los dos vértices de 120° y en los cortes de sus rectas a los puntos medios opuestos con la diagonal mayor; solo vale en el rombo isométrico.
7. **Punto en axonometría**: proyección directa P' + proyección secundaria P'₁ en la misma paralela a O'Z. Sin la secundaria no hay reversibilidad.
8. **Intersecciones** en axonometría: planos → unir los cortes de las trazas homónimas; recta-plano → plano proyectante vertical por la recta (su traza horizontal es r'₁).
9. **Esfera**: contorno circular en axonometría **ortogonal**; elíptico en la **oblicua** y, en general, en la **cónica**.
10. **Caballera**: cara frontal en verdadera magnitud; φ y c independientes; c = cot β (β = ángulo de los rayos con el cuadro). **Militar**: planta en verdadera magnitud, verticales verticales. **Pohlke** (1853): cualquier terna de ejes y coeficientes es válida en la oblicua.
11. **Circunferencia en caballera** (plano no frontal): elipse por **ocho puntos** (0,707·r); las medianas del paralelogramo son **diámetros conjugados**; ejes por **Rytz**.
12. **Sombras**: sombra de un punto = intersección del rayo con la superficie; primero separatriz, después arrojada (sombra de la separatriz). Luz paralela → proyección cilíndrica; foco puntual → central.
13. **Diédrico, luz convencional**: proyecciones del rayo a 45°; si c > a, sombra en el PV desplazada a la derecha y abajo la medida a; si a > c, en el PH.
14. **Cónica con sol**: L (fuga de los rayos) y L₁ (en la LH). Sol de frente → L sobre la LH, sombras hacia el observador; sol detrás → L bajo la LH; sol lateral → rayos paralelos, sombras paralelas a la LT.
15. **Sistema cónico**: perpendiculares al cuadro → P; horizontales a 45° → D; horizontales → LH; paralelas al cuadro → sin fuga. Plano: traza ∥ línea de fuga.
16. **Punto métrico**: FM = FV (con Vo, punto de vista abatido); las longitudes se llevan sobre la LT desde la traza hacia el lado de F.
17. **Alturas** en cónica: solo en verdadera magnitud en el cuadro → línea de alturas. La LH corta a todas las figuras de pie a la altura del ojo.
18. **Circunferencia en cónica**: cónica (elipse en la práctica); la perspectiva del centro **no** es el centro de la elipse.
19. **Cuadro inclinado**: tres fugas; P es el ortocentro del triángulo de fugas, como O' en el triángulo de trazas de la axonometría.
