# 18Z · Viaje por el Metro · B114

[Informe de integración B114](integracion.pdf) · [Revisión visual B113](visual.md) · [Pruebas móviles B112](movil.md) · [Informe B102](informe.pdf) · [Créditos y licencia del sonido](../../assets/metro-credito.txt)

![Baquedano, el túnel, la subida en Los Héroes, el tren de L2 y Toesca](recorrido.jpg)

Capturas de la partida en Chromium con pantalla táctil emulada de 844 × 390. Se fijó la cámara desde la prueba, con Pedrito y sin enemigos, para revisar el escenario. El juego dibuja las capas en Canvas. Los acabados de arquitectura y el mapa esquemático son provisionales.

> **B134 y B136:** los andenes y la combinación de Los Héroes están pintados, y hay gente que huye. [Lámina](../../arte/maquetas/metro/nueve-andenes.webp) · [cómo está hecho](../TRASPASO.md). Las capturas de abajo son de B114.

## Cómo probar el viaje

1. Termina la Alameda y entra al Metro. La L1 va hacia San Pablo. De Baquedano pasa por Universidad Católica, Santa Lucía, Universidad de Chile y La Moneda hasta Los Héroes. Al subir el último pasajero infectado, deja que el tren llegue con él vivo. Debe frenar y esperar con las puertas cerradas.
2. Al despejar Los Héroes, el personaje se acerca a una puerta. Elige **Combinación** y vence a los tres enemigos del andén. Al recargar desde aquí se vuelve al inicio del andén despejado. El guardado conserva el combate ganado, no el peldaño.
3. Sigue las flechas amarillas. Suelta la dirección en mitad de la escalera y vuelve hacia la izquierda. Se puede retroceder hasta el andén. Luego sigue hacia la derecha, pasa el plano de la red y entra por la puerta del tren de L2. Al elegir **Línea 2**, comprueba vidas, puntos y bajas.
4. Dirección Hospital El Pino. Tras Toesca, esquiva durante la falla eléctrica. En Parque O’Higgins espera sin moverte y confirma que el cierre solo se activa al salir por la derecha. El cambio de línea no da bono ni postal.
5. Con sonido habilitado compara el arranque, la velocidad plena, el freno, la apertura y el cierre. Pausa tres veces en marcha. El motor debe desaparecer en cada pausa y recuperar el tono sin sumar capas. Con silencio o movimiento reducido siguen disponibles el aviso y las pistas visuales.

## Geografía y escala

La conexión se adapta al desplazamiento lateral. La escalera asciende de la L1 subterránea hacia la conexión con la L2 en superficie, en el eje de la Autopista Central. Los giros, distancias, mezanina y accesos son una interpretación escénica. No se comprobó presencialmente la secuencia de pasillos. Los controles intermedios de campaña siguen separando los tres tramos.

| Posición del jugador en el mundo | Referencia y decisión |
|---|---|
| 0–959 | [Andenes de L1](https://commons.wikimedia.org/wiki/File:Estacion_Los_Heroes_-_vista_de_andenes_L1.jpg). Cerámica, franja roja, columnas oscuras y tren detenido. |
| 960–1535 | 24 peldaños de 24 × 9 unidades. La cámara acompaña una subida de 216 unidades y conserva el suelo de combate. |
| 1536–2111 | Pasillo de combinación, plano esquemático, señales amarillas con el número de línea y el destino. |
| 2112–3072 | [L2 en Los Héroes](https://commons.wikimedia.org/wiki/File:Estaci%C3%B3n_Los_H%C3%A9roes_L%C3%ADnea_2.jpg). Puerta en 2922. [Toesca](https://commons.wikimedia.org/wiki/File:MSToesca01.jpg) inspira las diagonales azules. |

El [interior del NS-16](https://commons.wikimedia.org/wiki/File:Vista_interior_tren_NS_2016.jpg) guía ambos coches. Se condensaron vanos y asientos para mantener tres accesos de enemigos. La iluminación del túnel y el reflejo del piso comparten la misma distancia recorrida. El modo reducido elimina el reflejo móvil y la oscilación de las correas. La falla eléctrica conserva la silueta y el carril.

## Sonido y mantenimiento

El archivo de 89.069 bytes reúne cinco cortes mono a 44,1 kHz de [un NS-16 en Las Parcelas, L5, bajo lluvia](https://commons.wikimedia.org/wiki/File:Ns16-lluvia.webm), de SoccerFemCHI, CC BY 4.0. Es ambientación adaptada de Santiago. El timbre es una recreación y los cortes no son tomas aisladas de cada mecanismo de L1 y L2.

| Inicio en riel.mp3 | Duración | Uso |
|---:|---:|---|
| 0 | 3 s | Marcha en bucle con tono y volumen variables |
| 3 | 1 s | Frenada |
| 4 | 0,70 s | Aire de apertura |
| 4,70 | 0,65 s | Cierre |
| 5,35 | 2 s | Tracción de arranque |

Al cambiar cortes, actualizar también los tiempos de A.rodar y A.fx en inicio.html. La descarga no bloquea la partida ni reproduce efectos atrasados. Sin la muestra se usa síntesis. Mantener el crédito con toda redistribución. El archivo de ambiente medido solo da −20,7 LUFS y −5,9 dB de pico verdadero. Falta audición de la mezcla completa en teléfono real y comparación en terreno del recorrido.

## Estado de la integración

1. **B102.** Viaje, combinación a pie y recreación sonora. La vista previa de Vercel de arte/alameda corresponde a esta versión.
2. **B112.** Fondo inmóvil reutilizado en combate y ensayos de control táctil. Siguen pendientes las mediciones físicas A06–A11.
3. **B113.** Señalética, fondos y agarre translúcido. Falta contrastar los giros y distancias de Los Héroes en terreno.
4. **B114.** Integración de 3e41c82 con 5110bfc. Se conservan los módulos de historia, zombis, cuerpos y armas. La combinación usa el sonido de paso del Metro y la cadencia de la marcha de main.

## Actualización de una instalación anterior

En Chromium, con un perfil de ensayo, se instaló B111 y se guardó una partida de Pedrito en Santa Lucía. Al ofrecer B114 en el mismo origen, la nueva versión esperó a que se cerrara la anterior. La siguiente apertura activó B114 y retiró la caché de B111. La campaña recuperó 63 de salud, dos vidas, 29 bajas y 4.850 puntos. Tras pausar, reanudar y recargar sin red, **Seguir** volvió al mismo sector con el mismo puntaje y sin errores de JavaScript.

![Partida de prueba retomada en Santa Lucía](santa-lucia-b114.jpg)

Para actualizar una instalación, entrar con conexión, cerrar todas las pestañas del juego y la aplicación instalada, y abrirla de nuevo. Revisar el número junto a Neuralia en portada. Evitar borrar los datos del sitio, que contienen la partida. La vista previa y producción usan dominios diferentes y mantienen partidas independientes.

## Regresión integrada

Pasaron las 40 suites en Chromium con 2.943 comprobaciones, incluidas 171 del Metro, 257 de combate, 96 de continuidad y 52 de instalación y caché.
