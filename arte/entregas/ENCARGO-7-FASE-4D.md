# 18Z · Fase 4D · La guitarra de La Mon

[Comparación a 844 × 390](FASE-4D-LAMON.webp) · [PNG maestro 107](lamon/guitarra.png) · [Poses y acorde ya existentes](lamon/guitarrazo.md) · [Traspaso](TRASPASO-CLAUDE-7.md)

La izquierda de la lámina muestra capturas locales de B152 en la Alameda. La derecha muestra el objeto suelto sobre fondo oscuro y claro. Los tamaños indicados corresponden al lado completo de la celda con sus márgenes. Es una propuesta de arte para revisión de Simón. La captura del juego no incorpora el PNG nuevo.

## Hoja para el integrador

Una fila transparente RGBA de 1536 × 512, tres celdas de 512. Arriba a la izquierda está el origen. La caja queda abajo a la izquierda, el clavijero arriba a la derecha. La madera miel, el borde oscuro y la flor roja siguen la guitarra aprobada. Se añade una pequeña estrella crema sin marca. No hay letras ni números en el PNG.

| Celda | Recorte x, y, ancho, alto | Función |
|---|---|---|
| 1 | 0, 0, 512, 512 | Entera. Seis cuerdas, diapasón con trastes, clavijero y calcomanías. |
| 2 | 512, 0, 512, 512 | Trizada. Mantener la caja en el mismo lugar. La grieta cruza el puente hacia la boca. |
| 3 | 1024, 0, 512, 512 | Rota. El mástil queda separado de los dos trozos de la caja. Las cuerdas quedan sueltas y la flor permanece sobre la madera. |

Conservar el pivote local (256,256) de las tres celdas al hacer un atlas recortado. Para alinear las primeras dos desde el mástil, tomar como referencia (325,166) en coordenadas de celda. No recentrar cada trozo por separado. Si se requiere separar la tercera celda para un detalle, aislar las tres islas por alfa y conservar el desplazamiento de cada una respecto del mismo origen. Los rectángulos de sus límites se superponen.

## Uso sin duplicar el Guitarrazo

1. La habilidad sigue siendo `voz`. El juego ya carga `assets/guitarrazo-01.webp` y `assets/acorde-01.webp` desde `demo.js`. `poseGuitarra()` y `Laminas.guitarra` componen a La Mon con el instrumento dibujado en las mismas poses. Conservar esas hojas y su acorde. El icono de selección también tiene su propio recurso.
2. Preparar el nuevo PNG como objeto independiente. Usar en una vista de detalle o en una capa de instrumento aislado únicamente cuando la escena necesite esa pieza. B152 carece de esa capa separada en las manos. Mientras tanto registrar «objeto disponible, sin consumidor independiente». No crear una mecánica, botón o descarga obligatoria para mostrarlo. No sustituir el cuerpo por esta hoja.
3. Si en el futuro se separa el objeto, usar entera en carga y golpe, trizada en el seguimiento y rota en el remate. Respetar la rotura de los pasos 11–15 y la mirada al mástil en 16–19. No dibujar un segundo mástil, otra guitarra completa, otro acorde o una segunda zona de daño. Cancelar cualquier detalle residual al interrumpir el poder.
4. Conservar un impacto de 36, radios 192 y 68, empuje 74 y tiempos originales. La rotura no cuenta como golpe adicional. Revisar las dos orientaciones, el agarre con ambas manos y las interrupciones por movimiento, esquiva, equipo y daño. Evitar que se lea la grieta como señal jugable a 64 px. A esa escala la silueta rota es más clara. A 102 y 154 px sí se aprecia la grieta.

## Evidencia de este corte

- `python3 herramientas/encargo.py revisar` dio 153 de 163 piezas medidas y cero errores. Fase 4 en 62 de 72. Quedan dos hojas de poses de poder, siete hojas de gestos y una entrada de prueba. La guitarra suelta ya no está pendiente.
- Se verificaron las ocho poses del juego en Chromium a 844 × 390. `pruebas/test-laminas.py` pasó 47 comprobaciones y `pruebas/chk-arte.py` pasó 86. Esas pruebas cubren lo que B152 ya hace. La revisión del objeto nuevo fue visual y de estructura. Falta la aprobación artística y su uso futuro en pantalla queda sujeto a la integración real.
- Sin cambios de código, guardados, balance, publicación o material de personajes.
