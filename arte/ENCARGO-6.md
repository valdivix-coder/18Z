# 18Z · Encargo nº 6: los que faltan, y un parque de verdad

> **Reemplazado por el [encargo nº 7](ENCARGO-7.md)** (28 dic), que lo contiene completo y corregido. Este queda solo como historia.

Para el modelo ilustrador de **Zombies en el 18**, un juego de peleas arcade chileno para celular en horizontal. Tu trabajo es dejar cada pieza lista para entrar al juego.

**Se juega en** https://18-z-pruebas.vercel.app · **Repositorio:** `valdivix-coder/18Z` · **Dueño:** Simón, en español de Chile · **Al día con** tu entrega `2e9d79a` y la B146, 27 de diciembre de 2026.

Reemplaza al [nº 5](ENCARGO-5.md). Las fases 2, 3, 5, 6 y 7 siguen con las descripciones de ese encargo, que valen igual: aquí está lo nuevo, el orden y la lista completa.

## Lo que ya entregaste y ya se juega. No lo repitas

| Entrega | Dónde quedó en el juego |
|---|---|
| Las 13:05 de día y sus brasas | Segundo canal del reportaje, con tus dos capas y las 48 brasas a 24 cuadros. Un solo cocinero, sin humo extra |
| Falsate en Semanario Paranormal | El titular en crema y verde ácido, y su línea propia cuando juegas con Falsate. **Simón dejó dos conductores: Falsate y el de rulos.** El de pelo claro no va más: no lo dibujes en ninguna pieza |
| Rayos | Verde para Falsate, morado para El Toño. La carga, el destello y el golpe también cambian: con el violeta de antes, un rayo verde salía de una carga morada |
| La franja de fuego | En los dos carriles que queman de La Vieja Lucía. La prueba mide, píxel a píxel, que el carril libre queda limpio en las tres posiciones y las dos direcciones |
| Los nombres | «Arbolito», «Lanitas» y «Rayos» |

**Y lo que encontraste en tu auditoría:** tenías razón en las dos sospechas. Las puntas del fuego nacían de golpe y cambiaban de color de una vez: ahora crecen y se apagan de a poco. Y la parrilla seguía el reloj de la música: ahora sigue el de los pasos, así que la pausa la congela y no salta al repetirse el tema. El cerco que trababa la prueba de La Mami era un error mío: la antesala del jefe volvió a quedar libre.

## La meta, en cuatro frases

1. **Que peleen doce.** Faltan cuatro luchadores, ya aprobados por Simón: La Soa Jané, El Papito, La Abuela y La Fiera.
2. **Que el reportaje inicial cuente un día que se descompone.** Las 08:12 y las 13:05 son la vara; las otras seis están detrás.
3. **Que las Ramadas sean el Parque O'Higgins**, y no una fonda cualquiera.
4. **Que cada poder se entienda sin leer su nombre** y dé risa.

![La vara](referencias/encargo-5/la-vara.webp)

**Esta es la vara.** Si tu pieza se ve peor al lado de estas, todavía no está.

## La estructura

| Fase | Qué dibujas | Piezas | Se cierra cuando |
|---|---|---|---|
| **1** | **Los cuatro luchadores que faltan, completos** | 53 | Pelean igual de bien que La Mon |
| **2** | **El reportaje inicial** | 10 | Alguien ve las ocho pantallas sin leer y cuenta qué pasó |
| **3** | **Los poderes** de los que ya pelean | 12 | En silueta negra se sabe qué lanza cada uno |
| **4** | **Las Ramadas:** lugares y carteles | 9 | Una captura sin letras ya dice «Parque O'Higgins» |
| **5** | **La Alameda:** lugares reales, caos y entradas | 15 | Una captura sin zombis dice en qué cuadra estás |
| **6** | **Los diarios** | 10 | Cada portada parece un diario distinto |
| **7** | **Interferencia y transmisiones** | 6 | Cada canal se reconoce en medio segundo |
| **8** | El siguiente nivel: gestos, impactos, entrada | 9 | Simón los ve en su teléfono y los quiere |

Son 124 piezas y nadie espera que salgan juntas.

### El orden: dos carriles a la vez

Tu plan era terminar el reportaje, seguir con los poderes y dejar el elenco al final. **Simón pidió que los cuatro luchadores queden listos ahora.** Para no perder lo que llevas, van en paralelo:

- **Carril A, el reportaje.** Una escena por aprobación, como venías: 18:40 → 20:15 → 21:03 → 21:50 → 22:30 → carta de ajuste.
- **Carril B, los luchadores.** Mientras Simón mira una escena, avanzas con La Soa Jané. Uno entero antes de abrir el siguiente.

Cuando un carril se cierre, entra la fase 3, y después la 4 a la 8 en orden. Cada pieza terminada sirve sola.

## Cómo se trabaja

1. **Sigue en tu rama, `arte/encargo-5`.** Antes de partir trae lo último: `git merge origin/arte/maestro`. No hay conflicto: tu rama ya está completa adentro. Sube solo dentro de `arte/entregas/`. **Nunca a `main`:** se publica al instante. No cambies código.
2. Mira la plantilla antes de dibujar: `arte/referencias/encargo-5/` y `arte/referencias/encargo-6/`.
3. Mide lo que entregas:

   ```bash
   python3 herramientas/encargo.py                   # qué falta
   python3 herramientas/encargo.py revisar soajane   # si calza, y qué corregir
   ```

4. **Míralo chico.** Redúcelo a 844 px de ancho, que es un teléfono. Si ahí no se entiende, no se entiende.
5. En cada muestra entrega a Simón: antes y después en una sola imagen, y una lista honesta de lo que no te convence. Tus hojas de `TELEVISION-1B.md` son el ejemplo a seguir: se integraron sin preguntar nada.

Puedes dibujar cada celda por separado y armar la hoja con código. Es lo mejor para que la cara no cambie.

### Lo que no se negocia

- **Las caras aprobadas no cambian.** Parte siempre de la lámina `propuesta.png` y, en los ocho que ya pelean, de `hoja.png`. Ningún objeto, brazo ni efecto tapa el rostro.
- **Las reglas del juego no cambian.** Daño, alcance y tiempos salen de las tablas. El dibujo se adapta a ellos.
- **Nadie real, salvo los luchadores.** Periodistas, conductores, parlamentarios y vecinos son inventados. Del presidente no se dibuja ni la sombra: el podio está vacío.
- **Sin letras en los dibujos.** Nombres, precios, canales y diarios los escribe el juego. Tampoco logos reales. Donde haga falta un cartel, déjalo en blanco.
- **Sin sangre a chorros ni heridas abiertas. Nada degradante, nada sexual,** ningún defecto físico como chiste.
- **Estilo:** ilustración arcade de los 90 en alta resolución. Contorno oscuro grueso, dos o tres tonos por zona, luz de arriba a la izquierda. Nada de foto, 3D, acuarela ni vector plano.
- **Fondo de lo recortado:** transparencia real o magenta liso #FF00FF. Nada fucsia dentro del dibujo. La Abuela lleva rosado: entrégala con transparencia real.
- **No lo dibujes:** El Boris y su arbolito, que son de Claude. Tampoco el poder de La Mami: tu búmeran tricolor es una idea para conversar con Simón. En pausa siguen La Camilita y el final del juego.

---

## Fase 1 · Los cuatro luchadores que faltan

![Los cuatro, aprobados](referencias/encargo-6/los-cuatro.webp)

Sus láminas y sus poderes ya están aprobados. **La cara, el pelo y la ropa no cambian ni un rasgo.** Tus propias notas, en `<id>/referencias.md`, dicen qué tres rasgos los hacen reconocibles.

**Orden:** 1 La Soa Jané · 2 El Papito · 3 La Abuela · 4 La Fiera.

### Todo lo que necesita uno para pelear

Trece archivos en `arte/entregas/<id>/`. El ejemplo está en `arte/entregas/lamon/`. **Si falta uno, no entra.**

Tu plan contaba nueve. Los otros cuatro son `cara`, `nota`, `gestos` y `poder-efecto`: sin ellos el marcador, la carta de Paco y las noticias quedan con un hueco.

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

**Ya se pueden jugar**, con cuerpo prestado y recortes de tus láminas: enlace de pruebas → ELEGIR NIVEL. Míralos en movimiento antes de dibujar `objeto` y `poder-efecto`: ahí se ve cuánto dura cada cosa y a qué altura va.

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

Todo lo que dice la [fase 2 del nº 5](ENCARGO-5.md) sigue igual: el guion de luz, la tabla de pantallas y las plantillas. Faltan seis escenas, en este orden:

| Escena | Cómo está hoy | Qué tiene que lograr la tuya |
|---|---|---|
| **18:40 · Congreso** | Lo pintó Claude con código. Es provisional | Conserva la idea: los que duermen con su «Z», y el que ya no respira y levanta la mano. Súmale personas de verdad |
| **20:15 · La Moneda** | El mismo ángulo que las 22:30 | En diagonal, al atardecer, con periodistas armando trípodes |
| **21:03 · Baquedano** | Mano y micrófono provisionales | Una mano que tiembla. El micrófono sigue al frente |
| **21:50 · Estudio** | Conductor provisional, con una sola cara | Tus cuatro celdas son las que dan miedo |
| **22:30 · Cadena nacional** | Podio de siempre | Es la imagen de la historia: nadie en el podio |
| **Carta de ajuste** | Siete barras de color | Primero da nostalgia. Después, la mano en el vidrio |

**Entrégala como las 13:05:** fondo y gente por separado, el movimiento en su propia hoja, y el rectángulo exacto donde va. Con eso entra el mismo día.

---

## Fase 3 · Los poderes

![Hoy](referencias/encargo-6/hoy-poderes.webp)

Los nombres quedaron cerrados con Simón. Las poses, la mecánica y los alcances son los de la [fase 6 del nº 5](ENCARGO-5.md); **esta tabla manda sobre esa.**

| Quién | Poder | Qué te toca |
|---|---|---|
| La Tía Evelyn | **Lanitas** | `poder`, `poder-efecto`, `madeja` y `enredo` |
| Tatán | **Lluvia de billetes** | `poder`, `poder-efecto` y `fajo` |
| Pedrito | **Tarot** | `poder` y `cartas` |
| La Mon | **Guitarrazo** | Solo `guitarra`: entera, trizada y en pedazos |
| El Toño y Falsate | **Rayos** | Solo `poder`, las ocho poses de cada uno. El rayo lo dibuja el código y su color ya está aprobado: no hagas efecto |
| El Boris | **Arbolito** | Nada. Lo hace Claude |
| La Mami | Por definir (hoy, «Respiro») | Nada todavía |

Uno por entrega, en ese orden.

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
| `lugar-juegos` | Rueda y montaña rusa, detenidas. Sin marcas | El carro quedó arriba, y alguien saluda |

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

**El fuego no va en la lista.** El de la calle y las parrillas lo dibuja el código, ya corregido con lo que mediste. Si al jugarlo ves algo que tu dibujo mejora, propónselo a Simón con una muestra, como hiciste con la franja.

---

## Fases 6, 7 y 8

- **Fase 6 · Los diarios:** la [fase 5 del nº 5](ENCARGO-5.md), completa.
- **Fase 7 · Interferencia y transmisiones:** la [fase 3 del nº 5](ENCARGO-5.md), menos `rasgado`, que ya está en el juego.
- **Fase 8 · El siguiente nivel:** la [fase 8 del nº 5](ENCARGO-5.md): los gestos de los que ya pelean, menos El Boris, los impactos y la entrada de La Mon.

---

## Lo que tiene que confirmar Simón

1. En el Arbolito, el letrero «NO SUBIR» y el «¡QUÉ VISTA!».
2. Los números de los cuatro poderes nuevos.
3. Los nombres de las ocho ramadas y los chistes de las pizarras.
4. Si la Universidad Católica entra con su propia cuadra.
5. Los dos zombis nuevos de la Alameda.

## Mensaje para copiar

```text
Volvemos. Todo lo que subiste a arte/encargo-5 ya está dentro del juego: las 13:05 de día con sus
brasas, Falsate en Semanario Paranormal, los Rayos verde y morado, y la franja de fuego de la Gran
Fonda. Tus dos sospechas sobre el fuego eran ciertas y quedaron corregidas. Ojo: en Semanario
Paranormal conducen solo dos, Falsate y el de rulos; el de pelo claro no va más. Los poderes de los
cuatro luchadores nuevos ya se pueden jugar en ELEGIR NIVEL, con cuerpo prestado. Juégalo antes de seguir:
https://18-z-pruebas.vercel.app/?niveles=1

Sigue en tu rama arte/encargo-5. Trae lo último con: git merge origin/arte/maestro
Lee arte/ENCARGO-6.md: reemplaza al 5 y ya descuenta todo lo que entregaste. No repitas nada de eso.

Trabaja en dos carriles a la vez:

A) EL REPORTAJE. Una escena por aprobación, como venías: 18:40, 20:15, 21:03, 21:50, 22:30 y la carta
   de ajuste. Entrega cada una igual que las 13:05: fondo, gente y movimiento por separado, con su lugar
   exacto.

B) LOS CUATRO LUCHADORES QUE FALTAN, completos y listos para pelear: La Soa Jané, El Papito, La Abuela
   y La Fiera. Avanza con ellos mientras yo reviso una escena. Sus láminas y poderes ya están aprobados:
   la cara, el pelo y la ropa no cambian ni un rasgo. Son trece archivos por cada uno, no nueve; si falta
   uno, no entra: retrato, cara, hoja, caminar, torsos, brazos, agarres, bateo-piernas, poder, objeto,
   poder-efecto, nota y gestos. La Fiera lleva además su gallina. Muéstrame primero la hoja de seis
   poses de La Soa Jané, y con eso aprobado termina el resto. Después sigues con el siguiente.

Cuando cierres un carril, siguen los poderes (Lanitas, Lluvia de billetes, Tarot, la guitarra y las
poses de Rayos), después las Ramadas y luego las fases 5 a 8.

No dibujes a El Boris ni su arbolito: eso lo hace Claude. El poder de La Mami sigue por definir.

Reglas de siempre: no cambies las caras ya aprobadas. Sin letras ni logos en los dibujos del juego.
Respeta las medidas y las zonas de cada plantilla. No cambies nada del código.
Sube solo dentro de arte/entregas/. Nunca a main.
Antes de mostrarme una pieza, pásala por: python3 herramientas/encargo.py revisar
Muéstrame todo al tamaño de un teléfono, junto a lo de hoy, y dime qué no te convence.
Repositorio: https://github.com/valdivix-coder/18Z
```

## Para quien integre (Claude, no el ilustrador)

1. `git fetch origin arte/encargo-5:refs/remotes/origin/arte/encargo-5` (**con el nombre completo:** el fetch general no la trae), revisar que solo cambie `arte/entregas/` y correr `python3 herramientas/encargo.py revisar`.
2. **Luchadores nuevos:** lista de alta en [EN-PAUSA.md](../plan/EN-PAUSA.md) y receta en [TRASPASO.md](../plan/TRASPASO.md). `cara` → `assets/f-<id>.webp` (329 × 200), `nota` → `assets/vispera/nota-<id>.webp` (793 × 496), `retrato` → `p-<id>`. La grilla pasa a 6 × 2. **Sus poderes ya están** en `game/nuevos.js` (B146): basta el `ability` en su línea de `PERSONAJES`. `objeto` y `poder-efecto` reemplazan los recortes de `arte/maquetas/nuevos/recorta.py`.
3. **El Boris es de Claude.** Hoy el bonsái y el árbol son una serie de `assets/poderes-01.webp`; si se le hace `poder`, va como el Guitarrazo (`Laminas.pose`). El asiento del zombi es `ALTO=97` en `game/poderes.js`.
4. **Ramadas:** `lugar-*` y `juegos` reemplazan a los de `arte/maquetas/ramadas/lugares.py` (tabla `LUGARES`, posiciones en `LEJOS` y `JUEGOS`, `game/ramadas.js`). Sobre los tableros en blanco, los textos se pintan con la misma función `letra`. Ojo con la memoria: la hoja 02 pesa 6,5 MB abierta.
5. **Televisión:** la receta de las 13:05 sirve para las otras escenas: `integra.py 1b` arma las capas, y la página usa `h-lento` para el fondo, `h-fija` para la gente y una hoja de cuadros para el movimiento (`.h-brasas`, en `historia.css`).
6. **Lo demás,** como dice el final del [nº 5](ENCARGO-5.md). Las provisionales de 18:40, 21:03 y 21:50 salen de `arte/maquetas/reportajes/notas.py`.
7. Medir memoria en WebKit (tope 1.000 MB), sellar, regresión completa, partidas guardadas y enlace de pruebas.
