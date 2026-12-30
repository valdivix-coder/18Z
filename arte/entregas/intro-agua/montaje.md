# Encargo 9 · Montaje del agua · Fases 2 y 3

**Revisión más reciente.** [Retratos, continuidad y cierre en dos tiempos](pulso/README.md) · 36,25 segundos. Pendiente de aprobación.

**Prueba anterior.** [Guion, sonido y montaje de 32,50 segundos](ritmo/README.md). Esta propuesta reemplaza los tiempos anteriores si se aprueba.

**Revisión posterior en validación.** Ver [montaje de continuidad](continuidad/README.md) para el volantín azul y dorado, el paneo de Santiago, el cruce hacia la selfie, los doce retratos y la revelación del logo. Las indicaciones turquesa y las pruebas aisladas de esta página se conservan para comparar.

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

La fase 2 quedó aprobada. Conservar la caída de la llave al integrar el resto.

## Fase 3 · Del río al título

[Comparativa a 844 px](comparativa.jpg) · [Prueba muda de la gota](prueba-gota.mp4). Material de revisión, fuera de la carga del juego. La lámina usa los fondos y el reparto de referencia del guion. El video aísla la trayectoria del agua, sin retratos. No reemplaza la secuencia de luchadores.

### Capas y recorte

1. Ciudad. Componer `ciudad-rio.png` sobre `intro/1-fondo.png` a tamaño completo y con el mismo origen **antes** de exportar. La capa de tejados se mantiene delante y conserva su movimiento. Comprobar que se vea el arco del puente sobre la cornisa y que el hilo no corte el río. Conservar el volantín de lunares de la fase 2 y la bandera original.
2. Selfie. Usar `selfie-medio.png` como entrada alternativa de `intro/2-medio.png`. Aplicar el mismo polígono de separación de la pareja y el oficinista. Conservar la pareja actual. El retoque de la boca y la mancha de la camisa viajan con el oficinista. No añadir otro chorro. Revisar a tamaño teléfono al final de su acercamiento.
3. Portada. Componer `portada-verde.png` de 3840 × 2160 sobre la portada estática completa de 16:9. Si el destino es el WebP de 1920 × 1080, reducir la capa al 50 % en ambos ejes antes de unirla. Recortar solo el resultado. Mantener limpios los carteles. Nunca fijar la capa encima de la cámara en movimiento. Conservar `alameda-01.mp4` intacto.
4. Reunión. Componer `junta-charcos.png` sobre `intro/4-fondo.png` antes de exportar. Luego van el muro y los luchadores, en su orden original. Los reflejos de las luces quedan en el suelo. En 1280 × 540 el charco central recibe la gota en (640, 467). Al cambiar de ancho usar el centro del espacio visible y la misma transformación vertical del piso. Evitar que el líquido tape las botas mientras se reúne el grupo.
5. Título. Conservar el logo y el golpe musical. Dejar las composiciones de fondos en el proceso de exportación para evitar nuevas descargas paralelas de PNG. No cargar el JPG ni los MP4 de revisión en producción.

### Movimiento de la última gota

Hoja `gota.png` de 3200 × 800. Cuatro celdas de 800 × 800. No recortar el margen. Anclas locales del contacto con el piso de izquierda a derecha (400, 574), (400, 554), (400, 580) y (400, 575). Proporciones respecto de 1280 × 540. Mantener el centro incluso si cambia el ancho.

| Cuadros de la prueba a 60 fps | Acción |
|---|---|
| 0–37 | Una burbuja del charco pasa de 4 a 33 px de radio. |
| 38–74 | La presión la suelta 37 cuadros antes del golpe. Usar u = (cuadro − 38) / 37. Altura del borde inferior sobre el suelo = 1176 × u × (1 − u) px. La gota parte redonda, alcanza 294 px en el punto más alto y al caer estira la cola hacia arriba. Celda 1 al descenso, escala 0,18 a 0,238. |
| 75–78 | Contacto en el golpe del título a 22,40 s de la intro. Celda 2, escala 0,25 a 0,385. |
| 79–90 | Corona de agua, celda 3, escala 0,29 a 0,57 y vuelta. Las salpicaduras nacen en el piso y vuelven por gravedad. El título aparece desde el cuadro 80 y se asienta en el 105. |
| 91–127 | Celda 4. Ensanchar el charco de 0,60 a 0,82 y disolver desde el 101. |
| 128–167 | Título limpio. Este margen sirve para revisar la lectura en el video. No añadir una espera para jugar. |

La prueba parte a 1,25 s del golpe final. Conservar los 12 compases y el acceso a saltar. En integración revisar en 844 × 390 y 16:9, medir descarga y tiempo de cuadro, y mostrar la secuencia completa muda a alguien nuevo antes de cerrar. Sigue pendiente comprobar que reconozca al oficinista sin explicación y que entienda el origen del contagio.
