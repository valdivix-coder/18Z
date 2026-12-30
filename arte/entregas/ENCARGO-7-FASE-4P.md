# 18Z · 4P · La Tía Evelyn y Tatán

**Revisión de Tatán · 4P.2.** Leer [Lluvia de billetes en pesos chilenos](ENCARGO-7-FASE-4P2.md) antes de usar 4P. A la espera del visto bueno. Para Tatán, la carpeta suplementaria tatan/pesos reúne la franja, los billetes, las poses y el estallido. Conservar a Evelyn. Para el estado del motor manda el plan vigente, las cifras de B157 son históricas.

[Comparación con B157](franjas-4P.webp) · [Lanitas](tiaevelyn/entrada-prueba-4P.png) · [Lluvia de billetes](tatan/entrada-prueba-4P.png) · [Datos para el montaje](franjas-poderes.json) · [Traspaso](TRASPASO-CLAUDE-7.md)

**Pendientes de aprobación artística.** Simón aprobó las franjas de La Mon, Falsate, El Toño y Pedrito. Las dos nuevas son suplementos sin ID de plantilla. Conservar los retratos del selector y las poses del juego. No alterar reglas, tiempos, daños, guardados, controles ni sonido. No publicar ni contar como integradas.

## Encuadre y reloj de las dos pruebas

Mantener el [contrato 4M.2](ENCARGO-7-FASE-4M.md) en pelea normal, por encima del fondo y debajo de la interfaz. Origen (480,108) del lienzo 960 × 540. La máscara local ocupa x = −480…480 e y = 0…120. La altura útil se ajusta entre 90 y 135, con 118 en estas vistas. Si falta espacio, omitir. Reflejar la ilustración según la orientación al empezar. Restaurar el sentido de las letras y de las caras de los billetes. Dibujar los títulos por separado con Bungee. No cargar la lámina ni los PNG de prueba.

Usar el avance de la simulación. Durante una carga continua válida, empezar exactamente en el paso 38 de puño sostenido. Para pasos de carga 38–71 calcular k = carga − 38. En los pasos 1 y 2 del poder usar k = 34 y 35. En el paso 3 quitar la franja antes de pintar el impacto. A 60 Hz son 36 pasos o 0,60 s. Abrir en 0–6, leer en 7–30 y salir en 31–35. No incrementar k en un repintado si la simulación continúa en el mismo paso. En las fórmulas t = k/35, a y s son apertura y salida de 4M.2.

**Caso que debe probar Claude.** Colocar un obrero con 99 de vida a 115 unidades frente al personaje. El primer puñetazo conecta y congela dos pasos. En esta prueba, contando desde cero, al soltar en el cuadro 72 la franja apareció en 39–71 y se canceló sin poder. Al soltar en el 74 apareció en 39–74 y el poder alcanzó el paso 3 en el 75. El obrero acabó en 81 si se canceló, 51 con Lanitas y 45 con Lluvia de billetes. Usar el estado del ataque para confirmar el lanzamiento. La franja solo anticipa la carga. No sumar dos pasos fijos, alargar la espera, lanzar el poder al mostrar el retrato ni adaptar el daño para pasar la prueba.

## La Tía Evelyn · Lanitas

[Original RGBA](tiaevelyn/entrada.png) · [Poses y madejas](ENCARGO-7-FASE-4A.md)

- Activar por personaje tiaevelyn y habilidad barrido. Referencia 2172 × 724, derivado de prueba WebP 1296 × 432, calidad 93, 217 794 bytes. El pulgar presiona el ovillo rosado y los dedos lo sostienen desde abajo. La lana violeta queda en la otra mano del cuerpo jugable. Sin una madeja adicional en la calle.
- Desplazamiento d = −114(1−a) + 18t − 9 + 104s. Colocar el retrato en (−470+d,−20), tamaño 480 × 160. Antes del retrato trazar la hebra a partir de (−16+d,62). Trasladar todos los puntos por d en x. Curvas cúbicas con controles y destino (13,48 / 28,18 / 57,33), (83,49 / 66,106 / 42,92), (16,77 / 76,30 / 106,64), (148,117 / 183,104 / 244,101). Acabar en (504,93). Filete granate 10, rosa 7, luz 4 y reflejo 1,5. Mantener la hebra conectada durante el barrido.
- Centro del rótulo (283,66). Nombre 21 y LANITAS 58, máximo 310 de ancho. De crema a rosa sobre ciruela. Priorizar pulgar, bucle y nombre si hay que simplificar.

## Tatán · Lluvia de billetes

[Original RGBA](tatan/entrada.png) · [Fajos y efectos](ENCARGO-7-FASE-4B.md)

- Activar por personaje tatan y habilidad destello. Referencia 2172 × 724, derivado de prueba WebP 1296 × 432, calidad 93, 168 296 bytes. Una aureola ya está en el retrato. Conservar la del cuerpo en juego. El fajo con copihue va sujeto por la cinta, separado de los billetes sueltos.
- Desplazamiento d = −109(1−a) + 19t − 11 + 102s. Retrato en (−423+d,7), tamaño 375 × 125. Antes, distribuir seis billetes de la hoja existente poderes-02 por detrás de la mano, sin tapar rostro ni título. Usar billete0 y billete1 con sus marcas originales. Las posiciones de referencia a k = 14 son (63,25), (117,72), (−7,92), (−175,32), (437,54) y (−440,70). Alternar caídas con deriva horizontal suave. Sin proyectiles nuevos.
- Centro del rótulo (273,62). Nombre 21, LLUVIA DE a tamaño 35 en y local −7 y BILLETES a 41 en +25. Límite 258 y 265. Dorado sobre verde petróleo. El copihue pierde detalle en la pantalla corta. Conservar la silueta del fajo y la cinta antes de aumentar la flor.

## Comprobación local

Chromium con controles táctiles, B157 sobre arte/maestro 62f88dd. Dos direcciones y tamaños, 844 × 390 a derecha y 640 × 360 a izquierda. Se registraron 127 pasos por caso y se capturaron instantes seleccionados. En las cuatro cargas sin golpe inicial la franja ocupó solo 37–72. En el cuadro 73 Lanitas dejó las vidas en 99/69/99. Tatán pasó de 99/99/99 a 81/81/99 en 73 y a 63/63/99 en 90. Se mantienen las dos tandas.

Por personaje se comprobó omisión con movimiento reducido, falta de retrato y 89 unidades de espacio. Al soltar, girar o caminar en 61 dejó de verse ese mismo paso. Verificar en teléfono real tras integración, en particular el subrayado de Lanitas, la aureola y las dos líneas de Tatán. Faltan pruebas de pausa y retorno. Próxima pareja propuesta tras el visto bueno, La Fiera y La Soa Jané.
