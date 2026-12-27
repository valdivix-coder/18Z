#!/usr/bin/env python3
"""Lo que lanzan La Tía Evelyn, El Boris y Tatán (B144 y B145): madejas de lana, bonsáis de ciprés y fajos de billetes.
    python3 objetos.py muestra salida.png [nombre ...]     mira las piezas, grandes
    python3 objetos.py juego                               escribe assets/poderes-01.webp y la tabla de game/poderes.js
PROVISIONAL: los reemplaza la fase 6 del encargo nº 5 (`tiaevelyn/madeja`, `elboris/bonsai` y `elboris/cipres`, `tatan/fajo`). Mismo pintor que el casco. El billete es inventado:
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


rampa('cipres', ['#06201c', '#0f3b2c', '#1f5c3a', '#418544', '#8dbb58'], .0); rampa('cipresc', ['#0c2f22', '#1b5234', '#357a40', '#66a84a', '#b9d86a'], .0)
rampa('corteza', ['#21100d', '#472519', '#754326', '#a56a3b', '#d6a062'], .05); rampa('greda', ['#4b160f', '#8a2f1a', '#c65430', '#ea8450', '#ffc08a'], .55, 18); rampa('esmalte', ['#0d2448', '#173f7c', '#2a68b8', '#5b9be0', '#c4e2ff'], .9, 20)
rampa('tierra', ['#1c0f0c', '#38201a', '#58372a', '#7c5540', '#a57b5c'], .0)


def _copa(P, c, r, g, claro=False, R=None):
    """Una almohada de follaje de ciprés: chata, de borde picado, más clara donde da el sol."""
    mat = 'cipresc' if claro else 'cipres'

    def m(p): n = ruido(p, .55, 3); return np.where(n > (.12 if claro else .42), 'cipresc', 'cipres'), (1 + .16 * ruido(p, 1.3, 0)).astype(F)
    q = elip(c, r, m, g, 2.4, R); d0 = q.d; e = min(1.9, .16 * min(r)); q.d = lambda p: (d0(p) + e * ruido(p, 2.6 / min(r) + .16, 1) + .8 * e * ruido(p, .62, 2)) * .72; q.r += 3; q.rel = lambda p: 1.05 * ruido(p, .42, 1) + .75 * ruido(p, 1.05, 2); P.append(q)


def _tronco(P, pts, r0, r1, g='tr', k=2.):
    n = len(pts) - 1
    for i in range(n):
        q = cono(v(*pts[i]), v(*pts[i + 1]), r0 + (r1 - r0) * i / n, r0 + (r1 - r0) * (i + 1) / n, 'corteza', g, k); q.rel = lambda p: .55 * ruido(p * np.array([1., .25, 1.], F), .9, 1); P.append(q)


def bonsai(g):
    """El ciprés en chico, peinado por el viento de Magallanes, en su macetero esmaltado. `g`: cuánto ha girado."""
    Q = giro(20, 14, 0); G = giro(0, 0, -g); P = []; A_ = lambda *a: v(*a)
    P += [rueda(A_(0, -15.5, 0), 12.6, 4.6, 1.6, 'esmalte', 'ma', 1, giro(0, 90, 0)), rueda(A_(0, -11.2, 0), 14.2, 1.7, 1.2, 'esmalte', 'ma2', 1, giro(0, 90, 0)), rueda(A_(0, -10.2, 0), 11.8, 1.5, 1.2, 'tierra', 'ti', 1, giro(0, 90, 0))]
    for s in (1, -1): P.append(caja(A_(s * 7.5, -21, 3), (2.4, 1.6, 3.2), .8, 'esmalte', 'pa', 1))
    for q in P: q.rel = 0
    _tronco(P, [(-2, -10, 0), (-4.5, -4, 1), (-1.5, 1.5, 0), (4.5, 6, 0), (8, 11, -1)], 3.6, 1.7); _tronco(P, [(-2, 0, 0), (-8, 4, 2)], 2., 1.2); _tronco(P, [(3, 5, 0), (12, 4.5, 3)], 1.9, 1.1)
    for x, y, z, a, b_, c, cl in ((-9, 6.5, 2, 8, 4.4, 7, 0), (13, 6.5, 3, 10, 4.2, 7.6, 1), (2, 12, -2, 11, 5.4, 8.4, 0), (11, 17, 0, 12.5, 5.6, 9, 1), (3, 21.5, 0, 8, 4.4, 6.6, 1)): _copa(P, A_(x, y, z), (a, b_, c), f'f{x}{y}', cl)
    R = G @ Q                                                                 # todo gira junto
    for q in P: q.c = R @ q.c; q.d = (lambda d: lambda p: d(p @ R))(q.d); q.rel = (lambda e: (lambda p: e(p @ R)) if callable(e) else e)(q.rel); q.mat = (lambda m: (lambda p: m(p @ R)) if callable(m) else m)(q.mat)
    return P


def cipres(capa):
    """El mismo árbol, crecido: 200 de alto. `capa`: 'atras' es el árbol entero; 'delante', la rama que tapa los pies de quien quedó arriba. Origen: el pie del tronco."""
    P = []
    if capa == 'atras':
        _tronco(P, [(-2, 9, 0), (-9, 28, 2), (-6, 52, 2), (6, 78, 0), (22, 104, -2), (30, 132, -4), (34, 160, -4)], 13., 4., k=5)
        for a in ((-22, 1, 8), (17, 0, 10), (-14, -1, 14), (8, -2, 15)): P.append(cono(v(-4, 12, 2), v(*a), 7., 2.4, 'corteza', 'tr', 6)); P[-1].rel = lambda p: .5 * ruido(p, .5, 1)
        _tronco(P, [(-6, 50, 2), (-30, 70, 6), (-52, 80, 6)], 6.5, 3.); _tronco(P, [(4, 74, 0), (38, 84, 6), (70, 92, 6)], 6.5, 3.); _tronco(P, [(18, 98, -2), (-12, 116, -4), (-34, 124, -4)], 5.4, 2.4); _tronco(P, [(28, 126, -4), (62, 136, 0), (88, 140, 0)], 4.8, 2.2)
        for i, (x, y, z, a, b_, c, cl) in enumerate(((-58, 84, 4, 27, 12, 20, 0), (-40, 94, 0, 24, 12, 18, 1), (76, 96, 6, 32, 12, 22, 0), (54, 106, 0, 26, 12, 18, 1), (-42, 128, -6, 29, 13, 20, 0), (-20, 140, -8, 26, 13, 20, 1), (92, 146, -4, 32, 13, 20, 0), (66, 156, -6, 30, 14, 20, 1), (30, 150, -12, 32, 15, 20, 0),
                                                          (8, 162, -8, 26, 13, 18, 0), (46, 176, -8, 34, 14, 20, 1), (20, 186, -10, 26, 12, 18, 1), (66, 188, -8, 22, 9, 14, 1))): _copa(P, v(x, y, z), (a, b_, c), f'f{i}', cl)
    else:
        _tronco(P, [(4, 84, 20), (-24, 92, 26), (-44, 96, 26)], 4.6, 2.2); _tronco(P, [(6, 84, 20), (36, 92, 26), (56, 98, 26)], 4.6, 2.2)
        for i, (x, y, z, a, b_, c, cl) in enumerate(((-42, 100, 28, 23, 10, 16, 1), (-14, 97, 34, 21, 9.5, 14, 0), (18, 98, 34, 22, 9.5, 14, 1), (50, 104, 28, 25, 10.5, 16, 0))): _copa(P, v(x, y, z), (a, b_, c), f'd{i}', cl)
    return P


def pedazo(q):
    """Lo que queda del macetero, y un terrón."""
    if q == 'terron': P = [elip(v(0, 0, 0), (7.4, 5.4, 6), 'tierra', 't', 3), elip(v(5, 2, 1), (4.2, 3.6, 4), 'tierra', 't', 3), elip(v(-5, -1.6, 2), (4, 3.4, 4), 'tierra', 't', 3)]; [setattr(e, 'rel', lambda p: .6 * ruido(p, .7, 1)) for e in P]; return P
    R = giro(*{'t0': (24, 24, 18), 't1': (-40, 10, -36), 't2': (70, 30, 70)}[q]); c = v(0, 0, -13)

    def d(p):                                                                   # un casco: cáscara curva, cortada en punta
        u = (p @ R) - c; r = np.sqrt(u[:, 0] ** 2 + u[:, 2] ** 2); e = np.abs(r - 13) - 1.5; corte = np.maximum(np.abs(u[:, 0]) - 7.5 - .45 * u[:, 1], np.abs(u[:, 1]) - 6.5 + .25 * u[:, 0]); return np.maximum(np.maximum(e, corte), -u[:, 2]) * .8 - .3
    return [Prim(d, v(0, 0, 0), 15, 'esmalte' if q != 't1' else 'greda', 'c', 1)]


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


def lista():
    L = [(f'madeja{c}', (lambda col, g: lambda: madeja(col, g))(col, k * 45), 19) for c, col in enumerate(('lila', 'rosada', 'calipso')) for k in range(8)]
    L += [('bonsai', (lambda g: lambda: bonsai(g))(k * 45), 34) for k in range(8)] + [(f'fajo{c}', (lambda g, col: lambda: fajo(g, col))(k * 60, col), 22) for c, col in enumerate(('verdeb', 'moradob')) for k in range(6)]
    L += [(f'billete{c}', (lambda i, col: lambda: billete(i, col))(i, col), 19) for c, col in enumerate(('verdeb', 'moradob')) for i in range(5)]
    return L + [('pedazo', (lambda q: lambda: pedazo(q))(q), 18) for q in ('t0', 't1', 't2', 'terron')] + [('arbol', (lambda q: lambda: cipres(q))(q), (-100, -8, 134, 206)) for q in ('atras', 'delante')]


def uno(i):
    n, f, r = lista()[i]; r = r if isinstance(r, tuple) else (-r, -r, r, r); im = pinta(f(), *r, ESC, 2, contorno=1.5); return n, r, im


def juego():
    with Pool(4) as po: T = po.map(uno, range(len(lista())))
    P = []; ancho = 1010; x = y = alto = 0                                    # estantes simples: todo es chico y parecido
    for n, r, im in T:
        b = im.getbbox(); c = im.crop(b); w, h = c.size
        if x + w > ancho: x = 0; y += alto + 2; alto = 0
        P.append((n, x, y, w, h, b[0] / ESC + r[0], b[1] / ESC - r[3], c)); x += w + 2; alto = max(alto, h)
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
    for i, (_, r, im) in enumerate(T): k = c / max(62, r[2] - r[0]) / ESC; j = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS); W.paste(j, (i % n * c + (c - j.width) // 2, i // n * c + (c - j.height) // 2), j)
    W.save(sys.argv[2])
