# 18Z · Fase 4E · Rayos

[Antes y propuesta](FASE-4E-RAYOS.webp) · [115 · El Toño](eltono/poder.png) · [116 · Falsate](falzate/poder.png) · [Traspaso](TRASPASO-CLAUDE-7.md)

Simón pidió que Falsate reciba el poder con gratitud y que El Toño lo sienta suyo. La diferencia se lee incluso al ocultar el color. Falsate mira al cielo y se lleva la mano al corazón. El Toño levanta el mentón, domina el espacio con la palma y al final admira su propia mano. Conservar sus caras, ropa y proporciones de referencia. Son originales para revisión. Ninguna de las hojas está instalada en el juego.

## Dos originales del lote 05-R

Cada PNG mide 3072 × 1280, RGBA transparente, cuatro columnas por dos filas. Leer de izquierda a derecha desde arriba. Celda de 768 × 640, origen arriba a la izquierda, apoyo en (384,600), alto de figura de 440 px. Mantener márgenes y eje de los pies. Dibujar solo la hoja del luchador elegido y reflejar la celda completa una vez, con su punto de emisión. La electricidad sigue a cargo del motor.

| Celda | Falsate · verde · `falzate` | El Toño · morado · `eltono` |
|---|---|---|
| 1 | Abre las palmas y mira arriba | Se ajusta la corbata dorada |
| 2 | Levanta un índice y apoya la otra mano en el pecho | Junta las yemas y levanta el mentón |
| 3 | Recoge el brazo junto a los lentes | Tensa los dedos junto a la cara |
| 4 | Apunta con todo el brazo, mano libre al corazón | Proyecta la mano abierta y curva los dedos |
| 5 | Sostiene el índice, absorbe el retroceso | Abre los dedos y resiste el empuje |
| 6 | Vuelve a mirar al cielo con gratitud | Examina su palma con orgullo |
| 7 | Inclina la cabeza al ajustarse los lentes | Se acomoda las solapas |
| 8 | Recupera la guardia | Recupera la guardia |

## Montaje para Claude Code

1. Revisar el motor vigente antes de integrar. En B152, usar como referencia `poseGuitarra`, `pasosPoder`, `cargando` y `ocupado` de `demo.js`. Cargar el derivado solo para el id elegido. Si falla, mantener la pose actual y el rayo habitual. No modificar las hojas normales, el retrato, el selector ni otros poderes.
2. Celdas numeradas desde 1. Al cargar usar 1 y 2 con `Laminas.carga` más uno, respetando movimiento reducido. Para la anticipación usar 3. Desde el lanzamiento seguir la edad real del rayo con 4 para edades 0–5 y 5 para 6–11. Conservar 5 hasta que desaparezca el arco. El cambio de mano a la reacción mientras el arco aún está visible desconectaría el efecto. No copiar el corte temprano del Guitarrazo. Al terminar, repartir los ocho pasos de recuperación en 6 durante tres, 7 durante tres y 8 durante dos, solo mientras el cuerpo esté libre y quieto. Al interrumpirse el gesto volver de inmediato al dibujo normal. No alargar la recuperación.
3. Anclas medidas en píxeles locales de la celda original. Mantener la misma transformación para el cuerpo y el origen de la luz.

| Hoja | Celda 4 | Celda 5 | Punto |
|---|---|---|---|
| 115 | (588,252) | (577,238) | Hueco de la palma entre los dedos |
| 116 | (586,245) | (574,240) | Punta del índice |

4. En la prueba de `dibujaRayo`, con el contexto ya trasladado y escalado por dirección y profundidad, el inicio local es `sx=(x-384)*177/440`, `sy=(y-600)*177/440`. Si se escala el PNG, conservar estas coordenadas de referencia. En el cuerpo, la escala es el alto dibujado dividido por 440. Evitar duplicar la profundidad. El arco actual arranca en (84,−127). Interpolar desde el nuevo inicio hasta el mismo extremo. Para el nodo i de 1 a 16 usar `t=i/16`, `x=sx+(spec.reach-sx)*t`, `y=-127+(sy+127)*(1-t)+2*i+sin(4*i+fase)*12`. Mantener ramas, trazos, colores y reducción de movimiento existentes. Si la pose desaparece durante el efecto, conservar el último origen válido relativo al lanzamiento. Nunca enlazarlo a la mano de la guardia.
5. Conservar la habilidad `rayo`, rótulo **Rayos**, daño 36, alcance 335, ancho 34, empuje 12 y vida 12. La única fuente de impactos sigue siendo el lanzamiento existente. Mantener tiempos, sonido, guardados y controles. Desactivar el nuevo dibujo debe restaurar la vista anterior sin modificar el combate.

## Qué se pudo probar

La lámina contrasta capturas locales de B152 a 844 × 390 con una simulación en Chromium que sustituye en memoria el dibujo y el inicio del arco. Se seleccionaron poses concretas para comprobar su lectura. Los detalles ampliados permiten distinguir los ojos y los dedos. La comparación no acredita reproducción continua, integración en una compilación ni pruebas en un teléfono físico.

Se comprobó derecha e izquierda en la Alameda. Con dos objetivos a 188 y 296 y uno alejado a 455 en otro carril, los dos primeros pasaron de 200 a 164 y el tercero quedó en 200. El rayo terminó sin repetir daño. Las 45 comprobaciones de poderes pasaron sobre el juego existente.

En pantalla pequeña se aprecia mejor la dirección de la cabeza que la sonrisa. En el primer ensayo hacia la izquierda la estatua viviente de la Alameda ocultaba un tramo del rayo. Repetir allí y en zona despejada antes de decidir si hace falta ajustar el orden de capas. Probar a 640 y 844 px, ambos lados, movimiento reducido, alternancia de luchadores, interrupción, pausa y vuelta. Verificar a velocidad real que el apoyo de los pies y el paso de la pose 5 a la 6 resulten naturales. Si la reacción pasa muy rápido, revisarla en la presentación del poder sin extender el ataque.
