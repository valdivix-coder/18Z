# 18Z · Encargo nº 8 · La selección de personaje, de fierro y asfalto

**Propuesta, a pedido de Simón (29 dic 2026). Todavía no se dibuja ni se programa:** parte cuando él la apruebe. Es un encargo chico: siete archivos.

## La idea

La primera selección del juego, la del 16 de septiembre, tenía carácter: placas de fierro y piedra, una cinta tricolor bajo el título, estrellas en las esquinas y un lugar propio para el elegido. Se perdió al ordenar la pantalla. **Se retoma esa idea, con doce luchadores y lo aprendido desde entonces.**

![La original](referencias/encargo-8/original.webp)

![Boceto](referencias/encargo-8/boceto.webp)

El boceto está armado con recortes de la original y formas simples: **muestra dónde va cada cosa, no cómo se dibuja.**

## Qué cambia

1. **Tres filas de cuatro.** Doce casillas iguales: los nueve que pelean y El Papito, La Abuela y La Fiera, en silueta hasta que entren.
2. **El título sin el icono de la app.** Lo reemplaza una placa de fierro con la cinta tricolor.
3. **Una plataforma para el elegido.** Se para arriba de una losa de asfalto montada en fierro, con una estrella al frente.
4. **Nombre arriba y botón abajo,** en la misma familia de placas.

## El estilo

**Un monumento republicano que quedó en la calle.** Fierro fundido de estación antigua, asfalto partido, remaches, óxido en las juntas y pintura saltada. Lo solemne de una plaza de armas, gastado por el tránsito y por la noche del 18.

| Sí | No |
|---|---|
| Asfalto con grietas y restos de línea amarilla de calle | Piedra de fantasía o castillo medieval |
| Fierro fundido con molduras, remaches y pernos | Metal futurista o cromado |
| Óxido, hollín, pintura descascarada, una abolladura | Todo parejo, recién pintado |
| Brasa naranja en algunas grietas y un borde de luz azul noche | Neón en todos los bordes, como la original: era demasiado |
| Estrella de cinco puntas, con una punta hacia arriba | Escudos, siglas o emblemas inventados |
| Cinta azul, blanco y rojo, **en ese orden desde arriba**, de género gastado | Franjas en otro orden, o cinta nueva y brillante |

Para mirar antes de dibujar: el fierro de la Estación Mapocho y de la Estación Central, los faroles y barandas de plaza, las tapas de alcantarilla y las losas de la Alameda. **Mismo contorno negro, mismas luces y mismo grosor de línea que los luchadores**, para que nada parezca de otro juego. Paleta: noche morada, asfalto gris cálido, ámbar y rojo ladrillo.

## Qué se pide

En `arte/entregas/seleccion-2/`. PNG. Todo a cuatro veces su tamaño en el juego.

| Archivo | Mide | Qué es |
|---|---|---|
| `muestra` | 2340 × 1080, lleno | **Va primero y sola.** La pantalla completa pintada, con La Soa Jané elegida, siguiendo el boceto. Simón la aprueba antes de separar las piezas |
| `fondo` | 3200 × 1350, lleno | Las ramadas de noche de hoy, con la estructura en fierro gastado. A la izquierda, casi negro y tranquilo: ahí va la grilla. Sin plataforma ni foco dibujados |
| `titulo` | 2776 × 392, recorte | La placa con la cinta. **Vacía al centro**, en 1900 × 180: el texto lo escribe el juego |
| `casilla` | 3 celdas de 640 × 448, recorte | Un marco con el centro transparente y, abajo, la plaquita del nombre (92 px de alto, vacía). **1** normal · **2** elegida, con las brasas encendidas · **3** cerrada, con cadena y candado que dejen ver la silueta |
| `plataforma` | 1440 × 600, recorte | La losa vista un poco desde arriba. **Las suelas se apoyan en y 136**, con 1100 px de ancho libres para los pies. La estrella y la cinta van en el canto de adelante |
| `plataforma-luz` | 4 celdas de 1440 × 600, recorte | Solo el brillo, sobre la misma plataforma: apagada, chispazo, encendida y a media luz. Se ve al elegir |
| `placas` | 1520 × 912, recorte | Tres placas, una bajo la otra, cada una en una franja de 304: nombre del elegido · botón grande, con brasa · botón grande apretado, hundido. Vacías |

**Todo sin letras.** Los nombres, el título y los botones los escribe el juego, así nunca salen con faltas.

![Medidas](referencias/encargo-8/guia.webp)

## Listo cuando

- A 640 × 360, el teléfono más chico, **se reconoce a cada luchador** y se lee su nombre: el marco no se come más de 12 px de cada lado en la casilla de 160.
- Se ve en un segundo **quién está elegido y quién está cerrado**, incluso en blanco y negro.
- El elegido se para **sobre** la plataforma, no flota ni se hunde.
- La muestra al lado de la portada y de la Alameda **parece el mismo juego**.
- La estrella y la cinta son correctas.

## Para quien lo integre

`SEL`, en `inicio.html`: la grilla pasa a tres filas de cuatro (`COLS`, `vecino` y `--cols` ya existen; sobra la clase `corre`, que centra la fila impar). `PROXIMOS` deja su franja y entra en la grilla como casilla cerrada, **sin que se pueda elegir**. `f-<id>` sale de `cara.png`, ya entregado. Lo de `pruebas/test-seleccion.py` y `test-luchadores.py` sobre dos filas cambia junto con el dibujo. El boceto se rehace con `python3 arte/maquetas/seleccion/boceto.py`.

**La Camilita sigue en pausa y no tiene casilla:** con ella serían trece. Si vuelve, hay que decidir si la grilla pasa a cinco columnas.

## Mensaje para copiar

```text
Hola. Este es el encargo nº 8 de «Zombies en el 18»: la pantalla de selección, en fierro y asfalto.

1. Sigue en tu rama arte/encargo-5 y trae lo último:
   git fetch origin && git merge origin/arte/maestro
2. Lee completo arte/ENCARGO-8.md y mira sus tres imágenes: la pantalla original, el boceto y las medidas.
3. Dibuja PRIMERO una sola imagen: arte/entregas/seleccion-2/muestra.png, de 2340 x 1080.
   Muéstramela y espera mi visto bueno. Después separas las otras seis piezas.

LO QUE MÁS ME IMPORTA:
· Tres filas de cuatro luchadores, y a la derecha el elegido de pie sobre una plataforma.
· Republicano antiguo, pero gastado: fierro fundido, asfalto partido, remaches y óxido.
· Una estrella y la cinta tricolor: azul, blanco y rojo, en ese orden desde arriba.
· Que parezca el mismo juego que la portada y la Alameda. Menos neón que la original.
· Ninguna letra dibujada: los textos los pone el juego.

No cambies los retratos ni el código.
```
