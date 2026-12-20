# 18Z · Controles por gestos para combate

**Decisión de diseño para R11 y R12.** Dos pulgares, sin tener que mirar dónde se apoya cada uno. Empezar como opción «Gestos» en pausa junto a «Botones». Conservar teclado, mano invertida, asistencia y todos los controles clásicos. Mantener predeterminado «Botones» en B78 y en las primeras pruebas. Eliminar el dibujo del pad sin resolver la pérdida del dueño arrastraría el fallo al control nuevo. Aplicar primero [R06–R10](ESTABILIDAD.md).

## R11 · Zona de movimiento y propiedad del contacto

- En horizontal, recortar al área de juego visible dentro del marco seguro, después del ajuste de `fit`. Dividir ese rectángulo al 50 %. Las coordenadas menores al centro son movimiento, las demás acción. «Ataques a la izquierda» intercambia las zonas, sin invertir la dirección física. Usar píxeles CSS del cliente, no píxeles del lienzo ni multiplicación por densidad. El escenario continúa con suelo 381–467 y lienzo 960 × 540.
- Excluir botones de sistema del juego, pausa, audio, diálogos, zonas fuera del marco y los 12 px interiores de cada borde reservados a gestos del sistema. Un inicio excluido no entra en combate al arrastrar. No bloquear la navegación del sistema. Limitar la prevención del desplazamiento a la superficie interactiva durante pelea.
- Fijar al apoyar la mano, función, punto inicial y medidas de la zona. El dedo conserva la función al cruzar el centro. Un contacto por zona. Ignorar el tercero hasta que se levante. Si sale del rectángulo de juego, cancelar esa función hasta el siguiente apoyo. Un panel modal cancela las dos. Ignorar contactos que ya estaban abajo al habilitar el modo.
- Dar un origen libre al pulgar de movimiento. Con menos de 8 px desde el reposo permanecer quieto. Entrar en marcha al llegar a 8 px y parar al volver a 5 px o menos. En marcha usar la dirección unitaria del desplazamiento y la intensidad limitada a 0–1 de **(distancia − 5) / 31**. Desde 36 px la velocidad es plena. Si supera 44 px, deslizar el origen por el exceso en el mismo sentido para que sea fácil invertir la marcha. Nunca impulsar por un toque aislado.
- Entregar ese vector al mismo movimiento de `demo.js`, sin tocar velocidades de 218 y 133 unidades por segundo en sus respectivos ejes ni acelerar en diagonal. Soltar devuelve cero antes de simular el siguiente paso. La espera sin eventos no suelta el movimiento. Al pausar se descarta el origen. Evitar que un cambio de barra del navegador mueva el dedo virtual.
- Mostrar solo al primer uso dos indicaciones, «Desliza para moverte» y «Toca para pegar». En movimiento, una raya corta y una marca de origen de baja opacidad bajo el pulgar. Desaparecen al soltar. Sin animación expansiva con movimiento reducido. Contraer ayudas tras el primer éxito. Pausa da acceso permanente a una lámina de instrucciones y permite volver a botones sin reiniciar la partida. Cambiar las pistas de «PALANCA», «TOCA ESQUIVA», «E» y «J» de las vías y de `demo.js` según el esquema activo. Un aviso de peligro siempre tiene prioridad sobre las instrucciones de aprendizaje. Guardar la preferencia local solo tras una elección explícita. Si falla la escritura, conservarla durante la sesión.

## R12 · Clasificador de la zona de acción

**Un contacto produce como máximo una intención.** Un ataque no puede adelantar a otro mientras se decide entre toque, barrido y carga. Mostrar respuesta visual al apoyar y sonido de ataque solo al comprometer la acción. Los umbrales siguientes son de partida para la prueba, no mediciones del público.

| Orden de decisión | Condición desde el apoyo | Resultado único |
|---|---|---|
| Cancelar | Pérdida del dueño, pausa, daño que interrumpe la carga, panel, cambio de escena, salida del marco o cancelación del sistema | Borrar el gesto sin transformar el final en golpe |
| Barrido | A lo sumo 15 pasos, distancia ≥ 28 px, eje dominante de al menos 1,35 veces el otro | En cuanto se cumple, ejecutar según dirección y consumir hasta soltar |
| Toque | Soltar en 1–15 pasos, incluyendo un toque de menos de un paso contado como 1, excursión máxima ≤ 12 px | Un puño al soltar, o uso del objeto equipado |
| Mantener | Desde el paso 16 con excursión máxima ≤ 12 px | Empezar confirmación de carga o uso continuo de equipo. Contar desde el apoyo original |
| Indeterminado | Diagonal sin predominio, excursión mayor de 12 px sin barrido válido al paso 15, soltar antes de completar una carga | Cancelar sin ataque. Mostrar una pista discreta una vez tras dos intentos fallidos consecutivos |

**Desempates.** Procesar la posición final antes de decidir un toque. Conservar la excursión máxima aunque se vuelva al origen. En el paso 15 aceptar un barrido válido antes de evaluar la suelta. Si se mantiene después del 15, nunca reconvertirlo en un barrido tardío. Un gesto en pausa no madura. Usar la misma base de pasos fijos de la simulación, no el número de cuadros dibujados. Un gesto iniciado en una zona de la interfaz nunca produce ataque. Una orden aceptada pasa por las restricciones normales de combate y por su cola cuando la acción ya la tenga. Si no procede, descartarla sin convertirla en otra.

| Dirección | A pie | Situación especial |
|---|---|---|
| Horizontal hacia cualquier lado | Patada hacia el barrido, incluso si se camina al otro lado. La dirección del ataque prevalece solo durante ese ataque | En salto, una patada aérea si aún cabe su preparación. Con asistencia, mantener el barrido ya confirmado repite patada conforme a los tiempos actuales, hasta soltar |
| Arriba | Salto | En el aire no reinicia el salto. Para patear, levantar el dedo y hacer otro barrido horizontal |
| Abajo | Esquiva hacia la profundidad elegida con movimiento. Sin eje, usar la salida segura actual | Orden exclusivo al confirmar el barrido — primero levantarse si hay recuperación, después cambiar equipo si hay oferta señalada, después agarrar si hay blanco válido y pista «↓ AGARRA», finalmente esquiva. Para esquivar expresamente estando al alcance de agarre o de cambio, mantener el eje vertical de movimiento con intensidad ≥ 0,5 y barrer abajo. La recuperación siempre prevalece |

**Evitar ambigüedad abajo.** Mostrar antes del barrido una única etiqueta con el resultado vigente «↓ LEVÁNTATE», «↓ ESQUIVA», «↓ TOMA», «↓ CAMBIA» o «↓ AGARRA». Al apoyar, fijar el contexto mostrado y el blanco u objeto por identidad. Revalidarlo al confirmar. Si deja de ser válido cancelar, sin agarrar a otro ni recoger otro objeto. Al cambiar el eje durante el barrido tomar la decisión en el siguiente gesto. Con el eje vertical ya marcado al apoyar, la esquiva explícita precede al cambio o agarre. La primera comida de las ramadas sigue equipándose automáticamente. Las armas urbanas optativas muestran «↓ TOMA» incluso con las manos vacías. Botones e I, E y espacio conservan sus acciones separadas.

**Poder y equipo**

- Sin equipo, el indicador se hace visible en el paso 16 y refleja tiempo desde el apoyo. Señal de carga en el 30. Un solo especial al paso 72 si está disponible. Recarga de 144 pasos. No enviar el puño inicial que produciría reutilizar directamente el apoyo de `hit`. Soltar antes del 72 cancela la carga. Un contacto iniciado en recarga no lanza poder al vencer esta. La siguiente carga requiere un nuevo apoyo. En el modo clásico no cambiar el contrato existente.
- Con terremoto, sostener más de 15 pasos inicia el chorro y lo detiene al soltar. Un toque breve confirmado solicita un pulso normal. Respetar la separación mínima de 12 pasos por objeto incluso con toques rápidos, sin acumular pulsos por la espera inicial. Con parrilla o bazuca, un toque solicita un lanzamiento con los límites actuales. Mantener no repite tiros. Con arma urbana el toque da un golpe según [la guía de Alameda](HISTORIA.md).
- Determinar el equipo al apoyar. Si se agota, cambia o se pierde, exigir una nueva intención antes de usar otro objeto o poder. Consumir el contacto tras lanzar el especial. Evitar que un gesto confirmado se traduzca de nuevo al llegar `click`. La misma acción física comparte enfriamientos, sonido, daño y animación con teclado y botones.

## Experiencia y aceptación

**Aprender jugando.** Al primer puño, sustituir las ayudas por «↔ Patada · ↑ Salto». En el primer encuentro con un enemigo a más de 280 unidades, «Mantén para cargar». Al primer contexto inferior, enseñar su etiqueta. Cada pista dura como máximo 120 pasos, una a la vez y fuera de cara, enemigo, vida y zona de apoyo. En el primer minuto admitir consulta en pausa sin penalizar tiempo. Con asistencia no exigir precisión extra en las diagonales.

| Pruebas que debe añadir el ejecutor | Resultado obligatorio |
|---|---|
| 5, 7, 8, 36 y 45 px de movimiento. Ir a un extremo, volver y cruzar el centro con otro dedo cargando | Histéresis exacta, origen móvil acotado, nunca se intercambian manos |
| 12 y 13 px de excursión, 27 y 28 px de barrido, pendientes en 1,34 y 1,35, pasos 15 y 16 | Respetar la tabla. Un gesto ambiguo no da puño |
| Pasos 71, 72 y 73, recibir daño y pausar. Soltar tras agotarse el arma | Cero especiales prematuros, un solo especial confirmado, ningún ataque residual |
| Saltar y patear, caída y recuperación, oferta con enemigo cercano, blanco que se aparta, asistencia y tres armas | Se observa exactamente la acción indicada. Reservar un caso por conflicto y por mano |
| Pantallas 568 × 320, 640 × 360 y 844 × 390, ambas manos, 30/60/120 Hz, barras y giro | Misma secuencia de intenciones al mismo paso, sin agrandar la escena ni tapar controles de pausa. Repetir I1–I5 |
| Volver a Botones, usar teclado y recargar | Se conservan progreso y preferencia. Botones de 48 px CSS mínimos, navegación por foco y recuperación independiente del gesto |

**Decisión de adopción.** Hacer una prueba cruzada con 8 personas, cuatro por orden de esquemas, al menos dos zurdas y ambos sistemas. En cada esquema pedir a cada persona 10 puños, 10 patadas, 10 saltos, 5 poderes y 5 inversiones de marcha mientras ataca. Anotar éxito al primer intento, acciones equivocadas y tiempo de respuesta desde la confirmación. Objetivo por acción principal ≥ 90 % al primer intento, ≤ 3 % de acciones distintas de las pedidas, respuesta visible en un máximo de dos cuadros presentados tras confirmar en al menos el 95 % de intentos, cero entradas pegadas y al menos 6 de 8 que prefieran gestos. Sin datos reales o sin A11 aprobada en ambos esquemas, conservar Gestos como opción. Si se cumplen todos los criterios, proponerlo por defecto solo para instalaciones nuevas. Respetar elecciones previas. No presentar estos objetivos como resultados.
