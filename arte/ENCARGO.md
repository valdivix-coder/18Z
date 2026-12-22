# 18Z · Encargo de dibujos

> El orden general de trabajo y el permiso para cambiar código están en [ENCARGO-MAESTRO.md](ENCARGO-MAESTRO.md). Aquí queda la especificación de retratos, hojas y marcha.

Para el modelo que va a **dibujar**. Otro modelo programa el juego y va a medir, mirar e integrar lo que entregues. Con este documento y [personajes.json](personajes.json) te basta.

**18Z** es un juego de peleas arcade chileno para celular en horizontal, de Simón. Los luchadores son caricaturas de sátira, dibujadas con cariño, de personas públicas chilenas. Se juega en https://18-z.vercel.app

## 1. Qué hay que lograr

1. **Que cada personaje se parezca a la persona real.** Lo más urgente es la cara y el pelo de El Toño, y los rasgos y la ropa de Falsate.
2. **Que los que faltan puedan pelear.** Seis poses por personaje.
3. **Que todos caminen con naturalidad.** Seis cuadros de marcha por personaje.
4. **Que todo quede subido al repositorio**, en su carpeta, sin que Simón tenga que mover archivos.

| Orden | Carpeta (`id`) | Personaje | Persona | `retrato.png` | `hoja.png` | `caminar.png` |
|---|---|---|---|---|---|---|
| 1 | `eltono` | El Toño | José Antonio Kast | **Rehacer cara y pelo** | Sí | Sí |
| 2 | `falzate` | **Falsate**, con S | Juan Andrés Salfate | **Rehacer entero** | Sí | Sí |
| 3 | `elboris` | El Boris | Gabriel Boric | Misma cara, ropa nueva | Sí | Sí |
| 4 | `tatan` | Tatán | Sebastián Piñera | Ya está | Sí | Sí |
| 5 | `lamami` | La Mami | Michelle Bachelet | Ya está | Sí | Sí |
| 6 | `tiaevelyn` | La Tía Evelyn | Evelyn Matthei | Ya está | Sí | Sí |
| 7 | `lamon` | La Mon | Mon Laferte | No se toca | No | Sí |
| 8 | `pedrito` | Pedrito | Pedro Engel | No se toca | No | Sí |

El físico, la ropa y los enlaces de cada uno están en [personajes.json](personajes.json). El nombre real sirve solo para buscar fotos: no se escribe en ningún dibujo.

## 2. Dónde se sube

Todo va a la rama **`arte/hojas`**, que ya existe, con estos nombres exactos:

```text
arte/entregas/<id>/retrato.png    El Toño, Falsate y El Boris
arte/entregas/<id>/hoja.png       los seis primeros
arte/entregas/<id>/caminar.png    los ocho
arte/entregas/<id>/fuentes.md     quien lleve retrato nuevo
arte/entregas/<id>/referencias/   fotos de licencia libre, si las usas
arte/entregas/<id>/notas.md       opcional: dudas o qué no quedó bien
```

**Súbelo tú apenas termines cada archivo.** No esperes a tener todos ni le pidas a Simón que lo cargue. Usa el primer camino que tengas:

1. **Git:**

   ```bash
   git clone -b arte/hojas https://github.com/valdivix-coder/18Z.git && cd 18Z
   # guarda el dibujo en su carpeta
   git add arte/entregas/eltono && git commit -m "Arte: El Toño, retrato" && git push origin arte/hojas
   ```

2. **Conexión con GitHub** (conector o API de contenidos): crea o actualiza el archivo en la rama `arte/hojas`, en la misma ruta. El PNG va completo, sin recomprimir.
3. **Si no tienes permiso para escribir:** dilo de inmediato y entrega los PNG originales en el chat. Simón los arrastra a `https://github.com/valdivix-coder/18Z/upload/arte/hojas/arte/entregas/<id>`.

Al subir, GitHub revisa las medidas solo: el resultado queda en la [pestaña Actions](https://github.com/valdivix-coder/18Z/actions/workflows/arte.yml). Si sale en rojo, abre el detalle, corrige y vuelve a subir el mismo archivo.

No fusiones la rama ni toques nada fuera de `arte/entregas/`. Un cambio en `assets/`, `game/`, `demo.js`, `inicio.html`, `sw.js`, `pruebas/` o `plan/` puede romper partidas guardadas.

## 3. El parecido: primero se mira, después se dibuja

Antes de cada personaje busca **al menos tres fotos actuales** en medios chilenos, sitios oficiales o Wikimedia Commons: una de frente, una en tres cuartos y una de cuerpo entero. Comprueba la fecha de la foto, porque la prensa suele usar imágenes viejas.

1. Describe lo que ves: forma de la cara, frente y línea del pelo, color y corte, cejas, ojos, nariz, boca, arrugas, contextura.
2. Elige los tres o cuatro rasgos que hacen reconocible a esa persona y exagéralos un poco, como un buen caricaturista. No la embellezcas ni la ridiculices.
3. Compara tu dibujo con las fotos y con el retrato actual. Pregunta de control: *sin leer el nombre, ¿un chileno diría quién es?*

En los retratos que ya están aprobados (Tatán, La Mami y La Tía Evelyn) las fotos sirven para que la cara no se pierda en las poses. Si ves una mejora clara de parecido, propónla en `notas.md`.

**Fotos y derechos.** El repositorio es público. En `referencias/` van solo fotos de licencia libre, por ejemplo de Wikimedia Commons, con autor, licencia y enlace en `fuentes.md`. Las de prensa se citan con su enlace y no se suben. El dibujo se hace desde cero: no calques ni pegues una foto.

**Si no puedes ver fotos,** pídeselas a Simón para El Toño y Falsate. No los dibujes de memoria. Mientras tanto avanza con Tatán, La Mami y La Tía Evelyn, que ya tienen retrato.

## 4. Los tres que cambian

### El Toño

El dibujo actual (`referencias/retrato-eltono.png`) es un hombre rubio con cara de galán genérico. [Forbes Chile](https://forbes.cl/nuestra-revista/2026-04-01/como-sergio-arias-llego-a-disenar-a-la-medida-del-poder/) lo describe canoso y de ojos muy azules. Parte del [retrato oficial de 2026](https://emol.com/noticias/Nacional/2026/02/24/1192525/retrato-oficial-presidente-joseantonio-kast.html) y corrige **pelo, forma de la cara, nariz, ojos y sonrisa**. Terno azul un poco más claro que el marino. Conserva la corbata dorada. Sin banda presidencial ni escudos.

### Falsate

| Lo que dice la prensa | Fuente |
|---|---|
| «Su clásico gorrito» y la polera negra que suele usar | [La Cuarta](https://www.lacuarta.com/espectaculos/noticia/salfate-chaman-lleva-los-hilos-del-nuevo-asi-somos/491953/) |
| Jeans, gorro y polera estampada. Calvo y de baja estatura | [Revista Nos, 2011](https://revistanos.cl/juan-andres-salfate-la-ciencia-y-las-conspiraciones-son-dos-caras-de-un-mismo-juego/) |
| Poleras y casi nunca camisas, casi siempre negras, con motivos de cine y cultura japonesa | [La Polera, 2008](http://lapolera.blogspot.com/2008/01/poleras-de-viernes-salfate.html) |

Son textos, varios antiguos, y **nadie ha mirado todavía una foto suya de 2026 para este encargo**. Confirma barba y canas, lentes, tipo de gorro, contextura y ropa.

El sombrero de copa verde se va, salvo que las fotos lo muestren. El **verde lima #A8D746** sigue siendo su color, en el estampado y algún detalle. El estampado es propio: conserva el alienígena o crea otro, sin personajes ni marcas ajenas.

### El Boris

La cara está bien. Cambia la ropa para que no se confunda con Tatán: **sin chaqueta, camisa blanca arremangada hasta el codo**, sin corbata, pantalón oscuro. Las mangas arremangadas son [parte de su estilo](https://www.cnnchile.com/elecciones2021/perfil-boric-bloomberg-linea_20211112/) y dejan ver sus [tatuajes de la Patagonia](https://www.cbsnews.com/news/chile-president-elect-gabriel-boric-large-tattoos). Dibuja uno, simplificado, en el antebrazo, siempre en el mismo brazo.

## 5. `retrato.png`

1024 × 1536 px. Cuerpo entero en guardia, mirando a la derecha, de 1100 a 1290 px de alto, sobre magenta #FF00FF. Mismo acabado limpio que `referencias/retrato-lamami.png`. **Muéstraselo a Simón antes de hacer las hojas:** todo lo demás sale de aquí.

## 6. `hoja.png`: las seis poses de pelea

| | Columna 1 | Columna 2 | Columna 3 |
|---|---|---|---|
| **Fila 1** | 1 · Guardia: piernas abiertas, puños arriba | 2 · Paso largo | 3 · Rodilla arriba, a mitad de paso |
| **Fila 2** | 4 · Puñetazo recto, brazo estirado | 5 · Patada alta, pierna estirada | 6 · Poder: brazo estirado, palma abierta |

![Medidas](referencias/medidas.png)

**Medidas, también para `caminar.png`:**

- 1536 × 1024 px exactos, o 3072 × 2048. Seis celdas de 512 × 512.
- Fondo liso magenta puro **#FF00FF**. Sin degradado, sombra en el piso, líneas, textos ni números.
- Cada figura mide de 440 a 480 px de alto, y las seis casi lo mismo.
- Los pies pisan la misma línea en cada fila: cerca de y = 487 arriba y de y = 999 abajo.
- Al menos 14 px libres hasta los bordes de su celda. Nada cortado y nada que cruce a la vecina.
- Una sola pieza por celda: sin efectos, armas ni objetos sueltos.
- Nada magenta ni fucsia en el personaje, porque ese color se borra.

**Así se ve una terminada**, la de Pedrito, tal como está en el juego:

![Hoja de Pedrito](referencias/ejemplo-hoja-pedrito.png)

Para La Mami y La Tía Evelyn mira la postura con falda en [la hoja de La Mon](referencias/ejemplo-hoja-lamon.png), no sus botas ni tatuajes. Para El Boris y Tatán hay **maquetas**, su cabeza pegada sobre otro cuerpo: [El Boris](referencias/maqueta-elboris.png), todavía con la chaqueta que ahora se quita, y [Tatán](referencias/maqueta-tatan.png). Sirven para la composición. No las calques.

## 7. `caminar.png`: seis cuadros de marcha

![Guía para caminar](referencias/guia-caminar.png)

El juego ya camina mejor con cuadros intermedios que calcula solo, pero en ellos avanza siempre la misma pierna. Con esta hoja **alternan las dos y los brazos se mueven al revés**, que es lo que hace natural un paso.

- Verde es la pierna cercana y azul la lejana. Los colores son para leer: en la entrega van los pantalones o piernas de verdad.
- 1, 2 y 3 son un paso; 4, 5 y 6, el siguiente con la otra pierna. Después del 6 vuelve el 1.
- Caminata de pelea, decidida y con las manos listas. Sin correr ni mirar a la cámara.
- **La cabeza queda en el mismo lugar de cada celda.** Si se corre, en el juego tiembla.
- La zancada está más abierta en 1 y 4, y el cuerpo más alto en 3 y 6, apenas unos píxeles.
- Tela, pelo y bufanda acompañan con suavidad, sin cambiar de forma de golpe.
- Mismas medidas de la sección 6.

La mejor forma: parte de las poses 2 y 3 de la hoja ya terminada y dibuja las que faltan. No inventes al personaje de nuevo.

## 8. Cómo se dibuja

- **La misma persona en todo.** Cara, pelo, contextura y ropa no cambian entre retrato, hoja y caminar. Una pose linda con otra cara no sirve.
- **Acabado:** ilustración arcade de los 90 en alta resolución. Contorno oscuro grueso, sombras marcadas, colores planos con dos o tres tonos por zona. Sin acabado de foto, 3D ni acuarela.
- **Luz:** desde arriba a la izquierda, siempre.
- **Cuerpo:** cinco dedos por mano, codos y rodillas creíbles, peso apoyado en el piso.
- **Falda:** hasta la rodilla y con caída natural en la patada. Debajo, short oscuro.
- **Se lee chico:** en el celular cada figura mide cerca de 3 cm. Tiene que reconocerse por la silueta y la cara.

### Texto base para el generador

Imagen A: el retrato. Imagen B: `guia-poses.png` o `guia-caminar.png`. Imagen C: la hoja de Pedrito. Lo que va entre corchetes sale de `personajes.json`.

```text
Dibuja una hoja de poses de videojuego de peleas, 1536 x 1024 px, con el personaje de la imagen A.
Personaje: [físico]. Ropa: [vestuario].
Copia de A la cara, el pelo, la contextura y la ropa, idénticos en las 6 figuras.
Copia de B solo las posturas y su lugar. Copia de C solo el acabado del dibujo.
3 columnas x 2 filas, una figura de cuerpo entero por celda, todas mirando a la DERECHA.
[las seis poses de la sección 6, o los seis cuadros de la sección 7]
Las 6 figuras miden lo mismo, los pies de cada fila pisan la misma línea y ninguna se corta ni toca a otra.
Ilustración arcade de los 90 en alta resolución: contorno oscuro grueso, sombras marcadas, luz de arriba a la izquierda.
Fondo liso magenta puro #FF00FF. Sin sombra en el piso, textos, líneas, marcos, efectos ni armas. Sin magenta en el personaje.
```

Si al hacer las seis juntas la cara cambia, dibújalas de a una sobre el mismo retrato y arma la hoja tú. También puedes corregir con código la escala, la línea del piso, el lugar de la cabeza y el fondo.

## 9. Cómo se revisa

Con Python 3, Pillow, NumPy y SciPy, desde la raíz:

```bash
python3 herramientas/hoja.py retrato arte/entregas/eltono/retrato.png
python3 herramientas/hoja.py revisar arte/entregas/eltono/hoja.png
python3 herramientas/hoja.py caminar arte/entregas/eltono/caminar.png
python3 herramientas/hoja.py convertir eltono
```

`convertir` crea `vista.png`, con las poses al tamaño del juego junto a Pedrito, y `caminar.gif`, que lo muestra andando. **Míralos:** las medidas no saben si el dibujo se parece ni si camina bien.

**Terminado significa:**

- [ ] Las medidas dicen CUMPLE.
- [ ] Un chileno lo reconoce sin leer el nombre.
- [ ] Es la misma cara y la misma ropa en todos los cuadros.
- [ ] Manos, pies y articulaciones correctos al 200 %.
- [ ] En `vista.png` parece del mismo juego que Pedrito y no tiene borde rosado.
- [ ] En `caminar.gif` alternan las piernas, la cabeza no tiembla y el ciclo no pega un salto.
- [ ] Está subido en su carpeta de la rama `arte/hojas`.

## 10. Cómo avanzar

1. Parte por **El Toño**: retrato, visto bueno de Simón, hoja y caminar. Es el piloto.
2. Anota en `entregas/eltono/notas.md` qué funcionó con tu generador y úsalo en los demás.
3. Sigue de a un personaje, en el orden de la tabla. Termina y sube uno antes de empezar otro.
4. Al terminar cada uno, dile a Simón qué subiste y qué no te convence.

## 11. Lo que no va en este encargo

Las armas (bazuca de empanadas, parrilla, terremoto), la pose de presentación y los dos jefes del final quedan para otra ronda. No los dibujes todavía.
