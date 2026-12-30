# 18Z · Receta para sumar un luchador (B159)

Con La Soa Jané como ejemplo. Los trece archivos de cada uno están en `arte/entregas/<id>/`.

1. **Sus frases.** `arte/maquetas/encargo7/voces/<id>.json`: veinte páginas, `[cara, frase]`, hasta 86 letras. Caras: 1 tranquilo, 2 risa, 3 incrédulo, 4 susto.
2. **El objeto de su poder.** Una función en `OBJETOS` y su línea en `NUEVOS` (`arte/maquetas/encargo7/integra.py`), y una tabla entre marcas en `game/nuevos.js`. `HOJAS` dice qué hoja usa.
3. **`python3 arte/maquetas/encargo7/integra.py luchador <id>`** revisa y convierte la hoja y la marcha, y deja retrato, cara, nota, gestos, piezas, poses y objeto. Imprime la línea de `atlas` y el ancho del retrato.
4. **Los puntos del cuerpo**, mirando la pose del puño con una cuadrícula: `MARCAS` y `CINTURA` en `herramientas/cuerpo.py`, `MANOS` y `APOYO` en `game/cuerpos.js`. Correr `python3 herramientas/cuerpo.py --ver x.png` y mirar. Si las manos vinieron corridas dentro de su celda (la caja del primer puño debe dar 12, 14, 50, 48), `CALCE` en el mismo archivo las lleva al pivote del elenco.
5. **`demo.js`:** `atlas`, `offsets`, `PASOS`, `LAMINA`, `PUNO`, `CASCO` y la voz. `offsets`: puño y poder dejan el pie de atrás donde lo tiene la guardia, `(ancho − ancho de la guardia) / 2 × 0,507`; rodilla y patada dejan el pie de apoyo en cero.
6. **`identidad.js`**, los puños como fracción del retrato. **`game/laminas.js`**, su densidad y los pasos de sus poses.
7. **`inicio.html`:** la línea en `PERSONAJES`, y sacarlo de `PROXIMOS`. La selección se acomoda sola.
8. **Mirarlo:** caminar, puño, patada, poder con tres zombies, las seis armas quieto, golpeando y caminando. Si en la estocada con bate se abre un hueco en la cintura, `HUNDE` en `game/cuerpos.js` (el cinturón de cada postura, en `piezas-<id>`, más unos 12 px).
9. **Sumarlo a `NUEVOS` en `pruebas/test-luchadores.py`**, que revisa todo lo anterior.

## Lo que dejó La Abuela (B162)

- **Con capa:** `MARCAS` acepta `capa` (por dónde cae detrás del brazo) y `lado` (hasta dónde llega el tronco cuando la capa asoma al otro lado). Los puntos son `(x, y)`.
- **Si lleva algo a la altura de la cara** en la guardia, la cabeza se mide más arriba (`mide`, en `demo.js`).
- **Un dibujo de marcha reservado para la esquiva** va en `CORRE` (`demo.js`): al caminar lo reemplaza el último cuadro.
- **Si las manos no quedan al hombro con el bate,** se corre el hombro de atrás en `MARCAS`, no `APOYO`.

## Lo que dejó La Fiera (B163)

- **Un poder que vuelve** (la gallina) manda sobre las poses: mientras anda fuera no se pasa de la que grita ánimo, y las dos últimas esperan a que aterrice (`posePoder`, en `demo.js`).
- **Lo que acompaña es solo dibujo:** `Nuevos.sigue` y `Nuevos.acompana`. No pega, no recibe y los zombies no lo ven. `test-luchadores` compara la pelea con y sin ella, paso a paso.
- **Pelo largo detrás del brazo:** `calca` en `MARCAS` copia un trozo sano del dibujo sobre lo que tapaba el brazo.
- **Si la hoja de poder pasa de 230 KB,** `pose` en `NUEVOS` (`integra.py`) baja su calidad. Mirar antes y después, ampliada.
- Ya no existe el cuerpo prestado (`GENTE`, `nuevos-01`): los cuatro tienen el suyo.
