# Encargo 7 · Fase 4C · El Tarot de Pedrito

[Comparación a 844 × 390](FASE-4C-PEDRITO.webp) · [Cuerpo aprobado](../../assets/combate-pedrito.webp) · [Tatán antes del ajuste](FASE-4B-TATAN.webp)

La última indicación de Simón reemplaza los cinco arcanos chilenos por cuatro clásicos. Mandan la silueta de los naipes y la lectura del golpe. Las primeras diez filas comparan la B152 local con la propuesta. Las dos últimas comparan el arte de Tatán de 4B y 4C. Las capturas son instantes seleccionados con sustitución del dibujo en memoria. No se ha modificado la versión instalada.

## Dos hojas para Pedrito

- [poder.png](pedrito/poder.png) · Ocho celdas de 768 × 640, cuatro por fila. Pivote (384, 600), altura 440. Reflejar el cuerpo entero según la orientación. Mantener las cartas de carga en la mano del dibujo hasta la tercera pose. La cuarta suelta el abanico con la palma vacía.
- [cartas.png](pedrito/cartas.png) · Ocho celdas de 512 × 512, cuatro por fila. En la fila superior van El Sol, La Luna, La Estrella y La Torre. En la inferior van el dorso, el contacto y dos estelas. La celda de contacto ocupa el espacio que liberó el quinto arcano. Ninguna carta tiene texto o número.

| Cuerpo | Momento del poder | Lectura |
|---|---|---|
| 1 y 2 | Carga | Baraja con una mano y acerca una carta a la cara. |
| 3 | Pasos 1 a 3 | Cruza el antebrazo y abre tres cartas junto al hombro contrario. |
| 4 | Pasos 4 a 6 | Extiende la mano hacia el objetivo. Los naipes salen de la palma. |
| 5 y 6 | Pasos 7 a 15 | Baja la muñeca. La bufanda vuela hacia atrás. Mira dónde cayeron. |
| 7 y 8 | Pasos 16 a 23 | Se ajusta la bufanda y recupera la guardia con una carta. |

## Para integrar tras la aprobación

1. Respetar las ventanas existentes. Usar la edad del proyectil desde el lanzamiento para el vuelo. La vuelta a guardia no interrumpe el recorrido.
2. Mantener tres cartas visibles por tirada. Rotar la primera cara una posición por lanzamiento y mostrar las dos siguientes en orden circular. Solo cambia la ilustración. Empezar con Sol, Luna y Estrella. La segunda mano lleva Luna, Estrella y Torre. El sentido del disparo es independiente de la elección.
3. En la prueba el abanico nace en la palma, cerca de (94, −136) respecto de los pies en coordenadas del mundo para el tamaño ensayado. Usar el anclaje de la mano cuando cambie la escala. Abrir el abanico hasta ±31 en vertical y retrasar 22 las dos cartas laterales. El centro desciende a −99. Hacer coincidir el frente con la trayectoria del juego a más tardar en el paso 22. Tamaño de celda en vuelo de 32 a 41, incluido el margen. Reflejar el desplazamiento y las estelas sin voltear los dibujos de los arcanos.
4. Alternar las dos estelas cada tres pasos desde el tercero. Usar la chispa de la celda 6 únicamente en el destello de contacto del Tarot. Aprovechar su ubicación y duración actuales. En movimiento reducido mantener las cartas quietas en su orientación, sin alternancia de estela.
5. Mantener un solo proyectil lógico y el registro de blancos tocados. El juego ya causa 48 puntos por zombie alcanzado, velocidad 445, largo 620 y tolerancia de profundidad de 32 por lado. No multiplicar por tres ni sumar daño por la chispa. El balance queda para otra revisión.

## Tatán · Estallido de llegada

En [poder-efecto.png](tatan/poder-efecto.png) solo cambian las celdas 3 y 7. Cada fajo se abre como una estrella dorada y deja ver tres billetes. Usar esas celdas en la llegada de ambas tandas. No sumar otra explosión si se usa el efecto compuesto. Si se dibujan los fajos individualmente en la integración, extraer una de estas estrellas para la rotura, antes de soltar los billetes. Mantener el daño y los tiempos de 4B.

## Qué se comprobó

- Chromium local a 844 × 390, a derecha e izquierda. Dos zombies alineados a 173 y 334 del origen pasaron de 200 a 152 puntos en los pasos 24 y 46. El obrero a otra profundidad conservó 200. El proyectil desapareció al completar el recorrido.
- En ambos sentidos recibieron daño los blancos a 38 y a 620 con profundidad 32. Los de distancia 621 o profundidad 33 quedaron intactos. Es una comprobación de la lógica existente con blancos fijos.
- Tatán conservó dos impactos de 18 sobre cada blanco cercano. El tercero quedó intacto. Comparación píxel por píxel con 4B en los seis cuadros sin cambios.
- Medidas del encargo correctas en 152 de 163 entregas (93,3 %). Fase 4 en 61 de 72 (84,7 %). Faltan la guitarra de La Mon, dos hojas de Rayos, siete de gestos y la entrada de La Mon.

## Qué falta mirar

En pantalla pequeña se identifica mejor el conjunto de naipes que el dibujo de La Torre. La chispa tapa brevemente la carta central. A quemarropa, el blanco puede quedar entre el torso y la palma. Al integrar, en ese caso acortar solo la salida dibujada y hacer que la chispa caiga sobre el blanco real. Falta verlo en movimiento continuo en teléfono físico. Siguiente pieza propuesta, la guitarra acústica de La Mon entera, trizada y en pedazos.
