# 18Z · 13:05 · El anticucho no se perdona

> **Actualización 1B.** [Montaje y criterios vigentes](../TELEVISION-1B.md). Se recuperaron los originales y Falsate es el conductor del centro. Esta muestra sustituye las instrucciones anteriores que entren en conflicto.

**Control de arte 1A.** Prueba aislada de la parrilla sobre una ampliación de trabajo. Falta el montaje de la escena 1B y su visto bueno. [Base B145](https://github.com/valdivix-coder/18Z/commit/58e05e8d23a6997a93fdc9a169e96f4fb1bff2ff) · [Auditoría previa](../AUDITORIA-B145.md).

![Detalle animado de prueba. La maqueta de parrilla no es el fondo final.](1305-brasas-prueba.gif)

[Descargar la capa transparente](1305-brasas.png) · [Abrir la prueba de movimiento](1305-brasas-prueba.gif)

## Intención y montaje

La noticia de las 13:05 todavía transmite normalidad. Las brasas respiran en pequeños grupos, las llamas doradas se quedan debajo de los anticuchos, las pavesas se apagan al subir y tres hebras de humo claro se ladean. El remate es descubrir que quien cocina ya se convirtió. Reservar la llama grande y el humo oscuro para las 21:03. Conservar el titular y la cinta de B145. Mantener el caso del agricultor en las teles de BCD y el quiosco.

- **Activo** · PNG indexado transparente de 1.280 × 384, 54.117 bytes. 8 columnas por 6 filas. Leer de izquierda a derecha y de arriba abajo. Cada celda mide 160 × 64. Ancla local (80, 56) a mitad del lecho de carbón. El contenido ocupa x 3–153 e y 4–61 inclusive. Ajustar a la anchura útil de la parrilla sin deformar. Centrar el canal caliente sobre las brasas. La fila 56 queda debajo de la comida. Mantener manos, pinchos, entrevistados y rótulos por delante. Evitar sumar humo fijo sobre las hebras animadas.
- **Tiempo** · 48 dibujos, 24 cuadros por segundo. El índice es la parte entera de 24 por los segundos activos de esta página, módulo 48. Empezar en cero al entrar. Congelar en pausa y en segundo plano. Usar el cuadro cero para movimiento reducido. Desacoplar del audio. Detener al cambiar de canal. Si falta el atlas, mantener el plano diurno estático. El GIF sirve únicamente para revisar el movimiento.
- **Control realizado** · 48 cuadros distintos, sin píxeles tocando el límite de ninguna celda. El instante 2 s reproduce el inicial. Entre cuadros vecinos varían 586 a 827 índices de color. Al volver del último al primero cambian 724. Se decodificaron los 48 cuadros del GIF y se compararon con la maqueta a 416 × 192. Los 48 coinciden, duración total 2.000 ms.
- **Falta** · La desconexión del entorno impidió recuperar de nuevo los dos originales locales y comprobar su superposición. No hay captura nueva del juego ni publicación en Vercel. El validador del encargo enumera las capas de fondo y gente, no este atlas adicional. La prueba geométrica no sustituye la revisión del encargo.

## Siguiente control 1B · antes de pasar a otra noticia

1. Recuperar en el entorno original `/workspace/18Z-alameda/arte/entregas/noticias/1305-fondo.png` y `1305-gente.png`. Archivos de trabajo en `/workspace/mediodia/`, en especial `capas.sh`, `cocina.png`, `gente.png` y `prueba.py`. Verificar qué hay en GitHub antes de regenerar. Conservar la ilustración de día y comprobar si hay que retirar el humo fijo. No sobrescribir originales.
2. Comparar en una copia de prueba de B145 la página `fonderos` de `game/historia.js`, que hoy carga `ramadas`, con las capas de día y el atlas. Dejar un solo cocinero zombi. Confirmar los pies y el contacto de la mano con el anticucho. Mantener sin cambios la cinta, el tiempo y los controles. Ningún cambio de código en la rama de ilustración.
3. Ejecutar `python3 herramientas/encargo.py revisar` y `python3 herramientas/encargo.py revisar 1305`. Verificar que la alerta previa de la estatua no se confunda con el reportaje. Comparar el mismo instante a 640 × 360 y 844 × 390, con rótulos y controles. Revisar dos ciclos, pausa, movimiento reducido, entrada desde las 08:12 y salida a Congreso. Entregar vídeo o GIF y antes/después. Esperar la aprobación de Simón.

## Orden propuesto · una aprobación por muestra

1. Terminar 1B. Luego revisar la franja segura de la Gran Fonda con la [hoja de 18 cuadros existente](../fuego/carril-18.png). Comprobar cada posición libre y ambos sentidos. Después revisar las hogueras de la Alameda y las parrillas de las Ramadas por separado.
2. Completar el reportaje en orden. Congreso 18:40, La Moneda 20:15, Plaza Baquedano 21:03, estudio 21:50 y cierre de la cadena. Comprobar cada plano a escala móvil. Continuar con interferencia y transmisiones, Alameda y diarios según el encargo.
3. Revisar poderes uno a uno. [Ficha de los ocho](https://github.com/valdivix-coder/18Z/blob/58e05e8d23a6997a93fdc9a169e96f4fb1bff2ff/inicio.html#L469-L476). La presencia en la ficha no certifica calidad final en un teléfono.

| Personaje | Presente en B145 | Criterio de próxima revisión |
|---|---|---|
| El Boris | Arbolazo, bonsái de ciprés | Reservado a Claude. Conservar, sin intervenir. |
| La Mon | Guitarrazo con ilustración integrada | Usar como referencia de contacto. |
| La Tía Evelyn | Madejazo | Leer la lana y el giro al soltar. |
| Tatán | Lluvia de billetes | Distinguir los dos impactos sin tapar siluetas. |
| El Toño y Falsate | Rayo morado compartido | Verificar por separado que nace de cada mano. |
| Pedrito | Tarot | Separar cartas, estela y blanco alcanzado. |
| La Mami | Respiro | Comunicar alcance alrededor del cuerpo. |

Las cuatro propuestas nuevas siguen aparte de estos ocho luchadores. No abrir esas hojas hasta la fase de elenco. Sin cambios en poderes, código, guardados, daño ni tiempos. Subir únicamente a `arte/encargo-5` dentro de `arte/entregas/`.
