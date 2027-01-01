# 18Z · Intro 09 · B169

**Desde la B169 el juego usa una sola película con su sonido adentro** (`assets/intro/pelicula-06.mp4`), no seis tramos. `exportar09.py` la arma; `--audio` le cambia el sonido sin recomprimir la imagen. Donde más abajo se habla de seis tramos o MP4 sin audio, manda esto. Las láminas `-05` y `efectos-03.mp3` son solo el respaldo. Presupuesto: película 8,9 MB, láminas 800 KB, MP3 800 KB.

Simón aprobó el montaje 09 el 31 de diciembre de 2026. Esta carpeta sustituye el procedimiento de exportación para juego de B166. El directorio de arte queda fuera del despliegue. El teléfono solo pide los derivados en `assets/`.

## Qué editar

- `18Z-Juego.mp4` contiene la versión aprobada sin firma. Empieza en negro con Santiago, dura 40,25 s y tiene 2415 cuadros a 60 fps. Conservar la presentación interactiva de Neuralia en el juego. La copia de revisión de 41,95 s incluye la firma y todos sus tiempos llevan 1,70 s adicionales.
- `Marcas.csv` relaciona los dos montajes, con cuadros desde cero. A las 08:00 el reloj está quieto y no suena. Los cuatro clics siguientes corresponden a los cambios sin interferencia. Las tres noticias y el retorno a la calle usan solo estática. El micrófono cae en el cuadro 1508, la gota toca el agua en 2040, el trueno y la explosión coinciden en 2115 y el 18 cae en 2190.
- `pistas/` contiene cinco FLAC estéreo de 24 bits y 48 kHz. Todos empiezan en la muestra cero. Música, relojes, señal y tarjetas se pueden regular por separado. Ambiente y efectos incluye el resto de la mezcla final y su dinámica. Cada archivo tiene la mitad de amplitud para conservar margen. Al sumar todos, aplicar una ganancia lineal de 2 una sola vez. El script ya lo hace.
- El máster de imagen es una película compuesta. No tiene capas independientes de personajes. Para cambiar una toma hay que reemplazarla en el máster, respetar la cadencia y regenerar sus derivados. El material de dibujo anterior sigue en [encargo 11](../encargo-11/). Su exportador histórico produce otra versión.
- `game/intro.js` gobierna los seis tramos y el reloj compartido. Los tramos tienen 12 cuadros de solapamiento desde el segundo. El título de la película es más grande que el del menú. El exportador solo redibuja los últimos 75 cuadros con el motor de B166 para mover el logo hasta el menú sin un corte. Si cambia la portada, revisar la posición de llegada en `relevo` y repetir la prueba de continuidad. El archivo de origen permanece intacto.

## Operaciones desde la raíz

Usar Python 3.12 con NumPy y Playwright, Chromium, Node y FFmpeg con libx264, libwebp y libmp3lame. Definir `Z18_CHROME` si Chromium no está en PATH. Para verificar el original antes de trabajar, ejecutar `(cd arte/entregas/intro-09 && sha256sum -c SHA256SUMS)`.

Para cambiar solo el audio, ajustar los decibelios deseados en una nueva mezcla y escuchar el WAV completo antes de incorporarlo. Por ejemplo, para bajar un decibelio las tarjetas, ejecutar

```sh
D=arte/entregas/intro-09
python3 "$D/mezclar.py" /tmp/ajuste-18z.wav --tarjetas -1
python3 "$D/exportar09.py" --audio /tmp/ajuste-18z.wav
```

Para rehacer todos los derivados desde el MP4 aprobado, incluido el sonido original, ejecutar

```sh
python3 arte/entregas/intro-09/exportar09.py
```

La conversión completa usa el audio del MP4. Si se aprueba una mezcla distinta, conservar sus ajustes y aplicarla después de regenerar el video. Para cambios de duración hay que rediseñar también los intervalos de `game/intro.js`, `Marcas.csv`, la automatización del menú y las pruebas. No estirar la mezcla para forzar la duración.

## Entrega y validación

En esta versión el juego usa los seis MP4 sin audio y las 26 láminas WebP con sufijo -05. El sonido integrado llega en `assets/efectos-03.mp3`. La pista del menú sigue en silencio desde el segundo 1,5 y entra de 39,1 a 40,1 s. En ausencia del MP3 se mantiene la alternativa musical. Evitar una segunda pista de efectos. En una nueva entrega cambiar los sufijos de archivos modificados, actualizar el exportador y las referencias en las pruebas de red, y retirar los derivados obsoletos.

Mantener por debajo de 500 000 bytes el primer video con la primera lámina, 9 000 000 toda la imagen y 800 000 el sonido. Verificar ambos modos de audio, salto, pausa, reproducción bloqueada, caché y traspaso al menú. Ejecutar las comprobaciones de [calidad](../../../plan/CALIDAD.md). Al publicar un cambio nuevo regenerar el sello. Para retoques de una misma compilación todavía inédita utilizar `--solo`.

```sh
python3 pruebas/test-intro.py
python3 pruebas/test-portada.py
python3 herramientas/sellar.py
python3 pruebas/correr-todo.py
python3 herramientas/relevo.py --verificar
git diff --check
```

Los créditos de la biblioteca de efectos están en [sonidos del encargo 11](../encargo-11/sonidos/CREDITOS.md). Se usaron además recreaciones de ambiente urbano y patrulla de Sound. El MP4 y las pistas pertenecen al flujo de edición del juego.
