## 1. Para qué sirve tipificar

Este tema es la **Instrucción de trabajo IT.0141, Tipificación de los servicios en el CBCM**. Tipificar es ponerle a cada servicio su etiqueta correcta dentro de un árbol.

Importa sobre todo en dos momentos:

- **Al recibir la solicitud**: de la etiqueta depende qué recursos se asignan y la gravedad (1ª, 2ª o 3ª alarma).
- **Al cerrar el servicio**: es la etiqueta **definitiva**, la que se usa después para explotar la información.

La instrucción afecta a los servicios creados desde la aplicación de gestión, actualmente **SITREM**.

## 2. Quién tipifica y cuándo

1. El servicio entra desde **M112** o lo crea directamente el personal de CECOP.
2. La **pasarela M112-SITREM** asigna una tipificación **por defecto**.
3. El **Operador de CECOP** la detalla, la modifica o la confirma. La tarea de tipificar es **propia de los operadores**.
4. **J2 cierra** el servicio. Según el contenido del PPS, mantiene la tipificación o la cambia.

### Inicial y definitiva

- **Inicial**: lo que acontece según la información preliminar.
- **Definitiva**: **el trabajo que realmente se realiza**. Es la regla general al cerrar.

Si los recursos pasan a **C5 antes de llegar**, la definitiva será la **inicial**, salvo que haya información que apunte a otra.

> **Trampa típica:** la definitiva corresponde a la **intervención realizada**, no a la solicitada. En muchos casos coinciden, pero no siempre.

### "General" no es "OTROS"

| | General x | OTROS |
|---|---|---|
| **Qué es** | Una tipología **puente**, que asigna el sistema | La etiqueta para lo que no cabe en ninguna específica |
| **¿Permite cerrar?** | **No**. SITREM no lo permite | Sí |

## 3. Los siete grupos y sus ramas

Hay **7 grupos** y hasta **4 niveles** de detalle. SITREM los muestra por orden alfabético.

| Grupo | Ramas de segundo nivel |
|---|---|
| **1. Incendio** | Exterior. Interior |
| **2. Salvamento** | Rescate. Búsqueda |
| **3. Asistencia técnica** | Abejas. Saneamiento-Aseguramiento. Revisión. Hundimiento-Derrumbamiento. Incidentes con MMPP. Entrada en domicilio. Agua-Inundación-Achique. Desinfección. Accidente de tráfico sin atrapados. OTROS |
| **4. Otros** | Colaboración con otros organismos. Emergencia Aeropuerto. Falsa alarma. OTROS |
| **5. Prevención-Divulgación** | Actividad de Prevención. Actividad de Divulgación |
| **6. Maniobra** | Parque, RBQ, GERA, USAR, Barcas, Forestal, Conducción, Motosierra, Apertura de puertas, Plasma, Drones, ERIC, Actividad de Capacitación |
| **7. CECOP** | Ajeno CM. Anulado. Asistencia técnica. Columna de humo. Consulta. Incendio. Prueba. Salvamento. OTROS |

### Tercer nivel de los más preguntados

- **Incendio / Exterior**: Elementos en exterior, vía pública. Vehículos-Transporte. Vegetación. Actividad Industrial-Agrícola. Revisión de humo. OTROS.
- **Incendio / Interior**: Vivienda. Uso Público. Túnel-Galería. Garaje-Aparcamiento-Trastero (BR)-Sótano. Actividad Industrial-Agrícola-Ganadera. Revisión-Conato. Instalación-Equipo eléctrico. Revisión de humo. OTROS.
- **Salvamento / Rescate**: En Edificio-Obra-Estructura. Galería-Túnel-Cavidad-Pozo. En montaña. En medio acuático. Animales. Tentativa de suicidio por precipitación. Recuperación de cadáver. Accidente de tráfico. OTROS.
- **Salvamento / Búsqueda**: En medio acuático. En montaña. OTROS.
- **Asistencia técnica / Revisión**: Elemento constructivo. Alarma incendio. Olor alarmante (gas). Otras revisiones.
- **CECOP / Anulado**: Incidente por viento. Incidente por agua. OTROS.

Un **servicio CECOP** es el que resuelve el personal de CECOP **sin asignar recursos**. Si se manda un recurso, deja de ser de este grupo.

## 4. El árbol de decisión

La primera pregunta es: **¿es una intervención única?** Es única cuando solo hay un tipo de incidente, aunque dentro haya que extinguir, rescatar y sanear. Es múltiple cuando concurren tipos distintos que por sí mismos serían etiquetas diferentes.

### Intervención única

1. Se elige el grupo por el **evento que da origen** a la emergencia.
2. Si no está claro, se aplica este orden de prioridad: **Salvamento, Incendio, Asistencia Técnica, Otros**.
3. Se baja hasta el **último nivel posible** según el trabajo realizado.

**Excepción importante:** si el salvamento es una consecuencia **normal y previsible** del incendio, se tipifica como **Incendio**. Un incendio en vivienda con rescate de dos personas es Incendio / Interior / Vivienda / Interior.

### Intervención múltiple

| ¿Se resuelve con recursos del mismo tipo? | Se tipifica por |
|---|---|
| **Sí** | La de mayor **gravedad**: personas, semovientes y bienes, por ese orden. Si solo hay bienes, por su valor |
| **No** | La que haya tenido **más recursos en C3** |

Ejemplo del mismo tipo de recurso: arde un contenedor y pasa a un coche. Se cierra como **vehículo ligero**. Si del coche pasa a la vivienda y la afecta gravemente, **vivienda**. Si solo quema el toldo, sigue siendo **vehículo ligero**, porque el coche vale más.

Ejemplo de recursos distintos: un incendio en la interfaz urbano-forestal afecta a viviendas.

- Con 3 BFP, 4 BRP y 1 AEA en C3: **Vivienda**.
- Con 10 BFP, 4 BRP y 1 AEA en C3: **Vegetación / Forestal**.

## 5. Reglas especiales

- **Vegetación**: si se quema superficie **forestal**, siempre es Forestal. Si no, manda el tipo de suelo con **mayor superficie afectada**.
- **Explosión con incendio**: se tipifica como incendio si los daños del incendio son **mayores**. Si no, Asistencia Técnica.
- **Animales**: Salvamento / Rescate / Animales, en cualquier entorno salvo el **acuático**, que va a En medio acuático. El resto de Salvamento se refiere a personas.
- **Búsquedas** que no son en montaña ni en agua: Salvamento / Búsqueda / OTROS. También es Salvamento / Búsqueda la que resuelve el **GERA por teléfono**, sin activar recursos.
- **Suicidio**: la tentativa por precipitación va en Rescate. La **ingesta de tóxicos** en domicilio va en Asistencia Técnica / Entrada en domicilio, o en Otros / Colaboración con otros organismos. Si hay que recuperar el cuerpo, Recuperación de cadáver.
- **Emergencia Aeropuerto** pasa a Rescate / Accidente de tráfico / Aéreo si hay rescate de personas en un accidente aéreo.
- **Falsa alarma**: se puede constatar por terceros (Policía, solicitante) o por los propios recursos en el lugar.
- **ERIC**: se tipifica por la emergencia a la que se desplaza y se anota la activación en **Observaciones**.

## 6. Definiciones con cifras o con trampa

| Término | Dato clave |
|---|---|
| **Búsqueda en montaña** | A más de **2.000 m** de cualquier casco urbano **y** a más de **1.000 m** de altitud |
| **Rescate en montaña** | Entorno natural y altitud superior a **1.000 m**, o inferior si el entorno es **asimilable** |
| **Vehículo ligero** | Mercancías hasta **3.500 kg** de MMA. Personas: hasta **8 plazas** además del conductor |
| **Vehículo pesado** | Más de 3.500 kg, o más de 8 plazas además del conductor |
| **Trastero** | **Bajo rasante**: Garaje-Aparcamiento-Trastero (BR)-Sótano. **Sobre rasante**: Vivienda |
| **CECOP / Ajeno CM** | Aviso fuera del ámbito del CBCM, **sin activar** recursos |
| **Quema vegetal controlada** | Atendida por personal que evita la propagación, **esté o no autorizada** |

### Usos de los edificios

- **Administrativo**: gestión y servicios, bancos, oficinas y también el sanitario **ambulatorio**.
- **Hospitalario**: hospitalización de **24 horas** con personas que en su mayoría no pueden cuidarse solas. Incluye **residencias geriátricas**.
- **Residencial** (uso público): alojamiento **temporal**, como hoteles y hostales.
- **Residencial vivienda**: alojamiento **permanente**.
- **Cultural y docente**: colegios, bibliotecas, museos y también **gimnasios**.
- **Espectáculos y reunión**: cines, teatros, discotecas, **bares y cafeterías**, centros religiosos.
- **Comercial**: tiendas, mercados, **lavanderías y peluquerías**.

> **Trampa típica:** un centro de salud ambulatorio es **administrativo**, no hospitalario. Cayó en 2025.

## 7. Casos del Anexo 3 que conviene saberse

| Caso | Tipificación |
|---|---|
| Maceta o toldo ardiendo en un balcón | Incendio / Exterior / Elementos en exterior / OTROS |
| Moto ardiendo en la calle | Incendio / Exterior / Vehículos / Vehículo ligero |
| Comida al fuego | Incendio / Interior / **Revisión-Conato** |
| Cuarto de contadores | Incendio / Interior / Vivienda / Interior |
| Centro de transformación cerrado | Incendio / Interior / Instalación-Equipo eléctrico |
| Edificio abandonado o en obras | Incendio / Interior / OTROS |
| Explosión en vivienda sin incendio | Asistencia Técnica / Elemento constructivo o Hundimiento |
| Bebé encerrado en un coche | **Salvamento / Rescate / OTROS** |
| Anciano caído tras la puerta | Salvamento / Rescate / En Edificio / En domicilio |
| Retirar un anillo | **Salvamento / Rescate / Otros** |
| Persona en coche semisumergido | Salvamento / Rescate / En medio acuático |
| Ciclista en La Pedriza (más de 1.000 m) | Salvamento / Rescate / En montaña |
| Ciclista en Batres (menos de 1.000 m) | Salvamento / Rescate / **OTROS** |
| SUMMA pide sacar a una persona con obesidad mórbida | Otros / Colaboración con otros organismos |
| Abrir una puerta solo para dar acceso a la policía | Otros / Colaboración con otros organismos |
| Llaves dentro y sartén al fuego | Asistencia Técnica / **Entrada en domicilio** |
| Humo en vivienda y nadie contesta | De inicio, Asistencia Técnica / Entrada en domicilio |
| Falso techo caído | Asistencia Técnica / Revisión / Elemento constructivo |
| Olor a gas | Asistencia Técnica / Revisión / Olor alarmante (gas) |
| Tejas sueltas | Asistencia Técnica / Saneamiento / Otros |
| Avión con problemas en el tren de aterrizaje | Otros / Emergencia Aeropuerto |
| Polvo agrícola confundido con humo | Otros / Falsa alarma |

### Un mismo hecho, dos etiquetas

Depende de si **salió un recurso**:

| Hecho | Sin activar recursos | Un recurso lo comprueba en el lugar |
|---|---|---|
| Quema de gas en depósito de GLP | CECOP / Incendio / Actividades controladas con fuego | Otros / Falsa alarma |
| Quema vegetal controlada | CECOP / Incendio / Quema vegetal controlada | Otros / Falsa alarma |

Si la quema vegetal no tiene a nadie a cargo, es un incendio de **vegetación**.

### Accidente de tráfico

- Con atrapados: **Salvamento** / Rescate / Accidente de tráfico.
- Sin atrapados: **Asistencia Técnica** / Accidente tráfico sin atrapados.
- Con incendio que quema 200 ha de zona forestal, incluso con el conductor atrapado: **Vegetación / Forestal**, porque participan más recursos de incendio.
- Con incendio que quema 50 m² de pasto en la cuneta: Salvamento si hay atrapados, Incendio de vehículo si no los hay.

## Para recordar

- Tipifica el **Operador**. **J2** cierra.
- **7 grupos** y **4 niveles**.
- La etiqueta definitiva es el **trabajo realizado**.
- Con "**General**" SITREM no deja cerrar.
- Si hay duda de grupo: **Salvamento, Incendio, Asistencia Técnica, Otros**.
- Rescate previsible dentro de un incendio: **Incendio**.
- Múltiple con el mismo tipo de recursos: **gravedad**. Con distinto tipo: **más recursos en C3**.
- Forestal quemado, siempre **Forestal**.
- El grupo **CECOP** es solo para servicios sin recursos asignados.
- Montaña: **1.000 m** de altitud. La búsqueda añade **2.000 m** al casco urbano.
- Ambulatorio: **administrativo**.
- Anillo y bebé en el coche: **Salvamento / Rescate / OTROS**.
