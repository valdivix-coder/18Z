# 18Z · Auditoría de estabilidad y pruebas de regresión

**Demo 05.4 · B78 · dfa3a34 · revisión de diseño, sin parches.** Leer solo la sección de la [ficha activa](FICHAS.md) y el protocolo común. El primer tramo es La Moneda. Mantener el mismo personaje y punto de control siempre que sigan siendo válidos.

## Auditoría del 24 de diciembre (B126): «hace zoom solo, queda en blanco y se cierra»

Simón, en su teléfono, en el Metro, a los cinco segundos y casi siempre. Eran **dos fallas que se empujaban**.

| Causa | Qué se midió | Qué se hizo |
|---|---|---|
| **Golpe de memoria al empezar cada pelea.** La hoja de la caminata inclinaba las piernas fila por fila: unas 2.000 copias de lienzo a lienzo por carga | En **WebKitGTK 2.52**, el motor del iPhone: de 440 a **1.220–1.660 MB** en dos segundos, en todos los escenarios. En Chromium, 360 con el mismo código: por eso ninguna suite lo vio | `calca` y `entrega` (`demo.js`) arman la hoja en los píxeles y la escriben una vez. Mismo dibujo: 0 píxeles con más de 3 niveles de diferencia en los ocho luchadores. **580 MB** al entrar al Metro y 700 de máximo con los seis escenarios seguidos |
| **La página se ampliaba.** Los golpes seguidos del botón se leen como «doble toque: ampliar»; en la portada bastaban dos dedos (hasta 5×) | Reproducido en Chromium con dos dedos en la portada. Sobrevivía a recargar. El doble toque no se puede reproducir en este equipo | `game/pantalla.js`: cuatro defensas que alcanzan cada una sola |
| **El juego perseguía el zoom.** `fit()` achicaba el escenario al recorte visible | Con zoom 5×, el escenario bajaba de 844 a 169 px y se rehacía en cada movimiento | Con la página ampliada no se recalcula nada |
| Filtros y mezclas de pantalla completa | La portada corría a 4–6 cuadros por segundo en WebKit; los filtros guardan copias de toda la pantalla y crecen con el zoom | Fuera `mix-blend-mode` y los desenfoques (32 y 9 px): el fondo de los costados es el escenario en 24 × 14 puntos. Lo escondido va con `display:none` |
| Temas en memoria | 8 a 14 MB cada uno | La que suena y la que viene, no tres |

**Regla nueva: nada de `drawImage` de lienzo a lienzo dentro de un bucle de filas o de píxeles.** `test-memoria` cuenta las copias (≤ 40 por carga) y, si el equipo tiene WebKit, mide la memoria (`pruebas/webkit.py`).

**Qué no se sabe.** WebKitGTK no es Safari ni un iPhone: mismo motor, otra capa gráfica. Que esto era lo que cerraba *ese* teléfono se deduce de que coincide en momento, lugar y frecuencia; lo confirma el teléfono de Simón. Tres toques en el rótulo Neuralia siguen contando los cortes.

## Auditoría del 22 de diciembre (B104): «se va a blanco y vuelve la portada»

| Causa revisada | Qué se midió | Resultado |
|---|---|---|
| **Gesto «atrás» del teléfono** | `history.back()` en plena pelea, en B103 | **Reproducido.** La página queda en `about:blank`; al volver, portada. La palanca está a 28 px del borde, donde el sistema lee ese gesto. Corregido: pausa. Desde la pausa va a la portada |
| **El sistema mata la página** | `chrome://crash` en plena pelea | No se puede impedir ni oír. Corregido el efecto: la siguiente carga ofrece SEGUIR desde el último control y anota el corte |
| Fuga de memoria | Diez vueltas por 4 luchadores y 4 tramos, navegador sin herramientas, memoria privada del proceso | **No hay fuga.** Estable en ~320 MB en B103 y ~285 en B104 |
| Intro de respaldo (iPhone en ahorro de batería) | 60 cuadros de 960 × 540 | Hasta 124 MB que nunca se soltaban. Corregido |
| Música | Portada, selector y pelea con sitio para dos temas | Se bajaba y descomprimía en cada ida y vuelta. Cupieron tres hasta B126; ahora dos, ver arriba |

**Dos trampas de medición.** (1) Playwright guarda copia de todo lo que se descarga: hace ver una fuga de red que no existe. Medir con un Chromium suelto. (2) Soltar los dibujos al cambiar de luchador PARECE ahorro y duplica el gasto (650 MB): el navegador vuelve a descomprimirlos. No reintentar.

**Qué sigue abierto.** Nada de esto se vio en un teléfono. Con tres toques en el número de versión de la pausa (desde B140), la medición local dice cuántos cortes hubo, con quién y dónde: es la evidencia que faltaba para A11.

## Qué sabemos y qué falta demostrar

| Aviso del jugador | Evidencia de la revisión | Qué lo distinguiría en un teléfono | Prioridad |
|---|---|---|---|
| Suelto el pulgar y sigue a la derecha | El dueño y el vector del pad pueden sobrevivir a una terminación perdida. Un dueño anterior impide tomar el siguiente contacto. | Sin dedos y con el vector distinto de cero es entrada retenida. Si el vector es cero, revisar empuje, cámara, escalera o falta de cuadros. | R06 · crítica |
| El selector regresa a portada | «Volver» ejecuta la salida al apoyar el dedo, incluso si después se cancela. Escape también sale. Hay varias vías de activación. | Identificar qué control aceptó la salida y en qué fase del gesto. Un documento nuevo indica otra causa. | R07 · crítica |
| Parpadea, parece cerrarse, aparece selección y vuelve la pelea | Enter puede reanudar en carga. Hay respuestas tardías sin control completo del intento. Una excepción puede detener el bucle. | Comparar identificador de documento, solicitud, pantalla visible, error y último cuadro. Retorno tras segundo plano puede ser restauración del navegador. | R07–R09 · crítica |
| Intermitencia · comprobar también la instalación | Una navegación puede recibir una respuesta HTTP fallida aunque haya una copia válida. Existe una ventana para mezclar versiones. | Correlacionar con arranque, cambio de compilación, red y recursos. Si el documento no cambió, empezar por R06–R08. | R09 · alta |

Se examinaron rutas de código y regresiones existentes. Los mecanismos son comprobables en B78. La cadena causal del incidente particular queda **abierta** hasta capturarla. No atribuirlo a un modelo anterior, a iOS, a memoria o a la red sin traza. La revisión se limita a estabilidad, integridad de la partida y recuperación. No se hizo una prueba de intrusión.

### Alcance de la evidencia

- En `dfa3a34`, `Z18_CHROME=/usr/bin/chromium python3 pruebas/correr-todo.py` terminó con código 0. Pasaron 23 suites y 1.324 comprobaciones en 380 segundos. `test-inicio.py:94–105` cubre dos dedos con final normal y limpieza al girar. `test-gestos.py` comprueba navegación, teclado y fondo del selector. Esos casos por sí solos no comprueban un fin de contacto perdido, un retorno del sistema ni una navegación interrumpida.
- Al revisar el despliegue B78 de producción, Vercel no mostró errores de ejecución del servidor en la ventana consultada de siete días. La simulación, el lienzo y las entradas viven en el navegador. Esa consulta no recoge por sí sola las excepciones locales ni un cierre del proceso en el teléfono.
- Ubicar los símbolos por nombre si se han movido las líneas. Los números de línea de esta guía corresponden al corte auditado. Los casos I, N, V y S son especificaciones nuevas aún por implementar.

## Protocolo común · la prueba va primero

1. En un perfil de prueba, empezar en portada, elegir Campaña, Pedrito, La Moneda. Repetir con La Mon y El Toño para comprobar aislamiento. Anotar compilación, dispositivo, modo navegador o instalado, orientación, mano, entrada y estado al volver. Conservar la sesión del usuario.
2. Ampliar las suites de la ficha con el arnés existente, aislado de producción. En la página de prueba observar errores JS, promesas rechazadas, llamadas a transición, foco, número de bucles y botones visibles. Para eventos reales usar la entrada multitáctil del navegador además de inyectar por separado las condiciones límite. Un evento sintético sin captura válida por sí solo no demuestra el fallo físico.
3. Registrar primero el fallo o el riesgo aislado con B78. Si un caso ya pasa, mantenerlo como control y buscar un caso que distinga la corrección. Adjuntar el resultado anterior, la nueva aserción y el resultado posterior con SHA. No cerrar por mera inspección.
4. Para los fallos intermitentes ampliar la medición **local** existente. En modo diagnóstico guardar solo las últimas 128 marcas en memoria. Campos mínimos por cambio — tiempo relativo, compilación, documento efímero, intento, vía, modo anterior y nuevo, causa, dueño lógico, ejes cuantizados, estado de foco y visibilidad, paso y último cuadro. Añadir motivo de cancelación, tipo de excepción y recurso local sin parámetros si aplica. Nada de coordenadas continuas, textos de usuario, identificadores personales, envíos ni escrituras por cuadro. Al ocultar, conservar un resumen pequeño en almacenamiento de sesión si está disponible. El diagnóstico debe tolerar que se le deniegue.
5. Una transición tiene un origen. Si no hay causa válida, conservar la escena actual y anotar el rechazo. Al reabrir distinguir `pageshow.persisted`, navegación nueva y recarga con los datos del navegador cuando existan. Marcar «indeterminado» si no se sabe. En un arranque nuevo ofrecer continuar desde el último control válido, sin inventar el instante exacto anterior al cierre.

## R06 · Soltar siempre y volver a tomar el control

**Puntos de inspección.** `demo.js:120–182,500–536,847–856,1291–1323`. Ya hay liberación en el elemento por `pointerup`, `pointercancel` y `lostpointercapture`. Pausa, reinicio y salida ya limpian gran parte de la entrada. Lo que falta es cubrir fallos parciales y excepciones.

- El pad asigna `stick` antes de `setPointerCapture`. Los botones hacen lo mismo con `controls`. Si esa operación lanza una excepción queda un dueño sin garantía de recibir el final. Un fallo inicial por sí solo explica un pad ocupado, no genera una dirección hacia la derecha. Para que quede el vector hace falta haber movido y perdido la limpieza, o retener otra fuente.
- El motor suma el vector y las teclas. Un eje retenido en +1 neutraliza una orden −1. `release` comparte el conjunto de acciones entre fuentes. `clearInput` no borra el pedido de disparo pendiente de hasta ocho pasos. La pausa no debe dejar un tiro para la vuelta.
- `game/stages.js:51–62` bloquea la cámara al alcanzar la primera puerta en x mundo 570. El personaje debe seguir pudiendo retroceder durante la oleada si está libre. Medir cámara + x, vector y estado de combate por separado.

**Contrato de corrección, en orden**

1. Habilitar contactos de juego solo en pelea interactiva, sin diálogo, escalera ni control de interfaz por encima. Un dueño por función, identificado por fuente, puntero y generación de la escena. Confirmar la captura o deshacer íntegramente la reserva si falla. Soltar una captura ya perdida debe ser inocuo.
2. Enrutar finales también en captura sobre el documento. Finalizar solo la función del dueño correspondiente una vez. Si se recibe un movimiento de ratón o lápiz sin botón activo, reconciliarlo. En pantallas táctiles con lista fiable de contactos usarla para detectar un final perdido sin equiparar índices de toque e identificadores de puntero. Un nuevo apoyo válido del mismo identificador ya terminado puede volver a adquirir. Un segundo dedo vivo no roba el movimiento. No usar un cronómetro de inactividad para soltar un pulgar quieto.
3. Separar fuentes para izquierda, derecha y ataques. Soltar una no debe apagar otra aún física. Cancelar globalmente en pausa, pérdida de foco, ocultación, `pagehide`, cambio de modo, rotación que interrumpe, cambio de mano o de esquema y destrucción de escena. Vaciar dueños, teclas, ejes, estilos, cola de golpe, carga, gesto incompleto y pedido de equipo. Mantener munición, recargas, ataque ya iniciado y proyectiles confirmados. Un cambio de tamaño por la barra del navegador no es rotación.
4. Al volver de segundo plano o `pageshow` restaurado, si había combate presentar **SEGUIR**, neutral y con reloj reiniciado. Nunca reanudar por el mismo contacto que abrió, pausó o cerró la interfaz. Sin un evento observable que indique fin de contacto, no adivinar. Pausar debe seguir disponible como salida segura.

| Prueba futura | Secuencia mínima | Criterio |
|---|---|---|
| I1 | Derecha en La Moneda → puño con otro dedo → soltar fuera el primero → izquierda con un dedo nuevo | Eje y perilla a cero antes del siguiente paso, puño intacto hasta soltarlo, marcha inversa en el primer paso libre |
| I2 | Repetir con cancelación, pérdida de captura, final en documento y final duplicado. Invertir el orden de ambos dedos | Cero dueños huérfanos. Una terminación antigua no cancela el nuevo dueño |
| I3 | Forzar error de captura del pad y de patada por separado. Hacer el siguiente apoyo válido. Mantener 10 s sin mover | Sin bloqueo ni error sin tratar. El apoyo sano sigue vivo los 10 s |
| I4 | Avanzar y cargar 71 pasos, pausar, girar o salir 30 s. Repetir con pedido de bazuca antes de que pueda disparar | Volver en pausa. Cero carga, deriva, tiros, daño o salto de reloj por la ausencia |
| I5 | Mantener tecla D y control táctil. Soltar uno y después el otro. Invertir mano en pausa | Se conserva solo la fuente viva. Sin desplazamiento residual en ambas manos |

## R07 · Una acción por gesto y una sola pantalla interactiva

**Puntos de inspección.** `inicio.html:1269–1317,1466–1506`, `demo.js:184–197,254–281,1280–1291,1324–1343`. `alTocar` ejecuta en el apoyo y usa `detail` y una ventana de 800 ms para filtrar algunos clics. `#back` llama a `salir()` antes de saber si el dedo se canceló. El control de teclado del selector sí previene Escape. No asumir que todos los oyentes se disparan dos veces.

**Caso de alto valor.** Retardar una imagen de la primera campaña. Confirmar desde el selector, con foco en el documento pulsar Enter durante «Preparando la pelea…». `message` oculta `#retry` sin deshabilitarlo. El manejador de Enter solo comprueba que se vea el informe. La activación programática puede llegar a `resume()` antes de `reset()`, con jugador sin inicializar o de una partida previa. Comprobar también el segundo Enter desde teclado físico. Este caso explica un riesgo verificable, sin atribuirle el incidente puramente táctil.

| Origen | Únicas salidas normales permitidas |
|---|---|
| Portada | Selector de campaña, seguir la partida guardada, álbum o repetir introducción por acción propia |
| Selector | Elegir ficha sin salir. VOLVER o Escape deliberado a portada. Confirmar héroe habilitado a carga de su destino |
| Carga | Primer cuadro válido a pelea o pausa si perdió foco. Fallo a recuperación. Salir o cambiar explícitamente invalida la solicitud. Enter de repetición y SEGUIR carecen de efecto |
| Pelea | Pausa, vida, resultado o recuperación. Cambiar y portada solo desde un panel visible que los ofrezca |
| Pausa, vida, resultado o error | Solo su acción visible y habilitada. Reanudar, restaurar, traspasar o reintentar según el modo. Postal y ajustes capturan su entrada hasta cerrar |

- Conservar el desbloqueo de audio en el gesto inicial. Para navegación irreversible confirmar al soltar dentro del mismo objetivo visible, con desplazamiento máximo de 12 px CSS. Cancelar si hay arrastre mayor, pérdida de foco o cambio de escena. La confirmación accesible por teclado o lector sin puntero sigue funcionando. Consumir el clic compatible de la misma secuencia por identidad de interacción. Dos toques intencionados nuevos deben seguir funcionando sin una espera artificial.
- Al cambiar de escena invalidar contactos anteriores y sus clics pendientes. Hacer inerte la anterior, mover el foco al destino válido y habilitar exactamente un panel. Ignorar repeticiones de Escape y Enter de navegación. No permitir que dos dedos acepten y vuelvan en la misma transición. Un rechazo debe dejar intactos la elección y el guardado.
- Probar N1 apoyo en VOLVER → arrastrar fuera → cancelar, N2 selección + segundo dedo + clic tardío de detalle cero, N3 carga + Enter con botón oculto, N4 salir y reabrir 30 veces pasando por álbum, pausa, postal y cambio de personaje. Deben pasar también el clic accesible aislado, Escape válido y Enter en un botón enfocado. Cero cambios sin intención, cero activaciones dobles.

## R08 · La pantalla blanca y el retorno de una carga vieja

**Puntos de inspección.** `demo.js:109–119,200–235,1110–1117,1267–1276,1348–1370`. `open` ya compara `serial` al recibir imágenes. `traspaso` compara modo y vía en éxito, solo modo en fallo y comparte `pasando`. Ni una promesa que nunca termina ni una excepción de dibujo tienen la misma salida que una imagen rechazada. Se programa el cuadro siguiente después de dibujar. En `inicio.html:204–207` el fogonazo es radial y está debajo de la arena de `demo.css:30`. No explica por sí solo un blanco sostenido en combate.

1. Reutilizar la generación de `open` para carga, reintento, traspaso, inicialización, primer cuadro, error y limpieza final. Invalidar al salir y al cambiar de héroe. Comparar también héroe, vía y escena de origen antes de comprometer resultados. Solo el intento dueño puede liberar su bloqueo. Un fallo antiguo no reemplaza el resultado nuevo.
2. Mantener fondo opaco y panel de preparación hasta disponer de un primer cuadro válido. A los 3 s visibles mostrar «Seguimos cargando». A los 12 s visibles sin resolución invalidar la espera y ofrecer **REINTENTAR** o **VOLVER**. Retirar del mapa solo las promesas vencidas del intento correspondiente. Una imagen fallida no puede borrar el reintento exitoso. El tiempo fuera de foco no consume este plazo.
3. Separar fallos de recursos, simulación, contexto gráfico y sonido. Si falla el dibujo o se pierde el contexto, detener el único bucle, neutralizar entrada y audio y presentar recuperación **en el DOM**, fuera del lienzo fallido. Reintentar el cuadro desde estado coherente o recargar el último control validado si la simulación quedó a medias. Informar qué se recupera. El silencio o un sonido fallido no bloquean el dibujo. No entrar en recargas automáticas.
4. Confirmar el traspaso solo con destino utilizable. Mantener una vía de recuperación hasta confirmar el siguiente guardado según el contrato de cierre descrito abajo. Si la escritura falla, informar «Solo por esta sesión». Mantener la semilla, vidas, equipo y bonos de R01/D07. Si se sospecha presión de memoria comparar 20 cambios de personaje con 20 repeticiones del mismo. Registrar imágenes decodificadas, contextos, bucles y eventos de restauración. No degradar arte por una sospecha.
5. Pruebas V1–V4. Retener una imagen hasta vencer y luego resolverla. Salir de un traspaso A, abrir B con la misma vía y hacer llegar el éxito y el fallo de A por separado. Forzar un error único de dibujo y pérdida de contexto donde esté soportada. Interrumpir con Inicio del teléfono durante carga y al primer cuadro. Exigir un panel recuperable, cero compromisos de A, una simulación al reanudar y ninguna pantalla sin fondo ni acción tras el plazo.

### Cierre de una etapa con bono · caso V5

`demo.js:785–799` libera el guardado de Alameda, Línea 2 y Ramadas al presentar el resultado porque esas vías declaran `conserva:false`. `test-ruta.py` incluso exige liberar la partida completada. El destino se escribe después de pulsar continuar. Cerrar en ese intervalo puede dejar al jugador sin puente al siguiente tramo. Es una pérdida posible distinta de una oscilación de pantalla.

Antes de liberar el control, registrar por héroe un recibo de traspaso pendiente, versionado y validado, con origen, destino, semilla posterior al bono, resultado y un identificador de cierre. Si falla la escritura conservar el control previo. El recibo no vuelve jugable la fase terminada. Ofrecer «RETOMAR RESULTADO» en campaña para esa persona. Restaurar el resumen sin recalcular ni conceder otro bono. Mantener la confirmación de reemplazo de una partida avanzada, incluidos los 700 ms y la opción de conservarla. Al guardar el destino vincular su identificador de cierre en la misma escritura. Solo entonces retirar el recibo. Si se cerró entre ambas operaciones, reconocer el destino ya vinculado y retirar el recibo sin sobrescribir progresos. No usar recibos en práctica ni en el final alternativo.

Probar cierre antes, durante y después del traspaso en los tres finales con bono. Incluir destino preexistente, cambio de héroe, almacenamiento lleno, recibo corrupto, doble toque y regreso desde la postal. Conservar la aserción de que la Alameda completada se libera cuando el recibo queda persistido. Ningún reintento cobra dos veces.

## R09 · Instalación y actualización coherentes

**Puntos de inspección.** `sw.js:65–166`. Existe instalación por lote con retirada de caché fallida. `guardar` filtra las respuestas no satisfactorias, pero `documento` todavía entrega una respuesta 500 si el servidor respondió. El HTML recibido puede corresponder a una compilación más nueva que la activa. `caches.match` busca también fuera de esa versión. `skipWaiting` y `clients.claim` requieren probar la convivencia con una partida anterior.

- Durante una navegación controlada preferir únicamente una página utilizable de la compilación activa. Para documento inválido, 404, 500, contenido incorrecto o espera vencida, servir la copia validada de ese paquete. Nunca sustituirla por HTML de otra compilación. Si no hay copia ni red, mostrar un aviso opaco y reintento manual cuando el trabajador tenga el control. La primera visita sin conexión y sin instalación previa no está garantizada.
- Separar descarga provisional y lectura activa. Acotar búsquedas por versión. Esperar las escrituras necesarias. Dejar la nueva versión esperando mientras haya clientes de la anterior, activar al cerrarse estos y retirar solo paquetes propios en desuso (**cambiado en B147:** una pestaña olvidada dejaba al teléfono para siempre en la versión vieja; ahora la nueva se activa al estar entera y cada página abierta sigue leyendo de su propio paquete hasta cerrarse). Sin recargas forzadas. No borrar partidas, cachés ajenas ni archivos de arte solicitados por una sesión viva. Mantener las URL versionadas y la instalación completa o descartada.
- Pruebas S1–S4 en perfiles desechables con `?sw=1`. Probar documento 500 con copia buena, red colgada, instalación siguiente incompleta y dos pestañas con actualización en mitad de una oleada. Cerrar ambas, volver con y sin conexión. Comprobar HTML, scripts y estilos del mismo paquete, continuación con el mismo héroe y último control, rechazo de mezcla y recuperación visible si falta arte nunca visitado.

## R10 · Criterio de salida y control permanente

Automatizar I1–I5, N1–N4, V1–V5 y S1–S4 en las suites indicadas por las fichas. Exigir los casos críticos en cada entrega posterior que toque entrada, pantallas, recursos o guardado. Repetir 100 secuencias de alternancia de dedos, 30 navegaciones y 20 interrupciones en el arnés, en ambas manos. Comprobar 30, 60 y 120 Hz donde afecta el paso físico. Cero errores no tratados, cambios inesperados, movimientos residuales, duplicaciones de recompensa o pérdida de control válido. Una sola incidencia reabre la ficha responsable.

**A11 · validación separada en hardware.** Mantener las seis vueltas originales. Además, en iPhone Safari y app instalada y Android medio Chrome y app instalada, ejecutar por modalidad una sesión de 10 minutos, 20 cambios derecha–izquierda con ataque, cinco interrupciones de 30 s, cinco giros y cinco dobles toques de navegación. Repetir con el esquema gestual cuando esté disponible. Registrar modelo, sistema, compilación, resultado y evidencia en una copia fechada de [mediciones.csv](mediciones.csv). Probar bordes del sistema sin desactivar gestos del sistema operativo. No contabilizar emulación como aparato.

**Si vuelve a ocurrir** registrar si se mantuvo el documento, la última transición aceptada, el vector tras soltar y el último cuadro. Sin documento nuevo y con un error investigar R08. Con salida de interfaz no solicitada investigar R07. Con simulación viva y dueño retenido investigar R06. Con navegación o mezcla de versiones investigar R09. Sin evidencia suficiente, dejar el caso abierto y conservar el último paquete estable. R10 habilita más trabajo de desarrollo. Solo A11 con evidencia acredita estabilidad física.
