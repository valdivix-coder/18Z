#!/usr/bin/env python3
"""Taller del Parque O'Higgins: lo que falta para que las Ramadas se vean como la Alameda.
Los volúmenes salen de `../refuerzos/pintor.py`; aquí van las hojas de eucalipto, la luz de noche y las piezas.
Unidades del juego: un luchador mide 177; aquí las figuras del fondo van a cuatro quintos. y hacia ARRIBA, el suelo en 0."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../refuerzos'))
from pintor import *
from PIL import ImageDraw, ImageFont, ImageFilter
RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../..'))
ESC = 1.6                       # px por unidad: el doble de lo que se ve en la mayoría de los teléfonos no hace falta en un fondo

rampa('tronco', ['#24130f', '#472820', '#734734', '#a06d4a', '#cc9a68'], .05)
rampa('tabla', ['#2c1712', '#573020', '#8a5531', '#b67d48', '#dcaa6c'], .06)
rampa('tablavieja', ['#261a1c', '#46343a', '#6d5552', '#957a6c', '#bba08a'], .04)
rampa('tablaroja', ['#360810', '#6a1019', '#a01c24', '#cb3530', '#ec6a4c'], .1)
rampa('tablaazul', ['#0b1238', '#162560', '#24418f', '#3f68ba', '#739ada'], .1)
rampa('tablablanca', ['#564a5a', '#8b7e86', '#c1b5b0', '#e8ddcd', '#fff6e2'], .05)
rampa('quincha', ['#1e1013', '#38201c', '#593627', '#7d5235', '#a4764a'])
rampa('barril', ['#2a130b', '#552a14', '#894a21', '#b96f33', '#e29d55'], .18, 20)
rampa('fierro', ['#0a090e', '#1b1822', '#322d3b', '#514a5c', '#8a8296'], .5, 20)
rampa('olla', ['#23232c', '#4a4a57', '#7b7c8a', '#b0b2bd', '#eceef2'], .9, 18)
rampa('verde', ['#06231a', '#0d4430', '#1c6c49', '#3f9b68', '#93d79c'], .95, 26)
rampa('tinto', ['#1f040d', '#430a1a', '#6d1326', '#992335', '#cc5054'], .8, 24)
rampa('masa', ['#6d3711', '#a05b1f', '#d08d3a', '#efb95f', '#ffe39c'], .25, 14)
rampa('carne', ['#2c0d09', '#571b10', '#87321a', '#b5532a', '#df8347'], .6, 16)
rampa('concreto', ['#2f2a3a', '#544d5d', '#7d7480', '#a79c9f', '#d0c5bd'])
rampa('ladrillo', ['#2f1218', '#5a2325', '#87392f', '#b05a40', '#d6845c'])
rampa('ampolleta', ['#ffc95a', '#ffdf8a', '#fff0b8', '#fffbe6', '#ffffff'], 1., 4)
rampa('brasa', ['#7a1206', '#c5300a', '#f56a12', '#ffa92e', '#ffe27a'])
rampa('hoja', ['#0d1f22', '#1b3a34', '#33593f', '#5f7f4b', '#a5ad62'])
rampa('pelo2', ['#0b080d', '#1b1218', '#34222a', '#533843', '#7d5a63'], .2, 14)
rampa('pielv', ['#5a2a1c', '#8c4b2d', '#c07a4c', '#e2a26f', '#f8cb9c'], .1)
rampa('camisa', ['#4b4a5e', '#7b7b90', '#b4b3c0', '#e0dde0', '#ffffff'], .05)
rampa('mantel', ['#5a0a16', '#8e1522', '#c22b30', '#e6533f', '#ff8a62'])

SIN = lambda P, r=0: [setattr(q, 'rel', r) or q for q in P]


def tablas(nom, ancho=9., eje=0, veta=1, colores=None):
    """Material de tablas: junta oscura, veta y, si se pide, cada tabla de un color distinto."""
    def m(p):
        x = p[:, eje]; i = np.floor(x / ancho); f = x / ancho - i; o = 1 - eje
        t = np.ones(len(p), F) * (1 + .1 * np.sin(i * 12.9898 + 4.1))
        q = p.copy(); q[:, o] *= .12; t *= 1 + .1 * veta * ruido(q, .8, 1)
        t[(f < .07) | (f > .95)] = .38
        cl = (np.abs(f - .5) < .06) & (np.abs((p[:, o] % 24) - 4) < .55); t[cl] = .4
        if colores is None: return nom, t.astype(F)
        return np.array(colores)[(i.astype(int)) % len(colores)], t.astype(F)
    return m


def capa(P, x0, y0, x1, y1, esc=None, **k):
    return pinta(P, x0, y0, x1, y1, esc=esc or ESC, **k)


def lienzo(x0, y0, x1, y1, esc=None):
    e = esc or ESC; return Image.new('RGBA', (int(round((x1 - x0) * e)), int(round((y1 - y0) * e))), (0, 0, 0, 0))


class Marco:
    """El rectángulo de una pieza: pasa de unidades a pixeles."""
    def __init__(s, x0, y0, x1, y1, esc=None): s.r = (x0, y0, x1, y1); s.e = esc or ESC; s.im = lienzo(x0, y0, x1, y1, s.e)
    def vol(s, P, **k): im = capa(P, *s.r, esc=s.e, **k); s.im.alpha_composite(im.crop((0, 0, *s.im.size))); return s
    def px(s, x, y): return ((x - s.r[0]) * s.e, (s.r[3] - y) * s.e)

    def dibujo(s, f, ss=3):
        """`f(d,p,k)`: dibuja con PIL a `ss` veces el tamaño. p(x,y) da el punto; k, los px por unidad."""
        W, H = s.im.size; g = Image.new('RGBA', (W * ss, H * ss), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
        f(d, lambda x, y: ((x - s.r[0]) * s.e * ss, (s.r[3] - y) * s.e * ss), s.e * ss)
        a = np.asarray(g, F); al = a[..., 3:] / 255; pre = np.concatenate([a[..., :3] * al, al * 255], 2)
        pre = pre.reshape(H, ss, W, ss, 4).mean((1, 3)); c = pre[..., :3] / np.maximum(pre[..., 3:] / 255, 1e-3)
        s.im.alpha_composite(Image.fromarray(np.concatenate([c, pre[..., 3:]], 2).clip(0, 255).astype(np.uint8), 'RGBA')); return s

    def hojas(s, puntos, largo=15, semilla=1, cae=.6, tono='hoja', luz=(-.4, 1)):
        """Ramas de eucalipto: `puntos` = [(x, y, radio)]. Cada mata es una nube de hojas largas, de atrás (oscuras) a adelante (claras)."""
        r = np.random.RandomState(semilla); R = [tuple(int(v * 255) for v in c) for c in RAMPAS[tono][0]]; L = []
        for x, y, rad in puntos:
            n = int(rad * rad * .32) + 6
            for _ in range(n):
                a = r.uniform(0, 6.283); q = rad * r.uniform(0, 1) ** .55; hx, hy = x + np.cos(a) * q, y + np.sin(a) * q * .8
                z = r.uniform(0, 1); alto = ((hx - x) * luz[0] + (hy - y) * luz[1]) / rad          # más clara arriba y hacia la luz
                L.append((z, hx, hy, np.arctan2(np.sin(a) * .6 - cae, np.cos(a)) + r.normal(0, .35), largo * r.uniform(.65, 1.15), 2.1 + 1.6 * z + 1.1 * alto + r.normal(0, .35) - 1.0))
        L.sort()

        def f(d, p, k):
            for paso in (0, 1):
                for z, x, y, a, l, t in L if paso else [q for q in L]:
                    ca, sa = np.cos(a), np.sin(a); w = l * .15
                    def pol(e): return [p(x + ca * u * l - sa * v_ * (w + e), y + sa * u * l + ca * v_ * (w + e)) for u, v_ in ((-.05 - e / l, 0), (.3, 1), (.66, .75), (1.02 + e / l, 0), (.66, -.75), (.3, -1))]
                    if not paso: d.polygon(pol(1.3), fill=(8, 7, 14, 255))
                    else:
                        i = int(np.clip(round(t), 0, 4)); d.polygon(pol(.5), fill=(10, 14, 18, 255)); d.polygon(pol(0), fill=R[i] + (255,))
                        if i > 1: d.line([p(x, y), p(x + ca * l * .85, y + sa * l * .85)], fill=R[i - 1] + (255,), width=max(1, int(k * .35)))
        return s.dibujo(f)

    def noche(s, luces, amb=(.50, .43, .74), fuerza=1.):
        """La pieza queda de noche y la encienden sus propias luces: [(x, y, radio, intensidad[, color])]."""
        a = np.asarray(s.im, F) / 255; H, W = a.shape[:2]; X = s.r[0] + (np.arange(W) + .5) / s.e; Y = s.r[3] - (np.arange(H) + .5) / s.e
        L = np.ones((H, W, 3), F) * np.array(amb, F)
        for q in luces:
            x, y, r, i = q[:4]; c = np.array(q[4] if len(q) > 4 else (1.25, .82, .42), F); d2 = (X[None] - x) ** 2 + ((Y[:, None] - y) * 1.1) ** 2
            L += (i * fuerza / (1 + d2 / (r * r)) ** 1.5)[..., None] * c
        c = a[..., :3] * L; c = np.where(c > .8, .8 + (c - .8) * .45, c); s.im = Image.fromarray((np.concatenate([c.clip(0, 1), a[..., 3:]], 2) * 255 + .5).astype(np.uint8), 'RGBA'); return s

    def brillo(s, puntos, r=16, col=(255, 196, 96), a=.55):
        """Halo que se SUMA a lo ya pintado, solo dentro de la pieza: así no queda un borde sucio alrededor."""
        A = np.asarray(s.im, F).copy(); H, W = A.shape[:2]; X = s.r[0] + (np.arange(W) + .5) / s.e; Y = s.r[3] - (np.arange(H) + .5) / s.e; g = np.zeros((H, W), F)
        for x, y in puntos: g = np.maximum(g, np.exp(-((X[None] - x) ** 2 + (Y[:, None] - y) ** 2) / (r * r) * 2.2))
        A[..., :3] += (np.array(col, F) * a) * g[..., None] * (1 - A[..., :3] / 300); s.im = Image.fromarray(A.clip(0, 255).astype(np.uint8), 'RGBA'); return s


def ampolletas(m, pts, r=2.6):
    def f(d, p, k):
        for a, b in zip(pts, pts[1:]):
            c = [p(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t) for t in (0, 1)]; d.line(c, fill=(14, 10, 20, 255), width=max(1, int(k * .9)))
        for x, y in pts:
            for e, c in ((r + 1.2, (14, 10, 20, 255)), (r, (255, 206, 104, 255)), (r * .62, (255, 247, 214, 255))):
                q = p(x, y - 3); d.ellipse((q[0] - e * k, q[1] - e * k * 1.15, q[0] + e * k, q[1] + e * k * 1.15), fill=c)
    return m.dibujo(f)


def colgante(x0, x1, y, cae, n): return [(x0 + (x1 - x0) * i / (n - 1), y - cae * 4 * (i / (n - 1)) * (1 - i / (n - 1))) for i in range(n)]
