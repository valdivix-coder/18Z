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
