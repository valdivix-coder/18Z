# 18Z · Traspaso para quien retome el trabajo

**Actualización R14 · B86.** R14 cerrada: «Romper cajas, bolsas y televisores de BCD». `game/stages.js` (Alameda) trae `DECO` con M01 (caja, 405/390, 2 contactos, $100), M02 (bolsas, 1090/451, 1 contacto, marraqueta +10), M03–M05 (televisores 1280/1350/1420, 2 contactos, $500 c/u) y B01 (botiquín 7130/389, corazón +15). Los ID K01, S01, P01 y P02 quedan reservados para R15/R16 y NO existen. Hooks opcionales de la vía (`?.`): `golpeObjeto`, `recoger`, `vuelto`, `vueltoCompleto`, `fotografiar(r,completo)`; `demo.js` los llama desde `combat()` (mismo `p.struck`, marca `deco` = un objeto por ataque, solo el primero intacto/agrietado hacia el golpe), `recogeBotin()` en `tick()` y la línea «VUELTO RESCATADO · $1.600» solo con todo cobrado. Estado en `route.deco={e,c,b}`; el control lleva `safe.deco={v:1,e,c,b}` que **solo** escribe `checkpoint(true)` (sector despejado): perder vida, pausar o asistencia no guardan parciales, y recargar/perder vida restaura la fotografía (también los pesos). `limpiarDeco` descarta TODO el bloque ante duplicados, ID ajenos, posiciones fuera del tramo o y fuera del corredor, y la partida base sigue. El dinero se deriva de los ID cobrados (sin contador). `A.acordeon()` suena al romper la última tele. Suite `pruebas/test-decorado.py` (49 comprobaciones; 15 mutaciones caen). **NO hecho:** arte final (todo procedural), prueba a 640×360 sin color por humano, movimiento reducido solo fija el ruido (sin revisión visual humana), ni A11 en teléfono. Trampa: `test-fonda` lee del fuente lo que el motor usa SIN `?.` como contrato obligatorio; todo hook nuevo va con `?.`. Siguiente: R15 (armas de ocasión).
**Actualización R13 · B85.** R13 cerrada: «La transmisión del 17». En campaña nueva de Alameda (sin marca `18z.parte.v1.<héroe>`) suena un relato de cuatro frases de 3 s cada una (17 SEP 2027 · SANTIAGO) como subtítulo (`#parte`) mientras se camina desde el primer cuadro; solo avanza sin enemigos, sin bloqueo ni escalera, y si el combate lo corta se retoma desde el comienzo de la frase. En el kiosco sin terminar se salta a la última frase (motivo re–la–fa sintético, `A.motivo3`). Omitir (botón o tecla O, que consume el evento) lo marca «visto» por personaje; la práctica no lo cuenta. En pausa, «Leer el parte» muestra fecha, frases, **locución PROVISIONAL (sin voz grabada, aprobación pendiente)** y el índice de portadas vistas. La música baja 5 dB (×0,562) bajo la radio. El Kioskito avisa en dos mitades (260 pasos, sin inmovilizar). Muro con siete portadas ficticias («Edición ficticia de 18Z») y letrero BCD dibujados en `game/stages.js`; al pasar el muro sin combatir se amplía UN titular (la primera sin ver). Pistas sin audio hacia Baquedano. Suite `pruebas/test-transmision.py` (52 comprobaciones; 13 mutaciones caen). **NO hecho:** locución real, arte final (todo procedural), prueba en teléfono (A11), evaluación auditiva. Trampa: el muro (x 1800) está en el 2.º sector; con `safe.index=0` la compuerta (x 610) bloquea antes. Siguiente ficha: R14 (`python3 herramientas/relevo.py`).
**Actualización R12 · B84.** R12 cerrada: el esquema **Gestos** existe como opción en la pausa (junto a «Botones», que sigue siendo el predeterminado). A la izquierda el movimiento libre de R11 (`crearPulgar`); a la derecha `crearClasificador` (en `demo.js`): toque→puño, barrido horizontal→patada hacia el barrido (`caraGesto` evita que el movimiento invierta el ataque), arriba→salto, abajo→levantarse/esquiva/toma/cambia/agarra con la etiqueta fijada al apoyar y **revalidada** al confirmar, mantener (paso 16)→carga con `held` contado desde el apoyo, poder a los 72, equipo (terremoto continuo, parrilla y bazuca un lanzamiento, separación de 12 pasos). Cada intención usa `press`/`release` con la fuente `gesto`, así que comparte enfriamientos y sonido con teclado y botones. La preferencia (`18z.esquema`) se guarda solo tras una elección explícita; si falla, vale la sesión. Suite `pruebas/test-clasificador.py` (141 comprobaciones; 25 mutaciones caen). **Pendiente, escrito en la guía y NO hecho:** la prueba cruzada con 8 personas y A11 (condicionan *promover* el esquema, no su disponibilidad), el cambio de pistas en cada vía de `game/` (en `demo.js` se reemplazan por texto), y la lámina de instrucciones solo aparece con Gestos activo. Trampas: los `pointermove` se entregan alineados con un cuadro (esperar ~50 ms tras un `touchMove` CDP con el bucle cancelado); un `evaluate` que termina en una función la invoca (acabar el `probe` en `;0`). Siguiente ficha: la que diga `python3 herramientas/relevo.py` (R13 en adelante, `plan/HISTORIA.md`).

**Actualización R11 · B83.** R11 cerrada. Siguiente ficha R12. Base sincronizada 96e0d77, R06–R10 cerradas. La fábrica interna crearPulgar usa coordenadas CSS, zonas por mano, ancla libre e histéresis 8/5. Satura en 36 px y desplaza el origen al superar 44. Sus dueños son independientes y se cancelan al salir o reiniciar. El arnés la obtiene por inyección y conecta sus vectores al motor para comprobar 30/60/120 Hz. No hay un interruptor incompleto en producción. R12 debe conectar los eventos de la superficie y la limpieza global al controlador, añadir el clasificador de acción y los indicadores visuales según GESTOS.md. Conservar botones, teclado, velocidades y el comportamiento de las comidas.

La suite test-pulgar.py añade 117 comprobaciones. Cuatro mutaciones de umbrales, saturación, mano y liberación fallaron como se esperaba usando sustitución en memoria, sin modificar el producto. El corredor completo aprobó las 26 suites. La evidencia de cierre está en FICHAS.md. También se sincronizó la prueba N3 con una barrera explícita de descarga en lugar de un retraso fijo, que podía vencer antes de comprobar Enter. No interpretar los párrafos históricos siguientes como estado actual de publicación.


**Corte histórico de R10:** compilación B82 en `main` (`8d6dc31`) más el cierre de **R10** (compilación B82, sin cambios de producto), que se publica con este archivo. Tablero: **42 de 56** tareas. Las fichas R no suman al porcentaje. Siguiente ficha disponible: **R11** (`python3 herramientas/relevo.py`).

Este archivo no manda sobre nada: el código, las pruebas y `plan/FICHAS.md` mandan. Dice **qué se hizo, por qué y dónde están las trampas**. Para empezar: `AGENTS.md`, luego `python3 herramientas/relevo.py`.

## Cómo se trabaja aquí (lo que el siguiente modelo tiene que repetir)

1. `git status -sb`, `git fetch origin main`, `python3 herramientas/relevo.py`. Una ficha por ciclo.
2. **La prueba va primero.** Escribir el caso, verlo fallar con el código anterior, cambiar lo mínimo, verlo pasar. Guardar el resultado de antes (en este corte se guardó fuera del repo; cítalo en el informe).
3. **Mutaciones.** Cada comprobación nueva se prueba rompiendo a propósito el arreglo y viendo que la suite cae. Las que no caen se cubren con un caso directo o se documentan como equivalentes (ver «Trampas»).
4. `python3 herramientas/sellar.py` (sube la versión y escribe el sello) **solo con el producto ya terminado**. No sellar ni editar `demo.js`, `inicio.html`, `sw.js` ni `game/` mientras corre un script de mutación: restaurar una copia vieja deja la versión desalineada (pasó dos veces).
5. `cd pruebas && Z18_CHROME=<ruta> python3 correr-todo.py` sin filtro. El Chromium de este entorno: `/opt/pw-browsers/chromium-1243/chrome-linux64/chrome`.
6. Fichas **R**: se cierran con una línea final `Evidencia \`pruebas/test-X.py\` <texto exacto presente en ese archivo>` dentro de su ficha en `plan/FICHAS.md`. Fichas **puntuables** (C, D, E): `0`→`1` y nombre de la suite en `PLAN` de `herramientas/avance.py`, y esa suite debe figurar en la línea de suites de la ficha.
7. `python3 herramientas/relevo.py --verificar` y `git diff --check`. Si cambiaste el tablero, regenerar `avance.png` con `python3 herramientas/avance.py`.
8. Publicar solo con autorización del usuario. En esta sesión el usuario autorizó fusionar en `main` al cumplir el indicador de éxito (regresión completa en verde y relevo coherente). Vercel despliega `main` solo: https://18-z.vercel.app (consultar con las herramientas de Vercel, `curl` está bloqueado por el proxy).

## Qué se hizo, en orden

**Etapa E (Gran Fonda Gran) — tablero 39→42**
- **R05 (B74)** entrada a la Fonda: `game/fonda.js`, receptor real de la carga de D07, parada explícita en la grieta sin victoria ni bono.
- **E01 (B75)** banda de cueca y parejas al compás del reloj musical (6/8, 1,5 s por compás, bucle de 24 s, motivo re-la-fa-mi). `demo.js` pasa `route.tema` desde el reloj del audio o, sin audio, desde pasos fijos.
- **E02 (B76)** mesas rompibles (36 de daño por mesa, intacta→dañada→rota, solo decorado). Estado en `safe.mesas`.
- **E03 (B78)** salida especial del Toño: aviso «Final alternativo» en el selector, `Fonda.duelo(id)` evalúa el ID exacto antes de crear ningún jefe, viñeta de tres frases que se puede omitir, sin bono ni victoria, postal de intento, un registro `safe.desenlace`.
- Pendiente de la etapa: **E04** relevo del Emperador al 50 %, **E05** «al omitir el diálogo solo Lucía ataca», **E06** victoria y final oscuro con registros separados. Hoy los luchadores distintos del Toño se detienen en la grieta como «prueba» (sin jefe).

**Plan B78 de estabilidad (R06–R10), todo en `main` salvo R10 que se publica con este archivo**
- **R06 (B79)** soltar siempre: reserva del dueño del contacto *después* de confirmar la captura, finales también en el documento, ratón sin botón, cuenta de dedos en `touchend`, acciones con varias fuentes (tecla y dedo), `clearInput` borra el pedido de equipo. Pruebas I1–I5 en `pruebas/test-inicio.py`.
- **R07 (B80)** una acción por gesto: VOLVER, iniciar y Alameda confirman al soltar dentro del mismo botón y a ≤12 px (`alConfirmar` en `inicio.html`), clic fantasma tragado, Enter inerte durante la carga. N1–N4 en `pruebas/test-gestos.py`.
- **R08 (B81)** carga con plazo (3 s aviso, 12 s salida visible, solo cuenta el tiempo visible), fallos de dibujo/simulación/contexto con panel en el DOM, traspaso dueño de su generación, **recibo de traspaso** (`Recibo` en `demo.js`, clave `18z.recibo.v1.<héroe>`) y «RETOMAR RESULTADO». V1–V5 en `pruebas/test-transiciones.py`.
- **R09 (B82)** service worker coherente: solo se sirve un documento utilizable *de esta compilación*, lectura acotada a su paquete, instalación validada, **sin `skipWaiting`** (la versión nueva espera a que se cierren los clientes de la anterior). S1–S4 en `pruebas/test-sw.py`. `pruebas/chk-icono.py` cambió a propósito su exigencia.
- **R10** control permanente: `pruebas/test-estabilidad.py` (100 secuencias de dedos, 30 navegaciones y 20 interrupciones por mano, semilla fija) y `pruebas/chk-matriz.py` (la matriz I/N/V/S no se puede perder; frontera con el teléfono). Validación física separada en `plan/A11-HARDWARE.md`.

## Decisiones que no hay que deshacer

- **El arnés no certifica teléfonos.** Los toques son sintéticos. Todo lo físico está *pendiente* (ver abajo) y no debe presentarse como hecho.
- **Sin `skipWaiting` en `sw.js`** y con `clients.claim()` solo en la primera instalación. Quien lo devuelva rompe S4.
- **El recibo de traspaso persiste antes de liberar el control** de Alameda, Línea 2 o Ramadas; si no se puede escribir, el control previo se conserva. Se retira solo cuando el destino guardó su `cierre` en la misma escritura.
- **Un campo del contrato de escenario usado sin `?.` se vuelve obligatorio** (`test-metro.py` y `test-ramadas.py` lo leen del fuente de `demo.js`). Los opcionales (`gam`, `pasajero`, `recogidas`, `consumir`, `golpeMesa`, `fotografiar`, `duelo`, `alterno`) se usan siempre con `via.x?.()`.
- **Cambiar un valor numérico de un umbral o premio no se decide aquí**: lo fijan `plan/GESTOS.md` y `plan/HISTORIA.md`.

## Trampas medidas

- **`probe`**: las suites reemplazan `  return {open,prepare` en `demo.js` para inyectar `window.probe=f=>eval(f)`. No cambies esa línea.
- **Playwright**: un `evaluate` cuyo valor es una función la *invoca*; envuélvelo en `()=>{...}`. Un `evaluate` entre dos pasos deja correr el bucle real: para medir en frío cancela el `requestAnimationFrame` y avanza con `tick()` en la misma llamada.
- **CDP multitáctil**: `Input.dispatchTouchEvent` con `touchEnd` y lista vacía termina *todos* los contactos; con puntos termina *esos*. Un `touchEnd` sin toque previo lanza error.
- **Caché del navegador**: una petición de red que repite una URL ya pedida puede salir de la caché HTTP y no pasar por `page.route`; los tests de red usan nombres nuevos (`demora-a`) o `cache:'no-store'`.
- **`sellar.py` sube la versión cada vez que cambia el armazón**: si restauras un `sw.js` guardado antes de sellar, vuelve el número viejo.
- **Mutaciones equivalentes documentadas** (no son defectos de prueba): reclamar páginas siempre en `sw.js` (la versión nueva solo se activa sin clientes viejos), el doble arranque del tema al entrar (la época de `A.scene` cancela el primero), la captura del puntero en botones táctiles, la guarda de Enter frente a la de `#retry` (se cubren entre sí).

## Pendiente, con dueño

**Necesita aparato o recurso externo (no se puede cerrar desde un navegador de escritorio)**
- **A11** (`plan/A11-HARDWARE.md`): cuatro modalidades en `PENDIENTE` (iPhone Safari e instalado, Android medio Chrome e instalado). Protocolo y registro ahí; copia fechada de `plan/mediciones.csv`.
- A06–A10, C01, C02, D01, D02, D06: mediciones en teléfono y arte (Mami, Boris, Tatán, Evelyn; armas en siete cuerpos).
- La comparación de memoria «20 cambios de personaje frente a 20 repeticiones» de R08 no se midió.

**Escrito en la guía pero NO implementado**
- El **diagnóstico local de 128 marcas** del protocolo común de `plan/ESTABILIDAD.md` (tiempo relativo, causa, dueño lógico, etc.). Solo existe el panel de medición de la etapa A (`MEDIDA` en `inicio.html`).
- El aviso **SEGUIR** al volver de segundo plano con contacto previo: `pagehide` solo pausa o limpia. La reanudación sigue siendo por el botón de la pausa.
- Las **fichas posteriores**: R11 y R12 (movimiento libre y gestos, `plan/GESTOS.md`), R13 a R17 (continuidad de la Alameda, `plan/HISTORIA.md`) y E04–E06. Lee solo la sección que cite la ficha.

## Estado de publicación al escribir esto

- `main` remoto: `8d6dc31` (R09, B82), desplegado y `READY` en producción.
- R10 y este archivo: se publican juntos; si no aparecen en `git log origin/main`, siguen solo locales.
