# 18Z · Estado actual · Demo 05.3 · B59

El recorrido de La Moneda a Baquedano funciona con tres luchadores, ocho oleadas, puntos de control y cierre en los torniquetes. Están disponibles salto, patada aérea, agarre, esquiva y recuperación. El informe [gráfico](informe-05-3.png), el [texto accesible](informe-05-3.txt) y el [audio](informe-05-3.mp3) describen esta versión.

Se completaron 29 de las 55 tareas. La fase B reúne las nueve funciones previstas. La fase A necesita validación en teléfonos físicos. Los apartados de demos anteriores registran las decisiones de cada entrega. Para controles y criterios vigentes consultar `README.md` y `herramientas/avance.py`.

## Próximo tramo de la fase C

1. Recibir el resultado de etapa una sola vez. Mantener el personaje, los puntos y las vidas. Comprobar que la práctica siga independiente.
2. Probar un vagón de Línea 1 desde Baquedano hacia Universidad Católica. Separar en el código marcha, frenada, parada, apertura, embarque, cierre y arranque. Impedir el movimiento del tren con puertas abiertas y el ingreso de zombis antes de la parada.
3. Repetir el ciclo con pausa en cada estado, sin duplicar pasajeros ni oleadas. Verificar visibilidad de avisos y botones en ambos modos de mano. Extender el trayecto hasta Los Héroes solo después de validar este tramo.

## Archivo de versiones anteriores

# 18Z · Demo 03 · Santa Lucía

La portada vuelve al logo original y el selector muestra el icono completo.
La apertura interpola los cinco segundos originales a 360 fotogramas en 7,5 s.
Hay seis pistas accesibles en Banda sonora. Solo Santa Lucía es jugable.
El tema de combate se atenúa al recibir o dar golpes y durante la pausa.
Las voces de esfuerzo son sintéticas. Consultar README.md para regenerarlas.

Se revisó la rama claude/game-start-character-select-7x748f hasta acd7168.
Su arena tiene ocho fichas jugables y sustituye a La Mon y Falzate por La Primera
y Juancho. Se mantuvieron los tres atlas de la demo 02 y sus ocho fichas.
Se adaptaron el gruñido al anticipar el ataque, el aro de carga y el destello
dentro del lienzo. El especial sigue siendo automático a los 1,2 s.

## Historial

# 18Z · Demo 02 · Santa Lucía

El estado actual se describe en README.md. El selector muestra ocho personajes.
Pedrito, La Mon y El Toño tienen atlas de seis poses. Tatán, La Mami, El Boris,
La Soa Evelyn y Falzate tienen fichas estáticas. En combate solo se oyen ambiente
y efectos. K corresponde a patada y el especial se carga con J.
La partitura «Alameda en cenizas» acompaña la introducción y los menús.
Ejecutar `cd pruebas && python3 correr-todo.py` antes de publicar.

## Archivo de decisiones previas

Plan de producción y auditoría · Demo 01 · Santa Lucía
## 01 / Del primer toque a la primera partida
La primera entrega prueba si una persona reconoce el mundo de 18Z, entiende cómo pelear y decide repetir. El personaje jugable es Pedrito. El objetivo es sobrevivir a tres oleadas de dos, tres y cuatro enemigos en una sola arena.

### Auditoría de la base c68703c
El selector ya traía 18 retratos y 18 figuras de cuerpo entero. El botón Continuar volvía a la portada. El icono maestro de 512 px contiene el 18 rojo y la Z verde. El archivo logo.webp es el título largo. La app se instala como 18-Z. Se preservan identificador, ruta e iconos para mantener la continuidad de la instalación.

La intro de cinco segundos muestra el avance de la cámara desde los escombros hasta los zombies entre el bus y el incendio. El MP4 original tiene 1280 × 720, 30 fps y carece de pista sonora. Reproducirlo a 0,88× alargaba la entrada a unos 5,68 s. Las fuentes remotas también podían retrasar la primera pantalla.

### Cambios de la demo
Se conserva el metraje original a velocidad natural, con póster inmediato, botón para saltar, alternativa WebP y límite de espera ante fallos. El primer toque puede habilitar el sonido sin rebobinar. Se recuerda el silencio. El navegador del teléfono conserva la decisión final sobre la reproducción automática.

La portada reutiliza el arte del icono con una máscara de presentación, identifica a Neuralia y permite entrar con Pedrito directamente. Los demás personajes se pueden consultar en Ver reparto. Las fuentes se sirven junto al juego. La música original «La última micro» combina bajo, guitarra sintetizada, percusión y un timbre de lengüeta en 6/8. La mezcla reduce el ambiente para destacar el golpe y las cartas.

### Cómo evaluar la prueba
En horizontal, tocar Jugar con Pedrito y Pelear. Moverse con la palanca o WASD y flechas. Usar J para golpear y K para el tarot. Escape pausa. Al finalizar, repetir o compartir el resultado. El envío requiere intervención del jugador. Un enlace de prueba privado tiene acceso limitado.

Es una demostración corta. No incluye todavía salto, agarre, recorrido de cámara, armas de fonda ni la campaña. No se presupone que una partida ganada valide el equilibrio o la fluidez en un teléfono real.
## 02 / Reparto y dirección de movimiento
Recomiendo producir siete combatientes. Mantener las 18 fichas como galería y archivo. Posponer el resto deja tiempo para que cada uno se distinga al caminar, anticipar un golpe, recibirlo y recuperarse.

### Orden de producción
- 1 · Pedrito / Pedro Engel · pedrito. La coleta, el bigote y la estola granate enmarcan el gesto de soltar tres cartas. Ya se puede probar. Un objetivo recibe un impacto por abanico.
- 2 · La Mon / Mon Laferte · lamon. Contraste con Pedrito mediante patadas, giro de falda, tatuajes, flor roja y remate de onda sonora. Validar primero las poses con la ficha entregada.
- 3 · El Toño / José Antonio Kast · eltono. Guardia recta, traje azul y embestida corta. La ruta especial ocurre antes de combatir contra el primer jefe. El resto conserva el final de victoria.
- 4 · La Mami / Michelle Bachelet · lamami. Guardia estable y contraataque con paso lateral. Conservar la silueta de la chaqueta y la expresión del retrato al reducir el tamaño.
- 5 · El Boris / Gabriel Boric · elboris. Apoyo ancho, golpes pesados y recuperación más lenta. Reconocimiento por lentes, barba y postura.
- 6 · Tatán / Sebastián Piñera · tatan. Paso corto, desplazamiento rápido y halo del dibujo maestro. Centro de gravedad adelantado para distinguirlo del Toño.
- 7 · La Soa Evelyn / Evelyn Matthei · tiaevelyn. En la galería actual figura La Tía Evelyn. Conservar el identificador y probar el nuevo alias con el rótulo más estrecho. Especial de respuesta rápida.

### Control artístico
Antes de animar cada figura reconocible, reunir la lámina de referencia aportada y comprobar retrato, perfil y espalda. Pedir a cinco personas que reconozcan la caricatura sin etiqueta. Si menos de cuatro aciertan, corregir silueta y rasgos antes de dibujar más poses. Usar el humor de la situación, sin presentar la parodia como respaldo de los aludidos a Neuralia.

### Regla de movimiento
La demo usa pasos de simulación de 1/60 s y ordena por pies. El siguiente pase debe mejorar la caminata con apoyo, paso, contacto y recuperación. Dibujar al menos dos anticipaciones y dos recuperaciones por golpe. Fijar el pie de apoyo mientras dura el contacto. Probar con y sin pausa breve de impacto.
## 03 / Entregas por etapa
Cada entrega termina en una partida verificable en celular. Mantener el combate en Canvas 2D hasta medir los límites reales. Introducir un motor nuevo después de probar si resuelve un problema concreto.

### A · Ajustar Santa Lucía y el arranque
Probar al menos un iPhone con Safari instalado y un Android de gama media con Chrome. Hacer cinco arranques fríos y cinco calientes en cada uno, con y sin permiso de audio. Medir primer cuadro, toque, inicio de partida y errores al volver de segundo plano. Metas iniciales con red estable de 10 Mb/s y 80 ms de latencia, póster antes de 1,5 s e inicio de pelea en menos de 3 s tras pulsar Jugar con recursos en caché. Son objetivos aún por medir.

Probar simultáneamente la palanca y los dos ataques. Objetivo de 60 fps en gama media y al menos 30 en modo reducido. Registrar los tiempos de cuadro y el retardo de entrada. No ampliar el reparto hasta que la animación de Pedrito convenza en un teléfono y la estrategia de mantener pulsado un botón tenga una contrapartida.

### B · Alameda completa
Añadir La Mon y El Toño. Encadenar La Moneda, El Kioskito, la escalera de Santa Lucía, Plaza Baquedano y el descenso a Línea 1. Incorporar salto, agarre, esquiva, recuperación y guardado. Cerrar frente a los torniquetes. Probar omisión del diálogo y que el bono se acredite una sola vez.

### C · Metro
Añadir a La Mami y El Boris. Construir Línea 1 hacia San Pablo, combinación en Los Héroes y Línea 2 por Toesca hasta Parque O’Higgins. Verificar que las puertas solo se abran detenido, que el apagón permita esquivar y que el jugador tenga una salida libre al bajar.

### D · Ramadas
Completar el grupo de siete con Tatán y Evelyn. Introducir el terremoto con espuma de granadina, la parrilla roja y la bazuca de seis empanadas. Probar el giro de las tres armas en los siete cuerpos. Guardar la carga restante al cruzar el arco de la Gran Fonda Gran.

### E · Gran Fonda Gran
Completar la banda de cueca y las mesas rompibles. Probar la salida especial del Toño y el relevo al 50 % de vida del Emperador. Al omitir el diálogo, solo Lucía sigue atacando. La victoria y el final oscuro deben dejar registros separados.
## 04 / Neuralia y el lanzamiento
Usar el juego como demostración concreta del trabajo del laboratorio. La marca aparece en la apertura y en el resultado. Durante la pelea, el protagonismo corresponde a los personajes y al lugar.

### Prueba de producto antes de difundir
Invitar a diez personas a jugar sin instrucciones externas. Observar cuántas llegan a Pelear, descubren el tarot, sobreviven la primera oleada, vuelven a intentar y recuerdan Neuralia. Como criterio inicial, buscar ocho inicios sin ayuda, seis usos espontáneos del poder y cinco reintentos. Son metas de una prueba cualitativa pequeña, no cifras de retención del mercado.

### Marketing con una acción concreta
- Lanzar un reto de puntuación en Santa Lucía. El texto de compartir se completa con el puntaje real y el enlace de la partida. Solo usar la dirección pública después de aprobarla.
- Preparar tres clips verticales de 8 a 12 segundos con material real de juego. Mostrar el tarot justo antes del impacto, el giro de la parrilla y el momento en que Lucía devuelve una empanada. Los dos últimos esperan sus etapas.
- Publicar una nota de proceso de Neuralia con el boceto, una hoja de poses y el resultado. Añadir un enlace voluntario al portafolio desde el cierre cuando exista una URL aprobada. Mantener etiquetas de sátira y evitar atribuciones falsas.
- Medir en una segunda versión, con aviso de privacidad, inicio, fin, repetición y apertura de compartir. Distinguir la apertura del menú de una recomendación efectiva. La demo actual no agrega seguimiento ni envía datos a un servidor de marketing.

### Puesta en producción
La vista previa personal y la instalación vigente tienen orígenes distintos. Para actualizar la instalación de Vercel hay que publicar la versión probada en su dominio original. Mantener el nombre 18-Z y el manifiesto. Verificar en línea al cerrar y abrir la app, con especial atención al service worker y a que se vea DEMO 01. Si hay regresiones, volver al despliegue anterior.

### Límites de la prueba
Los fondos y las poses son recursos de prototipo. El combate usa dos clases de enemigo y una arena estática. Faltan validación física de audio, pruebas de batería, navegación offline completa y afinación de dificultad con jugadores. El uso promocional de figuras reconocibles requiere revisar derechos y mensajes antes del lanzamiento.
