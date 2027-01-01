# 8C · Primera tanda de cinco saludos

**1 de enero de 2027 · Propuesta en B172 local.** Simón aprobó la variante de La Fiera y El Papito para la tarima y el saludo de La Abuela de [8B](../8B-01/LEEME.md). La Abuela ya tenía pose. Aquí se presentan cinco más, pendientes de validación. Conservar la película, las láminas de juego y los contactos de combate. Las siete hojas pendientes de La Fiera del encargo 10 no forman parte de esta tanda.

![Guardia y saludo](saludos.jpg)

## Archivos de producción

Cada archivo es una ilustración PNG transparente de cuerpo entero basada en la figura aportada para la tarima. La versión de prueba usa copias WebP de 752 px de alto, sin estirar, en assets/selector/saludo-ID-01.webp. No modificar los archivos de guardia. Los cinco archivos de juego juntos pesan 347 516 bytes.

| Original | Gesto | Rasgo a conservar |
|---|---|---|
| fiera.png | Gesto de «ven» con dedos recogidos | Media sonrisa, pelo largo y aros. Verificar la lectura de los dedos a 640 px |
| papito.png | Palma hacia arriba como quien ofrece un trato | Mirada de reojo, sonrisa y reloj |
| pedrito.png | Mano sobre el corazón e inclinación | Ojos cerrados, bigote y medallón libre |
| tatan.png | Pulgar arriba | Sonrisa y aureola completa |
| lamami.png | Saludo con la mano abierta | Lentes y perlas visibles |

[Capturas de 640 × 360](movil-640.jpg) · [Capturas de 844 × 390](movil-844.jpg)

## Alcance de la prueba

La pose se mantiene 480 ms antes de entrar a una ruta nueva. Es una ilustración fija. Las frases de la comparación solo explican el gesto. No son diálogos. El cambio de retrato por sí solo no muestra el saludo. La primera confirmación bloquea las posteriores y conserva el destino. Volver o Escape cancela y deja al mismo luchador en guardia. Si se oculta la pestaña se conserva el tiempo restante. Se omite al reanudar, con movimiento reducido, cuando el archivo no existe o cuando aún no está listo.

Las doce casillas y los seis fondos o adornos permanecen en la prueba local. Se revisaron capturas en Chromium y la entrada, pausa y vuelta a la grilla de los seis personajes con saludo. No se ha validado un dispositivo físico. La publicación y la revisión completa de calidad siguen abiertas. No integrar el motor de esta rama de ilustración sobre el juego actual.

## Registro y orden

- 8A. Se confirmó el criterio de retratos. 12/12 en la versión local. Se mantiene la base de B171 para El Papito y La Fiera.
- 8B. 12/12 con guardia y 6/6 capas en local. Falta comprobar cadencia y anatomía en dispositivo.
- 8C. De 1/12 (8 %) a 6/12 (50 %) en prueba. Tras el visto bueno, segunda tanda con La Mon, Falsate, El Toño, La Tía Evelyn y La Soa Jané. Quedará El Boris. Mantener su poder sin cambios.
- 8D. Tras los doce saludos, probar ambos perfiles de movimiento, orientación, continuidad del guardado y pérdida de foco en un teléfono real. No dar por cerrado con solo emulación.
- El frente de personajes se mantiene en 4/8 (50 %) y el tramo hasta el Metro en 22/38 (58 %). No contar los saludos como fichas adicionales.
