# 18Z · La Víspera

**Aprobada por Simón el 22 de diciembre de 2026 y programada en B106.** N1 a N6 hechas; N7 (arte definitivo) espera al ilustrador. La maqueta original queda en [prototipo.html](prototipo.html) como antecedente: donde difiera, manda este documento y el juego.

Este texto es para **quien siga**. Si vas a cambiar algo de la historia, léelo entero: explica qué se quiso lograr, no solo qué se hizo.

## La visión

El jugador tiene que entender tres cosas sin que nadie se las explique:

1. **Hubo un día normal que se fue rompiendo.** Por eso los noticieros van de la mañana (08:12) a la última transmisión (22:30) y cada fondo es más oscuro.
2. **Las autoridades no sirvieron de nada.** Ahí está el humor: el Congreso que debate nueve horas, los ministros que piden un plazo para fijar otro plazo, el «Todo va a estar bien» sobre un podio vacío.
3. **Nadie sabe adónde ir, hasta el papel.** El Parque O'Higgins es un secreto. Se nombra una vez, al pasar, por los fonderos. Cuando aparece en el papel con sangre, el jugador recuerda que ya lo había oído.

Si un cambio debilita alguna de las tres, no va.

## Reglas que no se negocian

| Regla | Por qué | Quién la vigila |
|---|---|---|
| El Parque O'Higgins se nombra **una vez** antes del papel, y nunca como destino | Si se sabe antes, el papel no sorprende | `test-historia` |
| Ningún texto nombra a una persona real | Pedido de Simón. El podio vacío funciona porque nadie dice de quién es | `test-historia` |
| Medios con su **nombre real**, letra propia y rótulo «ficticia de 18Z». Sin copiar logos ni nombrar periodistas | Decisión de Simón, que asume el riesgo | `test-historia` cuenta los rótulos |
| Leer **detiene** el juego: ni pasos, ni daño, ni reloj | Nadie puede morir por leer | `test-historia` |
| Un toque, **una** página. Todo se puede saltar, menos el papel | Se juega con el pulgar | `test-historia` |
| Ningún texto queda bajo un botón, desde 640×360. Letra mínima 17 px del lienzo, 19 en lo importante | Se lee en un teléfono | `test-historia` mide tres pantallas |
| Titulares de una idea: hasta 8 palabras y 44 letras. Bajadas, hasta 9 palabras | Simón: «muy largo y pierde la gracia» | `test-historia` |
| La burla se reparte a todos los sectores | Es sátira, no propaganda | Criterio |

## El recorrido

| | Pantalla | Qué dice | Qué tiene que sentir |
|---|---|---|---|
| 08:12 | Turno AM, con chat | «¿Caña o virus?» El chat se va convirtiendo: `pancho.v` pasa de «jajaja» a «grrrhh» | Risa. Nada grave |
| 13:05 | T13 | Fonderos del Parque O'Higgins: «Con virus o sin virus, abrimos» | Chile siendo Chile. **Aquí se planta el destino** |
| 18:40 | Meganoticias | «El Congreso vota: ¿catástrofe o feriado?» Tablero: catástrofe 1, feriado 71, durmiendo 71, mordidos 12 | Nadie está a cargo |
| 20:15 | 24 Horas | «Presidente se dirigirá al país», a las 22:30 | Expectativa |
| 21:03 | CHV | «¿Me escuchan en el estudio?» El zombi salta a la cámara | Susto |
| 21:50 | T13 | Conductor ya convertido: «Nadie sabe qué va a pasar» | Se acabó la tele |
| 22:30 | Cadena nacional | Podio vacío atacado. «Todo va a estar bien» | **La imagen de la historia** |
| — | Señal perdida | «La ciudad ya no contesta. Tú sigues en pie.» | A pelear |
| BCD | Televisor, 3 | El mensaje repitiéndose; «1 persona viendo ahora»; tres notas bajo la estática | Soledad, y una pista |
| Kiosko | 7 portadas | Contexto político y social, cada una con su diseño | Leer por gusto |
| Metro | Paco Zombie | Escudo, media vida, carga | El jefe |
| Suelo | El papel | «Si alguien puede leer esto, vayan al Parque O'Higgins…» | El recuerdo encaja |
| — | Decisión | «Por la calle no se llega. Pero el Metro todavía tiene luz.» | Hay un plan |
| — | STAGE 1 CLEAR | «Próxima parada: Parque O'Higgins» | Orgullo |

Cada cambio de canal entra con **estática que se ve y se oye** (`A.estatica`).

## Dónde está cada cosa

| Archivo | Qué tiene |
|---|---|
| `game/historia.js` | Todos los textos y su marcado, y el lector (una página a la vez) |
| `historia.css` | Estilo de cada canal, cada diario, el papel y el cierre |
| `demo.js` · bloque «LA VÍSPERA» | `leer()` detiene y reanuda; `lecturaTick()` decide cuándo se abre; `pintaCierre()` |
| `demo.js` · bloque «PACO ZOMBIE» | `PACO` (números), `pacoRecibe`, `pacoTick`, `dibujaCaido`, `dibujaBajada` |
| `game/stages.js` | Oleada `paco`, guías escritas, portadas del muro, `BOCA` del Metro, papel obligatorio en `travel()` |
| `herramientas/vispera.py` | Hornea los siete fondos provisionales |

**Qué se guarda.** `18z.visto.v1.<héroe>` = `{intro,tele,kiosco}`, que se marca al terminar o saltar. `safe.papel` dentro del control de la Alameda. `18z.portadas.v1` y `18z.tele.v1`, la cuenta de pistas.

## Recetas

**Cambiar un texto.** Edita la línea en `game/historia.js`. Si es una portada, cambia también `tit` en `PORTADAS` (`game/stages.js`), que se dibuja en el muro. Corre `test-historia`: avisa si no cabe.

**Agregar una pantalla de noticiero.** Suma un objeto a `intro()` con `id`, `tipo:'tv'`, `tele:true` y `html` hecho con `fondo`, `zombi`, `vivo`, `hora`, `gc` y `cinta`. Agrega su `id` y su hora a `ORDEN` y `horas` en `test-historia`. No pases de ocho: ya es el máximo que se aguanta tocando.

**Zombis en una escena.** `zombi(x, base, alto, cuánto camina, segundos)`. `x` es desde el centro; `base`, dónde pisa. El rótulo tapa desde y≈330: si pisa más abajo de 400 no se le ven las piernas.

**Hacer a Paco más fácil o difícil.** Solo `PACO`: `hp`, `mitad`, `abre` (cuánto dura abierto) y `aguante` (golpes antes de contestar). El guion de `test-continuidad` termina la etapa con 44 a 88 de vida; si baja de 25, quedó muy difícil.

**Al terminar, siempre:** mirar una captura de cada pantalla tocada, `python3 herramientas/sellar.py`, regresión completa y `relevo.py --verificar`.

## Decisiones que tomé y Simón puede cambiar

- El televisor y el kiosko se abren **solos** al pasar, una vez por personaje. Después, desde la pausa.
- El carabinero opcional de la plaza (R16) desapareció: era el mismo enemigo dos veces. Su bastón ahora lo suelta Paco a media vida y se le puede pegar con él.
- El vendedor ya no revela la ruta del Metro.
- La introducción es la misma para los ocho personajes. Una línea propia por personaje en la decisión quedaría muy bien: es una mejora barata para después.

## Mejoras propuestas, no hechas

1. **Voz de locutor** en los titulares. Hoy hay estática, gruñidos y las tres notas, pero nadie habla.
2. **Una frase propia por personaje** en la pantalla de decisión.
3. **La misma idea para las otras etapas:** un papel, una radio o un afiche que cierre cada una y anuncie la siguiente.
