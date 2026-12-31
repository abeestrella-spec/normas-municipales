## 1. El ordenador por dentro

La palabra **informática** une "información" y "automática" y nació en Francia (*informatique*). El **ENIAC**, de la década de 1940, es para el temario el primer ordenador electrónico programable.

Un sistema tiene dos partes. El **hardware** es lo físico. El **software** es la parte lógica: programas y datos. En 2018 preguntaron por él llamándolo "componente lógico".

| Pieza | Qué hace |
|---|---|
| CPU (procesador) | Ejecuta las instrucciones y procesa los datos. Es "el cerebro" |
| RAM | Guarda lo que se está usando. **Volátil**: se borra al apagar |
| HDD o SSD | Almacenamiento permanente |
| Placa base | Circuito principal que conecta todo mediante buses |
| GPU | Procesa gráficos. Su memoria propia es la VRAM |
| Periféricos | Teclado, ratón, monitor, impresora |

**La CPU tiene tres partes:**

- **Unidad de control:** coordina las operaciones.
- **Unidad aritmético lógica:** hace sumas, restas, multiplicaciones y divisiones, y operaciones lógicas AND, OR y NOT.
- **Registros:** memorias muy pequeñas y muy rápidas dentro de la CPU.

**Tipos de RAM:**

- **DRAM:** la más común. Necesita un refresco periódico.
- **SRAM:** más rápida y más cara. Se usa como caché.

**En la placa base** están el **chipset**, que gestiona la comunicación entre CPU, memoria, buses y periféricos; los **slots de expansión**, y los **conectores** (USB, HDMI, DisplayPort, Ethernet).

El ciclo de trabajo tiene cuatro fases: **entrada, procesamiento, almacenamiento y salida**.

**Clases de ordenadores:** de propósito general, personales (PC), servidores, supercomputadores y dispositivos móviles.

> **Trampa típica:** la RAM no guarda nada al apagar. Si una opción dice que es "almacenamiento permanente", es falsa. Cayó en 2025.

## 2. Programas y sistemas operativos

| Tipo de software | Qué incluye |
|---|---|
| De sistema | Sistemas operativos y controladores de dispositivo |
| De aplicación | Procesadores de texto, hojas de cálculo, navegadores, diseño |

**Ciclo de desarrollo del software**, en este orden:

1. Análisis de requisitos.
2. Diseño.
3. Implementación.
4. Pruebas.
5. Despliegue.
6. Mantenimiento.

El **software libre y de código abierto** (FOSS) se puede usar, estudiar, modificar y distribuir libremente según su licencia.

El **sistema operativo** es el intermediario entre el hardware y el usuario. Gestiona recursos, interfaz, procesos, memoria, almacenamiento y archivos.

| Dónde | Ejemplos |
|---|---|
| Escritorio | Windows, macOS, Ubuntu (basado en el núcleo Linux) |
| Móvil | Android (Google), iOS y iPadOS (Apple) |
| Servidor | Windows Server, distribuciones de Linux |

> **Trampa típica:** el controlador de dispositivo es software **de sistema**, no de aplicación. Y el despliegue va **después** de las pruebas.

## 3. Dónde se guardan los datos

| Nivel | Qué es | Ejemplos |
|---|---|---|
| Primario | Rápido y temporal | RAM y caché |
| Secundario | Persistente, de uso diario | HDD, SSD, SSD M.2 |
| Terciario | Masivo, para copias y largo plazo | Cintas magnéticas y nube |

**HDD:** discos magnéticos que giran, con cabezales y motor. Más lento, más capacidad por menos dinero.

**SSD:** memoria flash, sin partes móviles. Más rápido y resiste mejor los golpes. El **M.2** se conecta directamente a la placa base.

**Óptico:** CD, DVD y Blu-ray, con láser. **Flash:** USB y tarjetas de memoria. **Holográfico:** en volumen, aún experimental.

> **Trampa típica:** la nube está en el almacenamiento **terciario** del temario, junto a las cintas. No en el secundario.

## 4. Redes

**Por extensión:**

- **LAN:** área local. Una casa, una oficina, un campus.
- **MAN:** área metropolitana. Una ciudad.
- **WAN:** área amplia. Países o continentes.

**Por topología:**

- **Estrella:** todos conectados a un nodo central.
- **Bus:** todos en un único cable central.
- **Anillo:** cada uno con sus dos vecinos, en bucle cerrado y en una dirección.
- **Malla:** todos con todos. Da rutas alternativas y redundancia.

| Aparato | Función |
|---|---|
| Router | Conecta redes **diferentes** y dirige el tráfico |
| Switch | Conecta nodos **dentro** de una misma red local |
| Gateway | Punto de entrada a otra red |

| Protocolo | Para qué |
|---|---|
| TCP/IP | Base de Internet. TCP asegura la entrega; IP, la dirección y el camino |
| HTTP y HTTPS | Páginas web. HTTPS añade cifrado SSL/TLS |
| FTP | Subir y descargar archivos |
| DNS | Traduce nombres de dominio en direcciones IP |

**Internet** es la red global. La **intranet** es privada, de una organización. La **extranet** abre parte de la intranet a socios, proveedores o clientes.

> **Trampa típica:** router entre redes distintas, switch dentro de la misma red. El examen los cambia de sitio.

## 5. Internet

| Año | Hecho |
|---|---|
| 1969 | ARPANET, del Departamento de Defensa de Estados Unidos |
| 1971 | Ray Tomlinson crea el primer correo en red y usa la @ |
| 1989 | Tim Berners-Lee desarrolla la World Wide Web |
| 1998 | Se crea ICANN, que gestiona dominios y direcciones IP |

Es una red **descentralizada y distribuida**, con arquitectura **cliente-servidor**. Tus proveedores de acceso son los **ISP**. Los **backbones** son las redes de alta capacidad que unen a los ISP entre sí.

> **Ojo con el temario:** dice que ARPANET fue la primera red en implementar TCP/IP. Es cierto, pero no en 1969: lo adoptó en 1983. Si te preguntan por el protocolo, responde TCP/IP.

> **Trampa típica:** Internet no es lo mismo que la Web. La Web es un servicio que funciona sobre Internet.

## 6. Correo electrónico

| Protocolo | Qué hace |
|---|---|
| SMTP | **Envía** el correo, y lo pasa entre servidores |
| POP3 | **Descarga** el correo al dispositivo y suele borrarlo del servidor |
| IMAP | Gestiona el correo **en el servidor** y sincroniza varios dispositivos |

**Partes de un mensaje:** dirección (usuario@dominio), encabezado (remitente, destinatario, fecha y hora, asunto), cuerpo y archivos adjuntos.

**Programas y servicios:** Outlook, Thunderbird, Apple Mail, Gmail, Yahoo Mail y Outlook.com.

**Amenazas:** spam (correo no solicitado), phishing (engaño para sacarte datos) y malware en adjuntos o enlaces.

**Defensas:** autenticación de dos factores, cifrado SSL/TLS, filtros de spam y formación.

> **Trampa típica:** en 2025 pidieron qué opción **no** era un protocolo y la respuesta era "TTHP", unas siglas desordenadas. Lee letra a letra.

## 7. Seguridad informática

La tríada **CIA**:

- **Confidencialidad:** solo acceden las personas autorizadas. Se logra con cifrado y control de acceso.
- **Integridad:** la información es exacta y nadie la ha alterado. Se logra con firmas digitales y hash.
- **Disponibilidad:** sistemas y datos accesibles cuando hacen falta. Se protege frente a ataques DoS.

A veces se añade la **irrefutabilidad** o no repudio: no se puede negar la autoría. No está en la tríada del temario, pero cayó en 2018.

| Amenaza | Cómo reconocerla |
|---|---|
| Virus | Se adjunta a archivos legítimos |
| Gusano | Se replica **solo** y se propaga por la red |
| Troyano | Se **disfraza** de programa legítimo; puede abrir una puerta trasera |
| Ransomware | **Cifra** los archivos y pide un rescate |
| Phishing | Ingeniería social para que reveles datos |
| DoS y DDoS | Satura el servicio. DDoS, desde **múltiples** sistemas |

**Protección:** contraseñas largas y distintas, gestor de contraseñas, dos factores, actualizaciones, antivirus, cifrado en tránsito y en reposo, firewall y copias de seguridad, mejor fuera del sitio principal.

**En la red:** segmentación, **VPN** (conexión cifrada por una red pública), **IDS** (detecta intrusiones) e **IPS** (las previene).

> **Trampa típica:** troyano y gusano. El troyano engaña con su aspecto; el gusano viaja solo. Las puertas traseras son del troyano (2025).

## 8. Ofimática y bases de datos

| Herramienta | Microsoft | Google | LibreOffice |
|---|---|---|---|
| Textos | Word | Docs | Writer |
| Cálculo | Excel | Sheets | Calc |
| Presentaciones | PowerPoint | Slides | Impress |

**Gestores de bases de datos del temario:** Microsoft Access, MySQL y PostgreSQL. Los dos últimos son relacionales y de código abierto. El lenguaje de consulta es **SQL**.

**Colaboración:** Microsoft Teams y Google Meet.

En una base de datos, la **integridad de los datos** impide que se guarden datos erróneos. Una de sus reglas es la de **datos requeridos**: una columna que no admite valores nulos. Las dos cayeron en 2018.

### Repaso práctico

Estas funciones no vienen en el tema oficial, pero ayudan si tienes que usar los programas.

| Programa | Lo que conviene saber hacer sin pensar |
|---|---|
| Word | Estilos, tablas, encabezado y pie, saltos de página, buscar y reemplazar |
| Excel | SUMA, PROMEDIO, CONTAR.SI, SI, BUSCARV; ordenar y filtrar; fijar celdas con $ |
| Access | Tabla, clave principal, relación, consulta, formulario e informe |

Un ejemplo de sala en Excel: `=CONTAR.SI(B2:B50;"Incendio")` cuenta cuántos avisos de la columna B son de incendio.

> **Trampa típica:** "DatabaseHQL" suena bien y no es un gestor del temario. Era la respuesta correcta en 2025, porque pedían el que **no** lo era.

## 9. Averías y mantenimiento

**Preventivo:** antes del fallo. Limpieza con aire comprimido, revisar conexiones, actualizar sistema, programas y controladores, copias y monitoreo.

**Correctivo:** después del fallo. Diagnóstico, cambio de piezas, reinstalar, restaurar el sistema a un punto anterior o recuperar datos.

**Copias de seguridad:**

- **Completa:** todos los datos importantes.
- **Incremental:** solo lo que ha cambiado.
- **En la nube:** fuera del sitio.

| Problema | Primeros pasos |
|---|---|
| No arranca | Alimentación, BIOS/UEFI, reparar el sistema (Modo Seguro) |
| Sin red | Cables, router y módem, dirección IP, máscara y puerta de enlace |
| Va lento | Borrar temporales, ver qué consume recursos, más RAM o un SSD |

**Método:** identificar el problema, formular hipótesis y probarlas, aplicar la solución y **documentar**.

> **Trampa típica:** la desfragmentación es solo para discos HDD. En un SSD no hace falta.

## 10. Hacia dónde va

- **Nube:** **IaaS** da infraestructura, **PaaS** da plataforma para desarrollar y **SaaS** da la aplicación ya hecha.
- **IoT:** objetos conectados a Internet, con sensores y actuadores.
- **Inteligencia artificial:** lenguaje natural, visión por computadora y recomendaciones.
- **Computación cuántica:** usa **qubits**, que pueden representar varios estados a la vez. Shor factoriza números; Grover busca en bases de datos.
- **APT:** ataques sofisticados y prolongados contra una organización concreta.

**Retos:** privacidad, algoritmos transparentes, consumo de energía y brecha digital.

## Para recordar

- RAM: volátil. DRAM se refresca; SRAM es más rápida y cara.
- Primario, RAM y caché. Secundario, HDD y SSD. Terciario, cintas y nube.
- Software: análisis, diseño, implementación, pruebas, despliegue y mantenimiento.
- SMTP envía. POP3 descarga. IMAP sincroniza.
- Router entre redes. Switch dentro de la red.
- CIA: confidencialidad, integridad y disponibilidad.
- Troyano se disfraza, gusano se replica solo, ransomware cifra.
- Access, MySQL y PostgreSQL son los gestores del tema.
