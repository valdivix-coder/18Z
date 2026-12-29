# 18Z · Fase 6 · El parque de noche

[Comparativa completa](FASE-6.webp) · [27 referencias fotográficas](ramadas/referencias.md) · [Diseño aprobado de La Fiera](fiera/propuesta.png)

**Pendiente de revisión artística de Simón.** Hay 13 PNG del parque, 14 de La Fiera y dos extras de la Alameda. Las primeras 27 piezas llevan el total del manifiesto de 102 a 129 de 163. Las hojas adicionales de zombies no se cuentan como porcentaje del encargo.

La columna izquierda muestra la B150 local o la referencia aprobada. La derecha muestra composiciones para revisar en un marco de 844 × 390 y hojas de detalle. Los rótulos de madera se añadieron en la vista de prueba. Los archivos fuente quedan limpios. La comparación usa sustituciones temporales en el navegador y conserva las posiciones del juego salvo donde se indica. No modifica la versión instalada, los guardados ni las reglas.

## 01 a 09 · Del Metro a la última puerta

Montar las cinco vistas a escala reducida detrás de los puestos, con la base del dibujo en y = 980. Las medidas siguientes describen la maqueta en el espacio lógico de 960 × 540. Usar la profundidad del parque y mantener el suelo de la B150.

| PNG de ramadas | Prueba de montaje |
|---|---|
| [lugar-arena](ramadas/lugar-arena.png) | 590 de ancho. Desplazar el centro 92 a la derecha respecto al anclaje anterior para que el Metro deje libre la pantalla. Reservarla para el aviso de suspensión. |
| [lugar-juegos](ramadas/lugar-juegos.png) | 682 de ancho, borde izquierdo en la posición de la montaña menos 303. Sustituye montaña y rueda juntas. Evitar una segunda rueda. |
| [lugar-elipse](ramadas/lugar-elipse.png) | 676 de ancho. No invertir las astas. Comprobar que los puestos dejan ver la tribuna, el lienzo y los pliegues de las dos banderas. |
| [lugar-cupula](ramadas/lugar-cupula.png) | 586 de ancho. La sombra hace malabares en el vano central. La parrilla tapa parte del umbral en 05. Probar correr solo su dibujo 28 unidades a la izquierda y revisar los dos extremos del desplazamiento. |
| [lugar-pueblito](ramadas/lugar-pueblito.png) | 605 de ancho. El vano central queda con una rendija de luz. No añadir un puesto en el hueco. |

- [Tableros](ramadas/tableros.png) en orden de recorrido, dos por fila. Para la prueba se usó un rectángulo de 264 × 49 sobre cada puesto. Reservar el extremo izquierdo para el adorno. Centrar la leyenda 17 unidades a la derecha del eje, ancho máximo 181. Mantener los precios y la tipografía del juego al integrar.
- [Pizarras](ramadas/pizarras.png) en orden de lectura. Caballetes 1 a 3, papel 4, flechas 5, baño 6, letrero 7 y pizarra rota 8. [Ambiente](ramadas/ambiente.png) contiene los ocho objetos de suelo. Los dos se muestran como hojas en 08, sin reemplazar los objetos interactivos del juego.
- [Vendedores](ramadas/vendedores.png) en pares consecutivos. Anclar el borde inferior al mostrador. Celdas impares para espiar y pares para esconderse. Una empanada permanece visible cuando baja la segunda vendedora.
- [Chinchineros](ramadas/chinchineros.png) en dos filas, 512 × 640 y pies en 600. Padre arriba, hija abajo. Conservar el identificador interno de la segunda figura. En llegada y salida alternar 1 y 2. Para el giro usar 3 a 6. Reservar 7 para el tirón y 8 para el saludo. Alternar el acento entre los dos. En 01 se comparan los aliados dentro del círculo que ya pinta el juego.

## 10 a 13 · La Gran Fonda

- [Pareja de campo](fonda/cueca-2.png) junto a la [pareja elegante aprobada](fonda/cueca-1.png). No mezclar mitades de parejas. Separar los centros 78 unidades, invertir solo la segunda figura en el montaje de prueba y verificar los pañuelos al girar. Usar el pulso existente para espera, saludo, dos pasos, escobillado, zapateo y remate. El perfil de la celda 8 corresponde a la vuelta previa al cambio a zombie.
- [Músicos](fonda/musicos.png) en tres filas de cuatro. Guitarra al centro, acordeón a la derecha y pandero a la izquierda. Los dibujos tienen más detalle que las figuras de la B150. El fuelle es más legible que la expresión cansada del músico. No taparlo con público en primer plano.
- [Salón](fonda/salon.png) en celdas de 768 × 512. Repisa, mesón, mesa sana, mesa rota, fardos, parrilla, percha y barril. La prueba usa fardos y mesas. Conservar los daños intermedios y la geometría de las mesas del motor al integrar.

## 14 a 20 · Alameda y La Fiera

- [Repartidor](zombis/repartidor.png) y [vendedora de sopaipillas](zombis/sopaipillas.png) son las dos propuestas elegidas. Cuatro apoyos mirando a la izquierda, aviso y ataque. Las dos pasaron la revisión individual de zombi.py. El ejemplo cambia solo el dibujo de dos enemigos. Sus altas y la distribución de encuentros quedan para integración.
- [Guardia](fiera/retrato.png), [busto](fiera/cara.png), [pelea](fiera/hoja.png), [marcha](fiera/caminar.png) y [gestos](fiera/gestos.png). Las piezas para equipo son [torsos](fiera/torsos.png), [brazos](fiera/brazos.png), [agarres](fiera/agarres.png) y [piernas](fiera/bateo-piernas.png). En 18 se muestra la [nota](fiera/nota.png) a la escala del juego. Los pulgares dejan libre el texto de Paco.
- **Lanzamiento de gallina** conserva la clave gallina. [Cuerpo](fiera/poder.png) con la gallina en las celdas 1, 2, 3, 7 y 8. La cuarta pose suelta el ave. Durante el vuelo, usar [objeto](fiera/objeto.png) con aleteo en 1 a 4, patas en 5, pico en 6 y regreso en 7 y 8. El regreso ya mira a la izquierda. Invertir la secuencia completa únicamente si la luchadora mira al otro lado. Mantener los tres contactos del juego y sincronizar cada destello con el evento del picotazo.
- [Estela](fiera/poder-efecto.png) con origen en 128, suelo 600, vuelo alrededor de 340 e impacto cerca de 320. Recortar la longitud de la estela a la distancia recorrida. Evitar dibujarla encima de las partículas actuales. El [ave en reposo](fiera/gallina.png) apoya en 490. Nunca mostrar dos gallinas. La vista 19 usa la pose 4 y el ave en vuelo. La vista 20 permite revisar por separado los recortes para el regreso.

## Revisión antes de integrar

El cordel de la hija se pierde sobre el fondo oscuro. El gesto del acordeonista necesita una segunda mirada. Al integrar, probar el cambio exacto de la gallina en vuelo a la del brazo sin saltos de posición ni duplicados. Comprobar ambas orientaciones y el apoyo de los dedos sobre los objetos en movimiento. La lámina permite revisar escala y composición, no certifica el ciclo animado ni el rendimiento en teléfonos.

Medidas comprobadas con encargo.py revisar, hoja.py revisar, caminar y retrato, y zombi.py revisar para cada extra. Pruebas de composición en Chromium local. El manifiesto técnico deja 14 archivos de la fase 7 y 20 de la fase 4. Siguiente revisión propuesta en la Alameda, comenzando por las dos casas centrales y la continuidad de la vereda.
