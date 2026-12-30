# Encargo 11 · Entrega 2

**Para mirar:** [intro.mp4](intro.mp4) (38,75 s, 1920×810, con sonido), [volantin.mp4](volantin.mp4) y [cierre.mp4](cierre.mp4) (primero a velocidad normal, después a un cuarto) y [guion.jpg](guion.jpg). `revision.md`, `borrador.mp4` y `transicion-AB.mp4` son de la entrega 1 y quedan como registro.

El juego no se ha tocado: nada en `game/`, `assets/` ni `main`.

## Lo que pidió Simón

| Pedido | Qué hicimos |
|---|---|
| Transición A | Los techos se estiran por la velocidad y se vuelven el cielo del río |
| El volantín no vuelve | Sacado. Se hunde en el Mapocho y ahí termina |
| La hora | 08:12, 20:15 y 21:03, siempre abajo a la izquierda. Los números corren al entrar |
| Limpiar el arco bajo el «1» | `logo-limpio.webp`. Es lo único que cambia en el último cuadro respecto de la B165 |
| Emblema del Metro | Se queda |
| Sin cañería verde | Eliminada. El verde sale directo de la llave en 552 |
| Transformación fluida | De 625 a 824 es un solo plano. El que bebe es un solo dibujo que se dobla, sin piezas con cortes |
| Luz en todos | Sol, flash, incendio y agua verde iluminan a las personas y a las banderas |
| Menos banderas | Fuera la gigante y las del quiosco del café. Quedan la guirnalda de la selfie, la franja del logo y las que ya venían en los dibujos de fondo |
| Protesta viva | Puños, gritos, lienzos con viento, cuatro carteles, una olla y una cuchara |
| Sonido realista | Grabaciones libres, 82 en la carpeta (ver [sonidos/CREDITOS.md](sonidos/CREDITOS.md)), más el hilo y la televisión, que son sintéticos |
| Presentar mejor a los personajes | Una viñeta por persona, con su gesto y su nombre, 25 cuadros cada una |
| Mejor final | El agua nace de la poza, EN EL entra como una pincelada, el 18 cae entero y la poza escurre |

Los rostros de los doce no se deforman: la cabeza se mueve entera.

## Qué está medido

- **Sonido:** −16 LUFS y pico de −1,8 dBTP. Nadie lo ha oído todavía.
- **Saltos:** solo en los cortes, los golpes y las interferencias buscadas.
- **Destellos:** los cambios de luz que toman más de un cuarto de la pantalla no pasan de dos pares por segundo. Por zonas sueltas, con otra medición más estricta, hasta un 42 % del cuadro cambia más de tres veces en un segundo durante el estallido, casi todo por el dibujo del agua en movimiento. Es una medición propia: antes de publicar conviene pasar el video por una prueba certificada.

## Qué falta

1. Montarla en el juego. Las figuras son secuencias de imágenes y el estallido es pesado para un teléfono: hay que pasar las escenas a clips, bajo los topes de 9 MB en total y 500 KB para partir.
2. Correr las pruebas del juego y mirarla en un teléfono.
3. Pistas de sonido separadas y tomas sueltas para redes.

## Cómo se vuelve a armar

Todo en `motor/`, con `B11=<carpeta de trabajo>` y `Z18_CHROME=<Chrome>`: `exporta11.py cuadros` prepara las láminas; `fondos.py`, `protesta.py`, `bebe.py`, `transforma.py`, `gente.py` y `luchadores.py` dibujan las figuras; `logo.py` separa el logo; `sonido11.py` mezcla y `exporta11.py video` arma la película.
