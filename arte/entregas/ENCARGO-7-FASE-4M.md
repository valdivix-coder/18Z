# 18Z · 4M · La Mon antes del Guitarrazo

[Pieza 126 · PNG transparente](lamon/entrada.png) · [Comparación móvil](FASE-4M-LAMON.webp) · [Poses aprobadas](lamon/poder.png) · [Guitarra](ENCARGO-7-FASE-4D.md) · [Traspaso](TRASPASO-CLAUDE-7.md) · [Prueba en movimiento con B156](lamon/entrada-prueba-B156.mp4)

**Diseño aprobado por Simón.** La entrada con banda oscura queda como referencia de La Mon. La prueba de movimiento es una maqueta local. Quedan pendientes la decisión sobre el ritmo y la integración jugable. No extender a otros personajes ni publicar.

## Lectura de la imagen

En el primer dibujo de carga La Mon se echa la guitarra al hombro. El retrato amplía ese instante. La mirada va hacia el rival, la mano rodea el mástil y el pelo sale en sentido opuesto. La flor roja del retrato, el aro dorado y el tatuaje de rosa y calavera enlazan cara y cuerpo. La boca y el puente se leen sobre la madera miel. La mano muestra cuatro dedos por delante y el pulgar queda oculto detrás. La guitarra del retrato es parte de la ilustración. Nunca se agrega otra a las manos del cuerpo.

El original contiene una sola franja recortada, sin textos. La versión recomendada en la comparativa añade detrás una banda de contraste que se desvanece en ambos extremos. Mantiene la silueta al pasar frente a edificios detallados. Los trazos más finos y las cuerdas pierden definición a 640 px. Ahí importan la dirección de los ojos, la flor, la caja y el gesto de la mano. La alternativa sin banda se incluye para comparar.

## Contrato para una prueba futura, solo con autorización

1. **Recurso.** 3200 × 900 RGBA, una celda, orientación derecha. Preservar los márgenes alfa y la proporción 32:9. Preparar un derivado WebP de 1280 × 360 a calidad 91. La prueba pesa 135 904 bytes. Cargarlo únicamente para La Mon, fuera del arranque. Si aún no está decodificado, omitir ese uso completo. No solicitar la lámina de comparación ni el PNG al jugar.
2. **Lugar.** Ensayar primero en pelea normal de Alameda con La Mon y habilidad `voz`. Usar coordenadas de pantalla de 960 × 540 después de restablecer la cámara y antes del marcador. Sin diálogos, entrada de oleada, tutorial, aviso superior, cinemática, jefe, menú, pausa o pantalla de resultado. El arte no recibe eventos. No modificar encuadre, escala de juego ni controles.
3. **Caja.** Centrar en x = 480, borde superior y = 108. Para cada actor visible calcular su cota superior conservadora como y de suelo menos 187 por `hondo(y)`. Si hay un límite real más alto por pose, salto, sombrero o accesorio, tomar el menor. Restar 118 a la menor cota del conjunto y redondear hacia abajo. El alto mínimo es 90 y el máximo 135. Por debajo de 90 omitir, nunca forzar el mínimo. Ancho del PNG = alto × 32 / 9. Reservar el espacio del marcador y al menos 10 unidades sobre las cabezas. Si una amenaza o HUD ocupa esa caja, descartar la franja. Congelar tamaño para ese uso y cancelar si deja de caber.
4. **Banda detrás.** Espacio local de 960 × 135, origen superior central. Escalar por alto / 135. Cuadrilátero de puntos (−465,38), (465,7), (465,94), (−465,129). Degradado horizontal de transparente a granate oscuro y de vuelta a transparente. Paradas 0, 18, 50, 82 y 100 % con colores #0C041900, #1C041ED4, #0D0819FB, #240517DF y #0C041900. Dos filos rojo cereza y destellos ámbar muy breves en los bordes, como en la lámina. Dibujar la ilustración centrada en el rectángulo local de (−240,0) a (240,135). Reflejar el conjunto en horizontal con la orientación real del ataque. Mantener intacta la interfaz.
5. **Duración ensayada en la maqueta.** Usar la carga que ya existe. Si se llega a 56 de los 72 pasos de puño mantenido con carga válida y cara estable, revelar la banda desde el lado de origen hacia el rival durante los pasos 56–59. Mantener completa hasta el lanzamiento. En los pasos 1 y 2 del poder conservarla solo si la dirección coincide. El motor puede girar hacia el enemigo más cercano al soltar. Ante un cambio de lado, cancelar en lugar de saltar de orientación. En el paso 3, antes del impacto, no debe quedar ni un píxel de franja. Una aparición como máximo por carga. Si se pierde el inicio, omitir. No usar reloj independiente ni alargar la congelación de impacto.
6. **Cancelación.** Al soltar antes de tiempo, caminar, esquivar, recibir daño, tomar equipo, perder foco, cambiar de personaje, pausar o salir, quitar todo en ese paso. No reanudar la franja a mitad de carga. Con movimiento reducido conservar el Guitarrazo existente sin esta entrada. No añadir flashes, zoom, sonido, daño, hitbox ni espera.
7. **Reversión.** Apagar solo esta capa. Las poses, el acorde, la rotura, la recarga, el impacto único de 36 y los radios 192 y 68 siguen a cargo del motor. No sumar 126 al avance implementado ni reabrir la primera fase técnica de poderes. Evaluar por separado en una prueba de Alameda solo después del visto bueno.

## Primera comparación estática con B153

- En B153 local se capturaron 24 imágenes estáticas con controles táctiles. Dos vistas (844 × 390 y 640 × 360), tres situaciones y cuatro estados de comparación (original, retrato, banda con retrato e impacto original). Rivales colocados para verificar el autoorientado. La franja se superpuso en memoria sobre un fotograma del juego, sin editar el código.
- Hacia ambos lados en y = 425 se obtuvieron 118 unidades de alto. En y = 381 quedaron 89 y se omitió. La última fila muestra el contacto original en dos orientaciones. El juego pasó de pose 2 a 3. En los seis casos los dos objetivos próximos pasaron de 99 a 63 y el lejano siguió en 99.
- El verificador de arte midió 163 piezas sin correcciones. La prueba de láminas del motor existente pasó 47 comprobaciones. El tratamiento visual, la duración y el coste de la nueva capa todavía requieren montaje y prueba física. No se ha ensayado en los demás escenarios. Exigir una captura en los dos sentidos, cancelación, movimiento reducido, fallo de recurso y prueba de memoria en teléfono antes de proponer ampliarla.

## Prueba de movimiento sobre B156

El [video de 12,1 s](lamon/entrada-prueba-B156.mp4) es una referencia de montaje, sin audio. No distribuirlo con la aplicación. Solo el WebP recortado es candidato a recurso de juego. El cambio de canal, la música y los efectos quedan como están.

| Desde | Plano | Lectura |
|---|---|---|
| 0,00 s | Derecha, 844 × 390 | Velocidad de juego |
| 2,12 s | Izquierda, 640 × 360 | Velocidad de juego |
| 4,23 s | Derecha | Repetición a ¼ desde el final de la carga |
| 8,17 s | Izquierda | Repetición a ¼ desde el final de la carga |

Se capturaron dos secuencias de 127 pasos con controles táctiles en Chromium local, usando el motor sin modificar en disco y enemigos colocados para el ensayo. Se superpuso la entrada en memoria. Al comparar cada captura original con su propuesta, solo difieren los cuadros 55 a 72 contando desde cero. Son 18 cuadros de 60 por segundo, 0,30 s. Los cuatro primeros descubren la imagen. Los otros catorce permiten reconocerla. La diagonal del borde de revelado avanza a favor de la mirada. La primera imagen del contacto, cuadro 73, y todas las siguientes coinciden con el original. Ambos enemigos próximos bajaron de 99 a 63 y el tercero se mantuvo en 99. El video reproduce esos pasos a cadencia fija. No mide el rendimiento del dispositivo.

Con movimiento reducido, recurso ausente o altura disponible de 89, la maqueta no mostró la entrada. Al soltar el puño antes de tiempo, invertir la mirada o iniciar el movimiento durante la prueba, la superposición salió en el mismo paso y no reapareció durante esa carga. El giro y la marcha se simularon al cambiar el estado observado. Falta probar la interacción real con el pulgar, interrupciones, pausa y consumo de memoria tras integrar. Se recomienda conservar 0,30 s para la primera prueba jugable. La flor y el perfil se leen mejor que las cuerdas en la vista pequeña.
