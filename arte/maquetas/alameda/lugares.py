#!/usr/bin/env python3
"""La cuadra de la Universidad de Chile (B142): la Casa Central, el monumento a Andrés Bello y, al fondo, la torre de San Francisco.
`python3 lugares.py` escribe assets/alameda-chile-01.webp (1254 x 413, la misma densidad que las otras vistas de la Alameda).
Se arma con piedra, columnas y ventanas de NUESTRAS vistas (la Biblioteca y La Moneda), para que la mano sea la misma; lo que no existía se pinta aquí.
Es provisional: la reemplaza `alameda/lugar-chile` del encargo nº 5."""
import os, sys
A = os.path.dirname(os.path.abspath(__file__)); [sys.path.insert(0, os.path.join(A, d)) for d in ('../ramadas', '../refuerzos')]
from taller import *
from figuras import humano, cara, Traje, _tramo
CEN = Image.open(RAIZ + '/assets/alameda-centro.webp').convert('RGB'); MON, BIB = CEN.crop((0, 2, 1254, 415)), CEN.crop((0, 420, 1254, 843))
W, H, SUELO = 1254, 413, 398
corta = lambda im, x, y, w, h: im.crop((x, y, x + w, y + h)); dv = lambda im: im.transpose(Image.FLIP_LEFT_RIGHT)
letra = lambda t: ImageFont.truetype(RAIZ + '/assets/bungee.ttf', t)


def tinte(im, k, mezcla=0., con=(0, 0, 0)):
    a = np.asarray(im.convert('RGB'), F); al = np.asarray(im.convert('RGBA'), F)[..., 3:]; a = a * np.array(k, F) * (1 - mezcla) + np.array(con, F) * mezcla
    return Image.fromarray(np.concatenate([a, al], 2).clip(0, 255).astype(np.uint8), 'RGBA')


OCRE, ROJO, CREMA = (1.07, 1.10, .68), (.98, .55, .44), (1.10, 1.02, .86)


def modulo():
    """Un tramo de pilastra y dos ventanas —arco arriba, recta abajo—, sin el farol ni la palmera que lo tapaban."""
    b = corta(BIB, 802, 142, 57, 208); b.paste(corta(BIB, 905, 300, 12, 50), (45, 158)); return b


def cielo():
    """El mismo atardecer de La Moneda, solo el pedazo sin techos; más abajo, la ciudad a contraluz con sus ventanas."""
    c = Image.new('RGB', (W, H), '#2f1b52'); a = corta(MON, 716, 0, 372, 93); x = 0; k = 0
    while x < W: c.paste(a if k % 2 else dv(a), (x, 0)); x += 372; k += 1
    d = ImageDraw.Draw(c); r = np.random.RandomState(5); x = -10
    while x < W:
        w, y = r.randint(34, 74), r.randint(84, 128); t = ['#2a1a4c', '#33205a', '#241643'][r.randint(3)]; d.rectangle((x, y, x + w, 300), fill=t, outline='#170d2a'); d.line([(x + 1, y + 1), (x + w - 1, y + 1)], fill='#6a3f86')
        for u in range(x + 5, x + w - 5, 7):
            for z in range(y + 6, 170, 9):
                if r.rand() < .34: d.rectangle((u, z, u + 2, z + 4), fill='#ffb84a' if r.rand() < .8 else '#ffe39a')
        x += w - r.randint(0, 9)
    return c


def piedra(w, h, k):
    """Muro liso: un retazo de sillares, espejado para que no se note la repetición."""
    p = corta(BIB, 456, 201, 36, 26); c = Image.new('RGB', (w, h))
    for j, y in enumerate(range(0, h, 26)):
        for i, x in enumerate(range(0, w, 36)): q = dv(p) if (i + j) % 2 else p; c.paste(q.transpose(Image.FLIP_TOP_BOTTOM) if j % 2 else q, (x, y))
    return tinte(c, k)


def zocalo(w, h):
    c = Image.new('RGB', (w, h)); p = corta(BIB, 499, 352, 21, 26).resize((21, h), Image.LANCZOS)
    for i, x in enumerate(range(0, w, 21)): c.paste(dv(p) if i % 2 else p, (x, 0))
    d = ImageDraw.Draw(c); d.line([(0, 0), (w, 0)], fill='#170d1c'); d.line([(0, 1), (w, 1)], fill='#f0d6b0'); return tinte(c, OCRE)


def casa(L):
    m = modulo(); n = 6; ala = Image.new('RGB', (57 * n + 15, 208))
    for i in range(n): ala.paste(m, (57 * i, 0))
    ala.paste(corta(BIB, 802, 142, 15, 208), (57 * n, 0)); y0 = 160; cx = 520; medio = 260; xi = cx - medio // 2 - ala.width; xd = cx + medio // 2
    for x, im in ((xi, ala), (xd, dv(ala))): L.paste(tinte(im, OCRE), (x, y0)); L.paste(zocalo(im.width, SUELO - y0 - 206), (x, y0 + 207))
    # el cuerpo del medio: el pórtico de columnas, con reloj y ventana donde iba el lienzo de la Biblioteca
    p = corta(BIB, 495, 160, medio, 220).convert('RGB'); v_ = corta(BIB, 526, 215, 32, 38); p.paste(corta(BIB, 605, 215, 48, 32), (110, 55)); p.paste(piedra(44, 72, (1, 1, 1)).convert('RGB'), (112, 88)); L.paste(tinte(p, OCRE), (cx - medio // 2, y0 + 18))
    d = ImageDraw.Draw(L); fr = corta(BIB, 1000, 126, 88, 48); fr2 = Image.new('RGB', (176, 48)); fr2.paste(fr, (0, 0)); fr2.paste(dv(fr), (88, 0)); fr2 = tinte(fr2.resize((214, 58), Image.LANCZOS), OCRE); mk = Image.new('L', fr2.size, 0); ImageDraw.Draw(mk).polygon([(0, 57), (0, 46), (107, 1), (213, 46), (213, 57)], fill=255)
    at = tinte(corta(BIB, 802, 142, 57, 26), OCRE)
    for x in range(cx - medio // 2 + 1, cx + medio // 2 - 20, 57): L.paste(at.crop((0, 0, min(57, cx + medio // 2 - x), 26)), (x, y0 - 6))
    L.paste(fr2, (cx - 107, y0 - 40), mk); d.line([(cx - 107, y0 + 6), (cx, y0 - 39), (cx + 107, y0 + 6)], fill='#170d1c', width=2)
    d.ellipse((cx - 10, y0 - 22, cx + 10, y0 - 1), fill='#8c5a2c', outline='#170d1c', width=2); d.polygon([(cx - 4, y0 - 17), (cx + 4, y0 - 17), (cx + 4, y0 - 10), (cx, y0 - 5), (cx - 4, y0 - 10)], fill='#e8c070')      # el escudo
    r = 17; ry = y0 + 128; d.ellipse((cx - r - 4, ry - r - 4, cx + r + 4, ry + r + 4), fill='#3a2418', outline='#170d1c', width=2); d.ellipse((cx - r, ry - r, cx + r, ry + r), fill='#ffe9a8', outline='#a5702c', width=2)      # el reloj
    for a in range(12): s_, c_ = np.sin(a * np.pi / 6), np.cos(a * np.pi / 6); d.line([(cx + s_ * 12, ry - c_ * 12), (cx + s_ * 14.5, ry - c_ * 14.5)], fill='#2a1620', width=2 if a % 3 == 0 else 1)
    d.line([(cx, ry), (cx - 6, ry + 6)], fill='#2a1620', width=3); d.line([(cx, ry), (cx + 1, ry - 11)], fill='#2a1620', width=2)
    L.paste(piedra(medio - 34, 15, tuple(k * 1.12 for k in OCRE)), (cx - medio // 2 + 17, y0 + 36)); f = letra(14); d.text((cx + 1, y0 + 45), 'UNIVERSIDAD DE CHILE', font=f, fill='#fff0c0', anchor='mm'); d.text((cx, y0 + 44), 'UNIVERSIDAD DE CHILE', font=f, fill='#3a1c1c', anchor='mm')
    g = tinte(corta(BIB, 495, 376, 230, 30), OCRE); L.paste(g.resize((medio + 40, SUELO - (y0 + 236))), (cx - medio // 2 - 20, y0 + 236))
    for x in (xi + 60, xd + ala.width - 60): bandera(L, x, y0 - 2)
    return xi, xd + ala.width


def bandera(L, x, y, k=1.):
    d = ImageDraw.Draw(L); d.line([(x, y), (x, y - 74)], fill='#170d1c', width=4); d.line([(x, y), (x, y - 74)], fill='#c9b9a5', width=2); w, h = 46, 28
    for i in range(w):
        o = int(round(2.4 * np.sin(i * .19))); s = .84 + .2 * np.cos(i * .19); c = lambda q: tuple(int(min(255, v_ * s)) for v_ in q); X = x + 2 + i; Y = y - 73 + o
        d.line([(X, Y - 1), (X, Y + h + 1)], fill='#170d1c'); d.line([(X, Y), (X, Y + h // 2 - 1)], fill=c((34, 66, 160)) if i < 16 else c((238, 230, 224))); d.line([(X, Y + h // 2), (X, Y + h)], fill=c((206, 38, 44)))
    d.line([(x + 2 + w, y - 73), (x + 2 + w, y - 45)], fill='#170d1c'); d.polygon([(x + 2 + 8 + 5 * np.sin(a * np.pi / 5) * (1 if a % 2 == 0 else .42), y - 66 - 5 * np.cos(a * np.pi / 5) * (1 if a % 2 == 0 else .42)) for a in range(10)], fill='#fff')


def bello():
    """Andrés Bello, sentado y de bronce, sobre su pedestal."""
    rampa('br', ['#17120f', '#3a2c28', '#6b5344', '#a5835f', '#ecc98c'], .7, 18); rampa('marm', ['#5d5262', '#877a86', '#b3a5a8', '#d9ccc4', '#fff4e6'], .1); rampa('brp', ['#0c0a10', '#1d161a', '#33282a', '#584640', '#8c735c'], .4, 14)
    tj = Traje(ancho=1.05, gr=.8, panza=.6, arruga=1.2, tronco=lambda u, h, w: (np.full(len(u), 'br'), np.where((np.abs(np.abs(u) - 4 - 3 * np.clip(h, 0, 1)) < .6) & (w > 0), .45, 1.).astype(F)), brazo=_tramo(9, 'br', 'br'), antebrazo=_tramo(9, 'br', 'br'), muslo=_tramo(9, 'br', 'br'), pierna=_tramo(9, 'br', 'br'), ruedo=7, zapato=('br', 'br'), mano='br', cuello='br')
    M_ = lambda x, y, z, c: dict(a=(x, y, z), codo=c, palma=(0, 0, 1), m='abierta', sube=0)
    q = dict(mundo=(-24, 0, 0), en=(0, 92, 0), pelvis=(0, 38, -8), torax=(0, 68, -6), rp=(0, 0, 0), rc=(0, 4, 0), rh=(-6, 6, 0), cab=(0, 28, 2), der=(M_(17, 42, 20, (1, 0, -.6)), (.2, .4, 1), (9, 6, 24), 0, (.2, 0, 1)), izq=(M_(-20, 60, 16, (-1, -.2, -.5)), (-.2, .4, 1), (-9, 6, 18), 0, (-.2, 0, 1)))
    P, a = humano(q, tj, lambda P, c, R: (cara(P, c, R, piel='br', ojos='tinta', ceja='tinta', labio='tinta'), P.extend([elip(c + R @ v(0, 4, -2.6), (9.8, 9.8, 10.6), 'br', 'h', 2, R)] + SIN([elip(c + R @ v(s * 8.4, .6 + dy, -1.5), (2.6, 4.2, 5.2), 'brp', f'pe{s}', 1.4, R) for s in (1, -1) for dy in (0, 4)] + [elip(c + R @ v(0, 9.6, 1.5), (7.4, 3.4, 7.6), 'brp', 'pt', 1.4, R), caja(c + R @ v(0, -14.5, 7), (5.4, 2.6, 2.6), 1.2, 'marm', 'co', .6, R)])))); R = giro(-24, 0, 0); at = lambda x, y, z: R @ v(x, 92 + y, z)
    P += SIN([caja(at(0, 14, -13), (18, 15, 13), 1, 'br', 'si', .5, R), caja(at(0, 44, -25), (17, 30, 3), 1.4, 'br', 'si', .5, R), caja(at(-20, 54, 17), (9, 1.4, 12), .5, 'marm', 'li', .4, R)])
    P += SIN([caja(R @ v(0, 88, 0), (33, 4, 31), 1, 'marm', 'p', .5, R), caja(R @ v(0, 50, 0), (28, 36, 26), .8, 'marm', 'p', .5, R), caja(R @ v(0, 8, 0), (36, 8, 34), 1, 'marm', 'p', .5, R), caja(R @ v(0, 56, 26.6), (17, 9, .8), .4, 'br', 'pl', .3, R)])
    m = Marco(-56, -4, 56, 204, 1.); m.vol(P, pliegue=a, ss=3); return m.noche([(-40, 220, 160, .5, (1., .75, .6)), (40, 40, 70, .35, (1.1, .75, .45))], (.62, .52, .62)).im


def torre(L, cx):
    """San Francisco: muro rojo de adobe, teja y la torre de cuatro cuerpos, con reloj y cruz."""
    d = ImageDraw.Draw(L); T = '#170d1c'
    def cuerpo(x, y, w, h, k, arcos=0, sombra=1):
        q = piedra(w, h, k); a = np.asarray(q, F).copy(); g = np.interp(np.arange(w), [0, w * .12, w * .7, w], [1.16, 1.06, .92, .66])[None, :, None]; a[..., :3] *= g; L.paste(Image.fromarray(a.clip(0, 255).astype(np.uint8), 'RGBA'), (x, y)); d.rectangle((x, y, x + w - 1, y + h - 1), outline=T, width=2)
        for i in range(arcos):
            c = x + w * (i + 1) // (arcos + 1); aw = min(11, w // (arcos * 3 + 1)); ah = int(h * .56); y1 = y + h - 7; d.rectangle((c - aw - 3, y1 - ah, c + aw + 3, y1), fill='#e9c98e'); d.pieslice((c - aw - 3, y1 - ah - aw - 3, c + aw + 3, y1 - ah + aw + 3), 180, 360, fill='#e9c98e')
            d.rectangle((c - aw, y1 - ah, c + aw, y1), fill='#2a1230'); d.pieslice((c - aw, y1 - ah - aw, c + aw, y1 - ah + aw), 180, 360, fill='#2a1230'); d.rectangle((c - aw + 3, y1 - ah // 2, c + aw - 3, y1), fill='#ffb43c'); d.line([(c, y1 - ah - aw + 2), (c, y1)], fill=T, width=2)
    def cornisa(x, y, w, h=7):
        L.paste(piedra(w, h, CREMA), (x, y)); d.rectangle((x, y, x + w - 1, y + h - 1), outline=T); d.line([(x + 1, y + 1), (x + w - 2, y + 1)], fill='#fff0cc'); [d.line([(i, y + h - 3), (i + 2, y + h - 3)], fill='#5a3a3a') for i in range(x + 3, x + w - 3, 5)]
    nave = (cx - 40, 214, 214, SUELO - 214)                                                                                                   # la nave, hacia la derecha
    L.paste(piedra(nave[2], nave[3], ROJO), nave[:2]); d.rectangle((nave[0], nave[1], nave[0] + nave[2] - 1, nave[1] + nave[3]), outline=T, width=2)
    d.polygon([(nave[0] - 6, 216), (nave[0] + nave[2], 216), (nave[0] + nave[2], 178), (nave[0] + 30, 178)], fill='#7a3426', outline=T)
    for x in range(nave[0] - 4, nave[0] + nave[2] - 16, 7): d.line([(x + 14, 180), (x, 215)], fill='#b1583a', width=2); d.line([(x + 17, 180), (x + 3, 215)], fill='#431a1c')
    cornisa(nave[0] - 8, 212, nave[2] + 8, 8); d.rectangle((nave[0], SUELO - 24, nave[0] + nave[2], SUELO), fill='#6d5a66', outline=T)
    px = cx + 92; d.rectangle((px - 27, 296, px + 27, SUELO), fill='#e2c28c', outline=T, width=2); d.pieslice((px - 27, 270, px + 27, 324), 180, 360, fill='#e2c28c', outline=T, width=2); d.rectangle((px - 18, 298, px + 18, SUELO), fill='#3a1c1a', outline=T, width=2); d.pieslice((px - 18, 280, px + 18, 316), 180, 360, fill='#3a1c1a', outline=T, width=2)
    for x in (-12, -4, 4, 12): d.line([(px + x, 292), (px + x, SUELO)], fill='#6b3a26', width=2)
    [d.ellipse((px + sx * 9 - 2, y - 2, px + sx * 9 + 2, y + 2), fill='#d8a24a') for sx in (-1, 1) for y in range(306, 390, 14)]; d.ellipse((px - 11, 236, px + 11, 258), fill='#ffb43c', outline=T, width=3); d.line([(px, 238), (px, 256)], fill=T, width=2); d.line([(px - 9, 247), (px + 9, 247)], fill=T, width=2)
    cuerpo(cx - 44, 170, 88, SUELO - 170, ROJO, 0); d.rectangle((cx - 44, SUELO - 24, cx + 43, SUELO), fill='#7d6874', outline=T); cuerpo(cx - 14, 250, 28, 46, (.8, .5, .42), 1)
    cornisa(cx - 50, 164, 100, 9); cuerpo(cx - 36, 106, 72, 58, ROJO, 2); cornisa(cx - 41, 100, 82, 8); cuerpo(cx - 27, 58, 54, 42, ROJO, 0); cornisa(cx - 32, 53, 64, 7)
    d.ellipse((cx - 14, 65, cx + 14, 93), fill='#ffe9a8', outline=T, width=3); d.line([(cx, 79), (cx, 70)], fill=T, width=2); d.line([(cx, 79), (cx + 6, 83)], fill=T, width=2)
    cuerpo(cx - 17, 28, 34, 26, CREMA, 1); d.polygon([(cx - 20, 29), (cx, 6), (cx + 20, 29)], fill='#7a3426', outline=T); d.line([(cx - 9, 27), (cx, 9)], fill='#b1583a', width=2); d.line([(cx, 8), (cx, -4)], fill='#f0d9a8', width=2); d.line([(cx - 4, 1), (cx + 4, 1)], fill='#f0d9a8', width=2)


def edificio(L, x, vuelta=0):
    """El edificio de la esquina de La Moneda, recortado por su techo."""
    im = corta(MON, 0, 0, 156, 330); m = Image.new('L', im.size, 0); ImageDraw.Draw(m).polygon([(0, 40), (12, 36), (38, 47), (100, 79), (154, 96), (154, 330), (0, 330)], fill=255); y = SUELO - 322
    L.paste(dv(im) if vuelta else im, (x, y), dv(m) if vuelta else m); L.paste(corta(MON, 0, 318, 156, 6).resize((156, SUELO - y - 318)), (x, y + 318))


def arma():
    L = cielo().convert('RGBA'); edificio(L, -70); edificio(L, 1104, 1); torre(L, 1010)
    x0, x1 = casa(L); d = ImageDraw.Draw(L)
    v_ = corta(BIB, 0, 404, 1254, 19).convert('RGBA'); L.paste(v_.crop((0, 0, 1254, 15)), (0, SUELO))
    b = bello(); L.alpha_composite(b, (x0 + 214, SUELO - b.height + 6))
    # la luz de la tarde: más oscuro al pie, un filo naranjo arriba
    a = np.asarray(L.convert('RGB'), F); y = np.arange(H)[:, None, None] / H; a = a * (1.04 - .16 * np.clip((y - .5) * 2, 0, 1)); return Image.fromarray(a.clip(0, 255).astype(np.uint8))


if __name__ == '__main__':
    L = arma(); f = RAIZ + '/assets/alameda-chile-01.webp'; L.save(sys.argv[1] if len(sys.argv) > 1 else f, quality=88, method=6); print(L.size)
