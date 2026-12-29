# 18Z · 4J.2 · Pedrito, el que escucha

[Hoja 123](pedrito/gestos.png) · [Comparación con B153 y con la primera propuesta](FASE-4J-PEDRITO.webp) · [20 comentarios](pedrito/comentarios.json) · [Retrato aprobado](../../assets/f-pedrito.webp) · [Traspaso](TRASPASO-CLAUDE-7.md)

Revisión para Simón. Sustituye la primera propuesta 4J. Mantener una sola hoja 123 y esperar su aprobación. El archivo de texto es material editorial para Claude. No suma otra pieza al manifiesto. Conservar sin cambios el selector, el marcador, la nota, la guardia en combate y el [Tarot de cuatro arcanos](ENCARGO-7-FASE-4C.md).

## Qué ve Pedrito

A las 08:12 todos miran al zombie. Pedrito mira a la mujer de rojo que, aun asustada, le ofrece el café. Esa elección cuenta quién es. En la plaza escucha a la periodista cuando el estudio la abandona. Cuando se corta la cadena, él mismo se asusta y busca que el otro se sienta acompañado.

Habla de tú, a una sola persona. Frases breves. Puede reírse de sí mismo. Dejar que el gesto termine el chiste. Reservar el afecto para momentos concretos. Cuando interpreta un símbolo, parte de algo visible o audible. No transformar el diálogo en una sucesión de horóscopos.

- **Familia.** La empaná guardada a las 13:05 encuentra a su visita en La Cuartas. El titular explica el remate aunque el jugador haya omitido la intro.
- **Tarot.** La Torre de la baraja de Pedrito contrasta con la votación por un feriado. El chiste funciona sin explicar el arcano.
- **Sueño.** En BCD reconoce tres notas bajo el ruido. Haberlas soñado es su interpretación. No adelanta el destino, la causa de la infección ni una certeza sobrenatural.
- **Extra.** Antes de oír al agricultor, pide escuchar a la señora. Si la reconoce tras la transmisión, la sorpresa reemplaza la duda. Respetar las dos lecturas. No atribuir el brote a una causa demostrada.

## Referencias consultadas

Estas fuentes orientan al equipo. Las líneas de Pedrito son ficción original del juego. La abuela, el sueño y los comentarios no son citas ni anécdotas atribuidas a Pedro Engel. No llevar su nombre ni las imágenes de prensa al juego.

- [La Tercera, entrevista en Culto](https://www.latercera.com/culto/2018/12/19/pedro-engel-entrevista/). Interpretación de sueños, espiritualidad y atención a la otra persona. Aplicación en el televisor 3.
- [La Tercera, Reportajes](https://www.latercera.com/reportajes/noticia/la-cabeza-pedro-engel/720635/). Cercanía con quien está del otro lado de la cámara y humor frente a las críticas. Aplicación en la mirada cómplice y el diálogo directo.
- [T13, encuentro sobre los lazos familiares, junio de 2025](https://www.t13.cl/noticia/tendencias/como-reparar-mi-familia-hoy-pedro-engel-cuando-como-comprar-entradas-19-6-2025). Símbolos cotidianos y reparación de vínculos. Foto consultada para la media sonrisa y las manos relajadas.
- [La Cuarta, entrevista de Guido Macari, diciembre de 2025](https://www.lacuarta.com/espectaculos/noticia/pedro-engel-sobrevivio-y-ahora-se-reinventa-aunque-su-cuerpo-cambio-me-pude-haber-muerto-y-no-era-mi-hora/). Serenidad, humor y relación afectuosa con la muerte. Retrato de Mario Téllez consultado para la postura. Conservar la bufanda roja del juego.

## Montaje futuro de 03-G

PNG RGB de 2048 × 512. Cuatro celdas de 512 × 512 con origen vertical cero. Índice desde uno en el JSON. Una reacción fija por comentario.

| Celda · origen x | Expresión | Noticias | BCD | Quiosco |
|---|---|---|---|---|
| 1 · 0 | Sonrisa serena, mano al corazón | turno, fonderos | ajuste | mercurio, segunda |
| 2 · 512 | Risa franca, hombros bajos | — | — | cuarta, siglo, yahora |
| 3 · 1024 | Duda cómplice, palma hacia arriba | congreso, anuncio, estudio | repite | tercera, planb, zelm, insolito sin tele |
| 4 · 1536 | Susto, mano abierta para proteger | plaza, cadena | uno | insolito con tele |

1. Tras la aprobación de Simón incorporar 123 una vez a la fase 3 del [plan técnico](../../plan/INTEGRACION-7.md). No añadir una etapa ni tocar otras voces. Los textos reemplazan solo el cuerpo del comentario. Mantener titulares, chat, rótulos, tiempos, botones y lectura accesible.
2. Para los derivados separar las cuatro celdas, reducir cada una a 192 × 192 y conservar las primeras 163 filas. Exportar WebP sRGB a calidad 90. Los cuatro ejemplos de `vista-pedrito` suman 36 554 bytes. No servir la lámina completa. En `.h-ctx.fija img` conservar 86 × 73 de diseño, ajuste cover y posición 50 % 0 %.
3. Antes de construir la página en `game/historia.js`, resolver la línea solo si el luchador seleccionado es Pedrito. Excluir expresamente `NADIE`, que también usa el id `pedrito`. Usar escena e id, nunca el índice. Para `insolito`, consultar `vioTele` al abrir el extra con la condición existente. Solo la página `uno` marca esa transmisión. Conservar la intervención especial de Falsate.
4. Entregar a `comenta` el texto de la fila y el retrato correspondiente. Evitar reemplazos globales de texto. Si falta una fila, mantener texto y cara habituales. Si falla la imagen, mantener la línea y volver al retrato base. Descartar cargas tardías tras cambio de página. Para revertir, desactivar el conjunto de Pedrito.
5. Antes de marcarlo integrado probar también narrador sin selección, Falsate, regreso al quiosco, salto de intro, imagen fallida y cambio de personaje. Ejecutar historia, rótulos y controles del plan.

## Evidencia y límites

Prueba local en Chromium con sustitución en memoria sobre B153. Se probaron las 20 líneas en 844 × 390 y 640 × 360, con movimiento reducido en el segundo tamaño. Se comprobaron las dos ramas del extra, el área de texto, el retrato y las posiciones de los botones. En los 40 casos el comentario cabe dentro de su caja. Se capturaron seis escenas por tamaño. Las dos últimas filas de la lámina comparan la primera propuesta con la revisión.

A 47 × 40 px se recorta la parte baja del medallón y apenas asoma la palma de la duda. La ceja elevada y la sonrisa llevan ese gesto. Comprobarlo en un teléfono después del montaje. Esta prueba no integra la selección de textos en el motor. No se grabó audio ni se publicó un cambio del juego.
