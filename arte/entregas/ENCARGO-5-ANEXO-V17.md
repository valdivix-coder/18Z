# 18Z · El caso de la lechuga

> **Actualización 1B.** [Montaje y criterios vigentes](TELEVISION-1B.md). Se recuperaron los originales y Falsate es el conductor del centro. Esta muestra sustituye las instrucciones anteriores que entren en conflicto.
### Anexo a [Encargo 5](../ENCARGO-5.md) · revisión del hilo V-17

**Decisión de Simón.** Aprobadas la muestra de alcantarilla y la pista ambiental. Esta revisión sustituye el guion anterior del derrame. El reportaje inicial sigue íntegro y sin menciones del químico. El testimonio aparece exclusivamente en una tele de BCD y en una portada del quiosquito. Simón aprobó el caso y pidió incorporar a los conductores. La miniatura actualizada está para revisión en `arte/encargo-5`. El juego publicado todavía no las usa.

[Comparación móvil con la versión actual](alameda/caso-lechuga.png) · [Prueba a 640 × 360](alameda/caso-lechuga-640.png) · [Rastro en la calle y en el Metro](alameda/derrame-v17.png) · [Entrada por alcantarilla](alameda/alcantarilla-comparacion.png) · [Dos ciclos](alameda/alcantarilla-prueba.webp)

## El chiste en dos tiempos

Viernes 17 de septiembre de 2027. En la vitrina, un agricultor asegura que algo anda mal en su parcela. Muestra una lechuga mordida. Detrás, en la puerta iluminada, se asoma alguien con un pañuelo de lunares. Más adelante, en el quiosquito, una foto en blanco y negro muestra a la mujer del pañuelo a punto de darle otro mordisco a la lechuga. El marido acaba de verla. Quien miró las teles la vio antes que él.

El caso, la edición y la emisión son ficticios. El agricultor sospecha una relación entre las lechugas y el brote. Nadie la confirma. Quedan fuera nombres de empresas, emplazamientos reales del derrame, logos, rostros de conductores, grabaciones reales y afirmaciones de que estos medios difundieron la noticia. Mantener visible el aviso de ficción. Preservar la pista de las tres notas y el camino a la Gran Fonda.

## Dos apariciones editoriales, nada más

**Inicio.** Conservar las ocho pantallas de la víspera. Nada de espuma ni de V-17 en chat, zócalos, reloj, locución o mensajes de cierre. A las 08:12 se ve el café. A las 13:05 hablan los fonderos. No anticipar la lechuga.

**Vitrina de BCD.** Al aceptar mirar, conservar el orden de `Historia.tele` en `game/historia.js`. El televisor 1 mantiene el podio vacío. El 2, id `uno`, sustituye solo la señal de Turno Noche. El 3 conserva la estática y las tres notas. Ninguna pantalla nueva ni toque adicional.

- Identificación en texto vivo «Semanario Paranormal» y «Multiverso Media · Ficción 18Z». Sección «Breves insólitos».
- Pregunta en verde ácido «¿Brote zombi en la parcela?». Atribución en blanco «Testimonio de un agricultor».
- Si se incorpora voz, el agricultor dice «Yo venía a denunciar un brote, poh. ¿Me están escuchando?». Sin imitar voces reales ni exigir audio. Guardar la causa que él sospecha para la portada.
- Comentario de La Mon «¿Vieron quién se asomó a la puerta?». Dejar a la figura inmóvil. No acercamiento, flecha ni círculo. Se puede salir inmediatamente.

**Quiosquito.** Un solo titular en el Semanario de lo Insólito, con atribución «Testimonio de un agricultor», sin bajada, sumario, otras portadas sobre el tema ni segundo chiste escrito.

> ¡LECHUGA CONTAMINADA DEJÓ ZOMBI A MI SEÑORA!

Pronuncia el titular el agricultor. En lectura accesible, anteponer «Un agricultor dice». Conservar el singular colectivo “lechuga” para entrar en 44 caracteres. La foto hace el remate. Conservar la sección Economía de La Segundas sin cambios.

Para la integración futura, ofrecer «Ver extra» únicamente al llegar a la última hoja, junto al control para volver a la calle. No cambiar el avance normal, los ocho identificadores, los logros ni los guardados. El extra no entra en la cuenta de pistas y se puede cerrar con un toque. No sustituir el cómic. Si la persona vio la segunda tele en esta sesión, comentario «¡Es la señora del agricultor!». Si se la saltó, «¡Y todavía le quedó hambre!». No deducir que vio la segunda tele por haber abierto la vitrina. Si no hay constancia, usar el segundo comentario. Las maquetas muestran el extra ya abierto, sin implementar la navegación.

**Pistas ambientales aprobadas.** En la Alameda se mantiene el hilo en la cuneta, el charco al pasar por el GAM, las gotas y «AGUA LIMPIA / ¡AHORA!» en Plaza Baquedano. En Los Héroes, afiche «V-17 / ¿ESPUMA? / DA AVISO». En Toesca, el mismo papel con «V-17 / ¿Y EL / INFORME?» escrito encima. Sin alusiones a la familia ni explicaciones adicionales. V-17 es el código de un lote industrial ficticio. Para la Gran Fonda queda reservada una gota que tiembla al sonar las tres notas. No resolver la causa en esta fase.

## Referencias y decisiones gráficas

- [Plaza Italia, Rock & Pop, registro archivado](https://archive.org/details/tele91-maor4WTt7nY?t=143) · Entre 02:23 y 02:30 la cámara se acerca al ejemplar. Hacia 03:00 se ve de nuevo la cabecera. Tomar del papel el recuadro verde, la letra condensada clara, la banda amarilla y la foto tramada. Suprimir los titulares laterales. Para el formato horizontal del juego, agrupar cabecera y titular en una franja alta. Conservar el papel crema y la impresión algo corrida.
- [Multiverso Media](https://www.instagram.com/multiversomedia.cl/) · Referencia visual de las **miniaturas**, no del estudio en vivo. [El registro del dormitorio](https://www.youtube.com/watch?v=78UBDPsZ9PM) combina verde, figura a contraluz y primer plano de reacción. [Desclasificación OVNI](https://www.youtube.com/watch?v=D9xwGx-6_SQ) usa una pregunta visual central, contornos fuertes y acentos fucsia. [Capítulo 43](https://www.youtube.com/watch?v=7DVRZLLI4Po) da protagonismo a la sección de breves. La nueva toma, las frases y la diagramación son originales. Usar texto común, sin copiar las marcas gráficas.
- [Agricultor para la pantalla](transmisiones/agricultor.png) y [foto para la portada](diarios/insolito.png) · Originales limpios RGB, 1536 × 504 cada uno. No importar las capturas con texto como fondos. La toma va en el interior de la tele, no reemplaza la plantilla calada de vitrina. Conservar ambos extremos de la imagen, en especial la figura en el umbral derecho.
- Tele en unidades de diseño de `historia.css` · Zona interior de 784 × 366. Cabecera en los primeros 36, testimonio a la derecha desde y = 36, pie de 84 abajo. Acentos lima #C4F538 y fucsia #AC106D sobre violeta #120922. Barlow18 800 en 46 para la pregunta. Mantener el barrido suave del CRT. Sin parpadeos añadidos.
- Extra de 860 × 416 · Dejar 15 arriba para las pinzas y 10 a los lados. Cabecera verde #146048 de 234 × 110. Titular de dos líneas en tinta #1D1521 sobre amarillo #F2CF60, Barlow18 800 de 55. Cortar tras «CONTAMINADA». Foto a 840 × 254 con recorte vertical centrado. Fecha y «Edición ficticia de 18Z» abajo. Comprobar a 844 × 390 y 640 × 360 con el sonido apagado.
- Control de aceptación · Localizar pañuelo, sombrero y mordisco sin ampliar. Eliminar la locución y comprobar que la escena funciona. Saltarse BCD y confirmar que el extra se entiende por sí mismo. Saltar el extra y comprobar que se conserva la salida directa a la calle, el recuento y la pista musical. La navegación se comprobará al integrar. Las dos hojas nuevas son material adicional fuera del catálogo de `herramientas/encargo.py`.

## Material ilustrado y colocación futura

Los PNG de producción están limpios. El motor compone las palabras. Las láminas, la prueba WebP y las capturas con rótulos son solo para revisión. Las ubicaciones son coordenadas de mundo de la rama actual, antes de correr la calle por la Casa Central UC. Tras esa ampliación, anclar cada pieza al hito indicado y verificar la distancia otra vez.

- [Derrame](alameda/derrame-muestras.png) · RGBA 2048 × 256. Cuatro celdas de 512 × 256 en fila. Hilo, charco con dos burbujas, gotas separadas y salpicadura. Última celda reservada para una futura tapa sin líquido dibujado. **Nunca** añadirla encima de la entrada de esta entrega.
- [Carteles](alameda/derrame-carteles.png) · RGBA 1792 × 896. Dos celdas de 896 × 896. Cartón a la izquierda, afiche de la llave a la derecha. En el cartón centrar las líneas en (448, 240) y (448, 398), ancho máximo 720. En el afiche centrar el código en (448, 138) y el mensaje en (448, 632) y (448, 725), ancho máximo 490. Tinta ciruela oscura sobre papel crema. Código en crema sobre rojo. Doblar texto antes de achicarlo.
- En la Alameda, usar un solo rastro por vista, detrás de los pies, por encima del pavimento. Opacidad 83 %. Hilo en (1988, 484) y gotas en (7038, 484), cada celda centrada a 135 × 65. Reservar el charco de 104 × 52 para el tramo del GAM, 150 unidades antes del centro de fachada, y = 483. No invadir el frente de La Moneda, el tarro ni las escaleras. Cartón en (7024, 297), 142 × 142, giro de −3°. Apoyar el palo detrás de la valla.
- En la captura de 844 × 390 de Los Héroes el papel ocupa unos 60 × 85 px desde (652, 127). Anclarlo a la pared y recortar el margen transparente. Aplicar al fondo que efectivamente se carga, sin alterar la señalética. En la vista pequeña importa reconocer la llave y el código. La frase inferior es secundaria.
- Separar los verdes con forma y valor. Líquido a ras de piso con borde berenjena, centro oliva, reflejo amarillo ácido y dos burbujas. Nada de aura circular, destellos, parpadeo, partículas sostenidas ni rebote de objeto recogible. Ningún efecto en vida, velocidad, armas, rutas, colisiones o guardados.

## Muestra 4 · Entrada por alcantarilla

[Hoja](alameda/entra-alcantarilla.png) · RGBA 2048 × 1280. Cuatro columnas y dos filas de 512 × 640. Oficinista arriba, obrero abajo. Ambos hacia la izquierda. Ancla (256, 600), altura de referencia 440. La última silueta deriva de la caminata vigente. En las posiciones actuales (2130, 440), (7180, 440) y (8530, 446) conservar al oficinista. El obrero de Plaza Baquedano es una prueba de arte, no una orden de cambiar el reparto.

| Pasos a 60 Hz | Dibujo | Lectura |
|---|---|---|
| 0–23 | 1 o 5 | La tapa se ladea. Mantener el golpe de fierro en el paso 3. |
| 24–33 | 2 o 6 | El brazo cruza el borde. Respetar el inicio de vulnerabilidad actual. |
| 34–52 | 3 o 7 | Una mano carga el peso sobre el aro y la otra busca apoyo. |
| 53–65 | 4 u 8 | Primer paso fuera de la boca. En 66 retomar la caminata del juego. |

La tapa y la boca ya están dibujadas con el cuerpo. En el futuro reemplazar solo el dibujo de esa entrada en `game/entradas.js`. Omitir la segunda tapa, el recorte de `postura` y el cuerpo normal mientras se ve la celda. En la maqueta, escala = altura proyectada del actor / 440, ancla tres unidades sobre el punto de aparición. Voltear todo el conjunto si cambia el lado. No variar las reglas de impacto, sonidos, sombra ni reloj.

[Piezas de continuidad](alameda/alcantarilla-piezas.png) · RGBA 1536 × 256. Tres celdas de 512 × 256. Tapa cerrada, boca y tapa inclinada. Al salir o interrumpirse la pose, dejar el hierro en su sitio independientemente del cuerpo. Conservar el retorno existente de los pasos 72 a 106. Comprobar que hay una sola tapa al pausar, golpear en 24, vencer antes de 66 o entrar con movimiento reducido.

**Prueba de aceptación.** Comparar el paso 41 al mismo tamaño de teléfono. Revisar la salida a ambos lados con controles, que los zapatos no patinen al entregar el paso a la marcha y que el charco no se confunda con botín. La prueba animada muestra los cuatro dibujos durante 1,10 s por variante con cámara fija. El cierre y las interrupciones quedan para la integración. Verificar también sin sonido, en escala de grises y con el chat omitido. El relato principal debe entenderse sin leer ningún cartel.

**Cierre de la fase 1.** [La Mon con guitarra acústica](lamon/guitarrazo.md) ya tiene su muestra. Esperar el visto bueno de Simón antes del reportaje completo.

## Miniatura de la segunda tele · revisión con conductores

Usar [los tres conductores](transmisiones/conductores.png) encima de la toma. Es una capa RGBA de 850 × 838 sin palabras. Los tres son personajes ficticios, según la regla de reparto del encargo. Se inspiran en la distribución y las reacciones del panel del programa. El de arriba observa, el de abajo a la izquierda se sorprende y el de la derecha le comenta algo al otro. Todos miran al agricultor.

En el área de 784 × 366 de la pantalla, el testimonio empieza en x = 177, y = 36, a 625 × 238. Recortar los últimos 18 a la derecha dentro del marco. Sobreponer el panel de 259 × 245 desde (0, 36) con corte desde el extremo superior derecho al 86 % del ancho abajo. Fondo violeta con rayos magenta y un filo fucsia de 4. Alinear el trío a la izquierda con 220 de ancho y 19 de margen inferior dentro del panel. El rótulo «Breves insólitos» cierra el borde inferior. Respetar las tres caras, el mordisco de la lechuga y la silueta de la puerta. Mantener la segunda tele en una única pantalla. Sin nuevo audio ni intervención en el reportaje.
