## 1. Magnitudes básicas

| Magnitud | Qué es | Unidad | Aparato | Conexión |
|---|---|---|---|---|
| **Tensión** (ddp) | Diferencia de electrones entre dos cuerpos | **Voltio** (V) | Voltímetro | En **paralelo** |
| **Intensidad** | Cantidad de cargas que pasan en un tiempo | **Amperio** (A) | Amperímetro | En **serie** |
| **Resistencia** | Dificultad al paso de la corriente | **Ohmio** (Ω) | Óhmetro | En **paralelo** |
| **Potencia** | Energía por unidad de tiempo | **Vatio** (W) | | |

**Fórmulas:**

- Intensidad: **I = Q / t**
- Ley de Ohm: **I = V / R**. Más tensión, más intensidad. Más resistencia, menos intensidad.
- Potencia: **P = V × I**
- **Ley de Joule:** el paso de la corriente produce **calor**. Es causa habitual de incendios.

**Ejemplo:** 230 V con una resistencia de 23 Ω dan 10 A. La potencia es de 2.300 W.

## 2. Serie y paralelo

| | Serie | Paralelo |
|---|---|---|
| Caminos | Uno solo | Varios |
| Intensidad | **La misma** en todos | Distinta en cada uno |
| Tensión | **Se reparte** (es la suma) | **La misma** en todos |
| Si falla un elemento | **Se corta todo** | El resto sigue |

## 3. Corriente continua y alterna

| | Continua (CC) | Alterna (CA) |
|---|---|---|
| Valor | Siempre igual, positivo y negativo | Cambia y pasa por cero |
| Dónde | Pilas, batería de coche (12 V), **metro y AVE** | Casas e industria |
| Conductores | Positivo **rojo**, negativo negro | **Fase** y **neutro** |

En España la alterna es de **50 Hz**. **Monofásica:** una fase y neutro. **Trifásica:** tres fases, con neutro o sin él.

En el metro y el AVE la **catenaria** es el positivo y los **raíles**, el negativo.

## 4. Del generador a tu casa

Para el bombero, **alta tensión** es todo lo que pase de **1.000 V en alterna**. Cayó en 2026.

| Tramo | Tensión |
|---|---|
| Centrales: producen | **10 a 20 kV** |
| Transformador elevador | sube a **220 a 400 kV** |
| Líneas de **1.ª categoría** | **132 a 400 kV** |
| Subestación: líneas de 2.ª categoría | **66 o 45 kV** |
| Subestación de reparto: líneas de 3.ª categoría | **10 a 30 kV** ("media tensión") |
| Centro de transformación | **400 V** entre fases y **230 V** entre fase y neutro |

**Partes de una línea:**

- **Conductores:** aluminio con alma de **acero**. Van **desnudos**, sin aislamiento, y **sin neutro**.
- **Aisladores:** de vidrio. Los de porcelana están en desuso.
- **Apoyos:** metálicos, de hormigón o de madera (en desuso).

> **Trampa típica:** contar aisladores ya **no es fiable**. La regla era unos 10 kV por aislador, pero los sintéticos no la siguen. En exámenes antiguos dieron 6 o 7 aisladores para 66 kV y 16 para 220 kV.

## 5. Centro de transformación (CT)

Entran **tres fases** en media tensión y salen **tres fases y neutro** en baja. El **neutro nace aquí** y va unido a tierra: 0 V.

**Alimentación:**

| Tipo | Si cortas una línea |
|---|---|
| **Radial o antena** | El centro queda sin corriente |
| **De paso o mallada** | **No** garantiza el corte |

**Partes:**

- **Celda de línea:** **nunca** la maniobramos. Es de la compañía.
- **Celda de protección:** tiene los **fusibles** del transformador. Sí se puede maniobrar.
- **Celda del transformador:** detrás de una barrera física.
- **Cuadro de baja:** de aquí sale la corriente a los usuarios.

Las celdas modernas llevan gas **SF₆** (hexafluoruro de azufre), que absorbe el arco. Si el **manómetro no está en verde, no se corta**.

**Refrigeración del transformador:**

| Tipo | Dato |
|---|---|
| Seco | Aire o resina epoxi |
| **Aceite mineral** | Se inflama desde **140 °C** |
| **Aceite de silicona** | Se inflama por encima de **300 °C** |

> **Trampa típica:** 140 y 300 grados cayeron **los dos** en 2026.

**CT aéreo:** primero el **interruptor**, luego el **seccionador**. Un seccionador nunca se abre con carga, porque salta un arco. Si hay dudas, no se toca y se llama a la compañía.

**Identificación:** cada centro tiene un número único en una placa. La torre tiene una matrícula, y su letra indica la **provincia**.

## 6. Baja tensión: hasta el edificio

El orden es siempre el mismo:

1. **Red de distribución**
2. **Acometida**
3. **CGP** (caja general de protección)
4. **LGA** (línea general de alimentación)
5. **Contadores**
6. **Derivación individual** y cuadro de la vivienda

| Línea | Cómo se reconoce |
|---|---|
| Aérea **desnuda** | Cables separados. El de **abajo** es el **neutro** |
| Aérea en **haz trenzado** | Cuatro cables aislados. El neutro es **más grueso** y sostiene el peso |
| Subterránea | Enterrada |

> **Peligro real:** si se corta el neutro del haz trenzado, puede caer todo el tendido.

**CGP:** tres fusibles, uno por fase. El neutro **no lleva**. Hasta la CGP la red es de la **compañía**. La CGP y la LGA son de la **comunidad** o de la industria. Desde los contadores, de cada particular.

> **Trampa típica:** "el principio de la propiedad de las instalaciones de los clientes" es la **CGP**. Ha caído dos veces.

El temario usa 380/220 V en unos sitios y 400/230 V en otros. La tensión normalizada que da es **400/230 V**.

## 7. Contadores

- **Interruptor de corte en carga:** corta toda la centralización.
- **Embarrado:** cuatro barras metálicas. De ahí sale un **fusible** para la fase de cada abonado.
- **Contador:** entre **0,50 y 1,80 metros** de altura. Precintado.
- El **cuarto de contadores** no se comparte con gas, agua ni calderas. Dentro de casa, nunca en el baño.

## 8. Cuadro de la vivienda

| Elemento | Para qué |
|---|---|
| **ICP** | Limita el consumo contratado. Es de la **compañía**. Está desapareciendo |
| **IGA** | Corta todo por sobreintensidad o cortocircuito. También a mano |
| **DPS** | Protege de **sobretensiones**, como un rayo |
| **IDF** (diferencial) | Protege a las **personas**. Salta si hay fuga. En viviendas, **30 mA** |
| **PIA** | Protege cada **circuito** |
| **Toma de tierra** | Cable **verde y amarillo** hasta una pica |

**Amperios de cada PIA:** alumbrado **10**, enchufes **16**, lavadora y lavavajillas **20**, cocina y horno **25**.

> **Trampa típica:** el **diferencial** protege a las personas. El **PIA** protege la línea.

## 9. Farolas y semáforos

| | Alumbrado público | Semáforos |
|---|---|---|
| Tensión | Tres fases y neutro; cada farola, fase y neutro | 220 V |
| Elementos | Columnas, luminarias, líneas, armario y CGP | Columnas, cabeza, acometida, **regulador** y **SAI** |

- Las farolas **alternan las fases**: si falla una, no se apaga todo.
- Todo lo metálico lleva **fusible en la fase** y **toma de tierra**.

> **Trampa típica:** el **SAI** es de los semáforos, no de las farolas. Cayó en 2026. Un semáforo puede tener corriente aunque cortes la acometida.

## 10. Datos de exámenes antiguos

No están en el temario de 2026, pero ya cayeron:

- **Primera regla de oro:** **abrir con corte visible** todas las fuentes de tensión.
- Entre 9 y 16 mA está la máxima intensidad a la que una persona puede **soltar** el conductor.
- Líneas desnudas de 45 kV: distancia mínima de **1,40 m**.
- Los apoyos de madera y hormigón no se usaban por encima de **66 kV**.

## Para recordar

- Alta tensión para nosotros: más de 1.000 V en alterna.
- Aceite mineral 140, silicona 300.
- El neutro nace en el centro de transformación.
- CGP: fusibles en las fases, nunca en el neutro.
- Diferencial, personas; PIA, circuito.
- Interruptor primero, seccionador después.
