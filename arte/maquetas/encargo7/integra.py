#!/usr/bin/env python3
"""Del encargo nº 7 al juego: reduce, recorta y escribe los recortes de lo que entregó el ilustrador.

    python3 arte/maquetas/encargo7/integra.py poderes      # fase 1 (B153): las poses de cinco poderes, las madejas, los fajos y las cartas

Lee `arte/entregas/`, escribe `assets/` y las tablas entre marcas de `game/`. No dibuja nada: si el ilustrador corrige una hoja, se cambia el PNG, se corre
de nuevo y sube el número del nombre, porque los teléfonos guardan el arte por nombre. Las herramientas son las del encargo nº 5."""
import json, os, sys
import numpy as np
from PIL import Image
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(AQUI, "../encargo5"))
from integra import A, E, RAIZ, abre, escribe, guarda, hoja, reduce_, tabla
POSES = ["pedrito", "tatan", "tiaevelyn", "eltono", "falzate"]


def recorte(im, k, dens, ancla=(.5, .5)):
    """Un objeto suelto: reducido, recortado a su tinta y medido desde su centro, en unidades del juego."""
    r = reduce_(im, k); x0, y0, x1, y1 = r.getchannel("A").point(lambda v: 255 if v > 6 else 0).getbbox(); c = r.crop((x0, y0, x1, y1)); return c, round((x0 - r.width * ancla[0]) / dens, 1), round((y0 - r.height * ancla[1]) / dens, 1)


def junta(piezas, ancho):
    """Estantes, de mayor a menor. `piezas`: (serie, imagen, x0, y0). Devuelve la hoja y sus tablas, en el orden en que llegaron."""
    x = y = alto = 0; sitio = {}
    for i in sorted(range(len(piezas)), key=lambda i: -piezas[i][1].height):
        r = piezas[i][1]
        if x and x + r.width > ancho: x, y, alto = 0, y + alto + 2, 0
        sitio[i] = (x, y); x += r.width + 2; alto = max(alto, r.height)
    H = Image.new("RGBA", (max(sitio[i][0] + p[1].width for i, p in enumerate(piezas)), y + alto)); T = {}
    for i, (s, r, dx, dy) in enumerate(piezas): H.paste(r, sitio[i]); T.setdefault(s, []).append([*sitio[i], r.width, r.height, dx, dy])
    return H, T


def tinte(im, tono, sat=1., luz=1.):
    """La madeja vino solo en violeta; sus hermanas llevan los colores que el mismo ilustrador les puso en `poder-efecto`. Cambia el tono, no el tejido."""
    a = np.asarray(im).copy(); h = np.asarray(Image.fromarray(a[..., :3]).convert("HSV")).astype(np.float32); h[..., 0] = tono; h[..., 1] = (h[..., 1] * sat).clip(0, 255); h[..., 2] = (h[..., 2] * luz).clip(0, 255)
    a[..., :3] = np.asarray(Image.fromarray(h.astype(np.uint8), "HSV").convert("RGB")); return Image.fromarray(a, "RGBA")


def poderes():
    P = {}
    for q in POSES:      # el cuerpo entero, con lo que lleva en las manos. 440 px del original son los 177 de un luchador
        H, P[q] = hoja(abre(q + "/poder.png"), (4, 2), (768, 640), (384, 600), 440 / 177, 2.17, range(8), 1700); guarda(H, "pose-" + q + "-01")
    c = abre("pedrito/cartas.png"); H, C = junta([("carta", *recorte(c.crop((i % 4 * 512, i // 4 * 512, i % 4 * 512 + 512, i // 4 * 512 + 512)), 140 / 512, 140 / 46)) for i in range(8)], 620); P["carta"] = C["carta"]; guarda(H, "cartas-01")
    escribe("game/laminas.js", "poses", "const P=" + "{" + ",".join(k + ":" + tabla(v) for k, v in P.items()) + "};")

    # Lo que vuela: 2,9 px por unidad. Cada madeja mide 35 unidades y cada fajo 42, como los que reemplazan, así que nada llega más lejos que antes.
    D = 2.9; L = []; m = abre("tiaevelyn/madeja.png"); celda = lambda im, i, w=512, h=512, n=4: im.crop((i % n * w, i // n * h, i % n * w + w, i // n * h + h))
    for s, t in (("madeja0", None), ("madeja1", (236, .92, 1.12)), ("madeja2", (146, .78, 1.2))):
        for i in range(8): q = celda(m, i); L.append((s, *recorte(tinte(q, *t) if t else q, 35.2 * D / 484, D)))
    e = abre("tiaevelyn/poder-efecto.png"); u = celda(e, 7, 1024, 640)      # las tres hebras, enteras, de su último cuadro; los ovillos van aparte
    for i, (y0, y1, x1) in enumerate(((453, 492, 475), (405, 442, 506), (514, 554, 475))):
        h = u.crop((210, y0, x1, y1)); r, dx, dy = recorte(h, .4 * D, D, (0, .5)); L.append((f"hebra{i}", r, dx, dy))
    n = abre("tiaevelyn/enredo.png")
    for i in range(3): L.append(("enredo", *recorte(celda(n, i, n=3), .5, 256 / 120.4)))      # la celda mide 0,68 del alto de un zombie de 177
    f = abre("tatan/fajo.png")
    for s, l in (("fajo0", (0, 2)), ("fajo1", (1, 3)), ("billete0", (5, 7)), ("billete1", (6,))):
        for i in l: L.append((s, *recorte(celda(f, i), (42 if s < "c" and s[0] == "f" else 32) * D / 430, D)))
    g = celda(abre("tatan/poder-efecto.png"), 2, 1024, 640); x, y = 261, 216; g = g.crop((x - 68, y - 68, x + 68, y + 68)); g.paste((0, 0, 0, 0), (0, 129, 71, 136)); L.append(("estrella", *recorte(g, .4 * D * 1.15, D)))      # el estallido corregido en la 4C
    B = Image.open(os.path.join(AQUI, "../poderes/poderes-01.webp")).convert("RGBA")      # el árbol de El Boris no cambia: es de Claude (arte/maquetas/poderes/objetos.py)
    for s, l in json.load(open(os.path.join(AQUI, "../poderes/poderes-01.json"))).items():
        if s in ("bonsai", "pedazo", "arbol"): L += [(s, B.crop((q[0], q[1], q[0] + q[2], q[1] + q[3])), q[4], q[5]) for q in l]
    H, T = junta(L, 1320); guarda(H, "poderes-02"); escribe("game/poderes.js", "objetos", "const T={" + ",".join(k + ":" + tabla(v) for k, v in T.items()) + "};")
    if "ver" in sys.argv: W = Image.new("RGBA", H.size, "#5a5470"); W.alpha_composite(H); W.convert("RGB").save(sys.argv[-1])


if __name__ == "__main__":
    if sys.argv[1:2] == ["poderes"]: poderes()
    else: print(__doc__)
