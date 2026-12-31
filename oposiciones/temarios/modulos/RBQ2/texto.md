## 1. Las clases del ADR

El **ADR** es el acuerdo europeo sobre transporte de mercancías peligrosas **por carretera**.

| Clase | Qué es | Ejemplo |
|---|---|---|
| **1** | Explosivos | Munición |
| **2** | Gases | Butano, cloro |
| **3** | Líquidos inflamables | Gasolina |
| **4.1** | Sólidos inflamables, autorreactivos, los que polimerizan | Polvo de aluminio |
| **4.2** | Inflamación **espontánea** | Fósforo blanco |
| **4.3** | Con **agua** desprenden gases inflamables | Carburo cálcico (da acetileno) |
| **5.1** | **Comburentes** | Nitratos, cloratos |
| **5.2** | **Peróxidos orgánicos** | Peróxido de butilo |
| **6.1** | Tóxicos | Cianuros, insecticidas |
| **6.2** | **Infecciosos** | Desechos clínicos |
| **7** | Radiactivos | |
| **8** | Corrosivos | Ácido sulfúrico |
| **9** | Peligros diversos | Amianto, pilas de litio |

> **Truco para el 4:** 4.1 necesita una **llama** o un roce. 4.2 arde con el **aire**. 4.3, con el **agua**.

## 2. Clase 1: divisiones de los explosivos

| División | Riesgo |
|---|---|
| **1.1** | Explosión **en masa** |
| **1.2** | **Proyección**, sin explosión en masa |
| **1.3** | **Incendio**, con ligera onda o proyección |
| **1.4** | **Pequeño** riesgo, limitado al bulto |
| **1.5** | Muy **poco** sensibles, pero con explosión **en masa** |
| **1.6** | **Extremadamente** poco sensibles, sin explosión en masa |

El código se forma con la división y la **letra** del grupo de compatibilidad.

> **Trampa típica:** la **1.5** sí tiene riesgo de explosión **en masa**, aunque sea poco sensible. Cayó en 2023. La 1.2 cayó en 2026.

Los **detonadores** viajan separados del resto de explosivos.

## 3. Clase 2: gases

Es gas lo que a **50 °C** supera **3 bar** de tensión de vapor, o lo que a **20 °C** está del todo gaseoso.

| Tipo | Clave |
|---|---|
| **Comprimido** | Del todo gaseoso a **−50 °C** |
| **Licuado a alta presión** | Temperatura crítica entre −50 y **+65 °C** |
| **Licuado a baja presión** | Temperatura crítica **superior a +65 °C** |
| **Licuado refrigerado** | Líquido por el **frío** |
| **Disuelto** | En un disolvente |

**Gas inflamable:** arde en mezclas de **13 %** o menos, o tiene un rango de al menos **12 puntos**.

**Gases tóxicos frecuentes:**

| Gas | Dato |
|---|---|
| **Cloro** | Más pesado que el aire. Se huele antes de ser peligroso |
| **Dióxido de azufre** | Muy irritante. Se disuelve en agua y queda corrosivo |
| **Amoniaco** | Muy soluble en agua. Puede explotar con el aire |
| **Fosgeno** | **Adormece el olfato**: dejas de olerlo |

## 4. Clases 3 a 5

- **Clase 3:** punto de inflamación de **60 °C** como máximo.
- **Pirofórica (4.2):** arde en contacto con el aire en **5 minutos**, aunque haya poca cantidad.
- **Calentamiento espontáneo (4.2):** hace falta mucha cantidad y horas o días. Ejemplo: trapos con aceite.
- **Comburente (5.1):** no tiene por qué arder, pero **aviva** el fuego al dar oxígeno.
- **Peróxido orgánico (5.2):** lleva dentro el oxidante y el combustible. Reacciona **consigo mismo**.

> **Trampa típica:** lo **pirofórico** reacciona con el **aire**, no con el agua. Cayó en 2019.

## 5. Clases 6 a 9

**Clase 6.2:** I1 para personas, I2 **solo** animales, **I3 desechos clínicos**, I4 muestras.

**Clase 8, por el tiempo de contacto que destruye la piel:**

| Grado | Contacto |
|---|---|
| **Muy corrosiva** | **3 minutos** o menos |
| **Corrosiva** | De 3 a **60 minutos** |
| **Menos corrosiva** | De más de 60 minutos a **4 horas** |

- **Ácido:** cede un protón, pH de 0 a 7. **Base:** toma un protón, pH de 7 a 14.
- Entre pH 5 y 9 no hay daño.
- Las **bases** son **más peligrosas**: disuelven las proteínas.

**Clase 9:**

| Código | Qué es |
|---|---|
| **M1** | Polvo fino, como el **amianto** |
| **M2** | Pueden formar **dioxinas** (PCB) |
| **M3** | Desprenden **vapores inflamables** (hasta 55 °C) |
| **M4** | **Pilas de litio** |
| **M5** | Aparatos de **salvamento** |
| M6 a M8 | Medio ambiente |
| M9 y M10 | Transportadas **en caliente** |
| M11 | Otras |

## 6. Siete formas de identificar y qué cisterna es

**Los 7 métodos:** lugar y actividad, recipientes, señales y colores, placas y etiquetas, documentos, aparatos de medición y sentidos.

Para trabajar, mejor **sólido** que líquido, y mejor líquido que **gas**.

| Contenido | Pistas de la cisterna |
|---|---|
| **Sólido** | **Tolva** de descarga, conos en el centro, brazo elevador |
| **Líquido** | Escaleras, tubos de carga, **cubetos**, bocas de hombre, fondo plano |
| **Gas** | Circular, lisa, casquete **semiesférico**, sin escaleras |

- **Barras antivuelco:** tóxico o corrosivo.
- **Paredes** interiores: varios productos. **Rompeolas:** un solo producto.

| Gas | Pista |
|---|---|
| **Licuado** | **Parasol** y galga rotativa |
| **Criogénico** | **Armario trasero** |
| **GNL** | **Válvula** de sobrepresión o apagallamas arriba. Ni parasol ni armario |

## 7. El panel naranja

| Dato | Valor |
|---|---|
| Tamaño | **40 × 30 cm**, o **30 × 12 cm** si no cabe |
| Resiste un incendio | **15 minutos** sin soltarse |
| Arriba | **NIP**: número de peligro, de 2 o 3 cifras |
| Abajo | **Número ONU**: 4 cifras, el producto |

Va plegado si la cisterna está vacía y desgasificada.

**Números ONU que se preguntan:**

| ONU | Producto |
|---|---|
| **1202** | Gasoil |
| **1203** | Gasolina |
| **1223** | Queroseno |
| 1090 | Acetona |
| 1789 | Ácido clorhídrico |
| 1830 | Ácido sulfúrico |
| 1005 | Amoniaco anhidro |

## 8. Cómo se lee el NIP

| Cifra | Peligro |
|---|---|
| **2** | Emanación de gas |
| **3** | Líquido o gas inflamable |
| **4** | Sólido inflamable |
| **5** | Comburente |
| **6** | Tóxico o infeccioso |
| **7** | Radiactivo |
| **8** | Corrosivo |
| **9** | Reacción violenta espontánea |

- Un **0** detrás: no hay segundo peligro.
- Cifra **repetida**: peligro **mayor**.
- Una **X** delante: reacciona **violentamente con el agua**.

**Números especiales:**

| NIP | Significado |
|---|---|
| **22** | Gas licuado refrigerado, asfixiante |
| **333** | Líquido **pirofórico** |
| **44** | Sólido inflamable **fundido** |
| **539** | **Peróxido orgánico inflamable** |
| **606** | Materia **infecciosa** |
| **90** | Peligro ambiental y diversos |
| **99** | Diversos en **caliente** |

**Truco para los que llevan agua:**

- Acaban en **23**: **líquido** que con agua da gas inflamable. 323, 623 tóxico, 823 corrosivo.
- Acaban en **42**: lo mismo, pero **sólido**. 642 tóxico, 842 corrosivo.
- También existen 362, 382, 423, 462 y 482.

> **Trampa típica:** **539** y **623** cayeron en 2026. El 539 también en 2019.

El NIP no lo dice todo: el amoniaco lleva **268** y también puede arder.

## 9. Etiquetas de peligro

Son cuadrados apoyados en un vértice.

| Clase | Fondo | Dibujo |
|---|---|---|
| 1 | Naranja | Bomba |
| 2.1 inflamable | **Rojo** | Llama |
| 2.2 no inflamable | **Verde** | Botella |
| 2.3 tóxico | **Blanco** | Calavera |
| 3 | Rojo | Llama |
| 4.1 | **Rayas rojas** y blancas | Llama |
| 4.2 | **Blanco arriba, rojo abajo** | Llama |
| 4.3 | **Azul** | Llama |
| 5.1 | **Amarillo** | Llama sobre círculo |
| 5.2 | **Rojo arriba, amarillo abajo** | Llama |
| 6.1 | Blanco | Calavera |
| 6.2 | Blanco | Tres medias lunas |
| 7 | Blanca, o **amarilla** y blanca (categorías II y III) | Trébol |
| 8 | Blanco arriba, **negro abajo** | Tubos sobre mano y metal |
| 9 | Blanco con rayas negras arriba | 9A: pilas |

**Etiqueta SGA** (en el envase): borde **rojo**. Tiene seis elementos: producto, palabra de advertencia, indicaciones de peligro, indicaciones de precaución, proveedor y pictogramas.

## 10. Dónde van los paneles y las etiquetas

| Vehículo | Panel delante y detrás | Panel en laterales | Etiquetas |
|---|---|---|---|
| **Un producto** | Con números | **Nada** | Detrás y laterales |
| **Varios productos** | **Neutro** (vacío) | Con números de cada uno | Detrás todas; en cada lateral la suya |
| **Vehículo y remolque**, varios | Neutro, también en el remolque | Con números | Igual. El remolque lleva detrás las de **todo** el conjunto |
| **Varios combustibles** | Números del de **menor punto de inflamación** | Nada | Detrás y laterales |
| **Bultos** | Neutro | Nada | **Nada** |

Los combustibles de esa regla son los ONU 1202, 1203, 1223, 1268 y 1863.

**Ejemplo:** gasoil y gasolina juntos. Se pone **1203**, la gasolina.

## 11. Documentos

| Transporte | Documento | Dónde | Responsable |
|---|---|---|---|
| Carretera | **Carta de porte** | **Cabina** | Conductor |
| Tren | Carta de porte | **Máquina** | Maquinista |
| Barco | **Manifiesto** de cargas peligrosas | **Puente** | Capitán |

- **Carta de porte:** obligatoria, sin modelo único. Con bultos es **imprescindible**. Mira la fecha: puede haber cartas de otros días.
- **Instrucciones escritas:** **4 páginas**. La primera dice qué hacer en caso de accidente. Las da el **transportista**.
- **FDS** (ficha de datos de seguridad): está en la **empresa**. No es del ADR, sino del **SGA**. Una por producto.

## 12. Datos de exámenes antiguos

No están en el temario de 2026, pero ya cayeron:

- Ojivas de botellas: CO₂, **gris**; argón, **verde**.
- Tubería con un ácido: **naranja**.

## Para recordar

- 4.1 con llama o roce, 4.2 con aire, 4.3 con agua
- X es agua. Cifra doble es más peligro.
- Arriba el peligro, abajo el producto.
- Un producto: números delante y detrás. Varios: números en los lados.
- Parasol, licuado. Armario, criogénico.
