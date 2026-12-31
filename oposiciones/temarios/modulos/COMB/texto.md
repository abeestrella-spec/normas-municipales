## 1. Por qué importan las comunicaciones

El CBCM usa el sistema **TETRA**, que es digital. Los servicios de bomberos pasaron de lo **analógico** (interferencias, poca privacidad) a lo **digital** (DMR y TETRA), con mejor audio, más alcance, **encriptación** y envío de datos.

Dos palabras que se confunden:

| Concepto | Qué es |
|---|---|
| **Redundancia** | Tener **varios sistemas** independientes: si uno falla, otro lo sustituye |
| **Resiliencia** | Que el sistema sea **robusto** y funcione en condiciones extremas |

> **Trampa típica:** "robusto en condiciones extremas" es resiliencia, no redundancia. Cayó en 2025.

## 2. Ondas: lo mínimo que hay que saber

- Las ondas electromagnéticas viajan a **300.000 km/s** en el vacío.
- **Frecuencia:** ciclos por segundo. Se mide en **hertzios (Hz)**.
- **Longitud de onda:** distancia entre dos puntos equivalentes seguidos. Se mide en **metros**.
- Son **inversas**: a onda más larga, frecuencia más baja.
- **Amplitud:** la altura máxima de la onda. Cayó en 2018.

El espectro, de menos a más frecuencia: **radio, microondas, infrarrojo, luz visible, ultravioleta, rayos X y rayos gamma**.

| Región | Frecuencia típica |
|---|---|
| Radio | de kHz a varios GHz |
| Microondas | 1 a 300 GHz |
| Infrarrojo | 300 GHz a 400 THz |
| Luz visible | 400 a 700 THz |
| Ultravioleta | 700 THz a 30 PHz |
| Rayos X | 30 PHz a 30 EHz |
| Rayos gamma | más de 30 EHz |

## 3. Bandas de radio

Cada banda multiplica por diez la anterior. Aprende una y salen todas.

| Banda | Frecuencia | Longitud de onda | Uso típico |
|---|---|---|---|
| **VLF** | 3 a 30 kHz | 30.000 a 10.000 m | Submarinos |
| **LF** | 30 a 300 kHz | 10.000 a 1.000 m | Enlaces a gran distancia sobre el mar |
| **MF** | 300 kHz a 3 MHz | 1.000 a 100 m | Radiodifusión en AM |
| **HF** | 3 a 30 MHz | 100 a 10 m | Media y larga distancia |
| **VHF** | **30 a 300 MHz** | 10 a 1 m | Comunicaciones móviles, TV y **FM** |
| **UHF** | **300 MHz a 3 GHz** | 1 a 0,1 m | Comunicaciones móviles, radar, telemetría |
| **SHF** | 3 a 30 GHz | 0,1 a 0,01 m | Microondas |
| **EHF** | 30 a 300 GHz | 0,01 a 0,001 m | Radar, enlaces fijos, satélite |

> **Trampa típica:** MF y HF dependen de la actividad solar. VHF y UHF son las de comunicaciones móviles.

## 4. Modulación, interferencias y atenuación

**Modular** es variar una propiedad de la **onda portadora** para llevar información.

| | AM | FM |
|---|---|---|
| Qué varía | La **amplitud** | La **frecuencia** |
| A favor | Simple y barata | Mejor sonido y menos ruido |
| En contra | Más interferencias | Más compleja |

- **Interferencia:** molestan otras señales, equipos eléctricos o tormentas solares.
- **Atenuación:** la señal **pierde intensidad** por distancia, obstáculos o tiempo atmosférico. Se compensa con **amplificadores y repetidores**.

## 5. PMR, DMR y TETRA

| Sistema | Tipo | Lo que lo distingue |
|---|---|---|
| **PMR** (*Private Mobile Radio*) | **Analógico** | Frecuencias privadas, robusto y fácil de usar |
| **DMR** (*Digital Mobile Radio*) | Digital | Buen audio, **eficiencia espectral**, texto y GPS |
| **TETRA** (*Terrestrial Trunked Radio*) | Digital, para **seguridad pública y emergencias** | Encriptación de extremo a extremo, muchos usuarios a la vez, llamadas de grupo y de emergencia prioritarias |

## 6. Modo repetidor y modo directo

| | Modo directo (simplex) | Modo repetidor |
|---|---|---|
| Frecuencias | **La misma** para transmitir y recibir | Transmite en una y recibe en otra |
| Elemento intermedio | No hay | **Repetidor** |
| Alcance | Pequeño, **1 km** como máximo sin obstáculos | Mucho mayor |
| Uso | Dentro del **propio equipo** | Entre parques, con otra dotación a distancia o entre mandos |
| Punto débil | Alcance y un solo canal | Depende de la infraestructura; pequeño retraso |
| En TETRA | **DMO** | **TMO** (modo red) |

> **Trampa típica:** en **túneles y metro** falla el modo repetidor. Allí solo sirve el **directo**, con otro equipo cerca.

## 7. Telefonía móvil y satélite

| Generación | Clave | Qué aportó |
|---|---|---|
| **GSM** | TDMA | Primera telefonía digital global. SMS |
| **GPRS** | Conmutación de paquetes | Internet móvil por primera vez |
| **UMTS (3G)** | WCDMA | Videollamada y multimedia |
| **4G** | LTE | Vídeo en alta definición y baja latencia |
| **5G** | Hasta 10 Gbps, menos de 1 ms | Muchos dispositivos, realidad aumentada, IoT. Aún poco desarrollado en el CBCM |

| Satélite | Clave |
|---|---|
| **GEO** | Fijo sobre un punto. Cobertura continua, **más latencia** |
| **LEO** | Órbita baja, **menos latencia**. Móviles y banda ancha |
| **MEO** | Punto medio |

El satélite no depende de la infraestructura terrestre. Sus pegas son el **coste**, la **latencia** y las condiciones atmosféricas. Las **tabletas de los mandos** del CBCM están conectadas con la aplicación de gestión de incidentes.

## 8. Equipos TETRA del CBCM

| Terminal | Alimentación | Alcance |
|---|---|---|
| **Base** | Red eléctrica, antena en alto | El mayor |
| **Móvil** | Batería del vehículo | Grande |
| **Portátil** | Batería de litio | El menor |

**Funciones TETRA:**

- **Llamada individual:** uno a uno, como un teléfono.
- **Llamada en grupo:** un usuario con su grupo, ya configurado.
- **DMO:** modo directo, sin red. **TMO:** modo red, el habitual.
- **SDS:** mensaje de estado. Envía las **claves**.
- **Servicio de datos breves:** textos, como un SMS.
- **AVL:** envía la **posición GPS** a la central.

**PTT** (*Push-To-Talk*) es el botón para hablar. El de **cable rizado** se usa en incendios forestales y asistencias técnicas; el de **pecho**, en incendios estructurales. El **micrófono craneal** va en el casco y cancela el ruido.

## 9. Cómo se habla por radio

Elementos de la comunicación: **mensaje, emisor, receptor y canal**.

La voz suma **tono** (ni grave ni agudo), **timbre** (neutro, sin emoción) e **intensidad** (volumen normal). El mensaje debe ser **breve, conciso y uniforme**.

- Entre recursos, o con CECOP, siempre por **emisora** si se puede.
- Se habla de **usted**. No hace falta saludar ni dar las gracias.
- No se interrumpe: se espera al "recibido" anterior.
- Con mucho ruido, cambia de canal o usa el teléfono.

**Los pasos, en orden:**

1. Pensar el mensaje.
2. Comprobar que hay silencio en la red.
3. Pulsar el PTT.
4. Esperar **dos segundos**.
5. "Atención [receptor] de [emisor]".
6. "Adelante [emisor] para [receptor]".
7. Dar el mensaje.
8. "Recibido", que **finaliza** la comunicación.
9. Soltar el botón, sin decir nada.

> **Trampa típica:** primero se nombra al **receptor** y después al emisor: "CECOP de 21.30".

- **Números:** en ordinal, y **"negativo" para el cero**. El 1304 es "primero, tercero, negativo, cuarto".
- **No:** "Negativo november". **Sí:** "Afirmativo sierra".
- **Prueba:** "Control de escucha". Se responde "alto y claro" o "entrecortado".
- **Emergencia propia:** se añade "**URGENTE**".
- **"Silencio en la red":** lo piden CECOP o el Jefe de Intervención. Nadie habla hasta que den paso, salvo algo muy urgente.

**Alfabeto OACI:** Alpha, Bravo, Charlie, Delta, Echo, Foxtrot, Golf, Hotel, India, Juliet, Kilo, Lima, Mike, November, Oscar, Papa, Quebec, Romeo, Sierra, Tango, Uniform, Victor, Whiskey, X-Ray, Yankee, Zulu.

## 10. Claves de estado

| Clave | Significado | Detalle |
|---|---|---|
| **0** | Inoperativo | Avería, sin combustible u otra causa |
| **1** | Operativo | **Solo** después de una clave 0 |
| **2** | Salida a la intervención | Al ponerse en marcha. Desde el parque o el vehículo |
| **3** | Llegada a la intervención | El mando puede darla por todo el tren de salida |
| **4** | Siniestro controlado | **Solo** el jefe de intervención |
| **5** | Salida desde el siniestro | Al parque, o a otro siniestro (y entonces, clave 2) |
| **6** | Llegada al parque | La da el recurso o la emisora |

Las claves se comunican **siempre a CECOP**. La **2 y la 6 no se dicen de voz**: se envían con el botón del vehículo.

## Para recordar

- Redundancia, varios sistemas. Resiliencia, aguantar.
- VHF: 30 a 300 MHz. UHF: 300 MHz a 3 GHz.
- Directo: misma frecuencia, 1 km. Repetidor: dos frecuencias.
- El 0 es "negativo". Primero el receptor, luego el emisor.
- Clave 4, solo el jefe de intervención. Claves 2 y 6, con botón.
