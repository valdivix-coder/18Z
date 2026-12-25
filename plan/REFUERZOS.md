# 18Z · La Alameda ampliada

**Plan de referencia.** Versión 2, 25 de diciembre de 2026. Reúne todo lo que Simón pidió entre el 24 y el 25. Son las fichas F01 a F08. Se trabaja en `arte/maestro`, una fase a la vez, y nada se fusiona con `main` sin su autorización.

## Qué queremos lograr

| Objetivo | Cómo sabremos que está |
|---|---|
| Que la Alameda sorprenda en cada partida | Una visita distinta cada vez: el bailarín o los chinchineros, en un lugar sorteado |
| Que todo lo nuevo parezca del mismo juego | Puesto al lado de un zombi, no se nota cuál es el dibujo nuevo |
| Que cada cosa mida lo que tiene que medir | Se cumple la tabla de escala de esta hoja |
| Que las armas se disfruten | 30 segundos de duración, y manos que de verdad sostienen lo que llevan |
| Que el humor sea de cariño | Ningún texto nombra ni acusa a una persona real |

## El orden

| Fase | Ficha | Qué trae | Estado | Para cerrar |
|---|---|---|---|---|
| 1 | F01 | Diarios, noticieros y cómic | **Hecha**, B128 | Simón los lee en el teléfono |
| 2 | F02 | Saco de CODELKO y armas de 30 segundos | **Sigue.** Dibujo listo | Los ocho luchadores, en ambas direcciones |
| 3 | F03 | El bailarín | Dibujo listo, faltan sus cuadros de baile | Una partida completa con él |
| 4 | F04 | Los chinchineros | Dibujo listo, faltan sus cuadros de toque | Una partida completa con ellos |
| 5 | F05 a F08 | El Papito, La Fiera, La Abuela, La Camilita | Propuesta lista, [encargo escrito](../arte/ENCARGO-4.md) | Uno por uno, cada uno con campaña completa |

**Por qué así.** El saco va primero porque usa el equipo que ya existe. El bailarín construye el sistema de aliados, y los chinchineros lo aprovechan. Los luchadores van al final porque piden un retrato grande, pero su encargo puede partir hoy, en paralelo.

**En pausa, por decisión de Simón.** El final del juego y las bandas presidenciales de La Mami. **Fuera:** el Profe Artés. **Sin respuesta:** el dominio ([DOMINIO.md](DOMINIO.md)).

## Lo que pidió Simón, punto por punto

| Pidió | Quedó en |
|---|---|
| Que los dibujos nuevos estén a la altura del juego | Se rehicieron todos con un método nuevo, el pintor. Ver abajo |
| Ajustar el disfraz del bailarín | Traje con costuras, cierre en la espalda, elástico en la cintura, puños y zapatillas |
| Que el trasero se note más de perfil, sin insultar | Un solo volumen con el muslo; de espaldas, una costura |
| Guaguas chiquitas, a escala y envueltas | Envueltas como tamal, 46 contra 177 de quien las tira: la proporción de un recién nacido |
| Pañales y plumas a escala y con el mismo estilo | Pañal de 30 y pluma de 36: la mitad que antes |
| Logo de CODELKO todo en naranjo, con el signo peso y parecido al real | El signo del cobre en naranjo, con el peso adentro y la cruz hecha de huesos |
| Saco más chico, sujeto por abajo con una mano mientras la otra tira | 47 de ancho en vez de 84, sobre la palma de la mano de adelante |
| Optimizar La Fiera, La Abuela y La Camilita, y dejarlas en el plan | Propuesta dibujada, ficha y encargo para las tres y para El Papito |
| Armas de unos 30 segundos | Las cuatro pasan de 20 a 30, en la fase 2 |
| Que el final quede para después | En pausa |

## El pintor: cómo se dibuja desde ahora

`arte/maquetas/refuerzos/pintor.py` arma cada figura como un volumen, la ilumina desde el mismo lado que el juego y la pinta con tramos de color, pliegues y contorno negro. Sale a la densidad de las hojas del juego.

- **Qué gana.** El bailarín es el mismo cuerpo en todas sus poses, así que no cambia de cara ni de tamaño entre un cuadro y otro. Una pose nueva son dos líneas.
- **Qué no logra.** Una cara grande. A tamaño de juego funciona; en el retrato del selector se vería más simple que La Mon.

| Qué | Quién lo dibuja |
|---|---|
| Saco, lingotes, pañal, gallina, plumas, guagua | El pintor |
| Bailarín y chinchineros, con todas sus poses | El pintor |
| Los cuatro luchadores | El ilustrador, con la lámina como guía. Es mi recomendación: el retrato grande lo exige |

Si el ilustrador se demora, los cuatro pueden pelear con el dibujo del pintor y cambiarse después sin tocar el código.

## Escala

Unidades del juego, con el contorno incluido. Un luchador mide 177.

| Pieza | Mide | Antes |
|---|---:|---:|
| Bailarín | 148 de alto | 148 |
| Chinchinero padre / hijo | 163 / 110 | 172 / 104 |
| Saco lleno | 47 de ancho, 56 de alto | 84 × 78 |
| Lingote | 28 de largo | 38 |
| Pañal | 30 de ancho | 74 |
| Guagua envuelta | 46 de largo | 91 |
| Gallina | 56 de alto | 108 |
| Pluma | 36 de largo | 88 |

## Fase 1 · Diarios y noticieros (hecha, B128)

**Nombres.** Tal como los dictó Simón.

| Antes | Ahora |
|---|---|
| El Mercurio | El Mercurios |
| La Tercera | La Terceras |
| La Segunda | Las Segundas |
| La Cuarta | Las Cuartas |
| CHV | SHV |
| Turno | Sin cambio |

**Portadas.** Página completa: una idea grande, una imagen que trabaja y todo el pie ocupado. Letra de 12 píxeles o más en el teléfono más chico.

**Noticieros.** La imagen ocupa todo lo que deja libre el texto, y el televisor de la vitrina crece.

**Comentario.** Una sola ventana, abajo, para portadas, noticieros y televisor: retrato, una frase y los botones adentro. Entra después de la imagen, para que primero se mire y después se comente.

**El cómic.** Octava lectura de El Kioskito: «Zombies en La Moneda», el título más conocido de Mythica Ediciones ([Tebeosfera](https://www.tebeosfera.com/entidades/mythica_ediciones.html)). La portada es un homenaje dibujado aquí, rotulado como tal; no reproduce la original. Comentario: «Un clásico de ficción. Ya no parece tanta ficción».

## Fase 2 · Saco de CODELKO

![Saco](../arte/maquetas/refuerzos/saco.webp)

**Cómo va.** Delante de la guata. La palma de adelante lo sostiene por abajo y no se suelta nunca. La otra mano vive en la boca del saco: saca un lingote, toma impulso, lo suelta en el paso 7 y vuelve. La marca queda siempre al frente y nunca al revés.

**El logo.** El signo antiguo del cobre: un anillo con una cruz debajo. Adentro va el signo peso; la cruz es de huesos. Todo en un solo naranjo. El anillo y la cruz recuerdan al real; el peso, los huesos, la letra y la K son nuestros. No pude abrir el logo original desde aquí: Simón compara y manda.

| | Lingote | Para comparar |
|---|---|---|
| Carga | 8 | Bazuca 6 |
| Daño | 34 al primero, 17 al del rebote | Choripán 24, bate 27, bazuca 46 |
| Alcance | 300, en arco corto | Choripán 325, bazuca 440 |
| Entre tiros | 30 pasos | Bazuca 33 |
| Efecto | Bota al primero siete décimas | La escoba de La Tía Evelyn |

**Dónde aparece.** Un ladrillo de cobre brilla en la vereda, entre la Biblioteca Nacional y el Santa Lucía. Al tomarlo se vuelve saco.

**Tareas, en orden.** (1) Exportar saco y lingote a `assets/`. (2) Tipo nuevo en `game/equipo.js`, con 30 segundos para las cuatro armas. (3) Manos: la de abajo usa la palma abierta que ya existe en `piezas-<id>-01.webp`. Falsate no tiene ese archivo: hay que darle una palma. (4) Lanzamiento, rebote y sonido de metal. (5) El ladrillo en la vereda. (6) Pruebas y teléfono.

**Riesgo.** Los brazos no miden lo mismo en los ocho. Se prueba primero con el más corto, La Mami, y con el más largo, La Mon.

## Fase 3 · El bailarín

![Bailarín](../arte/maquetas/refuerzos/bailarin.webp)

**Cómo es.** Bajito. Traje casero rojo y azul, apretado, con pespuntes, cierre y zapatillas. Sin araña, telaraña ni logo. No tiene nombre en ninguna parte: la gente lo reconoce sola.

**La escena.** El aviso baja del cielo en algún punto entre la Biblioteca y el GAM. El lugar se sortea al empezar la partida y se guarda. Cae de cabeza por un hilo, pelea bailando hasta Plaza Baquedano, trepa a la estatua y se queda mirando hasta que se baja al Metro.

| Movimiento | Se apoya en | Qué hace |
|---|---|---|
| Caderazo | Nada | Empuja a uno o dos zombis. Es su golpe común |
| Vuelta en el poste | Letrero de Santa Lucía, semáforo, faroles | Gira con las piernas estiradas y barre a los que rodean |
| Salto desde la reja | Reja de la Biblioteca | Se encarama y cae con una voltereta |
| Parado de manos | Techo de El Kioskito | Los zombis se quedan mirando 1,5 s |
| Paso de baile | Nada | Remate: los de adelante lo imitan, bailan y caen |

**De dónde salen.** La prensa describe a la referencia de la calle bailando, encaramándose «en lo que pille», parándose de manos y saltando ([AmoSantiago](https://amosantiago.cl/renato-aviles-el-hombre-detras-de-la-mascara-del-estupido-y-sensual-spiderman-chileno/)). Se leyó en el resumen del buscador. Los videos de Simón mandan sobre esta tabla.

**Cuadros por pintar.** Baile en el lugar 8, caminar 6, caderazo 4, poste 6, voltereta 5, parado de manos 4, remate 6, bajada por el hilo 3, estatua 4. Son 46.

**Tareas, en orden.** (1) Pintar los 46 cuadros en una hoja y mirarlos en movimiento. (2) `game/aliados.js`: entrar, elegir a quién ayudar, irse. (3) Postes, reja, quiosco y estatua como apoyos. (4) Sorteo del lugar y guardado. (5) Pruebas y teléfono.

**Reglas.** Nunca golpea a quien juega. Sus golpes quitan salud y botan, pero no suman racha. No toca a Paco Zombie. Las oleadas se pueden ganar igual sin él.

**Riesgo.** El parecido con un personaje con dueño. Por eso no lleva nombre, araña ni telaraña, y la costura del pecho es un acolchado de rombos.

## Fase 4 · Los chinchineros

**Qué se ve.** Papá e hijo, con sombrero, chaleco, bombo a la espalda, platillos y el cordel al zapato, en Paseo Ahumada. El oficio pasa de padres a hijos ([The Clinic](https://www.theclinic.cl/2026/09/16/los-lizana-la-historia-detras-de-una-de-las-familias-mas-antiguas-de-organilleros-y-chinchineros-que-lucha-por-mantener-vivo-el-oficio/)), y por eso van los dos. Están dibujados en la lámina de los poderes.

**Qué hacen.** Mientras tocan, unos 12 segundos, los zombis retroceden y no empiezan golpes. Cada vuelta fuerte del bombo bota al que quedó cerca. No son zombis y nadie los puede dañar.

**Cuadros por pintar.** Tocar 6 y girar 8, para cada uno. Son 28.

## Fase 5 · Cuatro luchadores

![Los cuatro](../arte/maquetas/refuerzos/reparto.webp)

![Poderes](../arte/maquetas/refuerzos/poderes.webp)

| | El Papito | La Fiera | La Abuela | La Camilita |
|---|---|---|---|---|
| Carpeta | `papito` | `fiera` | `abuela` | `camilita` |
| Se reconoce por | Terno, camisa abierta, sonrisa de campaña | Melena corta negro azabache, argollas, animal print | Plumas rosadas y la corrida con los brazos hacia atrás | Pelo largo castaño, aro en la nariz, blazer y jeans |
| Carácter | Encantador que se escabulle | No le aguanta nada a nadie | Va a la guerra con plumas | Tranquila, hasta que tira una |
| Poder que pidió Simón | Pañales sucios | Gallina blanca que cacarea | Plumas rosadas | Guaguas |
| Regla propuesta | Uno en arco: 18 de daño y una nube de 2 s que quita otros 18 | Tres picotazos de 12 al primero, y vuelve | Cinco en abanico, 14 a cada zombi; las cosquillas cortan su ataque | Dos abrazan la cara: el zombi camina a ciegas 2,5 s |
| Sonido | Un «plaf» y moscas | «¡Cocorocó!» en cada tiro, con globo | Risita y aleteo | Risas de guagua |
| Detalle propio | Esquiva hacia atrás, silbando | La gallina la espera a su lado | Su esquiva es la corrida | Las guaguas vuelven gateando; nunca les pasa nada |

**De dónde sale el aspecto.** De La Fiera, la prensa habla de una melena corta en su característico negro azabache ([Canal 13](https://www.13.cl/ar13/noticias/pamela-diaz-sorprendio-a-todos-con-jugado-look-en-la-gala-de-vina-2026)). De La Abuela, de la corrida con capa rosada de plumas ([RT](https://actualidad.rt.com/actualidad/360135-video-politica-chilena-bailar-naruto-celebrar-pensiones)) y de la «armadura de plumas» ([El Dínamo](https://www.eldinamo.cl/pais/2018/03/11/asi-respondio-la-diputada-pamela-jiles-a-reportera-que-le-pregunto-por-su-vestuario-con-plumas/)). Son resúmenes del buscador. El animal print, los lentes y el pelo de La Abuela, y todo lo de El Papito y La Camilita, son propuesta mía: el ilustrador los corrige con fotos.

**Orden.** El Papito primero, porque abre la grilla de 6 × 2 para los cuatro. Después La Camilita, La Abuela y La Fiera, según lleguen los dibujos.

**Cuidado.** Los pañales junto a «El Papito» se van a leer como un chiste sobre pensiones de alimentos. Es sátira de un personaje público y lo decide Simón; el juego no pone ningún texto que lo afirme.

**Lista de alta de un luchador.** Dibujos: `f-`, `p-`, `combate-`, `camina-`, `cuerpo-`, `piezas-` y `vispera/nota-`. Datos: `PERSONAJES`; `atlas`, `offsets`, `PASOS` y `PUNO` en `demo.js`; `MANOS` y `APOYO` en `game/cuerpos.js`. Receta paso a paso en [TRASPASO.md](TRASPASO.md).

**La grilla.** Pasa de 4 × 2 a 6 × 2. El teclado de `SEL` suma de a 4 y da la vuelta en 8: hay que cambiarlo junto con el dibujo.

## Lo que falta que decida Simón

1. Si las láminas de la segunda vuelta quedan aprobadas. Con eso parte la fase 2.
2. Si los cuatro luchadores van al ilustrador, como recomiendo, o los hace el pintor.
3. Si T13, MEGA, 24 HORAS y EL SIGLO también cambian de nombre. Hoy siguen iguales.
4. El dominio.

Los números de daño, alcance y duración son propuestas de partida. Se ajustan jugando.

## Rehacer las láminas

`python3 arte/maquetas/refuerzos/retratar.py saco|bailarin|poderes|reparto`. Las piezas viven en `figuras.py`; `escena.js` las pone sobre las escenas reales. Una pieza suelta: `python3 figuras.py salida.png guagua panal`.
