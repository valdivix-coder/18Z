# 18Z · Relevo para Claude · B177

## Qué probar primero

Trabaja en arte/selector-8c-cierre, PR 1. Trae el último commit y comprueba el BUILD de sw.js. No mezcles la rama de ilustraciones con el juego. La B175 sustituía la guardia por un dibujo fijo al pulsar Iniciar. Reproducir con una ruta nueva, con movimiento normal y sin partida guardada para ese héroe. Continuar, reducir el movimiento o no disponer del saludo omiten el gesto a propósito.

## Cómo se construye el movimiento

1. En inicio.html, confirmar llama a Firma.enlace **antes** de Firma.stop. Así el origen incluye la respiración y el desplazamiento ya visibles. No invertir el orden. El lienzo pasoSaludo ocupa la tarima y saludoRuta sigue cargado con opacidad cero. El cierre restaura la imagen y cancela la animación. La espera de 1100 ms sigue perteneciendo al selector. Volver cancela, ocultar pausa y los toques extra se ignoran.
2. En identidad.js, gestos guarda puntos en un cuadro de 160 × 160, con cada imagen centrada y ajustada por alto. Cada cuaterna indica x e y iniciales y finales. Primero cabeza, manos de izquierda a derecha en pantalla y codos en el mismo orden. La Abuela añade las botas. El desplazamiento de hombros del último cuadro ajusta el origen. Antebrazos, abanico y bufanda reciben apoyos auxiliares.
3. En enlace se calcula una malla inversa sobre 320 × 320. Se desplazan ambas ilustraciones hacia la posición intermedia. Las manos describen un arco con 45 ms de retraso. La mezcla de tinta varía por zona. La transición dura 470 a 585 ms y se sostiene el saludo hasta completar 1100 ms. En demo.css se ajustan altura y sombras. No cambiar colisiones, tiempos de combate, guardados ni poderes.
4. La interpolación no reconstruye objetos ocultos. Revisar a cámara lenta el abanico de La Abuela, los dedos de Pedrito y el cruce de brazos de La Tía Evelyn. Si aún hay una imagen doble, priorizar un dibujo intermedio de esas manos, con el rostro y la ropa aprobados. Dividir el trayecto en dos tramos que compartan ese dibujo, mantener el tiempo total y repetir la prueba. No ocultar el defecto con un destello.

## Verificación reproducible

Desde la raíz con Playwright y Chromium disponibles, ejecutar por separado

```sh
python3 pruebas/test-seleccion.py
python3 pruebas/test-guardia.py
python3 herramientas/relevo.py --verificar
git diff --check
python3 pruebas/correr-todo.py
```

La prueba de selección intercepta requestAnimationFrame durante una tarea síncrona. Toma 37 muestras cada 20 ms de cada héroe. Normaliza las dos fuentes a la misma escala, compara píxeles y divide por la diferencia entre las dos poses. El error inicial debe ser menor que 0,12, el final menor que 0,13, el mayor paso menor que 0,35 y debe haber al menos 15 cambios superiores a 0,004. No relajar umbrales. Quitar el enlace o sustituir de golpe el dibujo debe fallar. Se conservan cancelación, doble toque, pausa y reanudación. Esta prueba no mide FPS físicos ni garantiza anatomía perfecta.

En teléfono, repetir en ambos extremos de la guardia y con ambos controles. Revisar que la figura nunca se duplica ni desaparece, observar las manos a velocidad normal y lenta, cancelar a mitad, iniciar otra vez y comprobar una sola entrada al combate. Si el teléfono pierde cuadros, medir el coste de pintar antes de tocar los tiempos. Para cambios posteriores volver a sellar según plan/CALIDAD.md. No certificar la publicación hasta concluir regresión y revisión física.

## Caso lento añadido en B177

B176 limitaba el avance a 40 ms por cuadro. Con seis cuadros en 750 ms solo animaba 240 ms y podía cortarse al salir. B177 usa el tiempo visible transcurrido y reinicia la referencia al cambiar de visibilidad. La prueba adicional entrega seis cuadros a intervalos de 125 ms y exige que la imagen coincida con el destino a los 750 ms, con el mismo umbral de 0,13. A pocos FPS habrá menos cuadros, pero la pose debe completarse. Conservar los 1100 ms del selector. Los 37 cuadros a cadencia regular se siguen verificando por separado.
