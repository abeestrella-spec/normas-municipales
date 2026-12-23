## 1. Tema 40. Fundamentos y finalidades de la geometría descriptiva

### Índice
1. Introducción: justificación y relación con el currículo de Castilla y León.
2. Concepto y objeto de la geometría descriptiva.
3. Origen y evolución histórica: de la traza de cantería a Monge y a la geometría digital.
4. Fundamentos: la proyección y sus elementos. Proyección central y cilíndrica.
5. Propiedades que conserva la proyección (invariantes).
6. Condición de reversibilidad y clasificación de los sistemas de representación.
7. Finalidades de la geometría descriptiva: representar, resolver y comunicar.
8. Normalización y relación con otras disciplinas.
9. Aplicación didáctica.
10. Conclusión y bibliografía.

### 1.1. Introducción

La geometría descriptiva es la parte de la geometría que estudia cómo **representar sobre un plano las formas del espacio** de modo que, a partir del dibujo, se pueda **reconstruir con exactitud** el objeto y **resolver gráficamente** los problemas métricos y de posición que plantea (distancias, ángulos, intersecciones, verdaderas magnitudes, sombras). Es la base común de todos los sistemas de representación: diédrico, de planos acotados, axonométrico, caballera y cónico. Por eso este tema funciona como "puerta" de todo el bloque (temas 41 a 54): fija el vocabulario (proyección, traza, verdadera magnitud, abatimiento), explica por qué funcionan los sistemas y para qué sirven.

Para una profesora de Dibujo es además un tema con fuerte carga cultural: une la cantería medieval, la perspectiva renacentista, la ingeniería militar de la Ilustración y el modelado digital actual. Permite justificar ante el alumnado que el dibujo técnico no es una colección de recetas, sino **un lenguaje gráfico universal** con una lógica propia.

**Currículo de Castilla y León (LOMLOE).**
- **EPVA, 3.º ESO** (Decreto 39/2022): saber básico "Formas tridimensionales en el plano. Las proyecciones. Los sistemas de representación" y criterio 7.4: "Establecer las relaciones entre los diferentes tipos de proyección y los sistemas de representación seleccionando el más adecuado para la propuesta formulada".
- **Dibujo Técnico I** (Decreto 40/2022), bloque B *Geometría proyectiva*: "Fundamentos de la geometría proyectiva. Tipos de proyección" y "Sistemas de representación y el dibujo técnico. Ámbitos de aplicación". **Competencia específica 3**: "Desarrollar la visión espacial, utilizando la geometría descriptiva en proyectos sencillos, considerando la importancia del dibujo en arquitectura e ingenierías para resolver problemas e interpretar y recrear gráficamente la realidad tridimensional sobre la superficie del plano". Criterio 3.1: relacionar los fundamentos y características de los sistemas de representación con sus aplicaciones, "seleccionando el sistema adecuado al objetivo previsto, identificando las ventajas e inconvenientes".
- **Dibujo Técnico II**, criterio 3.1: "Valorar la importancia del dibujo a mano alzada, para desarrollar la 'visión espacial'".
- **Dibujo Técnico Aplicado a las Artes Plásticas y al Diseño I**, bloque B: "Proyección y tipos de proyecciones. Finalidad de los distintos sistemas de representación" y "Ventajas e inconvenientes. Criterios de selección"; bloque A: "La representación del espacio en el arte. Estudios sobre los sistemas de representación y la perspectiva a lo largo de la historia del arte".

> **Para el examen:** abre el tema citando la competencia específica 3 de Dibujo Técnico I: su texto ("los sistemas de representación derivados de la geometría descriptiva son necesarios en todos los procesos constructivos... determinar, a partir de su representación, sus verdaderas magnitudes, formas y relaciones espaciales") es casi una definición de las finalidades de la descriptiva. Es actualización curricular literal y el tribunal lo valora.

### 1.2. Concepto y objeto

**Definición.** La geometría descriptiva es la ciencia que, mediante **proyecciones**, establece una correspondencia biunívoca entre los elementos del espacio (puntos, rectas, planos, superficies, cuerpos) y sus representaciones en el plano del dibujo, y que desarrolla **métodos gráficos** para operar sobre esas representaciones como si se operase en el espacio.

Su objeto tiene dos caras inseparables:
1. **Representar**: pasar del espacio (tres dimensiones) al plano (dos dimensiones) sin perder información.
2. **Restituir y operar**: volver del plano al espacio, deduciendo de la representación todas las propiedades métricas (longitudes, ángulos, áreas) y de posición (pertenencia, paralelismo, perpendicularidad, intersección).

**Relación con otras geometrías.**
- Con la **geometría proyectiva** (tema 37) comparte fundamentos: la proyección y la sección, los elementos impropios, la homología y la afinidad. La proyectiva estudia las propiedades que no cambian al proyectar; la descriptiva las usa para dibujar.
- Con la **geometría métrica** del espacio comparte los teoremas (perpendicularidad, distancias, poliedros).
- Con la **geometría analítica** comparte el objeto, pero no el método: lo que la analítica resuelve con coordenadas y ecuaciones, la descriptiva lo resuelve con construcciones. Hoy el CAD hace lo segundo apoyado en lo primero.

### 1.3. Origen y evolución histórica

**Antigüedad.** Los dibujos de planta y alzado existen desde muy pronto (plantas en tablillas mesopotámicas; trazados de obra egipcios). **Vitruvio**, en *De architectura* (s. I a. C.), distingue tres formas de representar un edificio: *ichnographia* (planta), *orthographia* (alzado) y *scaenographia* (vista en perspectiva). Es la primera formulación escrita de la idea de varias vistas complementarias.

**Edad Media: la traza de cantería.** Los maestros de obra góticos resolvían en montea (dibujo a tamaño real sobre el suelo o el muro) las piezas de las bóvedas, arcos y escaleras. El cuaderno de **Villard de Honnecourt** (h. 1220-1240) conserva dibujos de plantas y alzados y trazas para canteros. Es una geometría descriptiva "práctica", sin teoría escrita, transmitida en los talleres.

**Renacimiento.**
- **Piero della Francesca**, *De prospectiva pingendi* (h. 1470-1480): construye perspectivas a partir de planta y alzado previos, es decir, usa la doble proyección ortogonal como paso intermedio.
- **Alberto Durero**, *Underweysung der Messung* (1525): representa cuerpos y cabezas mediante proyecciones coordinadas (planta y alzado relacionados) y dibuja por primera vez **desarrollos** de poliedros.
- **Philibert de l'Orme**, *Le premier tome de l'architecture* (1567): primera exposición impresa de la estereotomía (corte de piedras), con la célebre trompa del castillo de Anet.
- En España, la tradición de la **cantería** produce tratados manuscritos de alto nivel: el *Libro de trazas de cortes de piedras* atribuido a **Alonso de Vandelvira** (finales del s. XVI) y los *Cerramientos y trazas de montea* de **Ginés Martínez de Aranda** (h. 1600). En Castilla y León, el *Compendio de architectura y simetría de los templos* de **Simón García** (1681-1683) recoge escritos atribuidos a **Rodrigo Gil de Hontañón**, maestro de la catedral nueva de Salamanca y de la de Segovia.

**Siglo XVII.** **Girard Desargues** (1591-1661) publica en 1639 su *Brouillon project* sobre las cónicas como proyecciones de la circunferencia, raíz de la geometría proyectiva, y escribe también sobre perspectiva y corte de piedras. Introduce los elementos impropios (el punto del infinito de una recta), sin los cuales no se entiende que la proyección cilíndrica sea un caso particular de la central.

**Siglo XVIII y la sistematización de Monge.** **Amédée-François Frézier** publica *La théorie et la pratique de la coupe des pierres et des bois* (1737-1739), que ya usa proyecciones sobre dos planos de forma sistemática. Pero quien convierte el conjunto en una ciencia es **Gaspard Monge** (1746-1818). En la Escuela de Ingenieros Militares de **Mézières** resolvió, con un método gráfico, el problema del **desenfilado** de fortificaciones (proteger el interior de un fuerte de las visuales del enemigo), que hasta entonces exigía largos cálculos. Su método fue considerado secreto militar durante años. En 1795 lo enseñó en la Escuela Normal de París y sus lecciones se publicaron como **_Géométrie descriptive_ (1799)**. Monge fue también uno de los fundadores de la **Escuela Politécnica** (1794), donde la descriptiva se convirtió en materia básica de la formación de ingenieros.

**Siglo XIX.** Discípulos de Monge desarrollan la disciplina: **J.-V. Poncelet** (*Traité des propriétés projectives des figures*, 1822) funda la geometría proyectiva moderna; **Théodore Olivier** difunde el método de los **cambios de plano** (atribución habitual en los manuales; fecha precisa no verificada); **Karl Pohlke** (1853) enuncia el teorema fundamental de la axonometría; **Wilhelm Fiedler** (*Die darstellende Geometrie*, 1871) une descriptiva y proyectiva. En España, la descriptiva entra en la formación técnica con las escuelas de ingenieros: la de Caminos se crea en 1802 a iniciativa de **Agustín de Betancourt**, formado en París.

**Siglo XX y XXI.** El **sistema de planos acotados** se generaliza en topografía, obras públicas y cubiertas. La normalización (ISO, UNE) fija las vistas y los métodos de proyección. Desde los años sesenta el **dibujo asistido por ordenador** (Ivan Sutherland, *Sketchpad*, 1963) y hoy el modelado 3D y BIM automatizan proyecciones, secciones y desarrollos. La descriptiva no desaparece: es la **lógica** que hay detrás del software y la que permite interpretar críticamente sus resultados.

> **Para el examen:** fechas que conviene escribir sin dudar: Vitruvio (s. I a. C.), Durero 1525, Desargues 1639, Monge *Géométrie descriptive* 1799 (lecciones de 1795), Escuela Politécnica 1794, Poncelet 1822. Añadir un ejemplo de Castilla y León (Rodrigo Gil de Hontañón y la cantería de Salamanca) da contexto y "conexión con el entorno".

### 1.4. Fundamentos: la proyección

**Elementos de toda proyección.**
- **Centro de proyección** (V): punto desde el que parten los rayos proyectantes. Puede ser propio (a distancia finita) o impropio (en el infinito, es decir, una dirección).
- **Plano de proyección** o plano del cuadro (π): superficie sobre la que se obtiene la imagen.
- **Rayo proyectante**: recta que une el centro con el punto del espacio.
- **Proyección de un punto** A: intersección A' del rayo proyectante VA con π.
- **Proyección de una figura**: conjunto de las proyecciones de sus puntos.

**Tipos de proyección.**

| Tipo | Centro | Rayos | Sistemas que la usan |
|---|---|---|---|
| **Central o cónica** | Propio | Concurrentes en V | Perspectiva cónica (frontal, oblicua, de cuadro inclinado) |
| **Cilíndrica ortogonal** | Impropio | Paralelos y perpendiculares a π | Diédrico, planos acotados, axonometrías ortogonales (isométrica, dimétrica, trimétrica) |
| **Cilíndrica oblicua** | Impropio | Paralelos y oblicuos a π | Perspectiva caballera, axonometrías oblicuas (militar) |

<svg xmlns="http://www.w3.org/2000/svg" width="460" height="220" viewBox="0 0 460 220">
  <g fill="none" stroke="black" stroke-width="1">
    <polygon points="20,190 120,150 120,40 20,80"/>
    <polygon points="250,190 350,150 350,40 250,80"/>
  </g>
  <g stroke="black" stroke-width="0.8" stroke-dasharray="4,3">
    <line x1="210" y1="110" x2="75" y2="95"/>
    <line x1="210" y1="110" x2="80" y2="140"/>
    <line x1="440" y1="70" x2="300" y2="95"/>
    <line x1="440" y1="115" x2="300" y2="140"/>
  </g>
  <g stroke="black" stroke-width="1.6">
    <line x1="160" y1="100" x2="165" y2="124"/>
    <line x1="75" y1="95" x2="80" y2="140"/>
    <line x1="390" y1="79" x2="390" y2="124"/>
    <line x1="300" y1="95" x2="300" y2="140"/>
  </g>
  <circle cx="210" cy="110" r="3" fill="black"/>
  <g font-size="12" font-family="sans-serif">
    <text x="214" y="106">V</text><text x="150" y="96">A</text><text x="166" y="134">B</text>
    <text x="60" y="92">A'</text><text x="64" y="152">B'</text>
    <text x="394" y="76">A</text><text x="394" y="132">B</text>
    <text x="284" y="92">A'</text><text x="284" y="152">B'</text>
    <text x="30" y="70">π</text><text x="260" y="70">π</text>
    <text x="400" y="60">dirección</text>
    <text x="10" y="214">Fig. 1. Proyección central (izq.) y cilíndrica (dcha.) del segmento AB</text>
  </g>
</svg>

La proyección cilíndrica es el caso límite de la central cuando el centro se aleja al infinito: los rayos pasan de concurrentes a paralelos. Por eso, en la terminología proyectiva, ambas son "proyecciones centrales", una con centro propio y otra con centro impropio.

### 1.5. Propiedades que conserva la proyección (invariantes)

Conocer qué se conserva y qué se pierde al proyectar es la clave para leer cualquier dibujo técnico.

| Propiedad | Proyección central | Cilíndrica oblicua | Cilíndrica ortogonal |
|---|---|---|---|
| Pertenencia (incidencia) | Sí | Sí | Sí |
| Alineación (la recta se proyecta como recta, salvo si es proyectante, que da un punto) | Sí | Sí | Sí |
| Razón doble de cuatro puntos alineados | Sí | Sí | Sí |
| Paralelismo | **No** (las paralelas concurren en un punto de fuga) | Sí | Sí |
| Razón simple (punto medio, división en partes iguales) | No | Sí | Sí |
| Verdadera magnitud de figuras paralelas al plano de proyección | Solo semejanza | Sí | Sí |
| Ángulo recto | No | No | Se conserva si un lado es paralelo al plano (teorema de la proyección del ángulo recto) |

Consecuencias prácticas:
1. Una figura **paralela** al plano de proyección se ve en **verdadera magnitud** en proyección cilíndrica (en la central, solo semejante). Este es el principio de todos los "métodos" de la descriptiva: giros, abatimientos y cambios de plano buscan **colocar la figura paralela a un plano de proyección** (tema 43).
2. Una recta **perpendicular** al plano (proyectante) se proyecta como un **punto**; un plano perpendicular se proyecta como una **recta** (su traza). Este es el segundo principio: poner un elemento "de punta" o "de canto" simplifica intersecciones, distancias y ángulos.
3. Entre una figura plana y su proyección cilíndrica existe una **afinidad**; en la central, una **homología** (tema 37). Así se explican las secciones de prismas (afinidad) y de pirámides (homología).

> **Trampa típica:** decir que la proyección "conserva los ángulos". No es cierto en general: un cuadrado inclinado se proyecta como rombo o romboide. Solo se conservan ángulos y longitudes en figuras paralelas al plano de proyección; y el ángulo recto, cuando uno de sus lados es paralelo a él.

### 1.6. Reversibilidad y clasificación de los sistemas

**Condición de reversibilidad.** Una sola proyección no determina el objeto: infinitos puntos del rayo proyectante tienen la misma proyección. Un sistema de representación es **reversible** (o "determinado") cuando a cada elemento del espacio le corresponde una representación y, recíprocamente, de la representación se deduce un único elemento del espacio. Para lograrlo, cada sistema añade un dato:

| Sistema | Cómo consigue la reversibilidad |
|---|---|
| **Diédrico** (Monge) | Dos proyecciones ortogonales sobre dos planos perpendiculares, abatidos uno sobre otro (planta y alzado) |
| **Planos acotados** | Una proyección ortogonal y un **número (cota)** que indica la altura del punto sobre el plano de comparación |
| **Axonométrico** | Proyección sobre un plano de un triedro de referencia y de la figura; la proyección de los ejes y las coordenadas reducidas permiten restituir |
| **Caballera** | Proyección cilíndrica oblicua sobre un plano paralelo a una cara principal, con coeficiente de reducción en el eje de fuga |
| **Cónico** | Proyección central con datos del observador (punto de vista, distancia, línea de horizonte) y de la planta |

**Clasificación por su finalidad.**
- **Sistemas de medida** (diédrico, acotados): permiten medir directamente y operar; son menos intuitivos.
- **Sistemas representativos o perspectivos** (axonometrías, caballera, cónica): dan una imagen única, intuitiva, cercana a la percepción visual; algunos conservan medidas a lo largo de los ejes (axonometrías), la cónica no.

**Criterios de selección** (criterio 3.1 de Dibujo Técnico I):

| Necesidad | Sistema recomendable | Motivo |
|---|---|---|
| Fabricar una pieza (plano de taller) | Diédrico (vistas normalizadas) | Medidas exactas y acotación |
| Terrenos, cubiertas, carreteras | Planos acotados | Formas muy extendidas en planta, poca altura |
| Montaje, catálogo, despiece | Isométrica o caballera | Visión de conjunto, se mide sobre los ejes |
| Arquitectura, interiorismo, ilustración | Cónica | Imagen realista |
| Divulgación, videojuegos, diseño gráfico | Axonometrías estilizadas | Lectura inmediata |

### 1.7. Finalidades de la geometría descriptiva

Monge, en el programa que abre su *Géométrie descriptive*, asigna a la nueva ciencia **dos objetos** (paráfrasis, no cita literal): primero, **representar con exactitud** sobre dibujos de dos dimensiones los objetos de tres dimensiones que pueden definirse rigurosamente; segundo, **deducir de esa descripción exacta** todo lo que se sigue de su forma y de sus posiciones respectivas. A ello se suele añadir una finalidad educativa que el propio Monge defendía: **desarrollar la inteligencia espacial** y servir de lenguaje común a técnicos y artesanos.

Hoy se pueden ordenar así:
1. **Finalidad representativa**: describir formas y espacios de manera inequívoca (planos de arquitectura, de ingeniería, de diseño industrial).
2. **Finalidad operativa o resolutiva**: resolver problemas métricos (verdaderas magnitudes, distancias, ángulos), de posición (intersecciones, pertenencia) y constructivos (secciones, desarrollos, penetraciones, sombras), sin cálculo.
3. **Finalidad comunicativa**: lenguaje gráfico normalizado, universal, independiente del idioma.
4. **Finalidad formativa**: desarrollar la **visión espacial**, el razonamiento lógico-deductivo y el rigor (competencia STEM y criterio 3.6 de Dibujo Técnico II: "Valorar el rigor gráfico del proceso").
5. **Finalidad creativa y artística**: base de la perspectiva pictórica, la escultura (desarrollos, maquetas), la escenografía, el diseño de envases (*packaging*, citado en Dibujo Técnico Aplicado I) y el arte geométrico.

**Ejemplos de aplicación.**
- **Estereotomía**: las escaleras de tipo "caracol de Mallorca" y las bóvedas de la catedral nueva de Salamanca (s. XVI) exigían proyectar y desarrollar cada dovela.
- **Ingeniería**: Eduardo Torroja resolvió las cubiertas laminares del Frontón Recoletos (Madrid, 1935) y del Hipódromo de la Zarzuela (1935-1941) con superficies regladas y de revolución.
- **Arte**: el cubismo analítico (Picasso, Braque, 1909-1912) rompe la perspectiva única y combina vistas, en una intuición cercana al sistema de múltiples proyecciones; M. C. Escher juega con la ambigüedad de las proyecciones en *Belvedere* (1958) y *Cascada* (1961).
- **Diseño**: el patronaje textil y el *packaging* son desarrollos de superficies.

### 1.8. Normalización y relación con otras disciplinas

La normalización fija las convenciones para que el lenguaje sea universal:
- **UNE-EN ISO 5456** (*Dibujos técnicos. Métodos de proyección*): parte 1, sinopsis; parte 2, representaciones ortográficas; parte 3, representaciones axonométricas; parte 4, proyección central (años de edición no verificados).
- **UNE-EN ISO 128**: principios generales de representación (líneas, vistas, cortes).
- En el diédrico normalizado se distingue el **método del primer diedro** (sistema europeo, el que usa el currículo: "Sistema diédrico ortogonal en el primer diedro. Vistas en sistema europeo", Dibujo Técnico Aplicado I) y el **método del tercer diedro** (sistema americano), cada uno con su símbolo normalizado.

Relación con otras disciplinas: matemáticas (geometría del espacio), física (óptica, sombras), tecnología y CAD, topografía y geografía (curvas de nivel), historia del arte (perspectiva), artes plásticas (escultura, maqueta).

### 1.9. Aplicación didáctica

**Situación de aprendizaje (Dibujo Técnico I, 1.º Bachillerato): "Sombras que dibujan".**
1. **Motivación**: en clase a oscuras, se proyecta un cubo de alambre con una linterna (proyección central) y con la luz del sol o un foco lejano (casi cilíndrica). El alumnado dibuja las sombras y descubre que con la linterna las aristas paralelas dejan de serlo.
2. **Indagación**: con una caja de metacrilato que hace de "diedro" (dos planos perpendiculares), proyectan perpendicularmente un objeto sencillo sobre cada cara con rotulador y después la despliegan: obtienen planta y alzado.
3. **Tabla de invariantes**: comprueban qué se conserva (alineación, paralelismo, punto medio) en cada tipo de proyección.
4. **Investigación histórica** en grupos: Vitruvio, Durero, Monge, Rodrigo Gil de Hontañón, y una mujer vinculada a la geometría (Hipatia de Alejandría, citada en el bloque A de Dibujo Técnico I; o Sophie Germain, contemporánea de Monge), atendiendo a la perspectiva de género (criterio 1.1).
5. **Producto**: póster o infografía "¿Qué sistema elegirías?" con un mismo objeto (una silla, un edificio del barrio) en diédrico, isométrica y cónica, justificando ventajas e inconvenientes (criterio 3.1).
**Evaluación**: rúbrica (corrección conceptual, precisión, justificación oral). **Atención a la diversidad**: maquetas manipulables y modelos en GeoGebra 3D para quien tenga dificultad de visión espacial; retos de ampliación (demostrar que el paralelismo no se conserva en la central).

**En la ESO** (EPVA 3.º): el mismo experimento de sombras sirve para introducir la idea de proyección y relacionar cada tipo con su sistema (criterio 7.4).

### 1.10. Conclusión

La geometría descriptiva nace de la práctica de los canteros y de la necesidad de los ingenieros de resolver problemas espaciales sin cálculo, y Monge la convierte en ciencia en 1799. Su fundamento es la **proyección** y su clave, conocer los **invariantes** y la condición de **reversibilidad**. Sus finalidades (representar, resolver, comunicar, formar la visión espacial y crear) siguen vigentes en la era digital, porque el software proyecta, pero quien diseña necesita entender lo que la máquina hace.

**Bibliografía básica**
- Monge, G. *Géométrie descriptive*. París, 1799. (Hay edición española: *Geometría descriptiva*, Madrid, Colegio de Ingenieros de Caminos, Canales y Puertos.)
- Izquierdo Asensi, F. *Geometría descriptiva*. Madrid: Paraninfo.
- Taibo Fernández, Á. *Geometría descriptiva y sus aplicaciones*. Madrid: Tébar Flores (2 tomos).
- Rodríguez de Abajo, F. J. *Geometría descriptiva. Tomo I: Sistema diédrico*. San Sebastián: Donostiarra.
- Booker, P. J. *A History of Engineering Drawing*. Londres: Chatto & Windus, 1963.
- Calvo López, J. *Stereotomy: Stone Construction and Geometry in Western Europe 1200-1900*. Cham: Springer, 2020.

---

## 2. Tema 41. Sistema diédrico ortogonal. Punto, recta y plano. Intersecciones

### Índice
1. Introducción y currículo.
2. Fundamentos del sistema: planos de proyección, línea de tierra, diedros y bisectores. Notación.
3. Representación del punto. Posiciones en los cuatro diedros. Tercera proyección.
4. Representación de la recta. Trazas, visibilidad, posiciones particulares. Posiciones relativas de dos rectas.
5. Representación del plano. Trazas, posiciones particulares, rectas notables. Pertenencia.
6. Intersecciones: de dos planos (casos generales y particulares), de recta y plano, de tres planos. Visibilidad.
7. Aplicaciones.
8. Aplicación didáctica.
9. Conclusión y bibliografía.

### 2.1. Introducción

El **sistema diédrico** o de Monge es el sistema de medida por excelencia: representa el espacio mediante **dos proyecciones cilíndricas ortogonales** sobre dos planos perpendiculares entre sí. Es el lenguaje de los planos de taller, de arquitectura y de la normalización (vistas), y es el que más horas ocupa en Dibujo Técnico I y II. Este tema estudia sus elementos básicos (punto, recta, plano), sus relaciones de **pertenencia** y la operación que más se repite en todos los problemas: la **intersección**.

**Currículo de Castilla y León.**
- **Dibujo Técnico I** (Decreto 40/2022), bloque B: "Sistema diédrico: Representación de punto, recta y plano. Trazas con planos de proyección. Determinación del plano. Pertenencia" y "Relaciones entre elementos: **Intersecciones**, paralelismo y perpendicularidad. Obtención de distancias". Criterio 3.2: "Representar en el sistema diédrico elementos básicos en el espacio determinando su relación de pertenencia, posición y distancia".
- **Dibujo Técnico Aplicado a las Artes Plásticas y al Diseño I**, bloque B: "Sistema diédrico ortogonal en el primer diedro. Vistas en sistema europeo" y "Sistema diédrico: Representación de punto, recta y plano. Determinación del plano. Pertenencia".
- Base para **Dibujo Técnico II** (figuras en planos, cuerpos, secciones) y para la práctica de la oposición: en 2024 y 2026 los tribunales de Castilla y León propusieron poliedros regulares en diédrico definidos por coordenadas y por rectas dadas por sus puntos (resumen de enunciados, no verificado contra el PDF).

> **Para el examen:** en este tema el tribunal valora el **rigor del vocabulario**: proyección horizontal y vertical, cota y alejamiento, trazas, línea de referencia, partes vistas y ocultas. Define cada término la primera vez que lo uses y acompaña cada caso con un croquis limpio de las proyecciones.

### 2.2. Fundamentos del sistema

**Elementos.**
- **Plano horizontal de proyección (PH)** y **plano vertical de proyección (PV)**, perpendiculares entre sí.
- **Línea de tierra (LT)**: intersección de PH y PV. Se dibuja con dos pequeños trazos bajo sus extremos.
- **Cuatro diedros**: los dos planos dividen el espacio en cuatro regiones. El **primer diedro** es el que queda delante del PV y encima del PH (donde se coloca normalmente el objeto); se numeran en sentido antihorario visto desde la izquierda: 1.º (delante y arriba), 2.º (detrás y arriba), 3.º (detrás y abajo), 4.º (delante y abajo).
- **Planos bisectores**: el **primer bisector** atraviesa los diedros 1.º y 3.º; el **segundo bisector**, los diedros 2.º y 4.º.
- **Abatimiento del PH**: para obtener un dibujo plano, el PH gira 90° alrededor de la LT hasta coincidir con el PV; la parte anterior del PH queda **debajo** de la LT y la posterior **encima**.

**Coordenadas y notación.**
- **Cota** (z): distancia del punto al PH. Positiva encima.
- **Alejamiento** (y): distancia del punto al PV. Positivo delante.
- **Abscisa o desviación** (x): distancia a un plano de perfil de referencia (origen O en la LT).
- Se escribe A(x, y, z): así lo hacen los enunciados de la oposición, p. ej. A(−40, 55, 45) = abscisa −40, alejamiento 55, cota 45 (mm).
- **Proyecciones**: A' (horizontal) y A'' (vertical); otra notación frecuente es A₁ y A₂. Las trazas de un plano α: α₁ (horizontal) y α₂ (vertical); las de una recta: H (traza horizontal) y V (traza vertical).
- **Línea de referencia**: perpendicular a la LT que une A' y A''. Las dos proyecciones de un punto están siempre en la misma línea de referencia.

| Convenio | Primer diedro (sistema europeo) | Tercer diedro (sistema americano) |
|---|---|---|
| Posición del objeto | Entre el observador y el plano | El plano entre el observador y el objeto |
| Planta respecto al alzado | Debajo | Encima |
| Uso | Normas UNE/ISO en Europa; currículo de CyL | EE. UU., Canadá |

### 2.3. Representación del punto

El punto A se proyecta ortogonalmente sobre el PH (A') y sobre el PV (A''). Tras abatir el PH:
- A'' queda a una distancia de la LT igual a la **cota**, encima si es positiva.
- A' queda a una distancia de la LT igual al **alejamiento**, debajo si es positivo.

**Posiciones en los diedros.**

| Diedro | Cota | Alejamiento | A'' | A' |
|---|---|---|---|---|
| 1.º | + | + | Encima de LT | Debajo de LT |
| 2.º | + | − | Encima | Encima |
| 3.º | − | − | Debajo | Encima |
| 4.º | − | + | Debajo | Debajo |

**Posiciones particulares.**
- En el PH: cota 0 → A'' sobre la LT.
- En el PV: alejamiento 0 → A' sobre la LT.
- En la LT: A' y A'' coinciden sobre ella.
- En el **primer bisector**: cota = alejamiento → A' y A'' simétricas respecto a la LT.
- En el **segundo bisector**: cota = −alejamiento → A' y A'' **coinciden**.

> **Trampa típica:** confundir los bisectores: "proyecciones coincidentes" es el **segundo** bisector, no el primero. En el primero las proyecciones son simétricas respecto a la LT.

**Tercera proyección (perfil).** Se añade un **plano de perfil** (PP), perpendicular a la LT. La proyección A''' se obtiene llevando el alejamiento a partir de la traza del PP, en horizontal, a la altura de la cota. Es imprescindible para rectas de perfil y planos paralelos a la LT, y equivale a la vista lateral de la normalización.

### 2.4. Representación de la recta

Una recta r queda determinada por dos puntos A y B: sus proyecciones r' = A'B' y r'' = A''B''. Si un punto pertenece a una recta, **sus proyecciones están sobre las proyecciones homónimas** de la recta (condición de pertenencia).

**Trazas de una recta.**
- **Traza horizontal H**: punto de intersección de r con el PH (cota 0). Construcción: se prolonga r'' hasta cortar la LT en H''; por H'' se traza la línea de referencia hasta cortar r' en H'.
- **Traza vertical V**: punto de intersección con el PV (alejamiento 0). Se prolonga r' hasta la LT (V'); línea de referencia hasta r'' (V'').

<svg xmlns="http://www.w3.org/2000/svg" width="260" height="200" viewBox="0 0 260 200">
  <line x1="10" y1="110" x2="250" y2="110" stroke="black" stroke-width="1.2"/>
  <line x1="12" y1="116" x2="30" y2="116" stroke="black" stroke-width="1"/>
  <line x1="230" y1="116" x2="248" y2="116" stroke="black" stroke-width="1"/>
  <line x1="30" y1="50" x2="210" y2="110" stroke="black" stroke-width="1.6"/>
  <line x1="30" y1="110" x2="210" y2="170" stroke="black" stroke-width="1.6"/>
  <g stroke="black" stroke-width="0.6" stroke-dasharray="3,3">
    <line x1="60" y1="60" x2="60" y2="120"/>
    <line x1="180" y1="100" x2="180" y2="160"/>
    <line x1="30" y1="50" x2="30" y2="110"/>
    <line x1="210" y1="110" x2="210" y2="170"/>
  </g>
  <g fill="black">
    <circle cx="60" cy="60" r="2.2"/><circle cx="60" cy="120" r="2.2"/>
    <circle cx="180" cy="100" r="2.2"/><circle cx="180" cy="160" r="2.2"/>
    <circle cx="30" cy="50" r="2.2"/><circle cx="210" cy="170" r="2.2"/>
  </g>
  <g font-size="11" font-family="sans-serif">
    <text x="62" y="54">A''</text><text x="64" y="132">A'</text>
    <text x="182" y="94">B''</text><text x="184" y="158">B'</text>
    <text x="14" y="46">V''</text><text x="18" y="124">V'</text>
    <text x="212" y="104">H''</text><text x="214" y="182">H'</text>
    <text x="120" y="72">r''</text><text x="120" y="150">r'</text>
    <text x="232" y="106">LT</text>
    <text x="6" y="196">Fig. 2. Recta r por A y B; trazas H y V</text>
  </g>
</svg>

**Visibilidad.** Solo es vista la parte de la recta situada en el **primer diedro** (entre las dos trazas, en el ejemplo de la figura 2). Las partes en otros diedros se dibujan a trazos. Al cruzar una traza, la recta pasa de un diedro a otro.

**Posiciones particulares de la recta.**

| Recta | Posición en el espacio | Proyecciones |
|---|---|---|
| **Horizontal** | Paralela al PH | r'' paralela a LT; r' oblicua (en VM). Solo traza vertical |
| **Frontal** | Paralela al PV | r' paralela a LT; r'' oblicua (en VM). Solo traza horizontal |
| **Paralela a la LT** | Paralela a ambos | Las dos paralelas a LT. Sin trazas |
| **Vertical** | Perpendicular al PH | r' es un punto; r'' perpendicular a LT (VM) |
| **De punta** | Perpendicular al PV | r'' es un punto; r' perpendicular a LT (VM) |
| **De perfil** | Contenida en un plano de perfil | Ambas perpendiculares a LT en la misma línea de referencia; necesita tercera proyección |
| **Que corta a la LT** | Pasa por un punto de LT | r' y r'' se cortan en la LT; las trazas coinciden |
| **Del 1.er bisector** | Contenida en él | r' y r'' simétricas respecto a LT |
| **Del 2.º bisector** | Contenida en él | r' y r'' coincidentes |

> **Trampa típica:** en la recta de perfil, que las dos proyecciones estén en la misma línea de referencia **no basta** para saber si un punto pertenece a ella: hay que comprobarlo en la tercera proyección. Es la excepción a la regla de pertenencia.

**Posiciones relativas de dos rectas.**
- **Se cortan**: el punto de corte de r' y s' y el de r'' y s'' están en la **misma línea de referencia**.
- **Paralelas**: sus proyecciones homónimas son paralelas (salvo rectas de perfil, que exigen tercera proyección).
- **Se cruzan**: ni se cortan ni son paralelas; los cortes de las proyecciones no están en la misma línea de referencia.

### 2.5. Representación del plano

**Determinación.** Un plano queda definido por: tres puntos no alineados; una recta y un punto exterior; dos rectas que se cortan; dos rectas paralelas. En diédrico se representa normalmente por sus **trazas**: rectas de intersección con el PH (traza horizontal α₁) y con el PV (traza vertical α₂). Las dos trazas se cortan en un punto de la LT (salvo en planos paralelos a ella).

**Obtención de las trazas** de un plano dado por dos rectas r y s que se cortan: se hallan las trazas horizontales de r y s (H_r y H_s); la recta que las une es α₁. Igual con las verticales para α₂. Comprobación: α₁ y α₂ deben cortarse en la LT.

**Posiciones particulares del plano.**

| Plano | Posición | Trazas | Propiedad útil |
|---|---|---|---|
| **Horizontal** | Paralelo al PH | Solo α₂, paralela a LT | Figuras contenidas en VM en planta |
| **Frontal** | Paralelo al PV | Solo α₁, paralela a LT | Figuras en VM en alzado |
| **Proyectante horizontal (vertical)** | Perpendicular al PH | α₁ oblicua; α₂ perpendicular a LT | Todo lo contenido se proyecta en planta sobre α₁ |
| **Proyectante vertical (de canto)** | Perpendicular al PV | α₂ oblicua; α₁ perpendicular a LT | Todo lo contenido se proyecta en alzado sobre α₂ |
| **De perfil** | Perpendicular a la LT | Ambas trazas perpendiculares a LT, alineadas | Necesita tercera proyección |
| **Paralelo a la LT** | — | α₁ y α₂ paralelas a LT | Se estudia en perfil |
| **Que pasa por la LT** | — | Ambas trazas coinciden con la LT | Hace falta un punto más o su perfil |
| **Oblicuo** | Cualquier otra | Trazas oblicuas que se cortan en LT | Caso general |

**Rectas notables del plano.**
- **Horizontales del plano**: r'' paralela a LT y r' **paralela a α₁**.
- **Frontales del plano**: r' paralela a LT y r'' **paralela a α₂**.
- **Recta de máxima pendiente**: la de mayor ángulo con el PH; su proyección horizontal es **perpendicular a α₁**. Define el plano por sí sola y mide su ángulo con el PH (tema 42).
- **Recta de máxima inclinación**: la de mayor ángulo con el PV; su proyección vertical es **perpendicular a α₂**.

**Pertenencia.**
- **Recta contenida en un plano**: sus trazas están sobre las trazas homónimas del plano (H sobre α₁, V sobre α₂).
- **Punto contenido en un plano**: pertenece a una recta del plano. Procedimiento: por la proyección conocida (por ejemplo, A'') se traza la proyección homónima de una horizontal del plano; se obtiene su traza vertical; se dibuja la otra proyección (paralela a α₁) y sobre ella, en la línea de referencia, se halla A'.

<svg xmlns="http://www.w3.org/2000/svg" width="260" height="210" viewBox="0 0 260 210">
  <line x1="10" y1="110" x2="250" y2="110" stroke="black" stroke-width="1.2"/>
  <line x1="12" y1="116" x2="30" y2="116" stroke="black" stroke-width="1"/>
  <line x1="230" y1="116" x2="248" y2="116" stroke="black" stroke-width="1"/>
  <line x1="220" y1="110" x2="20" y2="20" stroke="black" stroke-width="1.6"/>
  <line x1="220" y1="110" x2="20" y2="190" stroke="black" stroke-width="1.6"/>
  <line x1="40" y1="70" x2="131" y2="70" stroke="black" stroke-width="1"/>
  <line x1="131" y1="110" x2="40" y2="146.4" stroke="black" stroke-width="1"/>
  <g stroke="black" stroke-width="0.6" stroke-dasharray="3,3">
    <line x1="131" y1="70" x2="131" y2="110"/>
    <line x1="60" y1="70" x2="60" y2="138.4"/>
  </g>
  <g fill="black">
    <circle cx="60" cy="70" r="2.2"/><circle cx="60" cy="138.4" r="2.2"/><circle cx="131" cy="70" r="2"/>
  </g>
  <g font-size="11" font-family="sans-serif">
    <text x="28" y="30">α₂</text><text x="28" y="196">α₁</text>
    <text x="54" y="64">P''</text><text x="44" y="134">P'</text>
    <text x="133" y="66">V''</text><text x="133" y="124">V'</text>
    <text x="90" y="66">h''</text><text x="92" y="137">h'</text>
    <text x="232" y="106">LT</text>
    <text x="6" y="206">Fig. 3. Punto P de α mediante una horizontal h del plano</text>
  </g>
</svg>

### 2.6. Intersecciones

La intersección es la operación básica de la descriptiva: casi todos los problemas (distancias, secciones, sombras) se reducen a cortar rectas con planos y planos entre sí.

**A) Intersección de dos planos (caso general).** La recta intersección i pertenece a los dos planos, luego sus trazas son los puntos comunes de las trazas homónimas:
1. Punto H = α₁ ∩ β₁ (traza horizontal de i): H' es el corte; H'' está en la LT.
2. Punto V = α₂ ∩ β₂ (traza vertical de i): V'' es el corte; V' está en la LT.
3. Unir: i' = H'V' e i'' = H''V''.

<svg xmlns="http://www.w3.org/2000/svg" width="260" height="210" viewBox="0 0 260 210">
  <line x1="10" y1="110" x2="250" y2="110" stroke="black" stroke-width="1.2"/>
  <line x1="220" y1="110" x2="20" y2="20" stroke="black" stroke-width="1.4"/>
  <line x1="220" y1="110" x2="20" y2="190" stroke="black" stroke-width="1.4"/>
  <line x1="60" y1="110" x2="220" y2="30" stroke="black" stroke-width="1.4"/>
  <line x1="60" y1="110" x2="220" y2="170" stroke="black" stroke-width="1.4"/>
  <line x1="135.8" y1="72.1" x2="142.6" y2="110" stroke="black" stroke-width="2.2"/>
  <line x1="135.8" y1="110" x2="142.6" y2="141" stroke="black" stroke-width="2.2"/>
  <g stroke="black" stroke-width="0.6" stroke-dasharray="3,3">
    <line x1="135.8" y1="72.1" x2="135.8" y2="110"/>
    <line x1="142.6" y1="110" x2="142.6" y2="141"/>
  </g>
  <g font-size="11" font-family="sans-serif">
    <text x="24" y="32">α₂</text><text x="24" y="182">α₁</text>
    <text x="206" y="30">β₂</text><text x="206" y="180">β₁</text>
    <text x="118" y="70">V''</text><text x="146" y="146">H'</text>
    <text x="146" y="104">i''</text><text x="122" y="132">i'</text>
    <text x="6" y="206">Fig. 4. Intersección i de dos planos oblicuos α y β</text>
  </g>
</svg>

**Casos particulares.**
- **Uno de los planos es proyectante**: la proyección de i sobre el plano al que es perpendicular coincide con su traza (por ejemplo, si β es de canto, i'' está sobre β₂); la otra proyección se obtiene por pertenencia al otro plano.
- **Plano horizontal o frontal con un plano oblicuo**: la intersección es una horizontal (o frontal) del plano oblicuo.
- **Trazas que no se cortan en el dibujo**: se usan **planos auxiliares** (horizontales o frontales). Cada plano auxiliar corta a α y a β en dos rectas cuya intersección es un punto de i. Con dos planos auxiliares se obtienen dos puntos.
- **Planos con trazas homónimas paralelas**: la intersección es paralela a esas trazas (horizontal si las α₁ y β₁ son paralelas).
- **Planos paralelos a la LT**: la intersección es paralela a la LT; se resuelve con la **tercera proyección** o con un plano auxiliar.
- **Planos que se cortan en un mismo punto de la LT**: la intersección pasa por ese punto; falta otro punto, que se obtiene con un plano auxiliar.

**B) Intersección de recta y plano.** Método del **plano auxiliar** (tres pasos que conviene memorizar):
1. Por la recta r se hace pasar un plano auxiliar β, normalmente **proyectante** (vertical o de canto), cuyas trazas se dibujan inmediatamente: si es proyectante horizontal, β₁ coincide con r'.
2. Se halla la recta i, intersección de β con el plano dado α.
3. El punto I = r ∩ i es la intersección buscada (I'' en el corte de r'' con i''; I' por línea de referencia).

**C) Intersección de tres planos.** Se hallan dos rectas intersección (α∩β y α∩γ) y se cortan: el punto común es la solución.

**Visibilidad.** En los problemas con planos opacos (por ejemplo, una recta que atraviesa un triángulo), la parte de la recta oculta por la figura se dibuja a trazos. Se decide comparando cotas (para la planta) o alejamientos (para el alzado) en los puntos donde las proyecciones se cruzan: es visto en planta lo que tiene **mayor cota**, y en alzado lo que tiene **mayor alejamiento**.

> **Trampa típica:** en la intersección de recta y plano, hallar la intersección "a ojo" cortando r'' con α₂. Eso solo da el punto de la recta que está en el PV, no el de corte con el plano. Siempre plano auxiliar.

### 2.7. Aplicaciones

- **Vistas normalizadas** (alzado, planta, perfil): son proyecciones diédricas del objeto en el primer diedro; el plano de taller de la primera prueba de la oposición se resuelve con estas convenciones.
- **Arquitectura**: plantas, alzados y secciones; las cubiertas inclinadas son planos oblicuos cuyas intersecciones (limatesas y limahoyas) se hallan como intersección de planos (y, mejor aún, en planos acotados, tema 54).
- **Ingeniería y fabricación**: intersección de chapas, conductos y tolvas.
- **Arte y diseño**: escultura de planos (Jorge Oteiza, *Cajas metafísicas*, 1958-1959; Pablo Palazuelo), escenografía de planos inclinados.

### 2.8. Aplicación didáctica

**Situación de aprendizaje (Dibujo Técnico I): "El aula es un diedro".** El rincón del aula (suelo y pared) es el diedro. Con varillas de madera y cartulinas, el alumnado materializa puntos, rectas y planos y "proyecta" con una plomada (al suelo) y con una escuadra (a la pared).
1. **Del espacio al plano**: fotografían cada configuración y la dibujan en diédrico; después la "desmontan" girando la cartulina del suelo (abatimiento del PH).
2. **Del plano al espacio**: reciben proyecciones y construyen la maqueta.
3. **GeoGebra 3D** o app de realidad aumentada: comprueban trazas y la intersección recta-plano moviendo los elementos.
4. **Reto**: "¿dónde atraviesa el cable del proyector la lámina de metacrilato inclinada?" (intersección recta-plano).
**Evaluación**: lista de cotejo de vocabulario y rúbrica de precisión gráfica (criterio 3.2). **Diversidad**: tarjetas de ayuda con los tipos de recta y plano; para quien domina, intersecciones con trazas fuera del papel.

### 2.9. Conclusión

El sistema diédrico representa el espacio con dos proyecciones ortogonales coordinadas, de modo reversible y medible. Punto, recta y plano se definen por sus proyecciones y trazas, y las relaciones de pertenencia permiten moverse con seguridad entre ellos. La **intersección**, resuelta con planos auxiliares, es la herramienta que se repetirá en distancias, secciones, sombras y penetraciones.

**Bibliografía básica**
- Izquierdo Asensi, F. *Geometría descriptiva*. Madrid: Paraninfo.
- Izquierdo Asensi, F. *Ejercicios de geometría descriptiva*. Madrid: Paraninfo.
- Rodríguez de Abajo, F. J. *Geometría descriptiva. Tomo I: Sistema diédrico*. San Sebastián: Donostiarra.
- Taibo Fernández, Á. *Geometría descriptiva y sus aplicaciones*. Madrid: Tébar Flores.
- Sánchez Gallego, J. A. *Geometría descriptiva. Sistemas de proyección cilíndrica*. Barcelona: Edicions UPC.

---

## 3. Tema 42. Sistema diédrico. Paralelismo y perpendicularidad. Ángulos y distancias

### Índice
1. Introducción y currículo.
2. Paralelismo: entre rectas, entre recta y plano, entre planos. Construcciones.
3. Perpendicularidad: teorema fundamental, recta y plano, planos entre sí, rectas entre sí.
4. Verdadera magnitud de un segmento: el método del triángulo.
5. Distancias: entre puntos, de punto a plano, de punto a recta, entre rectas paralelas, entre planos paralelos y entre rectas que se cruzan.
6. Ángulos: de recta con los planos de proyección, de dos rectas, de recta y plano, de dos planos, de un plano con los de proyección.
7. Lugares geométricos en el espacio.
8. Aplicaciones y aplicación didáctica.
9. Conclusión y bibliografía.

### 3.1. Introducción

Tras representar punto, recta y plano (tema 41), el sistema diédrico se vuelve útil cuando permite **medir**: distancias y ángulos en verdadera magnitud. Para ello se apoya en dos relaciones de posición, el **paralelismo** y la **perpendicularidad**, que tienen en diédrico traducciones muy sencillas sobre las proyecciones y las trazas. Este tema es el corazón métrico del sistema y prepara el de los métodos (tema 43).

**Currículo de Castilla y León.**
- **Dibujo Técnico I** (Decreto 40/2022), bloque B: "Relaciones entre elementos: Intersecciones, paralelismo y perpendicularidad. Obtención de distancias". Criterio 3.2: "determinando su relación de pertenencia, posición y **distancia**".
- **Dibujo Técnico II**, bloque B: "Abatimientos y verdaderas magnitudes, giros, cambios de plano y **ángulos**". Criterio 3.1: analizar "la posición relativa entre rectas, planos y superficies, identificando sus relaciones métricas".
- **Dibujo Técnico Aplicado I**, bloque B: "Relaciones entre los elementos: Intersecciones, paralelismo y perpendicularidad. Obtención de distancias".

> **Para el examen:** organiza el tema con una idea vertebral: **toda distancia se reduce a la VM de un segmento perpendicular**, y **todo ángulo se reduce a la VM de un ángulo plano** (abatido o girado). Enunciar esta idea en la introducción da estructura (30 % del tema en los criterios de 2026, no verificado) y permite presentar cada caso como una aplicación.

### 3.2. Paralelismo

**Rectas paralelas.** Si dos rectas son paralelas en el espacio, sus **proyecciones homónimas son paralelas** (la proyección cilíndrica conserva el paralelismo, tema 40). El recíproco es cierto salvo para **rectas de perfil**, que deben comprobarse en tercera proyección.

**Recta paralela a un plano.** Una recta es paralela a un plano si es paralela a **alguna recta contenida en él**.
- *Recta por un punto P paralela a un plano α*: hay infinitas; se elige una recta s de α (por ejemplo, una horizontal) y se traza por P la paralela a s.
- *Plano que contiene a una recta r y es paralelo a otra recta s*: por un punto de r se traza s₁ paralela a s; r y s₁ determinan el plano.

**Planos paralelos.** Dos planos paralelos son cortados por un tercero (el PH o el PV) según rectas paralelas, luego **sus trazas homónimas son paralelas**. Excepción: planos paralelos a la LT, cuyas trazas siempre son paralelas entre sí; se comprueba en perfil.
- *Plano por un punto P paralelo a α*: por P se traza una **horizontal** h con h'' paralela a LT y h' paralela a α₁; su traza vertical V es un punto de β₂; por V se trazan β₂ paralela a α₂ y, desde su corte con la LT, β₁ paralela a α₁.

### 3.3. Perpendicularidad

**Teorema de la proyección del ángulo recto.** Un ángulo recto se proyecta ortogonalmente como ángulo recto si uno de sus lados es paralelo al plano de proyección (y el otro no es perpendicular a él). Es la llave de todo el apartado.

**Teorema fundamental: recta perpendicular a un plano.** Si una recta p es perpendicular a un plano α, **sus proyecciones son perpendiculares a las trazas homónimas del plano**: p' ⟂ α₁ y p'' ⟂ α₂.
*Justificación*: p es perpendicular a todas las rectas de α, en particular a sus horizontales, que son paralelas al PH; por el teorema del ángulo recto, p' es perpendicular a la proyección horizontal de esas horizontales, que es paralela a α₁. Igual con las frontales y α₂.
*Excepción*: planos paralelos a la LT (sus trazas son paralelas a LT y la perpendicular es de perfil); se resuelve en tercera proyección.

<svg xmlns="http://www.w3.org/2000/svg" width="260" height="210" viewBox="0 0 260 210">
  <line x1="10" y1="110" x2="250" y2="110" stroke="black" stroke-width="1.2"/>
  <line x1="220" y1="110" x2="20" y2="20" stroke="black" stroke-width="1.4"/>
  <line x1="220" y1="110" x2="20" y2="190" stroke="black" stroke-width="1.4"/>
  <line x1="82" y1="90" x2="113" y2="21" stroke="black" stroke-width="1.8"/>
  <line x1="88" y1="120" x2="112" y2="180" stroke="black" stroke-width="1.8"/>
  <line x1="100" y1="50" x2="100" y2="150" stroke="black" stroke-width="0.6" stroke-dasharray="3,3"/>
  <circle cx="100" cy="50" r="2.2" fill="black"/><circle cx="100" cy="150" r="2.2" fill="black"/>
  <g font-size="11" font-family="sans-serif">
    <text x="26" y="30">α₂</text><text x="26" y="196">α₁</text>
    <text x="104" y="48">P''</text><text x="104" y="148">P'</text>
    <text x="114" y="30">p''</text><text x="114" y="182">p'</text>
    <text x="232" y="106">LT</text>
    <text x="6" y="206">Fig. 5. Recta p por P perpendicular al plano α: p' ⟂ α₁, p'' ⟂ α₂</text>
  </g>
</svg>

**Plano perpendicular a una recta r por un punto P.** Por P se traza una horizontal h del plano buscado con h'' paralela a LT y **h' perpendicular a r'**; su traza vertical V da un punto de β₂, que se dibuja **perpendicular a r''**; desde su corte con la LT, β₁ perpendicular a r'.

**Planos perpendiculares.** Dos planos son perpendiculares si uno contiene una recta perpendicular al otro. *Plano que contiene a una recta r y es perpendicular a α*: por un punto de r se traza la perpendicular p a α; r y p determinan el plano.

**Rectas perpendiculares.** Dos rectas perpendiculares en general **no** tienen proyecciones perpendiculares (solo si una es horizontal o frontal). *Recta que pasa por P y corta perpendicularmente a r*: se traza el plano β por P perpendicular a r; se halla I = r ∩ β; la recta PI es la buscada.

> **Trampa típica:** aplicar la regla "proyecciones perpendiculares" a dos rectas cualesquiera. La regla vale para **recta y plano** (proyecciones de la recta perpendiculares a las trazas del plano), no para dos rectas, salvo que una sea paralela a un plano de proyección.

### 3.4. Verdadera magnitud de un segmento: el método del triángulo

Un segmento AB oblicuo se proyecta reducido. Su **verdadera magnitud (VM)** es la hipotenusa de un triángulo rectángulo cuyos catetos son:
- la **proyección horizontal** A'B', y
- la **diferencia de cotas** de A y B (tomada en el alzado).

**Pasos.**
1. Por A' (o B'), trazar la perpendicular a A'B'.
2. Llevar sobre ella la diferencia de cotas: punto A₀.
3. Unir A₀ con B': A₀B' es la VM.
4. El ángulo en B' del triángulo es el **ángulo de la recta con el PH**.
Análogamente, con la proyección vertical y la diferencia de alejamientos se obtiene la VM y el ángulo con el PV.

<svg xmlns="http://www.w3.org/2000/svg" width="260" height="215" viewBox="0 0 260 215">
  <line x1="10" y1="110" x2="250" y2="110" stroke="black" stroke-width="1.2"/>
  <line x1="40" y1="40" x2="160" y2="80" stroke="black" stroke-width="1.6"/>
  <line x1="40" y1="150" x2="160" y2="180" stroke="black" stroke-width="1.6"/>
  <line x1="40" y1="150" x2="30.3" y2="188.8" stroke="black" stroke-width="1"/>
  <line x1="30.3" y1="188.8" x2="160" y2="180" stroke="black" stroke-width="2" stroke-dasharray="7,2"/>
  <g stroke="black" stroke-width="0.6" stroke-dasharray="3,3">
    <line x1="40" y1="40" x2="40" y2="150"/><line x1="160" y1="80" x2="160" y2="180"/>
    <line x1="40" y1="80" x2="160" y2="80"/>
  </g>
  <g font-size="11" font-family="sans-serif">
    <text x="26" y="38">A''</text><text x="164" y="80">B''</text>
    <text x="22" y="150">A'</text><text x="164" y="184">B'</text>
    <text x="14" y="200">A₀</text><text x="44" y="64">Δz</text>
    <text x="80" y="200">VM</text>
    <text x="6" y="212">Fig. 6. VM de AB: catetos A'B' y Δz (A'A₀ = Δz)</text>
  </g>
</svg>

En la figura 6, con A'B' = 123,7 mm y Δz = 40 mm, la VM es √(120² + 30² + 40²) = **130 mm** (comprobación analítica).

El mismo resultado se obtiene **girando** el segmento hasta hacerlo frontal (o horizontal) o con un **cambio de plano** de forma que la nueva LT sea paralela a A'B' (tema 43).

### 3.5. Distancias

La distancia entre dos elementos es la longitud del **segmento perpendicular común** a ambos. El esquema es siempre: trazar la perpendicular, hallar su pie (intersección) y medir su VM.

| Distancia | Procedimiento |
|---|---|
| **Entre dos puntos** | VM del segmento (triángulo, giro o cambio de plano) |
| **De punto P a plano α** | 1) Perpendicular p por P a α (proyecciones ⟂ trazas). 2) Intersección I de p con α (plano auxiliar proyectante que contiene a p). 3) VM de PI |
| **De punto P a recta r** | 1) Plano β por P perpendicular a r. 2) I = r ∩ β. 3) VM de PI. Alternativa: abatir el plano determinado por P y r y trazar la perpendicular en VM |
| **Entre rectas paralelas** | Plano perpendicular a ambas; se cortan en dos puntos; VM del segmento. O bien distancia de un punto de una a la otra |
| **Entre planos paralelos** | Recta perpendicular a ambos; puntos de corte con cada uno; VM del segmento |
| **Entre rectas que se cruzan (mínima distancia)** | Por cambios de plano, poner una de ellas **de punta** (dos cambios si es oblicua): entonces la distancia se ve en VM como perpendicular desde ese punto a la otra proyección. Alternativa: plano α por r paralelo a s; distancia de un punto de s a α |
| **De recta paralela a plano** | Distancia de cualquier punto de la recta al plano |

**Caso resuelto (distancia de punto a plano).** Plano α definido por sus trazas, que cortan a la LT en x = 100 y cortan al eje de referencia x = 0 con alejamiento 80 (α₁) y cota 60 (α₂); es decir, x/100 + y/80 + z/60 = 1. Punto P(20, 30, 20). Siguiendo los tres pasos, el pie de la perpendicular es I ≈ (21,7; 32,1; 22,9) y la distancia **PI ≈ 4,0 mm** (valores comprobados analíticamente; véase el ejercicio 1 de los prácticos, con datos más grandes).

> **Para el examen:** en el tema escrito no hace falta resolver un problema numérico, pero un croquis de la distancia entre rectas que se cruzan mediante cambio de plano demuestra dominio. En la parte práctica, en cambio, la mínima distancia apareció en 2024: en el tetraedro, MN era "mínima distancia entre aristas opuestas" (resumen, no verificado).

### 3.6. Ángulos

| Ángulo | Procedimiento |
|---|---|
| **Recta con el PH (α) y con el PV (β)** | Triángulo de VM: con la proyección horizontal y Δz se obtiene α; con la vertical y Δy, β. Siempre **α + β ≤ 90°** (igual a 90° si la recta es de perfil) |
| **Dos rectas que se cortan** | Abatir (o girar) el plano que forman sobre un plano de proyección; el ángulo abatido está en VM |
| **Dos rectas que se cruzan** | Por un punto de una, paralela a la otra; ángulo de las dos que se cortan |
| **Recta r y plano α** | Por un punto de r, perpendicular p al plano; el ángulo φ entre r y p es el **complementario** del buscado: ángulo = 90° − φ. Alternativa: proyectar r sobre α (intersección y pie de la perpendicular) y medir en VM |
| **Dos planos (diedro)** | 1) Plano γ perpendicular a la arista (intersección) de ambos; cortarlo con α y β; abatir γ: el ángulo de las dos rectas es el diedro. 2) Por un punto, perpendiculares a α y a β; su ángulo es el **suplementario** (o igual) del diedro |
| **Plano con el PH** | Ángulo de su **recta de máxima pendiente** con el PH (triángulo de VM de esa recta) |
| **Plano con el PV** | Ángulo de su **recta de máxima inclinación** con el PV |

Condición para planos: si un plano forma ángulos α y β con PH y PV, se cumple **90° ≤ α + β ≤ 180°**.

> **Trampa típica:** confundir las desigualdades: para la **recta** la suma de ángulos con PH y PV es ≤ 90°; para el **plano**, ≥ 90°. Recuerda el caso extremo: un plano de perfil forma 90° con ambos (suma 180°), y una recta de perfil suma exactamente 90°.

**Construir un plano conocidos sus ángulos α (con el PH) y β (con el PV)**: se toma una esfera de centro O; se le circunscriben un cono de eje vertical cuyas generatrices forman α con el PH y un cono de eje de punta cuyas generatrices forman β con el PV; todo plano tangente a la vez a ambos conos forma los ángulos pedidos (construcción clásica; desarrollo en los manuales de Izquierdo Asensi). Solo tiene solución si 90° ≤ α + β ≤ 180°.

### 3.7. Lugares geométricos en el espacio

- **Plano mediador** de un segmento AB: lugar de puntos que equidistan de A y B. Es el plano perpendicular a AB por su punto medio.
- **Planos bisectores** de un diedro: lugar de los puntos que equidistan de dos planos.
- **Superficie cilíndrica de revolución**: puntos a distancia constante de una recta (eje).
- **Esfera**: puntos a distancia constante de un punto.
- **Superficie cónica de revolución**: rectas que pasan por un punto y forman un ángulo constante con una recta (o con un plano): base del problema de rectas de pendiente dada (tema 54, cono de pendiente).
Estos lugares, cortados entre sí, resuelven problemas como "hallar un punto de una recta que equidiste de A y B" (intersección de la recta con el plano mediador).

### 3.8. Aplicaciones y aplicación didáctica

**Aplicaciones.** Las relaciones métricas están en todos los problemas técnicos: pendientes de cubiertas y rampas (ángulo de plano con el PH), distancias mínimas entre conductos que se cruzan en instalaciones, ángulos diedros en carpintería y calderería, el desenfilado militar que dio origen al método de Monge (distancia de un plano de fuego a un punto).

**Situación de aprendizaje (Dibujo Técnico I-II): "La rampa accesible".** Partiendo de un caso real del centro (un desnivel en la entrada), el alumnado:
1. Mide el desnivel y dibuja en diédrico el plano de la rampa.
2. Halla su ángulo con el PH mediante la recta de máxima pendiente y la compara con las pendientes máximas de la normativa de accesibilidad (consulta guiada; la cifra se comprueba en la norma vigente en clase).
3. Calcula la distancia de un punto (la barandilla) al plano de la rampa.
4. Verifica sus resultados con GeoGebra 3D o con un modelo en SketchUp.
**Evaluación**: rúbrica de proceso (claridad, precisión, justificación: criterio 3.6 de Dibujo Técnico II). **Diversidad**: hojas guía con los "tres pasos" de cada distancia; reto de ampliación con mínima distancia entre rectas que se cruzan. Conecta con la competencia ciudadana (accesibilidad universal).

### 3.9. Conclusión

El paralelismo y la perpendicularidad tienen en diédrico expresiones gráficas inmediatas: proyecciones paralelas, trazas paralelas, proyecciones perpendiculares a las trazas. Con ellas, las distancias se reducen a la verdadera magnitud de un segmento perpendicular y los ángulos a la verdadera magnitud de un ángulo plano. Dominar estos "esquemas de resolución" permite afrontar cualquier problema métrico y preparar los métodos generales del tema siguiente.

**Bibliografía básica**
- Izquierdo Asensi, F. *Geometría descriptiva*. Madrid: Paraninfo.
- Rodríguez de Abajo, F. J. *Geometría descriptiva. Tomo I: Sistema diédrico*. San Sebastián: Donostiarra.
- Taibo Fernández, Á. *Geometría descriptiva y sus aplicaciones*. Madrid: Tébar Flores.
- Gordon, V. O. y Sementsov-Ogievski, M. A. *Curso de geometría descriptiva*. Moscú: Mir.

---

## 4. Tema 43. Sistema diédrico. Métodos: giros, abatimientos y cambios de plano. Verdaderas magnitudes

### Índice
1. Introducción y currículo.
2. Principio común de los métodos y concepto de verdadera magnitud.
3. Giros: elementos, giro del punto, de la recta y del plano. Aplicaciones.
4. Abatimientos: elementos, relación de afinidad, abatimiento del punto, de las trazas, de rectas y figuras. Desabatimiento.
5. Cambios de plano: cambio de plano vertical y horizontal; recta y plano en posiciones particulares.
6. Verdaderas magnitudes: segmentos, figuras planas y ángulos. Elección del método.
7. Aplicaciones en la técnica y el arte.
8. Aplicación didáctica.
9. Conclusión y bibliografía.

### 4.1. Introducción

Las figuras oblicuas se proyectan deformadas: un cuadrado inclinado aparece como un paralelogramo; un ángulo, mayor o menor de lo que es. Para medir sin cálculo, la geometría descriptiva dispone de tres **métodos** que transforman la posición relativa entre figura y planos de proyección: **giros** (se mueve la figura), **cambios de plano** (se mueven los planos de proyección) y **abatimientos** (se lleva el plano de la figura a coincidir con un plano de proyección). Los tres persiguen lo mismo: obtener **verdaderas magnitudes (VM)**.

**Currículo de Castilla y León.**
- **Dibujo Técnico II** (Decreto 40/2022), bloque B: "Sistema diédrico: Figuras contenidas en planos. **Abatimientos y verdaderas magnitudes, giros, cambios de plano y ángulos**. Aplicaciones". Criterio 3.2: "Resolver en sistema diédrico problemas geométricos mediante **abatimientos, giros y cambios de plano**, reflexionando sobre los métodos utilizados y los resultados obtenidos".
- **Dibujo Técnico Aplicado II**, bloque B: "Proyecciones diédricas de sólidos y espacios sencillos. Secciones planas. **Determinación de su verdadera magnitud**".
- En la oposición, los poliedros apoyados en planos oblicuos (por ejemplo, el hexaedro con arista BC paralela al segundo bisector, 2026; resumen no verificado) solo se resuelven con estos métodos.

> **Para el examen:** el criterio 3.2 pide "reflexionar sobre los métodos": incluye en el tema una **tabla comparativa** (qué se mueve, qué se conserva, cuándo conviene cada método). Es exactamente lo que demuestra "conocimiento científico" y "estructura".

### 4.2. Principio común y concepto de verdadera magnitud

**Verdadera magnitud** de un segmento, ángulo o figura plana es su medida real en el espacio. En proyección ortogonal, una figura se ve en VM **si y solo si es paralela** al plano de proyección. Por tanto, todos los métodos buscan una de estas dos posiciones:
1. **Paralela** a un plano de proyección → se ve en VM.
2. **Perpendicular** a un plano de proyección → la recta se ve como punto y el plano como recta (posición "de punta" o "de canto"), lo que simplifica intersecciones, distancias y ángulos.

Para pasar un **plano oblicuo** a posición paralela hacen falta, en general, **dos transformaciones**: primero a proyectante (de canto o vertical), después a paralelo (frontal u horizontal). Para pasar una **recta oblicua** a posición de punta, también dos: primero paralela, después perpendicular. El abatimiento hace el trabajo de las dos de una vez para figuras planas.

### 4.3. Giros

**Elementos.** Un giro queda definido por el **eje** (recta fija), el **sentido** y el **ángulo**. En diédrico se usan ejes **perpendiculares a un plano de proyección** (verticales o de punta), porque así las trayectorias son sencillas.

**Giro de un punto alrededor de un eje vertical e.** El punto describe una circunferencia en un plano horizontal:
- En **planta**: A' gira en una circunferencia de centro e' (el eje se proyecta como punto) y radio e'A'.
- En **alzado**: A'' se desplaza en una **paralela a la LT** (la cota no cambia).

Con eje de punta, lo mismo cambiando los papeles: en alzado el punto gira alrededor de e''; en planta se desplaza paralelo a la LT (el alejamiento no cambia).

**Giro de una recta.** Basta girar dos puntos con el mismo eje y el mismo ángulo. Truco: si el eje corta a la recta, ese punto queda fijo y basta girar otro. Aplicaciones:
- **Recta oblicua a frontal** (eje vertical): se gira hasta que r' sea paralela a LT; r'' girada está en VM y su ángulo con la LT es el ángulo de r con el PH.
- **Recta oblicua a vertical**: primero a frontal (eje vertical), después a vertical (eje de punta).

<svg xmlns="http://www.w3.org/2000/svg" width="260" height="215" viewBox="0 0 260 215">
  <line x1="10" y1="110" x2="250" y2="110" stroke="black" stroke-width="1.2"/>
  <line x1="60" y1="40" x2="150" y2="90" stroke="black" stroke-width="1.4"/>
  <line x1="60" y1="150" x2="150" y2="180" stroke="black" stroke-width="1.4"/>
  <path d="M 150 180 A 94.87 94.87 0 0 0 154.87 150" fill="none" stroke="black" stroke-width="0.8" stroke-dasharray="3,2"/>
  <line x1="60" y1="150" x2="154.87" y2="150" stroke="black" stroke-width="1"/>
  <line x1="60" y1="40" x2="154.87" y2="90" stroke="black" stroke-width="2.2"/>
  <line x1="150" y1="90" x2="154.87" y2="90" stroke="black" stroke-width="0.8"/>
  <g stroke="black" stroke-width="0.6" stroke-dasharray="3,3">
    <line x1="60" y1="20" x2="60" y2="150"/>
    <line x1="154.87" y1="90" x2="154.87" y2="150"/>
  </g>
  <circle cx="60" cy="150" r="2.5" fill="black"/>
  <g font-size="11" font-family="sans-serif">
    <text x="40" y="38">A''</text><text x="40" y="164">A'≡e'</text>
    <text x="134" y="84">B''</text><text x="152" y="194">B'</text>
    <text x="160" y="148">B'₁</text><text x="160" y="96">B''₁</text>
    <text x="64" y="20">e''</text><text x="94" y="58">VM</text>
    <text x="6" y="211">Fig. 7. Giro de eje vertical por A: AB pasa a frontal; A''B''₁ = VM</text>
  </g>
</svg>

**Giro de un plano** (eje vertical). Se elige el eje y se traza desde e' la **perpendicular a α₁**; su pie es el punto de la traza más próximo al eje. Al girar, la traza horizontal se mantiene **tangente** a la circunferencia de radio igual a esa distancia. Para completar el plano girado se gira también un punto de α₂ (o una horizontal del plano, cuya cota no cambia). Aplicaciones:
- **Plano oblicuo a de canto**: girar hasta que α₁ sea **perpendicular a la LT**.
- **Plano de canto a horizontal** (con eje de punta): la figura contenida queda en VM en planta.

> **Trampa típica:** al girar un plano, girar solo su traza horizontal y "trasladar" la vertical paralela a sí misma. La traza vertical cambia de dirección: hay que girar un punto que se conozca del plano (por ejemplo, el punto de α₂ sobre una horizontal) y redibujarla.

### 4.4. Abatimientos

**Definición.** Abatir un plano α es girarlo alrededor de una de sus rectas, la **charnela**, hasta hacerlo coincidir con un plano de proyección (o con un plano paralelo a él). La figura contenida en α aparece en **VM** en el plano de llegada. La operación inversa se llama **desabatimiento** (o restitución).

**Charnelas habituales.**
- La traza horizontal α₁ (abatimiento sobre el PH).
- La traza vertical α₂ (abatimiento sobre el PV).
- Una horizontal o frontal del plano (abatimiento sobre un plano horizontal o frontal auxiliar; útil si las trazas quedan fuera del papel).

**Relación de afinidad.** Entre la proyección horizontal de la figura y su abatimiento sobre el PH existe una **afinidad ortogonal** de **eje** la charnela α₁ y **dirección** perpendicular a ella (tema 37). Consecuencias: las rectas homólogas se cortan en la charnela; puntos homólogos están en perpendiculares a la charnela. Esta afinidad ahorra trabajo: abatido un punto, los demás se obtienen sin repetir el triángulo.

**Abatimiento de un punto A de α sobre el PH (pasos).**
1. Por A', trazar la **perpendicular a la charnela** α₁; su pie es M (centro de giro en planta).
2. Construir el triángulo rectángulo de catetos **MA'** y la **cota de A**; su hipotenusa es el **radio de giro** R (distancia real de A a la charnela).
3. Con centro en M y radio R, llevar el arco sobre la perpendicular: **A₀** es el punto abatido.

**Abatimiento de la traza vertical α₂.** Su punto N de la LT es fijo (está en la charnela). Se toma otro punto V de α₂; su abatido V₀ está en la perpendicular a α₁ por V' (en la LT) y a la distancia **NV₀ = NV** (la longitud real sobre la traza vertical). (α₂)₀ es la recta NV₀. Abatida la traza vertical, cualquier punto se abate por las **horizontales**: la horizontal abatida es paralela a α₁ y pasa por el abatimiento de su traza vertical.

<svg xmlns="http://www.w3.org/2000/svg" width="260" height="225" viewBox="0 0 260 225">
  <line x1="10" y1="110" x2="250" y2="110" stroke="black" stroke-width="1.2"/>
  <line x1="220" y1="110" x2="40" y2="30" stroke="black" stroke-width="1.4"/>
  <line x1="220" y1="110" x2="40" y2="180" stroke="black" stroke-width="1.4"/>
  <line x1="220" y1="110" x2="153.9" y2="197.2" stroke="black" stroke-width="1.4" stroke-dasharray="8,3"/>
  <line x1="110" y1="95.4" x2="187.1" y2="95.4" stroke="black" stroke-width="0.9"/>
  <line x1="187.1" y1="110" x2="110" y2="140" stroke="black" stroke-width="0.9"/>
  <line x1="198.3" y1="138.7" x2="121.2" y2="168.7" stroke="black" stroke-width="0.9" stroke-dasharray="5,2"/>
  <line x1="110" y1="140" x2="121.2" y2="168.7" stroke="black" stroke-width="0.7"/>
  <line x1="120" y1="110" x2="153.9" y2="197.2" stroke="black" stroke-width="0.5" stroke-dasharray="2,2"/>
  <g stroke="black" stroke-width="0.6" stroke-dasharray="3,3">
    <line x1="110" y1="95.4" x2="110" y2="140"/>
    <line x1="187.1" y1="95.4" x2="187.1" y2="110"/>
  </g>
  <g fill="black"><circle cx="110" cy="95.4" r="2"/><circle cx="110" cy="140" r="2"/><circle cx="121.2" cy="168.7" r="2.4"/><circle cx="153.9" cy="197.2" r="2"/></g>
  <g font-size="11" font-family="sans-serif">
    <text x="44" y="30">α₂</text><text x="40" y="194">α₁</text>
    <text x="160" y="206">(α₂)₀</text><text x="222" y="104">N</text>
    <text x="96" y="90">A''</text><text x="94" y="140">A'</text><text x="104" y="180">A₀</text>
    <text x="148" y="92">h''</text><text x="150" y="122">h'</text><text x="170" y="146">(h)₀</text>
    <text x="146" y="210">V₀</text>
    <text x="6" y="222">Fig. 8. Abatimiento de α sobre el PH: (α₂)₀ y punto A₀ por la horizontal</text>
  </g>
</svg>

**Casos sencillos.** Si el plano es **proyectante**, el abatimiento es inmediato: en un plano de canto abatido sobre el PH, cada punto se lleva con un arco de centro en el punto N (corte de α₂ con la LT) desde A'' hasta la LT y se baja una perpendicular hasta la paralela a LT por A'.

**Desabatimiento: construir una figura en un plano oblicuo.** Muy frecuente en la práctica: "dibujar las proyecciones de un pentágono regular de centro O contenido en α". Pasos: abatir el plano (o el dato conocido, por ejemplo el centro O); construir el polígono en VM en el abatimiento; **desabatir** por afinidad (perpendiculares a la charnela y rectas homólogas que se cortan en ella) para obtener la proyección horizontal; obtener la vertical por pertenencia (horizontales del plano).

> **Trampa típica:** llevar la **cota** directamente sobre la perpendicular a la charnela como si fuera el radio. El radio de giro es la **hipotenusa** del triángulo (distancia A'-charnela y cota), siempre mayor que la cota.

### 4.5. Cambios de plano

**Principio.** Se sustituye uno de los planos de proyección por otro nuevo, perpendicular al que se conserva, de modo que el elemento quede en posición particular respecto al nuevo sistema. Se dibuja una **nueva línea de tierra** (LT₁).

**Cambio de plano vertical** (se conserva el PH).
- La proyección horizontal no cambia: A'₁ = A'.
- La **cota se conserva**: la nueva proyección vertical A''₁ está en la perpendicular a LT₁ por A', a una distancia de LT₁ igual a la cota de A.
**Cambio de plano horizontal** (se conserva el PV): la proyección vertical no cambia y se conserva el **alejamiento**.

<svg xmlns="http://www.w3.org/2000/svg" width="260" height="250" viewBox="0 0 260 250">
  <line x1="10" y1="110" x2="250" y2="110" stroke="black" stroke-width="1.2"/>
  <line x1="40" y1="208.2" x2="240" y2="125.9" stroke="black" stroke-width="1.2"/>
  <line x1="80" y1="60" x2="80" y2="160" stroke="black" stroke-width="0.6" stroke-dasharray="3,3"/>
  <line x1="80" y1="160" x2="110.2" y2="233.4" stroke="black" stroke-width="0.6" stroke-dasharray="3,3"/>
  <g fill="black"><circle cx="80" cy="60" r="2.2"/><circle cx="80" cy="160" r="2.2"/><circle cx="110.2" cy="233.4" r="2.2"/></g>
  <g font-size="11" font-family="sans-serif">
    <text x="84" y="58">A''</text><text x="64" y="160">A'</text><text x="114" y="240">A''₁</text>
    <text x="230" y="104">LT</text><text x="216" y="128">LT₁</text>
    <text x="54" y="88">z</text><text x="104" y="210">z</text>
    <text x="6" y="246">Fig. 9. Cambio de plano vertical: A' se conserva; la cota z se lleva desde LT₁</text>
  </g>
</svg>

**Recta oblicua.**
1. **A frontal**: nueva LT₁ **paralela a r'**; r''₁ aparece en VM y forma con LT₁ el ángulo de r con el PH.
2. **A de punta**: segundo cambio (de plano horizontal) con LT₂ **perpendicular a r''₁**; la recta se proyecta como un punto. Así se resuelve la mínima distancia entre rectas que se cruzan y el ángulo diedro de dos planos (poniendo su arista de punta).

**Plano oblicuo.**
1. **A de canto**: nueva LT₁ **perpendicular a α₁**. La nueva traza vertical α₂₁ pasa por el corte de α₁ con LT₁ y por la nueva proyección de un punto conocido del plano (por ejemplo, el de una horizontal, que conserva su cota). El ángulo de α₂₁ con LT₁ es el ángulo del plano con el PH.
2. **A horizontal** (o frontal): segundo cambio, de plano horizontal, con LT₂ **paralela a α₂₁**: la figura queda en VM.

### 4.6. Verdaderas magnitudes y elección del método

**Comparación de métodos.**

| Método | Qué se mueve | Qué se conserva | Ventajas | Inconvenientes |
|---|---|---|---|---|
| **Giro** | La figura | Las proyecciones sobre el plano perpendicular al eje se mueven en circunferencias; la otra coordenada (cota o alejamiento) se mantiene | Intuitivo; útil para un solo segmento o para colocar un sólido | Superpone figura girada y original; hay que elegir bien el eje |
| **Abatimiento** | El plano de la figura (gira sobre su charnela) | La charnela; afinidad entre proyección y abatimiento | Da la VM de toda la figura plana de una vez; permite construir figuras en planos oblicuos | Solo para figuras planas; abatimiento y proyección pueden solaparse |
| **Cambio de plano** | Los planos de proyección | La proyección sobre el plano conservado y la coordenada correspondiente | Separa el dibujo nuevo del original; encadena cambios fácilmente; muy útil para sólidos | Requiere orden en la notación (LT₁, LT₂) |

**VM de segmentos**: método del triángulo (tema 42), giro a frontal u horizontal, cambio de plano con LT paralela a una proyección.
**VM de figuras planas**: abatimiento; o dos cambios de plano; o dos giros.
**VM de ángulos**: ángulo de dos rectas (abatir su plano); ángulo de recta con PH (giro a frontal); diedro (cambio de plano hasta poner la arista de punta: el ángulo de las dos trazas proyectadas es el diedro).

**Criterio de elección (resumen).** Un segmento aislado: triángulo o giro. Una figura plana en plano oblicuo: abatimiento. Sólido apoyado en un plano oblicuo, o problemas que piden ver una recta de punta: cambios de plano.

> **Para el examen:** termina el desarrollo con un caso integrador resuelto con los tres métodos (por ejemplo, la VM de un triángulo ABC), comprobando que se obtiene la misma figura. El tribunal valora que se compare y se justifique la elección (criterio 3.2 de Dibujo Técnico II).

### 4.7. Aplicaciones en la técnica y el arte

- **Estereotomía y carpintería**: las "plantillas" de cantería de los tratados de Vandelvira y Martínez de Aranda son, en lenguaje moderno, abatimientos de las caras de las dovelas para obtener su VM y trasladarla a la piedra.
- **Calderería y chapa**: VM de caras inclinadas de tolvas antes de desarrollarlas.
- **Arquitectura**: VM de faldones de cubiertas para calcular superficies de teja.
- **Diseño y arte**: la anamorfosis (Holbein, *Los embajadores*, 1533) y la perspectiva de techos (Andrea Pozzo, bóveda de San Ignacio, Roma, h. 1691-1694) se explican como proyecciones sobre planos no paralelos; los escultores que trabajan con planchas plegadas (Eduardo Chillida en sus *Gravitaciones* de papel, o Jorge Oteiza) necesitan VM de las caras para cortar el material.
- **CAD**: las vistas auxiliares y el "plano de trabajo" de los programas 3D son cambios de plano; las órdenes de girar el sistema de coordenadas (SCP) son giros.

### 4.8. Aplicación didáctica

**Situación de aprendizaje (Dibujo Técnico II): "La lámpara de papel".** El alumnado diseña una lámpara poliédrica con caras triangulares no regulares. Para cortar cada cara necesita su VM.
1. Cada grupo recibe las proyecciones diédricas de dos caras (triángulos en planos oblicuos).
2. Un miembro obtiene la VM por **abatimiento**, otro por **dos cambios de plano** y otro por **giros**; comparan resultados y tiempos.
3. Debate: ¿qué método conviene en cada caso? (criterio 3.2, "reflexionando sobre los métodos").
4. Construyen la lámpara y verifican que las caras encajan (la mejor prueba de que la VM era correcta).
5. Digital: comprobación en GeoGebra 3D o FreeCAD.
**Evaluación**: rúbrica de proceso, autoevaluación con plantilla de errores típicos (radio de giro, traza vertical girada). **Diversidad**: vídeos breves de cada método para repasar en casa (clase invertida); reto: construir en diédrico un hexágono regular en un plano oblicuo.

### 4.9. Conclusión

Giros, abatimientos y cambios de plano son tres caminos para un mismo fin: llevar la figura a una posición paralela o perpendicular a un plano de proyección y obtener así verdaderas magnitudes y posiciones simplificadas. El abatimiento, con su afinidad, es el método de las figuras planas; el cambio de plano, el de los sólidos y las rectas de punta; el giro, el más intuitivo. Saber elegir y justificar el método es lo que distingue el dominio del sistema diédrico.

**Bibliografía básica**
- Izquierdo Asensi, F. *Geometría descriptiva*. Madrid: Paraninfo.
- Rodríguez de Abajo, F. J. *Geometría descriptiva. Tomo I: Sistema diédrico*. San Sebastián: Donostiarra.
- Taibo Fernández, Á. *Geometría descriptiva y sus aplicaciones*. Madrid: Tébar Flores.
- Sánchez Gallego, J. A. *Geometría descriptiva. Sistemas de proyección cilíndrica*. Barcelona: Edicions UPC.
- Calvo López, J. *Stereotomy: Stone Construction and Geometry in Western Europe 1200-1900*. Cham: Springer, 2020.

---


## 5. Tema 44. Superficies radiadas. Secciones por planos, desarrollos y transformada

### Índice
1. Introducción y currículo.
2. Superficies: generación y clasificación. Superficies radiadas.
3. Representación de las superficies radiadas en el sistema diédrico: contorno aparente, visibilidad, punto sobre la superficie.
4. Secciones por planos: método general y métodos por afinidad y homología. Secciones del cono y del cilindro de revolución.
5. Verdadera magnitud de la sección.
6. Desarrollos: concepto de superficie desarrollable; desarrollo del cilindro y del cono, rectos y oblicuos.
7. La transformada de una sección. Tangente en la transformada. Geodésicas y hélice.
8. Aplicaciones en la técnica, el diseño y el arte.
9. Aplicación didáctica.
10. Conclusión y bibliografía.

### 5.1. Introducción

Una lámpara de chapa, un embudo, el codo de una chimenea, el cucurucho de un helado o la cubierta cónica de un palomar terracampino son **superficies radiadas**: superficies engendradas por una recta que pasa siempre por un punto fijo. Son las más sencillas después del plano y, sobre todo, son **desarrollables**: se pueden extender sobre un plano sin romperse ni arrugarse. Por eso es posible fabricarlas con papel, cartón o chapa a partir de un patrón plano. Este tema enlaza tres operaciones encadenadas: **cortar** la superficie por un plano (sección), **extenderla** sobre el plano (desarrollo) y **llevar la sección al desarrollo** (transformada). Es exactamente el proceso de un calderero que fabrica un tubo cortado en bisel o de una diseñadora que traza el troquel de un envase cilíndrico.

**Currículo de Castilla y León (LOMLOE).**
- **Dibujo Técnico II** (Decreto 40/2022), bloque B *Geometría proyectiva*: "Representación de cuerpos de revolución rectos: cilindros y conos". Criterio 3.3: "Representar cuerpos geométricos y de revolución aplicando los fundamentos del sistema diédrico, determinando las relaciones métricas entre sus elementos, las secciones planas principales y la verdadera magnitud o desarrollo de las superficies que los conforman".
- **Dibujo Técnico Aplicado a las Artes Plásticas y al Diseño II**, bloque B: "Proyecciones diédricas de sólidos y espacios sencillos. Secciones planas. Determinación de su verdadera magnitud".
- **Dibujo Técnico Aplicado I**, bloque B: "Perspectivas isométrica y caballera. Iniciación al diseño de packaging".
- **EPVA, 3.º ESO** (Decreto 39/2022): saber "Formas tridimensionales en el plano. Las proyecciones" y saber "Técnicas básicas de expresión gráfico-plástica en tres dimensiones".

> **Para el examen:** define "superficie radiada" en la primera página y relaciona sus dos variantes (vértice propio: cónicas y piramidales; vértice impropio: cilíndricas y prismáticas). Esa simetría conceptual ordena todo el tema: lo que en el cilindro se hace por **afinidad**, en el cono se hace por **homología**. Es la "estructura" que puntúa el 30 % en los criterios de 2026 (no verificado contra el acta).

### 5.2. Superficies: generación y clasificación

Una **superficie** puede entenderse como el lugar de las posiciones de una línea (la **generatriz**) que se mueve según una ley, normalmente apoyándose en otra línea fija (la **directriz**).

| Tipo | Generatriz | Ejemplos |
|---|---|---|
| **Regladas desarrollables** | Recta; dos generatrices infinitamente próximas son coplanarias | Cono, cilindro, superficie de arista de retroceso (helicoide desarrollable) |
| **Regladas alabeadas** | Recta; dos generatrices próximas se cruzan | Hiperboloide de una hoja, paraboloide hiperbólico, conoide, helicoide recto |
| **No regladas (curvas)** | Curva | Esfera, toro, elipsoide |
| **Poliédricas** | Plana a trozos | Pirámide, prisma, poliedros |

**Superficie radiada** es la superficie reglada engendrada por una recta que pasa por un punto fijo **V (vértice)** y se apoya en una directriz.
- Si V es un **punto propio** y la directriz es una curva, la superficie es **cónica**; si la directriz es un polígono, **piramidal**.
- Si V es **impropio** (todas las generatrices son paralelas a una dirección), la superficie es **cilíndrica**; con directriz poligonal, **prismática**.

El cilindro es, por tanto, un cono de vértice en el infinito, idea que viene de Desargues (1639) y que permite tratar ambos con los mismos razonamientos. Toda superficie radiada es **desarrollable**: dos generatrices próximas pasan por el mismo vértice, luego están en un plano.

**Cono y cilindro de revolución.** Si la directriz es una circunferencia y el vértice está en la perpendicular a su plano por el centro, el cono es **recto (de revolución)**; si no, **oblicuo**. Del mismo modo, el cilindro es recto si las generatrices son perpendiculares al plano de la directriz circular. El cono de revolución se caracteriza por su **semiángulo en el vértice** α (ángulo entre eje y generatriz).

> **Trampa típica:** llamar "cilindro oblicuo" a un cilindro recto inclinado respecto a los planos de proyección. Recto u oblicuo es una propiedad de la superficie (relación entre generatrices y sección recta), no de su posición. Un cilindro de revolución con el eje inclinado sigue siendo recto; su base apoyada en el PH, en cambio, ya no sería una circunferencia, sino una elipse.

**Elementos.** Vértice, eje (en las de revolución), directriz o base, generatrices, **sección recta** (sección perpendicular a las generatrices del cilindro), **plano tangente** (contiene una generatriz y es tangente a lo largo de toda ella; en el cono pasa por el vértice).

### 5.3. Representación en el sistema diédrico

**Datos.** Una superficie radiada queda definida por su vértice (o la dirección de sus generatrices) y su directriz, que normalmente se apoya en un plano de proyección (base en el PH).

**Contorno aparente.** Es la línea que separa lo visto de lo oculto en cada proyección. En el cono con base en el PH:
- En **planta**: las generatrices de contorno son las tangentes desde V' a la base. Si V' cae dentro de la base (cono recto), no hay contorno en planta: se ve toda la superficie lateral.
- En **alzado**: son las generatrices que pasan por los puntos extremos de la base respecto a la LT (en el cono recto, las generatrices frontales, que forman el triángulo isósceles del alzado).

En el cilindro, las generatrices de contorno son las tangentes a la base paralelas a la dirección de las generatrices.

**Punto sobre la superficie.** Un punto pertenece a la superficie si está en una de sus generatrices. Para situar P dado P'': trazar la generatriz V''P'' hasta la base; obtener en planta el punto de la base (hay dos soluciones, una vista y otra oculta) y unirlo con V'. P' está en esa generatriz, en la línea de referencia de P''.

**Visibilidad.** En alzado se ve la mitad de la superficie más próxima al observador (mayor alejamiento); el contorno aparente marca el cambio. En planta, la mitad con más cota.

### 5.4. Secciones por planos

**Método general (de las generatrices).** Se trazan varias generatrices y se halla la intersección de cada una con el plano secante mediante un plano auxiliar proyectante (tema 41). Uniendo los puntos con plantilla de curvas se obtiene la sección. Es lento pero universal.

**Método del plano proyectante.** Si el plano secante es **proyectante** (de canto o vertical), la sección se ve directamente como un segmento en la proyección en que el plano es recta: basta referir los puntos de corte de cada generatriz a la otra proyección. Si el plano es oblicuo, conviene un **cambio de plano** que lo ponga de canto (tema 43).

**Método de la afinidad (cilindro).** La base (en el PH) y la proyección horizontal de la sección son figuras **afines**: el eje de afinidad es la **traza horizontal α₁** del plano secante (recta común al plano de la base y al de la sección), y la dirección de afinidad es la de las **proyecciones horizontales de las generatrices**. Basta hallar un punto de la sección (con un plano auxiliar) para tener el par de puntos afines y construir todos los demás.

**Método de la homología (cono).** En el cono, la base y la proyección de la sección son **homológicas**: centro de homología, la proyección del **vértice V'**; eje, la traza **α₁**; un par de puntos homólogos se obtiene con una generatriz cualquiera. Con la homología se trazan también tangentes, asíntotas y ejes de la cónica sección (las asíntotas de la hipérbola son las homólogas de las tangentes a la base en los puntos donde la base corta a la recta límite).

**Construcción paso a paso: sección de un cono recto por un plano de canto.**
1. Dibujar el cono: base circular en el PH (planta: circunferencia de centro O'; alzado: segmento sobre la LT) y vértice V (V' ≡ O'; V'' a la altura h).
2. Trazar la traza vertical α₂ del plano de canto (recta que corta al contorno del alzado) y su traza horizontal α₁, perpendicular a la LT.
3. Dividir la base en 12 partes iguales y dibujar las 12 generatrices en las dos proyecciones.
4. En el alzado, cada generatriz V''n'' corta a α₂ en un punto n''₁ (el plano es de canto: la sección está sobre α₂).
5. Referir cada n''₁ a la planta por su línea de referencia hasta cortar la generatriz V'n' correspondiente: punto n'₁.
6. Puntos que hay que obtener siempre: los de las **generatrices de contorno** del alzado (extremos del eje mayor de la elipse en este caso) y el **punto medio del segmento de α₂** dentro del contorno, que da el **eje menor**. El eje menor no se puede referir directamente a una generatriz: se obtiene con el paralelo (circunferencia horizontal) que pasa por ese punto; su radio se mide en el alzado.
7. Unir los puntos en planta con curva continua. Comprobar la afinidad/homología: la recta que une dos puntos de la base y la que une sus homólogos de la sección se cortan sobre α₁.
8. Visibilidad: la elipse se ve entera en planta si se retira la parte superior del cono (tronco).

**Secciones del cono de revolución (cónicas).** Sea α el semiángulo del cono y β el ángulo que forma el plano secante con el eje:
| Posición del plano (que no pasa por V) | Sección |
|---|---|
| Perpendicular al eje (β = 90°) | Circunferencia |
| β > α (corta a todas las generatrices) | **Elipse** |
| β = α (paralelo a una generatriz) | **Parábola** |
| β < α (paralelo a dos generatrices) | **Hipérbola** |
| Plano que pasa por V | Punto, una generatriz (plano tangente) o dos generatrices |

La demostración clásica de los focos es la de **Germinal Pierre Dandelin** (1822): las dos esferas inscritas en el cono y tangentes al plano lo tocan en los **focos** de la elipse, y sus planos de contacto con el cono cortan al secante en las **directrices**. Es la mejor manera de enlazar este tema con el 39 (curvas cónicas) del módulo de geometría plana.

**Secciones del cilindro de revolución.** Plano perpendicular a las generatrices: circunferencia (sección recta). Plano oblicuo a ellas: **elipse** de eje menor igual al diámetro 2r y eje mayor 2r / sen φ (φ, ángulo entre plano y generatrices). Plano paralelo a las generatrices: **dos generatrices** (o una, si es tangente).

> **Trampa típica:** dibujar la sección de un cilindro "a ojo" con un óvalo. La sección es una elipse; el óvalo de cuatro centros no es una elipse y el tribunal lo considera resultado incorrecto (60 % del ejercicio práctico, criterios 2026, no verificado).

### 5.5. Verdadera magnitud de la sección

La sección está contenida en el plano secante; su VM se obtiene **abatiendo** ese plano sobre un plano de proyección (tema 43). Si el plano es de canto, se abate alrededor de α₁ o se hace un cambio de plano con LT paralela a α₂: la VM se dibuja llevando, a partir de la nueva LT, los alejamientos de cada punto. Entre la proyección horizontal de la sección y su abatimiento existe una **afinidad** de eje α₁ y dirección perpendicular a él, lo que permite comprobar el trazado.

**Ejemplo numérico (para autocorregirse).** Cilindro recto de radio 30 mm cortado por un plano de canto que forma 60° con el PH (luego 30° con las generatrices verticales): la sección es una elipse de semieje menor 30 mm y semieje mayor 30 / sen 30° = **60 mm**. En planta se ve la circunferencia de radio 30 (la sección se proyecta sobre la base); en VM, la elipse de 120 × 60 mm.

### 5.6. Desarrollos

**Desarrollo** de una superficie es la figura plana que se obtiene al extenderla sobre un plano sin estiramientos ni roturas. Se conservan **longitudes de las líneas trazadas en ella, ángulos y áreas** (el desarrollo es una isometría). Solo son desarrollables las superficies regladas cuyas generatrices próximas son coplanarias: radiadas y de arista de retroceso. La esfera y el resto de superficies de doble curvatura no lo son: se desarrollan de forma **aproximada** (husos de un globo terráqueo, gajos de un balón).

Leonhard **Euler** estudió en 1772 qué sólidos tienen superficie extensible sobre un plano, y Gaspard **Monge** desarrolló la teoría de las superficies desarrollables en sus trabajos de las décadas de 1770-1780 (fechas exactas no verificadas).

**Cilindro recto de revolución.** Desarrollo de la superficie lateral: **rectángulo** de base 2πr (rectificación de la circunferencia) y altura h (las generatrices, en VM). Con las bases, se añaden dos círculos tangentes al rectángulo. Rectificación gráfica aproximada: dividir la circunferencia en 12 partes y llevar 12 cuerdas (error por defecto de 1,1 %), o usar el método de Kochanski para la semicircunferencia.

**Cono recto de revolución.** Desarrollo lateral: **sector circular** de radio la generatriz g y ángulo
**θ = 360° · r / g**
porque el arco del sector (g · θ en radianes) debe medir 2πr. Ejemplo: r = 20 mm, g = 60 mm → θ = 120°.

<svg xmlns="http://www.w3.org/2000/svg" width="420" height="190" viewBox="0 0 420 190">
  <polygon points="60,20 20,133.1 100,133.1" fill="none" stroke="black" stroke-width="1.4"/>
  <line x1="60" y1="20" x2="60" y2="133.1" stroke="black" stroke-width="0.6" stroke-dasharray="6,3"/>
  <line x1="290" y1="20" x2="393.9" y2="80" stroke="black" stroke-width="1.4"/>
  <line x1="290" y1="20" x2="186.1" y2="80" stroke="black" stroke-width="1.4"/>
  <path d="M 393.9 80 A 120 120 0 0 1 186.1 80" fill="none" stroke="black" stroke-width="1.4"/>
  <path d="M 304 28.1 A 16 16 0 0 1 276 28.1" fill="none" stroke="black" stroke-width="0.8"/>
  <g font-size="11" font-family="sans-serif">
    <text x="64" y="16">V''</text><text x="28" y="80">g</text><text x="52" y="148">2r</text>
    <text x="296" y="16">V</text><text x="280" y="54">θ</text><text x="340" y="45">g</text>
    <text x="250" y="156">arco = 2πr</text>
    <text x="6" y="182">Fig. 10. Cono recto (r = 20, g = 60, escala 2:1) y su desarrollo: sector de θ = 120°</text>
  </g>
</svg>

**Construcción paso a paso del desarrollo del cono recto.**
1. Obtener la generatriz en VM: en el alzado, la generatriz de contorno ya es frontal y está en VM.
2. Calcular θ = 360° · r / g o, gráficamente, dividir la base en 12 partes y llevar 12 cuerdas sobre un arco de radio g (aproximado).
3. Dibujar el sector con centro V y radio g; numerar las generatrices 0, 1, 2... 12 en el desarrollo (las mismas que en la planta).
4. Añadir la base (círculo tangente al arco en un punto) si se pide el desarrollo total.

**Cono oblicuo: método de triangulación.** Las generatrices tienen longitudes distintas.
1. Dividir la base en n partes (12 como mínimo) y trazar las generatrices.
2. Hallar la **VM de cada generatriz** por giro alrededor de un eje vertical que pase por V: cada generatriz gira hasta hacerse frontal; su alzado girado es la VM (tema 43). Se hace en una sola figura auxiliar (el "abanico de VM").
3. En el desarrollo, construir triángulos sucesivos V-1-2, V-2-3... con dos lados iguales a las VM de las generatrices y el tercero igual a la **cuerda** de la base (en VM si la base está en el PH).
4. Unir los extremos con curva continua (no con poligonal).

**Cilindro oblicuo: método de la sección recta.**
1. Cortar el cilindro por un plano perpendicular a las generatrices (**sección recta**); hallar su VM (abatimiento o cambio de plano).
2. Rectificar la sección recta sobre una recta del papel: en el desarrollo es un **segmento rectilíneo** (las generatrices son perpendiculares a ella y quedan perpendiculares en el desarrollo).
3. Por cada punto de división levantar perpendiculares y llevar a cada lado las longitudes en VM de los trozos de generatriz hasta las bases.
4. Unir los extremos: las bases se transforman en curvas.

### 5.7. La transformada de una sección

**Transformada** de una línea trazada sobre una superficie es la línea en que se convierte al desarrollar la superficie. En la práctica, la **transformada de la sección plana** es la curva por la que hay que cortar la chapa para obtener el tronco de cono o de cilindro.

**Transformada de la sección del cilindro recto por un plano oblicuo.** Si el plano forma un ángulo con las generatrices, la altura de cada punto de la sección sobre la base varía con el coseno del ángulo central: la transformada es una **sinusoide** (un periodo en el desarrollo 2πr). Tiene **puntos de inflexión** en las generatrices de los extremos del eje menor de la elipse, máximo y mínimo en las de los extremos del eje mayor.

<svg xmlns="http://www.w3.org/2000/svg" width="400" height="195" viewBox="0 0 400 195">
  <rect x="20" y="40" width="80" height="120" fill="none" stroke="black" stroke-width="1.2"/>
  <line x1="12" y1="136" x2="108" y2="64" stroke="black" stroke-width="1"/>
  <line x1="20" y1="130" x2="100" y2="70" stroke="black" stroke-width="2"/>
  <rect x="130" y="40" width="251.3" height="120" fill="none" stroke="black" stroke-width="1.2"/>
  <polyline fill="none" stroke="black" stroke-width="2" points="130.0,130.0 135.2,129.7 140.5,129.0 145.7,127.7 150.9,126.0 156.2,123.8 161.4,121.2 166.7,118.3 171.9,115.0 177.1,111.5 182.4,107.8 187.6,103.9 192.8,100.0 198.1,96.1 203.3,92.2 208.5,88.5 213.8,85.0 219.0,81.7 224.2,78.8 229.5,76.2 234.7,74.0 240.0,72.3 245.2,71.0 250.4,70.3 255.7,70.0 260.9,70.3 266.1,71.0 271.4,72.3 276.6,74.0 281.8,76.2 287.1,78.8 292.3,81.7 297.6,85.0 302.8,88.5 308.0,92.2 313.3,96.1 318.5,100.0 323.7,103.9 329.0,107.8 334.2,111.5 339.4,115.0 344.7,118.3 349.9,121.2 355.1,123.8 360.4,126.0 365.6,127.7 370.9,129.0 376.1,129.7 381.3,130.0"/>
  <g stroke="black" stroke-width="0.5" stroke-dasharray="3,3">
    <line x1="192.8" y1="40" x2="192.8" y2="160"/>
    <line x1="255.7" y1="40" x2="255.7" y2="160"/>
    <line x1="318.5" y1="40" x2="318.5" y2="160"/>
  </g>
  <g font-size="11" font-family="sans-serif">
    <text x="104" y="60">α₂</text><text x="4" y="176">alzado</text>
    <text x="226" y="176">2πr (desarrollo)</text>
    <text x="196" y="112">I</text><text x="321" y="112">I</text>
    <text x="4" y="190">Fig. 11. Cilindro recto cortado por un plano de canto; transformada: sinusoide (I, inflexión)</text>
  </g>
</svg>

**Construcción paso a paso de la transformada (cilindro o cono).**
1. Dibujar el desarrollo y numerar en él las generatrices igual que en la planta.
2. Para cada generatriz n, medir en VM la distancia desde la base (cilindro) o desde el vértice (cono) hasta el punto n₁ de la sección.
   - Cilindro recto: la altura del punto se lee directamente en el alzado.
   - Cono recto: la generatriz Vn no está en VM en el alzado; se lleva el punto n₁ horizontalmente hasta la **generatriz de contorno** (que sí está en VM) y se mide allí la distancia V-n₁ (equivale a un giro alrededor del eje).
   - Cono oblicuo: sobre el abanico de VM, girando cada punto n₁ con su generatriz.
3. Llevar esas distancias sobre las generatrices del desarrollo y unir con curva continua.
4. Comprobar los puntos singulares: los de contorno, los extremos de los ejes y los de tangencia con el desarrollo de la base.

**Tangente en un punto de la transformada.** Como el desarrollo conserva ángulos y longitudes, el triángulo formado por la tangente a la sección en P, la generatriz de P y la tangente a la base en el pie de la generatriz se desarrolla en verdadera magnitud. Construcción: hallar el punto T donde la tangente a la sección corta al plano de la base (está sobre α₁ y sobre la tangente a la directriz); en el desarrollo, llevar desde el pie de la generatriz, sobre la tangente a la base desarrollada, la distancia en VM hasta T; la recta P-T es la tangente a la transformada.

**Geodésicas.** La línea más corta entre dos puntos de una superficie desarrollable se transforma en una **recta** del desarrollo. Por eso la **hélice cilíndrica** (la línea de una escalera de caracol o del filete de un tornillo) se desarrolla según una recta inclinada: un rectángulo de base 2πr y altura el **paso** p tiene por diagonal una espira. Su ángulo de inclinación cumple tan i = p / 2πr.

> **Para el examen:** añade al tema la propiedad "la transformada de la sección recta de un cilindro es una recta, y la de un paralelo de un cono recto, un arco de circunferencia". Son dos comprobaciones rápidas de que se entiende qué es un desarrollo, y el tribunal las agradece en el apartado de "conocimiento científico".

### 5.8. Aplicaciones

- **Calderería y climatización**: codos de tubería formados por tramos cilíndricos (cortes en bisel cuya transformada es la sinusoide), reducciones cónicas, tolvas y campanas extractoras. El patrón se traza con las construcciones de este tema.
- **Diseño industrial y packaging**: envases cilíndricos y cónicos (vasos de papel, cucuruchos, tubos de cartón), lámparas de pantalla cónica. Los programas de chapa de CAD (*sheet metal*) automatizan el desarrollo, pero el diseñador necesita entenderlo para prever solapas y uniones.
- **Arquitectura**: cubiertas cónicas de torres y palomares de Tierra de Campos; bóvedas de cañón (cilíndricas) del románico castellano; las superficies regladas alabeadas de Gaudí (paraboloides e hiperboloides en la Sagrada Familia) o de Félix Candela son, por contraste, **no desarrollables**: buen ejemplo para distinguir reglada de desarrollable.
- **Arte**: Paul Cézanne recomendaba "tratar la naturaleza por el cilindro, la esfera y el cono" (carta a Émile Bernard, 15 de abril de 1904); Fernand Léger hizo del cilindro un motivo del "tubismo" (*Contraste de formas*, 1913). En la Bauhaus, **Josef Albers** enseñó en el curso preliminar ejercicios de plegado y curvado de papel que exploran superficies desarrollables.
- **Cartografía**: las proyecciones cilíndricas (Mercator, 1569) y cónicas proyectan el globo sobre un cilindro o un cono tangente que después se "desarrolla": el nombre técnico viene de aquí.

### 5.9. Aplicación didáctica

**Situación de aprendizaje (Dibujo Técnico II o Dibujo Técnico Aplicado II): "Ilumina tu aula".** Cada grupo diseña una lámpara de pantalla cónica o cilíndrica cortada en bisel, para fabricarla en cartulina.
1. **Activación**: observar lámparas, embudos y codos de tubería del centro; formular la pregunta "¿cómo se corta la chapa para que encaje?".
2. **Representación**: dibujar en diédrico el cono o cilindro y el plano de corte (criterio 3.3).
3. **Sección y VM**: obtener la elipse en VM (abatimiento).
4. **Desarrollo y transformada**: trazar el patrón a escala 1:1, con solapas de pegado.
5. **Fabricación y verificación**: si el bisel encaja con el plano de apoyo, la transformada es correcta (autoevaluación objetiva).
6. **Digital**: comprobar el desarrollo con una herramienta de chapa en un programa CAD libre (por ejemplo, el banco de trabajo de chapa de FreeCAD) o en GeoGebra 3D (competencia específica 5).

**Evaluación**: rúbrica con indicadores de precisión, proceso visible (criterio 3.6, "rigor gráfico") y funcionalidad del prototipo. **Atención a la diversidad** (DUA): plantillas con las 12 generatrices ya trazadas para quien lo necesite; reto ampliado con un cono oblicuo (triangulación) o con la hélice de una rampa. **Interdisciplinariedad**: Matemáticas (trigonometría, función seno), Tecnología e Ingeniería (chapa), Física (luz).

### 5.10. Conclusión

Las superficies radiadas reúnen en un solo concepto el cono y el cilindro, la pirámide y el prisma: rectas que pasan por un punto, propio o impropio. Por esa razón comparten métodos (homología o afinidad para las secciones) y la propiedad que las hace tan útiles: son desarrollables. Sección, desarrollo y transformada son tres pasos de un mismo proceso, el que lleva de la idea al patrón de corte, y explican por qué la geometría descriptiva sigue siendo imprescindible en la industria, el diseño y la fabricación digital.

**Bibliografía básica**
- Izquierdo Asensi, F. *Geometría descriptiva*. Madrid: Paraninfo.
- Izquierdo Asensi, F. *Geometría descriptiva superior y aplicada*. Madrid: Paraninfo.
- Taibo Fernández, Á. *Geometría descriptiva y sus aplicaciones*. Madrid: Tébar Flores.
- Monge, G. *Géométrie descriptive*. París, 1799.
- Hilbert, D. y Cohn-Vossen, S. *Geometry and the Imagination*. Nueva York: Chelsea, 1952 (original alemán de 1932).
- Pottmann, H.; Asperl, A.; Hofer, M. y Kilian, A. *Architectural Geometry*. Exton: Bentley Institute Press, 2007.

---

## 6. Tema 45. Los poliedros en los sistemas de representación

### Índice
1. Introducción y currículo.
2. Concepto, elementos y clasificación de los poliedros. Teorema de Euler.
3. Poliedros regulares: existencia, dualidad, relaciones métricas e inscripciones.
4. Otros poliedros: arquimedianos, estrellados de Kepler-Poinsot, prismas, pirámides y antiprismas.
5. Representación en el sistema diédrico: posiciones características; poliedros apoyados en planos oblicuos; visibilidad.
6. Representación en sistemas axonométricos y en perspectiva cónica.
7. Representación en planos acotados.
8. Los poliedros en el arte, la arquitectura y la ciencia.
9. Aplicación didáctica.
10. Conclusión y bibliografía.

### 6.1. Introducción

El cubo es probablemente la primera forma tridimensional que dibuja cualquier alumno, y el icosaedro truncado es el balón de fútbol que tiene en la mochila. Los poliedros son los sólidos más sencillos de definir (sus caras son polígonos planos) y por eso son el banco de pruebas de todos los sistemas de representación: si un sistema representa bien un cubo, representa bien una casa. Además, son el ejercicio más repetido de la parte práctica de la oposición en Castilla y León: tetraedro regular (2024, turnos 1 y 2), hexaedro circunscrito a una esfera (2024, turno 5), octaedro regular y hexaedro con una arista paralela al segundo bisector (2026) (enunciados según el resumen de los tribunales, no verificado contra el PDF).

**Currículo de Castilla y León (LOMLOE).**
- **Dibujo Técnico II** (Decreto 40/2022), bloque B: "Representación de cuerpos geométricos: prismas y pirámides. [...] Representación de poliedros regulares: tetraedro, hexaedro y octaedro". Criterio 3.3 (cuerpos geométricos, relaciones métricas, secciones, VM y desarrollos) y criterio 3.4: "Recrear la realidad tridimensional mediante la representación de sólidos en perspectivas axonométrica y cónica".
- **Dibujo Técnico Aplicado a las Artes Plásticas y al Diseño II**, bloque B: "Estructuras poliédricas. Los sólidos platónicos. Aplicación en la Arquitectura y el diseño".
- **Dibujo Técnico I**, criterio 3.5: "Dibujar perspectivas de formas tridimensionales a partir de piezas reales o definidas por sus proyecciones ortogonales".
- **EPVA, 3.º ESO**: "Las formas geométricas en el arte y en el entorno" y "Formas tridimensionales en el plano. Las proyecciones. Los sistemas de representación".

> **Para el examen:** el tribunal de 2026 puntuó la parte práctica con un 60 % para el resultado correcto (no verificado). En el tema escrito, una **tabla de relaciones métricas** de los poliedros regulares (altura, diagonal, distancia entre aristas opuestas) demuestra que sabes resolver esos problemas; añádela siempre.

### 6.2. Concepto, elementos y clasificación

**Poliedro** es el cuerpo limitado por polígonos planos (caras) de modo que cada lado pertenece exactamente a dos caras. Elementos:
- **Caras** (C), **aristas** (A) y **vértices** (V).
- **Ángulo diedro**: el que forman dos caras contiguas.
- **Ángulo poliedro** (triedro, tetraedro...): el formado por las caras que concurren en un vértice. La suma de los ángulos planos de las caras en un vértice de un poliedro convexo es **menor que 360°** (si fuera 360°, las caras serían planas: un mosaico).
- **Diagonales**: segmentos que unen vértices no situados en la misma cara.

**Clasificación.** Convexos y cóncavos; regulares (caras polígonos regulares iguales y ángulos poliedros iguales) e irregulares; prismas, pirámides, antiprismas y otros.

**Teorema de Euler.** En todo poliedro convexo (y en todo poliedro topológicamente equivalente a una esfera):
**C + V = A + 2**
Euler lo comunicó a Goldbach en 1750 y lo publicó en 1758; René Descartes había obtenido un resultado equivalente (manuscrito de hacia 1630, publicado en el siglo XIX). Comprobación con el cubo: 6 + 8 = 12 + 2.

### 6.3. Poliedros regulares

**Existencia de solo cinco.** En cada vértice deben concurrir al menos tres caras y la suma de sus ángulos ha de ser menor que 360°:
- Triángulos equiláteros (60°): 3, 4 o 5 por vértice → tetraedro, octaedro, icosaedro (6 × 60° = 360° ya es plano).
- Cuadrados (90°): 3 → hexaedro (cubo).
- Pentágonos (108°): 3 → dodecaedro.
- Hexágonos (120°): 3 × 120° = 360°: imposible.

Platón los asoció a los elementos en el *Timeo* (h. 360 a. C.) —de ahí "sólidos platónicos"— y **Euclides** demostró en el libro XIII de los *Elementos* (h. 300 a. C.) que no hay más.

| Poliedro | Caras | C | V | A | Caras por vértice | Diedro | Dual |
|---|---|---|---|---|---|---|---|
| Tetraedro | Triángulos | 4 | 4 | 6 | 3 | 70,53° | Tetraedro |
| Hexaedro | Cuadrados | 6 | 8 | 12 | 3 | 90° | Octaedro |
| Octaedro | Triángulos | 8 | 6 | 12 | 4 | 109,47° | Hexaedro |
| Dodecaedro | Pentágonos | 12 | 20 | 30 | 3 | 116,57° | Icosaedro |
| Icosaedro | Triángulos | 20 | 12 | 30 | 5 | 138,19° | Dodecaedro |

**Dualidad.** Uniendo los centros de las caras de un poliedro regular se obtiene su **dual**: los vértices de uno corresponden a las caras del otro, y tienen el mismo número de aristas. El tetraedro es autodual.

**Relaciones métricas** (arista a). Son la llave de los problemas de la parte práctica:
| Poliedro | Dato | Valor |
|---|---|---|
| Tetraedro | Altura (vértice-cara opuesta) | a·√6/3 ≈ 0,816 a |
| Tetraedro | Distancia mínima entre aristas opuestas | a·√2/2 ≈ 0,707 a |
| Tetraedro | Radio de la esfera circunscrita / inscrita | a·√6/4 / a·√6/12 |
| Hexaedro | Diagonal de cara / diagonal del cubo | a·√2 / a·√3 |
| Hexaedro | Radio esfera inscrita / circunscrita | a/2 / a·√3/2 |
| Octaedro | Diagonal (vértices opuestos) | a·√2 |
| Octaedro | Distancia entre caras opuestas | a·√6/3 ≈ 0,816 a |
| Dodecaedro e icosaedro | Diagonal de cara del dodecaedro | a·φ (φ = 1,618...) |

**Secciones principales** (planos de simetría que contienen elementos notables): la del tetraedro por una arista y el punto medio de la opuesta es un **triángulo isósceles** de lados a, a√3/2, a√3/2, que contiene la altura y la distancia entre aristas opuestas; la del cubo por dos aristas opuestas es un **rectángulo** a × a√2, que contiene la diagonal a√3; la del octaedro por cuatro vértices es un **cuadrado** de lado a, y la que pasa por dos vértices opuestos y por los puntos medios de dos aristas opuestas es un **rombo** de diagonales a√2 y a y lados a√3/2 (las apotemas de las caras), cuya altura es la distancia entre caras opuestas. Estas secciones son las que se dibujan aparte para obtener alturas y distancias.

**Inscripciones.** El **tetraedro** se inscribe en el cubo uniendo diagonales de caras que no se cortan (su arista es a√2); el **octaedro** se inscribe en el cubo uniendo los centros de las caras (dualidad); el cubo, en el dodecaedro, con aristas que son diagonales de las caras pentagonales.

> **Trampa típica:** confundir la **altura** del tetraedro (0,816 a) con la **apotema** de una cara (altura del triángulo, a√3/2 ≈ 0,866 a). En la sección principal aparecen las dos: la apotema es el lado inclinado y la altura del tetraedro, la perpendicular desde el vértice a la base.

### 6.4. Otros poliedros

- **Arquimedianos (semirregulares)**: caras regulares de dos o más tipos y vértices iguales; son **13** (prismas y antiprismas aparte). Los describió Arquímedes según Pappo, y Kepler los reconstruyó en *Harmonices mundi* (1619). Muchos se obtienen **truncando** los platónicos: el icosaedro truncado (12 pentágonos y 20 hexágonos) es el balón clásico; el cuboctaedro, el octaedro truncado...
- **Estrellados regulares de Kepler-Poinsot**: cuatro. Kepler describió dos en 1619 (pequeño y gran dodecaedro estrellado) y Louis Poinsot los otros dos en 1809 (gran dodecaedro y gran icosaedro). Cauchy demostró en 1813 que no hay más.
- **Prismas**: dos bases iguales y paralelas y caras laterales paralelogramos; rectos u oblicuos; regulares si son rectos de base regular.
- **Pirámides**: una base y caras laterales triangulares que concurren en el vértice; rectas, oblicuas, regulares; **tronco de pirámide**.
- **Antiprismas**: dos bases iguales giradas y caras laterales triangulares (el octaedro es un antiprisma triangular).

Prismas y pirámides son las **superficies radiadas poliédricas** del tema 44: lo dicho allí sobre secciones (afinidad y homología) se aplica a ellas.

### 6.5. Representación en el sistema diédrico

**Principio.** Un poliedro se representa por las proyecciones de sus **vértices** unidas según sus **aristas**, con la **visibilidad** resuelta. Todo problema empieza situando el poliedro en una posición sencilla (una cara o una diagonal paralela o perpendicular a un plano de proyección) y, si el enunciado lo exige, en un plano oblicuo con los métodos del tema 43.

**Posiciones características:**
| Poliedro | Posición | Planta | Alzado |
|---|---|---|---|
| Tetraedro | Cara en el PH | Triángulo equilátero con su centro unido a los vértices | Triángulo de altura a·√6/3 |
| Hexaedro | Cara en el PH | Cuadrado | Cuadrado o rectángulos |
| Hexaedro | Diagonal vertical | **Hexágono regular** de lado a·√6/3 | Rectángulo de altura a·√3 con vértices a 1/3 y 2/3 |
| Octaedro | Diagonal vertical | Cuadrado con sus diagonales | Rombo de altura a·√2 |
| Octaedro | Cara en el PH | **Hexágono regular** (dos triángulos opuestos) | Altura a·√6/3 |
| Dodecaedro | Cara en el PH | Contorno: **decágono regular** | Hexágono irregular |
| Icosaedro | Diagonal vertical | Contorno: **decágono regular** | |

**Construcción paso a paso: tetraedro regular de arista a apoyado por una cara en el PH.**
1. Dibujar en planta el triángulo equilátero A'B'C' de lado a (cara de apoyo; cota 0).
2. Hallar su centro (baricentro, que coincide con el circuncentro): proyección D' del cuarto vértice.
3. Unir D' con A', B' y C' (todas las aristas se ven en planta: D tiene la máxima cota).
4. **Altura**: construir aparte la sección principal o calcularla: h = a·√6/3. Gráficamente: triángulo rectángulo de hipotenusa a (arista lateral) y cateto la distancia D'A' = a·√3/3 (radio de la circunferencia circunscrita a la base); el otro cateto es h.
5. Alzado: A'', B'', C'' sobre la LT; D'' en la línea de referencia de D', a la altura h.
6. Visibilidad en alzado: es oculta la arista cuyo vértice inferior tiene **menor alejamiento** y queda detrás de una cara (en la figura, D''C'').

<svg xmlns="http://www.w3.org/2000/svg" width="260" height="215" viewBox="0 0 260 215">
  <line x1="10" y1="100" x2="250" y2="100" stroke="black" stroke-width="1"/>
  <polygon points="40,100 120,100 80,34.7" fill="none" stroke="black" stroke-width="1.6"/>
  <line x1="80" y1="34.7" x2="80" y2="100" stroke="black" stroke-width="1.2" stroke-dasharray="5,3"/>
  <polygon points="40,190 120,190 80,120.7" fill="none" stroke="black" stroke-width="1.6"/>
  <line x1="80" y1="166.9" x2="40" y2="190" stroke="black" stroke-width="1.6"/>
  <line x1="80" y1="166.9" x2="120" y2="190" stroke="black" stroke-width="1.6"/>
  <line x1="80" y1="166.9" x2="80" y2="120.7" stroke="black" stroke-width="1.6"/>
  <g stroke="black" stroke-width="0.4" stroke-dasharray="2,3">
    <line x1="40" y1="100" x2="40" y2="190"/><line x1="120" y1="100" x2="120" y2="190"/>
    <line x1="80" y1="34.7" x2="80" y2="166.9"/>
  </g>
  <g font-size="11" font-family="sans-serif">
    <text x="84" y="32">D''</text><text x="22" y="96">A''</text><text x="124" y="96">B''</text><text x="84" y="96">C''</text>
    <text x="22" y="202">A'</text><text x="122" y="202">B'</text><text x="84" y="128">C'</text><text x="86" y="172">D'</text>
    <text x="140" y="70">h = a·√6/3</text><text x="232" y="96">LT</text>
    <text x="6" y="211">Fig. 12. Tetraedro regular con la cara ABC en el PH (a = 80)</text>
  </g>
</svg>

**Construcción: octaedro regular con una diagonal vertical.**
1. Planta: cuadrado A'B'C'D' de lado a (sección principal horizontal, a la mitad de la altura) y sus diagonales; en su centro se proyectan los vértices E (superior) y F (inferior).
2. Alzado: la diagonal EF es vertical y mide a·√2; los vértices A, B, C, D están a la altura a·√2/2.
3. Unir: cada uno de E y F con los cuatro vértices del cuadrado.

<svg xmlns="http://www.w3.org/2000/svg" width="260" height="225" viewBox="0 0 260 225">
  <line x1="10" y1="110" x2="250" y2="110" stroke="black" stroke-width="1"/>
  <polygon points="130,25.1 160,67.6 130,110 100,67.6" fill="none" stroke="black" stroke-width="1.6"/>
  <line x1="100" y1="67.6" x2="160" y2="67.6" stroke="black" stroke-width="1.2"/>
  <rect x="100" y="140" width="60" height="60" fill="none" stroke="black" stroke-width="1.6"/>
  <line x1="100" y1="140" x2="160" y2="200" stroke="black" stroke-width="1.4"/>
  <line x1="160" y1="140" x2="100" y2="200" stroke="black" stroke-width="1.4"/>
  <g font-size="11" font-family="sans-serif">
    <text x="134" y="24">E''</text><text x="134" y="124">F''</text>
    <text x="60" y="64">A''≡D''</text><text x="164" y="64">B''≡C''</text>
    <text x="84" y="138">D'</text><text x="164" y="138">C'</text><text x="84" y="212">A'</text><text x="164" y="212">B'</text>
    <text x="136" y="176">E'≡F'</text><text x="170" y="96">EF = a·√2</text>
    <text x="6" y="222">Fig. 13. Octaedro regular con diagonal vertical (a = 60)</text>
  </g>
</svg>

**Poliedro apoyado en un plano oblicuo** (el caso del examen). Procedimiento general:
1. **Abatir** el plano oblicuo α sobre un plano de proyección (charnela α₁).
2. Construir en el abatimiento la cara de apoyo en VM a partir de los datos (vértices, arista, centro).
3. **Desabatir** la cara (afinidad de eje α₁) y obtener sus proyecciones.
4. Por el centro de la cara (o por los vértices, en un prisma) trazar la **perpendicular al plano**: proyecciones perpendiculares a las trazas.
5. Llevar sobre esa perpendicular la **altura en VM**: como la perpendicular está oblicua, se toma un punto auxiliar, se halla la VM de un segmento de ella (método del triángulo o giro) y se lleva la altura por semejanza (Tales).
6. Unir y resolver visibilidad.
Alternativa con dos **cambios de plano**: primero el plano α a proyectante, después a paralelo; el poliedro se dibuja en la posición sencilla y se deshacen los cambios.

**Poliedro definido por una arista o un segmento notable** (2024 y 2026). Si se da la **distancia mínima entre aristas opuestas** de un tetraedro (MN), la arista vale a = MN·√2; si se da la esfera inscrita en un cubo de radio R, la arista es 2R; si se da una arista AB y una recta r que debe cortar la arista BC, el vértice C está en la intersección de r con el lugar de los puntos que forman con AB el ángulo del poliedro (circunferencia en un plano perpendicular a AB, para el octaedro y el cubo).

**Visibilidad.** Reglas prácticas:
1. El **contorno aparente** se ve siempre.
2. En **planta** es visto el vértice de mayor **cota** y las aristas que concurren en él; en **alzado**, el de mayor **alejamiento**.
3. Si dos aristas se cruzan en una proyección, se ve la que está por delante (alzado) o por encima (planta): se comprueba en la otra proyección.

> **Trampa típica:** dibujar todas las aristas interiores con línea continua. En el examen, la visibilidad forma parte del "resultado correcto": una arista oculta dibujada como vista convierte el sólido en otro (o en una figura imposible).

### 6.6. Representación axonométrica y cónica

**Axonometría (isométrica y caballera).** Se parte de las **coordenadas** de los vértices respecto a un triedro de referencia (x, y, z) y se llevan sobre los ejes con su coeficiente de reducción (isométrica: 0,816 en los tres; en la práctica escolar, escala 1 sin reducción). Para poliedros inclinados, se dibuja primero el **prisma envolvente** (caja) y se sitúan los vértices sobre sus caras: el tetraedro inscrito en el cubo y el octaedro con vértices en los centros de las caras se dibujan así en segundos. La visibilidad depende de la dirección de observación.

**Perspectiva cónica.** Se dibuja la planta del poliedro en el geometral, se obtiene la perspectiva de la base (por puntos métricos o por el método de las prolongaciones) y se levantan las alturas en el **plano del cuadro** (donde están en VM) llevándolas después hacia los puntos de fuga. El cubo apoyado por una cara es el ejemplo de las perspectivas frontal (un punto de fuga) y oblicua (dos).

### 6.7. Representación en planos acotados

En planos acotados (tema 54) el poliedro se representa por la planta de sus aristas y la cota de cada vértice. Es el sistema adecuado para poliedros de gran extensión y poca altura, como las cubiertas: un tejado a cuatro aguas es, geométricamente, un poliedro cuyas caras son los faldones.

### 6.8. Los poliedros en el arte, la arquitectura y la ciencia

- **Renacimiento**: Piero della Francesca, *Libellus de quinque corporibus regularibus* (h. 1480-1490); Luca Pacioli, *De divina proportione* (1509), con los poliedros "sólidos" y "vacíos" dibujados por **Leonardo da Vinci**; Alberto Durero, *Underweysung der Messung* (1525), con los primeros **desarrollos** impresos, y el poliedro de *Melencolia I* (1514); Wenzel Jamnitzer, *Perspectiva corporum regularium* (1568).
- **Ciencia**: Johannes Kepler, *Mysterium cosmographicum* (1596), con las órbitas planetarias encajadas en los cinco sólidos; la cristalografía (cristales de pirita cúbicos y dodecaédricos); los virus de cápside icosaédrica; las moléculas de fullereno C60 (1985), con forma de icosaedro truncado.
- **Siglo XX**: M. C. Escher, *Estrellas* (1948) y *Gravitación* (1952); Salvador Dalí, *El sacramento de la última cena* (1955), dentro de un gran dodecaedro; Richard Buckminster **Fuller**, cúpulas geodésicas (pabellón de Estados Unidos en la Expo de Montreal, 1967), derivadas del icosaedro; el **Atomium** de Bruselas (1958), un cubo apoyado sobre un vértice con la diagonal vertical; el cubo de Rubik (1974); en escultura, Sol LeWitt (*Incomplete Open Cubes*, 1974) y Jorge Oteiza (*Caja metafísica por conjunción de dos triedros*, 1958).

### 6.9. Aplicación didáctica

**Situación de aprendizaje (Dibujo Técnico II): "Del Timeo al balón".**
1. **Investigación**: por equipos, cada uno con un sólido platónico; comprobar la fórmula de Euler y la razón de que solo haya cinco (con polígonos de cartulina alrededor de un vértice: cuando suman 360°, "se aplanan").
2. **Construcción física**: desarrollo en cartulina (enlace con el tema 46) y maqueta; inscribir el tetraedro en el cubo con hilos.
3. **Representación diédrica**: cada sólido en dos posiciones características y, como reto, apoyado en un plano oblicuo (criterio 3.3).
4. **Perspectiva**: isométrica a partir de la caja envolvente (criterio 3.4).
5. **Digital**: modelado en GeoGebra 3D o FreeCAD y exportación del desarrollo (competencia 5).
6. **Cultura visual**: análisis de *Melencolia I* y del Atomium; perspectiva de género con **Hipatia de Alejandría**, que el Decreto 40/2022 cita en los saberes de Dibujo Técnico I ("Orígenes de la geometría. Thales, Pitágoras, Euclides, Hipatia de Alejandría").

**Evaluación**: rúbrica (exactitud, visibilidad, proceso); coevaluación de las maquetas. **DUA**: plantillas de desarrollos para quien lo necesite; reto de poliedros arquimedianos por truncamiento.

### 6.10. Conclusión

Los poliedros son el puente entre la geometría plana (sus caras), la geometría del espacio (sus relaciones métricas) y los sistemas de representación (su dibujo). Que solo existan cinco regulares es un resultado de la Antigüedad que todavía sorprende al alumnado; que sus relaciones métricas permitan dibujarlos en cualquier posición, la mejor prueba del poder de la geometría descriptiva. Representarlos bien, con su visibilidad, es la competencia práctica más exigida en la oposición.

**Bibliografía básica**
- Cromwell, P. R. *Polyhedra*. Cambridge: Cambridge University Press, 1997.
- Coxeter, H. S. M. *Regular Polytopes*. Nueva York: Dover, 1973 (1.ª ed. 1948).
- Wenninger, M. J. *Polyhedron Models*. Cambridge: Cambridge University Press, 1971.
- Izquierdo Asensi, F. *Geometría descriptiva*. Madrid: Paraninfo.
- Rodríguez de Abajo, F. J. *Geometría descriptiva. Tomo I: Sistema diédrico*. San Sebastián: Donostiarra.

---

## 7. Tema 46. Secciones planas de poliedros. Verdaderas magnitudes de las secciones. Desarrollos

### Índice
1. Introducción y currículo.
2. Concepto de sección plana. Propiedades.
3. Métodos para obtener la sección: intersección de aristas, intersección de caras, cambio de plano, afinidad y homología.
4. Secciones de prismas y pirámides. Construcción paso a paso.
5. Secciones notables de los poliedros regulares.
6. Verdadera magnitud de la sección.
7. Desarrollos de poliedros: prismas y pirámides, rectos, oblicuos y truncados; poliedros regulares.
8. Aplicaciones en la técnica, el diseño y el arte.
9. Aplicación didáctica.
10. Conclusión y bibliografía.

### 7.1. Introducción

Cortar un poliedro por un plano es la operación que hace el carpintero al ingletear un listón, el cantero al labrar una dovela o el escultor al "desocupar" un cubo. La sección revela el interior del sólido y, con su verdadera magnitud, permite fabricar la pieza; el desarrollo permite construirla con material plano. El tema cierra el ciclo de los poliedros (tema 45) y aplica los métodos del tema 43 (abatimientos, giros y cambios de plano) y las transformaciones del tema 37 (afinidad y homología).

**Currículo de Castilla y León (LOMLOE).**
- **Dibujo Técnico II** (Decreto 40/2022), bloque B: "Representación de cuerpos geométricos: prismas y pirámides. **Secciones planas y verdaderas magnitudes de la sección**". Criterio 3.3: "...las secciones planas principales y la verdadera magnitud o desarrollo de las superficies que los conforman".
- **Dibujo Técnico II**, bloque A: "Transformaciones geométricas: homología y afinidad. Aplicación para la resolución de problemas en los sistemas de representación".
- **Dibujo Técnico Aplicado a las Artes Plásticas y al Diseño II**, bloque B: "Proyecciones diédricas de sólidos y espacios sencillos. Secciones planas. Determinación de su verdadera magnitud" y "Estructuras poliédricas".
- **Dibujo Técnico Aplicado I**: "Iniciación al diseño de packaging" (desarrollos).

> **Para el examen:** la idea fuerte del tema es que **la sección de un prisma es afín a su base y la de una pirámide es homológica**. Dilo, dibújalo y úsalo para comprobar el resultado: demuestra conocimiento científico y relación entre temas (geometría plana y descriptiva), dos aspectos que valoran los criterios de los tribunales.

### 7.2. Concepto de sección plana

**Sección plana** de un poliedro es el polígono que resulta de cortarlo por un plano. Propiedades:
1. Sus **vértices** son las intersecciones del plano con las **aristas** del poliedro.
2. Sus **lados** son las intersecciones del plano con las **caras**; cada lado está en una cara, y dos lados consecutivos comparten un vértice situado en una arista.
3. El número de lados no puede superar el número de caras. Un cubo (6 caras) admite secciones de 3, 4, 5 o 6 lados, nunca de 7.
4. En un poliedro convexo, la sección es un **polígono convexo**.
5. Si dos caras son paralelas (prisma, cubo, octaedro), los lados de la sección contenidos en ellas son **paralelos**.

El plano divide el poliedro en dos partes; en un prisma o pirámide, la parte entre la base y la sección es un **tronco**.

### 7.3. Métodos para obtener la sección

| Método | En qué consiste | Cuándo conviene |
|---|---|---|
| **Intersección de aristas** | Cada arista con el plano (plano auxiliar proyectante que contiene la arista; tema 41) | Pocas aristas, cualquier posición |
| **Intersección de caras** | Recta de intersección de cada cara con el plano (dos planos) | Caras con trazas fáciles de obtener |
| **Plano proyectante** | Si el plano es de canto o vertical, la sección se ve como un segmento en una proyección y se refiere a la otra | Siempre que se pueda; si no, conseguirlo con un **cambio de plano** |
| **Afinidad** (prismas) | Base y proyección de la sección son afines: eje = traza del plano secante en el plano de la base; dirección = proyección de las aristas laterales | Prismas con base en un plano de proyección |
| **Homología** (pirámides) | Base y proyección de la sección son homológicas: centro = proyección del vértice; eje = traza del plano secante en el plano de la base | Pirámides con base en un plano de proyección |

**Justificación de la afinidad y la homología.** Dos lados correspondientes (uno de la base, otro de la sección) están en la misma cara lateral; ambos se cortan en un punto común al plano de la base y al plano secante, es decir, **sobre la traza** α₁ (eje). Las aristas laterales unen puntos correspondientes: en el prisma son paralelas (centro impropio → afinidad); en la pirámide concurren en el vértice (centro propio → homología). Esto se conserva al proyectar, porque la proyección conserva la incidencia (tema 40).

**Puntos que hay que vigilar.** Si el plano corta a la base, la sección tiene un lado sobre ella (dos de sus vértices están en la traza α₁): el sólido se secciona "por abajo". Si el plano no corta a una arista dentro del segmento que la limita (corta a su prolongación), ese punto no es vértice de la sección: hay que pasar a la cara contigua.

### 7.4. Secciones de prismas y pirámides

**Construcción paso a paso: pirámide recta de base cuadrada cortada por un plano de canto** (datos de la figura 14: base de 80 mm en el PH, con aristas paralelas y perpendiculares a la LT; altura 120 mm).
1. Dibujar la pirámide: en planta, el cuadrado A'B'C'D' y su centro V'; en alzado, el triángulo A''B''V'' (las aristas VA y VD se proyectan superpuestas, igual que VB y VC).
2. Dibujar las trazas del plano de canto α: α₂ inclinada y α₁ perpendicular a la LT.
3. En el alzado, α₂ corta a V''A''≡V''D'' en 1''≡4'' y a V''B''≡V''C'' en 2''≡3''.
4. Referir cada punto a la planta sobre su arista: 1' en V'A', 4' en V'D', 2' en V'B', 3' en V'C'.
5. Unir 1'-2'-3'-4': trapecio isósceles en planta (la sección tiene dos lados de punta, 1-4 y 2-3).
6. Comprobación por homología: la recta A'B' y la recta 1'2' se cortan sobre α₁ (en la figura, en el punto de abscisa 210, que está sobre α₁); lo mismo D'C' y 4'3'. Si el corte cae fuera del papel, se comprueba con otro par de lados.
7. Visibilidad: retirando la parte superior, la sección se ve completa en planta; en alzado es el segmento 1''-2''.

<svg xmlns="http://www.w3.org/2000/svg" width="280" height="275" viewBox="0 0 280 275">
  <line x1="10" y1="140" x2="270" y2="140" stroke="black" stroke-width="1"/>
  <polygon points="90,140 170,140 130,20" fill="none" stroke="black" stroke-width="1.2"/>
  <line x1="70" y1="70" x2="210" y2="140" stroke="black" stroke-width="1"/>
  <line x1="210" y1="140" x2="210" y2="255" stroke="black" stroke-width="1"/>
  <line x1="107.14" y1="88.57" x2="162" y2="116" stroke="black" stroke-width="2.6"/>
  <rect x="90" y="160" width="80" height="80" fill="none" stroke="black" stroke-width="1.2"/>
  <g stroke="black" stroke-width="1">
    <line x1="90" y1="160" x2="130" y2="200"/><line x1="170" y1="160" x2="130" y2="200"/>
    <line x1="90" y1="240" x2="130" y2="200"/><line x1="170" y1="240" x2="130" y2="200"/>
  </g>
  <polygon points="107.14,222.86 162,232 162,168 107.14,177.14" fill="#ddd" fill-opacity="0.6" stroke="black" stroke-width="2.2"/>
  <g stroke="black" stroke-width="0.4" stroke-dasharray="2,3">
    <line x1="107.14" y1="88.57" x2="107.14" y2="222.86"/>
    <line x1="162" y1="116" x2="162" y2="232"/>
  </g>
  <g font-size="11" font-family="sans-serif">
    <text x="134" y="18">V''</text><text x="72" y="152">A''≡D''</text><text x="172" y="152">B''≡C''</text>
    <text x="82" y="88">1''≡4''</text><text x="166" y="112">2''≡3''</text>
    <text x="60" y="66">α₂</text><text x="214" y="252">α₁</text>
    <text x="78" y="252">A'</text><text x="172" y="252">B'</text><text x="172" y="160">C'</text><text x="78" y="160">D'</text>
    <text x="96" y="232">1'</text><text x="164" y="244">2'</text><text x="164" y="176">3'</text><text x="96" y="176">4'</text>
    <text x="6" y="270">Fig. 14. Sección de una pirámide por un plano de canto α</text>
  </g>
</svg>

**Prisma recto cortado por un plano oblicuo.** Si las aristas son verticales, la planta de la sección **coincide con la de la base** (las aristas se proyectan como puntos); basta hallar en alzado la cota de cada vértice como intersección de la arista vertical con el plano (con una horizontal del plano que pase por el punto en planta). Es uno de los ejercicios más rápidos y frecuentes.

**Plano oblicuo cualquiera y poliedro cualquiera.** Hacer un cambio de plano vertical con la nueva LT perpendicular a α₁: el plano queda de canto en la nueva proyección y la sección se obtiene como en el caso anterior; después se refieren los puntos a la planta y al alzado originales.

### 7.5. Secciones notables de los poliedros regulares

| Poliedro | Plano | Sección |
|---|---|---|
| Cubo | Por tres vértices adyacentes a uno | Triángulo equilátero de lado a√2 (diagonales de cara) |
| Cubo | Perpendicular a una diagonal por su punto medio | **Hexágono regular** de lado a√2/2 (por los puntos medios de seis aristas) |
| Cubo | Por dos aristas opuestas | Rectángulo a × a√2 |
| Cubo | Paralelo a una cara | Cuadrado de lado a |
| Cubo | Oblicuo que corta a cinco caras | Pentágono (irregular; nunca regular) |
| Tetraedro | Paralelo a una cara | Triángulo equilátero |
| Tetraedro | Paralelo a dos aristas opuestas, a media distancia | **Cuadrado** de lado a/2 |
| Octaedro | Paralelo a dos caras opuestas, por el centro | **Hexágono regular** de lado a/2 |
| Octaedro | Por cuatro vértices | Cuadrado de lado a |

> **Trampa típica:** afirmar que un plano puede cortar al cubo según un pentágono regular. Una sección pentagonal del cubo corta a cinco caras, y dos pares de ellas son paralelas: el pentágono tiene dos pares de lados paralelos, cosa imposible en un pentágono regular.

### 7.6. Verdadera magnitud de la sección

La sección está en el plano secante; su VM se obtiene llevando ese plano a una posición paralela a un plano de proyección:
- **Abatimiento** sobre el PH (charnela α₁) o sobre el PV (charnela α₂). La proyección de la sección y su abatimiento son **afines** (eje la charnela, dirección perpendicular a ella): se abate un vértice y los demás se obtienen por afinidad.
- **Cambio de plano** con la nueva LT paralela a la traza del plano proyectante: la nueva proyección está en VM.
- **Giro** del plano proyectante hasta hacerlo paralelo.

**Comprobación numérica de la figura 14.** Los lados 1-4 y 2-3 son de punta (perpendiculares al PV) y se ven en VM en planta: 45,7 mm y 64,0 mm. La distancia entre ellos es la longitud del segmento 1''2'' en alzado (el plano es de canto): √(54,9² + 27,4²) ≈ 61,3 mm. La VM es un **trapecio isósceles** de bases 45,7 y 64,0 mm y altura 61,3 mm (valores obtenidos por cálculo; medir con ± 1 mm).

### 7.7. Desarrollos de poliedros

**Desarrollo** de un poliedro es la figura plana formada por todas sus caras, en verdadera magnitud, unidas por aristas comunes, de modo que al plegarlas se reconstruye el sólido. Un mismo poliedro tiene muchos desarrollos distintos: el **cubo** y el **octaedro** tienen **11** cada uno; el **tetraedro**, **2**; el dodecaedro y el icosaedro, **43.380**. Durero publicó los primeros desarrollos impresos en 1525.

**Prisma recto.** Superficie lateral: rectángulo de base el **perímetro** de la base y altura la arista lateral, dividido por las aristas; se añaden las dos bases.

**Prisma recto truncado por un plano oblicuo.**
1. Rectificar el perímetro de la base sobre una recta y marcar las aristas (perpendiculares).
2. Sobre cada arista, llevar su altura en VM hasta la sección (en el alzado si las aristas son frontales y verticales).
3. Unir los extremos con **rectas** (la transformada de la sección de un prisma es una **poligonal**, porque cada lado está en una cara plana).
4. Añadir la base y la sección en VM (tangente al desarrollo por uno de sus lados).

**Prisma oblicuo: sección recta.** Igual que en el cilindro oblicuo (tema 44): se halla la sección recta en VM, se rectifica como segmento rectilíneo, se levantan perpendiculares (las aristas) y se llevan a cada lado las longitudes en VM hasta las bases.

**Pirámide recta regular.** Caras laterales: triángulos isósceles iguales de lados la **arista lateral en VM** y la arista de la base. Construcción:
1. Hallar la VM de la arista lateral: en una pirámide con base en el PH, girar la arista alrededor del eje vertical que pasa por V hasta hacerla frontal (su alzado girado es la VM).
2. Con centro en V y radio la arista lateral, arco; llevar sobre él n cuerdas iguales al lado de la base.
3. Unir con V y añadir la base.

**Pirámide truncada.** Llevar sobre cada arista del desarrollo la distancia en VM desde el vértice hasta el punto de la sección. Esa distancia se obtiene moviendo horizontalmente el punto de la sección hasta la **arista girada** (en VM), igual que en el cono (tema 44). Unir con rectas.

**Pirámide oblicua.** **Triangulación**: VM de cada arista lateral (giros) y triángulos sucesivos V-A-B, V-B-C... con los lados de la base en VM.

**Desarrollo de los poliedros regulares.** Construir la red de caras regulares en el orden de una cadena; el cubo, en cruz latina; el tetraedro, como triángulo de lado 2a dividido en cuatro; el octaedro, como dos tiras de cuatro triángulos. En maquetas se añaden **pestañas** de pegado en aristas alternas.

> **Para el examen:** en el tema escrito, dibuja a mano alzada un desarrollo con su sección transformada (un prisma truncado basta) y señala que la transformada es poligonal en los poliedros y curva en el cono y el cilindro. Es una conexión entre temas (44-46) que muestra dominio del bloque.

### 7.8. Aplicaciones

- **Packaging**: la caja de cartón es un desarrollo con solapas; el **troquel** es su dibujo técnico. Los envases de tipo "tetraedro" (patentado por Tetra Pak en los años cincuenta; fecha exacta no verificada) son un ejemplo de diseño que nace de un poliedro.
- **Construcción y carpintería**: cortes de vigas y listones en inglete, cerchas, nudos de estructuras espaciales; despiece de chapas en carpintería metálica.
- **Estereotomía**: las caras de una dovela son secciones planas del sólido envolvente; las plantillas de los canteros son sus VM.
- **Escultura**: Jorge Oteiza investigó la "desocupación" del cubo y la esfera (*Caja vacía*, 1958; *Caja metafísica*, 1958); **Sol LeWitt** sistematizó en *Incomplete Open Cubes* (1974) las 122 variaciones de un cubo al que le faltan aristas; Eduardo Chillida planteó en sus *Gravitaciones* de papel cortes y planos superpuestos.
- **Origami y plegado técnico**: el estudio matemático de los desarrollos (Erik Demaine y Joseph O'Rourke, 2007) se aplica a paneles solares plegables y a envases.

### 7.9. Aplicación didáctica

**Situación de aprendizaje (Dibujo Técnico Aplicado II o Dibujo Técnico II): "La caja que corta".** El alumnado diseña el envase de un producto local de Castilla y León (por ejemplo, un queso o una caja de pastas) con forma de prisma o pirámide truncada.
1. **Análisis**: desmontar cajas reales y analizar su desarrollo, solapas y troquel.
2. **Diseño**: decidir el poliedro y el plano de corte (tapa inclinada, expositor).
3. **Representación**: diédrico del sólido y de la sección; VM por abatimiento (criterio 3.3).
4. **Desarrollo** con la transformada de la sección, a escala 1:1.
5. **Prototipo** en cartulina; verificación del cierre (si la tapa en VM no encaja, hay error).
6. **Digital**: troquel vectorial para corte láser o plotter (competencia 5).

**Evaluación**: rúbrica analítica (exactitud de la sección y de la VM, desarrollo, prototipo, presentación); exposición oral del proceso (criterio 3.6). **DUA**: secciones con plano proyectante (más asequibles) frente a planos oblicuos con cambio de plano (ampliación). **Sostenibilidad** (ODS 12): optimizar el troquel para reducir el desperdicio de cartón.

### 7.10. Conclusión

Sección, verdadera magnitud y desarrollo forman una secuencia lógica: primero se conoce el interior del sólido, después su forma real y por último la manera de construirlo con material plano. Su fundamento es sencillo —la intersección de planos— y se ordena con dos transformaciones, afinidad para los prismas y homología para las pirámides. Por eso el tema es una síntesis de la geometría descriptiva y una herramienta inmediata para el diseño de envases, la escultura y la fabricación digital.

**Bibliografía básica**
- Izquierdo Asensi, F. *Geometría descriptiva*. Madrid: Paraninfo.
- Taibo Fernández, Á. *Geometría descriptiva y sus aplicaciones*. Madrid: Tébar Flores.
- Rodríguez de Abajo, F. J. *Geometría descriptiva. Tomo I: Sistema diédrico*. San Sebastián: Donostiarra.
- Cromwell, P. R. *Polyhedra*. Cambridge: Cambridge University Press, 1997.
- Demaine, E. D. y O'Rourke, J. *Geometric Folding Algorithms: Linkages, Origami, Polyhedra*. Cambridge: Cambridge University Press, 2007.

---

## 8. Tema 47. Superficies de revolución. Secciones planas. Intersecciones

### Índice
1. Introducción y currículo.
2. Superficies de revolución: generación, elementos y clasificación.
3. Representación diédrica: contorno aparente, punto sobre la superficie, plano tangente.
4. Secciones planas: método de los planos auxiliares; puntos notables; secciones de la esfera, el cono, el cilindro y el toro.
5. Verdadera magnitud de la sección.
6. Intersección de recta y superficie.
7. Intersección de superficies: métodos de los planos auxiliares y de las esferas auxiliares; penetración y mordedura; teorema de Monge.
8. Desarrollos aproximados de superficies no desarrollables.
9. Aplicaciones en la arquitectura, la ingeniería y el arte.
10. Aplicación didáctica y conclusión. Bibliografía.

### 8.1. Introducción

Un jarrón torneado, una columna, una cúpula, una torre de refrigeración o el pomo de una puerta son superficies de revolución: nacen de hacer girar una línea alrededor de un eje. Son las formas del torno del alfarero y del torno mecánico, y por eso abundan tanto en el patrimonio como en la industria. Desde el punto de vista de la geometría descriptiva tienen una propiedad que las hace manejables: **todo plano perpendicular al eje las corta según circunferencias** (paralelos). Gracias a ello, sus secciones e intersecciones se resuelven con planos o esferas auxiliares que producen curvas sencillas.

**Currículo de Castilla y León (LOMLOE).**
- **Dibujo Técnico II** (Decreto 40/2022), bloque B: "Representación de cuerpos de revolución rectos: cilindros y conos". Criterio 3.3: "Representar cuerpos geométricos y **de revolución** aplicando los fundamentos del sistema diédrico, determinando [...] las secciones planas principales y la verdadera magnitud o desarrollo de las superficies que los conforman".
- **Dibujo Técnico II**, bloque A: "La geometría en la arquitectura e ingeniería desde la revolución industrial. Los avances en el desarrollo tecnológico y en las técnicas digitales aplicadas a la construcción de nuevas formas".
- **Dibujo Técnico II**, bloque A: "Curvas cónicas: elipse, hipérbola y parábola" (secciones del cono).
- **EPVA, 3.º ESO**: "La representación del volumen y el espacio y su aplicación al arte y la arquitectura".

> **Para el examen:** ordena las intersecciones por **método** (planos auxiliares, esferas auxiliares) y no por pares de superficies: muestra comprensión del principio común ("buscar superficies auxiliares que corten a las dos según líneas sencillas") y cabe en dos horas. Es lo que distingue un tema estructurado de una lista de casos.

### 8.2. Generación, elementos y clasificación

**Superficie de revolución** es la engendrada por una línea (**generatriz**) que gira alrededor de una recta fija (**eje**).
- **Paralelos**: circunferencias descritas por cada punto de la generatriz; están en planos perpendiculares al eje y tienen el centro en él. El de radio máximo es el **ecuador**; el de radio mínimo, el **círculo de garganta** (gola).
- **Meridianos**: secciones por planos que contienen al eje; todos son iguales. El **meridiano principal** es el paralelo al plano de proyección (frontal si el eje es vertical) y forma el contorno aparente del alzado.
- **Normal** en un punto: corta siempre al eje (está en el plano meridiano).

**Clasificación.**
| Tipo | Generatriz | Superficies |
|---|---|---|
| Regladas desarrollables | Recta coplanaria con el eje | **Cilindro** (paralela al eje), **cono** (que corta al eje) |
| Regladas alabeadas | Recta que se cruza con el eje | **Hiperboloide de una hoja** (doblemente reglado) |
| No regladas | Curva | **Esfera** (circunferencia que gira sobre un diámetro), **toro** (circunferencia que gira alrededor de un eje coplanario que no la corta), elipsoide, paraboloide, hiperboloide de dos hojas |

Las **cuádricas de revolución** (esfera, elipsoide, paraboloide, hiperboloides, cono y cilindro) se obtienen girando una cónica alrededor de uno de sus ejes.

> **Trampa típica:** decir que el hiperboloide de una hoja "no es reglado" porque su meridiano es una hipérbola curva. Es doblemente reglado: por cada punto pasan dos rectas contenidas en la superficie. Así se construyen con barras rectas las torres de **Vladímir Shújov** (torre de Shábolovka, Moscú, 1920-1922) y la catedral de **Brasilia** de Oscar Niemeyer (inaugurada en 1970).

### 8.3. Representación diédrica

Se coloca el eje **perpendicular a un plano de proyección** (normalmente vertical):
- **Planta**: el contorno es el **ecuador** (y la gola si es visible); los paralelos se ven como circunferencias concéntricas en VM.
- **Alzado**: el contorno es el **meridiano principal**; los paralelos se ven como segmentos horizontales.

**Punto sobre la superficie.** Un punto está en la superficie si está en uno de sus paralelos. Dado P'': trazar el paralelo que pasa por P'' (segmento horizontal hasta el contorno; su semilongitud es el radio); en planta, circunferencia de ese radio; P' está en ella, en la línea de referencia de P'' (dos soluciones: delante y detrás).

**Plano tangente** en un punto P: contiene a la tangente al paralelo y a la tangente al meridiano en P. En el cono y el cilindro es tangente a lo largo de una generatriz.

### 8.4. Secciones planas

**Método general de los planos auxiliares.** Con el eje vertical, se cortan la superficie y el plano secante α por planos horizontales: cada plano corta a la superficie según un **paralelo** (circunferencia en planta) y a α según una **horizontal** (recta paralela a α₁). Los puntos de corte de la circunferencia y la recta son puntos de la sección. Se repite con varios planos y se une con curva continua.

**Puntos notables** que hay que obtener siempre:
1. **Puntos de máxima y mínima cota**: están en el **plano meridiano perpendicular a α₁** (plano de simetría de la sección). Se obtienen con un cambio de plano o un giro que ponga α de canto: en esa vista la sección es un segmento y sus extremos son estos puntos.
2. **Puntos del contorno aparente** en alzado (en el meridiano principal): cambio de visibilidad en alzado.
3. **Puntos del ecuador**: cambio de visibilidad en planta.
4. **Puntos de la gola** y de los bordes (bases), si los hay.

**Construcción paso a paso: esfera cortada por un plano de canto.**
1. Planta y alzado de la esfera (circunferencias de radio R y centro O).
2. Trazas del plano de canto: α₂ corta al contorno del alzado en dos puntos, extremos de un **diámetro frontal** de la sección.
3. La sección es una **circunferencia** (toda sección plana de la esfera lo es) de centro C, pie de la perpendicular desde O al plano (en alzado, perpendicular desde O'' a α₂), y radio ρ = √(R² − d²), siendo d = OC.
4. En planta se proyecta como **elipse**: eje menor = proyección del diámetro frontal (se refiere desde el alzado); eje mayor = **diámetro de punta**, que se ve en VM (2ρ) sobre la línea de referencia de C.
5. Puntos del ecuador: donde α₂ corta a la proyección del ecuador en alzado; en planta, la elipse es **tangente** a la circunferencia de contorno en ellos (cambio de visibilidad).
6. Trazar la elipse por sus ejes (método de afinidad o de la tira de papel; tema 39) y resolver la visibilidad: se ve la parte situada por encima del ecuador.

<svg xmlns="http://www.w3.org/2000/svg" width="260" height="285" viewBox="0 0 260 285">
  <line x1="10" y1="140" x2="250" y2="140" stroke="black" stroke-width="1"/>
  <circle cx="130" cy="70" r="50" fill="none" stroke="black" stroke-width="1.4"/>
  <line x1="80" y1="70" x2="180" y2="70" stroke="black" stroke-width="0.6" stroke-dasharray="5,3"/>
  <line x1="95.36" y1="140" x2="205" y2="30.36" stroke="black" stroke-width="1"/>
  <line x1="95.36" y1="140" x2="95.36" y2="270" stroke="black" stroke-width="1"/>
  <line x1="117.06" y1="118.30" x2="178.30" y2="57.06" stroke="black" stroke-width="2.6"/>
  <line x1="130" y1="70" x2="147.68" y2="87.68" stroke="black" stroke-width="0.6"/>
  <circle cx="130" cy="210" r="50" fill="none" stroke="black" stroke-width="1.4"/>
  <ellipse cx="147.68" cy="210" rx="30.62" ry="43.30" fill="none" stroke="black" stroke-width="1.2" stroke-dasharray="4,3"/>
  <path d="M 165.36 174.64 A 30.62 43.30 0 0 1 165.36 245.36" fill="none" stroke="black" stroke-width="2.4"/>
  <g stroke="black" stroke-width="0.4" stroke-dasharray="2,3">
    <line x1="117.06" y1="118.30" x2="117.06" y2="210"/>
    <line x1="178.30" y1="57.06" x2="178.30" y2="210"/>
    <line x1="165.36" y1="70" x2="165.36" y2="245.36"/>
  </g>
  <g font-size="11" font-family="sans-serif">
    <text x="118" y="66">O''</text><text x="150" y="98">C''</text><text x="208" y="34">α₂</text><text x="80" y="268">α₁</text>
    <text x="118" y="214">O'</text><text x="182" y="66">ecuador</text><text x="232" y="136">LT</text>
    <text x="6" y="282">Fig. 15. Esfera cortada por un plano de canto: elipse en planta</text>
  </g>
</svg>

**Secciones del cono de revolución.** Son las **cónicas** (tema 44): elipse, parábola o hipérbola según el ángulo del plano con el eje comparado con el semiángulo del cono. Con el método de los planos auxiliares (paralelos) se obtienen puntos de cualquier sección, aunque el plano no sea proyectante.

**Secciones del cilindro de revolución.** Circunferencia, elipse o dos generatrices (tema 44).

**Secciones del toro.** Por planos perpendiculares al eje: dos circunferencias (o una, en el ecuador o la gola si son tangentes); por planos meridianos: las dos circunferencias generatrices; por planos paralelos al eje: curvas de cuarto grado llamadas **espíricas de Perseo** (entre ellas, los óvalos de Cassini y la lemniscata de Bernoulli, para el plano tangente a la gola); por un plano bitangente oblicuo: dos circunferencias, los **círculos de Villarceau** (Yvon Villarceau, 1848).

### 8.5. Verdadera magnitud de la sección

Como en los temas 44 y 46: abatimiento, cambio de plano o giro. En la esfera basta conocer el centro C y el radio ρ: la VM es una circunferencia y no hace falta abatir punto a punto (se abate solo C para situarla).

### 8.6. Intersección de recta y superficie

**Principio**: por la recta se hace pasar un plano auxiliar que corte a la superficie según una línea sencilla; los puntos de corte de esa línea con la recta son los buscados.
| Superficie | Plano auxiliar que contiene a la recta r | Sección |
|---|---|---|
| Cono | Plano que pasa por el **vértice** (V y r) | Dos generatrices |
| Cilindro | Plano **paralelo a las generatrices** | Dos generatrices |
| Esfera | Plano **proyectante** de r; después, abatimiento o cambio de plano | Circunferencia (en VM tras abatir) |
| Superficie de revolución general | Plano proyectante + **giro** de r alrededor del eje (método del hiperboloide auxiliar) | Meridiano |

Ejemplo (cono): unir V con dos puntos de r; hallar las trazas horizontales de esas dos rectas; la recta que las une corta a la base del cono en dos puntos M y N; las generatrices VM y VN cortan a r en los puntos de entrada y salida.

### 8.7. Intersección de superficies

La intersección de dos superficies es una curva (en general alabeada) de puntos comunes. **Principio general**: cortar las dos superficies por superficies auxiliares (planos o esferas) que den en ambas líneas sencillas (rectas o circunferencias); los puntos comunes de esas líneas pertenecen a la intersección.

**Método de los planos auxiliares.**
- Dos superficies de revolución de **ejes paralelos** (verticales): planos horizontales → dos paralelos en cada plano; su intersección en planta da dos puntos.
- Cono y cilindro, o dos conos: planos que pasan por los vértices (o paralelos a las generatrices) → generatrices de cada superficie.

**Método de las esferas auxiliares.** Para dos superficies de revolución de **ejes que se cortan** en un punto O. Una esfera de centro O corta a cada superficie según **paralelos** (circunferencias perpendiculares a su eje). Si los dos ejes son **frontales**, en el alzado esos paralelos se ven como **segmentos** perpendiculares a cada eje; su punto de corte es un punto de la intersección.
1. Llevar los ejes a posición frontal (giro o cambio de plano si no lo están).
2. Trazar esferas de centro O entre un radio mínimo (la mayor de las dos esferas inscritas, tangente a una superficie y secante a la otra) y un radio máximo (la que pasa por el punto de contorno más alejado común a ambas).
3. Para cada esfera: segmentos de corte con cada superficie; su intersección da puntos de la curva en alzado.
4. Referir a planta con paralelos.
5. Puntos notables: los de los **meridianos principales** (cortes directos de contornos en alzado), los de contorno en planta y los de la esfera mínima (tangencia).

**Penetración y mordedura.** Si una superficie atraviesa completamente a la otra, hay **penetración** y la intersección se compone de **dos curvas cerradas** (entrada y salida). Si solo la "muerde", hay **mordedura** y una sola curva cerrada. El caso límite (tangencia) da una curva con un **punto doble**.

**Teorema de Monge** (de las cuádricas circunscritas a una esfera). Si dos cuádricas son tangentes a una misma esfera, su intersección se descompone en **dos cónicas planas**. Caso clásico: dos **cilindros de igual radio** con ejes que se cortan: la intersección son dos **elipses**, que en la vista en que los dos ejes son frontales se ven como **dos rectas** (las diagonales del cuadrado central). Es la geometría de la **bóveda de arista** romana y del codo de tubería a inglete.

<svg xmlns="http://www.w3.org/2000/svg" width="260" height="215" viewBox="0 0 260 215">
  <g stroke="black" stroke-width="1.4" fill="none">
    <line x1="20" y1="60" x2="90" y2="60"/><line x1="170" y1="60" x2="240" y2="60"/>
    <line x1="20" y1="140" x2="90" y2="140"/><line x1="170" y1="140" x2="240" y2="140"/>
    <line x1="20" y1="60" x2="20" y2="140"/><line x1="240" y1="60" x2="240" y2="140"/>
    <line x1="90" y1="10" x2="90" y2="60"/><line x1="170" y1="10" x2="170" y2="60"/>
    <line x1="90" y1="140" x2="90" y2="190"/><line x1="170" y1="140" x2="170" y2="190"/>
    <line x1="90" y1="10" x2="170" y2="10"/><line x1="90" y1="190" x2="170" y2="190"/>
  </g>
  <line x1="90" y1="60" x2="170" y2="140" stroke="black" stroke-width="2.4"/>
  <line x1="170" y1="60" x2="90" y2="140" stroke="black" stroke-width="2.4"/>
  <g stroke="black" stroke-width="0.5" stroke-dasharray="8,3,2,3">
    <line x1="10" y1="100" x2="250" y2="100"/><line x1="130" y1="4" x2="130" y2="196"/>
  </g>
  <g font-size="11" font-family="sans-serif">
    <text x="176" y="126">elipse (vista de canto)</text>
    <text x="6" y="210">Fig. 16. Dos cilindros de igual radio y ejes frontales que se cortan</text>
  </g>
</svg>

> **Trampa típica:** dibujar la intersección de dos cilindros de igual diámetro como una curva. En la vista en la que los dos ejes son paralelos al plano de proyección, son **rectas** (teorema de Monge). Si los diámetros son distintos, sí aparecen curvas (de cuarto grado), que en esa vista se ven como arcos de hipérbola.

### 8.8. Desarrollos aproximados

La esfera, el toro y en general las superficies de doble curvatura **no son desarrollables**. Se desarrollan de forma aproximada:
- **Por husos**: se divide la esfera por meridianos y cada huso se sustituye por un trozo de cilindro tangente en su meridiano central (globos terráqueos, gajos de cuero de un balón, paraguas).
- **Por zonas**: se divide por paralelos y cada zona se sustituye por un tronco de cono tangente (cúpulas de chapa, depósitos esféricos).
- **Toro**: por segmentos de cilindro (codos de tubería de gajos).

### 8.9. Aplicaciones

- **Arquitectura histórica**: la cúpula semiesférica del **Panteón** de Roma (h. 118-125 d. C.); las bóvedas de arista romanas (intersección de dos cañones); las cúpulas sobre pechinas del románico y el Renacimiento; las escaleras de caracol, con su **núcleo** cilíndrico y su intradós helicoidal.
- **Ingeniería del siglo XX**: Eduardo **Torroja**, cúpula laminar esférica del mercado de Algeciras (1933-1935) y láminas hiperboloides del Hipódromo de la Zarzuela (1935-1941); las torres de refrigeración en forma de hiperboloide; los depósitos esféricos de gas.
- **Diseño industrial y artesanía**: piezas torneadas en madera, cerámica y metal; la vajilla moderna; las luminarias.
- **Arte**: Cézanne y la consigna del cilindro, la esfera y el cono (1904); las esculturas de **Constantin Brancusi** (*El comienzo del mundo*, h. 1920), cercanas al ovoide; las formas de revolución en la cerámica de **Lucie Rie**; las superficies regladas de **Naum Gabo** y **Antoine Pevsner**.

### 8.10. Aplicación didáctica

**Situación de aprendizaje (Dibujo Técnico II): "Del torno al plano".** Partiendo de objetos torneados del entorno (una botella, un jarrón de la alfarería tradicional de Castilla y León, un balaústre):
1. **Observación y croquis** a mano alzada de la pieza, identificando eje, meridiano y paralelos (criterio 3.1, mano alzada y visión espacial).
2. **Representación** diédrica con el eje vertical; punto sobre la superficie mediante paralelos.
3. **Sección** de la pieza por un plano oblicuo (método de los planos auxiliares) y su VM.
4. **Intersección**: diseño de una bóveda de arista o del encuentro de dos tubos (teorema de Monge); comprobación con maqueta de cartulina.
5. **Digital**: revolución de un perfil en un programa de modelado 3D (operación "revolución") y operaciones booleanas de intersección (criterio 5.2 de Dibujo Técnico I: "aplicando operaciones algebraicas entre primitivas").
6. **Patrimonio**: visita (real o virtual) a una bóveda de arista o a una cúpula de la localidad.

**Evaluación**: rúbrica con indicadores de método, exactitud y visibilidad; portafolio digital. **DUA**: modelos físicos y realidad aumentada para quien tenga dificultades de visión espacial; ampliación con el método de las esferas.

**Conclusión.** Las superficies de revolución se dejan dominar por una sola idea: los paralelos son circunferencias. De ella nacen los métodos de los planos y de las esferas auxiliares, que convierten problemas de curvas alabeadas en cortes de rectas y circunferencias. Conocerlas permite leer la arquitectura histórica (cúpulas, bóvedas, escaleras), entender la ingeniería moderna (hiperboloides, láminas) y diseñar objetos torneados con rigor.

**Bibliografía básica**
- Izquierdo Asensi, F. *Geometría descriptiva superior y aplicada*. Madrid: Paraninfo.
- Taibo Fernández, Á. *Geometría descriptiva y sus aplicaciones*. Madrid: Tébar Flores.
- Hilbert, D. y Cohn-Vossen, S. *Geometry and the Imagination*. Nueva York: Chelsea, 1952.
- Pottmann, H. et al. *Architectural Geometry*. Exton: Bentley Institute Press, 2007.
- Torroja, E. *Razón y ser de los tipos estructurales*. Madrid: Instituto Eduardo Torroja, 1957.

---

## 9. Tema 54. Sistema de planos acotados. Proyección de elementos geométricos y sólidos elementales

### Índice
1. Introducción y currículo.
2. Fundamentos del sistema: plano de comparación, cota, escala, origen histórico.
3. El punto.
4. La recta: proyección, graduación, pendiente e intervalo; verdadera magnitud; posiciones.
5. El plano: horizontales y recta de máxima pendiente; escala de pendiente; determinación.
6. Intersecciones: planos, recta y plano.
7. Paralelismo, perpendicularidad, abatimientos, distancias y ángulos.
8. Sólidos elementales.
9. Aplicaciones: cubiertas, superficies topográficas, perfiles y explanaciones.
10. Aplicación didáctica, conclusión y bibliografía.

### 9.1. Introducción

Un mapa topográfico, el plano de cubiertas de una vivienda o el proyecto de una carretera tienen algo en común: describen formas muy extensas en planta y de poca altura. Dibujarlas en diédrico obligaría a un alzado inútil, casi plano. El **sistema de planos acotados** resuelve el problema con una sola proyección y un número junto a cada punto: su **cota**. Es el sistema de la topografía, la ingeniería civil, la geología, el urbanismo y las cubiertas, y su lógica es la del diédrico (del que puede considerarse una variante en la que el alzado se sustituye por un número).

**Currículo de Castilla y León (LOMLOE).**
- **Dibujo Técnico I** (Decreto 40/2022), bloque B: "Sistema de planos acotados. Fundamentos y elementos básicos. Identificación de elementos para su interpretación en planos". Criterio 3.3: "Representar e interpretar elementos básicos en el sistema de planos acotados haciendo uso de sus fundamentos".
- **Dibujo Técnico II**, bloque B: "Sistema de planos acotados. **Resolución de problemas de cubiertas sencillas. Representación de perfiles o secciones de terreno a partir de sus curvas de nivel**". Criterio 3.5: "Desarrollar proyectos gráficos sencillos utilizando el sistema de planos acotados, estableciendo relaciones de metodología y forma con el Sistema Diédrico".
- **Dibujo Técnico Aplicado a las Artes Plásticas y al Diseño I**, bloque B: el mismo saber de fundamentos; criterio 3.2: representar formas "utilizando el sistema diédrico o, en su caso, el sistema de planos acotados".
- **Geografía** de ESO y Bachillerato (lectura de mapas topográficos): oportunidad de trabajo interdisciplinar.

> **Para el examen:** el currículo pide expresamente **cubiertas** y **perfiles de terreno**. Desarrolla un ejemplo resuelto de cada uno; un tema de planos acotados sin cubierta resuelta queda incompleto a los ojos del tribunal (criterio de "importancia de los contenidos").

### 9.2. Fundamentos del sistema

- **Plano de comparación** (o de referencia, π): plano horizontal sobre el que se proyecta ortogonalmente; cota 0.
- **Cota**: distancia (con signo) de un punto al plano de comparación; se escribe junto a la proyección, entre paréntesis o como subíndice: A(5) o A₅. Positiva por encima, negativa por debajo.
- **Escala**: imprescindible, porque solo hay una proyección. Se da la **escala gráfica** (o numérica) y la **unidad** de las cotas (metros en topografía). La escala de cotas es la misma que la de la planta (si no, las verdaderas magnitudes quedarían falseadas).
- **Reversibilidad**: la proyección y la cota determinan el punto (tema 40).

**Origen.** Las líneas de igual profundidad (isobatas) aparecen en cartas náuticas de los siglos XVI y XVII; **Philippe Buache** publicó en 1752 un mapa del canal de la Mancha con curvas de igual profundidad, y a finales del siglo XVIII se propusieron las curvas de nivel para el relieve terrestre (mapa de Francia de Dupain-Triel, 1791; fecha no verificada). Los ingenieros militares franceses sistematizaron el método para la fortificación en el siglo XIX. En España, el **Mapa Topográfico Nacional 1:50.000** del Instituto Geográfico publicó su primera hoja en 1875 (no verificado).

### 9.3. El punto

Se representa por su proyección y su cota: A(3), B(−2), C(0) (C está en el plano de comparación). Dos puntos con la misma proyección y distinta cota están en la misma vertical. La **diferencia de cotas** entre dos puntos es su desnivel.

### 9.4. La recta

**Representación.** Por la proyección de dos de sus puntos con sus cotas: r ≡ A(2,3) B(6,8).

**Graduar una recta** es marcar sobre su proyección los puntos de cota entera. Se hace por **interpolación** (teorema de Tales): por A, recta auxiliar cualquiera; sobre ella, desde A, se llevan partes iguales correspondientes a 0,7 (hasta la cota 3), 1, 1, 1 y 0,8 (hasta 6,8); se une el último punto con B y se trazan paralelas.

**Intervalo (i)**: distancia en proyección entre dos puntos cuya diferencia de cota es una unidad. **Pendiente (p)**: tangente del ángulo α que forma la recta con el plano horizontal:
**p = tan α = Δcota / distancia horizontal = 1 / i**
Una pendiente del 10 % equivale a p = 0,1 e i = 10 unidades. A más pendiente, menor intervalo.

<svg xmlns="http://www.w3.org/2000/svg" width="260" height="190" viewBox="0 0 260 190">
  <line x1="30" y1="40" x2="230" y2="40" stroke="black" stroke-width="1.6"/>
  <g stroke="black" stroke-width="1.2">
    <line x1="30" y1="34" x2="30" y2="46"/><line x1="61.1" y1="36" x2="61.1" y2="44"/><line x1="105.6" y1="36" x2="105.6" y2="44"/>
    <line x1="150" y1="36" x2="150" y2="44"/><line x1="194.4" y1="36" x2="194.4" y2="44"/><line x1="230" y1="34" x2="230" y2="46"/>
  </g>
  <line x1="30" y1="120" x2="230" y2="120" stroke="black" stroke-width="2.4"/>
  <line x1="30" y1="126" x2="230" y2="126" stroke="black" stroke-width="0.8"/>
  <g stroke="black" stroke-width="0.6">
    <line x1="30" y1="95" x2="30" y2="150"/><line x1="80" y1="95" x2="80" y2="150"/><line x1="130" y1="95" x2="130" y2="150"/>
    <line x1="180" y1="95" x2="180" y2="150"/><line x1="230" y1="95" x2="230" y2="150"/>
  </g>
  <g font-size="11" font-family="sans-serif">
    <text x="16" y="30">A(2,3)</text><text x="56" y="58">3</text><text x="100" y="58">4</text><text x="145" y="58">5</text><text x="189" y="58">6</text><text x="212" y="30">B(6,8)</text>
    <text x="86" y="20">recta graduada; i = intervalo</text>
    <text x="27" y="164">0</text><text x="77" y="164">1</text><text x="127" y="164">2</text><text x="177" y="164">3</text><text x="227" y="164">4</text>
    <text x="236" y="124">α</text>
    <text x="6" y="185">Fig. 17. Recta graduada y plano α dado por su escala de pendiente</text>
  </g>
</svg>

**Verdadera magnitud de un segmento.** Se abate el plano proyectante vertical que lo contiene sobre el plano de comparación (o sobre un plano horizontal por el punto más bajo): triángulo rectángulo de catetos la **proyección** del segmento y la **diferencia de cotas**; la hipotenusa es la VM y el ángulo con la proyección es α. Es el mismo método del triángulo del diédrico (tema 42).

**Posiciones particulares.** Recta **horizontal**: todos sus puntos tienen la misma cota (se escribe una sola: r(4)); se ve en VM; pendiente 0. Recta **vertical**: se proyecta en un punto. Recta **oblicua**: el caso general.

**Recta y punto.** Un punto pertenece a una recta si su proyección está en la de la recta y su cota coincide con la que resulta de la graduación.

**Rectas que se cortan o se cruzan.** Si las proyecciones se cortan en un punto y en él las dos rectas tienen la misma cota, se cortan; si no, se cruzan.

### 9.5. El plano

**Horizontales del plano** (curvas de nivel): rectas del plano de cota constante. Son **paralelas** entre sí y están **equidistantes** si sus cotas son enteras consecutivas.

**Recta de máxima pendiente (lmp)**: recta del plano perpendicular a sus horizontales. Su pendiente es la **pendiente del plano**; su intervalo, el **intervalo del plano**. El plano se representa por su **escala de pendiente**: la lmp graduada dibujada con **doble trazo** (uno grueso y otro fino).

**Determinación del plano.** Tres puntos no alineados; una recta y un punto; dos rectas que se cortan o paralelas; la escala de pendiente. Procedimiento con tres puntos A(2), B(7), C(4): graduar dos de los lados (AB y AC); unir los puntos de igual cota (horizontales); trazar la perpendicular a ellas (lmp) y graduarla.

**Pertenencia.** Una recta está en un plano si dos de sus puntos lo están; un punto, si está en una horizontal del plano con su cota.

> **Trampa típica:** dibujar la lmp oblicua a las horizontales. La lmp es siempre **perpendicular** a las horizontales del plano en proyección (teorema de las tres perpendiculares: la horizontal es paralela al plano de comparación, luego el ángulo recto se proyecta como recto).

### 9.6. Intersecciones

**Intersección de dos planos.** Se buscan **dos pares de horizontales de igual cota**: cada par se corta en un punto de la intersección (con esa cota). La recta que une los dos puntos es la intersección, ya graduada. Si las horizontales son paralelas (planos con horizontales paralelas), la intersección es una recta horizontal: se usa un plano auxiliar.

**Intersección de recta y plano.** Por la recta se hace pasar un **plano auxiliar** cualquiera (basta trazar por dos puntos de cota entera de la recta dos rectas paralelas cualesquiera, que serán horizontales del plano auxiliar); se halla la intersección de los dos planos; donde esa recta corta a la recta dada está el punto buscado. Es el mismo razonamiento del diédrico (tema 41).

### 9.7. Paralelismo, perpendicularidad, abatimientos, distancias y ángulos

| Relación | Condición en planos acotados |
|---|---|
| Rectas paralelas | Proyecciones paralelas, **mismo intervalo** y **mismo sentido** de subida |
| Planos paralelos | Escalas de pendiente paralelas, mismo intervalo y mismo sentido |
| Recta paralela a un plano | Paralela a una recta del plano |
| **Recta perpendicular a un plano** | Proyección **paralela a la lmp**; intervalo **inverso** (i_r = 1/i_plano, en las mismas unidades); sentido de subida **contrario** |
| Planos perpendiculares | Uno contiene una recta perpendicular al otro |

Justificación del intervalo inverso: si el plano forma un ángulo α con la horizontal, la perpendicular forma 90° − α; su pendiente es cot α = 1 / tan α.

**Abatimiento de un plano.** Se toma como charnela una **horizontal** del plano (cota h); cada punto P de cota c gira en un plano perpendicular a la charnela; su radio de giro es la hipotenusa del triángulo de catetos la distancia de P a la charnela (en proyección) y la diferencia de cotas |c − h|. Así se obtienen VM de figuras y ángulos, y se construyen figuras contenidas en el plano (desabatimiento por afinidad, como en diédrico).

**Distancias.** Punto-plano: perpendicular al plano por el punto, intersección y VM del segmento. Punto-recta: plano perpendicular a la recta por el punto. Rectas que se cruzan: como en diédrico (tema 42), mediante un plano paralelo a una que contenga a la otra.

**Ángulos.** De una recta con el plano de comparación: el ángulo α (arctan p). De dos rectas: abatiendo el plano que forman. De dos planos: sección por un plano perpendicular a la intersección y VM del ángulo.

### 9.8. Sólidos elementales

Se representan por la proyección de sus aristas o contornos y la cota de los vértices o de los puntos notables:
- **Pirámide** recta de base en un plano horizontal: base con su cota y vértice con la cota de la base más la altura; las aristas son rectas graduables. Una pirámide de base cuadrada con las cuatro caras de igual pendiente es una **cubierta a cuatro aguas** sobre planta cuadrada.
- **Prisma** recto: base y cota de las dos bases; con base en un plano inclinado, las aristas son perpendiculares a él (proyección paralela a la lmp e intervalo inverso).
- **Cono** recto de eje vertical: circunferencia de la base y cota del vértice; sus generatrices tienen todas la misma pendiente, y sus curvas de nivel son **circunferencias concéntricas** equidistantes: es la superficie de los **taludes** en las curvas de una explanación.
- **Esfera**: curvas de nivel circunferencias concéntricas no equidistantes.
- **Cilindro** de eje horizontal: contorno rectangular; sus horizontales son generatrices.
Las **secciones** de estos sólidos por planos se obtienen cortando horizontales de igual cota de la superficie y del plano, exactamente como en la intersección de planos.

### 9.9. Aplicaciones: cubiertas, terreno, perfiles y explanaciones

**Cubiertas.** Vocabulario: **faldón** (cada plano del tejado), **alero** (borde inferior, horizontal), **cumbrera** (intersección horizontal superior), **limatesa** (arista inclinada convexa, que reparte el agua), **limahoya** (arista inclinada cóncava, que la recoge).
Propiedad fundamental: si dos faldones tienen la **misma pendiente** y sus aleros están a la **misma cota**, su intersección se proyecta según la **bisectriz** del ángulo que forman los aleros. Si las pendientes son distintas, se hallan dos puntos con horizontales de igual cota.

**Construcción paso a paso: cubierta de una planta en L con faldones de igual pendiente** (figura 18; alas de 40 m de anchura, escala libre).
1. Dibujar la planta y numerar los aleros (todos a la misma cota).
2. En cada esquina **convexa**, trazar la **bisectriz** interior (45° si el ángulo es recto): limatesa.
3. En la esquina **cóncava** (entrante), trazar también la bisectriz: **limahoya**.
4. Donde se encuentran dos limas, nace una nueva intersección entre los faldones de los aleros no contiguos: si los aleros son paralelos, es una **cumbrera** horizontal (paralela a ellos, a media distancia).
5. Continuar hasta cerrar: cada faldón es un polígono que tiene un único alero.
6. Comprobación: el número de faldones es igual al de aleros (aquí, 6), y desde cualquier punto del tejado el agua debe poder llegar al alero sin encontrar "hoyos".
7. Cotas: cumbrera = cota del alero + 20 m × pendiente (20 m es la media anchura del ala). Con pendiente del 30 %: 6 m sobre el alero.

<svg xmlns="http://www.w3.org/2000/svg" width="260" height="215" viewBox="0 0 260 215">
  <polygon points="30,20 222,20 222,84 94,84 94,180 30,180" fill="none" stroke="black" stroke-width="1.6"/>
  <g stroke="black" stroke-width="1.2">
    <line x1="30" y1="20" x2="62" y2="52"/><line x1="222" y1="20" x2="190" y2="52"/><line x1="222" y1="84" x2="190" y2="52"/>
    <line x1="30" y1="180" x2="62" y2="148"/><line x1="94" y1="180" x2="62" y2="148"/>
  </g>
  <line x1="94" y1="84" x2="62" y2="52" stroke="black" stroke-width="1.2" stroke-dasharray="5,3"/>
  <line x1="62" y1="52" x2="190" y2="52" stroke="black" stroke-width="2.4"/>
  <line x1="62" y1="52" x2="62" y2="148" stroke="black" stroke-width="2.4"/>
  <g font-size="11" font-family="sans-serif">
    <text x="110" y="47">cumbrera</text><text x="98" y="78">limahoya</text><text x="160" y="76">limatesa</text>
    <text x="112" y="16">alero (cota 0)</text>
    <text x="6" y="210">Fig. 18. Cubierta de planta en L con faldones de igual pendiente</text>
  </g>
</svg>

**Superficies topográficas.** El terreno se representa por **curvas de nivel**: intersecciones con planos horizontales separados una distancia constante, la **equidistancia** (por ejemplo, 10 m en el MTN 1:50.000; no verificado para todas las hojas). Lectura: curvas juntas = pendiente fuerte; separadas = suave; las vaguadas tienen las curvas en "V" apuntando hacia arriba (aguas arriba) y las divisorias, hacia abajo. La **pendiente** entre dos curvas es la equidistancia dividida por la distancia horizontal entre ellas.

**Perfil del terreno** (sección por un plano vertical).
1. Trazar en el plano la **traza** del perfil (recta AB).
2. Marcar los puntos donde AB corta a cada curva de nivel, con su cota.
3. En papel aparte, sobre una línea horizontal, llevar las distancias entre esos puntos (escala horizontal del plano).
4. Levantar en cada punto su cota a una **escala vertical** que puede estar **realzada** (por ejemplo, ×5) para que se lea el relieve; indicarlo siempre.
5. Unir con curva continua (el terreno es continuo).

**Explanaciones.** Crear una plataforma horizontal (o inclinada) a una cota dada exige **desmonte** (cortar el terreno que queda por encima) y **terraplén** (rellenar donde queda por debajo). Los taludes se dan por su pendiente: valores habituales del orden de 1/1 en desmonte y 2/3 en terraplén (dependen del terreno; no son normativos). Procedimiento: trazar las horizontales de los planos de talud desde los bordes de la plataforma con el intervalo correspondiente (hacia afuera, subiendo en desmonte y bajando en terraplén); cortar cada horizontal de talud con la curva de nivel de igual cota: esos puntos definen el **límite** de la explanación. La **línea de paso** (o de ceros) separa desmonte y terraplén: es donde la plataforma corta al terreno.

### 9.10. Aplicación didáctica

**Situación de aprendizaje (Dibujo Técnico II): "El mirador de mi pueblo".** A partir de un fragmento real del **MTN 1:25.000** del IGN (descargable gratuitamente en el Centro de Descargas del CNIG) de una zona próxima al centro:
1. **Lectura del mapa**: escala, equidistancia, vaguadas y divisorias (interdisciplinar con Geografía).
2. **Perfil** de una ruta de senderismo con escala vertical realzada.
3. **Diseño** de un mirador: plataforma horizontal con taludes; obtener desmonte, terraplén y línea de paso.
4. **Cubierta** del mirador o de un refugio en L: faldones, limas y cumbreras.
5. **Digital**: comparación con el perfil automático de un visor cartográfico (Iberpix) o de un SIG libre (QGIS) (competencia específica 5).
6. **Exposición**: maqueta de cartón por capas (cada curva, una lámina) que hace "visible" la idea de plano acotado.

**Evaluación**: rúbrica con exactitud (perfil, cotas, límites de la explanación), lectura del mapa y presentación; autoevaluación con el perfil digital. **DUA**: maqueta táctil por capas; ampliación con cubiertas de pendientes distintas.

### 9.11. Conclusión

El sistema de planos acotados demuestra que para representar con exactitud basta una proyección si se añade la información que falta en forma de número. Su potencia está en el concepto de **pendiente e intervalo** y en una sola operación (cortar horizontales de igual cota), que resuelve intersecciones, cubiertas, perfiles y explanaciones. Es el sistema que conecta el aula de Dibujo con el territorio, la arquitectura y la ingeniería civil, y permite que el alumnado lea los mapas de su propio entorno.

**Bibliografía básica**
- Rodríguez de Abajo, F. J. *Geometría descriptiva. Tomo II: Sistema de planos acotados*. San Sebastián: Donostiarra (título del tomo no verificado).
- Izquierdo Asensi, F. *Geometría descriptiva*. Madrid: Paraninfo (incluye el sistema de planos acotados).
- Taibo Fernández, Á. *Geometría descriptiva y sus aplicaciones*. Madrid: Tébar Flores.
- Instituto Geográfico Nacional. *Mapa Topográfico Nacional de España 1:25.000* (hojas y documentación técnica). Madrid: IGN-CNIG.

---

## 10. Para recordar

1. **Geometría descriptiva**: representar el espacio en el plano de forma **reversible** y resolver gráficamente problemas métricos y de posición. Monge, *Géométrie descriptive* (1799; lecciones de 1795).
2. La proyección cilíndrica conserva paralelismo y razón simple; la VM solo en figuras **paralelas** al plano de proyección. Entre figura plana y proyección: **afinidad** (cilíndrica) u **homología** (central).
3. **Diédrico**: cota (altura sobre el PH) y alejamiento (distancia al PV); segundo bisector = proyecciones coincidentes. Intersección recta-plano: siempre **plano auxiliar** que contenga a la recta.
4. **Recta perpendicular a plano**: proyecciones perpendiculares a las trazas. Toda distancia = VM de un segmento perpendicular; todo ángulo = VM de un ángulo plano.
5. **Métodos**: giro (se mueve la figura), cambio de plano (se mueve el plano de proyección), abatimiento (se lleva el plano a un plano de proyección; afinidad de eje la charnela). Radio de abatimiento = hipotenusa, no la cota.
6. **Superficies radiadas**: generatriz por un vértice propio (cono, pirámide) o impropio (cilindro, prisma). Todas son **desarrollables**.
7. Secciones: **afinidad** en cilindros y prismas (eje = traza del plano secante en el plano de la base); **homología** en conos y pirámides (centro = vértice).
8. Cono de revolución: plano-eje > semiángulo → elipse; igual → parábola; menor → hipérbola (Dandelin, 1822).
9. Desarrollo del cono recto: sector de ángulo **θ = 360° · r / g**. Cilindro: rectángulo 2πr × h. Oblicuos: triangulación (cono) y sección recta (cilindro).
10. **Transformada**: la sección oblicua del cilindro recto se desarrolla como **sinusoide**; la sección recta, como recta; en los poliedros, como poligonal. La hélice se desarrolla como recta.
11. Solo hay **5 poliedros regulares** (Euclides, libro XIII). **C + V = A + 2** (Euler, 1758). Duales: cubo-octaedro, dodecaedro-icosaedro; tetraedro autodual.
12. Tetraedro: altura **a√6/3**; distancia entre aristas opuestas **a√2/2**. Cubo: diagonal **a√3**; con la diagonal vertical, planta hexágono regular. Octaedro: diagonal **a√2**.
13. Secciones notables: hexágono regular en el cubo (perpendicular a la diagonal por el centro) y en el octaedro; cuadrado de lado a/2 en el tetraedro. Cubo: nunca pentágono regular. Desarrollos: 11 del cubo y del octaedro, 2 del tetraedro.
14. **Superficies de revolución**: paralelos = circunferencias. Secciones: planos auxiliares horizontales. Intersecciones: planos auxiliares (ejes paralelos) o **esferas auxiliares** (ejes que se cortan). Dos cilindros de igual radio con ejes que se cortan: dos elipses (Monge).
15. **Planos acotados**: una proyección + cota + escala. **p = tan α = 1/i**. lmp perpendicular a las horizontales. Recta perpendicular a un plano: paralela a la lmp, intervalo inverso, sentido contrario. Cubiertas de igual pendiente: intersecciones según **bisectrices** de los aleros.
