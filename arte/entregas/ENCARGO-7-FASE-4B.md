# Encargo 7 · Fase 4B · Tatán y la lluvia de billetes

[Comparación con B152](FASE-4B-TATAN.webp) · [Hoja de pelea de referencia](tatan/hoja.png) · [Notas de identidad](tatan/notas.md)

Tres originales PNG transparentes para aprobación de Simón. En la Alameda se comparó la B152 local con una sustitución de dibujo en memoria a 844 × 390. Son momentos elegidos de una misma situación, con rivales fijos. La versión instalada sigue igual.

## Lectura del poder

El chiste empieza al abrir el terno. Lleva su propio banco por dentro. Tatán cuenta la plata, cruza los brazos, suelta la primera tanda a los costados y vuelve por más. Abre las manos por encima de la cabeza antes del segundo golpe. Se sacude las palmas y se arregla la corbata. El billete inventado lleva un copihue rojo colgante y un 18 dorado sobre verde menta o violeta. Sin banco ni retrato.

Referencias para la flor y su orientación · [campana y pétalos](https://commons.wikimedia.org/wiki/File:Lapageria_rosea_-_Copihue.jpg) · [silueta](https://commons.wikimedia.org/wiki/File:Lapageria_rosea.jpg) · [unión al tallo](https://commons.wikimedia.org/wiki/File:Lapageria_rosea_00013a.jpg).

## Para integrar después de la aprobación

Las tres hojas se leen de izquierda a derecha, cuatro columnas por dos filas. Los índices de celda parten en 1. La edad del efecto parte en 0 cuando el juego ejecuta el poder.

- [poder.png](tatan/poder.png) · Celdas de 768 × 640. Pivote (384, 600), escala igual a altura del personaje dividida por 440. Reflejar el cuerpo al mirar hacia la izquierda. Prescindir del fajo provisional de carga, que ya está en los puños. Conservar la aureola del juego, una sola vez. Centros de coronilla aproximados en las ocho celdas, antes del desplazamiento vertical de la aureola · (382,160), (380,160), (381,160), (379,160), (392,176), (369,170), (388,160), (373,160). Las manos de la sexta celda pasan por los lados.
- [poder-efecto.png](tatan/poder-efecto.png) · Celdas de 1024 × 640. Pivote (512, 450), escala 0,4 por la profundidad del suelo. Mantener la lluvia sin espejo para que el 18 siga derecho. Conservar la elipse inferior, los destellos de impacto y la atenuación final del juego. El centro de cada golpe debe coincidir con el que usa pegaPoder. La prueba deja a Tatán quieto. Al integrar, comprobar que el centro del segundo impacto siga coincidiendo si el suelo se desplaza.
- [fajo.png](tatan/fajo.png) · Celdas de 512 × 512. Cuatro vistas de giro, una cinta que se rompe y tres billetes planeando. Usar como detalle o para sustituir los objetos individuales del recorrido de Poderes.lluvia. La hoja de efecto ya contiene los siete fajos por tanda. Evitar duplicar ambas capas. Con movimiento reducido conservar el modo quieto existente.

| Momento en la comparación | Cuerpo | Efecto |
|---|---|---|
| Carga temprana y tardía | 1 y 2 | Ninguno |
| Anticipación | 3 | Ninguno |
| Pasos 0 y 2 | 4 | 1 y 2 |
| Paso 6 | 5 | 3 |
| Pasos 9 y 11 | 6 | 4 y 5 |
| Pasos 14 y 15 | 7 | 6 y 7 |
| Paso 19 | 8 | 8 |

Estas referencias describen las capturas. El gesto alto anticipa el segundo impacto y no lo adelanta. Mantener los dos golpes de 18 puntos en los pasos 0 y 15, radios 135 y 50, sin empuje adicional. Respetar los 56 pasos de vida visual y los tiempos de combate vigentes.

## Prueba y pendientes

- Ocho apoyos terminan en el borde de 600. En las ocho celdas del efecto el dibujo queda entre x 178 y 848, con borde inferior máximo de 573. El control de medidas del encargo dio 150 piezas válidas y cero por corregir.
- En Chromium, dos zombies a −104 y +106 del centro bajaron de 200 a 182 y luego a 164 puntos. El tercero a +289 conservó 200. Se comprobó también la pose alta hacia la izquierda.
- El primer destello oculta una parte del fajo. A escala de teléfono se distinguen mejor los colores que el copihue. Revisar en movimiento continuo en equipo físico antes de integrar. Si se confunde el lanzamiento, pasar la mano por delante de la luz sin cambiar la duración del golpe.
- La cuarta celda de [estatua-cosas](alameda/estatua-cosas.png) aún muestra el billete de corazón. Conservar la entrega aprobada hasta autorizar la unificación con el billete verde de esta hoja.
- Encargo 7 al 92,0 % por archivos, 150 de 163. Fase 4 al 81,9 %, 59 de 72. Faltan dos hojas de Tarot, la guitarra, dos hojas de Rayos, siete de gestos y la entrada de La Mon. Sigue el Tarot de Pedrito con sus cinco arcanos chilenos.
