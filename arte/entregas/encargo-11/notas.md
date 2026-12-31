# Encargo 11 · Entrega 3

**Para mirar:** [intro.mp4](intro.mp4) (38,75 s, 1920×810, con sonido), [agua.mp4](agua.mp4) (el que toma agua: normal y a un tercio de velocidad), [cierre.mp4](cierre.mp4) (normal y a un cuarto) y [guion.jpg](guion.jpg). `revision.md`, `borrador.mp4` y `transicion-AB.mp4` son de la entrega 1 y quedan como registro.

El juego no se ha tocado: nada en `game/`, `assets/` ni `main`.

## Lo que pidió Simón

| Pedido | Qué hicimos |
|---|---|
| Que beba de verdad, sin moverse tanto | Se queda quieto con la boca abierta. El agua le cae adentro, rebalsa y le corre por el mentón. Solo se le mueve la garganta, tres veces y apenas |
| La hora del día | Un reloj desde el 17 de septiembre a las 08:00 hasta el 18 a las 00:00, justo cuando cae el «18» |
| Que la luz acompañe | Mapocho a mediodía, plaza de tarde, café al anochecer y la Alameda cada vez más oscura |
| El micrófono en blanco | Es de «Noticias Z», un canal inventado |
| Nombres muy rápidos | De a dos, frente a frente. Cada uno se queda 50 cuadros (0,83 s) en vez de 25. La intro dura lo mismo |
| Interferencia real | Grabaciones del campo magnético de un monitor y de un celular metido en un parlante, con nieve y clic de canal |
| Hilo que se corta | La cuerda de un arco que se suelta y un látigo. Ya no hay nada sintético ahí |
| Protesta más fuerte | Multitudes, silbidos y cacerolas a compás. Antes la canción las tapaba; ahora están unos 6 dB por encima de ella |
| Volumen | De −16 a −14 LUFS |
| Destellos del final | El rayo se apaga una sola vez, la viñeta pasó de naranja y blanco a morado, y el agua sube sin detenerse |
| Arco rojo bajo la «O» | Fuera. Los dos arcos son lo único que cambia en el último cuadro respecto de la B165 |

También corregimos, tras una revisión con ojos nuevos: las venas verdes que tenía antes de tomar agua, la ceja que se deformaba, el sol que se veía de noche y el reloj que tapaba un cartel.

## Qué está medido

- **Sonido:** −14 LUFS y pico de −1,5 dBTP. Un programa que reconoce sonidos distingue la multitud y los vítores en la protesta. La interferencia la reconoce solo a medias, porque cada corte dura menos de medio segundo. Ninguna persona del equipo ha oído la mezcla.
- **Destellos:** los cambios de luz de más de un cuarto de la pantalla no pasan de tres en un segundo (un destello y medio). Por zonas chicas todavía se marca hasta un 38 % del cuadro, casi todo por el movimiento de la cámara y del agua. Es una medición propia, no una prueba certificada.

## Qué falta

1. Una protesta con voces en español. Lo que suena es gente gritando, sin palabras que se entiendan. No encontramos una grabación en español de uso libre que pudiéramos bajar desde aquí.
2. Montarla en el juego: pasar las escenas a clips bajo los topes de 9 MB en total y 500 KB para partir, correr las pruebas y mirarla en un teléfono.
3. Pistas de sonido separadas y tomas sueltas para redes.

## Cómo se vuelve a armar

Todo en `motor/`, con `B11=<carpeta de trabajo>` y `Z18_CHROME=<Chrome>`. Primero `exporta11.py cuadros` prepara las láminas. Después, en este orden: `fondos.py`, `hora.py`, `marca.py` y `logo.py`; luego `protesta.py`, `bebe.py`, `transforma.py`, `gente.py` y `luchadores.py todos $(seq 0 54)`. Al final, `sonido11.py` mezcla y `exporta11.py video` arma la película.
