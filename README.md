# 18Z · Demo 05 · La Alameda

Demo en JavaScript para celular horizontal. Desde la raíz del proyecto ejecutar
`python3 -m http.server 3000` y abrir http://localhost:3000/inicio.html.
En Vercel la ruta raíz sirve esa misma página. La demo 05 ofrece tres luchadores y cinco fichas.
Elige Campaña · 01 para ir desde La Moneda hasta los torniquetes de Baquedano.
Pedrito, La Mon y El Toño tienen partidas independientes. Práctica mantiene las tres oleadas del cerro.
El Metro jugable corresponde a la siguiente entrega.
Juego rápido recuerda al último luchador de la sesión.

- Movimiento con WASD, flechas o palanca táctil.
- J da un puñetazo. Mantén J o Puño 1,2 s para lanzar un especial. Suelta para volver a cargar. La recarga dura 2,4 s.
- K o Patada tiene más alcance y empuja al enemigo.
- Escape pausa o reanuda. Cambiar abre el selector.
- El menú Banda sonora permite escuchar los seis temas. Santa Lucía atenúa la música durante golpes y pausa. Si el navegador bloquea el audio, toca el altavoz.
- La composición se puede regenerar con `python3 herramientas/partitura.py` usando FluidSynth 3, TimGM6mb, NumPy, SciPy y ffmpeg. Las voces sintéticas se regeneran con `python3 herramientas/voces.py` y espeakng-loader 0.2.4.

Ver [plan y auditoría](PLAN-18Z.md).

```
inicio.html          portada, intro, audio, selección y entrada al juego
demo.js              simulación, controles, gráficos y resultados
demo.css             portada, fuentes locales y arena
manifest.json        para instalarlo en el teléfono (nombre e iconos)
sw.js                service worker: red primero, caché solo sin señal
assets/              dibujos, rostros, fondos, intro, logotipo, música
reserva/             dibujos retirados de la selección
pruebas/             la regresión — 14 suites. `python3 correr-todo.py`
herramientas/        recorte de fondo, rostros y alta de personajes
CLAUDE.md            el contexto y las decisiones, para retomarlo
```

## Sumar un personaje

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

## Continuidad desde Demo 05

- [Avance](avance-05.xlsx) y [tareas vigentes](produccion-05.json). La guía 04.4 sigue siendo referencia artística. Su avance y la descripción del alcance anterior quedan reemplazados por esta edición.
- La ruta en game/stages.js conserva el índice del siguiente encuentro. Su cámara y la coordenada del personaje suman la posición mundial. El combate se resuelve en la ventana fija tras cruzar cada puerta. El movimiento hacia atrás no modifica el índice.
- Guardado en 18z.run.v1.<id> tras cerrar un sector y al morir. Se restauran puntos y bajas del control previo. Al vencer o agotar vidas se limpia esa partida. Si el almacenamiento falla se conserva en memoria hasta cerrar o recargar. Practicar no pisa el progreso.
- Mantener el modo de práctica en Arena.open(hero) y la ruta en Arena.open(hero,true). Ver pruebas/test-ruta.py. No exponer el acceso interno de pruebas en producción.
- A continuación medir A02 y probar I01 con cinco personas, pulir E03 y preparar F01. En Metro anunciar Universidad Católica al salir de Baquedano. No abrir puertas en movimiento. Usar la combinación de Los Héroes hacia Hospital El Pino. Cerrar etapa 2 solo tras pisar el andén de Parque O’Higgins.

## Referencias de producción 04.4

- [Guía ilustrada](guia-04-4.pdf) y [versión para lectura automática](GUIA-04-4.md).
- [Control de avance](avance-04-4.xlsx) y [contratos de 42 tareas](produccion-04-4.json).
- Regresión local con Python, Playwright y Chromium mediante `python pruebas/correr-todo.py`.
- Regenerar los seis temas con `OMP_NUM_THREADS=1 python herramientas/partitura.py`. Ver dependencias del script.
- El botón Mi postal descarga un PNG incluso sin Web Share. No se envía nada a servicios externos desde el juego.
