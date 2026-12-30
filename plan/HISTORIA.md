# 18Z · La noche en que Santiago se quedó sin señal

> **Desde el 30 de diciembre de 2026, el agua contaminada es el centro del relato.** Lo pidió Simón: tiene que verse en la intro (el Mapocho verde, la protesta, la llave) y quiere un final distinto al pensado. Esto reemplaza la regla de no mencionar el derrame en la introducción. El detalle está en el [encargo nº 9](../arte/ENCARGO-9.md). Sigue sin decirse quién fue.

**Guía de producción para R13–R17.** El hilo conductor es una transmisión de emergencia que se corta. Cada tramo devuelve una pista. El jugador descubre que en medio de una ciudad paralizada se sigue escuchando una cueca en el Parque O’Higgins. La siguiente parada se entiende sin leer todos los chistes. Son decisiones para implementar después de estabilizar la entrada.

## R13 · La víspera

**REEMPLAZADA en B106.** Manda [vispera/PLAN.md](vispera/PLAN.md). Lo de abajo es el diseño anterior y se conserva como antecedente.

**Fecha de ficción.** Santiago, viernes 17 de septiembre de 2027. De la última luz en La Moneda a la noche en las ramadas. El 18 empieza dentro de la Gran Fonda Gran. Corregir el rótulo actual de `inicio.html:264` y revisar la alternativa sin video, textos accesibles y cualquier fecha incrustada. Mantener 18Z, el título original, el 18 del logotipo y su Z verde. Diferenciar fecha del relato y nombre de la obra.

**Entrada sin nueva espera.** En campaña nueva repartir 12 segundos de relato entre las ventanas de marcha sin combate. Desde el primer cuadro se puede caminar. Usar una franja de radio de dos líneas como máximo, lejos de pies, controles y vida. La tabla usa segundos acumulados de narración. A máxima velocidad se llega de x 230 a la primera puerta en x 570 en solo 1,56 s. Al entrar en combate cortar la radio, guardar la frase interrumpida y retomarla desde el comienzo tras la oleada. Si se llega al kiosco sin terminar, priorizar la última frase sobre las anteriores. BCD muestra «VIRUS EN SANTIAGO · ÚLTIMA SEÑAL EN EL PARQUE» desde antes de romper la vitrina. Nunca poner al personaje bajo ataque para escuchar un texto. Mientras habla la radio, tocar OMITIR o pulsar la tecla O omite solo el relato y consume ese evento. Ataques, pausa y Escape conservan su función. Al entrar, marcar el prólogo como iniciado por personaje. Dentro de la partida en curso conservar el avance si se interrumpe. Marcarlo visto al acabar u omitir. Práctica, reintento, recarga y continuación no lo repiten. Pausa ofrece «Leer el parte» sin alterar el guardado.

| Tiempo narrado | Plano y sonido | Texto exacto para locución y subtítulos |
|---|---|---|
| 0–3 s | Palacio al fondo. Un volantín se enreda en el cable. Un dial busca señal | «Santiago. Diecisiete de septiembre de dos mil veintisiete.» |
| 3–6 s | Último bus, frenazo, radio de emergencia | «Un virus desconocido se extiende por la capital.» |
| 6–9 s | La sirena se pierde bajo pasos arrastrados | «Si alguien golpea la puerta… mire si respira.» |
| 9–12 s | Tres notas de acordeón sobreviven a la estática | «Queda una señal. Viene del Parque O’Higgins.» |

Rotular la fecha en pantalla «17 SEP 2027 · SANTIAGO» para lectura rápida. La voz de radio es humana, urgente y contenida. Reservar la voz monstruosa para el título. No atribuir el boletín a una autoridad real. Bajar la música 5 dB bajo voz con entrada de 80 ms y salida de 350 ms. La radio deja oír re–la–fa, las tres primeras notas del motivo existente. Repetirlas en el aviso de puertas como variación instrumental y en el acordeón lejano. La banda completa re–la–fa–mi en la fonda sin alterar el compás de E01. Silencio y movimiento reducido conservan todas las pistas. Si el arte o audio faltan, rotular como provisional y dejar su aprobación pendiente.

### El Kioskito · una noticia útil antes del remate

Después de la última oleada del kiosco reutilizar `game/stages.js`, aviso de vendedor de 260 pasos, descartable sin inmovilizar. Primera mitad «¡Oiga! La señal sale de la Gran Fonda Gran». Segunda mitad «Metro Baquedano → Los Héroes → Línea 2». Mantener la flecha hacia el oriente. La salida de La Moneda no indica una estación falsa. BCD anticipa la pista aunque el jugador destruya todos los televisores. En Santa Lucía la estática se vuelve un pulso. En Plaza Baquedano reaparecen las tres notas. En el acceso L1 la dirección es San Pablo.

| Cabecera satírica | Titular de utilería |
|---|---|
| El Mercurio | «Apocalipsis zombi en la capital. ¿Qué hará el Gobierno?» |
| La Tercera | «Chile resiste. Una radio sigue al aire en el Parque O’Higgins» |
| La Cuarta | «¡Se levantó el finao y pidió otra empaná!» |
| La Segunda | «Última hora. La Alameda avanza a paso de muerto» |
| El Siglos | «¡Los zombis unidos jamás serán vencidos!» |
| Revista Plan B | «Qué hacer en un apocalipsis zombi si te pilló en la micro» |
| Revista ¿Y ahora? | «Cómo saber si tu pololo es zombi o solo te dejó en visto» |

Componer una pared llena de diarios y revistas. Dos portadas grandes arriba, cinco secundarias abajo, texto dibujado en capa editable y cabeceras con diseño propio. Mostrar un solo titular ampliado al pasar sin combatir, según el progreso de la ruta. En pausa ofrecer el índice de las siete portadas ya vistas en el local. Nunca exigir lectura para avanzar. Identificar las portadas como «Edición ficticia de 18Z» en el detalle y en cualquier imagen exportada. No presentar las bromas como noticias reales.

## R14 · Una Alameda que responde

**Coordenadas de B78.** Mundo = cámara + x del personaje. Sectores de 0 a 1599, 1600 a 2999, 3000 a 4799, 4800 a 6999 y 7000 a 8099. Puertas en 570, 2210, 3800, 5970 y 7410. El GAM es un corte de fondo entre 4550 y 5480, sin puerta propia. Usar x de mundo, y de pies en el suelo 381–467. Poner los objetos al costado. Ninguno modifica el bloqueo de oleada ni es obligatorio para salir.

| ID fijo | x, y | Objeto, acción y premio exacto |
|---|---|---|
| M01 | 405, 390 | Caja de feria. Dos contactos. Entrega 100 pesos de utilería |
| M02 | 1090, 451 | Dos bolsas con un solo ID. Un contacto. Sale una marraqueta que recupera 10 de vida, máximo 100 |
| M03–05 | 1280, 1350 y 1420, y 390 | Multitienda ficticia BCD. Tres televisores tras una vitrina ya rota. Dos contactos por tele. Cada uno suelta 500 pesos una sola vez |
| K01 | 1870, 456 | Cajón de reparto. Dos contactos. Cae un bate para el siguiente encuentro |
| S01 | 3360, 390 | Poste «Santa Lucía». Dos contactos. La placa se suelta como arma |
| P01 | 5520, 455 | Semáforo averiado. Dos contactos. Queda un tramo corto, portátil, con sus tres luces |
| P02 | En el punto de la baja, dentro del corredor | Bastón del único blindado opcional. Una sola caída y ningún premio en la ruta clásica sin blindado |
| B01 | 7130, 389 | Caja de primeros auxilios. Dos contactos. Sale un corazón de 15 de vida, con tope de 100 |

**Reglas de impacto.** Reutilizar el mecanismo de `p.struck` y contacto de las mesas de `game/fonda.js:108–116` y `demo.js:590–606`. Separar los ID de decorado de las entidades. Puño y patada a pie aplican un contacto por ataque y objeto dentro de alcance frontal si la diferencia de y es menor de 33. Objetos con semiancho de 20 unidades. En locales con objetos contiguos afectar solo al primero en la dirección del golpe que todavía esté intacto o agrietado. Desempatar por ID. Un zombi en el mismo alcance sigue recibiendo su golpe. No sumar combo, bajas ni pausa de impacto extra por el objeto. El dibujo solo refleja el estado. El primer contacto deja una grieta y una muesca luminosa. El siguiente suelta el premio sin crear obstáculos. Bolsas pasan directamente a rotas.

**Lenguaje visual.** Luces del televisor cian sucio, motas de estática y una cuña de cobre en la esquina que se desprende. El primero todavía dice «SEÑAL 18». Al romper el último, cortar el zumbido y dejar sonar una sola nota de acordeón. En movimiento reducido mantener ruido fijo y cambios de estado sin destellos. Las bolsas sueltan una boleta que dice «Total a pagar · un ojo de la cara». Contraste de texto pequeño ≥ 4,5 a 1 y señales diferenciadas por forma. Borde lima más muesca para soltar, rombo oro para recoger, franja roja quebrada para peligro. Verificar a 640 × 360 y sin color.

**Recogida y contabilidad.** Botín a 24 unidades por delante del objeto o del enemigo hacia el jugador, siempre accesible en el corredor y dentro de la zona actual. Radio de recogida 38 en x, 24 en y. Dinero y salud por contacto. Con salud completa dejar el alimento en el suelo hasta consumirlo o abandonar el tramo. Los pesos son ficticios y opcionales, se muestran en el resumen de Alameda como «Vuelto rescatado · $1.600» si se recogió todo. No cambian los puntos, no se venden ni compran. Cada pago depende de su ID. Conservar el recorrido de referencia de `test-ruta` con 3210 + 1000 + 5 × salud final y bajas 3, 7, 13, 20 y 23.

**Control de partida.** Extender el control de Alameda con un bloque opcional versionado para decorado. Registrar al mismo tiempo que el control de sector los ID resueltos, estado de cada objeto, recogidas pendientes dentro del nuevo tramo accesible, arma urbana y usos pendientes. Derivar el dinero de los ID cobrados, sin otro contador persistente. Restaurar la fotografía anterior completa al perder vida o recargar, incluidos los pesos anteriores. Los premios posteriores también retroceden. Evitar guardar cambios parciales al pausar, cambiar asistencia o perder vida. Rechazar duplicados, ID ajenos, munición imposible o posiciones fuera del tramo. Si falla este bloque, conservar la partida base y descartar la extensión. Partidas antiguas deben seguir cargando. Ningún objeto urbano viaja al vagón.

## R15 · Armas de ocasión

Usar un único espacio de arma temporal. Los implementos urbanos se ofrecen al acercarse y se recogen mediante la acción contextual E, el control accesible o el barrido hacia abajo junto a la etiqueta «↓ TOMA». Así se puede pasar de largo incluso con las manos libres. Esta excepción local conserva la recogida automática de los tres poderes de las ramadas. Si ya hay arma, «↓ CAMBIA» reemplaza la anterior sin duplicarla. Puño usa el implemento. Patada, salto, agarre y esquiva permanecen. Si hay que soltar un poste mientras se lleva arma, permitir la patada. Al agotar usos, volver al puño después de levantar el dedo. Guardar solo el ID y la durabilidad validada, nunca referencias al dibujo.

| Implemento | Preparar / activo / recuperar en pasos | Alcance a y 421 | Daño | Usos | Blancos por golpe |
|---|---|---:|---:|---:|---:|
| Bate | 5 / 5 / 12 | 172 | 27 | 5 | 2 |
| Letrero | 7 / 6 / 14 | 190 | 31 | 3 | 2 |
| Semáforo | 11 / 7 / 20 | 210 | 44 | 2 | 3 |
| Bastón retráctil | 4 / 4 / 10 | 153 | 23 | 6 | 1 |

Aplicar `hondo` al alcance, profundidad menor de 33 y un solo daño por blanco por ataque. Priorizar cercanía y después orden de aparición. Restar un uso por golpe que llega a uno o varios enemigos, incluso si bloquean. Fallar al aire no lo desgasta. No permitir daño accidental a los puestos, transeúntes o al portador. Un sonido de metal corto al soltar la pieza. En el semáforo la primera luz se apaga al primer impacto y la segunda al último. Conservar al menos una silueta de mano y el contacto de los pies. Sin aumentar el tamaño del personaje ni del mundo. Alertar visualmente cuando queda un uso.

## R16 · Un carabinero zombi de Fuerzas Especiales

**CAMBIADA en B106.** Ya no es opcional ni sale en la plaza: es Paco Zombie, el jefe de Metro Baquedano. Ver [vispera/PLAN.md](vispera/PLAN.md).

Una sirena distorsionada contesta al semáforo cuando cae. Si el jugador desprendió P01 **antes** de la puerta de Plaza Baquedano, reemplazar al pesado de la segunda oleada de plaza por el blindado. Nunca sumar otro enemigo. Si se llega sin activar el evento, mantener la oleada histórica. Congelar esta decisión al cerrar la puerta. La variante es un zombi adulto inequívoco, uniforme verde oscuro roto, casco ladeado, visor opaco con grieta en diagonal y ojos fuera de color. Silueta ancha y paso asimétrico, distinta del corredor y del agente de terno.

- Salud 90 frente a los 60 actuales del pesado. Usa su rol a efectos de 200 puntos base, multiplicador, reserva y límite de tres rivales. No inventar un rol sin salud en `reinforce`. Conservar la enseñanza de B78, donde la patada contra guardia se bloquea. Un puño, especial o arma rompe la guardia y aplica su daño normal. Sin guardia se puede agarrar. Con asistencia empezar sin guardia.
- Ataque propio de empujón con escudo. A menos de 130 unidades y en el mismo carril, marcar el suelo durante 42 pasos, 54 con asistencia. Fijar dirección y carril al inicio. Tras el aviso, alcance 138 y diferencia de y menor de 27 durante 6 pasos. Máximo 12 de daño una vez. Reutilizar el daño y la recuperación del jugador existentes. Un cambio de carril, un salto válido o interrumpir el aviso lo evita. Queda expuesto 54 pasos, sin recuperar guardia. No activar al mismo tiempo que el aviso del corredor.
- Al derrotarlo, una baja por la vía común y el bastón P02 incluso si el golpe final fue un lanzamiento o especial. Elegir el bastón para esta versión por su lectura a corta distancia y porque no exige apuntar ni añadir botones. Dejar la pistola fuera del alcance actual. Si en otro ciclo se aprueba un proyectil, ensayar solo una variante de utilería con tres disparos de confeti que aturden, sin munición persistente.

## R17 · Continuidad y prueba de aceptación

1. Recorrer sin objetos con los tres jugables. Comparar con B78 puertas, reservas, salud, bonos, guardados, dos orientaciones de mano y llegada a la escalera. Repetir explorando todos los objetos. De ida y vuelta no reaparecen recompensas ni se corta el desplazamiento. En pausa la física y la estática quedan detenidas. A 30/60/120 Hz se obtienen los mismos resultados con las mismas entradas por paso.
2. Repetir con cada arma, dos enemigos y una tele superpuestos, contacto sostenido, fallo al aire, último uso, guardia, interrupción, cambio, baja por lanzamiento, pérdida de vida y recarga. Cobrar como máximo $1.600. Verificar 23 bajas con y sin blindado. El final de plaza espera a todos los rivales y reservas. Confirmar que el arma urbana no cruza al Metro y que el equipo de ramadas sigue cruzando a la fonda.
3. Al bajar por Baquedano, «STAGE 1 CLEAR · RUMBO AL METRO». Los Héroes es combinación. Tras bajar en Parque O’Higgins, «STAGE 2 CLEAR». En la feria se oye la transmisión ya nítida. Cruzar el arco produce «STAGE 3 CLEAR». En la fonda, al dar medianoche, la última frase de la banda se corta en la tercera nota. La cuarta nota resuelve el tema de victoria al vencer a la jefa en E06. Conservar E03 y su resultado alternativo sin victoria. No anticipar un cierre del cuarto escenario en B78.
4. En la postal ya existente de Alameda, ofrecer el reconocimiento «Sobreviví a la Alameda» y, si se recogieron todos los pesos, «Hasta el vuelto sobrevivió». Conservar puntaje, personaje, asistencia y etapa. Logo 18Z original, firma discreta de Neuralia y enlace al juego. Previsualizar antes de compartir por la hoja del sistema. Ofrecer descargar si el destino no acepta archivos. No publicar automáticamente ni prometer conexión directa con una red. Cancelar vuelve al mismo resultado, sin repetir el bono. Verificar legibilidad en pantalla de teléfono y que ningún botón social bloquee continuar.

**Criterio de dirección.** Alguien que no escuchó la radio y evitó romper cosas debe saber que tiene que entrar al Metro. Alguien que exploró debe haber descubierto un chiste, un cambio en la pelea y una historia que pueda contar.
