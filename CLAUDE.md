# Zombies en el 18 — contexto del proyecto

## Qué es
Juego de pelea arcade de zombis chilenos para **celular en horizontal**, pensado para
circular durante la semana del 18 de septiembre. Es un **único archivo HTML/CSS/JS
vanilla** (`inicio.html`), sin frameworks ni paso de compilación, publicado como
artefacto: **https://claude.ai/artifact/MqbqNLnCRz58UxP6Z7RypM**

El estándar que pide Simón, repetido en cada ronda: *digno de premios internacionales
de diseño de videojuegos*. Y lo más importante de todo: **el parecido de cada
personaje con su dibujo es innegociable**.

## ⏱️ Estado (léelo en 10 segundos)
- **Hecho:** pantalla de inicio (intro en video + coreografía + banda sonora
  sintetizada), **selección de personaje** (cortina metálica) y **LA ARENA: el
  combate**, con puño, patada, especial por carga, física de verdad y perspectiva.
- **Reparto: 18 dibujos. Elenco en la grilla: 8** (`ELENCO_IDS`). Los otros diez no
  se tiran: son los **zombis** contra los que se pelea.
- **El juego ya existe.** CONTINUAR entra a pelear con quien se eligió.
- **Jugable hoy: UNA, La Mami.** Decisión de Simón para la primera prueba de verdad.
  Los otros siete del elenco siguen en la grilla, apagados y con la cinta **PRONTO**.
- **Regresión: 12 suites**, dentro del repo en `pruebas/`.
  Se corre con `cd pruebas && python3 correr-todo.py`.
- Versión publicada: **v2.0** (se ve al pie de la pantalla de inicio).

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

## La banda sonora es SINTETIZADA, y se calla al pelear
Un mp3 son dos o tres megas que hay que descargar antes de que suene nada y que se
queda viejo en la caché del teléfono. La partitura entera pesa **cero bytes**: se
genera contra el reloj del audio, así que tampoco puede quedar desacompasada.

**Está en re menor porque el arpegio del título ya lo estaba.** La música y el golpe
del logotipo tienen que vivir en la misma casa.

**El guiño chileno está en el RITMO, no en un adorno.** La cueca va en 6/8 y su gracia
es la **hemiola**: el rasgueo acentúa 1-3-5 mientras el bajo acentúa 1-4, así que el
mismo compás se oye en dos métricas a la vez. Tocada lenta y en menor suena a fonda que
ya no existe, que es exactamente el tono de un apocalipsis el 18. Un charango alegre
encima habría sido un chiste.

**La guitarra es Karplus-Strong de verdad** —ráfaga de ruido en una línea de retardo del
largo de un período, con el eco filtrado y realimentado—, o sea el modelo físico de una
cuerda pulsada. Por eso suena a cuerda y no a «bip». Cada nota se hornea una vez y se
guarda.

**El reloj NO es `setTimeout`.** Un temporizador de JavaScript llega tarde y desigual, y
el ritmo cojearía. Se agenda por adelantado contra el reloj del audio: cada 120 ms se
escribe lo que suena en los próximos 500. El juego puede dar un tirón de 200 ms y la
música no se entera. `test-musica` lo mide por **autocorrelación** de la envolvente.

**El ducking no es un adorno: es lo que deja oír el pulso.** El pedal y el colchón se
agachan un instante en cada golpe y vuelven solos. Medido sobre la envolvente: sin él
el transitorio solo subía un **68 %** sobre la base y el ritmo se oía como un zumbido
con bultos; con él sube al **93 %**. Y se prueba leyendo la ganancia del colchón, no
por un umbral de salida: cualquier umbral que cazara esto estaría elegido para que
cayera, que es justo lo que este proyecto no hace.

**El motivo VUELVE cada ocho compases, y eso es la mitad del trabajo.** Antes la nota
salía de una lista con un índice que avanzaba a saltos: no repetía nunca y por eso no
se recordaba nunca. Un tema que regresa es lo que convierte un colchón en banda sonora.

**EN LA ARENA NO HAY MÚSICA, y es una decisión.** Lo que queda son incidentales: el
fuego, el viento, las sirenas lejanas y —atado a la acción— el **gruñido del zombi al
armar el golpe**, que avisa de que ese va a pegar. O sea información, no decorado. El
ambiente SUBE de 0,62 a 0,78 para ocupar el sitio que deja la música, así que el
silencio es de música y no de sonido.

## Tres buses y un limitador
Antes todo caía en un solo nudo: «subir la música» era subirlo todo. Ahora `mus`
(se apaga al pelear), `amb` (sigue) y `bus` (los efectos, que nunca se tocan porque son
la respuesta al dedo). El limitador va al final porque un golpe encima de un acorde
sumaba por encima de 1.0 y el navegador recortaba la onda — ese era el chasquido sucio.
`A.nivel(bus, valor, seg)` mueve con rampa: un cambio de ganancia instantáneo es un
escalón en la onda, y un escalón se oye como un «pop».

## La arena: DOS golpes, y la diferencia se nota en el dedo
Dos botones que hacen lo mismo son un botón con dos nombres, así que están medidos:

| | alcance | daño | impulso | recuperación |
|---|---|---|---|---|
| **Puño** | 118 | 12 (26 al tercero) | 150 (300 al tercero) | 0,24 s |
| **Patada** | 158 | 24 | 420 | 0,40 s |
| **Especial** | 330 | 46 | 760 | 0,62 s + 6 s de espera |

**El alcance de la tabla es el del BORDE DE ADELANTE.** Desde que hay perspectiva
se mide en el suelo y no en píxeles de pantalla, así que al fondo vale un 80 %.
`colocar()` deja a los dos en el borde de adelante justo para que «118» siga
significando algo.

El puño es del que se abusa; la patada es con la que se abre hueco cuando hay tres
encima. `test-arena` coloca un zombi **a 140 px** —fuera del puño, dentro de la patada—
y exige que el puño no llegue y la patada sí. Si alguien los iguala, cae.

**El especial sale al SOLTAR, no al llegar a la carga**, y eso es lo que lo vuelve una
jugada en vez de un temporizador: se puede sostener esperando a que se junten. A los
0,6 s el aro del botón se completa y avisa; pasados **1,5 s** se suelta solo como puño
normal, porque apoyar el pulgar sin querer dejaba el especial colgado y el juego se
sentía trabado.

**La animación sale de UN SOLO dibujo por personaje.** No hay láminas de fotogramas:
cada estado es una deformación —el puño adelanta y estira, la patada se echa atrás y se
abre, el dolor gira—, que es lo mismo que ya hacía el reposo del panel PLAYER 1. Por eso
los jugables son ocho y no uno.

**Y los zombis son el propio reparto, zombificado al cargar:** se le quita el color a la
piel, se hunden los medios tonos y el conjunto se tira a verde. Encaja con lo que el
juego dice que pasó —en el 18 se convirtieron todos— y no cuesta un dibujo nuevo. Se
hornea **una vez** con `getImageData`, y no con `ctx.filter` en cada cuadro: ese filtro
no existe en los Safari que todavía andan sueltos, y ahí los zombis habrían salido a
todo color sin ningún aviso.

**Paso fijo a 60 Hz con deuda acotada.** El combate se calcula siempre a 60 por segundo
aunque el teléfono pinte a 40, así que el alcance de un golpe no depende de lo que rinda
el aparato. La deuda se acota a 8 pasos: sin tope, volver de segundo plano con ocho
segundos acumulados haría 480 pasos en un cuadro y el juego daría un salto. Medido en
este entorno con golpes y movimiento: **60 fps, peor cuadro 16,8 ms**. Ojo, eso es un
techo de escritorio — el número del teléfono solo se sabe en el teléfono.

**`hidden` no gana contra un `display` propio.** El parte se quedaba encima del combate
con el atributo puesto y el juego parecía colgado: el atributo solo pone `display:none`
desde la hoja del NAVEGADOR. De ahí la regla `#parte[hidden]{display:none}`.

**Un toque al aire no puede abrir la selección encima de una pelea.** `onTap` es global y
no sabía de la arena: cualquier toque fuera de los botones la tapaba con la grilla. Van
dos cerrojos —la guarda en `onTap` y `stopPropagation` en los botones del parte—, porque
el primero depende de que `abierta` siga en pie y `cerrar()` justo la baja.

## La física: un solo integrador, y el suelo es un suelo
Lo que se sentía mal no era un número: eran tres caminos escribiendo la posición por
su cuenta —la palanca, el paso del zombi y un campo `empuje` aparte—, así que un zombi
golpeado mientras caminaba se movía dos veces en el mismo cuadro y el empuje se podía
cancelar solo. Ahora **la entrada da aceleración, el roce frena, los golpes meten
impulso, y recién al final se escribe la posición**.

- **Los números están elegidos, no tanteados.** `ACEL 1900` px/s² sobre `VMAX 232` px/s
  son 0,12 s hasta la punta; `ROCE 2600` son 0,09 s hasta parar. Por debajo se siente
  resbaloso y por encima vuelve a ser una ficha arrastrada.
- **`roza()` distingue caminar de volar.** Por encima del tope lo que hay es empuje y
  frena con `ROCE_EMPUJE` aunque se esté acelerando; por debajo solo frena quien soltó
  el dedo. Y `avanza()` no deja que acelerar pase del tope **pero tampoco que frene lo
  que ya venía más rápido por un golpe**: sin esa segunda mitad, correr contra el
  empuje lo anulaba en un cuadro y un golpe no empujaba nada.
- **El golpe también empuja a quien lo da.** Es el peso del cuerpo yendo detrás del
  brazo, y es la mitad de que pegar se sienta. La patada empuja más porque se lanza con
  todo el cuerpo.
- **Recibir un golpe es un impulso, no un teletransporte.** Eran 20 px escritos a mano
  y se veía como un salto de la imagen.
- **El tranco avanza con la VELOCIDAD, no con el tiempo:** al frenar, el vaivén se apaga
  solo en vez de cortarse a media zancada.

**La perspectiva es la mitad de que el suelo se lea como suelo.** Antes el alto era una
constante: alguien al fondo medía lo mismo que alguien al frente y la franja pisable se
leía como una pared pintada. `escalaDe(y)` va de **0,80 al fondo a 1,00 al frente** —20
puntos, que es lo que se nota sin que nadie parezca cambiar de estatura al caminar— y
alcanza a tres cosas a la vez: el tamaño del dibujo, la sombra y **el alcance de los
golpes**. Lo tercero no es un adorno: sin escalar el alcance, el mismo golpe llegaría
más lejos justo donde todo se dibuja más chico, y se vería fallar pegando.
`test-arena` lo mide con un solo número —140 px, dentro de la patada al frente (158) y
fuera al fondo (126)—, y los dos salen de la tabla, no de tantear hasta que pase.

**Dos cuerpos no ocupan el mismo sitio.** El jugador se podía quedar DENTRO de un zombi
—dos siluetas superpuestas, imposible saber a quién se le está pegando— y los zombis se
apilaban en una columna. `separar()` los trata como dos discos **en el plano del
suelo**: la profundidad se divide por el escorzo (0,58) para medirla en la misma unidad
que el ancho, o un metro al lado y un metro hacia el fondo no valdrían lo mismo. Se
reparte al revés de la masa, con el mismo criterio que el impulso: el pesado cede menos.

**Un zombi muerto se CAE, no se esfuma.** Gira sobre el pie hacia donde lo mandó el
golpe, se aplasta al tocar el suelo y recién al final se desvanece. Desvanecerlo desde
el primer cuadro era una línea menos y se llevaba por delante lo único que hace que
rematar a uno se sienta: verlo caer. Por eso la compactación de la lista mira
`cayendo < 1` y no solo la vida.

**La sacudida mueve el LIENZO, no la escena.** Desplazar a los actores obligaría a
deshacerlo antes de calcular cualquier colisión, y bastaría olvidarlo una vez para que
el combate dependiera de la cámara. El HUD no se sacude: un número que tiembla no se
lee, y la barra de vida es justo lo que hay que poder mirar cuando hay temblor.

## El escenario se hornea UNA vez
El fondo es un dibujo de 1920×1080 y se **reescalaba en cada cuadro**, con tres rellenos
de pantalla completa encima —velo y viñeta— que no cambian nunca: cuatro operaciones del
tamaño de la pantalla por cuadro para dibujar siempre lo mismo. Ahora `componer()` lo
cuece en un lienzo aparte al medir y pintar es **un** `drawImage` ya del tamaño justo.
Medido con la sonda: **0,02 ms** por cuadro de dibujo, contra los 16,6 que caben en 60 fps.

- **El velo y la viñeta no son adorno: el fondo tiene que perder.** Es un dibujo lleno
  de detalle y los luchadores son siluetas del mismo tamaño; sin hundirlo, el ojo no
  encuentra al personaje en medio del escombro. Es lo mismo que hace `.atmos.vig` en la
  portada, y por eso el escenario respeta la guía gráfica sin repintarse.
- **Encuadre «cover», no estirado.** Estirarlo deformaba el cerro según el ancho del
  teléfono.
- **La tercera capa es nueva:** una franja cálida sobre la zona pisable. Era lo único
  que faltaba para que se vea **dónde** se puede caminar.
- **`MARGEN = 10` px de aire alrededor**, porque si no, al sacudir la cámara asomaría el
  borde negro del lienzo.

## Hoy se juega con UNA: La Mami
Decisión de Simón para esta primera prueba, y es la correcta: la pelea se afina con un
personaje —física, alcance, peso del golpe— y recién cuando está bien se replica.
Afinar ocho a la vez es no afinar ninguno. Es una lista: `JUGABLES_IDS`.

- **Los otros siete NO se sacaron de la grilla.** Esconderlos era una línea menos y
  decía algo falso —que el juego es de una sola persona—; además la portada se quedaba
  sin alternancia (hacen falta tres de cada sexo para armar la fila de cinco) y el
  reparto, que es la gracia del juego, desaparecía. Se quedan a la vista, apagados y con
  la cinta **PRONTO**, que es exactamente lo que son.
- **La casilla tiene TRES estados y no dos:** libre, PRONTO y vacía. `data-who` se pone
  solo en las libres, así que lo que la regresión mira sigue siendo «con quién se puede
  pelear»; las de PRONTO llevan `data-pronto` y `aria-disabled`.
- **Sin texto, una cara apagada parece un error de carga.** De ahí la cinta.
- **`nuevoYo()` también lo comprueba.** Si llega un id que no está habilitado —una
  pantalla vieja en caché, un enlace guardado— se cae al primero de la lista en vez de
  arrancar una pelea con alguien que todavía no está afinado.
- **`SEL.__pruebas.mostrar(id)` existe por la regresión, no por el juego.** La suite
  mide, personaje por personaje, que el dibujo entre en el marco a la escala compartida
  —así se descubrió que Don Francis se veía más grande—. Con siete en PRONTO esa medida
  se apagaría para ellos sin que nadie se enterara, y volverían a abrirse meses después
  con el encuadre sin mirar. La sonda no cambia quién puede PELEAR: eso lo decide
  `JUGABLE` dentro de la arena.

## El elenco son OCHO, y es UNA línea
`PERSONAJES` sigue con los dieciocho: su arte está en el repo y los que no se eligen son
los zombis. Lo que se acota es quién se puede elegir, y de `ELENCO_IDS` salen la grilla,
la portada, la escala del panel y la precarga.

Los ocho de hoy: Tatán, El Toño, El Boris, La Mami, La Tía Evelyn, Pedrito, La Primera y
Juancho. **Cinco los nombró Simón; los otros tres los elegí yo** —Pedrito porque es con
quien se venía peleando, y La Primera y Juancho porque la alternancia de la portada
necesita al menos tres de cada sexo para armar una fila de cinco—. Si sobra o falta
alguien, es esa línea.

**Falzate (Juan Andrés Salfate) NO está, y no por olvido:** no existe
`assets/p-falzate.webp`. El parecido con el dibujo es innegociable, así que inventarle
una cara sería el peor error posible aquí. Llega la lámina y entra con un comando.

**Los ocho van CENTRADOS en la grilla, calculado y no escrito a mano.** Con dieciocho,
llenarla de corrido se veía bien; con ocho dejaba veintidós casillas vacías a la derecha
y el bloque se leía como una lista a medio cargar. Dos filas de cuatro al centro usan
las mismas casillas pintadas en la lámina del módulo, así que no hubo que redibujar
nada. El centrado vertical redondea hacia abajo: con cinco filas y dos usadas el centro
exacto no existe, y dejar más aire arriba cuelga el bloque del techo.

## El trabajo de Codex vivía solo en Vercel (dic 2026)
Codex construyó una arena jugable —`demo.js` + `demo.css`, fuentes propias y arte nuevo
(`cerro-01`, `pedro-01`, `zombi-01`, `micro-01.mp3`)— y la **desplegó directo a Vercel
sin pasar por git**: el repositorio se quedó en septiembre y `main` no sabía nada.

Eso es exactamente lo que la regla no negociable de este archivo prohíbe, y costó caro:
al retomar, **ese arte no se pudo recuperar** —el despliegue no es alcanzable desde el
entorno de trabajo— así que la arena se rehízo con los dibujos que sí están en git. Si
`cerro-01`, `pedro-01` y `zombi-01` aparecen algún día, son tres archivos en `assets/` y
el cargador los puede preferir; mientras tanto el juego funciona sin ellos.

**Lo que sí se conservó de aquella ronda son las decisiones**, no el código: la arena en
canvas, el reparto de tres oleadas y la idea de que CONTINUAR entre a pelear.

**Y una que se revirtió a propósito:** Codex había cambiado el lockup del título por el
icono de 512 px más un `<strong>ZOMBIES EN EL 18</strong>` en texto. El logotipo de la
portada vuelve a ser `assets/logo.webp`, que es el dibujo de verdad. El icono «18Z» es
el isotipo y su sitio es el lanzador, no la portada.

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
- **Falzate**, en cuanto llegue su dibujo. Y confirmar los ocho del elenco.
- **El arte de la arena de Codex** (`cerro-01`, `pedro-01`, `zombi-01`): está solo en
  el despliegue de diciembre y no se pudo bajar. Hoy la arena usa `intro-frame0.webp`
  de fondo y los sprites del reparto.
- **Más escenarios.** Hoy la arena es una sola: Santiago ardiendo.
- **La Naya es la única con arte de la primera lámina**; si llega su versión nueva, es
  reemplazar dos archivos y ajustar su ancho.
- Quedan **22 casillas libres** en la grilla, de las 30.
- Nombre a confirmar: **«La Soa Janet»** está escrito tal como llegó; podría ser
  «La Sra. Janet».
