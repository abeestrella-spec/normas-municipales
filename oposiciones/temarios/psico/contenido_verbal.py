"""Contenido escrito a mano de los tests psicotécnicos: verbal, ortografía, lógica y mecánica.

Formato de cada línea: enunciado | correcta | tres incorrectas [| explicación].
Son ejercicios propios, no preguntas de examen. Los usan los generadores de temarios/tools/psico_bomberos.py.
"""


def filas(s):
    r = [[c.strip() for c in l.split('|')] for l in s.strip().splitlines() if l.strip()]
    assert all(len(x) in (5, 6) for x in r), [x for x in r if len(x) not in (5, 6)]
    return r


SINONIMOS = filas('''
ABNEGACIÓN | Sacrificio | Orgullo | Pereza | Alegría
ACATAR | Obedecer | Discutir | Atacar | Aplazar
AFABLE | Amable | Hablador | Torpe | Frágil
ALEATORIO | Fortuito | Repetido | Rápido | Ajeno
AMAINAR | Aflojar | Amanecer | Reunir | Empeorar
APREMIANTE | Urgente | Valioso | Molesto | Lejano
ARDUO | Difícil | Caliente | Valiente | Seco
ATENUAR | Suavizar | Atender | Encender | Alargar
CERCIORARSE | Asegurarse | Acercarse | Enfadarse | Rendirse
CONCISO | Breve | Exacto | Confuso | Firme
DILIGENTE | Cuidadoso | Autoritario | Distraído | Elegante
DISUADIR | Desaconsejar | Disolver | Animar | Distinguir
EFÍMERO | Pasajero | Eterno | Delicado | Enfermizo
ENMENDAR | Corregir | Encargar | Empeñar | Recordar
ESCUETO | Sobrio | Oculto | Hueco | Largo
EXHAUSTIVO | Completo | Cansado | Vacío | Excesivo
FORTUITO | Casual | Fuerte | Afortunado | Previsto
IDÓNEO | Adecuado | Idéntico | Ideal | Soñador
IMPÁVIDO | Sereno | Pálido | Impaciente | Cobarde
INDEMNE | Ileso | Indefenso | Herido | Pagado
MITIGAR | Aliviar | Dividir | Provocar | Investigar
PERSPICAZ | Agudo | Constante | Sudoroso | Tozudo
RAUDO | Veloz | Ronco | Rudo | Robado
SUBSANAR | Remediar | Curar una herida | Someter | Hundir
''')

ANTONIMOS = filas('''
ABUNDANCIA | Escasez | Riqueza | Exceso | Reparto
ANSIOSO | Sosegado | Deseoso | Hambriento | Nervioso
ASCENDER | Bajar | Subir | Mandar | Avanzar
AUDAZ | Miedoso | Atrevido | Sordo | Veloz
CÓNCAVO | Convexo | Hondo | Curvo | Hueco
DISPERSAR | Agrupar | Esparcir | Disparar | Perder
FLEXIBLE | Rígido | Elástico | Blando | Delgado
HUMILDE | Soberbio | Modesto | Pobre | Sencillo
INNATO | Aprendido | Natural | Nacido | Inútil
LÚCIDO | Ofuscado | Brillante | Claro | Despierto
NEGLIGENTE | Cuidadoso | Descuidado | Negativo | Lento
OPACO | Transparente | Oscuro | Mate | Espeso
PRÓDIGO | Tacaño | Generoso | Prodigioso | Hijo
PROLIJO | Conciso | Extenso | Cuidado | Prohibido
SÓLIDO | Endeble | Firme | Macizo | Solitario
VETERANO | Novato | Experto | Anciano | Soldado
''')

ANALOGIAS = filas('''
Bombero es a manguera como carpintero es a | Sierra | Madera | Mesa | Taller | La herramienta con la que trabaja cada uno.
Agua es a sed como comida es a | Hambre | Plato | Cocina | Pan | Lo primero quita lo segundo.
Capítulo es a libro como peldaño es a | Escalera | Madera | Subir | Pasillo | Es una de las partes que forman el conjunto.
Termómetro es a temperatura como manómetro es a | Presión | Mano | Caudal | Velocidad | El instrumento y lo que mide.
Casco es a cabeza como guante es a | Mano | Cuero | Frío | Dedo | La prenda y la parte del cuerpo que protege.
Chispa es a incendio como gota es a | Inundación | Agua | Grifo | Nube | Lo pequeño que puede acabar en lo grande.
Rápido es a lento como húmedo es a | Seco | Mojado | Agua | Lluvia | Son contrarios.
Médico es a hospital como maestro es a | Escuela | Alumno | Pizarra | Lección | La persona y el lugar donde trabaja.
Rueda es a coche como pata es a | Mesa | Zapato | Correr | Madera | La parte que sostiene el conjunto.
Semilla es a planta como huevo es a | Ave | Nido | Tortilla | Cáscara | De lo primero nace lo segundo.
Litro es a volumen como kilogramo es a | Masa | Balanza | Metro | Gramo | La unidad y la magnitud que mide.
Hambre es a comer como cansancio es a | Descansar | Correr | Cama | Trabajo | La necesidad y lo que la resuelve.
Isla es a mar como oasis es a | Desierto | Palmera | Agua | Camello | Lo primero está rodeado por lo segundo.
Autor es a novela como arquitecto es a | Edificio | Plano | Ladrillo | Ciudad | La persona y la obra que crea.
Frenar es a acelerar como vaciar es a | Llenar | Tirar | Vaso | Verter | Son acciones contrarias.
Colmena es a abeja como establo es a | Caballo | Paja | Campo | Jinete | El lugar y el animal que lo ocupa.
Tijera es a cortar como pala es a | Cavar | Tierra | Jardín | Mango | La herramienta y la acción.
Humo es a fuego como fiebre es a | Infección | Termómetro | Frente | Enfermera | La señal y lo que suele haber detrás.
Llave es a cerradura como contraseña es a | Cuenta | Letra | Teclado | Memoria | Lo primero abre lo segundo.
Frío es a helado como caliente es a | Ardiente | Templado | Tibio | Verano | Lo segundo es lo mismo en grado mayor.
Arena es a playa como nieve es a | Pista de esquí | Frío | Esquiador | Blanco | El material que cubre el lugar.
Capitán es a barco como director es a | Orquesta | Violín | Partitura | Concierto | La persona y el conjunto que dirige.
Fusible es a circuito como válvula de seguridad es a | Caldera | Agua | Fontanero | Llave inglesa | El elemento que protege y lo que protege.
Ayer es a hoy como hoy es a | Mañana | Semana | Tarde | Anteayer | El día siguiente.
''')

# Conclusiones: enunciado | la que se deduce | tres que no se deducen | por qué
CONCLUSIONES = filas('''
Todos los vehículos del parque están revisados. La autoescala está en el parque y es uno de sus vehículos. | La autoescala está revisada | Solo la autoescala está revisada | La autoescala está averiada | Todo lo revisado está en el parque | Lo que vale para todos vale para cada uno.
Ningún equipo caducado se usa. Esta cuerda está caducada y es un equipo. | Esta cuerda no se usa | Todas las cuerdas están caducadas | Lo que no se usa está caducado | Esta cuerda se usa poco | Si ninguno se usa, tampoco este.
Si suena la alarma, el turno sale. El turno no ha salido. | La alarma no ha sonado | La alarma ha sonado | El turno saldrá más tarde | La alarma está rota | Si hubiera sonado, habría salido.
Algunos nadadores son escaladores. Todos los escaladores tienen licencia. | Algunos nadadores tienen licencia | Todos los nadadores tienen licencia | Todos los que tienen licencia escalan | Ningún nadador tiene licencia | Los nadadores que escalan tienen licencia. Del resto no se sabe.
Todos los tornos son máquinas. Ninguna máquina es de papel. | Ningún torno es de papel | Todas las máquinas son tornos | Algunos tornos son de papel | Todo lo que no es de papel es una máquina | Los tornos están dentro de las máquinas.
Si llueve, la calle se moja. La calle está mojada. | No se puede saber si ha llovido | Ha llovido | No ha llovido | Va a llover | Puede haberse mojado por otra causa, como una manguera.
Ana es más alta que Luis. Luis es más alto que Marta. | Ana es más alta que Marta | Marta es más alta que Ana | Ana y Marta miden lo mismo | Luis es el más alto | El orden es Ana, Luis y Marta.
Todos los turnos de noche tienen conductor. El turno de Irene no tiene conductor. | El turno de Irene no es de noche | El turno de Irene es de noche | Irene no sabe conducir | Todos los turnos de día tienen conductor | Si fuera de noche, tendría conductor.
Algunas mangueras son rojas. Todas las mangueras se secan en la torre. | Algo rojo se seca en la torre | Todo lo rojo se seca en la torre | Todas las mangueras son rojas | Lo que se seca en la torre es rojo | Las mangueras rojas también se secan allí.
O la fuga es de agua o es de gas. Se ha comprobado que no es de gas. | La fuga es de agua | No hay fuga | La fuga es de las dos cosas | No se puede saber | Descartada una, queda la otra.
Si la batería falla, la radio se apaga. Si la radio se apaga, el equipo vuelve. La batería ha fallado. | El equipo vuelve | La radio sigue encendida | El equipo no tiene radio | El equipo cambia la batería | Una cosa lleva a la siguiente.
Ningún aspirante sin carné es admitido. Pablo es aspirante y ha sido admitido. | Pablo tiene carné | Todos los que tienen carné son admitidos | Pablo no tiene carné | Pablo será bombero | Si no lo tuviera, no lo habrían admitido.
''')

MECANICA = filas('''
¿Qué mango permite aflojar una tuerca con menos fuerza? | El más largo | El más corto | El más grueso | Da igual la longitud | A más distancia del eje, menos fuerza para el mismo giro.
Para abrir una puerta pesada con menos esfuerzo, ¿dónde conviene empujar? | Lejos de las bisagras | Junto a las bisagras | En el centro | En cualquier punto | Cuanto más lejos del eje de giro, menos fuerza.
Subes la misma caja por dos rampas sin rozamiento hasta la misma altura. ¿En cuál empujas con menos fuerza? | En la más larga | En la más corta | En la más empinada | En las dos igual | La rampa larga tiene menos pendiente.
¿Qué zapato se hunde menos en la nieve blanda? | El de suela más ancha | El de tacón fino | El más pesado | El de suela más estrecha | El peso se reparte en más superficie.
Una carretilla tiene la rueda delante y la carga en medio. ¿Dónde pones la carga para levantarla con menos fuerza? | Cerca de la rueda | Cerca de las manos | En el centro exacto | Fuera de la caja | Así la carga está más cerca del punto de apoyo.
Dos depósitos abiertos tienen el agua a la misma altura, uno ancho y otro estrecho. ¿Dónde hay más presión en el fondo? | Igual en los dos | En el ancho | En el estrecho | En el que pesa más | La presión depende de la altura del agua, no de la anchura.
Un tubo se estrecha y por él pasa siempre el mismo caudal de agua. En la parte estrecha, el agua va | Más deprisa | Más despacio | Igual de deprisa | Parada | Por menos sección tiene que pasar la misma agua.
Una furgoneta frena de golpe. La caja suelta que lleva detrás se desplaza hacia | Delante | Detrás | La derecha | No se mueve | Por inercia sigue avanzando.
Un muelle se estira 2 cm al colgar 1 kg. Dentro de su límite, ¿cuánto se estira al colgar 3 kg? | 6 cm | 3 cm | 5 cm | 8 cm | El alargamiento es proporcional al peso: 3 por 2.
¿Qué vehículo vuelca con más facilidad en una curva, a igual velocidad y anchura? | El de centro de gravedad alto | El de centro de gravedad bajo | El más largo | El de ruedas más anchas | Con el peso arriba, hace falta menos fuerza para volcarlo.
Dos piezas del mismo peso, una de hierro y otra de corcho macizo. ¿Cuál ocupa más? | La de corcho | La de hierro | Las dos igual | La de hierro si está fría | El corcho es menos denso.
Un eje gira solidario con una rueda grande y otra pequeña. ¿Qué punto va más rápido? | El borde de la rueda grande | El borde de la rueda pequeña | El centro del eje | Todos igual | Da las mismas vueltas, pero recorre más distancia.
Al calentar una barra de metal, su longitud | Aumenta | Disminuye | No cambia | Se reduce a la mitad | El metal se dilata con el calor.
¿Qué cuerda aguanta más tensión, si el material es el mismo? | La más gruesa | La más larga | La más fina | La de color claro | Reparte la fuerza en más sección.
Dos personas llevan un tronco uniforme, una en cada extremo. ¿Quién soporta más peso? | Las dos lo mismo | La de delante | La de detrás | La más alta | El peso está en el centro, a la misma distancia de las dos.
Dos personas llevan un tronco uniforme. Una va en un extremo y la otra se ha acercado al centro. ¿Quién soporta más peso? | La que está más cerca del centro | La que sigue en el extremo | Las dos lo mismo | Ninguna de las dos | Está más cerca del centro de gravedad.
''')

# Palabra mal escrita > forma correcta y regla
FALTAS = [l.split('>') for l in '''
absorver>absorber: con b
hechar>echar: sin h
exhuberante>exuberante: sin h
prohivir>prohibir: con b
desición>decisión: primero c y luego s
inflacción>inflación: con una sola c
transtorno>trastorno: sin n
espectativa>expectativa: con x
exparcir>esparcir: con s
expléndido>espléndido: con s
estrangero>extranjero: con x y con j
garage>garaje: con j
cónyugue>cónyuge: sin u tras la g
erbívoro>herbívoro: con h
desaucio>desahucio: con h intercalada
alaraca>alharaca: con h intercalada
almoada>almohada: con h intercalada
adbertir>advertir: con d y v
obserbar>observar: con v
móbil>móvil: con v
rebisar>revisar: con v
vuque>buque: con b
recojer>recoger: con g
dirijir>dirigir: con g
condugeron>condujeron: con j
tragimos>trajimos: con j
exijir>exigir: con g
aptitut>aptitud: con d final
diversidaz>diversidad: con d final
insendio>incendio: con c
picina>piscina: con sc
conciente>consciente: con sc
adolecente>adolescente: con sc
convinación>combinación: con m y b
imbierno>invierno: con n y v
enbolsar>embolsar: con m antes de b
canpamento>campamento: con m antes de p
inmóbil>inmóvil: con v
exámen>examen: sin tilde, es llana y acaba en n
jóven>joven: sin tilde, es llana y acaba en n
volúmen>volumen: sin tilde, es llana y acaba en n
arbol>árbol: con tilde, es llana y no acaba en n, s ni vocal
dificil>difícil: con tilde, es llana y acaba en l
util>útil: con tilde, es llana y acaba en l
rapido>rápido: con tilde, es esdrújula
telefono>teléfono: con tilde, es esdrújula
vehiculo>vehículo: con tilde, es esdrújula
tambien>también: con tilde, es aguda y acaba en n
extincion>extinción: con tilde, es aguda y acaba en n
raiz>raíz: con tilde, hay hiato
baul>baúl: con tilde, hay hiato
caido>caído: con tilde, hay hiato
heroe>héroe: con tilde, es esdrújula
fuí>fui: sin tilde, es una sola sílaba
dió>dio: sin tilde, es una sola sílaba
construído>construido: sin tilde, ui es siempre diptongo
'''.strip().splitlines()]

BIEN = '''abrir absolver acoger agujero ahínco ahorrar alhaja ambulancia aprehender árbitro arnés autobús avería
bávaro bengala bilingüe bóveda brújula buhardilla cadáver carácter césped chasis cigüeña cohibir coger conducir convoy cráter
débil descender desván deshacer digerir eje elegir emergencia encía envase escasez escena excavar exceso exhalar exhausto exhibir
fértil flexible fascículo fuselaje gálibo generar gimnasio grúa guion habilidad hélice herir hervir hidrante higiene hincapié hormigón hueco húmedo
imagen imágenes ingeniero inhalar inhibir jersey jirafa lápiz lingüística llover maíz mecánico murciélago néctar nevada ojeada orden órdenes óxido
paraguas párroco pingüino polvo polvorín presión proteger proveer próximo rehén rehusar relevo reloj reptil resumen reúne salvamento sexto sobrevivir
subrayar táctil tórax tráquea trébol túnel umbral válvula vaho vendaje vértebra vestíbulo vigía víveres volcán volver yacer yunque zaguán zanja zanahoria'''.split()

HUECOS = filas('''
«___ una fuga en el sótano; avisa al jefe.» | Hay | Ahí | Ay | Ahy | Del verbo haber.
«Deja la escalera ___, junto al muro.» | ahí | hay | ay | hahí | Indica un lugar.
«Espero que ___ llegado a tiempo.» | haya | halla | aya | allá | Del verbo haber: haya llegado.
«La víctima se ___ en la tercera planta.» | halla | haya | aya | allá | Del verbo hallar, encontrarse.
«Vamos ___ si queda alguien dentro.» | a ver | haber | a haber | ha ver | Equivale a «vamos a mirar».
«Tiene que ___ otra salida.» | haber | a ver | haver | aver | Infinitivo del verbo haber.
«No sé ___ no arranca la bomba.» | por qué | porque | porqué | por que | Pregunta indirecta: separado y con tilde.
«No salió ___ faltaba el conductor.» | porque | por qué | porqué | por que | Introduce la causa.
«Nadie explicó el ___ del retraso.» | porqué | porque | por qué | por que | Es un nombre: lleva artículo delante.
«Me ha ___ falta la linterna.» | hecho | echo | hechó | echado | Participio de hacer: hacer falta.
«Siempre ___ de menos a mi turno.» | echo | hecho | hecha | hécho | Echar de menos va sin h.
«Dime ___ vienes con nosotros o no.» | si | sí | cí | ci | Si condicional, sin tilde.
«___ casa está a diez minutos.» | Tu | Tú | Tus | Tuya | Posesivo, sin tilde.
«___ llevas la radio y yo la camilla.» | Tú | Tu | Te | Tus | Pronombre personal, con tilde.
«Quiero que me ___ el casco.» | dé | de | da | dá | Del verbo dar, con tilde.
«Ese equipo es para ___.» | mí | mi | me | mía | Pronombre personal, con tilde.
«Quiero ir, ___ no puedo.» | mas | más | maz | máz | Mas sin tilde equivale a pero.
«___ de cien personas salieron por su pie.» | Más | Mas | Maz | Máz | Indica cantidad, con tilde.
«El jefe ___ el informe ayer.» | revisó | reviso | rebisó | rebiso | Pasado: aguda acabada en vocal.
«Los bomberos ___ la carretera durante la noche.» | cortaron | cortarón | cortáron | kortaron | Llana acabada en n: sin tilde.
«El equipo ___ rápidamente a la zona.» | fue | fué | hue | fúe | Es una sola sílaba: sin tilde.
«¿___ está la toma de agua?» | Dónde | Donde | Dondé | Adonde | En las preguntas directas lleva tilde.
«El vehículo ___ varias veces de sitio.» | se movió | se mobió | se movio | sé movió | Mover va con v; aguda acabada en vocal.
«Les ___ que esperasen fuera.» | dijimos | digimos | dijímos | digímos | El pasado de decir va con j.
''')
