# 18Z · Demo 05.4 · De La Moneda a la Gran Fonda Gran

[Probar el juego](https://18-z.vercel.app/) · [Avance](avance.png) · [Auditoría B78](plan/ESTABILIDAD.md) · [Escuchar el informe histórico B61](informe-05-4.mp3) · [Texto](informe-05-4.txt)

[Informe B114](plan/metro/integracion.pdf) · [Metro y combinación](plan/metro/README.md) · [Sonido del NS-16 de SoccerFemCHI, CC BY 4.0](assets/metro-credito.txt)

**Para retomar el desarrollo**, leer [AGENTS.md](AGENTS.md) y ejecutar `python3 herramientas/relevo.py` desde la raíz. El [plan vigente](PLAN-18Z.md) y sus [fichas](plan/FICHAS.md) sustituyen los planes numerados. Hay un [mensaje para copiar al siguiente modelo](plan/PROMPT.txt).

**B167 · Intro 09.** [Máster, pistas y guía para editar](arte/entregas/intro-09/README.md) · [Traspaso de la versión](plan/TRASPASO.md). Los archivos de distribución se regeneran a partir de ese máster.

**Antecedente histórico · B83 · R11.** Base del movimiento libre del pulgar preparada y probada mediante el arnés. El esquema Gestos se habilitará al completar R12. Para jugar siguen disponibles los controles actuales. Las correcciones R06–R10 llegaron en B79–B82. El tablero mantiene 42/56 tareas, 75 %, y requiere validación física A06–A11.

Demo en JavaScript para celular horizontal. Desde la raíz del proyecto ejecutar
`python3 -m http.server 3000` y abrir http://localhost:3000/inicio.html.
En Vercel la ruta raíz sirve esa misma página. La demo 05.4 ofrece tres luchadores y cinco fichas.
Elige Campaña · 01 para ir desde La Moneda hasta los torniquetes de Baquedano.
Pedrito, La Mon, El Toño, La Mami, El Boris, Tatán y La Tía Evelyn tienen partidas independientes. La práctica de Santa Lucía se retiró en B126; las suites conservan un banco de pruebas sin escenario, que solo abre en la máquina de desarrollo.
La campaña continúa en Línea 1 hasta Los Héroes. Tras la combinación, toma Línea 2 y baja en Parque O’Higgins. En las ramadas puedes recoger el terremoto, la parrilla roja y la bazuca de empanadas. Usa J o Puño para el equipo y E para cambiarlo. La carga del último control se conserva al cruzar a la Gran Fonda Gran. El interior ya tiene banda y mesas rompibles. El Toño tiene su final alternativo. Los demás llegan hasta la grieta, con jefes y desenlace normal aún pendientes.

**Planificación B78.** El tablero acredita 42 de 56 tareas. El [plan de estabilidad](plan/ESTABILIDAD.md), los [gestos](plan/GESTOS.md) y la [nueva historia y objetos](plan/HISTORIA.md) son propuestas para desarrollar a partir de R06. La demo sigue con los controles actuales.
Juego rápido recuerda al último luchador de la sesión.

- En computador, las flechas mueven y A, S y D pegan, patean y esquivan. La espaciadora hace lo que haya a mano: leer, tomar o agarrar (B139). J, K, I y E siguen respondiendo. En el teléfono, la palanca y los botones, que llevan solo un símbolo.
- A o Puño da un puñetazo. Mantenlo 1,2 s para lanzar un especial. Suelta para volver a cargar. La recarga dura 2,4 s.
- S o Patada tiene más alcance y empuja al enemigo.
- D o Esquiva cambia de carril. Orienta con arriba o abajo, o deja que elija el lado libre. La recarga dura 1,1 segundos. Sigues expuesto si no sales de la trayectoria.
- El salto se quitó en B137: no cumplía ninguna función propia. Todo ataque se evita cambiando de carril, alejándose o con la esquiva.
- La espaciadora o Agarre: se enciende al tener cerca un zombi vulnerable en tu carril. Lo lanzas detrás de ti y el impacto puede alcanzar a otro. Primero quita la guardia del pesado con puño. Un golpe de otro enemigo interrumpe el lanzamiento.
- Si un corredor o un pesado te golpea, el botón Esquiva cambia de símbolo durante 0,45 segundos. Tócalo o pulsa D para salir de la trayectoria antes. La salud perdida se mantiene.
- Escape pausa o reanuda. Cambiar abre el selector.
- El menú Banda sonora permite escuchar los seis temas. Santa Lucía atenúa la música durante golpes y pausa. Si el navegador bloquea el audio, toca el altavoz.
- La composición se puede regenerar con `python3 herramientas/partitura.py` usando FluidSynth 3, TimGM6mb, NumPy, SciPy y ffmpeg. El banco de esfuerzos se regenera con `python3 herramientas/voces.py`.

Ver [plan y auditoría](PLAN-18Z.md).

```
inicio.html          portada, intro, audio, selección y entrada al juego
demo.js              simulación, controles, gráficos y resultados
demo.css             portada, fuentes locales y arena
manifest.json        para instalarlo en el teléfono (nombre e iconos)
sw.js                service worker: red primero, caché solo sin señal
assets/              dibujos, rostros, fondos, intro, logotipo, música
reserva/             dibujos retirados de la selección
game/                escenarios de campaña y equipo
pruebas/             regresión completa con python3 pruebas/correr-todo.py
plan/                fichas, criterios de aceptación y archivo histórico
herramientas/        recorte de fondo, rostros y alta de personajes
CLAUDE.md            el contexto y las decisiones, para retomarlo
```

## Sumar un personaje

Primero revisar el [protocolo de alta](plan/CALIDAD.md). La herramienta prepara recursos, pero por sí sola no habilita un luchador.

```bash
python3 herramientas/sumar-personaje.py dibujo.png elmario "El Mario"
# pega la línea que imprime en PERSONAJES, dentro de inicio.html
cd pruebas && python3 correr-todo.py
```

## Antes de publicar

```bash
cd pruebas && python3 correr-todo.py
```

## Publicar en Vercel

El juego vive en `inicio.html`, así que `vercel.json` reescribe `/` hacia él
para que la raíz del sitio sirva el juego. Los `assets/` van con caché de una
semana —sus nombres no cambian de contenido— y el HTML con `no-cache`, para
que al publicar una versión nueva el teléfono la vea sin trucos.

## El icono de la app

```bash
python3 herramientas/icono.py              # rehace los tamaños derivados
python3 herramientas/icono.py arte.png     # cambia el arte maestro
```

El maestro es `assets/icon-512.png`. Instalado, el juego se llama **18-Z** en los dos sistemas: Android lo lee de `manifest.json` y iOS de
`apple-mobile-web-app-title`, así que los dos tienen que decir lo mismo.

Los iconos van **sin canal alfa** —el lanzador de Android compone lo transparente
sobre blanco y se vería como un cuadrado blanco— y el `maskable` mete el arte en el
80% central, que es lo único que Android garantiza al aplicarle la forma del
sistema. Nada de esto se nota desde el escritorio, así que lo vigila `chk-icono.py`.

## Histórico 05.3 · B59

[Probar en Vercel](https://18-z.vercel.app/) · [Gráfico](informe-05-3.png) · [Texto para lector de voz](informe-05-3.txt) · [Narración sintética](informe-05-3.mp3)

- El plan registra 29 de 55 tareas cerradas (52,7 %). Se conservan las 55 tareas de B58. La fase B completa sus nueve objetivos funcionales. La campaña termina en los torniquetes. Los recursos visuales de los movimientos usan las poses disponibles.
- Para regenerar la lámina, ejecutar `python3 herramientas/avance.py informe-05-3.png` con Pillow y DejaVu Sans. La voz usa el mismo modelo de Piper que el informe anterior.
- Quedan seis validaciones en dispositivos físicos ([estrategia](plan/ESTRATEGIA.md)). Desde B132 las cuatro etapas están pintadas. Cuatro luchadores están en pausa. Para medir en el teléfono, toca tres veces la firma de Neuralia en la portada. Ver [el protocolo](plan/CALIDAD.md).

## Histórico 05.2 · B58

[Probar en Vercel](https://18-z.vercel.app/) · [Gráfico](informe-05-2.png) · [Texto para lector de voz](informe-05-2.txt) · [Narración sintética](informe-05-2.mp3)

- El plan suma 26 de 55 tareas cerradas (47,3 %). El informe histórico 05.1 contaba 42 tareas con crédito parcial. Los porcentajes usan escalas distintas.
- Los archivos de narración son una instantánea de esta entrega, con el modelo de voz de la portada.
- La cámara desplaza el paisaje de la Alameda y los objetos cercanos a velocidades distintas. El aviso de embestida indica cómo esquivar. La portada se instala junto al código. Para jugar sin conexión carga antes la campaña con tu personaje y deja que termine la actualización.
- Al cerrar esa entrega quedaban el salto, el agarre y la recuperación en la fase B.

## Ajustes 05.1

- En combate, fit usa visualViewport y el margen seguro de cada borde. La altura pequeña del navegador móvil limita el crecimiento al ocultar barras. Desde B126 la página NO se amplía (`game/pantalla.js`): los golpes seguidos la agrandaban y el teléfono se quedaba sin memoria. El selector y la portada conservan escala de lectura.
- El logo cae con un relámpago y su trueno desde B140 (`python3 herramientas/trueno.py` → `assets/trueno.mp3`). La animación `stamp` de `demo.css` pega en el mismo instante. Desde la B154 la intro son 19 dibujos que se mueven por capas (`python3 arte/maquetas/encargo7/integra.py intro` → `assets/intro/` y `game/intro.js`).
- Al abrir, la marea de Neuralia llena su firma una vez y queda fija (`python3 herramientas/firma.py carpeta-de-la-marca`). Todo el dibujo, con la bajada, es el oficial de la marca y va copiado: si la marca cambia, hay que volver a correrlo. El texto de la pantalla usa DM Sans (`assets/dmsans-licencia.txt`).
- A02 se ejecuta solo en pruebas/test-medicion.py. Mide hasta la llamada de dibujo del primer contacto visual, no hasta que el panel físico emite luz. No se transmiten datos. Las frecuencias de prueba son sintéticas. Probar rotación, dos dedos, barras móviles y aplicación instalada en teléfonos reales antes del cierre I01.

## Continuidad desde Demo 05

- Histórico de la demo 05.1 con su [avance](avance-05-1.xlsx) y sus [tareas](produccion-05-1.json). La guía 04.4 sigue siendo referencia artística.
- La ruta en game/stages.js conserva el índice del siguiente encuentro. Su cámara y la coordenada del personaje suman la posición mundial. El combate se resuelve en la ventana fija tras cruzar cada puerta. El movimiento hacia atrás no modifica el índice.
- Guardado en 18z.run.v1.<id> tras cerrar un sector y al morir. Se restauran puntos y bajas del control previo. Al vencer o agotar vidas se limpia esa partida. Si el almacenamiento falla se conserva en memoria hasta cerrar o recargar. Practicar no pisa el progreso.
- La campaña es Arena.open(hero,true), que es también el valor por omisión; el banco de pruebas, Arena.open(hero,false), solo existe en localhost. Ver pruebas/test-ruta.py. No exponer el acceso interno de pruebas en producción.
- A continuación probar I01 con cinco personas, pulir E03 y preparar F01. En Metro anunciar Universidad Católica al salir de Baquedano. No abrir puertas en movimiento. Usar la combinación de Los Héroes hacia Hospital El Pino. Cerrar etapa 2 solo tras pisar el andén de Parque O’Higgins.

## Referencias de producción 04.4

- [Guía ilustrada](guia-04-4.pdf) y [versión para lectura automática](GUIA-04-4.md).
- [Control de avance](avance-04-4.xlsx) y [contratos de 42 tareas](produccion-04-4.json).
- Regresión local con Python, Playwright y Chromium mediante `python pruebas/correr-todo.py`.
- Regenerar los seis temas con `OMP_NUM_THREADS=1 python herramientas/partitura.py`. Ver dependencias del script.
- El botón Mi postal descarga un PNG incluso sin Web Share. No se envía nada a servicios externos desde el juego.
