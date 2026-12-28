# 18Z · En pausa

Lo que Simón detuvo. Nada de esto se programa, se dibuja ni se encarga hasta que él lo pida. Se guarda para no empezar de cero.

| Qué | Desde | Cómo queda hoy |
|---|---|---|
| **La Camilita**, con su poder | 25 dic 2026 | En el selector sale solo su nombre |
| **El Papito, La Abuela y La Fiera** | Vuelven el 26 dic 2026, **solo a diseño** | Sus láminas y sus poderes están aprobados (27 dic), igual que los de una luchadora nueva, La Soa Jané: `arte/entregas/<id>/propuesta.png`. **Sus poderes ya se prueban en PRUEBAS, con cuerpo prestado (B146, `game/nuevos.js`).** Para que peleen faltan sus trece archivos, la fase 4 del [encargo nº 7](../arte/ENCARGO-7.md) |
| **El final del juego** | 25 dic 2026 | Sigue en la rama tal como estaba en B127 |
| **Las bandas presidenciales de La Mami** | 25 dic 2026 | Sin empezar: necesitan otro diseño |
| **El dominio** | 24 dic 2026 | Evaluado en [DOMINIO.md](DOMINIO.md), sin respuesta |

El Profe Artés no está en pausa: queda fuera.

## Para retomar a los cuatro

1. Volver a sumar sus cuatro tareas en `herramientas/avance.py` y el alcance en `herramientas/relevo.py`. Salieron de la cuenta: el tablero bajó de 65 a 61.
2. Devolver sus fichas, que están al final de esta hoja, a [FICHAS.md](FICHAS.md).
3. Enviar el [encargo para el ilustrador](../arte/ENCARGO-4.md), que ya está escrito.
4. Quitar a quien entre de `PROXIMOS` en `inicio.html` y sumarlo a `PERSONAJES`.

## El diseño que quedó listo

![Los cuatro](../arte/maquetas/refuerzos/reparto.webp)

![Poderes](../arte/maquetas/refuerzos/poderes.webp)

| | El Papito | La Fiera | La Abuela | La Camilita |
|---|---|---|---|---|
| Carpeta | `papito` | `fiera` | `abuela` | `camilita` |
| Se reconoce por | Terno, camisa abierta, sonrisa de campaña | Melena corta negro azabache, argollas, animal print | Plumas rosadas y la corrida con los brazos hacia atrás | Pelo largo castaño, aro en la nariz, blazer y jeans |
| Carácter | Encantador que se escabulle | No le aguanta nada a nadie | Va a la guerra con plumas | Tranquila, hasta que tira una |
| Poder que pidió Simón | Pañales sucios | Gallina blanca que cacarea | Plumas rosadas | Guaguas |
| Regla propuesta | Uno en arco: 18 de daño y una nube de 2 s que quita otros 18 | Tres picotazos de 12 al primero, y vuelve | Cinco en abanico, 14 a cada zombi; las cosquillas cortan su ataque | Dos abrazan la cara: el zombi camina a ciegas 2,5 s |
| Sonido | Un «plaf» y moscas | «¡Cocorocó!» en cada tiro, con globo | Risita y aleteo | Risas de guagua |
| Detalle propio | Esquiva hacia atrás, silbando | La gallina la espera a su lado | Su esquiva es la corrida | Las guaguas vuelven gateando; nunca les pasa nada |

**De dónde sale el aspecto.** De La Fiera, la prensa habla de una melena corta en su característico negro azabache ([Canal 13](https://www.13.cl/ar13/noticias/pamela-diaz-sorprendio-a-todos-con-jugado-look-en-la-gala-de-vina-2026)). De La Abuela, de la corrida con capa rosada de plumas ([RT](https://actualidad.rt.com/actualidad/360135-video-politica-chilena-bailar-naruto-celebrar-pensiones)) y de la «armadura de plumas» ([El Dínamo](https://www.eldinamo.cl/pais/2018/03/11/asi-respondio-la-diputada-pamela-jiles-a-reportera-que-le-pregunto-por-su-vestuario-con-plumas/)). Son resúmenes del buscador. El animal print, los lentes y el pelo de La Abuela, y todo lo de El Papito y La Camilita, son propuesta mía: el ilustrador los corrige con fotos.

**Orden.** El Papito primero, porque abre la grilla de 6 × 2 para los cuatro. Después La Camilita, La Abuela y La Fiera, según lleguen los dibujos.

**Cuidado.** Los pañales junto a «El Papito» se van a leer como un chiste sobre pensiones de alimentos. Es sátira de un personaje público y lo decide Simón; el juego no pone ningún texto que lo afirme.

**Lista de alta de un luchador.** Dibujos: `f-`, `p-`, `combate-`, `camina-`, `cuerpo-`, `piezas-` y `vispera/nota-`. Datos: `PERSONAJES`; `atlas`, `offsets`, `PASOS` y `PUNO` en `demo.js`; `MANOS` y `APOYO` en `game/cuerpos.js`. Receta paso a paso en [TRASPASO.md](TRASPASO.md).

**La grilla.** Pasa de 4 × 2 a 6 × 2. El teclado de `SEL` suma de a 4 y da la vuelta en 8: hay que cambiarlo junto con el dibujo.

## Sus fichas

### F05 · El Papito jugable
arte | - | chk-arte test-reparto test-seleccion test-guardia test-combate test-ruta test-metro test-poderes test-equipo test-final

**Archivos.** Reparto, atlas, marcha, agarres, nota, poder y voz según la lista de alta de [REFUERZOS.md](REFUERZOS.md). La grilla pasa de 4 × 2 a 6 × 2 con los cuatro nuevos. **Pasos.** Entregar [ENCARGO-4.md](../arte/ENCARGO-4.md) al ilustrador; el pañal ya está pintado y mide 30. Poder «Pañales sucios»: tira uno en arco y deja una nube donde cae.

**Aceptar.** Matriz de alta completa y campaña de punta a punta. La grilla de doce se toca con el pulgar en 640 × 360. La nube dura 2 s, no alcanza a quien juega y no se acumula. Los poderes de los otros ocho no cambian.

### F06 · La Fiera jugable
arte | F05 | chk-arte test-reparto test-seleccion test-guardia test-combate test-ruta test-metro test-poderes test-equipo test-final

**Archivos.** Mismo proceso de alta, más el cacareo. **Pasos.** Poder «La gallina»: tira una gallina blanca, ya pintada, de 56 de alto, que vuela, picotea tres veces al primero y vuelve. Cacarea cada vez.

**Aceptar.** Matriz de alta completa. Un cacareo por lanzamiento y ninguno sin sonido activado; el globo «¡COCOROCÓ!» lo dice por escrito. Tres picotazos como máximo, a un solo blanco.

### F07 · La Abuela jugable
arte | F06 | chk-arte test-reparto test-seleccion test-guardia test-combate test-ruta test-metro test-poderes test-equipo test-final

**Archivos.** Mismo proceso de alta. **Pasos.** Poder «Plumas rosadas»: cinco plumas de 36, ya pintadas, en abanico cubren los tres carriles y hacen cosquillas.

**Aceptar.** Matriz de alta completa. Una pluma por zombi. Las cosquillas cortan un ataque en preparación, no uno ya lanzado.

### F08 · La Camilita jugable
arte | F07 | chk-arte test-reparto test-seleccion test-guardia test-combate test-ruta test-metro test-poderes test-equipo test-final

**Archivos.** Mismo proceso de alta. Estaba en la lista de la fase 1 (`juego-fase1-historico.html`), sin dibujo conservado. **Pasos.** Poder «Guaguas»: tira dos, envueltas y de 46, ya pintadas, que se ríen, abrazan la cara del zombi y vuelven gateando.

**Aceptar.** Matriz de alta completa. El abrazado camina a ciegas 2,5 s y no ataca. Las guaguas nunca reciben daño y siempre vuelven. La nota del cierre cuenta once victorias posibles.
