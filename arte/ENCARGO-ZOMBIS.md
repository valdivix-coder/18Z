# 18Z · Los zombis de cada lugar y el jefe del Metro

Lote 2 del [encargo maestro](ENCARGO-MAESTRO.md). Pedido de Simón, 22 de diciembre de 2026.

Hoy todo el juego usa dos zombis, el oficinista y el obrero. **El juego ya sabe qué zombi va en cada lugar.** Solo faltan los dibujos: apenas integras uno, sale donde le toca. Mientras no exista, sale uno de los dos de siempre.

## Quiénes son y dónde salen

| Archivo | Quién | Dónde vive | Cómo pelea | Visita otros lugares |
|---|---|---|---|---|
| `huaso` | Huaso chileno | Gran Fonda | Pesado o caminante | **No, nunca** |
| `china` | China, la pareja de cueca del huaso | Gran Fonda | Caminante o corredora | **No, nunca** |
| `borracho` | Curado con su garrafa | Gran Fonda | Caminante o pesado | Sí |
| `flaite` | Flaite, hombre | Ramadas | Corredor, caminante o pesado | Sí |
| `flaita` | Flaite, mujer | Ramadas | Caminante o corredora | Sí |
| `escolar` | Escolar, hombre | Metro | Corredor o caminante | Sí |
| `escolara` | Escolar, mujer | Metro | Caminante o corredora | Sí |
| `senora` | Señora con bolsas | Metro | Pesada o caminante | Sí |

«Metro» incluye Línea 1, la combinación y Línea 2. De cada seis zombis, unos cuatro son del lugar, uno es de los de siempre y uno está de visita. Los trajes típicos no salen de la Gran Fonda: ahí está la sorpresa. Una prueba lo vigila.

## Cómo es cada uno

Tienen que reconocerse **por la silueta, en negro y a 2 cm de alto**. Haz esa prueba antes de pintar.

**Huaso.** Chupalla de ala ancha y recta, manta corta de colores a rayas, faja roja, pantalón rayado, botas con espuelas. Ancho y firme. La chupalla nunca se le cae: ese es el chiste. *Aviso:* se toma el ala con dos dedos, como saludando. *Ataque:* zapateo y zarpazo.

**China.** Es la bailarina de cueca. **La palabra no tiene que ver con el país.** Vestido floreado con vuelos hasta media pierna, delantal blanco, trenzas con cintas, flor en el pelo. Un pañuelo blanco sucio en la mano. *Aviso:* levanta el pañuelo sobre la cabeza. *Ataque:* media vuelta de cueca que termina en zarpazo. La falda se mueve en los cuatro pasos.

**Curado con garrafa.** Camisa fuera del pantalón, un zapato desatado, nariz roja sobre la piel verde. **La garrafa de vidrio, forrada en mimbre, está en su mano en las seis poses.** La cuida más que a su brazo. Camina ladeado, pero con la cabeza estable. *Aviso:* mira la garrafa y se enoja. *Ataque:* se va de punta, con el brazo libre adelante y la garrafa a salvo atrás.

**Flaite (hombre).** Jockey de visera plana, buzo deportivo, zapatillas blancas enormes e impecables, cadena, banano cruzado. *Aviso:* echa el pecho y el mentón hacia adelante. *Ataque:* manotazo largo. Cuida sus zapatillas aun muerto.

**Flaite (mujer).** Tomate alto muy apretado, aros grandes, polerón corto con capucha, calzas, uñas larguísimas de colores. *Aviso:* aplaude una vez frente a la cara. *Ataque:* arañazo con las dos manos.

**Escolares.** De tercero o cuarto medio, con cuerpo y estatura de 17 años, no de niños chicos. Uniforme completo y holgado. *Él:* pantalón gris, camisa afuera, corbata suelta, mochila colgando de un hombro. *Ella:* jumper azul marino a la rodilla, blusa, calcetas azules, chaleco amarrado a la cintura, mochila con llaveros. Mientras nadie les haga daño avanzan mirando el celular, sin perseguir ni atacar. Cada uno reacciona por separado al primer impacto. El apagón de Línea 2 usa un adulto. *Aviso de ambos:* levantan la vista del celular. *Ataque de él:* mochilazo. *Ataque de ella:* se lanza con los brazos adelante y el celular aún en la mano.

**Señora con bolsas.** Bajita y ancha, chaleco tejido, falda, pantis caídas, bolsas de feria llenas en ambas manos: se asoman el apio y una marraqueta. Las bolsas son su defensa. *Aviso:* las echa hacia atrás para tomar vuelo. *Ataque:* bolsazo. Es la más temida del Metro.

### Tres reglas para que dé risa y no vergüenza

1. **La burla es a la situación, no a la persona.** El flaite es gracioso porque cuida sus zapatillas siendo un cadáver, no por ser pobre. Sin armas, drogas ni tatuajes de cárcel.
2. **Los escolares, con más cuidado que nadie:** ropa completa y corriente, poses torpes, sin heridas abiertas, sin sangre y sin ninguna pose coqueta.
3. **Todos inventados.** Ninguna cara de una persona real. Ninguna marca, insignia de colegio ni club de fútbol.

Busca referencias reales del vestuario: huasos y chinas en campeonatos de cueca, chupallas, garrafas forradas, uniformes escolares chilenos, bolsas de feria. Anota los enlaces en `arte/entregas/zombis/fuentes.md`.

## La hoja

![Guía](referencias/zombis/guia.png)

Un archivo por zombi: `arte/entregas/zombis/<archivo>.png`, **1536 × 1024** o el doble exacto, fondo **#FF00FF**, seis celdas de 512.

| 1 · Contacto | 2 · Cruce | 3 · Contacto, otra pierna |
|---|---|---|
| **4 · Cruce, otra pierna** | **5 · Aviso:** se carga para atacar | **6 · Ataque** |

- Las seis poses miran a la **IZQUIERDA**.
- El **mismo tamaño de cuerpo** en las seis. Empieza por el ataque, que es el más ancho: si cabe, el resto cabe. Caminando miden entre 370 y 492 px, sombrero incluido.
- Al caminar, la cara queda en el mismo lugar de la celda. Los pies pisan la misma línea en cada fila.
- El **aviso** es la pose más importante: es lo que le dice al jugador «ahora esquiva». Tiene que verse distinta de caminar en medio segundo.
- Todo lo que lleva va **pegado a la mano**. Sin sombra en el piso, texto, brillo ni manchas sueltas.
- Nada rosado fuerte ni fucsia: se confunde con el fondo y se borra.
- Misma mano que `assets/zombi-01.webp`: contorno oscuro grueso, piel verde, ojos rojos, luz de arriba a la izquierda.

Una hoja correcta para comparar: [ejemplo-oficinista.png](referencias/zombis/ejemplo-oficinista.png). Es solo un ejemplo de medidas; repite dibujos en los pasos 3 y 4, y tú no debes hacerlo.

### Del dibujo al juego

Trabaja en la rama `arte/maestro`, que sale de `main` y ya trae la herramienta:

```bash
python3 herramientas/zombi.py lista            # quiénes faltan
python3 herramientas/zombi.py revisar huaso    # te dice qué corregir
python3 herramientas/zombi.py integrar huaso   # lo mete al juego
python3 herramientas/sellar.py                 # sube la versión
python3 herramientas/mirar.py zombis           # MÍRALO: camina, avisa, ataca
cd pruebas && python3 correr-todo.py zombis
```

No hay que tocar código. Si un zombi se ve chico o grande al lado de los demás, cambia `alto` en `game/zombis.js`. Vida, daño y velocidad no dependen del dibujo.

**Orden:** primero el **huaso** completo, integrado y aprobado por Simón. Después china, curado, flaites, escolares y señora.

Cuando estén los ocho, úsalos en las noticias: hoy salen los mismos dos zombis en todos los canales.

---

## El jefe del Metro: MC Zombie

Un rapero que cantaba en los vagones con su parlante. Lo mordieron a mitad de una canción y no paró. Sigue en el tren, torturando pasajeros con sus rimas. Nombre confirmado por Simón. Es inventado; que no se parezca a ningún rapero real, ni en la cara, ni en el nombre, ni en las letras.

**Dónde sale.** Línea 2, entre Toesca y Parque O'Higgins. Ahí el juego ya tiene un apagón. Vuelve la luz y está él, al fondo del vagón, junto al parlante. El tren llega y espera con las puertas cerradas hasta que lo vences.

**Cómo es el lugar.** El vagón rehecho en B114: asientos rojos, piso oscuro, ciudad morada tras las ventanas. Míralo a oscuras con `mirar.py escenario linea2`. Él tiene que resaltar ahí: polerón de un color que no sea rojo ni morado, y las luces del parlante como única fiesta. No puede tapar las puertas de x = 150, 480 y 810, por donde suben sus dos pasajeros.

**Cómo pelea.** Lo programa quien tome la ficha C08; tú lo dibujas. Cada momento necesita una pose que se entienda sola:

| Momento | Qué hace | Qué hace quien juega |
|---|---|---|
| Rima | Toma aire y grita. Las palabras viajan como ondas por dos de los tres carriles | Se cambia al carril libre |
| Bajo | El parlante se infla y golpea el piso | Salta o se aleja |
| **Acople** | El parlante chilla. Él suelta el micrófono y se tapa los oídos | **Le pega: es el momento** |
| Otra, otra | A media vida, llama a dos pasajeros a hacer de público | Los despeja |
| Vencido | Se acaba la batería. Se sienta sobre el parlante | El vagón aplaude, por fin |

**Sus frases.** Son originales y malas a propósito: tortura a la gente con ellas.

- Al entrar: «Damas y caballeros, disculpen la mordida».
- «Una moneda, una colaboración. / Si no traes sencillo, me llevo el riñón».
- «No tengo pulso, pero tengo flow. / Págame en sesos y se acaba el show».
- «Subí en Los Héroes buscando un aplauso. / Me mordió un guardia y seguí, por si acaso».
- Al caer: «Síganme… en mis redes…».

**Cómo se ve.** Alto y flaco, 200 unidades: más que Tatán, menos que los jefes de la Fonda. Polerón enorme con capucha, jockey, pantalón ancho, micrófono inalámbrico tomado desde arriba, base en alto y rejilla hacia abajo a la altura de la boca. La mano libre marca el ritmo. En el acople el micrófono cae al suelo. La mandíbula se le descuelga de tanto rimar. Su compañero es el **parlante**: con ruedas, luces de colores, un parche de cinta y un tarro para las monedas pegado encima.

| Archivo en `arte/entregas/zombis/` | Contenido |
|---|---|
| `rapero.png` | 1536 × 1024, fondo #FF00FF, mira a la izquierda. **1** camina rapeando · **2** camina, otra pierna · **3** toma aire · **4** grita la rima · **5** se tapa los oídos · **6** sentado, vencido |
| `parlante.png` | Las mismas medidas. **1** apagado · **2** sonando · **3** inflado, a punto de golpear · **4** golpe · **5** chillando · **6** reventado |
| `ondas.png` | Seis cuadros de una onda que avanza a la izquierda. Se tiene que ver **por dónde pasa** |

Las letras las escribe el juego: en el dibujo no va texto. `zombi.py` no revisa estas tres hojas; compáralas a ojo con la guía.

**Está bien cuando** alguien ve la hoja sin leer nada, dice «ese es el que canta en el Metro» y se ríe.

---

## Listo cuando

- [ ] Los ocho dicen CUMPLE y se ven bien en `mirar.py zombis`.
- [ ] En silueta negra, nadie confunde a uno con otro.
- [ ] En la Fonda, huaso y china parecen una pareja que sigue bailando.
- [ ] La garrafa está en las seis poses del curado.
- [ ] Cada aviso se distingue de caminar sin mirar el signo «!».
- [ ] Escolares y señoras se distinguen contra los asientos rojos del vagón, y los flaites contra la noche de las ramadas.
- [ ] Simón los vio en su teléfono.
