# 18Z · Plan para meter el arte del encargo 7 al juego

**Estado (29 dic 2026): fases 1 y 2 dentro del juego (B154), 31 de 157 piezas, 20 %, en el enlace de pruebas. La fase 3 espera el visto bueno de Simón.** El ilustrador entregó 162 de 163 piezas en `arte/encargo-5` (`9702179`), con su traspaso, un índice pieza por pieza y sus huellas. Comprobado aquí: 162 medidas, ninguna por corregir. Falta una sola: la franja de entrada de La Mon (126).

**Qué cuenta para el porcentaje.** 157 piezas entran al juego. De las otras 5 entregadas, 4 son guías y una es la guitarra suelta de La Mon, en reserva (sus poses ya la traen). Una pieza cuenta solo cuando se ve en el juego y su fase pasó las pruebas. La lista está en [integracion-7.json](integracion-7.json) y el gráfico sale con `python3 herramientas/integracion.py salida.png`.

| Fase | Qué entra | Piezas | Suma |
|---|---|---:|---:|
| 1 ✓ | Los poderes que ya se juegan: Tarot (piloto), billetes, Lanitas y Rayos | 11 | 7 % |
| 2 ✓ | La primera impresión: banderas, comida, intro, portada y selección | 20 | 20 % |
| 3 | El día que se descompone: noticias, interferencia, Semanario, diarios y gestos | 35 | 42 % |
| 4 | La Alameda y sus zombies: fachadas, caos, vecinos, golpes | 17 | 53 % |
| 5 | Los jefes y los cierres de etapa | 7 | 57 % |
| 6 | Las Ramadas y la Gran Fonda | 14 | 66 % |
| 7 | Los cuatro luchadores nuevos, uno por uno, y la selección de doce | 53 | 100 % |

**Cada fase se cierra igual:** capturas de antes y después a tamaño de teléfono · pruebas propias y regresión completa · memoria medida · enlace de pruebas comprobado · informe con el gráfico · y consulta a Simón antes de seguir. La versión pública solo cambia con su permiso.

**Lo que no cambia:** daño, alcance, tiempos, controles, partidas guardadas, El Boris y su arbolito, el poder de La Mami y el final.

**El riesgo es la memoria del teléfono.** La Gran Fonda ya llega a 943 MB en WebKit y el tope del proyecto es 1.000. Convertidas a la mitad de tamaño, las 157 piezas pesan unos 13 MB de descarga y 420 MB abiertas, así que **nunca se abren todas juntas**: cada escena suelta la suya al salir, y se carga solo el luchador elegido. Si una fase pasa el tope, se achica o no entra.

**Decidido:** Simón aprobó los gestos de Tatán (120), y según el traspaso del ilustrador también los de La Mon, La Tía Evelyn, El Toño, Pedrito y La Mami (119, 121-124). Entran en la fase 3, con los veinte comentarios propios de cada uno. Pedrito es siempre compasivo, también con los zombies.

**Por decidir (Simón):** los gestos y comentarios de Falsate (125), para la fase 3 · El Boris de espaldas en el último plano de la intro, donde salen siete de ocho · el repartidor y la vendedora de sopaipillas como zombies de la Alameda (fase 4). Más adelante: la fachada de la Universidad Católica (fase 4), abrir las Ramadas y la Gran Fonda (fase 6), y abrir los cuatro luchadores para todos (fase 7).

**Para quien integre:** `main` tiene dos commits propios (B149 y B151, el logo de Neuralia). Chocan solo en los números de versión: gana el mayor.
