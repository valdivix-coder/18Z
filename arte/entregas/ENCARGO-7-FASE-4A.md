# Encargo 7 · Fase 4A · Lanitas

[Comparación con B152](FASE-4A-LANITAS.webp) · [Hoja aprobada](tiaevelyn/hoja.png) · [Notas del personaje](tiaevelyn/notas.md)

Cuatro originales PNG con transparencia para revisión de Simón. La comparación usa la versión local de la rama de arte a 844 × 390. En la columna derecha se sustituyó el dibujo en memoria. La B152 publicada sigue con el poder provisional. Las capturas representan momentos seleccionados, no una grabación de la partida.

## La idea

La Tía Evelyn busca en la bolsa como si fuera a tejer y baja la rodilla como si jugara palitroques. Sale primero la rosada. La violeta sigue en la mano izquierda hasta el segundo movimiento. La tercera aparece al desenrollarse la hebra de adelante. Se lleva una mano a la oreja para escuchar el golpe y vuelve a recoger el hilo. El cambio de color y la caída permiten seguir la acción incluso sin sonido.

## Para integrar tras la aprobación

- [poder.png](tiaevelyn/poder.png) · 4 × 2 celdas de 768 × 640. Pivote en (384, 600), escala de referencia de 440 de alto. Las celdas 1 y 2 son la carga. Usar la 3 en los pasos 1–3, la 4 en 4–6, la 5 en 7–10, la 6 en 11–15, la 7 en 16–19 y la 8 en 20–23. Regresar a la guardia habitual. No dibujar además el ovillo provisional que flota junto al puño. El extremo del zapato delantero está en x 566 en las tres poses bajas.
- [poder-efecto.png](tiaevelyn/poder-efecto.png) · 4 × 2 celdas de 1024 × 640. Pivote (128, 450). Escala 0,4 por la escala de profundidad del suelo. Reflejar respecto de ese pivote. El efecto se ancla al origen del ataque, sin seguir al personaje. La muestra usa los primeros cinco cuadros para las edades 0 a 4 y los tres restantes para 5–14, 15–26 y 27–45. Atenuar como en el juego al final. Con movimiento reducido, usar la composición estable con las tres madejas y sin rebote.
- [madeja.png](tiaevelyn/madeja.png) · 4 × 2 celdas de 512. Una vuelta en ocho pasos de 45 grados, sin repetir el primero. Usar como detalle o como alternativa para dibujar cada madeja con las trayectorias actuales de Poderes.rueda. La lámina completa ya incluye los ovillos. No duplicarlos. Mantener el contraste de la fibra al reducir y conservar el código de color rosa, lavanda y turquesa.
- [enredo.png](tiaevelyn/enredo.png) · 3 × 1 celdas de 512. Centro del torso, en las coordenadas locales de quien cae. La prueba coloca el centro en (0, −0,53 × alto), gira un cuarto de vuelta en sentido antihorario y utiliza un lado de 0,68 × alto antes de aplicar la rotación del cuerpo. Quedan libres la cabeza y los zapatos. Usar el primer cuadro con más de 28 pasos restantes de lana, el segundo hasta 13 y el último desde 12. Desvanecer al levantarse.

Mantener la lógica existente. Un solo impacto de 30, alcance 205 hacia adelante y tolerancia de 45 a cada lado en profundidad. No sumar impactos por madeja ni aplicar enredos a jefes. El arte hacia la izquierda se refleja en conjunto. No guardar estados nuevos.

## Verificación y límites

Pasaron las cuatro hojas por el validador del proyecto. Se comprobó además el alfa de cada celda de efecto dentro de la franja de la plantilla y los pies de las ocho poses a 600. En la comparación hacia ambos lados el primer zombie recibió 30 por lanzamiento y el segundo, fuera de alcance, mantuvo sus 200. El control de tamaño y el montaje en Chromium no sustituyen una prueba de movimiento continuo en un teléfono.

La transición desde la cesta hasta las dos palmas es la más brusca. En una pantalla pequeña conviene revisar también el paso de la mano a la madeja rosa con el destello de impacto activo y la claridad de los hilos sobre fondos claros. Evitar alargar el ataque para corregirlo.

Encargo de arte al 90,2 % por archivos, 147 de 163. Fase 4 al 77,8 %, 56 de 72. Faltan las tres hojas de Lluvia de billetes, dos de Tarot, la guitarra, las dos hojas de Rayos, siete hojas de gestos y la entrada de La Mon.
