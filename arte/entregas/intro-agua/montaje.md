# Encargo 9 · Montaje de los planos 2 y 3

Referencia para integración. El clip de aprobación dura 5,60 s a 30 cuadros/s. Arranca al entrar al Mapocho. En la intro completa, sumar un compás de ciudad a los tiempos de esta tabla. Para el juego, sincronizar con la música y usar los cuadros solo como referencia de posición.

Lienzo de 3200 × 1350. El origen es la esquina superior izquierda. Cada par (x, y) ubica la esquina de la celda completa con su margen transparente. No recortar por contenido. Aplicar la misma escala y el mismo recorte de pantalla a todas las capas.

## Mapocho · Cuadros 0–111

1. Dibujar `rio-fondo` y `rio-gente` a lienzo completo. Usar una sola variante de la gente. La versión principal lleva tres carteles pintados. `rio-gente-lisa` queda como reserva para otros textos.
2. En `rio-agua`, leer de izquierda a derecha y luego de arriba abajo. Cada celda mide 1600 × 675 y cubre el lienzo al doble de tamaño. Mostrar cuatro cuadros por celda, sin duplicar la última al volver. En dos compases entran siete ciclos.
3. Superponer la primera celda de `rio-flota` (800 × 640) en (827, 713) a 426 × 341. Oscilación vertical de ±7 px. Mantener visible V-17. Cubrir con `rio-frente` a lienzo completo. El tubo está vertiendo desde el primer cuadro.
4. Volantín seco de `assets/intro/cometa-01.webp` por delante del tubo, entrando por la derecha. Guiar el centro del papel desde fuera del cuadro a (1626, 887). Mantener despejados los tres carteles. En el cuadro 53, cambiar a la segunda celda de `rio-flota` en (1072, 618) a 737 × 590. Dos ondas cortas y gotas en (1617, 998) durante medio segundo. Dejarlo derivar 38 px a la derecha y 24 hacia abajo hasta el corte.

## Llave · Cuadros 112–167

Orden de fondo a frente. Primero `llave-fondo`, luego `llave-chorro` y al final `llave-oficinista`. El agua pasa por detrás de los labios. La boca del grifo queda fija. El chorro usa celdas de 640 × 960 en (2075, 639) a 300 × 456. Cada pose del oficinista mide 1600 × 1350 a tamaño natural. El corte inferior del torso queda fuera de campo.

| Cuadros inclusivos | Agua | Oficinista | Posición |
|---|---|---|---|
| 112–122 | 1 · limpia | 1 · sorbo | (745, 47) |
| 123–130 | 2 · mezclada | 1 · sorbo | (745, 47) |
| 131–139 | 3 · verde | 1 · sorbo | (745, 47) |
| 140–153 | 3 · verde | 2 · mano al cuello | (635, 57) |
| 154–167 | 3 · verde | 3 · giro | (586, 42) |

Probar sin sonido a 844 px y con recorte central 16:9. Revisar los labios en el cambio a verde y que el tubo no tape el papel. Reservar las dos esquinas inferiores para la interfaz. La próxima fase debe conservar el mechón negro, la corbata roja, la camisa y el goteo en la selfie. Mantener intacto el paneo de la Alameda.
