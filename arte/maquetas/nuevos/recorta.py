#!/usr/bin/env python3
"""Los cuatro poderes nuevos (B146): saca lo que lanza cada uno de su lámina APROBADA y lo deja listo para probarlo.

    python3 arte/maquetas/nuevos/recorta.py muestra salida.png     mira los recortes sobre un fondo de prueba
    python3 arte/maquetas/nuevos/recorta.py juego                  escribe assets/nuevos-01.webp, las caras y la tabla de game/nuevos.js

No dibuja nada: es el arte de `arte/entregas/<id>/propuesta.png`. PROVISIONAL: cuando lleguen `objeto` y `poder-efecto` del encargo nº 7, los reemplazan.
Cada recorte es [x, y, ancho, alto, x0, y0]: dónde está en la hoja y dónde cae respecto de su centro, en unidades del juego."""
import os, re, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage
RAIZ = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + "/../../.."); DENS = 2.2
lamina = lambda i, caja: np.asarray(Image.open(f"{RAIZ}/arte/entregas/{i}/propuesta.png").convert("RGB").crop(caja)).astype(np.int16)


def silueta(a, semillas=(), tope=None, umbral=62, muro=None):
    """Lo que queda dentro de la línea de tinta: el fondo entra desde los bordes y se detiene en el negro."""
    pasa = a.max(-1) > umbral; h, w = pasa.shape
    if muro is not None: pasa &= ~muro
    lab, _ = ndimage.label(pasa); borde = set(lab[0]) | set(lab[-1]) | set(lab[:, 0]) | set(lab[:, -1]) | {lab[y, x] for x, y in semillas}; borde.discard(0)
    m = ~np.isin(lab, list(borde))
    if tope is not None: q = Image.new("L", (w, h)); ImageDraw.Draw(q).polygon(tope, fill=1); m &= np.asarray(q) > 0
    m = ndimage.binary_opening(m, iterations=2); l, n = ndimage.label(m); m = l == 1 + np.argmax(ndimage.sum(m, l, range(1, n + 1))); m = ndimage.binary_erosion(ndimage.binary_fill_holes(m), iterations=1)
    return np.asarray(Image.fromarray(m.astype(np.uint8) * 255).filter(ImageFilter.GaussianBlur(1.1)))


def arma(a, alfa): return Image.fromarray(np.dstack([a, alfa]).clip(0, 255).astype(np.uint8), "RGBA")


def burbuja():
    a = lamina("soajane", (2116, 1181, 2969, 1884)); h, w = a.shape[:2]; yy, xx = np.mgrid[:h, :w]; R, G, B = a[..., 0], a[..., 1], a[..., 2]; cx, cy, r = 415, 331, 320
    d = np.hypot(xx - cx, yy - cy); agua = (B > R + 45) & (G > R + 10); piel = ndimage.binary_opening(~agua & (d < r - 42), iterations=2); l, n = ndimage.label(piel); piel = l == 1 + np.argmax(ndimage.sum(piel, l, range(1, n + 1))); piel = ndimage.binary_fill_holes(piel)
    brillo = np.clip((a.min(-1) - 120) / 90, 0, 1); alfa = np.where(piel, 255, 105 + 150 * brillo); alfa = np.maximum(alfa, np.clip((d - (r - 34)) / 14, 0, 1) * 235); alfa = alfa * np.clip(r - d, 0, 1)
    return arma(a, alfa), arma(a, np.asarray(Image.fromarray(ndimage.binary_dilation(piel, iterations=2).astype(np.uint8) * 255).filter(ImageFilter.GaussianBlur(1.1))))


def panal():      # el humo del dibujo cruza la tinta: por arriba el borde va marcado a mano
    a = lamina("papito", (2184, 1181, 2935, 1843)); R, G, B = a[..., 0], a[..., 1], a[..., 2]; humo = ndimage.binary_dilation((G > B + 60) & (G > R), iterations=3)
    return arma(a, silueta(a, muro=humo, tope=[(8, 170), (31, 160), (92, 148), (161, 143), (225, 122), (283, 100), (368, 86), (460, 70), (536, 54), (605, 44), (636, 62), (660, 120), (690, 140), (740, 250), (740, 360), (640, 590), (400, 662), (170, 662), (0, 480)]))


def pluma():      # la barba tiene cortes en la tinta: aquí manda el color, y la línea negra se recupera alrededor
    a = lamina("abuela", (2082, 1181, 3037, 1836)); R, G, B = a[..., 0], a[..., 1], a[..., 2]; m = (R > B + 12) & (R > 80); l, n = ndimage.label(ndimage.binary_closing(m, iterations=2)); m = l == 1 + np.argmax(ndimage.sum(m, l, range(1, n + 1)))
    m |= ndimage.binary_dilation(m, iterations=6) & (a.max(-1) < 70); return arma(a, np.asarray(Image.fromarray(ndimage.binary_fill_holes(m).astype(np.uint8) * 255).filter(ImageFilter.GaussianBlur(1.1))))
def gallina(): a = lamina("fiera", (2218, 1181, 2901, 1815)); return arma(a, silueta(a))
def volando():
    a = lamina("fiera", (2304, 177, 2867, 655)); return arma(a, silueta(a, semillas=((500, 330), (440, 420)), tope=[(80, 0), (563, 0), (563, 300), (527, 360), (497, 418), (440, 400), (300, 380), (120, 330), (80, 260)]))


def achica(im, ancho):
    """`ancho`: lo que mide en el juego, en unidades. Con el alfa premultiplicado: sin eso los bordes se tiñen de azul."""
    im = im.crop(im.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox()); w = round(ancho * DENS); h = round(im.height * w / im.width); a = np.asarray(im).astype(np.float32); a[..., :3] *= a[..., 3:] / 255
    b = np.stack([np.asarray(Image.fromarray(a[..., i]).resize((w, h), Image.LANCZOS)) for i in range(4)], -1).clip(0, 255); b[..., :3] = np.where(b[..., 3:] > .5, b[..., :3] * 255 / np.maximum(b[..., 3:], .5), 0)
    return Image.fromarray(b.clip(0, 255).round().astype(np.uint8), "RGBA")


def piezas():
    b, g = burbuja(); return {"burbuja": achica(b, 74), "guagua": achica(g, 46), "panal": achica(panal(), 52), "pluma": achica(pluma(), 60), "gallina": achica(gallina(), 58), "volando": achica(volando(), 84)}


# La cara para el marcador mientras no llega `cara`: el busto de la lámina, con su fondo. Mismo tamaño que las demás (329 x 200).
CARAS = {"soajane": (870, 184, 2010, 1100), "papito": (900, 184, 2010, 1100), "abuela": (880, 190, 2010, 1130), "fiera": (900, 184, 2010, 1130)}
def cara(i):
    m = Image.open(f"{RAIZ}/arte/entregas/{i}/propuesta.png").convert("RGB").crop(CARAS[i]); H = Image.new("RGB", (round(m.height * 1.645), m.height), m.getpixel((m.width - 6, 6))); H.paste(m, ((H.width - m.width) // 2, 0)); return H.resize((329, 200), Image.LANCZOS)


def juego():
    P = piezas(); x = 0; alto = max(m.height for m in P.values()); H = Image.new("RGBA", (sum(m.width + 2 for m in P.values()), alto)); T = {}
    for n, m in P.items(): H.paste(m, (x, 0)); T[n] = [x, 0, m.width, m.height, round(-m.width / 2 / DENS, 1), round(-m.height / 2 / DENS, 1)]; x += m.width + 2
    H.save(f"{RAIZ}/assets/nuevos-01.webp", quality=90, method=6, alpha_quality=95); print("nuevos-01", H.size, os.path.getsize(f"{RAIZ}/assets/nuevos-01.webp") // 1024, "KB")
    for i in ("abuela", "fiera"): cara(i).save(f"{RAIZ}/assets/nuevo-{i}.webp", quality=84, method=6)
    p = f"{RAIZ}/game/nuevos.js"; s = open(p, encoding="utf-8").read(); s, n = re.subn(r"/\*piezas\*/.*?/\*fin\*/", lambda m: "/*piezas*/const T={" + ",".join(f"{k}:{v}".replace(" ", "") for k, v in T.items()) + "};/*fin*/", s, flags=re.S); assert n == 1; open(p, "w", encoding="utf-8").write(s)


if __name__ == "__main__":
    if sys.argv[1:2] == ["juego"]: juego()
    else:
        b, g = burbuja(); L = [b, g, panal(), pluma(), gallina(), volando()] + [cara(i).convert("RGBA") for i in CARAS]; H = Image.new("RGB", (2000, 1500), "#6b4a5a")
        for i, m in enumerate(L): m.thumbnail((490, 490)); H.paste(m, (i % 4 * 500, i // 4 * 500), m)
        H.save(sys.argv[2])
