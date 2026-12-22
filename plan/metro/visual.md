# Tarea 4 · Lectura del Metro y del combate · B113

[Ocho escenas de la ruta](viaje-b113.jpg) · [Agarre con ambas manos](agarre-b113.jpg) · [Informe](visual.pdf)

## Qué cambia en el recorrido

![Escenas de Baquedano a Toesca](viaje-b113.jpg)

- **Línea 1.** El rótulo del coche distingue «AQUÍ» y «SIGUE». Pasan nichos de servicio, cables sujetos a la pared y luminarias. El piso estriado recoge la luz de los umbrales. La cartelera del andén contrapone la alerta del 17 de septiembre con el aviso de fondas.
- **Los Héroes.** El andén de la L1, la escalera y la mezanina tienen suelo táctil, rejillas, equipaje abandonado y señales de combinación. Las puertas conservan los lugares de entrada. Las maletas y los diarios son decoración, sin colisión ni recompensa.
- **Línea 2.** La salida a superficie añade horizonte de montaña estilizado, humo distante, tráfico y estructura azul de estación. Se conservan el destino Hospital El Pino y el aviso de falla eléctrica. La cordillera es una licencia de composición.
- **Límite geográfico.** Se contrastaron los niveles de [Los Héroes](https://es.wikipedia.org/wiki/Los_Héroes_(estación)) y las [referencias fotográficas del proyecto](README.md#geografía-y-escala). El trazado lateral comprime pasillos y giros. No se verificaron sus distancias en terreno.

## Agarre y salto

![Tres tamaños en modo diestro y zurdo](agarre-b113.jpg)

El disco amarillo ocultaba al rival justo cuando el jugador podía agarrarlo. En B113 el área tiene un 27 % de opacidad, con aro y texto dorados al coincidir con un personaje. La posición y el tamaño de pulsación permanecen fijos. La detección de proximidad de agarre y salto descuenta media diferencia entre el ancho lógico del escenario y el ancho de combate de 960 unidades.

**Reproducción.** Abrir el Metro con botones y acercar un caminante al personaje. Situar a uno de los dos debajo del botón de agarre, comprobar el aro y separarse. Probar después al otro lado con la mano invertida. En una pantalla ancha de 844 × 390, el ancho lógico observado fue 1169, de modo que hay que descontar 104,5 unidades por lado.

Las capturas se hicieron en Chromium mediante una prueba local, con enemigos retirados para inspeccionar la ruta y un rival colocado detrás del control para verificar visibilidad. Los tamaños fueron 640 × 360, 844 × 390 y 1280 × 720. El caso de transparencia de pruebas/test-metro.py falló antes del cambio en ambas manos y pasó después. En 150 repeticiones del fondo inmóvil por escenario se observaron cero degradados lineales nuevos en cada caso. No son mediciones de FPS físicos.

## Pendiente

Integrar en una rama basada en la punta vigente de main, preservando las revisiones paralelas de personajes, armas, zombis y estabilidad. Revisar los estilos, demo.js y los datos de Metro antes de sellar la compilación integrada. Conservar los créditos de audio de B102. La validación física A06–A11 sigue abierta.

## Regresión B113

Las 36 suites locales pasaron en Chromium. Se completaron 2.272 comprobaciones, entre ellas las 151 del Metro.
