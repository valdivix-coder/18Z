# 18Z · Refuerzos de la Alameda, las ramadas y el reparto

Pedidos de Simón del 24 y 25 de diciembre de 2026. Son las fichas F01 a F07. Nada de esto está en el juego todavía.

![Maqueta](../arte/maquetas/refuerzos/lamina.webp)

| Orden | Ficha | Qué cambia para quien juega | Qué falta para empezar |
|---|---|---|---|
| 1 | F01 · Saco de lingotes de cobre | Una quinta arma en la Alameda, para tirar de lejos | Nada |
| 2 | F02 · El bailarín de rojo y azul | Un aliado que cae del cielo y pelea bailando | Aprobar la maqueta |
| 3 | F03 · Los chinchineros | Un rato de respiro: los zombis se alejan | Aprobar la maqueta |
| 4 | F04 a F07 · El Papito, La Camilita, La Abuela, La Fiera | Cuatro luchadores más: doce en total | Dibujos |

Los números y los poderes de esta hoja son propuestas de partida. Se ajustan jugando.

## Lo que Simón ya decidió

- **Codelco:** el saco dice «CODELKO», con un logo que se parezca sin copiar la marca.
- **El bailarín:** bajito, traje rojo y azul muy apretado, sin logo. Al bailar, el trasero se nota mucho y con humor, sin ser ofensivo. No tiene nombre en ninguna parte: la gente lo reconoce sola.
- **Reparto:** entran El Papito, La Camilita, La Abuela y La Fiera. El Profe Artés queda fuera.
- **El final del juego** queda en pausa.

## F01 · Saco de lingotes de cobre

**Qué se ve.** Un ladrillo de cobre brilla en la vereda, entre la Biblioteca Nacional y el Santa Lucía. Al tomarlo se convierte en un saco al hombro lleno de lingotes.

**El logo.** Una calavera sobre un hueso en cruz, color cobre. La silueta recuerda el símbolo del cobre; el dibujo, la letra y el nombre son propios.

**Cómo se usa.** Puño tira un lingote. Llega menos que la bazuca, pero bota.

| | Lingote | Para comparar |
|---|---|---|
| Carga | 8 | Bazuca 6 |
| Daño | 34 al primero, 17 al del rebote | Choripán 24, bate 27, bazuca 46 |
| Alcance | 300, en arco corto | Choripán 325, bazuca 440 |
| Entre tiros | 30 pasos | Bazuca 33 |
| Efecto | Bota al primero siete décimas | La escoba de La Tía Evelyn |

**Dónde entra.** `Equipo.TIPOS` ya resuelve carga, tiempo, pausa y guardado: es un tipo más. El dibujo va en `game/armas.js`. Las manos se miden solas con `mide`, como las otras tres.

## F02 · El bailarín de rojo y azul

**Cómo es.** Mide 148 contra 177 de los luchadores. Traje casero: máscara lisa con costura y ojos blancos, cierre en la espalda, zapatillas blancas. Sin araña, sin telaraña y sin logo.

**La escena.** El aviso baja del cielo en algún punto entre la Biblioteca y el GAM. El lugar se sortea al empezar la partida y se guarda: recargar no lo cambia. Cae de cabeza por un hilo, pelea bailando hasta Plaza Baquedano, trepa a la estatua y se queda mirando hasta que se baja al Metro.

| Movimiento | Se apoya en | Qué hace |
|---|---|---|
| Caderazo | Nada | Empuja a uno o dos zombis. Es su golpe común |
| Vuelta en el poste | Letrero de Santa Lucía, semáforo, faroles | Gira con las piernas estiradas y barre a los que rodean |
| Salto desde la reja | Reja de la Biblioteca | Se encarama y cae con una voltereta |
| Parado de manos | Techo de El Kioskito | Los zombis se quedan mirando 1,5 s |
| Paso de baile | Nada | Remate: los de adelante lo imitan, bailan y caen |

**De dónde salen.** La prensa describe a la referencia de la calle bailando, encaramándose «en lo que pille», parándose de manos y saltando ([AmoSantiago](https://amosantiago.cl/renato-aviles-el-hombre-detras-de-la-mascara-del-estupido-y-sensual-spiderman-chileno/)). Se leyó en el resumen del buscador; este equipo no puede abrir esas páginas ni ver videos. Los videos de Simón mandan sobre esta tabla.

**Reglas.** Nunca golpea a quien juega. Sus golpes quitan salud y botan, pero no suman racha. No toca a Paco Zombie. Las oleadas se pueden ganar igual sin él. Humor de baile, con el cuerpo entero en cuadro.

## F03 · Los chinchineros

**Qué se ve.** Papá e hijo, con sombrero, chaleco y bombo a la espalda. Aparecen un rato y acompañan a quien juega. El oficio pasa de padres a hijos ([The Clinic](https://www.theclinic.cl/2026/09/16/los-lizana-la-historia-detras-de-una-de-las-familias-mas-antiguas-de-organilleros-y-chinchineros-que-lucha-por-mantener-vivo-el-oficio/)), y por eso van los dos.

**Qué hacen.** Mientras tocan, unos 12 segundos, los zombis retroceden y no empiezan golpes. Cada vuelta fuerte del bombo bota al que quedó cerca. No son zombis y nadie los puede dañar.

**Dónde.** Propuesta: las ramadas. La Alameda ya recibe los lingotes y al bailarín, y el toque calza con la feria.

**Origen del pedido.** Una llamada de voz del 24 de diciembre, con cortes. Lo anterior es lo que se entendió.

## F04 a F07 · Cuatro luchadores

| | Referencia | Rol | Poder propuesto |
|---|---|---|---|
| **El Papito** (`papito`) | Franco Parisi | Poner a los zombis a pelear entre ellos | «Flechazo»: enamora al primero que toca y pelea para ti 4 s |
| **La Camilita** (`camilita`) | Camila Vallejo | Ganar terreno | «La marcha»: una fila con lienzo cruza y empuja a todos hacia adelante |
| **La Abuela** (`abuela`) | Pamela Jiles | Sujetar | «Los nietitos»: dos nietos se cuelgan de las piernas de los dos más cercanos, 3 s |
| **La Fiera** (`fiera`) | Pamela Díaz | Entrar rápido | «Zarpazo»: salta sobre el primero de frente y le da tres arañazos |

**Qué había antes.** La Camilita estaba en la lista de 30 de la fase 1, pero no se conservó ningún dibujo. La Abuela y La Fiera no aparecen en ninguna lista anterior: son nuevas.

**Humor.** Caricatura del personaje público, como los otros ocho. Sin acusaciones, familia, causas judiciales ni vida privada. Por eso «El Papito» y no «Papito Corazón», que en Chile alude a no pagar la pensión de alimentos.

**Lista de alta de un luchador.** Dibujos: `f-`, `p-`, `combate-`, `camina-`, `cuerpo-` y `vispera/nota-`. Datos: `PERSONAJES`; `atlas`, `offsets`, `PASOS` y `PUNO` en `demo.js`; `MANOS` y `APOYO` en `game/cuerpos.js`. Receta paso a paso en [TRASPASO.md](TRASPASO.md).

**La grilla.** Pasa de 4 × 2 a 6 × 2. El teclado de `SEL` suma de a 4 y da la vuelta en 8: hay que cambiarlo junto con el dibujo.

**La maqueta** se rehace con `python3 arte/maquetas/refuerzos/retratar.py`. Los dibujos están en `figuras.js`, en medidas del juego, y sirven de base para programar.
