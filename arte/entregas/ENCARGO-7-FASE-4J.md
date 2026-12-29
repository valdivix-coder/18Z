# 18Z · 4J · Gestos de Pedrito

[123 · Original](pedrito/gestos.png) · [Comparación con B153](FASE-4J-PEDRITO.webp) · [Retrato aprobado](../../assets/f-pedrito.webp) · [Traspaso a Claude](TRASPASO-CLAUDE-7.md)

Simón aprobó 122, El Toño. La hoja 123 espera revisión. Reservarla para los comentarios de Pedrito. Conservar el retrato en el marcador, el selector y la nota, junto con sus poses y el Tarot.

## Una expresión fija por comentario

Pedrito escucha las tres notas bajo la estática como si ya supiera qué significan. Le divierte la talla de la empanada y desconfía del Congreso. El silencio de la cadena nacional lo toma por sorpresa. La coleta blanca, el bigote, la bufanda roja y la guardia lo identifican aun cuando el recorte de pantalla deja fuera parte del medallón.

PNG RGB de 2048 × 512 con fondo violeta. Cuatro celdas de 512 × 512. El origen vertical es cero en las cuatro. Mantener la celda elegida durante toda la lectura de la página.

| Celda · x en el PNG | Expresión | Noticias | BCD | Quiosco |
|---|---|---|---|---|
| 1 · 0 | Calma concentrada, mirada al frente | turno, plaza | ajuste | mercurio, planb |
| 2 · 512 | Carcajada, ojos cerrados y bigote alzado | fonderos, estudio | — | cuarta, siglo, yahora |
| 3 · 1024 | Incredulidad, ceja arqueada y mirada de reojo | congreso, anuncio | repite | tercera, segunda, zelm |
| 4 · 1536 | Susto, ojos redondos y boca abierta | cadena | uno | — |

En el extra `insolito`, mantener la bifurcación del juego. Si vio la transmisión y reconoce a la señora del agricultor, mostrar susto. Para el remate sobre el hambre, risa.

## Integración futura de 03-G

1. Tras la aprobación de Simón, incorporar 123 a la fase 3 del [plan de integración](../../plan/INTEGRACION-7.md) si aún falta. Revisar antes 121 y 122. Contar la hoja una vez y mantener el estado de las piezas existentes.
2. Separar las celdas antes de reducir. Pasar cada recorte a 192 × 192, conservar las primeras 163 filas y exportar en WebP sRGB de calidad 90. Los cuatro ejemplos de `vista-pedrito` en el ZIP suman 38 648 bytes. No enviar el PNG completo al teléfono.
3. En `comenta` de `game/historia.js`, resolver por personaje elegido e id de página. Atención a `NADIE`, que también usa el id `pedrito`. Si no hay luchador real seleccionado, conservar la presentación anterior del narrador. Evitar que el retrato se filtre a otros comentarios. Conservar el texto, la voz y las condiciones de la historia.
4. Mantener los 86 × 73 de diseño de `.h-ctx.fija img` en `historia.css`. Para estos derivados, usar `object-fit: cover` y `object-position: 50% 0%`. Conservar el retrato aprobado si falta un recurso o una asignación y descartar respuestas tardías tras cambiar de página o luchador.
5. Verificar ambos recorridos del extra, narrador sin selección, regreso al quiosco, salto de noticias, cambio de luchador, movimiento reducido y carga fallida. Ejecutar historia, rótulos y los controles del plan antes de registrar la integración. Para revertir, restaurar el retrato habitual solo para Pedrito.

## Evidencia y límites

Se compararon en Chromium las páginas `ajuste`, `cuarta`, `congreso` y `cadena` de B153 local, sustituyendo cada retrato en memoria. Las demás asignaciones son propuestas. Las ocho parejas mantuvieron las cajas del retrato, el diálogo, el texto y los botones. El retrato mide 62,1 × 52,7 px en 844 × 390 y 47,1 × 40,0 px en 640 × 360.

A menor tamaño la incredulidad se puede confundir con enojo. Comprobar la ceja y la dirección de los ojos en teléfono físico después de integrar. El juego publicado y el código permanecen intactos.
