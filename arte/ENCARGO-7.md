# 18Z · Encargo nº 7: cerrar el juego

Para el modelo ilustrador de **Zombies en el 18**, un juego de peleas arcade chileno para celular en horizontal. Este encargo junta **todo lo que falta dibujar** para cerrarlo: intro, selección, personajes, poderes, noticias, transmisiones, diarios, enemigos, escenarios e historia.

**Se juega en** https://18-z-pruebas.vercel.app · **Repositorio:** `valdivix-coder/18Z` · **Dueño:** Simón, en español de Chile · **Al día con** tu entrega `2e9d79a` y la B148, 28 de diciembre de 2026.

Reemplaza al [nº 5](ENCARGO-5.md) y al [nº 6](ENCARGO-6.md). Está completo: no hace falta abrir los anteriores.

## Lo que ya entregaste y ya se juega. No lo repitas

Las 08:12 y las 13:05 con sus brasas · la estatua viviente · la salida de la alcantarilla · las poses y el efecto del Guitarrazo · `rasgado`, el cambio de canal · el extra de la lechuga · los colores de Rayos · la franja de fuego · las cuatro láminas de luchadores nuevos · los ocho zombies de cada lugar, MC Zombie y el conductor.

**Lo que hace el código y no se dibuja:** el fuego, el rayo, el humo de los puestos, el papel picado del suelo, los botones, el marcador y **todas las letras**.

## La meta, en cinco frases

1. **Que un chileno no encuentre ni una bandera mal hecha.** Hoy hay varias, distintas entre sí, y cinco están malas.
2. **Que los dos primeros minutos parezcan de un juego grande:** intro, portada, selección y primera noticia.
3. **Que la historia se siga sin leer.** Un día normal que se descompone, y una música que llama desde algún lado.
4. **Que peleen doce,** y que cada poder dé risa y se entienda en silueta.
5. **Que los jefes tengan cuerpo propio.** Hoy son el oficinista y el obrero, repintados con código.

![La vara](referencias/encargo-5/la-vara.webp)

**Esta es la vara.** Si tu pieza se ve peor al lado de estas, todavía no está.

## Las fases

Cada fase cierra algo que quien juega nota. Son 163 archivos.

| Fase | Qué cierra | Archivos | Se cierra cuando |
|---|---|---|---|
| **1** | **Las ocho muestras:** una de cada frente | 9 | Simón las mira juntas, una sola vez, y dice sí o qué cambiar |
| **2** | **La primera impresión:** lo chileno, intro, portada, selección y Semanario Paranormal | 22 | Alguien ve los primeros dos minutos y quiere seguir |
| **3** | **El día que se descompone:** noticias, interferencia y diarios | 23 | Alguien ve las pantallas sin leer y cuenta qué pasó |
| **4** | **Los que pelean:** cuatro luchadores nuevos, poderes y gestos | 72 | Los doce pelean igual de bien que La Mon |
| **5** | **Enemigos y jefes** | 9 | En silueta negra se reconoce a cada jefe |
| **6** | **Las Ramadas y la Gran Fonda** | 13 | Se pueden abrir al público las etapas 3 y 4 |
| **7** | **La Alameda y el cierre de cada etapa** | 15 | Una captura sin letreros dice en qué cuadra estás |

**El orden.** La 1 va primero, siempre: con ella aprobada se destraba todo lo demás. Después 2, 3, 5, 6 y 7. **La 4 corre en paralelo: un luchador entero por cada fase que cierres,** en este orden: La Soa Jané con la 2, El Papito con la 3, La Abuela con la 5 y La Fiera con la 6. Los poderes y los gestos, en los ratos en que Simón esté revisando.

**No esperes sentado.** Simón aprueba por fase, no por pieza. Mientras mira una, avanza con la siguiente. Si algo te bloquea, anótalo y sigue con otra cosa. Cada pieza terminada sirve sola.

## Cómo se trabaja

1. **Sigue en tu rama, `arte/encargo-5`.** Antes de partir trae lo último: `git merge origin/arte/maestro`. No hay conflicto: tu rama ya está completa adentro. Sube solo dentro de `arte/entregas/`. **Nunca a `main`:** se publica al instante. No cambies código.
2. **Juega antes de dibujar.** Con `?niveles=1` entras directo a cualquier parte.
3. Mira la plantilla de cada pieza. Están en `arte/referencias/`, dentro de `encargo-5`, `encargo-6` y `encargo-7`.
4. Mide lo que entregas:

   ```bash
   python3 herramientas/encargo.py                   # qué falta, fase por fase
   python3 herramientas/encargo.py revisar patrio    # si calza, y qué corregir
   ```

5. Antes de mostrar, pasa **las seis preguntas**:
   - ¿Se entiende a 844 px de ancho, que es un teléfono?
   - ¿Se reconoce en silueta negra?
   - ¿Las manos tienen cinco dedos y sostienen de verdad lo que llevan?
   - ¿Hay una bandera, una flor o un traje? Compáralo con [Lo chileno](#lo-chileno-bien-hecho).
   - ¿Quedó alguna letra, número o logo? Fuera.
   - ¿Se ve hecho por la misma mano que La Mon?
6. Al cerrar una fase entrega **una sola imagen** con todo, `arte/entregas/FASE-N.webp`: a la izquierda lo de hoy, a la derecha lo tuyo, al tamaño del teléfono. Y una lista honesta de lo que no te convence. Tu `TELEVISION-1B.md` es el ejemplo: se integró sin preguntar nada.

**Todo va en PNG,** con el nombre exacto de la tabla. Las celdas se leen de izquierda a derecha y de arriba abajo. Ocho celdas van en 4 × 2, seis en 3 × 2, tres en una sola fila, salvo que la tabla diga otra cosa. Las medidas exactas salen con `python3 herramientas/encargo.py`. Puedes dibujar cada celda por separado y armar la hoja con código: es lo mejor para que la cara no cambie.

### Lo que no se negocia

- **Las caras aprobadas no cambian.** Parte siempre de `propuesta.png` en los cuatro nuevos, y de `hoja.png` y `assets/p-<id>.webp` en los ocho que ya pelean. Ningún objeto, brazo ni efecto tapa el rostro.
- **Las reglas del juego no cambian.** Daño, alcance y tiempos salen de las tablas. El dibujo se adapta a ellos.
- **Nadie real, salvo los luchadores.** Periodistas, conductores, parlamentarios, vecinos y jefes son inventados. Del presidente no se dibuja ni la sombra: el podio está vacío.
- **Sin letras en los dibujos.** Nombres, precios, canales, diarios y carteles los escribe el juego. Donde haga falta un cartel, déjalo en blanco. Tampoco logos reales: ni de canales, ni de YouTube, ni de marcas.
- **La palabra es «zombie»,** con e al final. «Zombies» en plural. Vale para tus láminas, tus notas y cualquier texto que propongas.
- **Sin sangre a chorros ni heridas abiertas. Nada degradante, nada sexual,** ningún defecto físico como chiste.
- **Estilo:** ilustración arcade de los 90 en alta resolución. Contorno oscuro grueso, dos o tres tonos por zona, luz de arriba a la izquierda. Nada de foto, 3D, acuarela ni vector plano.
- **Fondo de lo recortado:** transparencia real o magenta liso #FF00FF. Nada fucsia dentro del dibujo. La Abuela lleva rosado: entrégala con transparencia real.
- **No lo dibujes:** el poder de El Boris y su arbolito, que son de Claude. El poder de La Mami, que Simón no ha decidido. La Camilita y el final del juego, que están en pausa.

### Lo chileno, bien hecho

Es lo primero que va a notar quien juega, y lo que más se equivocan los demás. **El estilo es de historieta; los datos son de verdad.** Busca fotos reales de cada cosa antes de dibujarla y anota los enlaces en `arte/entregas/patrio/referencias.md`.

![La bandera](referencias/encargo-7/guia-bandera.png)

**La bandera** está descrita en el [Decreto 1534](https://www.bcn.cl/leychile/navegar?idNorma=18035). El alto es dos tercios del largo. Abajo, una franja roja entera. Arriba, el primer tercio azul, junto al asta, y los otros dos blancos. En medio del azul, una estrella blanca de cinco puntas cuyo diámetro es la mitad del lado.

- Colgada, el azul va arriba y **a la izquierda de quien mira** ([FOTW](https://crwflags.com/fotw/flags/cl.html)).
- En un mástil, el azul va siempre pegado al palo. Nunca la des vuelta para que «calce» con la composición: dibuja otra.
- Azul `#0039A6` y rojo `#D52B1E` como punto de partida. De noche se oscurecen, pero siguen siendo ese azul y ese rojo.
- Nunca franjas de más, varias estrellas, la estrella torcida ni el azul celeste. Los gorros y poleras llevan los tres colores en grande, no un pedazo de bandera que parezca de otro país.
- Una bandera rota o sucia sirve para contar el caos. Nunca en el suelo, pisada ni quemándose.

![Hoy](referencias/encargo-7/hoy-lo-chileno.webp)

| Cosa | Cómo es de verdad | Lo que hay que evitar |
|---|---|---|
| **Volantín** | Un cuadrado de papel puesto de punta, con [palillos de coligüe](https://www.emol.com/especiales/2009/nacional/fiestas_patrias09/volantin.html): uno derecho y otro arqueado. Papeles de color pegados, hilo y carrete | El rombo alargado con cola de moños |
| **Huaso** | Chupalla o sombrero de paño, chaqueta corta, manta o chamanto, faja roja, pierneras de cuero, zapato con taco y espuelas ([piezas](https://hablandodecuecachilena.blogspot.com/2009/04/el-traje-del-huaso-y-algunas.html)). El chamanto se teje con [flores y plantas](https://www.surdoc.cl/sites/default/files/library_file/articles-28941_archivo_01.pdf) | El poncho andino, el sombrero mexicano, el de vaquero |
| **China** | [Vestido floreado](https://cueca.cl/vestimenta-de-la-cueca/) con vuelos, delantal blanco, trenzas, zapato negro de taco bajo y pañuelo blanco | Lunares de flamenca, corona de flores |
| **Terremoto** | [Pipeño, granadina y una bola de helado de piña](https://www.24horas.cl/nacional/endieciochados-la-historia-del-terremoto-y-como-prepararlo-840706) en vaso grande. Amarillo pálido arriba, rojo al fondo, helado que se derrite | La malteada con guinda y bombilla a rayas |
| **Empanada de pino** | De horno, dorada y con brillo de huevo. [Más rectangular que redonda](https://www.directoalpaladar.com/recetas-de-aperitivos/empanadas-chilenas-pino-receta-tradicional-muy-facil-hacer-casa), con los bordes doblados | El taco, el pan, la media luna lisa |
| **Fonda** | Techo de ramas, postes de tronco, banderitas de papel, chuicos y damajuanas forrados en mimbre, barriles, piso de tierra con aserrín | Botellones de colores, faroles de dragón |
| **Chinchinero** | [Bombo a la espalda con platillos encima](https://surdoc.cl/registro/3-24588/pdf), que toca con baquetas largas y un cordel al pie mientras gira. Su oficio es [patrimonio reconocido](https://www.sigpa.cl/media/upload/comite_asesor/resoluciones/Decreto_023_DECLARA_EL_RECONOCIMIENTO_OFICIAL_COMO_PATRIMONIO_CULTURAL_ORGANILLEROS_2025.pdf) | El hombre orquesta de circo |

### El hilo de la historia

Todo pasa entre la mañana del 17 y la medianoche del 18 de septiembre de 2027. Hay **una pista** que recorre el juego: tres notas de acordeón que siguen sonando cuando ya no suena nada más. Vienen del Parque O'Higgins. Tu trabajo es que se *vea*.

| Momento | Qué se sabe | Qué puede contar tu dibujo |
|---|---|---|
| Intro | La ciudad estaba de fiesta | La última tarde tranquila |
| 08:12 a 22:30 | Nadie se hace cargo | Cada pantalla más oscura. La gente que informa, también |
| Carta de ajuste | Se acabó la señal | La mano en el vidrio, por dentro |
| Alameda, televisores | Alguien sigue transmitiendo | El Semanario por empezar. En la tercera tele, solo música |
| Quiosco | La señora de la lechuga | Es la que se asomaba en la puerta |
| Cierre de la Alameda | La carta de Paco: al Metro | La boca del Metro prendida, y una guirnalda que baja por la escalera |
| Cierre del Metro | Línea 2, Parque O'Higgins | Un volantín enredado en el andén |
| Cierre de las Ramadas | El arco de la Gran Fonda | Una sombra con acordeón detrás de la tela |

**Los que vuelven.** El oficinista verde de las 08:12 está a las 20:15, detrás de los periodistas, ya convertido. El chat de la mañana y el del Semanario son la misma gente: algunos ya no escriben palabras. Quien se fije tiene que sentirse premiado; quien no, no se pierde nada.

---

## Fase 1 · Las ocho muestras

Una por cada frente. Fijan el nivel de todo lo demás. **Entrégalas juntas, en una sola imagen:** Simón las aprueba de una vez.

| | Muestra | Archivo | Qué decide Simón | El detalle está en |
|---|---|---|---|---|
| 1 | Las banderas | `patrio/banderas` | Si es *la* bandera | Fase 2 |
| 2 | El guion de la intro | `intro/guion` | Si le da ganas de jugar | Fase 2 |
| 3 | La cara de Falsate en el Semanario | `transmisiones/miniatura-caras` | Cuál de las tres | Fase 2 |
| 4 | La Soa Jané, sus seis poses | `soajane/hoja` | Si es ella | Fase 4 |
| 5 | Paco Zombie | `jefes/paco` | Si da susto y risa | Fase 5 |
| 6 | El Congreso, 18:40 | `noticias/1840-fondo` y `1840-gente` | Si está a la altura de las 13:05 | Fase 3 |
| 7 | La portada de La Cuartas | `diarios/cuarta` | Si se ríe | Fase 3 |
| 8 | La primera pareja de cueca | `fonda/cueca-1` | Si es cueca de verdad | Fase 6 |

---

## Fase 2 · La primera impresión

### Lo chileno: las piezas que usa todo el juego

Con estas cinco hojas se reemplazan de una vez las banderas, guirnaldas y comidas de todas las etapas. **Van a verse chicas:** formas claras, poco detalle fino.

| Archivo en `patrio/` | Celdas | Qué trae |
|---|---|---|
| `banderas` | 4 × 2 de 1024 × 768 | **1** extendida · **2, 3 y 4** flameando en su mástil, a la izquierda: tres cuadros que se repiten · **5** colgada en vertical · **6** en asta de interior, recogida, con punta dorada: el palo a la izquierda · **7** la misma con el palo a la derecha, **dibujada de nuevo, no espejada** · **8** gastada, con humo y un borde rasgado |
| `guirnaldas` | 4 filas de 4096 × 256 | Cada fila se repite de lado a lado sin que se note el corte. **1** banderitas chilenas de papel · **2** triángulos azul, blanco y rojo · **3** ampolletas en su cable, con luz cálida · **4** ramas de eucalipto con flecos tricolores |
| `adornos` | 4 × 2 de 512 | Escarapela · copihue rojo con su hoja · remolino de papel · farol de papel tricolor · chupalla colgada · espuela · cacho de chicha con cinta · herradura |
| `comida` | 4 × 2 de 512 | Empanada de pino · terremoto · choripán · completo italiano · sopaipilla con pebre · anticucho · mote con huesillo · chicha en cacho. **Se recogen del suelo durante la pelea:** cada una con su propia silueta |
| `volantines` | 4 × 2 de 512 | **1 a 4** cuatro diseños, uno con la bandera bien puesta · **5** visto de lado, tomando viento · **6** enredado en un cable, roto · **7** carrete con hilo · **8** cortado, cayendo |

### La intro y la portada

![Hoy](referencias/encargo-7/hoy-intro.webp)

**Qué está mal hoy.** Es un video borroso de siete segundos y medio. Las banderas son inventadas. Los zombies son siluetas sin cara que podrían estar en cualquier ciudad, y casi al final un cuadro se deforma. Pesa casi tres megas.

**Qué la reemplaza.** Cuatro planos de unos dos segundos, cada uno en tres capas que el juego mueve a distinta velocidad. Se ve nítido en cualquier teléfono y pesa menos. **Dibuja quieto; el movimiento lo pone el código.**

![Plantilla](referencias/encargo-7/guia-intro.png)

Primero `intro/guion`, 3840 × 2160, 2 × 2 celdas: los cuatro planos en borrador, con flechas de lo que se mueve. Ahí sí puedes escribir. Con eso aprobado, cada plano son tres archivos de 3200 × 1350: `N-fondo` lleno, `N-medio` y `N-frente` recortados. **Nada importante en el centro de `frente`.**

| Plano | Fondo | Medio | Frente |
|---|---|---|---|
| **1 · La última tarde tranquila** | Santiago al atardecer: cordillera nevada, el cerro San Cristóbal con la Virgen, la Torre Entel | Techos del centro y La Moneda, chiquita. Un primer humo, delgado | A la izquierda, **la bandera flameando**, grande y perfecta. A la derecha, un volantín al que se le corta el hilo |
| **2 · Algo pasa en la Alameda** | La avenida con sus edificios y una micro roja, luz dorada | Gente con empanadas, sacándose fotos. **Uno está verde y nadie lo ha visto** | Una guirnalda de banderitas y el borde de un quiosco. Una mano gris se apoya en él |
| **3 · Vienen** | La Moneda de noche, con fuego reflejado en las piletas | La horda de frente, **con los mismos zombies del juego:** oficinista, obrero, señora con bolsas, escolares, flaites, curado | Manos y hombros a contraluz, desenfocados |
| **4 · Los que quedan** | La Alameda en llamas, abierta al centro | La horda, lejos, detenida | Los ocho que pelean hoy, **de espaldas**, con el borde encendido. En silueta se sabe quién es quién |

**El huaso y la china no salen en la intro.** Son la sorpresa de la Gran Fonda.

`intro/portada`, 3200 × 1350, lleno. Es donde termina la intro y donde vive el título. Conserva la idea de hoy: la calle rota, la horda de espaldas mirando la ciudad, el paso nivel con gente arriba. **Cámbiale todo lo demás.** Santiago reconocible, banderas correctas y cuatro lienzos **en blanco**, donde el juego escribe: «Santiago resiste», «Chile no se rinde», «Yo prefiero el caos a esta realidad tan charcha» y «Zombie pal que lee». Detrás del título, tranquilo y oscuro.

**Listo cuando:** alguien ve los ocho segundos sin sonido y dice «es Santiago, es el 18 y se fue todo a las pailas».

### La pantalla de selección

![Hoy](referencias/encargo-7/hoy-seleccion.webp)

![Plantilla](referencias/encargo-7/guia-seleccion.png)

| Archivo en `seleccion/` | Mide | Qué es |
|---|---|---|
| `fondo` | 3200 × 1350, lleno | Las ramadas de noche, vistas desde el escenario. A la izquierda, casi negro: ahí va la grilla de doce. A la derecha, una tarima de tablas con un foco: ahí se para quien elegiste. Banderas correctas, guirnaldas y la horda esperando abajo. Hoy el fondo va borroso para que se lea la grilla: **dibújalo tranquilo y no habrá que ensuciarlo** |
| `poderes` | 4 × 3 celdas de 512, recorte | Un ícono por poder, para saber qué hace cada uno sin leer. En orden: rayo verde · rayo morado · guitarra · madeja · fajo de billetes · carta de tarot · burbuja con guagua · pañal · pluma rosada · gallina · candado, para los que vienen · estrella, para los que ya pelean. Se ven a menos de un centímetro |

La cara de cada luchador nuevo sale de su archivo `cara`, en la fase 4.

### Semanario Paranormal: un directo por empezar

![Hoy](referencias/encargo-7/hoy-semanario.webp)

**Lo pidió Simón:** que se vea como un canal de internet en espera, con la gente conversando en el chat. **El armazón ya funciona** (B148): la cuenta regresiva, el chat, los botones y el titular son del juego. Falta lo que hace que alguien haga clic: **la miniatura.**

![Plantilla](referencias/encargo-7/guia-miniatura.png)

**El problema se ve de inmediato:** el de rulos está espantado y Falsate sonríe, como si fueran a hablar de vacaciones. En la miniatura los dos tienen que estar viviendo la misma noticia.

| Archivo en `transmisiones/` | Mide | Qué es |
|---|---|---|
| `miniatura-caras` | 3 celdas de 1024 | **La muestra.** Falsate de medio cuerpo, con un fondo liso y oscuro, en tres expresiones. **1 · Grave:** mira directo, ceño bajo, boca cerrada. **2 · «Se los advertí»:** una ceja arriba, boca a medio hablar, y el dedo apunta hacia la puerta. **3 · Escalofrío:** se afirma los lentes y mira de reojo hacia atrás. La recomendada es la 2. **Ni sonrisa ni cara de susto de mono animado:** el susto es del otro. Es el que sabe y nadie le creyó |
| `miniatura-fondo` | 1920 × 1080, lleno | La misma escena de `agricultor`, ahora en formato de video: el agricultor desencajado, la lechuga mordida al frente, y al fondo la casa con la puerta encendida y **la señora del pañuelo de lunares asomada**. Noche, con un borde de luz verde en la lechuga. Exagerada como toda miniatura: caras grandes, mucho contraste |
| `miniatura-conductores` | 1200 × 1080, recorte | Falsate, con la expresión que elija Simón, y el de rulos con la boca abierta. **Solo ellos dos.** Contorno verde ácido. Se ve muy chico: cabezas grandes, cuerpos cortados. Los dos miran o apuntan hacia la izquierda, donde está la noticia |
| `avatares` | 4 × 2 celdas de 256, lleno | Las fotos de perfil del chat, para verse en un círculo. **1** el marciano verde del canal · **2** Caro_dlF, oficinista con ojeras · **3** elnico18, escolar canchero · **4** el mismo, ya verde · **5** TíaRosa, con lentes y delantal · **6** pancho.v, sonriendo con una mordida en el brazo · **7** el mismo, ya zombie · **8** lauti_ovni, con gorro de papel de aluminio |

Mira miniaturas de verdad de programas de misterio chilenos y copia su **lógica**: contraste, reacción, un objeto que da curiosidad. Sin logos ni la interfaz de ninguna plataforma.

**Listo cuando:** la miniatura, a dos centímetros de ancho, da ganas de hacer clic.

---

## Fase 3 · El día que se descompone

### Las noticias

![Hoy](referencias/encargo-7/hoy-reportaje.webp)

Las 08:12 y las 13:05 son la vara; las otras seis están detrás. **La luz cuenta la historia:** cada pantalla es más oscura que la anterior y, puestas en fila, se ven como un degradado.

| Hora | Luz | Colores que mandan | Cómo está la ciudad |
|---|---|---|---|
| 08:12 · lista | Sol bajo por la izquierda | Celeste pálido, crema | Normal. Un detalle verde |
| 13:05 · lista | Sol a plomo | Amarillo, pasto, cielo | De fiesta. Algo anda raro atrás |
| 18:40 | Lámparas de sala, sin ventanas | Madera `#9A6A3C`, alfombra `#6E2B2B` | Adentro nadie se entera |
| 20:15 | Atardecer violeta | Naranjo `#FF8A4C`, violeta `#6B4AA0` | Primer humo a lo lejos |
| 21:03 | Noche, foco de cámara de frente | Azul `#1B2550`, foco `#FFF6DC`, fuego `#FF6A2B` | Ya se cayó todo |
| 21:50 | Set con la mitad de las luces muertas | Rojo `#8E1626`, negro | Encierro |
| 22:30 | Casi negro, un solo foco | Azul noche `#0B1230`, un haz blanco | Nadie |

![Plantilla](referencias/encargo-5/guia-noticia.png)

Cada una trae un **fondo** y una capa de **gente** recortada, del mismo tamaño, 3200 × 1350. **Lo importante va a la derecha:** el titular tapa siempre la mitad izquierda de abajo. Las 20:15 y las 22:30 usan [esta otra plantilla](referencias/encargo-5/guia-cadena.png). Entrégalas como las 13:05: el movimiento en su propia hoja y el rectángulo exacto donde va.

| Archivo en `noticias/` | El fondo | La gente y el chiste |
|---|---|---|
| `1840-` | El hemiciclo: escaños curvos, madera, lámparas, galerías. Dos banderas en asta, **iguales a las de `patrio/banderas` 6 y 7**. Tranquilo arriba al centro, entre x 1250 y 1950 y hasta y = 460: ahí va el tablero | Parlamentarios inventados. Uno duerme, otra juega en el celular, otro pide la palabra. **Dos muerden al vecino, que sigue leyendo.** Conserva las «Z» y al que ya no respira y levanta la mano |
| `2015-` | La Moneda en diagonal, desde la plaza. No de frente | Periodistas armando trípodes. **Un camarógrafo zombie filma el piso, muy concentrado.** Atrás, el oficinista de las 08:12 |
| `2103-fondo` | Plaza Baquedano de noche, encuadre torcido de cámara en mano, humo, bengalas | No lleva capa de gente |
| `2103-mano` | 1320 × 1240, recortada | Mano y antebrazo de quien informa, desde abajo a la izquierda. **Tiembla:** nudillos blancos, manga rota. Micrófono con cubo liso |
| `2150-fondo` | Set con focos caídos, un cable colgando, papeles en el suelo. Centro despejado | No lleva capa de gente |
| `2150-conductor` | 2 × 2 celdas de 1720 × 1320. Busto de frente, terno impecable, piel verde | **1** sonrisa de noticiero · **2** se le tuerce · **3** se queda mirándote · **4** la misma sonrisa, demasiado cerca |
| `2230-fondo` | El podio con tres micrófonos, dos banderas en asta y alfombra roja. La Moneda atrás, apagándose. Un vaso de agua a medio tomar. **Nadie.** Cielo quieto entre y 270 y 450: ahí va un texto. El podio va liso: sin estrella ni escudo | Es la imagen de la historia. También sale en los televisores |
| `carta-de-ajuste` | Una carta de ajuste propia, chilena y antigua, en vez de las barras de color. Centro despejado entre x 1000 y 2200, y 360 y 590 | **La primera mirada es nostalgia. La segunda, una mano marcada en el vidrio, por dentro** |

**Listo cuando:** tapando los textos con la mano, cada pantalla dice qué hora es y qué anda mal.

### La interferencia

El cambio de canal dura **0,42 segundos** y se ve muchas veces: tiene que dar gusto, no cansar. Y **se echa a perder con el día:** la señal es un personaje más, también se está convirtiendo.

| Archivo en `interferencia/` | Qué es |
|---|---|
| `ruido` | Cuatro texturas de nieve en grises, de 1024 × 576 en 2 × 2, que se repiten sin que se note el corte. Grano de televisor viejo, no de foto |
| `apagon` | Seis celdas de 1600 × 675 en 2 × 3, recortadas. **1 a 3** la imagen se aplasta hasta un punto · **4 a 6** se vuelve a abrir. Dibuja la luz y los bordes negros, no la imagen |
| `escondidos` | Tres escenas de 1600 × 675, una debajo de la otra, que aparecen **un solo cuadro** en los tres últimos cambios. **1** una mano contra el vidrio · **2** la silla del conductor, vacía y girando · **3** la silueta de unos músicos con acordeón. Quien los vea dudará de haberlos visto |
| `cristal` | 3200 × 1350, en grises sobre negro. Curva del vidrio, polvo, un reflejo de ventana. Va encima de todas las transmisiones, muy suave. Negro es «no se ve nada» |

**Cuida los ojos de quien juega:** ningún cuadro es blanco completo, y no hay más de tres destellos por segundo.

### Las transmisiones

- **`transmisiones/vitrina`** · 3200 × 1350, con la pantalla calada según [la plantilla](referencias/encargo-5/guia-vitrina.png). La vitrina de una multitienda saqueada a medias: televisores de verdad a los lados, vidrio trizado, etiquetas amarillas **en blanco**, un maniquí caído con chupalla.
- **`transmisiones/maquetas`** · 2 × 3 celdas de 1920 × 900. La gráfica en pantalla de cada canal: titular, reloj, «en vivo», cintillo y su entrada animada, explicada con flechas. **Aquí sí puedes escribir los textos actuales**, porque es una guía: Claude la reconstruye con letra viva.

Mira noticieros chilenos y copia su **lógica**: jerarquía, ritmo, cómo entra un «último minuto». No sus logos.

| Canal | Carácter |
|---|---|
| Turno AM | Streaming matinal: redondo, colorido, demasiado contento |
| T13 | Clásico y seguro, rojo y blanco. De noche se le caen las piezas |
| MEGA | Naranjo, enorme, todo es urgente |
| 24 HORAS | Institucional, azul, ordenado hasta el absurdo |
| SHV | Magenta y nervioso, cámara en mano |
| Cadena Nacional | Sobrio, inmóvil. Da más miedo que los otros |

### Los diarios

![Hoy](referencias/encargo-7/hoy-diarios.webp)

**Qué está bien:** los titulares, la diagramación, los colores de cada diario y el quiosco. No se tocan. **Qué está mal:** las fotos son los mismos tres zombies en todas, y el papel es un color liso. Cada diario necesita **su propia técnica**.

| Archivo en `diarios/` | Mide | Técnica | Qué se ve |
|---|---|---|---|
| `mercurio` | 1176 × 484 | Grabado a pluma, blanco y negro, muy serio | La Moneda y dos ministros zombies que se dan la mano. **Una mano se quedó en la otra** |
| `tercera` | 3440 × 916 | Foto de prensa a color, dramática. La mitad izquierda, oscura y vacía: ahí va el titular | Plaza Baquedano: vecinos con ollas y escobas de un lado, zombies del otro. Todos esperan que alguien decida |
| `cuarta` | 1032 × 740 | Recorte chillón con trama de puntos, fondo de rayos rosados | El finao sentado en su cajón, feliz, con una empanada en cada mano, **de las de verdad**. La viuda le sirve el pebre. Abajo a la derecha va un rótulo |
| `segunda` | 1428 × 1388 | Foto de tarde, verdosa, algo corrida | La Alameda desde arriba, llena de zombies, **todos con el pie derecho adelante**. Los últimos 260 px, tranquilos |
| `siglo` | 3440 × 872 | Linóleo de afiche: rojo, negro y crema | Zombies en marcha, puños arriba. **Uno levanta el brazo del compañero**, suelto. Van a la derecha: la izquierda es del titular |
| `planb` | 1000 × 1000, recortado | Revista juvenil, línea limpia y colores planos con vida | La señora zombie sentada en el asiento reservado, bolsas en la falda. Un escolar vivo, de pie, le sostiene el asiento sin mirarla |
| `yahora` | 904 × 1228 | Portada de revista de corazón, luz de estudio | Una zombie producida mira el celular: la dejaron en visto. Arriba a la izquierda va un rótulo |
| `zelm` | 1244 × 1584 | Portada de cómic usado, tinta gruesa, trama, esquinas gastadas | La Moneda de noche rodeada de zombies. Deja libre el cuarto de arriba. **Es un homenaje: no mires ni copies la portada original** |
| `papel-diario` | 3440 × 1664, grises | Fibra, tinta que traspasa, un doblez al medio, borde gastado | Se funde sobre seis portadas. Casi blanco, para no apagar la letra |
| `papel-revista` | 3440 × 1664, grises | Papel satinado: brillo suave, doblez, una esquina levantada | Para Plan B y ¿Y ahora? |

**Listo cuando:** sin titulares, alguien dice cuál es el diario serio, cuál el popular y cuál el de los partidos.

---

## Fase 4 · Los que pelean

![Los cuatro, aprobados](referencias/encargo-6/los-cuatro.webp)

### Los cuatro nuevos, completos

Sus láminas y sus poderes ya están aprobados. **La cara, el pelo y la ropa no cambian ni un rasgo.** Tus propias notas, en `<id>/referencias.md`, dicen qué tres rasgos los hacen reconocibles.

Trece archivos en `arte/entregas/<id>/`, con `soajane`, `papito`, `abuela` y `fiera`. El ejemplo está en `arte/entregas/lamon/`. **Si falta uno, no entra.**

| Archivo | Mide | Qué trae | Dónde se ve |
|---|---|---|---|
| `retrato` | 1024 × 1536 | Cuerpo entero en guardia | Selección y cierre |
| `cara` | 1316 × 800 | Busto recortado. [Plantilla](referencias/encargo-6/guia-cara.png) | Grilla, marcador, y cada vez que comenta |
| `hoja` | 1536 × 1024 | Seis poses: guardia, paso, rodilla, puño, patada, poder | La pelea |
| `caminar` | 1536 × 1024 | Seis cuadros de marcha | Todo el recorrido |
| `torsos` | 3072 × 1024 | El tronco sin brazos, en tres giros | Con un arma en la mano |
| `brazos` | 2048 × 1024 | Brazo y antebrazo de cada lado | Lo mismo |
| `agarres` | 2048 × 1024 | Ocho manos | Lo mismo |
| `bateo-piernas` | 3072 × 1024 | Las piernas de un bateador, tres tiempos | Bate, letrero y semáforo |
| `poder` | 3072 × 1280 | Ocho poses. [Plantilla](referencias/encargo-5/guia-poder.png) | Al lanzar |
| `objeto` | 2048 × 1024 | Lo que lanza, ocho celdas de 512 | En el aire y en el suelo |
| `poder-efecto` | 4096 × 1280 | Ocho celdas de 1024 × 640. [Plantilla](referencias/encargo-5/guia-efecto-frente.png) | Estela y golpe |
| `nota` | 3172 × 1984 | Sus manos con el papel de Paco. [Plantilla](referencias/encargo-6/guia-nota.png) | Al leer la carta |
| `gestos` | 2048 × 512 | Cuatro caras: tranquilo, se ríe, no lo puede creer, se asusta. Con fondo | Noticias y diarios |

Las medidas finas de `retrato`, `hoja` y `caminar` están en el [ENCARGO](ENCARGO.md), secciones 5 a 7, y las mide `python3 herramientas/hoja.py`. Las de `torsos`, `brazos` y `agarres`, en el [nº 3](ENCARGO-3.md).

**Por dónde partir.** Primero `hoja`, porque manda sobre todo lo demás: con la guardia aprobada salen `retrato`, `cara` y `caminar`. Después el cuerpo por piezas, y al final el poder.

**Ya se pueden jugar sus poderes,** con cuerpo prestado: enlace de pruebas → ELEGIR NIVEL. Míralos en movimiento antes de dibujar `objeto` y `poder-efecto`: ahí se ve cuánto dura cada cosa y a qué altura va.

| | La Soa Jané · «Guaguazo» | El Papito · «Pañalazo» | La Abuela · «Plumazo» | La Fiera · «Lanzamiento de gallina» |
|---|---|---|---|---|
| Qué hace | Una burbuja con una guagua muerta de la risa rebota en hasta tres zombies: 20 a cada uno | Un pañal en arco: 18 al caer, y una nube que a los dos segundos quita otros 18 | Un abanicazo suelta cinco plumas: 14 a cada zombie, y las cosquillas le cortan el ataque | La gallina picotea tres veces al primero, 12 cada vez, y vuelve |
| Hasta dónde | 300 hacia adelante | Cae a 220; la nube mide 90 a cada lado | 260 hacia adelante, en abanico | 300 hacia adelante |
| El chiste | **La burbuja golpea, la guagua se ríe.** Nunca le pasa nada | Hasta los muertos se tapan la nariz | El zombie se ríe sin querer | La gallina se sacude y vuelve muy digna |

### Las ocho poses de un poder

Miran a la **derecha**, miden 440 px de pie, pisan en y = 600 y van centradas en x = 384. Deja 12 px libres en cada borde. **La 4 es la que pega:** tiene que verse como el golpe, no como el camino. Lo que lleva en las manos se dibuja con el cuerpo.

| Celda | La Soa Jané | El Papito | La Abuela | La Fiera |
|---|---|---|---|---|
| 1 · Carga | Mece la burbuja con las dos manos | Toma el pañal con dos dedos, bien lejos | Abre el abanico de un golpe | Llama a la gallina: ella salta a su brazo |
| 2 · Carga | Le hace una morisqueta | Mira para otro lado, silbando | Se abanica, mirándote por encima | Le dice algo al oído |
| 3 · Anticipa | Burbuja atrás, peso en la pierna de atrás | Brazo atrás, corbata al viento | Abanico atrás, la capa se infla | Brazo atrás, la gallina ya abre las alas |
| 4 · **Pega** | Los dos brazos estirados: suelta | Palma abierta: el pañal ya voló | El abanicazo, brazo completo al frente | La suelta con el brazo estirado |
| 5 · Sigue | Una mano sigue el vuelo | Se sacude la mano, con asco | La capa le pasa por delante, nunca por la cara | La apunta con el dedo |
| 6 · Extremo | Se tapa los ojos y espía entre los dedos | Se tapa la nariz | Risa corta, mentón arriba | Manos en la boca: le grita ánimo |
| 7 · Vuelve | Aplaude, feliz | Se acomoda el mechón | Cierra el abanico | Estira el brazo: la gallina aterriza |
| 8 · Guardia | Vuelve a la guardia, sonriendo | Guardia, media sonrisa | Guardia, abanico en la mano | Guardia, la gallina a sus pies |

| `objeto` | 1 a 4 · vuelo | 5 · toca | 6 a 8 · después |
|---|---|---|---|
| La Soa Jané | La burbuja gira; la guagua, con su manta amarilla, ríe distinto en cada una | La burbuja se aplasta contra el golpe. La guagua ni se entera | Revienta en gotas · la guagua queda sentada, aplaudiendo · se va gateando |
| El Papito | El pañal girando, cerrado, con una estela verde y dos moscas | Se abre: «plaf» | La nube verde crece · llena · se deshace |
| La Abuela | Una pluma rosada girando | Cosquilla: se dobla contra el zombie | Tres plumitas que caen planeando |
| La Fiera | La gallina aletea hacia la derecha, cuatro cuadros | Patas adelante, en pleno golpe | Picotazo · aletea de vuelta, dos cuadros mirando a la izquierda |

**Una más, solo de La Fiera:** `fiera/gallina`, 2048 × 512, cuatro celdas, pisa en y = 490. Espera a su lado (dos cuadros), cacarea con el pico al cielo, y se esconde detrás de sus piernas.

**Lo que los hace únicos.** El Papito esquiva silbando. La esquiva de La Abuela es su corrida, con los brazos hacia atrás: ponla en el cuadro 3 de `caminar`. La Soa Jané se ríe con toda la cabeza hacia atrás. La gallina nunca se asusta: se ofende.

### Los poderes de los que ya pelean

![Hoy](referencias/encargo-6/hoy-poderes.webp)

**Ya se juegan con arte provisional.** Lo que funciona es el ritmo y el chiste; tú pones las poses y el dibujo. Uno por entrega, en este orden:

| Quién | Poder | Qué hace | Qué te toca |
|---|---|---|---|
| **La Tía Evelyn** | **Lanitas** | 30 a toda la fila de enfrente, hasta 205, y la bota al suelo. Tres madejas que ruedan como en los palitroques | `poder`, `poder-efecto`, `madeja` y `enredo` |
| **Tatán** | **Lluvia de billetes** | Dos golpes de 18 alrededor, hasta 135 a cada lado, el segundo al tiro | `poder`, `poder-efecto` y `fajo` |
| **Pedrito** | **Tarot** | Tres cartas en abanico que atraviesan la fila | `poder` y `cartas` |
| **La Mon** | **Guitarrazo** | Listo, salvo la guitarra suelta | `guitarra`: entera, trizada y en pedazos. De palo, golpeada, con calcomanías sin marca |
| **El Toño y Falsate** | **Rayos** | 36 en línea, hasta 335 | Solo `poder`, las ocho poses de cada uno. El rayo lo dibuja el código |

| Celda | La Tía Evelyn | Tatán | Pedrito | El Toño | Falsate |
|---|---|---|---|---|---|
| 1 · Carga | Escarba en la bolsa del tejido | Se abre el terno: fajos por todos lados | Baraja con una mano | Se ajusta la corbata dorada | Mira al cielo |
| 2 · Carga | Saca dos madejas y las sopesa | Se moja el dedo y cuenta | Cierra los ojos, siente la carta | Junta los dedos, como quien va a dar un discurso | Levanta un dedo: «se los dije» |
| 3 · Anticipa | Rodilla abajo, brazo atrás | Brazos cruzados, un fajo en cada mano | Brazo cruzado al pecho, tres cartas | Mano atrás, muy convencido | Brazo atrás, lentes con reflejo |
| 4 · **Pega** | Brazo al ras del suelo, suelta | Los dos brazos abiertos: vuela la primera tanda | Brazo abierto: las cartas salen | Mano estirada, palma al frente | Apunta con el brazo entero |
| 5 · Sigue | La otra mano lanza la segunda | Mete las manos por más | Sigue el vuelo con los ojos cerrados | Aguanta el retroceso | Aguanta, gorro firme |
| 6 · Extremo | Mano en la oreja, espera el estruendo | **Segunda tanda**, por sobre la cabeza | Abre un ojo para ver si acertó | Se mira la mano, orgulloso | Mira arriba: ¿lo vieron? |
| 7 · Vuelve | Se para y enrolla una hebra | Se sacude las manos | Se arregla la bufanda | Se acomoda el terno | Se afirma los lentes |
| 8 · Guardia | Se acomoda la chaqueta, guardia | Se arregla la corbata, guardia | Guardia, una carta entre los dedos | Guardia | Guardia |

La aureola de Tatán la dibuja el juego: deja despejado sobre su cabeza, menos en la 6.

| Archivo | Celdas | Qué es |
|---|---|---|
| `tiaevelyn/poder-efecto` | 8 de 1024 × 640 | Tres madejas ruedan hacia la derecha y dejan su hebra en el suelo. [Plantilla](referencias/encargo-5/guia-efecto-frente.png) |
| `tiaevelyn/madeja` | 8 de 512 | Una vuelta completa de una madeja. Tejido que se note a 3 cm |
| `tiaevelyn/enredo` | 3 de 512 | Lana para poner sobre un zombie caído: recién enredado, forcejeando, soltándose |
| `tatan/poder-efecto` | 8 de 1024 × 640 | **1 a 4** primera tanda, **5 a 8** segunda: fajos que revientan y billetes que caen. [Plantilla](referencias/encargo-5/guia-efecto-centro.png) |
| `tatan/fajo` | 8 de 512 | **1 a 4** el fajo girando · **5** se revienta · **6 a 8** billetes sueltos |
| `pedrito/cartas` | 8 de 512 | Cinco arcanos chilenos, el dorso y dos cuadros de estela: El Curado, La Micro, El Feriado, La Fonda y El Perro Vago. Sin letras: se entienden por el dibujo |

**El billete es inventado:** verde o morado, con un copihue y un 18, sin retrato, sin banco y sin parecerse a uno de verdad. Es la única cifra permitida en un dibujo.

### Los gestos y la entrada

- **`<id>/gestos`**, 4 celdas de 512, los siete que ya pelean menos El Boris. Quien juega comenta cada noticia y cada diario **siempre con la misma cara**. Con cuatro gestos reacciona de verdad. Mismo encuadre y fondo que `assets/f-<id>.webp`. Es lo más barato de este encargo y lo que más se va a notar.
- **`lamon/entrada`**, 3200 × 900, recortada. **Una prueba:** una franja con su cara y la guitarra que cruza la pantalla al lanzar el poder, como en las peleas clásicas. Si gusta, se hacen las otras.

**Listo cuando:** puesto entre La Mon y Tatán, al tamaño del teléfono, nadie dice cuál es el nuevo.

---

## Fase 5 · Enemigos y jefes

![Hoy](referencias/encargo-7/hoy-jefes.webp)

**Los tres jefes son zombies comunes repintados con código.** La Vieja Lucía hasta lleva corbata. Necesitan su propio cuerpo.

![Plantilla](referencias/encargo-7/guia-jefe.png)

Hojas de 3072 × 1280 en `jefes/`, ocho celdas de 768 × 640. Miran a la **izquierda**, pisan en y = 600 y van centrados en x = 384. De pie miden 480 px: más que un zombie común. **El aviso (celda 3) es la pose más importante:** le dice a quien juega «ahora esquiva», y tiene que entenderse en medio segundo. **La que se abre (celda 6) es la segunda:** es cuando conviene pegarle.

| Celda | `paco` · Paco Zombie | `emperador` · El Emperador | `lucia` · La Vieja Lucía |
|---|---|---|---|
| Quién es | Carabinero antidisturbios. Lo mordieron de turno y todavía cree que está de turno | Un mandamás de opereta que nunca soltó el cargo, ni muerto | La que manda de verdad |
| Cómo se ve | Uniforme verde oliva roto, casco con visor trizado, chaleco, bototos, escudo transparente. **Sin insignias, sin escudos y sin palabras** | Gorra alta con visera, lentes negros, bigote blanco, uniforme negro con charreteras doradas, demasiadas medallas y capa granate. **Inventado: no copies la cara de nadie** | Traje de dos piezas burdeo, falda, tacos, perlas, prendedor y un peinado altísimo con mecha cana. Cartera al brazo. **Inventada** |
| 1 y 2 · Camina | Con el escudo adelante | Paso de desfile, demasiado serio | Pasitos cortos y furiosos |
| 3 · **Aviso** | Planta el escudo en el piso y agacha la cabeza | Levanta el bastón de mando | Mira al cielo y apunta: vienen los sacos de papas |
| 4 · Pega | Empujón con el escudo | Carga, con la capa al viento | Baja el brazo: que caigan |
| 5 · Su otro ataque | Ya sin escudo, corre con los brazos adelante | Chasquea los dedos: llama a sus agentes | Toma aire hondo, los cachetes inflados: viene el fuego |
| 6 · **Se abre** | El escudo a un lado, el visor arriba, tambalea | Doblado: las medallas le pesan, jadea | Sin aire, se afirma el peinado |
| 7 · Cambia | Pierde el escudo y se mira las manos vacías | **Lo retan:** encogido, gorra caída, manos juntas | Agita el pañuelo: llama a sus seguidoras |
| 8 · Cae | Queda sentado, y **una carta se le asoma del bolsillo** | De espaldas, hombros caídos: «sí, mi amorcito» | De rodillas, el peinado por fin deshecho |

| Archivo | Mide | Qué trae |
|---|---|---|
| `jefes/gente` | 3072 × 1280, la misma plantilla | **1 a 3** agente del Emperador: camina, otra pierna, ataca. Terno negro, lentes, audífono en espiral. **4 a 6** seguidora de Lucía: camina, otra pierna, ataca. Traje turquesa, pelo corto y claro, cartera como arma. **7 y 8** La Vieja Lucía con una sartén: en alto, y dándole a alguien que no se ve |
| `zombis/oficinista` y `zombis/obrero` | 1536 × 1024, seis celdas de 512 | Los dos de siempre, `assets/zombi-01.webp`, que solo tienen tres poses. Mismo diseño, con las seis de los demás: contacto, cruce, contacto con la otra pierna, cruce, aviso y ataque. Miran a la izquierda. Iguales a tu `zombis/huaso.png` en formato |
| `alameda/entra-ventana` | 2048 × 1280, ocho celdas de 512 × 640 | Arriba el oficinista, abajo el obrero. Manos en el borde · medio cuerpo afuera · cae de rodillas · de pie. Vidrios que vuelan, sin el marco. Pies en y = 600 |
| `alameda/entra-suelo` | Lo mismo | Tendido · abre los ojos · se apoya en un codo · de pie. El primer cuadro es un **aviso**: «ese viene por mí» |
| `efectos/impactos` | 3072 × 1536, 6 × 3 celdas de 512 | Golpes con peso. Fila 1: puño. Fila 2: patada. Fila 3: objeto que se rompe. Seis cuadros cada uno, de estallido a polvo |
| `zombis/alameda-ideas` | 1536 × 1024 | Tres ideas de zombies típicos de la Alameda, para que Simón elija dos. Las mías: el repartidor con mochila cuadrada, la señora de las sopaipillas, el que reparte volantes |

La carpeta se llama `zombis` por razones viejas del código. La palabra, en todo lo demás, es «zombie».

---

## Fase 6 · Las Ramadas y la Gran Fonda

**Estas dos etapas siguen cerradas al público.** Se abren cuando se vean como tienen que verse: esta fase es la llave.

### El parque

![Hoy](referencias/encargo-6/hoy-ramadas.webp)

**Primero buscas, después dibujas.** Cinco fotos por lugar, de noche si puedes, con los enlaces en `ramadas/referencias.md`. La arena y La Cúpula tienen las dos forma de cúpula ([En Cancha](https://www.encancha.cl/tiempox/musica/2025/06/13/donde-queda-el-teatro-la-cupula-y-como-llegar-en-metro/)). **La Elipse y El Pueblito los dibujó Claude sin fotos: míralos y corrígelos.**

Cinco piezas recortadas de **2000 × 1000** en `ramadas/`, apoyadas en y = 980. [Plantilla](referencias/encargo-6/guia-lugar.png). Se ven por arriba de los techos y por una franja al centro: lo que los hace únicos va ahí.

| Archivo | Qué es | El detalle que lo cuenta |
|---|---|---|
| `lugar-arena` | El recinto techado grande, a la salida del Metro. Sin su nombre comercial | Pantalla gigante encendida **en blanco**: el juego escribe «Función suspendida» |
| `lugar-elipse` | La explanada de la Parada Militar: tribuna, mástiles y banderas correctas | Vacía, con las sillas dadas vuelta. Un lienzo en blanco a medio soltar |
| `lugar-cupula` | El teatro La Cúpula, con circo adentro | Luces prendidas y una sombra de payaso en la puerta |
| `lugar-pueblito` | El Pueblito: casas de campo, corredor y tejas | Todas las puertas cerradas menos una |
| `lugar-juegos` | Rueda y montaña rusa, detenidas. Sin marcas | El carro quedó arriba, y alguien saluda |

| Archivo | Celdas | Qué es |
|---|---|---|
| `tableros` | 2 × 4 de 1536 × 256 | Los ocho nombres de ramada, **en blanco**: cada tablero con su propia madera, color, clavos y adornos. Los textos serán La Réplica, Doña Mordida, El Último Trago, Don Cometa, Anticuchos El Vegano, Trompos y Emboques, Chicha en Cacho y La Choripanera |
| `pizarras` | 4 × 2 de 512 | Tres pizarras de caballete, un papel pegado, el letrero municipal con cuatro flechas, el baño químico (con rasguños por dentro), un cartel caído y un pizarrón roto. Todo en blanco |
| `vendedores` | 4 × 2 de 512 | Cuatro vendedores vivos, agachados detrás del mostrador: asoman los ojos y las manos. Dos cuadros cada uno: espía y se esconde. Uno sigue ofreciendo, en voz baja |
| `ambiente` | 4 × 2 de 512 | Trompo con su lienza, emboque, vasos de terremoto a medio tomar, guirnalda caída, anticucho mordido, un tejo de rayuela clavado en el barro, una pelota de trapo y un zapato solo |
| `chinchineros` | 8 × 2 de 512 × 640 | Arriba, un adulto; abajo, su hija de unos doce años con un bombo más chico. **1 y 2** marcan el paso · **3 a 6** la vuelta completa: frente, perfil, espalda, perfil · **7** los platillos arriba, con el tirón del cordel al pie · **8** saludan con el sombrero. Pisan en y = 600. Son los aliados de la etapa: tienen que dar alegría |

### La Gran Fonda

![Hoy](referencias/encargo-7/hoy-fonda.webp)

El salón funciona. **La gente no:** son muñecos con la misma cara. Y como algunas parejas se convierten a mitad de la cueca, mientras más vivas se vean, más duele.

| Archivo en `fonda/` | Celdas | Qué es |
|---|---|---|
| `cueca-1` | 8 × 2 de 512 × 640 | **La pareja elegante.** Arriba él: sombrero de paño, chamanto, faja roja, pierneras y espuelas. Abajo ella: vestido floreado rojo con vuelos, delantal blanco, trenzas. Cada fila, ocho momentos: espera con el pañuelo al hombro · saluda, pañuelo arriba · dos pasos de la media luna · escobillado · zapateo, un pie en el aire · remate, brazos en alto · **de canto, girando** |
| `cueca-2` | Lo mismo | **La pareja de campo, mayor,** unos setenta años, que baila mejor que todos. Él con chupalla y manta sencilla. Ella con vestido floreado azul y un chal. Otra cara, otro cuerpo, otra manera de moverse |
| `musicos` | 4 × 3 de 512 × 640 | Tres músicos, cuatro cuadros cada uno: guitarra rasgueando, acordeón abriendo y cerrando el fuelle, y pandero. Tres caras y tres edades. **El del acordeón es el que venías oyendo desde la Alameda:** que se note que lleva horas tocando |
| `salon` | 4 × 2 de 768 × 512 | Repisa con chuicos y damajuanas forradas en mimbre · mesón con jarras de pipeño y terremotos servidos · mesa puesta con mantel a cuadros y empanadas · la misma mesa, rota · fardos con una manta encima · parrilla con anticuchos · percha con mantas, chupallas y una guitarra · barril con un florero de copihues |

Los pies pisan en y = 600. El juego espeja a uno de los dos para que queden frente a frente, y ahí **el pañuelo va siempre en la mano derecha de quien baila**: dibújalo a la vista, arriba, para que no estorbe al darlo vuelta.

**Listo cuando:** tapando los letreros, un santiaguino dice «eso es el Parque O'Higgins», y su mamá dice «así se baila».

---

## Fase 7 · La Alameda y el cierre de cada etapa

![La calle entera](referencias/encargo-5/guia-calle.webp)

Los números son la posición en la calle. En el teléfono se ven 960 de esas unidades a la vez. **Los edificios que ya estaban no se tocan:** La Moneda, la galería, la Biblioteca, el Santa Lucía, el quiosco, el GAM, la plaza y el Metro.

### Los lugares

Los dos primeros son fondos enteros de **2508 × 826**, con el mismo cielo, la misma cordillera y la misma altura de vereda que `assets/alameda-centro.webp`. El último tercio de abajo queda detrás de los que pelean: ahí, poco detalle. Cinco fotos por lugar, con los enlaces en `alameda/referencias.md`.

| Archivo en `alameda/` | Qué es | Lo que tiene que estar |
|---|---|---|
| `lugar-chile` | **Casa Central de la Universidad de Chile e iglesia de San Francisco** | Fachada larga y simétrica con pilastras, frontón y reloj; al frente, **Andrés Bello sentado, en bronce** ([ficha](https://en.wikipedia.org/wiki/Casa_Central_de_la_Universidad_de_Chile), [Monumentos](https://www.monumentos.gob.cl/monumentos/monumentos-historicos/edificio-de-la-casa-central-de-la-universidad-de-chile)). A la derecha, San Francisco con su torre de reloj ([ficha](https://en.wikipedia.org/wiki/Iglesia_de_San_Francisco,_Santiago_de_Chile)). Los colores de hoy los inventó Claude: **mira los de verdad**. Entre x 1300 y 1900, pared tranquila y más oscura: ahí van el letrero del Metro y la estatua viviente |
| `lugar-uc` | **Casa Central de la Universidad Católica** | Edificio neoclásico de 1917 ([UC](https://www.uc.cl/universidad/nuestros-campus/casa-central)) con **el Cristo arriba, al centro** ([UC](https://www.uc.cl/universidad/simbolos-identitarios/)). De noche se ilumina |
| `a-lo-lejos` | 3072 × 1024, recortada: tres celdas de 1024 para asomar detrás de los edificios | **1** la Torre Entel, que tiene forma de antorcha ([The Clinic](https://www.theclinic.cl/2025/05/27/torre-entel-nueva-pantalla-caracteristicas/)), con su anillo de pantalla apagado · **2** el cerro San Cristóbal con la Virgen · **3** la torre más alta del oriente, con humo |
| `detalles` | 2048 × 1024, recortada: 4 × 2 celdas de 512, apoyadas en y = 490 | Carrito de mote con huesillo · **puesto de flores**, por la pérgola que estuvo frente a San Francisco ([Memoria Chilena](https://www.memoriachilena.gob.cl/602/w3-article-96748.html)) · sillón de lustrabotas · paradero de micro · farol antiguo doble · escaño con palomas que no se inmutan · quiosco cerrado con candado · carro de sopaipillas, humeando solo |
| `estatua-cosas` | 2048 × 512, cuatro celdas | El cajón de la estatua viviente, forrado en tela verde con cinta · el tarro vacío, con una moneda pegada · el tarro con billetes asomados · el billete solo, el mismo inventado de Tatán |

### El caos

Cinco piezas recortadas de **2400 × 900**, una por tramo, apoyadas en y = 880, sobre la vereda del fondo. Nada puede bajar de ahí: es donde se pelea. Cada una con su propia luz. **Entre x 2330 y 2550 no va nada:** es el lugar de la estatua.

| Archivo en `alameda/` | Dónde | Qué pasó ahí |
|---|---|---|
| `caos-1-moneda` | Frente a La Moneda, x 400 a 1000 | Una micro cruzada, con las puertas abiertas y las luces intermitentes. Rejas en el suelo |
| `caos-2-centro` | Paseo Ahumada, x 1000 a 1700. **No tapa los televisores de la galería** | Barricada de sillas, carros y un semáforo caído. Una vitrina saqueada **de puros volantines** |
| `caos-3-cerro` | Santa Lucía, x 4450 a 5150 | Dos autos chocados, humo y una bocina pegada. Maletas abiertas |
| `caos-4-plaza` | Plaza Baquedano, x 6700 a 7900 | Tambores con brasas, carpas de una fonda volcada, parrilla todavía encendida. **La bandera de la fonda sigue en pie** |
| `caos-5-metro` | A los lados de la boca del Metro, nunca encima. Desde x 8200 | Vallas, cinta de peligro, un auto policial vacío con la baliza girando. Sin insignias |
| `vecinos` | 4 × 2 de 512 | Dos personas vivas que corren hacia la izquierda, cuatro cuadros cada una: una señora con un televisor, y un joven con un carrito de sopaipillas. Cruzan por el fondo |
| `humo-y-papeles` | 6 × 2 de 512 | Arriba, humo que sube y se deshace. Abajo, papeles y volantines rotos que arrastra el viento |

### El cierre de cada etapa

Hoy, al ganar, quien juega se para sobre un degradado. Son tres escenas de **3200 × 1350**, llenas, en `narrativa/`. [Plantilla](referencias/encargo-7/guia-cierre.png). Son tranquilas: después del ruido, un respiro. **Y cada una muestra a dónde hay que ir.**

| Archivo | Dónde | La pista |
|---|---|---|
| `cierre-alameda` | Plaza Baquedano, casi de noche. Humo quieto, nadie | La boca del Metro prendida, y una guirnalda tricolor que baja por la escalera y se pierde adentro |
| `cierre-metro` | El andén de Parque O'Higgins, vacío, con las luces a medio andar | Un volantín enredado en la escalera de salida, y luz cálida que viene de arriba |
| `cierre-ramadas` | El arco de la Gran Fonda, con las ampolletas encendidas | Detrás de la tela, la sombra de alguien que toca acordeón |

**Listo cuando:** alguien que nunca jugó mira las tres y dice para dónde va la historia.

---

## Lo que tiene que confirmar Simón

1. Cuál de las tres caras de Falsate va en la miniatura.
2. Que en la intro salgan solo los ocho que pelean hoy, y no los doce.
3. Que La Vieja Lucía caiga de rodillas: el final del juego sigue en pausa.
4. Los nombres de las ocho ramadas y los chistes de las pizarras.
5. Si la Universidad Católica entra con su propia cuadra: alarga un poco la calle.
6. Los dos zombies nuevos de la Alameda, y si la franja de entrada de La Mon se hace para todos.

## Mensaje para copiar

```text
Hola. Partimos con el encargo nº 7 de «Zombies en el 18»: todo lo que falta dibujar para cerrar el juego.

Repositorio: https://github.com/valdivix-coder/18Z
Se juega aquí: https://18-z-pruebas.vercel.app/?niveles=1

1. Sigue en tu rama arte/encargo-5 y trae lo último:
   git fetch origin && git merge origin/arte/maestro
2. Lee completo arte/ENCARGO-7.md. Reemplaza al 5 y al 6, y ya descuenta todo lo que entregaste.
   No repitas nada de eso.
3. Para ver qué falta: python3 herramientas/encargo.py

EMPIEZA AHORA POR LA FASE 1: ocho muestras, una de cada frente. Muéstramelas juntas, en una sola
imagen, y las apruebo de una vez:
   · las banderas chilenas (patrio/banderas)
   · el guion de la intro, cuatro planos (intro/guion)
   · tres expresiones de Falsate para la miniatura del Semanario Paranormal (transmisiones/miniatura-caras)
   · La Soa Jané, sus seis poses (soajane/hoja)
   · Paco Zombie, con cuerpo propio (jefes/paco)
   · el Congreso de las 18:40 (noticias/1840-fondo y noticias/1840-gente)
   · la portada de La Cuartas (diarios/cuarta)
   · la pareja elegante de cueca (fonda/cueca-1)

Mientras las reviso no te detengas: avanza con la fase 2, empezando por lo chileno (guirnaldas,
adornos, comida y volantines). Después van la 3, la 5, la 6 y la 7. La fase 4 corre en paralelo: un
luchador completo por cada fase que cierres.

LO QUE MÁS ME IMPORTA:

· Lo chileno, realista y siempre igual. El estilo es de historieta, los datos son de verdad. Busca
  fotos reales antes de dibujar banderas, volantines, huasos, chinas, chinchineros, empanadas,
  terremotos y fondas, y anota los enlaces. La bandera: franja roja abajo, cuadrado azul arriba junto
  al asta, una sola estrella blanca de cinco puntas al centro del azul. Nunca al revés ni con franjas
  de más.
· El Semanario Paranormal tiene que verse como un canal de internet en espera, a punto de empezar, con
  el chat andando. El chat, los botones y las letras ya los hace el juego: tú haces la miniatura.
  Salen solo dos conductores, Falsate y el de rulos. Falsate NO sonríe: anuncia algo grave, como quien
  lo advirtió y nadie le creyó.
· Que la historia se siga sin leer: un día normal que se descompone, y una música que llama desde el
  Parque O'Higgins.
· La palabra se escribe siempre «zombie» y «zombies».

REGLAS DE SIEMPRE:

· No cambies las caras, el pelo ni la ropa ya aprobados.
· Sin letras, números ni logos en los dibujos. Los textos los pone el juego.
· Nadie real, salvo los luchadores. Sin sangre a chorros ni nada degradante o sexual.
· Respeta las medidas y las zonas de cada plantilla. No toques el código.
· No dibujes a El Boris ni su arbolito, ni el poder de La Mami, ni el final del juego.
· Sube solo dentro de arte/entregas/, en tu rama. Nunca a main.

Antes de mostrarme algo: python3 herramientas/encargo.py revisar
Muéstrame siempre lo de hoy al lado de lo tuyo, al tamaño de un teléfono, y dime con honestidad qué no
te convence. Si algo te bloquea, anótalo y sigue con otra pieza.
```

## Para quien integre (Claude, no el ilustrador)

1. `git fetch origin arte/encargo-5:refs/remotes/origin/arte/encargo-5` (**con el nombre completo:** el fetch general no la trae), revisar que solo cambie `arte/entregas/` y correr `python3 herramientas/encargo.py revisar`.
2. **Lo chileno:** una hoja nueva por archivo, con nombre nuevo (el arte se guarda por nombre en los teléfonos). `comida` reemplaza a `Armas.vaso`, `Armas.empanada`, `Armas.choripan` y `Armas.comida`; `volantines` y `guirnaldas`, a las piezas `vol0`–`vol3` y `guirnalda` de `ramadas-01` y `fonda-01`; las banderas, a las de `ramadas-02` (`elipse`), `fonda-01` (el muro) y los fondos de noticias. Lo que está en el piso va en `back` con `x del mundo - cam` (`test-suelo`).
3. **Intro:** doce capas en vez de `apertura-60.mp4`. Ojo con la memoria: a 1600 × 675 son 4 MB cada una abierta; soltar cada plano al pasar. La salida de la intro, el salto y el sonido no cambian (`test-inicio`). `portada` reemplaza a `intro-frame0` y los cuatro lienzos se escriben con letra viva.
4. **Selección:** `fondo` reemplaza a `sel-bg` y deja sin efecto el desenfoque. La grilla pasa a 6 × 2 con el primer luchador nuevo; el teclado de `SEL` suma de a 4: cambiarlo junto con el dibujo.
5. **Semanario:** `miniatura-fondo` en `.h-live .toma` a pantalla completa del reproductor (540 × 294) y `miniatura-conductores` en `.h-live .dupla`, **sin el `scaleX(-1)`** de hoy. `avatares`, delante de cada nombre del chat. `test-laminas` vigila que siga pareciendo un directo por empezar.
6. **Noticias:** la receta de las 13:05: `integra.py 1b` arma las capas, y la página usa `h-lento` para el fondo, `h-fija` para la gente y una hoja de cuadros para el movimiento. Subir «ENLACE PENDIENTE» al cielo de la 22:30. `final()` usa los mismos fondos: dejarle los de hoy mientras siga en pausa.
7. **Interferencia:** `ruido` reemplaza a `nieve-01`, y `apagon`, a la línea del comienzo de `hCambio`.
8. **Diarios:** cambiar `foto(...)` y `figura(...)` por la imagen de cada portada. El papel, con `mix-blend-mode:multiply` sobre `.h-diario`; medir otra vez el contraste.
9. **Luchadores nuevos:** lista de alta en [EN-PAUSA.md](../plan/EN-PAUSA.md) y receta en [TRASPASO.md](../plan/TRASPASO.md). `cara` → `assets/f-<id>.webp` (329 × 200), `nota` → `assets/vispera/nota-<id>.webp` (793 × 496), `retrato` → `p-<id>`. Sus poderes ya están en `game/nuevos.js`: basta el `ability` en su línea de `PERSONAJES`.
10. **Jefes:** hoy salen de `atlasBlindado()` (`demo.js`) y `Jefes.atlas()` (`game/jefes.js`), que repintan `zombi-01`. Con hoja propia cambian los recuadros `rects` y las poses por fase; vida, tiempos y alcances no se tocan (`test-jefe`, `test-lucia`). La escena del relevo usa las celdas 7 y 8 de `gente`.
11. **Fonda:** `cueca-1`, `cueca-2` y `musicos` reemplazan a `fonda-gente`; los cuadros salen de `pulso()`. La celda 8 es para `Entradas.gira`. Chinchineros: tabla de cuadros en `game/aliados.js`.
12. **Alameda:** los lugares entran por `views` en `game/stages.js`; `lugar-chile` reemplaza a `alameda-chile-01` a 1254 × 413, y `lugar-uc` pide correr la calle: subir `MAPA` y migrar lo tirado, como en la B142. El caos vive en `game/calle.js` (`COSAS`; la micro sostiene `Calle.TECHO`). Las dos entradas, como la alcantarilla: una serie en `game/laminas.js` y una rama en `sprite()`.
13. **Cierres:** fondo de `#report.cierre`, según la etapa.
14. Medir memoria en WebKit (tope 1.000 MB), sellar, regresión completa, partidas guardadas y enlace de pruebas.
