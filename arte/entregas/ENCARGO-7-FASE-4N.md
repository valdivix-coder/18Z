# 18Z · 4N · Falsate recibe los Rayos

[Ilustración transparente](falzate/entrada.png) · [Dos pantallas y el contacto](falzate/entrada-comparacion-4N.webp) · [Prueba de movimiento](falzate/entrada-prueba-B157.mp4) · [Ritmo aprobado de La Mon](ENCARGO-7-FASE-4M.md) · [Poder 116](falzate/poder.png) · [Guía de rótulos](franjas-poderes.json)

**En revisión de arte.** La Mon tiene aprobado el ritmo 4M.2. Falsate es la segunda prueba local. Su retrato de entrada es un suplemento a los 163 dibujos. No sustituye la hoja 116, el retrato de selección, los gestos 125 ni el arte del Semanario. No incluirlo en los totales del motor ni en producción sin autorización.

## Dirección

La mirada agradece la llegada de la energía. En la franja la palma recibe la luz. Al mismo tiempo, en el cuerpo jugable una mano va al pecho y la otra alza el índice. La descarga de la calle nace del índice de las poses 4 y 5. Nunca nace de la franja. Las hebras y sus chispas viajan hacia el centro de la palma sin cubrir los dedos. Esta convergencia diferencia a Falsate del gesto de autoridad propuesto para El Toño incluso en escala de grises.

## Montaje para Claude Code, sujeto a autorización

- Aplicar solo con el identificador interno `falzate` y habilidad `rayo`. Mostrar «Falsate» y «Rayos» en capas de interfaz. Jamás activar solo por habilidad. Cargar únicamente al elegirlo. Original RGBA 2172 × 724, proporción 3:1, cara a la derecha. Derivado de la prueba WebP 1296 × 432 a calidad 93, 149 590 bytes. No cargar vídeos, documentación, PNG maestro ni comparativas en el juego.
- Usar las reglas de área, prioridad, máscara diagonal, cancelación y reloj de 4M.2. En coordenadas de pantalla 960 × 540, origen (480,108), ancho 960, altura segura A de 90 a 135. Si falta altura, omitir. En la prueba A = 118. Área local x −480…480, y 0…120. Escalar verticalmente por A/120. La cara y la mano forman una sola pieza, sin deformar las facciones por separado. Invertir el conjunto hacia el rival y restaurar el sentido de lectura para los textos.
- Arrancar una vez en carga 38. Usar k = 0…35. Revelado 0–6, lectura 7–30, salida 31–35. Contar por pasos de simulación. Los últimos dos cuadros coinciden con los pasos 1 y 2 del poder. El paso 3 ya no lleva franja. Nunca aumentar el tiempo de carga, retroceso o congelación para que se lea.
- Con a y s de la máscara 4M.2, desplazamiento horizontal d = −125(1−a) + 20k/35 − 12 + 107s. Situar el retrato en (−464+d,−25) a 552 × 184. Núcleo en (−45+d,39). Contra el fondo azul noche #0B1033, usar verde petróleo #065548 y jade #008475, filo menta #9DFEC4. Al fondo tres órbitas finas y cinco filamentos. Sobre cada uno una chispa avanza desde fuera hacia el centro en 13 pasos, con 3 pasos de desfase entre hebras. Dibujar el retrato por delante. Solo el centro marfil queda en primer plano. El halo crece de 35 a 83 unidades entre k=4 y k=28, con centro fijo relativo a la mano. Sin iluminación intermitente de pantalla completa.
- Bungee 63 para RAYOS, placa 21 para FALSATE. Centro (239,66) durante lectura, con la misma aceleración y sesgo de 4M.2. Contorno #040921 de 10, sombra #127368. Degradado #FFFFE4, #DEFFB4, #8FFF87, #19FFC0. Sin texto en el PNG. Cachear el fondo fijo y el rótulo si se integra.
- Cancelación inmediata por giro, movimiento, daño, interrupción, pausa o pérdida de foco. Sin reentrada durante la misma carga. Omitir con movimiento reducido, retrato pendiente de decodificar, HUD superpuesto o espacio insuficiente. Al desactivar la capa debe quedar intacto el rayo original.

## Cómo revisar

El vídeo mudo muestra B157 local sin franja, luego la propuesta a la derecha (2,12 s) e izquierda (4,23 s), y ambas repeticiones al 25 % (6,35 s y 10,42 s). Son capturas renderizadas a cadencia fija. No es una medición de rendimiento en dispositivo.

Se prepararon tres enemigos y controles táctiles en Chromium. De los 127 pares por orientación, solo difieren los cuadros 37–72 contando desde cero. En el cuadro 73 las vidas pasan de 99/99/99 a 99/63/63. El enemigo a la espalda queda intacto. Las capturas del impacto coinciden con la base. Sin franja con 89 unidades libres, recurso ausente o movimiento reducido. Al forzar giro, movimiento o liberación anticipada en el cuadro 61, se retira ese mismo paso. Sin cambios en el motor.

En la vista corta el gesto de la mano se lee mejor que las órbitas. Antes de integrar comprobar en teléfono físico la legibilidad del rostro en el límite de altura, el coste de las transparencias, la pausa, el retorno y la alternancia entre los dos luchadores con Rayos. Si cuesta leer, quitar primero órbitas y partículas, sin prolongar el poder.
