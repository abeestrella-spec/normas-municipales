## 0. Cómo usar este módulo

Este módulo es el que **más preguntas** reúne en los exámenes oficiales: unas 200 de las 1.227 del banco. En la Junta (Auxiliar) el tema de Word y Excel se lleva por sí solo el 17 % del examen; en el Sacyl (Auxiliar) el tema de Excel pesa un 14,5 % y el de Windows 11 un 5,6 %.

El tribunal no pregunta teoría abstracta. Pregunta **cosas que se hacen con el ratón y el teclado**:
- **Rutas de menú**: "¿En qué ficha está Marca de agua?" (Diseño).
- **Atajos**: "¿Qué hace Windows + L?" (bloquear el equipo).
- **Fórmulas de Excel con sus argumentos**: `=CONTAR.SI(M:M;"PREFERENTE")`.
- **Errores de Excel**: `#¡VALOR!`, `#¡DIV/0!`, `#N/A`.
- **Conceptos de red y correo**: IP, DNS, DHCP, SMTP, CCO.

**Marcas de verificación** que verás en el texto:
- **[MS]**: comprobado el 20-12-2026 en la ayuda oficial de Microsoft (support.microsoft.com, versión en español de España).
- **[PO]**: coincide con la respuesta de una **plantilla oficial** de examen (Sacyl o Junta).
- **(no verificado)**: no se ha podido comprobar en una fuente oficial; estúdialo con prudencia.

> **Trampa típica:** muchos exámenes antiguos preguntan por Word, Excel u Outlook **2013** o Windows **10**. El programa actual habla de **Microsoft 365** y **Windows 11**. Casi todo sigue igual, pero algunas fichas han cambiado de nombre. Lo señalamos en cada caso.

> **Ojo con los atajos en español.** Office en español usa letras distintas a las de la versión inglesa para algunos atajos (por ejemplo, **Ctrl + N** es negrita, no "nuevo"). La propia página de Microsoft en español mezcla en algún punto las dos versiones. Aquí damos la versión española que usan las plantillas oficiales.

## 1. Informática básica: hardware y software

### 1.1. Qué es un ordenador
Un ordenador es una máquina que **recibe datos** (entrada), **los procesa** siguiendo instrucciones y **devuelve resultados** (salida). También **guarda** datos para usarlos después.

Tiene dos partes:
- **Hardware**: la parte **física**, lo que se puede tocar. "El conjunto de componentes electrónicos de un sistema informático se denomina hardware" [PO].
- **Software**: la parte **lógica**, los programas. "El conjunto de instrucciones que los ordenadores emplean para manipular datos se conoce como software" [PO].

Un ejemplo de la vida real: en un centro de salud, el ordenador del mostrador (caja, pantalla, teclado, impresora de etiquetas) es hardware; el programa de citas y Windows son software.

### 1.2. Componentes principales del hardware

| Componente | Qué hace | Ejemplo / dato que preguntan |
|---|---|---|
| **Placa base** | Tarjeta principal donde se conectan todos los demás componentes. | Lleva el chipset y el firmware BIOS/UEFI. |
| **Procesador (CPU)** | "Cerebro": ejecuta las instrucciones. Tiene unidad de control (UC) y unidad aritmético-lógica (ALU). | Su velocidad se mide en **hercios** (hoy, gigahercios, GHz). Tiene varios **núcleos**. |
| **Memoria RAM** | Memoria de trabajo. Guarda lo que se está usando. | Es **volátil**: se borra al apagar. |
| **Memoria ROM** | Memoria de solo lectura, no volátil. | Contiene el firmware de arranque. |
| **Memoria caché** | Memoria muy rápida y pequeña junto a la CPU. | Acelera el acceso a datos frecuentes. |
| **Tarjeta gráfica (GPU)** | Genera la imagen del monitor. | Puede ir integrada en la CPU. |
| **Fuente de alimentación** | Transforma la corriente de la red para el equipo. | |
| **Almacenamiento** | Guarda datos de forma permanente. | Disco duro (HDD), disco sólido (SSD). |
| **Puertos** | Conectores exteriores. | USB, HDMI, RJ-45 (red), audio. |

**La BIOS** (Basic Input Output System) es "un **software** que, nada más encenderse el equipo, inicia y comprueba el hardware y carga un gestor de arranque o sistema operativo" [PO]. Hoy la ha sustituido casi siempre la **UEFI**, que hace lo mismo con más funciones (arranque seguro). La BIOS **no forma parte de Windows** [PO].

> **Trampa típica:** el **controlador o driver** NO es hardware: es un **programa** (software) que permite al sistema operativo manejar un dispositivo (impresora, tarjeta de red) [pregunta oficial JCyL Administrativo]. Y la BIOS tampoco es hardware: es software grabado en un chip (firmware).

### 1.3. Periféricos
Son los dispositivos que se conectan a la unidad central.

| Tipo | Ejemplos |
|---|---|
| **De entrada** (meten datos) | Teclado, ratón, escáner, micrófono, cámara web, lector de código de barras, lector de tarjetas (DNIe). |
| **De salida** (sacan resultados) | Monitor, impresora, altavoces, proyector. |
| **De entrada y salida** (mixtos) | **Pantalla táctil** [PO], impresora multifunción con escáner, módem, tarjeta de red. |
| **De almacenamiento** | Disco externo, memoria USB, tarjeta SD. |

> **Trampa típica:** la **pantalla táctil** de un portátil es un periférico **de entrada y salida**: muestra imagen (salida) y recibe tus toques (entrada) [PO].

### 1.4. Unidades de medida de la información

- **Bit**: la unidad mínima. Vale 0 o 1.
- **Byte**: **8 bits** [PO]. Equivale a un carácter (una letra).
- Con *n* bits se pueden representar **2ⁿ** valores distintos. Con 3 bits: 2 × 2 × 2 = **8** combinaciones (000 a 111).

En los exámenes se usa la **escala de 1.024** (potencias de 2):

| Unidad | Símbolo | Equivale a |
|---|---|---|
| Kilobyte | KB | 1.024 bytes |
| Megabyte | MB | 1.024 KB |
| Gigabyte | GB | 1.024 MB |
| Terabyte | TB | 1.024 GB |
| Petabyte | PB | 1.024 TB = **1.048.576 GB** [PO] |
| Exabyte | EB | 1.024 PB |
| Zettabyte | ZB | 1.024 EB |
| Yottabyte | YB | 1.024 ZB |

Regla para ordenarlas: **K-M-G-T-P-E-Z-Y** ("Kilo, Mega, Giga, Tera, Peta, Exa, Zetta, Yotta"). La menor de "Zettabyte, Petabyte, Gigabyte, Megabyte" es el **Megabyte**.

> **Trampa típica:** el fabricante de discos usa a veces 1.000 en vez de 1.024 (por eso un disco "de 1 TB" muestra menos en Windows). Para la norma internacional (IEC), 1.024 bytes se llama "kibibyte" (KiB). En el examen, salvo que digan otra cosa, **1 KB = 1.024 bytes**.

> **Ojo:** la velocidad de la CPU se mide en **hercios** (GHz), no en segundos ni minutos. La velocidad de una red se mide en **bits por segundo** (Mbps), no en bytes.

### 1.5. El software y sus tipos

Según la función que realiza, el software puede ser [PO]:
- **Software de sistema**: hace funcionar el equipo. El principal es el **sistema operativo** (Windows, Linux, macOS). También los drivers y utilidades.
- **Software de aplicación**: sirve al usuario para tareas concretas: Word, Excel, el navegador, el programa de citas.
- **Software de programación**: sirve para crear otros programas (compiladores, editores de código).

**Firmware**: software grabado en un chip del propio hardware (la BIOS/UEFI, el de un router).

**Según la licencia**:

| Tipo | Qué significa |
|---|---|
| **Propietario** | Se paga una licencia de uso; no se puede ver ni modificar el código (Windows, Microsoft 365). |
| **Libre** | Se puede usar, estudiar, modificar y redistribuir (Linux, LibreOffice, Firefox). Libre no significa necesariamente gratis. |
| **Código abierto** | El código fuente es público. |
| **Freeware** | Gratuito, pero normalmente sin acceso al código. |
| **Shareware** | Se prueba gratis un tiempo o con funciones limitadas; después se paga. |
| **Adware** | Gratuito a cambio de mostrar publicidad (si es abusivo, es malware). |

> **Trampa típica:** **freeware** NO es una amenaza informática; troyano, ransomware y spyware sí [pregunta oficial JCyL Administrativo].

## 2. Sistemas de almacenamiento de datos

### 2.1. Memoria frente a almacenamiento
- La **memoria RAM** es rápida pero **volátil**: lo que no se guarda se pierde al apagar.
- El **almacenamiento** (disco, USB, nube) es más lento pero **permanente**.

Por eso hay que pulsar **Guardar**: pasar el documento de la RAM al disco.

### 2.2. Tipos de soporte

| Tecnología | Soportes | Rasgos |
|---|---|---|
| **Magnética** | Disco duro (HDD), cinta magnética | Piezas móviles; mucha capacidad y barato. Las cintas se usan para copias de seguridad. |
| **Electrónica (flash)** | Disco sólido (SSD), memoria USB ("pendrive"), tarjetas SD | Sin piezas móviles; muy rápida y resistente a golpes. |
| **Óptica** | CD (unos 700 MB), DVD (4,7 GB una capa), Blu-ray (25 GB una capa) | Se lee con láser. Casi en desuso (capacidades: no verificado). |
| **En la nube** | OneDrive, SharePoint, Google Drive, Dropbox | Los datos están en servidores de un proveedor y se accede por Internet. |
| **En red** | NAS (disco en red), servidores de archivos | Carpetas compartidas de la oficina (unidades de red). |

El **Explorador de archivos de Windows** está integrado por defecto con **OneDrive** [PO].

### 2.3. Sistemas de archivos
El sistema de archivos es la forma de organizar los datos en un disco:
- **NTFS**: el de Windows. Admite permisos, cifrado y archivos grandes.
- **FAT32**: antiguo y muy compatible; un solo archivo no puede pasar de 4 GB (no verificado).
- **exFAT**: para memorias USB y tarjetas grandes.

### 2.4. Copias de seguridad
Una **copia de seguridad** (backup) es un duplicado de los datos para recuperarlos si se pierden.

| Tipo | Qué copia |
|---|---|
| **Completa** | Todo, cada vez. |
| **Incremental** | Solo lo que cambió desde la **última copia de cualquier tipo**. |
| **Diferencial** | Lo que cambió desde la **última copia completa**. |

Regla práctica "3-2-1": 3 copias, en 2 soportes distintos, 1 fuera de la oficina (no verificado como norma oficial; es una recomendación habitual).

### 2.5. Archivo y recuperación de información (Sacyl Administrativo, tema 32)
En la oficina, la información se **archiva** en carpetas del disco o de la red y en **bases de datos**, y se **recupera** con búsquedas.

- **Base de datos**: conjunto organizado de datos relacionados. Ejemplo: el fichero de pacientes de un centro de salud.
- **Tabla**: guarda los datos en **registros** (filas: un paciente) y **campos** (columnas: nombre, DNI, fecha de nacimiento).
- **Clave principal**: campo que identifica cada registro sin repetirse (el DNI o un número de historia).

**Microsoft Access** es el gestor de bases de datos de Microsoft 365. Sus objetos son: **tablas, consultas, formularios, informes, macros y módulos**. El "libro" NO es un objeto de Access: es de Excel [PO].

Reglas de Access que han salido:
- En **una misma tabla**, dos campos **no pueden tener el mismo nombre**; en tablas diferentes, sí [PO].
- Los campos de una tabla pueden ser del mismo tipo o de tipos distintos [PO].
- El nombre de un campo puede tener hasta 64 caracteres, no puede empezar por espacio y no puede contener punto, signo de exclamación, acento grave ni corchetes (no verificado en la ayuda de Microsoft en esta sesión).
- El campo **Objeto OLE** acepta, entre otros, mapas de bits de Windows (.bmp) y mapas de bits independientes del dispositivo (.dib) [PO].

Para **buscar** información:
- En Windows: el cuadro de búsqueda del Explorador (ver sección 6).
- En Word y Excel: **Buscar** y **Reemplazar** (secciones 8 y 11).
- En Internet: los **operadores de búsqueda**, como `filetype:xlsx` para encontrar solo archivos de Excel [PO] (sección 16).

## 3. Sistemas operativos

### 3.1. Qué es y qué hace
El **sistema operativo** es el programa principal: arranca el equipo, gestiona el hardware y permite que funcionen los demás programas. Sin él, el ordenador no sirve al usuario.

Funciones:
- Gestionar el **procesador** (qué programa usa la CPU en cada momento).
- Gestionar la **memoria** RAM.
- Gestionar los **archivos** y los dispositivos de almacenamiento.
- Gestionar los **periféricos** (con los drivers).
- Ofrecer una **interfaz** al usuario: gráfica (ventanas, iconos, ratón) o de texto (comandos).
- Controlar la **seguridad**: usuarios, contraseñas, permisos.

Clasificación:
- **Monotarea / multitarea**: uno o varios programas a la vez.
- **Monousuario / multiusuario**: uno o varios usuarios.
- Windows, Linux y macOS son **multitarea y multiusuario**.

### 3.2. Ejemplos que salen en examen

| Sistema | Rasgos |
|---|---|
| **MS-DOS** | Antiguo, de Microsoft, de texto (comandos). |
| **Windows** | De Microsoft, gráfico. Versión actual: **Windows 11**. |
| **Unix** | Multitarea y multiusuario, nacido en 1969. |
| **Linux** | Libre, inspirado en Unix. Distribuciones: **Ubuntu, Debian**, Fedora... |
| **macOS** (antes Mac OS X) | De Apple, basado en Unix. |
| **Android** | De Google, para móviles; usa el núcleo Linux. |
| **iOS** | De Apple, para iPhone. |
| **BeOS** | Antiguo sistema operativo de escritorio. |

Basados en Unix: **Mac OS X, Ubuntu y Debian** [PO]. Windows NO está basado en Unix.

Son sistemas operativos: MS-DOS, BeOS, Microsoft Windows y Android [PO]. No lo son: Xataka (una web), Wikipedia (una enciclopedia), Outlook (un programa de correo).

> **Trampa típica:** "Windows" no es un navegador; Edge, Chrome, Firefox y Opera sí. "Outlook" no es un navegador, es un programa de correo [PO].

## 4. Nociones básicas de seguridad informática

### 4.1. Amenazas (malware y engaños)

| Nombre | Qué hace |
|---|---|
| **Virus** | Se pega a otros archivos y se propaga al ejecutarlos. |
| **Gusano** | Se copia solo por la red, sin necesidad de que lo abras. |
| **Troyano** | Se disfraza de programa útil y abre una "puerta trasera". |
| **Spyware** | Espía tu actividad y la envía a terceros. |
| **Adware** | Muestra publicidad no deseada. |
| **Ransomware** | "Secuestra" tus archivos o el disco entero, **los cifra y pide un rescate** a cambio de la clave [PO]. |
| **Keylogger** | Registra lo que tecleas (contraseñas). |
| **Rootkit** | Se esconde en lo más profundo del sistema para no ser detectado. |
| **Botnet** | Red de equipos infectados ("zombis") controlados a distancia. |
| **Phishing** | Engaño por correo o web falsa que imita a un banco o a la Administración para robar datos. No es un virus: es un **fraude**. Por SMS se llama *smishing*; por teléfono, *vishing*. |
| **Spam** | Correo masivo no deseado. |

> **Trampa típica:** el **phishing** no "cifra archivos"; eso es el **ransomware**. Y el **spyware** espía, no pide rescate [PO].

### 4.2. Medidas de protección
- **Antivirus** actualizado. En Windows 11 viene **Seguridad de Windows** (Microsoft Defender).
- **Cortafuegos** (firewall): filtra las conexiones de red que entran y salen.
- **Actualizaciones** del sistema y de los programas (Windows Update).
- **Contraseñas** largas, distintas para cada servicio, y **verificación en dos pasos** (doble factor).
- **Bloquear el equipo** al levantarse: **Windows + L** [PO][MS].
- **Copias de seguridad** periódicas (sección 2.4).
- **Cifrado**: **BitLocker** cifra discos y memorias USB en Windows 11 Pro. En el Explorador: clic derecho sobre la unidad > **Mostrar más opciones** > **Activar BitLocker** > "Usar una contraseña para desbloquear la unidad" (pregunta oficial JCyL Administrativo 2025; ruta no verificada en Microsoft).
- Desconfiar de adjuntos y enlaces inesperados; comprobar el **candado y HTTPS** en la barra de direcciones.
- **Certificado digital**: sirve para **acreditar tu identidad** en una sede electrónica desde el navegador [PO].

En la Administración, la seguridad se rige por el **Esquema Nacional de Seguridad**; el organismo de referencia es el **CCN-CERT** y, para ciudadanos y empresas, el **INCIBE** (no se desarrolla aquí: no lo pide el epígrafe).

## 5. Windows 11: fundamentos y entorno gráfico

### 5.1. Qué trae de nuevo Windows 11
Windows 11 es la versión actual del sistema operativo de Microsoft (salió en octubre de 2021; fecha no verificada). Pide un equipo con chip de seguridad **TPM 2.0** y arranque seguro (no verificado). Diferencias visibles con Windows 10:
- El **botón Inicio** y los iconos de la **barra de tareas** están **centrados** (se pueden alinear a la izquierda).
- El **menú Inicio** ya no tiene "mosaicos" vivos: tiene **Anclado**, **Recomendado** y **Todas las aplicaciones** (no verificado el rótulo exacto en la última versión).
- **Diseños de ajuste** (Snap layouts) para colocar ventanas.
- **Configuración rápida** (wifi, volumen, brillo) y **centro de notificaciones** separados.
- **Widgets** (noticias, tiempo): **Windows + W** [MS].
- El Explorador de archivos cambia la cinta por una **barra de comandos** y admite **pestañas**.

### 5.2. El escritorio
Es la pantalla principal que aparece al iniciar sesión. Contiene:
- **Fondo de escritorio** (imagen).
- **Iconos**: pequeños dibujos que representan programas, carpetas o archivos. Un **acceso directo** lleva una flechita: es un enlace al original; si lo borras, el original no se borra.
- **Papelera de reciclaje**: guarda lo borrado hasta que la vacías.
- **Barra de tareas**: franja inferior.

Para ver el escritorio de golpe: **Windows + D** (muestra u oculta el escritorio) [MS]; **Windows + M** minimiza todas las ventanas [MS]; **Windows + ,** (coma) echa un vistazo temporal [MS].

### 5.3. La barra de tareas
De izquierda a derecha (con alineación centrada): **Widgets**, botón **Inicio**, **Búsqueda**, **Vista de tareas**, aplicaciones **ancladas y abiertas**; y a la derecha, la **bandeja del sistema** (iconos ocultos, red, volumen, batería, **fecha y hora**, notificaciones).

- Una app abierta se marca con una rayita debajo del icono.
- **Anclar** un programa: clic derecho > **Anclar a la barra de tareas**.
- Clic derecho en la barra de tareas > **Configuración de la barra de tareas**.
- En Windows 10, con clic derecho en la barra de tareas se elegía la disposición de las ventanas: **en cascada, apiladas o en paralelo** [PO].

### 5.4. El menú Inicio
Se abre con el botón Inicio o con la **tecla Windows**.
- Arriba: cuadro de **búsqueda**.
- **Anclado**: accesos a las apps que eliges.
- **Todas las aplicaciones**: lista alfabética.
- **Recomendado**: archivos y apps recientes.
- Abajo: tu **cuenta** de usuario (cambiar cuenta, cerrar sesión, bloquear) y el botón de **Inicio/Apagado** (suspender, apagar, reiniciar).

Clic derecho en el botón Inicio (o **Windows + X**) abre el **menú de vínculo rápido** con herramientas: Administrador de tareas, Configuración, Explorador, Administración de discos, Terminal... [MS].

Para cambiar el aspecto del menú Inicio: **Inicio > Configuración > Personalización** (en Windows 11, dentro de Personalización, apartado **Inicio**) [PO].

### 5.5. Las ventanas
Cada programa o carpeta abierta se muestra en una **ventana**. Partes: **barra de título** (con los botones **Minimizar**, **Maximizar/Restaurar** y **Cerrar** arriba a la derecha), contenido, barras de desplazamiento y bordes para cambiar el tamaño.

| Acción | Cómo |
|---|---|
| Cerrar la ventana o programa activo | **Alt + F4** [PO][MS] |
| Cambiar de ventana | **Alt + Tab** (hacia atrás: **Alt + Mayús + Tab**) [PO][MS] |
| Vista de tareas (ver todas las ventanas y escritorios) | **Windows + Tab** [MS] |
| Maximizar / minimizar | **Windows + flecha arriba / abajo** [MS] |
| Acoplar a la mitad izquierda / derecha | **Windows + flecha izquierda / derecha** [PO] |
| Diseños de ajuste (Snap) | **Windows + Z**, o pasar el ratón sobre el botón Maximizar [MS] |
| Minimizar todas menos la activa | **Windows + Inicio** [MS] |
| Pantalla completa o maximizar | **F11** [MS] |

**Snap** (ajuste) sirve para **organizar y ajustar ventanas** en distintas configuraciones de la pantalla (mitades, tercios, cuartos) [PO].

### 5.6. Escritorios virtuales
Permiten tener varios escritorios con ventanas distintas (por ejemplo, uno para el correo y otro para un expediente).
- **Crear** un escritorio: **Windows + Ctrl + D** [MS].
- **Moverse** entre escritorios: **Windows + Ctrl + flecha izquierda/derecha** [MS].
- **Cerrar** el escritorio actual: **Windows + Ctrl + F4** [MS].

### 5.7. Atajos de Windows más preguntados

| Atajo | Qué hace |
|---|---|
| **Windows + L** | **Bloquear** el equipo [PO][MS]. Es de las preguntas más repetidas del módulo (4 veces en el banco). |
| **Windows + E** | Abrir el **Explorador de archivos** [PO][MS] |
| **Windows + D** | Mostrar u ocultar el escritorio [MS] |
| **Windows + I** | Abrir **Configuración** [MS] |
| **Windows + A** | Configuración rápida / centro de actividades [MS] |
| **Windows + N** | Centro de notificaciones y calendario [MS] |
| **Windows + V** | **Historial del portapapeles** [MS] |
| **Windows + Mayús + S** | Captura de una zona de la pantalla (Recortes) [MS] |
| **Windows + Impr Pant** | Captura de toda la pantalla y la guarda en Imágenes > Capturas de pantalla [MS] |
| **Windows + R** | Cuadro **Ejecutar** [MS] |
| **Windows + . (punto)** | Panel de emojis y símbolos [MS] |
| **Windows + H** | Dictado por voz [MS] |
| **Ctrl + Mayús + Esc** | **Administrador de tareas** [MS] |
| **Ctrl + Alt + Supr** | Pantalla de seguridad (bloquear, cambiar usuario, cerrar sesión, Administrador de tareas) (no verificado) |

> **Trampa típica:** **Windows + L** bloquea; **Windows + E** abre el Explorador; **F11** no bloquea nada (pone la ventana en pantalla completa) [PO].

### 5.8. Configuración de Windows 11
Se abre con **Windows + I** o desde Inicio > **Configuración**. Sustituye poco a poco al antiguo **Panel de control** (que sigue existiendo). Secciones del panel izquierdo (no verificado el orden exacto):

| Sección | Para qué |
|---|---|
| **Sistema** | Pantalla, sonido, **notificaciones**, energía, almacenamiento, portapapeles, recuperación. |
| **Bluetooth y dispositivos** | Impresoras, ratón, teclado, USB. |
| **Red e Internet** | Wifi, Ethernet, VPN, proxy. |
| **Personalización** | Fondo, colores, temas, pantalla de bloqueo, **Inicio**, **barra de tareas**. |
| **Aplicaciones** | Instalar/desinstalar, aplicaciones predeterminadas, inicio. |
| **Cuentas** | Tu cuenta, opciones de inicio de sesión (PIN, Windows Hello), copia de seguridad. |
| **Hora e idioma** | Fecha, hora, idioma, región, teclado. |
| **Juegos** | Modo de juego, capturas. |
| **Accesibilidad** | Tamaño del texto, lupa, narrador, contraste. |
| **Privacidad y seguridad** | **Seguridad de Windows**, permisos de apps, ubicación. |
| **Windows Update** | Actualizaciones. |

- **Notificaciones**: Configuración > **Sistema** > **Notificaciones** [PO].
- **Liberar espacio**: Configuración > Sistema > Almacenamiento (Sensor de almacenamiento), o buscar "**Liberador de espacio en disco**" en la búsqueda [PO].

> **Trampa típica:** no hay un "Ctrl + Alt + N" para las notificaciones, ni se gestionan con clic derecho en Inicio. La ruta es **Configuración > Sistema > Notificaciones** [PO].

## 6. El Explorador de archivos y la gestión de carpetas y archivos

### 6.1. Abrir el Explorador y sus partes
Se abre con **Windows + E** [PO][MS], con el icono de carpeta de la barra de tareas o desde Inicio.

Partes en Windows 11:
- **Pestañas** arriba (como en un navegador). Nueva pestaña: **Ctrl + T** (no verificado).
- **Barra de direcciones** (ruta de la carpeta). Ir a ella: **F4** o **Alt + D** (F4 [MS]).
- Botones **Atrás**, **Adelante**, **Subir un nivel** (**Alt + flecha arriba** [MS]) y **Actualizar** (**F5** [MS]).
- **Cuadro de búsqueda** a la derecha: **Ctrl + E** o **Ctrl + F** [MS] (ojo: en Windows en español **Ctrl + E** suele ser *Seleccionar todo*, ver 6.4; para buscar, quédate con **Ctrl + F**; no verificado).
- **Barra de comandos**: Nuevo, Cortar, Copiar, Pegar, Cambiar nombre, Compartir, Eliminar, **Ordenar**, **Ver**, **Filtrar** y "**...**" (Ver más).
- **Panel de navegación** a la izquierda: Inicio (antes "Acceso rápido"), Galería, OneDrive, Este equipo, Red.
- Zona central con el contenido.
- **Panel de vista previa**: **Alt + P** [PO][MS]. **Panel de detalles**: **Alt + Mayús + P** [MS].
- **Barra de estado** abajo: número de elementos y seleccionados.

En **Windows 10** el Explorador tenía cinta de opciones con las fichas **Archivo, Inicio, Compartir y Vista** [PO]. La cinta se mostraba u ocultaba con **Ctrl + F1** [PO]. En Windows 11 ya no hay cinta.

### 6.2. Vistas
En Windows 11: botón **Ver** de la barra de comandos. Opciones: **Iconos muy grandes, Iconos grandes, Iconos medianos, Iconos pequeños, Lista, Detalles, Mosaicos y Contenido**, más la opción **Vista compacta**.

- **Detalles** muestra columnas (nombre, **fecha de modificación**, tipo, **tamaño**) y permite **añadir más columnas** con clic derecho en los encabezados [PO]. Atajo: **Ctrl + Mayús + 6** [MS].
- **Ctrl + rueda del ratón**: cambia el tamaño de los iconos [MS].
- **Ver > Mostrar**: **Extensiones de nombre de archivo** y **Elementos ocultos**, panel de vista previa, panel de detalles, casillas de elementos.

### 6.3. Archivos, carpetas y extensiones
- **Archivo** (fichero): un documento, una imagen, un programa. Tiene **nombre** y **extensión** (tras el punto): `informe.docx`.
- **Carpeta**: contenedor de archivos y otras carpetas (subcarpetas). Forman un árbol.
- **Ruta**: dirección completa: `C:\Usuarios\Ana\Documentos\informe.docx`. En red, ruta UNC: `\\servidor\carpeta`.
- Un nombre de archivo de Windows **no puede** llevar estos caracteres: `\ / : * ? " < > |` (no verificado).

Extensiones frecuentes:

| Extensión | Tipo |
|---|---|
| .docx / .docm / .dotx | Documento de Word / con macros / plantilla |
| .xlsx / .xlsm / .xltx | Libro de Excel / con macros / plantilla |
| .pptx | Presentación de PowerPoint |
| .accdb | Base de datos de Access |
| .pdf | Documento PDF |
| .txt | Texto sin formato (Bloc de notas) |
| .jpg, .png, .gif, .bmp | Imágenes |
| .mp3, .mp4 | Audio, vídeo |
| .zip | Archivo comprimido |
| .exe | Programa ejecutable (¡cuidado en adjuntos!) |

### 6.4. Operaciones con archivos y carpetas

| Operación | Cómo |
|---|---|
| Crear carpeta | **Ctrl + Mayús + N** [MS] o Nuevo > Carpeta |
| Cambiar nombre | Seleccionar y **F2** [PO][MS] |
| Copiar | **Ctrl + C** y luego **Ctrl + V** en el destino [PO] |
| Mover | **Ctrl + X** (cortar) y **Ctrl + V** (pegar) |
| Deshacer | **Ctrl + Z** |
| Seleccionar todo | **Ctrl + E** en Windows en español (no verificado; la ayuda de Microsoft da "Ctrl + A") |
| Seleccionar varios **no consecutivos** | Mantener **Ctrl** y hacer clic en cada uno [PO] |
| Seleccionar varios **consecutivos** | Clic en el primero, **Mayús** + clic en el último |
| Eliminar (a la Papelera) | **Supr** |
| Eliminar **definitivamente**, sin Papelera | **Mayús + Supr** (pide confirmación) [PO][MS] |
| Propiedades | **Alt + Entrar** [MS] o clic derecho > Propiedades |
| Comprimir | Clic derecho > **Comprimir en archivo ZIP** |

**Arrastrar con el ratón**: dentro de la **misma unidad**, arrastrar **mueve**; a **otra unidad**, **copia**. Con **Ctrl** pulsado siempre copia; con **Mayús**, siempre mueve (no verificado).

En Windows 11, el clic derecho muestra un menú contextual corto; las opciones antiguas están en **Mostrar más opciones** (**Mayús + F10**; no verificado).

**La Papelera de reciclaje** guarda lo eliminado del disco del equipo para poder **Restaurarlo**. Lo que se borra desde una memoria USB o una unidad de red normalmente **no** pasa por la Papelera (no verificado).

> **Trampa típica:** para borrar sin pasar por la Papelera es **Mayús + Supr**, no Ctrl + Supr ni Alt + Supr [PO, preguntado 2 veces].

### 6.5. Operaciones de búsqueda
- Cuadro de búsqueda del Explorador (**Ctrl + F**; sobre Ctrl + E, ver 6.1): busca en la carpeta actual y sus subcarpetas.
- Búsqueda de la barra de tareas o del menú Inicio (**Windows + S** [MS]): busca apps, archivos, configuración y en la web.
- **Comodines**: `*` sustituye cualquier grupo de caracteres (`*.pdf` = todos los PDF); `?` sustituye un solo carácter.
- **Filtros** por tipo, fecha de modificación o tamaño (botón **Filtrar** u opciones de búsqueda). Ejemplos de sintaxis: `tipo:pdf`, `fechademodificación:hoy` (no verificado).

### 6.6. Compartir archivos y unidades de red
- **Compartir con OneDrive**: botón **Compartir** de la barra de comandos; se envía un enlace.
- **Compartir una carpeta en la red local**: clic derecho > **Propiedades** > ficha **Compartir** > **Uso compartido avanzado** / **Compartir**, y dar **permisos** (lectura, cambio, control total) (no verificado el rótulo exacto en Windows 11).
- **Conectar a una unidad de red**: en **Este equipo**, menú "**...**" > **Conectar a unidad de red**; se elige una **letra** (por ejemplo, Z:) y la ruta `\\servidor\carpeta`. Aparece en Este equipo como si fuera un disco más (no verificado el menú exacto).
- Ejemplo: en una Gerencia de Salud, la unidad "S:" es la carpeta compartida del servicio de Prestaciones.

### 6.7. Accesorios
Pequeños programas que trae Windows:
- **Bloc de notas**: texto sin formato (.txt).
- **Paint**: dibujo e imágenes.
- **Recortes** (Snipping Tool): capturas de pantalla (**Windows + Mayús + S** [MS]).
- **Calculadora**: estándar, científica, programador, conversor.
- **Mapa de caracteres**: símbolos especiales.
- **Conexión a Escritorio remoto**: manejar otro equipo a distancia.
- **Reloj**, **Fotos**, **Grabadora de sonido**, **Lupa** y **Narrador** (accesibilidad).
- **WordPad**: procesador de texto sencillo; Microsoft lo ha retirado en las versiones recientes de Windows 11 (no verificado).

### 6.8. Herramientas del sistema
- **Administrador de tareas** (**Ctrl + Mayús + Esc** [MS]): ver y cerrar programas que no responden, rendimiento, aplicaciones de inicio.
- **Liberador de espacio en disco**: borra temporales. Lo más rápido: escribirlo en la búsqueda [PO].
- **Desfragmentar y optimizar unidades**: ordena los datos de un disco duro (en SSD hace "TRIM").
- **Monitor de recursos**, **Visor de eventos**, **Información del sistema**.
- **Restaurar sistema** / puntos de restauración.
- **Seguridad de Windows**: antivirus, cortafuegos.
- **Panel de control** y **Herramientas de Windows** (antes "Herramientas administrativas").
- **Terminal** / Símbolo del sistema / PowerShell.

## 7. Word para Microsoft 365: el entorno de trabajo

### 7.1. Procesadores de textos y Microsoft 365
Un **procesador de textos** sirve para escribir, dar formato, revisar e imprimir documentos: oficios, cartas, informes. Ejemplos: **Microsoft Word**, LibreOffice Writer, Google Docs.

**Microsoft 365** (antes "Office 365") es la suscripción de Microsoft que incluye Word, Excel, PowerPoint, Outlook, Access (solo en PC), OneDrive, Teams y SharePoint. Se actualiza de forma continua: no tiene "versión 2013 o 2016", sino actualizaciones mensuales. Word funciona en **PC, Mac, móviles y navegador web**. No funciona en "dispositivos de entrada/salida" [PO].

### 7.2. Partes de la ventana de Word

| Elemento | Dónde y para qué |
|---|---|
| **Barra de título** | Arriba: nombre del documento. Incluye el interruptor de **Autoguardado** y el cuadro **Buscar**. |
| **Barra de herramientas de acceso rápido** | Botones siempre visibles. En Word 2013 traía por defecto **Guardar, Deshacer y Rehacer** [PO]. En Microsoft 365 puede estar oculta y se muestra desde la cinta (no verificado). |
| **Cinta de opciones** | Fichas (pestañas) con **grupos** de botones. Mostrar u ocultar: **Ctrl + F1** [MS]. |
| **Fichas contextuales** | Aparecen solo al seleccionar algo: **Diseño de tabla** y **Disposición** de tabla, **Formato de imagen**, **Formato de forma**, **Encabezado y pie de página**. |
| **Iniciador de cuadro de diálogo** | Flechita en la esquina de un grupo; abre el cuadro completo (por ejemplo, Fuente o Párrafo). |
| **Reglas** | Horizontal y vertical: márgenes, sangrías, tabulaciones. Se activan en **Vista > Regla**. |
| **Área de trabajo** | Donde se escribe. El **cursor** o punto de inserción parpadea. |
| **Barra de estado** | Abajo: página X de Y, número de palabras, idioma, botones de vista y **zoom**. Clic derecho para elegir qué muestra. |
| **Menú contextual** | Aparece con el **botón derecho** sobre un elemento [PO]. |
| **Minibarra de herramientas** | Aparece al seleccionar texto, con formato rápido. |
| **Vista Backstage** | La ficha **Archivo**: Nuevo, Abrir, Información, Guardar, Guardar como, Imprimir, Compartir, Exportar, Cerrar, Cuenta, **Opciones**. |

### 7.3. Las fichas de la cinta en Word para Microsoft 365

Fichas por defecto (de izquierda a derecha): **Archivo, Inicio, Insertar, Dibujar, Diseño, Disposición, Referencias, Correspondencia, Revisar, Vista, Ayuda**. La ficha **Programador** existe pero está oculta: se activa en Archivo > Opciones > Personalizar cinta de opciones.

> **Trampa típica: nombres que han cambiado.** La ficha que contiene **Márgenes, Orientación, Tamaño, Columnas y Saltos** se llamaba **Diseño de página** en Word 2013, **Formato** en Word 2016-2019 y **Disposición** en Microsoft 365 (nombres de 2016 y 365 no verificados en la ayuda oficial; la ayuda de Microsoft en español a veces la llama "Diseño"). En cambio la ficha **Diseño** de 2013 en adelante es la de **temas, marca de agua, color y bordes de página**. Las fichas contextuales de tabla de Word 2013 ("Herramientas de tabla > Diseño / Presentación") hoy se llaman **Diseño de tabla** y **Disposición** (no verificado).

Contenido de cada ficha (grupos principales):

| Ficha | Grupos y botones que preguntan |
|---|---|
| **Inicio** | **Portapapeles** (Pegar, Cortar, Copiar, **Copiar formato**); **Fuente** (tipo, tamaño, negrita, cursiva, subrayado, tachado, subíndice, superíndice, **Cambiar mayúsculas y minúsculas**, color, resaltado, **Borrar todo el formato**); **Párrafo** (viñetas, numeración, lista multinivel, sangrías, **ordenar**, mostrar marcas ¶, alineación, **interlineado**, sombreado, bordes); **Estilos**; **Edición** (**Buscar**, **Reemplazar**, Seleccionar); **Voz** (Dictar); **Editor**. |
| **Insertar** | **Páginas** (Portada, Página en blanco, **Salto de página** [PO]); **Tablas**; **Ilustraciones** (Imágenes, Formas, Iconos, Modelos 3D, **SmartArt** [PO], Gráfico, Captura); **Vínculos** (Vínculo, Marcador, Referencia cruzada); **Comentarios**; **Encabezado y pie de página** (Encabezado, Pie de página, **Número de página** [PO]); **Texto** (Cuadro de texto, Elementos rápidos, WordArt, **Letra capital** [PO], Línea de firma, Fecha y hora, Objeto); **Símbolos** (Ecuación, Símbolo). |
| **Dibujar** | Lápices, borrador, convertir entrada de lápiz. |
| **Diseño** | **Formato del documento** (temas, conjuntos de estilos, colores, fuentes, espaciado entre párrafos); **Fondo de página**: **Marca de agua** [PO, 2 veces], Color de página, Bordes de página. |
| **Disposición** | **Configurar página**: Márgenes, Orientación, Tamaño, **Columnas** [PO], **Saltos** (de página, de columna, de sección), Números de línea, Guiones; **Párrafo** (sangría y espaciado); **Organizar** (posición, ajustar texto, traer adelante, enviar atrás, alinear, agrupar, girar). |
| **Referencias** | **Tabla de contenido**; **Notas al pie** (Insertar nota al pie [PO], Insertar nota al final); Investigación; **Citas y bibliografía**; **Títulos** (Insertar título, Tabla de ilustraciones, Referencia cruzada); **Índice** (Marcar entrada, Insertar índice); Tabla de autoridades. |
| **Correspondencia** | **Crear** (Sobres, Etiquetas); **Iniciar combinación de correspondencia** (Seleccionar destinatarios, Editar lista); **Escribir e insertar campos** (Bloque de direcciones, Línea de saludo, Insertar campo combinado, Reglas); **Vista previa de resultados** [PO]; **Finalizar** (Finalizar y combinar). |
| **Revisar** | **Revisión** (Ortografía y gramática / Editor, Sinónimos, **Contar palabras** [PO]); Voz (Leer en voz alta); Accesibilidad; **Idioma** (Traducir, Idioma); **Comentarios** (Nuevo, Eliminar, Anterior, Siguiente); **Seguimiento** (**Control de cambios**, Mostrar marcas, Panel de revisiones); **Cambios** (Aceptar, Rechazar); **Comparar**; **Proteger** (Bloquear autores, **Restringir edición**). |
| **Vista** | **Vistas** (Modo de lectura, **Diseño de impresión**, Diseño web, **Esquema**, Borrador); Movimiento de página; **Mostrar** (Regla, Líneas de cuadrícula, **Panel de navegación**); **Zoom**; **Ventana** (Nueva ventana, Organizar todo, Dividir, Ver en paralelo, Cambiar ventanas); **Macros**. |
| **Ayuda** | Ayuda, Comentarios, Mostrar aprendizaje. |

### 7.4. Vistas del documento
- **Diseño de impresión**: la normal; se ve como quedará en papel.
- **Modo de lectura**: para leer en pantalla, sin cinta.
- **Diseño web**: como una página web.
- **Esquema**: muestra los títulos por niveles (sección 9.4).
- **Borrador**: solo texto, sin encabezados ni imágenes.

## 8. Word: crear y estructurar el documento, herramientas de escritura, impresión y gestión del archivo

### 8.1. Crear y abrir documentos
- **Nuevo**: Archivo > Nuevo > **Documento en blanco** o una **plantilla**. En Word en español, **Ctrl + U** (no verificado; la ayuda oficial lo menciona pero también da Ctrl + U para subrayado).
- **Abrir**: Archivo > Abrir; **Ctrl + A** en la versión española (la ayuda oficial da Ctrl + A y Ctrl + F12) [MS, con contradicción interna].
- Una **plantilla** (.dotx) es un modelo que sirve de base para documentos nuevos (por ejemplo, el modelo de oficio del servicio).

### 8.2. Escribir y moverse por el texto
- Word **salta de línea solo** al llegar al margen. **Intro** crea un **párrafo nuevo**.
- **Mayús + Intro**: salto de línea sin crear párrafo [MS].
- **Ctrl + Intro**: **salto de página** [MS].
- **Ctrl + Mayús + Intro**: salto de columna [MS].
- **Ctrl + Inicio / Ctrl + Fin**: ir al principio / al final del documento.
- **Mostrar u ocultar marcas de formato (¶)**: **Ctrl + Mayús + 8** [MS] o el botón ¶ de Inicio > Párrafo.
- Seleccionar: doble clic = palabra; triple clic = párrafo; clic en el margen izquierdo = línea; **Ctrl + clic** = oración.
- La opción **"La escritura reemplaza el texto seleccionado"** (Archivo > Opciones > Avanzadas > Opciones de edición): si está activada, al escribir se borra lo seleccionado; si se desactiva, Word inserta lo que escribes **delante** del texto seleccionado sin borrarlo [PO].

### 8.3. Estructurar el documento
- **Párrafos y estilos**: los estilos **Título 1, Título 2...** marcan la estructura. Sirven para el panel de navegación, el esquema y la **tabla de contenido**.
- **Secciones**: partes del documento con formato de página propio (por ejemplo, una página horizontal en medio de un informe vertical). Se crean con **Disposición > Saltos > Saltos de sección**: **Página siguiente, Continuo, Página par, Página impar** [MS].
- **Encabezado y pie de página**: se activan con **doble clic en el margen superior o inferior** de la página [PO, 2 veces], o con **Insertar > Encabezado / Pie de página**. Lo que se pone ahí se repite en todas las páginas (logotipos corporativos) [PO]. **Número de página**: **Insertar > Encabezado y pie de página > Número de página** [PO].
- **Salto de página manual**: **Insertar > Salto de página** [PO] o **Ctrl + Intro** [MS].
- **Columnas** tipo periódico: **Disposición > Configurar página > Columnas** [PO].

### 8.4. Herramientas de escritura
- **Ortografía y gramática / Editor**: **F7** [MS]. Ficha **Revisar**.
  - **Subrayado ondulado rojo**: posible **error ortográfico** [PO, 2 veces].
  - **Doble subrayado azul**: posible error **gramatical** o de estilo en Microsoft 365 (no verificado; en versiones antiguas era ondulado verde).
- **Sinónimos**: **Mayús + F7** [MS] o Revisar > Sinónimos.
- **Contar palabras**: seleccionar el texto y **Revisar > Contar palabras** [PO]. También en la barra de estado.
- **Autocorrección**: corrige mientras escribes; por ejemplo, pone en **mayúscula la primera letra de cada oración** [PO]. Se configura en Archivo > Opciones > **Revisión** > **Opciones de Autocorrección**.
- **Buscar**: **Ctrl + B** abre el **panel de navegación** para buscar [PO].
- **Reemplazar**: **Ctrl + L** en la versión española (no verificado; la ayuda oficial da Ctrl + H, que es el atajo de la versión inglesa).
- **Ir a**: **Ctrl + I** en la versión española o **F5** (F5 [MS]; Ctrl + I no verificado).
- **Cambiar mayúsculas y minúsculas**: **Mayús + F3** [PO][MS].
- **Deshacer**: **Ctrl + Z**. **Rehacer**: **Ctrl + Y** [PO, 3 veces][MS].
- **Repetir la última acción**: **F4** [MS].
- **Idioma**: Revisar > Idioma > Establecer idioma de corrección.
- **Traducir**: Revisar > Idioma > Traducir.
- **Dictar**: Inicio > Dictar (necesita micrófono).

> **Trampa típica:** **Ctrl + Y** es **Rehacer**; **Ctrl + Z** es **Deshacer**. El tribunal invierte el orden en las opciones [PO].

### 8.5. Impresión del documento
- **Archivo > Imprimir** o **Ctrl + P** [MS]. A la derecha se ve la **vista previa**.
- Opciones: impresora; **Imprimir todas las páginas / selección / página actual / intervalo personalizado** (por ejemplo `1-3;5`); **a una cara / a doble cara**; **intercaladas**; orientación; tamaño de papel (A4); márgenes; **páginas por hoja**; número de copias.
- **Propiedades de la impresora**: calidad, color.
- Imprimir en PDF: elegir la impresora "Microsoft Print to PDF" o **Archivo > Guardar como** tipo PDF / **Exportar** > Crear PDF.

### 8.6. Gestión del archivo
**Guardar**: **Ctrl + G** en la versión española (no verificado; la ayuda oficial da Ctrl + S, que es la versión inglesa). **Guardar como**: **F12** [MS].

Formatos de Word:

| Formato | Uso |
|---|---|
| **.docx** | Documento normal (desde Word 2007). |
| **.docm** | Documento **con macros**. |
| **.dotx / .dotm** | **Plantilla** sin / con macros. |
| **.doc** | Formato antiguo (Word 97-2003). |
| **.pdf** | Para enviar sin que se modifique. |
| **.rtf / .txt / .odt** | Texto enriquecido / texto sin formato / OpenDocument (LibreOffice). |

- **Autoguardado**: guarda solo, cada pocos segundos, cuando el archivo está en **OneDrive o SharePoint**.
- **Autorrecuperación**: copia de seguridad cada X minutos por si Word se cierra mal. Se configura, junto con la **ubicación predeterminada de archivos locales**, en **Archivo > Opciones > Guardar** (ruta confirmada para Excel en plantilla oficial; para Word, pregunta oficial JCyL Administrativo 2025, opción d).
- **Historial de versiones**: Archivo > Información (archivos en la nube).
- **Proteger documento** (Archivo > **Información** > Proteger documento):
  - **Marcar como final**: informa de que el documento es definitivo y lo pone en **solo lectura** [PO]. No pone contraseña.
  - **Cifrar con contraseña**: pide contraseña para abrirlo [PO].
  - **Restringir edición**: limita qué cambios se pueden hacer (también en Revisar > Proteger).
  - **Agregar una firma digital**.
- **Inspeccionar documento** (Archivo > Información > Comprobar si hay problemas): busca datos ocultos y personales antes de compartir.
- **Cerrar**: **Ctrl + W** [MS] o Archivo > Cerrar.

> **Trampa típica:** "Marcar como final" **no pide contraseña**; solo avisa y pone solo lectura. La contraseña está en **Cifrar con contraseña** [PO].

## 9. Word: composición del documento, integración de elementos, esquemas y gráficos

### 9.1. Formato de carácter (fuente)
Ficha **Inicio > Fuente** o cuadro **Fuente** (iniciador del grupo; atajo **Ctrl + D** o **Ctrl + Mayús + F** según la ayuda oficial [MS]; en la versión española clásica es Ctrl + M, no verificado).
- Tipo de letra (Calibri, Aptos, Arial), **tamaño** en puntos.
- **Aumentar / reducir tamaño**: **Ctrl + Mayús + > / Ctrl + Mayús + <** [MS]; también Ctrl + ] / Ctrl + [ [MS]. Una plantilla oficial del Sacyl (2022) dio como correcto **Ctrl + Alt + <** para reducir (no verificado en Microsoft).
- **Negrita** **Ctrl + N** [MS]; **cursiva** **Ctrl + K** en la versión española (la ayuda oficial da Ctrl + I; no verificado); **subrayado** **Ctrl + S** en la versión española (la ayuda oficial da Ctrl + U; no verificado).
- **Subíndice**: **Ctrl + signo igual** (no verificado; la ayuda oficial da Ctrl + Mayús + signo menos). **Superíndice**: Ctrl + Mayús + signo más [MS].
- **Quitar formato de carácter**: **Ctrl + barra espaciadora** [MS].
- **Copiar formato** (brocha): Inicio > Portapapeles > Copiar formato. Un clic: una vez; doble clic: varias veces.

### 9.2. Formato de párrafo
Ficha **Inicio > Párrafo** o **Disposición > Párrafo**.
- **Alineación**: izquierda **Ctrl + Q** [PO], centrar **Ctrl + T**, derecha **Ctrl + D**, justificar **Ctrl + J** (versión española; Ctrl + J [MS]; Ctrl + T y Ctrl + D no verificados).
- **Sangría** izquierda, derecha, primera línea, **francesa** (todas las líneas menos la primera). Aumentar sangría **Ctrl + M** [MS] (ojo: en la versión española clásica Ctrl + M abre el cuadro Fuente, ver 9.1; no verificado).
- **Interlineado**: sencillo **Ctrl + 1**, doble **Ctrl + 2**, 1,5 líneas **Ctrl + 5** [MS].
- **Espaciado** anterior y posterior (en puntos).
- **Viñetas, numeración y lista multinivel**.
- **Bordes y sombreado**.
- **Tabulaciones**: en la regla o en Párrafo > Tabulaciones (izquierda, centrada, derecha, decimal, barra; con relleno de puntos para índices).
- **Quitar formato de párrafo**: **Ctrl + Q** según la ayuda oficial [MS] (¡ojo!, en la versión española clásica Ctrl + Q alinea a la izquierda [PO]).

### 9.3. Estilos y temas
- Un **estilo** es un conjunto de formatos con nombre (Normal, Título 1, Cita). Cambiar el estilo cambia de golpe todos los párrafos que lo usan.
- Los **Títulos 1 a 9** crean la estructura (niveles).
- **Diseño > Temas**: cambia colores, fuentes y efectos de todo el documento.

### 9.4. Esquemas
**Vista > Esquema** muestra el documento por **niveles de título**.
- Ficha **Esquema**: **Promover** / **Disminuir nivel**, subir / bajar un bloque, **Mostrar nivel** (ver solo los Títulos 1, o 1 y 2...), expandir / contraer.
- Mover un título en el esquema mueve también todo su texto.
- En una lista, **Tabulador** baja un nivel y **Mayús + Tabulador** lo sube.
- **Panel de navegación** (**Vista > Mostrar > Panel de navegación**, o **Ctrl + B** [PO]): muestra los títulos y permite saltar o arrastrar secciones.
- **Tabla de contenido** (índice general): **Referencias > Tabla de contenido**. Se genera a partir de los **estilos de título**. Si cambias el texto, hay que **Actualizar tabla** (o F9 [MS]).
- **Índice** alfabético: **Referencias > Índice > Marcar entrada / Insertar índice**.

### 9.5. Tablas
- **Insertar > Tabla** [PO]: cuadrícula, **Insertar tabla** (filas × columnas), Dibujar tabla, Convertir texto en tabla, Hoja de cálculo de Excel, Tablas rápidas.
- Ficha contextual **Diseño de tabla**: estilos, sombreado, bordes.
- Ficha contextual **Disposición** (de tabla; en Word 2013 "Presentación"): insertar/eliminar filas y columnas, **Combinar celdas**, Dividir celdas, Dividir tabla, tamaño, **Dirección del texto**, alineación, **Ordenar**, **Repetir filas de título**, Convertir en texto y **Fórmula** (grupo Datos) [PO].
- **Fórmulas en Word**: sí se pueden, por ejemplo `=SUM(ABOVE)` para sumar la columna (Disposición > Fórmula) [PO]. No se escribe `=SUMAR(B2:B10)` de Excel.
- **Ordenar**: Word ordena tablas **solo por columnas**, no por filas [PO].
- Ejemplo de supuesto oficial [PO]: un rótulo vertical a la izquierda con 7 elementos numerados a la derecha se hace con una tabla de **7 filas × 2 columnas**, **combinando las celdas de la primera columna**, cambiando la **dirección del texto** y aplicando **numeración** a la segunda columna.
- Tab dentro de la tabla salta a la celda siguiente; en la última celda, crea fila nueva.

### 9.6. Notas, comentarios, referencias
- **Nota al pie**: **Referencias > Notas al pie > Insertar nota al pie** [PO] (**Ctrl + Alt + F** [MS]). **Nota al final**: Ctrl + Alt + D [MS].
- **Comentario**: **Revisar > Nuevo comentario** o Insertar > Comentario (**Ctrl + Alt + M** [MS]).
- **Hipervínculo**: Insertar > Vínculo (**Ctrl + Alt + K** según la ayuda oficial [MS]).
- **Marcador** y **Referencia cruzada**: para saltar a un punto del documento.
- **Título** (de figura o tabla): Referencias > Insertar título.

### 9.7. Inserción de elementos gráficos
Ficha **Insertar > Ilustraciones**:
- **Imágenes**: de **Este dispositivo**, **Imágenes de archivo** o **Imágenes en línea**.
- **Formas**: flechas, rectángulos, llamadas, líneas.
- **Iconos** y **Modelos 3D**.
- **SmartArt**: diagramas de procesos, ciclos, jerarquías (organigramas), listas [PO]. Ejemplo: un **ciclo** se hace con **Insertar > SmartArt > Ciclo**, no con Formas ni WordArt [PO].
- **Gráfico**: abre una hoja de Excel con los datos.
- **Captura**: inserta una captura de otra ventana abierta.
- **Cuadro de texto** (Insertar > Texto): caja de texto que se coloca libremente. Ejemplo oficial: el texto "COPIA FALSA" atravesando la página se hizo con un **cuadro de texto** formateado [PO].
- **WordArt**: texto decorativo.
- **Letra capital**: **Insertar > Texto > Letra capital** [PO].
- **Marca de agua**: **Diseño > Fondo de página > Marca de agua** (texto como "BORRADOR" o "CONFIDENCIAL", o imagen) [PO].

Al seleccionar una imagen aparece la ficha contextual **Formato de imagen** (correcciones, color, estilos, recortar, tamaño). **Ajustar texto** (Disposición > Organizar o botón junto a la imagen):

| Opción | Efecto |
|---|---|
| **En línea con el texto** | La imagen se comporta como una letra más (opción por defecto). |
| **Cuadrado** | El texto rodea la imagen en forma de rectángulo. |
| **Estrecho** / **Transparente** | El texto se ajusta al contorno de la imagen. |
| **Arriba y abajo** | El texto queda encima y debajo, nunca a los lados. |
| **Detrás del texto** | La imagen queda como fondo. |
| **Delante del texto** | La imagen tapa el texto. |

### 9.8. Integración de distintos elementos (OLE)
Word puede recibir datos de otros programas:
- **Incrustar**: el objeto (por ejemplo, una tabla de Excel) se copia dentro del Word; si cambias el Excel original, el Word **no** cambia.
- **Vincular**: Word guarda un enlace al archivo original; al cambiar el Excel, el Word **se actualiza**. Se hace con **Inicio > Pegar > Pegado especial > Pegar vínculo**, o Insertar > Objeto > **Crear desde un archivo** marcando **Vincular al archivo**.
- **Insertar > Objeto**: inserta otro documento, una hoja de Excel, un PDF.

### 9.9. Combinar correspondencia
Sirve para crear **cartas, sobres o etiquetas personalizadas** para muchos destinatarios a partir de una lista [PO]. Ejemplo: las cartas de concesión de ayudas de desplazamiento de una Gerencia de Salud.

Hace falta: un **documento principal** (la carta modelo) y un **origen de datos** (lista de destinatarios: Excel, Access, contactos de Outlook) [PO: "una base de datos y una carta modelo"].

Pasos (ficha **Correspondencia**):
1. **Iniciar combinación de correspondencia** > Cartas (o Sobres, Etiquetas, Mensajes de correo electrónico).
2. **Seleccionar destinatarios** > Usar una lista existente (el Excel).
3. **Insertar campo combinado** («Nombre», «Dirección»...) o Bloque de direcciones / Línea de saludo.
4. **Vista previa de resultados** para comprobar que los campos se rellenan bien [PO].
5. **Finalizar y combinar** > Editar documentos individuales / Imprimir documentos / Enviar mensajes de correo electrónico.

## 10. Word: personalización del entorno y opciones de configuración

**Archivo > Opciones** abre el cuadro **Opciones de Word**, con estas categorías (no verificado el orden exacto):

| Categoría | Qué se configura |
|---|---|
| **General** | **Personalizar la copia de Microsoft Office**: **Nombre de usuario e Iniciales** (las que salen en el **Control de cambios** y comentarios) [PO]; tema de Office; minibarra. |
| **Mostrar** | Marcas de formato, opciones de impresión (imprimir dibujos, colores de fondo). |
| **Revisión** | **Opciones de Autocorrección**; ortografía y gramática mientras escribes; diccionarios personalizados. |
| **Guardar** | Formato predeterminado, **Autorrecuperación** (cada X minutos y su ubicación), **ubicación predeterminada de archivos locales** [ver 8.6]. |
| **Idioma** | Idioma de la interfaz y de edición. |
| **Accesibilidad** | Comprobador de accesibilidad, opciones de visualización. |
| **Avanzadas** | Opciones de edición (**La escritura reemplaza el texto seleccionado** [PO]), cortar/copiar/pegar, mostrar contenido, imprimir. |
| **Personalizar cinta de opciones** | Mostrar u ocultar fichas (por ejemplo, **Programador**), crear fichas y grupos propios. |
| **Barra de herramientas de acceso rápido** | Añadir comandos. |
| **Complementos** | Programas añadidos. |
| **Centro de confianza** | **Configuración del Centro de confianza**: **habilitar o deshabilitar macros**, vista protegida, ubicaciones de confianza [PO, 2 veces]. |

- **Añadir un comando a la barra de acceso rápido**: clic derecho en la barra > **Personalizar barra de herramientas de acceso rápido** > **Más comandos** [PO, pregunta de Excel; igual en Word]. También: clic derecho sobre cualquier botón de la cinta > Agregar a la barra de herramientas de acceso rápido.
- **Macros**: **Vista > Macros** (Ver macros, Grabar macro) o ficha Programador. Un documento con macros se guarda como **.docm**.
- **Cuenta** (Archivo > Cuenta): usuario conectado, tema de Office, actualizaciones.

> **Trampa típica:** el nombre de usuario de Word **no** se pide al activar Control de cambios ni depende de Windows: se cambia en **Archivo > Opciones > General > Personalizar la copia de Microsoft Office** [PO].

> **Trampa típica:** las macros se habilitan en **Archivo > Opciones > Centro de confianza > Configuración del Centro de confianza**; no en "Opciones > Seguridad" ni en "General" [PO].

### 10.1. Atajos de Word (resumen)

| Atajo | Acción | Verificación |
|---|---|---|
| Ctrl + N | Negrita | [MS] |
| Ctrl + K | Cursiva | versión española (no verificado) |
| Ctrl + S | Subrayado | versión española (no verificado) |
| Ctrl + G | Guardar | versión española (no verificado) |
| F12 | Guardar como | [MS] |
| Ctrl + P | Imprimir | [MS] |
| Ctrl + Z / Ctrl + Y | Deshacer / Rehacer | [PO][MS] |
| Ctrl + C / X / V | Copiar / Cortar / Pegar | [MS] |
| Ctrl + Q | Alinear a la izquierda | [PO] |
| Ctrl + J | Justificar | [MS] |
| Ctrl + B | Buscar (panel de navegación) | [PO] |
| Mayús + F3 | Cambiar mayúsculas/minúsculas | [PO][MS] |
| F7 / Mayús + F7 | Ortografía / Sinónimos | [MS] |
| F4 | Repetir última acción | [MS] |
| F5 | Ir a | [MS] |
| F9 | Actualizar campos | [MS] |
| Ctrl + Intro | Salto de página | [MS] |
| Mayús + Intro | Salto de línea | [MS] |
| Ctrl + Mayús + Intro | Salto de columna | [MS] |
| Ctrl + 1 / 2 / 5 | Interlineado sencillo / doble / 1,5 | [MS] |
| Ctrl + Mayús + 8 | Mostrar marcas de formato | [MS] |
| Ctrl + Mayús + E | Activar Control de cambios | [MS] |
| Ctrl + Alt + M | Nuevo comentario | [MS] |
| Ctrl + Alt + F / D | Nota al pie / al final | [MS] |
| Ctrl + F1 | Mostrar u ocultar la cinta | [MS] |
| Ctrl + W | Cerrar documento | [MS] |

## 11. Excel para Microsoft 365: entorno, libros, hojas y celdas

### 11.1. Conceptos básicos
- **Libro**: el archivo de Excel. Extensión **.xlsx** [PO]; con macros **.xlsm** [PO]; plantilla **.xltx**; binario .xlsb; antiguo .xls.
- **Hoja de cálculo**: cada pestaña del libro (Hoja1, Hoja2...). Un libro nuevo trae **1 hoja** en Microsoft 365 (no verificado).
- **Celda**: la **intersección de una columna y una fila** [PO]. Se nombra por columna y fila: **B3**.
- **Columnas**: letras (A, B... Z, AA... hasta **XFD**, 16.384 columnas). **Filas**: números (hasta **1.048.576**) (límites no verificados en esta sesión).
- **Rango**: bloque de celdas que Excel trata **como una unidad** [PO]. Se escribe con dos puntos: **A1:C5**.
- **Celda activa**: la seleccionada, con borde grueso. Su dirección aparece en el **Cuadro de nombres** (a la izquierda de la barra de fórmulas).
- **Barra de fórmulas**: muestra el contenido real de la celda (la fórmula, no el resultado).
- **Controlador de relleno**: cuadradito en la esquina inferior derecha de la celda.

### 11.2. Fichas de la cinta en Excel para Microsoft 365
**Archivo, Inicio, Insertar, Dibujar, Disposición de página** (en Excel 2013 "Diseño de página"; nombre actual no verificado), **Fórmulas, Datos, Revisar, Vista, Automatizar, Ayuda** (+ Programador oculta).

| Ficha | Lo que más preguntan |
|---|---|
| **Inicio** | Portapapeles (**Copiar formato** [PO]); Fuente; **Alineación** (**Ajustar texto**, **Combinar y centrar**, **Orientación**); **Número** (formatos); **Estilos** (**Formato condicional** [PO], Dar formato como tabla, Estilos de celda); **Celdas** (Insertar, Eliminar, **Formato**: alto de fila, ancho, ocultar, proteger); **Edición** (Autosuma, Rellenar, Borrar, Ordenar y filtrar, Buscar y seleccionar). |
| **Insertar** | **Tabla dinámica** [PO], Tablas recomendadas, Tabla; Ilustraciones; **Gráficos**; **Minigráficos** (Línea, Columna, Ganancia/pérdida) [PO]; Filtros (Segmentación de datos, Escala de tiempo); Vínculo; Comentario; Texto (Cuadro de texto, Encabezado y pie de página, WordArt); Símbolos. |
| **Disposición de página** | Temas; **Configurar página** (Márgenes, Orientación, Tamaño, **Área de impresión**, **Saltos** [PO], Fondo, **Imprimir títulos** [PO]); Ajustar área de impresión (escala); **Opciones de la hoja** (Líneas de cuadrícula, **Encabezados**: ver / imprimir). |
| **Fórmulas** | **Insertar función**; **Biblioteca de funciones** (Autosuma, Financieras, Lógicas, Texto, Fecha y hora, **Búsqueda y referencia**, Matemáticas y trigonométricas...); **Nombres definidos** (Administrador de nombres); **Auditoría de fórmulas** (**Rastrear precedentes**, **Rastrear dependientes**, Quitar flechas, **Mostrar fórmulas**, **Comprobación de errores**, **Evaluar fórmula**, **Ventana Inspección** [MS]); **Cálculo** (opciones de cálculo, Calcular ahora). |
| **Datos** | Obtener y transformar datos; Consultas y conexiones (**Actualizar todo**); **Ordenar y filtrar** (Ordenar, **Filtro**, Avanzadas); **Herramientas de datos** (**Texto en columnas** [PO], **Relleno rápido**, **Quitar duplicados**, **Validación de datos** [PO], Consolidar, Relaciones); **Previsión** (Análisis de hipótesis: Buscar objetivo, Escenarios); **Esquema** (Agrupar, Desagrupar, **Subtotal** [PO, 3 veces]). |
| **Revisar** | Revisión (Ortografía, Sinónimos); Accesibilidad; Idioma; **Comentarios** y **Notas**; **Proteger** (**Proteger hoja** [PO], **Proteger libro** [PO], Permitir editar rangos). |
| **Vista** | **Vistas de libro** (**Normal**, **Ver saltos de página** [PO], **Diseño de página**, Vistas personalizadas); Mostrar (Regla, Líneas de cuadrícula, Barra de fórmulas, Encabezados); Zoom; **Ventana** (Nueva ventana, **Organizar todo** [PO], **Inmovilizar** [PO], Dividir, Ocultar, Ver en paralelo); **Macros** [PO]. |
| **Automatizar** | Scripts de Office (automatizaciones en la nube). |

> **Trampa típica:** **Proteger libro** y **Proteger hoja** están en **Revisar > Proteger**, no en Datos [PO]. **Validación de datos** está en **Datos**, no en Revisar [PO]. Las **macros** están en **Vista > Macros** (Ver macros > **Modificar** para editar su código) [PO].

### 11.3. Moverse y seleccionar
| Atajo | Acción |
|---|---|
| Ctrl + Inicio / Ctrl + Fin | Ir a A1 / a la última celda con datos [MS] |
| Ctrl + flecha | Saltar al borde de la zona de datos [MS] |
| Ctrl + AvPág / Ctrl + RePág | Hoja siguiente / anterior [MS] |
| Ctrl + barra espaciadora | Seleccionar la columna [MS] |
| Mayús + barra espaciadora | Seleccionar la fila [MS] |
| F5 | Ir a [MS] |
| Mayús + F11 | Insertar hoja nueva [MS] |

**Insertar una hoja** con el botón "+" o con Mayús + F11: la hoja nueva aparece **a la izquierda de la hoja activa** (con Mayús + F11 o Insertar > Insertar hoja) [PO]; con el botón "+" se coloca a la derecha (no verificado). Clic derecho sobre la pestaña: Insertar, Eliminar, Cambiar nombre, Mover o copiar, Color de pestaña, Ocultar, Proteger hoja.

### 11.4. Introducción y edición de datos
- Tipos de datos: **números** (se alinean a la derecha), **texto** (a la izquierda), **fechas y horas** (son números internos), **fórmulas** (empiezan por **=**), valores lógicos (VERDADERO/FALSO).
- **F2**: editar la celda [MS].
- **Alt + Intro**: **nueva línea dentro de la misma celda** [PO, 3 veces][MS]. En un comentario, el **tabulador** se inserta con **Ctrl + Tab** [PO].
- **Ctrl + Intro**: rellenar todas las celdas seleccionadas con lo escrito [MS].
- **Ctrl + ;** fecha actual; **Ctrl + Mayús + :** hora actual [MS].
- **Controlador de relleno**: arrastrar copia o crea series (lunes, martes...; 1, 2, 3 si seleccionas dos valores). **Doble clic** en él copia la fórmula hacia abajo hasta donde haya datos al lado, ajustando las referencias [PO].
- **Ctrl + D**: rellenar hacia abajo [MS].
- **Relleno rápido**: Excel adivina un patrón (por ejemplo, separar nombre y apellido). Datos > Relleno rápido; atajo **Ctrl + Mayús + E** según la ayuda oficial en español [MS]. Se puede usar en **filas y en columnas** [PO].
- **Pegado especial** (Ctrl + Alt + V, no verificado): pegar solo **valores**, solo **formatos**, **fórmulas**, **Transponer** (convertir filas en columnas) [PO], operaciones.
- **Texto en columnas**: separa el contenido de una celda en varias columnas por un **delimitador** (espacio, punto y coma, tabulación) o por **ancho fijo**: **Datos > Texto en columnas > Delimitados** [PO].
- **Buscar y reemplazar**: Inicio > Buscar y seleccionar.

### 11.5. Formatos
- **Formato de celdas**: **Ctrl + 1** [MS] o clic derecho > Formato de celdas. Fichas: **Número, Alineación, Fuente, Borde, Relleno, Proteger**.
- **Número**: General, Número, Moneda, Contabilidad, Fecha, Hora, Porcentaje, Fracción, Científica, Texto, Especial, **Personalizada**.
- Atajos: **Ctrl + Mayús + $** moneda; **Ctrl + Mayús + %** porcentaje [MS].
- **Formatos personalizados** (códigos): `0` (dígito obligatorio), `#` (dígito opcional), `0,00` (dos decimales), `#.##0` (miles); fechas: `d`, `dd`, `ddd` (lun), `dddd` (lunes), `m`, `mm`, `mmm` (ene), `mmmm` (enero), `aa`, `aaaa`; horas `h:mm`, `AM/PM`. Ejemplo oficial: para mostrar "2022/05/10 12:00 AM" el código es **`aaaa/dd/mm h:mm AM/PM`** [PO].
- **Alineación**: **Ajustar texto** (varias líneas si no cabe), **Combinar y centrar**, **Orientación** (por ejemplo, **90 grados** para un título vertical: Formato de celdas > Alineación > Orientación [PO]), sangría.
- **Copiar formato** (brocha): seleccionar las celdas con el formato > Inicio > Copiar formato > seleccionar las celdas destino [PO].
- **Formato condicional** (Inicio > Estilos): cambia el aspecto según el valor.
  - **Resaltar reglas de celdas** > **Es mayor que...** (por ejemplo, sombrear si > 60) [PO], Es menor que, Entre, Igual a, Texto que contiene, Una fecha, Duplicar valores.
  - **Reglas superiores e inferiores** (10 superiores, por encima del promedio).
  - **Barras de datos**, **Escalas de color**, **Conjuntos de iconos** (por ejemplo, con tipo **Percentil** 67 y 33 [PO]).
  - **Nueva regla > Utilice una fórmula** que determine las celdas para aplicar formato: por ejemplo **`=L22>PROMEDIO(L22:L30)`** [PO] o **`=RESIDUO(B9;2)=0`** para los números pares [PO]. Sí se puede aplicar formato a una celda **en función de otra**.
  - Mostrar negativos en rojo y positivos en negro: con **formato condicional** [PO] (también con un formato de número que tenga negativos en rojo).

### 11.6. Configuración e impresión de la hoja
- **Vista > Ver saltos de página** muestra las páginas con líneas azules que se pueden arrastrar [PO].
- **Disposición de página > Saltos > Insertar salto de página**: para que tablas y gráficos salgan en páginas distintas [PO].
- **Área de impresión > Establecer área de impresión**: imprimir solo un rango.
- **Imprimir títulos** (Disposición de página > Configurar página > **Imprimir títulos** > ficha **Hoja**):
  - **Repetir filas en extremo superior: `$1:$1`** para que la fila 1 salga en **todas las páginas** [PO]. Ojo: con **dos puntos**, no con punto y coma.
  - Casilla **Encabezados de filas y columnas** para imprimir las letras y números [PO].
  - Líneas de división, orden de las páginas.
- **Encabezado y pie de página**: Insertar > Texto > Encabezado y pie de página, o en Configurar página > Encabezado y pie de página > **Personalizar pie de página** (secciones **izquierda, central y derecha**; el botón de número de página inserta `&[Página]`) [PO].
- **Ajustar a**: escala (por ejemplo, 1 página de ancho por 1 de alto).
- **Archivo > Imprimir** (Ctrl + P): copias, impresora, imprimir hojas activas / todo el libro / selección, orientación, márgenes, escalado.

## 12. Excel: fórmulas, referencias, funciones y errores

### 12.1. Fórmulas y operadores
Una **fórmula** empieza siempre por **=** (también se acepta + o -). Si no lleva el =, Excel la trata como texto [PO: `CONCATENAR(D2;" ";E2)` sin = no es fórmula].

| Operador | Significado | Ejemplo |
|---|---|---|
| + − * / | Suma, resta, multiplicación, división | `=B2*C2` |
| ^ | Potencia | `=2^3` → 8 |
| % | Porcentaje | `=20%` → 0,2 |
| **&** | **Une textos** (concatenar) | `=A2&" "&B2` |
| = > < >= <= <> | Comparación (devuelven VERDADERO/FALSO) | `=A1<>0` |
| **:** (dos puntos) | **Rango** | `A1:A10` |
| **;** (punto y coma) | **Separa argumentos** y une rangos | `=SUMA(A1:A5;C1:C5)` |
| espacio | Intersección de rangos | `=SUMA(A1:C3 B2:D4)` |

**Orden de cálculo** (prioridad): paréntesis → % → ^ → * y / → + y − → & → comparaciones. `=2+3*4` da 14; `=(2+3)*4` da 20.

> **Trampa típica:** en Excel en español los argumentos se separan con **punto y coma (;)**, no con coma. La coma es el **separador decimal**. Las opciones con comas (`CONTAR.SI(M:M,"PREFERENTE")`) son falsas [PO]. Y el texto dentro de una fórmula va **entre comillas dobles** `"PREFERENTE"`, nunca con comillas simples [PO].

### 12.2. Referencias relativas, absolutas y mixtas

| Tipo | Ejemplo | Qué pasa al copiar la fórmula |
|---|---|---|
| **Relativa** | `A1` | Cambian fila y columna. |
| **Absoluta** | **`$A$1`** | No cambia nada: siempre apunta a A1 [PO]. |
| **Mixta** | `$A1` | Fija la columna; la fila cambia. |
| **Mixta** | `A$1` | Fija la fila; la columna cambia. |

**F4** alterna entre los cuatro tipos mientras editas [MS].

Ejemplo oficial [PO]: para calcular el porcentaje de cada provincia sobre el total (que está en F21) y **arrastrar hacia abajo**: **`=F12/$F$21`**. El total debe ir con referencia absoluta.

**Referencias a otras hojas y libros (vínculos):**
- Otra hoja del mismo libro: **nombre de la hoja seguido de "!"** → `=Hoja2!B5` [PO]. Si el nombre tiene espacios: `='Datos 2024'!B5`.
- Otro libro: `=[Presupuesto.xlsx]Hoja1!$B$5`. Si el libro de origen cambia, la fórmula se actualiza (Datos > Consultas y conexiones > **Editar vínculos**, no verificado el rótulo actual).
- **Nombres**: puedes llamar a un rango "Ingresos" (Cuadro de nombres o Fórmulas > Administrador de nombres) y usar `=SUMA(Ingresos)`.

**Referencias estructuradas** (en tablas de Excel): `=[@[Periodo Final]]-[@[Período Inicio]]` resta las columnas de la misma fila de la tabla [PO].

### 12.3. Funciones: sintaxis general
`=NOMBRE(argumento1;argumento2;...)`. Los argumentos entre corchetes [ ] son **opcionales**. Insertar función: **Mayús + F3** [MS] o el botón **fx**. Autosuma: **Alt + =** [MS].

### 12.4. Funciones matemáticas y estadísticas

| Función | Sintaxis | Qué hace |
|---|---|---|
| **SUMA** | `=SUMA(número1;[número2];...)` | Suma. |
| **PROMEDIO** | `=PROMEDIO(C3:C10)` | **Media aritmética** [PO, 3 veces]. ¡No existe "MEDIA"! |
| **MAX / MIN** | `=MAX(rango)` | Mayor / menor valor. |
| **CONTAR** | `=CONTAR(rango)` | Cuenta las celdas **con números** [PO]. |
| **CONTARA** | `=CONTARA(rango)` | Cuenta las celdas **no vacías** (números y texto). |
| **CONTAR.BLANCO** | `=CONTAR.BLANCO(rango)` | Cuenta las celdas vacías. |
| **CONTAR.SI** | `=CONTAR.SI(rango;criterio)` | Cuenta las que cumplen **una** condición: `=CONTAR.SI(I22:I30;"<8000")` [PO]. |
| **CONTAR.SI.CONJUNTO** | `=CONTAR.SI.CONJUNTO(rango1;criterio1;rango2;criterio2;...)` | Cuenta las que cumplen **varias** condiciones [PO]. |
| **SUMAR.SI** | `=SUMAR.SI(rango;criterio;[rango_suma])` | Suma lo que cumple una condición: `=SUMAR.SI(D3:D19;"U E";L2:L17)` [PO]. |
| **SUMAR.SI.CONJUNTO** | `=SUMAR.SI.CONJUNTO(rango_suma;rango_criterios1;criterio1;...)` | Suma con varias condiciones. **El rango a sumar va primero** [PO]. |
| **PROMEDIO.SI** | `=PROMEDIO.SI(rango;criterio;[rango_promedio])` | Media con condición. |
| **REDONDEAR** | `=REDONDEAR(número;núm_decimales)` | Redondea. |
| **ENTERO / TRUNCAR** | `=ENTERO(número)` | Parte entera (ENTERO redondea hacia abajo; TRUNCAR quita decimales). |
| **RESIDUO** | `=RESIDUO(número;divisor)` | **Resto** de la división. `=RESIDUO(B9;2)=0` → número par [PO]. |
| **COCIENTE** | `=COCIENTE(numerador;denominador)` | Parte entera de la división. |
| **ABS, POTENCIA, RAIZ** | | Valor absoluto, potencia, raíz cuadrada. |
| **JERARQUIA.EQV** | `=JERARQUIA.EQV(número;referencia;[orden])` | Posición de un número en una lista: `=JERARQUIA.EQV(F19;$F$12:$F$20)` [PO]. |
| **MEDIANA, MODA.UNO** | | Valor central, el más repetido. |

Criterios con operador y celda: se unen con **&**: `"<"&PROMEDIO(I22:I30)` [PO].

### 12.5. Funciones lógicas
| Función | Sintaxis | Ejemplo |
|---|---|---|
| **SI** | `=SI(prueba_lógica;valor_si_verdadero;[valor_si_falso])` | `=SI(B2>=5;"APTO";"NO APTO")` |
| **Y / O / NO** | `=Y(cond1;cond2)` | VERDADERO si se cumplen todas / alguna / lo contrario. |
| **SI.ERROR** | `=SI.ERROR(valor;valor_si_error)` | Devuelve el valor, o lo que digas si hay error: `=SI.ERROR(A2/B2;0)` [PO]. |
| **SI.CONJUNTO** | `=SI.CONJUNTO(prueba1;valor1;prueba2;valor2;...)` | Varias condiciones sin anidar SI. |
| **ESERROR / ESERR / ESNOD** | `=ESERROR(valor)` | VERDADERO si hay error. **ESERR** = cualquier error **menos #N/A**; **ESNOD** = solo #N/A [MS]. |
| **ESBLANCO, ESNUMERO, ESTEXTO** | | Comprueban el tipo de contenido [MS]. |

### 12.6. Funciones de búsqueda y referencia
Categoría **Búsqueda y referencia**: **BUSCAR, BUSCARV, BUSCARH, BUSCARX, COINCIDIR, INDICE, DESREF, FILA, COLUMNA**... [PO]. (ESPACIOS y ENCONTRAR son de texto; BASE es matemática.)

**BUSCARV** (búsqueda vertical):
`=BUSCARV(valor_buscado;matriz_buscar_en;indicador_columnas;[ordenado])` [MS]
- Busca el valor **en la primera columna de la izquierda** del rango y devuelve el dato de la columna indicada **de esa misma fila** [PO].
- `=BUSCARV("OÑA";C2:F9;4)` → busca OÑA en la columna C y devuelve el valor de la **cuarta columna (F)** [PO].
- Último argumento: **FALSO (0) = coincidencia exacta**; **VERDADERO (1) o si se omite = coincidencia aproximada** (exige la primera columna ordenada) [MS].
- No puede buscar a la izquierda de la primera columna.
- La página de ayuda de Microsoft en español titula ya esta función **"CONSULTAV"**, aunque en su cuerpo sigue usando BUSCARV [MS]. En las plantillas oficiales aparece siempre BUSCARV.

**BUSCARH**: igual, pero busca en la **primera fila** y devuelve de la fila indicada.

**BUSCARX** (Microsoft 365, Excel 2021 y 2024) [MS]:
`=BUSCARX(valor_buscado;matriz_buscada;matriz_devuelta;[si_no_se_encuentra];[modo_de_coincidencia];[modo_de_búsqueda])`
- Por defecto busca **coincidencia exacta** (modo 0) desde el primer elemento.
- Puede buscar **a la izquierda** y devolver un texto propio si no encuentra (si no, **#N/A**).
- modo_de_coincidencia: 0 exacta; −1 exacta o la siguiente menor; 1 exacta o la siguiente mayor; 2 comodines.

**COINCIDIR**: `=COINCIDIR(valor_buscado;matriz_buscada;[tipo_de_coincidencia])` devuelve la **posición** (número de orden) del valor.
- 0 = exacta; 1 (por defecto) = el mayor valor menor o igual (lista ascendente); **−1 = el menor valor mayor o igual (lista ordenada de forma descendente)** [PO].

**INDICE**: `=INDICE(matriz;núm_fila;[núm_columna])` devuelve el valor que está en esa fila y columna del rango.

Combinación muy preguntada [PO]: **`=INDICE(E2:M19;COINCIDIR(P3;E2:E19;0);COINCIDIR(Q3;E2:M2;0))`**: COINCIDIR busca la fila y la columna; INDICE devuelve el cruce. También **BUSCARV con COINCIDIR** para elegir la columna: `=BUSCARV(B37;B24:F33;COINCIDIR(C37;B24:F24;0);FALSO)` [PO].

### 12.7. Funciones de texto

| Función | Sintaxis | Qué hace |
|---|---|---|
| **CONCATENAR / CONCAT** | `=CONCATENAR(D2;" ";E2)` | Une textos [PO]. Equivale a `=D2&" "&E2`. |
| **UNIRCADENAS** | `=UNIRCADENAS(delimitador;ignorar_vacías;texto1;...)` | Une con un separador. |
| **IZQUIERDA** | `=IZQUIERDA(texto;[núm_de_caracteres])` | Primeros caracteres. Sin número, devuelve 1. |
| **DERECHA** | `=DERECHA(texto;[núm_de_caracteres])` | Últimos caracteres. |
| **EXTRAE** | `=EXTRAE(texto;posición_inicial;núm_de_caracteres)` | Caracteres del medio. |
| **LARGO** | `=LARGO(texto)` | Número de caracteres. |
| **MAYUSC / MINUSC / NOMPROPIO** | `=MAYUSC(texto)` | Mayúsculas / minúsculas / primera letra de cada palabra en mayúscula. |
| **ESPACIOS** | `=ESPACIOS(texto)` | Quita espacios sobrantes. |
| **ENCONTRAR / HALLAR** | `=HALLAR(texto_buscado;dentro_del_texto)` | Posición de un texto (ENCONTRAR distingue mayúsculas). |
| **REEMPLAZAR** | `=REEMPLAZAR(texto_original;núm_inicial;núm_de_caracteres;texto_nuevo)` | Cambia caracteres por posición. |
| **SUSTITUIR** | `=SUSTITUIR(texto;texto_original;texto_nuevo)` | Cambia un texto por otro. |
| **IGUAL** | `=IGUAL(texto1;texto2)` | VERDADERO si son **exactamente iguales** [PO]. |
| **TEXTO** | `=TEXTO(valor;formato)` | Convierte un número en texto con formato. |
| **CODIGO / CARACTER** | | Código de un carácter y al revés. **CODIGO es de la categoría Texto** [pregunta oficial]. |

Ejemplos oficiales:
- Código "AV-05": **`=MAYUSC(IZQUIERDA(B29;2)&"-"&A29)`** [PO].
- Iniciales en mayúsculas: `=MAYUSC(IZQUIERDA(B23;2))` o `=MAYUSC(EXTRAE(B23;1;2))`. Es **incorrecta** `=EXTRAE(MAYUSC(B23;1;2))` porque MAYUSC solo admite un argumento [PO].
- Reordenar una cuenta: `=CONCATENAR(DERECHA(K2;4);IZQUIERDA(K2;7))` [PO].

### 12.8. Funciones de fecha y hora
Las fechas son números de serie (días desde el 1-1-1900).

| Función | Qué hace |
|---|---|
| **HOY()** | Fecha actual [PO]. No lleva argumentos. |
| **AHORA()** | Fecha y hora actuales. |
| **FECHA(año;mes;día)** | Construye una fecha. |
| **DIA, MES, AÑO** | Extraen la parte de una fecha. |
| **DIASEM(fecha;[tipo])** | Día de la semana como número. |
| **DIAS(fecha_final;fecha_inicial)** | Días entre dos fechas (¡la final primero!). |
| **DIAS360(fecha_inicial;fecha_final;[método])** | **Días entre dos fechas** con un año de 360 días (12 meses de 30) [PO]. |
| **DIAS.LAB(fecha_inicial;fecha_final;[vacaciones])** | Días **hábiles** (lunes a viernes) entre dos fechas. |
| **SIFECHA(fecha_inicial;fecha_final;"Y")** | Diferencia en años ("Y"), meses ("M") o días ("D"). **Edad**: `=SIFECHA(A2;HOY();"Y")` [PO]. No aparece en el asistente de funciones (no verificado). |
| **FIN.MES, FECHA.MES** | Último día del mes / sumar meses. |

### 12.9. Valores de error

| Error | Causa [MS] |
|---|---|
| **#####** | La **columna es demasiado estrecha** para mostrar el valor, o hay una fecha/hora negativa. |
| **#¡DIV/0!** | **División entre cero** o entre una celda vacía. |
| **#N/A** | **Valor no disponible**: la búsqueda (BUSCARV, COINCIDIR, BUSCARX) no encuentra el valor. |
| **#¿NOMBRE?** | Excel **no reconoce un texto**: función mal escrita (`=SUMAA`), nombre de rango inexistente, texto sin comillas. |
| **#¡VALOR!** | **Tipo de argumento no válido**: operar con texto como si fuera número (`=K2+G2` siendo K2 texto) [PO, 2 veces]. |
| **#¡REF!** | **Referencia no válida**: se eliminaron las celdas a las que apuntaba la fórmula. |
| **#¡NUM!** | **Número no válido** o resultado imposible (raíz de negativo, número demasiado grande). |
| **#¡NULO!** | **Intersección vacía** de dos rangos (se puso un espacio en lugar de ;) ("no existe una celda de intersección"). |
| **#¡DESBORDAMIENTO!** | Una fórmula de **matriz dinámica** no puede "derramar" sus resultados porque hay celdas ocupadas (la ayuda lo escribe también #DESBORDAMIENTO!) [MS]. |

> **Trampa típica:** **#¡VALOR!** = "la fórmula contiene tipos de argumentos no válidos"; **#¡NULO!** = "no existe una celda de intersección"; **#¿NOMBRE?** = "nombre de función o de rango desconocido"; **#¡NUM!** = "no es un número válido" [PO: el tribunal da las cuatro definiciones juntas].

**Auditoría de fórmulas** (ficha **Fórmulas**): **Rastrear precedentes** muestra con flechas **las celdas que afectan** al valor de la celda seleccionada; **Rastrear dependientes**, las celdas que dependen de ella; **Quitar flechas**; **Mostrar fórmulas** (**Ctrl + `**, acento grave [MS]); **Comprobación de errores**; **Evaluar fórmula** paso a paso [MS].

## 13. Excel: gestión de datos, vistas, protección y personalización

Una hoja de Excel con muchas filas (por ejemplo, la lista de espera de un hospital: paciente, servicio, prioridad, días de espera) es una pequeña **base de datos**. Cada **fila** es un **registro** y cada **columna** un **campo**. La primera fila lleva los **títulos** (encabezados). Las herramientas de esta sección están casi todas en la ficha **Datos**.

### 13.1. Ordenar
- **Orden rápido**: botones **Ordenar de A a Z** y **de Z a A** (Inicio > Edición > Ordenar y filtrar, o ficha Datos).
- **Orden personalizado** (Datos > **Ordenar**): permite **varios niveles**. Ejemplo del examen práctico del Ayuntamiento de Salamanca (2022): ordenar por **FECHA** (de más antigua a más reciente) y, a igual fecha, por **PROVINCIA** de Z a A. Se añade el segundo criterio con **Agregar nivel**.
- Casilla **"Mis datos tienen encabezados"**: así la fila de títulos no se mezcla con los datos.
- Se puede ordenar por valor, por **color de celda**, color de fuente o icono, y con listas personalizadas (lunes, martes...).

> **Trampa típica:** antes de hacer **subtotales** hay que **ordenar** por el campo que agrupa (por ejemplo, por Servicio). Si no, Excel crea un subtotal cada vez que cambia el valor y salen subtotales repetidos [PO, 3 veces].

### 13.2. Filtros
- **Autofiltro**: Datos > **Filtro** (o Inicio > Ordenar y filtrar > Filtro). Aparece una **flechita** en cada título. Atajo habitual: **Ctrl + Mayús + L** (no verificado).
- Desde la flecha: marcar valores, **Filtros de texto** (contiene, comienza por), **Filtros de número** (mayor que, entre, **Diez mejores**, superior al promedio), **Filtros de fecha** (este mes, el año pasado) y **Filtrar por color**.
- Filtrar **no borra** nada: oculta las filas que no cumplen. **Borrar** el filtro las vuelve a mostrar.
- **Filtro avanzado** (Datos > Ordenar y filtrar > **Avanzadas**): usa un **rango de criterios** escrito en la hoja y puede **copiar el resultado a otro lugar**.
- Ejemplo del Ayuntamiento de Salamanca: "las **15 mejores ventas** de la Comunidad Valenciana": se filtra la provincia y después **Filtros de número > Diez mejores**, cambiando 10 por **15**.

### 13.3. Subtotales y esquemas
**Datos > Esquema > Subtotal** inserta filas de total por grupos y un total general [PO, 3 veces]. Pasos:
1. **Ordenar** por el campo que agrupa (Servicio).
2. Datos > Esquema > **Subtotal**.
3. **Para cada cambio en**: Servicio.
4. **Usar función**: Suma, **Cuenta (recuento)**, Promedio, **Máx**, **Mín**...
5. **Agregar subtotal a**: el campo que se calcula (Espera).

Ejemplos oficiales: "espera **mínima** por especialidad" = función **MIN**; "espera **máxima**" = función **MAX**; "número de pacientes" = **Recuento** [PO].

A la izquierda aparecen los **niveles del esquema** (botones **1, 2, 3**): 1 = solo el total general; 2 = los subtotales; 3 = todo. Con **Agrupar / Desagrupar** se crean esquemas a mano. Para quitar los subtotales: Subtotal > **Quitar todos**.

### 13.4. Herramientas de datos
| Herramienta | Para qué | Ruta |
|---|---|---|
| **Texto en columnas** | Separar en columnas un texto con separadores | Datos > Herramientas de datos [PO] |
| **Relleno rápido** | Completar siguiendo un patrón | Datos > Herramientas de datos [PO] |
| **Quitar duplicados** | Borrar filas repetidas | Datos > Herramientas de datos |
| **Validación de datos** | Limitar lo que se puede escribir (lista desplegable, números entre, fechas, longitud) y poner mensajes | Datos > Herramientas de datos [PO] |
| **Consolidar** | Resumir datos de varias hojas o rangos | Datos > Herramientas de datos |
| **Análisis de hipótesis** | **Buscar objetivo** (qué valor necesito para llegar a un resultado), **Administrador de escenarios**, Tabla de datos | Datos > Previsión |

**Lista desplegable** [PO]: seleccionar las celdas > **Datos > Validación de datos > Configuración > Permitir: Lista > Origen**: seleccionar las celdas con los valores (o escribirlos separados por punto y coma). En las fichas **Mensaje de entrada** y **Mensaje de error** se personalizan los avisos.

> **Trampa típica:** la **Validación de datos** está en la ficha **Datos**, no en Revisar ni en Fórmulas [PO]. El Excel 2013 la llamaba también "Validar datos".

### 13.5. Tablas de Excel
Convertir un rango en **tabla**: **Insertar > Tabla** o **Inicio > Dar formato como tabla**. Ventajas:
- Filtros automáticos en los títulos y **bandas** de color.
- La tabla **crece sola** al añadir filas; las fórmulas se copian solas en toda la columna.
- **Fila de totales** (ficha contextual **Diseño de tabla**), con un desplegable para elegir la función.
- **Referencias estructuradas**: `=[@Venta]*[@Comisión]` en lugar de `=D2*E2` [PO, ver 12.2].
- Se puede **cambiar el nombre** de la tabla y **convertir en rango** de nuevo.

### 13.6. Vistas y ventanas
- **Inmovilizar paneles** (Vista > Ventana > **Inmovilizar**): mantiene **visible un área** de la hoja mientras te desplazas por otra [PO].
  - **Inmovilizar fila superior**: la fila 1 siempre a la vista [PO].
  - **Inmovilizar primera columna**.
  - **Inmovilizar paneles**: fija lo que hay **por encima y a la izquierda** de la celda activa. Para fijar las **dos primeras filas**, se selecciona la **fila 3** (o la celda A3) [PO]. Para fijar la fila 1 y la columna A a la vez, se selecciona **B2**.
- **Dividir**: parte la ventana en 2 o 4 zonas con su propia barra de desplazamiento.
- **Nueva ventana** y **Organizar todo** (Vista > Ventana): ver **dos libros a la vez** en mosaico, **horizontal, vertical** o cascada [PO: "Vista/Ventana/Organizar todo/Vertical"].
- **Ver en paralelo** y **Desplazamiento sincrónico**: comparar dos libros.
- **Ocultar / Mostrar** filas, columnas u hojas (clic derecho).
- Vistas de libro: **Normal**, **Diseño de página** (con reglas y encabezados), **Ver saltos de página** [PO].

> **Trampa típica:** "Inmovilizar" no protege nada ni impide escribir: solo deja quieta una parte de la pantalla. Para que una fila salga **en cada página impresa** se usa **Imprimir títulos**, no Inmovilizar [PO, ver 11.6].

### 13.7. Proteger hojas y libros
| Qué quiero | Cómo |
|---|---|
| Que no se modifiquen las celdas de una hoja | **Revisar > Proteger hoja**, con o sin contraseña, y marcar qué se permite (seleccionar celdas bloqueadas, dar formato...) [PO] |
| Dejar algunas celdas editables | Antes de proteger: seleccionarlas > **Formato de celdas > Proteger** > desmarcar **Bloqueada**. Por defecto **todas** las celdas están bloqueadas, pero el bloqueo solo actúa al proteger la hoja |
| Que no se añadan, borren o muevan hojas | **Revisar > Proteger libro** (protege la **estructura**) [PO] |
| Que no se pueda **abrir** sin contraseña | **Archivo > Información > Proteger libro > Cifrar con contraseña** |
| Permitir a ciertas personas editar un rango | Revisar > Proteger > **Permitir editar rangos** |

Ejemplo oficial: proteger el rango F3:F18 → **Revisar > Proteger hoja** > marcar "Seleccionar celdas bloqueadas" > contraseña [PO].

### 13.8. Comentarios y notas
En Microsoft 365 hay dos cosas distintas (Revisar):
- **Comentarios**: conversaciones con hilo, para trabajar en equipo; se puede **responder** y **mencionar** a alguien con **@**.
- **Notas**: los antiguos "comentarios" de Excel 2013: un recuadro amarillo con texto. Esquina roja en la celda. En una nota o comentario, el **tabulador** se escribe con **Ctrl + Tab** [PO].

### 13.9. Personalización del entorno y opciones (Excel)
**Archivo > Opciones** abre **Opciones de Excel** (categorías similares a Word; no verificado el orden exacto):

| Categoría | Qué se configura |
|---|---|
| **General** | Nombre de usuario, tema de Office, **fuente y tamaño predeterminados**, número de hojas de los libros nuevos (no verificado el rótulo). |
| **Fórmulas** | **Cálculo automático o manual** (con manual, se recalcula con **F9**), **estilo de referencia F1C1**, comprobación de errores. |
| **Datos** | Opciones de importación y tablas dinámicas. |
| **Revisión** | Autocorrección y ortografía. |
| **Guardar** | Formato predeterminado, **Autorrecuperación** (minutos y **ubicación del archivo de autorrecuperación**) [PO], ubicación predeterminada. |
| **Idioma** / **Accesibilidad** | Idioma de edición y de la interfaz. |
| **Avanzadas** | Dirección de la selección **después de presionar Entrar**, separador decimal y de miles (**Usar separadores del sistema**), mostrar fórmulas, número de documentos recientes. |
| **Personalizar cinta de opciones** | Mostrar la ficha **Programador**, crear fichas y grupos. |
| **Barra de herramientas de acceso rápido** | Añadir comandos [PO]. |
| **Complementos** | **Solver**, **Herramientas para análisis**. |
| **Centro de confianza** | Configuración de **macros**, vista protegida, ubicaciones de confianza. |

- Añadir cualquier comando a la barra de acceso rápido: **clic derecho en la barra > Personalizar barra de herramientas de acceso rápido > Más comandos** [PO].
- Cambiar la carpeta de autorrecuperación: **Archivo > Opciones > Guardar** [PO].

### 13.10. Macros
- Una **macro** es una **serie de instrucciones que se agrupan para automatizar tareas repetitivas** [PO]. No es un virus (aunque un archivo con macros de origen dudoso puede llevar código malicioso: por eso el Centro de confianza las bloquea).
- **Grabar**: **Vista > Macros > Grabar macro** (o ficha Programador). Al grabar se puede asignar un **método abreviado** (Ctrl + letra) [la plantilla oficial da por falso que "no se pueda asignar un atajo"].
- **Modificar**: **Vista > Macros > Ver macros > Modificar**: abre el editor de **Visual Basic para Aplicaciones (VBA)** [PO]. Las macros **no** se escriben en HTML [PO].
- Para conservarlas, el libro se guarda como **.xlsm** (libro habilitado para macros) [PO, 2 veces]. Si se guarda como .xlsx, las macros se pierden.

## 14. Excel: gráficos, minigráficos y tablas dinámicas

### 14.1. Crear un gráfico
1. Seleccionar los datos **con sus títulos** (por ejemplo, servicios y número de pacientes).
2. **Insertar > Gráficos** > elegir el tipo, o **Gráficos recomendados**.
3. El gráfico aparece **incrustado** en la hoja. Con **Diseño de gráfico > Mover gráfico** se lleva a una **hoja de gráfico** propia.

Atajos: **Alt + F1** crea un gráfico incrustado con el tipo predeterminado; **F11** lo crea en una hoja de gráfico nueva (no verificados en esta sesión).

### 14.2. Tipos de gráfico y cuándo usarlos
| Tipo | Úsalo para | Ejemplo |
|---|---|---|
| **Columnas** (verticales) | Comparar cantidades entre categorías | Pacientes por servicio |
| **Barras** (horizontales) | Lo mismo, con nombres largos | Consultas por centro de salud |
| **Líneas** | Evolución en el **tiempo** | Lista de espera mes a mes |
| **Circular** (y anillos) | **Partes de un todo** (porcentajes). Una sola serie | Reparto de ventas por provincia |
| **Área** | Evolución acumulada | |
| **Dispersión (XY)** y **burbujas** | Relación entre dos variables numéricas | Edad y días de ingreso |
| **Cotizaciones**, **superficie**, **radial** | Usos especiales | |
| **Histograma**, **cajas y bigotes**, **cascada**, **embudo**, **rectángulos**, **proyección solar**, **mapa** | Tipos modernos (Excel 2016 en adelante) | |
| **Cuadro combinado** | Dos tipos a la vez, a veces con **eje secundario** | Columnas de importe + línea de porcentaje |

> **Trampa típica:** el gráfico **circular** solo representa **una serie** de datos. Si te piden la evolución en el tiempo, es de **líneas**; si te piden "porcentaje de cada provincia sobre el total", **circular** con etiquetas de porcentaje.

### 14.3. Partes y elementos del gráfico
**Área del gráfico** (todo el recuadro), **área de trazado** (donde están las barras), **título**, **ejes** (horizontal de categorías y vertical de valores), **títulos de eje**, **leyenda**, **series de datos**, **etiquetas de datos**, **líneas de cuadrícula**, **tabla de datos**, **línea de tendencia**, **barras de error**.

Al seleccionar un gráfico aparecen:
- Botones a la derecha: **+ Elementos de gráfico**, **pincel Estilos de gráfico**, **embudo Filtros de gráfico**.
- Fichas contextuales: **Diseño de gráfico** (Agregar elemento de gráfico, **Diseño rápido**, Cambiar colores, Estilos, **Cambiar entre filas y columnas**, **Seleccionar datos**, **Cambiar tipo de gráfico**, **Mover gráfico**) y **Formato** (estilos de forma, relleno, contorno, WordArt, tamaño). En Excel 2013 se llamaban "Herramientas de gráficos > Diseño / Formato".

Lo que ha preguntado el tribunal:
- **Ver los valores encima o dentro de cada columna**: añadir el elemento **Etiquetas de datos** [PO]. La **Tabla de datos** es otra cosa: pone debajo del gráfico una tablita con los valores.
- **Incluir una tabla con los resultados** debajo del gráfico: **Diseño > Diseño rápido** y elegir un diseño que la lleve [PO] (también con Agregar elemento > Tabla de datos).
- **Cambiar la escala** del eje: sí se puede poner **cualquier valor**, con independencia del rango de los datos [PO]: clic derecho en el eje > **Dar formato al eje > Opciones del eje > Límites** mínimo y máximo y **Unidades**.
- Si los valores abarcan un rango muy grande, se puede usar **escala logarítmica** (misma ventana del eje) [PO].
- **Color del borde exterior**: doble clic en el gráfico > panel **Formato del área del gráfico** > **Borde** (líneas) > Color [PO].
- **Leyenda abajo**: + Elementos de gráfico > Leyenda > **Abajo**. **Sin título**: desmarcar Título del gráfico.
- Mostrar **solo el porcentaje** en un circular: Etiquetas de datos > Más opciones > marcar **Porcentaje** y desmarcar Valor.

### 14.4. Minigráficos
Son **gráficos diminutos dentro de una celda**, al lado de los datos: **Insertar > Minigráficos > Línea, Columna o Ganancia o pérdida** [PO].

Pasos (pregunta oficial JCyL 2026): **seleccionar la celda donde irá** (G31) > Insertar > Minigráficos > **tipo** > en "Rango de datos" seleccionar **solo los datos de esa fila** (C31:F31) > Aceptar [PO]. Error frecuente: seleccionar toda la tabla (C25:F33).

### 14.5. Tablas dinámicas
Una **tabla dinámica** **resume** una lista larga en unos segundos: cuenta, suma o promedia agrupando por los campos que elijas, y se reorganiza **arrastrando campos**.

Ejemplo: de 800 filas de lista de espera (Servicio, Agenda, Prioridad, Espera) se obtiene en un momento "promedio de espera por servicio y prioridad".

**Crear** [PO]: hacer clic dentro de los datos > **Insertar > Tabla dinámica** > comprobar el **rango** (o tabla) > elegir **Nueva hoja de cálculo** u Hoja existente > **Aceptar**.

**Panel "Campos de tabla dinámica"**, con **cuatro áreas**:

| Área | Qué hace | Ejemplo oficial [PO] |
|---|---|---|
| **Filtros** | Filtra toda la tabla por un campo | Filtrar por PROVINCIA (Ayto. Salamanca) |
| **Columnas** | Valores del campo como columnas | **Prioridad** |
| **Filas** | Valores del campo como filas | **Servicio, Agenda** |
| **Valores** | Lo que se calcula | **Promedio** de Espera |

- En Valores, un campo numérico se **suma** por defecto y uno de texto se **cuenta**. Para cambiarlo: clic en el campo > **Configuración de campo de valor** > **Resumir valores por** (Suma, Cuenta, Promedio, Máx, Mín...) y **Mostrar valores como** (% del total general, % de la columna...).
- **Agrupar fechas** por años, trimestres y meses: clic derecho en una fecha de la tabla > **Agrupar** > Años y Meses.
- **Actualizar**: si cambian los datos de origen, la tabla **no** se actualiza sola: **Analizar tabla dinámica > Actualizar** (o clic derecho > Actualizar). **Cambiar origen de datos** si el rango creció.

Fichas contextuales: en Microsoft 365 **Análisis de tabla dinámica** y **Diseño** (en Excel 2013 "Herramientas de tabla dinámica > **Analizar** / **Diseño**"; rótulo actual no verificado).

| Quiero... | Ruta |
|---|---|
| Un **campo calculado** (por ejemplo, "Coste día estancia" = Coste / Días) | **Analizar > Cálculos > Campos, elementos y conjuntos > Campo calculado** > nombre y fórmula [PO] |
| Que al actualizar **no cambie el ancho** de las columnas | **Opciones de tabla dinámica** > desmarcar **Autoajustar anchos de columnas al actualizar** [PO] |
| Mostrar un texto en lugar de los **errores** | Opciones de tabla dinámica > **Diseño y formato** > **Para valores erróneos, mostrar:** y escribir el valor [PO] |
| **Quitar los totales generales** | Clic derecho en el encabezado del total > **Quitar total general**, o **Diseño > Totales generales > Desactivado para filas y columnas**; o en Opciones > Totales y filtros desmarcar "Mostrar totales generales" [PO: ambas vías válidas] |
| Subtotales **en la parte inferior** de cada grupo | Clic derecho en el campo > **Configuración de campo** > **Diseño e impresión** > desmarcar "Mostrar subtotales en la parte superior de cada grupo" [PO]; o Diseño > Subtotales > Mostrar todos los subtotales en la parte inferior |
| Filtrar con botones | **Segmentación de datos** (y **Escala de tiempo** para fechas) |
| Gráfico de la tabla | **Gráfico dinámico** (Analizar > Gráfico dinámico) |

> **Trampa típica:** la tabla dinámica **no modifica** los datos de origen; es un resumen. Y no se actualiza sola: hay que pulsar **Actualizar** [no verificado como regla absoluta: se puede marcar "Actualizar al abrir el archivo"].

## 15. Sistemas ofimáticos colaborativos

### 15.1. Qué son
Un **sistema ofimático colaborativo** permite que **varias personas trabajen sobre los mismos documentos**, a la vez o por turnos, **desde cualquier lugar**, porque los archivos están **en la nube** y no en un solo ordenador. Ejemplos:
- **Microsoft 365**: Word, Excel, PowerPoint, Outlook, **OneDrive**, **SharePoint**, **Teams**, OneNote, Forms, Planner, Loop.
- **Google Workspace**: Docs, Sheets, Slides, Gmail, Drive, Meet.
- Alternativas libres: Nextcloud, Collabora/LibreOffice Online.

Ejemplo real: tres compañeras de una Gerencia de Atención Primaria rellenan a la vez la misma hoja de Excel de turnos guardada en SharePoint, sin enviarse copias por correo.

### 15.2. Piezas de Microsoft 365
| Servicio | Para qué |
|---|---|
| **OneDrive** | Tu **almacenamiento personal** en la nube; sincroniza con el Explorador de archivos [PO, sección 2.2]. |
| **SharePoint** | Sitios y bibliotecas de documentos **de un equipo u organización** (la "unidad compartida" moderna). |
| **Teams** | **Chat**, **equipos y canales**, **reuniones** y videollamadas, y pestaña **Archivos** (que guarda en SharePoint). |
| **Outlook** | Correo, calendario, contactos (sección 18). |
| **Office en la Web** | Word, Excel y PowerPoint **en el navegador**, sin instalar nada. |
| **Forms / Planner / To Do** | Formularios y encuestas / tableros de tareas / listas personales. |

### 15.3. Funciones colaborativas de Word y Excel
- **Compartir** (botón arriba a la derecha): se envía un **vínculo** y se elige el permiso: **puede editar** o **puede ver**; y a quién vale el vínculo: **personas específicas**, **personas de la organización** o **cualquier persona con el vínculo** (rótulos no verificados en esta sesión).
- **Coautoría**: si el archivo está en **OneDrive o SharePoint**, varias personas lo editan **a la vez**; se ve quién está dentro y por dónde escribe.
- **Autoguardado**: en archivos de la nube, guarda solo cada pocos segundos (sección 8.6).
- **Comentarios** con hilo y **@menciones** (al mencionar a alguien, le llega un aviso por correo).
- **Control de cambios** (Revisar > Seguimiento): marca quién cambia qué; luego se **aceptan o rechazan**. El nombre que aparece es el de **Archivo > Opciones > General** [PO].
- **Historial de versiones**: ver y **restaurar** versiones anteriores.
- **Comparar** dos versiones (Word: Revisar > Comparar).
- **Bloquear autores** / **Restringir edición** (Word).

### 15.4. Ventajas y riesgos
- Ventajas: una **única versión** del documento, acceso desde cualquier dispositivo, menos correos con adjuntos, trabajo remoto.
- Riesgos: **permisos mal dados** (un vínculo "cualquier persona" con datos de pacientes), dependencia de Internet, borrados accidentales (se recuperan con el historial o la papelera de OneDrive/SharePoint).
- Buenas prácticas: compartir con **personas concretas**, revisar quién tiene acceso, no subir datos de salud a servicios no autorizados por la organización.

## 16. Internet: conceptos elementales, protocolos y servicios

### 16.1. Qué es Internet
**Internet** es una **red mundial de redes** de ordenadores que se comunican con un mismo "idioma": los protocolos **TCP/IP**. Nadie es su dueño; cada red se conecta a otras.

Conceptos de red que salen en examen:
| Concepto | Qué es |
|---|---|
| **Red de área local (LAN)** | La red de un edificio u oficina. **MAN**: de una ciudad. **WAN**: de gran extensión (Internet es la mayor WAN). |
| **Intranet** | Red **privada** de una organización que usa la tecnología de Internet (el portal del empleado). **Extranet**: parte de la intranet abierta a usuarios externos autorizados. |
| **Router** (encaminador) | Conecta tu red local con otras redes (con Internet) y decide por dónde va cada paquete. |
| **Módem / ONT** | Convierte la señal de la línea (ADSL, fibra) para el equipo. |
| **Switch** (conmutador) | Une los ordenadores de una misma red local por cable. |
| **Puerta de enlace (gateway)** | Equipo que hace de **puerta entre redes**: por él salen los equipos de la red local hacia otras redes. El tribunal dio por buena "equipo que permite el acceso de una máquina a la red local" [PO]. |
| **Wifi** | Red local **sin cables**. |
| **Proxy** | Intermediario entre tus equipos e Internet (filtra, guarda caché). |
| **Cortafuegos (firewall)** | Filtra el tráfico permitido y bloqueado. |
| **VPN** | "Túnel" cifrado para conectarse a la red de la oficina desde fuera (teletrabajo). |
| **Ancho de banda** | Velocidad de la conexión, en **bits por segundo** (Mbps, Gbps). |
| **Servidor / cliente** | El servidor ofrece un servicio (una web, el correo); el cliente lo pide (tu navegador). |

### 16.2. Direcciones IP y nombres de dominio
- **Dirección IP**: número que **identifica a cada equipo conectado** a una red [PO, 2 veces]. Dos equipos de la misma red **no pueden tener la misma IP** [PO].
- **IPv4**: **cuatro números del 0 al 255 separados por puntos**: `192.168.1.25` [PO]. **IPv6**: más larga, en hexadecimal y separada por dos puntos (`2001:db8::1`), porque las IPv4 se agotaron.
- **IP fija (estática)** o **dinámica**: las dinámicas las asigna automáticamente el servidor **DHCP** [PO, 2 veces], **no** el SMTP.
- **IP pública** (la que te ve Internet) y **privada** (dentro de la oficina, como 192.168.x.x).
- **Dominio**: nombre fácil de recordar en lugar de la IP: `saludcastillayleon.es`, `aytosalamanca.gob.es`. La terminación es el **dominio de primer nivel**: `.es` (España), `.eu`, `.com`, `.org`, `.gob.es` (Administraciones públicas españolas).
- **DNS** (sistema de nombres de dominio): **traduce los nombres de dominio en direcciones IP** [pregunta oficial JCyL Administrativo]. Es como la "guía telefónica" de Internet.
- **URL**: dirección completa de un recurso: `https://www.aytosalamanca.gob.es/es/tramites/index.html` = **protocolo** (https) + **servidor/dominio** (www.aytosalamanca.gob.es) + **ruta** (/es/tramites/) + **archivo**.

### 16.3. Protocolos
Un **protocolo** es un conjunto de **reglas** para que dos equipos se entiendan.

| Protocolo | Para qué sirve |
|---|---|
| **TCP/IP** | Base de Internet: IP dirige los paquetes; TCP garantiza que lleguen completos y en orden. |
| **HTTP** | Transferir **páginas web** entre servidor y navegador. |
| **HTTPS** | HTTP **seguro**: añade una capa de **cifrado** (TLS) [PO]. Se ve el **candado** en la barra de direcciones. |
| **FTP** | **Transferir archivos** entre cliente y servidor [PO]. (SFTP/FTPS: versiones seguras.) |
| **SMTP** | **Enviar** correo electrónico [PO]. |
| **POP3** | **Descargar** el correo del servidor al equipo (normalmente lo borra del servidor). |
| **IMAP** | **Leer el correo dejándolo en el servidor**, sincronizado en todos tus dispositivos. |
| **DNS** | Traducir nombres de dominio a IP. |
| **DHCP** | **Asignar IP automáticamente** a los equipos de una red. |
| **ARP** | Averiguar la dirección física (MAC) de un equipo a partir de su IP. |
| **SSH / Telnet** | Manejar otro equipo a distancia (SSH cifrado; Telnet sin cifrar). |

> **Trampa típica:** **SMTP envía**, **POP3 e IMAP reciben**. **DHCP** reparte direcciones IP; **DNS** traduce nombres. El tribunal mezcla estos cuatro en las opciones [PO].

### 16.4. Servicios de Internet
- **World Wide Web (WWW)**: las páginas web enlazadas por hipervínculos.
- **Correo electrónico** (sección 18).
- **Transferencia de archivos** (FTP, servicios en la nube).
- **Mensajería instantánea** y **videoconferencia** (Teams, WhatsApp, Meet).
- **Almacenamiento en la nube** (OneDrive, Drive).
- **Foros, blogs, redes sociales**, **streaming** (vídeo y audio en directo).
- **Comercio y banca electrónica**.
- **Administración electrónica**: **sedes electrónicas**, registro electrónico, notificaciones. Para identificarse: **certificado digital** (que el navegador presenta a la sede) [PO], DNI electrónico o Cl@ve.

### 16.5. Buscadores y operadores de búsqueda
Un **buscador** (Google, Bing, DuckDuckGo) localiza páginas por palabras clave. **No confundir** con el **navegador** (el programa).

| Operador | Efecto | Ejemplo |
|---|---|---|
| `" "` (comillas) | Frase exacta | `"lista de espera quirúrgica"` |
| `-` | Excluir una palabra | `oposiciones -policía` |
| `OR` | Una u otra | `auxiliar OR administrativo` |
| `site:` | Solo en un sitio o dominio | `site:boe.es estatuto marco` |
| **`filetype:`** | Solo un **tipo de archivo** | `filetype:xlsx presupuesto` [PO] |
| `*` | Comodín (cualquier palabra) | `"ley * de procedimiento"` |

(Operadores de Google; su funcionamiento exacto puede cambiar: no verificado en esta sesión.)

### 16.6. Términos web
- **Cookies**: pequeños archivos que la web guarda en tu navegador (sesión, preferencias, publicidad).
- **Caché**: copia local de páginas para que carguen antes.
- **Hipervínculo** (enlace): texto o imagen que lleva a otra página.
- **Página de inicio**: la que se abre al arrancar el navegador.
- **Descarga** (bajar archivos) y **subida** (enviar archivos).

## 17. Navegadores: Microsoft Edge, Google Chrome y Mozilla Firefox

### 17.1. Qué es un navegador
Un **navegador web** es el programa que **muestra las páginas web**: pide la página al servidor (HTTP/HTTPS) y la presenta en pantalla.

| Navegador | Empresa | Rasgos |
|---|---|---|
| **Microsoft Edge** | Microsoft | **Viene con Windows 11**. Basado en Chromium (el mismo motor que Chrome). Sustituye a Internet Explorer; tiene **modo Internet Explorer** para webs antiguas de la Administración (no verificado). |
| **Google Chrome** | Google | El más usado. Se sincroniza con la cuenta de Google. |
| **Mozilla Firefox** | Fundación Mozilla | **Software libre**, centrado en la privacidad. |
| Safari / Opera | Apple / Opera | Safari en Mac e iPhone. |

**No son navegadores**: Windows (sistema operativo), Outlook (correo), Google (buscador/empresa) [PO, 2 veces].

### 17.2. Funciones comunes
- **Barra de direcciones**: escribir la URL **o** una búsqueda (se usa el buscador predeterminado).
- **Pestañas**: varias páginas en la misma ventana.
- **Favoritos** (Edge) o **marcadores** (Chrome y Firefox): guardar direcciones para volver. **Barra de favoritos/marcadores** bajo la barra de direcciones.
- **Historial**: lista de páginas visitadas, por fecha. Se puede **borrar**.
- **Descargas**: lista de archivos bajados y su carpeta.
- **Navegación privada**: no guarda historial, cookies ni datos de formularios **en el equipo** al cerrar. Se llama **InPrivate** en Edge, **incógnito** en Chrome y **ventana privada** en Firefox. **No te hace anónimo** ante la web ni ante tu empresa.
- **Borrar datos de navegación**: historial, cookies, caché, contraseñas.
- **Imprimir**, **buscar en la página**, **zoom**, **pantalla completa**.
- **Extensiones** o complementos: pequeños programas añadidos (bloqueador de anuncios, firma electrónica).
- **Gestor de contraseñas** y **autorrelleno**.
- **Sincronización** con la cuenta (Microsoft, Google, Firefox) para tener favoritos e historial en varios equipos.

### 17.3. Atajos de teclado (iguales o casi en los tres)
| Atajo | Acción |
|---|---|
| **Ctrl + T** | Nueva **pestaña** |
| **Ctrl + W** (o Ctrl + F4) | **Cerrar** la pestaña |
| **Ctrl + Mayús + T** | **Reabrir** la última pestaña cerrada |
| **Ctrl + N** | Nueva **ventana** |
| **Ctrl + Mayús + N** | Ventana **InPrivate / incógnito** (Edge y Chrome); en Firefox, **Ctrl + Mayús + P** |
| **Ctrl + Tab** / **Ctrl + Mayús + Tab** | Pestaña siguiente / anterior |
| **Ctrl + D** | Guardar la página en **favoritos / marcadores** |
| **Ctrl + Mayús + B** | Mostrar u ocultar la barra de favoritos/marcadores |
| **Ctrl + H** | **Historial** |
| **Ctrl + J** | **Descargas** |
| **Ctrl + Mayús + Supr** | **Borrar datos de navegación** |
| **F5** o **Ctrl + R** | **Recargar** la página |
| **Ctrl + F** | **Buscar** texto en la página |
| **Ctrl + L**, **Alt + D** o **F6** | Ir a la **barra de direcciones** |
| **Alt + flecha izquierda / derecha** | **Atrás / Adelante** |
| **Alt + Inicio** | Página de inicio |
| **Ctrl + P** | Imprimir |
| **Ctrl + +** / **Ctrl + −** / **Ctrl + 0** | Acercar / alejar / zoom normal |
| **F11** | Pantalla completa |

(Tabla no verificada en esta sesión en las páginas de ayuda de cada navegador; son los atajos estándar de los tres.)

### 17.4. Menús principales
| | Microsoft Edge | Google Chrome | Mozilla Firefox |
|---|---|---|---|
| Botón del menú | **"..." Configuración y más** (arriba a la derecha) | **⋮ (tres puntos verticales)** "Personaliza y controla Google Chrome" | **≡ (tres rayas)** "Abrir menú de aplicación" |
| Guardar páginas | **Favoritos** (icono de estrella; **Ctrl + Mayús + O** abre el panel, no verificado) | **Marcadores** y lista de lectura | **Marcadores**; la **Biblioteca** reúne marcadores, historial y descargas |
| Opciones | **Configuración**: Perfiles, Privacidad, búsqueda y servicios, Apariencia, Inicio, Descargas, Navegador predeterminado... | **Configuración**: Tú y Google, Autocompletar, Privacidad y seguridad, Buscador, Navegador predeterminado, Al abrir... | **Ajustes**: General, Inicio, Buscar, Privacidad y seguridad, Sincronizar |
| Funciones propias | **Colecciones**, **lector inmersivo**, **Copilot**, modo IE, pestañas verticales | Integración con la cuenta de Google, traductor | Protección contra rastreo mejorada, contenedores |

(Rótulos de menús no verificados en esta sesión: cambian con cada actualización.)

> **Trampa típica:** "favoritos" es el nombre en **Edge** (y en el antiguo Internet Explorer); Chrome y Firefox los llaman **marcadores**. En los tres se guardan con **Ctrl + D**.

## 18. Correo electrónico: conceptos y funcionamiento. Outlook

### 18.1. Cómo funciona
El correo electrónico envía mensajes entre **buzones** a través de **servidores de correo**:
1. Escribes el mensaje en tu **cliente** (Outlook) o en el **webmail** (en el navegador).
2. Tu programa lo entrega a tu servidor con **SMTP**, y este lo envía al servidor del destinatario (también por SMTP) [PO].
3. El destinatario lo **recibe** con **POP3** (lo descarga) o **IMAP** (lo deja en el servidor y sincroniza), o con Exchange en las organizaciones.

**Dirección de correo**: `usuario@dominio` → `ana.garcia@saludcastillayleon.es`. El **@** ("arroba") separa el nombre del buzón del dominio. No lleva espacios ni tildes.

### 18.2. Partes de un mensaje
| Campo | Para qué |
|---|---|
| **De** | Remitente. |
| **Para** | Destinatarios principales. Varias direcciones se separan con **punto y coma (;)** [PO]. |
| **CC** (con copia) | Copia a otras personas, y **todos ven** a quién se ha enviado [PO]. |
| **CCO** (con copia oculta) | Copia **sin que los demás destinatarios lo vean** [PO, 4 veces]. Para enviar a varias personas sin que se conozcan entre sí: todas en **CCO**, dejando Para y CC vacíos [PO]. |
| **Asunto** | Tema del mensaje: breve y descriptivo. |
| **Cuerpo** | El texto. |
| **Adjuntos** | Archivos que se envían (clip). |
| **Firma** | Datos del remitente al final (nombre, puesto, teléfono). |

En Outlook, si no ves el campo CCO: en la ventana del mensaje, ficha **Opciones > Mostrar campos > CCO** (no verificado), o pulsar el botón **CC/CCO**.

**Acciones con un mensaje recibido**:
- **Responder**: solo al remitente. **No** incluye los adjuntos.
- **Responder a todos**: al remitente y a todos los del Para y CC (nunca a los de CCO).
- **Reenviar**: a otra persona, **con** los adjuntos.

> **Trampa típica:** **CC** = todos lo ven; **CCO** = nadie más lo ve. Si pones a 40 pacientes en "Para", todos ven las direcciones de los demás: es un fallo de **protección de datos**. Se usa **CCO**.

### 18.3. Normas de uso ("netiqueta")
Reglas básicas del correo y los mensajes de texto profesionales [PO]:
- **Asunto descriptivo** y orientado a la acción ("Solicitud de cita - Revisión de expediente 25/2026").
- Contenido **breve y organizado**: un tema por mensaje, párrafos cortos. "Cuanto más extenso, mejor" es **falso**; "no hace falta organizar el contenido" es **falso** [PO].
- No escribir todo en **MAYÚSCULAS** (equivale a gritar).
- Revisar antes de enviar: destinatarios, adjuntos, ortografía.
- Usar **Responder a todos** solo cuando todos deben enterarse.
- No reenviar cadenas ni abrir adjuntos sospechosos (phishing, sección 4).

### 18.4. Límites y seguridad
- Los servidores limitan el **tamaño de los adjuntos**. En una cuenta personal de **Gmail** el límite es **25 MB** por mensaje; si se supera, Gmail ofrece enviar un enlace de Google Drive (dato de la ayuda de Google; no verificado en esta sesión; la pregunta oficial JCyL Administrativo 2026 no tiene plantilla en el banco). En Outlook.com, 20 MB (no verificado).
- **Spam** (correo basura): Outlook lo manda a **Correo no deseado**.
- **Phishing**: correos que imitan a un banco o a la Administración para robar datos.
- Correo **cifrado** y **firmado** con certificado digital (S/MIME).

### 18.5. Microsoft Outlook
Outlook es el **cliente de correo** de Microsoft 365, con **Correo, Calendario, Contactos (Personas), Tareas y Notas**. En 2024-2025 Microsoft está pasando del **Outlook clásico** al **nuevo Outlook**, más parecido al de la web (no verificado el calendario de la transición). Los exámenes preguntan casi siempre por las rutas del Outlook clásico (2013 / 365).

| Quiero... | Cómo (Outlook clásico) |
|---|---|
| Que los correos de un **remitente** o con una **palabra en el asunto** ("viajes") vayan solos a una carpeta | **Reglas**: ficha **Inicio > Mover > Reglas** > Crear regla [PO, 3 veces] |
| **Programar** el envío (que salga más tarde) | En el mensaje: ficha **Opciones > Retrasar entrega** > **No entregar antes de** [PO] |
| **Respuestas automáticas** de ausencia (fuera de la oficina) | **Archivo > Respuestas automáticas** (no verificado; la plantilla oficial JCyL Administrativo 2026 no está en el banco) |
| Crear una **firma** | Archivo > Opciones > Correo > **Firmas** (no verificado) |
| Pedir **confirmación de entrega o de lectura** | Mensaje > Opciones > Seguimiento > **Solicitar una confirmación de entrega / de lectura** (no verificado) |
| Marcar un mensaje como importante | **Importancia alta** (signo de exclamación) |
| Convocar una **reunión** | **Calendario** > **Nueva reunión** [PO]; se invita a los asistentes, que **aceptan, rechazan o proponen nueva hora**. El **Asistente para programación** muestra cuándo están libres. |
| Gestionar **contactos** | **Personas / Contactos**: ver, crear y editar **contactos y listas (grupos) de contactos**, y enviar correos a esas listas [PO]. También se puede añadir como contacto al remitente de un mensaje. |
| Tareas pendientes | **Tareas** (y To Do) |

- Los datos de Outlook en el PC pueden guardarse en archivos **.pst** (carpetas personales) u **.ost** (copia sin conexión) (no verificado).
- Carpetas por defecto: **Bandeja de entrada, Borradores, Elementos enviados, Elementos eliminados, Correo no deseado, Bandeja de salida, Archivo**.

> **Trampa típica:** las reuniones se fijan en el **Calendario**, no en "Tareas", ni en "Diario", ni en una supuesta herramienta "Reuniones" [PO]. Y las reglas sí pueden mover correos por **palabras del asunto**, no solo por remitente [PO].

## Para recordar

1. **Windows + L** bloquea el equipo (la pregunta más repetida); **Windows + E** abre el Explorador; **Alt + F4** cierra la ventana; **Alt + Tab** cambia de ventana.
2. Borrar sin pasar por la Papelera: **Mayús + Supr**. Cambiar nombre: **F2**. Seleccionar archivos sueltos: **Ctrl + clic**.
3. **Hardware** = lo físico; **software** = los programas. La **BIOS** y los **drivers** son software. **1 byte = 8 bits**; escala K-M-G-T-P-E-Z-Y de 1.024 en 1.024.
4. **Ransomware** cifra y pide rescate; **phishing** es un engaño para robar datos; **freeware** no es una amenaza.
5. Word: **Marca de agua** en **Diseño**; **Columnas** y **Saltos** en **Disposición** (antes Diseño de página); **Letra capital**, **SmartArt**, **Salto de página** y **Número de página** en **Insertar**; **Nota al pie** en **Referencias**; **Contar palabras** en **Revisar**.
6. **Ctrl + Z** deshace y **Ctrl + Y** rehace; **Mayús + F3** cambia mayúsculas/minúsculas; **Ctrl + B** abre el panel de navegación para buscar.
7. **Marcar como final** = solo lectura sin contraseña; **Cifrar con contraseña** = pide clave para abrir. Macros: **Centro de confianza**. Nombre de usuario: **Opciones > General**.
8. Excel: la **celda** es la intersección de fila y columna; el libro es **.xlsx** (con macros **.xlsm**); **Alt + Intro** = nueva línea en la celda.
9. Fórmulas: empiezan por **=**, argumentos separados por **;**, texto entre **comillas dobles**; **$F$21** es absoluta (F4 alterna).
10. **PROMEDIO** (no "MEDIA"); **CONTAR** cuenta números; **CONTAR.SI**/**SUMAR.SI** una condición; **SUMAR.SI.CONJUNTO** empieza por el rango a sumar; **BUSCARV** busca en la primera columna (FALSO = exacta).
11. Errores: **#¡VALOR!** tipo de argumento no válido; **#¡DIV/0!** división entre cero; **#N/A** no encuentra; **#¿NOMBRE?** texto no reconocido; **#¡REF!** referencia borrada.
12. **Subtotales**: primero **ordenar**, luego Datos > Esquema > Subtotal. **Validación de datos** en **Datos**; **Proteger hoja/libro** en **Revisar**; **Inmovilizar** y **Macros** en **Vista**.
13. **Imprimir títulos > Repetir filas en extremo superior: $1:$1** para repetir la fila de títulos en cada página; **Insertar salto de página** para separar tabla y gráfico.
14. Tabla dinámica: **Insertar > Tabla dinámica**; áreas **Filtros, Columnas, Filas, Valores**; **campo calculado** en Analizar > Cálculos; se **actualiza** a mano.
15. Red y correo: **IP** identifica al equipo; **DNS** traduce nombres; **DHCP** asigna IP; **HTTPS** cifra; **FTP** transfiere archivos; **SMTP** envía; **CC** visible, **CCO** oculto; reuniones en el **Calendario**; reglas en **Inicio > Reglas**.
