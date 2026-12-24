# 18Z · Refuerzos de la Alameda y del reparto

Pedido de Simón del 24 de diciembre de 2026. Son las fichas F01 a F04. Nada de esto está en el juego todavía.

| Orden | Ficha | Qué cambia para quien juega | Qué falta para empezar |
|---|---|---|---|
| 1 | F01 · Saco de lingotes de cobre | Una quinta arma en la Alameda, para tirar de lejos | Solo decidir el rótulo |
| 2 | F02 · El Sensual Spider-Man | Un aliado que cae del cielo y pelea bailando | Decidir nombre y traje; aprobar la maqueta |
| 3 | F03 · Papito Corazón | Noveno luchador | Dibujos |
| 4 | F04 · El Profe Artés | Décimo luchador | Dibujos |

Los números de esta hoja son propuestas de partida. Se ajustan jugando.

## F01 · Saco de lingotes de cobre

**Qué se ve.** Un ladrillo de cobre brilla en la vereda, entre la Biblioteca Nacional y el Santa Lucía. Al tomarlo se convierte en un saco al hombro lleno de lingotes.

**Cómo se usa.** Puño tira un lingote. Es el arma pesada de lejos: llega menos que la bazuca, pero bota.

| | Lingote | Para comparar |
|---|---|---|
| Carga | 8 | Bazuca 6 |
| Daño | 34 al primero, 17 al del rebote | Choripán 24, bate 27, bazuca 46 |
| Alcance | 300, en arco corto | Choripán 325, bazuca 440 |
| Entre tiros | 30 pasos | Bazuca 33 |
| Efecto | Bota al primero siete décimas | La escoba de La Tía Evelyn |

**Dónde entra.** `Equipo.TIPOS` ya resuelve carga, tiempo, pausa y guardado: es un tipo más. El dibujo va en `game/armas.js`. Las manos se miden solas con `mide`, como las otras tres.

## F02 · El Sensual Spider-Man

**La escena.**

1. **Aviso al azar.** En algún punto entre la Biblioteca y el GAM baja del cielo un hilo con una máscara. El lugar se sortea al empezar la partida y se guarda: recargar no lo cambia. Si no se toma, vuelve una vez más adelante.
2. **Entrada.** Cae de cabeza por el hilo, se da vuelta, aterriza y saluda.
3. **Pelea bailando** hasta la plaza. Usa lo que tiene más cerca.
4. **Despedida.** En Plaza Baquedano trepa a la estatua y se queda sentado en el anca del caballo, mirando. Sigue ahí hasta que se baja al Metro.

**Los movimientos.** La prensa lo describe bailando y moviendo la retaguardia, encaramándose «en lo que pille», parándose de manos y saltando en el aire ([AmoSantiago](https://amosantiago.cl/renato-aviles-el-hombre-detras-de-la-mascara-del-estupido-y-sensual-spiderman-chileno/)). En el semáforo baila 40 segundos ([Blaster](https://www.blaster.cl/2020/01/entretenida-entrevista-con-el-estupido-y-sensual-spiderman/)) y se hizo viral con la coreografía de «Umbrella» bajo la lluvia ([N+](https://www.nmas.com.mx/internacional/spider-man-baila-rihanna-en-los-semaforos-de-chile/)).

| Movimiento | Se apoya en | Qué hace |
|---|---|---|
| Caderazo | Nada | Empuja a uno o dos zombis. Es su golpe común |
| Vuelta en el poste | Letrero de Santa Lucía, semáforo, faroles | Gira con las piernas estiradas y barre a los que rodean |
| Salto desde la reja | Reja de la Biblioteca | Se encarama y cae con una voltereta |
| Parada de manos | Techo de El Kioskito | Los zombis se quedan mirando 1,5 s |
| Paso del paraguas | Nada | Remate: los de adelante lo imitan, bailan y caen |

**Reglas para que ayude sin jugar por uno.** Nunca golpea a quien juega. Sus golpes quitan salud y botan, pero no suman racha. No toca a Paco Zombie. Las oleadas se pueden ganar igual sin él. Una visita por partida.

**Tono.** Humor de baile, traje entero y cuerpo completo en cuadro, como se ve en la calle.

**A favor.** El fondo ya tiene lo necesario: la reja de la Biblioteca, dos postes que se arrancan, El Kioskito y la estatua, que en la vida real volvió a la plaza en marzo de 2026 ([Emol](https://www.emol.com/noticias/Nacional/2026/03/10/1193812/instalacion-estatua-baquedano-plaza-italia.html)).

**Sin verificar.** Las notas se leyeron en el resumen del buscador; este equipo no pudo abrir las páginas ni ver videos. Los videos de Simón mandan sobre esta tabla.

## F03 y F04 · Papito Corazón y El Profe Artés

| | Papito Corazón (`papito`) | El Profe Artés (`profe`) |
|---|---|---|
| Rol | Poner a los zombis a pelear entre ellos | Ganar tiempo cuando hay muchos |
| Poder propuesto | «Flechazo»: un corazón enamora al primero que toca y pelea para ti 4 s | «Paro general»: todos los que se ven se detienen 2 s, sin daño |
| Color propuesto | Verde billete `#31d98b` | Rojo tiza `#e23b3b` |

**Humor.** Caricatura del personaje público, como los otros ocho. Sin acusaciones, familia, causas judiciales ni vida privada.

**El Profe en el diseño anterior.** El elenco de septiembre tenía 18 fichas y ninguna lleva su nombre. Estas son las once que se retiraron:

![Elenco retirado](elenco-retirado.webp)

**Lista de alta de un luchador.** Dibujos: `f-`, `p-`, `combate-`, `camina-`, `cuerpo-` y `vispera/nota-`. Datos: `PERSONAJES`; `atlas`, `offsets`, `PASOS` y `PUNO` en `demo.js`; `MANOS` y `APOYO` en `game/cuerpos.js`. Receta paso a paso en [TRASPASO.md](TRASPASO.md).

**La grilla.** Pasa de 4 × 2 a 5 × 2. El teclado de `SEL` suma de a 4 y da la vuelta en 8: hay que cambiarlo junto con el dibujo.

## Decisiones de Simón

1. **Spider-Man.** El personaje es de Marvel y el Sensual Spider-Man es un artista real que vive de su número. Recomendado: dibujar un personaje propio, «El Sensual Araña», con traje original, y pedirle permiso al artista antes de publicarlo. Antes de asociarlo a Neuralia conviene saber que en 2022 la prensa recogió cuestionamientos por enviar una foto íntima sin consentimiento ([Chilevisión](https://www.chilevision.cl/noticias/sensual-spiderman-es-cuestionado-por-enviar-foto-intima-sin-consentimiento-todos-cometemos-errores/)).
2. **Codelco.** Nombre y logo son marca de una empresa del Estado. Recomendado: un saco que diga «CODELKO» con un dibujo propio, que se entiende igual. Con el logo real hace falta su permiso.
3. **El Profe Artés.** Cuál de las once fichas era, o si se dibuja desde cero.
