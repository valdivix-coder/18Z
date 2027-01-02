# 18Z · Continuidad del selector B178 · Relevo para Claude

Trabajar sobre la rama `arte/selector-8c-cierre`, PR 1. La base de ilustración y código de este cambio es B177. No sobrescribir el motor con la rama de arte. Consultar [la prueba y el ciclo de vida anteriores](SALUDOS-B177.md) para las reglas de cancelación, reloj y caché. El método de mezcla de B177 se retiró.

## Dirección de los doce saludos

El tiempo indica cuándo llega la pose. Se sostiene hasta los 1100 ms visibles. Izquierda y derecha se leen desde la pantalla. No invertir las imágenes.

| Luchador | Llegada | Intención y continuidad |
|---|---:|---|
| La Soa Jané | 710 ms | Carga, mirada frontal seria y puño derecho en pantalla arriba, a la altura de la coronilla. Conservar aire bajo la placa. La otra mano baja. |
| El Toño | 675 ms | Cuadra hombros y mira al frente. Cierra el puño junto a la solapa y asienta la otra mano en la cintura. Contenido y dominante. |
| Pedrito | 685 ms | Las manos llegan juntas al centro. Inclina la cabeza con compasión cuando se encuentran. |
| Falsate | 690 ms | Escucha una señal, ladea la cabeza y ofrece la palma con extrañeza. |
| La Abuela | 710 ms | Conduce el abanico desde el mango, con un barrido delante del pecho. Revisar el borde de las plumas. |
| El Boris | 620 ms | Se acomoda los lentes. El puño libre se queda en guardia. |
| La Mami | 630 ms | Abre la palma y eleva el antebrazo en un saludo acogedor. |
| La Fiera | 510 ms | Desafío rápido con una mano. Mantener el mentón y la mirada. |
| La Mon | 525 ms | Marca el compás con la muñeca. Conservar la flor y la lectura del tatuaje. |
| El Papito | 565 ms | Ofrece la mano y gira la palma hacia arriba como si cerrara un trato. |
| Tatán | 500 ms | Pulgar arriba con un acento breve. La aureola acompaña la cabeza. |
| La Tía Evelyn | 705 ms | Lleva una mano hasta el puño de la otra manga, precisa y resuelta. |

## Archivos y límites

- En identidad.js, gestos fija los puntos de partida y llegada. actuaciones define duración, preparación, mano guía, arco, giro y acento. Firma.enlace captura el último cuadro de guardia antes de detenerlo. malla estima la dirección codo-muñeca, compensa la proyección del antebrazo y protege el centro de la cabeza de las deformaciones de las manos.
- pintar toma cada muestra de una sola ilustración. La interpolación bilineal solo sirve para colocar esa ilustración entre píxeles. cambio determina cuándo se sustituye la tinta en cada región. No interpolar la opacidad de las dos figuras ni encubrir el cambio con luz.
- Los archivos saludo-soajane-02.webp y saludo-eltono-02.webp en assets/selector son exclusivos del selector. Se mantienen las versiones 01 para comparar. Mantener alineados archivoSaludo en inicio.html, sw.js y los contratos de selección y caché. Sin cambios de poder, combate o guardado.
- Sigue siendo una aproximación con dos dibujos de origen por personaje. Al cruzarse las formas puede verse una costura o un cambio local de contorno. Para superar ese límite dibujar vistas intermedias con el hombro, manga, mano y objeto separados. Priorizar abanico, palmas de Pedrito, lentes y giro de cara de los dos nuevos saludos. Mantener fijas las suelas, usar el mismo pivote del codo en ambas vistas y revisar el contacto cuadro por cuadro. No dar por aprobada la lectura en teléfono a partir de mediciones sintéticas.

## Prueba de aceptación

En la raíz, ejecutar con Playwright y Chromium. Usar Z18_CHROME si no está instalado el navegador de Playwright.

```sh
python3 pruebas/test-seleccion.py
python3 pruebas/test-guardia.py
python3 pruebas/test-sw.py
python3 herramientas/relevo.py --verificar
git diff --check
python3 pruebas/correr-todo.py
```

Se conservan los 37 cuadros por personaje y las seis muestras a 8 fps. La prueba de tintas sustituye temporalmente guardia y destino por rojo y azul. En trece instantes examina el centro de la figura. Debe haber regiones de ambos colores en algún instante, sin píxeles que sumen las dos tintas. Un corte único o un fundido debe fallar. La prueba detecta mezcla de imágenes, no calidad de dibujo. Revisar en móvil los doce a velocidad real, con y sin reducción de movimiento, doble toque y Volver. No publicar en main sin autorización y validación.
