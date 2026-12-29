# 18Z · 4K · La Mami se hace cargo

[Hoja 124](lamami/gestos.png) · [Antes y después en B153](FASE-4K-LAMAMI.webp) · [20 comentarios](lamami/comentarios.json) · [Retrato base](../../assets/f-lamami.webp) · [Traspaso](TRASPASO-CLAUDE-7.md)

Propuesta para revisión de Simón. Una sola hoja nueva. El archivo de comentarios aporta texto editorial. Preservar la cara aprobada en selección, marcador y combate, la ropa, la nota y el poder Respiro. El retrato de conversación baja la guardia y deja los puños fuera del recorte.

## Personalidad y dirección

La Mami se fija en detalles cotidianos. Ve al hombre verde, agradece el café, se ofrece a atenderlo y le pide una silla a la vecina. Escucha y reparte la pega. En la fonda pregunta si almorzaron los que están en la parrilla. En una emergencia cambia de ritmo y da una indicación concreta. El micrófono se puede reponer, la periodista tiene que salir de ahí.

La ironía le sale cuando conoce el problema demasiado bien. Levanta una ceja por las nueve horas de sesión y enseguida se acuerda de sus propias reuniones. Se ríe a mandíbula abierta de la segunda empaná y de sus mensajes sin contestar. Evitar la caricatura de alguien que reta a todos o trata de niños a los demás. Una persona enferma nunca es el remate del chiste.

En BCD, mantener el silencio que permite reconocer las tres notas. Evitar adelantar el destino. Si solo leyó el semanario, pregunta por la evidencia. Si vio la transmisión, reconoce a la señora y pregunta por su atención. El titular no confirma el origen de la infección.

## Fuentes de dirección

Son observaciones sobre intervenciones públicas de Michelle Bachelet. Los parlamentos de La Mami son ficción original de 18Z. No atribuirle las frases ni trasladar nombres o fotos al juego.

- [La Tercera · conversación en un seminario](https://www.latercera.com/politica/noticia/complicidad-bromas-y-criticas-a-kast-el-nuevo-encuentro-de-boric-y-bachelet-a-dias-de-su-cara-a-cara-con-la-oposicion/). Se fija en que su interlocutor está resfriado cuando va a sacarse la chaqueta. Buscar un detalle visible en la escena.
- [La Tercera · encuentro con alcaldes](https://www.latercera.com/politica/noticia/bachelet-pide-a-alcaldes-progresistas-mayor-cercania-con-las-personas-para-recuperar-la-confianza-de-la-ciudadania/). Vincula la escucha con decisiones concretas. Gesto 1 y reacción de la fila.
- [T13 · apertura de un centro comunitario](https://www.t13.cl/noticia/politica/municipalidad-santiago-inaugura-centro-comunitario-presidenta-michelle-bachelet-4-11-2026). La mirada médica y el trabajo poco visible de cuidar a otros. Pregunta de las 13:05.
- [The Clinic · conversación en la UDP](https://www.theclinic.cl/2026/09/03/michelle-bachelet-aborda-su-candidatura-para-liderar-la-onu-se-que-no-voy-a-ser-secretaria-general/). Responde entre risas a una pregunta difícil sobre sí misma. Base del humor en Congreso y quiosco.
- [FMDOS · una partida de cartas](https://www.fmdos.cl/actualidad/michelle-bachelet-se-hizo-viral-jugando-uno-y-gabriel-boric-reacciono/) y [T13 · encuentro de octubre](https://www.t13.cl/noticia/politica/bachelet-asegura-no-estamos-candidatos-boric-defiende-su-rol-contribuir-apoyar-15-10-2026). Referencias visuales para distinguir la risa de la mirada concentrada detrás de los lentes.

## Montaje futuro de 03-G

PNG RGB de 2048 × 512. Cuatro celdas de 512 × 512 desde y = 0. El índice del JSON parte en uno. Mostrar una reacción fija por comentario.

| Celda · origen x | Gesto | Noticias | BCD | Quiosco |
|---|---|---|---|---|
| 1 · 0 | Escucha atenta | turno, fonderos, anuncio | ajuste | mercurio, segunda, planb, zelm, insolito con tele |
| 2 · 512 | Carcajada | — | — | cuarta, yahora |
| 3 · 1024 | Ceja levantada | congreso | repite | tercera, siglo, insolito sin tele |
| 4 · 1536 | Alerta | plaza, estudio, cadena | uno | — |

1. Tras aprobación, añadir 124 una vez a la fase 3 del [plan de integración](../../plan/INTEGRACION-7.md). Resolver solo si la selección real es `lamami`. No cambiar la voz de otros, el narrador sin selección, los titulares, el chat, los botones, el audio, los tiempos ni las pistas.
2. Separar las celdas, reducir a 192 × 192 y conservar las primeras 163 filas de cada una. Exportar WebP sRGB a calidad 90. Los cuatro derivados de prueba en `vista-lamami` suman 38 468 bytes. Conservar en `.h-ctx.fija img` los 86 × 73 de diseño, ajuste cover y posición 50 % 0 %. No enviar el PNG completo al teléfono.
3. Resolver por escena e id antes de construir la página en `game/historia.js`. En `insolito` usar además el valor de `vioTele` al abrir el extra. Solo `uno` activa ese antecedente. Mantener la condición del juego y la intervención de Falsate. Pasar a `comenta` la frase y el retrato de la misma fila.
4. Si falta una de las 20 filas, corregir el conjunto antes de integrar. En ejecución, ante un fallo del dibujo conservar la frase y volver a la cara base. Si falta texto, conservar la pista original. Ignorar cargas tardías al salir. Para revertir desactivar el conjunto de La Mami.
5. Comprobar historia, rótulos, salto, cambio de luchador, regreso al quiosco con y sin tele, imagen fallida y lectura accesible. Revisar en teléfono la ceja y el borde de los lentes. La ceja pierde detalle a 640 px, por lo que la inclinación de cabeza y la boca también deben comunicar la intención.

## Comprobado en esta propuesta

En B153 local se sustituyeron imagen y frase solo en memoria. Veinte intervenciones a 844 × 390 y a 640 × 360, esta última con movimiento reducido. Las 40 caben sin invadir los botones ni mover el retrato. Se capturaron 24 pares de vistas y se seleccionaron ejemplos para la lámina. El lado izquierdo usa el mismo retrato base en todas las intervenciones. Quedan pendientes la integración y la prueba física. Sin cambios de código ni publicación.
