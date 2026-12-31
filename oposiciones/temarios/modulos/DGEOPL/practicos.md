# Ejercicios prácticos de geometría plana y proyectiva (módulo DGEOPL, temas 33, 34, 35, 37, 38 y 39)

Cinco problemas del tipo "problemas del temario" de la **primera prueba, parte práctica**, de Secundaria Dibujo en Castilla y León. En 2026 el tribunal propuso, por ejemplo, un triángulo homólogo con centro, eje, recta límite y un par de puntos, y un cuadrado equivalente a la figura afín de una circunferencia (resumen de enunciados no verificado contra el PDF). Material: útiles de dibujo técnico y calculadora no programable; sin color en los resultados (criterios 2026, no verificado).

**Criterios de corrección comunes** (ponderación 2026 de la parte práctica, no verificada): presentación 5 %, claridad y coherencia 15 %, técnicas 20 %, resultado correcto 60 %. Regla de oro: **dejar visibles, en línea fina, las construcciones auxiliares** y marcar centros y puntos de tangencia (criterio 2.3 de Dibujo Técnico I, Decreto 40/2022).

Coordenadas en milímetros, con origen O(0,0), eje x a la derecha y eje y hacia arriba. Los resultados numéricos se han comprobado por cálculo analítico para que sirvan de autocorrección (medir sobre el dibujo con ± 1 mm).

---

## Ejercicio 1. Triángulo con arco capaz (temas 33 y 34)

**Enunciado.** Construya un triángulo ABC del que se conocen el lado a = BC = 60 mm, el ángulo opuesto A = 45° y la altura sobre BC, hₐ = 40 mm. Indique el número de soluciones y razónelo.

**Solución paso a paso.**
1. Dibujar BC = 60 mm horizontal: B(0,0), C(60,0).
2. **Arco capaz de BC bajo 45°**: mediatriz de BC (x = 30); en B, recta que forma 45° con BC hacia abajo; perpendicular a ella por B; su corte con la mediatriz es el centro O' = (30, 30). Radio = O'B = 30√2 ≈ **42,4 mm** (comprobación: R = a / (2 sen A) = 60 / (2 · 0,707) = 42,4).
3. Trazar el arco por encima de BC (centro O', radio 42,4). Su punto más alto está a 30 + 42,4 = **72,4 mm** de BC.
4. **Lugar de la altura**: paralela a BC a 40 mm (y = 40).
5. Como 40 < 72,4, la paralela corta al arco en **dos puntos**: A₁ y A₂, simétricos respecto a la mediatriz. x = 30 ± √(42,4² − 10²) = 30 ± 41,2 → A₁(−11,2 ; 40) y A₂(71,2 ; 40).
6. Los dos triángulos son iguales (simétricos): **una solución** distinta en forma, dos posiciones.
7. Comprobación: medir el ángulo en A₁ con el transportador (45°).

**Criterios.** Arco capaz correcto y justificado (40 %); lugar de la altura (15 %); intersección y número de soluciones razonado (30 %); limpieza y rotulación (15 %).

---

## Ejercicio 2. Pentágono dado el lado, estrellado y equivalencia (tema 34)

**Enunciado.** (a) Construya el pentágono regular de lado AB = 50 mm por un método exacto. (b) Trace el pentágono estrellado {5/2} inscrito en él. (c) Construya un cuadrado equivalente a un rectángulo de 50 × 80,9 mm (lado × diagonal del pentágono).

**Solución paso a paso.**
(a)
1. AB = 50 mm horizontal: A(0,0), B(50,0).
2. Perpendicular en B: BQ = 50 → Q(50,50).
3. Punto medio M de AB: M(25,0). Arco de centro M y radio MQ = √(25² + 50²) ≈ 55,9 que corta la prolongación de AB en P(80,9 ; 0).
4. **AP = 80,9 mm = diagonal** (50 · φ).
5. Con centros en A y B y radio 80,9: vértice D (en la mediatriz, x = 25; altura ≈ 77,0 mm).
6. Con centros en B y D y radio 50: vértice C; con centros en A y D y radio 50: vértice E.
7. Comprobación: ángulos interiores de 108°.
(b) Unir los vértices de dos en dos: A-C, C-E, E-B, B-D, D-A. Cada diagonal queda dividida por las otras en razón áurea.
(c) Lado del cuadrado = media proporcional √(50 · 80,9) ≈ **63,6 mm**: llevar 50 y 80,9 seguidos sobre una recta (130,9 mm), semicircunferencia sobre el total, perpendicular en el punto de unión: su altura es el lado. Comprobación: 63,6² ≈ 4045 mm² = 50 · 80,9.

**Errores frecuentes.** Usar el método general aproximado (no es exacto); confundir el segmento áureo (30,9) con la diagonal (80,9); tomar la media aritmética (65,45) en (c).

**Criterios.** Construcción exacta del pentágono (45 %); estrellado (15 %); media proporcional (30 %); presentación (10 %).

---

## Ejercicio 3. Homología: triángulo homólogo y rectas límite (tema 37)

**Enunciado.** Una homología tiene por eje la recta y = 0, por centro O(0,80) y transforma A(−20,40) en A'(−30,20). (a) Halle los homólogos de B(20,50) y C(10,30). (b) Determine las rectas límite RL y RL'. (c) Razone qué cónica es la figura homóloga de la circunferencia de centro (0,100) y radio 20.

**Solución paso a paso.**
(a) Para B:
1. Unir A con B y prolongar hasta el eje: punto doble M₁.
2. Unir M₁ con A'.
3. Unir O con B; su corte con M₁A' es **B' ≈ (34,3 ; 28,6)**.
Para C, igual con la recta AC (que corta al eje en otro punto doble M₂): **C' ≈ (13,3 ; 13,3)**.
Comprobaciones: O, B, B' alineados; las rectas BC y B'C' se cortan en el eje.
(b)
1. Por A, una recta r cualquiera (no paralela al eje); corta al eje en E. Su homóloga es r' = EA'.
2. Por O, paralela a r: corta a r' en un punto de RL'.
3. **RL'**: paralela al eje por ese punto → **y = −40**.
4. **RL**: por la propiedad de distancias (distancia de O a RL = distancia del eje a RL' = 40) → **y = 120**.
(c) La circunferencia de centro (0,100) y radio 20 llega hasta y = 120: es **tangente a RL** → su homóloga es una **parábola**.

**Errores frecuentes.** Unir B con A' en lugar de pasar por el punto del eje; situar RL' en el lado equivocado; confundir qué recta límite decide la cónica (la de la figura original, RL).

**Criterios.** Construcción de B' y C' con puntos dobles visibles (40 %); rectas límite y propiedad de distancias (30 %); razonamiento de la cónica (20 %); limpieza (10 %).

---

## Ejercicio 4. Tangencias: caso PPR por potencia y enlace (tema 38)

**Enunciado.** Dados los puntos A(20,40) y B(40,20) y la recta r: y = 0, (a) trace las circunferencias que pasan por A y B y son tangentes a r, aplicando la potencia; (b) enlace la circunferencia menor con la recta x = 0 mediante un arco de radio 10 mm, exterior a la circunferencia.

**Solución paso a paso.**
(a)
1. Prolongar AB hasta r: **P(60,0)**.
2. PA = 56,6 mm; PB = 28,3 mm. Segmento de tangente PT = √(PA · PB) = √1600 = **40 mm** (construcción: media proporcional, o tangente desde P a una circunferencia auxiliar cualquiera que pase por A y B).
3. Llevar 40 mm sobre r a ambos lados de P: **T₁(20,0)** y **T₂(100,0)**.
4. Mediatriz de AB (recta y = x).
5. Perpendicular a r por T₁ (x = 20): corta a la mediatriz en **O₁(20,20)**, radio **20 mm**.
6. Perpendicular por T₂ (x = 100): **O₂(100,100)**, radio **100 mm**.
7. Comprobar que ambas pasan por A y B.
(b)
1. Lugar de centros a 10 mm de la recta x = 0, del lado de la circunferencia: x = 10.
2. Lugar de centros de arcos de radio 10 tangentes exteriormente a la circunferencia O₁ (r = 20): circunferencia concéntrica de radio 20 + 10 = 30.
3. Intersección: (10 − 20)² + (y − 20)² = 900 → y = 20 ± 28,3 → centros **(10 ; 48,3)** y **(10 ; −8,3)**; se elige el que pide el dibujo (por ejemplo, el superior).
4. Puntos de enlace: pie de la perpendicular desde el centro a x = 0 → (0 ; 48,3); y el punto de la recta que une O₁ con el centro, a 20 mm de O₁.

**Errores frecuentes.** Tomar PT como media aritmética; olvidar la segunda solución; en el enlace, usar 20 − 10 (eso daría tangencia interior).

**Criterios.** Uso explícito de la potencia (30 %); puntos de tangencia y centros marcados (30 %); enlace con su centro y puntos de enlace (25 %); limpieza (15 %).

---

## Ejercicio 5. Óvalo frente a elipse con los mismos ejes (temas 39 y 37)

**Enunciado.** Con eje mayor AB = 100 mm y eje menor CD = 60 mm (centro en el origen), (a) construya el óvalo; (b) halle los focos de la elipse de iguales ejes y trace la elipse por afinidad con al menos 12 puntos; (c) superponga ambas curvas y explique la diferencia; (d) trace la tangente a la elipse en el punto de abscisa x = 30 (parte superior).

**Solución paso a paso.**
(a) Óvalo dados los ejes:
1. Con centro en O y radio OA = 50, arco que corta la prolongación de OC en E(0,50).
2. Con centro en C(0,30) y radio CE = 20, arco que corta el segmento AC en F ≈ (−17,1 ; 19,7).
3. Mediatriz de AF: corta al eje mayor en **O₁ ≈ (−27,7 ; 0)** y a la prolongación del menor en **O₂ ≈ (0 ; −46,1)**.
4. Simétricos: O₃ ≈ (27,7 ; 0) y O₄ ≈ (0 ; 46,1).
5. Radios: arcos pequeños **r ≈ 22,3 mm**; arcos grandes **R ≈ 76,1 mm**. Comprobación: O₂O₁ ≈ 53,8 = R − r (enlace correcto).
6. Puntos de enlace en las prolongaciones de O₂O₁, O₂O₃, O₄O₁ y O₄O₃.
(b) Focos: arco de centro C y radio a = 50 sobre el eje mayor: c = √(50² − 30²) = **40** → F(−40,0), F'(40,0). Elipse por afinidad: circunferencias de radios 50 y 30; para cada radio auxiliar (cada 30°), vertical por el corte con la mayor y horizontal por el corte con la menor; unir los puntos.
(c) Ambas curvas pasan por A, B, C y D, pero el óvalo es algo más "lleno" en los cuadrantes y tiene curvatura constante por tramos (con saltos en los puntos de enlace); la elipse cambia de curvatura de forma continua. Por eso en perspectiva la circunferencia debe dibujarse como elipse, y el óvalo es solo una aproximación (óvalo isométrico).
(d) Punto de la elipse con x = 30: y = 30 · √(1 − 30²/50²) = **24**. P(30,24). Radios vectores: PF y PF'. Tangente = **bisectriz exterior** del ángulo FPF'. (Comprobación analítica: pendiente = −(b²·x)/(a²·y) = −(900·30)/(2500·24) = −0,45.)

**Criterios.** Óvalo con centros y puntos de enlace (30 %); focos y elipse por afinidad (30 %); explicación conceptual óvalo/elipse (15 %); tangente (15 %); presentación (10 %).
