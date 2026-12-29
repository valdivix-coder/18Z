# 18Z · 4L · Falsate y la mujer de la puerta

[Hoja 125](falzate/gestos.png) · [Comparación con B153](FASE-4L-FALSATE.webp) · [20 intervenciones](falzate/comentarios.json) · [Retrato base](../../assets/f-falzate.webp) · [Traspaso](TRASPASO-CLAUDE-7.md)

Falsate espera la aprobación de Simón. Es la última hoja de gestos del encargo. Mantener el identificador interno `falzate` y mostrar «Falsate». Conservar sus poses, el retrato de selección y combate y los [Rayos verdes de 4E](ENCARGO-7-FASE-4E.md). El archivo editorial acompaña a la hoja, sin sumar otra pieza.

## Cómo habla y cómo mira

Falsate invita a descubrir algo con él. Se calla para escuchar. Cuando duda, inclina la cabeza y entorna un ojo. Cuando su sospecha se confirma, se afirma los lentes. En la cadena le habría gustado equivocarse. Se toma en serio a quienes llaman asustados y agradece la señal de las tres notas, sin revelar quién toca ni anticipar el destino. Al reírse en el quiosco, el chiste recae sobre sus propias teorías. Nunca sonríe en el Semanario.

- [Mega, Ciudad Secreta · visita a una familia](https://www.mega.cl/programas/de-paseo/mejores-momentos/220184-ciudad-secreta-chapu-y-salfate-calvario-familia-fenomenos-paranormales.html). El relato parte de los ruidos y objetos descritos por los habitantes. En la ficción, agradecer a quienes llamaron.
- [Mega, Ciudad Secreta · Eurocentro](https://www.mega.cl/programas/de-paseo/mejores-momentos/220694-ciudad-secreta-salfate-eurocentro-actividad-paranormal.html). Búsqueda de sonidos y movimientos. La fotografía muestra la inclinación hacia el equipo de registro. Aplicar esa concentración al televisor 3.
- [Radio Corazón · conversación de julio](https://www.corazon.cl/2026/07/tarotista-lanzo-alarmante-anuncio-en-pleno-programa-y-dias-despues-ocurrio-un-inesperado-giro-salfate-en-shock/). Conecta lo que escucha con algo anterior. En la historia, enlazar la grabación anunciada con el podio y la puerta con el extra.
- [Referencias de diseño](falzate/fuentes.md) y [estudio del Semanario](transmisiones/miniatura-caras.png). Usar el gorro, los lentes claros y la barba del personaje aprobado. La reacción 4 retoma el gesto del tercer estudio. La miniatura sigue usando el segundo. Las frases son ficción de 18Z. No utilizar citas ni imágenes de prensa en pantalla.

## Dos apariciones en una misma pantalla

1. En B153 todavía aparece el conductor sonriente. La columna derecha de la prueba monta en memoria las piezas **029 y 030** ya entregadas en [fase 2](ENCARGO-7-FASE-2.md). Usar [fondo](transmisiones/miniatura-fondo.png) en 540 × 294 y [conductores](transmisiones/miniatura-conductores.png) en 158 × 142, a la derecha, 4 px por debajo, sin reflejar. Solo dos conductores. Mantener chat, botones y titular vivos. Conservar la puerta despejada. El calendario de integración de estas dos piezas es independiente de 125.
2. En el comentario inferior usar la celda 3 de 125. Mantener «¡Ese soy yo!» y señalar la puerta. Los lunares apenas se distinguen a 640 px. La pista debe entenderse por la silueta.
3. Al abrir el extra del quiosco, resolver `vioTele` con la condición del juego. Sin ver `uno`, Falsate pide escuchar a la mujer. Después de ver `uno`, la reconoce y se afirma los lentes. Visitar solo el primer televisor o saltar la escena no otorga la pista. Evitar confirmar el origen de la infección. Sin guardados nuevos.

## Montaje futuro de 03-G

Cuatro celdas fijas de 512 × 512 en PNG RGB de 2048 × 512. Origen vertical cero. Índice desde uno. Fondo lila de la ficha, distinto del efecto verde de combate.

| Celda · origen x | Gesto | Noticias | BCD | Quiosco |
|---|---|---|---|---|
| 1 · 0 | Escucha | turno, fonderos, anuncio | ajuste | mercurio, segunda, planb, insolito sin tele |
| 2 · 512 | Carcajada | — | — | cuarta, yahora |
| 3 · 1024 | Incredulidad | congreso, estudio | repite, uno | tercera, siglo, zelm |
| 4 · 1536 | Escalofrío | plaza, cadena | — | insolito con tele |

1. Tras la aprobación sumar una vez la hoja 125 a fase 3 del [plan técnico](../../plan/INTEGRACION-7.md). Reducir cada celda a 192 × 192, mantener las primeras 163 filas y exportar WebP sRGB calidad 90. Los cuatro derivados de prueba en `vista-falzate` suman 41 952 bytes. Conservar `.h-ctx.fija img` a 86 × 73 de diseño, ajuste cover y posición 50 % 0 %. Evitar enviar la tira completa.
2. Resolver por personaje real, escena e id antes de llamar a `comenta` en `game/historia.js`. En `insolito` aplicar también el paso 3 anterior. Reemplazar la frase especial de `uno` solo para el luchador Falsate, sin duplicarla. Una frase y una imagen por intervención. No interpolar gestos, alterar tiempos, cambiar el audio ni modificar las demás voces o el narrador.
3. Si falta una fila, completar el conjunto antes de integrar. Si una imagen falla, mantener el texto y recuperar el retrato de combate. Conservar la pista original ante fallo del texto. Descartar cargas tardías al cambiar de página. Para revertir desactivar el conjunto de Falsate.
4. Comprobar historia, rótulos, salto, extra con y sin transmisión, regreso al quiosco, cambio de luchador, lectura accesible y fallo de imagen en teléfono. Verificar que el sombrero y el dedo sigan dentro del marco y el chat no tape la puerta.

## Prueba de arte

Sobre B153 local se sustituyeron imágenes y textos en memoria. Se comprobaron 20 casos a 844 × 390 y los mismos 20 a 640 × 360 con movimiento reducido. Las frases caben sin mover el retrato ni invadir botones. Se guardaron 28 pares de capturas locales para escoger las vistas. La lámina incluye ambas variantes del extra. La prueba no integra recursos en el motor ni valida el audio, el rendimiento físico o producción.
