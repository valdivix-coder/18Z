# Regresión de *Zombies en el 18*

```bash
cd pruebas && python3 correr-todo.py            # todo
cd pruebas && python3 correr-todo.py rotulos    # una sola
```

Decide por el **código de salida** de cada suite y por nada más. Si una
suite declarada no está en el disco, **falla** en vez de saltársela.

## Qué protege cada suite

| Suite | Qué vigila | De qué fallo real nació |
|---|---|---|
| `chk-arnes.py` | El arnés mismo: disco ↔ corredor, que cada suite pueda fallar, que todo esté en git | Las pruebas vivían fuera del repo y se perdieron enteras al reciclarse el entorno. Y una suite imprimía sus fallas saliendo con código 0: la regresión la contaba en verde |
| `chk-relevo.py` | Tablero, fichas y dependencias | La portada y el plan quedaron en versiones distintas. No sustituye las pruebas del juego |
| `test-combate.py` | Contactos, esquiva, agarre y recuperación; el salto ya no existe | Evita cambios de ritmo y repeticiones automáticas involuntarias |
| `test-inicio.py` | Entrada, segunda visita y encuadre táctil | Comprueba ambas manos, rotación y zoom |
| `chk-arte.py` | Los dibujos: recorte aplicado, sin fondo colado entre el pelo, rostros en proporción | Quedaban medialunas blancas entre los mechones de La Primera y La Mon |
| `chk-hoja.py` | El revisor `herramientas/hoja.py` del encargo de arte | Acepta los ejemplos que se le dan al ilustrador y rechaza, por su motivo, las hojas rotas a propósito: medida, fondo, pose que falta, texto, pies, alto, sentido, borde y, al caminar, cabeza que se corre y zancada que no abre |
| `chk-icono.py` | El icono de la app: sin alfa, sacado del logotipo, zona segura del maskable, manifiesto y service worker | Todo esto falla en SILENCIO: un icono con alfa se ve como un cuadrado blanco en el lanzador y solo se descubre con el juego ya instalado |
| `test-reparto.py` | `PERSONAJES` es la única lista; lo declarado calza con el archivo | Había dos listas paralelas con los nombres escritos dos veces |
| `test-portada.py` | El presupuesto vertical de 540 px: suelo, botón, logotipo | El botón «TOCA PARA INICIAR» se sentó encima de las botas de La Mon |
| `test-seleccion.py` | Los cuatro en pausa muestran solo su nombre y no se pueden tocar. Grilla, panel PLAYER 1 desde el primer cuadro, escala compartida, pies sin cortar | El personaje no aparecía: un `opacity` en línea le ganaba a la regla del reposo |
| `test-rotulos.py` | Ningún nombre rompe su placa, por largo que sea | La regla deducía el cuerpo de letra del largo del nombre con umbrales a mano |
| `test-transiciones.py` | El corte tapado por el destello, el rebote de la cortina, la vuelta | Se fundían las dos escenas: el momento más caro de la app |
| `test-gestos.py` | Que ningún toque se trague en silencio | `<button disabled>` ni recibe el evento; y dos sacudidas seguidas se anulaban |
| `test-audio.py` | El ambiente no se corta; el botón no se pega | Se apretaba una vez y quedaba pegado |
| `test-demo.py` | Intro, activación de música, combate, pausa, victoria y derrota | Verifica tanto la entrada directa como la selección de Pedrito |
| `test-ruta.py` | Campaña y progreso | Tres héroes, cámara, reanudar, derrota y postal |
| `test-metro.py` | Línea 1: el vagón y el contrato de las puertas | Ninguna hoja abierta con el tren en marcha, en ningún paso de la pata entera. Lee del propio `demo.js` qué le exige el motor a un escenario, para que el contrato no se escriba a mano |
| `test-ramadas.py` | Etapa 3: las Ramadas | Cuatro puertas (2, 3, 3 y 3), solo el arco paga bono y postal 3, retroceder no repite, reanudar en el tercer sector y práctica aislada. El parque con sus dibujos de verdad (B132): sin agujeros ni líneas en las uniones, cada sector se reconoce solo, nada tapa el arco ni se mete en el piso, y con movimiento reducido todo queda quieto. También el equipo (D03): cono, pulsos, 1200 pasos, pausa, agotar, recoger y sustituir; y la parrilla (D04): cocción, vuelo, alcance, daño, giro y letras sin invertir; y la bazuca (D05): radio de daño, espera entre tiros, alcance y sexto tiro; y la carga (D07): guardar, restituir, rechazar lo imposible y desechar proyectiles al dejar el nivel |
| `test-fonda.py` | Etapa 4: la Gran Fonda Gran (entrada) | Cuatro grupos de 4, 4, 3 y 3 con máximo tres activos, corredor libre de 70, control previo a la grieta, corazón y elección de arma sin duplicar, parada explícita sin victoria ni bono, y **el receptor real de la carga de D07** con cada equipo y sin equipo. El salón pintado (B132): piezas y cuadros completos, mesas en tres estados, banda y cueca al compás de la partitura |
| `test-medicion.py` | Medidas locales | Inyecta contadores en memoria para comprobar reloj, pausa, daño y primera pose. |
| `test-guardia.py` | La pose de combate del selector no es un péndulo | Todo —peso, flexión y finta— salía del mismo seno: se veía fluida y mecánica a la vez. Anota además dos medidas que se probaron y NO separan |
| `test-estable.py` | El juego no cambia de tamaño solo | El ancho del mundo salía de la proporción visible: esconder la barra del navegador movía 109 px de mundo y un 10 % de zoom a mitad de pelea |
| `test-clasificador.py` | R12: el esquema de gestos | Clasificador puro contra las fronteras de la tabla (12/13 px, 27/28 px, 1,34/1,35, pasos 15/16, posición final, excursión máxima, pista tras dos fallos) y juego con toques reales en ambas manos y tres pantallas: toque, barridos, contextos de «abajo» con etiqueta y revalidación, carga y poder, daño, asistencia, las tres armas, volver a Botones sin perder partida y preferencia local |
| `test-energia.py` | B133: los caídos y la energía | Una partida jugada sola da lo mismo, paso a paso, con cuerpos en el suelo y sin ellos. El cuerpo cae, queda pegado a la vereda (en el tren, al vagón) y se desvanece; seis como máximo; movimiento reducido y pausa. Completo de Paco, MC y el conductor, sopaipilla con 60 o menos, nada se cobra dos veces al recargar. B137: la comida se absorbe siempre al pasar, mastica o bebe, y con la vida llena queda de colación. 29 roturas a propósito |
| `test-sonidos.py` | B137: cada cosa suena a lo que es | Todo nombre de sonido que el juego pide existe (uno mal escrito no da error: simplemente no suena). Mide la onda de cada uno: ni mudo, ni más fuerte que un golpe, romper dura más que golpear, el vidrio es agudo y la máquina hueca, y no hay dos iguales. `python3 test-sonidos.py tabla` muestra las medidas. Que suene bien lo dice un oído |
| `test-casa.py` | B138: la firma de Neuralia, un toque, la intro a 60 y el golpe del logo | La firma es lo primero en toda apertura, con los trazos del archivo de la marca y sin esperar a la red. Un toque: antes de medio segundo corre la intro y suena la música, sin segundo aviso. Sesenta cuadros parejos, ninguno repetido, y menos de 5 % perdidos. El golpe suena a menos de 60 ms de que el logo toque fondo. Silencio elegido, video caído, señal mala, ahorro de datos y movimiento reducido |
| `test-etapas.py` | B138: las etapas 3 y 4 cerradas | Se mide con un nombre propio y no en «localhost», como lo recibe el público. Ni la portada, ni el selector, ni una partida cortada, ni pedirlo por código entran a una etapa cerrada; lo guardado queda idéntico y vuelve al cambiar el número |
| `test-horda.py` | B137 y B138: la horda, la máquina de bebidas y el choque del tren | Cuarenta o más a la vista, de borde a borde. Quieto en medio de la horda nadie lo toca ni lo mira; un golpe a uno despierta a todos, rodean por los dos lados, por turnos y sin salida hasta vencerlos. Diez golpes, uno por ataque, y una sola lata. El reloj del conductor mide 55 unidades o más, suena bajo quince segundos y al expirar el tren choca. Al reintentar está el completo |
| `test-casco.py` | F02: el casco de minero y las armas de 30 segundos | 8 luchadores × 2 lados × 3 profundidades, en cada paso del lanzamiento y en todas sus poses: el casco sigue a la cabeza, deja los ojos a la vista y CODELKO nunca se lee al revés (mira el dibujo final). Tirar no arma brazos. Contraste de la marca medido en el archivo. Daño 34 y un rebote de 17 a uno solo, nada antes de soltarlo, ocho lingotes, pausa. Uno en la vereda, guardado solo en un control, sin viajar al Metro. La etapa entera jugada con él |
| `test-aliados.py` | F03 y F04: quienes bajan a ayudar | Uno por escenario, una visita por partida en un tramo sorteado que no cambia al recargar. Nunca golpean a quien juega ni rematan; no tocan puntaje, racha, bajas ni a Paco Zombie. Los cinco movimientos del que baila: mortales siempre hacia atrás, y al girar las dos manos en un poste que se ve; se queda 45 segundos, o 30 si la pelea termina antes; la ronda de los chinchineros, donde nadie golpea. Que el que baila no tenga nombre en ningún texto ni archivo. Las dos etapas enteras con visita en cada tramo |
| `test-equipo.py` | D06: las armas en los siete cuerpos | 7 luchadores × 3 equipos × 2 lados a tres profundidades: el arma se ve, va del lado que corresponde, mide lo mismo respecto del cuerpo, deja el rostro libre y no deja rastro al quitarla; bate, letrero, semáforo y bastón nacen del puño; textos nunca al revés; al caminar nada salta; lo lanzado sale de la boca del tubo o de la mano; pausa y costo de medir Además, COMO SE TOMA: cada mano en su empuñadura, puño atravesado, muñeca en su rango, puños a la vista y la pieza asomando por los dos lados, quieto, usando, caminando y saltando; y el choripán en la mano desde la reja |
| `test-zombis.py` | R18: qué zombi sale en cada lugar | Las ocho trazas en su lugar; en 40 partidas ningún traje típico sale de la Gran Fonda y todos los de la casa aparecen en cada una; las visitas rotan y nunca se cargan más de dos; con traje o sin él, las mismas reglas; sin dibujo, con uno roto o con uno que no llega, sale el zombi de siempre; `zombi.py` rechaza ocho errores por su motivo |
| `test-historia.py` | N1–N6 y F01: la víspera, de los noticieros al cierre | Cada portada llena su hoja, sin texto encimado, fuera ni bajo un gancho, y quien juega comenta cada página en la misma ventana; leer detiene el juego (ni pasos, ni daño, ni reloj) y un dedo pasa una página; el día va de 08:12 a 22:30 con estática entre canales; el Parque O’Higgins se nombra una sola vez antes del papel y nadie nombra a personas reales; una vez por personaje; el papel es obligatorio y sobrevive a cerrar el juego; ningún texto queda bajo un botón en 640×360, 844×390 y 932×430; movimiento reducido sin nada en marcha |
| `test-decorado.py` | R14: cajas, bolsas y televisores de BCD | Tabla de seis objetos (ID, sitio, contactos, premio), un contacto por ataque y objeto y solo al primero en la dirección del golpe, botín a 24 hacia el jugador y recogida 38/24, comida con salud llena que se queda, una recompensa por ID y tope $1.600, fotografía solo en sector despejado (perder vida no guarda) con retroceso al restaurar, nueve bloques inválidos descartados sin perder la base, partida antigua, botiquín del Metro, dibujo por estado y muesca lima |
| `test-armas.py` | R15: bate, letrero y semáforo portátiles | Tabla de pasos, alcance, daño, usos y blancos; dos contactos y pieza solo ofrecida (se puede pasar de largo, E o «↓ TOMA»/«↓ CAMBIA»); un solo espacio sin duplicar; un desgaste por ataque que contacta (aunque bloqueen) y ninguno al fallar; cercanía y tope de blancos; pasos de preparar medidos; agotarse devuelve el puño sin cargar el poder; el control guarda solo ID y usos validados en sector despejado y restaura el último; el arma no viaja a otro escenario; P02 inexistente |
| `test-blindado.py` | N4: Paco Zombie, el jefe de la Alameda | Sale siempre y solo al final; el escudo rebota patadas y se abre a puños; empujón avisado, evitable, de un solo daño y que nunca coincide con otro aviso; no se le encadena sin fin; a media vida pierde el escudo, suelta un bastón y carga; una baja, 500 puntos y el papel siempre antes de la escalera |
| `test-continuidad.py` | R17: la Alameda de punta a punta | Un guion juega la campaña entera con las teclas: ruta clásica y explorada, tres luchadores, botones y gestos (3/7/13/20/24 bajas, $1.600 exactos, blindado, sin pasar de tres rivales); 30/60/120 Hz; pausa que detiene la estática; postal con sus dos reconocimientos, descarga, cancelar y retomar tras recargar sin repetir bono; la misma señal en las cuatro etapas, también por escrito; parada antes de los jefes |
| `test-jefe.py` | E04: el Emperador y su relevo al 50 % | Ciclo de 480 pasos, un cuarto del daño fuera de la exposición por todas las vías (puño, equipo, bazuca, especial), carga evitable con carril fijo, dos agentes como máximo y sin puntos que cosechar; 301−1, 301−46 y dos daños a la vez dan UN relevo limpio, un corazón y ninguna victoria; ver, omitir o tocar dos veces dejan el mismo estado; recargar o perder una vida vuelve al control previo con el jefe entero; un guion lo derrota esquivando y castigando; El Toño sigue sin jefe |
| `test-lucia.py` | E05: La Vieja Lucía, el segundo duelo | El primer paso jugable es idéntico por seis caminos (ver, omitir al inicio, a la mitad, al final, dobles toques), sin Emperador ni agentes residuales; ronda sacos, seguidoras y fuego con sus pasos; inversión bajo 340 (341 y 339) sin cambiar a mitad de ataque; un carril libre alcanzable desde cualquier posición, reaccionando tarde; pausa, asistencia; un guion la vence y no hay victoria todavía |
| `test-final.py` | E06: la victoria y los dos finales. Partes `reglas`, `registro`, `postal`, `menus` | Solo Lucía en cero concede la victoria; siete victorias y un alternativo sin mezclar las cuentas; cortar en la fiesta, los noticieros o el resultado no repite el bono; sin almacenamiento igual termina; postal de victoria o de intento en 1080 × 1920 y 1080 × 1350, con y sin COMPARTIR; perder en cualquier etapa también da postal; VER MI FINAL, JUGAR DE NUEVO y la zona de pruebas |
| `test-marcha.py` | Caminar, mirando lo que de verdad se pinta | Se alternaban paso, rodilla y GUARDIA: a mitad de zancada el cuerpo giraba al frente. Fija un paso con cada pierna, doce cuadros por segundo, la cara quieta, el zapato sin angostarse, la mochila sin crecer, la palanca a medias y el arrastre de los zombis |
| `test-poderes.py` | El poder de cada luchador que se suma | C01 «Respiro»: 18 a ambos lados dentro de 155, corta golpe, embestida y empujón, 1,5 s sin atacar, sin curar ni empujar; no contamina a los demás |
| `test-cortes.py` | Que nada saque de la pelea sin querer, y que un corte no se lleve la partida | El gesto «atrás» en plena pelea dejaba la página en blanco y al volver aparecía la portada. Mata la página de verdad y exige que la siguiente ofrezca seguir |
| `test-publico.py` | B134: los andenes y la gente de fondo del Metro | Las nueve estaciones se distinguen sin leer el letrero, en el dibujo y en el juego; la franja se repite sin ranuras; el nombre no queda tras las correas. La misma pelea, con gente y sin ella, da lo mismo paso a paso, no pide azar y no se guarda. Nunca pisan la franja de pelea; corren alejándose del zombi, por la puerta si está abierta; pausa y movimiento reducido. La combinación de Los Héroes calza con el recorrido: peldaños a la altura en que se camina, sin huecos y con los letreros bajo el marcador. 30 roturas a propósito |
| `test-cabina.py` | C08: del MC Zombie al freno | Cerrar en la pelea vuelve al inicio del jefe y no a Toesca, los guardados antiguos valen, la llegada se acredita al frenar; se camina a la palanca, apretar más seguido la baja antes y el tren se detiene justo en el andén; los jefes quedan tendidos; piso y durmientes comparten punto de fuga; FRENAR, PAUSA y la lectura responden con la otra mano en la palanca; cada aviso deja salida a quien reacciona 0,4 s tarde, con y sin asistencia. Por partes: `guardado`, `dedos`, `freno`, `avisos` |
| `test-pantalla.py` | La página no se amplía | Sin defensas, dos dedos SÍ la amplían (control). Con cada defensa sola —código, CSS, etiqueta— no se amplía en ninguna de seis pantallas; el navegador no recibe el segundo toque de una seguidilla; si algo la amplía igual, vuelve sola o se pausa y avisa; y ningún toque rápido de menú se pierde ni se duplica. Por partes: `codigo`, `css`, `etiqueta`, `resto` |
| `test-mandos.py` | Dibujos con el dedo, letras con el teclado | Ninguna letra ni nombre de tecla en el teléfono, ambas manos, tres tamaños; el toque en un hueco va al mando más cercano; doce golpes rápidos con la palanca tomada llegan los doce; JUGAR no elige a otro personaje |
| `test-memoria.py` | Lo que cerraba el juego en el teléfono | Copias de lienzo a lienzo por carga (≤ 40; eran 2.000) y por cuadro, ocho luchadores y seis escenarios; y en WebKit, menos de 1.000 MB jugando la campaña seguida. Al entrar a un escenario se sueltan las láminas de los demás. Sin WebKit lo dice y no lo da por medido. Por partes: `copias`, `orden`, `webkit` |
| `test-auditoria.py` | La auditoría del 24 de diciembre | Reintentar repite lo pedido; un fallo al preparar tiene salida; toda partida guardada se puede volver a abrir; los atajos del navegador no pegan; el sonido del tren reintenta; el Metro en marcha se compone con láminas iguales al dibujo directo; los fondos se adelantan al elegir; el juego entero corre bajo la política de seguridad de `vercel.json`; un robot juega al azar los seis escenarios y la práctica |
| `test-estabilidad.py` | R10: la matriz de estabilidad repetida por mano | 100 secuencias de dedos (pad, ataque, final normal, perdido en el elemento, cancelado o solo por la cuenta de dedos, y siempre la dirección opuesta al estar libre), 30 navegaciones con UNA sola pantalla activa y 20 interrupciones (oculta, foco, giro, pagehide) con la entrada soltada, pausa, reloj quieto y un solo bucle; la barra del navegador NO pausa. Semilla fija. No certifica teléfonos |
| `chk-matriz.py` | Que la matriz I, N, V y S no se pierda | Lee las suites y exige cada caso (I1–I5, N1–N4, V1–V5, S1–S4), las repeticiones de R10, el barrido de 30/60/120 Hz y que A11 (`plan/A11-HARDWARE.md`) siga separada y sin emulación |
| `test-sw.py` | Una versión entera o ninguna | El service worker iba archivo por archivo: con señal a medias servía el `inicio.html` nuevo con el `demo.js` viejo |
| `test-fisica.py` | El mundo no depende de la pantalla | Mismas entradas a 30, 60 y 120 Hz tienen que dar el mismo paso, vida y posición; y un cuadro de ocho segundos no adelanta el mundo de golpe |

## Cuatro trampas al medir — parecen fallos de la app y no lo son

1. **El escenario está escalado** (`transform: scale`). `offsetWidth` da
   píxeles de maquetación y `getBoundingClientRect()` los ya escalados.
   Mezclarlos inventa desbordes que no existen. Pasó.
2. **`offsetWidth` no ve las transformaciones.** Un texto condensado con
   `scaleX` sigue midiendo su ancho original. Para lo renderizado, el
   rectángulo.
3. **Medir a mitad de una animación.** El personaje del panel entra desde
   46 px más abajo durante 620 ms: midiendo antes, *todos* parecen
   cortados por el marco. Pasó.
4. **El eco de consola de un recurso que falta no trae la URL**, así que
   no se puede filtrar el favicon por ahí. Los 404 los vigila el
   detector de respuestas, que sí la ve.

## Cómo escribir una suite nueva

Parte de `ayuda.py`: levanta el juego en un puerto libre, abre el
navegador y salta la intro. Registra con `ok(condición, etiqueta,
detalle)` y termina con `ayuda.resumen("nombre")` — que **sale con
código distinto de cero** si algo falló. Después súmala a `SUITES` en
`correr-todo.py`: `chk-arnes.py` exige que disco y corredor calcen en
las dos direcciones.

**Una prueba que no puede fallar no es una prueba.** Antes de darla por
buena, rómpela a propósito y comprueba que cae.

R11 se verifica en `test-pulgar.py`. La fábrica solo se obtiene por inyección en el arnés hasta integrar R12. Comprueba coordenadas CSS, fronteras, ambas manos, independencia de dueños, salida y reinicio.

## WebKit, el motor del iPhone

`webkit.py` abre el juego en WebKitGTK (`sudo apt-get install webkit2gtk-driver xvfb`). Existe porque el cierre de B126 —1.600 MB al
empezar una pelea— no se veía en Chromium, que gastaba 360 con el mismo código. No es un iPhone: no reproduce sus gestos ni su límite
de memoria, y cualquier medida suya sirve para comparar versiones, no para certificar un teléfono.
