# 18Z · Encargo 7 · Enemigos y jefes

[Comparación única a 844 × 390 por lado](FASE-5.webp) · [Plumita](abuela/propuesta.png) · [Pañal sucio](papito/propuesta.png)

## Decisiones pendientes de Simón

Hay nueve hojas para la fase 5 y trece para La Abuela, en paralelo con la fase 4. La lámina muestra la base B150 a la izquierda y montajes de prueba a la derecha. En los apartados 2 a 7 se compara el mismo instante del combate. Los avisos y la barra de salud proceden del propio juego. Las hojas completas se ven en 8 a 10.

Para la Alameda, recomiendo al **repartidor** y a la **vendedora de sopaipillas**. El cubo de la mochila y la curva del bol se distinguen por el contorno incluso sin color. El volanteador tiene el mejor remate visual, la lluvia de volantes, pero pierde las hojas pequeñas entre los papeles de la calle. Los tres son propuestas de diseño. Esperar la elección de dos antes de producir sus hojas.

## Nombres para el equipo de integración

Los [dos rótulos definitivos](nombres-poderes.json) sustituyen a los de las primeras fichas. Ya están compuestos en las dos propuestas y en la revisión de la lámina de la fase 3. El encabezado izquierdo de la comparación de la fase 5 conserva los anteriores solo para comparar.

| Ficha en game/nuevos.js | Nombre visible en power | Conservar ability |
|---|---|---|
| papito | Pañal sucio | panal |
| abuela | Plumita | plumas |

Cambiar solo los textos visibles en el próximo lote con permiso de código. Verificar la ñ en el selector, menú de pruebas y marcador. Los nombres de esta entrega no se cargan automáticamente. No tocar las claves de guardado ni los valores de los poderes. Los rótulos de las fichas son de presentación y no pertenecen a las texturas jugables.

## Jefes

Usar las hojas con transparencia, 4 × 2 celdas de 768 × 640. Numeración humana desde 1, por filas. El origen común del dibujo es (384, 600), mirando a la izquierda. Conservar la altura y la escala de profundidad de B150. En las muestras se proyectan 480 píxeles de referencia a 236 unidades para jefe y 182 para refuerzos. Respetar los indicadores de suelo por detrás y la interfaz por encima. Al sustituir los cuerpos, desactivar solo para ellos la inclinación sintética que ya está dibujada en el aviso y la recuperación. No duplicar accesorios. Mantener los cuerpos actuales como respaldo de carga.

| Archivo | Correspondencia con el combate |
|---|---|
| [emperador](jefes/emperador.png) | 1 y 2 desfile. 3 bastón alto durante aviso. 4 carga. 5 chasquido para la llamada. 6 expuesto con las medallas colgando. 7 humillado y 8 de espaldas en el relevo. Conservar los 54, 36, 144 y 246 pasos de aviso, carga, exposición y reagrupación. El relevo funciona al llegar a 300. |
| [lucia](jefes/lucia.png) | 1 y 2 pasos cortos. 3 mira al cielo al anunciar los sacos. 4 ordena la caída. 5 toma aire y mantiene la cara al soplar. 6 se recupera. 7 agita el pañuelo para la llamada. 8 de rodillas tras la derrota. Mantener los sacos y el fuego del motor. Leer el estado actual para decidir la pose, pues el orden de ataques cambia al entrar en furia. |
| [gente](jefes/gente.png) | 1 y 2 pasos del agente, 3 puño. 4 y 5 pasos de la seguidora, 6 ataque con cartera. 7 y 8 Lucía levanta y descarga la sartén en el relevo. El Emperador es otra capa. La sartén no crea una zona de golpe adicional. |

El Paco entregado con la fase 1 se mantiene. En el golpe de sartén, comprobar la continuidad de la cartera y el contacto con la gorra antes de dar por cerrado el montaje. La mano de la seguidora y el asa casi se funden a escala de teléfono.

## Calle e impactos

- [Oficinista](zombis/oficinista.png) y [obrero](zombis/obrero.png) usan 3 × 2 de 512. Contacto, cruce, contacto opuesto, cruce, aviso, ataque. El pie de referencia está en y = 487. Usar el aviso para la preparación y la sexta al atacar. No pasar la hoja nueva por el ciclo sintético de tres figuras. Los dos PNG pasan individualmente la revisión de herramientas/zombi.py. La comprobación por carpeta omite identificadores sin registrar. Conservar el nombre histórico del directorio.
- [Suelo](alameda/entra-suelo.png) y [vitrina](alameda/entra-ventana.png) usan 4 × 2 de 512 × 640 con apoyo en (256, 600). Oficinista arriba, obrero abajo. No combinar la rotación del tendido antiguo con el nuevo dibujo horizontal. En suelo se conserva el reloj de la entrada existente. Al levantarse, empalmar con la primera pose de la marcha. No añadir enemigos a las oleadas.
- Ventana es una entrada visual nueva sin equivalente en B150. Los cuadros 1 y 2 van detrás del antepecho, ajustando las manos al borde. El 3 aterriza en el plano de calle y el 4 empalma de pie. La lámina solo prueba el aterrizaje delante de BCD, sin implementar desplazamiento ni añadir una ruta de aparición. Evitar colocar este salto en el frontis de La Moneda.
- [Impactos](efectos/impactos.png) contiene 6 × 3 de 512. Fila 1 puño, 2 patada, 3 objeto. Centrar el destello en el contacto ya calculado. Repartir las seis celdas sobre la vida actual de la chispa, 0,16 segundos. Sustituir la estrella antigua, sin sumar otro flash. No repetir sonido, pausa ni daño. Revisar el polvo sobre el fondo iluminado de BCD.

## La Abuela

La guardia conserva el abanico rosa, el broche, la capa corta y el pantalón de la [ficha aprobada](abuela/propuesta.png). Las trece láminas están en el directorio abuela. Para el selector y los comentarios, usar retrato, cara y gestos. Para combate, hoja y caminar. El cuadro 3 de caminar recoge el apoyo y lleva las manos atrás. Usarlo en la esquiva en lugar de estirar la pose de marcha. Para los objetos, usar torsos, brazos, agarres y bateo-piernas. La nota mantiene las manos a los lados del texto vivo de Paco.

Para Plumita, las ocho poses de poder pisan en y = 600. En la cuarta se extiende el abanico. Las celdas 1 a 4 de objeto son vuelo, la 5 es la flexión del roce y las 6 a 8 son caída. No multiplicar el número de proyectiles por la cantidad de plumas dibujadas durante la caída. La referencia de poder-efecto empieza en x = 128 y llega a x = 778, equivalente a 260 unidades. Respetar la separación de las cinco trayectorias del motor. No sumar las rayas anteriores encima de las estelas. Comprobar que no se corta la punta de la pluma inferior.

## Alcance de las pruebas

Se usaron los recursos del repositorio y los escenarios locales de pruebas en Chromium, con imágenes sustituidas en memoria en fotogramas elegidos. En la comparación del poder se ensayó la pose extendida y una pluma por trayectoria sobre la geometría de B150. El retrato del marcador sigue siendo el de la prueba. En la comparación del puño se forzó el punto de impacto para estudiar contraste. La versión publicada sigue sin integrar estas hojas.

Se revisaron 102 archivos del encargo, con cero correcciones de formato pendientes. La marcha, el retrato y la hoja aprobaron además las comprobaciones específicas. Pasaron 235 controles existentes en seis pruebas de B150. Son comprobaciones de referencia del juego actual. No certifican continuidad de animación ni rendimiento en un teléfono físico.

Revisar en movimiento el cambio de apoyo del oficinista, el paso al abanico abierto, el borde del papel y los contactos de armas. En tamaños pequeños el abanico queda muy cerca de la melena. La señal más legible de Lucía es el brazo en alto. La más sutil son los cachetes antes de soplar. Conservar la guía del carril como segunda pista.

Después de la aprobación sigue la fase 6 con Ramadas, Gran Fonda y La Fiera en paralelo. No abrir etapas al público ni tocar el final, el arbolito o el poder de La Mami desde este lote de arte.
