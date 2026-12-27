# La Mon · Guitarrazo

Muestra 5 de 5 para aprobación. [Comparación móvil](guitarrazo-comparacion.png) · [Reproducción](guitarrazo-prueba.webp) · [Pose a pose](guitarrazo-lento.webp)

Las capturas son pruebas de arte en la Alameda con la interfaz del juego y los enemigos situados para mostrar el contacto. No son una partida publicada. La reacción y la trayectoria de los zombis están escenificadas para la comparación. El dibujo se apoya en la [hoja de La Mon](hoja.png) y el [retrato aprobado](../../../assets/p-lamon.webp). Se conservan sus originales. Las poses nuevas reinterpretan los detalles del pelo, la expresión, el vestido y los tatuajes según el ángulo.

## Entrega al integrador

- [Cuerpo y guitarra](poder.png) · PNG RGBA de 3072 × 1280. Cuatro columnas de 768 × 640 y dos filas, de izquierda a derecha. Pivote en (384, 600), altura de pie de 440. Escala de juego igual a 177 × hondo(y) / 440. Dibujar la guitarra una sola vez, unida a las manos. No superponer brazos de arma o el cuerpo normal.
- [Acorde](poder-efecto.png) · PNG RGBA de 4096 × 1280. Mismo orden, celdas de 1024 × 640. Su centro de piso es (512, 450), distinto del pivote del cuerpo. Una unidad equivale a 2,5 píxeles de esta hoja. Dibujar por detrás de la figura, sin cubrir el rostro. Los extremos del impacto se ajustan al ancho de 960 de la guía. Las notas y los rizos son decorativos. La silueta del alcance sigue siendo la elipse de radios 192 y 68 del motor.
- Mantener el identificador de poder vigente y un único impacto de 36 con empuje 74. Al soltar el golpe, respetar los pasos de la plantilla. No añadir golpe al romper la caja. Reflejar ambas capas juntas para la izquierda. Mantener la sombra y las reglas actuales de interrupción y movimiento reducido. Volver a la animación normal si el personaje recibe daño o cambia de estado. No tocar las colisiones.
- Las dos reproducciones WebP y la comparación son para revisión, nunca para precarga. En la fase 6 se entrega por separado la hoja de tres estados del objeto. No sustituye estas poses.

| Celda | Momento | Acción |
|---|---|---|
| 1 | Mientras carga | Caja en el hombro. La mano soporta el mástil. |
| 2 | Mientras carga | Rasgueo. En la prueba se alternan 1 y 2 cada 0,30 s durante 1,20 s. No cambiar el umbral de carga. |
| 3 | Pasos 1–3 | Reúne las manos, gira la cintura y lleva la caja hacia atrás. |
| 4 | 4–6 | Golpea con la caja. Las dos manos se cierran sobre el mástil y el acorde llega a los dos lados. |
| 5 | 7–10 | El giro continúa por la espalda. Pelo y falda siguen el impulso. |
| 6 | 11–15 | La caja se astilla contra el piso. Saltan las cuerdas. |
| 7 | 16–19 | Mira el mástil roto. |
| 8 | 20–23 | Suelta el mástil detrás y recupera la guardia. |

La prueba corta redondea los pasos a centésimas de segundo. La lenta mantiene cada dibujo 560 ms para poder inspeccionarlo. La mirada a la guitarra rota puede pasar inadvertida en tiempo real. Si hace falta reforzar el gesto, exagerar la inclinación del mástil al revisar la ilustración y conservar los tiempos del poder.

Para la prueba jugable posterior, comprobar el contacto a izquierda y derecha, que el acorde respete el fondo al cambiar de plano y que no haya a la vez anillos antiguos y efecto nuevo. Verificar que se puede interrumpir la carga sin dejar un instrumento flotando. Los segundos planos, la animación de enemigos y el balance quedan a cargo del juego.
