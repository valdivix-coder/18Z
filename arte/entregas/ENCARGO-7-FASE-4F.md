# 18Z · 4F · Gestos de La Mon

[119 · Original](lamon/gestos.png) · [Comparación a 844 y 640 px](FASE-4F-LAMON.webp) · [Traspaso a Claude](TRASPASO-CLAUDE-7.md)

Este corte incluye solo a La Mon. Simón aprobó continuar desde Rayos. La hoja 119 se entrega para revisión individual antes de integrar. El retrato del selector y de combate sigue en [f-lamon.webp](../../assets/f-lamon.webp).

## Cuándo usar cada gesto

Elegir una sola reacción por intervención de La Mon. La sonrisa inicia el relato con un tono cotidiano. La carcajada acompaña la talla de la empanada. La ceja y los labios apretados expresan incredulidad ante los trámites del Gobierno. Reservar la boca redonda y los ojos muy abiertos para el miedo.

| Celda desde 1 | Gesto | Noticias | Televisores de BCD | Quiosco |
|---|---|---|---|---|
| 1 | Calma | turno, plaza | ajuste | mercurio, planb |
| 2 | Risa | fonderos, estudio | — | cuarta, siglo, yahora |
| 3 | Incredulidad | congreso, anuncio | repite | tercera, segunda, zelm |
| 4 | Susto | cadena | uno | — |

En el extra `insolito`, si vio la tele y reconoce a la señora, usar 4. Si comenta que todavía le quedó hambre, usar 2. Mantener las dos frases y la condición originales. Elegir por identificador de página y personaje, nunca por posición de la noticia ni coincidencias de texto. Conservar el retrato de base donde no haya asignación.

## Montaje del lote 03-G

- `lamon/gestos.png` mide 2048 × 512 RGB, con fondo rosa inspirado en el color de La Mon (#ff5b9e). Cuatro cuadros cuadrados de 512 × 512 a partir de x = 0, 512, 1024 y 1536. Cada cuadro es una reacción completa. No recorrer la fila como si fuera una animación.
- Para el teléfono convertir cada celda por separado a WebP de 192 × 192, calidad inicial 90, sRGB. Verificar ojos, pestañas y boca al reducir. Cargar solo para `lamon`. Mantener visible la imagen de base hasta decodificar la nueva. Descartar una carga tardía si cambió la página o se cerró la lectura. No incluir el PNG maestro en la descarga.
- En B152 revisar `comenta` en `game/historia.js` y `.h-ctx.fija img` en `historia.css`. Conservar 86 × 73 unidades de diseño, radio y posición. Para estos cuatro derivados usar recorte centrado en ambos ejes y ajuste de tipo cover. El centro mantiene la mirada a una altura estable. No cambiar el ajuste de los demás retratos, la nota de Paco, los controles ni las transiciones.
- Si falta un derivado o el usuario omite la noticia, conservar la salida actual. Sin cambios de reglas, tiempos, audio ni guardados. Probar regreso al quiosco, salto rápido entre noticias y cambio de luchador. Ejecutar las pruebas de historia y rótulos además del control de arte antes de proponer integración.

## Evidencia y límites

Las filas 1–4 comparan B152 local y el cambio de imagen en memoria de Chromium. Se fijó la vista con el diálogo ya visible. Las cuatro escenas son turno, cuarta, tercera y cadena. En 844 × 390 se midieron 62,1 × 52,7 px para el retrato y en 640 × 360 se midieron 47,1 × 40,0. Se verificó la misma caja antes y después en los ocho pares. La fila 5 conserva el tamaño compacto en el archivo a resolución completa. Las filas 6–7 amplían el centro de la referencia y las celdas propuestas.

El recorte cuadrado acerca un poco el rostro. La incredulidad puede leerse como enojo en el tamaño menor. Validar esa lectura con Simón. Las demás asignaciones de la tabla son recomendaciones de dirección artística. Falta comprobar los derivados y la secuencia en un teléfono físico tras integrarla. El sitio publicado no cambió.
