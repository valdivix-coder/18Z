# 18Z · Refuerzos: la Alameda ampliada y el parque

**Plan de referencia.** Versión 5, 25 de diciembre de 2026. Son las fichas F01 a F04, **las cuatro hechas** (B131). Lo que sigue está en [ESTRATEGIA.md](ESTRATEGIA.md).

**Qué cambió.** Simón cambió el saco por un casco de minero y mandó a los chinchineros a las Ramadas del parque. Los cuatro luchadores en pausa siguen en [EN-PAUSA.md](EN-PAUSA.md).

## Qué queremos lograr

| Objetivo | Cómo sabremos que está |
|---|---|
| Que la Alameda sorprenda en cada partida | Una visita en un lugar sorteado: el bailarín o los chinchineros |
| Que todo lo nuevo parezca del mismo juego | Puesto al lado de un zombi, no se nota cuál es el dibujo nuevo |
| Que las armas se disfruten | 30 segundos de duración, y manos que de verdad sostienen lo que llevan |
| Que el juego llegue a la gente | La versión pública deja de estar atrás |

## La prueba en el teléfono

**La prueba de diez minutos.** En https://18-z-pruebas.vercel.app, con el teléfono en horizontal:

1. Empezar una partida nueva y leer los noticieros sin saltarlos.
2. Jugar la Alameda hasta El Kioskito y leer las ocho portadas.
3. Pelear tocando rápido con los dos pulgares. La página no debe ampliarse ni quedar en blanco.
4. Salir a otra aplicación medio minuto y volver.
5. Desde PRUEBAS, «Casco minero»: tomarlo, tirar los ocho lingotes, y fijarse si se entiende solo.
6. Desde PRUEBAS, «El que baila» y «Chinchineros».
7. Desde PRUEBAS, entrar a la cabina del tren.

## Lo que pidió Simón, punto por punto

| Pidió | Quedó en |
|---|---|
| Diarios que ocupen la página, con sus nombres y comentario | Hecho, B128 |
| Portada de «Zombies en La Moneda» en El Kioskito | Hecho, B128 |
| Logo de CODELKO todo en naranjo, parecido al real y con contraste | Hecho: va en una placa blanca del casco |
| Casco de minero en vez del saco; quien lo toma se lo pone y tira lingotes | Hecho, B131 |
| Armas de unos 30 segundos | Hecho: las cuatro |
| El bailarín: bajito, apretado, sin nombre ni logo, que se note de perfil | Hecho, B131 |
| Chinchineros en las Ramadas del parque, no en la Alameda | Hecho, B131 |
| Dibujos a la altura del estilo del juego | Se rehicieron con el pintor |
| Detener a los cuatro luchadores y sus armas; en el selector, solo el nombre | Hecho, B129 |
| Que el final quede para después | En pausa |

## El pintor: cómo se dibuja desde ahora

`arte/maquetas/refuerzos/pintor.py` arma cada figura como un volumen, la ilumina desde el mismo lado que el juego y la pinta con tramos de color, pliegues y contorno negro. Sale a la densidad de las hojas del juego. El bailarín es el mismo cuerpo en todas sus poses, así que no cambia de cara ni de tamaño entre un cuadro y otro. El saco, el bailarín y los chinchineros salen de ahí, sin esperar a nadie.

## Escala

Unidades del juego, con el contorno incluido. Un luchador mide 177.

| Pieza | Mide |
|---|---:|
| Bailarín | 148 de alto |
| Chinchinero padre / hijo | 163 / 110 |
| Saco lleno | 47 de ancho, 56 de alto |
| Lingote | 28 de largo |

## Fase 1 · Diarios y noticieros (hecha, B128)

**Nombres.** Tal como los dictó Simón.

| Antes | Ahora |
|---|---|
| El Mercurio | El Mercurios |
| La Tercera | La Terceras |
| La Segunda | La Segundas |
| La Cuarta | La Cuartas |
| El Siglo | El Siglos |
| CHV | SHV |
| Turno | Sin cambio |

**Portadas.** Página completa: una idea grande, una imagen que trabaja y todo el pie ocupado. Letra de 12 píxeles o más en el teléfono más chico.

**Noticieros.** La imagen ocupa todo lo que deja libre el texto, y el televisor de la vitrina crece.

**Comentario.** Una sola ventana, abajo, para portadas, noticieros y televisor: retrato, una frase y los botones adentro. Entra después de la imagen, para que primero se mire y después se comente.

**El cómic.** Octava lectura de El Kioskito: «Zombies en La Moneda», el título más conocido de Mythica Ediciones ([Tebeosfera](https://www.tebeosfera.com/entidades/mythica_ediciones.html)). La portada es un homenaje dibujado aquí, rotulado como tal; no reproduce la original. Comentario: «Un clásico de ficción. Ya no parece tanta ficción».

## Fase 2 · El casco de minero (hecha, B131)

![Casco](../arte/maquetas/refuerzos/casco.webp)

**Cómo es.** Casco amarillo con lámpara encendida, franja de cuero y una placa blanca con la marca en naranjo. Reemplaza al saco de B130: Simón vio que sostenerlo complicaba la animación.

**Cómo va.** Quien lo toma se lo pone y queda con las manos libres, así que camina, salta, patea y agarra con sus dibujos de siempre. Tirar también usa los suyos: guardia con el lingote en el puño, brazo estirado y afuera. Se planta un instante, igual que al pegar.

**El logo.** El signo antiguo del cobre: un anillo con una cruz debajo. Adentro va el signo peso; la cruz es de huesos. No pude abrir el original desde aquí: Simón compara y manda.

| | Lingote | Para comparar |
|---|---|---|
| Carga | 8 | Bazuca 6 |
| Daño | 34 al primero, 17 al del rebote | Choripán 24, bate 27, bazuca 46 |
| Alcance | 300, en arco corto | Choripán 325, bazuca 440 |
| Entre tiros | 30 pasos | Bazuca 33 |
| Efecto | Bota al primero siete décimas | La escoba de La Tía Evelyn |

**Dónde aparece.** Brilla en la vereda, entre la Biblioteca Nacional y el Santa Lucía. Uno por partida. Con un arma en la mano se ofrece en vez de tomarse solo. Perder una vida antes del control siguiente lo devuelve. No baja al Metro.

## Fase 3 · El que baila (hecha, B131)

![Quienes ayudan](../arte/maquetas/refuerzos/aliados.webp)

**Cómo es.** Bajito, 169 contra 177 (148 hasta B134; Simón lo pidió un poco más grande). Traje casero rojo y azul, apretado, con costuras y zapatillas. Sin nombre, logo, araña ni telaraña; se le quitó la malla de rombos del pecho porque de lejos parecía otra cosa. 39 cuadros pintados y su poste.

**La escena.** En la última oleada de un tramo sorteado —Biblioteca, Santa Lucía o la plaza— cae una soga y baja él. Pelea bailando entre 30 y 45 segundos, posa y vuelve a subir. Después queda bailando arriba del monumento de Plaza Baquedano.

| Movimiento | Qué hace |
|---|---|
| Caderazo | Bota a uno o dos que tenga al lado |
| Baile | Hasta tres zombis lo imitan, bailan sin querer y se caen |
| Vuelta en el poste | Barre a los que lo rodean, con las dos manos en el fierro. Si no hay poste de esquina cerca, le cae uno con su disco PARE |
| Mortal hacia atrás | Baila, se da vuelta en el aire y cae sobre el que tiene detrás. A veces, dos seguidos |
| Voltereta | Cae encima del que está más lejos |

## Reglas de quienes ayudan

- Una visita por partida. El lugar cambia entre partidas y no al recargar.
- Nunca golpean a quien juega y **nunca rematan**: el último golpe es de quien juega. Por eso no tocan puntaje, racha ni cuenta de zombies.
- No tocan a Paco Zombie ni a los jefes. No abren puertas. La oleada se gana igual sin ellos.

## Fase 4 · Los chinchineros (hecha, B131)

**Qué se ve.** Papá e hijo, con sombrero, chaleco, bombo a la espalda, platillos y el cordel al zapato, en las Ramadas del Parque O'Higgins: la entrada, la feria o el arco. El oficio pasa de padres a hijos ([The Clinic](https://www.theclinic.cl/2026/09/16/los-lizana-la-historia-detras-de-una-de-las-familias-mas-antiguas-de-organilleros-y-chinchineros-que-lucha-por-mantener-vivo-el-oficio/)), y por eso van los dos. 28 cuadros pintados.

**Qué hacen.** Entran tocando y se instalan al lado de quien juega, unos doce segundos. Dentro de su ronda, que se ve en el suelo, los zombis retroceden y no empiezan golpes. Cada vuelta bota a los que quedaron rondando. El bombo y los platillos suenan al compás de los dibujos.

## Lo que falta que decida Simón

1. Resuelto el 25 de diciembre: los canales (T13, MEGA, 24 HORAS, SHV) quedan como están y El Siglo pasa a El Siglos.
2. Los números de daño, alcance y duración son míos. Se ajustan jugando.

## Rehacer las láminas

`python3 arte/maquetas/refuerzos/retratar.py casco|aliados` saca capturas del juego. Las de los cuatro en pausa: `poderes` y `reparto`. Los cuadros de quienes ayudan se pintan con `aliados.py juego`; el casco, con `figuras.py juego`. Las piezas viven en `figuras.py`; `escena.js` las pone sobre las escenas reales.
