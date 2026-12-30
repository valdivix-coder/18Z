# 18Z · Pedido suelto · El Boris de espaldas, para el final de la intro

> **Ya no hace falta (B161, 29 dic 2026).** El grupo del final de la intro ahora se arma con los retratos de todos los que se pueden elegir. No dibujar.

**Autorizado por Simón (29 dic 2026).** En el último plano de la intro salen siete luchadores de espaldas, mirando a la horda. Falta El Boris. Este pedido es una excepción a la regla de siempre: su arte lo hace Claude, y el arbolito sigue sin tocarse.

## Qué se pide

**Un solo archivo: `arte/entregas/intro/4-frente.png`, corregido, con los ocho.** Reemplaza al actual (piezas 014 a 025, plano 4). PNG con transparencia, **3200 × 1350**, mismo estilo, misma luz de atrás y mismo grosor de contorno que hoy.

- **Los siete de hoy no cambian** de cara, ropa ni pose. Solo se corren para hacer un lugar.
- **El Boris va entre La Mon y Pedrito**, así el grupo queda con cuatro y cuatro.
- **De espaldas, en guardia**, como los demás: piernas abiertas y puños arriba. Camisa celeste arremangada, pantalón oscuro, cinturón, pelo corto oscuro y desordenado, y el tatuaje en el antebrazo izquierdo. Se tiene que reconocer solo por la espalda.
- **Referencia:** `assets/p-elboris.webp` (de frente). Estatura: casi la de Pedrito y algo más que Tatán (en las fichas miden 517, 530 y 477).
- **Medidas que no cambian:** todo el grupo dentro de x 147 a 3053, y las suelas en y 1298. En 16:9 el juego achica al grupo entero para que quepa: nadie puede salirse.
- **Aire entre siluetas:** que entre dos cuerpos se alcance a ver el fuego. Con ocho queda más justo; si hace falta, achicar a todos por igual hasta un 8 %.
- Sin letras, sin sombras en el suelo (las pone el fondo) y sin arbolito.

## Cómo se revisa

`python3 herramientas/encargo.py revisar` tiene que seguir dando 162 correctas. Mirar el plano a 844 px de ancho: ocho personas, cada una reconocible. Claude lo integra con `python3 arte/maquetas/encargo7/integra.py intro`; no hay que tocar código.

## Mensaje para copiar

> Lee `arte/PEDIDO-EL-BORIS.md` en la rama `arte/maestro` del repositorio 18Z y haz solo eso: rehacer `arte/entregas/intro/4-frente.png` con los ocho luchadores de espaldas, agregando a El Boris entre La Mon y Pedrito. Súbelo a `arte/encargo-5`. No cambies ninguna otra pieza ni el código.
