#!/usr/bin/env python3
"""Lo que lanzan La Tía Evelyn, El Boris y Tatán (B144): madejas de lana, churrascos italianos y fajos de billetes.
    python3 objetos.py muestra salida.png [nombre ...]     mira las piezas, grandes
    python3 objetos.py juego                               escribe assets/poderes-01.webp y la tabla de game/poderes.js
PROVISIONAL: los reemplaza la fase 6 del encargo nº 5 (`tiaevelyn/madeja`, `elboris/churrasco`, `tatan/fajo`). Mismo pintor que el casco. El billete es inventado:
morado o verde, con un copihue y un 18, sin retrato ni banco."""
import os, re, sys
from multiprocessing import Pool
A = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.abspath(A + '/../../..'); sys.path.insert(0, A + '/../refuerzos')
from pintor import *
ESC = 2.2
rampa('lila', ['#2a2468', '#4a43a6', '#7772e2', '#a3a0ff', '#d9d7ff'], .12); rampa('rosada', ['#5a1147', '#972370', '#d5489d', '#f585c4', '#ffc9e6'], .12); rampa('calipso', ['#0b3f52', '#14708a', '#2ea9bd', '#74d8dd', '#c9f8f2'], .12)
rampa('corteza', ['#6a3210', '#a45a1c', '#d98f35', '#f3bd62', '#ffe3a2'], .22, 16); rampa('miga', ['#a57a4a', '#d2a970', '#f0d29c', '#fbe8c0', '#fff8e2'], .05)
rampa('palta', ['#2f5210', '#4f8119', '#7fb52c', '#aedb52', '#dcf596'], .55, 18); rampa('mayo', ['#a9a08c', '#d9d1bb', '#f5efdc', '#fffbee', '#ffffff'], .8, 22); rampa('tomate', ['#5c0a0c', '#9c1614', '#d92c20', '#f5563a', '#ff9a78'], .7, 20)
rampa('carne', ['#2c0d09', '#571b10', '#87321a', '#b5532a', '#df8347'], .4, 16)
rampa('verdeb', ['#14452f', '#23714a', '#3da06a', '#83d39c', '#d3fbdc'], .05); rampa('moradob', ['#2f1658', '#50298a', '#7c4cc0', '#b18ae6', '#e6d3ff'], .05); rampa('papel', ['#7d7466', '#b6ab95', '#e2d8bf', '#f8f1dd', '#ffffff'], .05); rampa('copihue', ['#6e0c22', '#a81a38', '#dc3355', '#f7718a', '#ffb9c4'], .1)

EJES = [uni(v(*e)) for e in ((.2, 1, .1), (1, .25, .5), (-.55, .5, .85), (.7, -.65, .45), (.05, .35, -1), (-.9, -.35, .3))]


def madeja(col, g):
    """Un ovillo: seis pasadas de hebra cruzadas. `g`: cuánto ha rodado, en grados."""
    R = giro(24, 14, 0); R = giro(0, 0, -g) @ R; r = 16.

    def cual(p):
        q = p @ R; w = np.zeros(len(p), np.int32); s = q @ EJES[0]
        for j, e in enumerate(EJES[1:], 1): c = q @ e; m = np.abs(c - (j % 3 - 1) * 2.5) < 5.6; w[m] = j; s = np.where(m, c, s)
        return w, s

    def m(p):
        w, s = cual(p); f = (s * .52) % 1; t = np.where(f < .2, .62, 1.) * (1 + .07 * np.sin(w * 2.4)); return np.full(len(p), col), t.astype(F)

    def rel(p): w, s = cual(p); return -.55 * np.abs(np.sin(s * .52 * np.pi)) - .22 * w * .5
    P = [elip(v(0, 0, 0), (r, r, r), m, 'm', 1)]; P[0].rel = rel
    return P


def _onda(c, R, rx, rz, alto, mat, g, n, vuelo, s=0.):
    """Una capa de relleno: chata, con el borde ondulado que asoma del pan."""
    def d(p):
        q = (p - c) @ R; a = np.arctan2(q[:, 2] / rz, q[:, 0] / rx); k = np.sqrt((q[:, 0] / rx) ** 2 + (q[:, 2] / rz) ** 2) - 1 - vuelo * np.sin(a * n + s); y = np.abs(q[:, 1] - 1.1 * np.sin(a * n * .7 + s)) - alto
        h = np.maximum(k * min(rx, rz), 0); return (np.sqrt(h * h + np.maximum(y, 0) ** 2) + np.minimum(np.maximum(k * min(rx, rz), y), 0) - 1.1) * .62
    return Prim(d, c, max(rx, rz) * (1 + vuelo) + alto + 2, mat, g, 1.)


def _pan(R, c, arriba):
    """Media marraqueta: dos lomos con su surco. Por dentro, miga."""
    def m(p):
        q = (p - c) @ R; y = q[:, 1] * (1 if arriba else -1); n = np.where(y < .9, 'miga', 'corteza'); t = np.ones(len(p), F); t *= 1 + .1 * ruido(q, .35, 1); t[(np.abs(q[:, 0]) < 1.3) & (y > 3)] = .66
        for x in (-11, 11): u = (q[:, 0] - x) * .8 + q[:, 2] * .5; t[(np.abs(u) < .8) & (y > 5.6)] = 1.28
        return n, t.astype(F)
    s = 1 if arriba else -1; L = []
    for x in (-10.4, 10.4):
        e = elip(c + R @ v(x, 0, 0), (13.6, 10.4 if arriba else 7.6, 12.6), m, 'pa' if arriba else 'pb', 3.2, R); d0 = e.d; e.d = lambda p, d0=d0: np.maximum(d0(p), -((p - c) @ R)[:, 1] * s); L.append(e)
    return L


def churrasco(g, R=None):
    """Marraqueta, carne, tomate, palta y mayo. `g`: cuánto ha girado."""
    R = giro(16, 20, -g) if R is None else R; A_ = lambda *a: R @ v(*a)
    return _pan(R, A_(0, 4.6, 0), True) + _pan(R, A_(0, -5.4, 0), False) + [
        _onda(A_(0, -4.2, 0), R, 24.5, 13.2, 1., 'carne', 'c', 7, .05), _onda(A_(0, -1.4, 0), R, 24., 13.4, .8, 'tomate', 't', 5, .07, 1.), _onda(A_(0, 1.3, 0), R, 25.2, 14., 1.1, 'palta', 'p', 9, .08, 2.), _onda(A_(0, 4.1, 0), R, 24.6, 13.8, .8, 'mayo', 'y', 8, .09, .5)]


def _cara_billete(x, z, col, w, h):
    """El dibujo del billete en su plano: marco, copihue al medio y dos óvalos claros. Devuelve materiales y tinte."""
    n = np.full(len(x), col, object); t = np.ones(len(x), F); ax, az = np.abs(x) / w, np.abs(z) / h
    t[(np.maximum(ax, az) > .74) & (np.maximum(ax, az) < .84)] = 1.4; t[np.maximum(ax, az) > .9] = .8; o = (x / (w * .4)) ** 2 + (z / (h * .62)) ** 2; n[o < 1] = 'papel'; t[(o > 1) & (o < 1.35)] = .6
    for dx, dz, a, b in ((0, .12, .15, .4), (-.13, -.02, .1, .34), (.13, -.02, .1, .34)): n[((x / w - dx) / a) ** 2 + ((z / h - dz) / b) ** 2 < 1] = 'copihue'
    for s in (1, -1): n[((x / w - s * .62) / .12) ** 2 + ((z / h + s * .42) / .26) ** 2 < 1] = 'papel'
    return n.astype(str), t


def fajo(g, col='verdeb'):
    """Un fajo con su huincha de papel, dando vueltas en el aire."""
    R = giro(28 + g * .4, 48 + 26 * np.sin(np.radians(g)), -g); w, h, k = 16.5, 9., 4.6

    def m(p):
        q = p @ R; x, y, z = q.T; n, t = _cara_billete(x, z, col, w, h); lado = np.abs(y) < k - .7; n = n.astype(object); n[lado] = 'papel'; t = np.where(lado, np.where((y * 1.35) % 1 < .34, .66, 1.), t)
        c = np.abs(x) < 3.3; n[c] = 'copihue'; t[c] = np.where(np.abs(np.abs(x[c]) - 2.5) < .3, 1.45, 1.); return n.astype(str), t.astype(F)
    return [caja(v(0, 0, 0), (w, k, h), 1., m, 'f', 1, R)]


def billete(i, col='verdeb'):
    """Un billete suelto que cae planeando: la hoja va curvada."""
    R = giro(*[(20, 62, -14), (-34, 38, 22), (64, 30, 62), (10, 74, 96), (-50, 52, 130)][i]); w, h = 13., 7.2; c = [1, -1, .8, -.9, 1][i]

    def d(p):
        q = p @ R; y = q[:, 1] - c * (3.2 * np.sin(q[:, 0] / w * 2.1) + .02 * q[:, 0] ** 2 - 1.2); a = np.stack([np.abs(q[:, 0]) - w, np.abs(y) - .35, np.abs(q[:, 2]) - h], 1)
        return (np.sqrt((np.maximum(a, 0) ** 2).sum(1)) + np.minimum(a.max(1), 0) - .25) * .55
    return [Prim(d, v(0, 0, 0), 17.5, lambda p: _cara_billete((p @ R)[:, 0], (p @ R)[:, 2], col, w, h), 'b', 1)]


def suelto(q):
    """Lo que queda cuando el churrasco revienta."""
    if q in ('panA', 'panB'): R = giro(20, 34 if q == 'panA' else -30, 24 if q == 'panA' else -16); return _pan(R, v(0, -3 if q == 'panA' else 3, 0), q == 'panA')
    if q == 'tomate':
        R = giro(20, 58, 10)
        def m(p): u = p @ R; r = np.hypot(u[:, 0], u[:, 2]); a = np.arctan2(u[:, 2], u[:, 0]) * 5 / (2 * np.pi) % 1; n = np.where((r < 6.6) & (r > 2.2) & (np.abs(a - .5) < .32), 'corteza', 'tomate'); return n, np.where((r < 6.6) & (r > 2.2) & (np.abs(a - .5) < .32), 1.05, 1.).astype(F)
        return [rueda(v(0, 0, 0), 9.4, 1.5, .8, m, 't', 1, R @ giro(0, 90, 0))]
    c = 'palta' if q == 'palta' else 'mayo'; r = np.random.RandomState(3 if q == 'palta' else 8)
    P = [elip(v(0, 0, 0), (8.2, 6.4, 5.), c, 'g', 4)] + [elip(v(np.cos(a) * 7.4, np.sin(a) * 5.8, r.uniform(-1, 1)), (s, s * .85, s * .8), c, 'g', 3.4) for a, s in zip(np.arange(6) * 1.05 + r.uniform(0, 1), r.uniform(2.1, 4.1, 6))]
    return P


def lista():
    L = [(f'madeja{c}', (lambda col, g: lambda: madeja(col, g))(col, k * 45), 19) for c, col in enumerate(('lila', 'rosada', 'calipso')) for k in range(8)]
    L += [('churrasco', (lambda g: lambda: churrasco(g))(k * 45), 31) for k in range(8)] + [(f'fajo{c}', (lambda g, col: lambda: fajo(g, col))(k * 60, col), 22) for c, col in enumerate(('verdeb', 'moradob')) for k in range(6)]
    L += [(f'billete{c}', (lambda i, col: lambda: billete(i, col))(i, col), 19) for c, col in enumerate(('verdeb', 'moradob')) for i in range(5)]
    return L + [('suelto', (lambda q: lambda: suelto(q))(q), 26 if q[0:3] == 'pan' else 16) for q in ('panA', 'panB', 'tomate', 'palta', 'mayo')]


def uno(i):
    n, f, r = lista()[i]; im = pinta(f(), -r, -r, r, r, ESC, 2, contorno=1.5); return n, r, im


def juego():
    with Pool(4) as po: T = po.map(uno, range(len(lista())))
    P = []; ancho = 1010; x = y = alto = 0                                    # estantes simples: todo es chico y parecido
    for n, r, im in T:
        b = im.getbbox(); c = im.crop(b); w, h = c.size
        if x + w > ancho: x = 0; y += alto + 2; alto = 0
        P.append((n, x, y, w, h, b[0] / ESC - r, b[1] / ESC - r, c)); x += w + 2; alto = max(alto, h)
    W = Image.new('RGBA', (ancho, y + alto)); D = {}
    for n, x, y, w, h, x0, y0, c in P: W.paste(c, (x, y)); D.setdefault(n, []).append([x, y, w, h, round(x0, 1), round(y0, 1)])
    s = RAIZ + '/assets/poderes-01.webp'; W.save(s, quality=88, method=6); print(W.size, os.path.getsize(s) // 1024, 'KB')
    j = RAIZ + '/game/poderes.js'
    if os.path.exists(j):
        t = open(j, encoding='utf-8').read(); q = '/*objetos*/const T={' + ','.join(k + ':' + str(v_).replace(' ', '') for k, v_ in D.items()) + '};/*fin*/'
        t, k = re.subn(r'/\*objetos\*/.*?/\*fin\*/', lambda m: q, t, flags=re.S); assert k == 1; open(j, 'w', encoding='utf-8').write(t)
    else: print(D)


if __name__ == '__main__':
    if sys.argv[1:2] == ['juego']: juego(); sys.exit()
    L = [i for i, q in enumerate(lista()) if len(sys.argv) < 4 or any(q[0].startswith(a) for a in sys.argv[3:])]
    with Pool(4) as po: T = po.map(uno, L)
    n = 8; c = 200; W = Image.new('RGB', (n * c, (len(T) + n - 1) // n * c), (92, 74, 118))
    for i, (_, r, im) in enumerate(T): k = c / 62 / ESC; j = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS); W.paste(j, (i % n * c + (c - j.width) // 2, i // n * c + (c - j.height) // 2), j)
    W.save(sys.argv[2])
