# 18Z · 4M · La Mon antes del Guitarrazo

[Pieza 126 · PNG transparente](lamon/entrada.png) · [Comparación móvil](FASE-4M-LAMON.webp) · [Poses aprobadas](lamon/poder.png) · [Guitarra](ENCARGO-7-FASE-4D.md) · [Traspaso](TRASPASO-CLAUDE-7.md) · [Prueba en movimiento con B156](lamon/entrada-prueba-B156.mp4)

**Diseño aprobado por Simón.** La entrada con banda oscura queda como referencia de La Mon. La prueba de movimiento es una maqueta local. Quedan pendientes la decisión sobre el ritmo y la integración jugable. No extender a otros personajes ni publicar.

## 4M.2 · Versión propuesta para revisión

[Ver los 14,48 segundos de prueba](lamon/entrada-prueba-B157.mp4) · [Comparar con B157 local](lamon/entrada-comparacion-4M2.webp) · [Ficha de los doce rótulos](franjas-poderes.json)

El diseño del retrato está aprobado. La composición y el ritmo de 4M.2 requieren visto bueno. Si se aprueban, esta sección sustituye el tamaño del retrato, la banda, la duración y la recomendación de 0,30 s del ensayo anterior. Mantener sus reglas de carga del archivo, exclusión, cancelación y reversión. No incorporar vídeos, páginas de comparación ni el JSON de dirección al juego.

**Revisión.** Primero se ve la maqueta de 0,30 s sobre B156. A los 2,12 s y 4,23 s entra la nueva, sobre B157, hacia la derecha y la izquierda. A los 6,35 s y 10,42 s se repite a un cuarto de velocidad. Vídeo mudo de revisión, 60 fps de salida. El tiempo se construyó cuadro a cuadro, sin medir el rendimiento del dispositivo.

### El retrato prepara el golpe

Una sola entrada por carga continua. En la prueba, al llegar a 38 de los 72 pasos con el puño mantenido y dirección estable, arranca la diagonal. Se toma el tiempo de la simulación, jamás el número de repintados. La carga sigue siendo cancelable. La banda identifica el poder en preparación y no garantiza que se haya disparado. Si se pierde el inicio, omitirla hasta la próxima carga.

| Acción | Paso del juego | Índice local k | A 60 Hz |
|---|---|---|---|
| Descubrir la guitarra y la mirada | Carga 38–44 | 0–6 | 117 ms |
| Leer el título completo | Carga 45–68 | 7–30 | 400 ms |
| Barrido hacia el rival | Carga 69–71 y poder 1–2 | 31–35 | 83 ms |
| Devolver el foco al golpe | Poder 3 | 36 | Franja ausente |

**Montaje.** Sobre el lienzo de 960 × 540, usar el área segura de la regla 3 histórica, omitiendo su cálculo de ancho de la ilustración. Inicio (480,108), ancho 960, altura A de 90 a 135, congelada por carga. Si deja de caber, cancelar. En la escena ensayada A = 118. Coordenadas locales x de −480 a 480, y de 0 a 120, escala vertical A/120. Voltear horizontalmente con la dirección real, restaurar el sentido de lectura al dibujar las letras.

1. Recortar por (−480,10), (480,0), (480,108), (−480,120). Fondo de izquierda a derecha en 0/23/46/58/88/100 %, colores #4E0A24, #FF273D, #AD0824, #260818, #130B21, #880D32. Trama tenue, trazos oblicuos y filo fino de luz. Al integrar, precalcular la trama. No recalcular cientos de puntos por cuadro.
2. Limitar cada fracción a [0,1]. Apertura a = 1 − (1 − (k+1)/7)³ hasta k=6 y luego 1. Salida s = (máx(0,k−30)/6)². Límites del barrido b = −530 + 1010s y c = −490 + 1060a. Intersectar con (b+42,0), (c+35,0), (c−35,120), (b−28,120).
3. Trasladar a (−185 − 144(1−a) + 24k/35 + 122s, 53). Girar −0,035 rad, dibujar la pieza 126 a (−400,−78) con 800 × 225 y recortar al contorno anterior. Preservar ojos, flor y guitarra. Pétalos fuera del rostro y un único brillo pequeño sobre el borde entre k=4 y 14.
4. Título en capa separada. Para n = 1 − (1 − limitar((k−1)/6))³, centro (226 + 120(1−n) + 150s, 66), opacidad n. Sin reflejo, giro −0,046 rad y sesgo horizontal −0,16. Bungee centrada verticalmente. Poder a y local +4, tamaño 59, ancho máximo 424, contorno #140919 de 10, sombra roja +4. Crema #FFFFE9 a oro #FF9834. Nombre blanco de tamaño 21, centrado a y −34 sobre listón rojo. Textos vivos sin modificar el PNG.

### Prueba y límites

Se compararon 127 pares de cuadros a 844 × 390 y 127 a 640 × 360 con enemigos preparados en Chromium. Solo cambian los índices 37 a 72 desde cero. En el 73 las capturas son idénticas al juego base y las vidas de los tres rivales pasan de 99/99/99 a 63/63/99. Con movimiento reducido, recurso ausente o 89 unidades libres no apareció. Al forzar giro, marcha o liberación temprana dejó de verse en el mismo paso. La maqueta se compuso en memoria. Sigue pendiente probar en teléfono la lectura durante una pelea libre, los amagos sucesivos, la superposición con avisos, pausa y los costes de composición. El riesgo principal es que al cancelar tarde el jugador confunda el anuncio con un golpe confirmado. No añadir una pausa para resolverlo.

### Siguiente trabajo de arte · Uno por vez

Usar la ficha de rótulos como referencia, con identificadores reales del juego. La dirección se asigna por personaje, nunca solo por habilidad. Falsate y El Toño comparten «Rayos». Probar primero a Falsate con corrientes verdes que se reúnen y gesto de gratitud. Para El Toño reservar violeta y trazos que se abren con autoridad. No reutilizar el gesto de uno en el otro. Mantener la compasión de Pedrito.

Se midieron los nombres en mayúsculas con Bungee local. Para Tatán y La Fiera usar dos líneas de 34, centros y −10 y +22, subir la placa del nombre 5 unidades y verificar en captura. Respetar «Pañal sucio» y «Plumita» aunque B157 todavía use los títulos anteriores. No producir arte de El Boris ni del poder de La Mami. Cada entrada requerirá su propio ensayo de orientación, anuncio, cancelación y primer efecto real. No trasladar el paso 3 a otros poderes sin medir su primer contacto. No alargar el ataque si falta tiempo.

---

## Antecedentes · Primera maqueta de 0,30 s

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

Con movimiento reducido, recurso ausente o altura disponible de 89, la maqueta no mostró la entrada. Al soltar el puño antes de tiempo, invertir la mirada o iniciar el movimiento durante la prueba, la superposición salió en el mismo paso y no reapareció durante esa carga. El giro y la marcha se simularon al cambiar el estado observado. Falta probar la interacción real con el pulgar, interrupciones, pausa y consumo de memoria tras integrar. Se recomendaba conservar 0,30 s para la primera prueba jugable. La flor y el perfil se leen mejor que las cuerdas en la vista pequeña.
