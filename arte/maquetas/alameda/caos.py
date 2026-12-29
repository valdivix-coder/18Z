#!/usr/bin/env python3
"""El caos provisional de la Alameda (B141): una micro destrozada y dos autos quemados, recortados del arte propio que ya estaba en assets/ruta05.webp.
`python3 arte/maquetas/alameda/caos.py` escribe assets/caos-01.webp. Fuera del juego desde la B157. Lo reemplazaron las piezas `alameda/caos-…` del encargo nº 7.
El fuego y el humo no van aquí: los dibuja y los mueve game/calle.js."""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
A = Image.open(os.path.join(R, 'assets/ruta05.webp')).convert('RGB')


def recorta(caja, contorno, k=3):
    """`contorno`, en pixeles del original. Se recorta al triple y se baja: el borde queda parejo y sin halo del cielo."""
    x0, y0, x1, y1 = caja; m = Image.new('L', ((x1 - x0) * k, (y1 - y0) * k)); ImageDraw.Draw(m).polygon([((x - x0) * k, (y - y0) * k) for x, y in contorno], fill=255)
    im = A.crop(caja).convert('RGBA'); im.putalpha(m.resize(im.size, Image.LANCZOS)); return im


def agranda(im, f):
    """Del tamaño del original al de la calle: se agranda suave y se afila, para que no se note otra mano al lado de los edificios."""
    g = im.resize((round(im.width * f), round(im.height * f)), Image.LANCZOS); a = g.getchannel('A'); g = g.convert('RGB').filter(ImageFilter.UnsharpMask(2, 130, 2)).convert('RGBA'); g.putalpha(a.point(lambda v: 0 if v < 90 else min(255, round((v - 90) * 1.9)))); return g


def contorno(im, n=2):
    a = im.getchannel('A'); b = Image.new('L', (im.width + 2 * n, im.height + 2 * n)); b.paste(a, (n, n)); b = b.filter(ImageFilter.MaxFilter(2 * n + 1)); s = Image.new('RGBA', b.size, (20, 13, 28, 0)); s.putalpha(b); s.alpha_composite(im, (n, n)); return s


def micro(n=3):
    """En el original se ve solo la punta delantera. El largo que falta se arma con SUS ventanas, y se va quemando hacia atrás: ahí el juego le pone el fuego."""
    f = recorta((0, 258, 194, 388), [(0, 264), (30, 262), (76, 264), (80, 270), (108, 267), (170, 268), (182, 276), (187, 294), (192, 340), (191, 376), (184, 381), (120, 382), (60, 384), (56, 388), (34, 388), (28, 379), (0, 377)])
    m = 27; techo, vidrio, bajo = f.crop((2, 0, 25, 37)).resize((m, 37), Image.LANCZOS), f.crop((6, 36, 6 + m, 83)), f.crop((0, 82, 21, 130)).resize((m, 48), Image.LANCZOS)
    W = Image.new('RGBA', (194 + m * n, 136))
    for i in range(n):
        x, y = m * (n - 1 - i), round(1.4 * (i + 1)); q = techo if i % 2 else techo.transpose(Image.FLIP_LEFT_RIGHT); b = bajo if i % 2 else bajo.transpose(Image.FLIP_LEFT_RIGHT)
        W.paste(b, (x, 82 + y), b); W.paste(vidrio, (x, 36 + y), vidrio); W.paste(q, (x, y), q)
    W.paste(f, (m * n, 0), f)
    a = np.asarray(W).astype(float); k = np.clip((np.arange(W.width) + 6) / (m * n + 40), 0, 1)[None, :, None] ** .8; a[..., :3] = a[..., :3] * (.2 + .8 * k) + np.array([30, 16, 26]) * (1 - k) * .8
    return Image.fromarray(a.clip(0, 255).astype('uint8'), 'RGBA')

def quema(im):
    """Más contraste y más oscuro: en el original estaban lejos y con neblina."""
    a = np.asarray(im).astype(float); c = a[..., :3]; fuego = np.clip((c[..., :1] - c[..., 2:] - 70) / 60, 0, 1)
    f = (c - 128) * 1.25 + 96; a[..., :3] = f * (1 - fuego) + np.minimum(255, c * 1.12) * fuego; return Image.fromarray(a.clip(0, 255).astype('uint8'), 'RGBA')


def humo(n=96):
    """Una bocanada de humo, blanda: va en la hoja porque copiar de un lienzo a otro en cada cuadro le cuesta caro a Safari."""
    y, x = np.mgrid[0:n, 0:n].astype(float); a = np.zeros((n, n))
    for i in range(7):
        d = np.hypot(x - n / 2 - np.cos(i * .9) * 15, y - n / 2 - np.sin(i * .9) * 15); a = 1 - (1 - a) * (1 - .4 * np.clip(1 - d / 30, 0, 1) ** .8)
    H = np.zeros((n, n, 4)); H[..., :3] = [26, 15, 34]; H[..., 3] = a * 255; return Image.fromarray(H.astype('uint8'), 'RGBA')


P = [('micro', contorno(agranda(micro(), 1.5))), ('auto', contorno(quema(agranda(recorta((0, 742, 130, 792), [(1, 768), (14, 764), (24, 751), (34, 747), (82, 747), (98, 763), (118, 768), (127, 774), (127, 786), (112, 790), (20, 790), (3, 786)]), 1.75)))),
     ('quemado', contorno(quema(agranda(recorta((626, 750, 736, 792), [(628, 771), (642, 768), (654, 758), (666, 754), (700, 755), (716, 765), (731, 769), (734, 782), (722, 788), (640, 789), (629, 784)]), 1.9)))), ('humo', humo())]
w = sum(i.width for _, i in P) + 4 * (len(P) - 1); h = max(i.height for _, i in P); H = Image.new('RGBA', (w, h)); x = 0; D = {}
for n, i in P: H.paste(i, (x, 0)); D[n] = [x, 0, i.width, i.height]; x += i.width + 4
H.save(os.path.join(R, 'assets/caos-01.webp'), quality=88, method=6); print(D, H.size, os.path.getsize(os.path.join(R, 'assets/caos-01.webp')))
