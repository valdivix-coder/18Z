# 18Z · Selección de luchador · Continuación del encargo 8

**Registro vigente · B175.** [Guardias y namasté de Pedrito](8C-04/LEEME.md). La confirmación ahora dura 1,1 s. Se aprobaron la [primera tanda](8C-01/LEEME.md) y la [segunda](8C-02/LEEME.md). [El Boris completa la tarima](8C-03/LEEME.md). Doce retratos, doce saludos y seis capas. La muestra no se monta. Pendiente de 8D la validación en teléfono físico. Las tablas de partida y el diseño temporal original se conservan como antecedentes de B170.

**Corte inicial del 1 de enero de 2027.** Simón aprobó la fase 2. La pantalla se mantiene sin banderitas superiores. La tarima conserva madera, asfalto, fierro, estrella y cinta frontal. Este documento registra la evaluación y el orden de trabajo futuro. No introduce cambios en el juego.

**Referencias** · [Muestra aprobada](muestra.png) · [Encargo 8](../../ENCARGO-8.md) · [Rostro de La Fiera](../../ENCARGO-10.md) · [Tablero del juego B170](https://github.com/valdivix-coder/18Z/blob/02ad822/plan/FRENTES.md)

## Decisión de producción

Trabajar desde la versión vigente de main para integrar el juego. Traer selectivamente los seis PNG del commit 3d6f9d6 de arte/encargo-5. La rama de ilustración parte de un juego anterior. No reemplazar el motor de main por el de esa rama. Conservar muestra.png solo como referencia. Mantener las caras, el vestuario, los poderes y el pelo aprobados. Aislar los futuros retratos del selector de los que usa la intro, el HUD y la prensa. Guardar cualquier dibujo nuevo como variante y comparar antes de sustituir.

| Orden | Resultado a demostrar | Punto de partida | Cuándo cerrar |
|---|---|---|---|
| 8A | Misma dirección, escala, encuadre y guardia en la grilla | 12/12 propuestos. 7/12 aprobados. [Últimos cinco en revisión](8A-03/LEEME.md). 0/12 integrados | Lámina comparativa de los doce y aprobación a escala móvil |
| 8B | Montaje 3 × 4, tarima y guardia natural | Arte 7/7. Capas incorporadas a main 0/6. Movimiento previo visible 11/12 | Los doce pasan el control de postura y navegación sobre la tarima integrada |
| 8C | Saludo al confirmar Iniciar | 12/12 ideas descritas. 0/12 implementados | Una transición por confirmación, con perfil normal y movimiento reducido |
| 8D | Validación de selección a juego | Pendiente | Pruebas de vuelta, entradas, continuidad de campaña y dispositivo real |

8A a 8D son subdivisiones de la tarea 2.7. No sumar cuatro cierres al tablero de 38 tareas. El arte de La Fiera y las franjas conservan sus fichas 2.6 y 2.5.

## 8A · Una grilla que se lea como equipo

El problema visible es la combinación de escala, dirección de los ojos y cantidad de torso. La Abuela, La Fiera, El Papito y La Soa Jané aparecen sin una mano en guardia reconocible. La Fiera mira de frente. La Mon y El Papito miran hacia quien juega. Tatán pierde espacio facial por la aureola. Los doce ya tienen una pose de cuerpo entero que sirve de referencia.

1. **Piloto de dos retratos.** El Boris fija la referencia de tres cuartos y puño cercano. La Soa Jané comprueba que la sonrisa se mantiene al incorporar la guardia. Enseñar ambos, normal y elegido, junto a los originales. El piloto y la segunda tanda se aprobaron. Las parejas indican afinidad de revisión. La entrega se agrupa en 2, 5 y 5 por indicación de Simón. Confirmar la variante de La Fiera del encargo 10 antes de cerrar 8A.
2. **Dirección.** Tres cuartos suaves hacia la derecha de la pantalla, hacia la tarima. Torso ladeado con hombro delantero visible. Mirada adelantada a la altura de los ojos. Evitar el espejo automático de flores, tatuajes, insignias y raya del pelo. Conservar las expresiones individuales, sin imponer una ceja elevada a todos.
3. **Encuadre.** Medir en la celda lógica de 160 × 112, origen arriba a la izquierda, multiplicar por cuatro en el original. Centro entre pupilas en (80, 36) con tolerancia horizontal de 6 y vertical de 3. Mentón en y 63 ± 4. Usar escala uniforme y desplazar. No estirar pómulos o frente. El pelo, el gorro y la aureola necesitan al menos 3 unidades de aire respecto al borde interior. Resolver el halo como elemento independiente. Si no cabe, ajustar su separación antes que reducir la cara.
4. **Guardia.** Una mano completa o reconocible entre y 51 y 82, nudillos o palma dentro de x 12–148. La segunda mano puede entrar parcialmente. Cuello y hombros transmiten intención. Nada esencial bajo la placa, que comienza en y 84. Conservar ojos, nariz y boca libres. Mantener los contornos y la luz ámbar lateral de la muestra. El color de selección pertenece al fondo y al marco.
5. **Evidencia.** Verificar con guías y luego sin ellas, en color y gris a 640 × 360 y 844 × 390. Probar primera y última columna con las flechas visibles. Rechazar un rostro estirado, una mirada frontal o un puño que desaparece por el rótulo. Confirmar identidad sin depender del nombre.

## Fichas de dirección · Piloto y dos tandas de cinco

Las intenciones de saludo se reservan para 8C. Son propuestas, sin aprobación individual todavía. Cada gesto debe leerse sin sonido y sin invocar el poder.

| Pareja | Luchador | Ajuste del retrato | Guardia en tarima | Saludo breve al confirmar |
|---|---|---|---|---|
| 1 | El Boris | Conservar lentes y barba, centrar los ojos y dar aire al puño | Apoyo algo adelantado, guardia compacta | Ajusta los lentes por el puente y asiente |
| 1 | La Soa Jané | Acercar el rostro, bajar un poco el mentón e incluir los nudillos | Base firme y hombros sueltos | Sonríe y levanta el puño a la altura del hombro |
| 2 | Falsate | Mantener ala del gorro, gafas y barba. Recuperar el puño cortado | Apoyo amplio, manos recogidas y respiración pausada | Abre la palma hacia arriba y recoge la mano al pecho con gratitud |
| 2 | El Toño | Mantener la línea del pelo y elevar la mano próxima | Eje vertical y mínimo desplazamiento | Cierra la mano con calma y sostiene la mirada |
| 3 | La Mami | Conservar la sonrisa, separar el puño de las perlas | Balance corto y guardia protectora | Saluda con palma abierta a la altura del hombro |
| 3 | La Tía Evelyn | Aumentar el rostro, conservar el corte del pelo y ambas manos | Cambio corto de apoyo, codos cerca del cuerpo | Se acomoda el puño de la chaqueta y asiente una vez |
| 4 | Pedrito | Girar algo hacia cámara sin perder la mirada derecha. Conservar bigote y pelo | Movimiento reposado y hombros bajos | Palmas juntas al centro e inclinación compasiva |
| 4 | Tatán | Elevar la aureola sin cortar el borde y alinear los ojos | Rebote corto y controlado | Pulgar arriba con una sonrisa breve |
| 5 | La Abuela | Mantener capa y expresión. Incorporar la mano con el abanico bajo | Guardia asimétrica, abanico fuera del rostro | Abre el abanico rosado con un golpe de muñeca |
| 5 | El Papito | Orientar la mirada a la derecha. Incorporar la palma abierta de la pose original | Palma de control delante y peso atrás | Vuelve la palma hacia sí en un gesto de invitación |
| 6 | La Mon | Enderezar el eje ocular y mirar a la tarima. Conservar flor y tatuajes | Rodillas flexibles y postura elástica | Marca un compás con los dedos y saluda con la cabeza |
| 6 | La Fiera | Usar la versión aprobada del encargo 10. Pasar del frente al tres cuartos con puño visible | Guardia alta, peso adelantado y mandíbula relajada | Sonrisa de lado y breve gesto de «vamos» con la mano |

## 8B · La tarima y la guardia

**Hallazgo comprobado.** B170 llama a Firma.guard desde SEL.choose. En identidad.js hay once configuraciones. Falta la clave interna falzate, aunque el personaje aparece como Falsate. La función sale antes de mostrar el lienzo. La prueba test-guardia.py elige solo el primer luchador con poder y pasa sus siete comprobaciones. Puede pasar aunque falte el movimiento de otro. La opción de movimiento reducido sí debe conservar la ilustración quieta.

- Registrar primero una prueba que reproduzca el fallo de Falsate con movimiento permitido. Incluir los doce identificadores derivados del juego. Comprobar que la imagen pertenece al seleccionado, el lienzo se vuelve visible, hay variación y no queda una guardia anterior tras cambiar de personaje. Ampliar las pruebas actuales sin rebajar umbrales.
- Montar fondo, título, casillas, plataforma, luz y placas. En 1170 × 540, fondo en (−55,0) a 1280 × 540. Título (30,4) a 694 × 98. Grilla en (40,104), paso (170,120). Conservar el orden alfabético dinámico de B170 al pasar a cuatro columnas, sin codificar la posición de los personajes ni añadir una decimotercera casilla. El orden de muestra es ilustrativo. Flechas verticales saltan cuatro posiciones, horizontales recorren la fila respetando los límites. Mantener selección por identificador.
- Plataforma y luz en (770,312) a 360 × 150. Suelas en y 346, correspondientes a y 136 del PNG. Centrar el cuerpo en x 950. Sombra de contacto debajo de cada pie. Nombre y focos en (760,12) a 380 × 76. Botón en (760,456) a igual tamaño. Reservar espacio para audio, volver, poder, guardado, ruta alternativa y nombres largos.
- Conservar el ritmo base de B170 de 1,92 s, respiración independiente de 3,1 s y retardo de manos de 95 ms como punto de comparación. Revisar apoyos, transferencia entre piernas, codos y continuidad del cuello. Mantener la silueta de la cabeza estable. Evitar el rebote uniforme, las manos elásticas y el desplazamiento de zapatos. Ajustar primero Falsate y contrastarlo con La Mon, la de mayor recorrido observado.
- Cambiar de selección reinicia la iluminación una vez y cancela la anterior. Probar chispazo de 65 ms, encendida hasta 300 ms y transición de 140 ms a media luz. Evitar destellos repetidos al recorrer la grilla rápidamente. Con movimiento reducido usar luz fija. No bloquear controles durante la luz.
- Aceptación por luchador. Al menos tres ciclos completos grabados, pie de apoyo con deriva máxima de una unidad lógica, sin deformación de ojos, manos o accesorios. Repetir el cambio rápido de elección, rotación, pausa, regreso y selección con imagen tardía. Ningún personaje fantasma. Medir por separado el tiempo de cuadro de interfaz y el ritmo del dibujo, cuyo temporizador actual apunta a 24 Hz. Probar el presupuesto del equipo de referencia de 20 ms en el percentil 95 y después comprobarlo en móvil.

## 8C · Confirmación y saludo por tandas

La confirmación de B170 llama a salir(true) y abre la ruta directamente. En la futura versión compartir una única confirmación entre toque, teclado y mando si existe. No dispararla al explorar retratos.

| Tiempo propuesto | Acción |
|---|---|
| 0–80 ms | Hundir el botón, reproducir una sola confirmación, fijar identificador y ruta. Comenzar la preparación sin guardar ni abrir dos veces |
| 80–320 ms | Pasar desde la guardia al gesto individual evitando saltos de posición |
| 320–480 ms | Dejar visible el saludo durante 160 ms. No añadir frases, ataques ni efectos que oculten la cara |
| 480–640 ms | Enlazar con la transición existente y abrir una sola vez el destino seleccionado |

La primera pulsación válida manda. Una pulsación doble, Enter sostenido o un toque simultáneo no encolan otra entrada. Esc o Volver antes de abrir cancela el saludo y restaura el selector. Al ocultar la aplicación pausar y al regresar conservar el estado. Al abandonar la vista invalidar cualquier espera. Si falta un recurso, continuar de inmediato. En movimiento reducido omitir el gesto y usar solo confirmación estática. Continuar partida, retomar tras un corte y ver el final mantienen el acceso directo. Respetar el silencio elegido y no superponer el golpe sonoro del inicio de etapa.

## 8D · Pruebas y entrega

- En B170 revisar inicio.html, identidad.js y demo.css. Contrastar pruebas/test-guardia.py, test-seleccion.py y test-luchadores.py. Sustituir las expectativas geométricas de dos filas por las de tres, conservando las pruebas de teclado, límites, navegación y retorno. Verificar con y sin partida guardada, ambas manos y el caso de El Toño.
- Probar los doce con toque y teclado, con y sin movimiento reducido, una cancelación y una confirmación duplicada. Verificar un único inicio y cero entradas residuales en la pelea. Guardados y parámetros de combate idénticos. Entregar evidencia de dispositivo real antes de cerrar la ficha. Seguir plan/CALIDAD.md para cualquier implementación.
- El cierre visual necesita una comparación contra B170 y otra contra la muestra aprobada. Incluir tamaño pequeño, tamaño ancho y vídeo corto del comportamiento. No autorizar publicación solo por aprobar el arte.

## Medición de referencia y estado por fase

Revisión local de main 02ad822, B170, y de la rama de arte 3d6f9d6. En Chromium con pantalla táctil simulada de 844 × 390 se eligió cada retrato, se dejó cargar 450 ms y se consultó el lienzo 24 veces a intervalos nominales de 80 ms. Se registró el recorrido del centro de la silueta del tercio superior en píxeles del lienzo de 360 px de alto y la cantidad de patrones de transparencia distintos en sus últimas 30 filas. Un patrón indica apoyo estable en esa muestra. No mide la velocidad real de un teléfono ni acredita calidad anatómica. No hubo excepciones JavaScript observadas.

| Identificador | Muestras visibles / 24 | Recorrido horizontal | Recorrido vertical | Patrones en la base |
|---|---:|---:|---:|---:|
| elboris | 24 | 16,52 px | 2,24 px | 1 |
| papito | 24 | 12,60 px | 2,60 px | 1 |
| eltono | 24 | 15,24 px | 2,31 px | 1 |
| falzate | 0 | — | — | — |
| abuela | 24 | 13,42 px | 3,87 px | 1 |
| fiera | 24 | 17,43 px | 3,18 px | 1 |
| lamami | 24 | 13,37 px | 2,53 px | 1 |
| lamon | 24 | 20,93 px | 4,27 px | 1 |
| soajane | 24 | 16,19 px | 2,51 px | 1 |
| tiaevelyn | 24 | 13,12 px | 2,15 px | 1 |
| pedrito | 24 | 18,33 px | 2,69 px | 1 |
| tatan | 24 | 16,61 px | 2,35 px | 1 |

### Plan de B170 hasta el cierre del Metro

| Frente | Hecho | Avance | Pendiente |
|---|---:|---:|---|
| Intro y portada | 8/9 | 89 % | Reconocimiento sin pistas con tres personas |
| Personajes y selección | 4/8 | 50 % | Franjas, rostro de La Fiera, selección y repaso de movimientos |
| Alameda | 7/11 | 64 % | Movimiento y audio de reportajes, cuatro caras de El Boris, repaso visual y rendimiento |
| Metro | 3/7 | 43 % | Repaso de vías y combinación, rendimiento, cierre y recorridos con los doce |
| Revisión | 0/3 | 0 % | Auditoría completa, último encargo y prueba en teléfono |
| **Hasta el Metro** | **22/38** | **58 %** | **16 tareas** |

Fuente para el conteo del juego, plan/frentes.json en main. Estas cifras cuentan tareas cerradas, sin ponderar horas. El indicador técnico de relevo.py (55/61) tiene otro alcance. No promediar ambos ni atribuir el 58 % al juego completo. Al cerrar solo la selección con pruebas, el frente pasaría a 5/8 y el tramo a 23/38. No anticiparlo.

**Diferencias con el inventario histórico.** Encargo 8 ya tiene 7/7 imágenes en la rama de arte. Las seis capas aún no están montadas en main. Encargo 10 tiene una muestra de ocho archivos, 12,5 %, y faltan las siete hojas de producción. El pelo largo de la apertura sirve de referencia. Verificar reconocimiento y confirmar variante de juego antes de propagar a 29 cabezas. Hay 6/12 franjas entregadas y 0/12 integradas. Conservar la aprobación explícita de Tatán con pesos chilenos aunque el inventario aún diga revisión. Probar primero Guitarrazo. Quedan por dibujar La Fiera, La Soa Jané, El Papito, La Abuela y las dos reservadas, La Mami y El Boris. Mantener en pausa las reservadas hasta indicación. Ramadas, Gran Fonda, final y La Camilita siguen fuera de este tramo.

### Informe obligatorio tras cada tarea

1. Indicar fecha, revisión de main, rama de arte y versión realmente probada. Explicar el cambio y qué sigue igual.
2. Mostrar antes y después para la tarea, el frente y el tramo hasta el Metro, siempre con numerador, denominador y porcentaje redondeado. Separar planificación, entrega gráfica, integración y validación. Si nada se cerró, escribir «sin cambio» y explicar por qué.
3. Adjuntar la evidencia adecuada, pruebas aprobadas y fallidas, límites de la revisión y enlace de la entrega. Aclarar si ya se puede probar en producción.
4. Enumerar las tres tareas siguientes en orden, con condición de cierre, dependencia y decisión pendiente. Pedir autorización cuando corresponda. Incluir el PDF de una página y el enlace del juego. Conservar un registro de aprobaciones para evitar repetir trabajo.
