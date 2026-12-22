# 18Z · Encargo de dibujos nº 3: manos que toman cosas

Para el modelo que va a **dibujar**. Lee antes [ENCARGO.md](ENCARGO.md): valen las mismas reglas de estilo, parecido, subida y revisión. El orden general y las reglas para trabajar en el código están en [ENCARGO-MAESTRO.md](ENCARGO-MAESTRO.md).

**El movimiento ya está hecho y no se toca.** Cada luchador se arma en el juego con piezas: torso, brazo, antebrazo y puño. La matemática decide dónde va cada una. Hoy esas piezas salen **recortadas** de un solo dibujo, el del golpe de puño, así que todos los agarres usan el mismo puño. Tu trabajo es dibujar esas piezas de verdad.

## Así se ve hoy

![Bateo](referencias/agarres/bateo.webp)
![Bombero](referencias/agarres/bombero.webp)

Míralo en movimiento: https://18-z.vercel.app → Alameda, rompe el letrero de Santa Lucía y golpea. En las ramadas, toma el terremoto.

## En qué se basa cada postura (búscalas y dibuja con ellas a la vista)

| Objeto | Referencia real | Lo que no se puede perder |
|---|---|---|
| Bate, letrero, semáforo | Bateador **diestro** visto de frente, con el lanzador a la derecha | La mano **izquierda** va en la base del mango y la **derecha encima**, pegadas. Nunca al revés. Nudillos alineados. En el contacto los dos brazos forman una V |
| Terremoto | Bombero con manguera | La izquierda, adelante, en el mango del pitón. La derecha toma la manguera junto a la cadera. El cuerpo se va hacia adelante |
| Mochila | Fumigador con mochila | Pegada a la espalda, de los hombros a la cintura, con dos tirantes, broche al pecho |

## Qué dibujar, en orden de importancia

Fondo #FF00FF en todo. Mismo trazo y misma luz que `assets/combate-<id>.webp`: contorno oscuro de 5 px a esta escala, luz de arriba a la izquierda. Los siete luchadores: `elboris`, `eltono`, `lamami`, `lamon`, `tiaevelyn`, `pedrito`, `tatan`.

### 1 · Las manos → `arte/entregas/<id>/agarres.png`

2048 × 1024, ocho celdas de 512. En cada una, **la mano y 60 px de muñeca o puño de la camisa**. La muñeca entra por la IZQUIERDA, centrada en (150, 256), y la mano apunta a la derecha. **Dibuja solo la mano: el objeto lo pone el juego.** Lo que se empuña pasa por (300, 256), vertical y de unos 60 px de grueso: deja ese canal entre los dedos y la palma.

| | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Arriba | Izquierda empuñando, vista por los dedos | Derecha empuñando, vista por el dorso | Izquierda en mango de pistola, índice en el gatillo | Derecha tomando una manguera desde arriba |
| Abajo | Izquierda, puño cerrado | Derecha, puño cerrado | Derecha tomando un pan entre el pulgar y los dedos | Derecha abierta, recién soltó algo |

### 2 · Los torsos sin brazos → `arte/entregas/<id>/torsos.png`

3072 × 1024, tres celdas de 1024. De la coronilla a media cadera. **Sin brazos**: los hombros terminan redondos, con la costura de la manga. La cara mira siempre a la derecha y es la misma de la hoja de combate.

| 1 | 2 | 3 |
|---|---|---|
| De frente, como en el golpe de puño | Tres cuartos hacia la derecha: para caminar y para el bombero | Girado hacia la derecha, el pecho mirando al rival: el contacto del bateo |

### 3 · Los brazos → `arte/entregas/<id>/brazos.png`

2048 × 1024, cuatro celdas de 1024 × 512: brazo izquierdo, antebrazo izquierdo, brazo derecho, antebrazo derecho. Estirados hacia la derecha, horizontales. Las dos puntas de cada pieza son redondas, para que al doblar no se abra un hueco. El Boris lleva el **faro solo en el antebrazo izquierdo** y las **dos pulseras solo en el derecho**. Los tatuajes de La Mon, distintos en cada brazo, como en su hoja.

### 4 · La mochila terremoto → `arte/entregas/objetos/mochila.png`

1024 × 1024. Un vaso de terremoto grande, **vacío y transparente**, con tapa y base de bronce, bombilla rosada y salida de manguera abajo a la derecha. El líquido, el helado que flota y las burbujas los dibuja el juego, porque bajan de nivel. Deja el interior en #00FF00 plano: ahí va el líquido.

## Cómo saber si está bien

- Pon la mano 1 sobre un palo vertical: los dedos lo rodean y se ve por arriba y por abajo.
- Pon la 2 encima de la 1, pegada: parecen las dos manos de un bateador diestro.
- Tapa la cara: por la manga y la mano se sabe quién es.
- Las ocho manos tienen el mismo tamaño entre sí, y puestas a la escala de la hoja de combate miden lo mismo que el puño de la pose 4.

## Para quien integre

Las piezas entran por `herramientas/cuerpo.py`, que hoy las recorta. Hay que hacerlo leer estas hojas cuando existan y conservar el recorte para quien todavía no las tenga. Qué mano va en cada objeto se decide en `Cuerpos.brazo` (`game/cuerpos.js`). `pruebas/test-equipo.py` debe seguir en verde sin aflojar ningún límite.
