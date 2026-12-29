# 18Z · 4H · Gestos de La Tía Evelyn

[121 · Original](tiaevelyn/gestos.png) · [Comparación con B153](FASE-4H-EVELYN.webp) · [Rostro aprobado](../../assets/f-tiaevelyn.webp) · [Traspaso a Claude](TRASPASO-CLAUDE-7.md)

La hoja 120 de Tatán quedó aprobada. La 121 corresponde solo a La Tía Evelyn y espera el visto bueno de Simón. Las expresiones acompañan los comentarios de noticias, televisores y diarios. Conservar el retrato del selector, el marcador, la nota y las poses de Lanitas.

## Una reacción por comentario

Hoja RGB de 2048 × 512, cuatro celdas de 512 × 512 sobre fondo lila. El pelo, la chaqueta verde, el aro, la medalla y la piocha siguen el retrato de referencia. Usar la celda correspondiente a la página durante toda su lectura, sin alternarlas.

| Celda · x en el PNG | Intención | Noticias | BCD | Quiosco |
|---|---|---|---|---|
| 1 · 0 | Serenidad, mirada al frente | fonderos, plaza | ajuste | mercurio, planb |
| 2 · 512 | Carcajada, ojos cerrados | estudio | — | cuarta, siglo, yahora |
| 3 · 1024 | Incredulidad, mirada de reojo y labios apretados | turno, congreso, anuncio | repite | tercera, segunda, zelm |
| 4 · 1536 | Susto, ojos y boca abiertos | cadena | uno | — |

En el extra del semanario, página `insolito`, usar susto si vio la tele y reconoce a la señora del agricultor. Si remata con el chiste del hambre, usar risa. Mantener ambas condiciones y los textos originales.

## Integración futura de 03-G

- En B153, el [plan de integración](../../plan/INTEGRACION-7.md) cuenta 157 dibujos y contempla los gestos 119 y 120 en la fase 3. Al aprobarse 121, incorporar la nueva fila al plan de Claude, actualizar los denominadores y conservar sus avances. No contarla como integrada hasta verla en el juego y pasar las pruebas de su fase.
- Separar las cuatro celdas sin contaminación de bordes. Para reproducir la prueba, reducir cada una a 192 × 192, conservar las primeras 163 filas y convertir a WebP sRGB de calidad 90. Los cuatro archivos de la carpeta `vista-evelyn` del ZIP corresponden a las celdas 1 a 4 y suman 43 234 bytes. No precargar el original en el móvil.
- Usar `tiaevelyn` e id de página en `comenta` de `game/historia.js`. Conservar los 86 × 73 de diseño de `.h-ctx.fija img` en `historia.css`, con recorte de tipo cover y posición 50 % horizontal y 0 % vertical para estos derivados. Si no carga la imagen o no existe asignación, mantener el retrato base. Ignorar respuestas tardías al cambiar de página o personaje.
- Tras el montaje, revisar regreso al quiosco, salto de noticias, cambio de luchador, lectura con movimiento reducido y fallo de una imagen. Ejecutar historia, rótulos y los controles del plan de integración. Reversión por personaje mediante su retrato anterior.

## Evidencia y límites

Comparación de B153 local con sustitución del retrato en memoria de Chromium en las páginas planb, siglo, repite y cadena. Los ocho pares conservaron las dimensiones y posición de la caja. En 844 × 390 mide 62,1 × 52,7 px y en 640 × 360 mide 47,1 × 40,0 px. La lámina muestra los dos tamaños. El resto de las asignaciones de la tabla son propuestas.

En la primera prueba la incredulidad se confundía con la calma. Se cambió la dirección de los ojos y se apretaron los labios. En el tamaño menor domina la mirada y se pierde parte del matiz de la boca. Comprobar en teléfono físico después de integrar. No se cambió código ni se publicó esta pieza.
