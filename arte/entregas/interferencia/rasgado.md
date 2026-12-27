# Cambio de canal · muestra 2 de 5

Fase 1, pendiente de aprobación de Simón. La señal se contagia a medida que avanza el día.

- [Hoja del juego](rasgado.png) · PNG RGBA de 3200 × 2700. Solo las bandas con transparencia. Leer de izquierda a derecha y de arriba abajo. Cada celda mide 1600 × 675, sin separación.
- [Prueba en movimiento](rasgado-prueba.webp) · tres cortes de 0,42 s en una maqueta de 844 px. Se dejan pausas entre ejemplos. Sin sonido.
- [Comparación](rasgado-comparacion.png) · instante 0,16 s. Arriba se ve el cambio actual. Debajo aparecen las celdas 2, 4 y 7 en distintos momentos del reportaje.

## Montaje propuesto

Elegir la fila de esta tabla por la **hora de llegada**. Tiempos relativos al comienzo del corte, en milisegundos. Mostrar cada celda una sola vez y ajustar la banda al ancho completo de la transmisión. Retirarla a los 260 ms.

| Canal de destino | Celdas e intervalos | Lectura |
|---|---|---|
| 13:05 y 18:40 | 1 de 60 a 160, 2 de 160 a 260 | Una línea fina salta hacia abajo. |
| 20:15 y 21:03 | 3 de 60 a 120, 4 de 120 a 190, 5 de 190 a 260 | La banda se desdobla y se separan rojo y azul. |
| 21:50, 22:30 y pérdida de señal | 6 de 60 a 120, 7 de 120 a 190, 8 de 190 a 260 | La imagen cede por abajo y el color gotea. |

La prueba usa capturas de `hoy-cambio-de-canal.webp` y `hoy-noticieros.webp`. Los primeros 60 ms de compresión y los últimos 160 ms de apertura son una simulación de montaje. La imagen fantasma sirve para evaluar las bandas sobre el reportaje. Ningún rótulo, rostro ni cuadro de las noticias está incorporado en la hoja. No importar los archivos de revisión.

Quedan para la fase 3 la nieve de fondo, el apagón definitivo, los cuadros escondidos y el cristal. Al superponer la nieve, comprobar que la celda 8 conserve huecos para ver la imagen. Si pierde detalle, bajar primero la opacidad de la nieve. Evitar destellos blancos, respetar el máximo de tres destellos por segundo y omitir la transición con movimiento reducido.

Esta entrega no modifica el juego. Al integrar, comprobar que la capa se vea durante el corte y quede oculta después. Hoy la animación de la capa existe pero carece de imagen.
