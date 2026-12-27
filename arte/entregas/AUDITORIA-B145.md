# 18Z · Auditoría de arte y fuego de la Gran Fonda

**Corte del 27 de diciembre de 2026.** Se contrastaron las ramas de GitHub y el HTML servido por Vercel. La revisión de referencia es [arte/maestro en 58e05e8](https://github.com/valdivix-coder/18Z/commit/58e05e8d23a6997a93fdc9a169e96f4fb1bff2ff). El entorno local se desconectó. No hay verificación de cambios privados de Claude que falten por subir ni prueba jugable de esta propuesta.

## Qué versión probar

| Enlace comprobado | Respuesta | Alcance |
|---|---|---|
| [Juego público](https://18-z.vercel.app/) | B143 · main · 142ed49 | Las cinco muestras y el caso de la lechuga llegaron al juego. La campaña pública mantiene dos etapas. |
| [Pruebas habituales](https://18-z-pruebas.vercel.app/?niveles=1) | B144 | No incluye el nuevo módulo de fuego. |
| [Última vista de arte/maestro](https://18-z-git-arte-maestro-neuralia1.vercel.app/?niveles=1) | B145 en curso · 58e05e8 | Incluye el fuego de Claude. Usar el selector de niveles de pruebas. |
| [Despliegue fijo auditado](https://18-1ut8s7tq0-neuralia1.vercel.app/?niveles=1) | B145 · 58e05e8 | Para comparar si la rama avanza. |

Se obtuvieron respuestas HTTP 200 de los tres primeros enlaces mediante la conexión a Vercel. El archivo de fuego de la vista de rama coincide con el del repositorio. El acceso anónimo y la versión instalada requieren prueba desde el teléfono. No se movió ningún dominio ni se publicó este material. El informe de B144 de `plan/entrega.json` y el traspaso son anteriores a los tres últimos cambios de B145. Este documento actualiza el estado de las solicitudes de arte sin sustituir el tablero de producción.

## Qué conservar y qué sigue

| Solicitud | Estado comprobado | Próxima decisión |
|---|---|---|
| Fase 1 | 11 de 11 piezas entregadas. Las cuatro propuestas de personajes son diseños. El resto incluye las dos capas de mañana, rasgado, estatua, alcantarilla y las dos capas de guitarra. | Conservar. El aviso previo de la estatua pertenece al validador de arte. |
| BCD, quiosco y V-17 | B143 ya incorpora agricultor, tres conductores, extra con una portada y pistas ambientales. | Mantener la introducción libre de menciones al derrame. |
| Reportaje | 2 de 14 piezas finales integradas, las de las 08:12. B145 todavía pide el fondo nocturno de Ramadas a las 13:05. Congreso, micrófono y conductor tienen sustitutos provisionales. | Recuperar antes de redibujar los dos originales de las 13:05. Si reaparece el entorno anterior, revisar `/workspace/18Z-alameda/arte/entregas/noticias/1305-{fondo,gente}.png` y las pruebas de `/workspace/mediodia/`. Los dos PNG pasaron la revisión enfocada antes del corte. No están en los commits auditados. |
| Ramadas y poderes | B144 añadió oleadas, madejas, italiano y billetes. B145 suma cercos en Alameda, Ramadas y Fonda, lugares del parque, y cambia el poder de El Boris a Arbolazo. | No volver al churrasco por seguir una ficha vieja. Confirmar el cambio con Simón antes de encargar la ilustración definitiva. |
| Audio | B145 añade percusión por presión de enemigos y ambiente por lugar. | Verificar mezcla en teléfono y que la pausa congele la imagen sin depender del reloj musical. |
| Elenco | Las cuatro láminas están aprobadas. | La fase 7 requiere nueve piezas por personaje. Terminar uno y probarlo antes del siguiente. |
| Publicación | La rama de pruebas está siete commits por delante de main. | Faltan la comprobación de B145 en juego y las seis mediciones físicas consignadas en el plan. No abrir etapas ni mover el enlace de pruebas por esta entrega. |

## Fuego · lo que todavía importa corregir

[Prueba animada de la franja](fuego/carril-prueba.gif) · [Hoja PNG transparente](fuego/carril-18.png)

El archivo [game/fuego.js](https://github.com/valdivix-coder/18Z/blob/58e05e8d23a6997a93fdc9a169e96f4fb1bff2ff/game/fuego.js#L45) ya genera capas curvas, puntas desprendidas y chispas. No rehacer ese sistema. El defecto prioritario es de lectura. Si la franja superior queda libre, la llamarada de abajo la invade aunque la regla de daño siga siendo correcta.

- [Los centros](https://github.com/valdivix-coder/18Z/blob/58e05e8d23a6997a93fdc9a169e96f4fb1bff2ff/game/jefes.js#L29) están en 395, 424 y 453. El paso entre ellos es 29. La marca mide 27 de alto. [El ataque](https://github.com/valdivix-coder/18Z/blob/58e05e8d23a6997a93fdc9a169e96f4fb1bff2ff/game/jefes.js#L229) pinta 11 llamas en cada franja activa, con la base tres unidades bajo su eje. Dibuja esas llamas después del rótulo verde.
- Se evaluaron las posiciones de las puntas de la capa exterior según la fórmula de B145. Muestreo de 60 segundos del reloj global a 30 instantes por segundo para cada una de las dos filas que tienen otra encima. De los 11 fuegos, entre 7 y 11 alcanzan la altura del centro de la fila superior en cada una de las 3.600 muestras. El punto más alto de cada fila queda entre 48,74 y 76,38 unidades sobre su centro. Es una medición geométrica de fases posibles, no una captura ni una afirmación de que el ataque dure un minuto.
- [La colisión](https://github.com/valdivix-coder/18Z/blob/58e05e8d23a6997a93fdc9a169e96f4fb1bff2ff/demo.js#L1060) deja libre una distancia inferior a 14 al eje seguro. No modificarla. Tampoco cambiar daño 16, largo 460, aviso 66, activo 36 o recuperación 132.

### Solución artística lista para integración posterior

1. Utilizar la hoja exclusivamente en las dos franjas activas de la jefa. Es una variante de fuego rasante con base caliente, crestas de distintas alturas y pequeñas pavesas. Preservar las hogueras de la Alameda, la luz de las parrillas y la fase de aviso. El GIF es una maqueta aislada con el centro libre, no una grabación de B145.
2. PNG indexado con transparencia, 1.380 × 192. Tres columnas por seis filas, orden horizontal. Cada celda mide 460 × 32, con pivote en (0, 16). Bajo la transformación de origen y dirección que ya usa el dibujo de carriles, colocar el extremo izquierdo en 0 y el superior en centro de carril menos 16. El color visible está limitado a x 36–457 e y 5–26. No estirar la textura a toda la pantalla. No incluir el texto del GIF en los recursos del juego.
3. Emplear los 18 cuadros en los 36 pasos activos, dos pasos por cuadro. Para la segunda franja desplazar cinco cuadros por índice de carril, módulo 18. Congelar al pausar. En movimiento reducido usar siempre el primer cuadro sin desplazamiento. Usar esta franja en lugar de las once llamas grandes durante el ataque. Dibujar el borde verde y LIBRE en último lugar, antes de los personajes. Si no se carga la hoja, recortar el fuego actual al rectángulo rojo y mantener el aviso.
4. Conservar la lógica de combate, las ventanas de control, el selector y los guardados. No alterar `test-ritmo.py`. Ese test comprueba la llama aislada de tamaño 46, pero no el solapamiento de las franjas. Añadir una prueba de composición al integrar.

### Verificación y límites

- En la maqueta se comprobaron 18 cuadros × 3 posiciones libres × 2 direcciones. **108 de 108** dejaron los 27 píxeles de la banda libre sin fuego. Se volvieron a decodificar los 18 cuadros del GIF y coincidieron con sus matrices de partida. El área pintada de cada cuadro de la textura varía de 5.048 a 5.186 píxeles. El salto del último al primero modifica 2.209 índices de color, dentro del rango de los demás pasos.
- Aún no se ha ejecutado en el motor. En la integración comparar con y sin fuego en la misma escena para cada posición libre. Medir ausencia de diferencias en la banda segura y presencia de fuego en las otras dos. Probar aviso, pausa, reanudación, reducción de movimiento y las dos direcciones. Comprobar al principio y al final del ataque que no hay segundo golpe. Ejecutar revisión de arte, sellado y pruebas según el plan antes de publicar.
- Dos hipótesis distintas para revisar en la calle y el parque. La punta desprendida de B145 nace ya al 70,7 % de su radio máximo teórico y cambia de color de golpe al 45 % del ciclo. Comparar un fundido de entrada y salida con la versión actual. La parrilla usa el tiempo musical que vuelve a cero al repetir el tema. Verificar la unión con y sin audio antes de pasar la llama y el humo al reloj de pasos. Ninguna de las dos causas se ha confirmado visualmente en un dispositivo.
