## 1. Objeto y a quién obliga

Este tema es el **PT.0151, Comunicaciones en emergencias**. Fija las normas de uso de la radio y la **estructura y jerarquía** de las comunicaciones según el tipo de emergencia y los mandos desplegados. Busca **limpieza, orden y control**, y con ello más seguridad.

Se aplica en **todas las intervenciones** del CBCM. Obliga a su personal, a las tripulaciones de los medios aéreos, a los retenes, a la maquinaria pesada, a las patrullas de vigilancia, a las UFA y a los recursos de apoyo.

La jefatura del CBCM y la **Jefatura de Sala de CECOP** pueden decidir, de forma **justificada**, que se usen otros canales.

## 2. Radio primero, teléfono como excepción

De ordinario se habla por **radio**. Con CECOP o con el Puesto de Mando solo se usa el **teléfono** en cuatro casos:

- cuando es **imposible** comunicar por radio;
- para información que **no es de interés general** para el resto y que ocuparía mucho tiempo la red;
- para comunicaciones **"sensibles"**;
- cuando otra norma o instrucción lo diga expresamente.

> **Trampa típica:** no se usa el teléfono "porque es más cómodo" ni para dar instrucciones a los Alfa. Cayó en 2025.

## 3. Los canales

| Canal | Para qué sirve |
|---|---|
| **OPERATIVO 2, 3 y 4** | Uno por zona. **Activación** de recursos y, de ordinario, gestión de la intervención con CECOP |
| **COORDINACIÓN 2, 3 y 4** | Gestión cuando hay **más de 6 recursos activados** (G1 + G2 + G3 + UMJ) |
| **COORDINACIÓN 1** | Segundo canal de coordinación en la misma zona |
| **SECTOR X.1, X.2, X.3** | Alfa con su jefe de sector. Tres por zona. Si faltan, los de la zona 1 (Sector 1.X) |
| **DIRECTO** | Alfa con su dotación |
| **AÉREO 1** | Comunicación JOA con CMA, por TETRA |
| **Banda Aérea (BA)** | Medios aéreos |

Desde la **C2** (clave 2, salida a la intervención), los recursos terrestres dejan la emisora del vehículo en el **canal de gestión**. Por defecto es el Operativo de la zona. Ese es el canal por el que se comunicaría un **SOS**.

## 4. Quién habla con quién

- En cada intervención hay un **único interlocutor** con CECOP, en ambas direcciones: el **Jefe de intervención** o la persona en quien delegue.
- La excepción son las **claves de estado**, que da cada recurso.
- Si está el **PC/PCL**, la interlocución con CECOP pasa por él.
- Una dotación **en camino** que sabe que hay otros recursos en el lugar pide información al **Jefe de intervención**, no a CECOP.
- Cada eslabón intermedio usa **2 canales**: uno hacia arriba y otro hacia abajo.
- Cada Alfa y cada JX lleva **2 emisoras portátiles**. El JX lleva además un equipo de **Banda Aérea**.
- El personal de un recurso puede llegar a manejar **hasta 3 canales**: gestión, sector y directo.

## 5. Las cuatro estructuras de intervención

| Tipo | Con CECOP | Dentro de la intervención |
|---|---|---|
| **Elemental** | El Alfa es el Jefe de intervención. **OPERATIVO-X** | DIRECTO con su dotación |
| **Básica** | Jefe de intervención por **OPERATIVO-X** | Con los Alfa por el **mismo DIRECTO** que usa el Alfa con su dotación. Si hay mucho tráfico, por un canal de red, que puede ser COORDINACIÓN-X |
| **Intermedia** | Jefe de intervención por **COORDINACIÓN-X** | Se abren **sectores**. Jefes de sector: COORDINACIÓN-X hacia arriba y SECTOR hacia abajo |
| **Avanzada** | A través del **PC/PCL**, por **OPERATIVO de zona** | Igual que la intermedia, con elementos de apoyo |

### Detalles de la intermedia

- Cada sector tiene su propio canal de red y un canal **DIRECTO diferente**, para evitar interferencias. Es una medida de **seguridad**.
- Criterio propuesto: que coincidan los números. Sector 4.1 con DIRECTO 1.1, Sector 4.3 con DIRECTO 1.3.
- Si el Jefe de intervención lleva también un sector, habla por COORDINACIÓN X con los demás jefes de sector **y** con los recursos de su sector.
- Si un mando intermedio con dotación hace de jefe de sector, usa COORDINACIÓN X hacia arriba y **DIRECTO** con sus recursos y su dotación.

### Elementos de apoyo de la avanzada

- **Punto de tránsito**: COORDINACIÓN X.
- **JOA**: COORDINACIÓN X.
- **CMA**: a través del JOA, que habla con él por **AÉREO 1**.

> **Trampa típica:** en la intermedia CECOP está en **COORDINACIÓN**. Al llegar el PC/PCL, el enlace con CECOP vuelve al **OPERATIVO** de zona. Cayó en 2025.

## 6. Medios aéreos

Por seguridad, si hay **más de 2 helicópteros** en el mismo incendio, se habla con ellos por **Banda Aérea**.

| Situación en incendio forestal | Desde tierra con los medios aéreos |
|---|---|
| 1ª alarma (hasta 2 helicópteros) | TETRA, **OPERATIVO X** |
| 2ª y 3ª alarma (más de 2) | **BANDA AÉREA** |

La otra red queda como respaldo.

- Con un **CMA embarcado**, los medios aéreos forman un **sector funcional** y el CMA es su jefe. Es el **único interlocutor** con ellos, siempre por Banda Aérea. La excepción son los técnicos de brigada con su propia aeronave.
- El Jefe de intervención habla con el CMA **a través del JX embarcado** en HD0/HD1. Si no hay, **a través del JOA por TETRA AÉREO 1**.
- Si un medio aéreo se dedica en exclusiva a un sector, el Jefe de intervención puede **autorizar** que hable directamente con el jefe de sector, con el visto bueno del CMA en su caso.
- El **técnico de brigada** lleva **2 portátiles TETRA**: Directo con su dotación y otro con el Jefe de intervención o de sector. Puede usar BA con su helicóptero, lo mínimo imprescindible.
- Las claves **C3 y C5** de los medios aéreos de **otras administraciones** las comunica el **JOA o el CMA** por el canal de gestión.

### Frecuencias de Banda Aérea en la Comunidad de Madrid

- **Trabajo: 122.475**
- **Reserva: 129.825**

## 7. Otras administraciones

No hay un sistema de comunicaciones común a todos. Por eso cada organismo envía un **enlace** al Puesto de Mando. Tiene que estar **identificado, presente** y con **capacidad de mando** sobre sus medios. Es el interlocutor con el Jefe de intervención.

- En intervenciones conjuntas se usan los equipos disponibles: TETRA en préstamo o PMR.
- En provincias limítrofes, el mando del CBCM puede usar la **emisora PMR** que llevan las **UMJ**.
- En los túneles de **Guadarrama (AP-6)** y en el **aeropuerto de Barajas** hay canales específicos.

## 8. SOS y buenas prácticas

### Mensaje de emergencia

Se lanza siempre por el **canal de gestión**, común a todos. Lo lanza el **mando de la dotación afectada**:

> "EMERGENCIA, EMERGENCIA, EMERGENCIA, Dotación PP.XY, ubicada en …, comunica emergencia por (tipo de accidente)"

- Todos guardan **silencio** en la red.
- Responde el **inmediato superior**. En su defecto, el Jefe de intervención. En su defecto, **CECOP o PC-PCL**.
- Se confirma el motivo y se identifica la ubicación: referencias claras, GIS, Tetra AVL, portátil o móvil.
- Si hay sectores, el Alfa lo comunica al **jefe de sector** y este al Jefe de intervención.

### Disciplina de radio

- Pensar antes de hablar y **escuchar siempre** antes de transmitir.
- Pulsar el PTT y **esperar 2 segundos**.
- Mensajes **claros, cortos y concisos**.

### Si falla la cobertura

- En sótanos o garajes puede designarse a un miembro de la dotación como **puente de comunicaciones**.
- Si el problema es de cobertura TETRA en la zona, se valora el vehículo **Estación Base Móvil TETRA**.

## Para recordar

- La **activación** siempre va por el **OPERATIVO** de zona.
- **Más de 6 recursos**: COORDINACIÓN. Segundo canal en la zona: **COORDINACIÓN 1**.
- Un **único interlocutor**, el Jefe de intervención. Las claves las da cada recurso.
- Elemental y básica: **OPERATIVO**. Intermedia: **COORDINACIÓN**. Avanzada con PC/PCL: **OPERATIVO**.
- Cada sector, un **DIRECTO distinto**, por seguridad.
- **Más de 2 helicópteros**: Banda Aérea.
- JOA con CMA: **AÉREO 1**.
- BA: **122.475** de trabajo y **129.825** de reserva.
- SOS por el **canal de gestión**, tres veces "EMERGENCIA".
- PTT y **2 segundos**.
- **2 portátiles** por Alfa y por JX. El JX, además, Banda Aérea.
