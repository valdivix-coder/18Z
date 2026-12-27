# 18Z · Encargo maestro: arte, movimiento y objetos

> **Desde el 26 de diciembre el encargo vigente es el [nº 6](ENCARGO-6.md) (antes el [nº 5](ENCARGO-5.md)):** noticieros, interferencia, diarios y poderes. Este queda para sus reglas y para los lotes 1 a 4.

Para el modelo que toma la dirección de arte de **Zombies en el 18**. Puedes ver fotos y videos, dibujar y cambiar el código. El anterior programaba, pero solo consiguió abrir **una** foto de referencia; lo demás lo hizo con descripciones escritas. Por eso hay cosas que funcionan y todavía no se ven bien. Tu trabajo es que se vean bien.

**El juego:** https://18-z.vercel.app · **Repositorio:** `valdivix-coder/18Z` · **Dueño:** Simón, en español.

## Qué tiene que quedar resuelto

1. Que los siete luchadores **tomen y usen** cada objeto como lo haría una persona.
2. Que cada lugar tenga **sus propios zombis**: huaso, china y curado en la Gran Fonda, flaites en las ramadas, escolares y señoras con bolsas en el Metro, y un rapero zombi como jefe final del Metro.
3. Que cada **objeto** parezca del mismo juego que los personajes.
4. Que la **Gran Fonda y las ramadas** estén a la altura de la Alameda, y que el Metro nuevo quede terminado.
5. Que las **noticias, la intro y el final** cuenten la historia con imágenes propias.

Hazlo en ese orden. Parte con **dos muestras**: Tatán tomando las armas y el huaso completo. Con las dos aprobadas por Simón, sigue un lote a la vez. Cada lote sirve por sí solo, aunque el siguiente no llegue.

## Dónde está el juego hoy (B115)

| Parte | Estado |
|---|---|
| Metro | Rehecho por Codex en B102 a B114: viaje, combinación a pie, señalética y sonido. Faltan detalles, en el lote 4 |
| Botón de agarre | Resuelto en B113: ya no tapa al rival. No lo toques |
| Noticias | Titulares cortos y cintillo legible desde B111. Faltan los dibujos |
| Zombis por lugar | El código está listo desde B111. **Todavía no hay ningún dibujo nuevo** |
| Manos y armas | Sin cambios desde B110. Sigue siendo lo primero |
| Gran Fonda y ramadas | Pintadas en B132 con [el taller del parque](maquetas/ramadas/) |
| Jefe del Metro y final | Programados (C08 en B123, E06 en B127). El final usa arte existente: falta el definitivo |

Varios modelos trabajan aquí. **Antes de cada sesión** trae lo último de `main` a tu rama y lee el primer párrafo de `plan/TRASPASO.md`. Si alguien avanzó, manda lo que esté en `main` y no esta tabla.

## Tu primera hora

1. Juega diez minutos en un teléfono o en ventana horizontal. Anota lo que te moleste antes de leer lo que me molestó a mí.
2. Lee `AGENTS.md`, los ocho primeros párrafos de `plan/TRASPASO.md`, `plan/vispera/PLAN.md` y [ENCARGO-ZOMBIS.md](ENCARGO-ZOMBIS.md).
3. Mira el estado real con la lupa. Retrata el juego en marcha, cuadro a cuadro:

   ```bash
   python3 herramientas/mirar.py objeto letrero          # los siete, 14 momentos
   python3 herramientas/mirar.py escenario ramadas,fonda  # también metro, combinacion, linea2, alameda
   python3 herramientas/mirar.py noticias
   python3 herramientas/mirar.py zombis                  # los que ya integraste
   ```

4. Escribe `arte/entregas/diagnostico.md`, de una página: qué viste, qué cambiarías de este encargo y por qué. **Muéstraselo a Simón antes de seguir.** Si tu ojo contradice algo de aquí, manda tu ojo, salvo en las reglas de la sección siguiente.

## Lo que no se negocia

- **El parecido.** Las caras aprobadas no cambian. El rostro no se tapa nunca con un arma, un brazo ni un efecto.
- **Las reglas del juego.** Daño, alcance, tiempos, vidas y guardados quedan como están. Si crees que uno debe cambiar, propónselo a Simón.
- **La historia.** El Parque O'Higgins se nombra una sola vez antes del papel. Ningún texto nombra a una persona real. Los medios van con su nombre, sin su logo, y rotulados «ficticia de 18Z».
- **Derechos.** Las fotos sirven para mirar y medir. No se calcan ni se suben, salvo las de licencia libre, con autor y enlace en `fuentes.md`.
- **Las pruebas no se aflojan.** Si una falla, o tu cambio está mal o la prueba mide algo que ya no corresponde. En el segundo caso, explícalo en el commit.

---

## Lote 1 · Cómo toman las cosas

![Los siete golpeando](referencias/estado-b110/golpe-siete.webp)
![Los siete con los equipos](referencias/estado-b110/equipo-siete.webp)

**Qué está bien:** las manos caen sobre las empuñaduras, no se cambian, los antebrazos no se cruzan y el golpe sigue el orden cadera, tronco, manos y punta. Eso lo miden 255 comprobaciones.

**Qué está mal, y ninguna prueba lo ve:**

| Problema | Causa |
|---|---|
| Todas las manos son el mismo puño de boxeo. Ninguna **envuelve** lo que toma | Está recortado del dibujo del puñetazo |
| El brazo derecho y el izquierdo son la misma imagen | Lo mismo |
| Al golpear, el torso sigue de frente y solo se angosta | No existe un torso girado |
| Los hombros se ven inflados o con un borde duro | El brazo gira sobre un hombro que no fue dibujado para eso |
| En el cuarto cuadro del golpe con el letrero, el codo de adelante se levanta demasiado. Mira a La Mami y a Tatán | El codo lo elige una fórmula, no un ojo |
| Al golpear, los pies no se mueven. Un bateador da un paso y gira el talón de atrás | No hay piernas de bateo |
| La bazuca va cruzada al pecho, no **al hombro** | Al hombro tapaba la cara |
| En la patada, el arma queda en una posición forzada | Usa los brazos del dibujo de la patada |

### Paso A · Mira y mide

Busca **video** además de fotos: el movimiento no se entiende en una imagen. Para cada fila junta al menos cinco referencias desde un ángulo parecido al del juego: el pecho hacia la cámara y el rival a la derecha.

| Objeto | Qué buscar | Qué mirar |
|---|---|---|
| Bate | `right-handed batter swing slow motion open side`, `baseball batting stance front view` | Distancia de las manos al hombro, ángulo del bate en guardia, cuándo el codo de atrás se pega al cuerpo, giro del talón |
| Letrero | `sledgehammer swing slow motion`, `person carrying street sign pole` | Pesa mucho más que un bate: la mano de arriba se corre hacia la base al bajar |
| Semáforo | Lo mismo, más `heavy axe swing` | Más lento, el cuerpo entero acompaña, cuesta volver a la guardia |
| Bastón | `police baton strike training` | Una sola mano, codo suelto, la otra protege |
| Manguera | `firefighter hose stance side view`, `nozzle firefighter hip grip` | Dónde va cada mano, cuánto se inclina, cómo cae la manguera |
| Mochila | `backpack sprayer farmer side view`, `mochila fumigadora espalda` | Altura, correas, separación de la espalda, balanceo al caminar |
| Parrilla | `person pushing cart one hand`, `tossing food underhand` | La muñeca en la manilla, el arco del brazo al lanzar |
| Bazuca | `rocket launcher shoulder stance side view` | Dónde apoya, qué hace cada mano, el retroceso |

Elige **ocho cuadros** del mejor video de bateo y mide en cada uno el ángulo de los dos codos, del bate y del tronco, y la altura de las manos. Haz lo mismo con el juego y ponlos lado a lado en `arte/entregas/movimiento/comparacion.png`. **Está bien cuando ninguno difiere más de 15°** o hay una razón de juego escrita al lado.

### Paso B · Corrige el movimiento

No hace falta esperar los dibujos nuevos. Todo está en `game/cuerpos.js`:

| Qué | Dónde |
|---|---|
| Posturas de cada arma: `guardia`, `carga`, `toca`, `sale` | `LARGAS`. `g` es dónde van las manos respecto del pecho; `d`, hacia dónde apunta el arma |
| El plano del golpe y su perspectiva | `TAU`, `BAJA`, `TOCA`, `plano()` |
| Los tiempos de cadera, tronco, manos y punta | `golpe()` |
| Terremoto, parrilla y bazuca | `equipo()` |
| Hacia dónde se abre el codo, cuánto gira la muñeca | `dobla()`, con `lado`, `corto` y `GIRO` |
| Cómo se arma y en qué orden se dibuja | `armado()` en `demo.js` |

Un luchador mide 177 unidades y el origen está entre sus pies. Un paso es 1/60 de segundo. El daño cae en el paso `wind` de cada arma: **ahí la punta tiene que estar tocando.**

### Paso C · Dibuja las piezas

Manos, torsos, brazos y mochila están especificados en [ENCARGO-3.md](ENCARGO-3.md). Agrega una hoja más, `arte/entregas/<id>/bateo-piernas.png`: de la cintura a los pies, 3072 × 1024, tres celdas (guardia, paso adelante, talón de atrás girado). Empieza con **Tatán completo, puesto en el juego y aprobado por Simón**. Después los otros seis.

**Listo cuando:** en `mirar.py objeto letrero`, una persona que no conoce el juego dice «están bateando» y no encuentra una mano rara. Lo mismo con «está apagando un incendio» en el terremoto.

---

## Lote 2 · Los zombis y los jefes

**Lo más pedido por Simón y lo más fácil de poner en el juego:** el código ya está listo y cada dibujo entra con un comando. Todo está en **[ENCARGO-ZOMBIS.md](ENCARGO-ZOMBIS.md)**: los ocho zombis, dónde sale cada uno, la hoja con su guía y el jefe del Metro.

| Lugar | Zombis propios | Jefe |
|---|---|---|
| Alameda | Oficinista y obrero, los de hoy | Paco Zombie, en el [encargo nº 2](ENCARGO-2.md) |
| Metro | Escolar hombre, escolar mujer, señora con bolsas | **MC Zombie**, el rapero y su parlante |
| Ramadas | Flaite hombre, flaite mujer | No tiene |
| Gran Fonda | **Huaso y china, que no salen de ahí**, y el curado con garrafa | El Emperador y La Vieja Lucía |

Además:

- **El Emperador y La Vieja Lucía** (`game/jefes.js`) se arman recoloreando dibujos existentes. Necesitan hoja propia. Lee sus fases antes de dibujar: aviso, ataque, expuesto y furia tienen que verse distintas.
- **Falsate** ya tiene hoja y marcha en `arte/entregas/falzate`. Falta definir su poder con Simón e integrarlo. La receta está en `herramientas/hoja.py` y `herramientas/sumar-personaje.py`.

**Listo cuando** una captura de la pelea, sin el fondo, dice en qué lugar estás.

---

## Lote 3 · Los objetos

Hoy se dibujan con formas simples en código. Junto a los luchadores se notan más planos. Lee primero `game/armas.js` y `dibujaArma`, `dibujaObjeto` y `dibujaBotin` en `game/stages.js`.

Dibuja a **4 píxeles por unidad**, fondo transparente, contorno oscuro y luz de arriba a la izquierda. Entrega en `arte/entregas/objetos/<nombre>.png`.

| Objeto | Mide (unidades) | Cómo tiene que verse |
|---|---|---|
| Letrero | Poste 160, placa 82 × 34 | Placa azul de calle de Santiago, con flecha y numeración. Busca la foto de la esquina real. Abajo, el pedazo de vereda arrancada. El texto lo escribe el juego |
| Semáforo | 190 de largo, cabezal 40 × 90 | Tres luces con visera, placa de contraste, cables cortados. Las luces van en capas separadas: se apagan |
| Bate | 90 × 18 | Madera usada, cinta en el mango, una mancha verde |
| Bastón | 80 × 8 | Retráctil, tres tramos |
| Mochila terremoto | 46 × 64 | Ver el encargo nº 3. El líquido lo dibuja el juego |
| Pitón y manguera | 59 × 40 | Piezas de bomberos. La manguera es un tramo que se repite |
| Parrilla | 74 × 80 | Tambor cortado, ruedas, manilla, brasas en otra capa |
| Delantal | 60 × 80 | Cuatro formas: quieto, caminando, golpeando, pateando. El texto lo escribe el juego |
| Bazuca | 112 × 24 | Tubo de cobre hechizo, con dos empuñaduras |
| Empanada, choripán, vaso | 34 × 20, 36 × 16, 34 × 60 | **También son los iconos del marcador y del piso.** Se reconocen a 12 px de alto. Sin nada que no sea comida |
| Escudo de Paco | El que ya usa el juego | Entero, trizado y roto |
| Cajas, bolsas, televisor, botiquín, corazón, pan, billetes | Los que hay | Entero, dañado y roto |

**Efectos:** chorro, charco, disparo, estallido de la empanada, estela del golpe, impacto y chispas. Dibújalos como tiras de cuadros (6 a 10), en `arte/entregas/efectos/`. La estela actual es una franja pálida: necesita fuerza y color del arma.

**Listo cuando** pones un objeto al lado de un luchador y no se nota que los hicieron por separado.

---

## Lote 4 · Los escenarios

![La Alameda, la vara](referencias/estado-b114/alameda.webp)

**La Alameda es la vara.** El Metro ya se rehízo (B102 a B114) y dio un salto. Ahora lo más débil del juego es el final: las ramadas y la Gran Fonda. Por eso el orden es este.

### Hecho en B132: la Gran Fonda y las ramadas

**Esta parte ya no se pide.** Queda como referencia de lo que faltaba. Un encargo alternativo está en [ENCARGO-FONDOS.md](ENCARGO-FONDOS.md).

![Ramadas y Gran Fonda](referencias/estado-b114/ramadas-fonda.webp)

| Escenario | Archivo | Qué se ve hoy | Qué tiene que ser |
|---|---|---|---|
| La Gran Fonda, 5 sectores | `game/fonda.js` | Una pared café vacía. Tres sectores son casi iguales. La bandera no tiene estrella. La banda es una silueta | Una fonda enorme por dentro: aserrín, banderines, barra, pista, mesas a medio comer, escenario con la banda y la grieta que se abre |
| Ramadas, 4 sectores | `game/ramadas.js` | Cerro plano, toldos sueltos con un punto por vendedor, la misma rueda | Parque O'Higgins de noche: guirnaldas, humo de parrillas, ramadas con techo de totora, volantines enredados, gente que dejó todo a medias |

### Después, terminar el Metro

**Hecho en B134, ya no se pide:** los nueve andenes ([lámina](maquetas/metro/nueve-andenes.webp)), con sus rastros del 17 de septiembre y gente de fondo. La combinación de Los Héroes se pintó en B136 ([lámina](maquetas/metro/combinacion.webp)). Lo de abajo es la referencia de lo que faltaba.

![Línea 1](referencias/estado-b114/linea1.webp)
![Combinación](referencias/estado-b114/combinacion.webp)
![Línea 2](referencias/estado-b114/linea2.webp)

**Ya está hecho, no lo rehagas:** el vagón, las puertas, el túnel en marcha, la subida a pie en Los Héroes, los letreros de línea y el sonido real del tren. Lee [plan/metro/README.md](../plan/metro/README.md) antes de tocarlo.

**Lo que falta:**

| Dónde | Qué falta |
|---|---|
| Línea 1 | **Las seis estaciones son la misma imagen con otro nombre:** misma maleta, mismos afiches, mismo vidrio trizado. Cada una necesita un detalle propio que se reconozca sin leer. Busca fotos de cada andén |
| Línea 2 | Usa el mismo vagón que la Línea 1, y Toesca y Parque O'Higgins se ven iguales |
| Todo | Está limpio y vacío, como un día cualquiera. Faltan rastros del 17 de septiembre: volantines, cotillón, bolsas, una puerta forzada, manos en el vidrio |
| Todo | Son dibujos planos detrás de personajes con mucha textura. Se nota que los hicieron por separado |
| Escalera | El mural de la pared parece una pila de libros, y los peldaños de adelante son rayas |
| Combinación | El marcador tapa los letreros «Los Héroes», «Combinación» y el plano de la red. Tienen que ir más abajo |

**Lo que no se puede romper en el Metro:**

- Las tres puertas van en x = 150, 480 y 810: por ahí suben los zombis.
- El vagón se dibuja **una vez** y se reutiliza, detenido y en marcha (`lamina` en `game/metro.js`). Si agregas algo que cambia, súmalo a su `clave` o quedará congelado. `test-metro` y `test-auditoria` lo vigilan.
- Las imágenes salen de `assets/`. Pedir algo a otro dominio está bloqueado en `vercel.json`.
- La escalera sube 216 unidades y se puede devolver. No cambies esa cuenta.
- El sonido exige mantener el crédito de `assets/metro-credito.txt`.
- El tramo a oscuras entre Toesca y Parque O'Higgins es la entrada del jefe: ver [ENCARGO-ZOMBIS.md](ENCARGO-ZOMBIS.md).

### Cómo entregar un escenario

**Busca fotos de los lugares reales** y toma de ahí la arquitectura, los colores y la luz. Mira cómo están hechos `alameda-centro.webp` y sus hermanos, y entrega en capas: cielo, fondo lejano, fondo cercano, piso y primer plano. El piso jugable va de y = 381 a 467 en un lienzo de 960 × 540, y ahí no puede haber nada que confunda. Los botones tapan la parte baja de los dos costados y el marcador, los primeros 90 de arriba.

Entrega cada capa al doble de ese tamaño en `arte/entregas/escenarios/<nombre>/`. Una capa ancha se parte en tramos de 1254 px o menos: los teléfonos no cargan imágenes gigantes. Suma como máximo 1,5 MB por escenario ya comprimido.

**Listo cuando** una captura de cada sector, sin rótulos, dice dónde estás.

---

## Lote 5 · Las noticias, la intro y el final

![Noticias](referencias/estado-b110/noticias.webp)
![Menús e intro](referencias/estado-b110/menus.webp)

Los dibujos que faltan están en [ENCARGO-2.md](ENCARGO-2.md): fondos, conductor, periodista, manos con el papel y Paco Zombie. Hazlos. Esto es lo que además hay que arreglar en el **diseño** (`game/historia.js` y `historia.css`):

| Pantalla | Problema |
|---|---|
| Todas | Los dos mismos zombis, a la misma escala, en siete escenas. Parece un error, no una epidemia. Usa los del lote 2 |
| 08:12 Turno AM | La primera línea del chat sale cortada por arriba. El kiosco celeste no tiene nada que ver con la luz de una mañana |
| 13:05 T13 | Dice mediodía y es de noche, con incendios. Rompe la idea central: el día se descompone de a poco |
| 18:40 Congreso | Cabezas de monigote. Es el mejor chiste de la historia y la escena peor dibujada |
| 20:15 y 22:30 | La misma Moneda. El podio, que es la imagen de la historia, no tiene impacto |
| 21:50 T13 Noche | El conductor es el zombi de la calle recortado detrás de una mesa |
| Señal perdida | Cumple. Podría dar miedo |

**Los titulares ya se acortaron** (B111), por pedido de Simón: «muy largo y pierde la gracia». La vara es *«El Congreso vota: ¿catástrofe o feriado?»*. Si escribes o cambias uno:

- Una sola idea, hasta **8 palabras y 44 letras**. Se lee de un vistazo.
- La bajada remata, no explica: hasta 9 palabras.
- Cada chiste del cintillo, hasta 50 letras.
- Prueba quitando palabras. Si sigue dando risa, sobraban.

`test-historia` mide esos límites.

Mira noticieros chilenos de verdad: jerarquía de textos, posición del reloj, ritmo del cintillo, cómo entra un «último minuto». Copia la **lógica**, no los logos. Cada canal tiene que distinguirse en medio segundo.

**Las siete portadas y el papel con sangre:** revisa la diagramación de cada diario contra su versión real. El papel tiene que parecer papel mojado y escrito con apuro.

**La intro** (`assets/apertura-60.mp4`) es buena. Revisa que el paso de la intro al primer noticiero no se sienta como otro juego: comparte color, grano o sonido. Cualquier video nuevo pesa menos de 3 MB y tiene su cuadro fijo de respaldo.

**El final ya se juega** (E06, B127) con fondos que ya existían y un texto sin confirmar. **En pausa desde el 25 de diciembre: no dibujarlo todavía.** Propón a Simón tres finales de una frase, de humor chileno, que cierren lo que empezó el podio vacío. Con el que elija, haz cinco pantallas en guion gráfico antes de dibujar la definitiva.

**Listo cuando** alguien ve las ocho pantallas sin leer y cuenta en orden qué pasó ese día.

---

## Cómo se trabaja

**Dónde.** Trabaja en una rama nueva, `arte/maestro`, creada desde `main`: ahí van los dibujos originales, en `arte/entregas/`, y los cambios al juego. Las ramas `arte/hojas` y `arte/alameda` guardan entregas anteriores: no sigas en ellas. **No empujes a `main`: publica en producción al instante.** Cuando un lote esté listo y Simón lo apruebe, se fusiona.

**Integrar un dibujo** (los zombis tienen su propio comando, `zombi.py integrar`):

1. Redúcelo y guárdalo como WebP en `assets/` con un **nombre nuevo**. El servidor guarda cada archivo siete días: si repites el nombre, la gente ve el viejo.
2. Haz que el código lo use. Si no carga, tiene que quedar el dibujo actual, nunca un hueco.
3. `python3 herramientas/sellar.py` sube la versión. Si al traer `main` chocan los números de versión, quédate con el mayor y sella de nuevo.
4. `python3 herramientas/mirar.py …` y **mira la imagen**.
5. `cd pruebas && python3 correr-todo.py`. Todo en verde, sin saltar ninguna.
6. Un párrafo en `plan/TRASPASO.md`: qué cambiaste, qué descubriste, qué no quedó bien.

**Orden dentro de cada lote.** Primero una pieza terminada y puesta en el juego. Simón la ve en su teléfono. Después, las demás. No dibujes treinta piezas antes de probar la primera.

**Qué entregar a Simón en cada lote:** antes y después en una sola imagen, el enlace para probarlo, y una lista honesta de lo que todavía no te convence.

## Mensaje para copiar

```text
Tomas la dirección de arte de «Zombies en el 18» (18Z), un juego de peleas arcade chileno para celular.
Repositorio: https://github.com/valdivix-coder/18Z (rama main). Se juega en https://18-z.vercel.app

El juego va en la versión B115. Trae lo último de main antes de empezar.

Lee completos arte/ENCARGO-MAESTRO.md y arte/ENCARGO-ZOMBIS.md, y sigue ese orden. Tu ventaja es que
puedes ver fotos y videos: úsalos. Mide contra referencias reales, no inventes de memoria.

Lo que más me importa:
1. Que los personajes tomen y usen las cosas como una persona de verdad.
2. Zombis propios de cada lugar. Gran Fonda: huaso, china (bailarina de cueca) y un curado con su garrafa
   en la mano. Ramadas: flaites, hombre y mujer. Metro: escolares de enseñanza media con uniforme, hombre y
   mujer, y señoras con bolsas. Se turnan entre lugares, pero huaso y china SOLO salen en la Gran Fonda.
3. El jefe final del Metro: un rapero zombi con su parlante, que se convirtió en el tren mientras torturaba
   a los pasajeros con sus rimas.
4. La Gran Fonda y las ramadas, que hoy son lo más débil, al nivel de la Alameda. El Metro ya se rehízo
   (B102 a B114): no lo empieces de nuevo, termínalo. Hoy sus seis estaciones de Línea 1 son iguales.
5. Objetos, noticias y final, con la calidad de los personajes. Titulares cortos: una idea, máximo 8 palabras.

El juego ya sabe dónde sale cada zombi: revisa e integra cada dibujo con herramientas/zombi.py.

Empieza por «Tu primera hora» y muéstrame tu diagnóstico de una página antes de cambiar nada.
Después haz dos piezas de muestra: Tatán tomando las armas (lote 1) y el huaso completo (lote 2).
Espera mi aprobación para seguir con los demás.

Trabaja en una rama nueva, arte/maestro, creada desde main. No empujes a main. No cambies daño, alcance, tiempos ni guardados.
No aflojes ninguna prueba. No uses caras ni nombres de personas reales, ni logos o marcas.
Sé honesto con lo que no quede bien.
```
