# 18Z · Saludos del selector B180 · Relevo

Rama `arte/selector-8c-cierre`, PR 1. Sigue a la [B179](SALUDOS-B179.md), aprobada por Simón. **Publicada en `main` el 2 de enero de 2027, a pedido de Simón.** Con esta fase los doce saludos usan hoja de paso. La que viene es la B181 (pulido de la escena) y necesita su sí.

## Qué cambió

Los otros ocho usaban la malla de la B178: la cara se partía, los brazos se fundían y los pies se corrían. Ahora cada cuadro muestra una persona entera.

**Marioneta ligera** (`herramientas/saludos/ligera.py`). En estos ocho, guardia y saludo comparten casi todo el cuerpo. Por eso:

- Cuerpo, ropa, tatuajes y pies son siempre los de la guardia. No se reemplazan.
- Uno o dos brazos enteros cambian de dibujo en un solo cuadro, con hombro, codo y mano en el mismo lugar.
- La cara cambia dentro de su contorno, en otro cuadro que el brazo. Las caras ya existían: la del saludo o una de `gestos.png`.
- Cada archivo `<id>.py` guarda contornos, tiempos e intención del personaje.

| Luchador | Lo que hace |
|---|---|
| Falsate | Mira de reojo, percibe algo, cierra los ojos. Una mano va al pecho y la otra se ofrece |
| El Boris | Baja la cabeza, encuentra los lentes con el dedo y los acomoda |
| La Mami | Se ríe con los ojos y saluda con la palma, de lado a lado |
| La Fiera | Abre el puño, llama una sola vez y sonríe a medias |
| La Mon | Entra con la cadera y remata con la muñeca |
| El Papito | Te mide con la mirada, da vuelta la palma y recién entonces sonríe |
| Tatán | Baja el puño, sube el pulgar y se ríe. La aureola llega tarde y rebota |
| La Tía Evelyn | Sube el puño, baja la vista y se ajusta la manga de un tirón |

La confirmación sigue en 1.100 ms y el gesto llega a los 710.

## Decisiones

- **Si la hoja no llegó, corte limpio a la pose final.** Antes se usaba la malla, con sus defectos. `Firma.enlace` ya no se llama desde el juego. Queda en el código porque `test-seleccion` la ejercita. Se puede retirar junto con ese control, si Simón está de acuerdo.
- **El primer cuadro sale del retrato que pinta la guardia**, no de su copia comprimida.
- **El reloj tenía un error.** La suma de decimales daba 459,9999 en vez de 460: un dibujo se atrasaba y el siguiente saltaba de a dos. Ahora hay medio milisegundo de holgura.
- **Peso.** Las doce hojas suman unos 9,9 MB, de 690 a 990 KB cada una. Se baja solo la del personaje elegido, hay una en memoria y no entran en la instalación.

## Cambios en las pruebas

Los umbrales no cambiaron (0,12 · 0,35 · 0,13). Sí cambió cómo se mide, y conviene saberlo:

- `test-seleccion` dividía por la diferencia entre la guardia viva y el saludo **en un solo instante**. Como la guardia respira, ese divisor variaba hasta el doble, y Papito, Tatán y La Mon pasaban o fallaban según el momento. Ahora promedia cinco segundos.
- El ancho se redondeaba y las dos imágenes quedaban corridas hasta medio píxel. Ya no se redondea.
- En los ocho, partida y llegada se dividen por el mayor valor entre su propio total y la vara de la B178. Donde solo se mueve un brazo, el total es casi puro grano de compresión.
- El control de que el cuadro final sea el saludo, píxel a píxel, está en `test-saludos`. Ahora exige las doce figuras.
- Se retiró el caso «Tatán conserva su saludo de la B178», que ya no corresponde.

Con esa medida, el peor paso de los ocho es 0,31 (Papito, cuando da vuelta la palma) y la peor llegada, 0,09.

**Regresión completa, 2 de enero:** 74 de 74 grupos en la misma pasada, 5.830 comprobaciones. El juego no cambió después.

Comparación de cuadros: [B178 arriba, B180 abajo](../arte/entregas/seleccion-2/B180-comparacion.jpg).

## Límites que quedan

- Falta mirarlo en un teléfono.
- El Boris usa solo las caras de guardia y saludo: no tiene `gestos.png`. Está en el [encargo 12](../arte/ENCARGO-12.md), y ya no bloquea nada aquí.
- La cara de La Fiera es la del selector. La coherencia con el resto del juego depende de las siete hojas del encargo 10.
