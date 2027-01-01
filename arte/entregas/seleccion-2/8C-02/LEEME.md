# 18Z · Tarima · Segunda tanda de saludos

Simón aprobó la [primera tanda](../8C-01/LEEME.md). Las cinco poses de esta carpeta están en revisión sobre B173 local. El código se distribuye aparte. No fusionar la rama gráfica sobre el motor.

[Guardia y saludo](saludos.jpg) · [Pantalla 640 × 360](movil-640.jpg) · [Pantalla 844 × 390](movil-844.jpg)

| Original | Intención | Qué revisar en teléfono |
|---|---|---|
| lamon.png | La Mon inclina la cabeza y marca el compás. | Los dedos son pequeños. Comparar contra la guardia durante medio segundo. |
| falzate.png | Falsate da las gracias con los ojos cerrados. | Leer palma abierta y mano al pecho. Conservar la z del identificador. |
| eltono.png | El Toño sostiene la mirada con una mano en la cintura. | Puño alto, mentón y perfil del traje. |
| tiaevelyn.png | La Tía Evelyn se ajusta la manga. | Contacto de dedos y puño de la chaqueta. |
| soajane.png | La Soa Jané saluda con el puño al hombro. | La diferencia con su guardia está en el brazo que baja y la apertura del torso. |

Los originales son PNG transparentes. Derivar assets/selector/saludo-ID-01.webp con altura 752 y calidad 92. Usar el nombre base del PNG como ID. Los textos en la comparación describen la intención. No añadir locución ni rótulos.

La pose fija de confirmación ocupa los mismos 480 ms de B172 al iniciar ruta. El juego omite el saludo al continuar, si la imagen no está lista o con movimiento reducido. Conservar el bloqueo del segundo toque, la cancelación con Volver y la pausa al perder visibilidad. No cambiar poderes, guardados, daño, rostros de la grilla ni ilustraciones de la intro.

## Verificaciones y siguiente entrega

- B172 pasaba directo para los cinco. B173 local pasó 183 comprobaciones de selección y 88 del service worker. Los cinco entraron en combate, pausaron y volvieron al selector en Chromium. Se alternaron manos y entrada táctil o teclado. Se fijó el reloj de Chromium solo para las imágenes comparativas.
- 8C tiene 11 de 12 poses locales (92 %), seis aprobadas y cinco para revisión. Falta El Boris. Preservar su poder.
- 8D requiere comprobar apoyos, lectura del gesto, orientación, movimiento reducido, pausa y reanudación en teléfono físico. La regresión completa sigue pendiente. No publicar con esta evidencia parcial.
- El encargo 10 conserva aparte las siete hojas de La Fiera. El tablero hasta el Metro sigue en 22 de 38 (58 %), con 4 de 8 en personajes (50 %).
