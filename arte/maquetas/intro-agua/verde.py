#!/usr/bin/env python3
"""UN SOLO VERDE (B162). Pasa el líquido de los charcos y de las alcantarillas a los cinco tonos de la palabra ZOMBIES del título. Lo pidió Simón: es la misma agua.

    python3 arte/maquetas/intro-agua/verde.py              # assets/v17-01.webp y assets/alcantarilla-01.webp
    python3 arte/maquetas/intro-agua/verde.py --ver x.png  # antes y después, sin tocar nada

Solo cambia el color, nunca la forma: cada pixel conserva su luz. La piel y la ropa quedan igual: el líquido se reconoce por ser mucho más vivo que ellas y por venir en manchas."""
import os, sys
import numpy as np
from PIL import Image
from scipy import ndimage
RAIZ = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + "/../../..")
V = np.array([[8, 40, 4], [16, 115, 0], [51, 175, 9], [115, 216, 17], [160, 237, 25], [211, 253, 75], [244, 255, 214]], float)      # de la sombra al brillo
L = V @ [.3, .59, .11]


def liquido(a, vivo):
    r, g, b = (a[..., i].astype(float) for i in range(3)); mx, mn = a[..., :3].max(2).astype(float), a[..., :3].min(2).astype(float); s = (mx - mn) / np.maximum(mx, 1)
    tono = np.where(g >= r, 120 - 60 * (r - b) / np.maximum(mx - mn, 1), 60 * (g - b) / np.maximum(mx - mn, 1)); verde = (tono > 52) & (tono < 118) & (a[..., 3] > 8) & (mx > 40)
    nucleo = verde & (s > vivo) & (mx > 95)
    lab, n = ndimage.label(ndimage.binary_closing(nucleo, iterations=1)); grandes = np.isin(lab, 1 + np.flatnonzero(ndimage.sum(nucleo, lab, range(1, n + 1)) >= 14))
    return verde & (s > .45) & ndimage.binary_dilation(grandes, iterations=2)


def pinta(a, m):
    o = a.copy(); l = a[m][:, :3] @ [.3, .59, .11]
    for i in range(3): o[..., i][m] = np.interp(l, L, V[:, i]).round()
    return o


if __name__ == "__main__":
    par = []
    for f, vivo in (("v17-01", .7), ("alcantarilla-01", .8)):
        p = f"{RAIZ}/assets/{f}.webp"; a = np.array(Image.open(p).convert("RGBA")); m = liquido(a, vivo); o = pinta(a, m); par += [a, o]; print(f, f"{m.mean():.1%} del dibujo")
        if "--ver" not in sys.argv: Image.fromarray(o).save(p, quality=92, method=6, exact=False)
    if "--ver" in sys.argv:
        W = max(q.shape[1] for q in par); H = sum(q.shape[0] for q in par); S = Image.new("RGB", (W, H), "#4a3f5e"); y = 0
        for q in par: im = Image.fromarray(q); S.paste(im, (0, y), im); y += q.shape[0]
        S.save(sys.argv[-1])
