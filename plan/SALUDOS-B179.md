# 18Z · Saludos del selector B179 · Relevo

Rama `arte/selector-8c-cierre`, PR 1. Parte de `6f0baec` (B178). **No está en `main`:** Simón pidió revisar cada fase antes de publicar. Las reglas de cancelación, pausa y doble toque siguen en [SALUDOS-B177](SALUDOS-B177.md). La intención de cada luchador, en [SALUDOS-B178](SALUDOS-B178.md).

## Qué se encontró en la B178

Se miraron los cuadros de La Abuela, Pedrito, La Soa Jané y El Toño a 0, 100, 180, 260, 340, 400, 460, 520, 600 y 720 ms.

| Defecto | Dónde se veía | Causa |
|---|---|---|
| Cara partida en dos | Jané y El Toño a los 180 ms, La Abuela de 180 a 340 | Cada pixel cambiaba de dibujo a una hora distinta, también dentro de la cara |
| Pelo y aros sueltos en el aire | Jané de 260 a 460, El Toño de 180 a 400 | La cabeza nueva es más angosta y el borde de la vieja seguía pintado |
| Dos abanicos y dos melenas | La Abuela de 260 a 460 | El abanico estaba en las dos ilustraciones, en lugares distintos |
| Manos cortadas y fundidas | Pedrito de 260 a 520, El Toño de 340 a 460 | El puño y la palma no tienen la misma forma: una malla no convierte uno en otro |
| Chaqueta y pantalón escalonados | Los cuatro, de 400 a 600 | La frontera del cambio cruzaba la ropa en línea recta |
| Las botas de La Abuela caminaban solas | De 400 a 720 | Las dos poses tienen los pies en lugares distintos |

Ninguna prueba lo veía: medían cuánto cambiaba la imagen, no si quedaba una persona entera. Afinar la malla no lo arregla. Se cambió el método en estos cuatro.

## Cómo funciona ahora

**Marioneta por capas, dibujada antes y guardada en una hoja.** El teléfono solo muestra cuadros.

1. `herramientas/saludos/<id>.py` recorta cada dibujo en piezas enteras (cabeza, manga, antebrazo con su mano, abanico, cuerpo) con contornos que pasan por la línea negra del dibujo.
2. Lo que tapaba un brazo se completa con el otro dibujo llevado a la misma postura. En El Toño la solapa izquierda sale de la derecha, espejada. En La Abuela sale de `arte/entregas/abuela/torsos.png`.
3. Los brazos giran desde el hombro y el codo. La cabeza, desde el cuello. El cuerpo se dobla con 23 a 30 apoyos y las cuatro marcas de los zapatos no se mueven.
4. Cuando hay que pasar de un dibujo a otro **se cambia la pieza completa en un cuadro**, con las articulaciones en el mismo lugar. Cada pieza cambia en un cuadro distinto (`CAMBIA`). Nunca se suman dos tintas.
5. Entre la cara de la guardia y la del saludo hay una tercera, ya dibujada: `arte/entregas/<id>/gestos.png`. Ojos, nariz, boca y mentón de las tres se llevan al mismo sitio antes del cambio.
6. `hornear.py` escribe la hoja (`paso-<id>-01.webp`, 40 cuadros de 440 px, 50 por segundo durante el gesto), el saludo final (`saludo-<id>-03.webp`) y la tabla `PASOS` de `identidad.js`.
7. `Firma.pasos` parte desde la guardia visible: toma el desplazamiento de ese instante y lo suelta en 200 ms. Si la hoja no llegó, usa `Firma.enlace` (B178).

| Luchador | Lo propio |
|---|---|
| La Abuela | Pasa el abanico por delante de la cara y, al abrirse, ya cambió la mirada. Mano y abanico son **una sola pieza**. Cara, traje, capa y piernas son siempre los de la guardia. Del saludo aprobado vienen las mangas y la mano en la cadera |
| Pedrito | Cierra los ojos y sonríe antes de abrir las manos. La izquierda se abre un cuadro antes. Las palmas se encuentran y recién ahí se inclina. Sin rebote |
| La Soa Jané | Carga hacia abajo, se le acaba la risa y el puño sube por fuera de la cara. La otra mano cae junto al cuerpo |
| El Toño | Borra la sonrisa, mira de reojo, el antebrazo se pliega hasta la cintura y el puño golpea el pecho una vez |

La confirmación sigue en 1.100 ms. El gesto llega a los 710 y después cada uno respira hasta salir.

## Para cambiar algo

```sh
python3 herramientas/saludos/ver.py eltono 200 480 20     # lámina de cuadros (requiere numpy, scipy y opencv)
python3 herramientas/saludos/hornear.py eltono            # hoja, saludo final y tabla
python3 herramientas/sellar.py                            # siempre después
```

- `RELOJ`: compás de cada uno. Menor es más lento. `CAMBIA`: cuándo cambia cada pieza, en tiempo de la partitura.
- Si se repinta una hoja ya publicada, subir `VERSION` en `hornear.py` y el nombre en `inicio.html`.
- **No cambiar dos piezas grandes en el mismo cuadro:** es lo que se nota como salto.
- `saludo-abuela-01`, `saludo-soajane-02`, `saludo-eltono-02` y `saludo-pedrito-02` ya no van al teléfono, pero **son la fuente** de las marionetas. No borrarlos.

## Decisiones

- **Hojas y no piezas en vivo.** Pintar un cuadro cuesta menos de 1 ms (4 ms mientras suelta la guardia, en el equipo de pruebas). Pesan 690 a 790 KB cada una. Se bajan al elegir al personaje, hay una sola en memoria (unos 21 MB) y **no entran en la instalación** del service worker.
- **Un paso se mide con la misma vara.** Con los pies quietos, guardia y final se parecen más y el divisor de `test-seleccion` se achicaba. El mayor paso de estos cuatro se divide por la diferencia que usaba la B178. El umbral de 0,35 no cambió. Partida y llegada se siguen dividiendo por su propio final, que es más exigente.
- `sellar.py` no miraba las subcarpetas de `assets/`: un dibujo nuevo en `assets/selector/` con el mismo nombre no subía la versión. Ahora las incluye.

## Pruebas

`test-saludos.py` es nueva. Exige una sola figura por cuadro, opaca por dentro, suelas quietas, partida desde la guardia en tres momentos del balanceo, un cuadro a la vez a 60, 30, 15 y 8 por segundo, pausa, doble toque, cancelación, hoja que no llega y movimiento reducido. Se comprobó que cae si se vuelven a mezclar cuadros.

La longitud de los brazos no la mide la prueba: la garantiza el método, porque cada pieza gira sin deformarse. Hay tres escorzos a propósito: el brazo que sube de Jané y el antebrazo de El Toño, antes y después del cambio.

**Regresión completa, 2 de enero:** 73 de 74 grupos en la misma pasada. `test-final` fallaba en un control, y falla igual en la B178 (`6f0baec`): pedía que ALAMEDA estuviera *debajo* de CONTINUAR, y la selección nueva la puso arriba. Ahora mide que no se crucen, en cualquier orden, y pasa sus 133. Se repitió ese grupo, no la pasada entera. El juego no cambió después de la pasada.

Comparación de cuadros: [B178 arriba, B179 abajo](../arte/entregas/seleccion-2/B179-comparacion.jpg).

## Límites que quedan

- Las mangas de La Abuela salen de un saludo de 382 px de alto, menos nítido que su guardia. Ver el [encargo para Codex](../arte/ENCARGO-12.md).
- Los otros ocho siguen con la malla de la B178 y sus defectos. Es la B180. Todos tienen `gestos.png` menos El Boris.
- Falta mirarlo en un teléfono.
