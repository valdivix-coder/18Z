# 18Z · La Víspera, segunda versión

**PROPUESTA. Nada de esto está programado.** Espera la aprobación de Simón. La maqueta de las 14 pantallas es [prototipo.html](prototipo.html), hecha con el arte real del juego y las mismas técnicas con que se construiría.

## Qué pidió Simón y cómo se resuelve

| Pedido | Solución |
|---|---|
| La introducción va en pantallas previas, estilo noticiero chileno, animadas y con GC | Cuatro canales ficticios y un corte de señal. Se avanza tocando. Reemplaza los textos que hoy aparecen caminando |
| La introducción cuenta poco | Solo tres hechos: hay un virus, la ciudad se apaga, nadie sabe qué pasará. **Ninguna mención al Parque O’Higgins** |
| Los diarios dan contexto social y político | Siete portadas a pantalla completa con el juego detenido |
| Todo mensaje avanza con un toque | Un solo componente de lectura para noticiero, televisor, diario y papel |
| Vencer a Paco Zombie deja un papel, no vida ni dinero | Pasa a ser el jefe fijo de la etapa, en Metro Baquedano |
| El papel se lee en primera persona, con contexto abajo | Manos con la manga del personaje elegido, letra con sangre y ventana de contexto |
| Después, la decisión, las escaleras y el cierre | Pantalla de decisión, objetivo «Baja al Metro», aviso junto a las escaleras, animación y STAGE 1 CLEAR |

## La consecuencia más importante

**El papel tiene que ser la primera vez que alguien oye hablar del Parque O’Higgins.** Hoy el juego lo revela seis veces antes: la cuarta frase de la introducción, el letrero de BCD, la portada de La Tercera, los dos avisos del vendedor y la pista de Plaza Baquedano. Hay que reescribirlos todos o el papel no sorprende. La señal de tres notas (re, la, fa) puede quedar, porque suena sin explicar de dónde viene.

## Guion

**Noticieros.** 19:42 «Extraño virus se propaga por Santiago». 20:15 «Mi marido se levantó, pero no era él». 21:03 «¿Me escuchan en el estudio?». 22:30 «Nadie sabe qué va a pasar», con el conductor ya convertido. Corte. «17 SEP 2027 · Santiago. La ciudad ya no contesta. Tú sigues en pie.»

**Televisor de BCD (3).** Cadena nacional: «La situación está bajo control», con el podio vacío. Matinal: la receta del día se interrumpe. Señal de ajuste con tres notas.

**Kiosko (7).** Gobierno discute catástrofe o feriado irrenunciable. Vecinos se organizan con ollas y turnos. Velorio en Maipú con el muerto bailando. Comercio sube el precio de las ollas. Sindicatos preguntan si un zombi tiene fuero. Qué hacer si te pilló en la micro. Cómo saber si tu pololo es zombi. Se reparte la burla a todos los sectores.

**Papel.** «Si alguien puede leer esto, vayan al Parque O’Higgins…». Contexto: «Al parecer el carabinero lo escribió con sus últimas fuerzas, antes de convertirse en zombi.»

**Decisión.** «Si queda alguien, está en el Parque O’Higgins.» «Por la calle no se llega. Pero el Metro todavía tiene luz.»

## Tareas, en orden

| | Tarea | Listo cuando |
|---|---|---|
| N1 | Pantalla de lectura común. El juego se detiene de verdad: sin pasos, daño ni reloj | Un toque avanza una sola página. Enter, Escape y «atrás» funcionan. Pausa, bloqueo del teléfono y corte no pierden el lugar |
| N2 | Noticieros de introducción | Salen una vez por personaje en campaña nueva, se pueden saltar y volver a ver desde la pausa. Sin red también. Movimiento reducido: sin temblor ni destellos |
| N3 | Televisor y kiosko a pantalla completa, con los textos nuevos | Se abren al acercarse sin enemigos, una vez. Después, solo si uno quiere. Letra legible en un teléfono de 640 × 360 |
| N4 | Paco Zombie, jefe de etapa, con barra de vida | Aparece siempre y al final. Se vence con cualquier personaje, con botones y con gestos |
| N5 | Papel, lectura en primera persona, decisión y objetivo | Sin leerlo, las escaleras no se activan. Cerrar el juego con el papel en el suelo no lo pierde |
| N6 | Bajada y STAGE 1 CLEAR | Mismo puntaje y traspaso a Línea 1. No se cobra dos veces |
| N7 | Arte definitivo del ilustrador: manos de los ocho personajes, hoja propia de Paco Zombie y conductor zombi | Reemplaza lo provisional sin tocar el código |

N1 a N6 se pueden hacer con el arte que ya existe. N7 mejora, no frena.

**Qué cambia de lo ya hecho.** El carabinero opcional de la plaza (R16) deja de aparecer ahí y su bastón ya no cae: sería el mismo enemigo dos veces. Las bajas de la etapa pasan de 23 a 24 y hay que recalcular los puntajes que fijan las pruebas de ruta y continuidad.

## Decisiones de Simón

1. **Nombres de los diarios.** Hoy son los reales. La maqueta propone parodias («El Mortuorio», «La Cuarta Dosis»), igual que los canales. Recomendado: es más gracioso, deja claro que es ficción y evita problemas con las marcas.
2. **Orden.** Recomendado: hacer esto ahora y dejar a Tatán y La Tía Evelyn para después. También se puede al revés.
