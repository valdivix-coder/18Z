# Encargo 9 · Revisión de la fase 2

[Prueba muda](prueba-agua.mp4) · 1280 × 540 · 60 cuadros/s · 5,60 s. Dos compases de Mapocho y uno de llave. El cuadro 0 de la prueba equivale al comienzo del segundo compás de la intro completa. El MP4 sirve de referencia de movimiento. No sumarlo a la descarga inicial.

Las coordenadas siguientes son de la prueba. Multiplicar todas por 2,5 para el lienzo de 3200 × 1350. Las posiciones indican el origen superior izquierdo de cada celda entera, incluido el margen transparente. Aplicar la misma cámara a todas las capas.

## El mismo volantín en tres momentos

- En la ciudad, sustituir el papel anterior por `volantin.png`, cuadrado de papel turquesa con lunares naranjos, varilla y arco de caña. Sin banderas, consignas ni símbolos. Conectar el hilo a la punta inferior, a un 50 % del ancho y un 97,5 % del alto. Mantener la rotura y el nudo por separado. La primera viñeta de `guion.png` muestra el encuadre.
- Cuadros 0–109 del río. Entra por la derecha, delante del tubo. La trayectoria del centro pasa aproximadamente por (1340, 28), (1204, 224), (1100, 280), (820, 327) y (647, 339). El papel crece de 100 a 146 px de ancho. El hilo queda rezagado y se tiende antes del contacto. Evitar que cruce las letras.
- Cuadro 110. La punta ya toca el agua. Cambiar a la segunda celda de `rio-flota` y centrar el papel al 61,5 % del ancho y 45,8 % del alto de la celda. Al posarse pierde altura, se impregna por abajo y deriva a la izquierda y hacia cámara. Ancho final de la celda completa de 236 px, alto de 189 px. Centro del papel al final en (602, 382). Las gotas salen del impacto en (647, 404), nunca antes. El tubo ya vertía cuando llegó el volantín.

## Mapocho · 0–223

Dibujar `rio-fondo`, `rio-gente` y una celda de `rio-agua` a lienzo completo. No apilar `rio-gente-lisa`, es una reserva sin texto. Conservar los tres carteles. La corriente se lee por filas en la cuadrícula 2 × 2. Mezclar cada celda con la siguiente durante 11,2 cuadros, incluida la cuarta con la primera. Cinco ciclos completos en dos compases. Desplazar reflejos hacia cámara por separado.

Superponer la primera celda de `rio-flota` en (331, 285) a 170 × 136 con oscilación vertical de ±2,6 px. Conservar el tambor V-17. Después, `rio-frente` completo y finalmente el volantín. El tubo ya está incluido. Animar los brillos por su interior, sin dibujar otro tubo. La línea central de la descarga sigue (1016 − 97u − 11u², 286 + 16u + 75u²) para 0 ≤ u ≤ 1 en 0,44 s. Al pie, ondas elípticas y gotas que suben y vuelven a caer.

## Llave · 224–335

Orden de capas desde el fondo. `llave-fondo`, agua y oficinista. Para el acercamiento, `llave-acercamiento` contiene seis poses con ancla común en (148, 0), celdas de 800 × 540, tres columnas por dos filas. Son claves del movimiento, no seis imágenes para mantener a intervalos iguales. Usar el video como referencia de velocidad. La primera pose de `llave-oficinista` queda como dibujo de origen. Usar la segunda para el cuello y la tercera para el giro.

| Cuadros del clip | Acción | Agua |
|---|---|---|
| 224–244 | Avanza, extiende el brazo, apoya los dedos. Claves 1, 2 y 3 en 224, 235 y 245. | Clara, libre |
| 245–261 | La mano permanece apoyada mientras cede el codo. Clave 4 en 255. | Se estrecha al bajar |
| 262–272 | Contacto y párpados cerrados. Clave 5 en 265. | Clara, desviada en el labio |
| 273–283 | La veta sale de la boca del grifo. Alcanza al personaje antes que al fondo de la taza. | Mezcla progresiva |
| 284–291 | Abre los ojos. Clave 6 en 288. | Verde, desviada |
| 292–302 | Retira la cara y suelta el borde. Usar la trayectoria inversa con salida rápida. | Se recupera la caída libre |
| 303–319 | Mano al cuello, camisa y corbata visibles. | Verde, libre |
| 320–335 | Giro de frente, gota verde en el mentón. | Verde, libre |

Las celdas de agua miden 640 × 960 y se colocan en (808, 227) a 160 × 240. Seleccionar **una** cada vez. En orden de aparición se utilizan `llave-chorro` 1, `llave-flujo` 1, `llave-chorro` 2 y 3, y `llave-flujo` 2. Para movimiento continuo, desplazar el frente de color por el chorro a lo largo de 0,181 s. En caída libre el eje sigue (949 − 98u, 275 + 22u + 126u²). Reducir el grosor según la raíz inversa de la velocidad. Al beber, desviar el resto del caudal en (889, 325) hacia abajo. Al separarse, la recuperación tarda más en llegar a la taza que a la boca. No teñir el agua entera en un solo cuadro.

Los planos de la selfie en adelante quedan fuera de esta revisión. Mantener el paneo de la Alameda sin modificaciones. Antes de integrar, validar sin sonido, en 844 px y con recorte central 16:9.
