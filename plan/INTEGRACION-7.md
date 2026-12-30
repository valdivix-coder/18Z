# 18Z · Plan para meter el arte del encargo 7 al juego

**Estado (30 dic 2026): 143 de 157 piezas dentro del juego, 91 %. Las fases 1 a 5, La Soa Jané, El Papito y La Abuela están publicadas para todos (B162); La Fiera, en el enlace de pruebas (B163). Las 14 que faltan son de las etapas cerradas. La fase 6 (etapas cerradas) queda pendiente hasta que Simón avise. El orden que manda ahora es el de [FRENTES.md](FRENTES.md).** El ilustrador entregó las 163 piezas en `arte/encargo-5` (`5a8b02a`), con su traspaso, un índice pieza por pieza y sus huellas. Las primeras 162 se midieron aquí, ninguna por corregir. La 126 y otras tres franjas de poder esperan que Simón autorice el montaje.

**Qué cuenta para el porcentaje.** 157 piezas entran al juego. De las otras 5 entregadas, 4 son guías y una es la guitarra suelta de La Mon, en reserva (sus poses ya la traen). Una pieza cuenta solo cuando se ve en el juego y su fase pasó las pruebas. La lista está en [integracion-7.json](integracion-7.json) y el gráfico sale con `python3 herramientas/integracion.py salida.png`.

| Fase | Qué entra | Piezas | Suma |
|---|---|---:|---:|
| 1 ✓ | Los poderes que ya se juegan: Tarot (piloto), billetes, Lanitas y Rayos | 11 | 7 % |
| 2 ✓ | La primera impresión: banderas, comida, intro, portada y selección | 20 | 20 % |
| 3 ✓ | El día que se descompone: noticias, interferencia, Semanario, diarios y gestos | 35 | 42 % |
| 4 ✓ | La Alameda y sus zombies: fachadas, caos, vecinos, golpes | 17 | 53 % |
| 5 ✓ | Los jefes y los cierres de etapa | 7 | 57 % |
| 6 | Las Ramadas y la Gran Fonda | 14 | 66 % |
| 7 | Los cuatro luchadores nuevos, uno por uno, y la selección de doce | 53 | 100 % |

**Cada fase se cierra igual:** capturas de antes y después a tamaño de teléfono · pruebas propias y regresión completa · memoria medida · enlace de pruebas comprobado · informe con el gráfico · y consulta a Simón antes de seguir. La versión pública solo cambia con su permiso.

**Lo que no cambia:** daño, alcance, tiempos, controles, partidas guardadas, El Boris y su arbolito, el poder de La Mami y el final.

**El riesgo es la memoria del teléfono.** Recorriendo todo el juego de una vez se llega a 900 MB en WebKit (el Metro; la Fonda, 876) y el tope del proyecto es 1.000. Convertidas a la mitad de tamaño, las 157 piezas pesan unos 13 MB de descarga y 420 MB abiertas, así que **nunca se abren todas juntas**: cada escena suelta la suya al salir, y se carga solo el luchador elegido. Si una fase pasa el tope, se achica o no entra.

**Decidido:** Simón aprobó los gestos y comentarios de los siete luchadores (119 a 125), y pedirle al ilustrador El Boris de espaldas para el final de la intro ([pedido](../arte/PEDIDO-EL-BORIS.md)). Pedrito es siempre compasivo, también con los zombies.

**Decidido (29 dic):** el repartidor y la vendedora de sopaipillas entran como zombies de la Alameda, y también la fachada de la Universidad Católica (fase 4).

**Por decidir (Simón):** pedir también los cuatro gestos de El Boris, el único que comenta con una sola cara. Más adelante: abrir las Ramadas y la Gran Fonda (fase 6), y abrir los cuatro luchadores para todos (fase 7).

**Para quien integre:** `main` tiene dos commits propios (B149 y B151, el logo de Neuralia). Chocan solo en los números de versión: gana el mayor.
