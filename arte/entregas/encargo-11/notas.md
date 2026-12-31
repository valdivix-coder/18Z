# Encargo 11 · Versión final (31 de diciembre)

**Para presentar:** [intro-neuralia.mp4](intro-neuralia.mp4), la intro con la firma de Neuralia al final (44,25 s). **Sin firma:** [intro.mp4](intro.mp4) (38,75 s). Las dos en 1920×810, 60 cuadros, con sonido. [guion.jpg](guion.jpg) la muestra toma por toma y [cierre.mp4](cierre.mp4) repite el final a un cuarto de velocidad. El sonido por separado: [música](sonido-musica.flac) y [efectos](sonido-efectos.flac). `revision.md`, `borrador.mp4` y `transicion-AB.mp4` son de la entrega 1.

**En el juego desde la B166.** La intro que ve el jugador sale de los mismos cuadros.

## Último pedido de Simón (30 de diciembre, 23:34)

| Pedido | Qué hicimos |
|---|---|
| No se oye el trueno, solo la explosión | Sonaban juntos. Ahora la gota cae en el cuadro 1950, el rayo pega en 1988 y el agua revienta en 2025: tres golpes a la misma distancia. Entre el trueno y la explosión hay un respiro de unos 15 dB |
| Brillos que cortan la explosión | Salieron la viñeta morada de tres cuadros, las puntas naranjas del «18» y el brillo que cruzaba el logo. El rayo es una sola línea que se adelgaza. Las vetas del agua son más grandes y corren hacia un mismo lado |
| La hora, solo hasta los personajes | El reloj se va en 1471, antes de la primera tarjeta, y no vuelve |
| La música baja y vuelve raro | Ya no sube de golpe. Se hunde desde 1875, como si se la tragara el agua; calla con el rayo; vuelve en 2025 con la explosión y se abre a medida que el agua escurre. En 2100, el tiempo más fuerte de la canción, cae el «18» |
| Banderitas muy rápidas | La onda de la tela tarda 74 cuadros en vez de 21, cerca del ritmo con que se mueve la gente |
| El Mapocho, estático | El agua se dibuja de nuevo en cada cuadro. El caño bota un golpe de líquido por pulso (cada 25 cuadros): se ve bajar, salpica, abre un anillo que cruza el río, mece el tambor y arrastra burbujas. También suena |

Lo de la entrega 3 sigue: el que bebe con la boca abierta, los doce de a dos con 0,83 s por nombre, Noticias Z, la protesta y la interferencia con grabaciones reales. De dónde viene cada sonido: [CREDITOS.md](sonidos/CREDITOS.md).

## Qué está medido y qué no

- **Sonido:** −14 LUFS y pico de −1,4 dBTP. Un programa que reconoce sonidos oye «explosión» y «estallido» en el trueno, y «agua» en la explosión. Ninguna persona del equipo ha oído la mezcla.
- **Destellos:** medición propia, no certificada. Por zonas chicas se marca hasta un 38 % del cuadro en la selfie, por el movimiento de la cámara; en el estallido, un 18 %.
- **Teléfono real:** pendiente. Todo se probó en un navegador de escritorio con pantalla de teléfono.
- **Voces en español en la protesta:** pendiente. Se oye gente gritando, sin palabras que se entiendan.
- **Versión vertical** para historias y reels: no está hecha.

## Cómo quedó en el juego

La película lleva personas, agua y luz calculadas cuadro a cuadro, y un teléfono no alcanza a dibujarlas en vivo. Por eso `game/intro.js` ahora reproduce seis tramos de video (`assets/intro/`), que se turnan sin que se note, siguiendo la hora de la música. El dibujo en vivo de la B165 quedó en `motor/intro-165.js`: es la base sobre la que trabaja este motor.

- **Peso:** 484 KB para partir y 8,9 MB en total, dentro de los topes (500 KB y 9 MB).
- **El último tramo** se dibuja con el logo donde lo pone la portada, para que al entrar al menú no se mueva.
- **Pantallas más cuadradas:** la película va entera, con franjas oscuras que se abren cuando el agua revienta.
- **Si el teléfono no deja correr videos,** la historia va en láminas.
- **«SALTAR INTRO»** subió junto al botón de sonido: abajo tapaba los nombres.
- **Logo:** el del menú es el limpio, sin los dos arcos rojos.

## Cómo se vuelve a armar

Todo en `motor/`, con `B11=<carpeta de trabajo>` y `Z18_CHROME=<Chrome>`.

```text
exporta11.py cuadros <carpeta> 960 0                   # la primera vez, prepara las láminas
fondos.py, hora.py, marca.py, logo.py                  # fondos, luz, micrófono y logo
protesta.py, bebe.py, transforma.py, gente.py          # las personas
luchadores.py todos $(seq 0 54)
sonido11.py mezcla.wav efectos.wav musica.wav
exporta11.py dibuja <cuadros> 1920                     # los 2.325 cuadros; con «desde hasta», un trozo
exporta11.py juego <cuadros> efectos.wav musica.wav    # lo que lleva el juego
firma.py intro.mp4 mezcla.wav intro-neuralia.mp4       # la versión para presentar
```

Después de `juego`, sellar la versión (`herramientas/sellar.py`) y correr `pruebas/test-intro.py`.
