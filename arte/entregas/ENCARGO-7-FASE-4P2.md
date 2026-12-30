# Tatán · 4P.2 · Lluvia de billetes

[Antes y propuesta](franjas-4P2.webp) · [Derecha](tatan/pesos/derecha.png) · [Izquierda](tatan/pesos/izquierda.png) · [Impacto](tatan/pesos/impacto.png) · [Segunda caída](tatan/pesos/caida.webp)

**Propuesta para revisión de Simón.** Solo Tatán. Mantener los originales 112–114 y la entrega 4P como referencia histórica. Esta carpeta suplementaria no aumenta el conteo de piezas. No se modificó el juego.

## Cómo se reconoce el dinero

El fajo deja visible al cóndor a la derecha de la cinta. Los dos colores cálidos separan los billetes que vuelan del fondo verde de la franja. Los dibujos son de fantasía. Se eligieron los colores y los animales de los reversos de la [familia de billetes del Banco Central de Chile](https://www.billetesymonedas.cl/Billetes/FamiliaBilletesActuales).

| Referencia consultada | Motivo | Recorte x, y, ancho, alto en [motivos.png](tatan/pesos/motivos.png) |
|---|---|---|
| [Diez mil](https://www.billetesymonedas.cl/images/Billetes/Dimensionados/10000-reverso.jpg) | Azul, cóndor y hielo | 23, 17, 1208, 396 |
| [Cinco mil](https://www.billetesymonedas.cl/images/Billetes/Dimensionados/5000-reverso.jpg) | Rojo, tucúquere y palmas | 23, 430, 1208, 395 |
| [Veinte mil](https://www.billetesymonedas.cl/images/Billetes/Dimensionados/20000-reverso.jpg) | Ocre, flamenco y altiplano | 23, 846, 1208, 388 |

Sin cifras, sellos, textos ni logos. La composición se comprime para acercarse a la proporción del papel chileno. En la caída a escala de teléfono se distinguen sobre todo los colores.

## Integrar solo tras aprobación

1. Sustituir la imagen de la franja de Tatán por [entrada.png](tatan/pesos/entrada.png), 2172 × 724, con transparencia. Conservar el montaje y el reloj de [4P](ENCARGO-7-FASE-4P.md). Para la prueba se derivó un WebP 1296 × 432 con calidad 93. Mismo retrato, mismo agarre. El cóndor ya está impreso en el fajo.
2. Las seis posiciones locales de los billetes en el mismo orden de dibujo son (63,27), (110,72), (−7,86), (−175,32), (437,54) y (−440,70). Ángulos iniciales en radianes de −0,17, −0,32, 0,29, −0,68, 0,10 y 0,43. Usar azul, rojo, ocre, rojo, ocre, azul. Ancho de 82 para el primero y 66 para el resto, alto de 0,45 por el ancho. Con u = (k−14)/35, sumar 92u a la altura. Desde el índice cero, sumar −30u a x y −0,45u al giro en índices pares, 58u y 0,45u en impares. Reflejar posiciones con el jugador y enderezar el papel suelto. Precocinar tres recortes pequeños. No cargar la ficha completa ni las capturas.
3. En el empaquetado de poderes, solo para tatan, leer [poder.png](tatan/pesos/poder.png) en vez de 112. Ocho poses, 4 × 2, celdas de 768 × 640, pivote (384,600). Comprobar chaqueta abierta, abanico, cruce de brazos y regreso de las manos. Mantener anclajes y secuencia.
4. Usar [fajo.png](tatan/pesos/fajo.png) en vez de 114. Ocho celdas de 512 × 512 en 4 × 2. Conservar el orden desde cero de fajo0 (0,2), fajo1 (1,3), billete0 (5,7) y billete1 (6). **Usar la celda 4 para estrella**, en lugar del recorte de 113 que contiene los billetes viejos. Centrar en (256,256). En la maqueta se reduce el cuadrado completo a 192 px para estrella y a 111 px para los otros siete, con densidad 2,9. Al recortar los bordes transparentes compensar la posición desde ese centro. No añadir un segundo estallido ni modificar los golpes.
5. Regenerar las tablas al cocinar las hojas. Confirmar en las dos direcciones y con movimiento reducido. Probar una carga cancelada, reanudación y el paso 3 sin franja. No modificar daños, audio, tiempos, controles ni guardado.

## Evidencia y límite

Prueba local sobre B161 en Chromium con dibujos sustituidos en memoria. La comparación usa la maqueta 4P anterior de la franja, no una captura del sitio publicado. En 844 × 390 y 640 × 360 los registros de 127 pasos por lado coinciden con 4P en carga, edad del movimiento, paso del poder, orientación, pose, congelación y vida de los tres rivales. La franja ocupa 36 pasos. No se probó un teléfono físico ni se compiló una versión para producción. Verificar la lectura de los billetes al integrar. La lámina y los originales son material de trabajo, no recursos de descarga para el jugador.
