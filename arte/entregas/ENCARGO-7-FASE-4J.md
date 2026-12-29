# 18Z · 4J.3 · Pedrito siempre cuida

[Hoja 123](pedrito/gestos.png) · [Comparación con B153 y con la primera propuesta](FASE-4J-PEDRITO.webp) · [20 comentarios](pedrito/comentarios.json) · [Retrato aprobado](../../assets/f-pedrito.webp) · [Traspaso](TRASPASO-CLAUDE-7.md)

Revisión para Simón. Sustituye las propuestas 4J y 4J.2, tanto en ilustraciones como en comentarios. Mantener una sola hoja 123 y esperar su aprobación. El archivo de texto es material editorial para Claude. No suma otra pieza al manifiesto. Conservar sin cambios el selector, el marcador, la nota, la guardia en combate y el [Tarot de cuatro arcanos](ENCARGO-7-FASE-4C.md).

## Regla permanente de personaje

Pedrito es un guía espiritual compasivo en toda situación, también con los zombies. Antes de cerrar cada intervención, identificar a quién ve sufrir y cómo lo acompaña. Puede escuchar, dar espacio, advertir, pedir ayuda o recordar con cariño. Si la línea se ríe del miedo, del hambre, de la soledad o de alguien contagiado, rehacerla.

- **Ante el peligro** reconoce su propio miedo y actúa. La palma alzada advierte. La mano tendida invita a acercarse. Si se defiende, su intención es abrir camino y proteger. Nunca festeja el dolor ni remata con una burla. Conservar las mecánicas y el Tarot aprobados.
- **Ante los zombies** sigue viendo personas. En El Siglos se pregunta si también estarán asustados. En el extra quiere escuchar a la señora en las dos variantes, sin culpar a la familia ni confirmar el origen del brote.
- **Ante la incertidumbre** ofrece compañía sin prometer que todo saldrá bien. Las tres notas de BCD evocan un sueño y una posible llamada de auxilio. La Torre del tarot le hace pensar en quien pudo quedar atrapado. No adelantar el destino.
- **Ante una ocasión para el humor** sonríe al recordar a su abuela. A las 13:05 ella guardaba una empaná para quien viniera con hambre. En La Cuartas le abriría la puerta incluso al que volvió. La gracia está en que siempre hay sitio en esa mesa.

Aplicar también en futuros comentarios de combate, derrota, noticias y transiciones. Si falta la línea de Pedrito, no heredar automáticamente una broma de otro personaje. Conservar las pistas necesarias para avanzar. Proponer una frase compasiva y pedir revisión antes de integrar la escena. En este corte se entregan únicamente las 20 variantes del archivo adjunto.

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
| 1 · 0 | Serenidad, mano al corazón | turno, anuncio | ajuste | mercurio, segunda, planb, zelm |
| 2 · 512 | Sonrisa breve al recordar a su abuela | fonderos | — | cuarta |
| 3 · 1024 | Preocupación, cejas alzadas al centro y mano tendida | congreso, estudio | repite | tercera, siglo, yahora, insolito con y sin tele |
| 4 · 1536 | Alerta protectora, palma alzada | plaza, cadena | uno | — |

1. Tras la aprobación de Simón incorporar 123 una vez a la fase 3 del [plan técnico](../../plan/INTEGRACION-7.md). No añadir una etapa ni tocar otras voces. Los textos reemplazan solo el cuerpo del comentario. Mantener titulares, chat, rótulos, tiempos, botones y lectura accesible.
2. Para los derivados separar las cuatro celdas, reducir cada una a 192 × 192 y conservar las primeras 163 filas. Exportar WebP sRGB a calidad 90. Los cuatro ejemplos de `vista-pedrito` suman 36 662 bytes. No servir la lámina completa. En `.h-ctx.fija img` conservar 86 × 73 de diseño, ajuste cover y posición 50 % 0 %.
3. Antes de construir la página en `game/historia.js`, resolver la línea solo si el luchador seleccionado es Pedrito. Excluir expresamente `NADIE`, que también usa el id `pedrito`. Usar escena e id, nunca el índice. Para `insolito`, consultar `vioTele` al abrir el extra con la condición existente. Solo la página `uno` marca esa transmisión. Conservar la intervención especial de Falsate.
4. Entregar a `comenta` el texto de la fila y el retrato correspondiente. Evitar reemplazos globales de texto. Si falta una fila de estas 20, detener el montaje de la hoja hasta restituirla. Para un fallo de recurso en ejecución, mantener la pista de la escena y usar el retrato base. Si falla la imagen, mantener la línea y volver al retrato base. Descartar cargas tardías tras cambio de página. Para revertir, desactivar el conjunto de Pedrito.
5. Antes de marcarlo integrado probar también narrador sin selección, Falsate, regreso al quiosco, salto de intro, imagen fallida y cambio de personaje. Ejecutar historia, rótulos y controles del plan.

## Evidencia y límites

Prueba local en Chromium con sustitución en memoria sobre B153. Se probaron las 20 líneas en 844 × 390 y 640 × 360, con movimiento reducido en el segundo tamaño. Se comprobaron las dos ramas del extra, el área de texto, el retrato y las posiciones de los botones. En los 40 casos el comentario cabe dentro de su caja. Se capturaron doce escenas por tamaño. Las dos primeras filas comparan la revisión 4J.2 con la 4J.3. Debajo se compara B153 local con la nueva propuesta.

A 47 × 40 px se recorta parte del medallón. La mano abierta y las cejas permiten distinguir la preocupación de la calma. Revisar el matiz de la sonrisa de la abuela en un teléfono físico tras el montaje. Se usaron sustituciones locales en memoria. Esta entrega no modifica código, audio ni publicación.
