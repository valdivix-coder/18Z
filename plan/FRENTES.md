# 18Z · Plan hasta el final del Metro

**Desde el 29 de diciembre de 2026 (B161).** Simón: «vamos a terminar todo lo que no tenga que ver con ramada o gran fonda o final […] Quiero lograr una versión funcional de inicio hasta el final de la estación metro […] Y al finalizar la implementación de todo, me tienes que entregar el encargo para el modelo ilustrador para revisar todo». **Este orden manda sobre [INTEGRACION-7.md](INTEGRACION-7.md).**

**La meta:** cualquiera abre el juego, ve la intro, elige entre doce luchadores y juega de corrido la Alameda, la Línea 1, Los Héroes y la Línea 2, hasta un cierre que se entiende como el final de esta versión.

Los números salen de [frentes.json](frentes.json) y el gráfico, de `python3 herramientas/frentes.py salida.png`.

**Desde la B164 el plan va por etapas del juego**, a pedido de Simón: la intro, los personajes, la Alameda, el Metro y la revisión. Son las mismas tareas de antes, más tres nuevas (el agua, el rostro de La Fiera y la pantalla de selección) y lo que ya estaba hecho en la calle y en el Metro, que antes no se contaba. Contado como antes serían 16 de 28; así son 20 de 35. **El porcentaje es el mismo: 57 %.**

**B165:** se suman a la intro dos tareas, el montaje de 36,25 segundos y la prueba de reconocimiento con personas. Van 21 de 37: **57 %**. Con el encargo nº 11 son 21 de 38: **55 %**.

**B166:** la intro animada está en el juego. Van 22 de 38: **58 %**.

**B179 en revisión** · 23 de 38 tareas (61 %). Cuatro de los doce saludos ya se mueven por capas. La selección se cuenta una sola vez. El control de teléfono físico sigue en 5.3.

## Fase 1 · Intro y portada

| Tarea | Listo cuando |
|---|---|
| 1.1 La portada de siempre ✓ | Vuelve el cuadro original, con sus letreros pintados en la escena. Desde la B164 lleva el líquido verde entre los escombros |
| 1.2 El paneo por la Alameda ✓ | Vuelve completo, a 60 cuadros por segundo |
| 1.3 Más larga y al compás ✓ | 22,4 segundos, doce compases; cada corte cae en el uno de la música. Se salta con un toque |
| 1.4 Todos los luchadores ✓ | La presentación y el grupo salen de la lista de la selección: quien entra al juego entra a la intro solo |
| 1.5 Fluidez medida ✓ | 95 % de los cuadros en 16,8 ms o menos |
| 1.6 El agua, del río al título ✓ B164 | Quien ve la intro sin sonido cuenta la historia: botaron algo al río, la gente tomó esa agua y se convirtió. Falta la prueba con alguien que no conozca el juego: la hace Simón |
| 1.7 La intro de 36 segundos ✓ B165 | El montaje de Codex corre en el juego con su mezcla, y sale en video de la misma secuencia. Aprobada y publicada |
| 1.8 Prueba con personas | Tres personas que ven televisión chilena reconocen las doce caras sin pistas, en tres segundos. La lámina está en `arte/referencias/intro-pulso/ciega.jpg` |
| 1.9 Animación de la intro ✓ B166 | El volantín en un solo viaje, personas y luchadores que se mueven, y el agua que se vuelve título. [Encargo nº 11](../arte/ENCARGO-11.md), [notas](../arte/entregas/encargo-11/notas.md) |

## Fase 2 · Personajes y selección

| Tarea | Listo cuando |
|---|---|
| 2.1 La Soa Jané ✓ B159 · 2.2 El Papito ✓ B160 · 2.3 La Abuela ✓ B162 · 2.4 La Fiera ✓ B163 | Pelean, usan las seis armas, lanzan su poder y comentan las veinte páginas |
| 2.5 Franjas de poder · **sigue** | Al cargar el poder entra una franja con el retrato y el nombre, 0,6 segundos, sin tapar la pelea. Hay seis entregadas (`arte/entregas/franjas-poderes.json`): La Mon, Falsate, El Toño y Pedrito aprobadas; Tatán aprobado con los billetes en pesos y La Tía Evelyn pendiente de confirmación. Faltan seis |
| 2.6 El rostro de La Fiera | Se reconoce a quien caricaturiza, en sus 29 cabezas. Se ajustó la selección. Faltan siete hojas del [encargo nº 10](../arte/ENCARGO-10.md) |
| 2.7 La pantalla de selección ✓ B174 · ajuste B179 | Doce retratos, apoyos individuales y doce saludos de 1,1 s al iniciar ruta. Al continuar se omite la pose |
| 2.8 Repaso del elenco | Esquiva, agarre, caída y levantada sin saltos entre un dibujo y otro, en los doce |

La receta está en [LUCHADORES.md](LUCHADORES.md).

## Fase 3 · La Alameda

| Tarea | Listo cuando |
|---|---|
| La calle y sus lugares ✓ · Zombies y golpes ✓ B157 · Paco ✓ B158 · Noticieros, cambio de canal, Semanario y diarios ✓ B155 | |
| 3.1 Movimiento y sonido | Todo reportaje tiene algo vivo y un sonido propio, y nada se queda quieto más de dos segundos |
| 3.2 Los gestos de El Boris | Es el único que comenta con una sola cara. Faltan sus cuatro caras |
| 3.3 Repaso gráfico | Mirada cuadra por cuadra: nada flota, se corta, se repite de forma evidente ni se ve de otro estilo |
| 3.4 Tirones | Ninguna escena pasa de 20 ms en el 95 % de los cuadros del equipo de pruebas |

## Fase 4 · El Metro

| Tarea | Listo cuando |
|---|---|
| Estaciones y andenes ✓ B134 y B136 · Gente y hordas ✓ B137 · MC Zombie y el conductor ✓ B138 | |
| 4.1 Repaso gráfico | Línea 1, Los Héroes y Línea 2, con la misma vara que la Alameda |
| 4.2 Tirones | Lo mismo que 3.4, en el tren |
| 4.3 El cierre del Metro | Al terminar la Línea 2 se entiende que ahí acaba esta versión, sin una puerta cerrada ni un botón que no lleva a nada |
| 4.4 De punta a punta | Los doce terminan el recorrido completo, desde la portada, sin errores |

## Fase 5 · Revisión

| Tarea | Listo cuando |
|---|---|
| 5.1 Revisión de todo | Una lista de lo que se ve bajo el nivel del resto, con captura y lugar |
| 5.2 El encargo final | Un solo documento para el ilustrador con lo que salga de 5.1 |
| 5.3 Teléfono real | Simón confirmó la presentación de B174. Falta validar B179 y ejecutar «Medir este teléfono» durante tres minutos |

## El arte del ilustrador

| Entrega | Estado |
|---|---|
| Encargo 7, lo que ya se juega | 143 de 143 piezas montadas |
| Encargo 9, el agua en la intro | 13 de 13 montadas (B164) |
| La intro de 36 segundos (`intro-agua/pulso`) | 5 de 5 montadas (B165) |
| Franjas de poder | 6 entregadas, 0 montadas, 6 por dibujar |
| Billetes de Tatán en pesos | 2 hojas aprobadas, falta integrar |
| Encargo 10, el rostro de La Fiera | Muestra aprobada para el selector. Faltan 7 hojas para el resto del juego |
| Encargo 8, la selección | 6 capas montadas y 1 muestra de referencia. Además, 12 retratos, 12 saludos, 2 variantes de cuerpo y detalle del pañal |
| Saludos por capas (B179) | 4 de 12 con hoja de paso: `paso-abuela`, `paso-pedrito`, `paso-soajane`, `paso-eltono`, 40 cuadros cada una |
| Gestos de El Boris | Pedidos en el [encargo nº 12](../arte/ENCARGO-12.md). 4 caras |

## Pendiente, por decisión de Simón

**El final va a ser otro** (30 de diciembre): Simón quiere uno distinto al pensado, con el agua contaminada como centro. Todavía no lo cuenta: no escribir ni dibujar nada, y no revelar quién contaminó.

Las Ramadas, la Gran Fonda y el final. Sus catorce piezas de arte esperan en `arte/entregas/`. No se tocan hasta que él avise.

**Ya no hace falta** El Boris de espaldas para la intro ([pedido](../arte/PEDIDO-EL-BORIS.md)): el grupo del final ahora se arma con los retratos de todos.
