# 18Z · Demo 05.4 · Santa Lucía, la Alameda y la Línea 1

## Retomar desde B61

La cámara de campaña en `game/stages.js` dibuja el recorrido continuo y el primer plano. La esquiva usa Espacio o el botón táctil. El movimiento dura 12 pasos con 66 de recarga a 60 Hz, sin invulnerabilidad. Mantener los controles para zurdos y las pruebas de aviso, pared, pausa y recarga. La portada queda en caché durante la instalación. Las arenas y el audio se guardan al usarlos.

El tablero vigente es `herramientas/avance.py`. Exigir evidencia para marcar una tarea. No mezclar las puntuaciones parciales del informe 05.1. La fase B ya cubre las nueve tareas. Mantener el conteo de tareas binarias por versión, sin confundirlo con un porcentaje del tiempo estimado. Siguiente validación de la fase A en aparatos físicos. La fase C ya tiene su vagón: `game/metro.js`, cinco estaciones de Baquedano a Los Héroes, con el contrato de las puertas probado. Lo que sigue en C es La Mami y El Boris jugables —hacen falta sus atlas de seis poses—, la combinación en Los Héroes y la Línea 2 hasta Parque O’Higgins.

El salto dura 36 pasos a 60 Hz y alcanza 84 unidades. La altura es independiente del carril y solo evita la carga del corredor a partir de 48 unidades. La patada en el aire hace 34 de daño una vez y respeta la guardia. El agarre captura al rival más cercano a 94 unidades ajustadas por profundidad, sin escudo ni carga, y lo proyecta detrás del jugador en 20 pasos. Aplica 36 de daño al blanco y 18 a vecinos de la caída. Una interrupción suelta al rival. La recuperación tras daño de 12 o más dura 27 pasos y se cancela con Esquiva incluso durante la recarga. Conservar el daño y el plazo de invulnerabilidad originales. Ver `test-combate.py`, `test-fisica.py` y `test-inicio.py` antes de cambiar estos valores.

## Cuál es la línea del juego (dic 2026)

Hubo DOS líneas de desarrollo en paralelo sobre la misma base `c68703c`, y
conviene que quede escrito cuál manda, porque las dos tocan `inicio.html`:

- **Ésta** (`feat/neuralia-santa-lucia`, hoy en `main`) es el juego: arte real de
  Santa Lucía, atlas de seis poses, campaña de la Alameda, seis pistas, modo
  asistido, controles para zurdos, `PLAN-18Z.md` y `GUIA-04-4.md`.
- La otra (`claude/game-start-character-select-7x748f`) construyó una arena
  propia sobre los retratos del reparto, sin arte nuevo. **No va a producción.**
  Lo que aporta y sí vale la pena mirar está escrito en su `CLAUDE.md`: el
  integrador único de movimiento, la perspectiva por profundidad y la
  separación de cuerpos. **No se trajeron tal cual**, y el motivo es concreto:
  el retroceso de aquí es una serie geométrica calibrada a propósito
  (`e.push*=.86`) para que los dos primeros puños mantengan al blanco dentro
  del alcance, y el alcance en unidades (121 / 155) está medido contra esa
  calibración. Cambiar el integrador sin rehacer esos números rompería el
  encadenado, que es la jugada central. Se traen cuando haya con qué medirlo
  en un teléfono, no antes.

## Lo que se arregló al retomar

- **El arnés no arrancaba en este entorno, y no era culpa del juego.**
  Playwright renombró `chrome-linux` a `chrome-linux64`, así que
  `chromium_path()` no encontraba nada y Playwright lanzaba su compilación por
  defecto, que aquí no existe: las doce suites de navegador caían en 0,4 s.
  Ahora se buscan varios patrones y manda `Z18_CHROME` si está. Además
  `test-combate.py` y `test-inicio.py` traían `/usr/bin/chromium` escrito a
  mano: **una suite con la ruta propia es una suite que se apaga sola** el día
  que el entorno se mueve, así que las dos pasan por `ayuda.chromium_path()`.
- **`test-fisica.py`**, que faltaba y la guía pedía por escrito (sección 06):
  las mismas entradas a 30, 60 y 120 Hz tienen que dejar el mundo idéntico
  —paso, id, vida y posición—. Las entradas se programan por PASO de
  simulación y no por cuadro; programadas por cuadro, a 30 Hz se pulsaría la
  mitad de veces y la prueba mediría el guion en vez del motor. Comprobado
  rompiéndolo: con `tick()` una vez por cuadro en vez de por deuda, caen
  cuatro comprobaciones y el mensaje dice cuántos pasos se desviaron.
  También fija que un cuadro de ocho segundos —volver de segundo plano— no
  adelante el mundo de golpe.

## La presentación es estable: el mundo no cambia de tamaño solo

Reportado jugando: «a veces se agranda la pantalla, como si yo la ampliara; eso
desarma la jugabilidad». No era el teléfono. El ancho del MUNDO salía de la
proporción del área visible (`540*vw/vh`), y en un teléfono esa proporción cambia
sin que nadie toque nada: al desplazar, la barra del navegador se esconde y el alto
crece. Medido a 844 px de ancho, que es un iPhone en horizontal:

| alto visible | mundo | escala |
|---|---|---|
| 390 (barra a la vista) | 1169 px | 0,722 |
| 414 | 1101 px | 0,767 |
| 430 (barra escondida) | 1060 px | 0,796 |

Un 10 % de zoom y 109 px de mundo por un gesto que el jugador no hizo.

**Son dos cosas y antes eran una sola.** Ahora la BASE —el ancho del mundo— se mide
una vez y se conserva; el ESCALADO sigue al área visible de ahora, para que nunca se
corte nada. Reglas concretas:
- Mientras se pelea no se rehace **nunca**: el mundo no puede cambiar a mitad de una
  pelea. Lo pendiente se aplica al salir.
- Fuera de la pelea solo se rehace al rotar o al cambiar la ventana de verdad —más de
  un 4 % de **ancho**, que una barra de navegador no puede provocar porque solo toca
  el alto—, y se adopta el alto más grande visto, que es el estado de pantalla
  completa al que el teléfono tiende.
- **El zoom con dos dedos mueve el encuadre y nunca la base.** Esto son dos cosas que
  parecen una: el encuadre sí tiene que seguir al área visible mientras se amplía, o
  los botones quedan fuera de la pantalla —`test-inicio` lo fija desde antes y romperlo
  fue el primer intento, con la guarda que impedía recalcular—; lo que no puede moverse
  es el ancho del mundo, porque entonces ampliar con los dedos cambiaría la partida.

`test-estable` barre el recorrido completo de la barra y exige que el mundo y el
lienzo no se muevan, que el escalado nunca crezca al achicarse la ventana, y que una
rotación **sí** vuelva a medir — sin esa última, «congelar» sería dejar el juego con
el tamaño equivocado para siempre y la prueba pasaría por el motivo contrario.

## Una versión entera o ninguna

El otro reporte: «vuelve y de repente se mezcla con otra versión, como que se corta un
poco». Tenía causa exacta. El service worker iba a la red primero **archivo por
archivo**, y cada uno caía a la caché por su cuenta cuando la red fallaba: con la señal
a medias de una micro se podía servir el `inicio.html` NUEVO y, al segundo siguiente,
el `demo.js` VIEJO. El juego arrancaba hecho de dos versiones. Con buena señal no se ve
nunca, y pedirlo a mano no lo reproduce.

Ahora la unidad es la VERSIÓN, no el archivo:
- **El armazón —documento, estilos y los tres scripts— se descarga entero al
  instalar.** Si falta uno, la instalación falla y el teléfono SIGUE con la versión
  anterior completa. Mejor una versión vieja que funciona que una mezcla que no.
- **Una descarga a medias no deja su caché detrás.** Sin eso dejaba de ser cierto que
  «existe la caché z18-N» signifique «la versión N está entera», que es la invariante
  de la que cuelga todo lo demás. **Lo encontró la prueba, no la lectura del código.**
- Cada versión vive en su propia caché y al activarse se borran las demás. Como los
  scripts llevan `?v=` en la URL, un archivo de otra versión ni siquiera puede
  encontrarse.
- El **documento** sí sigue yendo a la red primero —es lo único que puede enterarse de
  que hay una versión nueva— pero con plazo de 3 s: una señal que conecta y no trae
  datos dejaba la pantalla en blanco teniendo una copia buena guardada.
- La dirección raíz (`/`) tiene ahora su propia regla `no-cache` en `vercel.json`.
  Vercel casa las reglas con la **ruta pedida**, no con la reescrita, así que la regla
  de `/inicio.html` no cubría a nadie: el documento se servía sin `Cache-Control`.

**Y el número de versión deja de ser algo que haya que recordar.**
`herramientas/sellar.py` calcula la huella del armazón —HTML, los tres scripts y el
propio `sw.js`, porque cambiar cómo se cachea es cambiar de versión— y la escribe junto
al número. `chk-arnes` la recalcula y falla si alguien tocó el juego y no subió la
versión. Una correspondencia que hay que recordar a mano es una que un día se rompe en
silencio, y de esa correspondencia depende ahora que no se mezclen dos versiones.

```bash
python3 herramientas/sellar.py          # sube la versión y sella: ANTES de publicar
python3 herramientas/sellar.py --solo   # solo re-sella
```

**El número se VE en la portada** (`DEMO 05.1 · B53`), y `chk-arnes` exige que sea el
que corre. Es la primera comprobación ante cualquier «me sigue apareciendo la versión
anterior», y hay que poder hacerla sin entrar a ninguna consola.

**Ojo con el service worker en las pruebas.** Fuera de HTTPS solo se registra con
`?sw=1`. No es un capricho: `127.0.0.1` también es contexto seguro, y al dejarlo entrar
siempre el service worker empezó a servir `demo.js` desde su caché, de modo que las
suites que lo sustituyen para instrumentarlo dejaron de poder hacerlo — `test-ruta` se
cayó entera. Con la bandera, la única que lo enciende es la suite que lo prueba.

## El reparto, al día (dic 2026)

- **Falzate lleva sombrero, y es VERDE LIMA.** Salfate se reconoce por tres cosas y
  el dibujo ya traía dos —los lentes y la perilla—; faltaba la tercera. El modelo lo
  eligió Simón: copa alta y ala ancha, al estilo del cantante de Jamiroquai. No es un
  adorno al azar: Falzate ya llevaba el verde lima en su ficha (`#a8d746`) y en el
  alien de la polera, así que el sombrero cierra su paleta en vez de pelearse con ella.
  **La cara no se toca.** Los rasgos son de la lámina original —el parecido es
  innegociable— y lo único que el sombrero deja sobre el rostro es su sombra.
  El sombrero vive en `herramientas/sombrero-falzate.py`, no en un directorio
  temporal: es la única forma de volver a generarlo si hay que corregirlo.
  **Cuatro intentos, y cada uno enseña dónde mirar:** el primero flotaba sobre la
  cabeza con un ala enorme y pelusa en todo el contorno (se leía como sombrero de San
  Patricio con pasto); el segundo dejó dos elipses oscuras en las puntas del ala que
  parecían orejas; el tercero mostró dos escalones en los hombros de la copa porque el
  sombreado del cuerpo usaba `ab` (44) y la cúpula `aa` (40); el cuarto, un parche de
  luz con canto vivo donde se tocaban dos gradientes parecidos pero distintos.
  **Se juzga al tamaño real de uso** —la casilla y el panel—, no a tamaño completo.
  El dibujo creció 89 px por arriba, así que: la estatura NO se recalcula desde la
  tinta (se conserva la escala del cuerpo, 485 → 518, regla de las aureolas y las
  boinas), el lienzo se recorta a la tinta otra vez, y el rostro se regenera con
  `rostros.py` con su ancla nueva en `ajuste.json`.
- **«La Soa Evelyn» pasó a «La Tía Evelyn».** Era un nombre escrito tal como llegó.
- **La grilla va en ORDEN ALFABÉTICO** (`localeCompare` en español), y ya no agrupa
  primero a los jugables. Lo que esa agrupación hacía —decir de un vistazo con quién
  se puede pelear— lo dice la **estrella** de la ficha, que es el trabajo que la guía
  gráfica le da (sección 03). Dos señales para lo mismo era una de más.
  **Ojo con lo que arrastró:** seis suites indexaban por posición —«la segunda
  casilla», `GRILLA[0]`— y cayeron de golpe sin que la navegación tuviera nada. Ahora
  se indexa por ID (`ayuda.indice(pg, "lamon")`) o se comprueba LA REGLA en vez del
  nombre que hoy cae en cada casilla. El próximo cambio de orden ya no las rompe.
- **El jugable por defecto sale de `PERSONAJES`, no de `GRILLA`.** El orden de
  `PERSONAJES` no significa nada para la grilla —por eso se ordena sola— pero sí
  aquí: es el orden de producción del plan, y el personaje de la demo es Pedrito. Con
  el alfabético, «el primer jugable» habría pasado a ser El Toño.

## La guardia del selector: un cuerpo, no un péndulo

«Se ve muy fluido pero poco humano.» No era falta de movimiento: todo —peso, flexión
y finta— salía del MISMO seno a la MISMA frecuencia. Se conserva lo que la guía fija
(ciclo de 1,92 s, dos flexiones, una finta corta) y se le suma lo que un cuerpo hace
y un seno no:

1. **El peso se asienta.** El traslado tiene mesetas: 42 % de viaje, 8 % de apoyo, y
   otra vez. Un boxeador no pasa de largo de una pierna a la otra.
2. **Y al apoyar, rebota**, solo cerca de los extremos (de ahí el `|s|³`).
3. **Respirar va a su ritmo**, 3,1 s, que NO es múltiplo de 1,92 a propósito: si lo
   fuera, los dos volverían a coincidir cada ciclo y el bucle se notaría igual.
4. **Las manos llegan tarde**, 95 ms detrás del torso. Sin eso, pecho y puños se
   mueven como una sola pieza de cartón.
5. Y la finta cambia de fase y de duración en cada vuelta, con una función estable
   del número de ciclo — al azar por cuadro temblaría.

**Dos medidas que se probaron para vigilarlo y NO sirven**, anotadas para que nadie
las vuelva a escribir creyendo que prueban algo: «que no sea un seno» por mínimos
cuadrados da 7,3 % con la versión mecánica y 8,1 % con esta, y «que el peso se apoye»
contando velocidades casi nulas da 19 % contra 22 %. Ninguna separa.
La que sí: **la diferencia de pose a un ciclo exacto de distancia** — 0,22 px con la
mecánica y 1,51 px con esta, siete veces. Es la consecuencia observable de que la
respiración vaya a otro ritmo, y es lo que `test-guardia` fija.

## El informe de avance se calcula, no se escribe

`herramientas/avance.py` guarda las tareas del plan en UNA tabla, calcula el
porcentaje por etapa y dibuja el tablero con los mismos datos, así que el número y el
gráfico no pueden contradecirse. El recuento de suites lo LEE de `correr-todo.py`.
Marcar una tarea como hecha exige poder señalar qué la sostiene: la tabla lleva esa
columna.

```bash
python3 herramientas/avance.py avance.png
```

## Perspectiva por profundidad

La franja pisable va de 381 (fondo) a 467 (frente) y hasta la B57 un cuerpo medía lo
mismo en los dos bordes —`const h = player?177:...`, una constante—. Con eso el suelo
no se lee como suelo sino como una pared pintada, y caminar hacia el fondo no se
siente como alejarse sino como subir.

`hondo(y)` vale **1 exactamente en 421**, y esa elección es la pieza clave: ahí nace el
jugador y ahí está calibrado el combate. Los alcances del plan (121 el puño, 155 la
patada) y el retroceso en serie geométrica están medidos a esa profundidad, así que
anclando el 1 ahí **la calibración sigue valiendo tal cual** y la perspectiva solo
varía alrededor: 0,93 al fondo y 1,09 al frente, 16 puntos de recorrido. Las 85
comprobaciones de `test-combate` pasaron sin tocar un número.

**Y escala el ALCANCE junto con el dibujo, no solo el dibujo.** En este motor una
unidad horizontal es un píxel de pantalla a cualquier profundidad; si el cuerpo
encogiera y el brazo no, al fondo el brazo se vería más largo que el cuerpo. Un brazo
mide lo mismo en todas partes: lo que cambia es cuántos píxeles ocupa. Va a la vez en
el dibujo, la sombra, los aros de alcance, el alcance de los tres golpes, el `room`
del retroceso —que tiene que usar el MISMO alcance o el encadenado se descuadra—, el
golpe del zombi, los especiales, las chispas y el aro de carga.

`test-combate` lo fija con tres medidas: que el cuerpo se dibuje más chico al fondo
(se mide la tinta del héroe sobre un lienzo limpio, **no** con `draw()` entero: con el
HUD dentro, el alto medido era constante y la comprobación pasaba igual quitando la
perspectiva — pasó), que una distancia que alcanza al frente no alcance al fondo, y
que en 421 el puño llegue exactamente a 121. Tres mutaciones, cada una cae.

## La esquiva es un cambio de carril, no un parpadeo de invulnerabilidad

Hasta la B58 la única defensa era caminar, y eso deja el combate en una sola dirección
—atacar o esperar—. La B58 y la B59 la resolvieron con **tres botones propios**
(Esquiva, Salto y Agarre; Espacio, L e I con teclado) en vez de con un gesto: en
horizontal el pulgar ya tiene palanca, puño y patada, pero el botón se lee de un
vistazo y el entrenador puede nombrarlo.

**La pieza de diseño es que NO da invulnerabilidad.** `p.inv` no se toca: lo que te
salva es haber salido del carril, no haberte vuelto intangible doce pasos. Son 52
unidades de desplazamiento lateral en 12 pasos, con la velocidad cayendo al final
(`u*(2-u)`), y 66 pasos de recarga. Que la defensa sea **espacial** es lo que la
engancha con el resto del motor: la carga del corredor falla porque pasa por donde ya
no estás, la profundidad cambia el tamaño del cuerpo al cruzar, y esquivar nunca
puede degenerar en apretar un botón mientras llueven golpes. Atacar esquivando no
hace nada (el puño y la patada se descartan), así que el movimiento cuesta su turno.

**Si la pared impide salir hacia donde apunta el gesto, se sale hacia el otro lado.**
Sin eso, pegado al borde del carril la esquiva se gastaba la recarga sin mover al
jugador: un botón que a veces no hace nada y nunca dice por qué.

**La recuperación temprana es la otra mitad.** Un golpe de 12 o más deja 27 pasos de
aturdimiento, y Esquiva los cancela —incluso durante la recarga— a cambio de levantarte
sin esquiva para lo que venga. Es la decisión de riesgo que convierte el aturdimiento
en algo que se juega en vez de algo que se espera.

**Hubo una segunda implementación en paralelo y se descartó la mía, no la suya.** La
de la rama `claude/...` era doble toque de dirección con 11 pasos **intocables**,
recuperación de 15 y espera de 38. Funcionaba y estaba probada, pero las i-frames son
justo lo que hace que una esquiva se pueda apretar a ciegas, y el doble toque obliga a
medir plazos —el primer intento usó `performance.now()` y rompió `test-fisica`, porque
a 30, 60 y 120 Hz las teclas caen en el mismo paso pero a distinta hora; hubo que
pasarlo a pasos de simulación—. El botón dedicado no tiene ese problema. **Lo que sí
sobrevive de aquel intento es la lección:** cualquier plazo de entrada se mide en
PASOS DE SIMULACIÓN, nunca en milisegundos de reloj, y `test-fisica` existe para
cazarlo.

## El vagón de la Línea 1, y el contrato que hace posible la etapa C

La etapa C empieza, como estaba escrito, por la prueba de un vagón entre Baquedano y
Universidad Católica en dirección San Pablo. Lo construido es la pata completa:
**Baquedano · U. Católica · Santa Lucía · U. de Chile · Los Héroes**, en
`game/metro.js`.

**La diferencia de fondo con la Alameda, de la que cuelga todo lo demás:** allí la
posición en el mundo es cámara + x de pantalla y el mundo se desplaza con el jugador.
Aquí el vagón está QUIETO en pantalla y lo que viaja es el tren, así que `travel()`
mueve el túnel y **no toca `player.x`**. No se puede dejar nada atrás: lo que sube,
sube contigo.

- **La franja pisable sigue siendo 381–467**, la misma de la arena, y no es pereza:
  `hondo()` vale 1 en 421 y los alcances del plan (121 el puño, 155 la patada) con su
  retroceso en serie geométrica están medidos contra esa franja. Un pasillo más
  estrecho habría obligado a recalibrar el combate entero para ganar cuatro píxeles de
  verosimilitud. La prueba lo fija leyendo el `floor` de las cinco estaciones.
- **El contrato de las puertas** —lo que el plan pide por escrito— vive en SEIS líneas
  de `travel()`, una encima de la otra: las hojas solo se mueven con el tren detenido y
  el tren solo arranca con las hojas cerradas. Juntas no se pueden separar por
  descuido. `test-metro` recorre la pata entera paso a paso y exige cero pasos con una
  hoja abierta y el tren en marcha, y cero metros recorridos con las puertas sin
  cerrar.
- **El tren no cierra con zombies a bordo.** Es `locked`, el mismo mecanismo con el que
  la Alameda espera a que se despeje un hito, y es lo que convierte la pata en una
  sucesión de peleas con un tramo de respiro en medio. Entre estación y estación el
  conductor no para: ese tramo es el descanso.
- **Suben por las puertas, no por el canto de la pantalla.** Para eso `reinforce()`
  acepta ahora una `entrada` opcional —sin ella se entra por el borde, como siempre—:
  en un vagón, aparecer en el canto es atravesar el testero. Y nacen mirando al
  jugador, porque la puerta puede quedar a cualquiera de sus dos lados.
- **El andén se asoma 200 unidades antes de frenar.** Es el aviso de que las puertas
  van a abrir, y llega antes que cualquier rótulo: primero se ve la luz del andén por
  las ventanas y después el letrero. Medido: a mitad de túnel 0 %, entrando 64 %.
- **La inercia es SOLO visual.** Las correas y los pasamanos se van hacia atrás al
  acelerar, pero no empuja a nadie: el combate está calibrado en `demo.js` y un
  escenario no puede tocarlo. Si algún día empuja, se recalibra antes.

### Y lo que de verdad desbloquea la etapa C: el motor dejó de saber dónde está
`demo.js` tenía `Alameda.` escrito en 19 sitios. Ahora tiene `via.`, y las dos patas
cumplen el mismo contrato (`create · travel · back · front · sectors · wave · pista ·
aviso · avance · salida · final · …`). Con eso, el Metro no obligó a tocar el motor más
que para preguntar, y las etapas D y E tampoco lo harán.

**El contrato no se escribe a mano en la prueba: se LEE de `demo.js`.** `test-metro`
busca cada `via.algo` en el fuente del motor, trata como obligatorio lo que se usa sin
`?.` y como opcional lo que lleva `?.` —hoy solo `gam`, que es un hito de la Alameda—,
y exige que las dos patas cumplan la lista. Una lista escrita a mano se habría quedado
vieja justo cuando hay que enterarse. Es el mismo patrón con el que `chk-arnes` vigila
el arnés: la prueba lee el código, no una copia del código.

### Cómo se entra, hoy
Al despejar la Alameda, el botón del parte dice **«LÍNEA 1 ▸»** en vez de «OTRA VEZ» y
el traspaso hereda vidas, puntos, zombies y tiempo: la partida sigue siendo UNA. No se
tocó la portada —añadir un quinto botón habría anunciado una etapa a medias a todo el
que abra el juego— y **la Alameda conserva su cierre**: «STAGE 1 CLEAR». Desde el
selector se reanuda con «CONTINUAR» si hay partida guardada, porque cambiar de
personaje dentro del vagón conserva la pata.

### Nueve mutaciones, y la que no cayó enseñó más que las ocho que sí
Ocho tumbaron su comprobación a la primera. La novena —quitar el `r.locked=true`, o sea
que el tren parta sin esperar a que el pasillo quede limpio— **no cayó: colgó la suite
300 s**. Un `while(!r.locked)` dentro de la página no termina nunca si la condición deja
de cumplirse, y `page.evaluate` no tiene plazo propio. **Una prueba que se cuelga no es
mejor que una que no puede fallar: no informa.** Todos los bucles de `test-metro` van
acotados y el tope se comprueba; con eso, esa misma mutación tumba cuatro
comprobaciones en vez de colgar.

## El sonido arranca con el primer gesto, sea cual sea

Ningún navegador deja sonar sin un gesto, así que lo que se puede garantizar es que
**ningún gesto se desperdicie**. `onTap` ya destrababa, pero solo cuando el toque le
llegaba: `alTocar` corta la propagación en todos los botones, de modo que si el primer
toque de la persona caía en uno que no llamara a `wakeAudio()` a mano, el permiso que
el navegador acababa de dar se perdía. Medido con la regresión: **el primer toque en
«PRÁCTICA», en «JUGAR» o en «CAMPAÑA» no encendía el sonido.**

Ahora hay una escucha en fase de **captura** sobre `window` para `pointerdown`,
`touchend` y `keydown`: corre antes que cualquier manejador y ninguno se la puede
comer. Y durante la intro hay una invitación grande y centrada —«TOCA PARA OÍR
SANTIAGO»— que se va sola en cuanto suena; la etiqueta de la esquina no la veía nadie,
y el sonido es la mitad de esa pieza.

**El botón de sonido se EXCLUYE de esa escucha, y no es un detalle.** Destrabar en
captura deja el audio vivo antes de que corra su propio manejador, así que el botón
leía «ya se oye» y **el primer toque silenciaba en vez de encender**. Además su
condición pasó a ser la misma que pinta el icono (`A.on && A.live() && A.started`): así
el botón no puede hacer lo contrario de lo que dibuja.

**Y una cosa que se intentó y se revirtió, anotada para que nadie la repita:** quitar
el `e.detail` del guardia de `alTocar` —que deja pasar el click sintético de un toque
táctil y ejecuta el botón dos veces—. El remedio fue peor: **Enter sobre la portada
dejó de abrir el selector**, porque un click de teclado llega justamente con
`detail 0` y el plazo lo bloqueaba. El doble disparo se resolvió donde dolía (la
exclusión del botón de sonido); esa línea se queda como estaba.

## El teléfono se mide solo (etapa A)

`PLAN-18Z.md` § 03 A pide medir en aparatos reales y eso no se puede hacer desde aquí:
un Chromium de escritorio da un techo, no el número del teléfono. Lo que sí se puede
hacer —y es lo que hay ahora— es que **el teléfono se mida solo**. Con un cronómetro
en la mano, «¿cuánto tardó el póster?» se contesta con un número inventado; el
navegador ya sabe exactamente cuándo pintó el primer contenido.

`MEDIDA` recoge primer cuadro (`first-contentful-paint`), retardo del primer toque
—del dedo al cuadro siguiente, que es lo que se percibe y no hay API que lo dé en
Safari—, tiempo desde pulsar jugar hasta que corre la pelea, duración de cada cuadro
del lazo, vueltas de segundo plano, errores, y si el arranque fue frío o caliente
(`transferSize` de `demo.js`). **No se envía a ningún lado**: se lee y se copia.

Se abre con **tres toques en el rótulo de Neuralia** de la portada. No hay botón a
propósito: esto es para quien está probando, no parte del juego.

**Y una trampa que costó media hora:** `const MEDIDA = ...` en un guion clásico NO
queda en `window`, así que `demo.js` —que es otro archivo— no lo veía y las medidas
del lazo se perdían en silencio, con el panel mostrando ceros convincentes. Va como
`window.MEDIDA`, y `test-medicion` exige que el recuento de cuadros sea mayor que
cero: con el enganche quitado, cae.

Lo que queda de la etapa A son las seis medidas en aparato: cinco arranques fríos y
cinco calientes en un iPhone con Safari y en un Android de gama media. Ahora son
abrir, jugar un minuto, tocar tres veces el rótulo y copiar.

# 18Z · Demo 03 · Santa Lucía

La portada vuelve al logo original y el selector muestra el icono completo.
La apertura interpola los cinco segundos originales a 360 fotogramas en 7,5 s.
Hay seis pistas accesibles en Banda sonora. Solo Santa Lucía es jugable.
El tema de combate se atenúa al recibir o dar golpes y durante la pausa.
Las voces de esfuerzo son sintéticas. Consultar README.md para regenerarlas.

Se revisó la rama claude/game-start-character-select-7x748f hasta acd7168.
Su arena tiene ocho fichas jugables y sustituye a La Mon y Falzate por La Primera
y Juancho. Se mantuvieron los tres atlas de la demo 02 y sus ocho fichas.
Se adaptaron el gruñido al anticipar el ataque, el aro de carga y el destello
dentro del lienzo. El especial sigue siendo automático a los 1,2 s.

## Historial

# 18Z · Demo 02 · Santa Lucía

El estado actual se describe en README.md. El selector muestra ocho personajes.
Pedrito, La Mon y El Toño tienen atlas de seis poses. Tatán, La Mami, El Boris,
La Soa Evelyn y Falzate tienen fichas estáticas. En combate solo se oyen ambiente
y efectos. K corresponde a patada y el especial se carga con J.
La partitura «Alameda en cenizas» acompaña la introducción y los menús.
Ejecutar `cd pruebas && python3 correr-todo.py` antes de publicar.

## Archivo de decisiones previas

## Contexto histórico de la versión 1.8

Los detalles siguientes son antecedentes del selector y del arte anterior a la demo.

## Regla no negociable
**El arnés vive DENTRO del repositorio.** Nada que sirva para verificar el juego
puede vivir en un directorio temporal: se recicla el entorno y se pierde entero, con
la documentación describiéndolo semanas como si estuviera ahí. `chk-arnes.py` exige
que cada suite esté seguida por git.

Y su corolario: **una prueba que no puede fallar no es una prueba.** Antes de dar una
por buena, rómpela a propósito y comprueba que cae.

## El reparto es UNA sola lista
`PERSONAJES` en `inicio.html` es la única fuente de verdad. De ahí salen la portada,
la grilla, el rótulo en mayúsculas, la escala del panel y la precarga.

```js
{id:"tatan", nom:"Tatán", w:437, h:508, sexo:"h"}
```
- `id` → sus dos archivos: `assets/p-<id>.webp` (cuerpo entero, recortado al píxel) y
  `assets/f-<id>.webp` (rostro, proporción 135×82).
- `w,h` → de ahí sale la **escala compartida**, en la portada y en el panel.

**Cómo se fija el alto — es lo que decide si alguien "se ve más grande".** El alto de
la tinta NO sirve: incluye aureolas, boinas y melenas, así que normalizar por él
encoge el cuerpo de quien lleva algo encima y deja entero el de quien no lleva nada.
De ahí venía que Don Francis se viera más grande. Lo que hace que un reparto se lea
como uno es que las **cabezas** midan parecido. Medido en un mismo cuadro, con todos a
234 px: Don Francis 35 px de cara, Tatán 33, Pedrito 31, Don Alberto 31, La Primera 27
— un 30 % de diferencia. Igualar del todo daría alturas de 436 a 579 y La Primera
pasaría por encima de todos, así que se iguala **con tope**: la altura se acerca a la
que igualaría las caras pero se acota a **[470, 530]**. La disparidad de caras baja de
1,30 a 1,18 y la de estaturas se queda en 1,13.
- `sexo` → `"h"` o `"m"`. Lo usa la alternancia de la portada, nada más.

**Un dibujo más caricaturesco se va al SUELO de la banda, y está bien.** Juancho está
dibujado con cinco cabezas de alto —achaparrado y con la cabeza enorme— mientras el
resto anda en siete. Medido a la misma escala, su cabeza da 52 px contra los ~35 de
Tatán y Don Alberto: igualarlas pediría bajarlo a 316, muy por debajo del mínimo. Así
que el tope lo deja en **470**, el suelo, y se lee como lo que el dibujo dice que es —
un tipo bajo y ancho— en vez de como alguien más grande que el resto. La proporción del
dibujo daba 541: **el número que imprime `sumar-personaje.py` no es una estatura**, es
la proporción de la lámina, y hay que medirlo contra otros dos antes de dejarlo.

**El orden de la lista no significa nada.** La grilla se ordena sola por nombre
(`GRILLA`, con `localeCompare` en español para que Tatán y La Tía Evelyn caigan donde
corresponde) y la portada se sortea (`portadaDelDia()`). Se puede pegar una línea
nueva donde caiga.

## La portada no tiene protagonista
Cada carga sortea **cinco** alternando hombre y mujer, centrados, empezando al azar
por uno u otro. Elegir unos fijos sería decidir quiénes son los importantes, y aquí
todos lo son. Con 18 hay decenas de miles de combinaciones y crecen solas: no hay
nada que ajustar al sumar gente.

**La escala se mide contra el techo FIJO del reparto** (`ALTO_MAYOR`), no contra el
más alto de los cinco de hoy. Si se midiera contra el subconjunto, un mismo personaje
se vería de distinto tamaño según la compañía y el logotipo cambiaría de porte en cada
carga. Lo único que cambia es **quiénes** salen. `test-portada.py` lo comprueba
recargando doce veces y exigiendo que cada personaje mida siempre lo mismo.

Un efecto secundario conocido: con 12 hombres y 6 mujeres, una mujer sale **2,0 veces**
más seguido que un hombre — no es un fallo sino la consecuencia de exigir alternancia
con un reparto desparejo. Se empareja solo a medida que el reparto se equilibra.

**Sumar a alguien es un comando y una línea:**
```bash
python3 herramientas/sumar-personaje.py dibujo.png elmario "El Mario"
cd pruebas && python3 correr-todo.py
```

**La altura NO se saca del recorte.** Cada dibujo llega encuadrado por su cuenta, así
que su alto en bruto es una decisión del encuadre y no la estatura del personaje.
Todos los altos cuelgan de **La Naya**, la única que viene de la lámina original donde
los seis estaban a una escala. Factor `488/1182 = 0,4129`, válido mientras los dibujos
sigan llegando con este encuadre (tinta de ~1170 a 1210 px de alto).

## El recorte del fondo blanco, y sus tres condiciones
`herramientas/recortar.py` reconoce **tres** entradas y elige sola: fondo blanco
plano, fondo ya transparente, y **damero incrustado** — un PNG sin canal alfa donde el
damero de "transparente" quedó pintado. El tercero llega cuando el archivo se exporta
por el camino equivocado y es el peor de los tres: no se ve como fondo hasta ponerlo
sobre oscuro. Se reconoce por neutralidad y se desmatiza contra el gris **local**,
porque el damero baja hasta 219 y contra 255 el borde sale aclarado.

También limpia **motas sueltas**: píxeles aislados que no se ven pero estiran la caja
de recorte, y la caja es lo que fija la proporción. El Compadre llegó con 2 px en su
columna izquierda y las seis siguientes vacías: su proporción salía 0,993 en vez de
0,831.

**El encuadre del rostro se verifica a ojo, no hay comprobación automática.** Se
probaron dos métricas —piel al centro del recorte y piel pegada al borde de arriba— y
**ninguna separa** un recorte bien puesto de uno con la cara fuera de cuadro (23,3 %
el malo contra 22,6 % el bueno). Lo que sí se comprueba es que el rostro **corresponda
al cuerpo actual**, regenerándolo y comparando. Cuando el detector de cara falla se ancla a mano en
`herramientas/ajuste.json`: `[alto, subida, x opcional, y opcional]`. Falla de dos
maneras ya vistas: a La Primera le puso el centro en el 34 % del ancho cuando estaba en
el 51 %, y con Juancho se fue a la **cresta del gallo** que lleva bajo el brazo —es roja
y cumple la regla de piel—, dejando la cara en el 32 % cuando está en el 51,5 %. Ahí el
ajuste lleva sus cuatro números.

Cuando el fondo es blanco plano, el relleno desde el borde quita el fondo exterior,
pero **no** las islas que quedan encerradas entre los mechones del pelo — y esas se
leían como tajos blancos sobre el fondo oscuro del juego.

Separarlas del dibujo legítimo necesita **tres condiciones juntas**, y cada una tapa
un agujero que costó una vuelta entera:
1. **entorno oscuro** — sin esto se borra una camisa blanca dentro de un traje azul;
2. **cerca del fondo real** — sin esto se borran el cierre, la cadena y la hebilla de
   una parka, que también son blancos sobre ropa oscura pero viven en medio del pecho;
3. **en la mitad de arriba** — sin esto se borran los cordones de unas zapatillas.

**El color no sirve para separarlos:** el dibujante usa el mismo blanco para la camisa
y para el fondo (medido: hueco de pelo 250,3; camisa 252,6). Está en
`herramientas/recortar.py` y lo vigila `chk-arte.py`, que mide **superficie total** y
no islas sueltas: un destello en unos lentes cumple las mismas tres condiciones.

## Decisiones de diseño que no conviene deshacer

**El cambio de pantalla es un CORTE tapado por el destello, no un fundido.** Las
recreativas cortan; y un fundido obliga al teléfono a dibujar las dos escenas a la vez
—con sus dos lienzos de fuego y sus dos fondos— durante medio segundo. El destello
llega a su máximo a los 52 ms, así que el cambio ocurre a los 70, a plena luz.
Medido: mezcla visible **0,000**. `test-transiciones.py` lo fija.

**La cortina rebota.** Baja acelerando, toca el suelo a los ~900 ms, rebota un 3,6% y
se asienta a los 1.180. El golpe metálico suena en el toque, no al final de la
animación. El sonido de persiana no es una muestra: son cientos de chasquidos cuya
frecuencia sigue a la velocidad de la cortina. El oído reconoce una persiana por el
**ritmo**, no por el timbre de un golpe suelto.

**El panel PLAYER 1 está desde el primer cuadro**, no forma parte de la cortina. El
módulo es **una sola imagen** usada dos veces con recortes complementarios al 65,371%:
así la cortina baja sola y al terminar no hay costura.

**El botón «TOCA PARA INICIAR» se ancla a la línea de suelo MEDIDA**, no a un número
escrito. Ya se sentó una vez encima de unas botas. La composición vertical es un
presupuesto que cierra: `6 + 228 (logotipo) + 12 + 234 (personajes) = 474`, y abajo
`8 + 48 del botón + 10`. Si tocas una pieza, vuelve a cuadrar la suma.

**El cuerpo de letra de los rótulos se MIDE, no se deduce del largo del nombre.** Y si
un nombre no entra ni al mínimo legible, **se condensa en horizontal en vez de
cortarse**: la placa centra su texto, así que un recorte se comería las dos puntas.
Ojo: los rótulos se vuelven a ajustar en `document.fonts.ready`, porque lo medido
antes de que llegue Bungee fue la tipografía de respaldo.

**Ningún toque se traga en silencio.** Un `<button disabled>` ni siquiera recibe el
evento: CONTINUAR usa `aria-disabled` y avisa con zumbido y sacudida.

**La precarga va en dos tiempos.** Al arrancar solo los rostros (~16 KB cada uno,
tienen que estar en el cuadro en que la cortina termina de subir); los cuerpos de
quienes no salen en la portada, al **entrar** a la selección, donde hay 1,2 s de
cortina por delante y el gesto ya dijo que la persona está eligiendo.

## El icono de la app, y por qué falla en silencio
El arte del icono **lo entregó Simón** —«18Z» sobre Santiago ardiendo— y el maestro es
`assets/icon-512.png`. No hay copia aparte del original: guardar las dos cosas era
pagar dos veces por la misma imagen, y 512 px ya es el tamaño más grande que pide
cualquier sistema (Android 512, iPhone 180). De ahí salen los otros tres con
`herramientas/icono.py`; pasándole una imagen se cambia el maestro y se rehace todo:

```bash
python3 herramientas/icono.py arte-nuevo.png
```

**El maestro va en color directo, sin paleta.** Con 256 colores pesaba 176 KB en vez
de 528, pero el cielo se bandeaba (error medio 4,8 y picos de 141 medidos sobre este
arte). Es la cara de la app; los 350 KB se pagan.

**Dos reglas de Android que no se pueden saltar:**
1. **Sin canal alfa.** El lanzador compone lo transparente sobre BLANCO, así que un
   icono transparente se ve como un cuadrado blanco. Todo se aplana antes de guardar.
   En iPhone `apple-touch-icon` siempre fue opaco, así que la regla lo cubre de paso.
2. **El `maskable` se recorta.** Android le aplica la forma del sistema —círculo,
   cuadrado redondeado, gota— y solo garantiza el **80% central**. En este arte el «1»
   arranca a un 6% del borde y la «Z» termina a un 95%: sin encoger, la forma del
   sistema se come las dos puntas. El arte entra al 78% y el hueco lo rellena una copia
   **ampliada y desenfocada de sí mismo**, que continúa el cielo y el escombro en el
   sitio que les toca. Un marco de color plano habría dibujado un borde donde el arte
   se acaba, que es justo lo que un maskable no puede tener.

**El nombre instalado está en TRES sitios y tienen que decir lo mismo:** `name` y
`short_name` del manifiesto (Android) y `apple-mobile-web-app-title` (iOS). Si se
separan, la app se llama distinto según el aparato.

**Y el nombre instalado es «18-Z», no «Zombies en el 18».** El escritorio de Android
corta la etiqueta cerca de los 12 caracteres, así que el nombre largo se vería
«Zombies en…». El nombre completo vive en el `<title>` de la página —«18-Z: Zombies en
el 18»—, que es lo que se ve en la pestaña y lo que se comparte. `chk-icono.py` **no
fija el texto**: fija que los tres coincidan y que quepa bajo el icono. Un nombre puede
cambiar; que la app se instale con dos nombres distintos, no.

**El service worker existe por la instalación, no por la velocidad:** Android no ofrece
instalar (WebAPK) sin uno que atienda `fetch`. Va a la **red primero** siempre —
sirviendo desde la caché, un teléfono se queda con la versión vieja, arte incluido, y en
una app instalada eso no se arregla recargando. Por lo mismo, `vercel.json` prohíbe
cachear `manifest.json` y `sw.js`.

Nada de esto se ve desde el escritorio: un manifiesto que apunta a un archivo que ya no
está no da ningún error, Android simplemente cae a su icono de respaldo. Por eso hay una
suite entera vigilándolo — y comprueba la zona segura **devolviendo a su tamaño el 80%
central del maskable y comparándolo con el maestro**, que es la única forma de afirmar
que el arte cabe entero.

**Una sola puerta de entrada, un solo manifiesto, un solo service worker.** Convivieron
un rato dos montajes de PWA hechos en paralelo —`index.html` envolviendo el juego en un
iframe, con `manifest.webmanifest`, `service-worker.js` e `icons/`— y eso no es
redundancia sino un fallo: dos service workers en el mismo ámbito se pisan (gana el
último que se registra) y **cada puerta trae su propio manifiesto y su propio
`apple-mobile-web-app-title`**, así que la app se instalaba con un nombre u otro según
por dónde hubiera entrado la persona — «18Z» desde el envoltorio y «Zombies en el 18»
desde el juego. Se quedó el juego directo: sin iframe, el título de iOS y el manifiesto
que se leen son los suyos. `chk-icono.py` lo fija.

## Cuatro trampas al medir (parecen fallos de la app y no lo son)
1. **El escenario está escalado** (`transform: scale`). `offsetWidth` da píxeles de
   maquetación y `getBoundingClientRect()` los ya escalados. Mezclarlos inventa
   desbordes que no existen — me pasó, y reporté un fallo que no existía.
2. **`offsetWidth` no ve las transformaciones.** Un texto condensado con `scaleX`
   sigue midiendo su ancho original.
3. **Medir a mitad de una animación.** El personaje del panel entra desde 46 px más
   abajo durante 620 ms: midiendo antes, *todos* parecen cortados por el marco.
4. **El eco de consola de un recurso que falta no trae la URL.** Los 404 los vigila el
   detector de respuestas, que sí la ve.

## Cómo trabajar con Simón
- **Cambios quirúrgicos.** Ediciones mínimas y localizadas, no reescrituras.
- **Explica el *por qué*, no solo el arreglo.**
- **Mide antes de afirmar.** Varias veces la medición desmintió lo que parecía obvio a
  ojo, y también al revés: lo que parecía un fallo era la prueba mal escrita.
- **Verifica en el navegador, no en la cabeza.** Cada ronda de arte se juzga sobre el
  fondo oscuro del juego y al tamaño real de la casilla, no a tamaño completo.
- Si un personaje nuevo es ambiguo, **pregunta cuál es cuál**. Un nombre bajo la cara
  equivocada es el error más caro de este proyecto.

## Pendientes
- **El juego en sí.** Hoy CONTINUAR vuelve al inicio.
- **La Naya es la única con arte de la primera lámina**; si llega su versión nueva, es
  reemplazar dos archivos y ajustar su ancho.
- Quedan **12 casillas libres** en la grilla.
- Nombre a confirmar: **«La Soa Janet»** está escrito tal como llegó; podría ser
  «La Sra. Janet».
