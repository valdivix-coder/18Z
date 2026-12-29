# 18Z · La Alameda y las tres salidas

[Ver las 19 comparaciones](FASE-7.webp) · [Consultar las 67 fotografías](alameda/referencias.md#encargo-7--de-la-alameda-a-las-ramadas)

**Para revisión de Simón.** El manifiesto de la fase 7 reúne 15 piezas. Se agregan 14 y se conserva la micro aprobada. El encargo llega a 143 de 163 archivos verificados. El porcentaje mide la entrega de dibujos. La aprobación y la integración se revisan aparte.

La izquierda es la B150 local. La derecha combina composiciones de prueba sobre esa misma versión y ampliaciones de los dibujos. Se usó Chromium con un marco táctil horizontal de 844 × 390. Las sustituciones son temporales, solo en la sesión de prueba. Los puntajes son de muestra. Los rótulos y controles siguen a cargo del juego. No hay cambios de programa, guardados ni publicación.

## Recorrido para integrar después de la aprobación

Los valores de la tabla corresponden al mundo del juego. En cada PNG de caos, el ancla vertical es 880 de 900. Para una pieza de ancho W, colocar la esquina superior en y = 391 − 880 × W / 2400 y usar alto 900 × W / 2400. El borde inferior transparente queda sobre el pavimento. Usar como reemplazo de la decoración provisional de fondo. Conservar objetos interactivos, brillos y efectos independientes, ajustando el origen de las partículas para que no queden dos columnas sobre un mismo capó.

| Archivo en alameda | Inicio x | Ancho W | Qué controlar |
|---|---:|---:|---|
| [caos-1-moneda](alameda/caos-1-moneda.png) | 415 | 575 | Micro existente, sin redibujo. Conservar el acceso jugable al techo. |
| [caos-2-centro](alameda/caos-2-centro.png) | 1000 | 697 | Hueco transparente entre 1245 y 1455. Teles en 1280, 1350 y 1420. |
| [caos-3-cerro](alameda/caos-3-cerro.png) | 4450 | 692 | Maletas en ambos bordes. El humo nace en la unión de los capós. |
| [caos-4-plaza](alameda/caos-4-plaza.png) | 6925 | 809 | Bandera de la fase 2 a la derecha del jinete, sin tapar la estatua. |
| [caos-5-metro](alameda/caos-5-metro.png) | 8210 | 1056 | Hueco transparente entre 8570 y 8900, con la boca en 8738. El destello del auto es fijo en el PNG. |

Las cinco piezas tienen alfa cero desde la fila 880 y ninguna invade x 2330–2550. El patrullero está detrás del botiquín. No quitar ni desplazar el botiquín. Si se anima la luz, limitar el brillo al techo de la patrulla y dejarla fija con movimiento reducido.

### Dos fachadas

- [Universidad de Chile y San Francisco](alameda/lugar-chile.png). Imagen completa de 2508 × 826, en el tramo 1620–2820, con alto de pantalla 394. Al preparar la copia para el juego se puede reducir a 1254 × 413. Evitar que el recorte actual de 413 lea solo la mitad superior del original grande. Los extremos del muro oscuro en el PNG son 1300 y 1900. El letrero en 2290 y la estatua en 2440 quedan sobre ese tramo.
- [Casa Central de la Católica](alameda/lugar-uc.png). Misma escala y vereda. La B150 carece de una vista para esta fachada. Las filas 8 y 9 comparan el sector actual y la escala propuesta. En la 8, la cámara de prueba utiliza temporalmente el área del GAM y conserva su rótulo. **Conservar el GAM.** Recomiendo probar la UC al sur de la Alameda como vista de la vereda opuesta junto a la estación Universidad Católica. Una cuadra jugable nueva requiere revisar distancias, cámaras, puntos de control y partidas antiguas. No se hizo ese cambio en esta entrega.

### Hojas de calle

| Archivo | Lectura y apoyos |
|---|---|
| [a-lo-lejos](alameda/a-lo-lejos.png) | Tres celdas de 1024. Torre Entel con pantalla apagada, San Cristóbal con la Virgen y torre del oriente con humo. Al integrar, enmascarar las bases detrás del techo, nunca sobre el frontón o el Cristo. |
| [detalles](alameda/detalles.png) | 4 × 2 de 512, apoyo en 490. Mote, flores, lustrabotas, paradero, farol, escaño, quiosco y sopaipillas. Usar los centros x 1732, 2721, 2970, 4020, 2546, 3260, 3690 y 5580 como prueba. Los anchos de celda en pantalla son 121, 133, 119, 209, 150, 170, 145 y 118. |
| [estatua-cosas](alameda/estatua-cosas.png) | 4 × 1 de 512. Cajón, tarro vacío, tarro con aporte y billete. Anclas centradas en x 256, con y 365, 452, 452 y centro del billete. Probar anchos 72 y 45 para caja y tarros, antes del factor de la estatua. Mantener los pies apoyados en la tapa y el tarro en el mismo sitio al recibir el billete. |
| [vecinos](alameda/vecinos.png) | 4 × 2 de 512. La señora con la tele y el vendedor con el carro corren a la izquierda. Apoyo 482. Mantener la rueda en el suelo y revisar los agarres en los cuatro cuadros de cada fila. |
| [humo-y-papeles](alameda/humo-y-papeles.png) | 6 × 2 de 512. Primera fila de humo compacto a dispersión, segunda fila de papel con volantines. No repetir la última pose de humo como si volviera a bajar. Inmovilizar los efectos ambientales con movimiento reducido. |

## El camino se ve desde el cierre

Usar cada original de 3200 × 1350 detrás de la interfaz, sin recortar al centro ni hornear botones. El título, las cuentas, la foto y la nota se mantienen en sus capas actuales.

1. [Alameda](narrativa/cierre-alameda.png). Con la plaza vacía solo queda una luz cálida. Las puntas de la guirnalda bajan a la escalera.
2. [Metro](narrativa/cierre-metro.png). El volantín atrapado en la baranda lleva la mirada desde el andén frío hacia el parque.
3. [Ramadas](narrativa/cierre-ramadas.png). El acordeonista anuncia la próxima puerta. El cierre de Ramadas en la B150 usa botones y título al centro. La imagen respeta esa variante sin sumar otro luchador.

## Lo que falta ver en movimiento

La sombra del acordeón tiene buena lectura, pero la guirnalda de Baquedano pierde detalle con el brillo bajo. La mano del vendedor y el mango se juntan al reducir. La rueda, el paso alternado y el horizonte necesitan una prueba de desplazamiento en equipo físico. El pasillo de la estación es una interpretación para el encuadre de salida.

La fase 4 queda en 52 de 72. Restan 4 hojas de Lanitas, 3 de Lluvia de billetes, 2 de Rayos, 2 de Pedrito, la guitarra de La Mon, 7 hojas de gestos y la entrada de La Mon. Mantener Pañal sucio y Plumita como nombres solicitados para la integración. No se hizo ningún cambio al poder de La Mami, al de El Boris ni al final.
