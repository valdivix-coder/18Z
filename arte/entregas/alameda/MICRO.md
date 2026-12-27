# 18Z · Alameda 1-3 · La micro de Santa Lucía

[Una página en PDF](micro-informe.pdf) · [Ver salto a media velocidad](micro-salto-lento.gif) · [MP4 a velocidad de juego](micro-salto.mp4) · [640 × 360](micro-comparacion-640.png) · [Mando zurdo](micro-zurda.png)

![Arriba B145, abajo la nueva propuesta](micro-comparacion-844.png)

**Entrega para aprobación.** El juego de referencia es [B145](https://github.com/valdivix-coder/18Z/commit/58e05e8d23a6997a93fdc9a169e96f4fb1bff2ff). Las comparaciones usan una escena del navegador con la ilustración y luces sustituidas en memoria. No se alteró el repositorio del motor ni se publicó una versión jugable. La parte superior muestra el original. La inferior conserva el mismo instante de combate.

## Qué mirar

La puerta abierta deja ver el amarillo de las barras y el asiento desocupado. El costado quemado, las astillas y la reja doblada se agrupan atrás. Las llamas nacen en el sector roto, lejos del pasajero que corre y de la puerta. Los intermitentes ámbar tienen una variación lenta y sincronizada. La luz cae desde la izquierda. La vista en movimiento reducido conserva los focos de la ilustración y desactiva el pulso.

El rótulo del recorrido queda oscuro. Los edificios conservan el lugar que ya ocupan en el mapa. La ilustración conserva el nombre [caos-1-moneda.png](caos-1-moneda.png) que espera el catálogo. **Usar únicamente en Santa Lucía, en el punto actual de la micro.** La Moneda sigue despejada. [Cinco referencias de diseño](referencias.md#micro-de-santa-lucía--revisión-a01).

## Montaje para el integrador una vez aprobado

1. Importar [micro-santa-lucia.webp](micro-santa-lucia.webp) de 747 × 384 y 69.026 bytes, en la carga diferida de Alameda. El PNG maestro mide 2400 × 900, RGBA. La última fila con alfa es 879. Mantener el original del juego como respaldo si el recurso nuevo no termina de cargar. No borrar el atlas compartido que siguen utilizando autos y humo.
2. En [Calle.fondo](https://github.com/valdivix-coder/18Z/blob/58e05e8d23a6997a93fdc9a169e96f4fb1bff2ff/game/calle.js) o su equivalente en maestro, sustituir solo el dibujo de la pieza micro del mundo x 4760. Desde la traslación al pie (4760 menos cámara, 399), proyectar la pieza completa en el rectángulo local x −269, y −250, ancho 498, alto 256. Mantener la sombra y el orden de capas. Ningún objeto nuevo interactúa con el jugador.
3. Mantener TECHO en 203. Las entradas existentes de los zombis usan x 4930 y 4810, con desplazamiento inicial −70. En el WebP, la primera fila opaca al 50 % de las columnas de partida se proyecta a y 203,67 para x 4860 e y 203 para x 4740. El desnivel máximo en estos centros es 0,67 unidades. La caja del aire está ligeramente detrás de los pies. Verificar los bordes de las botas en aparato real.
4. En la entrada de la micro en COSAS se ensayaron estas cuatro ternas de desplazamiento horizontal, vertical y tamaño, todas locales al mismo pie. Mantener el generador de llamas y las colisiones del juego.

| Origen | X | Y | Tamaño |
|---|---:|---:|---:|
| Ventana trasera | −195 | −104 | 35 |
| Vidrio lateral | −154 | −99 | 20 |
| Reja | −219 | −35 | 20 |
| Techo trasero | −175 | −181 | 28 |
| Humo | −193 | −202 | 42 |

5. Intermitentes. Cinco reflejos ámbar localizados, radio 20, en (−252, −52), (153, −24), (216, −23), (76, −170) y (119, −172). Mezcla de trama, gradiente naranja transparente en el borde. En la muestra el centro alcanza alfa 0,67 y cae a 0,46 al 36 % del radio. Multiplicar ambos por una oscilación cosenoidal suave entre 0 y 1 cada 72 pasos, máximo al paso 4. Usar el reloj de la escena, congelar en pausa y omitir los reflejos en movimiento reducido. Evitar fundidos de pantalla o destellos globales.

## Comprobaciones y límites

- El validador de arte acepta la lámina individual. La revisión general conserva las dos alertas de la estatua viviente, una por cada fase que la enumera.
- En la copia limpia de B145 pasaron entradas (41), mandos (79) y ritmo (16). Estas pruebas describen el juego base. Volver a ejecutarlas, con el sellado y la regresión completa, al incorporar el recurso al motor.
- Prueba local específica en Chromium con controles táctiles emulados. Dos oleadas por resolución, primera con mano derecha, segunda con izquierda. En 844 × 390 se ve el salto. En 640 × 360 el propio modo de movimiento reducido representa al zombi en el piso. Se comprobó la sustitución de una sola micro por dibujo y ambos orígenes del salto en el estado del juego. Sin errores de JavaScript.
- A paso fijo en 844 × 390, dos capturas consecutivas coinciden en el recorte de la micro. En 640 × 360, al adelantar 42 pasos con movimiento reducido, el recorte se mantiene idéntico. El vídeo condensa 72 pasos consecutivos a 60 por segundo. No mide rendimiento físico. Las ayudas de agarre pueden cubrir parte del arco en la toma de prueba. Conservar las ayudas hasta revisar el encuadre por separado.
