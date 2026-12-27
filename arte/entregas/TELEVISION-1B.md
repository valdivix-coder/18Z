# 18Z · Televisión 1B

**Para aprobación de Simón.** Montaje de arte en Chromium local sobre [B145](https://github.com/valdivix-coder/18Z/commit/58e05e8d23a6997a93fdc9a169e96f4fb1bff2ff). Los archivos del juego siguen intactos. La parte superior de cada comparación muestra el juego de esa revisión. La inferior muestra la propuesta en la misma interfaz. [Informe de una página](informe-television.pdf).

## Las 13:05 · segundo canal del reportaje inicial

[Vídeo de cuatro segundos](noticias/1305-prueba.mp4) · [Ver la parrilla animada](noticias/1305-detalle.gif) · [Comparar a 640 × 360](noticias/1305-comparacion-640.png)

![Antes y después a 844 × 390](noticias/1305-comparacion-844.png)

Se recuperaron los dos originales. El parque a plena luz y el cocinero que sigue trabajando después de convertirse cuentan el chiste. Conservar «Con virus o sin virus, abrimos». La denuncia del agricultor no se anticipa aquí.

1. En la página fonderos de Historia.intro, colocar [fondo](noticias/1305-fondo.png) y [gente](noticias/1305-gente.png) con el mismo centro y origen superior. Ambos miden 3200 × 1350, proyectados a 1280 × 540 en el marco de noticias. El acercamiento h-lento afecta únicamente al parque. Dejar fija la gente y retirar las dos figuras genéricas de esta página para mantener un solo cocinero. Conservar la escena anterior como respaldo si faltan las capas.
2. Situar [brasas](noticias/1305-brasas.png) sobre la imagen de gente y debajo de los gráficos del canal. En el lienzo de 3200, el rectángulo empieza en (1207, 380) y mide 480 × 192. En el de 1280, empieza en (482,8, 152) y mide 192 × 76,8. Anclarlo a la parrilla, sin el zoom de fondo. No añadir otra capa fija de humo. [Hoja técnica original](noticias/1305-BRASAS.md).
3. Leer 8 columnas y 6 filas, celdas de 160 × 64, a 24 cuadros por segundo en bucle. Pausar al ocultarse, congelar en el primer cuadro con movimiento reducido y liberar al salir. La muestra de 96 cuadros recorre dos ciclos controlados. No acredita la velocidad de un celular real ni la sincronización de audio.
4. El humo es tenue en el cielo claro. Antes de subir su opacidad, comprobar en un teléfono que no se tapa la mano que gira el anticucho. Mantener las llamas pequeñas.

## Semanario Paranormal · segundo televisor de BCD

[Comparar a 640 × 360](transmisiones/BCD-comparacion-640.png) · [Panel transparente de conductores](transmisiones/conductores-falsate.png)

![Antes y después a 844 × 390](transmisiones/BCD-comparacion-844.png)

**Falsate es la misma persona en el selector, el combate y el programa.** Usar el mismo identificador interno `falzate`. Se reutilizó la imagen jugable de assets/p-falzate.webp, sin redibujar su cara. Conservar el gorro, los lentes, la barba y el alien verde. La mesa tiene tres conductores, sin un cuarto invitado. El panel anterior sigue disponible como respaldo.

La composición recoge dos referencias de miniaturas de Multiverso Media, [Dormitorio](https://www.youtube.com/watch?v=78UBDPsZ9PM) y [Desclasificación OVNI](https://www.youtube.com/watch?v=D9xwGx-6_SQ), revisadas en el material visual recopilado. De la primera recoge el blanco y verde ácido sobre la escena nocturna y la silueta en la puerta. De la segunda, las tres reacciones agrupadas, el contorno y el objeto reconocible. Se adapta al marco panorámico de BCD. Sin logotipos. El agricultor, la lechuga mordida y la mujer del pañuelo siguen siendo la noticia ficticia.

- Mantener el id uno, la segunda tele de tres y el marco de 784 × 366. Reutilizar la toma de la parcela. En el panel magenta existente colocar conductores-falsate.png de 850 × 838 a 221 × 218, alineado a la izquierda, 18 px sobre la base. Conservar Breves insólitos y Ficción 18Z. No hornear letras en el archivo.
- Titular vivo de cinco palabras. «¿BROTE ZOMBI» en blanco crema y «EN LA PARCELA?» en verde #B8FF30. En el marco de 784, usar Barlow18 800 inclinada, 56 px, interlineado 1,04, espaciado de −0,02 em, rotación de −1,2 grados y trazo oscuro de 6 px detrás. Pie desde y 270, atribución a 23 px. No mover el titular sobre las caras.
- Una sola variación de texto propuesta al elegir a Falsate, «¡Ese soy yo! ¿Vieron quién se asomó?». Los demás conservan «¿Vieron quién se asomó a la puerta?». Sin diálogo adicional ni otro toque. Conservar el extra del quiosco y las tres notas de la tercera señal.
- La textura del luchador original es algo más suave que la de sus compañeros. Revisar al tamaño final antes de retocar. Preservar su rostro aprobado.

## Evidencia para integración

- Se verificaron en el visor de B145 las transiciones turno → fonderos → congreso y la segunda señal de Historia.tele → ajuste. Se compusieron las capas en memoria. Sin errores de página ni de recursos durante la prueba. En 640 × 360 con movimiento reducido, dos capturas con el efecto en pasos distintos difieren en cero píxeles. Pendientes la prueba en dispositivo, la pausa real al ocultar el juego y la visita desde la calle después de incorporar las capas al motor.
- En B145 sin modificar, historia 91, láminas 40 y ritmo 16 pasaron. La prueba de poderes se detiene en pruebas/test-poderes.py, línea 106. Reproducción independiente desde la partida de La Mami con índice 4. Después de caminar a la derecha siguen tres rivales en c5780, sin duelo y sin jefe. La prueba consulta la x del jefe inexistente. Para el integrador, vencer primero ese cerco en la preparación y verificar que se inicia el duelo antes de medir el daño. Conservar las aserciones y no saltarse enemigos en el juego.
- El validador de ilustración acepta ambos originales de las 13:05. En la revisión general persiste el aviso previo de celdas semejantes de la estatua, enumerada en dos fases. El panel de la tele y el atlas son complementos fuera del catálogo. No publicar como versión aprobada ni mezclar a main.
