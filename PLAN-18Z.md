# 18Z · Plan maestro de desarrollo

**Próximo trabajo.** El orden propuesto y lo que tiene que decidir Simón están en [ESTRATEGIA.md](plan/ESTRATEGIA.md). Los refuerzos ya hechos, en [REFUERZOS.md](plan/REFUERZOS.md); los cuatro luchadores en pausa, en [EN-PAUSA.md](plan/EN-PAUSA.md). Lo que diga `python3 herramientas/relevo.py` manda sobre este párrafo.

[Auditoría y casos de fallo](plan/ESTABILIDAD.md) · [Esquema gestual](plan/GESTOS.md) · [Historia y Alameda interactiva](plan/HISTORIA.md) · [Fichas](plan/FICHAS.md) · [Instrucción para el modelo ejecutor](plan/PROMPT.txt)

## Arranque en un minuto

Desde la raíz, ejecuta `python3 herramientas/relevo.py`. Lee la ficha que devuelve, su sección de detalle, [AGENTS.md](AGENTS.md) y [CALIDAD.md](plan/CALIDAD.md). Si el comando falla, corrige el error que indica antes de elegir otra tarea. Sin Python, abre [FICHAS.md](plan/FICHAS.md) y usa el orden de las fichas de código con dependencias cerradas.

| Necesidad | Comando |
|---|---|
| Estado, siguiente tarea y pruebas | `python3 herramientas/relevo.py` |
| Qué se hizo, trampas medidas y pendientes | [plan/TRASPASO.md](plan/TRASPASO.md) |
| Dependencias y bloqueos | `python3 herramientas/relevo.py --lista` |
| Encargo concreto | `python3 herramientas/relevo.py --tarea R06` |
| Dispositivo o arte disponible | `python3 herramientas/relevo.py --canal dispositivo` o `--canal arte` |
| Revisar coherencia sin tocar el juego | `python3 herramientas/relevo.py --verificar` |
| Regenerar la lámina del tablero | `python3 herramientas/avance.py avance.png` |

## Corte auditado · Demo 05.4 · B78 · dfa3a34

**55 de 61 tareas acreditadas, 90,2 %** (corte B145). Quedan las seis mediciones en teléfono. Las cuatro etapas están pintadas, y desde B138 las dos últimas quedan cerradas al público mientras se desarrollan (`ETAPAS_LISTAS`); nada de eso mueve el porcentaje, que cuenta reglas hechas. Cuatro luchadores en pausa están fuera de la cuenta ([EN-PAUSA.md](plan/EN-PAUSA.md)). Las fichas de integración R01–R17 están cerradas y se informan aparte. Este porcentaje usa pesos iguales y no estima horas ni estabilidad en móviles. Actualizar documentos no completa una fase. [Tablero de la compilación](avance.png). El informe sonoro B61 es histórico.

| Bloque | Avance | Lo que hay y lo pendiente |
|---|---:|---|
| Base y demo | 6/6 y 10/10 | Ocho jugables. Cuatro en pausa: en el selector sale solo su nombre |
| A · Dispositivos | 5/11 | A06–A11 requieren iPhone y Android reales, incluida la vuelta de segundo plano |
| B · Alameda | 9/9 | Cinco sectores, once oleadas y seis pantallas cerradas entre medio (B145), 72 bajas, Paco Zombie y bajada al Metro. R13–R17 cerradas; historia nueva en B106 (plan/vispera/PLAN.md) |
| C · Metro | 8/8 | Ambas líneas, combinación, apagón, La Mami, El Boris y el jefe final: MC Zombie, el conductor y la frenada |
| D · Ramadas | 7/7 | Fiesta, equipo, Tatán, La Tía Evelyn y las armas en los siete cuerpos |
| E · Gran Fonda Gran | 6/6 | Banda, mesas, los dos duelos, la victoria y el final alternativo |
| F · Refuerzos | 4/4 | Diarios y noticieros (B128), casco de minero con lingotes y armas de 30 segundos, el que baila en la Alameda y los chinchineros en las Ramadas (B131). Diseño y fases en [REFUERZOS.md](plan/REFUERZOS.md) |

**Base comprobada.** En la revisión de partida, las 23 suites locales existentes aprobaron 1.324 comprobaciones con Chromium. No se reprodujo en el teléfono del usuario. Las condiciones de fallo del análisis estático se convierten en pruebas nuevas antes de modificar el producto. Hasta entonces no atribuir una causa única ni comunicar que los incidentes se resolvieron.

## Orden de entrega

| Orden en el canal de código | Objetivo y salida |
|---|---|
| 1 · R06, R07 | Soltar todas las entradas interrumpidas. Una intención válida por transición. No modificar la jugabilidad mientras se aísla el fallo |
| 2 · R08, R09, R10 | Recuperar carga y guardado, versión instalada coherente y regresiones permanentes. R10 es requisito para E04 y para abrir las funciones nuevas |
| 3 · R11, R12 | Movimiento libre y combate gestual opcional. Comparar con botones y certificar en aparatos antes de cambiar el valor inicial |
| 4 · R13, R14 | La señal del 17 de septiembre, el kiosco y la primera prueba con cajas, bolsas y teles. R13 es independiente de R11–R12 una vez cerrado R10 |
| 5 · R15, R16, R17 | Armas improvisadas, blindado opcional, continuidad y postal. Exigir recorrido completo con y sin exploración |
| 6 · E04, E05, E06 | Continuar los jefes y desenlaces. Si falta arte para una integración, tomar la primera ficha independiente con requisitos satisfechos. E06 exige además D06 |
| 7 · F01 a F04 | Las fases de [REFUERZOS.md](plan/REFUERZOS.md), una a la vez |

En paralelo pueden verificarse A06–A11 y prepararse C01, C02, D01, D02 y D06 según recursos y dependencias. Falsate sigue como octava ficha. Si reaparece un incidente crítico, reabrir el caso correspondiente antes de ampliar la campaña. No confundir una prueba automatizada aprobada con la validación de la versión instalada.

## Contratos vigentes que debe conservar el ejecutor

### Entrada y continuidad

- `#credits` abre campaña. `SEL.choose` resuelve por ID de personaje el control válido más avanzado en el orden Fonda, Ramadas, Línea 2, combinación, Línea 1 y Alameda. Preservar la opción explícita de Alameda y la práctica aislada. El traspaso guarda la semilla del nuevo tramo y confirma antes de reemplazar un destino existente. Ver R08, caso V5, para el intervalo aún desprotegido entre resultado y traspaso.
- Desde B64 la Línea 1 recorre Baquedano, Universidad Católica, Santa Lucía, Universidad de Chile, La Moneda y Los Héroes hacia San Pablo. Leer v1 y conservar v2 por ID de parada. Un pasajero se levanta al 35 % del tramo Universidad Católica–Santa Lucía. Las puertas se abren solo con tren detenido. Los Héroes y su pasillo no pagan bono.
- Línea 2 usa la física de `trenDe(cfg)`. Al 40 % de Toesca–Parque O’Higgins, aviso de 60 pasos, emergencia de 90 y retorno de 30. La embestida anuncia su carril 52 pasos, 64 con asistencia. Conservar salida por cambio de carril, esquiva o salto, y luz fija con movimiento reducido. El jugador debe bajar por la derecha para cerrar la etapa 2.
- En B78 hay tres cierres con bono de 1000 + 5 × salud y postal, al bajar en Baquedano, al bajar en Parque O’Higgins y al cruzar el arco de las ramadas. Cobrar una vez. Un destino desconocido debe dejar la escena intacta.

### Ramadas y equipo

- Cuatro sectores de 1400 unidades con puerta a 750. Grupos de 2, 3, 3 y 3. En `game/equipo.js` la primera recogida es automática y la sustitución pide E o el botón contextual. J usa el objeto. Para recuperar el especial después de agotarlo hay que soltar y volver a pulsar.
- Terremoto con espuma de granadina. Cono de 245, semiancho lineal de 14 a 48, pulsos de 6 de daño y 7 de empuje cada 12 pasos sobre los tres más próximos durante 1200 pasos equipados. Pausa no consume tiempo.
- Parrilla roja a 72 unidades detrás, sin colisión. Dos choripanes iniciales, uno cada 48 pasos, capacidad tres. Una pulsación lanza uno durante 30 pasos, alcance 325, daño 24 y altura 256 × t × (1 − t). Al vaciarse espera la cocción.
- Bazuca de seis empanadas. Separación mínima 33 pasos, velocidad 9 por paso, alcance 440. Estalla ante el primer blanco o al alcance. Daño redondeado de 46 − 22 × distancia / 88 hasta radio 88 inclusive, una vez por víctima y sin dañar al dueño. Un intento prematuro no consume carga. La última empanada sigue volando cuando vuelve el puño.
- D07 conserva equipo por héroe en cada control despejado. Guardar versión, tipo, munición, tiempo, cocción y espera en enteros acotados. Una carga inválida no arruina el control. Perder vida y recargar restituyen esa foto, sin recarga gratis. `semillaDeTraspaso` transmite la carga a la fonda, nunca los proyectiles en vuelo.

### La Gran Fonda Gran

- Interior con puerta, pista, mesas, escenario y grieta. Grupos de 4, 4, 3 y 3, reserva y máximo tres enemigos activos. Control previo a la grieta por ID de sector. Corazón +30 hasta 100, elección de arma y consumos únicos.
- E01. Doce parejas y banda de pandero, guitarra y acordeón detrás del corredor. Tema `fonda` en 6/8, 1,5 s por compás, 16 compases y 24 s de bucle. Acentos en corcheas 0 y 3. Motivo re–la–fa–mi en compases 0, 4, 8 y 12. `route.tema` sigue el reloj musical o pasos fijos si no está disponible. Pausa conserva fase. Movimiento reducido mantiene pose fija.
- E02. Ocho mesas, dos por sector fuera del corredor. `via.golpeMesa` opcional, daño acumulado de 18 para marcar y 36 para romper, un impacto por ataque. Sin puntos, bajas ni bloqueo de oleada. Corredor libre mínimo 70, 86 con mesas rotas. `safe.mesas` guarda por ID conocido valores de 1 a 36 en `fotografiar` desde `checkpoint`.
- E03. Solo `eltono` en campaña muestra «FINAL ALTERNATIVO» antes de confirmar. `Fonda.duelo` decide antes de crear rivales. Ver u omitir las tres frases produce un registro de derrota en `safe.desenlace`, cero jefes, sin victoria ni bono, postal «Nuevo intento». El final queda en su historial, aparte de las victorias.
- En cualquier etapa comprobar entrada, salida y reanudación desde portada. La canción del álbum, la mera presencia de una ficha o una función interna no acreditan el recorrido.

## Cómo mantener el conteo

- La única lista de estados numéricos es `PLAN` en `herramientas/avance.py`. Las coordenadas A06, C04, etc. son la posición de la tarea dentro de su bloque, empezando en 01. Mantén el orden. Al cerrar una, cambia únicamente su 0 por 1 y añade en el tercer campo el nombre de una suite de la ficha sin extensión (por ejemplo `test-metro`) o la ruta a evidencia física anonimizada. Nunca edites el porcentaje.
- Las fichas R son reparaciones e integración. No agregarlas como tareas puntuables. Para cerrarlas añade al final de la ficha una línea que empiece por `Evidencia `, seguida de la ruta entre acentos graves y la comprobación exacta. R01 ya usa ``Evidencia `pruebas/test-metro.py` Campaña ofrece continuar el Metro``. La prueba debe pertenecer a las suites de la ficha y contener esa comprobación exacta. Al cerrar una ficha actualizar la siguiente prioridad del plan y del relevo. Los cortes históricos se conservan. No cerrar por haber redactado la ficha.
- Si una tarea ya cerrada deja de cumplir su criterio, reabrirla, anotar el fallo y restaurar la ficha si faltaba. Reabrir las dependientes que hayan dejado de funcionar. No hacer pasar un cambio de alcance por avance. Si se autoriza otra tarea, documentar el nuevo denominador, actualizar las fichas y las validaciones de alcance.
- Regenerar el gráfico cuando cambien los datos o la versión, y comprobarlo a tamaño de teléfono. En informes sucesivos preservar los cortes anteriores. Redondear una sola vez a un decimal, usar coma en español. Redactar el informe de voz sin tablas, con números en palabras, pendientes reales y el siguiente objetivo.

## Entrega de cada ciclo

Indica la revisión de partida y la versión final, la ficha resuelta, pasos para probarla, prueba que antes fallaba, resultados del conjunto completo, cambios de puntuación del plan, evidencia visual o física disponible, riesgos y ficha siguiente. Si hay bloqueo, escribe el requisito específico y qué alternativa independiente quedó lista. Para la próxima sesión se puede copiar [este texto](plan/PROMPT.txt).

[Plan anterior hasta B59](plan/historico/plan-hasta-B59.md) · [Notas de implementación hasta B61](plan/historico/notas-hasta-B61.md)
