# 18Z · 4I · Gestos de El Toño

[122 · Original](eltono/gestos.png) · [Comparación con B153](FASE-4I-ELTONO.webp) · [Rostro aprobado](../../assets/f-eltono.webp) · [Traspaso a Claude](TRASPASO-CLAUDE-7.md)

Simón aprobó la hoja 121 de La Tía Evelyn. La 122 espera su revisión individual. Reservar estos gestos para los comentarios de El Toño. Conservar el selector, el marcador, la nota, la guardia y las poses de Rayos.

## Una reacción por intervención

El Toño calcula la distancia a la plaza con media sonrisa. Se permite una carcajada al leer el chiste de la empanada. Las tres notas de BCD lo hacen mirar de reojo. Recién en el silencio de la cadena nacional se le borra toda seguridad. La corbata dorada, la raya del pelo y el puño en guardia mantienen la continuidad.

Hoja RGB de 2048 × 512, cuatro celdas de 512 × 512 sobre celeste. Elegir una imagen fija por página. Mantenerla hasta el final de la lectura.

| Celda · x en el PNG | Gesto | Noticias | BCD | Quiosco |
|---|---|---|---|---|
| 1 · 0 | Calma, sonrisa contenida | turno, fonderos, plaza | — | mercurio, planb |
| 2 · 512 | Risa, ojos cerrados y mentón alto | estudio | — | cuarta, siglo, yahora |
| 3 · 1024 | Incredulidad, ceja alzada y mirada lateral | congreso, anuncio | repite, ajuste | tercera, segunda, zelm |
| 4 · 1536 | Susto, ojos y boca abiertos | cadena | uno | — |

En el extra `insolito`, mostrar susto si ya vio la tele y reconoce a la señora del agricultor. Usar risa si comenta el hambre. Conservar la condición y ambos textos.

## Integración futura de 03-G

1. Tras la aprobación de Simón, agregar 122 a la fase 3 del [plan de integración](../../plan/INTEGRACION-7.md). Revisar si ya figura 121. Contar cada hoja una vez y conservar los avances del motor.
2. Separar las celdas antes de reducirlas. Pasar cada una a 192 × 192 y conservar las primeras 163 filas. Exportar en WebP sRGB, calidad 90. Los cuatro derivados de referencia del ZIP están en `vista-eltono`, del 1 al 4, y suman 36 556 bytes. Evitar cargar la hoja completa en el teléfono.
3. En `comenta` de `game/historia.js`, seleccionar por personaje `eltono` e identificador de página. Para estos derivados conservar el cuadro de 86 × 73 de `.h-ctx.fija img` en `historia.css`, con `object-fit: cover` y `object-position: 50% 0%`. Si falta un archivo o una asociación, usar el retrato base. Descartar cargas tardías si cambia el personaje o la página.
4. Comprobar salto de noticias, regreso al quiosco, cambio de personaje, lectura con movimiento reducido y fallo de imagen. Ejecutar historia, rótulos y los controles del plan. Para revertir, restaurar el retrato anterior solo para El Toño.

## Evidencia y límites

Se compararon las páginas `plaza`, `cuarta`, `ajuste` y `cadena` con B153 local, cambiando el retrato en memoria en Chromium. La tabla propone los demás usos. Las ocho parejas de capturas conservaron el encuadre del diálogo y del retrato. El retrato mide 62,1 × 52,7 px en 844 × 390 y 47,1 × 40,0 px en 640 × 360.

En el tamaño menor, la ceja y la dirección de los ojos comunican mejor la duda que los labios. Verificar esa reacción en un teléfono físico tras integrar. Esta entrega no cambia el código ni el juego publicado.
