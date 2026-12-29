# 18Z · Plan de arte actualizado y control de cambios

[Informe de una página](informe-poderes.pdf) · [Inventario de 74 rutas](inventario-74.csv) · [Prueba de color en cámara lenta](rayos.gif)

**Prioridad vigente de Simón.** Trabajar de a una muestra en Alameda y Metro. Ramadas solo cuando haya una necesidad visual concreta. Gran Fonda queda en pausa, incluido el fuego de los carriles. No cambiar código, rostros aprobados, daño ni guardados. No interpretar una prueba de arte como aprobación para publicar.

1. [Santa Lucía, la micro](alameda/MICRO.md). Montaje listo para revisión, sin mover el bus ni los orígenes de salto. Pedir visto bueno.
2. Siguiente muestra propuesta si se aprueba la anterior, el acceso a Baquedano visto desde la Alameda. Mantener despejada la boca, respetar las zonas de lectura y usar el encuadre real al descender. Verificar primero si el integrador ya sustituyó los elementos provisionales.
3. Metro. Revisar en captura la continuidad visual desde la entrada hasta el andén, con puertas abiertas y cerradas. B145 ya tiene seis fondos de Línea 1. Conservar sus diferencias. Antes de crear material nuevo, medir la visibilidad de usuarios asustados y las manos de los escolares en combate.
4. Ramadas. Evaluar legibilidad de puestos, miradas y siluetas durante la pelea. Abrir una tarea solo si el material actual tiene una carencia visible en el teléfono.

**Antecedentes.** Simón aprobó Rayos en verde para Falsate y morado para El Toño. El montaje de [televisión 1B](TELEVISION-1B.md) queda para revisión. Esperar aprobación antes de pasar a la siguiente pieza. Estas decisiones actualizan los apartados sobre poderes y elenco de [Encargo 5](../../ENCARGO-5.md). No aplicar los nombres provisionales antiguos. Este documento es una entrega de dirección de arte. No cambia el juego.

## P01 · Rayos

![Esquema de prueba sobre noche y atardecer. Falsate arriba y El Toño abajo](rayos.gif)

El trazo sigue los 16 tramos principales y 4 ramificaciones de [dibujaRayo en B145](https://github.com/valdivix-coder/18Z/blob/58e05e8d23a6997a93fdc9a169e96f4fb1bff2ff/demo.js#L2562-L2582). En el diagrama se ven los 12 pasos del efecto en 0,8 segundos. Durante una partida dura 0,2 segundos a 60 pasos por segundo. La tira inferior indica el paso. Los fondos planos aproximan la noche y el atardecer. Las transparencias, la escala y la rasterización de este esquema deben comprobarse de nuevo en el lienzo del juego.

| Capa, de fuera hacia dentro | Ancho actual | Falsate propuesto | El Toño, conservar |
|---|---:|---|---|
| Halo | 22 | `#16FF8855` | `#832AFF55` |
| Borde | 11 | `#006540` | `#6923EF` |
| Descarga | 6 | `#48FF83` | `#D279FF` |
| Centro | 2 | `#F4FFF6` | `#FFFBFF` |

El contorno verde oscuro mantiene el rayo legible sobre amarillo. El centro claro lo separa de los charcos tóxicos. El riesgo que falta mirar en el teléfono es la mezcla entre la descarga verde y el destello violeta que hoy genera el color del personaje.

**Comprobado en el diagrama.** Los 12 cuadros del GIF volvieron a decodificarse y coincidieron con sus matrices originales. Se comparó el área dibujada de ambos rayos en cada cuadro sobre los dos fondos. Cero píxeles de diferencia entre las dos siluetas en los 24 pares. El GIF es una prueba técnica, no un recurso para cargar en el juego.

### Contrato para Claude después del visto bueno

1. Partir del último juego, conservar trabajo ajeno y comprobar si ya se aplicaron estos cambios. El estado de referencia es [B145 en arte/maestro](https://github.com/valdivix-coder/18Z/commit/58e05e8d23a6997a93fdc9a169e96f4fb1bff2ff). La rama de ilustración está 12 cambios por detrás y tiene dos propios en el corte previo. No reemplazar los archivos del motor por los de esta rama.
2. Cambiar los nombres visibles en la [grilla de inicio](https://github.com/valdivix-coder/18Z/blob/58e05e8d23a6997a93fdc9a169e96f4fb1bff2ff/inicio.html#L469-L476). Verificar ficha, ayuda de primera partida y carga en combate. Conservar los identificadores, colores de marca de cada personaje y partidas.
3. Para la descarga, elegir la paleta verde únicamente cuando el emisor sea `falzate`. El nombre que se ve es Falsate. Conservar el morado como opción predeterminada, incluyendo `eltono`. No duplicar la habilidad `rayo`. No recolorear efectos de otros personajes. Revisar por separado carga y destello de pantalla en [demo.js](https://github.com/valdivix-coder/18Z/blob/58e05e8d23a6997a93fdc9a169e96f4fb1bff2ff/demo.js#L3167-L3175) antes de decidir si precisan un ajuste localizado.
4. Mantener 36 de daño, 335 de alcance, ancho de impacto 34, empuje 12, vida 12 y la reducción de movimiento existente. Conservar el origen y el trazado. No reducir pruebas. Comparar capturas de El Toño antes y después en el mismo paso. En Falsate comprobar la nueva paleta, colisión idéntica y ausencia de residuos verdes al volver a elegir El Toño.
5. Probar ambas orientaciones, mando a ambos lados, pausa y regreso, fondos claro y oscuro, movimiento reducido y el cambio de personaje. En el juego, verificar que la mano coincide con el origen y que la descarga no se confunde con el indicador de espacio seguro de la Fonda. Adjuntar antes/después en 640 × 360 y 844 × 390. Ejecutar la prueba enfocada, calidad, sellado, regresión completa y relevo según AGENTS. Ninguna prueba del motor se ejecutó en esta entrega.

## Decisiones de poderes

| Luchador | Nombre visto en B145 | Rótulo siguiente | Qué se conserva o queda pendiente |
|---|---|---|---|
| El Boris | Arbolazo | **Arbolito** | Solo el rótulo. Conservar el bonsái de ciprés, la maceta y el crecimiento. La ficha del churrasco quedó obsoleta. Reservar su arte a Claude. |
| Falsate | Rayo morado | **Rayos** | Verde aprobado, pendiente de integración. |
| El Toño | Rayo morado | **Rayos** | Morado actual. |
| Tatán | Lluvia de billetes | **Lluvia de billetes** | Dos tandas. No duplicar la función. |
| La Tía Evelyn | Madejazo | **Lanitas** | Mantener las tres madejas, el enredo y el derribo. |
| La Mami | Respiro | **Pendiente** | Conservar Respiro en el juego hasta nueva aprobación. |
| La Mon | Guitarrazo | **Guitarrazo** | Mantener las dos hojas integradas. Revisar la guitarra suelta cuando corresponda. |
| Pedrito | Tarot | **Tarot** | Mantener mecánica y revisar la lectura de cartas. |

**La Mami, idea para discutir más adelante.** Recomiendo un búmeran de tela tricolor. La mano toma la banda a la altura del hombro, la tela se pliega en una V, barre el contorno y vuelve a la mano. La curva puede explicar el efecto a ambos lados que ya tiene Respiro. Evitar confundir el retorno con un segundo golpe. Alternativa para la futura lámina, una estrella de cuatro pliegues. No producir todavía, ni cambiar el nombre, la mecánica ni el vestuario.

## Inventario verificado

Se consultaron por ruta las fases 1 (solo cuatro propuestas), 2, 6 y 7 de [la lista original](../../encargo-5.json) en [60b9ecd](https://github.com/valdivix-coder/18Z/commit/60b9ecdcab97a844be199ee3ad7e01af829c8619). El inventario se actualizó con los dos originales recuperados de las 13:05. El CSV conserva medidas de plantilla, estado y SHA de los archivos presentes. Las 74 rutas no son el denominador del juego. Ninguno de los 12 cambios exclusivos de maestro añadió archivos dentro de arte/entregas. Los archivos privados sin subir quedan fuera del recuento.

| Grupo | Presentes | Lectura correcta |
|---|---:|---|
| Propuestas aprobadas | 4/4 | Las láminas de presentación ya están. No repetir caras. |
| Reportaje | 4/14 | Las dos capas de las 08:12 y las dos de las 13:05. Estas últimas esperan integración. |
| Poderes | 2/20 | Las dos hojas de La Mon. El juego también dibuja poderes por código. La lista incluye un churrasco obsoleto. No crear archivos ficticios para completar un contador. |
| Cuatro luchadores jugables | 0/36 | Nueve piezas por personaje. No habilitarlo con la propuesta recortada. |

## Pendientes previos sujetos a la prioridad vigente

1. **P01, aprobado.** Rayos y sus dos paletas confirmados. El siguiente montaje técnico lo realiza el integrador fuera de la rama de ilustración.
2. **1B, muestra lista.** [Montaje de las 13:05 y continuidad de Falsate en BCD](TELEVISION-1B.md). Esperar el visto bueno antes de integrar.
3. **En pausa.** Conservar la franja anterior de la Gran Fonda sin intervenirla hasta nueva indicación de Simón.
4. **Reportaje y ciudad.** Seguir por Congreso, La Moneda, Baquedano, estudio, cadena y carta de ajuste. Después interferencia, transmisiones, Alameda y diarios. Mantener el caso del agricultor en BCD y quiosco. Una escena por aprobación.
5. **Poderes de los ocho.** Verificar la integración de P01. A continuación Lanitas, Lluvia de billetes, Tarot y Guitarrazo, uno por entrega. Arbolito solo requiere verificar el nombre. La Mami espera decisión.
6. **Elenco nuevo, de a uno.** Orden propuesto según la numeración del encargo. Verificar hoja y marcha, agarres, poder y prueba jugable antes de abrir la siguiente carpeta. Usar la ampliación del selector solo cuando el primero esté completo. Preservar los ocho actuales y sus guardados.

| Orden | Referencia aprobada | Acción distintiva | Hojas finales presentes |
|---|---|---|---:|
| 1 | [La Soa Jané](soajane/propuesta.png) | Lanzamiento de guaguas de caricatura, sin daño visible a las guaguas. Celebra bailando. | 0/9 |
| 2 | [El Papito](papito/propuesta.png) | Pañales sucios. Esquiva silbando. | 0/9 |
| 3 | [La Abuela](abuela/propuesta.png) | Plumas rosadas. Carrera característica. | 0/9 |
| 4 | [La Fiera](fiera/propuesta.png) | Lanzamiento de gallina. Gallina blanca que regresa a su lado. | 0/9 |

### Nueve piezas por personaje

- **Grupo A.** Retrato en guardia 1024 × 1536, hoja de seis poses 1536 × 1024 y marcha de seis cuadros 1536 × 1024. Comprobar cara aprobada, proporciones junto a La Mon, apoyo de pies sin deslizamiento y guardia del selector.
- **Grupo B.** Torsos 3072 × 1024, brazos y agarres de 2048 × 1024 cada uno y piernas de bateo 3072 × 1024. Comprobar misma mano, dedos por delante del mango y contacto con objetos durante cambios de dirección.
- **Grupo C.** Poder 3072 × 1280 y objeto 2048 × 1024, ambos de ocho celdas. Pies en y 600 para el poder, impacto en la cuarta pose y continuidad entre la mano y el objeto. Comparar el último cuadro con guardia. Conservar las caras aprobadas.
- **Prueba previa a cada aprobación.** Revisar con `python3 herramientas/encargo.py revisar` y el filtro del personaje, además de `herramientas/hoja.py` según el encargo. Mostrar vista a escala móvil, límites y defectos. Tras integración por Claude, comprobar selector, marcha, puño, patada, agarre, poder, pausa y regreso. Solo entonces contar al luchador como jugable.

**Antecedente de P01, anterior a la recuperación del entorno.** La máquina de trabajo no inició. No se pudieron ejecutar las herramientas Python ni abrir el juego local. El esquema de Rayos es documentación de color y movimiento, ajena a las hojas de producción. No se ha tocado código, el tablero de producción, main ni Vercel.
