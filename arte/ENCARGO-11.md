# 18Z · Encargo nº 11 · Dirección de arte y animación de la intro

Encargo de Simón, 30 de diciembre de 2026. **Ustedes son el equipo de dirección de arte y animación de «Zombies en el 18».** Proponen, deciden, dibujan, animan, sonorizan y dejan la intro montada en el juego y en video.

**La meta:** que la intro sea el hito gráfico del juego. Es la primera pieza que verá la gente en redes, así que tiene que detener el dedo en los primeros segundos y terminar con un título que se recuerde. Después de ustedes la recibe un equipo audiovisual para los últimos retoques.

**Qué se busca:** movimiento fluido y con peso, una historia que se entienda sin sonido, transiciones con intención, sonido pegado a la imagen y un solo estilo de principio a fin.

## Por dónde partir

| Qué | Dónde |
|---|---|
| La intro de hoy, con sonido | [intro-B165.mp4](referencias/encargo-11/intro-B165.mp4) · 36,25 s, 60 cuadros por segundo, 2.175 cuadros, del 0 al 2174 |
| Los nueve problemas, cuadro a cuadro | [Lámina 1](referencias/encargo-11/diagnostico-1.webp) · [Lámina 2](referencias/encargo-11/diagnostico-2.webp) |
| El motor | `game/intro.js` |
| Las noticias de la Alameda, la exportación, las piezas y los efectos | `arte/maquetas/intro-pulso/` |
| El arte original, en grande y por capas | `arte/entregas/intro-agua/`, `intro/`, `noticias/`, `patrio/` |
| Cómo está hecho y qué trampas tiene | `plan/TRASPASO.md`, entrada B165 |

Los números de cuadro de este encargo son los de la B165. Las medidas van en un lienzo de 1280 × 540.

**Miren el video tres veces antes de leer el diagnóstico:** con sonido, sin sonido y a un cuarto de velocidad. Anoten lo que sintieron. Esa primera impresión vale más que mi lista.

## La historia, que no cambia

1. A un volantín se le corta el hilo sobre Santiago, en pleno 18.
2. Cae al Mapocho, que corre verde. En el puente la gente protesta por el agua.
3. Esa agua llega a la llave de una plaza. Un oficinista la toma y se convierte.
4. El contagio llega a la Alameda. Una pareja se saca una selfie sin verlo, y la televisión lo muestra tarde.
5. Doce personas reaccionan, y se paran juntas frente al agua.
6. Cae una gota, cae un rayo, y del agua sale el título.

**No se muestra ni se insinúa quién contaminó el agua.** Eso es el final del juego y todavía no se cuenta.

## Lo que detecté

La **A** es lo que Simón vio y pidió. La **B** es lo que encontré al medir. «Idea» es un punto de partida: si tienen una mejor, háganla.

### A1 · El volantín se queda pegado a la pantalla · 210 a 240

**Qué pasa.** En 224 la cámara mira Santiago desde lejos. En 225 está bajo el puente, y el volantín sigue casi en el mismo punto de la pantalla, de pronto un 50 % más grande (86 contra 130 px). El ojo lee que él está quieto y que alguien cambió el fondo. El encargo anterior pidió ese corte. **Simón lo vio y no funciona: queda anulado.**

**Qué se necesita.** Que se sienta un solo viaje: el papel cae y la cámara va con él.

**Idea.** El papel sale por abajo del cuadro. La cámara baja de golpe tras él, con barrido, la ciudad sube y se va, y aparece el río. Recién entonces el papel entra desde arriba, más cerca. Otra opción es lanzarse hacia el río verde de la ciudad hasta que el verde llene la pantalla, y abrir desde ahí. Comparen al menos dos y elijan.

### A2 · El salto al tocar el agua · 292 a 382

**Qué pasa.** El movimiento antes y después de tocar son dos programas distintos. En el cuadro 300 desaparecen de una vez el hilo, la sombra y el temblor del papel. Después el volantín cuelga casi quieto unos 15 cuadros y se achata como si lo aplastaran.

**Qué se necesita.** Una sola simulación desde que se corta el hilo hasta que se hunde, sin cuadros especiales. El papel planea de lado a lado, porque es liviano y tiene mucha superficie. Toca con una punta, esa punta se frena, el resto sigue y se vuelca. Queda flotando, se moja, se oscurece, la corriente se lo lleva y se hunde por un borde. El hilo lo sigue siempre, con retraso.

**El agua responde:** la onda nace donde toca, y el salpicón es proporcional a un papel, no a una piedra.

### A3 · La explosión y el título · 1950 a 2174

**Lo más importante del encargo.** La gota se oye bien y **no se toca**: ni el sonido ni el cuadro 1950 en que cae.

**Qué pasa.** El rayo es una línea quieta que se apaga. La explosión es **un solo dibujo** de salpicadura agrandado de 0,26 a 1,2: no hay líquido, hay una imagen que crece. El título aparece por un recorte y «EN EL 18» se funde con la salpicadura que se va. Tres cosas distintas, sin causa entre ellas.

**Qué se necesita.** Una cadena que se entienda: **gota → silencio → rayo → el agua revienta → el agua ES el título.**

**Idea, por tiempos:**

| Momento | Qué se ve |
|---|---|
| La espera | El agua tiembla, las ondas se devuelven hacia el centro, suben gotitas. Todo se junta: una explosión se siente por lo que se encoge antes |
| El rayo | Cambia de forma cada dos o tres cuadros, ilumina la calle y a los zombies del fondo, y golpea |
| El golpe | Uno a tres cuadros detenidos, de alto contraste, como viñeta de cómic. Empujón de cámara y onda que corre por el suelo |
| El estallido | Líquido de verdad: chorros que salen rápido, se estiran, se adelgazan, se cortan en gotas y caen con gravedad. Con el contorno negro del juego |
| ZOMBIES | Las letras salen disparadas de ese líquido, cubiertas de él. Se pasan un poco, vuelven, y el verde les escurre |
| EN EL 18 | Un segundo golpe, seco y propio, a compás. Que «18» pese |
| El reposo | Gotas que siguen cayendo, brasas, un brillo que cruza. **El título completo, quieto y legible, al menos dos segundos** |

El último cuadro tiene que calzar con el logo del menú, en lugar y tamaño. Si no, se ve un salto al entrar al juego.

### A4 · Las personas cambian de pose, no se mueven · 450 a 974

**Qué pasa.** Al oficinista se le reemplaza el dibujo de un cuadro para otro en 675, 709, 728 y 748. Entre 796 y 824 el parque se funde con la vereda y una camisa con la otra: se ven dobles.

**Qué se necesita.** Que tome agua como alguien con sed: se acerca, traga, se nota en la garganta. Que el susto le llegue primero a los ojos, después a la cabeza y al final a la mano. Que el contagio **avance** por la piel, desde el cuello, en vez de aparecer. Y que la pareja de la selfie esté viva: se ríen, se acomodan, el pelo se mueve.

**Idea.** Para los cambios de pose: dibujos intermedios, una sacudida con barrido, o un corte a primer plano en el momento de la acción. Un buen corte es mejor que un mal intermedio.

### A5 · El café, los periodistas y el micrófono · 1050 a 1449

**Qué pasa.** Son recortes que giran uno o dos grados sobre los pies. Solo se mueven de verdad el brazo del café, el vapor y el micrófono.

**Qué se necesita.** Una acción clara por toma, con antes, durante y después.
- **Café.** Ella ofrece, espera, y entiende que algo anda mal. Él apenas la oye. El de los lentes ni levanta la vista del teléfono.
- **Prensa.** El camarógrafo ya cambió y se les viene encima. El del trípode no lo ha visto. ¿Quién se da cuenta primero?
- **Micrófono.** La mano pierde la fuerza, cae y golpea el suelo en 1418, que es donde suena. Si se mueve el golpe, se mueve el sonido.

### A6 · La presentación de los luchadores · 1500 a 1949

**Qué pasa.** Entran las franjas y las caras quedan quietas: entre 1700 y 1780 no se mueve nada. En 1800 el grupo aparece ya puesto, como una sola lámina, y no respira.

**Qué se necesita.** Que cada uno **haga** su gesto: avisa, se asusta, aprieta la mandíbula, llama. Entrada con golpe, gesto y sostén. Después, que lleguen a pararse frente al agua, con peso al apoyar y un ritmo de respiración distinto cada uno. Es el momento en que el público elige favorito.

### A7 · Las banderas · 0 a 224, 896 a 974 y 1050 a 1149

**Qué pasa.** La bandera grande flamea por tiras y con colores planos de papelería, ajenos al atardecer. Además la cámara la va sacando de cuadro y antes del 150 ya no se le ve la estrella. Los banderines de la selfie y los del quiosco están quietos.

**Qué se necesita.** Tela de verdad: la onda nace en el asta y crece hacia la punta, con pliegues que hacen sombra. **El mismo viento** mueve la bandera, el volantín, el hilo, las hojas y el pelo. Color dentro de la paleta: el blanco recibe el naranja del cielo, la sombra se va al ciruela, y el rojo y el azul siguen siendo los de la bandera chilena. Contorno negro como el resto.

**Es un símbolo patrio:** proporciones correctas, estrella de cinco puntas en su lugar, nunca rota ni al revés. **No se agregan banderas nuevas.**

### B · Lo que encontré al medir

1. **El río** alterna cuatro dibujos fundidos: el agua late en el lugar, no corre. Es la protagonista de la historia y debería fluir desde el tubo hacia la cámara.
2. **La gente del puente** está inmóvil mientras protesta. Con tres o cuatro puños y un cartel en movimiento, basta.
3. **La cámara** acerca y aleja a velocidad pareja en casi todas las tomas. Falta intención: dónde acelera, dónde se queda.
4. **El arranque.** El primer segundo es un paisaje tranquilo. En redes se decide ahí si alguien sigue mirando. ¿Hay algo mejor para el cuadro 0?
5. **El cambio de la selfie al flash** (964 a 974) es una capa color crema encima. Un flash de teléfono se ve de otra manera.
6. **Los fundidos en general.** Cada uno debe justificarse. Por defecto, corte limpio o movimiento.
7. **Los sonidos nuevos** que pida la animación: el barrido del volantín, el chapoteo del papel, el estallido, el golpe del 18.

## Su espacio

**La primera tarea es su propia revisión.** Tomen mi lista y discútanla. Digan qué está mal diagnosticado, qué falta y qué prioridad cambiarían. Quiero al menos **tres problemas que yo no vi** y **una propuesta que nadie les pidió**.

**Pueden, sin preguntar:**
- Alargar, acortar, partir, reordenar o sacar tomas. Simón lo autorizó. Hasta **40 segundos**, que es lo que dura la canción.
- Cambiar encuadres, cámaras, transiciones y luz.
- Redibujar o sumar piezas, poses intermedias y efectos.
- Rehacer el motor de una escena, o pasarla a un clip ya animado, si así queda mejor.
- Agregar y mezclar efectos de sonido.

**Pregunten antes de:**
- Cambiar la historia o el final.
- Cambiar la canción, el logo o la gota.
- Tocar el paneo de la Alameda o sus carteles: Simón los aprobó como están.

**No se toca:**
- El juego: niveles, peleas, poderes, selección y partidas guardadas.
- Los rostros aprobados. Se les da gesto, pero la cara sigue siendo la misma persona. La Fiera va con el rostro que ya tiene la intro.
- El respeto: son caricaturas de personas reales. Nada que las humille, ni sus nombres verdaderos en ninguna parte.
- Marcas reales de televisión: los micrófonos van sin logo, como ahora.

## Las reglas del estilo

- **Línea** negra de grosor variable y trama de tinta, como el arte de `intro-agua`.
- **Paleta:** cielo naranja y rojo, sombras ciruela, y **el verde `#73D811` solo para el agua contaminada.** Si algo más se ve verde, pierde fuerza.
- **Movimiento:** todo tiene anticipación, acción y reacción. Lo liviano demora en caer, lo pesado demora en partir. El pelo, la ropa y el hilo llegan después.
- **Nada parte ni se detiene en seco,** salvo que sea un golpe.
- **Sin destellos** de pantalla completa que puedan hacer daño: nunca más de tres por segundo.

## Cómo está armada, para no romperla

- **Un solo dibujo para el juego y para el video.** `Intro.pinta(lienzo, cuadro, ancho, logo)` recibe un número de cuadro y lo dibuja. **No recuerda nada** del anterior. Si simulan física, que dependa solo del cuadro, o que venga calculada en una tabla.
- **Los cortes caen cada 75 cuadros** (1,25 s), que es el pulso de la canción. Si mueven uno, que caiga en otro tiempo fuerte.
- **La Alameda es un clip** (`noticias.js` lo dibuja y `exporta.py alameda` lo escribe). Ahí caben animaciones pesadas, porque el teléfono solo reproduce.
- **En el resto dibuja el teléfono,** en vivo. Canvas 2D sin `ctx.filter`, que en iPhone no funciona.
- **Cuiden el peso.** Hoy son 7,3 MB en total y 461 KB para partir. Tope: **9 MB y 500 KB.** En el computador de pruebas, 95 de cada 100 cuadros salen antes de 17 ms.
- **Si cambia la duración,** está escrita en `N`, `FUNDE` y las tablas de `game/intro.js`, en `exporta.py`, en el `33.3` de `inicio.html` y en `test-intro.py`, `test-portada.py` y `test-cortes.py`.
- **Las pruebas viejas fijan decisiones viejas,** como los cinco puntos del volantín. Cámbienlas por la regla nueva y explíquenlo. No las borren ni les suban la tolerancia para que pasen.

```text
python3 arte/maquetas/intro-pulso/exporta.py cuadros <carpeta> 960 210 224 225   # ver cuadros sueltos
python3 arte/maquetas/intro-pulso/exporta.py maestro intro.mp4 1920              # el video, unos 3 minutos
python3 pruebas/test-intro.py                                                    # partes: fijo, corre, salta, falla
```

## Entregas

Trabajen en la rama **`arte/encargo-11`**, creada desde `arte/maestro`. Todo lo nuevo en `arte/entregas/encargo-11/`.

**1 · Su revisión y el plan.** `revision.md`, dos páginas como máximo: su diagnóstico, las prioridades, los tiempos nuevos toma por toma y la propuesta propia. Con un guion gráfico (`guion.jpg`) y un borrador en video con el ritmo y el sonido, aunque se vea feo. → **Simón lo aprueba.**

**2 · Los dos momentos que mandan.** Terminados de verdad: el volantín completo, del corte del hilo al fondo del río, y el cierre completo, de la gota al título. Cada uno en video, a velocidad normal y a un cuarto. → **Simón los aprueba.**

**3 · Todo lo demás,** con el mismo nivel.

**4 · El cierre,** listo para el equipo audiovisual:
- `intro-maestro.mp4`, 1920 × 810 o más, 60 cuadros, H.264 y AAC, cerca de -16 LUFS y sin pasar de -1 dBTP.
- El sonido por separado: música, efectos y mezcla, en WAV.
- Las tomas sueltas, cada una con medio segundo de más si se puede.
- `notas.md`: qué cambió y por qué, en qué cuadro suena cada cosa y qué dejarían para el otro equipo.
- La intro montada en el juego, con las pruebas corridas.

La versión vertical para Reels va después. Mientras tanto, dejen lo importante de cada toma cerca del centro.

## Listo cuando

- **Tres personas que no conocen el juego** la ven sin sonido y cuentan la historia bien.
- Nadie nota el paso de la ciudad al río: se siente un solo viaje.
- A un cuarto de velocidad **no se ve un salto** en el volantín, ni un reemplazo de dibujo en una persona. Hagan la revisión cuadro a cuadro en cada empalme.
- Ninguna persona queda inmóvil más de medio segundo, salvo que sea a propósito.
- Al congelar la explosión en cualquier cuadro, **se ve como una buena viñeta.**
- El rayo, el estallido y el golpe del 18 suenan en su cuadro, con dos de diferencia como máximo.
- El título queda quieto y completo al menos dos segundos, y al entrar al menú no se mueve.
- `test-intro`, `test-portada`, `test-cortes`, `test-casa`, `test-memoria` y `test-inicio` pasan. Lo que no se pudo probar en un teléfono real queda dicho.

**No publiquen nada, no suban a `main` y no envíen nada a redes.** Eso lo decide Simón.

## Mensaje para copiar

```text
Hola. Ustedes son el equipo de dirección de arte y animación de «Zombies en
el 18», un juego chileno de peleas para el teléfono. Les encargo llevar su
intro al siguiente nivel: es la primera pieza que vamos a mostrar en redes
y tiene que ser el hito gráfico del juego.

Repositorio: github.com/valdivix-coder/18Z
1. git fetch origin && git switch -c arte/encargo-11 origin/arte/maestro
2. Miren tres veces arte/referencias/encargo-11/intro-B165.mp4: con sonido,
   sin sonido y a un cuarto de velocidad. Anoten su impresión.
3. Lean completo arte/ENCARGO-11.md y sus dos láminas de diagnóstico.

LO QUE MÁS ME IMPORTA, en orden:
· La explosión y el título. Hoy es un dibujo que se agranda. Quiero que el
  agua reviente de verdad y que de ahí salga el título. La gota está bien.
· El volantín. Al pasar de la ciudad al río parece pegado a la pantalla, y
  cuando toca el agua pega un salto. Quiero un solo viaje, con peso y viento.
· Las personas: el que toma agua, la del café, los periodistas. Hoy cambian
  de pose; quiero que se muevan.
· Los luchadores: que cada uno haga su gesto, no que sean fotos quietas.
· Las banderas chilenas: tela de verdad, con la luz y los colores de la
  intro, sin perder su forma correcta.

TIENEN CARTA LIBRE para alargar, acortar o reordenar tomas, cambiar cámaras,
transiciones, dibujos y sonidos, hasta 40 segundos. No quiero solo que
corrijan la lista: revísenla, discútanla, encuentren lo que falta y
propongan algo que nadie les pidió.

LO QUE NO CAMBIA: la historia, la canción, el logo, la gota, el paneo de la
Alameda con sus carteles, los rostros de los luchadores y todo el juego.

ENTREGUEN PRIMERO su revisión, un guion gráfico y un borrador en video con
el ritmo y el sonido, y esperen mi visto bueno. Después, el volantín y el
título terminados. Después, el resto.

No suban nada a main, no publiquen y no envíen nada a redes.
```
