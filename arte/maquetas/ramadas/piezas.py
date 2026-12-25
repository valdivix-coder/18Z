#!/usr/bin/env python3
"""Las piezas del parque. `python3 piezas.py <pieza>… <carpeta>` pinta cada una como PNG; sin nombres, todas."""
from taller import *


def botella(x, y, z, e=1., mat='verde', g=None):
    g = g or f'b{x}{y}'; return SIN([elip(v(x, y + 7 * e, z), (6.4 * e, 7.6 * e, 6.4 * e), mat, g, 2), cono(v(x, y + 12 * e, z), v(x, y + 19 * e, z), 2.6 * e, 1.7 * e, mat, g, 2), rueda(v(x, y + 20 * e, z), 2.1 * e, 1.2 * e, .4, 'tabla', g + 'c', 1, giro(0, 90, 0))])


def barril(x, y, z, r=17, h=23, g=None, acostado=False):
    g = g or f'ba{x}'; R = giro(0, 0, 0) if acostado else giro(0, 90, 0)
    def d(p):
        q = (p - v(x, y, z)) @ R; a = np.sqrt(q[:, 0] ** 2 + q[:, 1] ** 2) - r * (1 - .16 * (q[:, 2] / h) ** 2); return np.maximum(a, np.abs(q[:, 2]) - h) * .85
    def m(p):
        q = (p - v(x, y, z)) @ R; n = np.full(len(p), 'barril', object); a = np.arctan2(q[:, 1], q[:, 0]) * 14 / 6.283; f = a - np.floor(a); t = np.ones(len(p), F) * (1 + .07 * np.sin(np.floor(a) * 7.7)); t[(f < .08)] = .45
        for c in (-.82, -.38, .38, .82): n[np.abs(q[:, 2] / h - c) < .075] = 'fierro'
        tapa = np.abs(q[:, 2]) > h - .8; n[tapa] = 'tabla'; t[tapa & (np.abs(q[:, 0] % 7) < .6)] = .5; return n.astype(str), t
    P = [Prim(d, v(x, y, z), (r * r + h * h) ** .5 + 1, m, g, 1)]; return SIN(P)


def olla(x, y, z, r=13, h=11, g=None):
    g = g or f'o{x}'; R = giro(0, 90, 0)
    return SIN([rueda(v(x, y + h, z), r, h, 2.2, 'olla', g, 1, R), rueda(v(x, y + h * 2 + 1, z), r * .96, 1.6, 1.2, 'olla', g + 't', 1, R), elip(v(x, y + h * 2 + 4, z), (2.4, 2.2, 2.4), 'fierro', g + 'p', 1),
                elip(v(x - r - 2, y + h * 1.4, z + 2), (3, 2, 2.4), 'fierro', g + 'a', 1), elip(v(x + r + 2, y + h * 1.4, z + 2), (3, 2, 2.4), 'fierro', g + 'b', 1)])


def empanadas(x, y, z, n=5, g='em'):
    P = [caja(v(x, y + 1.2, z), (n * 5.6, 1.3, 9), .8, 'olla', g + 'f', 1)]
    for i in range(n):
        for k in range(2 if i % 2 else 1): P.append(elip(v(x + (i - (n - 1) / 2) * 9.6 + k * 3, y + 5.6 + k * 5.4, z + 2 - k * 3), (7.2, 4.4, 5.4), 'masa', f'{g}{i}{k}', 1.))
    return SIN(P)


def vendedor(x, y, z, lado=1, pelo='pelo2', gorro=None, k=.86):
    """Agachado detrás del mostrador: asoman la frente, los ojos y las dos manos agarradas de la tabla."""
    e = k; c = v(x, y + 9 * e, z); g = f'v{x}'
    P = [elip(c, (12.5 * e, 14.5 * e, 12.5 * e), 'pielv', g, 2), elip(c + v(0, 6, -2) * e, (14 * e, 11.5 * e, 13.4 * e), pelo, g + 'p', 1.5)]
    P[1].d = (lambda f, c=c: lambda p: np.maximum(f(p), -(p[:, 1] - c[1] - (3.6 + .02 * (p[:, 0] - c[0]) ** 2) * e) * np.where(p[:, 2] > c[2] + 3 * e, 1, -9)))(P[1].d)
    if gorro: P.append(elip(c + v(0, 10, 0) * e, (15 * e, 9 * e, 14 * e), gorro, g + 'g', 1)); P.append(rueda(c + v(0, 7.5, 0) * e, 21 * e, 1.1, .7, gorro, g + 'g', 1.5, giro(0, 84, 0)))
    for s in (1, -1):
        P += [elip(c + v(s * 4.9 + lado, .4, 11.2) * e, (3.5 * e, 4.2 * e, 1.7 * e), 'ojo', g + 'o' + str(s), .5), elip(c + v(s * 4.9 + lado * 2.1, .2, 12.8) * e, (1.35 * e, 1.7 * e, .8 * e), 'tinta', g + 'i' + str(s), .3)]
        P.append(elip(v(x + s * 21 * e, y + 1.5, z + 13), (5.4 * e, 4.4 * e, 5 * e), 'pielv', g + 'm' + str(s), 1))
        for j in (-1, 0, 1): P.append(cono(v(x + s * 21 * e + j * 3.2 * e, y + 3, z + 16), v(x + s * 21 * e + j * 3.4 * e, y - 3.4, z + 18.5), 1.9 * e, 1.6 * e, 'pielv', g + 'm' + str(s), 1.1))
    return SIN(P)


def ramada(tipo):
    """Cuatro palos, un techo de ramas de eucalipto y un mostrador. 260 de ancho por 205 de alto."""
    m = Marco(-150, -6, 150, 218); w = 118; COL = dict(cocina=['tablaroja', 'tablablanca'], barra=['tablaazul', 'tablablanca', 'tablaroja'], volantin=['tabla'])[tipo]
    atras = [caja(v(0, 76, -34), (w - 6, 78, 3), 1, tablas('quincha', 11), 'muro', 1), caja(v(0, 118, -26), (w - 22, 2, 8), .8, 'tabla', 'rep', 1)]
    atras += [cono(v(s * (w - 8), 0, -26), v(s * (w - 9), 150, -26), 5, 4.4, 'tronco', f'pa{s}', 1) for s in (1, -1)]
    if tipo == 'barra':
        for i, x in enumerate(range(-86, 90, 21)): atras += botella(x, 120, -25, .95 + .1 * (i % 2), 'verde' if i % 3 else 'tinto')
        atras += barril(-66, 84, -10, 19, 15, acostado=True) + barril(-22, 84, -10, 19, 15, acostado=True)
    elif tipo == 'cocina':
        atras += olla(-72, 120, -24, 10, 7) + olla(-38, 120, -24, 12, 8) + botella(4, 120, -25, 1., 'tinto') + botella(24, 120, -25, 1.1) + olla(64, 120, -24, 13, 9)
        for i in range(4):
            x = -88 + i * 24; pts = [v(x + 6 * float(np.sin(j * 1.1 + i)), 114 - j * 9.5, -16) for j in range(5)]
            for j, (q, o) in enumerate(zip(pts, pts[1:])): u = uni(o - q); atras += SIN([cono(q + u * 1.6, o - u * 1.6, 3.5, 3.5, 'carne', f'ch{i}{j}', 1)])
    SIN(atras); m.vol(atras, pliegue=None)
    if tipo == 'volantin':
        r = np.random.RandomState(4)
        def f(d, p, k):
            for i, x in enumerate(range(-84, 100, 34)):
                for j in range(2 if i % 2 else 1): volantin(d, p, k, x + r.normal(0, 3), 104 - j * 32 + (i % 2) * 12, 15, i * 2 + j, r.normal(0, .25))
        m.dibujo(f)
    m.vol(vendedor(*{'cocina': (30, 74, 2, -1), 'barra': (28, 74, 2, 1), 'volantin': (-34, 74, 2, 1)}[tipo], gorro={'cocina': 'camisa', 'barra': 'pano', 'volantin': None}[tipo]))
    ad = [caja(v(0, 34, 14), (w - 4, 33, 6), 1, tablas('tabla', 13, colores=COL if len(COL) > 1 else None), 'mos', 1), caja(v(0, 68, 16), (w + 3, 3.2, 15), 1.4, tablas('tabla', 40, 0), 'cub', 1)]
    ad += [cono(v(s * w, -2, 26), v(s * (w - 1), 158, 26), 6.4, 5.4, 'tronco', f'p{s}', 1) for s in (1, -1)] + [cono(v(-w - 14, 152, 27), v(w + 14, 156, 27), 5.2, 4.6, 'tronco', 'viga', 1)]
    if tipo == 'cocina': ad += empanadas(-64, 71, 18, 6) + olla(84, 71, 14, 14, 10)
    elif tipo == 'barra': ad += [q for i, x in enumerate((-84, -66, -44, 76, 92)) for q in botella(x, 71, 18, .9, 'tinto' if i % 2 else 'verde')] + barril(-104, 23, 40, 17, 23)
    else: ad += [q for i, x in enumerate((38, 58, 80)) for q in SIN([rueda(v(x, 80, 18), 9, 5, 1, ['tablaroja', 'tablablanca', 'tablaazul'][i], f'car{i}', 1), rueda(v(x, 80, 18), 3, 7, .8, 'tabla', f'cae{i}', 1)])]
    m.vol(SIN(ad, lambda p: .22 * ruido(p, .5, 1)))
    if tipo != 'volantin': pano(m, -w + 6, w - 6, 64, 17, 9)
    r = np.random.RandomState(dict(cocina=3, barra=7, volantin=11)[tipo])
    m.hojas([(x + r.normal(0, 5), 181 + r.normal(0, 5), 25) for x in range(-122, 130, 22)], 17, 5 + len(tipo), .35)
    m.hojas([(x + r.normal(0, 5), 162 + r.normal(0, 4), 13) for x in range(-134, 142, 14)], 15, 9 + len(tipo), 1.1)
    am = colgante(-w + 4, w - 4, 148, 9, 11); luz = [(0, 118, 74, 1.25), (-70, 120, 46, .5), (70, 120, 46, .5)]
    m.noche(luz); ampolletas(m, am); return m.brillo([(x, y - 3) for x, y in am], 13)


COLV = [('#d8283a', '#fff3da'), ('#2b56b8', '#fff3da'), ('#f2b52c', '#d8283a'), ('#3f9f5c', '#fff3da'), ('#fff3da', '#d8283a'), ('#7a3fa8', '#f2b52c')]


def volantin(d, p, k, x, y, t, c=0, a=0., cola=0):
    """Volantín chileno: papel tensado en dos palillos, con un paño de cada color."""
    c1, c2 = COLV[c % len(COLV)]; ca, sa = np.cos(a), np.sin(a); q = lambda u, w: p(x + (u * ca - w * sa) * t, y + (u * sa + w * ca) * t); tin = '#0e0a16'
    if cola:
        pts = [q(np.sin(i * .9) * .22, -1 - i * .3) for i in range(cola)]; d.line(pts, fill=tin, width=max(1, int(k * .8)))
        for i in range(2, cola, 2): e = k * t * .13; X, Y = pts[i]; d.polygon([(X - e, Y - e * .7), (X + e, Y + e * .7), (X + e, Y - e * .7), (X - e, Y + e * .7)], fill=[c1, c2][i // 2 % 2], outline=tin)
    osc = lambda h, f: '#' + ''.join('%02x' % int(int(h[i:i + 2], 16) * f) for i in (1, 3, 5))
    d.polygon([q(0, 1.14), q(1.14, 0), q(0, -1.14), q(-1.14, 0)], fill=tin)
    for (A, B), h, f in zip((((0, 1), (-1, 0)), ((0, 1), (1, 0)), ((0, -1), (-1, 0)), ((0, -1), (1, 0))), (c1, c2, c2, c1), (1., .92, .84, .74)): d.polygon([q(0, 0), q(*A), q(*B)], fill=osc(h, f))
    d.line([q(0, 1), q(0, -1)], fill='#5a3018', width=max(1, int(k * .7))); d.line([q(-1, 0), q(-.5, .13), q(.5, .13), q(1, 0)], fill='#5a3018', width=max(1, int(k * .7)))


def pano(m, x0, x1, y, alto, n):
    """Tela tricolor que cuelga en ondas del mostrador."""
    def f(d, p, k):
        L = (x1 - x0) / n
        for i in range(n):
            a = x0 + i * L; T = np.linspace(0, 1, 13)
            for j, (col, h0, h1) in enumerate((('#0e0a16', 1.4, 1.12), ('#c92436', 0, 1), ('#f6ead2', 0, .68), ('#2a4fb0', 0, .34))):
                d.polygon([p(a + (0 if j else -1), y + h0), p(a + L + (0 if j else 1), y + h0)] + [p(a + L * t, y - alto * h1 * 4 * t * (1 - t) - (1.4 if j == 0 else 0)) for t in T[::-1]], fill=col)
            d.line([p(a, y), p(a, y - 5)], fill='#0e0a16', width=int(k * 1.2))
    return m.dibujo(f)


def parrilla():
    """Medio tambor con brasas, la reja y lo que quedó asándose."""
    m = Marco(-62, -4, 62, 92); d0 = lambda p: p
    def tambor(p):
        q = p - v(0, 52, 0); a = np.abs(np.sqrt(q[:, 1] ** 2 + q[:, 2] ** 2) - 24) - 1.6; return np.maximum(np.maximum(a, q[:, 1] - 1), np.abs(q[:, 0]) - 50) * .85
    def fondo(p):
        q = p - v(0, 52, 0); return np.maximum(np.maximum(np.sqrt(q[:, 1] ** 2 + q[:, 2] ** 2) - 24, q[:, 1] - 1), 48.5 - np.abs(q[:, 0])) * .85
    P = [Prim(tambor, v(0, 40, 0), 58, lambda p: ('fierro', (1 + .3 * ruido(p, .16, 2)).astype(F)), 'tam', 1), caja(v(0, 40, 26), (.1, .1, .1), .05, 'fierro', 'tam', 1)]
    P += [Prim(lambda p, s=s: np.maximum(np.maximum(np.sqrt((p[:, 1] - 52) ** 2 + p[:, 2] ** 2) - 25.4, p[:, 1] - 53), np.abs(p[:, 0] - s * 49.5) - 1.6) * .9, v(s * 49.5, 42, 0), 27, 'fierro', f'ta{s}', 1) for s in (1, -1)]
    P += [cono(v(s * 40, 34, z), v(s * 50, -2, z * 1.4), 2.6, 2.4, 'fierro', f'pt{s}{z}', 1) for s in (1, -1) for z in (12, -12)]
    P += [cono(v(-52, 55, z), v(52, 55, z), 1., 1., 'olla', f'r{z}', .5) for z in (22, 11, 0, -11, -22)] + [cono(v(x, 56, 23), v(x, 56, -23), .9, .9, 'olla', f'rx{x}', .5) for x in range(-48, 50, 8)]
    r = np.random.RandomState(5)
    for i, x in enumerate((-38, -25, -13)): P += SIN([cono(v(x, 60, 12), v(x + 4, 60, -9), 3.6, 3.4, 'carne', f'lo{i}', 1)])
    P += [elip(v(8, 60.5, 6), (12, 3.8, 9), 'carne', 'bi', 2), elip(v(15, 61, -4), (9, 3.4, 8), 'carne', 'bi', 2), elip(v(36, 60.5, 3), (9.5, 3.6, 8), 'masa', 'pa', 1), elip(v(39, 63, -6), (8, 3.6, 7), 'masa', 'pb', 1)]
    m.vol(SIN(P)); m.noche([(0, 62, 34, 1.5, (1.5, .62, .22)), (0, 0, 40, .5, (1.4, .6, .25))])
    def f(d, p, k):
        for i in range(70):
            x, y = r.uniform(-46, 46), 52.2 + r.uniform(-1.2, 1.4); e = r.uniform(.8, 2.4) * k; X, Y = p(x, y); d.ellipse((X - e, Y - e * .7, X + e, Y + e * .7), fill=r.choice(['#ff7a1e', '#ffb03a', '#ffdf86', '#d8430f']))
    m.dibujo(f); return m.brillo([(x, 54) for x in range(-40, 41, 16)], 17, (255, 120, 40), .5)


def arco():
    """El arco de la Gran Fonda Gran: dos torres de palos, ramas y el letrero grande."""
    m = Marco(-205, -6, 205, 312); P = []
    for s in (1, -1):
        for i, (dx, dz) in enumerate(((-13, 0), (0, 9), (13, 0))): P.append(cono(v(s * 156 + dx, -2, dz), v(s * 154 + dx * .9, 262, dz), 7.6, 6.4, 'tronco', f't{s}{i}', 1))
        for y in (34, 108, 182): P.append(caja(v(s * 155, y, 6), (23, 3.4, 13), 2.4, 'saco', f'am{s}{y}', 1))
        P += barril(s * 178, 21, 26, 15, 21, f'bz{s}')
    def letrero(p):
        q = p - v(0, 226, 14); x, y = q[:, 0], q[:, 1]; n = np.full(len(p), 'tablaroja', object); t = np.ones(len(p), F) * (1 + .1 * ruido(p * v(.14, 1, 1), .5, 1)); marco = (np.abs(x) > 176) | (np.abs(y) > 33); n[marco] = 'bronce'
        t[(np.abs(np.abs(x) - 176) < .8) & (np.abs(y) < 33)] = .4; t[(np.abs(np.abs(y) - 33) < .8) & (np.abs(x) < 176)] = .4; return n.astype(str), t
    P.append(caja(v(0, 226, 14), (184, 41, 6), 3, letrero, 'let', 1)); P.append(cono(v(-190, 274, 6), v(190, 274, 6), 6, 6, 'tronco', 'vi', 1))
    m.vol(SIN(P, lambda p: .2 * ruido(p, .45, 1)))
    def f(d, p, k):
        f1 = ImageFont.truetype(RAIZ + '/assets/bungee.ttf', int(33.5 * k)); x, y = p(0, 226)
        for dx, dy, c in ((3, 4, '#3a0710'), (0, 0, '#fff0cf')): d.text((x + dx * k, y + dy * k), 'GRAN FONDA GRAN', font=f1, fill=c, anchor='mm', stroke_width=int(1.5 * k), stroke_fill='#25060d' if not dx else c)
    m.dibujo(f)
    r = np.random.RandomState(2)
    m.hojas([(x + r.normal(0, 4), 282 + r.normal(0, 4), 19) for x in range(-184, 190, 20)], 17, 21, .2); m.hojas([(x + r.normal(0, 3), 270 + r.normal(0, 3), 9) for x in range(-190, 195, 14)], 13, 22, 1.1)
    for s in (1, -1): m.hojas([(s * 155 + r.normal(0, 8), y, 14) for y in (150, 168, 184)], 14, 23 + s, 1.)
    am = [(x, y) for y, xs in ((263, range(-172, 173, 23)), (190, range(-172, 173, 23))) for x in xs]
    m.noche([(0, 240, 150, .8), (-140, 226, 90, .35), (140, 226, 90, .35), (-155, 60, 70, .55), (155, 60, 70, .55)], (.56, .48, .8))
    for y in (263, 190): ampolletas(m, [(x, y) for x in range(-172, 173, 23)], 2.7)
    return m.brillo([(x, y - 3) for x, y in am], 12, a=.45)


def rueda18():
    """La rueda de la fortuna, detenida, con las luces prendidas."""
    m = Marco(-150, -4, 150, 296, 1.2); c = v(0, 160, 0); P = []
    for z in (9, -9): P += [aro(c + v(0, 0, z), 116, 2.4, 'tablablanca', f'a{z}', 1), aro(c + v(0, 0, z), 66, 1.8, 'tablaroja', f'b{z}', 1)]
    for i in range(12):
        a = i * np.pi / 6 + .13; u = v(np.cos(a), np.sin(a), 0)
        P += [cono(c + v(0, 0, 9), c + u * 116 + v(0, 0, 9), 1.9, 1.5, 'tablablanca' if i % 2 else 'tablaroja', f'r{i}', .8), cono(c + v(0, 0, -9), c + u * 116 + v(0, 0, -9), 1.6, 1.4, 'fierro', f's{i}', .8)]
        q = c + u * 118; col = ['tablaroja', 'bronce', 'tablaazul', 'tablablanca'][i % 4]
        P += [caja(q + v(0, -15, 0), (11, 7, 10), 3, col, f'c{i}', 1), cono(q, q + v(-9, -9, 0), 1., 1., 'fierro', f'd{i}', .5), cono(q, q + v(9, -9, 0), 1., 1., 'fierro', f'd{i}', .5), elip(q + v(0, 1, 0), (13, 5, 12), col, f'e{i}', 1)]
    P += [rueda(c, 13, 13, 2, 'bronce', 'eje', 1)] + [cono(c + v(0, 0, z * 14), v(s * 62, -4, z * 20), 4.4, 5.6, 'tablaazul', f'p{s}{z}', 1) for s in (1, -1) for z in (1, -1)] + [caja(v(0, 40, 14), (50, 2.6, 3), 1, 'tablaazul', 'tr', 1)]
    m.vol(SIN(P)); L = [(116 * np.cos(i * np.pi / 18), 160 + 116 * np.sin(i * np.pi / 18)) for i in range(36)] + [(66 * np.cos(i * np.pi / 10), 160 + 66 * np.sin(i * np.pi / 10)) for i in range(20)]
    m.noche([(0, 160, 120, .55), (0, 160, 40, .7)], (.42, .36, .72))
    def f(d, p, k):
        for i, (x, y) in enumerate(L):
            q = p(x, y); e = 2. * k; c = '#ffe08a' if i % 3 else '#ff7d6b'; d.ellipse((q[0] - e, q[1] - e, q[0] + e, q[1] + e), fill=c)
    m.dibujo(f); return m.brillo(L, 9, a=.45)


def eucalipto(i=0):
    """Tronco alto que se descascara y ramas que cuelgan. Alto como toda la pantalla."""
    m = Marco(-130, -6, 130, 392, 1.4); r = np.random.RandomState(40 + i); s = 1 - 2 * (i % 2)
    def corteza(p):
        n = np.full(len(p), 'tablavieja', object); k = ruido(p * v(1, .16, 1), .34, 1); n[k > .22] = 'saco'; n[k < -.36] = 'tronco'; return n.astype(str), (1 + .16 * ruido(p * v(1, .1, 1), .9, 2)).astype(F)
    T = [v(0, -8, 0), v(4 * s, 90, 0), v(-5 * s, 190, 0), v(8 * s, 290, 0), v(2 * s, 372, 0)]; R = [17, 12.5, 10, 7.6, 4]
    P = [cono(a, b, ra, rb, corteza, 't', 6) for a, b, ra, rb in zip(T, T[1:], R, R[1:])] + [cono(v(0, 4, 0), v(x, -8, z), 11, 6, corteza, 't', 8) for x, z in ((24, 6), (-25, 4))]
    B = [(T[2], v(-64 * s, 262, 4)), (T[2] + v(3, 40, 0), v(66 * s, 296, -4)), (T[3], v(-52 * s, 352, 0)), (T[3], v(60 * s, 362, 0))]
    P += [cono(a, b, 6, 3, corteza, 't', 5) for a, b in B]; m.vol(P, pliegue=lambda p: .45 * ruido(p * v(1, .2, 1), .55, 1))
    c = []
    for a, b in B + [(T[3], T[4] + v(0, 6, 0)), (T[2], T[3])]:
        for t in (.62, .85, 1.05) if b is not T[3] else (.7,):
            q = a + (b - a) * t
            for _ in range(3): x, y = q[0] + r.normal(0, 17), q[1] + r.normal(10, 9); c.append((x, y, r.uniform(13, 21))); c += [(x + r.normal(0, 5), y - 17 - 11 * j, 9.5 - 2 * j) for j in range(r.randint(1, 4))]
    m.hojas(c, 18, 60 + i, 1.7); return m.noche([(0, 20, 90, .55), (0, 200, 200, .22)], (.46, .4, .76))


def reja():
    """Reja del parque: un tramo de 160 que se repite."""
    m = Marco(-84, -4, 84, 104); P = [caja(v(-80, 48, 0), (9, 50, 9), 1.4, lambda p: ('ladrillo', np.where((np.abs(p[:, 1] % 9) < .7) | (np.abs((p[:, 0] + (np.floor(p[:, 1] / 9) % 2) * 9) % 18) < .6), .45, 1.).astype(F)), 'pi', 1), caja(v(-80, 101, 0), (11.5, 3, 11.5), 1.4, 'concreto', 'pc', 1), caja(v(6, 9, 0), (80, 11, 6), 1.4, 'concreto', 'zo', 1)]
    for x in range(-60, 85, 11): P += [cono(v(x, 18, 0), v(x, 82, 0), 1.5, 1.5, 'fierro', 'b', .6), cono(v(x, 82, 0), v(x, 92, 0), 2.7, .3, 'fierro', 'b', .8)]
    P += [caja(v(6, y, 0), (80, 1.7, 1.7), .6, 'fierro', 'b', .6) for y in (28, 74)]; m.vol(SIN(P)); return m.noche([(-20, 110, 90, .45)], (.52, .45, .8))


def porton():
    """La entrada al Parque O'Higgins: dos pilares de piedra y el nombre."""
    m = Marco(-190, -4, 190, 262); P = []
    pie = lambda p: ('concreto', np.where((np.abs((p[:, 1] + 3) % 22) < .9) | (np.abs((p[:, 0] + (np.floor((p[:, 1] + 3) / 22) % 2) * 13) % 26) < .8), .5, 1 + .16 * ruido(p, .13, 1)).astype(F))
    for s in (1, -1): P += [caja(v(s * 152, 96, 0), (27, 98, 20), 2, pie, f'p{s}', 1), caja(v(s * 152, 8, 0), (32, 12, 25), 2, 'concreto', f'z{s}', 1), caja(v(s * 152, 196, 0), (33, 5, 26), 2, 'concreto', f'c{s}', 1), elip(v(s * 152, 215, 0), (14, 14, 14), 'ampolleta', f'l{s}', 1), cono(v(s * 152, 198, 0), v(s * 152, 204, 0), 6, 6, 'fierro', f'lb{s}', 1)]
    def arcoh(p): q = p - v(0, 60, 0); r = np.sqrt((q[:, 0] * .92) ** 2 + (q[:, 1] * 1.) ** 2); return np.maximum(np.maximum(np.abs(np.abs(r - 153) - 15) - 2.2, np.abs(q[:, 2]) - 3), 60 - q[:, 1]) * .8
    P.append(Prim(arcoh, v(0, 150, 0), 190, 'fierro', 'ar', 1)); m.vol(SIN(P))
    def f(d, p, k):
        f1 = ImageFont.truetype(RAIZ + '/assets/bungee.ttf', int(21 * k)); T = "PARQUE O'HIGGINS"; w = [f1.getlength(c) for c in T]; tot = sum(w); a = np.pi / 2 + tot / 2 / (153 * k)
        for c, l in zip(T, w):
            a -= l / 2 / (153 * k); g = Image.new('RGBA', (int(40 * k),) * 2, (0, 0, 0, 0)); D = ImageDraw.Draw(g)
            D.text((20 * k, 20 * k), c, font=f1, fill='#ffe3a0', anchor='mm', stroke_width=int(1.6 * k), stroke_fill='#1a1020'); g = g.rotate(np.degrees(a) - 90, resample=3); X, Y = p(153 * np.cos(a) / .92, 60 + 153 * np.sin(a)); d._image.alpha_composite(g, (int(X - 20 * k), int(Y - 20 * k))); a -= l / 2 / (153 * k)
    m.dibujo(f); return m.noche([(-152, 215, 52, 1.1), (152, 215, 52, 1.1), (0, 214, 80, .35)], (.56, .48, .8)).brillo([(-152, 215), (152, 215)], 44, a=.6)


def metro():
    """La salida de la estación: la escalera que sube desde la luz fría, dos muros, el techo y el nombre."""
    m = Marco(-160, -6, 160, 176); P = []
    for i in range(7): P.append(caja(v(0, 5 + i * 0, -4 - i * 9), (92, 5, 5), .8, 'concreto', f'e{i}', 1))
    muro = lambda p: ('concreto', np.where((np.abs((p[:, 1] - 2) % 27) < .8) | (np.abs((p[:, 0] + (np.floor((p[:, 1] - 2) / 27) % 2) * 15) % 30) < .7), .55, 1 + .15 * ruido(p, .12, 1)).astype(F))
    for s in (1, -1): P += [caja(v(s * 122, 38, 0), (30, 42, 26), 2, muro, f'm{s}', 1), caja(v(s * 122, 81, 0), (33, 3.4, 29), 1.6, 'concreto', f'c{s}', 1), cono(v(s * 134, 82, 0), v(s * 134, 132, 0), 4.4, 4.4, 'olla', f'co{s}', 1)]
    azulejo = lambda p: ('olla', np.where((np.abs(p[:, 0] % 14) < .7) | (np.abs(p[:, 1] % 14) < .7), .6, 1.).astype(F))
    P += [caja(v(0, 62, -70), (94, 66, 3), 1, azulejo, 'fo', 1), caja(v(0, 146, -4), (152, 15, 34), 3, 'tablaazul', 'te', 1), caja(v(0, 129, -4), (146, 2.4, 30), 1, 'olla', 'tb', 1)]
    for s in (1, -1): P += [cono(v(s * 88, 40, 14), v(s * 74, 52, -50), 2.4, 2.2, 'olla', f'pa{s}', 1), cono(v(s * 88, 4, 14), v(s * 88, 40, 14), 2.4, 2.4, 'olla', f'pa{s}', 1)]
    m.vol(SIN(P))
    def f(d, p, k):
        f1 = ImageFont.truetype(RAIZ + '/assets/bungee.ttf', int(15.5 * k)); x, y = p(12, 146); d.text((x, y), "PARQUE O'HIGGINS", font=f1, fill='#fff6e2', anchor='mm', stroke_width=int(.8 * k), stroke_fill='#0b1238')
        for i in range(3): X, Y = p(-116 + i * 12, 146); e = 8.4 * k; d.polygon([(X, Y - e), (X + e * .72, Y), (X, Y + e), (X - e * .72, Y)], fill='#e0323a', outline='#3a0710')
    m.dibujo(f)
    m.noche([(0, 60, 62, 1.35, (.8, 1.0, 1.1)), (0, 146, 110, .55, (1., .95, 1.)), (0, 0, 60, .4, (.7, .95, 1.1))], (.5, .44, .78))
    def g(d, p, k): d.rounded_rectangle((*p(-60, 125.6), *p(60, 122.4)), 2 * k, fill='#f4fdff')
    return m.dibujo(g).brillo([(x, 123) for x in range(-54, 55, 12)], 26, (170, 225, 255), .5)


def banca():
    """Una banca de plaza, volcada."""
    m = Marco(-64, -4, 64, 66); R = giro(0, 0, 0) @ giro(0, 74, 0); A = lambda x, y, z: v(0, 26, 0) + R @ v(x, y, z); P = []
    for i in range(4): P.append(caja(A(0, 0, -14 + i * 9), (52, 1.8, 3.6), .8, 'tabla', f's{i}', 1, R))
    for i in range(3): P.append(caja(A(0, 12 + i * 10, -20), (52, 3.6, 1.6), .8, 'tabla', f'e{i}', 1, R))
    for s in (1, -1): P += [cono(A(s * 42, -2, -18), A(s * 42, 38, -21), 2.6, 2.2, 'fierro', f'f{s}', 1), cono(A(s * 42, -2, -18), A(s * 42, -3, 18), 2.6, 2.6, 'fierro', f'f{s}', 1), cono(A(s * 42, -2, 14), A(s * 42, -24, 17), 2.6, 2.2, 'fierro', f'f{s}', 1), cono(A(s * 42, -2, -14), A(s * 42, -24, -18), 2.6, 2.2, 'fierro', f'f{s}', 1)]
    m.vol(SIN(P)); return m.noche([(10, 60, 60, .8)], (.52, .45, .78))


PIEZAS = {**{'ramada-' + t: (lambda t=t: ramada(t)) for t in ('cocina', 'barra', 'volantin')}, 'parrilla': parrilla, 'arco': arco, 'rueda': rueda18, 'arbol0': eucalipto, 'arbol1': lambda: eucalipto(1), 'reja': reja, 'porton': porton, 'metro': metro, 'banca': banca}
def poste():
    """Poste de palo con el farol de la feria: sostiene las ampolletas y tapa la unión entre dos lugares."""
    m = Marco(-30, -6, 30, 336); P = [cono(v(0, -4, 0), v(-1, 322, 0), 7, 5, 'tronco', 'p', 2), cono(v(-20, 306, 0), v(20, 306, 0), 3.4, 3.4, 'tronco', 'b', 1)] + [caja(v(0, y, 0), (8.6, 3, 8.6), 2, 'saco', f's{y}', 1) for y in (40, 300)]
    P += [caja(v(0, 172, 4), (13, 19, 2), 1.4, 'tablaroja', 'ca', 1)]; m.vol(SIN(P, lambda p: .25 * ruido(p, .5, 1)))
    def f(d, p, k): volantin(d, p, k, 0, 172, 9, 0)
    m.dibujo(f); return m.noche([(0, 306, 60, .9), (0, 60, 80, .35)], (.5, .44, .76))


def suelto(c):
    """Volantín con su cola, para el cielo o enredado en un cable."""
    m = Marco(-24, -74, 24, 26, 1.6); return m.dibujo(lambda d, p, k: volantin(d, p, k, 0, 0, 20, c, .12, 9)).noche([(0, 0, 40, .35)], (.72, .62, .86))


def guirnalda():
    """Banderines entre dos puntos: 320 de ancho, se repite."""
    m = Marco(0, -46, 320, 2, 1.6); T = np.linspace(0, 1, 33); y = lambda t: -4 - 26 * 4 * t * (1 - t) * .62
    def f(d, p, k):
        d.line([p(t * 320, y(t)) for t in T], fill='#0d0a18', width=int(1.6 * k))
        for i in range(17):
            t = (i + .5) / 17; x = t * 320; Y = y(t); c = ['#cf2446', '#fff3da', '#2a4fb0'][i % 3]; o = ['#8d1630', '#c4b2b4', '#1b3478'][i % 3]
            d.polygon([p(x - 9.6, Y + 1), p(x + 9.6, Y + 1), p(x, Y - 20.5)], fill='#0d0a18'); d.polygon([p(x - 7.8, Y - .6), p(x + 7.8, Y - .6), p(x, Y - 17.6)], fill=c); d.polygon([p(x + 1.5, Y - .6), p(x + 7.8, Y - .6), p(x, Y - 17.6)], fill=o)
    return m.dibujo(f).noche([(160, -30, 160, .3)], (.7, .6, .86))


PIEZAS.update(poste=poste, guirnalda=guirnalda, **{f'vol{c}': (lambda c=c: suelto(c)) for c in range(4)})
if __name__ == '__main__':
    dest = sys.argv[-1]; quienes = sys.argv[1:-1] or list(PIEZAS)
    for n in quienes: m = PIEZAS[n](); m.im.save(os.path.join(dest, n + '.png')); print(n, m.im.size, m.r)
