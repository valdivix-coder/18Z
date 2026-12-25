#!/usr/bin/env python3
"""La gente de la Gran Fonda: tres músicos y las parejas de cueca. `python3 gente.py <quien>… <carpeta>`.
Quien: huaso0 huaso1 china0 china1 pandero guitarra acordeon. Cada uno deja un PNG por cuadro. El origen, entre los pies."""
from taller import *
import figuras
from figuras import humano, cara, Traje, _tramo, mechon
from multiprocessing import Pool
K, DENS = .74, 1.8                                    # miden tres cuartos de un luchador; px por unidad de pantalla
S, C, TAU = np.sin, np.cos, 2 * np.pi

rampa('paja', ['#6d4a1c', '#9f732e', '#cfa04a', '#ecc873', '#ffecaf'], .1)
rampa('mantar', ['#3a0710', '#74101d', '#b01f2b', '#d8413c', '#f57d5e']); rampa('mantaa', ['#0c1440', '#18286e', '#274a9e', '#4673c8', '#7fa8e6'])
rampa('mantav', ['#0c2a1e', '#174a33', '#2a7350', '#4c9d6c', '#8acb94']); rampa('mantan', ['#0d0b12', '#1c1922', '#312c3a', '#4c4556', '#786f82'])
rampa('flor0', ['#4e0818', '#8c1530', '#c92b45', '#ea5561', '#ff9a8c']); rampa('flor1', ['#101a4c', '#1f3580', '#355bb6', '#5a86da', '#9ab9f0'])
rampa('enagua', ['#8d8296', '#bdb2be', '#e6dcdc', '#fff6ec', '#ffffff']); rampa('noche', ['#07060d', '#13111c', '#231f2e', '#393345', '#5c5469'], .2)
rampa('caja', ['#4a200c', '#7f3f17', '#b86a2c', '#dc9447', '#f9c67c'], .5, 20); rampa('fuelle', ['#7a5a3a', '#ab875a', '#dcbf8a', '#f3dfae', '#fff5d6'])
rampa('nacar', ['#7c0f22', '#ac1a30', '#d92f44', '#f25a62', '#ffa09a'], .7, 18)


def _camisa(u, h, w):
    n = np.full(len(u), 'camisa', object); n[h < .06] = 'noche'; n[np.abs(h - .1) < .09] = 'mantar'; t = np.ones(len(u), F); t[(w > 0) & (np.abs(u) < .3) & (h > .2)] = .6; return n.astype(str), t


HUASO = Traje(pata=1.2, ancho=.97, gr=.86, cadera=.86, cintura=1.1, ruedo=6.8, arruga=.7, tronco=_camisa, brazo=_tramo(9, 'camisa', 'camisa'), antebrazo=_tramo(.84, 'camisa', 'piel'), muslo=_tramo(9, 'noche', 'noche'), pierna=_tramo(.5, 'noche', 'negro'), zapato=('negro', 'negro'))


def cabeza(q):
    G = giro(*q['mundo']); c = G @ v(*q['torax']) + (G @ giro(*q['rc'])) @ v(*q['cab']); return G, c, G @ giro(*q['rh'])


def casquete(P, c, R, mat):
    q = elip(c + R @ v(0, 3.8, -1.8), (9.9, 10.4, 11), mat, 'pe', 1, R); d0 = q.d
    q.d = lambda p: np.maximum(d0(p), -(np.sqrt((((p - c) @ R)[:, 0] / 9.) ** 2 + ((((p - c) @ R)[:, 1] + 1.6) / 10.4) ** 2 + ((((p - c) @ R)[:, 2] - 8) / 11) ** 2) - 1) * 6); q.rel = 0; P.append(q)


def chupalla(P, c, R):
    A = lambda *a: c + R @ v(*a); T = R @ giro(0, 84, 0); ala = lambda p: ('paja', (1 - .16 * (np.sin(np.sqrt((((p - c) @ R)[:, 0]) ** 2 + (((p - c) @ R)[:, 2]) ** 2) * 2.4) > .3)).astype(F))
    P += SIN([rueda(A(0, 9.6, -.4), 20.5, 1.1, .9, ala, 'ch', .4, T), rueda(A(0, 14., -.8), 10.2, 4.6, 1.4, lambda p: (np.where(np.abs(((p - A(0, 11.8, 0)) @ R)[:, 1]) < 1.5, 'noche', 'paja'), None), 'ch', .8, T)])


def huaso(q, manta='mantar', cu={}):
    P, a = humano(q, HUASO, lambda P, c_, R_: cara(P, c_, R_, **{**dict(bigote='cejas', sonrie=1.3, ancha=1.03, mandi=1.05), **cu})); G, c, R = cabeza(q); casquete(P, c, R, 'negropelo'); chupalla(P, c, R)
    T = G @ v(*q['torax']); Rc = G @ giro(*q['rc'])
    def m(p):
        h = ((p - T) @ Rc)[:, 1]; n = np.full(len(p), manta, object)
        for y, w, col in ((-15, 1.5, 'camisa'), (-10.5, 1., 'mantan'), (-6.5, .9, 'camisa')): n[np.abs(h - y) < w] = col
        n[h < -18.6] = 'fuelle'; return n.astype(str), np.where((h < -18.6) & (np.sin(((p - T) @ Rc)[:, 0] * 3.4 + ((p - T) @ Rc)[:, 2] * 3.4) > .2), .55, 1.).astype(F)
    P.append(campana(T, Rc, 14.5, -22, 13.2, 27, .84, m, 'manta', 0., 5, 2, 1.3)); P[-1].rel = lambda p: .3 * ruido(p, .16, 1); return P, a


def _flores(col):
    def m(p):
        x, y = p[:, 0] / 6.2, p[:, 1] / 6.2; f = np.floor(y); x = x + .5 * (f % 2); i = np.floor(x); d = (x - i - .5) ** 2 + (y - f - .5) ** 2; n = np.full(len(p), col, object); n[d < .06] = 'enagua'; n[d < .008] = 'bronce'; return n.astype(str), np.ones(len(p), F)
    return m


def china(q, col='flor0'):
    fl = _flores(col); t_ = lambda u, h, w: (np.full(len(u), col), np.ones(len(u), F))
    tj = Traje(pata=1.18, ancho=.80, busto=.6, gr=.76, cadera=.82, arruga=.5, tronco=t_, brazo=_tramo(.5, col, 'piel'), antebrazo=_tramo(9, 'piel', 'piel'), muslo=_tramo(9, 'enagua', 'enagua'), pierna=_tramo(9, 'enagua', 'enagua'), zapato=('negro', 'negro'))
    P, a = humano(q, tj, lambda P, c_, R_: cara(P, c_, R_, labio='labio', sonrie=1.2, ancha=.95, mandi=.92, pest=1)); G, c, R = cabeza(q); casquete(P, c, R, 'negropelo'); A = lambda *z: c + R @ v(*z)
    for s in (1, -1):                                                                       # dos trenzas con cinta
        for j in range(5): P += SIN([elip(A(s * (8.6 + j * .5), -6 - j * 5.4, 1.5 - j * .3), (3.3 - j * .2, 3.5, 3.1 - j * .2), 'negropelo', f'tr{s}', .7)])
        P += SIN([elip(A(s * 10.8, -31.5, .4), (4, 2, 2), 'enagua', f'ci{s}', .4)])
    P += SIN([elip(A(-7.6, 9.2, 5.6), (3.4, 3.2, 2.4), 'nacar', 'fl', .8), elip(A(-10., 5.6, 4.4), (2.7, 2.6, 2.2), 'enagua', 'fl2', .8)])
    pel = G @ v(*q['pelvis']); Rp = G @ giro(*q['rp']); vu = q.get('vuelo', 0.)
    P += [campana(pel, Rp, 11, -40, 11.5, 36 + 4 * vu, 1., fl, 'fa', 0., 9, 2, 1.2), campana(pel, Rp, -37, -47, 34 + 4 * vu, 39 + 4 * vu, 1., 'enagua', 'en', 0., 13, 1, 1.)]
    P[-1].rel = P[-2].rel = lambda p: .25 * ruido(p, .2, 1); return P, a


def panuelo(m, pu, f):
    """El pañuelo cuelga del puño y dibuja la vuelta: un paño con dobleces, no una bola."""
    x, y = pu; a = f + .5; n = 9; T = np.linspace(0, 1, n); lx, ly = float(S(a)) * 15, 17 + 9 * float(C(a))
    ond = lambda t, k: (x + lx * t + 3.2 * float(S(t * 5 + a * 2 + k)) * t, y + ly * t * (1.25 - t * .55) + 2.4 * float(C(t * 4 + a + k)) * t)
    def f_(d, p, k):
        anc = lambda t: 1.6 + 15 * t ** .8; q = float(C(a)); nx, ny = (q, -float(S(a)) * .75)
        A = [ond(t, 0) for t in T]; B = [(u + nx * anc(t), w + ny * anc(t)) for t, (u, w) in zip(T, [ond(t, .7) for t in T])]; forma = [p(*z) for z in A + B[::-1]]
        d.line(forma + forma[:1], fill='#0a0710', width=int(3.4 * k), joint='curve'); d.polygon(forma, fill='#e9dfe2')
        M = [((u + e) / 2, (w + o) / 2) for (u, w), (e, o) in zip(A, B)]; d.polygon([p(*z) for z in A + M[::-1]], fill='#fffaf2'); d.line([p(*z) for z in M], fill='#b9a9b6', width=max(1, int(.8 * k)))
    return m.dibujo(f_)


def cueca(f, mujer):
    s, c = float(S(f)), float(C(f)); lado = -1 if mujer else 1
    q = dict(mundo=(lado * (24 + 12 * s), 0, 0), pelvis=(2.6 * s, 80 - 2.2 * abs(c), 0), torax=(-1.6 * s, 111 - 2.2 * abs(c), 2), rp=(0, 0, 4 * s), rc=(4 * c, 3, -4 * s), rh=(-lado * 8, -2, 5 * s), cab=(0, 29.5, 1.5), vuelo=s,
             der=(dict(a=(25 + 6 * s, 145 + 5 * c, 10), codo=(1, -.3, 0), palma=(0, 0, 1), sube=4), (.3, 0, 1), (11, 6 + 11 * max(0, s), 6 - 4 * max(0, s)), 0, (.35, 0, 1)),
             izq=(dict(a=(-30, 72 + 5 * abs(s), 10) if mujer else (-22, 85, -3), codo=(-1, 0, -.6), palma=(1, 0, 0)), (-.3, 0, 1), (-11, 6 + 11 * max(0, -s), -2), 0, (-.35, 0, 1)))
    P, a = (china(q, mujer) if mujer else huaso(q, q.pop('m', 'mantar'))); G = giro(*q['mundo']); m = G @ v(*q['der'][0]['a']); co = G @ (v(*q['torax']) + v(20, 8, 0)); m = m + uni(m - co) * 6; return P, a, (float(m[0]), float(m[1]), f)


def tocando(q0, manta, cu, cosa):
    q = dict(mundo=(16, 0, 0), pelvis=(0, 80, 0), torax=(0, 111, 2), rp=(0, 0, 0), rc=(0, 5, 0), rh=(-6, 6, 4), cab=(0, 29.5, 1.5)); q.update(q0); P, a = huaso(q, manta, cu); G = giro(*q['mundo']); cosa(P, G); return P, a


def pandero(g):
    """g: 1 en el golpe, 0 con la mano lejos."""
    def cosa(P, G):
        R = G @ giro(-8, 6, 0); c = G @ v(-6, 116, 33)
        cu = lambda p: (np.where(np.sqrt((((p - c) @ R)[:, 0]) ** 2 + (((p - c) @ R)[:, 1]) ** 2) > 14.2, 'nacar', 'fuelle'), None)
        P += SIN([rueda(c, 17, 3.2, 1, cu, 'pd', 1, R)] + [rueda(c + R @ v(16.6 * S(k * TAU / 7), 16.6 * C(k * TAU / 7), 1.5 + 1.2 * g), 3.2, 2.2, .8, 'bronce', f'cs{k}', .5, R) for k in range(7)])
    return tocando(dict(pelvis=(1.5 * g, 80 - 2.5 * g, 0), rc=(0, 5, 3 - 6 * g), rh=(-10, 4 + 6 * g, 5 - 8 * g), der=(dict(a=(20 - 9 * g, 113 + 15 * (1 - g), 42 - 3 * g), codo=(1, -.5, -.1), palma=(-.6, 0, -1), m='abierta'), (.3, 0, 1), (13, 6, 5), 0, (.3, 0, 1)),
                        izq=(dict(a=(-24, 104, 26), codo=(-1, -.6, -.2), palma=(0, 1, 0)), (-.3, 0, 1), (-13, 6 + 5 * (1 - g), -2), 0, (-.35, 0, 1))), 'mantaa', dict(bigote=None, sonrie=1.5), cosa)


def guitarra(k):
    """k de -1 a 1: dónde va el rasgueo."""
    def cosa(P, G):
        R = G @ giro(0, -8, 0) @ giro(0, 0, -20); c = G @ v(9, 90, 25); A = lambda *a: c + R @ v(*a)
        def m(p):
            q = (p - c) @ R; n = np.full(len(p), 'caja', object); r = np.sqrt((q[:, 0] + 1) ** 2 + q[:, 1] ** 2); f = q[:, 2] > 2; n[(r < 5.4) & f] = 'tinta'; n[(np.abs(r - 6.3) < .8) & f] = 'fuelle'; n[(np.abs(q[:, 0] - 12) < 1.6) & (np.abs(q[:, 1]) < 6) & f] = 'noche'; return n.astype(str), np.ones(len(p), F)
        P += SIN([elip(A(8, 0, 0), (17, 15, 6), m, 'gu', 5, R), elip(A(-10, 0, 0), (12.5, 11, 5.6), m, 'gu', 5, R), caja(A(-38, 0, 2.5), (22, 2.5, 1.8), .8, 'noche', 'ma', .5, R), caja(A(-64, 0, 1.5), (6, 4, 1.8), 1, 'caja', 'cl', .5, R)] + [cono(A(12, y, 6.6), A(-60, y * .8, 5.2), .34, .34, 'enagua', 'cu', .1) for y in (-1.6, 0, 1.6)])
    return tocando(dict(rh=(-16, 10, 6 + 3 * k), rc=(0, 5, 2 * k), pelvis=(1.5 * k, 80 - 1.4 * abs(k), 0), der=(dict(a=(19, 92 + 8 * k, 38), codo=(1, -.1, -.6), palma=(-1, 0, -.4), m='abierta'), (.3, 0, 1), (13, 6 + 5 * max(0, k), 5), 0, (.3, 0, 1)),
                        izq=(dict(a=(-36, 112, 27), codo=(-1, -.8, -.1), palma=(0, 0, 1)), (-.3, 0, 1), (-13, 6, -2), 0, (-.35, 0, 1))), 'mantar', dict(bigote='cejas', sonrie=.8), cosa)


def acordeon(ab):
    """ab: 0 cerrado, 1 abierto."""
    L = 9 + 13 * ab
    def cosa(P, G):
        c = G @ v(0, 98, 32); R = G @ giro(0, -4, 0); A = lambda *a: c + R @ v(*a); n = 7
        def lado(s):
            def m(p):
                q = (p - A(s * (L + 6), 0, 0)) @ R; k = np.full(len(p), 'nacar', object); f = q[:, 2] > 5; k[f & (np.abs(np.abs(q[:, 1]) % 6 - 3) < 1.5) & (np.abs(q[:, 0] - s * 1) < 2.6)] = 'enagua' if s < 0 else 'bronce'; k[np.abs(np.abs(q[:, 1]) - 15.6) < 1] = 'bronce'; return k.astype(str), np.ones(len(p), F)
            return m
        P += SIN([caja(A(s * (L + 6), 0, 0), (6, 18, 9), 1.6, lado(s), f'l{s}', 1, R @ giro(0, 0, -s * 9 * ab)) for s in (1, -1)] + [caja(A(-L + (i + .5) * 2 * L / n, 3 * ab * (1 - ((i + .5) * 2 / n - 1) ** 2) - 1, 0), (L / n * .86, 16, 8), .8, 'fuelle' if i % 2 else 'nacar', f'f{i}', .4, R) for i in range(n)])
    y = 97; return tocando(dict(rh=(6, 8, -5 + 8 * ab), rc=(0, 4, -3 + 5 * ab), pelvis=(-1.5 + 3 * ab, 80 - 1.6 * ab, 0), der=(dict(a=(L + 17, y, 30), codo=(1, -.5, -.6), palma=(-1, 0, 0)), (.3, 0, 1), (14, 6, 4), 0, (.3, 0, 1)),
                                izq=(dict(a=(-L - 17, y, 30), codo=(-1, -.5, -.6), palma=(1, 0, 0)), (-.3, 0, 1), (-14, 6, -2), 0, (-.35, 0, 1))), 'mantav', dict(bigote='cejas', sonrie=1.5), cosa)


CUADROS = {**{f'huaso{c}': [('cueca', i / 6 * TAU, c) for i in range(6)] for c in (0, 1)}, **{f'china{c}': [('cuecam', i / 6 * TAU + np.pi, c) for i in range(6)] for c in (0, 1)},
           'pandero': [('pandero', g) for g in (0., .5, 1.)], 'guitarra': [('guitarra', k) for k in (-1., -.33, .33, 1.)], 'acordeon': [('acordeon', a) for a in (0., .25, .5, .75, 1.)]}


def uno(a):
    n, i, c = a; pu = None
    if c[0] == 'cueca':
        P, ar, *pu = cueca_h(c[1], c[2])
    elif c[0] == 'cuecam': P, ar, *pu = cueca(c[1], f'flor{c[2]}')
    else: P, ar = dict(pandero=pandero, guitarra=guitarra, acordeon=acordeon)[c[0]](c[1])
    m = Marco(-72, -6, 72, 196, DENS * K); m.vol(P, pliegue=ar, ss=3)
    if pu: panuelo(m, pu[0][:2], pu[0][2])
    m.noche([(0, 210, 120, .55), (-30, 60, 90, .22)], (.70, .58, .68)); return f'{n}.{i}', m


def cueca_h(f, c):
    global huaso; viejo = huaso
    try: huaso = lambda q, manta: viejo(q, ('mantar', 'mantaa')[c], dict(bigote='cejas' if c else None)); return cueca(f, None)
    finally: huaso = viejo


if __name__ == '__main__':
    for n in sys.argv[1:-1] or CUADROS:
        for i, c in enumerate(CUADROS[n]): k, m = uno((n, i, c)); m.im.save(os.path.join(sys.argv[-1], k + '.png'))
        print(n, len(CUADROS[n]), m.im.size)
