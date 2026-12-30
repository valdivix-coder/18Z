# 18Z · 4O · El Toño y Pedrito

[Comparación con B157](franjas-4O.webp) · [Rayos](eltono/entrada-prueba-4O.png) · [Tarot](pedrito/entrada-prueba-4O.png) · [Ficha por personaje](franjas-poderes.json) · [Traspaso](TRASPASO-CLAUDE-7.md)

**Para aprobación de Simón.** Están aprobadas las maquetas de La Mon y Falsate. Las dos de esta entrega se revisan juntas. No publicar ni cambiar el motor. Estos retratos son suplementos fuera del manifiesto original. Las capturas y los rótulos son material de revisión. Para el juego, cargar solo el derivado del personaje elegido y dibujar el texto por separado. Los PNG de retrato no contienen texto.

## Plano común

- Referencia de tiempo y encuadre en [4M.2](ENCARGO-7-FASE-4M.md). Cargar solo en pelea normal, una vez por carga. Inicio en paso 38. La ventana ocupa 36 pasos, a 60 Hz son 0,60 s. Apertura 0–6, lectura 7–30 y salida 31–35. El último cuadro coincide con el paso 2 del poder. En el paso 3 ya no hay franja. No cambiar daño, espera, duración, audio ni alcance.
- Origen (480,108) en 960 × 540. Usar la zona segura de 4M.2 con altura disponible de 90 a 135, 118 en las capturas. Por debajo de 90, omitir. La franja local mide 960 × 120. El recorte es intencional. Orientar la ilustración hacia el rival y deshacer el espejo en texto y caras de naipes. Ante un cambio de dirección cancelar, sin saltar de lado. Si hay movimiento reducido, bloqueo de interfaz, falta el recurso o se interrumpe la acción, dejar el golpe original sin franja.
- Ambos originales son 2172 × 724 RGBA. Prueba WebP 1296 × 432 calidad 93. Bungee 21 para el nombre y 63 para el poder. Contorno oscuro 10. Seguir para ambos el sesgo y curvas de 4M.2. En las fórmulas, a es la apertura, s la salida y t el cuadro local dividido por 35.

## El Toño · Rayos

[Retrato](eltono/entrada.png) · [Hojas de Rayos](ENCARGO-7-FASE-4E.md) · [Contraste con Falsate](ENCARGO-7-FASE-4N.md)

Elegir por identificador `eltono` y poder `rayo`. La mano extendida domina el encuadre, con la mirada dirigida al rival y una media sonrisa. A diferencia de la convergencia verde que recibe Falsate, salen dos rayos divergentes. Mantener el traje azul, el pelo rubio canoso y la luz violeta en la sien. No alterar la hoja 115.

En la franja, d = −112(1−a) + 18t − 8 + 107s. Dibujar el retrato en (−441+d,−4), tamaño 414 × 138. Anclar dos puntos de emisión en (−37+d,36) y (−32+d,81). Abrir cada línea en zigzag 174 unidades a la derecha con 26 de separación vertical adicional hacia fuera. Halo violeta #912BFF y núcleo marfil. Nombre sobre morado #7023BD y título de blanco a #B165FF, centro (276,66). Las puntas exteriores de la mano se recortan en el filo. Los dos emisores deben permanecer visibles durante la lectura.

## Pedrito · Tarot

[Retrato](pedrito/entrada.png) · [Cartas y poses de combate](ENCARGO-7-FASE-4C.md) · [Carácter](ENCARGO-7-FASE-4J.md)

Elegir por identificador `pedrito` y poder `tarot`. Expresión de acompañamiento, cejas suaves, mano protectora, sin festejar el daño. Bufanda roja y reflejos de oro sobre la cana. La constelación y las órbitas quedan detrás. Usar las cuatro caras originales de cartas-01, en orden desde la mano hacia fuera, Sol, Luna, Estrella y Torre. Son una presentación del mazo. Al soltar, el poder conserva las tres cartas que dibuja el juego.

Desplazamiento d = −118(1−a) + 18t − 8 + 100s. Retrato en (−488+d,−17), tamaño 453 × 151. Abanico en (63+d,54) al abrirse. Cada carta mide 48 × 65. Ángulo α = (índice desde 0 − 1,5) × 0,31 radianes. Desplazar cada centro en x por 137 sen(α) y en y por 118(1−cos(α)). Abrir durante los pasos locales 2 a 10. Mantener aire entre dedos, Sol, Torre y placa. Centro del rótulo (307,66). Granate #8F1D3D, oro #FFD866, sombras #130D31. Acortar los remates de la placa respecto a El Toño. No cambiar la baraja ni los gestos existentes.

## Evidencia

Maquetas locales con Chromium, motor B157, revisión 9c36c66. Dos luchadores × dos direcciones × 127 pasos simulados. Capturas a 844 × 390 hacia la derecha y 640 × 360 hacia la izquierda. Cuadros desde cero. En ambas direcciones la franja solo aparece en 37–72. El Toño alcanza a los dos blancos frontales en 73. El Tarot viaja y los alcanza por separado en 84 y 102. En ambos casos el rival de la espalda queda intacto. Se ensayaron por luchador tres omisiones (recurso ausente, espacio insuficiente, movimiento reducido) y tres interrupciones (giro, marcha y soltar). Estas pruebas no certifican rendimiento ni lectura en un teléfono real. En 640 la silueta y el color del abanico se leen mejor que el interior de La Torre. No sumar estas pruebas al avance publicado.

Próxima pareja propuesta después de la aprobación de Simón, La Tía Evelyn con Lanitas y Tatán con Lluvia de billetes.
