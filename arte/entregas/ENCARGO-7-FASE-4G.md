# 18Z · 4G · Gestos de Tatán

[120 · Original](tatan/gestos.png) · [Comparación con B152](FASE-4G-TATAN.webp) · [Retrato base](../../assets/f-tatan.webp) · [Traspaso a Claude](TRASPASO-CLAUDE-7.md)

Simón aprobó la hoja 119 de La Mon. La 120 corresponde exclusivamente a Tatán y espera su revisión individual. El PNG es una tira RGB de 2048 × 512 con fondo dorado. Cada celda mide 512 × 512. La aureola pertenece al retrato en las cuatro celdas. No añadir una segunda desde el motor de pelea. El selector, el marcador y el poder de Tatán siguen usando sus recursos actuales.

## Elegir una reacción por intervención

Usar el identificador del personaje `tatan` y el de la página de `game/historia.js`. Las celdas se cuentan desde uno. No reproducir la tira como un ciclo. El gesto debe aparecer junto con el comentario y permanecer fijo mientras se lee.

| Celda · x | Intención | Noticias | BCD | Quiosco |
|---|---|---|---|---|
| 1 · 0 | Sonrisa segura, mirada al frente | turno, fonderos | ajuste | mercurio, planb |
| 2 · 512 | Risa franca, ojos cerrados | estudio | — | cuarta, siglo, yahora |
| 3 · 1024 | Duda irónica, ceja en alto y labios torcidos | congreso, anuncio, plaza | repite | tercera, segunda, zelm |
| 4 · 1536 | Susto, mirada abierta y mandíbula caída | cadena | uno | — |

Para `insolito`, si ya vio la tele y reconoce a la señora del agricultor, usar 4. Si remata con el chiste del hambre, usar 2. Conservar las frases y su condición actual. Mantener el retrato habitual para páginas sin asignación, cargas fallidas y cualquier otro uso.

## Recorte reproducible del lote 03-G

1. Cortar cada celda sin sangrado de las contiguas. Reducirla a 180 × 180. Extender los bordes laterales 6 px por lado replicando la columna exterior, sin estirar la cara. Conservar las 163 filas superiores. Exportar cada recorte a WebP sRGB de 192 × 163 con calidad 90. Queda espacio para la aureola y la mandíbula en el mismo encuadre. El paquete de revisión incluye los cuatro derivados de prueba en la carpeta `vista-tatan`, numerados de 1 a 4. El original del repositorio es la fuente canónica.
2. En `comenta`, conservar el tamaño de diseño de `.h-ctx.fija img` en `historia.css` (86 × 73). Usar ajuste cover con posición 50 % horizontal y 0 % vertical solo para estas imágenes. No aplicar la alineación de La Mon al original cuadrado de Tatán. No modificar el tamaño del texto, los mandos ni las transiciones.
3. Decodificar el recurso antes de sustituir la imagen y verificar que la página siga abierta con el mismo personaje e identificador. Si no está listo, usar el retrato existente. No entregar el maestro al móvil. No cambiar el encuadre de otros personajes ni las manos de la nota.
4. Antes de integrar, comprobar cambio rápido de página, salto del reportaje, regreso al quiosco, pérdida de una imagen y cambio de luchador. Probar con movimiento reducido. Ejecutar historia y rótulos además del control gráfico. Para revertir, retirar el mapeo de Tatán y conservar el retrato anterior.

## Evidencia

En Chromium local se comparó B152 con una sustitución del retrato en memoria, deteniendo la escena para la captura. Se probaron fonderos, yahora, congreso y uno. Se midió la caja antes y después en 844 × 390 (62,1 × 52,7 px) y 640 × 360 (47,1 × 40,0 px). Las ocho comparaciones mantuvieron su posición y dimensiones. Los cuatro WebP de prueba suman 36 430 bytes. Las demás asignaciones son propuestas.

A 47 px se percibe mejor la ceja que el giro de los labios. En el susto hay poco margen bajo el mentón. Verificar en el teléfono físico que el radio del marco no recorte la aureola y que el cambio de página no muestre el gesto anterior. Las capturas no acreditan integración, aprobación ni despliegue.
