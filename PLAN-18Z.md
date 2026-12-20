# 18Z · Plan operativo

**Objetivo.** Conservar el ritmo del combate, la lectura en móvil y la identidad chilena al completar una única campaña en cuatro etapas. La ruta crítica es poder continuar la partida, llegar a Parque O’Higgins y ganar con todos los personajes habilitados salvo la excepción narrativa de El Toño.

## Arranque en un minuto

Desde la raíz, ejecuta `python3 herramientas/relevo.py`. Lee solo la ficha que devuelve, [AGENTS.md](AGENTS.md) y [CALIDAD.md](plan/CALIDAD.md). Si el comando falla, corrige el error que indica antes de elegir otra tarea. Sin Python, abre [FICHAS.md](plan/FICHAS.md) y usa el orden de las fichas de código con dependencias cerradas.

| Necesidad | Comando |
|---|---|
| Estado, siguiente tarea y pruebas | `python3 herramientas/relevo.py` |
| Dependencias y bloqueos | `python3 herramientas/relevo.py --lista` |
| Encargo concreto | `python3 herramientas/relevo.py --tarea C04` |
| Dispositivo o arte disponible | `python3 herramientas/relevo.py --canal dispositivo` o `--canal arte` |
| Revisar coherencia sin tocar el juego | `python3 herramientas/relevo.py --verificar` |
| Regenerar la lámina del tablero | `python3 herramientas/avance.py avance.png` |

## Corte verificado · Demo 05.4 · B61 · 664da19

El corte es una fotografía. Para el estado posterior manda la salida del comando. [Gráfico](avance.png) · [Informe para lector de voz](informe-05-4.txt) · [Narración](informe-05-4.mp3).

| Bloque | Tareas | Qué cubre |
|---|---:|---|
| Base y demo | 6/6 y 10/10 | Entrega, arranque, selector y combate. Ocho fichas, tres luchadores. |
| A · Dispositivos | 5/11 | Seis comprobaciones físicas pendientes. |
| B · Alameda | 9/9 | Cinco sectores, ocho oleadas, 23 bajas y salida a la Línea 1. |
| C · Metro | 2/7 | Vagón de Línea 1 y puertas. Los Héroes es el final temporal. |
| D · Ramadas | 0/7 | Acceso al parque, armas, reparto y arco. |
| E · Gran Fonda Gran | 0/6 | Banda, mesas, relevo de jefes y desenlaces. |

**32 de 56 tareas, 57,1 %.** B59 tenía 29 de 55. Se añadieron dos cierres de Metro y una tarea ya resuelta de activación de sonido con el primer gesto. Sobre las 55 anteriores corresponden 31 de 55. El peso es uniforme. Los ajustes de continuidad no suman puntos adicionales ni permiten inferir horas restantes.

## Decisiones para evitar rehacer trabajo

1. `#credits` abre la Campaña y decide el destino por personaje: con partida válida del Metro ofrece «CONTINUAR · LÍNEA 1» y deja «ALAMEDA» como acción explícita (R01, B62). El cruce desde la Alameda guarda la semilla de inmediato y pide confirmar si ya había un Metro guardado. Conservar el inicio manual de la Alameda, cubierto por `test-ruta`.
2. La Línea 1 implementa Baquedano, U. Católica, Santa Lucía, U. de Chile, La Moneda y Los Héroes (R02, B64; guardado v2 por ID de parada, v1 se sigue leyendo). Entre U. Católica y Santa Lucía un pasajero se levanta del asiento al 35 % del tramo y se combate con el tren en marcha (R03, B65); el resto de oleadas sigue con el tren detenido. La Línea 2 (C05) reutiliza esa física. Entre Toesca y Parque O’Higgins, al 40 % del tramo, hay un apagón (C07, B68): señal de 60 pasos, luz de emergencia de 90 y retorno de 30, con el tren en marcha. Una embestida del corredor apunta al carril del jugador con aviso largo (52 pasos, 64 con asistencia) y siempre hay salida: salir del carril, esquivar o saltar. Con movimiento reducido la luz es fija. El fondo se oscurece; suelo, siluetas, HUD y franja de carga no. El usuario pidió también combate en marcha. Corregir ambas brechas respetando los controles de partida y las puertas.
3. Los Héroes es una combinación y la etapa 2 se completa al **bajar en Parque O’Higgins** (C05, B67). La cadena es Alameda → Línea 1 → Combinación → Línea 2 → Ramadas (R04, B69: cuatro sectores de 1400 con la puerta a 750, grupos de 2, 3, 3 y 3; solo el arco, tras despejar el último grupo, paga bono y postal 3; aspecto PROVISIONAL, sin arte final; sitio reservado para tres recogidas por sector). El equipo (D03, B70) es un módulo compartido en `game/equipo.js`: la primera recogida se toma sola; sustituir pide E o el botón contextual; J usa el objeto y el especial se recupera soltando y volviendo a pulsar tras agotarlo. El terremoto da un cono de 245 con semiancho lineal de 14 a 48, pulsos de 6 de daño y 7 de empuje cada 12 pasos sobre los tres objetivos más próximos, durante 1200 pasos de juego equipado (la pausa no los gasta). La parrilla roja (D04, B71) usa el mismo módulo con `uso:'pulsar'`: dos choripanes al empezar, uno más cada 48 pasos hasta tres, y cada pulsación lanza uno (vuelo de 30 pasos, alcance 325, 24 de daño, altura 256·t·(1−t)); la parrilla va 72 unidades detrás y cambia de lado al girar, sin colisión, y sin choripanes espera la siguiente cocción sin retirarse. La bazuca de seis empanadas (D05, B72) también (`uso:'pulsar'` sin cocción): seis lanzamientos separados por 33 pasos como mínimo, vuelo recto a 9 por paso (540 por segundo), alcance 440, estalla ante el primer blanco o al alcance y hace round(46 − 22·radio/88) hasta radio 88 inclusive, una vez por víctima y sin dañar al dueño; los intentos prematuros no gastan munición y tras el sexto el proyectil sigue hasta estallar mientras vuelve el puño. D07 (B73) guarda la carga: el punto de control de cada sector despejado fotografía el equipo (versión, tipo, munición, tiempo, cocción y espera, en enteros acotados, sin objetos de la escena); perder una vida o recargar restituye ESA foto sin rellenar ni conservar lo gastado; un campo imposible tira solo la carga, nunca la salud ni el puntaje; las partidas sin equipo siguen válidas; cada personaje lleva la suya; y al cruzar el arco la carga viaja en la semilla del traspaso (`semillaDeTraspaso`) mientras los proyectiles en vuelo se desechan. E01 (B75): la banda de cueca (pandero, guitarra y acordeón sobre el escenario, con el letrero por encima para no taparlo) y doce parejas que bailan detrás de las mesas se dibujan al compás del RELOJ MUSICAL: el tema `fonda` es un 6/8 de 1,5 s por compás, 16 compases (bucle de 24 s), acentos en las corcheas 0 y 3 y el motivo re, la, fa, mi en los compases 0, 4, 8 y 12, de lo que `test-fonda` lee la partitura y la duración real del mp3. `demo.js` pasa `route.tema` desde el reloj del audio si el tema suena (aunque el sonido esté silenciado) y desde pasos fijos si no; la pausa conserva la fase y no duplica la música. Nada de esto toca el piso de combate (y ≥ 381); en modo reducido la pose queda quieta y legible. El receptor real se verificó al cerrar R05 (B74): las Ramadas continúan a la Gran Fonda (`game/fonda.js`, interior PROVISIONAL en cinco sectores puerta, pista, mesas, escenario y grieta; grupos 4/4/3/3 con reserva y máximo tres activos; corredor libre de 70; control previo a la grieta guardado por ID de sector; corazón +30 hasta 100 y elección de una de tres armas, consumos marcados y sin duplicar; `bono:false`, `sigue:null`: se detiene explícitamente como prueba, sin victoria, bono ni postal) y recibe la carga saneada (`Equipo.sanear`) con el combo histórico; `VIAS` en `demo.js` resuelve por ID y un valor desconocido no abre nada. Solo la Alameda y la Línea 2 tienen `bono`: pagan 1000 + 5 × salud y postal, una vez y solo tras bajar por la puerta derecha de Parque O’Higgins (`salidaManual`); esperar dentro del tren no concede nada y en destino no hay oleada. Bajar en Los Héroes o cruzar la combinación no pagan bono ni victoria. Las líneas comparten la física con `trenDe(cfg)` y solo cambian de datos. Una canción en el álbum o una ficha en el selector no acreditan una etapa ni un luchador jugable.
4. Las fichas de arte y dispositivos avanzan en paralelo cuando existen insumos. No esperar a cuatro luchadores nuevos para probar rutas con los tres actuales. La matriz completa de armas sí necesita siete. Falzate queda como octava ficha. Usar los nombres activos en `PERSONAJES`, incluida La Tía Evelyn.
5. Al abrir una fase nueva, conectar primero entrada, salida y recuperación de partida. Después, mecánicas y contenido. Una prueba limitada a la creación interna del escenario no sustituye el recorrido desde la portada.

## Cómo mantener el conteo

- La única lista de estados numéricos es `PLAN` en `herramientas/avance.py`. Las coordenadas A06, C04, etc. son la posición de la tarea dentro de su bloque, empezando en 01. Mantén el orden. Al cerrar una, cambia únicamente su 0 por 1 y añade en el tercer campo el nombre de una suite de la ficha sin extensión (por ejemplo `test-metro`) o la ruta a evidencia física anonimizada. Nunca edites el porcentaje.
- Las fichas R son reparaciones e integración. No agregarlas como tareas puntuables. Para cerrarlas añade al final de la ficha una línea que empiece por `Evidencia `, seguida de la ruta entre acentos graves y la comprobación exacta. Ejemplo de sintaxis para R01 una vez resuelta, ``Evidencia `pruebas/test-metro.py` Campaña ofrece continuar el Metro``. La ruta debe existir y contener la comprobación. Al cerrar R01 actualizar el aviso de portada en README y la prioridad del gráfico. Los cortes históricos se conservan. No cerrar por haber redactado la ficha.
- Si una tarea ya cerrada deja de cumplir su criterio, reabrirla, anotar el fallo y restaurar la ficha si faltaba. Reabrir las dependientes que hayan dejado de funcionar. No hacer pasar un cambio de alcance por avance. Si se autoriza otra tarea, documentar el nuevo denominador, actualizar las fichas y las validaciones de alcance.
- Regenerar el gráfico cuando cambien los datos o la versión, y comprobarlo a tamaño de teléfono. En informes sucesivos preservar los cortes anteriores. Redondear una sola vez a un decimal, usar coma en español. Redactar el informe de voz sin tablas, con números en palabras, pendientes reales y el siguiente objetivo.

## Entrega de cada ciclo

Indica la revisión de partida y la versión final, la ficha resuelta, pasos para probarla, prueba que antes fallaba, resultados del conjunto completo, cambios de puntuación del plan, evidencia visual o física disponible, riesgos y ficha siguiente. Si hay bloqueo, escribe el requisito específico y qué alternativa independiente quedó lista. Para la próxima sesión se puede copiar [este texto](plan/PROMPT.txt).

[Plan anterior hasta B59](plan/historico/plan-hasta-B59.md) · [Notas de implementación hasta B61](plan/historico/notas-hasta-B61.md)
