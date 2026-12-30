# Encargo 9 · Revisión de la fase 2

[Prueba muda](prueba-agua.mp4) · 1280 × 540 · 60 cuadros/s · 5,60 s. Dos compases de Mapocho y uno de llave. El cuadro 0 de la prueba equivale al comienzo del segundo compás de la intro completa. El MP4 sirve de referencia de movimiento. No sumarlo a la descarga inicial.

Las coordenadas siguientes son de la prueba. Multiplicar todas por 2,5 para el lienzo de 3200 × 1350. Las posiciones indican el origen superior izquierdo de cada celda entera, incluido el margen transparente. Aplicar la misma cámara a todas las capas.

## El mismo volantín en tres momentos

- En la ciudad, sustituir el papel anterior por `volantin.png`, cuadrado de papel turquesa con lunares naranjos, varilla y arco de caña. Sin banderas, consignas ni símbolos. Conectar el hilo a la punta inferior, a un 50 % del ancho y un 97,5 % del alto. Mantener la rotura y el nudo por separado. La primera viñeta de `guion.png` muestra el encuadre.
- Cuadros 0–109 del río. Entra por la derecha, delante del tubo. La trayectoria del centro pasa aproximadamente por (1340, 28), (1204, 224), (1100, 280), (820, 327) y (647, 339). El papel crece de 100 a 146 px de ancho. El hilo queda rezagado y se tiende antes del contacto. Evitar que cruce las letras.
- Cuadro 110. La punta ya toca el agua. Cambiar a la segunda celda de `rio-flota` y centrar el papel al 61,5 % del ancho y 45,8 % del alto de la celda. Al posarse pierde altura, se impregna por abajo y deriva a la izquierda y hacia cámara. Ancho final de la celda completa de 236 px, alto de 189 px. Centro del papel al final en (602, 382). Las gotas salen del impacto en (647, 404), nunca antes. El tubo ya vertía cuando llegó el volantín.

## Mapocho · 0–223

Dibujar `rio-fondo`, `rio-gente` y una celda de `rio-agua` a lienzo completo. No apilar `rio-gente-lisa`, es una reserva sin texto. Conservar los tres carteles. La corriente se lee por filas en la cuadrícula 2 × 2. Mezclar cada celda con la siguiente durante 11,2 cuadros, incluida la cuarta con la primera. Cinco ciclos completos en dos compases. Desplazar reflejos hacia cámara por separado.

Superponer la primera celda de `rio-flota` a 170 × 136. El tambor V-17 parte en (331, 285), deriva 2 px/s hacia la izquierda y oscila ±1,6 px y ±1°. Después van `rio-frente` y el volantín. La capa frontal ya trae el tubo y la descarga. Animar sus brillos sin duplicar el tubo.

El agua sale horizontalmente del tubo con una pequeña componente descendente. En 0,44 s, cada porción recorre la curva (1016 − 108u, 286 + 16u + 75u²), con u entre 0 y 1. Las gotas que se desprenden heredan la velocidad del chorro. El rebote parte del contacto con el río, cerca de (908, 377). Las ondas se abren y la espuma deriva hacia la izquierda. Mantener los tres carteles legibles.

## Llave · 224–335

**El oficinista se acerca al agua. La trayectoria del agua es independiente de su posición.** Usar el mismo punto de salida y el mismo punto de impacto durante todo el plano. No animar el chorro hacia la cara ni cambiar su escala para simular el contacto.

Dibujar en orden `llave-fondo`, personaje y agua. Para la aproximación usar `llave-acercamiento`, tres columnas por dos filas de 800 × 540 en (148, 0). Las claves 1 a 6 corresponden a los cuadros 224, 235, 245, 254, 265 y 290. El punto de apoyo de los dedos queda en el borde del bebedero. La altura del codo y la inclinación de la cabeza cambian. No arrastrar la figura entera horizontalmente. La primera celda de `llave-oficinista` queda como dibujo de origen. Las celdas 2 y 3 conservan el gesto del cuello y el giro.

| Cuadros del clip, desde cero | Acción | Agua |
|---|---|---|
| 224–244 | Extiende el brazo y apoya los dedos. | Clara, caída libre. |
| 245–257 | Baja los hombros y levanta la barbilla. | Misma caída. Todavía no hay sorbo. |
| 258–273 | Los labios alcanzan el borde izquierdo. | Clara. Solo se afina el caudal bajo los labios. |
| 274–280 | El oficinista sigue bebiendo. | El verde avanza desde la abertura. Alcanza los labios en 278–279. |
| 281–295 | Abre los ojos y empieza a retirarse. | La primera agua verde ya salpica la taza. |
| 296–302 | Se separa del agua. | Recupera el grosor sin modificar la dirección. |
| 303–319 | Mano al cuello. | Verde, caída libre. |
| 320–335 | Giro de frente, gota verde en el mentón. | Verde, caída libre. |

### Geometría y prueba contra regresiones

- Celdas de agua de 640 × 960. Dibujar **una** en (808, 227) a 160 × 240 sin recortar la transparencia. En orden, `llave-chorro` 1, `llave-flujo` 1, `llave-chorro` 2 y 3, `llave-flujo` 2. Son estados clave. El video muestra los intermedios.
- Para movimiento continuo, y positiva hacia abajo. Si a es la edad de una partícula en segundos, x = 936 − 70a, y = 275 + 610a + 4900a². Empieza en (936, 275) y llega a x = 927,47 e y = 422 tras 0,122 s. Las aceleraciones son de pantalla y dependen de la escala del plano. El río está más lejos que el grifo.
- Disminuir el radio en proporción a la raíz de la velocidad inicial dividida por la velocidad actual. Durante el sorbo reducir solo el borde izquierdo del caudal por debajo de y = 360. No redirigir hacia la boca la parte superior. La gota del labio se suelta al retirar la cabeza. Las salpicaduras que vuelven a subir solo nacen al golpear la taza.
- Iniciar el color verde a los 0,819 s del plano de la llave. Mover el frente con la misma aceleración que el agua. El MP4 a 60 fps muestra el verde a 12, 26, 42, 62, 84, 108 y 136 px bajo el grifo en los cuadros 274 a 280. La secuencia debe ser creciente. Admitir ±2 px por compresión.
- Comparar 224, 267 y 320. El grifo, el tramo anterior al contacto y la base del chorro deben coincidir. Revisar en 844 px y con recorte central 16:9. Mantener la duración de tres compases y el paneo original por la Alameda.

Esta revisión termina en la llave. La fase 3 requiere aprobación.
