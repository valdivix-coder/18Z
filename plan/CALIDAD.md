# 18Z · Cómo comprobar una entrega

**Regresión obligatoria desde R06.** Para cada cambio en entrada, escena, carga, instalación o guardado, identificar en [la matriz de incidentes](ESTABILIDAD.md) los casos afectados y conservar sus comprobaciones una vez añadidas. Al integrar [gestos](GESTOS.md) o [contenido de Alameda](HISTORIA.md), repetirlos con ambas manos, práctica y campaña. Si se observa un fallo crítico, documentar el primer paso que lo reproduce y resolverlo antes de seguir con funciones nuevas. R10 acredita automatización y A11 acredita comportamiento en teléfonos.

## 1. Preparar

Usa Python 3.10 o posterior, Pillow, Playwright para Python y Chromium. Desde la raíz comprueba `python3 -c "import PIL, playwright"`. Si falta algo, instala solo la dependencia faltante en un entorno virtual fuera del árbol. Si no hay navegador compatible, instala el de Playwright con `python3 -m playwright install chromium`. Con Chromium del sistema puedes exportar `Z18_CHROME` a su ruta absoluta. Para inspección manual sirve solo en el equipo local.

```bash
git status -sb
python3 herramientas/relevo.py
python3 -m http.server 3000 --bind 127.0.0.1
```

Abre `http://127.0.0.1:3000/inicio.html`. El service worker local solo se habilita con `?sw=1`. Usa perfiles de prueba separados para caché, guardados corruptos y estado normal. Nunca limpies los datos del usuario. Para una prueba automatizada la suite levanta su propio servidor.

## 2. Escribir una prueba que distinga éxito de fracaso

1. Ejecuta las suites indicadas antes del cambio. Si una falla, reproduce con `python3 pruebas/test-metro.py` o el archivo afectado y distingue fallo de herramienta de fallo del producto. No relajes la expectativa.
2. Agrega el caso ausente. Registra el estado anterior y observa que la comprobación falla por el motivo previsto. Corrige el código. Repite. Si cambias un resultado deliberadamente, documenta el nuevo requisito y conserva los casos no afectados.
3. Usa `pruebas/ayuda.py`, `ok` y `ayuda.resumen`. Agrega una suite nueva a `SUITES` de `pruebas/correr-todo.py`, a `pruebas/README.md` y al índice de Git antes de ejecutar `chk-arnes`. Sigue el patrón de inyección solo en la página de pruebas. No exponer funciones para saltarse la campaña en producción.
4. Limita los ciclos dentro de `page.evaluate`. Para un tramo prueba hasta 9000 pasos, para una ruta completa hasta 30000 o un límite justificado. Al agotarlo, fallar mostrando vía, estación, puertas, velocidad, vivos y reservas. Sin esperas infinitas. Antes de confiar en un filtro verifica que ejecute las suites deseadas.
5. Para flujos de interfaz usa botones reales desde portada. Una prueba aislada de `load()` acredita lectura, no el acceso a la partida. Cubrir error, vuelta, doble pulsación y éxito. Una señal de sonido necesita alternativa visible.

## 3. Contratos técnicos que deben sobrevivir

| Lugar | Regla | Comprobar |
|---|---|---|
| `inicio.html`, `demo.css` | Portada, selector, menú, audio y encuadre. Elegir por ID, nunca por posición. El ancho lógico no cambia en pelea al ocultar las barras del navegador. | inicio, estable, selección, rótulos, gestos |
| `demo.js` | Simulación en `tick` a 60 pasos por segundo. Deuda máxima 0,1 s. Nada de daño, temporizadores de entrada ni azar decisivo en `draw`. | física, combate, medición |
| `game/stages.js`, `game/metro.js` | La Alameda usa mundo = cámara + posición local. El túnel se desplaza sin empujar al personaje. `travel` devuelve verdadero una vez al bloquear un encuentro. | ruta, metro |
| `identidad.js` | Transiciones, guardia y postales. El cambio de escena no intercepta entradas ni concede recompensas. | transiciones, guardia, ruta |
| `sw.js`, `herramientas/sellar.py` | Instalar una versión entera. Si falta una pieza, seguir con la caché anterior. No prometer acceso sin red a arte nunca descargado. | arnés, sw, icono |

**Combate.** Lienzo lógico 960 × 540. Suelo 381–467. Profundidad `hondo(421) = 1`. Ordenar por pies y separar altura de salto. A profundidad de referencia, puño de alcance 121 y daño 18, remate 32. Patada de alcance 155 y daño 29. Conservar retroceso geométrico de 0,86, carga de 72 pasos y recarga de 144. Pausa suelta la entrada. Esquiva de 52 unidades en 12 pasos, recarga 66, sin invulnerabilidad propia. Salto de 36 pasos, altura 84, patada aérea de 34. Agarre en 94 unidades ajustadas, 20 pasos y daño de 36 al objetivo y 18 al vecino. Tras golpe fuerte distinguir 0,23 s de aturdimiento de 27 pasos de oportunidad de recuperación. No volver a alargar el aturdimiento, que cambia el puntaje de la ruta.

**Escenarios.** Partir del objeto devuelto por `game/metro.js`. La lista obligatoria de propiedades de `via` se extrae del motor en `test-metro`. Validar también el escenario nuevo. Revisar `open`, `reset`, `spawn`, `resolveRoute`, `descend`, cambio de héroe, reintento, audio, carga de recursos, guardado, HUD y postal. Una reserva no vacía impide concluir. Simular 30, 60 y 120 Hz con las mismas entradas por paso. En el tren comprobar en cada paso que puertas > 0 implica velocidad cero y cámara inmóvil. En la referencia B61 las hojas tardan 22 pasos y la aceleración es 1/54. Los tiempos de la guía 04.4 son propuestas históricas, no recalibrar durante una corrección.

**Persistencia.** En B78 las claves por héroe son `18z.run.v1.<id>`, `18z.metro.v2.<id>` con lectura heredada de `18z.metro.v1.<id>`, `18z.comb.v1.<id>`, `18z.l2.v1.<id>`, `18z.ramadas.v1.<id>` y `18z.fonda.v1.<id>`. Verificar también el equipo, las mesas, los consumos y el desenlace donde apliquen. Conservar id, salud, vidas, bajas, puntaje, tiempo, racha máxima y marca de asistencia. Validar tipo, rango y versión. No copiar el índice de una ruta en otra. Diferenciar control en memoria de escritura persistente. Probar un control válido por héroe, JSON inválido, almacenamiento denegado, muerte, tercer intento, práctica y migración real tras cerrar la página. El bono de etapa se acredita una sola vez. En la regresión histórica de la Alameda se esperan bajas acumuladas 3, 7, 13, 20, 23 y puntaje 3210 + 1000 + 5 × salud al terminar ese guion.

## 4. Revisión visual y sonora

Aplica las secciones pertinentes de [la guía de arte](../GUIA-04-4.md). Si faltan imágenes aprobadas no sustituyas el estilo por ilustraciones improvisadas. Marca claramente cualquier recurso provisional.

- **Marca.** `assets/logo.webp` completo en portada e isotipo original en instalación. Contorno tinta, hueso para texto, lima para acción, oro para dato, frambuesa para peligro y azul para defensa. Bungee para títulos, Pixelify Sans como acento. Mantener proporciones. Neuralia aparece en apertura y resultado. Combate libre de publicidad.
- **Composición.** En una captura a tamaño real, el héroe se distingue en medio segundo y el lugar en un segundo. Silenciar y comprobar que el enemigo anuncia el golpe. Cielo y hito al fondo, civiles fuera del carril y primer plano bajo los pies o en los extremos. Jamás ocultar la articulación de contacto. Santiago combina peligro y fiesta. Tomar las referencias como dirección de arte, sin calcar otras franquicias.
- **Interfaz.** Revisar 640 × 360, 844 × 390 y 1280 × 720, controles derechos e izquierdos, rotación y regreso. La página no se amplía con ningún gesto (`test-pantalla`). En el teléfono los mandos muestran dibujos y no letras de teclado (`test-mandos`). Ninguna carga copia un lienzo sobre otro más de 40 veces y, en WebKit, ningún escenario pasa de 1.000 MB (`test-memoria`). Usar `getBoundingClientRect` después de la transición. Botones principales de combate de al menos 48 px visibles en los tamaños probados. Texto corriente con objetivo de contraste 4,5 a 1. No comunicar peligro solo por color. La reducción de movimiento conserva avisos. Mantener foco visible y navegación por teclado.
- **Movimiento.** Capturar reposo, anticipación, contacto y recuperación. Revisar anclaje del pie, sombra, silueta, manos y caras al 200 %. El cuerpo no crece al respirar. Evitar que la UI tape los pies y que se deslicen al golpear. Revisar guardia y reducción de movimiento con `test-guardia`.
- **Audio.** Preservar silencio elegido y desbloqueo con el primer gesto. Jerarquía de aviso, impacto, voz, música y ambiente. Motivo re, la, fa, mi. Ataques de puño y patada distinguibles. Alternar pausa y reanudar tres veces sin duplicar pistas. Verificar primer toque en Campaña, Práctica, acceso rápido y altavoz. Si se cambia sonido, medir la mezcla codificada a 44,1 kHz, objetivo −16 LUFS y techo de proceso −2 dBTP. Comparar mono, auriculares y parlante. No afirmar escucha física si falta.
- **Postales.** Comprobar historia 1080 × 1920 y publicación 1080 × 1350. Mostrar personaje, puntaje, lugar, racha, asistencia y logro correcto. Descargar PNG si el navegador no comparte archivos. Probar compartir con simulación o cancelar antes de enviar. Nunca publicar automáticamente.
- **Evidencia.** Guardar dos capturas comparables antes y después por cambio visual, nombre de la ficha y viewport. Para interacción registrar una secuencia normal y una interrumpida. Anotar fallas y limitaciones. Una imagen no demuestra suavidad de movimiento.

## 5. Alta de luchador y recursos

El reparto vive en `PERSONAJES`. No duplicar en el selector. La ficha y el retrato no son atlas de combate. Requisitos de entrada del canal arte: referencia aportada y autorizada para el uso, material de combate permitido y comprobación del movimiento de Pedrito en teléfono. Para personas públicas utilizar solo material de referencia pertinente suministrado por el usuario para el juego. Si falta, conservar la ficha en reserva, usar un actor de pruebas abstracto fuera de producción y avanzar código independiente. No inventar permisos, nombres, retratos, imitaciones de voz ni aprobaciones.

Una alta por ciclo. Con recursos disponibles revisar `assets/p-<id>.webp`, `f-<id>.webp`, `combate-<id>.webp`, `camina-<id>.webp`, recortes, seis poses, anclas, giro, habilidad, audio, guardia y postal. Probar tres oleadas, corredor, escudo, asistencia, campaña en ambas vías y guardado independiente. No habilitar `power` antes de que todo funcione. Actualizar las expectativas de recuento en las pruebas manteniendo los casos previos. Identificar las habilidades propuestas en las fichas como decisiones de diseño todavía sujetas a pruebas.

## 6. Medición física

Registrar datos sin identificadores personales en una copia de [mediciones.csv](mediciones.csv). Una fila por intento. En cada teléfono hacer cinco pares frío/caliente sin permiso inicial de audio y cinco con permiso, en red estable de 10 Mb/s y 80 ms de latencia. Registrar condiciones reales si no son reproducibles. Solo en perfil de ensayo sin guardados del usuario. Comprobar que el primer arranque vino de red y el siguiente de caché. Registrar navegador, versión instalada y modo de movimiento. Mantener mismo héroe, escena y un minuto de juego por medición de cadencia.

**Desde B146, lo primero es el botón «MEDIR ESTE TELÉFONO»** (enlace de pruebas → ELEGIR NIVEL): hace solo los arranques, los dos minutos y las tres salidas, y entrega las filas de `mediciones.csv`. Lo que sigue es para completar lo que el botón no ve. Tocar tres veces el número de versión, al pie de la pausa, y copiar el panel local después de volver de la pelea. Distinguir FCP del instante en que el póster es visible, cadencia del navegador de cuadros presentados y la llamada de apertura del primer control aceptado. Completar con traza o grabación de pantalla si hace falta. Una lectura ausente se marca sin dato. No inventar ceros. Separar el peor intento y el percentil 95 de los cuadros. La simulación de navegador nunca cierra A06 a A11.

## 7. Cerrar y publicar

1. Corre las suites enfocadas. Revisa `git diff` y `git diff --cached`. Excluye credenciales, cachés, perfiles, archivos temporales y cambios ajenos. Si agregas un JS de juego, cargarlo antes de su consumidor, incluirlo en `ARMAZON` tanto en `sw.js` como en `herramientas/sellar.py`, versionarlo en HTML y ampliar la prueba sin red.
2. Si cambian `inicio.html`, `sw.js`, scripts, estilos o arte de la aplicación, ejecutar una vez `python3 herramientas/sellar.py`. Para retoques de esa misma compilación aún inédita usar `python3 herramientas/sellar.py --solo`. No reusar una compilación publicada. No incrementar por tocar solo documentos, pruebas o informes. Al cambiar de demo sincronizar la primera línea del README y el nombre del segundo bloque del tablero con la portada. Verificar ambos textos de pie de la lámina y adaptarlos al corte nuevo. Distinguir etiqueta de demo del número de compilación.
3. Ejecutar `python3 pruebas/correr-todo.py` sin filtro. Exigir salida cero y todas las suites declaradas. Una falla se investiga por separado y se repite el conjunto tras corregirla. No dejar correr búsquedas infinitas. Una prueba imposible de ejecutar se registra como pendiente.
4. Registrar evidencia y actualizar el tablero según el plan. Revisar `python3 herramientas/relevo.py --verificar`, `git diff --check` y `git diff --cached --check`. No sumar R ni medidas de emulador. Comprobar el PNG a ancho de teléfono.
5. Con autorización para publicar, sincronizar sin sobrescribir la rama remota, incluir solo el alcance probado, verificar SHA de main y despliegue de producción listo para ese mismo SHA. Abrir el alias estable, comprobar compilación, tocar los controles afectados y validar enlaces publicados. Si cambia la aplicación, probar una actualización desde la anterior, recarga sin red después de usar la arena y conservación del guardado. Si el despliegue falla, distinguir código subido de versión servida.
