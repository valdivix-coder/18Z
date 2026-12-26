# 18Z · Encargo nº 5: el siguiente nivel

Para el modelo ilustrador de **Zombies en el 18**, un juego de peleas arcade chileno para celular en horizontal. Tu trabajo es llevar el arte al siguiente nivel, por fases, y dejar cada fase lista para entrar al juego.

**Se juega en** https://18-z.vercel.app · **Repositorio:** `valdivix-coder/18Z`, rama `arte/maestro` · **Dueño:** Simón, en español de Chile · **Corte:** B140, 26 de diciembre de 2026.

Este encargo manda sobre los puntos 3, 4 y 5 del [nº 2](ENCARGO-2.md) y el lote 5 del [maestro](ENCARGO-MAESTRO.md). El resto de sus reglas sigue igual.

## La meta, en tres frases

1. **Que el reportaje inicial cuente un día que se descompone.** Hoy sus ocho pantallas parecen la misma noche.
2. **Que cada poder se entienda sin leer su nombre** y dé risa. Hoy los ocho luchadores hacen el mismo gesto: estirar una palma.
3. **Que todo parezca hecho por la misma mano.** Hoy conviven dibujos muy buenos con figuras planas hechas en código.

![La vara](referencias/encargo-5/la-vara.webp)

**Esta es la vara:** el quiosco, las manos con el papel y las hojas de los luchadores. Si tu pieza se ve peor al lado de estas, todavía no está.

## Las fases

| Fase | Qué | Piezas | Se cierra cuando |
|---|---|---|---|
| **0** | Tres muestras: el primer reportaje, un cambio de canal y el poder de La Mon | 5 | Simón dice que ese es el nivel |
| **1** | **El reportaje inicial** | 14 | Alguien ve las ocho pantallas sin leer y cuenta qué pasó ese día |
| **2** | **Interferencia y transmisiones** | 7 | El cambio de canal da gusto, y cada canal se reconoce en medio segundo |
| **3** | **Los diarios** | 10 | Cada portada parece un diario distinto y hace reír antes de leerla |
| **4** | **Poderes nuevos:** La Mon, Tatán y La Tía Evelyn | 10 | En silueta negra se sabe qué lanza cada uno |
| **5** | Los otros cinco poderes | 10 | Lo mismo, y ninguno repite el gesto de otro |
| **6** | El siguiente nivel: gestos, impactos y entradas | 11 | Simón los ve en su teléfono y los quiere |

Van en este orden. **No empieces una fase sin el visto bueno de la anterior.** Dentro de cada fase, termina una pieza, muéstrala y sigue. Cada fase sirve sola, aunque la siguiente no llegue.

## Cómo se trabaja

1. Crea la rama `arte/encargo-5` desde `arte/maestro`. Sube solo dentro de `arte/entregas/`. **Nunca a `main`:** se publica al instante.
2. Mira la plantilla de la pieza en `arte/referencias/encargo-5/` antes de dibujar.
3. Mide lo que entregas:

   ```bash
   python3 herramientas/encargo.py                  # qué falta
   python3 herramientas/encargo.py revisar tatan    # si calza, y qué corregir
   ```

4. **Míralo chico.** Redúcelo a 844 px de ancho, que es un teléfono. Si ahí no se entiende, no se entiende.
5. Al cerrar cada fase entrega a Simón: antes y después en una sola imagen, y una lista honesta de lo que no te convence. Claude lo integra y lo publica en el enlace de pruebas.

Puedes dibujar cada celda por separado y armar la hoja con código. Es lo mejor para que la cara no cambie.

### Lo que no se negocia

- **Las caras aprobadas no cambian.** Parte siempre de `arte/entregas/<id>/hoja.png` y `assets/p-<id>.webp`. La de Pedrito es `arte/referencias/ejemplo-hoja-pedrito.png`. Ningún objeto, brazo ni efecto tapa el rostro.
- **Las reglas del juego no cambian.** Daño, alcance y tiempos quedan como están. El dibujo se adapta a los números de las tablas.
- **Nadie real, salvo los ocho luchadores.** Periodistas, conductores, parlamentarios y vecinos son inventados. Del presidente no se dibuja ni la sombra: el podio está vacío.
- **Sin letras en los dibujos.** Titulares, precios, canales y diarios los escribe el juego. Tampoco logos reales. Donde haga falta un cartel, déjalo en blanco.
- **Sin sangre a chorros ni heridas abiertas.** El tono es de humor: verde, despeinado y torpe.
- **Estilo:** ilustración arcade de los 90 en alta resolución. Contorno oscuro grueso, dos o tres tonos por zona, luz de arriba a la izquierda. Nada de foto, 3D, acuarela ni vector plano.
- **Fondo de lo recortado:** transparencia real o magenta liso #FF00FF. Nada fucsia dentro del dibujo.
- **En pausa, no lo dibujes:** el final del juego, las bandas de La Mami y los cuatro luchadores de [EN-PAUSA](../plan/EN-PAUSA.md).

---

## Fase 1 · El reportaje inicial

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

## Fase 2 · Interferencia y transmisiones

![Hoy, el cambio de canal](referencias/encargo-5/hoy-cambio-de-canal.webp)

**Hoy no se ve ninguna interferencia.** Suena la estática, pero la imagen salta de un canal a otro sin transición. Es un error del juego, no una decisión: la capa existe desde B106 y nunca tuvo dibujo. Esta fase se lo da.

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

## Fase 3 · Los diarios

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

## Fase 4 · Los tres poderes nuevos

![Hoy](referencias/encargo-5/hoy-poderes.webp)

Lo pidió Simón: **La Mon golpea con una guitarra acústica, Tatán lanza fajos de billetes y La Tía Evelyn tira madejas de lana.** Reemplazan a la voz, al anillo de luz y a la escoba. Los números quedan iguales; lo bueno es que calzan:

| | La Mon · «Guitarrazo» | Tatán · «Lluvia de billetes» | La Tía Evelyn · «Madejazo» |
|---|---|---|---|
| Qué hace hoy el poder, y no cambia | 36 a todos alrededor, y los empuja lejos | Dos golpes de 18 a su alrededor, el segundo un cuarto de segundo después | 30 a toda la fila de enfrente, y la bota al suelo |
| Hasta dónde | 192 unidades a cada lado | 135 a cada lado | 205 hacia adelante |
| Cómo se cuenta ahora | Toma la guitarra por el mástil, gira entera y barre a los dos lados. Remata con un acorde que se ve | Saca fajos del terno y los lanza a dos manos. Primera tanda, y al tiro la segunda | Bota la bolsa, se agacha y las hace rodar como en los palitroques: madejas contra piernas |
| El chiste | La guitarra se quiebra en el golpe. Mira el mástil y lo bota con pena | Los billetes le caen a los zombis en la cara, y uno intenta contarlos | Los zombis quedan en el suelo, enredados en lana |
| Color del luchador | `#FF5B9E` | `#FFC645` | `#9797FF` |

Los nombres entre comillas son propuestas: los confirma Simón.

### Las poses · `<id>/poder.png`, 3072 × 1280

![Plantilla de poder](referencias/encargo-5/guia-poder.png)

Ocho celdas de 768 × 640. Mira a la **derecha**. De pie mide 440 px, los pies pisan y = 600 y el cuerpo va centrado en x = 384. Lo que lleva en las manos se dibuja **con él**. Deja 12 px libres en cada borde.

El juego avanza sesenta pasos por segundo, así que las celdas 3 a 8 duran un tercio de segundo. **La 4 es la que pega:** tiene que verse como el golpe, no como el camino.

| Celda | La Mon | Tatán | La Tía Evelyn |
|---|---|---|---|
| 1 · Carga | Guitarra al hombro, pisa fuerte | Se abre el terno: fajos por todos lados | Escarba en la bolsa del tejido |
| 2 · Carga | Rasguea una vez, mirando fijo | Se moja el dedo y cuenta | Saca dos madejas y las sopesa |
| 3 · Anticipa | Guitarra atrás, cuerpo enroscado | Brazos cruzados, un fajo en cada mano | Rodilla abajo, brazo atrás |
| 4 · **Pega** | Brazos estirados, la caja pasa por delante | Los dos brazos abiertos: vuela la primera tanda | Brazo al ras del suelo, suelta |
| 5 · Sigue | Termina el giro, la falda acompaña | Mete las manos por más | La otra mano lanza la segunda |
| 6 · Extremo | Clava la guitarra en el piso: se quiebra | **Segunda tanda**, por sobre la cabeza | Mano en la oreja, espera el estruendo |
| 7 · Vuelve | Mira el mástil roto | Se sacude las manos | Se para y enrolla una hebra |
| 8 · Guardia | Lo bota y vuelve a la guardia | Se arregla la corbata, guardia | Se acomoda la chaqueta, guardia |

La aureola de Tatán la dibuja el juego: deja despejado sobre su cabeza, menos en la 6.

### Los efectos y objetos

| Archivo | Celdas | Qué es |
|---|---|---|
| `lamon/poder-efecto` | 8 de 1024 × 640 | El acorde: ondas que salen del suelo, notas, cuerdas que saltan. Del centro hacia afuera |
| `lamon/guitarra` | 3 de 512 | Entera, trizada y en pedazos. Guitarra de palo, golpeada, con calcomanías sin marca |
| `tatan/poder-efecto` | 8 de 1024 × 640 | **1 a 4** primera tanda, **5 a 8** segunda: fajos que revientan y billetes que caen |
| `tatan/fajo` | 8 de 512 | **1 a 4** el fajo girando · **5** se revienta · **6 a 8** billetes sueltos |
| `tiaevelyn/poder-efecto` | 8 de 1024 × 640 | Tres madejas ruedan hacia la derecha y dejan su hebra en el suelo |
| `tiaevelyn/madeja` | 8 de 512 | Una vuelta completa de una madeja. Tejido que se note a 3 cm |
| `tiaevelyn/enredo` | 3 de 512 | Lana para poner sobre un zombi caído: recién enredado, forcejeando, soltándose |

![Efecto alrededor](referencias/encargo-5/guia-efecto-centro.png)
![Efecto de frente](referencias/encargo-5/guia-efecto-frente.png)

Los efectos calzan con el alcance real, que está en estas dos plantillas. El luchador va para la escala: no lo dibujes. **El billete es inventado:** verde o morado, con un copihue y un 18, sin retrato, sin banco y sin parecerse a uno de verdad. Es la única cifra permitida en un dibujo.

**Listo cuando:** en silueta negra, a 3 cm de alto, alguien dice «guitarra», «plata» y «lana».

---

## Fase 5 · Los otros cinco poderes

Conservan su poder. Cambia que **se vea** lo que hacen. Misma plantilla de poses y de efectos.

| | Poder, igual que hoy | Hoy se ve | Las poses | El efecto |
|---|---|---|---|---|
| **El Toño** | Onda de choque: 54 de frente, hasta 300 | Un rectángulo celeste | Se ajusta la corbata dorada, levanta el puño y golpea el suelo | El pavimento se levanta en una ola de adoquines que corre hacia adelante |
| **Pedrito** | Tarot: 48 a toda la fila | Tres cuadrados morados | Baraja con una mano, cierra los ojos y lanza tres cartas en abanico | `cartas`: cinco cartas con dibujo propio, el dorso y dos cuadros de estela. Inventa los arcanos: El Curado, La Micro, El Feriado, La Fonda, El Perro Vago |
| **La Mami** | Respiro: 18 alrededor, y los calma | Un óvalo turquesa | Mano en la cadera, inspira hondo, sopla y baja las palmas: «ya, ya» | Una brisa que rodea y hace bostezar a los zombis |
| **El Boris** | Portazo: 60 al primero que tenga delante | Una puerta de dibujo simple | Se arremanga, toma la manilla y la cierra con todo el cuerpo | Puerta de palacio antigua, maciza. Aparece, se abre, se cierra y saltan astillas |
| **Falsate** | Rayo morado: 36 en línea, hasta 335 | Un rayo en zigzag | Mira al cielo, levanta un dedo: «se los dije», y apunta | Un haz con anillos que baja desde un platillo que apenas se asoma |

**Listo cuando:** los ocho poderes, lado a lado y en silueta, son ocho gestos distintos.

---

## Fase 6 · El siguiente nivel

Lo que yo sumaría para que se sienta como un juego grande. Es propuesta: Simón elige.

| Archivo | Qué cambia |
|---|---|
| `<id>/gestos` · 4 celdas de 512, los ocho luchadores | Quien juega comenta cada noticia y cada diario **siempre con la misma cara**. Con cuatro gestos reacciona de verdad: **tranquilo, se ríe, no lo puede creer, se asusta**. Mismo encuadre y fondo que `assets/f-<id>.webp`. Es lo más barato y lo que más se va a notar |
| `efectos/impactos` · 6 × 3 celdas de 512 | Golpes con peso. Fila 1: puño. Fila 2: patada. Fila 3: objeto que se rompe. Seis cuadros cada uno, de estallido a polvo |
| `lamon/entrada` · 3200 × 900, recortada | **Muestra:** una franja con su cara y la guitarra que cruza la pantalla al lanzar el poder, como en las peleas clásicas. Si gusta, se hacen las otras siete |
| `zombis/alameda-ideas` · 1536 × 1024 | Tres siluetas de zombis típicos de la Alameda, para que Simón elija dos. Mis ideas: el repartidor con mochila cuadrada, la señora de las sopaipillas, el que reparte volantes. La hoja se hace después, con [estas reglas](ENCARGO-ZOMBIS.md) |

---

## Lo que tiene que confirmar Simón

1. Los nombres: «Guitarrazo», «Lluvia de billetes» y «Madejazo».
2. Que **El Toño conserva su Onda de choque**. Así se entendió el pedido.
3. Los cinco arcanos chilenos de Pedrito.
4. Qué entra de la fase 6.

## Mensaje para copiar

```text
Eres el ilustrador de «Zombies en el 18» (18Z), un juego de peleas arcade chileno para celular.
Tu tarea es llevar su arte al siguiente nivel.

Repositorio: https://github.com/valdivix-coder/18Z, rama arte/maestro. Se juega en https://18-z.vercel.app
Lee completo arte/ENCARGO-5.md y mira las imágenes de arte/referencias/encargo-5/.
Si no puedes abrir el repositorio, usa el kit adjunto: trae el encargo en PDF, las plantillas,
las hojas de los ocho luchadores y cómo se ve todo hoy.

Trabaja por fases y no pases a la siguiente sin mi visto bueno. Parte por la FASE 0, tres muestras:
1. La primera pantalla del reportaje, 08:12: noticias/0812-fondo.png y 0812-gente.png. Mañana fresca,
   una fila de oficinistas con el celular; uno está verde y el de atrás le ofrece su café.
2. La interferencia entre canales: interferencia/rasgado.png.
3. El poder de La Mon: golpea con una guitarra acústica. lamon/poder.png y lamon/poder-efecto.png.

Reglas: no cambies las caras aprobadas. Nadie real aparte de los ocho luchadores. Sin letras ni logos
en los dibujos. Respeta las medidas y las zonas de cada plantilla. No cambies nada del código.
Sube a una rama nueva, arte/encargo-5, solo dentro de arte/entregas/. Nunca a main.
Antes de mostrarme algo, pásalo por: python3 herramientas/encargo.py revisar
Muéstrame cada pieza al tamaño de un teléfono, junto a la de hoy, y dime qué no te convence.
```

## Para quien integre (Claude, no el ilustrador)

1. `git fetch origin arte/encargo-5`, revisar que solo cambie `arte/entregas/` y correr `python3 herramientas/encargo.py revisar`.
2. **Noticias:** reducir a 1600 × 675 y guardar con nombre **nuevo** (el arte se guarda por nombre en los teléfonos). `fondo()` y `precarga` en `game/historia.js`; la capa de gente va después de los zombis. Subir «ENLACE PENDIENTE» al cielo de la 22:30. `final()` usa los mismos fondos: dejarle los de hoy mientras siga en pausa.
3. **Interferencia:** `#lecEstatica` y `.h-nieve` en `historia.css` **no tienen `background-image`**: por eso no se ve nada. Agregar a `test-historia` que la capa tenga dibujo y se vea, no solo que suene. Con movimiento reducido, corte directo.
4. **Diarios:** cambiar `foto(...)` y `figura(...)` por la imagen de cada portada. El papel, con `mix-blend-mode:multiply` sobre `.h-diario`; medir otra vez el contraste de las letras.
5. **Poderes:** los números de `powers` no se tocan. Cambian `power`, `ability` y `tip` en `PERSONAJES` solo si Simón confirma los nombres, y las funciones `dibuja…` de `demo.js`. Reducir las poses a la mitad. El daño del Madejazo llega de una vez: la madeja tiene que cruzar en seis pasos o menos, o el zombi cae antes de que lo toque.
6. Medir memoria en WebKit (tope 1.000 MB), sellar, regresión completa, partidas guardadas y enlace de pruebas.
