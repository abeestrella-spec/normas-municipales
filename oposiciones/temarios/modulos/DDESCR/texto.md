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

