#!/usr/bin/env python3
"""`noticias.py <carpeta>`: las piezas de los tres insertos de la Alameda (0812, 2015 y 2103), al tamaño del ilustrador. El antebrazo que ofrece el café va aparte del cuerpo, y el
vaso aparte del antebrazo: así el brazo se mueve y el vaso sigue derecho. La camisa que quedaba detrás del vaso se completa con su propio dibujo."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from marioneta import recorta, parcha, corrida
from piezas import atlas, caja, abre
def arma(S):
    os.makedirs(S, exist_ok=True); l = []; g = abre("noticias/0812-gente.png")
    def suelta(n, im): b = caja(im); l.append((n, im.crop(b), (b[0], b[1], b[2] - b[0], b[3] - b[1])))
    VAPOR = [(1790, 330), (1905, 330), (1905, 474), (1790, 474)]; VASO = [(1792, 476), (1892, 470), (1902, 520), (1960, 540), (1990, 590), (1938, 611), (1902, 592), (1879, 577), (1872, 597), (1816, 597), (1788, 566)]
    MANGA = [(1896, 604), (1925, 560), (1985, 572), (2010, 590), (2068, 556), (2084, 590), (2076, 650), (2040, 706), (1985, 700), (1930, 684), (1900, 660)]
    ESPALDA = [(1786, 456), (1812, 481), (1837, 511), (1859, 545), (1877, 580), (1890, 616)]
    c = recorta(g, VAPOR, False); zombie = parcha(g, [(1782, 465), (1905, 465), (1905, 540), (1905, 616), (1800, 612), (1778, 540)], corrida(0, -118))
    zombie = recorta(zombie, [(1470, 200), (1790, 200), (1790, 440)] + ESPALDA + [(1899, 640), (1899, 700), (1960, 830), (1960, 1100), (1560, 1100), (1590, 900), (1540, 600), (1470, 440)])
    ImageDraw.Draw(zombie).line(ESPALDA[1:], fill=(22, 14, 16, 255), width=9, joint="curve"); suelta("zombie", zombie)
    # al sacar el vaso, el borde de la espalda se cierra con la misma curva del dibujo
    suelta("vaso", recorta(c, VASO)); suelta("manga", recorta(c, MANGA)); suelta("fila", recorta(c, [(900, 200), (1470, 200), (1530, 440), (1545, 620), (1600, 900), (1570, 1100), (900, 1100)]))
    suelta("ella", recorta(recorta(c, [(1960, 300), (2400, 300), (2400, 1100), (1960, 1100)]), [(1900, 540), (2010, 560), (2058, 560), (2066, 600), (2062, 660), (2030, 720), (1900, 720)], False))
    q = abre("noticias/2015-gente.png")
    for n, a, b in (("periodista", 950, 1300), ("tripode", 1300, 1886), ("chico", 1886, 2121), ("camara", 2121, 2800)):
        suelta(n, q.crop((a, 0, b, 1350)) if 0 else recorta(q, [(a, 0), (b, 0), (b, 1350), (a, 1350)]))
    suelta("mano", abre("noticias/2103-mano.png")); o, T = atlas(l, 3400); o.save(S + "/noticias.png", compress_level=1); json.dump(T, open(S + "/noticias.json", "w"))
    for n in ("0812", "2015", "2103"): Image.open(os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + f"/../../entregas/noticias/{n}-fondo.png")).convert("RGB").save(f"{S}/n{n}.png", compress_level=1)
if __name__ == "__main__": arma(sys.argv[1])
