# Alameda · Estatua viviente

Simón aprobó el diseño y las poses 01 y 07. Simón aprobó también el ciclo completo de la muestra 3 de 5. El aviso técnico del validador se mantiene documentado más abajo.

[Ver ciclo con La Mon](estatua-ciclo.webp) · [Lámina de las diez poses](estatua-lamina.png) · [Hoja para integrar](estatua.png) · [Comparación inicial](estatua-comparacion.png) · [Escena anterior](estatua-hoy.webp) · [01 quieta](estatua-01.png) · [07 saludo](estatua-07.png)

## Decisiones de dibujo

La antorcha queda en la izquierda de la artista, a la derecha de quien juega. La mano derecha sujeta la tablilla mientras espera. Para saludar, la artista aprieta la tablilla contra las costillas con el brazo y alza el antebrazo rígido. En la calle el gesto se entiende por la palma y el codo. La sonrisa apenas se distingue a escala de teléfono.

La cinta beige en la corona, el papel doblado de la llama, los desconchones de pintura en los codos y las zapatillas rojas delatan el disfraz. La cara es inventada.

## Material para integrar más adelante

Solo se importa `estatua.png`, RGBA de 3200 × 2048. Leer de izquierda a derecha y de arriba abajo, cinco por fila. Celdas de 640 × 1024. Ancla (320, 960). Mantener las medidas del cajón, las distancias y la duración del juego. El fondo, los controles, el billete, el cajón y el tarro de las capturas son los actuales. Los objetos y la fachada se trabajan en la fase 4.

| Pasos, fin excluido | Celda | Acción |
|---|---|---|
| Reposo | 01, 02 | Mantener el pestañeo actual. |
| 0–26 | 02 | Cierra los ojos cuando recibe la propina. |
| 26–64 | 03 | Baja la mirada al tarro. |
| 64–82 | 04 | Inicia la venia. |
| 82–128 | 05 | Inclina la cabeza y mantiene la antorcha vertical. |
| 128–146 | 04 | Se incorpora. |
| 146–318 | 06, 07, 08, 09 | Repetir en ese orden cada ocho pasos. Con movimiento reducido mantener la 06. |
| 318–346 | 10 | Se acomoda la corona. Sustituir solo aquí la repetición de 02. |
| 346–372 | 01 | Retoma la postura. |

El WebP de revisión incluye 1,2 s de reposo y 6,2 s de acción sin sonido. Arriba, capturas de la prueba local a 844 × 390 con La Mon y tres rivales. Debajo, arte anterior, propuesta y ampliación. Los fotogramas se tomaron con el escenario fijo, la hoja cargada en memoria y la celda 10 en el tramo indicado. No es una partida publicada ni una prueba de la IA. No cambió el código del juego.

En la prueba funcionó reducir cada celda a 288 × 461 antes del factor de dibujo de 1/2 del juego y anclarla a (144, 432) en esa reducción. Equivale a los desplazamientos (-72, 216) de CUADROS sin recorte adicional. A 320 × 512 el aviso de propina tapa la llama. Con la escala elegida, durante el saludo la mano pasa brevemente por delante del extremo derecho de la señal de Metro. Al ajustar la calle, comprobar en particular las celdas 06 y 08 y dejar un fondo tranquilo ahí. No mover el punto de interacción.

## Control de la hoja

El comando `python3 herramientas/encargo.py revisar` conserva una alerta de repetición entre 01, 02 y 03. La misma hoja aparece en las fases 1 y 4. El detector toma muestras cada 11 filas y 7 columnas y promedia la diferencia de toda la celda. No detecta con suficiente sensibilidad los gestos oculares. No se cambió el validador ni se añadió movimiento corporal para sortearlo.

Comprobación adicional sobre RGBA a resolución completa, sin muestreo. Las 45 parejas de celdas son distintas. 01 y 07 son idénticas a los PNG aprobados. Frente a 01, cada una de 02 y 03 cambia 957 píxeles dentro de x 293–353, y 333–355. El resto coincide exactamente. Las diez celdas tienen 63 px o más de margen, terminan en y = 960 y coinciden desde y = 890 hasta abajo. La alerta sigue pendiente de revisión del equipo integrador.

## Documentación visual

[La Tercera · Paula · Aquí trabajo yo](https://www.latercera.com/paula/aqui-trabajo-danilo-parraguez-estatua-humana-plaza-armas/) cuenta cómo se sostiene una pose ante el público de Plaza de Armas. Interesa el esfuerzo por mantener la cara quieta. La foto del artículo no cargó. Se consultaron por separado estas fotografías de Wikimedia Commons.

| Referencia | Observación |
|---|---|
| [Catedral de Santiago · entorno](https://commons.wikimedia.org/wiki/File:Estatua_viva_junto_a_la_catedral_-pza_Armas_Stgo_-f01.jpg) | La figura ocupa muy poco espacio frente a una fachada monumental. |
| [Plaza de Armas · cuerpo entero](https://commons.wikimedia.org/wiki/File:Estatua_viva_junto_a_la_catedral_-pza_Armas_Stgo_-f02-A.jpg) | Peso entre ambos pies, tela sobre el soporte y recipiente separado. |
| [Plaza de Armas · detalle](https://commons.wikimedia.org/wiki/File:Estatua_viva_junto_a_la_catedral_-pza_Armas_Stgo_-f03-A.jpg) | Pátina irregular en mejilla, manga y pliegues. |
| [Homme statue](https://commons.wikimedia.org/wiki/File:Homme_statue_-_214.jpg) | Ojos naturales dentro del maquillaje y objeto que rompe la monocromía. |
| [Artista de la calle](https://commons.wikimedia.org/wiki/File:Artista_De_La_Calle.jpg) | Distancia al recipiente del suelo y atención del público. |
| [El cartero](https://commons.wikimedia.org/wiki/File:El_Cartero.JPG) | Cómo aislar la silueta de los brazos y el objeto frente a una multitud. |
| [Estatua humana](https://commons.wikimedia.org/wiki/File:Estatua_humana.jpg) | Eje frontal y pies próximos en una base angosta. |
| [Human Statue](https://commons.wikimedia.org/wiki/File:Human_Statue.jpg) | Sombras oscuras de la ceja y la nariz sobre la pintura. |
| [Statue Vivante 19](https://commons.wikimedia.org/wiki/File:Statue_Vivante_19.JPG) | Pliegues agrupados en diagonales hacia el codo. |
| [Stillman](https://commons.wikimedia.org/wiki/File:Stillman_living_statue.jpg) | Público orientado hacia una figura quieta sobre una base pequeña. |

## Micro de Santa Lucía · revisión A01

[Comparación sobre el juego y ficha para integración](MICRO.md). Se revisaron las fotos de la flota para decidir formas, interiores y luces. No se incorporaron fotos, marcas ni rotulación al archivo de juego.

- [Acceso delantero en tres cuartos](https://www.red.cl/wp-content/uploads/2025/12/slide_317.jpg). Entrada amplia, pasamanos de seguridad y vidrio oscuro que envuelve el frente.
- [Flota vista en diagonal](https://www.red.cl/wp-content/uploads/2026/12/slide_457.jpg). Borde rojo, parabrisas alto, limpiaparabrisas y focos bajos.
- [Presentación de buses en Santiago](https://commons.wikimedia.org/wiki/File:Presentacion_buses_Transporte_Tercer_Milenio.jpg). Banda roja, zócalo marfil y proporción del costado. La ubicación de esa fotografía no es la del sprite.
- [Interior junto a la puerta](https://www.red.cl/wp-content/uploads/2021/01/carrusel-1.jpg). Separación de los tubos verticales y líneas de la ventana.
- [Asiento y pasamanos](https://commons.wikimedia.org/wiki/File:Mensaje_en_Transantiago_por_Covid-19.jpg). Respaldo naranja y amarillo de los asideros. El daño, la reja torcida y el fuego son ficción.

## Encargo 7 · De la Alameda a las ramadas

[Comparación en pantalla](../FASE-7.webp) · [Notas para integrar](../ENCARGO-7-FASE-7.md)

Referencias para dibujar y contrastar las proporciones. Los cambios de luz, la emergencia, los daños, los extras y los objetos de la historia son ficción. Hay fotografías de distintas fechas. Las del transporte se usan para comparar el andén y los trenes, sin suponer que todas las tomas de línea son de la misma estación. En los dibujos se omitieron inscripciones, publicidad y marcas. El cielo enlaza con el material de la Alameda del propio juego.

### Casa Central de la Universidad de Chile y Bello

El amarillo ocre se corta con pilastras claras. La planta baja se reconoce por los arcos y la alta por las ventanas rectas. Dos alas rematadas y un reloj al centro. Monumento de bronce sentado sobre piedra clara. [Ficha patrimonial](https://www.monumentos.gob.cl/monumentos/monumentos-historicos/edificio-de-la-casa-central-de-la-universidad-de-chile).

[Foto 1](https://live.staticflickr.com/361/20244966206_1e013f8c81_c.jpg) · [Foto 2](https://live.staticflickr.com/65535/55265087276_fcf344e8bc_n.jpg) · [Foto 3](https://live.staticflickr.com/6085/6150801776_2f5a002329_n.jpg) · [Foto 4](https://live.staticflickr.com/5066/5864528593_ae31eb75cc_n.jpg) · [Foto 5](https://commons.wikimedia.org/wiki/File:Casa_Central_de_la_Universidad_de_Chile.jpg) · [Foto 6](https://live.staticflickr.com/65535/53839290146_42a2d78c8c_n.jpg) · [Foto 7](https://live.staticflickr.com/65535/54256044341_e225542519_w.jpg) · [Foto 8](https://live.staticflickr.com/5487/9083069437_3e8becdc86_m.jpg)

### San Francisco

Base rojiza, campanario de tonos claros, reloj y aguja oscura. El portal de piedra es bajo. El árbol y el muro entre las fachadas comprimen la distancia.

[Foto 1](https://live.staticflickr.com/65535/53049988541_8bc3582fe0_b.jpg) · [Foto 2](https://live.staticflickr.com/65535/53090680812_f1b77aff31_n.jpg) · [Foto 3](https://live.staticflickr.com/8786/18374482546_d46c380a64_m.jpg) · [Foto 4](https://live.staticflickr.com/2885/33409829640_7b45c5e3ef_m.jpg) · [Foto 5](https://live.staticflickr.com/1817/30145712268_3861d2df58_n.jpg) · [Foto 6](https://commons.wikimedia.org/wiki/File:231a.JPG)

### Casa Central de la Católica

Piedra gris tostada, pilastras altas y dos cuerpos salientes. La última toma permite comprobar los brazos abiertos del Cristo, que recorté sobre el cielo. [El campus](https://www.uc.cl/universidad/nuestros-campus/casa-central) y [los símbolos de la UC](https://www.uc.cl/universidad/simbolos-identitarios/).

[Foto 1](https://live.staticflickr.com/5187/5677582636_6d8ff9fcbc_b.jpg) · [Foto 2](https://live.staticflickr.com/5061/5677575618_1883c455ca_n.jpg) · [Foto 3](https://live.staticflickr.com/616/21043318896_af123f8b8a_m.jpg) · [Foto 4](https://live.staticflickr.com/174/414647733_d50f8ece58_n.jpg) · [Foto 5](https://live.staticflickr.com/6181/6150659710_583c8953dc_n.jpg) · [Foto 6](https://www.uc.cl/site/assets/files/5635/iden04-1.400x300.png)

### Torre Entel

Fuste angosto y corona de plataformas con anillo cilíndrico. Para la emergencia queda apagado.

[Foto 1](https://live.staticflickr.com/3182/3404296413_95c489312a_m.jpg) · [Foto 2](https://live.staticflickr.com/3542/3405107290_9f6b028d42_m.jpg) · [Foto 3](https://live.staticflickr.com/3546/3405106524_0d5818411e_m.jpg) · [Foto 4](https://live.staticflickr.com/2456/3661230953_44c7f54a93_m.jpg) · [Foto 5](https://static.theclinic.cl/media/2025/05/27-215600_1evx_pantalla-torre-entel-2025-scaled.jpg)

### San Cristóbal

Silueta redondeada contra el cielo y túnica blanca en la cumbre. La Virgen se agranda para sobrevivir a la reducción.

[Foto 1](https://live.staticflickr.com/3882/14379966200_a79c7d9031_b.jpg) · [Foto 2](https://live.staticflickr.com/5545/14543202182_485b1e3bd4_n.jpg) · [Foto 3](https://live.staticflickr.com/5189/5773407327_ed284e37f4_n.jpg) · [Foto 4](https://live.staticflickr.com/8285/7812238196_29963a2507_n.jpg) · [Foto 5](https://live.staticflickr.com/7361/27117068846_b04b272bd3_m.jpg)

### La torre del oriente

Vidrio, aristas que se estrechan y remate abierto. El humo es parte del juego.

[Foto 1](https://live.staticflickr.com/65535/46784112355_5bae2746a5_m.jpg) · [Foto 2](https://live.staticflickr.com/65535/54293227989_484d4d43dc_m.jpg) · [Foto 3](https://live.staticflickr.com/65535/48262094911_c9ce614085_n.jpg) · [Foto 4](https://live.staticflickr.com/3867/14572052344_63c050352d_n.jpg) · [Foto 5](https://live.staticflickr.com/65535/55096981714_3798e1de7a_m.jpg)

### Plaza Baquedano

Escala de la explanada y perfil del jinete. Se conserva el monumento del mundo de 18Z sin reproducir una fecha histórica concreta.

[Foto 1](https://live.staticflickr.com/955/40029816880_f0de3e6046_c.jpg) · [Foto 2](https://live.staticflickr.com/5499/10594543683_11ccb0a889_n.jpg) · [Foto 3](https://live.staticflickr.com/7003/13654194943_ef1424bc94_n.jpg) · [Foto 4](https://live.staticflickr.com/65535/52590315283_d7b7a3520f_n.jpg) · [Foto 5](https://live.staticflickr.com/65535/49750892122_4815e571b0_n.jpg) · [Foto 6](https://live.staticflickr.com/65535/49750565956_910346ba73_n.jpg)

### Parque O’Higgins y Línea 2

Las tres primeras son vistas de la estación y material asociado en Wikimedia. En las otras comparé el ritmo de la techumbre, el andén, las luminarias y el material rodante. La posición de la escalera y del volantín obedece a la plantilla de cierre.

[Foto 1](https://commons.wikimedia.org/wiki/File:Andenes_Metro_Parque_OHiggins.jpg) · [Foto 2](https://commons.wikimedia.org/wiki/File:NS88MetroSantiago.jpg) · [Foto 3](https://commons.wikimedia.org/wiki/File:Mtrstgoparqueohiggins.jpg) · [Foto 4](https://live.staticflickr.com/5609/30937213916_504de821a4_b.jpg) · [Foto 5](https://live.staticflickr.com/5059/5553911444_122820e53a_n.jpg) · [Foto 6](https://live.staticflickr.com/7571/16189922946_f3fc895dcc_n.jpg) · [Foto 7](https://live.staticflickr.com/8580/16214993512_f0936d8fd7_n.jpg) · [Foto 8](https://live.staticflickr.com/2825/12602714294_3e69d28234_n.jpg)

### Vendedores y vereda

Mote con huesillo, contenedores, rueda del carro, flores, silla de lustrabotas, techos de paradero y venta callejera. [Historia de la pérgola](https://www.memoriachilena.gob.cl/602/w3-article-96748.html).

[Foto 1](https://commons.wikimedia.org/wiki/File:Mote_con_huesillo.jpg) · [Foto 2](https://commons.wikimedia.org/wiki/File:Vendedor_de_Mote_con_huesillo.JPG) · [Foto 3](https://live.staticflickr.com/6111/6286751930_997ac7a998_c.jpg) · [Foto 4](https://live.staticflickr.com/6224/6286748754_874eecf971_m.jpg) · [Foto 5](https://live.staticflickr.com/4088/5087492059_62940be044_n.jpg) · [Foto 6](https://live.staticflickr.com/2768/4330988157_529a125229_n.jpg) · [Foto 7](https://live.staticflickr.com/3419/3284963946_b285403a97_n.jpg) · [Foto 8](https://live.staticflickr.com/582/20921577332_90ace573df_n.jpg) · [Foto 9](https://live.staticflickr.com/2472/3860058503_7d8e43915b_n.jpg) · [Foto 10](https://live.staticflickr.com/4150/5220816437_69c96c1943_n.jpg) · [Foto 11](https://live.staticflickr.com/4474/23943858818_596f386d3d_n.jpg) · [Foto 12](https://live.staticflickr.com/5682/22209530836_22b80bd350_m.jpg)

### Patrulla y noche del parque

Se conservan los paños verde y blanco, la luz en el techo, la puerta abierta y la cinta. Se descartan todos los distintivos. Para las telas, la luz de la fonda y la tarima se retomaron también las referencias que ya se usaron en las fases 2 y 6.

[Foto 1](https://live.staticflickr.com/4009/4314211109_c6d0aa94f1_n.jpg) · [Foto 2](https://live.staticflickr.com/65535/54282733657_1132887868_n.jpg) · [Foto 3](https://live.staticflickr.com/65535/54284044875_c55b911fcf_n.jpg) · [Foto 4](https://live.staticflickr.com/65535/54286977672_e1663b0395_n.jpg) · [Foto 5](https://live.staticflickr.com/2670/3995173059_6ce66bfa8d_n.jpg) · [Foto 6](https://live.staticflickr.com/893/41072207912_4b23643e5f_n.jpg)

[Bandera y volantines](../patrio/referencias.md) · [Fondas y cueca](../patrio/referencias.md#fonda) · [Recintos del parque](../ramadas/referencias.md)
