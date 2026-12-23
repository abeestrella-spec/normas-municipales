# Ejercicios prácticos de geometría descriptiva (módulo DDESCR, temas 40-47 y 54)

Cinco problemas del tipo "problemas del temario" de la **primera prueba, parte práctica**, de Secundaria Dibujo en Castilla y León. En las últimas convocatorias el tribunal propuso poliedros regulares en diédrico: tetraedro definido por la mínima distancia entre aristas opuestas (2024), hexaedro circunscrito a una esfera (2024, turno 5), octaedro definido por una arista y una recta (2026) y hexaedro con una arista paralela al segundo bisector (2026) (enunciados según el resumen de los tribunales, no verificado contra el PDF). Material: útiles de dibujo técnico y calculadora no programable; sin color en los resultados (criterios 2026, no verificado).

**Criterios de corrección comunes** (ponderación 2026 de la parte práctica, no verificada): presentación 5 %, claridad y coherencia 15 %, técnicas 20 %, resultado correcto 60 %. Reglas: dejar visibles las construcciones auxiliares en línea fina, nombrar todos los puntos (A', A''...), resolver la **visibilidad** (vistas continuas, ocultas a trazos) y rotular la solución.

Coordenadas en milímetros con la notación de los exámenes: P(x, y, z) = (abscisa, alejamiento, cota); origen O(0, 0, 0) en la LT. Todos los resultados numéricos se han comprobado por cálculo analítico para la autocorrección (medir con ± 1 mm).

---

## Ejercicio 1. Tetraedro regular dada la mínima distancia entre aristas opuestas (temas 42 y 45)

**Enunciado.** Represente en diédrico el tetraedro regular ABCD del que se sabe: la mínima distancia entre las aristas opuestas AB y CD es el segmento MN, vertical, de 42,43 mm; M(0, 40, 10) es el punto medio de AB y N, de CD; la arista AB es frontal (paralela a la LT). Resuelva la visibilidad. Dibuje además la sección producida por el plano horizontal que pasa por el punto medio de MN y dé su forma y medida.

**Solución paso a paso.**
1. **Arista**: en el tetraedro regular, la distancia entre aristas opuestas es a·√2/2, luego a = 42,43 · √2 ≈ **60 mm**.
2. **Propiedad clave**: dos aristas opuestas de un tetraedro regular son **perpendiculares** y su perpendicular común pasa por sus puntos medios. Como MN es vertical, AB y CD son horizontales y perpendiculares entre sí en planta.
3. **N**: N(0, 40, 52,43) (cota 10 + 42,43).
4. **AB**, frontal, centrada en M: A(−30, 40, 10) y B(30, 40, 10).
5. **CD**, horizontal y perpendicular en planta a AB, es decir, **de punta**, centrada en N: C(0, 10, 52,43) y D(0, 70, 52,43).
6. **Planta**: A'B' horizontal de 60 mm y C'D' perpendicular a la LT de 60 mm, que se cortan en su punto medio (M' ≡ N'). Las seis aristas forman un **cuadrado** A'C'B'D' de lado 42,43 mm con sus dos diagonales.
7. **Alzado**: A''(−30; 10), B''(30; 10) y C'' ≡ D''(0; 52,43) (CD es de punta: se proyecta como un punto). El alzado es el triángulo isósceles A''B''C''.
8. **Visibilidad.** Planta: CD es la arista más alta y se ve; AB queda debajo de las caras ACD y BCD: **a trazos**. Alzado: todas las aristas coinciden con el contorno o quedan superpuestas (AC con AD y BC con BD): todas vistas.
9. **Comprobación**: AC = √(30² + 30² + 42,43²) = √3600 = 60 mm.
10. **Sección** por el plano horizontal de cota 31,21 (punto medio de MN): es paralelo a AB y CD y equidista de ellas, luego corta a las cuatro aristas AC, AD, BC y BD en sus puntos medios: **cuadrado de lado a/2 = 30 mm**, en verdadera magnitud en planta (el plano es horizontal), con los lados paralelos a A'B' y C'D'. Vértices en planta: (−15, 25), (−15, 55), (15, 55), (15, 25) (abscisa, alejamiento).

**Errores frecuentes.** Tomar la arista igual a MN; colocar CD paralela a AB; olvidar que CD de punta se ve como un punto en alzado; dibujar AB continua en planta.

**Criterios.** Cálculo o construcción razonada de la arista (20 %); posición correcta de las aristas opuestas (30 %); proyecciones y visibilidad (35 %); sección (15 %).

---

## Ejercicio 2. Pirámide cortada por un plano de canto: sección, VM y desarrollo del tronco (temas 43 y 46)

**Enunciado.** Una pirámide recta de base cuadrada ABCD de 80 mm de lado, apoyada en el PH, tiene el centro de la base en O(0, 60, 0), los lados AB y CD paralelos a la LT (AB delante) y altura 120 mm. Se corta por un plano de canto α cuya traza vertical pasa por los puntos (−60; 70) y (80; 0) del alzado (abscisa; cota) —es decir, baja hacia la derecha con pendiente 1/2 y corta a la LT en x = 80—. Halle: (a) las proyecciones de la sección; (b) su verdadera magnitud; (c) el desarrollo del tronco de pirámide comprendido entre la base y el plano.

**Solución paso a paso.**
(a)
1. Dibujar la pirámide: planta, cuadrado de vértices A(−40, 100), B(40, 100), C(40, 20), D(−40, 20) (abscisa, alejamiento) y V' en O'; alzado, triángulo de base 80 sobre la LT y vértice V''(0; 120).
2. Trazar α₂ por (−60; 70) y (80; 0) y α₁ perpendicular a la LT por x = 80.
3. Puntos de corte en alzado: con V''A'' ≡ V''D'', punto 1'' ≡ 4'' de abscisa −22,86 y cota 51,43; con V''B'' ≡ V''C'', punto 2'' ≡ 3'' de abscisa 32,0 y cota 24,0.
4. Referir a planta sobre las aristas: 1'(−22,86; 82,86), 4'(−22,86; 37,14), 2'(32,0; 92,0), 3'(32,0; 28,0).
5. Unir: **trapecio isósceles** 1'2'3'4' en planta. Comprobación por homología (centro V', eje α₁): A'B' y 1'2' se cortan sobre α₁, en el punto (80; 100); D'C' y 4'3', en (80; 20).

(b) **VM** por abatimiento del plano de canto sobre el PH (o cambio de plano con LT₁ paralela a α₂): trapecio isósceles de bases 1-4 = **45,7 mm** y 2-3 = **64,0 mm** (de punta, ya en VM en planta), altura igual a la longitud de 1''2'' = **61,3 mm**, lados iguales 1-2 = 3-4 = **62,0 mm**.

(c) **Desarrollo.**
1. VM de la arista lateral: giro de VA alrededor del eje vertical por V hasta hacerla frontal: **132,7 mm** (= √(120² + 56,57²)).
2. Con centro V y radio 132,7, arco; llevar cuatro cuerdas de 80 mm: ángulo en el vértice de cada cara 35,1°, total 140,4°.
3. Distancias en VM desde V a los puntos de la sección (llevando cada punto horizontalmente a la arista girada): V-1 = V-4 = **75,8 mm**; V-2 = V-3 = **106,1 mm**.
4. Marcar esos puntos sobre las aristas del desarrollo (orden A, B, C, D, A) y unir con **rectas** (transformada poligonal).
5. Añadir la base (cuadrado de 80 mm) y la sección en VM (b) unidas por un lado cada una.

**Errores frecuentes.** Medir V-1 sobre la proyección de la arista (no está en VM); unir la transformada con curva; olvidar la base o la tapa.

**Criterios.** Sección (25 %); VM (25 %); VM de aristas y desarrollo lateral (30 %); tapa, base y presentación (20 %).

---

## Ejercicio 3. Cono recto: sección elíptica, desarrollo y transformada (tema 44)

**Enunciado.** Un cono de revolución tiene la base en el PH, centro de la base O(0, 50, 0), radio 30 mm y altura 40 mm. Se corta por un plano de canto que pasa por el punto del eje de cota 20 y forma 30° con el PH, subiendo hacia la derecha. (a) Razone el tipo de sección. (b) Dibuje la sección y su VM. (c) Dibuje el desarrollo de la superficie lateral del tronco inferior con la transformada de la sección.

**Solución paso a paso.**
(a) Semiángulo del cono: arctan(30/40) = 36,87°. Ángulo del plano con el eje: 90° − 30° = 60° > 36,87°: el plano corta a todas las generatrices → **elipse**.
(b)
1. En alzado, α₂ corta a las generatrices de contorno en P(10,47; 26,04) (derecha) y Q(−26,46; 4,73) (izquierda) (abscisa; cota): son los extremos del **eje mayor**, de longitud **42,6 mm**.
2. Punto medio de PQ: abscisa −7,99, cota 15,39. Paralelo por él: radio 30 · (1 − 15,39/40) = 18,46. **Semieje menor** = √(18,46² − 7,99²) = 16,64 → eje menor **33,3 mm** (de punta: en VM en planta).
3. Puntos intermedios con 12 generatrices (cada 30°), refiriendo los cortes de α₂ a planta.
4. VM: abatimiento sobre el PH o cambio de plano con LT₁ ∥ α₂: elipse de ejes **42,6 × 33,3 mm**.
(c)
1. Generatriz g = √(30² + 40²) = **50 mm**; ángulo del sector **θ = 360 · 30/50 = 216°**.
2. Dividir el sector en 12 partes (18° cada una), numerando las generatrices desde la de contorno derecha (0) hasta la 11.
3. Distancias en VM desde V hasta la sección (llevando cada punto horizontalmente a la generatriz de contorno):
| Generatriz | 0 | 1 y 11 | 2 y 10 | 3 y 9 | 4 y 8 | 5 y 7 | 6 |
|---|---|---|---|---|---|---|---|
| V-punto (mm) | 17,4 | 18,2 | 20,5 | 25,0 | 31,9 | 40,0 | 44,1 |
4. Llevar las distancias sobre las generatrices del sector y unir con **curva continua**: la transformada es simétrica respecto a la generatriz 6 (opuesta al punto más alto).
5. El tronco inferior es la parte del sector comprendida entre la transformada y el arco de radio 50.

**Errores frecuentes.** Medir las distancias sobre las proyecciones de las generatrices (no están en VM); tomar el punto medio de PQ en planta como centro sin hallar el eje menor con el paralelo; trazar un óvalo en lugar de una elipse.

**Criterios.** Razonamiento del tipo de cónica (10 %); sección y ejes (30 %); VM (20 %); desarrollo y transformada (40 %).

---

## Ejercicio 4. Cubierta de planta en L (tema 54)

**Enunciado.** Una vivienda tiene planta en L con vértices (en metros) (0, 0), (24, 0), (24, 8), (8, 8), (8, 20) y (0, 20). Todos los aleros están a cota 6,00 y todos los faldones tienen pendiente del 40 %. Escala 1:200. (a) Resuelva la cubierta indicando limatesas, limahoyas y cumbreras. (b) Dé la cota de las cumbreras. (c) Halle la VM de una limatesa y la superficie real de la cubierta.

**Solución paso a paso.**
(a)
1. Bisectrices a 45° en las cinco esquinas convexas (limatesas) y en la esquina entrante (8, 8) (limahoya).
2. La limatesa de (0, 0) y la limahoya de (8, 8) se encuentran en (4, 4).
3. Ala horizontal: cumbrera de (4, 4) a (20, 4); las limatesas de (24, 0) y (24, 8) concurren en (20, 4).
4. Ala vertical: cumbrera de (4, 4) a (4, 16); las limatesas de (0, 20) y (8, 20) concurren en (4, 16).
5. Comprobación: 6 aleros → **6 faldones**: cuatro trapecios (los aleros largos y los dos que llegan a la esquina entrante) y dos triángulos (los testeros de 8 m).
(b) Media anchura del ala: 4 m. Cota de cumbrera = 6,00 + 4 · 0,40 = **7,60 m**.
(c)
1. Limatesa de (0, 0) a (4, 4): proyección 4√2 = 5,66 m; desnivel 1,60 m; **VM = √(5,66² + 1,60²) ≈ 5,88 m**; ángulo con la horizontal ≈ 15,8°.
2. Superficie en planta: 24 · 8 + 8 · 12 = 288 m². Todos los faldones tienen la misma inclinación α (tan α = 0,40, cos α = 0,9285): **superficie real = 288 / 0,9285 ≈ 310,2 m²**.

**Errores frecuentes.** Olvidar la limahoya de la esquina entrante; prolongar la cumbrera de un ala hasta el alero de la otra; calcular la cota de cumbrera con la anchura total en lugar de la media.

**Criterios.** Limas y cumbreras correctas (50 %); cotas (20 %); VM y superficie (20 %); rotulación y escala (10 %).

---

## Ejercicio 5. Esfera cortada por un plano de canto (tema 47)

**Enunciado.** Una esfera de centro O(0, 70, 70) y radio 50 mm se corta por un plano de canto que forma 45° con el PH y dista 25 mm del centro; el plano sube hacia la derecha y el pie de la perpendicular desde O queda por debajo y a la derecha del centro. (a) Determine el centro y el radio de la sección. (b) Dibuje su proyección horizontal con la visibilidad. (c) Dibuje la VM.

**Solución paso a paso.**
(a)
1. En alzado, trazar desde O'' la perpendicular a α₂: su pie es C'', centro de la sección, a 25 mm de O''. Coordenadas: C(17,68; 70; 52,32).
2. Radio ρ = √(50² − 25²) = **43,30 mm**. En alzado, la sección es el segmento de α₂ de longitud 2ρ = 86,6 mm, centrado en C''.
(b)
1. En planta, la sección se proyecta como **elipse** de centro C' (17,68; 70).
2. **Eje mayor** = diámetro de punta, en VM: 2 · 43,30 = **86,6 mm**, perpendicular a la LT.
3. **Eje menor** = proyección del diámetro frontal: 2 · 43,30 · cos 45° = **61,2 mm**, paralelo a la LT.
4. Puntos del ecuador: α₂ corta a la proyección del ecuador (cota 70) en la abscisa 35,36; en planta, la elipse es **tangente** a la circunferencia de contorno en los puntos (35,36; 70 ± 35,36).
5. Visibilidad (esfera completa): se ve el arco de elipse por encima del ecuador (abscisas mayores que 35,36); el resto, a trazos.
(c) VM: circunferencia de radio 43,30 mm (abatir solo el centro C y trazarla).

**Errores frecuentes.** Tomar como radio de la sección la mitad de su proyección en planta; no hacer tangente la elipse al contorno en el ecuador; dibujar la elipse por puntos sin hallar sus ejes.

**Criterios.** Centro y radio (30 %); ejes de la elipse (30 %); tangencia y visibilidad (25 %); VM (15 %).
