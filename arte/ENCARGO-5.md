# 18Z · Encargo nº 5: el siguiente nivel

> **Reemplazado el 27 de diciembre por el [encargo nº 6](ENCARGO-6.md)**, que manda sobre el orden, la lista de piezas, los cuatro luchadores nuevos y los nombres de los poderes. El Boris ya no lanza churrascos: su arte lo hace Claude. Las 13:05 ya están en el juego. Este queda para las descripciones de sus fases 2, 3, 4, 5, 6 y 8.

Para el modelo ilustrador de **Zombies en el 18**, un juego de peleas arcade chileno para celular en horizontal. Tu trabajo es llevar el arte al siguiente nivel, por fases, y dejar cada fase lista para entrar al juego.

**Se juega en** https://18-z.vercel.app · **Repositorio:** `valdivix-coder/18Z`, rama `arte/maestro` · **Dueño:** Simón, en español de Chile · **Cuarta versión:** 27 de diciembre de 2026. La fase 1 está entregada y dentro del juego, en el enlace de pruebas. Siguen la 2 y la 7.

Este encargo reemplaza al [nº 4](ENCARGO-4.md), y manda sobre los puntos 3, 4 y 5 del [nº 2](ENCARGO-2.md) y el lote 5 del [maestro](ENCARGO-MAESTRO.md). El resto de sus reglas sigue igual.

## La meta, en cuatro frases

1. **Que entren cuatro luchadores nuevos** que un chileno reconozca al primer vistazo.
2. **Que el reportaje inicial cuente un día que se descompone.** Hoy sus ocho pantallas parecen la misma noche.
3. **Que la Alameda sea la Alameda**, hecha un caos: que un santiaguino diga en qué cuadra está. Lo de hoy es provisional y se nota.
4. **Que cada poder se entienda sin leer su nombre** y dé risa. Hoy los ocho luchadores hacen el mismo gesto: estirar una palma.

![La vara](referencias/encargo-5/la-vara.webp)

**Esta es la vara:** el quiosco, las manos con el papel y las hojas de los luchadores. Si tu pieza se ve peor al lado de estas, todavía no está.

## La estructura

| Fase | Qué dibujas | Piezas | Se cierra cuando | Mientras tanto, Claude |
|---|---|---|---|---|
| **1 · entregada** | **Primeras versiones:** los cuatro luchadores nuevos y cinco muestras | 11 | Simón aprueba cada una, o dice qué cambiar | Las cinco muestras y el caso de la lechuga ya se juegan (B143) |
| **2** | **El reportaje inicial** | 14 | Alguien ve las ocho pantallas sin leer y cuenta qué pasó | Integra lo aprobado |
| **3** | **Interferencia y transmisiones** | 7 | El cambio de canal da gusto y cada canal se reconoce en medio segundo | Integra el reportaje |
| **4** | **La Alameda:** la estatua, los lugares reales, el caos y las entradas | 17 | Una captura sin zombis ya dice en qué cuadra estás y que algo terrible pasó | Integra la interferencia |
| **5** | **Los diarios** | 10 | Cada portada parece un diario distinto | Integra la Alameda |
| **6** | **Los poderes** | 20 | En silueta negra se sabe qué lanza cada uno | Programa los poderes nuevos |
| **7** | **Los cuatro luchadores, completos** | 36 | Pelean igual de bien que La Mon | Los suma al juego, de a uno |
| **8** | El siguiente nivel: gestos, impactos y entradas de poder | 10 | Simón los ve en su teléfono y los quiere | Integra y mide |

**La fase 1 va primero, siempre.** Con ella aprobada, las fases 2 a 6 van en orden. La 7 puede empezar apenas Simón apruebe a un luchador: no hay que esperar a los cuatro. Termina una pieza, muéstrala y sigue. Cada fase sirve sola, aunque la siguiente no llegue.

## Cómo se trabaja

1. Crea la rama `arte/encargo-5` desde `arte/maestro`. Sube solo dentro de `arte/entregas/`. **Nunca a `main`:** se publica al instante.
2. Mira la plantilla de la pieza en `arte/referencias/encargo-5/` antes de dibujar.
3. Mide lo que entregas:

   ```bash
   python3 herramientas/encargo.py                  # qué falta
   python3 herramientas/encargo.py revisar papito   # si calza, y qué corregir
   ```

4. **Míralo chico.** Redúcelo a 844 px de ancho, que es un teléfono. Si ahí no se entiende, no se entiende.
5. Al cerrar cada fase entrega a Simón: antes y después en una sola imagen, y una lista honesta de lo que no te convence.

Puedes dibujar cada celda por separado y armar la hoja con código. Es lo mejor para que la cara no cambie.

### Lo que no se negocia

- **Las caras aprobadas no cambian.** Parte siempre de `arte/entregas/<id>/hoja.png` y `assets/p-<id>.webp`. La de Pedrito es `arte/referencias/ejemplo-hoja-pedrito.png`. Ningún objeto, brazo ni efecto tapa el rostro.
- **Las reglas del juego no cambian.** Daño, alcance y tiempos quedan como están. El dibujo se adapta a los números de las tablas.
- **Nadie real, salvo los luchadores.** Periodistas, conductores, parlamentarios y vecinos son inventados. Del presidente no se dibuja ni la sombra: el podio está vacío.
- **Sin letras en los dibujos.** Titulares, precios, canales y diarios los escribe el juego. Tampoco logos reales. Donde haga falta un cartel, déjalo en blanco.
- **Sin sangre a chorros ni heridas abiertas.** El tono es de humor: verde, despeinado y torpe.
- **Estilo:** ilustración arcade de los 90 en alta resolución. Contorno oscuro grueso, dos o tres tonos por zona, luz de arriba a la izquierda. Nada de foto, 3D, acuarela ni vector plano.
- **Fondo de lo recortado:** transparencia real o magenta liso #FF00FF. Nada fucsia dentro del dibujo.
- **En pausa, no lo dibujes:** el final del juego, las bandas de La Mami y La Camilita ([EN-PAUSA](../plan/EN-PAUSA.md)).

---

## Fase 1 · Primeras versiones · ENTREGADA

**Estado al 27 de diciembre.** Once de once. Las cinco muestras, el [caso de la lechuga](entregas/ENCARGO-5-ANEXO-V17.md) y la pista del V-17 están dentro del juego. De los cuatro luchadores hay lámina y poder aprobados; para que peleen faltan las hojas de la fase 7. Falta que Simón mire el Guitarrazo en su teléfono. Lo que sigue queda como referencia.

### Los cuatro luchadores nuevos

Son caricaturas de personas públicas chilenas. **Primero buscas, después dibujas, y no sigues hasta que Simón apruebe.**

| Orden | Carpeta | Nombre en el juego | Persona | Poder que pidió Simón |
|---|---|---|---|---|
| 1 | `soajane` | **La Soa Jané** | Jeannette Jara | Por definir: ver abajo |
| 2 | `papito` | **El Papito** | Franco Parisi | Pañales sucios |
| 3 | `abuela` | **La Abuela** | Pamela Jiles | Plumas rosadas |
| 4 | `fiera` | **La Fiera** | Pamela Díaz | Una gallina blanca que cacarea |

El nombre real sirve solo para buscar. No se escribe en ningún dibujo.

**Paso 1 · Busca.** Al menos **ocho fotos por persona, de 2025 y 2026**: de frente, tres cuartos, perfil y cuerpo entero, y dos videos para ver cómo se mueve. Anota en `<id>/referencias.md` cada enlace y qué sacaste de él: forma de la cara, cejas, nariz, boca, pelo, contextura, ropa que repite y el gesto que la delata. Las fotos se miran, no se calcan ni se suben.

**Paso 2 · Elige tres rasgos.** Los que un chileno reconocería en silueta. Exagera esos tres y deja el resto tranquilo. Eso es una caricatura; exagerar todo es una máscara.

**Paso 3 · Dibuja la lámina.** `<id>/propuesta.png`, 3072 × 2048, una por persona:

- A la izquierda, **cuerpo entero en guardia**, mirando a la derecha, con el estilo de la hoja de La Mon.
- Al centro, **el busto grande**, donde se juzga el parecido.
- A la derecha, dos gestos de cara, **su poder en acción** y los colores de su ropa.
- Abajo, chico, **al lado de La Mon y en silueta negra**, al tamaño del teléfono.

Aquí sí puedes escribir notas en el dibujo: es una lámina de trabajo.

**De dónde partir.** Lo de la segunda columna sale de resúmenes de prensa: ábrelos y compruébalos. Lo de la tercera no está confirmado, y lo decide lo que veas en las fotos.

| | Lo que dice la prensa | Confírmalo con fotos |
|---|---|---|
| **La Soa Jané** | Creció en la población El Cortijo, en Conchalí, y tiene fama de cercana y gozadora ([Ex-Ante](https://www.ex-ante.cl/politica/perfil-la-intensa-vida-politica-de-jeannete-jara-pc-que-la-convirtio-en-la-candidata-presidencial-oficialista/)). Pelo sin tinturas y fácil de peinar ([Radio Agricultura](https://www.radioagricultura.cl/entretencion/nelson-el-colombiano-revela-el-radical-cambio-de-look-que-transformo-a-jeannette-jara_20250812/)). Baila cumbia ([El Desconcierto](https://eldesconcierto.cl/2025/06/19/jeanntte-jara-se-esta-apropiando-del-estilo-de-michelle-bachelet-le-esta-sacando-lustre-al-maximo/amp)) y cueca ([El Ciudadano](https://www.elciudadano.com/?p=1128879)) | Largo y color del pelo, lentes, aros, chaqueta que repite, contextura |
| **El Papito** | Economista, tres campañas presidenciales. Prometió el «tuning» más grande de Chile alrededor de La Moneda ([Emol](https://www.emol.com/noticias/Nacional/2025/11/30/1184533/franco-parisi-campana-tuneo-autos.html)): **ahí hay un chiste para su ropa o su entrada** | Pelo, barba, forma de la cara, si usa corbata |
| **La Abuela** | Periodista y diputada. Se hizo famosa su ropa con plumas ([El Dínamo](https://www.eldinamo.cl/pais/2018/03/11/asi-respondio-la-diputada-pamela-jiles-a-reportera-que-le-pregunto-por-su-vestuario-con-plumas/)) y su corrida con capa y los brazos hacia atrás ([RT](https://actualidad.rt.com/actualidad/360135-video-politica-chilena-bailar-naruto-celebrar-pensiones)): **ese es su paso** | Color y corte de pelo, lentes, qué usa en 2026 |
| **La Fiera** | Animadora. En la gala de Viña 2026 llevaba melena corta negro azabache y vestido lila con corsé ([Canal 13](https://www.13.cl/ar13/noticias/pamela-diaz-sorprendio-a-todos-con-jugado-look-en-la-gala-de-vina-2026), [24 Horas](https://www.24horas.cl/festival-de-vina-del-mar/y-el-senador-asi-aparecio-pamela-diaz-en-la-gala-de-vina-2026-)) | Largo actual del pelo, joyas, si el animal print le calza |

**El tono.** Con cariño y con filo, como los ocho que ya están. Nada degradante, nada sexual, ningún defecto físico como chiste. Sin logos de partidos ni de canales.

**El poder de La Soa Jané.** Dibuja las tres ideas en chico en su lámina, y Simón elige:

- **«¡A bailar!»** Prende un parlante, saca el pañuelo y los zombis de alrededor no pueden dejar de bailar.
- **«Hora de salida»** Toca el timbre: los zombis marcan tarjeta y se quedan quietos, esperando la micro.
- **«Olla común»** Lanza cucharones de porotos con riendas.

### Las cinco muestras

Fijan el nivel de todo lo demás. Son la primera pieza de cada fase:

| Muestra | Archivos | Detalle en |
|---|---|---|
| El primer reportaje, 08:12 | `noticias/0812-fondo` y `0812-gente` | Fase 2 |
| Un cambio de canal | `interferencia/rasgado` | Fase 3 |
| **La estatua viviente** | `alameda/estatua` | Fase 4 |
| Un zombi que sale de la alcantarilla | `alameda/entra-alcantarilla` | Fase 4 |
| La Mon con su guitarra | `lamon/poder` y `lamon/poder-efecto` | Fase 6 |

---

## Fase 2 · El reportaje inicial

> **Al día (27 dic):** las 08:12 y las 13:05 ya están entregadas y dentro del juego. Las capturas de abajo son de antes.

![Hoy](referencias/encargo-5/hoy-noticieros.webp)

**Qué está mal hoy**

| Pantalla | Problema |
|---|---|
| Todas | El mismo oficinista zombi en siete de ocho. **No hay ni una persona viva:** nadie informa, nadie mira, nadie se equivoca. Por eso no emociona |
| 08:12 | Un kiosco celeste chillón, sin luz de mañana |
| 13:05 | Dice mediodía y es de noche, con incendios. Rompe la historia |
| 18:40 | Cabezas de maniquí. Es el mejor chiste y la peor imagen |
| 20:15 y 22:30 | La misma Moneda, el mismo ángulo |
| 21:03 | La mano y el micrófono son una figura plana |
| 21:50 | El conductor es el zombi de la calle detrás de una caja roja |
| Señal perdida | Siete barras de color. No da miedo ni risa |

### El guion de luz

Es lo más importante de esta fase. Cada pantalla es más oscura que la anterior, y puestas en fila tienen que verse como un degradado.

| Hora | Luz | Colores que mandan | Cómo está la ciudad |
|---|---|---|---|
| 08:12 | Sol bajo por la izquierda, sombras largas | Celeste pálido `#BFE3F2`, crema `#FFF1D0` | Normal. Un detalle verde |
| 13:05 | Sol a plomo, humo de parrilla | Amarillo `#FFD873`, pasto `#7FA650`, cielo `#7CC4EC` | De fiesta. Algo anda raro atrás |
| 18:40 | Lámparas de sala, sin ventanas | Madera `#9A6A3C`, alfombra `#6E2B2B` | Adentro nadie se entera |
| 20:15 | Atardecer violeta | Naranjo `#FF8A4C`, violeta `#6B4AA0` | Primer humo a lo lejos |
| 21:03 | Noche, foco de cámara de frente | Azul `#1B2550`, foco `#FFF6DC`, fuego `#FF6A2B` | Ya se cayó todo |
| 21:50 | Set con la mitad de las luces muertas | Rojo `#8E1626`, negro | Encierro |
| 22:30 | Casi negro, un solo foco | Azul noche `#0B1230`, un haz blanco | Nadie |

### Las pantallas

Cada una trae un **fondo** y una capa de **gente** recortada, del mismo tamaño, 3200 × 1350, y calzada encima. Entre las dos camina uno de los zombis del juego. La capa de gente se mueve apenas: que no dependa de tocar un borde del fondo.

![Plantilla](referencias/encargo-5/guia-noticia.png)

**Lo importante va a la derecha.** El titular tapa siempre la mitad izquierda de abajo. Las horas 20:15 y 22:30 usan [esta otra plantilla](referencias/encargo-5/guia-cadena.png), y la de 08:12, [esta](referencias/encargo-5/guia-0812.png), porque se ve dentro de una ventana.

| Archivo en `noticias/` | El fondo | La gente y el chiste |
|---|---|---|
| `0812-` | Un kiosco de la Alameda que abre. Vereda recién regada, micro al fondo, cordillera nevada | Una fila de oficinistas con la vista en el celular. **Uno está verde y el de atrás le ofrece su café** |
| `1305-` | Fondas a medio armar, parrillas humeando, banderines, pasto. **Es de día** | Una notera entrevista a un fondero de brazos cruzados y delantal manchado. **Detrás, el que da vuelta los anticuchos ya es zombi**, y nadie lo mira |
| `1840-` | Un hemiciclo de verdad: escaños curvos, madera, lámparas, galerías. Tranquilo arriba al centro, entre x 1250 y 1950 y hasta y = 460: ahí va el tablero | Parlamentarios inventados: uno duerme, otra juega en el celular, otro pide la palabra. **Dos muerden al vecino, que sigue leyendo** |
| `2015-` | La Moneda en diagonal, desde la plaza. No de frente | Periodistas armando trípodes. **Un camarógrafo zombi filma el piso, muy concentrado** |
| `2103-fondo` | Plaza Baquedano de noche, encuadre torcido de cámara en mano, humo, bengalas | No lleva capa de gente |
| `2103-mano` | 1320 × 1240, recortada | Mano y antebrazo de quien informa, desde abajo a la izquierda. **Tiembla:** nudillos blancos, manga rota. Micrófono con cubo liso |
| `2150-fondo` | Set de noticias con focos caídos, un cable colgando, papeles en el suelo. Centro despejado | No lleva capa de gente |
| `2150-conductor` | 2 × 2 celdas de 1720 × 1320. Busto de frente, terno impecable, piel verde | **1** sonrisa de noticiero · **2** se le tuerce · **3** se queda mirándote · **4** la misma sonrisa, demasiado cerca |
| `2230-fondo` | El podio con tres micrófonos, dos banderas y alfombra roja. La Moneda atrás, apagándose. Un vaso de agua a medio tomar. **Nadie.** Cielo quieto entre y 270 y 450: ahí va un texto | Es la imagen de la historia. También sale en los televisores |
| `carta-de-ajuste` | Una carta de ajuste propia, chilena y antigua, en vez de las barras. Centro despejado entre x 1000 y 2200, y 360 y 590 | **La primera mirada es nostalgia. La segunda, una mano marcada en el vidrio, por dentro** |

**Listo cuando:** tapando los textos con la mano, cada pantalla dice qué hora es y qué anda mal.

---

## Fase 3 · Interferencia y transmisiones

![Hoy, el cambio de canal](referencias/encargo-5/hoy-cambio-de-canal.webp)

**La interferencia ya se ve** (B143), con tu `rasgado`. Lo demás es provisional: la nieve y el apagón están hechos con código. Las imágenes de arriba son de antes.

### El cambio de canal

Dura **0,42 segundos** y se ve muchas veces: tiene que dar gusto, no cansar.

| Tiempo | Qué se ve | Pieza |
|---|---|---|
| 0,00 a 0,06 | La imagen anterior se aplasta en una línea de luz | `apagon`, 1 a 3 |
| 0,06 a 0,26 | Nieve, y bandas que se corren y se tiñen | `ruido` y `rasgado` |
| 0,26 a 0,42 | La nueva se abre desde la línea, con un fantasma de la otra | `apagon`, 4 a 6 |

**Y se echa a perder con el día.** Los primeros cambios son limpios; los últimos cuestan. La señal es un personaje más: también se está convirtiendo.

| Archivo en `interferencia/` | Qué es |
|---|---|
| `ruido` | Cuatro texturas de nieve en grises, de 1024 × 576, que se repiten sin que se note el corte. Grano de televisor viejo, no de foto |
| `rasgado` | Ocho celdas de 1600 × 675, recortadas: solo las bandas, con el rojo y el azul corridos. **1 y 2** limpias, para 08:12 a 18:40 · **3 a 5** sucias, hasta 21:03 · **6 a 8** rotas, la señal se dobla y gotea |
| `apagon` | Seis celdas de 1600 × 675, recortadas. **1 a 3** la imagen se aplasta hasta un punto · **4 a 6** se vuelve a abrir. Dibuja la luz y los bordes negros, no la imagen |
| `escondidos` | Tres escenas de 1600 × 675 que aparecen **un solo cuadro** en los tres últimos cambios. **1** una mano contra el vidrio · **2** la silla del conductor, vacía y girando · **3** la silueta de unos músicos con acordeón. Quien los vea dudará de haberlos visto. Sin nada que diga dónde están |
| `cristal` | 3200 × 1350, en grises sobre negro. Curva del vidrio, polvo, un reflejo de ventana. Va encima de todas las transmisiones, muy suave. Negro es «no se ve nada» |

**Cuida los ojos de quien juega:** ningún cuadro es blanco completo, y no hay más de tres destellos por segundo.

### Las transmisiones

![Hoy, la vitrina](referencias/encargo-5/hoy-vitrina.webp)

- **`transmisiones/vitrina`** · 3200 × 1350, con la pantalla calada según [la plantilla](referencias/encargo-5/guia-vitrina.png). La vitrina de una multitienda saqueada a medias: televisores de verdad a los lados, vidrio trizado, etiquetas amarillas **en blanco**, un maniquí caído. Hoy son rectángulos.
- **`transmisiones/maquetas`** · 2 × 3 celdas de 1920 × 900. El diseño de la gráfica en pantalla de cada canal: titular, reloj, «en vivo», cintillo y su entrada animada, explicada con flechas. Orden: Turno AM, T13, MEGA, 24 HORAS, SHV y Cadena Nacional. **Aquí sí puedes escribir los textos actuales**, porque es una guía: Claude la reconstruye con letra viva.

Mira noticieros chilenos y copia su **lógica**: jerarquía, ritmo, cómo entra un «último minuto». No sus logos. Cada canal necesita un color, una forma y un movimiento propios:

| Canal | Carácter |
|---|---|
| Turno AM | Streaming matinal: redondo, colorido, demasiado contento |
| T13 | Clásico y seguro, rojo y blanco. De noche se le caen las piezas |
| MEGA | Naranjo, enorme, todo es urgente |
| 24 HORAS | Institucional, azul, ordenado hasta el absurdo |
| SHV | Magenta y nervioso, cámara en mano |
| Cadena Nacional | Sobrio, inmóvil. Da más miedo que los otros |

---

## Fase 4 · La Alameda: la estatua, los lugares reales, el caos y las entradas

![La Alameda, hoy](referencias/encargo-5/hoy-alameda.webp)

**Lo que dijo Simón:** estaba muy fácil y muy tranquila, los zombis aparecían de golpe, las estaciones de Metro quedaban demasiado juntas y faltaban lugares reales. Y pidió una estatua viviente.

**Lo que ya funciona, con dibujo provisional:** la dificultad, las entradas, el caos, la estatua y una calle más larga, con la Casa Central de la Universidad de Chile y la iglesia de San Francisco. Está hecho con recortes de arte viejo y formas dibujadas por código. **Tú haces que se vea de verdad.**

![La calle entera](referencias/encargo-5/guia-calle.webp)

Los números son la posición en la calle. En el teléfono se ven 960 de esas unidades a la vez.

### La estatua viviente · `alameda/estatua`, 3200 × 2048

**Quién es.** Una persona que se gana la vida en la vereda, pintada entera de verde cobre y disfrazada de la Estatua de la Libertad. **No es un monumento: es alguien con mucha paciencia.** Eso se tiene que notar en los detalles: zapatillas que asoman bajo la túnica de sábana, corona de cartón, la antorcha hecha con un cucurucho de papel, pintura saltada en los codos, ojos muy vivos en una cara inmóvil. Es una persona inventada.

**Qué hace.** No se mueve. Si quien juega le deja un billete en el tarro, saluda durante seis segundos, y todos los zombis dejan de pelear para mirarla. Después vuelve a su pose y ellos vuelven a atacar. Nunca la tocan: para ellos no existe hasta que se mueve.

Diez celdas de 640 × 1024, de frente. Los pies pisan y = 960 y el cuerpo va centrado en x = 320. La persona mide 640 px hasta la frente; la corona y la antorcha suben más. Deja 12 px libres en cada borde.

| Celda | Qué se ve |
|---|---|
| 1 · Quieta | Antorcha arriba, tablilla bajo el brazo. **Es lo que se ve casi siempre:** tiene que engañar por un segundo |
| 2 · Pestañea | La misma, con los ojos cerrados. Solo cambian los ojos |
| 3 · Mira | El cuerpo no se mueve. Los ojos bajan al tarro |
| 4 y 5 · Venia | Se inclina de a poco, muy digna, sin soltar la antorcha |
| 6 a 9 · Saluda | La mano libre va y viene a tirones, como un robot. Una sonrisa mínima. Se ve en este orden: 6, 7, 8, 9 |
| 10 · Se arregla | Se endereza la corona, mira a los lados y vuelve a la pose |

**Muéstrale primero a Simón la 1 y la 7,** puestas en la calle y al lado de La Mon. Con eso aprobado, sigue con las otras.

`alameda/estatua-cosas`, 2048 × 512, cuatro celdas: el cajón donde se para, forrado en tela verde con cinta · el tarro vacío, con una moneda pegada · el tarro con billetes asomados · el billete solo. Usa el mismo billete inventado de Tatán (fase 6).

**Referencias:** busca al menos seis fotos de estatuas humanas, ojalá del centro de Santiago. Parte por [este reportaje](https://www.latercera.com/paula/aqui-trabajo-danilo-parraguez-estatua-humana-plaza-armas/) sobre una de la Plaza de Armas. Sirve para el oficio, el cajón y el tarro. No copies a nadie.

### Los lugares reales

**Primero buscas, después dibujas.** Cinco fotos por lugar: de frente, en ángulo y de noche. Anota los enlaces en `alameda/referencias.md`. Lo de abajo es un punto de partida: compruébalo.

Los dos primeros son fondos enteros de **2508 × 826**, con el mismo cielo de atardecer, la misma cordillera y la misma altura de vereda que `assets/alameda-centro.webp`. Se ponen al lado de los de hoy y no se tiene que notar cuál es nuevo. El último tercio de abajo queda detrás de los que pelean: ahí, poco detalle.

| Archivo en `alameda/` | Qué es | Lo que tiene que estar |
|---|---|---|
| `lugar-chile` | **Casa Central de la Universidad de Chile e iglesia de San Francisco.** Reemplaza a la provisional | Fachada larga y simétrica con pilastras, frontón y reloj; al frente, **Andrés Bello sentado, en bronce** ([ficha](https://en.wikipedia.org/wiki/Casa_Central_de_la_Universidad_de_Chile), [Monumentos](https://www.monumentos.gob.cl/monumentos/monumentos-historicos/edificio-de-la-casa-central-de-la-universidad-de-chile)). A la derecha, San Francisco con su torre de reloj ([ficha](https://en.wikipedia.org/wiki/Iglesia_de_San_Francisco,_Santiago_de_Chile)). Los colores de hoy los inventó Claude: **mira los de verdad**. Entre x 1300 y 1900, pared tranquila y más oscura: ahí van el letrero del Metro y la estatua viviente, que es verde |
| `lugar-uc` | **Casa Central de la Universidad Católica.** Su estación ya está en la calle, sin su edificio | Edificio neoclásico de 1917 ([UC](https://www.uc.cl/universidad/nuestros-campus/casa-central)) con **el Cristo arriba, al centro** ([UC](https://www.uc.cl/universidad/simbolos-identitarios/)). De noche se ilumina |
| `a-lo-lejos` | 3072 × 1024, recortada: tres celdas de 1024 para asomar detrás de los edificios | **1** la Torre Entel, que tiene forma de antorcha ([The Clinic](https://www.theclinic.cl/2025/05/27/torre-entel-nueva-pantalla-caracteristicas/)) y ahora lleva un anillo de pantalla, apagado · **2** el cerro San Cristóbal con la Virgen · **3** la torre más alta del oriente, con humo |
| `detalles` | 2048 × 1024, recortada: 4 × 2 celdas de 512, apoyadas en y = 490 | Lo que hace que una vereda sea de Santiago: carrito de mote con huesillo · **puesto de flores**, por la pérgola que estuvo frente a San Francisco ([Memoria Chilena](https://www.memoriachilena.gob.cl/602/w3-article-96748.html)) · sillón de lustrabotas · paradero de micro · farol antiguo doble · escaño con palomas que no se inmutan · quiosco cerrado con candado · carro de sopaipillas, humeando solo |

Los nombres de edificios y calles los escribe el juego. Escudos y letreros, en blanco.

**Los edificios que ya estaban no se tocan:** La Moneda, la galería, la Biblioteca, el Santa Lucía, el quiosco, el GAM, la plaza y el Metro. Si crees que uno se quedó atrás al lado de los nuevos, dilo y muéstralo, sin rehacerlo.

### Las entradas · `alameda/entra-…`, 2048 × 1280

Ocho celdas de 512 × 640: arriba **el oficinista**, abajo **el obrero**, cuatro cuadros cada uno. Miran a la **izquierda**, igual que `assets/zombi-01.webp`, y en el último cuadro quedan en su pose de caminar, de 440 px de alto y con los pies en y = 600.

| Archivo | Cómo entra | Cuadros |
|---|---|---|
| `entra-alcantarilla` | Desde abajo | Tapa que tiembla · mano y brazo · medio cuerpo · de pie. La tapa va dibujada con él |
| `entra-ventana` | Desde el techo o la ventana de una micro. Hoy salta del techo en Santa Lucía | Manos en el borde · medio cuerpo afuera · cae de rodillas · de pie. Vidrios que vuelan, sin el marco |
| `entra-suelo` | Estaba tirado entre la basura y parecía un muerto cualquiera | Tendido · abre los ojos · se apoya en un codo · de pie |

El primer cuadro es un **aviso**: quien juega tiene que verlo y pensar «ese viene por mí».

### El caos · `alameda/caos-…`, 2400 × 900, recortadas

Cinco piezas grandes, una por tramo. Se apoyan en y = 880, sobre la vereda del fondo. Nada puede bajar de ahí: es donde se pelea. Cada una con su propia luz, porque es lo que más desordena una calle. **Entre x 2330 y 2550 no va nada:** es el lugar de la estatua.

| Archivo | Dónde | Qué pasó ahí |
|---|---|---|
| `caos-1-moneda` | Frente a La Moneda, x 400 a 1000 | Una micro cruzada, con las puertas abiertas y las luces intermitentes. Rejas en el suelo |
| `caos-2-centro` | Paseo Ahumada, x 1000 a 1700. **No tapa los televisores de la galería** | Barricada de sillas, carros y un semáforo caído. Una vitrina saqueada **de puros volantines** |
| `caos-3-cerro` | Santa Lucía, x 4450 a 5150 | Dos autos chocados, humo y una bocina pegada. Maletas abiertas |
| `caos-4-plaza` | Plaza Baquedano, x 6700 a 7900 | Fogatas en tambores, carpas de una fonda volcada, parrilla todavía encendida |
| `caos-5-metro` | A los lados de la boca del Metro, nunca encima. Desde x 8200 | Vallas, cinta de peligro, un carro policial vacío con la baliza girando |

| Archivo | Celdas | Qué es |
|---|---|---|
| `alameda/vecinos` | 4 × 2 de 512 | Dos personas vivas que corren hacia la izquierda, cuatro cuadros cada una: una señora con un televisor, y un joven con un carrito de sopaipillas. Cruzan por el fondo |
| `alameda/humo-y-papeles` | 6 × 2 de 512 | Arriba, humo que sube y se deshace. Abajo, papeles y volantines rotos que arrastra el viento |
| `zombis/alameda-ideas` | 1536 × 1024 | Tres ideas de zombis típicos de la Alameda, para que Simón elija dos. Las mías: el repartidor con mochila cuadrada, la señora de las sopaipillas, el que reparte volantes. La hoja se hace después, con [estas reglas](ENCARGO-ZOMBIS.md) |

**Listo cuando:** en una captura sin zombis ni letreros, un santiaguino dice qué cuadra es, y que hay que correr.

---

## Fase 5 · Los diarios

![Hoy](referencias/encargo-5/hoy-diarios.webp)

**Qué está bien:** los titulares, la diagramación, los colores de cada diario y el quiosco. No se tocan.

**Qué está mal:** las fotos son recortes de la pelea pegados sobre un fondo, los mismos tres zombis en todas. Y el papel es un color liso: no parece papel.

Cada diario necesita **su propia técnica**. Es lo que los hará distintos de verdad.

| Archivo en `diarios/` | Mide | Técnica | Qué se ve |
|---|---|---|---|
| `mercurio` | 1176 × 484 | Grabado a pluma, blanco y negro, muy serio | La Moneda y dos ministros zombis que se dan la mano. **Una mano se quedó en la otra** |
| `tercera` | 3440 × 916 | Foto de prensa a color, dramática. La mitad izquierda, oscura y vacía: ahí va el titular | Plaza Baquedano: vecinos con ollas y escobas de un lado, zombis del otro. Todos esperan que alguien decida |
| `cuarta` | 1032 × 740 | Recorte chillón con trama de puntos, fondo de rayos rosados | El finao sentado en su cajón, feliz, con una empanada en cada mano. La viuda le sirve el pebre. Abajo a la derecha va un rótulo |
| `segunda` | 1428 × 1388 | Foto de tarde, verdosa, algo corrida | La Alameda desde arriba, llena de zombis, **todos con el pie derecho adelante**. Los últimos 260 px, tranquilos |
| `siglo` | 3440 × 872 | Linóleo de afiche: rojo, negro y crema | Zombis en marcha, puños arriba. **Uno levanta el brazo del compañero**, suelto. Van a la derecha: la izquierda es del titular |
| `planb` | 1000 × 1000, recortado | Revista juvenil, línea limpia y colores planos con vida | La señora zombi sentada en el asiento reservado, bolsas en la falda. Un escolar vivo, de pie, le sostiene el asiento sin mirarla |
| `yahora` | 904 × 1228 | Portada de revista de corazón, luz de estudio | Una zombi producida mira el celular: la dejaron en visto. Arriba a la izquierda va un rótulo |
| `zelm` | 1244 × 1584 | Portada de cómic usado, tinta gruesa, trama, esquinas gastadas | La Moneda de noche rodeada de zombis. Título y rótulo los pone el juego: deja libre el cuarto de arriba. **Es un homenaje: no mires ni copies la portada original** |
| `papel-diario` | 3440 × 1664, grises | Fibra, tinta que traspasa, un doblez al medio, borde gastado | Se funde sobre seis portadas. Casi blanco, para no apagar la letra |
| `papel-revista` | 3440 × 1664, grises | Papel satinado: brillo suave, doblez, una esquina levantada | Para Plan B y ¿Y ahora? |

**Listo cuando:** sin titulares, alguien dice cuál es el diario serio, cuál el popular y cuál el de los partidos.

---

## Fase 6 · Los poderes

> **Al día (27 dic):** manda la tabla de la fase 3 del [nº 6](ENCARGO-6.md). Lo de El Boris ya no vale: su arte es de Claude. El rayo de Falsate y El Toño lo dibuja el código. El poder de La Mami espera a Simón.

**Ya se juegan con arte provisional** (B143 y B144): el Guitarrazo es tuyo; las madejas, el churrasco y los fajos los pintó Claude con código, sin poses nuevas. Juégalos antes de dibujar: lo que funciona es el ritmo y el chiste. Tú pones las poses y el dibujo.

![Hoy](referencias/encargo-5/hoy-poderes.webp)

Lo pidió Simón:

| Quién | Poder | Reemplaza a |
|---|---|---|
| **La Mon** | Golpea con una **guitarra acústica** | Los anillos rosados |
| **La Tía Evelyn** | Tira **madejas de lana** | La escoba |
| **El Boris** | Tira **churrascos italianos** | La puerta |
| **Tatán** | Lanza **fajos de billetes** | El anillo de luz |
| **El Toño** | **El mismo poder que Falsate:** el rayo morado | El rectángulo celeste |
| Falsate, Pedrito y La Mami | Conservan el suyo, mejor dibujado | |

El dibujo cuenta otra cosa; el daño de La Mon, Tatán y La Tía Evelyn queda igual:

| | La Mon · «Guitarrazo» | La Tía Evelyn · «Madejazo» | El Boris · «Italiano» | Tatán · «Lluvia de billetes» |
|---|---|---|---|---|
| Qué hace | 36 a todos alrededor, y los empuja lejos | 30 a toda la fila de enfrente, y la bota al suelo | 60 al primero que tenga delante | Dos golpes de 18 alrededor, el segundo al tiro |
| Hasta dónde | 192 unidades a cada lado | 205 hacia adelante | 300 hacia adelante | 135 a cada lado |
| Cómo se cuenta | Toma la guitarra por el mástil, gira entera y barre a los dos lados | Se agacha y las hace rodar como en los palitroques: madejas contra piernas | Arma el sándwich en el aire y lo tira de atrás, como lanzador de béisbol | Saca fajos del terno y los lanza a dos manos, dos veces |
| El chiste | La guitarra se quiebra. Mira el mástil y lo bota con pena | Los zombis quedan en el suelo, enredados en lana | Le revienta en la cara al zombi: chorrea palta y mayo. **El zombi se saborea** antes de caer | Uno de los zombis intenta contar los billetes |
| Color del luchador | `#FF5B9E` | `#9797FF` | `#FE835C` | `#FFC645` |

Los nombres entre comillas son propuestas: los confirma Simón.

### Las poses · `<id>/poder.png`, 3072 × 1280

![Plantilla de poder](referencias/encargo-5/guia-poder.png)

Ocho celdas de 768 × 640. Mira a la **derecha**. De pie mide 440 px, los pies pisan y = 600 y el cuerpo va centrado en x = 384. Lo que lleva en las manos se dibuja **con él**. Deja 12 px libres en cada borde.

El juego avanza sesenta pasos por segundo, así que las celdas 3 a 8 duran un tercio de segundo. **La 4 es la que pega:** tiene que verse como el golpe, no como el camino.

| Celda | La Mon | La Tía Evelyn | El Boris | Tatán |
|---|---|---|---|---|
| 1 · Carga | Guitarra al hombro, pisa fuerte | Escarba en la bolsa del tejido | Marraqueta abierta en una mano | Se abre el terno: fajos por todos lados |
| 2 · Carga | Rasguea una vez, mirando fijo | Saca dos madejas y las sopesa | Le pone tomate, palta y mayo, muy serio | Se moja el dedo y cuenta |
| 3 · Anticipa | Guitarra atrás, cuerpo enroscado | Rodilla abajo, brazo atrás | Pierna arriba, brazo bien atrás | Brazos cruzados, un fajo en cada mano |
| 4 · **Pega** | Brazos estirados, la caja pasa por delante | Brazo al ras del suelo, suelta | Brazo estirado, el churrasco sale de la mano | Los dos brazos abiertos: vuela la primera tanda |
| 5 · Sigue | Termina el giro, la falda acompaña | La otra mano lanza la segunda | El cuerpo sigue de largo | Mete las manos por más |
| 6 · Extremo | Clava la guitarra en el piso: se quiebra | Mano en la oreja, espera el estruendo | Se ajusta los lentes para ver si le dio | **Segunda tanda**, por sobre la cabeza |
| 7 · Vuelve | Mira el mástil roto | Se para y enrolla una hebra | Se chupa un dedo con palta | Se sacude las manos |
| 8 · Guardia | Lo bota y vuelve a la guardia | Se acomoda la chaqueta, guardia | Se limpia en el pantalón, guardia | Se arregla la corbata, guardia |

La aureola de Tatán la dibuja el juego: deja despejado sobre su cabeza, menos en la 6.

| | Las poses | El efecto |
|---|---|---|
| **Falsate** | Mira al cielo, levanta un dedo: «se los dije», y apunta | `poder-efecto`: un haz morado con anillos que baja desde un platillo que apenas se asoma. 36 en línea, hasta 335 |
| **El Toño** | Se ajusta la corbata dorada, junta los dedos como quien va a dar un discurso y dispara, muy convencido | **Usa el mismo efecto de Falsate:** no dibujes otro |
| **Pedrito** | Baraja con una mano, cierra los ojos y lanza tres cartas en abanico | `cartas`: cinco arcanos chilenos, el dorso y dos cuadros de estela. El Curado, La Micro, El Feriado, La Fonda y El Perro Vago |
| **La Mami** | Mano en la cadera, inspira hondo, sopla y baja las palmas: «ya, ya» | Una brisa que rodea y hace bostezar a los zombis |

### Los efectos y objetos

| Archivo | Celdas | Qué es |
|---|---|---|
| `lamon/poder-efecto` | 8 de 1024 × 640 | El acorde: ondas que salen del suelo, notas, cuerdas que saltan. Del centro hacia afuera |
| `lamon/guitarra` | 3 de 512 | Entera, trizada y en pedazos. Guitarra de palo, golpeada, con calcomanías sin marca |
| `tiaevelyn/poder-efecto` | 8 de 1024 × 640 | Tres madejas ruedan hacia la derecha y dejan su hebra en el suelo |
| `tiaevelyn/madeja` | 8 de 512 | Una vuelta completa de una madeja. Tejido que se note a 3 cm |
| `tiaevelyn/enredo` | 3 de 512 | Lana para poner sobre un zombi caído: recién enredado, forcejeando, soltándose |
| `elboris/churrasco` | 8 de 512 | **1 a 4** el sándwich girando: marraqueta tostada, carne, tomate, palta y mayo, **verde, blanco y rojo** · **5** toca · **6 a 8** se desarma |
| `elboris/poder-efecto` | 8 de 1024 × 640 | La estela del tiro y el estallido: palta, mayo y tomate en abanico |
| `tatan/poder-efecto` | 8 de 1024 × 640 | **1 a 4** primera tanda, **5 a 8** segunda: fajos que revientan y billetes que caen |
| `tatan/fajo` | 8 de 512 | **1 a 4** el fajo girando · **5** se revienta · **6 a 8** billetes sueltos |

![Efecto alrededor](referencias/encargo-5/guia-efecto-centro.png)
![Efecto de frente](referencias/encargo-5/guia-efecto-frente.png)

Los efectos calzan con el alcance real, que está en estas dos plantillas. El luchador va para la escala: no lo dibujes. **El billete es inventado:** verde o morado, con un copihue y un 18, sin retrato, sin banco y sin parecerse a uno de verdad. Es la única cifra permitida en un dibujo.

**Listo cuando:** en silueta negra, a 3 cm de alto, alguien dice «guitarra», «lana», «sándwich» y «plata».

---

## Fase 7 · Los cuatro luchadores, completos

**Solo con la lámina aprobada**, y de a uno. Cuando el primero ya pelee en el juego, sigue el segundo.

| Archivo en `<id>/` | Mide | Qué trae |
|---|---|---|
| `retrato` | 1024 × 1536 | Cuerpo entero en guardia, para el selector |
| `hoja` | 1536 × 1024 | Seis poses: guardia, paso, rodilla, puño, patada, poder |
| `caminar` | 1536 × 1024 | Seis cuadros de marcha |
| `torsos`, `brazos`, `agarres` | Según el [nº 3](ENCARGO-3.md) | El cuerpo por piezas, para que tome armas |
| `bateo-piernas` | 3072 × 1024 | Piernas para golpear con armas largas |
| `poder` | 3072 × 1280 | Ocho poses, con la plantilla de la fase 6 |
| `objeto` | 2048 × 1024 | Lo que lanza, ocho celdas de 512: cuatro de vuelo, el golpe y tres de caída |

Las medidas finas de `retrato`, `hoja` y `caminar` están en el [ENCARGO](ENCARGO.md), secciones 5 a 7, y las mide `python3 herramientas/hoja.py`.

**Detalles que los hacen únicos:** El Papito esquiva silbando. La gallina de La Fiera la espera a su lado. La esquiva de La Abuela es su corrida. La Soa Jané celebra bailando.

---

## Fase 8 · El siguiente nivel

Lo que yo sumaría para que se sienta como un juego grande. Es propuesta: Simón elige.

| Archivo | Qué cambia |
|---|---|
| `<id>/gestos` · 4 celdas de 512, los ocho luchadores | Quien juega comenta cada noticia y cada diario **siempre con la misma cara**. Con cuatro gestos reacciona de verdad: **tranquilo, se ríe, no lo puede creer, se asusta**. Mismo encuadre y fondo que `assets/f-<id>.webp`. Es lo más barato y lo que más se va a notar |
| `efectos/impactos` · 6 × 3 celdas de 512 | Golpes con peso. Fila 1: puño. Fila 2: patada. Fila 3: objeto que se rompe. Seis cuadros cada uno, de estallido a polvo |
| `lamon/entrada` · 3200 × 900, recortada | **Muestra:** una franja con su cara y la guitarra que cruza la pantalla al lanzar el poder, como en las peleas clásicas. Si gusta, se hacen las otras |

---

## Lo que tiene que confirmar Simón

1. El Guitarrazo de La Mon, ya dentro del juego.
2. Qué luchador nuevo se completa primero.
3. Los nombres: «Madejazo», «Italiano» y «Lluvia de billetes».
4. Que el churrasco llegue más lejos que la puerta: 300 en vez de 180. Con el alcance de hoy no alcanza a volar.
5. Si la Universidad Católica entra con su propia cuadra: alarga un poco más la calle.
6. Los dos zombis nuevos de la Alameda, y qué entra de la fase 8.

## Mensaje para copiar

```text
La fase 1 quedó muy bien y ya está dentro del juego, en el enlace de pruebas:
https://18-z-pruebas.vercel.app
Juégalo antes de seguir: la estatua, el zombi de la alcantarilla, el Guitarrazo de La Mon, la
interferencia, las 08:12, el caso de la lechuga y el rastro verde. Si algo se ve peor que en tu
muestra, dilo.

Actualiza tu rama arte/encargo-5 con lo último de arte/maestro y vuelve a leer arte/ENCARGO-5.md:
es la cuarta versión. Sigue por aquí, en este orden:

A) FASE 2, el reportaje inicial. Faltan 12 piezas, de las 13:05 a la carta de ajuste. Parte por las
   13:05 y muéstrame esa antes de seguir. La 08:12 es la vara: la misma luz pensada, gente viva y un
   chiste que se entienda sin leer. Cada pantalla es más oscura que la anterior.
   Dos piezas chicas que hoy están provisionales: interferencia/ruido y alameda/estatua-cosas.

B) FASE 7, los cuatro luchadores completos. Sus láminas y sus poderes ya están aprobados: La Soa Jané
   con el Guaguazo, El Papito con el Pañalazo, La Abuela con el Plumazo y La Fiera con el Lanzamiento de
   gallina. Empieza por uno solo y muéstramelo completo: retrato, hoja, caminar, torsos, brazos,
   agarres, bateo-piernas, poder y objeto. Cuando ese pelee en el juego, sigues con el siguiente.
   La cara no cambia ni un rasgo respecto de su lámina.

Si puedes trabajar en una sola cosa, que sea la A.

Reglas de siempre: no cambies las caras ya aprobadas. Sin letras ni logos en los dibujos del juego.
Respeta las medidas y las zonas de cada plantilla. No cambies nada del código.
Sube a arte/encargo-5, solo dentro de arte/entregas/. Nunca a main.
Antes de mostrarme una pieza, pásala por: python3 herramientas/encargo.py revisar
Muéstrame todo al tamaño de un teléfono, junto a lo de hoy, y dime qué no te convence.
Repositorio: https://github.com/valdivix-coder/18Z
```

## Para quien integre (Claude, no el ilustrador)

1. `git fetch origin arte/encargo-5`, revisar que solo cambie `arte/entregas/` y correr `python3 herramientas/encargo.py revisar`.
2. **Noticias:** reducir a 1600 × 675 y guardar con nombre **nuevo** (el arte se guarda por nombre en los teléfonos). `fondo()` y `precarga` en `game/historia.js`; la capa de gente va después de los zombis. Subir «ENLACE PENDIENTE» al cielo de la 22:30. `final()` usa los mismos fondos: dejarle los de hoy mientras siga en pausa.
3. **Interferencia:** hecha en la B143 con `rasgado` (`hCambio` y `hCorteA`, `B` y `C` en `historia.css`; `CORTE` en `game/historia.js`). `ruido` reemplaza a `assets/vispera/nieve-01.webp`, y `apagon` a la línea dibujada con un degradado al comienzo de `hCambio`. `test-laminas` vigila que se vea y que no haya destellos.
4. **Alameda:** la estatua y la alcantarilla ya entraron (B143, `arte/maquetas/encargo5/integra.py`). `estatua-cosas` reemplaza al cajón y los tarros de `arte/maquetas/alameda/estatua-cosas.png`. Los lugares entran por `views` en `game/stages.js`; `lugar-chile` reemplaza a `assets/alameda-chile-01.webp` a 1254 × 413, y `lugar-uc` pide correr otra vez la calle: subir `MAPA` y migrar lo tirado, como en la B142. El caos provisional vive en `game/calle.js` (`COSAS` dice qué hay y dónde; `test-entradas` vigila que no tape diarios, letreros ni la bajada al Metro). La micro `caos-1` va donde hoy está la de `COSAS`, o se corre también `Calle.TECHO`, porque de ahí saltan. Las dos entradas que faltan van como la alcantarilla: una serie en `game/laminas.js` y una rama en `sprite()`. Sacar `assets/caos-01.webp` al final.
5. **Diarios:** cambiar `foto(...)` y `figura(...)` por la imagen de cada portada. El papel, con `mix-blend-mode:multiply` sobre `.h-diario`; medir otra vez el contraste de las letras.
6. **Poderes:** el Guitarrazo es el molde: `guitarrazo`, `poseGuitarra` y `pasosPoder` en `demo.js`, y sus series en `game/laminas.js`. Las madejas, el churrasco y los fajos viven en `game/poderes.js` con arte provisional: reemplazar `assets/poderes-01.webp` y su tabla, y sumar las poses. Los números de `powers` no se tocan, salvo el alcance de El Boris si Simón lo confirma. El Toño ya usa `rayo` (B141). El daño del Madejazo llega de una vez: la madeja tiene que cruzar en seis pasos o menos, o el zombi cae antes de que lo toque.
7. **Luchadores nuevos:** lista de alta en [EN-PAUSA.md](../plan/EN-PAUSA.md). La grilla pasa a 6 × 2.
8. Medir memoria en WebKit (tope 1.000 MB), sellar, regresión completa, partidas guardadas y enlace de pruebas.
