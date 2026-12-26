# 18Z · Encargo de dibujos nº 2: La Víspera

> Paco y las manos con el papel ya están en el juego. Los fondos, el conductor y el periodista pasaron al [encargo nº 5](ENCARGO-5.md), con medidas corregidas.

Para el modelo que va a **dibujar**. La historia de la etapa 1 ya funciona en el juego con arte provisional. Tu trabajo es reemplazar ese arte **sin cambiar qué se cuenta ni dónde va cada cosa**. Lee antes [ENCARGO.md](ENCARGO.md): valen las mismas reglas de estilo, parecido, subida y revisión. Este documento solo agrega lo nuevo.

**Míralo funcionando:** https://18-z.vercel.app → CAMPAÑA. Para verlo otra vez, pausa → VER NOTICIEROS.

## La visión, en cuatro frases

1. Es **un día que se descompone**: mañana celeste, tarde tibia, atardecer violeta, noche azul con incendios. Cada escena es más oscura que la anterior.
2. **El chiste está en que nadie se da cuenta.** Los zombis aparecen al fondo mientras el rótulo habla de otra cosa. Se tienen que ver, pero no son el titular.
3. **Lo real contra lo absurdo.** Los lugares se reconocen (La Moneda, el Congreso, Plaza Baquedano). Lo absurdo es lo que pasa en ellos.
4. **El podio vacío es la imagen de la historia.** Nadie, ni el dibujo ni el texto, dice quién debía estar ahí.

## Así se ve hoy

![Noticieros](referencias/vispera/noticieros.webp)
![Papel y decisión](referencias/vispera/papel-y-decision.webp)
![Jefe, papel en el suelo y cierre](referencias/vispera/jefe-papel-y-cierre.webp)
![Portadas](referencias/vispera/portadas.webp)
![Televisor](referencias/vispera/televisor.webp)

## Qué dibujar, en orden de importancia

### 1 · Paco Zombie, el jefe → `arte/entregas/paco/hoja.png`

Hoy es el zombi obrero pintado de verde. Necesita ser él: un carabinero de Fuerzas Especiales convertido, más ancho y más alto que cualquier luchador, uniforme verde oscuro roto, casco con visor trizado, ojos violeta, chaleco. **Sin escudo ni bastón en la mano** (los dibuja el juego) y sin insignias ni nombres reales.

1536 × 1024, seis celdas de 512, fondo #FF00FF. Mira a la **IZQUIERDA**, igual que los zombis del juego:

| | 1 | 2 | 3 |
|---|---|---|---|
| Arriba | Paso, brazo adelantado como si llevara escudo | Paso con la otra pierna | Embestida: cuerpo echado adelante, brazo al frente |
| Abajo | Carrera agachada, sin escudo, furioso | Aturdido, echado hacia atrás | **Caído de espaldas**, a lo ancho de la celda, mano abierta |

### 2 · Las manos que sostienen el papel → `arte/entregas/<id>/manos-atras.png` y `manos-adelante.png`

Para los ocho personajes. En primera persona: son *tus* manos. 1920 × 1080, fondo #FF00FF. `atras` trae palmas, dedos y mangas; `adelante`, solo los dos pulgares que pisan el papel. Los pulgares apoyan cerca de (640, 640) y (1280, 640). El papel ocupa de x=440 a 1480 y de y=30 a 800: déjalo libre. Lo que pase de y=820 queda tapado por el recuadro de texto.

| Personaje | Manos y mangas |
|---|---|
| El Toño | Terno azul, puño blanco, gemelo |
| El Boris | Camisa celeste arremangada, antebrazo con el faro tatuado |
| La Mon | Sin mangas, antebrazos tatuados con flores, uñas rojas |
| Pedrito | Chaqueta negra, borde de la bufanda burdeos, manos mayores |
| La Mami | Chaqueta azul marino, manos mayores, uñas claras |
| Tatán | Terno negro, puño celeste |
| La Tía Evelyn | Chaqueta verde lima, uñas cuidadas |
| Falsate | Polera negra: antebrazos desnudos |

### 3 · Siete fondos de noticiero → `arte/entregas/vispera/<nombre>.png`

**3200 × 1350, sin fondo magenta.** Lo importante va entre x=400 y x=2800: en teléfonos angostos se cortan los lados. **La franja de y=850 hacia abajo queda tapada por el rótulo.** Nada de letras en el dibujo, salvo «El Kioskito»: los textos los pone el juego. Tampoco dibujes zombis donde dice «el juego los agrega».

| Archivo | Hora | Qué se ve |
|---|---|---|
| `calle` | 08:12, mañana fresca | El kiosko abriendo, gente yendo al trabajo. El juego agrega dos zombis que caminan |
| `ramadas` | 13:05, sol de mediodía | Fondas a medio armar en el parque, parrillas, banderas, un fondero de brazos cruzados. El juego agrega uno al fondo |
| `congreso` | 18:40, luz artificial | **La que más te necesita.** Hemiciclo visto desde atrás: unos duermen, otro mira el celular, otro pide la palabra, dos ya son zombis y muerden al de al lado. Arriba al centro (x 1100–2100, y 0–420) va un tablero del juego: déjalo despejado. Personas inventadas, ninguna reconocible |
| `moneda` | 20:15, atardecer | La Moneda, periodistas armando trípodes. El juego agrega tres zombis |
| `plaza` | 21:03, noche | Plaza Baquedano con incendios lejanos y humo. El juego agrega al zombi que ataca |
| `estudio` | 21:50 | Set de noticias rojo, luces fallando, papeles en el suelo. Centro libre: ahí va el conductor |
| `podio` | 22:30, noche cerrada | Podio presidencial con tres micrófonos y una estrella simple, dos banderas, alfombra roja, La Moneda detrás con luces que se apagan. Un vaso de agua a medio tomar. **Nadie en el podio.** El juego agrega a los cuatro que lo atacan |

### 4 · El conductor zombi → `arte/entregas/vispera/conductor.png`

1720 × 1320, fondo #FF00FF. Busto de frente detrás de la mesa, terno impecable, micrófono de solapa, piel verde, sonrisa de noticiero que no se va. No se parece a nadie real.

### 5 · El periodista → `arte/entregas/vispera/microfono.png`

1320 × 1240, fondo #FF00FF. Desde abajo a la izquierda, un brazo tembloroso sostiene un micrófono de espuma con un cubo liso (el juego le escribe el canal).

## Lo que no se toca

- Los **textos**, los titulares y su diagramación. Si se te ocurre un chiste mejor, escríbelo en `notas.md`.
- Los **logos reales** de los medios. El juego usa los nombres con letra propia, a pedido de Simón. No los dibujes.
- Personas reales: ni presidentes, ni parlamentarios, ni periodistas. Solo los ocho luchadores se parecen a alguien.
- Todo lo que esté fuera de `arte/entregas/`, y la rama `main`. Se sube a `arte/hojas`.

## Listo cuando

- [ ] Tapando el rótulo con la mano, cada escena dice sola qué hora es y qué anda mal.
- [ ] Se ve bien a 13 cm de ancho, el tamaño de un teléfono.
- [ ] Las siete escenas parecen del mismo día y del mismo juego.
- [ ] Paco Zombie da más miedo que el zombi obrero y se distingue por la silueta.

## Mensaje para copiar

```text
Eres el ilustrador de 18Z, un juego de peleas arcade chileno. Lee completos arte/ENCARGO.md y arte/ENCARGO-2.md
en https://github.com/valdivix-coder/18Z (rama main) y mira las imágenes de arte/referencias/vispera/.
Haz el encargo nº 2 en su orden, empezando por Paco Zombie. Muéstrame cada pieza antes de seguir con la próxima.
Sube cada archivo tú, apenas esté listo, a la rama arte/hojas, dentro de arte/entregas/. No toques nada más.
```

## Para quien integre después (no es tarea del ilustrador)

1. `git fetch origin arte/hojas` y revisar que solo cambie `arte/entregas/`.
2. **Fondos:** reducir a 1600 × 675 WebP y guardar con nombre NUEVO (`assets/vispera/calle-2.webp`), porque el servidor guarda el arte siete días. Cambiar el nombre en `game/historia.js` (`fondo(...)` y `precarga`). `herramientas/vispera.py` queda como registro de lo provisional.
3. **Manos:** en `papel()` de `game/historia.js`, reemplazar los dos `<g>` de `mano()` por `manos-atras` y los de `dedos()` por `manos-adelante`, como `<image>` de 960 × 540. Conservar el SVG de respaldo para quien no tenga.
4. **Paco:** nuevo archivo en `via.assets` de la Alameda (al final, sin mover los tres primeros); usarlo en `sprite()` y `dibujaCaido()` cuando `a.paco`. Volver a medir dónde se apoya el escudo en `dibujaEscudo`.
5. Mirar capturas, `test-historia`, `test-blindado`, y regresión completa.
