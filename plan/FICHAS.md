# 18Z · Fichas de ejecución

La primera línea de cada ficha indica canal, requisitos y suites de partida. Un guion significa que no hay dependencia. El orden fija la prioridad dentro del canal. Los identificadores R describen correcciones necesarias fuera del porcentaje. A, C, D, E y F remiten a la posición exacta de cada tarea en el tablero. No cambiar el título de una sin actualizar el otro.

En cada ficha, convierte «Aceptar» en comprobaciones observables antes de implementar. Si una ficha tiene varios pasos, hazlos en orden y conserva un punto de retorno tras cada prueba. No marques avances parciales. Todas heredan las reglas de CALIDAD.md.

**Corte B78.** R01–R05 ya tienen evidencia. Empezar con R06. R06–R10 protegen estabilidad, R11–R12 incorporan gestos y R13–R17 amplían la experiencia de Alameda. Son integraciones sin puntos adicionales. Leer solo la sección indicada de [estabilidad](ESTABILIDAD.md), [controles](GESTOS.md) o [historia](HISTORIA.md). Las suites de cabecera son la base que se debe ampliar. No prueban todavía los casos nuevos.

## R01 · Continuar el Metro desde la portada tras recargar
código | - | test-metro test-ruta test-inicio test-gestos test-seleccion

**Resultado.** El jugador que ya entró al Metro puede cerrar la aplicación y retomar su estación con el mismo personaje. Es la primera tarea porque una campaña más larga amplifica el coste de perder el acceso a una partida.

**Archivos.** `inicio.html` en `#credits`, `SEL.choose`, `SEL.entrar` y `salir`. `demo.js` en `Arena.open` y el traspaso de `#retry`. `game/metro.js` en `load/save/create`. Pruebas en `pruebas/test-metro.py` y `test-ruta.py`.

1. Reproducir con el fragmento de [CASO-R01.md](CASO-R01.md). En B61 la clave es válida y Campaña muestra «INICIAR RUTA». Al entrar se obtienen tres vidas y cero puntos en la Alameda.
2. Dentro del selector de campaña, resolver el destino al seleccionar cada héroe. Si tiene un control válido de Metro, ofrecer «CONTINUAR · LÍNEA 1» como acción principal y «ALAMEDA» como alternativa independiente. Mantener el CTA de portada, la práctica, el álbum y el acceso rápido. En ausencia de Metro, respetar la ruta actual. No persistir un destino global.
3. Pasar `'metro'` a `Arena.open` al continuar. Al cruzar desde la Alameda guardar de inmediato la semilla antes de la primera pelea. Si ya existe otra partida de Metro de ese héroe, ofrecer continuarla o confirmar el reemplazo. Al cancelar, mantener ambas. No borrar otras claves.
4. Probar tras recarga real, sin llamar a `SEL.entrar('metro')` ni a `Arena.open` desde la prueba. Conservar la comprobación existente de volver a empezar la Alameda mediante la acción explícita.
5. Si falla el almacenamiento, mantener la sesión en memoria y mostrar «SIN GUARDADO LOCAL». No anunciar persistencia. Evitar un quinto botón en portada.

**Aceptar.** Pedrito, estación Santa Lucía de L1, dos vidas, 63 de salud, 29 bajas, 4850 puntos, mejor racha 7, asistencia registrada y tiempo de al menos 80 s antes de recibir daño. Alternar con La Mon sin guardado y volver. Una clave rota no bloquea la Alameda. Doble toque no crea dos partidas. Probar también la primera estación con cero combates del Metro. La confirmación de una campaña nueva no cambia la práctica.

Evidencia `pruebas/test-metro.py` Campaña ofrece continuar el Metro

## R02 · Incluir La Moneda en Línea 1 y preservar guardados
código | R01 | test-metro test-ruta test-medicion

**Archivos.** `game/metro.js` en `map`, `load`, `save`, `travel`, dibujo del indicador y progreso. Revisar `demo.js` en `resolveRoute` y el último control.

**Pasos.** Añadir La Moneda entre U. de Chile y Los Héroes con una oleada de dos caminantes. Dividir el tramo final de 1040 en 520 y 520. Mantener 3420 de largo, el orden de oleadas previas y las tres puertas. Identificar las paradas por ID estable al persistir. Si se introduce v2, leer v1 cuando falte v2, mapear índice antiguo 4 a `heroes` y escribir v2 antes de retirar v1. No interpretar el antiguo índice 5 inválido como una estación válida. No guardar un índice fuera de rango al completar el viaje.

**Aceptar.** Posiciones acumuladas 0, 660, 1560, 2380, 2900 y 3420. El antiguo índice 4 reaparece en Los Héroes, el nuevo ID de La Moneda en 2900. Probar guardados previos, corruptos y sin permisos. Actualizar las dos expectativas antiguas de cinco estaciones explicando el cambio, conservar los límites de bucles, las dos invariantes de puertas y la misma dificultad en las otras cinco paradas.

Evidencia `pruebas/test-metro.py` el antiguo indice 4 reaparece en Los Heroes

## R03 · Combate dentro del túnel
código | R02 | test-metro test-combate test-fisica test-ruta

**Archivos.** `game/metro.js` en `travel`, `wave` y `pista`. `demo.js` en `resolveRoute`, `reinforce` y muerte. B61 vacía el pasillo antes de arrancar. El guion pide también combate en marcha.

**Pasos.** En el primer prototipo, en el tramo U. Católica a Santa Lucía, levantar un pasajero zombi del asiento central al cruzar el 35 % del tramo. Marcar una única aparición por viaje y conservar su estado en pausa. El movimiento del tren y el bloqueo de salida son independientes. Continuar la marcha. Si sigue vivo al frenar, esperar detenido y con puertas cerradas antes de recibir al grupo del andén. Anunciar el peligro con gesto y sonido. No generar enemigos a través del vidrio. Reiniciar el evento y el puntaje juntos al repetir el tramo desde un control anterior.

**Aceptar.** Con velocidad positiva hay un enemigo atacable y cero entradas por puertas. Pausa antes y después del umbral, derrota, reintento y juego a 30, 60 y 120 Hz conservan una aparición y una recompensa como máximo. Mantener tres rivales activos como máximo. La cámara del túnel no empuja al héroe ni deja la parada sin abrir.

Evidencia `pruebas/test-metro.py` una unica aparicion por viaje, incluso con el pasajero muerto

## C04 · Combinación en Los Héroes
código | R03 | test-metro test-ruta test-transiciones test-sw

**Archivos.** `game/metro.js`, `demo.js` en `descend`, `#retry`, `via` y carga, `inicio.html` en selector, `identidad.js` en postales.

**Pasos.** Reemplazar el final provisional por un pasillo lateral con flecha, símbolo y rótulo «L2 · Hospital El Pino». Cambiar rojo a amarillo. Incorporar dos caminantes y un corredor. Usar el ciclo de campaña con un punto de control de combinación. Ampliar el registro de escenarios y resolverlos por ID en apertura, reintento y cambio de héroe. Evitar que un valor desconocido reinicie la Alameda. Cargar el arte de destino antes de abandonar la escena actual. Si L2 todavía falta, terminar con «Combinación lista · Fin de la prueba» sin victoria ficticia.

**Aceptar.** Dejar el vagón, vencer tres enemigos y cruzar una vez. El traspaso conserva los datos de campaña. Cero bonos de etapa, cero postales de victoria y cero llamadas a la victoria final en Los Héroes. Recargar en el pasillo, pausar en el cambio y recuperar tras fallo de carga sin salto de etapa, duplicación ni pantalla negra.

Evidencia `pruebas/test-metro.py` sin victoria ficticia: cero bono, cero postal, cero victoria final

## C05 · Línea 2 hasta Parque O'Higgins
código | C04 | test-metro test-ruta test-audio test-transiciones

**Archivos.** Compartir la física del tren de `game/metro.js` con datos de línea independientes. Revisar `demo.js`, guardado, selector y `identidad.js`.

**Pasos.** Los Héroes L2 → Toesca → Parque O’Higgins, sentido Hospital El Pino. Propuesta de tramos 0, 840, 780. Embarcar dos caminantes al salir, un pesado y un corredor en Toesca. En destino, despejar el vagón y habilitar el descenso por la derecha. Conservar los límites del pasillo, señalización amarilla con «L2», ventanas frías, aviso de freno y timbre de apertura. Diferenciar el control de Los Héroes L1 del de L2.

**Aceptar.** Desde portada hasta el andén con los tres luchadores. Dos ciclos sin puertas abiertas en movimiento, llegada sin oleada infinita, cuenta de vidas correcta al morir y reintentar en Toesca. Una sola transición de victoria, un bono de 1000 + 5 × salud restante y postal 2 solo tras salir. Nada de eso se concede por esperar dentro del tren. Comprobar el botón de continuación aunque aún falte la etapa 3.

## C07 · Apagón con esquiva y salida libre
código | C05 | test-metro test-combate test-fisica test-inicio test-audio

**Archivos.** `game/metro.js` en el túnel, `demo.js` en aviso, golpe y salida, `inicio.html` en audio.

**Pasos.** Una falla entre Toesca y Parque O’Higgins al 40 %. Señal de 60 pasos, luz de emergencia 90 y retorno suave 30. Conservar suelo, siluetas, sombra, icono, HUD y franja de carga. Usar la embestida existente si está disponible. Ofrecer salida hacia el carril libre. Con movimiento reducido dejar una luz fija. No usar destellos blancos repetidos.

**Aceptar.** Sin sonido se puede anticipar y evitar el golpe. La pausa congela el evento. Con asistencia, sin asistencia y con esquiva en recarga queda una maniobra posible. Cero daño durante el descenso. La salida y la postal se producen una vez, incluso tras un segundo toque.

Evidencia `pruebas/test-metro.py` la pausa congela el evento y al seguir retoma donde iba

## C08 · Metro: MC Zombie, conductor y frenada
código | C07 R18 | test-cabina test-metro test-combate test-fisica test-audio test-transiciones

**Archivos.** Reglas y dibujo en `game/jefes.js`, que hoy atiende solo a la Gran Fonda. Entrada, control previo y salida en `game/metro.js` y `demo.js`. Diseño completo, frases y arte en [ENCARGO-ZOMBIS](../arte/ENCARGO-ZOMBIS.md), sección «El jefe del Metro».

**Pasos.** MC Zombie, 420 de salud. Aparece en Línea 2, entre Toesca y Parque O’Higgins, cuando vuelve la luz del apagón de C07. Aplicar [la secuencia de cabina](CABINA.md) para mantener el tren en marcha tras C07. R03 sigue vigente fuera de este tramo. Callar el motor o bajarlo con `A.rodar` para que se oigan sus rimas. Ciclo de 420 pasos: 54 de aviso, 90 de rimas, 48 de aviso del bajo, 12 de golpe del parlante, 126 de acople (expuesto) y 90 de respiro. Las rimas son ondas que recorren dos de los tres carriles; nunca el libre, que no es el que ocupa quien juega. El bajo se evita saltando o a más de 150 unidades. Fuera del acople recibe la mitad del daño. Bajo 210 llama hasta dos pasajeros por ciclo. Reusar `Jefes.libreDe`, la barra y el control previo de E04 y E05.

**Aceptar.** Todo aviso deja una maniobra posible con y sin asistencia, reaccionando tarde. La pausa congela el ciclo. Un guion lo vence con los ocho luchadores sin perder más de dos vidas. Vencido MC Zombie, caminar a la cabina, derrotar al conductor en 60 s y pulsar FRENAR. Solo entonces el tren llega una sola vez, con un solo bono y una sola postal. Recargar en la pelea vuelve al inicio del jefe, no a Toesca. Un guardado antiguo en `parque` sigue siendo válido. Con movimiento reducido las ondas se leen sin parpadeo; sin sonido, los avisos se ven.

## R04 · Conectar el parque con las ramadas
código | C07 | test-ruta test-metro test-transiciones test-inicio

**Archivos.** Nuevo escenario en `game/`, registro de rutas, guardado por héroe, música y postal. Usar el contrato de CALIDAD. Añadir `test-ramadas.py` al corredor y a la guía de pruebas.

**Pasos.** Cuatro sectores de 1400 unidades con puerta a 750 de cada inicio. Salida del Metro, entrada al parque, feria de volantines y comida, arco de la Gran Fonda Gran. Grupos iniciales de dos, tres, tres y tres. Reutilizar caminante, pesado y corredor. Ubicar humo y rueda detrás del jugador, vendedores asustados fuera del combate, guirnaldas sobre el HUD jugable y papeles en los bordes. Reservar espacio para tres recogidas. Sin arte final, probar con módulos locales y declarar el aspecto provisional.

**Aceptar.** Las cuatro puertas se cruzan con o sin armas. Avanzar, retroceder y volver no repite oleadas. Solo el arco tras despejar el último grupo concede bono y postal 3. Reanudar en el tercer sector conserva la partida. La nueva suite comprueba campaña y el modo de práctica aislado.

Evidencia `pruebas/test-ramadas.py` solo el arco, tras despejar el ultimo grupo, concede la victoria de la etapa 3

## D03 · Terremoto con espuma de granadina
código | R04 | test-ruta test-combate test-fisica test-inicio test-ramadas

**Archivos.** Módulo compartido de equipo, `demo.js`, controles, escenario del parque y prueba de ramadas.

**Pasos.** Primera recogida automática al tocarla. Para sustituir, E o botón contextual de 48 px. J usa el objeto mientras está equipado, K y la esquiva siguen libres. Conservar el especial al soltar y volver a pulsar tras agotarlo. Mochila, manguera, centro marfil y borde rosado. Cono de 245, semiancho lineal desde 14 hasta 48. Duración de 1200 pasos de juego equipado. Mantener J aplica 6 de daño y 7 de empuje cada 12 pasos a los tres objetivos más próximos.

**Aceptar.** Con blancos fijos, 120 pasos continuos producen diez pulsos y 60 de daño por objetivo alcanzado. Cuarto blanco y objetivo a espaldas, cero. Pausa no consume tiempo. No tapar rostro ni aviso de ataque. Agotar restaura el control de puño.

## D04 · Parrilla roja
código | D03 | test-ruta test-combate test-fisica test-inicio test-ramadas

**Archivos.** Equipo y prueba de ramadas. **Pasos.** Delantal blanco «I ♥ PARRILLERO», parrilla con dos ruedas 72 unidades detrás. Sin colisión. Comienza con dos choripanes, suma uno cada 48 pasos hasta tres. Cada pulsación lanza uno en 30 pasos, alcance 325, daño 24, altura 256 × t × (1 − t) con t de 0 a 1. La sombra sigue el suelo. Si no queda ninguno, esperar la siguiente cocción sin retirar el equipo.

**Aceptar.** Agotar, esperar 47 pasos sin reposición y comprobar una al paso 48 desde reiniciar el reloj. Altura máxima 64 al paso 15. Al girar se invierten carro y siguiente tiro. No invertir las letras. La parrilla no atora una puerta ni golpea al dueño. Pausa detiene cocción y proyectil.

## D05 · Bazuca de seis empanadas
código | D03 | test-ruta test-combate test-fisica test-inicio test-ramadas

**Archivos.** Equipo y prueba de ramadas. **Pasos.** Tubo corto de cobre, empanada con repulgue dorado, contador visible. Seis lanzamientos. Separación mínima de 33 pasos, velocidad 540 por segundo y alcance 440. Estallar ante primer blanco o alcance. Daño redondeado de 46 − 22 × radio / 88 hasta radio 88 incluido. El dueño queda excluido.

**Aceptar.** A distancia 0, 44, 88 y 89 producir 46, 35, 24 y 0. Un solo impacto por víctima y disparo. Intentos prematuros no gastan munición. Tras el sexto, conservar el proyectil hasta estallar y devolver el puño sin un séptimo tiro.

## D07 · Guardar la carga al cruzar el arco
código | D03 D04 D05 | test-ruta test-combate test-sw test-inicio test-ramadas

**Archivos.** Guardado del parque, traspaso y equipo. **Pasos.** Guardar versión, tipo, munición, tiempo, cocción y espera en enteros acotados, sin objetos de la escena. Restituir el control previo al perder vida. Desechar proyectiles en vuelo al dejar el nivel. Las partidas anteriores sin equipo siguen válidas. Rechazar campos imposibles sin invalidar la salud o el puntaje válidos.

**Aceptar.** Probar arco sin equipo, cuatro tiros restantes, parrilla vacía a un paso de cocer y un segundo de chorro. Recargar y reintentar no rellena munición, no cobra bono adicional y no transfiere el equipo a otro héroe. Verificar el receptor real al cerrar R05.

## R05 · Entrar a la Gran Fonda Gran
código | D07 | test-ruta test-combate test-transiciones test-sw test-fonda

**Archivos.** Escenario de interior, registro de rutas, equipo y guardado. Añadir `test-fonda.py` y registrarla. **Pasos.** Cuatro grupos de 4, 4, 3 y 3 con reserva y máximo tres activos a la vez. Corredor libre de 70 unidades. Conservar equipo y combo histórico. Crear control previo a la grieta. Ofrecer corazón que suma 30 hasta 100 y una elección de arma antes del duelo. Marcar consumos y no duplicar recompensas.

**Aceptar.** Entrar con cada equipo y sin equipo. Al limpiar la pista conservar el control. Hasta que haya jefe, detenerse explícitamente como prueba sin victoria, bono ni postal final. Cambiar de héroe y regresar no borra el control.

Evidencia `pruebas/test-fonda.py` el receptor descarta una carga imposible SIN tirar salud, puntaje, bajas ni vidas

## E01 · Banda de cueca completa
código | R05 | test-audio test-fisica test-estable test-fonda

**Archivos.** Interior, audio y prueba de fonda. **Pasos.** Pandero, guitarra y acordeón al fondo. Parejas bailando detrás de mesas, faroles y banderines. Reutilizar el motivo de cuatro notas descrito en CALIDAD. Sincronizar acentos desde el reloj musical y conservar fase al pausar. Si no hay audio, mantener el pulso visual con pasos fijos. Mantenerse en segundo plano durante los avisos.

**Aceptar.** Una toma de 20 s con sonido y otra en silencio. La banda se identifica, no cubre ataques y el cambio a pausa no duplica la música al volver. El modo reducido conserva poses legibles. Probar bucle y reapertura.

## E02 · Mesas rompibles
código | R05 | test-ruta test-combate test-fisica test-fonda

**Archivos.** Interior y prueba de fonda. **Pasos.** Dos mesas fuera del paso central en cada sector. Acumular 36 de daño por mesa usando los mismos impactos, pasar una vez de intacta a dañada y rota. Sin daño al público. Las astillas son cosméticas. Persistir el estado al cerrar el control.

**Aceptar.** Dos puños rompen una mesa, un impacto no se repite por cuadro. Con todas intactas existe paso libre de 70. Con todas rotas no hay barreras invisibles. Ninguna suma bajas ni mantiene el bloqueo de oleada.

## E03 · Salida especial del Toño
código | E01 E02 | test-seleccion test-ruta test-transiciones test-fonda

**Archivos.** Selector, grieta, parte y registros de campaña. **Pasos.** Avisar «Final alternativo» al elegir a El Toño en campaña. Evaluar el ID `eltono` antes de crear un jefe. Usar la viñeta de la sección 14 de la guía, sin emblemas ni personajes de terceros. El desenlace es una derrota narrativa. Permitir cambiar de luchador y conservar el control anterior. No cambiar práctica.

**Aceptar.** Ver y omitir la secuencia deja cero jefes, cero bono de victoria y un solo desenlace alternativo. El aviso está ausente en práctica. Reintentar con La Mon sigue la ruta normal. No transferir suplantando el ID del guardado anterior.

## R06 · Liberar dirección y ataques al perder un contacto
código | - | test-inicio test-gestos test-combate test-estable test-ramadas

**Archivos.** `demo.js` en `move`, `press`, `release`, `clearInput`, `pause` y los manejadores finales. Empezar en `pruebas/test-inicio.py` con dos dedos en La Moneda. Leer el protocolo común y R06 de [ESTABILIDAD](ESTABILIDAD.md).

**Pasos.** Primero aislar el error de captura y el final fuera del elemento. Después resolver dueño por fuente, liberación idempotente y limpieza de la cola de equipo. Conservar controles y velocidades actuales. No implementar gestos nuevos en esta ficha.

**Aceptar.** I1–I5 en ambas manos. Eje en cero al siguiente paso, otro dedo intacto, inmediato cambio de dirección al estar libre, sin disparos tras pausa, sin caducar un contacto legítimo sostenido 10 s. Adjuntar fallo de partida y aserción que lo cubre.

Evidencia `pruebas/test-inicio.py` la dirección opuesta se acepta en el primer paso libre

## R07 · Evitar salidas involuntarias y reanudación durante la carga
código | R06 | test-gestos test-inicio test-seleccion test-transiciones test-audio

**Archivos.** `inicio.html` en `alTocar`, `onTap`, `SEL` y teclado. `demo.js` en `message`, `resume`, `#retry` y navegación. Aplicar la tabla R07 de [ESTABILIDAD](ESTABILIDAD.md).

**Aceptar.** N1–N4. Cancelar VOLVER conserva el selector. Enter durante una descarga retardada no abre una pelea prematura. Un contacto produce una transición como máximo. Siguen funcionando audio, lector, teclado, botones reales y dos pulsaciones nuevas deliberadas.

Evidencia `pruebas/test-gestos.py` un arrastre de mas de 12 px, aunque acabe dentro del boton, no confirma

## R08 · Recuperar pantalla y traspaso sin mezclar partidas
código | R07 | test-transiciones test-inicio test-estable test-ruta test-metro test-ramadas test-fonda

**Archivos.** `demo.js` en `load`, `open`, `loop`, `draw`, `descend` y `traspaso`. `inicio.html` en selector y panel de recuperación, `demo.css`. Guardados en `game/` solo en lo que exija V5. Seguir [ESTABILIDAD](ESTABILIDAD.md) en dos cortes verificables, V1–V4 y luego V5.

**Aceptar.** Un intento vencido o de otro héroe jamás sustituye la escena actual. Error gráfico y red colgada tienen salida visible. Un solo bucle al reanudar. Recuperar resultado al cerrar entre bono y traspaso en los tres cierres. Guardado, bono y reemplazo confirmado conservan su semántica.

Evidencia `pruebas/test-transiciones.py` sin recibo se CONSERVA el control previo

## R09 · Mantener una versión coherente en el juego instalado
código | R08 | test-sw test-inicio test-ruta chk-icono

**Archivos.** `sw.js`, `pruebas/test-sw.py` y solo si afecta el paquete, `herramientas/sellar.py`. Seguir R09 de [ESTABILIDAD](ESTABILIDAD.md).

**Aceptar.** S1–S4 con aplicación anterior en uso. Paquete íntegro con y sin red, documento fallido recuperado, actualización incompleta descartada, sin reclamar la partida viva. No limpiar almacenamiento del usuario.

Evidencia `pruebas/test-sw.py` una pieza con contenido incorrecto descarta la instalacion y queda la anterior entera

## R10 · Convertir los incidentes en regresiones permanentes
código | R09 | test-inicio test-gestos test-medicion test-transiciones test-estable test-fisica test-sw test-estabilidad chk-matriz

**Archivos.** Suites de R06–R09 y medición local de `inicio.html`. Seguir protocolo común y R10 de [ESTABILIDAD](ESTABILIDAD.md). Sin servicios externos de registro.

**Aceptar.** Matriz I, N, V y S repetible, con comprobaciones que distingan las causas y verifiquen la recuperación. 100 secuencias de dedos, 30 navegaciones y 20 interrupciones por mano sin incidentes. Una regresión crítica bloquea seguir. Registrar A11 por separado, nunca certificar teléfonos con emulación.

Evidencia `pruebas/test-estabilidad.py` secuencias de dedos por mano sin incidentes

## R11 · Movimiento libre con el pulgar
código | R10 | test-pulgar test-inicio test-gestos test-fisica test-estable test-combate

**Archivos.** `demo.js`, `inicio.html` y `demo.css`. Aplicar [GESTOS · R11](GESTOS.md). Mantener el modo en el arnés hasta R12 para evitar ofrecer un esquema incompleto. No introducir un acceso de prueba en producción.

**Aceptar.** Ancla en cualquier punto permitido, histéresis 8/5 px, saturación 36 y arrastre de origen a 44. Dos propietarios independientes al cruzarse, sin deriva, botones clásicos y teclado intactos. Verificar dimensiones y secuencias de la guía.

Evidencia `pruebas/test-pulgar.py` R11 mismo desplazamiento a 30 60 y 120 Hz

## R12 · Combatir sin buscar botones
código | R11 | test-gestos test-inicio test-combate test-ramadas test-fisica test-audio test-clasificador

**Archivos.** `demo.js` en entrada, ataque, ayuda y equipo. `inicio.html` y `demo.css` en pausa y preferencia de mano. Seguir [GESTOS · R12](GESTOS.md). Integrar el movimiento de R11.

**Aceptar.** Una intención por gesto, fronteras y desempates de la tabla, patada aérea, asistencia, recuperación, agarre y las tres armas. Botones por defecto y retorno sin perder partida. La evaluación con personas y A11 condicionan promover el esquema, no su disponibilidad opcional.

Evidencia `pruebas/test-clasificador.py` las mismas intenciones al mismo paso en 568x320, 640x360 y 844x390, ambas manos

## R13 · La transmisión del 17 y el Kioskito
código | R10 | test-portada test-inicio test-ruta test-rotulos test-audio test-transiciones test-historia

**Archivos.** `inicio.html`, `demo.css`, `demo.js` y `game/stages.js`. Seguir el guion, fechas, titulares y audio en [HISTORIA · R13](HISTORIA.md).

**Aceptar.** El arranque sigue siendo jugable desde el primer cuadro de campaña. Omitir conserva destino y control, no repite prólogo ni duplica ataque. Siete portadas ficticias legibles, pista de ruta incluso sin audio y continuidad hasta Baquedano. Comprobar material ausente antes de cerrar.

**Reemplazada en B106** por [La Víspera](vispera/PLAN.md): los textos de introducción pasan a pantallas de lectura con el juego detenido y el destino solo lo revela el papel.

Evidencia `pruebas/test-historia.py` el aviso del vendedor sigue siendo de dos mitades y no inmoviliza

## R14 · Romper cajas, bolsas y televisores de BCD
código | R13 | test-ruta test-fonda test-combate test-fisica test-estable test-decorado

**Archivos.** `game/stages.js`, `demo.js` y pruebas de campaña. Conservar el contrato de mesas de `game/fonda.js`. Seguir [HISTORIA · R14](HISTORIA.md). En esta ficha implementar M01–M05 y B01, reservar los ID de armas para R15 y R16.

**Aceptar.** Un contacto por ataque y objeto, una recompensa por ID. Tope $1.600, sin alterar puntaje ni bajas. Prueba con muerte y recarga, fotografía coherente, compatibilidad con control antiguo y objetos opcionales que jamás bloquean el avance.

Evidencia `pruebas/test-decorado.py` UN contacto por ataque y objeto

## R15 · Bate, letrero y semáforo portátiles
código | R12 R14 | test-ruta test-combate test-gestos test-fisica test-ramadas test-metro test-armas

**Archivos.** `game/stages.js`, `game/equipo.js` y `demo.js`. Integrar K01, S01 y P01 con [HISTORIA · R14–R15](HISTORIA.md) y la pista contextual de [GESTOS](GESTOS.md).

**Aceptar.** Dos contactos para desprender la pieza. Usos 5, 3 y 2. Un solo desgaste por ataque que contacta. Se puede rechazar, cambiar o agotar. Restaurar exactamente el último control y no transportar el arma al vagón. Sin cambios en las comidas.

Evidencia `pruebas/test-armas.py` un solo desgaste por ataque que contacta

## R16 · Blindado zombi y bastón recuperable
código | R15 | test-ruta test-combate test-fisica test-audio test-inicio test-blindado

**Archivos.** `game/stages.js`, `game/equipo.js` y `demo.js` en generación, guardia, baja y botín. Aplicar [HISTORIA · R16](HISTORIA.md).

**Aceptar.** Solo si se soltó el semáforo antes de la puerta, sustituir un pesado de plaza. Mismo total de bajas y límite de tres. Aviso evitable, asistencia, máximo un premio P02 y seis usos. Sin arma de fuego en este corte.

**Cambiada en B106.** Por decisión de Simón deja de ser opcional: es Paco Zombie, jefe fijo de Metro Baquedano. Ver [La Víspera](vispera/PLAN.md).

Evidencia `pruebas/test-blindado.py` solo la plaza lo recibe

## R17 · Verificar la ruta completa y la postal
código | R16 | test-ruta test-metro test-ramadas test-fonda test-transiciones test-inicio test-sw test-continuidad

**Archivos.** `identidad.js`, `demo.js` y pruebas de ruta, postal y continuidad. Aplicar [HISTORIA · R17](HISTORIA.md) hasta el límite jugable vigente. Reservar la resolución musical final para E06.

**Aceptar.** Recorrido clásico y exploración con tres héroes, ambos esquemas, postal optativa, descarga y cancelación sin duplicar bono. Una misma señal enlaza las cuatro etapas. Conservar la salida alternativa y la parada anterior a los jefes hasta que estos existan.

Evidencia `pruebas/test-continuidad.py` la postal se descarga como PNG

## R18 · Zombis propios de cada lugar
código | R17 | test-zombis test-metro test-ramadas test-fonda test-ruta test-marcha

**Archivos.** `game/zombis.js` (quién, dónde, con qué reglas), `herramientas/zombi.py`, `demo.js` al nacer y dibujar un rival. Pedido de Simón del 22 dic: huaso, china y curado con garrafa en la Gran Fonda; flaites, hombre y mujer, en las ramadas; escolares y señoras con bolsas en el Metro. Se turnan entre lugares, salvo los trajes típicos, que solo salen en la Gran Fonda.

**Aceptar.** Todos los de la casa salen en cada partida. Ningún traje típico fuera de la Gran Fonda en 40 partidas. Un dibujo cambia el aspecto y ninguna regla. Sin dibujo, o si falla la carga, sale el zombi de siempre y la pelea no espera. Los dibujos los pide `arte/ENCARGO-ZOMBIS.md`.

Evidencia `pruebas/test-zombis.py` en 40 partidas, ningún traje típico sale de la Gran Fonda

## E04 · Relevo del Emperador al 50 %
código | E03 R10 | test-combate test-fisica test-ruta test-audio test-jefe

**Archivos.** Máquina de estados del jefe, control previo y prueba de fonda. **Pasos.** Para el resto del reparto, 600 de salud. Ciclo de 480 pasos con 54 de aviso, 36 de carga, 144 de exposición de medallas y 246 de reagrupación. Máximo dos agentes. Fuera de exposición recibe un cuarto del daño redondeado, mínimo uno. Al cruzar 300, fijar 300, limpiar agentes, ataques, reservas y proyectiles, dejar un corazón de 30 e iniciar un único relevo. Usar diálogo satírico como ficción de la guía 13.

**Aceptar.** Probar 301 menos 1, 301 menos 46 y dos daños simultáneos. Cada caso produce un relevo, un corazón y ninguna victoria. El jugador no recibe daño durante el diálogo. Al recargar usar el control previo de forma consistente.

## E05 · Al omitir el diálogo solo Lucía ataca
código | E04 | test-transiciones test-combate test-audio test-fisica test-lucia

**Archivos.** Relevo, segundo jefe, entrada y prueba de fonda. **Pasos.** Usar una única función idempotente de cierre de escena. La Vieja Lucía entra con 850 de salud. Orden inicial de ataques, tres sacos con sombra, hasta dos seguidoras y fuego con 66 pasos de aviso y 132 de recuperación. Bajo 340 invertir orden de sacos y fuego. Liberar un carril en cada aviso. Al entrar, el primer jefe y sus eventos quedan inactivos.

**Aceptar.** Comparar al primer paso jugable la escena completa, omisión al inicio, al medio, al final y doble toque. Mismo estado, salud y audio, sin agente residual. Con pausa, reanudación y asistencia se percibe el aviso. A 341 y 339 comprobar ambos patrones.

## E06 · Victoria y final oscuro con registros separados
código | E05 D06 | test-final test-ruta test-inicio test-transiciones test-audio test-sw

**Archivos.** Parte, persistencia, `identidad.js` y pruebas de fonda. **Pasos.** Solo llegar a cero de salud de la última jefa adjudica victoria. Cerrar una vez, separar historial de victoria, derrota y desenlace alternativo. Mostrar postal de intento o victoria según el registro. Conservar «Mi postal» y descarga local sin envío automático.

**Aceptar.** Siete recorridos, seis victorias posibles y un final alternativo. Derrota ordinaria sin victoria. Repetir, recargar y pulsar dos veces sin duplicar premio. Verificar ambas dimensiones de PNG y que el nombre, lugar, modo y puntaje concuerdan. Probar con y sin soporte de compartir.

**Cierre (B127).** `test-final`, con ocho luchadores: siete victorias y el final alternativo del Toño. La victoria se concede y se guarda en el paso en que Lucía llega a cero (`adjudica`), antes de la fiesta: cortar en la fiesta, en los noticieros o en el resultado la retoma sin otro bono. Tres cuentas aparte por luchador en `game/finales.js` (`18z.finales.v1.`), unidas por `finId`; repetir el mismo cierre no suma. Decisiones propias: la partida terminada se suelta y «OTRA VEZ» pasó a «JUGAR DE NUEVO», que empieza en la Alameda; el final visto queda en el selector como VER FINAL; si los dos caen en el mismo paso vale la victoria. De paso: perder en el Metro o las ramadas mostraba MI POSTAL y el botón no hacía nada; ahora da la postal de intento.

## C01 · La Mami jugable
arte | - | chk-arte test-reparto test-seleccion test-guardia test-combate test-ruta test-metro test-poderes

**Archivos.** Reparto, atlas, capacidad, voz y pruebas de personaje según CALIDAD. **Pasos.** Confirmar recursos de combate suministrados y permitidos para `lamami`. Mantener acento turquesa. Rol de control de espacio. Especial propuesto «Respiro» que interrumpe preparaciones a ambos lados con 18 de daño dentro de 155 de radio, sin curación y sin alterar la recarga común.

**Aceptar.** Matriz de alta completa. Una interrupción por objetivo en radio. Un blanco fuera no recibe efecto. Conservar los poderes de los tres iniciales. Mientras falte material dejar la ficha visible en reserva.

**Cierre (B103).** `test-poderes`: 18 a ambos lados dentro de 155 (elipse de 155 × 55, con la profundidad), sin empuje ni cura, misma recarga. Decisión propia, no de la ficha: quien respira no empieza otro ataque en 1,5 s; sin eso, con 18 de daño el poder no valía la pena. Campaña completa con botones y gestos en `test-continuidad`, Metro en `test-metro`. Voz: la de La Mon, más grave, hasta tener una propia.

## C02 · El Boris jugable
arte | C01 | chk-arte test-reparto test-seleccion test-guardia test-combate test-ruta test-metro test-poderes

**Archivos.** Mismo proceso de alta con `elboris`. **Pasos.** Acento naranja. Rol de potencia frontal. Especial propuesto «Portazo» de 60 de daño al primer objetivo a 180 de frente, profundidad de 33 y 12 pasos adicionales de recuperación del especial. No modificar el puño común.

**Aceptar.** Probar ambos sentidos, fila de dos rivales y rival detrás. Solo recibe daño el primero de frente. Matriz de alta completa. La habilidad de un héroe no contamina al siguiente.

**Cierre (B105).** `test-poderes`: 60 solo al primero de frente hasta 180, fondo 33, ambos sentidos, sin tocar al segundo ni a la espalda; 12 pasos más de recuperación únicamente en el especial. Decisión propia: empuja 60 al alcanzado, y se dibuja como una puerta que se cierra. Voz provisional.

## D01 · Tatán jugable
arte | C02 | chk-arte test-reparto test-seleccion test-guardia test-combate test-ruta test-metro test-poderes

**Archivos.** Mismo proceso de alta con `tatan`. **Pasos.** Acento oro. La aureola es decorativa y queda fuera de la colisión. Especial propuesto «Destello» con dos pulsos de 18 de daño separados por 15 pasos, en radio 135. Con movimiento reducido sustituir el destello por contorno fijo.

**Aceptar.** Altura de pies y cuerpo sin incluir aureola. Dos impactos como máximo por blanco. No duplicar bajas, no atacar tras abandonar la arena. Matriz de alta completa.

**Cierre (B107).** `test-poderes`: dos golpes de 18 a ambos lados dentro de 135, el segundo a los 15 pasos y nunca un tercero; no duplica bajas ni sobrevive a un reinicio. La aureola se mide sobre cada dibujo en la carga (`preparaCorona`) y no cuenta para el cuerpo. Voz provisional.

## D02 · La Tía Evelyn jugable
arte | D01 | chk-arte test-reparto test-seleccion test-guardia test-combate test-ruta test-metro test-poderes

**Archivos.** Mismo proceso de alta con `tiaevelyn`. **Pasos.** Acento violeta. Especial propuesto «Barrido» de arco bajo frontal con 30 de daño, alcance 205 y profundidad de 45. Rompe la guardia una vez. No renombrar la ficha ni cambiar la posición de las demás manualmente.

**Aceptar.** Matriz de alta completa. Probar escudo, corredor y rival a la espalda. La grilla termina en ocho fichas, siete luchadores habilitados y Falsate en reserva.

**Cierre (B107).** `test-poderes`: 30 a todos los de frente hasta 205, fondo 45, ambos sentidos. Decisión propia: además los bota siete décimas (`bota`), salvo a jefes, y se dibuja como una escoba; sin eso el poder era peor que el de El Toño en todo. Voz provisional.

## D06 · Las tres armas en los siete cuerpos
código | C01 C02 D01 D02 D03 D04 D05 | test-reparto test-combate test-inicio test-fisica test-equipo

**Archivos.** Puntos de anclaje del equipo por héroe y prueba de ramadas. **Pasos.** Ajustar mochila, boca de bazuca, manos, delantal y arrastre según el atlas. No escalar el personaje para hacer calzar un arma. La silueta del rostro queda libre y el texto nunca se refleja.

**Aceptar.** 7 × 3 × 2 = 42 combinaciones de héroe, objeto y orientación. Capturar contacto y giro en profundidad 381, 421 y 467. Comprobar origen de disparo, alcance, agotamiento y pausa. Con tres luchadores solo hay una prueba parcial. No cerrar hasta verificar siete.

**Cierre (B108).** `test-equipo`: las 42 combinaciones a las tres profundidades, el rostro libre en todas, y también las cuatro armas de la calle. Los puntos de apoyo no se escriben: `mide` (demo.js) los saca de cada dibujo en la carga, así que un luchador nuevo se viste solo. El dibujo de las tres armas se rehízo en `game/armas.js`. Las reglas (daño, alcance, tiempos) no cambiaron.

**Ajuste (B109).** Pedido de Simón: letrero y semáforo como los de la calle y a dos manos, iconos de comida y manos que tomen de verdad. `test-equipo` acredita, en los siete, quieto, usando, caminando un ciclo entero y saltando: cada mano a menos de 1,6 de su empuñadura; el puño atravesado sobre lo que toma; la muñeca dentro de su rango; los puños a la vista, sin nada encima; la pieza asomando por los dos lados del puño; los codos sin saltos; los brazos sin estirarse más de 10 %; el rostro libre; y la punta adelante cuando cae el daño. Alcance, daño y tiempos, iguales.

**Ajuste (B110).** Bateo y manguera según la referencia real. `test-equipo` suma: la mano de atrás siempre arriba y juntas; antebrazos sin cruzarse a más de un puño de las manos; guardia al hombro de atrás; brazos en V en el contacto; punta arriba a la salida; cadera, tronco, manos y punta en ese orden; el arma no cambia de largo en el espacio; la mano de atrás en la manguera; la mochila de los hombros a la cintura; el terremoto baja a la vista hasta vaciarse.

## A06 · Cinco arranques fríos y cinco calientes en iPhone
dispositivo | - | test-medicion test-inicio test-estable

**Archivos.** Copia de `plan/mediciones.csv` en un informe de pruebas. **Pasos.** iPhone físico, Safari e instalación en pantalla de inicio. Seguir protocolo de CALIDAD con cinco pares frío/caliente por condición de sonido.

**Aceptar.** Veinte filas con versión, equipo, condiciones, tiempos, cadencia y errores. Registrar los fallos. Esta ficha acredita el muestreo. Los umbrales se cierran aparte.

## A07 · Lo mismo en un Android de gama media
dispositivo | - | test-medicion test-inicio test-estable

**Archivos.** Misma plantilla. **Pasos.** Android físico de gama media con Chrome instalado como aplicación. Repetir el mismo protocolo de A06 e incluir una corrida adicional de un minuto con movimiento reducido.

**Aceptar.** Veinte inicios registrados y corrida reducida separada. Anotar modelo, sistema, frecuencia de pantalla, versión de Chrome y modo. No extrapolar del emulador.

## A08 · Póster antes de 1,5 s, medido en aparato
dispositivo | A06 A07 | test-portada test-medicion

**Archivos.** Registros de A06 y A07 con tiempos de vídeo o traza. **Pasos.** Medir desde apertura hasta el primer cuadro en que el póster sea identificable. FCP solo contextualiza la lectura.

**Aceptar.** Menos de 1500 ms en todas las muestras válidas de ambos equipos en la red del protocolo. Mostrar mediana, peor caso y número de fallos por equipo y condición. Una celda vacía o una medición solo de FCP no acredita el póster.

## A09 · Pelea en menos de 3 s, medido en aparato
dispositivo | A06 A07 | test-inicio test-medicion

**Archivos.** Registros de A06 y A07. **Pasos.** Usar acceso rápido con el mismo héroe y recursos ya cargados. Medir desde toque hasta primer cuadro que acepta entrada. Registrar por separado la lectura de `MEDIDA.pelea`.

**Aceptar.** Menos de 3000 ms en todos los arranques calientes. Documentar el peor caso. Si un permiso, error o doble toque impide entrar, registrar fallo y repetir tras corregirlo.

## A10 · 60 fps en gama media, 30 en modo reducido
dispositivo | A07 | test-medicion test-fisica test-estable

**Archivos.** Trazas y tabla Android. **Pasos.** Repetir un minuto con tres enemigos y un especial. Separar cadencia del bucle y fotogramas presentados. Comparar normal con movimiento reducido. Registrar mediana y percentil 95 de duración.

**Aceptar.** Objetivo de mediana de 60 fps en el dispositivo de gama media y al menos 30 en reducido. Exigir traza de cuadros presentados. No contar como cuadros la suma de pasos de simulación. Documentar tirones aun si pasa la mediana.

## A11 · Errores al volver de segundo plano, en aparato
dispositivo | A06 A07 | test-inicio test-audio test-estable test-gestos

**Archivos.** Registros y capturas de ambos equipos. **Pasos.** Salir 30 segundos y volver desde portada, carga de puño y frenada del tren. Repetir en ambos teléfonos.

**Aceptar.** Seis vueltas con cero errores, combate en pausa al volver, entrada soltada, sin audio duplicado ni salto de reloj. Se conserva el encuadre y el estado del control. Anotar cualquier pérdida aunque el panel no arroje excepción. Añadir la matriz física de [ESTABILIDAD · R10](ESTABILIDAD.md). Si se habilita un esquema después de medir, repetir la matriz en ese esquema antes de acreditarlo.

## F01 · Diarios y noticieros que se leen y se comentan
código | R13 | test-historia test-ruta test-pantalla test-sw

**Archivos.** `game/historia.js`, `historia.css`, `game/stages.js` (el muro de El Kioskito) y `test-historia`. Diseño en [REFUERZOS.md](REFUERZOS.md), fase 1. **Pasos.** Rediagramar las siete portadas para que llenen la página. Cambiar los nombres que pidió Simón. Sumar el cómic «Zombies en La Moneda» como octava. Aprovechar mejor la imagen de cada noticiero. Quien juega comenta cada portada y cada noticia en su ventana, abajo.

**Aceptar.** Ninguna portada deja más de un 12 % de papel vacío al pie, y ningún gancho tapa un nombre. Letra de 12 píxeles reales o más en 640 × 360. Cada página tiene su comentario en la misma ventana, con los botones adentro y sin tapar nada. Un toque, una página. Se mantienen las reglas de titulares cortos y el rótulo «ficticia de 18Z».

**Cierre (B128).** `test-historia` mide las ocho hojas en 640 × 360, 844 × 390 y 932 × 430: letra de 12 píxeles o más, nada fuera de la hoja ni encimado, ningún gancho sobre un texto, la franja en blanco más alta bajo el 12 % (medida en la imagen) y el comentario de quien juega en cada noticiero, televisor y portada, en dos líneas y con los botones adentro. Nueve mutaciones, todas caen. Falta que Simón los lea en el teléfono.

## F02 · Saco de lingotes de CODELKO
código | D07 R14 | test-equipo test-decorado test-combate test-ruta test-fisica

**Archivos.** `game/equipo.js` (tipo nuevo), `game/armas.js` (saco y lingote), `game/cuerpos.js` (manos), `game/stages.js` (dónde aparece), `demo.js` y pruebas de equipo. Diseño en [REFUERZOS.md](REFUERZOS.md), fase 2. **Pasos.** Un ladrillo de cobre brilla en la calle. Al tomarlo se vuelve un saco que va adelante: una mano lo sostiene por abajo y la otra saca y tira. Las cuatro armas pasan de 20 a 30 segundos. Tareas en orden en el plan.

**Aceptar.** Los ocho luchadores en ambas direcciones: palma de adelante siempre bajo el saco, rostro libre y «CODELKO» legible, nunca al revés. Logo de un solo naranjo. Un lingote por pulsación, daño una vez por blanco, rebote a uno solo. Pausa y guardado conservan la cuenta. Un guardado antiguo con 20 segundos sigue valiendo.

## F03 · El bailarín de rojo y azul baja a ayudar
código | F02 | test-ruta test-combate test-fisica test-transiciones test-audio test-memoria

**Archivos.** Módulo nuevo `game/aliados.js`, `game/stages.js` (postes, reja, quiosco y estatua), `demo.js` y su suite propia. Diseño en [REFUERZOS.md](REFUERZOS.md), fase 3. **Pasos.** (1) Simón aprueba la [lámina](../arte/maquetas/refuerzos/bailarin.webp) y se pintan sus 46 cuadros. (2) El aviso cae del cielo en un lugar al azar de la Alameda. (3) Baja de cabeza por un hilo, pelea bailando y usa lo que haya cerca. (4) En Plaza Baquedano sube a la estatua y se queda mirando.

**Aceptar.** Mide 148 contra 177 de los luchadores. No tiene nombre: ningún texto, archivo del juego ni postal lo nombra, y el traje no lleva araña, telaraña ni logo. El lugar cambia entre partidas y no al recargar. Una visita por partida. Nunca golpea a quien juega, no abre una puerta con rivales vivos ni toca a Paco Zombie. La oleada se puede ganar igual sin él. Movimiento reducido, pausa y guardado.

## F04 · Los chinchineros espantan a los zombis
código | F03 | test-ruta test-combate test-fisica test-audio test-memoria

**Archivos.** El mismo `game/aliados.js`, `game/stages.js`, el toque en `inicio.html` y pruebas. Diseño en [REFUERZOS.md](REFUERZOS.md), fase 4. **Pasos.** Papá e hijo aparecen un rato en Paseo Ahumada, tocan y giran al lado de quien juega. Mientras tocan, los zombis retroceden y no empiezan golpes. Cada vuelta fuerte del bombo bota al que quedó cerca.

**Aceptar.** No son zombis y nadie puede dañarlos. Retroceder no saca a un rival de la pantalla ni deja una oleada sin terminar. El efecto dura lo que dura el toque y se entiende sin sonido. Una visita por partida, con pausa, guardado y movimiento reducido.

## F05 · El Papito jugable
arte | - | chk-arte test-reparto test-seleccion test-guardia test-combate test-ruta test-metro test-poderes test-equipo test-final

**Archivos.** Reparto, atlas, marcha, agarres, nota, poder y voz según la lista de alta de [REFUERZOS.md](REFUERZOS.md). La grilla pasa de 4 × 2 a 6 × 2 con los cuatro nuevos. **Pasos.** Entregar [ENCARGO-4.md](../arte/ENCARGO-4.md) al ilustrador; el pañal ya está pintado y mide 30. Poder «Pañales sucios»: tira uno en arco y deja una nube donde cae.

**Aceptar.** Matriz de alta completa y campaña de punta a punta. La grilla de doce se toca con el pulgar en 640 × 360. La nube dura 2 s, no alcanza a quien juega y no se acumula. Los poderes de los otros ocho no cambian.

## F06 · La Fiera jugable
arte | F05 | chk-arte test-reparto test-seleccion test-guardia test-combate test-ruta test-metro test-poderes test-equipo test-final

**Archivos.** Mismo proceso de alta, más el cacareo. **Pasos.** Poder «La gallina»: tira una gallina blanca, ya pintada, de 56 de alto, que vuela, picotea tres veces al primero y vuelve. Cacarea cada vez.

**Aceptar.** Matriz de alta completa. Un cacareo por lanzamiento y ninguno sin sonido activado; el globo «¡COCOROCÓ!» lo dice por escrito. Tres picotazos como máximo, a un solo blanco.

## F07 · La Abuela jugable
arte | F06 | chk-arte test-reparto test-seleccion test-guardia test-combate test-ruta test-metro test-poderes test-equipo test-final

**Archivos.** Mismo proceso de alta. **Pasos.** Poder «Plumas rosadas»: cinco plumas de 36, ya pintadas, en abanico cubren los tres carriles y hacen cosquillas.

**Aceptar.** Matriz de alta completa. Una pluma por zombi. Las cosquillas cortan un ataque en preparación, no uno ya lanzado.

## F08 · La Camilita jugable
arte | F07 | chk-arte test-reparto test-seleccion test-guardia test-combate test-ruta test-metro test-poderes test-equipo test-final

**Archivos.** Mismo proceso de alta. Estaba en la lista de la fase 1 (`juego-fase1-historico.html`), sin dibujo conservado. **Pasos.** Poder «Guaguas»: tira dos, envueltas y de 46, ya pintadas, que se ríen, abrazan la cara del zombi y vuelven gateando.

**Aceptar.** Matriz de alta completa. El abrazado camina a ciegas 2,5 s y no ataca. Las guaguas nunca reciben daño y siempre vuelven. La nota del cierre cuenta once victorias posibles.
