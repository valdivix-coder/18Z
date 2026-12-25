# 18Z · La Alameda ampliada

**Plan de referencia.** Versión 4, 25 de diciembre de 2026. Son las fichas F01 a F04. Se trabaja en `arte/maestro`, una fase a la vez, y nada se fusiona con `main` sin la autorización de Simón.

**Qué cambió.** El saco de CODELKO ya está en el juego (B130), como saco de harina, y las cuatro armas duran 30 segundos. Antes, Simón puso en pausa a los cuatro luchadores nuevos y sus poderes. En el selector sale solo su nombre. Todo lo suyo está en [EN-PAUSA.md](EN-PAUSA.md).

## Qué queremos lograr

| Objetivo | Cómo sabremos que está |
|---|---|
| Que la Alameda sorprenda en cada partida | Una visita en un lugar sorteado: el bailarín o los chinchineros |
| Que todo lo nuevo parezca del mismo juego | Puesto al lado de un zombi, no se nota cuál es el dibujo nuevo |
| Que las armas se disfruten | 30 segundos de duración, y manos que de verdad sostienen lo que llevan |
| Que el juego llegue a la gente | La versión pública deja de estar atrás |

## Próximas tareas

| Orden | Tarea | Quién | Por qué ahora |
|---|---|---|---|
| ✔ | Saco de CODELKO y armas de 30 segundos (F02) | Claude | Hecho en B130 |
| **1** | **Probar B130 en el teléfono,** diez minutos | Simón | Es lo único que ninguna prueba de aquí reemplaza |
| **2** | **Poner al día la versión pública** | Simón autoriza, Claude publica | Sigue en B115: no tiene la cabina nueva, los arreglos de estabilidad, el final, los diarios ni el saco |
| **3** | El bailarín (F03) | Claude | Construye el sistema de aliados. Puede partir mientras Simón prueba |
| **4** | Los chinchineros (F04) | Claude | Usan lo que deja el bailarín |
| **5** | Las seis mediciones en iPhone y Android (A06 a A11) | Simón, con el panel de medición | Cierran el plan. Con ellas el juego queda listo para lanzarse |

**Recomendación.** Si el teléfono responde bien, publicar antes de sumar al bailarín: mientras más se espera, más cambios llegan juntos y más cuesta encontrar una falla.

**La prueba de diez minutos.** En https://18-z-pruebas.vercel.app, con el teléfono en horizontal:

1. Empezar una partida nueva y leer los noticieros sin saltarlos.
2. Jugar la Alameda hasta El Kioskito y leer las ocho portadas.
3. Pelear tocando rápido con los dos pulgares. La página no debe ampliarse ni quedar en blanco.
4. Salir a otra aplicación medio minuto y volver.
5. Desde PRUEBAS, entrar a «Saco CODELKO»: tomar el ladrillo, tirar los ocho lingotes, y fijarse si se entiende solo y si el logo se lee.
6. Desde PRUEBAS, entrar a la cabina del tren.

## Lo que pidió Simón, punto por punto

| Pidió | Quedó en |
|---|---|
| Diarios que ocupen la página, con sus nombres y comentario | Hecho, B128 |
| Portada de «Zombies en La Moneda» en El Kioskito | Hecho, B128 |
| Logo de CODELKO todo en naranjo, parecido al real | Hecho, B130 |
| Saco tipo saco de harina, con buen contraste entre logo, letras y tela | Hecho, B130: 4,6 a 1; el anterior tenía 1,5 |
| Saco más chico, sujeto por abajo con una mano mientras la otra tira | Hecho, B130 |
| Armas de unos 30 segundos | Hecho, B130: las cuatro |
| Ajustar el disfraz del bailarín, que se note más de perfil | Dibujo listo |
| Dibujos a la altura del estilo del juego | Se rehicieron con el pintor |
| Detener a los cuatro luchadores y sus armas; en el selector, solo el nombre | Hecho, B129 |
| Que el final quede para después | En pausa |

## El pintor: cómo se dibuja desde ahora

`arte/maquetas/refuerzos/pintor.py` arma cada figura como un volumen, la ilumina desde el mismo lado que el juego y la pinta con tramos de color, pliegues y contorno negro. Sale a la densidad de las hojas del juego. El bailarín es el mismo cuerpo en todas sus poses, así que no cambia de cara ni de tamaño entre un cuadro y otro. El saco, el bailarín y los chinchineros salen de ahí, sin esperar a nadie.

## Escala

Unidades del juego, con el contorno incluido. Un luchador mide 177.

| Pieza | Mide |
|---|---:|
| Bailarín | 148 de alto |
| Chinchinero padre / hijo | 163 / 110 |
| Saco lleno | 47 de ancho, 56 de alto |
| Lingote | 28 de largo |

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

## Fase 2 · Saco de CODELKO (hecha, B130)

![Saco](../arte/maquetas/refuerzos/saco.webp)

**Cómo es.** Saco de harina: algodón blanco, boca doblada, costuras y orejas en las esquinas. Tres dibujos: lleno, a medias y el último lingote.

**Cómo va.** Delante de la guata. La palma de adelante lo sostiene por abajo y no se suelta nunca. La otra mano vive en la boca del saco: saca un lingote, toma impulso, lo suelta en el paso 7 y vuelve. La marca queda siempre al frente y nunca al revés. Al patear, usar el poder o agarrar, cuelga de la otra mano.

**El logo.** El signo antiguo del cobre: un anillo con una cruz debajo. Adentro va el signo peso; la cruz es de huesos. Todo en un solo naranjo. El anillo y la cruz recuerdan al real; el peso, los huesos, la letra y la K son nuestros. No pude abrir el logo original desde aquí: Simón compara y manda.

| | Lingote | Para comparar |
|---|---|---|
| Carga | 8 | Bazuca 6 |
| Daño | 34 al primero, 17 al del rebote | Choripán 24, bate 27, bazuca 46 |
| Alcance | 300, en arco corto | Choripán 325, bazuca 440 |
| Entre tiros | 30 pasos | Bazuca 33 |
| Efecto | Bota al primero siete décimas | La escoba de La Tía Evelyn |

**Dónde aparece.** Un ladrillo de cobre brilla en la vereda, entre la Biblioteca Nacional y el Santa Lucía. Al tomarlo se vuelve saco.

**Reglas que conviene saber.** Con las manos libres se toma al pasar; con un arma en la mano se ofrece, porque no caben las dos. Perder una vida antes del control siguiente lo devuelve. El saco no baja al Metro. Si su dibujo no alcanza a cargar, el ladrillo no aparece y la pelea sigue igual.

**Lo que decidí yo.** Los números de la tabla, el lugar del ladrillo y que haya uno por partida. Se ajustan después de probarlo.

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

![Chinchineros](../arte/maquetas/refuerzos/chinchineros.webp)

**Qué se ve.** Papá e hijo, con sombrero, chaleco, bombo a la espalda, platillos y el cordel al zapato, en Paseo Ahumada. El oficio pasa de padres a hijos ([The Clinic](https://www.theclinic.cl/2026/09/16/los-lizana-la-historia-detras-de-una-de-las-familias-mas-antiguas-de-organilleros-y-chinchineros-que-lucha-por-mantener-vivo-el-oficio/)), y por eso van los dos. Están dibujados en la lámina, abajo.

**Qué hacen.** Mientras tocan, unos 12 segundos, los zombis retroceden y no empiezan golpes. Cada vuelta fuerte del bombo bota al que quedó cerca. No son zombis y nadie los puede dañar.

**Cuadros por pintar.** Tocar 6 y girar 8, para cada uno. Son 28.

## Lo que falta que decida Simón

1. Si se publica cuando el teléfono responda bien.
2. Si T13, MEGA, 24 HORAS y EL SIGLO también cambian de nombre. Hoy siguen iguales.

Entendí que la pausa es para los cuatro luchadores. El bailarín y los chinchineros siguen, porque no se eligen: aparecen a ayudar. Los números de daño, alcance y duración son propuestas de partida y se ajustan jugando.

## Rehacer las láminas

`python3 arte/maquetas/refuerzos/retratar.py saco|bailarin|chinchineros`. Las de los cuatro en pausa: `poderes` y `reparto`. Las piezas viven en `figuras.py`; `escena.js` las pone sobre las escenas reales.
