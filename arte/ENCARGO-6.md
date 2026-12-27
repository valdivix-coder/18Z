# 18Z · Encargo nº 6: los que faltan, y un parque de verdad

Para el modelo ilustrador de **Zombies en el 18**, un juego de peleas arcade chileno para celular en horizontal. Tu trabajo es dejar cada pieza lista para entrar al juego, por fases.

**Se juega en** https://18-z-pruebas.vercel.app · **Repositorio:** `valdivix-coder/18Z`, rama `arte/maestro` · **Dueño:** Simón, en español de Chile · **Escrito el** 27 de diciembre de 2026, con la B145.

Reemplaza al [nº 5](ENCARGO-5.md). Lo que ya entregaste está dentro del juego y quedó muy bien. Las fases 2, 5, 6 y 7 siguen con las descripciones del nº 5, que valen igual: aquí está lo nuevo, el orden y la lista completa.

## La meta, en cuatro frases

1. **Que peleen doce.** Faltan cuatro luchadores, ya aprobados por Simón: La Soa Jané, El Papito, La Abuela y La Fiera.
2. **Que el reportaje inicial cuente un día que se descompone.** La 08:12 es la vara; las otras siete están detrás.
3. **Que las Ramadas sean el Parque O'Higgins**, y no una fonda cualquiera.
4. **Que cada poder se entienda sin leer su nombre** y dé risa.

![La vara](referencias/encargo-5/la-vara.webp)

**Esta es la vara.** Si tu pieza se ve peor al lado de estas, todavía no está.

## La estructura

| Fase | Qué dibujas | Piezas | Se cierra cuando |
|---|---|---|---|
| **1** | **Los cuatro luchadores que faltan, completos** | 53 | Pelean igual de bien que La Mon |
| **2** | **El reportaje inicial** | 12 | Alguien ve las ocho pantallas sin leer y cuenta qué pasó |
| **3** | **Los poderes**, con el árbol de El Boris | 19 | En silueta negra se sabe qué lanza cada uno |
| **4** | **Las Ramadas:** lugares y carteles | 9 | Una captura sin letras ya dice «Parque O'Higgins» |
| **5** | **La Alameda:** lugares reales, fuego, caos y entradas | 16 | Una captura sin zombis dice en qué cuadra estás |
| **6** | **Los diarios** | 10 | Cada portada parece un diario distinto |
| **7** | **Interferencia y transmisiones** | 6 | Cada canal se reconoce en medio segundo |
| **8** | El siguiente nivel: gestos, impactos, entrada | 10 | Simón los ve en su teléfono y los quiere |

**Son 135 piezas y nadie espera que salgan juntas.** Van en este orden. Dentro de la fase 1, de a un luchador: termina uno entero, muéstralo, y recién ahí sigue el otro. Si te cansas de caras, alterna con la fase 2. Cada pieza terminada sirve sola.

## Cómo se trabaja

1. Crea la rama `arte/encargo-6` desde `arte/maestro`. Sube solo dentro de `arte/entregas/`. **Nunca a `main`:** se publica al instante. No cambies código.
2. Mira la plantilla antes de dibujar: `arte/referencias/encargo-5/` y `arte/referencias/encargo-6/`.
3. Mide lo que entregas:

   ```bash
   python3 herramientas/encargo.py                   # qué falta
   python3 herramientas/encargo.py revisar soajane   # si calza, y qué corregir
   ```

4. **Míralo chico.** Redúcelo a 844 px de ancho, que es un teléfono. Si ahí no se entiende, no se entiende.
5. Al cerrar cada luchador o cada fase entrega a Simón: antes y después en una sola imagen, y una lista honesta de lo que no te convence.

Puedes dibujar cada celda por separado y armar la hoja con código. Es lo mejor para que la cara no cambie.

### Lo que no se negocia

- **Las caras aprobadas no cambian.** Parte siempre de la lámina `propuesta.png` y, en los ocho que ya pelean, de `hoja.png`. Ningún objeto, brazo ni efecto tapa el rostro.
- **Las reglas del juego no cambian.** Daño, alcance y tiempos salen de las tablas. El dibujo se adapta a ellos.
- **Nadie real, salvo los luchadores.** Periodistas, conductores, parlamentarios y vecinos son inventados. Del presidente no se dibuja ni la sombra: el podio está vacío.
- **Sin letras en los dibujos.** Nombres, precios, canales y diarios los escribe el juego. Tampoco logos reales. Donde haga falta un cartel, déjalo en blanco.
- **Sin sangre a chorros ni heridas abiertas. Nada degradante, nada sexual,** ningún defecto físico como chiste.
- **Estilo:** ilustración arcade de los 90 en alta resolución. Contorno oscuro grueso, dos o tres tonos por zona, luz de arriba a la izquierda. Nada de foto, 3D, acuarela ni vector plano.
- **Fondo de lo recortado:** transparencia real o magenta liso #FF00FF. Nada fucsia dentro del dibujo. La Abuela lleva rosado: entrégala con transparencia real.
- **En pausa, no lo dibujes:** La Camilita, el final del juego y las bandas de La Mami.

---

## Fase 1 · Los cuatro luchadores que faltan

![Los cuatro, aprobados](referencias/encargo-6/los-cuatro.webp)

Sus láminas y sus poderes ya están aprobados. **La cara, el pelo y la ropa no cambian ni un rasgo.** Tus propias notas, en `<id>/referencias.md`, dicen qué tres rasgos los hacen reconocibles.

**Orden:** 1 La Soa Jané · 2 El Papito · 3 La Abuela · 4 La Fiera.

### Todo lo que necesita uno para pelear

Trece archivos en `arte/entregas/<id>/`. El ejemplo completo está en `arte/entregas/lamon/`. **Si falta uno, no entra.**

| Archivo | Mide | Qué trae | Dónde se ve |
|---|---|---|---|
| `retrato` | 1024 × 1536 | Cuerpo entero en guardia | Selector y cierre |
| `cara` | 1316 × 800 | Busto recortado. [Plantilla](referencias/encargo-6/guia-cara.png) | Marcador, y cada vez que comenta |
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

### Sus poderes

Los números son la propuesta de Claude, a la par con los otros ocho. Para dibujar solo importa hasta dónde llegan.

| | La Soa Jané · «Guaguazo» | El Papito · «Pañalazo» | La Abuela · «Plumazo» | La Fiera · «Lanzamiento de gallina» |
|---|---|---|---|---|
| Qué hace | Una burbuja con una guagua muerta de la risa rebota en hasta tres zombis: 20 a cada uno | Un pañal en arco: 18 al caer, y una nube que a los dos segundos quita otros 18 | Un abanicazo suelta cinco plumas: 14 a cada zombi, y las cosquillas le cortan el ataque | La gallina picotea tres veces al primero, 12 cada vez, y vuelve |
| Hasta dónde | 300 hacia adelante | Cae a 220; la nube mide 90 a cada lado | 260 hacia adelante, en abanico | 300 hacia adelante |
| El chiste | **La burbuja golpea, la guagua se ríe.** Nunca le pasa nada | Hasta los muertos se tapan la nariz | El zombi se ríe sin querer | La gallina se sacude y vuelve muy digna |

### Las ocho poses

Mismas reglas de siempre: mira a la **derecha**, mide 440 px de pie, pisa en y = 600, centrado en x = 384. **La 4 es la que pega.** Lo que lleva en las manos se dibuja con el cuerpo.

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

### Los objetos

| `objeto` | 1 a 4 · vuelo | 5 · toca | 6 a 8 · después |
|---|---|---|---|
| La Soa Jané | La burbuja gira; la guagua, con su manta amarilla, ríe distinto en cada una | La burbuja se aplasta contra el golpe. La guagua ni se entera | Revienta en gotas · la guagua queda sentada, aplaudiendo · se va gateando |
| El Papito | El pañal girando, cerrado, con una estela verde y dos moscas | Se abre: «plaf» | La nube verde crece · llena · se deshace |
| La Abuela | Una pluma rosada girando | Cosquilla: se dobla contra el zombi | Tres plumitas que caen planeando |
| La Fiera | La gallina aletea hacia la derecha, cuatro cuadros | Patas adelante, en pleno golpe | Picotazo · aletea de vuelta, dos cuadros mirando a la izquierda |

**Una más, solo de La Fiera:** `fiera/gallina`, 2048 × 512, cuatro celdas, pisa en y = 490. Espera a su lado (dos cuadros), cacarea con el pico al cielo, y se esconde detrás de sus piernas.

**Lo que los hace únicos.** El Papito esquiva silbando. La esquiva de La Abuela es su corrida, con los brazos hacia atrás: ponla en el cuadro 3 de `caminar`. La Soa Jané se ríe con toda la cabeza hacia atrás. La gallina nunca se asusta: se ofende.

**Listo cuando:** puesto entre La Mon y Tatán, al tamaño del teléfono, nadie dice cuál es el nuevo.

---

## Fase 2 · El reportaje inicial

![Hoy](referencias/encargo-6/hoy-reportaje.webp)

Todo lo que dice la [fase 2 del nº 5](ENCARGO-5.md) sigue igual: el guion de luz, la tabla de pantallas y las plantillas. **Qué cambió desde entonces:**

- **18:40, 21:03 y 21:50 ya no son figuras planas:** el Congreso, la mano con el micrófono y el conductor los pintó Claude con código. Son provisionales. **Lo que funciona es la idea** —los que duermen con su «Z», el que ya no respira y levanta la mano, el micrófono al frente—. Te toca superarlos.
- El conductor de las 21:50 hoy tiene una sola cara. Tus cuatro celdas son las que dan miedo.
- 13:05 sigue siendo de noche cuando dice mediodía. **Es la primera que hay que arreglar.**

---

## Fase 3 · Los poderes

La [fase 6 del nº 5](ENCARGO-5.md) sigue igual para todos, menos para El Boris. Simón lo cambió: **ya no lanza churrascos, lanza arbolitos.**

![Hoy](referencias/encargo-6/hoy-arbol-y-fuego.webp)

### El Boris · «Arbolazo»

**La referencia es su árbol de campaña:** el ciprés de Punta Arenas al que se subía de niño y que después apareció en su pin. Se hizo tan famoso que [le pusieron un letrero para que nadie se suba](https://redgol.cl/tendencias/No-subir-el-letrero-que-instalaran-en-el-emblematico-arbol-de-la-campana-de-Gabriel-Boric--20220310-0036.html). Busca al menos cinco fotos ([parte por aquí](https://www.meganoticias.cl/nacional/370467-gabriel-boric-icono-arbol-cipres-pin-cambio-de-mando-2022-11-03-2022.html)): el tronco se bifurca bajo, la copa va en pisos y el viento la peinó hacia un lado. **No es un pino de Navidad ni un árbol de dibujo animado.**

**Cómo se cuenta.** Saca un bonsái en su macetero azul, lo sopesa y lo lanza. Vuela, el macetero revienta en el primer zombi y el árbol **crece de golpe con el zombi arriba**. Se queda mirando: «¡QUÉ VISTA!». Abajo, el letrero que le pusieron de verdad. Pega 60 al primero, hasta 300 de distancia.

| Archivo en `elboris/` | Mide | Qué es |
|---|---|---|
| `poder` | 3072 × 1280 | **1** bonsái en la palma, lo mira con cariño · **2** le corta una ramita con tijera chica · **3** brazo bien atrás, pierna arriba · **4** suelta · **5** el cuerpo sigue de largo · **6** se ajusta los lentes y mira hacia arriba · **7** orgulloso, manos en la cintura · **8** guardia |
| `bonsai` | 2048 × 1024 | Ocho celdas de 512: una vuelta completa en el aire. Se tiene que notar que es **el mismo árbol, en chico** |
| `arbol` | 3072 × 2560 | Seis celdas de 1024 × 1280. [Plantilla](referencias/encargo-6/guia-arbol.png). **1** brota entre los cascos del macetero · **2** a medio crecer · **3** entero, la capa de **atrás** · **4** solo la rama que va por **delante** del zombi, para que quede metido en la copa · **5** el letrero en su palo, en blanco · **6** se seca y pierde la hoja |
| `poder-efecto` | 4096 × 1280 | Estela de hojitas, estallido de loza azul y tierra, y ramitas que caen meciéndose |

La 3 y la 4 calzan una sobre otra: el zombi va entre las dos, parado en y = 812.

---

## Fase 4 · Las Ramadas

![Hoy](referencias/encargo-6/hoy-ramadas.webp)

**Lo que ya funciona, con dibujo de código:** cuatro lugares del parque, uno por tramo; los juegos mecánicos detenidos; ocho ramadas con nombre, pizarras de precios, un baño ocupado desde el 17 y avisos en la reja. La etapa sigue **cerrada al público**: se abre cuando se vea como tiene que verse.

**Primero buscas, después dibujas.** Cinco fotos por lugar, de noche si puedes, con los enlaces en `ramadas/referencias.md`. Confirmado por la prensa: la arena y La Cúpula tienen las dos forma de cúpula ([En Cancha](https://www.encancha.cl/tiempox/musica/2025/06/13/donde-queda-el-teatro-la-cupula-y-como-llegar-en-metro/)). **La Elipse y El Pueblito los dibujó Claude sin fotos: míralos y corrígelos.**

Cinco piezas recortadas de **2000 × 1000** en `ramadas/`, apoyadas en y = 980. [Plantilla](referencias/encargo-6/guia-lugar.png). Van detrás de las ramadas: se ven por arriba de los techos y por una franja al centro. Lo que los hace únicos va ahí.

| Archivo | Qué es | El detalle que lo cuenta |
|---|---|---|
| `lugar-arena` | El recinto techado grande, a la salida del Metro. Sin su nombre comercial | Pantalla gigante encendida **en blanco**: el juego escribe «Función suspendida» |
| `lugar-elipse` | La explanada de la Parada Militar: tribuna, mástiles y banderas | Vacía, con las sillas dadas vuelta. Un lienzo en blanco a medio soltar |
| `lugar-cupula` | El teatro La Cúpula, con circo adentro | Luces prendidas y una sombra de payaso en la puerta |
| `lugar-pueblito` | El Pueblito: casas de campo, corredor y tejas | Todas las puertas cerradas menos una |
| `juegos` | Rueda y montaña rusa, detenidas. Sin marcas | El carro quedó arriba, y alguien saluda |

| Archivo | Celdas | Qué es |
|---|---|---|
| `tableros` | 2 × 4 de 1536 × 256 | Los ocho nombres de ramada, **en blanco**: cada tablero con su propia madera, color, clavos y adornos. Los textos: La Réplica, Doña Mordida, El Último Trago, Don Cometa, Anticuchos El Vegano, Trompos y Emboques, Chicha en Cacho y La Choripanera |
| `pizarras` | 4 × 2 de 512 | Tres pizarras de caballete, un papel pegado, el letrero municipal con cuatro flechas, el baño químico (con rasguños por dentro), un cartel caído y un pizarrón roto. Todo en blanco |
| `vendedores` | 4 × 2 de 512 | Cuatro vendedores vivos, agachados detrás del mostrador: asoman los ojos y las manos. Dos cuadros cada uno: espía y se esconde. Uno sigue ofreciendo, en voz baja |
| `ambiente` | 4 × 2 de 512 | Lo que hace un 18: volantín enredado, trompo, emboque, vasos de terremoto a medio tomar, guirnalda caída, anticucho mordido, chupalla y una pelota de trapo |

**Listo cuando:** tapando los letreros, un santiaguino dice «eso es el Parque O'Higgins».

---

## Fase 5 · La Alameda

Todo lo de la [fase 4 del nº 5](ENCARGO-5.md) que falta sigue igual: `lugar-chile`, `lugar-uc`, `a-lo-lejos`, `detalles`, `estatua-cosas`, las dos entradas, los cinco `caos`, `vecinos`, `humo-y-papeles` y `zombis/alameda-ideas`. Los tamaños los da `python3 herramientas/encargo.py`.

**Se suma el fuego** · `efectos/fuego`, 3072 × 1536, 6 × 3 celdas de 512, pisa en y = 490. [Plantilla](referencias/encargo-6/guia-fuego.png). Es el mismo para toda la calle, las parrillas de las Ramadas y los carriles de La Vieja Lucía. Hoy lo dibuja el código, y el movimiento ya gusta: las lenguas crecen, se inclinan y sueltan puntas.

- Fila 1 chico, fila 2 mediano, fila 3 grande. **Seis cuadros que se repiten sin que se note el corte:** el 6 lleva al 1.
- Rojo afuera, naranjo, amarillo al centro. Contorno oscuro solo por arriba: abajo se funde con lo que quema.
- El tamaño de la luz casi no cambia entre cuadros. Un fuego que parpadea cansa los ojos.

---

## Fases 6, 7 y 8

- **Fase 6 · Los diarios:** la [fase 5 del nº 5](ENCARGO-5.md), completa.
- **Fase 7 · Interferencia y transmisiones:** la [fase 3 del nº 5](ENCARGO-5.md), menos `rasgado`, que ya está en el juego.
- **Fase 8 · El siguiente nivel:** la [fase 8 del nº 5](ENCARGO-5.md): los gestos de los ocho que ya pelean, los impactos y la entrada de La Mon.

---

## Lo que tiene que confirmar Simón

1. El nombre «Arbolazo», el letrero «NO SUBIR» y el «¡QUÉ VISTA!».
2. Los números de los cuatro poderes nuevos.
3. Los nombres de las ocho ramadas y los chistes de las pizarras.
4. Si la Universidad Católica entra con su propia cuadra.
5. Los dos zombis nuevos de la Alameda.

## Mensaje para copiar

```text
Volvemos. Lo que entregaste ya está dentro del juego y quedó muy bien: la estatua, la alcantarilla,
el Guitarrazo, la interferencia, las 08:12 y el caso de la lechuga. Juégalo antes de seguir:
https://18-z-pruebas.vercel.app

Crea la rama arte/encargo-6 desde lo último de arte/maestro y lee arte/ENCARGO-6.md. Reemplaza al 5.
Sigue por aquí, en este orden:

A) FASE 1, los cuatro luchadores que faltan, completos y listos para pelear: La Soa Jané, El Papito,
   La Abuela y La Fiera. Sus láminas y sus poderes ya están aprobados: la cara, el pelo y la ropa no
   cambian ni un rasgo. Son trece archivos por cada uno, y si falta uno no entra: retrato, cara, hoja,
   caminar, torsos, brazos, agarres, bateo-piernas, poder, objeto, poder-efecto, nota y gestos. La Fiera
   lleva además su gallina. Empieza por La Soa Jané. Muéstrame primero su hoja de seis poses, y con eso
   aprobado termina el resto. Después sigues con el siguiente.

B) FASE 2, el reportaje inicial. Parte por las 13:05, que hoy se ve de noche.

C) FASE 3, los poderes. Ojo: El Boris ya no lanza churrascos. Lanza un bonsái del árbol de su campaña,
   el ciprés de Punta Arenas, que crece de golpe con el zombi arriba. Busca fotos del árbol de verdad.

D) FASE 4, las Ramadas: que se reconozca el Parque O'Higgins. Busca fotos de cada lugar antes de dibujar.

Después, las fases 5 a 8, en orden.

Reglas de siempre: no cambies las caras ya aprobadas. Sin letras ni logos en los dibujos del juego.
Respeta las medidas y las zonas de cada plantilla. No cambies nada del código.
Sube a arte/encargo-6, solo dentro de arte/entregas/. Nunca a main.
Antes de mostrarme una pieza, pásala por: python3 herramientas/encargo.py revisar
Muéstrame todo al tamaño de un teléfono, junto a lo de hoy, y dime qué no te convence.
Repositorio: https://github.com/valdivix-coder/18Z
```

## Para quien integre (Claude, no el ilustrador)

1. `git fetch origin arte/encargo-6`, revisar que solo cambie `arte/entregas/` y correr `python3 herramientas/encargo.py revisar`.
2. **Luchadores nuevos:** lista de alta en [EN-PAUSA.md](../plan/EN-PAUSA.md) y receta en [TRASPASO.md](../plan/TRASPASO.md). `cara` → `assets/f-<id>.webp` (329 × 200), `nota` → `assets/vispera/nota-<id>.webp` (793 × 496), `retrato` → `p-<id>`. La grilla pasa a 6 × 2. Cada poder suma su regla en `powers`, su dibujo en `game/poderes.js` y su caso en `test-poderes` y `test-lanzados`.
3. **El Boris:** `bonsai` y `arbol` reemplazan esas series de `assets/poderes-01.webp`; `poder` va como el Guitarrazo (`Laminas.pose`). El asiento del zombi es `ALTO=97` en `game/poderes.js`: si el dibujo lo mueve, se mueve el número y no el dibujo.
4. **Ramadas:** `lugar-*` y `juegos` reemplazan a los de `arte/maquetas/ramadas/lugares.py` (tabla `LUGARES`, posiciones en `LEJOS` y `JUEGOS`, `game/ramadas.js`). Sobre los tableros en blanco, los textos se pintan con la misma función `letra`. Ojo con la memoria: la hoja 02 pesa 6,5 MB abierta.
5. **Fuego:** una serie por tamaño dentro de `Fuego.llama` (`game/fuego.js`), con el mismo reloj; `test-ritmo` vigila que no salte y `test-entradas` que no parpadee.
6. **Lo demás,** como dice el final del [nº 5](ENCARGO-5.md). Las provisionales de 18:40, 21:03 y 21:50 salen de `arte/maquetas/reportajes/notas.py`.
7. Medir memoria en WebKit (tope 1.000 MB), sellar, regresión completa, partidas guardadas y enlace de pruebas.
