# C08 · Último tren al Parque

**Corte B125 · Jugable, con la cabina de costado y freno a pulso, en arte/maestro.** La columna de trabajo siguiente distingue lo medido de las metas. Los criterios de la ficha C08 están en `test-metro` y `test-cabina`; dificultad, tacto y lectura en teléfono quedan en A11.

| Punto | Estado en la vista de desarrollo |
| --- | --- |
| Entrada | [Elegir nivel](https://18-z-git-arte-maestro-neuralia1.vercel.app/?niveles=1) en portada. Datos temporales en memoria. Abrir de nuevo para reiniciar. |
| Después de Toesca | Espera a limpiar el vagón tras C07. MC Zombie tiene 420 de vida. El acople abre la ventana de daño completo. |
| Premio | Segundo aire suma hasta 35 de salud y libera el especial. Tras la derrota deja pasar por la derecha. |
| Cabina | De costado, ver la tabla de más abajo. Antes de los 60 s hay 3,5 s en que el conductor despierta y empuja. Conductor con 1240 de salud y resistencia fuera de la recuperación. `assets/cabina-02.webp`, la vista de frente, ya no se carga; se conserva. |
| Medición | En la simulación de puños y cambio de carril con Pedrito, 676 pasos contra el MC y 2071 contra el conductor. Quedaron 1530 pasos del reloj, unos 25,5 s. No son segundos de pared. |
| Control | Si vence el reloj se reintenta la cabina. Al despejar Toesca el control pasa a `parque` con la marca `mc:true`: cerrar la aplicación, o perder una vida antes de los jefes, vuelve al inicio de MC Zombie. También desde la cabina, porque su instantánea vive solo en memoria. FRENAR borra la marca y guarda la llegada. Un control en `parque` sin marca, o con una marca distinta, vale como antes. |
| Avisos | Con y sin asistencia, reaccionando 0,4 s tarde, ondas, bajo, manotazo y embestida dejan salida ilesa desde todas las posiciones probadas. Quedarse quieto duele. |
| Salud y tamaño (B124) | Perder con el conductor, por golpes o por tiempo, vuelve a la cabina con 100. De pie, el conductor baja de 190 a 172 unidades y MC Zombie de 202 a 184; los luchadores miden 177. Solo cambia el dibujo. |
| Dedos | FRENAR, PAUSA y VER TRANSMISIÓN responden con la otra mano en la palanca. Antes esperaban un `click` que el navegador no emite con dos dedos. |
| Validación pendiente | Contrastar arte y uniforme, voces, y medir accesibilidad y dificultad en celular con personas. |

Las secciones siguientes son especificaciones de diseño.  El conductor reemplaza al guitarrista. No hay otro músico después de MC Zombie. Mantener los controles de combate, el daño, los alcances y los tiempos de personajes existentes. Cada bloque requiere revisión antes del siguiente.

## La punta del tren · B125, construida

**Objetivo (Simón, 24 dic).** Vencer al conductor, entrar a la cabina y frenar el tren a pulso, viéndolo llegar y detenerse justo en Parque O’Higgins, todo mirado de costado. El dibujo y las reglas puras están en `game/cabina.js`; la secuencia, en `pasoTren` y `moverVista` (demo.js). La [maqueta](../arte/maquetas/cabina/secuencia.png) y las [medidas](../arte/maquetas/cabina/medidas.png) quedan como antecedente.

| Etapa | Cómo quedó | Se comprueba en |
| --- | --- | --- |
| 1 · Jefes caídos | Paco, MC Zombie y el conductor quedan muertos en el piso, con los ojos cerrados y sin encimarse. `herramientas/caidos.py` hace `assets/caidos-01.webp`; viven en `route.caidos` | `test-cabina` freno, `test-blindado` |
| 2 · Cabina y vía | 184 unidades de fondo. El riel está 113 bajo el piso; durmientes, piso de la cabina y piso del vagón comparten el punto de fuga (480, −376). Ruedas de neumático, pista, riel y barras guía | `test-cabina` freno |
| 3 · Freno a pulso | Fase `freno`: la vista se abre a 0,62. Se camina a la palanca; cada golpe suma fuerza y la fuerza se va sola (`Cabina.freno`). Cuatro topes que no se pierden. No hay derrota. A 6 golpes por segundo tarda unos 4 s; con asistencia basta mantener | `test-cabina` freno y dedos |
| 4 · Llegada | Fase `llega`: 340 pasos de frenado parejo. La distancia es `falta(t)`, una parábola que termina en cero con el andén en su lugar. El andén que llega y el detenido son el mismo dibujo (`anden2`) | `test-cabina` freno, `test-metro` |
| 5 · Sonido | `assets/metro-52.mp3` desde la grabación real del NS-16: `herramientas/metro_sonido.py`. Créditos en `assets/metro-credito.txt` | `test-cabina` freno |

La pelea sigue en el vagón con los límites de siempre (50 a 910): no cambió ningún parámetro de combate. Solo quien juega puede pasar a la cabina, y solo con el paso libre (`clamp`).

**Señalética.** Metro adoptó Helvetica Neue en 2026 según la prensa; el iPhone la trae y los demás usan un recorte de Liberation Sans. La estación tiene andenes laterales, dos vías y va en terraplén en medio de la autopista. **El letrero (fondo, medidas, ubicación) es una interpretación:** esta red no deja abrir fotos. Falta compararlo con fotos de la estación.

**Sonidos descartados.** `series-ai/jam-ready-assets` trae frenos y puertas de tren, pero su licencia prohíbe usarlos fuera de su plataforma hasta 2028. No usar.

## 1 · Continuidad de utilería

En B118 la muñequera roja del escolar identifica la izquierda que sujeta y lanza la mochila. La derecha conserva el teléfono al girar. Los dos escolares siguen distraídos hasta recibir daño individual. MC Zombie acerca la rejilla a los labios. Para cantar, usar aire y grito, reservar el gesto de mano libre para el aviso. La hoja actual aún requiere una pose de reposo con boca cerrada y micrófono bajo antes de animar los silencios.

## 2 · MC Zombie y el paso a la cabina

* Seguir el ciclo de la ficha C08. La música baja al oír «¡Última rima antes del Parque!». Solo vocalizar durante esa entrada y las ondas. Separar golpe de bajo, acople y silencio. Mantener visible un carril de escape sin sonido.
* Al salir de Toesca y terminar C07, iniciar un tramo de túnel extensible antes del punto de frenada. En game/metro.js separar la distancia visual acumulada del avance lógico hacia meta.start. Mantener velocidad, puertas cerradas y desplazamiento continuo de luces. No dejar llegar a falta <= 0. El bloqueo abordo por sí solo detiene el tren. Conservar R03 fuera de este encuentro.
* Al derrotar al rapero se corta el parlante. El tren sigue acelerado. Se oye la radio «Central a conductor… ¿me copia?». Los pasajeros se apartan y queda libre el paso. Caminar hacia el frente del coche con los controles normales. Una flecha CABINA guía los últimos pasos. Sin confirmación, reloj ni bono de etapa. Probar retroceso, pausa, fin de oleada y carga sin reaparecer rivales.
* En los vagones mantener luz blanca habitual. Ensayar una caída suave de 240 ms cada 9–14 s, sin negro total, sin superponer C07, avisos ni cuenta regresiva. Omitir con movimiento reducido. Dos pasajeros se aferran a pasamanos, un tercero huye al fondo tras el acople. Sin colisiones ni solapamiento con ataques.

## 3 · El conductor

Antes de dibujar, documentar en arte/entregas referencias públicas fechadas de cabina de Línea 2 y uniforme de conducción del Metro de Santiago. Comparar cuello, prendas, credencial, parabrisas, asiento y pupitre. Sin marcas ni caras reconocibles. Reservar el primer plano para pelear en el umbral y mostrar las vías en fuga tras el cristal. Evitar ensanchar la cabina hasta convertirla en otro vagón.

El conductor está encorvado sobre el tablero. El tren cruza una luz de servicio. La mano suelta el mando y el conductor se vuelve. Una sola ventana sobre el costado libre del parabrisas.

> ¡El conductor se convirtió!
> Véncelo en 60 segundos y frena el tren.

Cerrar al confirmar o a los 4 s. Consumir la entrada. Mostrar 60 antes del primer paso controlable. No descontar durante la ventana, pausa, suspensión, reaparición ni cuando el juego pierde foco. Descartar el delta acumulado al volver. Usar el reloj de simulación existente. No usar temporizadores de pared.

* Prototipo para medir con los ocho luchadores. Solo un rival, sin refuerzos. Salud de prueba en B120 de 1240. Reusar daño y alcance del pesado. Alternar manotazo y embestida recta. Levanta el brazo durante 0,8 s antes del primero y se agacha 1 s antes de la segunda. Fijar el carril al avisar. Tras fallar queda expuesto 1,4 s. Bajo media vida alternar el orden y conservar los avisos. No bloquear el camino de esquiva.
* Cuenta visible en segundos redondeados hacia arriba. A 15 s encender el contorno del visor y añadir pulso de radio. Últimos 5 s con cifra y tono por segundo. Sin destellos. El golpe válido del último paso tiene prioridad sobre el vencimiento.
* Objetivo de prueba con cada personaje, con y sin asistencia. Juego competente sin armas en 35–45 s. Dos fallos recuperables en menos de 60 s. Esperar sin actuar no basta. Si queda fuera, ajustar solo la salud nueva y repetir. No declarar balance hasta medir con personas en celular.
* Al vencer, congelar el reloj y retirar amenazas. Si se agota antes, el letrero del Parque pasa de largo. «Nos pasamos de estación». Reintentar desde la cabina con los valores de entrada, sin sumar puntos repetidos ni volver a luchar con el MC. Mantener esta instantánea en memoria. Recarga completa según C08, sin inventar nuevos datos persistentes.

## 4 · FRENAR y salir

Tras vencer, liberar los dedos activos. El botón principal se convierte en FRENAR, mínimo 56 × 56 px CSS, respeta mano dominante y zona segura. También aceptar una pulsación nueva de la acción principal de teclado o mando. Sin segunda cuenta atrás. No usar el toque que dio el golpe final. En el primer pulso válido bloquear repeticiones y soltar el tramo extensible para entrar en la curva de frenado existente. Aplicar una sola vez el sonido de freno, la inercia de correas y la caída de frecuencia del motor. La estación entra por las ventanas. Verificar velocidad cero y andén alineado antes de abrir.

Salir caminando al andén. Solo entonces cerrar la etapa con una postal y un bono. Recompensa propuesta en la postal, «¡Detuviste el tren!». La radio reproduce RE · LA · FA y una pasajera reconoce el motivo. «¡Esa canción viene de la Gran Fonda!». El mismo motivo aparece a distancia al salir a las ramadas. Sin inventario ni llave adicional.

Probar toques simultáneos, pulsación retenida, teclado, ambos lados, pausa en cada estado, recarga de un guardado anterior en parque y salida sin audio. Verificar que la transición a Ramadas ocurre exactamente una vez. Cubrir a 30, 60 y 120 Hz.

## 5 · Propuesta para Ramadas, pendiente de aprobación

Una vendedora que viajaba en el primer coche te reconoce a la salida. «¡Tú frenaste el tren! Toma, pa’ abrirte paso». Te entrega la Corchera, una escopeta de cotillón con un fuelle, boca ancha, corchos grandes y papel picado. Ensayar la silueta como accesorio de feria, sin armas reales, sangre adicional ni marcas. Evitar que el conductor simplemente lleve una escopeta.

- Solo en el primer encuentro del parque para el prototipo. Tres cargas al inicio. Al caer el tercer enemigo común desde la última recarga aparece una bolsa de dos corchos. Capacidad máxima de cinco. Sin munición infinita por refuerzos de jefes.
- Un toque de puño dispara en abanico. Empuja a tres enemigos como máximo. Ninguna carga implica volver a puños. No ocultar saltos ni dañarse al disparar. Conservar el gesto de cambio para empanada, choripán y terremoto.
- Comparar el primer encuentro con y sin corchera. Solo probar más resistencia en una variante marcada por un delantal grueso. Si se requieren disparos para continuar, descartar el aumento. No tocar daños, guardados o munición de las armas actuales sin autorización.

## 6 · Reparto solicitado para el siguiente lote

| Lugar | Zombis comunes |
| --- | --- |
| Alameda | Oficinista, obrero y ciclista con casco arrastrando la bicicleta |
| Metro, combinación y Línea 2 | Escolar, escolar con jumper, señora con bolsas y oficinista |
| Ramadas | Flaite hombre, flaite mujer y curado con garrafa |
| Gran Fonda Gran | Curado con garrafa, huaso y bailarina de cueca |

Esta tabla sustituye el reparto mixto para el próximo lote. Conservar los jefes y encuentros especiales. Separar el reparto de historia de las visitas rotativas probadas en R18. Añadir pruebas de exclusividad en partida real sin quitar las de rotación. La bicicleta rueda por contacto con el suelo, una rueda ladeada arrastra y el casco se mantiene puesto en las seis poses.
