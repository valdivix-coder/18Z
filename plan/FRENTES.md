# 18Z · Plan hasta el final del Metro

**Desde el 29 de diciembre de 2026 (B161).** Simón: «vamos a terminar todo lo que no tenga que ver con ramada o gran fonda o final […] Quiero lograr una versión funcional de inicio hasta el final de la estación metro […] Y al finalizar la implementación de todo, me tienes que entregar el encargo para el modelo ilustrador para revisar todo». **Este orden manda sobre [INTEGRACION-7.md](INTEGRACION-7.md).**

**La meta:** cualquiera abre el juego, ve la intro, elige entre doce luchadores y juega de corrido la Alameda, la Línea 1, Los Héroes y la Línea 2, hasta un cierre que se entiende como el final de esta versión.

Los números salen de [frentes.json](frentes.json) y el gráfico, de `python3 herramientas/frentes.py salida.png`.

## Fase 1 · Intro y portada · B161

| Tarea | Listo cuando |
|---|---|
| 1.1 La portada de siempre ✓ | Vuelve el cuadro original, con sus letreros pintados en la escena y sin las dos banderas grandes. «Santiago resiste», «Chile no se rinde» y «Yo prefiero el caos» se leen enteros |
| 1.2 El paneo por la Alameda ✓ | Vuelve completo, a 60 cuadros por segundo |
| 1.3 Más larga y al compás ✓ | De 7,5 a 16,8 segundos; cada corte cae en el uno de la música. Se salta con un toque |
| 1.4 Todos los luchadores ✓ | La presentación y el grupo salen de la lista de la selección: quien entra al juego entra a la intro solo |
| 1.5 Fluidez medida ✓ | 95 % de los cuadros en 16,8 ms o menos |
| 1.6 El agua, del río al título | Pedida el 30 de diciembre. Quien ve la intro sin sonido cuenta la historia: botaron algo al río, la gente tomó esa agua y se convirtió. El ilustrador entregó la primera fase del [encargo nº 9](../arte/ENCARGO-9.md): el [guion](../arte/entregas/intro-agua/guion.png) y [el río](../arte/entregas/intro-agua/muestra-rio.png). Espera que Simón los apruebe. Los charcos y las alcantarillas ya tienen el verde del título (B162) |

## Fase 2 · Personajes y poderes

| Tarea | Listo cuando |
|---|---|
| 2.1 La Soa Jané ✓ B159 | Pelea, usa las seis armas, lanza su poder y comenta las veinte páginas |
| 2.2 El Papito ✓ B160 | Lo mismo, con Pañal sucio, y esquiva silbando |
| 2.3 La Abuela ✓ B162 | Lo mismo, con Plumita. Su esquiva es la corrida con los brazos hacia atrás |
| 2.4 La Fiera ✓ B163 | Lo mismo, con la gallina, que la espera a su lado |
| 2.5 Franjas de poder | Al cargar el poder entra una franja con el retrato y el nombre, 0,6 segundos, sin tapar la pelea. El ilustrador entregó cuatro (`arte/entregas/franjas-poderes.json`): La Mon y Falsate con diseño aprobado, El Toño y Pedrito por aprobar. Falta que Simón autorice el montaje |
| 2.6 Repaso del elenco | Esquiva, agarre, caída y levantada sin saltos entre un dibujo y otro, en los doce |

La receta está en [LUCHADORES.md](LUCHADORES.md).

## Fase 3 · Reportajes, video e interferencias

| Tarea | Listo cuando |
|---|---|
| 3.1 Noticieros ✓ · 3.2 Cambio de canal ✓ · 3.3 Semanario Paranormal ✓ · 3.4 Diarios ✓ (B155) | |
| 3.5 Repaso en movimiento y sonido | Todo reportaje tiene algo vivo y un sonido propio, y nada se queda quieto más de dos segundos |
| 3.6 Los gestos de El Boris | Es el único que comenta con una sola cara. Sus cuatro caras se piden en el encargo de la fase 5 |

## Fase 4 · De la Alameda al final del Metro

| Tarea | Listo cuando |
|---|---|
| 4.1 Zombies y golpes ✓ B157 · 4.2 Jefes ✓ B158 | |
| 4.3 Repaso gráfico de la Alameda | Mirada cuadra por cuadra: nada flota, se corta, se repite de forma evidente ni se ve de otro estilo |
| 4.4 Repaso gráfico del Metro | Lo mismo en Línea 1, Los Héroes y Línea 2 |
| 4.5 Tirones | Ninguna escena abierta pasa de 20 ms en el 95 % de los cuadros del equipo de pruebas |
| 4.6 El cierre del Metro | Al terminar la Línea 2 se entiende que ahí acaba esta versión, sin una puerta cerrada ni un botón que no lleva a nada |
| 4.7 De punta a punta | Los doce terminan el recorrido completo, desde la portada, sin errores |

## Fase 5 · Revisión y encargo

| Tarea | Listo cuando |
|---|---|
| 5.1 Revisión de todo | Una lista de lo que se ve bajo el nivel del resto, con captura y lugar |
| 5.2 El encargo para el ilustrador | Un solo documento, con el mensaje para copiar: la selección de fierro y asfalto ([ENCARGO-8.md](../arte/ENCARGO-8.md)), los gestos de El Boris y lo que salga de 5.1 |
| 5.3 Teléfono real | Simón aprieta «Medir este teléfono» en el suyo: tres minutos |

## Pendiente, por decisión de Simón

**El final va a ser otro** (30 de diciembre): Simón quiere uno distinto al pensado, con el agua contaminada como centro. Todavía no lo cuenta: no escribir ni dibujar nada, y no revelar quién contaminó.

Las Ramadas, la Gran Fonda y el final. Sus catorce piezas de arte esperan en `arte/entregas/`. No se tocan hasta que él avise.

**Ya no hace falta** El Boris de espaldas para la intro ([pedido](../arte/PEDIDO-EL-BORIS.md)): el grupo del final ahora se arma con los retratos de todos.
