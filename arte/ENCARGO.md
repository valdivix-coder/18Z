# 18Z · Encargo de dibujos de pelea

Este documento es para el modelo que va a **dibujar**. Otro modelo programa el juego y va a recibir, medir e integrar lo que entregues. No necesitas leer nada más del repositorio.

**18Z** es un juego de peleas arcade chileno para celular en horizontal, de Simón. Los personajes son caricaturas de sátira. El juego se prueba en https://18-z.vercel.app

## 1. Qué hace falta

Hay ocho luchadores en el juego. Pedrito y La Mon ya tienen su arte terminado y son la vara de calidad. Faltan estos seis, en este orden:

| # | Carpeta (`id`) | Personaje | Qué entregas |
|---|---|---|---|
| 1 | `elboris` | El Boris | `hoja.png` |
| 2 | `tatan` | Tatán | `hoja.png` |
| 3 | `lamami` | La Mami | `hoja.png` |
| 4 | `tiaevelyn` | La Tía Evelyn | `hoja.png` |
| 5 | `falzate` | **Falsate** (con S; la carpeta conserva la z) | `retrato.png`, `hoja.png` y `fuentes.md` |
| 6 | `eltono` | El Toño | `hoja.png`, para reemplazar la actual |

El Toño ya se puede jugar. Su hoja se rehace porque la cara de pelea no se parece a su retrato. Las otras cuatro primeras son las que hoy frenan el juego.

El físico y el vestuario de cada uno están en [personajes.json](personajes.json).

## 2. Qué es una hoja

Un solo PNG con el **mismo personaje en seis poses**, todas mirando a la derecha.

| | Columna 1 | Columna 2 | Columna 3 |
|---|---|---|---|
| **Fila 1** | 1 · Guardia: piernas abiertas, puños arriba | 2 · Paso largo a la derecha | 3 · Rodilla arriba, a mitad de paso |
| **Fila 2** | 4 · Puñetazo recto, brazo estirado | 5 · Patada alta, pierna estirada | 6 · Poder: brazo estirado, palma abierta |

![Medidas](referencias/medidas.png)

**Medidas, todas obligatorias:**

- 1536 × 1024 px exactos, o 3072 × 2048. Seis celdas de 512 × 512.
- Fondo liso magenta puro **#FF00FF**. Sin degradado, sombra en el piso, líneas, textos ni números.
- Cada figura mide de 440 a 480 px de alto, y las seis casi lo mismo.
- Los pies pisan la misma línea en cada fila: cerca de y = 487 arriba y de y = 999 abajo.
- Al menos 14 px libres hasta los bordes de su celda. Nada cortado y nada que cruce a la celda vecina. La patada es la que más se acerca al borde.
- Una sola pieza por celda: sin efectos, armas, humo ni objetos sueltos.
- Nada magenta ni fucsia en el personaje, porque ese color se borra.

## 3. Ejemplos

**Así se ve una hoja terminada.** Es la de Pedrito, tal como está en el juego:

![Hoja de Pedrito](referencias/ejemplo-hoja-pedrito.png)

**Así se ve con falda.** La de La Mon sirve para La Mami y La Tía Evelyn. Copia la postura, no los tatuajes, el pelo ni las botas:

![Hoja de La Mon](referencias/ejemplo-hoja-lamon.png)

**Más o menos esto es lo que espero de El Boris:**

![Maqueta de El Boris](referencias/maqueta-elboris.png)

Es una **maqueta**: su cabeza pegada sobre otro cuerpo. Sirve para entender composición, escala y ropa. No la calques: la cabeza está repetida, el cuello no calza y el cuerpo no es el suyo. Hay otra de Tatán en `referencias/maqueta-tatan.png`.

## 4. Cómo se dibuja

**El parecido es lo primero.** La cara, el pelo, la contextura y la ropa salen de `referencias/retrato-<id>.png` y no cambian de una pose a otra. Si una pose sale linda y la cara no es la misma, no sirve.

- **Acabado:** ilustración arcade de los 90 en alta resolución, como la hoja de Pedrito. Contorno oscuro grueso, sombras marcadas, colores planos con dos o tres tonos por zona. Sin acabado de foto, 3D ni acuarela.
- **Luz:** desde arriba a la izquierda en las seis.
- **Cuerpo:** cinco dedos por mano, codos y rodillas creíbles, peso apoyado en el piso. La cabeza conserva el tamaño del retrato en proporción al cuerpo.
- **Expresión:** de pelea y con la personalidad del retrato. Puede apretar los dientes al golpear, pero no puede parecer otra persona.
- **Falda:** hasta la rodilla y con caída natural en la patada. Debajo, short oscuro. Nada de ropa interior a la vista.
- **Se lee chico:** en el celular cada figura mide cerca de 3 cm. Tiene que reconocerse por la silueta y la cara a ese tamaño.

### Texto base para el generador

Adjunta como imagen A el retrato, como imagen B `guia-poses.png` y como imagen C la hoja de Pedrito. Reemplaza lo que va entre corchetes con los datos de `personajes.json`.

```text
Dibuja una hoja de poses de videojuego de peleas, 1536 x 1024 px, con el personaje de la imagen A.
Personaje: [físico]. Ropa: [vestuario].
Copia de A la cara, el pelo, la contextura y la ropa, idénticos en las 6 figuras.
Copia de B solo las posturas y su lugar. Copia de C solo el acabado del dibujo.
3 columnas x 2 filas, una figura de cuerpo entero por celda, todas mirando a la DERECHA:
1 guardia con puños arriba | 2 paso largo | 3 rodilla arriba a mitad de paso
4 puñetazo recto con el brazo estirado | 5 patada alta con la pierna estirada | 6 brazo estirado con la palma abierta
Las 6 figuras miden lo mismo, los pies de cada fila pisan la misma línea y ninguna se corta ni toca a otra.
Ilustración arcade de los 90 en alta resolución: contorno oscuro grueso, sombras marcadas, luz de arriba a la izquierda.
Fondo liso magenta puro #FF00FF. Sin sombra en el piso, textos, líneas, marcos, efectos ni armas. Sin magenta en el personaje.
```

Si el generador no mantiene la cara al hacer las seis juntas, dibuja las poses de a una sobre el mismo retrato y arma la hoja tú. Está permitido y suele salir mejor. También puedes corregir con código la escala, la línea del piso y el fondo.

## 5. Falsate se rehace

Es la caricatura de **Juan Andrés Salfate**, comunicador chileno. El dibujo actual (`referencias/retrato-falzate.png`) no se parece lo suficiente: Simón pidió corregir el físico y el vestuario según cómo se ve **en 2026**.

**Lo que ya se averiguó, leyendo prensa:**

| Dato | Fuente |
|---|---|
| Usa poleras y casi nunca camisas, casi siempre negras, con motivos de cine, series y cultura japonesa | [La Polera, 2008](http://lapolera.blogspot.com/2008/01/poleras-de-viernes-salfate.html) |
| Jeans, gorro y polera estampada. Lo describen calvo y de baja estatura | [Revista Nos, 2011](https://revistanos.cl/juan-andres-salfate-la-ciencia-y-las-conspiraciones-son-dos-caras-de-un-mismo-juego/) |
| Prefiere la polera porque es la prenda más simple y liviana | [Emol, 2014](https://www.emol.com/noticias/Tendencias/2014/02/26/740011/Juan-Andres-Salfate-Se-que-estoy-un-poco-loco.html) |
| «Su clásico gorrito» y polera negra | [La Cuarta, sobre «Así Somos»](https://www.lacuarta.com/espectaculos/noticia/salfate-chaman-lleva-los-hilos-del-nuevo-asi-somos/491953/) |
| Contó que bajó 30 kilos | [La Cuarta](https://www.lacuarta.com/espectacular/noticia/andres-salfate-revela-como-bajo-30-kilos-comiendo-mas/154180/) |

Son textos leídos a través del buscador, y varios son antiguos. **Nadie ha mirado todavía una foto suya de 2026 para este encargo.** Esa parte es tuya.

**Antes de dibujar:**

1. Busca al menos tres fotos o cuadros de video de 2026. Buenos puntos de partida: [BioBioChile, 2 dic 2026](https://www.biobiochile.cl/noticias/espectaculos-y-tv/tv/2026/12/02/juan-andres-salfate-deja-mega-tras-3-anos-no-renovaron-contrato.shtml), [El Filtrador, dic 2026](https://elfiltrador.com/juan-andres-salfate-sale-mega/) y [Radio Corazón, jul 2026](https://www.corazon.cl/2026/07/tarotista-lanzo-alarmante-anuncio-en-pleno-programa-y-dias-despues-ocurrio-un-inesperado-giro-salfate-en-shock/). Comprueba la fecha de la foto: la prensa suele usar imágenes viejas.
2. Anota en `entregas/falzate/fuentes.md` cada enlace, su fecha y lo que se ve: forma de la cara, pelo, barba y cuánta cana, lentes, tipo de gorro, contextura y ropa. Separa lo que viste de lo que supusiste.
3. Si no puedes ver fotos, **detente en este personaje** y pídeselas a Simón. Sigue con El Toño. No lo dibujes de memoria.

**Decisiones de diseño:**

- El sombrero de copa verde se va, salvo que las fotos muestren que lo usa. En su lugar, el gorro que de verdad lleva.
- Base: polera negra, jeans oscuros y zapatillas. El **verde lima #A8D746** sigue siendo su color, en el estampado y algún detalle.
- El estampado es propio: conserva el alienígena actual o crea otro. Sin personajes, logos ni marcas ajenas.
- Es una caricatura con cariño, dibujada desde cero. No calques, recortes ni pegues una foto, y no subas fotos al repositorio: solo los enlaces.

**Entrega dos imágenes:** primero `retrato.png`, de 1024 × 1536 px, en guardia, de cuerpo entero, fondo magenta y la figura de 1100 a 1290 px de alto. Tiene el acabado limpio de los otros retratos. Después haz `hoja.png` a partir de ese retrato.

## 6. Dónde se deja y cómo se revisa

```text
arte/entregas/<id>/hoja.png        todos
arte/entregas/falzate/retrato.png  solo Falsate
arte/entregas/falzate/fuentes.md   solo Falsate
arte/entregas/<id>/notas.md        opcional: dudas o algo que no quedó bien
```

Con Python 3, Pillow, NumPy y SciPy, desde la raíz del repositorio:

```bash
python3 herramientas/hoja.py revisar arte/entregas/elboris/hoja.png
python3 herramientas/hoja.py convertir elboris
python3 herramientas/hoja.py retrato arte/entregas/falzate/retrato.png
```

`revisar` dice CUMPLE o enumera lo que falla. `convertir` quita el fondo y crea `vista.png`, con las seis poses al tamaño del juego junto a Pedrito. **Abre esa imagen y mírala:** las medidas no saben si el dibujo se parece.

Si no puedes ejecutar código, revisa a mano la lista de la sección 2 y entrega igual, avisando que no lo mediste.

### Terminado significa

- [ ] `revisar` dice CUMPLE.
- [ ] Junto al retrato, la cara es la misma persona en las seis poses.
- [ ] La ropa no cambia: mismos colores, botones, collar, lentes o corbata.
- [ ] Manos, pies y articulaciones correctos al 200 %.
- [ ] En `vista.png` se reconoce al personaje en la fila de tamaño real y no se ve borde rosado.
- [ ] Al lado de Pedrito parece del mismo juego.

## 7. Cómo avanzar

1. Haz **El Boris completo** y muéstraselo a Simón. Es el piloto: tiene la ropa más simple.
2. Corrige lo que él te diga y anota en `entregas/elboris/notas.md` qué ajuste del texto funcionó. Úsalo en los demás.
3. Sigue con uno a la vez, en el orden de la tabla. Termina uno antes de empezar el siguiente.
4. En Falsate, muestra el retrato antes de hacer la hoja.

**Si tienes acceso a git:** trabaja en la rama `arte/hojas`, con un commit por personaje, y no la fusiones. Sube los PNG y lo que genera `convertir`.
**Si no lo tienes:** entrega los PNG originales en el chat, con nombre `elboris-hoja.png`, `falzate-retrato.png` y así. Nada de capturas de pantalla ni JPG.

**No toques** `assets/`, `game/`, `demo.js`, `inicio.html`, `sw.js`, `pruebas/` ni `plan/`. Un cambio ahí puede romper partidas guardadas. La integración, los poderes, las armas y el final del juego los hace el otro modelo.

## 8. Lo que no va en este encargo

Los dos jefes del final, El Emperador y La Vieja Lucía, hoy usan un zombi recoloreado. Funcionan y no frenan nada. Si Simón quiere arte propio para ellos, va en otro encargo.
