# 18Z · Encargo 7 · Primera impresión

[Comparación a 844 px por lado](FASE-2.webp) · [Fotos y medidas de lo chileno](patrio/referencias.md) · [Guion aprobado](intro/guion.png)

Simón aprobó la fase 1 y la expresión 2 de Falsate. Queda a revisión este lote. La izquierda de la lámina usa la B148 o las referencias aprobadas indicadas. La derecha combina ilustraciones, pruebas de composición y capturas locales en Chromium con los recursos sustituidos en memoria. El sitio de pruebas mantiene el juego anterior.

## Para integrar después de la revisión

**Intro.** Son cuatro planos de 3200 × 1350. En cada plano superponer fondo, medio y frente con origen común. Conservar el tiempo de la apertura y su salida. Dar a cada plano un cuarto de la duración. El primer plano va de la bandera al hilo, el segundo descubre al oficinista, el tercero acerca la horda y el cuarto termina en las espaldas de quienes la enfrentan. El guion aprobado presenta siete luchadores. La orden de no dibujar a El Boris sigue vigente. No duplicar una figura para tapar la ausencia.

Se probaron las doce capas en WebP a 1600 × 675 y calidad 85. Suman 2 009 346 bytes frente a 2 817 660 del MP4. Medición de archivos sin una pista de audio nueva. Mantener los PNG maestros fuera de la descarga. Cada terna decodificada consume unos 12,4 MiB RGBA antes de texturas y búferes. Liberar al cambiar de plano. No se han medido rendimiento ni sonido en el teléfono.

**Portada.** Conservar el logo del juego. Los cuatro lienzos se dejaron en blanco. Anclar desde la esquina superior izquierda del rectángulo antes de la rotación, en coordenadas del fondo. Mantener un margen interior del 9 %. Usar dos o tres líneas para el tercero.

| Texto vivo del encargo | x | y | Ancho | Alto | Giro horario | Tinta |
|---|---:|---:|---:|---:|---:|---|
| Santiago resiste | 260 | 234 | 535 | 128 | 15° | crema |
| Chile no se rinde | 333 | 424 | 457 | 110 | 13° | índigo |
| Yo prefiero el caos a esta realidad tan charcha | 225 | 775 | 600 | 163 | −4° | índigo |
| Zombie pal que lee | 2481 | 835 | 416 | 114 | 5° | crema |

**Selección.** Quitar el desenfoque y evitar oscurecer por segunda vez la grilla. Mantener el centro de la luz cerca de (2440, 916) y la base de los pies por encima del nombre. La B148 todavía muestra La Camilita como reserva y cuatro columnas activas. Resolver los nombres por id al incorporar la grilla de doce. La prueba de selección corresponde a la distribución actual, no valida el nuevo teclado. La hoja de iconos va en 4 × 3, de izquierda a derecha. Fila uno, rayos verdes, rayos morados, guitarra y lana. Fila dos, billetes, tarot, Guaguazo y pañal. Fila tres, pluma, gallina, candado y estrella.

**Semanario.** Usar miniatura-fondo en la caja completa de 540 × 294. En la prueba, miniatura-conductores mide 158 × 142 a la derecha con el borde inferior 4 px fuera, sin reflejar. Así queda visible la mujer en la puerta. Conservar las frases, reloj y botones del juego. La hoja avatares de 4 × 2 contiene, en orden, canal, Caro, Nico, Nico verde, Rosa, Pancho, Pancho verde y Lauti. Para los ocho mensajes de espera en orden de aparición usar las celdas 8, 5, 2, 8, 4, 5, 7, 1 contando desde uno. Probar a 24 px con recorte circular. Para el perfil del canal usar el marciano de la celda 1. Se revisaron las referencias del [anexo del caso de la lechuga](ENCARGO-5-ANEXO-V17.md), especialmente [el dormitorio](https://www.youtube.com/watch?v=78UBDPsZ9PM) y [la desclasificación](https://www.youtube.com/watch?v=D9xwGx-6_SQ). La escena es ficción.

**La Soa Jané.** Hay trece PNG funcionales de arte, incluida la hoja aprobada en fase 1. La propuesta anterior no se cuenta. Su marcha alterna el brazo que avanza y el pie de apoyo. La burbuja forma parte de la figura en las primeras tres poses del poder. En la cuarta, lanzar el objeto independiente sin dibujarlo dos veces. La guagua ríe, aplaude y gatea. El efecto es una capa independiente. La verificación de medidas no prueba la articulación. Revisar por ambos lados la superposición de dedos y empuñaduras, talón al cruzar y continuidad entre los cuadros 3 y 4 de la marcha antes de activar al personaje. La B148 presta a La Mami para probar el Guaguazo.

**Adelanto del siguiente bloque.** En las 20:15 alinear 2015-fondo y 2015-gente como la plantilla de cadena, desplazadas 115 px hacia arriba en el original. El oficinista de las 08:12 reaparece detrás del equipo. La única señal de movimiento aparte de la cámara de noticias es el piloto rojo de grabación. 2015-piloto.png contiene ocho celdas de 64 × 64 en 4 × 2. Dibujar en (2121, 505, 64, 64) con origen en gente, antes del desplazamiento, a cinco cuadros por segundo. En movimiento reducido mostrar la celda 4 fija. Este auxiliar no suma al inventario. Verificar que el rótulo no tape el objetivo del camarógrafo. La próxima pieza es Plaza Baquedano a las 21:03.

## Control y límites

El revisor contabiliza 46 de 163, incluidas las nueve piezas de la fase 1 y la micro que ya existía. El lote de la fase 2 reúne 22 de 22 con las cuatro hojas chilenas previas. La fase 4 suma doce nuevas y la fase 3 suma dos. Pasaron el control de retrato, hoja y marcha y las 75 comprobaciones de test-laminas y test-nuevos sobre la B148. Estas últimas son de referencia y no ejercitan los PNG aún sin conectar.

Me preocupa la lectura de la expresión del camarógrafo al reducir a 640 px, la densidad de los fondos en el tercer plano y el contacto de las manos al batear. La prueba que falta es el montaje real en movimiento. Mantener en pausa el final, El Boris, el arbolito y el poder de La Mami.
