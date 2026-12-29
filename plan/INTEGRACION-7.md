# 18Z · Plan para meter el arte del encargo 7 al juego

**Estado (29 dic 2026): fase 1 dentro del juego (B153), 11 de 152 piezas, 7 %; falta terminar la regresión y publicarla en pruebas. La fase 2 espera el visto bueno de Simón.** El ilustrador entregó 157 de 163 piezas en `arte/encargo-5` (`cfb8fef`), con [su traspaso](https://github.com/valdivix-coder/18Z/blob/arte/encargo-5/arte/entregas/TRASPASO-CLAUDE-7.md), un índice pieza por pieza y sus huellas. Comprobado aquí: 160 huellas correctas, 157 medidas correctas, y su rama ya contiene la B152 sin tocar código.

**Qué cuenta para el porcentaje.** 152 piezas entran al juego. De las otras 5 entregadas, 4 son guías y una es la guitarra suelta de La Mon, en reserva (sus poses ya la traen). Una pieza cuenta solo cuando se ve en el juego y su fase pasó las pruebas. La lista está en [integracion-7.json](integracion-7.json) y el gráfico sale con `python3 herramientas/integracion.py salida.png`.

| Fase | Qué entra | Piezas | Suma |
|---|---|---:|---:|
| 1 ✓ | Los poderes que ya se juegan: Tarot (piloto), billetes, Lanitas y Rayos | 11 | 7 % |
| 2 | La primera impresión: banderas, comida, intro, portada y selección | 20 | 20 % |
| 3 | El día que se descompone: noticias, interferencia, Semanario, diarios y gestos | 30 | 40 % |
| 4 | La Alameda y sus zombies: fachadas, caos, vecinos, golpes | 17 | 51 % |
| 5 | Los jefes y los cierres de etapa | 7 | 56 % |
| 6 | Las Ramadas y la Gran Fonda | 14 | 65 % |
| 7 | Los cuatro luchadores nuevos, uno por uno, y la selección de doce | 53 | 100 % |

**Cada fase se cierra igual:** capturas de antes y después a tamaño de teléfono · pruebas propias y regresión completa · memoria medida · enlace de pruebas comprobado · informe con el gráfico · y consulta a Simón antes de seguir. La versión pública solo cambia con su permiso.

**Lo que no cambia:** daño, alcance, tiempos, controles, partidas guardadas, El Boris y su arbolito, el poder de La Mami y el final.

**El riesgo es la memoria del teléfono.** La Gran Fonda ya llega a 943 MB en WebKit y el tope del proyecto es 1.000. Convertidas a la mitad de tamaño, las 152 piezas pesan unos 13 MB de descarga y 420 MB abiertas, así que **nunca se abren todas juntas**: cada escena suelta la suya al salir, y se carga solo el luchador elegido. Si una fase pasa el tope, se achica o no entra.

**Decidido:** Simón aprobó los gestos de Tatán (pieza 120, entra en la fase 3).

**Por decidir (Simón):** El Boris en el último plano de la intro, donde salen siete de ocho · el repartidor y la vendedora de sopaipillas como zombies de la Alameda. Más adelante: la fachada de la Universidad Católica (fase 4), abrir las Ramadas y la Gran Fonda (fase 6), y abrir los cuatro luchadores para todos (fase 7).

**Faltan por dibujar (6):** gestos de La Tía Evelyn, El Toño, Pedrito, La Mami y Falsate, y la franja de entrada de La Mon. Mientras tanto queda lo de hoy.

**Para quien integre:** `main` tiene dos commits propios (B149 y B151, el logo de Neuralia). Chocan solo en los números de versión: gana el mayor.
