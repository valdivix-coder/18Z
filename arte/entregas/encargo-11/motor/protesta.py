#!/usr/bin/env python3
"""La protesta del puente, en una vuelta de 100 cuadros que calza con el pulso de la canción. Puños, gritos, lienzos con viento, carteles en alto y una olla que suena. Todo sale de la misma lámina:
los carteles llevan letras recortadas de los lienzos, y los puños que los sostienen son los de la propia gente."""
import sys, os, numpy as np, cv2
from PIL import Image, ImageDraw
from rig import *
import hora
X0, Y0, X1, Y1 = 500, 40, 2700, 640; K = .8; SAL = T + "/puente"; W, H = X1 - X0, Y1 - Y0; G = None
PUNOS = [(613, 358, 34, 0, 50, 10, .5), (862, 292, 46, .15, 50, 30, 1), (1148, 262, 54, .5, 50, 36, 1), (1640, 290, 48, .3, 25, 24, .8), (2045, 272, 52, .68, 50, 34, 1)]      # x, y, radio, fase, cada cuántos cuadros, alto, ancho
CARAS = [(640, 345), (735, 368), (875, 335), (1015, 325), (1190, 305), (1258, 348), (1455, 322), (1522, 348), (1722, 312), (1910, 322), (2108, 322), (2300, 332), (2475, 345), (2560, 345), (2632, 368), (925, 352), (1062, 352), (1572, 362), (1806, 348), (1975, 352), (2217, 350), (2385, 356)]
def tinta(c, w=6): return dict(fill=c, outline=(18, 8, 14, 255), width=w)
def cartel(w, h, dibujo, tono=(252, 222, 168), semilla=1, palo=330):
    """Cartón con orilla irregular, sobre un palo. El origen es la mano: el centro de abajo del cartón más 90."""
    s = 2; r = np.random.default_rng(semilla); im = Image.new("RGBA", ((w + 60) * s, (h + palo + 40) * s)); d = ImageDraw.Draw(im); cx = (w / 2 + 30) * s; e = lambda n: r.uniform(-n, n) * s
    d.polygon([(cx - 8 * s, 30 * s), (cx + 8 * s, 30 * s), (cx + 9 * s, (h + palo) * s), (cx - 9 * s, (h + palo) * s)], fill=(150, 84, 44, 255), outline=(18, 8, 14, 255), width=4 * s); d.line([(cx - 3 * s, h * s), (cx - 3 * s, (h + palo) * s)], fill=(214, 140, 74, 255), width=2 * s)
    a, b, c, f = (30 * s + e(5), 20 * s + e(6)), ((w + 30) * s + e(5), 20 * s + e(6)), ((w + 30) * s + e(5), (h + 20) * s + e(6)), (30 * s + e(5), (h + 20) * s + e(6)); d.polygon([a, b, c, f], fill=(*tono, 255)); 
    for i in range(26): x = r.uniform(36, w + 20) * s; y = (h + 16 - r.uniform(0, 26)) * s; d.line([(x, y), (x + 13 * s, y - 11 * s)], fill=(150, 78, 60, 150), width=round(1.5 * s))
    if dibujo is not None:
        q = dibujo.copy(); q.thumbnail(((w - 26) * s, (h - 26) * s) if False else (10 ** 5, 10 ** 5)); k = min((w - 24) * s / q.width, (h - 22) * s / q.height); q = q.resize((round(q.width * k), round(q.height * k)), Image.LANCZOS); im.alpha_composite(q, (round(cx - q.width / 2), round((h / 2 + 20) * s - q.height / 2)))
    d.line([a, b, c, f, a], fill=(18, 8, 14, 255), width=round(5.5 * s), joint="curve"); d.ellipse([cx - 4 * s, 34 * s, cx + 4 * s, 42 * s], fill=(60, 30, 40, 255)); im = im.resize((im.width // s, im.height // s), Image.LANCZOS)
    return pre(cv2.cvtColor(np.array(im), cv2.COLOR_RGBA2BGRA)), (w / 2 + 30, h + 20 + 120)
def letras(L, x0, y0, x1, y1):      # las letras pintadas de un lienzo, sin la tela
    c = L[y0:y1, x0:x1].astype(np.float32); b, g, r = c[..., 0], c[..., 1], c[..., 2]; rojo = np.clip((r - 1.9 * g - 10) / 50, 0, 1); negro = np.clip((112 - r) / 46, 0, 1); a = np.maximum(rojo, negro); o = np.zeros((*a.shape, 4), np.uint8); o[..., 0] = np.where(rojo > negro, 190, 18); o[..., 1] = np.where(rojo > negro, 14, 10); o[..., 2] = np.where(rojo > negro, 18, 14); o[..., 3] = a * 255; im = Image.fromarray(o); return im.crop(im.getbbox())
def gotaX():      # una gota verde tachada: se entiende sin saber leer
    s = 4; im = Image.new("RGBA", (150 * s, 170 * s)); d = ImageDraw.Draw(im); P = [(75 + 47 * np.sin(t) * np.sin(t / 2) ** 1.5 * 1.25, 88 - 72 * np.cos(t)) for t in np.linspace(0, 2 * np.pi, 90)]; P = [(x * s, y * s) for x, y in P]; d.polygon(P, fill=(115, 216, 17, 255)); d.line(P + P[:2], fill=(18, 8, 14, 255), width=6 * s, joint="curve"); d.arc([50 * s, 82 * s, 98 * s, 146 * s], 110, 200, fill=(216, 255, 122, 255), width=6 * s)
    for a, b in (((18, 26), (134, 150)), ((134, 24), (18, 152))): d.line([(a[0] * s, a[1] * s), (b[0] * s, b[1] * s)], fill=(190, 14, 18, 255), width=13 * s)
    return im.resize((300, 340), Image.LANCZOS)
def olla():
    s = 3; im = Image.new("RGBA", (190 * s, 150 * s)); d = ImageDraw.Draw(im); q = lambda *v: [x * s for x in v]
    d.rounded_rectangle(q(128, 34, 186, 50), 8 * s, **tinta((60, 34, 40, 255), 4 * s)); d.rounded_rectangle(q(18, 26, 134, 112), 20 * s, **tinta((150, 132, 150, 255), 5 * s)); d.rectangle(q(23, 30, 44, 104), fill=(214, 196, 200, 255)); d.rectangle(q(102, 30, 128, 104), fill=(96, 74, 104, 255)); d.ellipse(q(16, 14, 136, 44), **tinta((110, 88, 112, 255), 5 * s))
    for i in range(7): d.line(q(104 + i * 3, 60 + i * 5, 116 + i * 2, 50 + i * 5), fill=(18, 8, 14, 255), width=2 * s)
    return pre(cv2.cvtColor(np.array(im.resize((190, 150), Image.LANCZOS)), cv2.COLOR_RGBA2BGRA))
def cuchara():
    s = 3; im = Image.new("RGBA", (200 * s, 60 * s)); d = ImageDraw.Draw(im); d.line([(46 * s, 30 * s), (196 * s, 32 * s)], fill=(18, 8, 14, 255), width=15 * s); d.line([(46 * s, 30 * s), (194 * s, 32 * s)], fill=(196, 122, 62, 255), width=8 * s); d.ellipse([4 * s, 10 * s, 66 * s, 50 * s], **tinta((196, 122, 62, 255), 5 * s)); d.arc([14 * s, 17 * s, 54 * s, 42 * s], 160, 280, fill=(248, 196, 120, 255), width=4 * s); return pre(cv2.cvtColor(np.array(im.resize((200, 60), Image.LANCZOS)), cv2.COLOR_RGBA2BGRA))
def prepara():
    global G
    L = lee(T + "/gente.png"); g = pre(L)[Y0:Y1, X0:X1]; LL = L
    puno = pre(L)[232:296, 1116:1176].copy(); h, w = puno.shape[:2]; yy, xx = np.mgrid[0:h, 0:w]; puno[((xx < 6) & (yy > 34)) | ((yy > 42) & (xx > 26))] = 0; brazo = pre(L)[236:336, 1990:2072].copy(); yy, xx = np.mgrid[0:100, 0:82]; brazo[(xx > 60) & (yy > 52)] = 0
    C = [(cartel(196, 118, letras(LL, 846, 468, 1246, 548), semilla=3), 742, 0, 1.), (cartel(132, 146, gotaX(), (255, 236, 200), 5), 1330, .5, 1.05), (cartel(210, 104, letras(LL, 812, 414, 1012, 476), (255, 170, 84), 7), 1838, .25, 1.), (cartel(128, 128, letras(LL, 1330, 472, 1445, 536), semilla=9), 2420, .75, .92)]
    N = relieve(g, 18); G = g, puno, brazo, C, olla(), cuchara(), N
def planta(o, im, org, x, y, g, s, sx=1.):
    a = np.radians(g); c, d = np.cos(a) * s, np.sin(a) * s; M = np.array([[c * sx, -d, x - c * sx * org[0] + d * org[1]], [d * sx, c, y - d * sx * org[0] - c * org[1]]]); return sobre(o, cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR))
salto = lambda u: np.sin(np.pi * min(1, (u % 1) / .62)) ** 1.4 if (u % 1) < .62 else 0.      # sube con ganas, cae, y espera
def cuadro(f):
    if G is None: prepara()
    g, puno, brazo, C, po, cu, N = G; o = np.zeros((H, W, 4), np.float32); t = f / 100
    for (im, org), x, fa, s in C:      # los carteles van detrás de la primera fila, y llegan después que la mano
        u = t * 2 + fa; y = 392 - Y0 - 46 * salto(u) - 6 * np.sin(2 * np.pi * (t * 2 + fa)); gi = 8.5 * np.sin(2 * np.pi * (u - .16)) + 2 * np.sin(2 * np.pi * (t * 6 + fa)); sx = 1 - .10 * abs(np.sin(2 * np.pi * (t * 1 + fa))); o = planta(o, im, org, x - X0 + 7 * np.sin(2 * np.pi * (u - .08)), y, gi, s, sx); o = planta(o, puno, (32, 32), x - X0 + 7 * np.sin(2 * np.pi * (u - .08)), y + 4, gi * .4 - 8, 1.0)
    u = (t * 4) % 1; pega = np.exp(-u * 9); lejos = np.sin(np.pi * u) ** .8; px, py = 2205 - X0, 268 - Y0 + 5 * np.sin(2 * np.pi * t * 2) + 5 * pega; o = planta(o, cu, (190, 32), px + 118 + 10 * lejos, py - 34 - 22 * lejos, 4 + 34 * lejos, .82); o = planta(o, brazo, (54, 34), px + 116 + 10 * lejos, py - 34 - 22 * lejos, -8 + 16 * lejos, 1.05)
    o = planta(o, po, (150, 42), px + 30, py, -8 + 6 * pega, .92); o = planta(o, brazo, (54, 34), px + 40, py + 4, -4, 1.05)
    c = []
    for x, y, r, fa, cada, alto, an in PUNOS: v = f / cada + fa; k = salto(v); c.append((x - X0, y - Y0, (r, r * 1.15), 5 * np.sin(2 * np.pi * v) * an, -alto * k + alto * .28, -7 * k + 3, 1))
    for i, (x, y) in enumerate(CARAS): fa = (i * .37) % 1; v = f / 50 + fa; k = salto(v); c.append((x - X0, y - Y0, 40, 3 * np.sin(2 * np.pi * v), -8 * k + 2, 4 * np.sin(2 * np.pi * (v + .2)), 1)); c.append((x + 14 - X0, y + 14 - Y0 - 8 * k + 2, 15, 1.5, 2.5 * k, 0, 1 + .30 * k - .10))
    q = g; x, y = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32)); dy = np.zeros_like(x); dx = np.zeros_like(x)      # los lienzos amarrados por las puntas: el viento los infla al medio
    for a, b in ((790, 1290), (1310, 1880), (1890, 2432)): u = np.clip((x + X0 - a) / (b - a), 0, 1); v = np.clip((y + Y0 - 404) / 158, 0, 1); z = np.clip(np.sin(np.pi * u), 0, 1) ** .6 * np.sin(np.pi * np.clip(v, 0, 1) * .5 + .0) * (v > 0) * (v < 1); fa = 2 * np.pi * (t * 3 - u * 1.6 + a * .001); dy += z * (5.5 * np.sin(fa) + 2.2 * np.sin(2 * np.pi * (t * 5 - u * 3))); dx += z * 3 * np.cos(fa)
    q = cv2.remap(q, x + dx, y + dy, cv2.INTER_CUBIC).clip(0, 255); som = np.zeros((H, W), np.float32)
    for a, b in ((790, 1290), (1310, 1880), (1890, 2432)): u = np.clip((x + X0 - a) / (b - a), 0, 1); v = np.clip((y + Y0 - 404) / 158, 0, 1); som += ((u > 0) & (u < 1) & (v > 0) & (v < 1)) * np.clip(np.cos(2 * np.pi * (t * 3 - u * 1.6 + a * .001)), -1, 1) * .13 * np.sin(np.pi * u)
    q[..., :3] *= (1 - np.maximum(som, 0) + np.minimum(som, 0) * -.5)[..., None]; q[..., :3] = np.minimum(q[..., :3], q[..., 3:]); o = sobre(o, campo(q, c))
    o = alumbra(o, [dict(x=850., y=-420., color=(.12, .52, 1.), fuerza=.62, radio=1500, borde=1.5, frente=.02), dict(x=1100., y=1350., color=(.05, .9, .4), fuerza=.55 + .06 * np.sin(2 * np.pi * t * 3), radio=760, borde=1.1, frente=.10)], ((.66, .42, .55), .30), r=14)
    cv2.imwrite(f"{SAL}/{f:04d}.png", des(hora.gente(cv2.resize(o, None, fx=K, fy=K, interpolation=cv2.INTER_AREA), "mediodia")), [cv2.IMWRITE_PNG_COMPRESSION, 1])
if __name__ == "__main__": os.makedirs(SAL, exist_ok=True); reparte(cuadro, [int(v) for v in sys.argv[1:]] or list(range(100)))
