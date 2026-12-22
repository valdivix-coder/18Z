# Tarea 3 · Metro en pantalla móvil

B112 local de la rama arte/alameda, basada en 0516375. El número evita reutilizar las compilaciones B103 a B111 que ya figuran en main. Esta rama todavía no incorpora las 22 revisiones propias de main. En la integración hay que conservar los cambios de ambas ramas y asignar una compilación nueva.

## Qué se midió

Chromium 156 en Linux, con entrada táctil emulada. Se midió el trabajo de redibujar únicamente el fondo estático al pelear con el tren detenido o durante el bloqueo inicial de Los Héroes. La animación de los combatientes, las señales y los controles se dibujan por separado. No se midieron los FPS de un teléfono.

| Fondo | Antes, ms por dibujo | Después, ms por dibujo | Degradados lineales por repetición, antes y después |
|---|---:|---:|---:|
| L1 | 9,83 | 0,12 | 55 → 0 |
| L2 | 9,09 | 0,13 | 54 → 0 |
| Los Héroes | 5,66 | 0,10 | 17 → 0 |

Se usó un lienzo de 960 × 540 con willReadFrequently, un dibujo inicial y cinco lotes de 30 repeticiones de cada fondo. Al final de cada lote se leyó un píxel y se dividió el tiempo por 30. Se informa la mediana de los cinco lotes. El navegador puede acelerar o diferir las operaciones de otra manera en un dispositivo físico.

La optimización reserva un lienzo adicional por ruta activa, aproximadamente 1,98 MiB en RGBA de 8 bits por canal. Se reutiliza en la resolución base y únicamente en combate con cámara fija. La prueba en pruebas/test-metro.py compara muestras del fondo directo, el primer dibujo y la repetición. También verifica cambios durante el viaje, la siguiente parada y la salida. El resto de los tamaños conserva el renderizado directo.

## Controles y vuelta a la partida

![Cada fila muestra controles diestros y zurdos en Baquedano](manos.jpg)

Se probaron 640 × 360, 844 × 390 y 1280 × 720, en ambas manos. Para repetir, abrir la campaña en el Metro y esperar a que suban los primeros enemigos. En un perfil de ensayo se puede mantener invulnerable al personaje desde la prueba.

1. Desplazar la palanca a la derecha y pulsar patada con el segundo dedo. Cancelar ambos contactos. Repetir hacia la izquierda. En las 12 cancelaciones se liberaron palanca, botones y vector de movimiento.
2. Aumentar la altura disponible en 30 píxeles y restituirla. En las 12 lecturas los controles inspeccionados quedaron dentro de pantalla y alcanzaron 48 píxeles CSS. Los seis casos conservaron el combate.
3. Girar a vertical con la palanca presionada. Comprobar pausa, cancelar el toque, volver a horizontal y reanudar. Las seis vueltas quedaron sin dirección retenida ni errores de JavaScript.
4. Observación para la tarea 4. Cerca del borde, el botón de agarre activo en modo zurdo puede superponerse a un rival. Evaluar una presentación que conserve la posición y el área táctil. El pulgar no debe perseguir un botón móvil.

## Pendiente en dispositivos

A06 a A11 siguen abiertas. Seguir el [protocolo físico](../CALIDAD.md#6-medición-física) en iPhone y Android de gama media, anotando la compilación que aparece en portada. Probar en un perfil limpio y registrar cada intento en una copia de [mediciones.csv](../mediciones.csv). Separar instalación y navegador, audio habilitado y bloqueado, arranques fríos y calientes. Medir póster, primer control, minuto de combate, percentil 95, peor cuadro, pausa y vuelta desde otra aplicación. Incluir escucha por altavoz y auriculares. No mezclar resultados de la vista previa B102 con esta candidata.

## Regresión local

Pasaron 2.271 comprobaciones de 36 suites en Chromium, incluidas las 150 del Metro. El caso nuevo falló antes del cambio con 55, 54 y 17 degradados lineales reconstruidos por repetición. Tras el cambio pasó en los tres escenarios.
