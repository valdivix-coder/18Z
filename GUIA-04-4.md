# 18Z · Guía gráfica y de desarrollo · Demo 04.4

**Actualización para el plan B78.** La base ilustrada 04.4 se conserva como referencia visual. Para desarrollar rigen el [plan maestro](PLAN-18Z.md), los [criterios de estabilidad](plan/ESTABILIDAD.md), la [guía de interacción táctil](plan/GESTOS.md) y el [guion, arte y sonido de Alameda](plan/HISTORIA.md). Las decisiones siguientes sustituyen las indicaciones anteriores en conflicto. Son encargos futuros.

- **Continuidad.** El relato empieza la víspera, el 17 de septiembre de 2027. Reservar la medianoche para la fonda. La transmisión entrecortada conecta a BCD, el kiosco, el tren y la banda. El motivo completo re–la–fa–mi ya existe en E01.
- **Lectura.** Mantener el logotipo y el isotipo originales. Prioridad visual para la acción que amenaza, luego la salida y después el chiste. Al caminar, marcar objetos interactivos solo a distancia útil. Una pista de contexto como máximo. Al salir del combate, dejar respirar al fondo para leer un titular. Ninguna promoción encima de la pelea.
- **Interfaz.** Los nuevos gestos se prueban como opción. Conservar el modo clásico, asistencia, teclado y mano invertida. La pantalla de recuperación mantiene un fondo opaco y un control visible, incluso si falla el lienzo.
- **Prueba de dirección.** Revisar en 640 × 360, en ambas manos, sin sonido y con movimiento reducido. Pedir a quien observa que identifique peligro, salida, acción y recompensa. Si no puede, reducir ruido del fondo antes de añadir etiquetas. Verificar postal y cancelación al final del recorrido.

## 01 · DIRECCIÓN · Una fiesta que se niega a morir

DEMO 04.4   /   PORTADA

### La promesa

Santiago está en llamas. Alguien sigue tocando cueca. La primera decisión de arte es que la fiesta y el peligro se vean a la vez. La primera decisión de juego es que sepas a quién golpear.

### Tres lecturas

En un segundo se reconoce el lugar. En medio segundo se encuentra al héroe. Antes del impacto se puede leer el gesto del rival, incluso sin sonido. Probar por separado las tres lecturas.

### Cómo usar esta edición

Las capturas de demo son evidencia. Las láminas de concepto orientan iluminación y encuadre. Sus rótulos, personajes y barras se sustituyen por las reglas de esta guía.

## 02 · MARCA · La Z es la señal

ORIGINALES   /   NO REDIBUJAR

### Dos firmas

En portada usar assets/logo.webp completo. En selector, instalación y avatar usar icon-512.png y sus variantes de plataforma. Reservar un margen de 1/8 de la altura. No estirar ni reconstruir las letras.

### Código de color

Tinta para paneles. Hueso para lectura. Lima para acción o logro. Oro para información. Frambuesa para amenaza. Azul para respuesta defensiva. Combinar siempre forma, palabra y color.

### Letra y escala

Bungee en titulares y números, Pixelify Sans en acentos, sistema en ayuda. En móvil apuntar a 16 px visibles de lectura y 44 px de blanco táctil. Contraste mínimo 4,5 a 1 en texto corriente.

## 03 · INTERFAZ · El viaje empieza en el botón

DEMO   /   OCHO FICHAS, TRES JUGABLES

### Orden de lectura

Título limpio. Elegir personaje en lima, acceso rápido con nombre y álbum secundarios. En selector, leer de izquierda a derecha el rostro, la postura, el poder y Pelear. La estrella identifica jugables.

### Un mismo gesto

La diagonal de la bandera cruza durante 380 ms en selector, combate y resultado. Sin capturar toques. El borde lima señala el siguiente foco. El personaje conserva nombre y acento hasta el cierre.

### Entrar y regresar

Permitir saltar intro, repetirla y jugar directo. Si el navegador bloquea sonido, conservar vídeo y ofrecer activación sin rebobinar. Escape cierra primero el diálogo activo. Al volver, recuperar el foco.

## 04 · ANIMACIÓN · Los pies mandan

DEMO   /   LA MON EN GUARDIA

### Construcción

Ciclo de 1,92 s, dos flexiones y una finta corta. El peso pasa de una pierna a otra. Rodillas hacia fuera, tórax en oposición, mano adelantada protege el mentón. El pie plantado no resbala.

### Método actual

Guardia procedural sobre la ilustración, hasta 24 actualizaciones por segundo. Amplitud lateral base de 7 px a 360 px de alto. Pedrito 1×, La Mon 1,2× y El Toño 0,8×. Reducir movimiento deja pose fija.

### Pase de ilustración

Para el atlas final dibujar 12 poses clave. Marcar apoyo en 0 y 6, compresión en 3 y 9. Desfasar flor, corbata y bufanda una pose. Revisar dedos y mandíbula al 200 %. Nunca escalar todo el cuerpo para respirar.

## 05 · REPARTO · Una silueta, una decisión

DEMO   /   PRIMERA FILA JUGABLE EN ESTA LÁMINA

### Tres formas de espacio

Pedrito, bufanda y medallón, perfora una fila. La Mon, flor y falda, despeja ambos costados. El Toño, chaqueta y corbata, empuja al frente. El nombre del poder debe describir su alcance.

### Cinco fichas en reserva

Tatán con aureola, La Mami con chaqueta, El Boris con barba, La Soa Evelyn con pelo corto y Falsate con lentes. Mantenerlos visibles con «Próximamente». Evitar falsos botones de pelea.

### Criterio de ampliación

Conservar ocho en la grilla. Habilitar uno por entrega solo con referencia aprobada, poses completas, lectura propia, especial, voz y prueba de tres oleadas. El Profe queda como referencia narrativa.

## 06 · JUGABILIDAD · El golpe tiene tres tiempos

DEMO   /   PASOS FIJOS DE 1/60 S

### Entrada y respuesta

Mover con WASD, flechas o palanca. J da puño. K da patada. Mantener J durante 72 pasos activa especial y exige soltar para repetir. Pausa cancela carga. El modo asistido debe quedar marcado.

### Por qué elegir

Puño de 121 unidades, 18 de daño y remate de 32. Encadenar tras contacto en menos de 42 pasos. Patada de 155 y 29 de daño para ganar distancia. Usar la guardia rival para enseñar que repetir falla.

### Prueba de física

Separar mundo y dibujo. A 30, 60 y 120 Hz repetir las mismas entradas con dt fijo. Cada ataque daña una vez a cada blanco. Registrar paso, id, vida y posición. La sacudida de cámara no altera alcance.

## 07 · ILUSTRACIÓN · Peligro antes que detalle

DEMO   /   SANTA LUCÍA

### Planos

Cielo y cordillera casi quietos. Hito reconocible en el centro. Público detrás de la baranda. Suelo de valor medio. Primer plano oscuro solo en esquinas. Bajar el contraste detrás de caras y puños.

### Gramática de zombis

Caminante con hombro caído. Corredor inclina el torso y avisa su carril. Pesado planta los pies. Vestirlos de oficinista, ciclista, obrero, vendedor o músico sin alterar alcance ni esconder la anticipación.

### Lectura y respeto

Ojos, postura y sombra identifican infección. El público asustado no recibe golpes. Mantener siluetas escolares en segundo plano de evacuación. Reservar cameos históricos para viñetas satíricas rotuladas.

## 08 · ETAPA 01 · Por la Alameda hacia Baquedano

CONCEPTO   /   RUTA HACIA BAQUEDANO

### Mapa comprimido

La Moneda, 1600 unidades. El Kioskito junto al eje Universidad de Chile y Biblioteca Nacional, 1400. Santa Lucía, 1800. GAM y Plaza Baquedano, 2200. Acceso L1, 1100. Orden real, distancias escénicas.

### Relato ambiental

Micro 401 y vidrio roto. El kiosquero señala el origen en la Gran Fonda Gran. Escalinata y faroles. Fachada del GAM. Estatua ecuestre como licencia del relato. La práctica del cerro sigue independiente.

### Cierre E05

Tras el último grupo entrar por la derecha. Bloquear daño y ocultar pies tras cada escalón. En 1,6 s fundir a torniquetes, «Stage 1 Clear» y «Rumbo al Metro». Ofrecer postal 1 y continuar.

## 09 · ETAPA 02 · Las puertas marcan el compás

CONCEPTO   /   L1 ROJA A L2 AMARILLA

### Ruta de juego

Baquedano hacia San Pablo. Universidad Católica, Santa Lucía, Universidad de Chile, La Moneda y Los Héroes. Combinar a L2 hacia Hospital El Pino. Toesca y Parque O’Higgins.

### Reloj del vagón

18 s en túnel, 2 de anuncio, 2 de freno, 0,6 de apertura, 4 de abordaje y 1 de cierre. Nunca abrir en marcha. Hasta cuatro rivales. En Los Héroes limpiar tres en el pasillo y cambiar la franja a amarillo.

### Puesta y cierre F04

Barra de sujeción detrás del héroe, reflejos azul petróleo, letrero ámbar. Anunciar puerta por luz y sonido. Mantener suelo visible en las fallas eléctricas. Postal 2 solo al pisar el andén de destino.

## 10 · ETAPA 03 · Granadina contra la noche

CONCEPTO   /   TERREMOTO

### Cuatro tramos

Salida del Metro, entrada al parque, feria de volantines y comida, arco de la Gran Fonda Gran. Vendedores se agachan ante el primer golpe. La rueda iluminada vuelve a aparecer detrás del arco.

### Chorro legible

Mochila con depósito, manguera curva y núcleo marfil con borde rosa. No cubrir el puño rival. Al mantener J, cono de largo 245 y semiancho de 14 a 48. Tres blancos como máximo.

### Contrato G02

20 s útiles. Seis puntos de daño cada 12 pasos por blanco y empuje de 7 unidades. Pausar congela consumo. Probar 120 pasos y contar diez pulsos. La bebida funciona como utilería fantástica.

## 11 · ETAPA 03 · La parrilla sigue al héroe

CONCEPTO   /   PARRILLA MÓVIL

### Silueta

Delantal blanco «I ♥ PARRILLERO», pinzas y parrilla baja de dos ruedas. Mantener cara y manos visibles. El carro sigue a 72 unidades, pasa detrás al girar y nunca colisiona.

### Cadencia G03

Dos choripanes al equipar. Sumar uno cada 48 pasos hasta tres. J lanza una pieza a 325 unidades en 30 pasos. Daño 24. Arco propuesto de altura 64 con y = 256 t (1 − t), t de 0 a 1. Sombra en suelo.

### Recoger y salir

Distinguir comida curativa de arma mediante icono y verbo. Reemplazo con E o botón contextual de 48 px. Verificar los tres héroes con las tres armas. Postal 3 al atravesar el arco aun sin recoger ninguna.

## 12 · ETAPA 04 · Que siga tocando la banda

CONCEPTO   /   GRAN FONDA GRAN

### La pista

Dos grupos de cuatro entre mesas y dos de tres ante la banda. Paso libre de 70 en profundidad. Pandero, guitarra y acordeón siguen mientras bailan. Huasos, chinas y curados zombis irrumpen a contratiempo.

### Empanada G04

Bazuca corta de cobre. Masa dorada con repulgue. Seis disparos, intervalo mínimo 33 pasos. Velocidad 540 por segundo, alcance 440. Radio 88, daño redondeado de 46 − 22 r/88 dentro del área. Fuera, cero.

### Antes de la grieta

Ofrecer corazón de 30 y elección de arma. Apartar mesas, bajar música y dejar oír cómo cruje la madera. La lámina anticipa a Lucía. No otorgar cierre hasta resolver el combate final.

## 13 · NARRATIVA · Una sartén cambia el poder

DISEÑO   /   SÁTIRA DE FICCIÓN

### El Emperador

Pinochet zombi asciende. «¡Hasta aquí llegó la fiesta!» Uniforme negro, oro y gafas. Dos agentes CNI zombis máximo. Ciclo de 8 s. Aviso 0,9 s, carga 0,6 s y medallas expuestas 2,4 s. Fuera recibe un cuarto del daño.

### Relevo al 50 %

Fijar en 300 de 600. Limpiar proyectiles y agentes. Corazón de 30. Lucía golpea con la sartén. «¡Milico penca! ¡Pa’ la casa, al tiro!» «Sí, mi amorcito». Saltar lleva al mismo estado, sin doble jefe.

### La Vieja Lucía

Burdeo, perlas y pelo alto. 850 PV. Tres sacos con sombra, dos seguidoras zombis y fuego tras 1,1 s de inspiración. Recuperación de 2,2 s. Bajo 340 PV variar el orden. Solo a cero entregar postal 4.

## 14 · GUIÓN · El Toño cambia el final

DISEÑO   /   EXCEPCIÓN DE CAMPAÑA

### Decisión visible

En campaña mostrar «Final alternativo» antes de confirmar El Toño. Al entrar a la grieta evaluar hero.id === eltono antes de crear al jefe. La práctica del cerro no cambia.

### Viñeta original

«Hijo mío, has regresado». «Sí, maestro». Túnica oscura con forro amarillo, banda de ceniza y emblema propio. «Has perdido. El Toño se ha unido al lado oscuro». Las frases son inventadas.

### Recuperación

Derrota narrativa sin premio de victoria. Permitir postal de intento y cambiar personaje conservando el último control previo. Probar salto doble, recarga y vuelta con La Mon. Ningún diálogo se atribuye como cita real.

## 15 · MÚSICA · Cuatro notas para reconocer 18Z

SEIS PISTAS   /   ÁLBUM DE PORTADA

### Motivo

Re, la, fa, mi en los pulsos internos 0, 1, 3 y 5 de seis corcheas. La quinta abre el espacio, la caída lo tensa. La respuesta invierte la dirección. Alternar dos acentos grandes y tres rasgueos de cueca.

### Trayectoria

Portada con cuerdas y guitarra. Selector con acordeón. Cerro con bronces. Metro baja dos semitonos con ataques cortos. Ramadas sube tres. Fonda vuelve a re con coro. En compases 12 a 15 reforzar bajo y bombo.

### Montaje

La intro conserva 7,5 s antes del título. El selector respira en 1,92 s. Señalar segunda oleada con dos notas y tercera con cuatro. Victoria resuelve arriba. Derrota cae al grave. Las etapas 2 a 4 se oyen en el álbum.

## 16 · SONIDO · Oír el golpe que viene

CAPTURA DE COMBATE   /   ROTURA DE GUARDIA

### Jerarquía

Aviso enemigo, contacto, voz, música y ambiente. Puño seco con chasquido corto. Patada grave con segundo cuerpo a 29 ms. Consolidar impactos separados por menos de 34 ms. Recuperar música sin levantar pausa.

### Paisaje propuesto

Alameda con sirena distante, fuego y arrastre. Metro con rieles, freno y timbre. Ramadas con venta y parrilla. Interior con zapateo y madera. Reservar un silencio para la sartén antes del regreso del coro.

### Entrega y escucha

Render estéreo de 44,1 kHz, MP3 a 192 kb/s, objetivo de mezcla −16 LUFS y techo de proceso −2 dBTP. Medir archivo codificado y probar en mono, parlante móvil y audífonos. Pendiente separar cuatro volúmenes.

## 17 · REDES · Una victoria cabe en el bolsillo

EXPORTACIÓN REAL   /   DATOS DE EJEMPLO

### La imagen

Desde Mi postal, elegir Historia o Post. Logo, héroe, lugar, reconocimiento, puntaje, modo, bajas, racha y segundos. El cierre invita a superar la marca. No incrustar nombres de usuario, tokens ni URL privada.

### Canales

PNG 1080 × 1920 para historias, estados y TikTok. PNG 1080 × 1350 para el feed de Instagram o Facebook. Compartir imagen abre destinos compatibles del sistema. Para los demás descargar y adjuntar desde la galería.

### Prueba editorial

Victoria de práctica «El cerro resiste». Al perder «Volveré por más». Probar racha cero, siete cifras y asistencia. Revisar recorte en cada plataforma. Cancelar debe mantener resultado y permitir reintento.

## 18 · PRODUCCIÓN · Quién aprueba cada entrega

PROTOCOLO   /   SIN REGISTRO OBLIGATORIO

### Arte y contexto

Dirección de arte e ilustración validan siluetas a 160 px. Revisión chilena verifica modismos, vestuario, hitos y señalética. Guion marca ficción. Marca conserva originales. Redes comprueba lectura y recorte.

### Movimiento y juego

Animación revisa apoyos cuadro a cuadro. Programación compara eventos a distintas frecuencias. Diseño observa cinco primeras partidas sin enseñar. Registrar tiempo al primer golpe, evasión, lectura de peligro y reintento.

### Cierre de versión

QA verifica tres héroes, teclado, táctil, pausa, sonido apagado, movimiento reducido, conexión interrumpida y retorno. Entregar captura, resultado de pruebas y lista de pendientes. No cerrar por impresión visual.

## 19 · CONTINUIDAD · La siguiente entrega

PLAN   /   DEMO 05

### Punto de partida

14 de 42 tareas equivalentes. Base 62 %, Alameda 10 %, campaña 2 a 4 sin integrar, validación y salida 25 %. El tablero pondera 0, medio o un punto por tarea. Música y guía no convierten un mapa en jugable.

### Orden de trabajo

Primero I01 con cinco sesiones y medición A02. Luego E01 datos de sectores, E02 cámara y E03 recorrido gris. Solo después E04 guardado y E05 descenso, postal y cierre. Conservar siempre la práctica.

### Regla para otra IA

Leer el contrato de esta edición y una sola ficha. Antes de editar, reproducir el caso. Después probar, guardar evidencia y registrar el archivo cambiado. Si falla una prueba previa, reparar antes de continuar.

## Apéndice técnico para continuar

1. Abrir produccion-04-4.json. Priorizar la primera tarea incompleta del orden inmediato con prerrequisitos disponibles. No simular evidencia humana. Si faltan sesiones, preparar mediciones A02 y avanzar con un recorrido gris E01 aislado.
2. Ejecutar `git status --short` y `python pruebas/correr-todo.py` en la raíz. Guardar resultados iniciales y repetir después. No rebajar aserciones. El total de referencia de 04.4 es 649 en 13 suites.
3. Tocar solo los módulos de la ficha. Las rutas game/ son destinos nuevos. Hoy inicio.html contiene A y SEL, demo.js contiene Arena, identidad.js expone Firma y Postal. No duplicar la simulación al extraerla.
4. Para cada cierre crear un resultado inmutable desde la simulación. Llamar a Postal.open solo por pulsación. Entregar stage entero, hero con id, nom y color de GRILLA, score, kills, combo con valor inicial 0, seconds redondeado hacia arriba, assist y win booleanos. Reservar 0 para práctica. Sustituir sel-bg por el fondo aprobado de cada etapa al integrarla. En derrota narrativa usar win falso. No activar enlaces a etapas vacías.
5. Probar teclado y tacto a 640 × 320, 844 × 390 y 1280 × 720. Abrir, alternar formatos tres veces, cancelar y volver. Bajo reducción de movimiento no crear reloj de guardia. Con audio apagado comprobar señales equivalentes. Revisar el PNG completo sin publicar. Registrar fallos, capturas, versión y entorno.
6. Evaluar cinco sesiones consentidas sin recopilar identificadores. Objetivo propuesto de cuatro personas que den el primer golpe en 15 s y distingan la carga del corredor antes del segundo intento. Registrar por separado el resultado de cada tarea, sin mezclar teclado y teléfono. Medir p95 del intervalo entre dibujos durante 60 s por dispositivo, informar también pausas y cuadros mayores de 50 ms.
7. Entregar un cambio reversible por tarea. Registrar id, archivos, prueba ejecutada, resultado observado y pendiente. Solo pasar de parcial a completa al satisfacer la aceptación. No presentar los conceptos de referencia como capturas jugables.
