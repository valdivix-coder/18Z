#!/usr/bin/env python3
"""Tres reportajes de la víspera que seguían con dibujo plano (B145): el conductor de T13 Noche, la mano con el micrófono de SHV y la sala del Congreso.
`python3 notas.py <pieza>… <carpeta>` deja PNG; `python3 notas.py juego <carpeta>` los pasa a `assets/vispera/`.
Es arte provisional en el estilo del juego: el definitivo está pedido en `arte/ENCARGO-7.md`. Nadie aquí es una persona real."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../ramadas'))
from taller import *
import figuras
from figuras import humano, cara, Traje, _tramo, mechon
rampa('zpiel', ['#1a2816', '#33491f', '#546f2c', '#7f9a3c', '#b4c468'], .12); rampa('zpiel2', ['#26331a', '#465a2a', '#6f8540', '#9cae5e', '#cfd896'], .1)
rampa('terno', ['#0a0b16', '#161a2e', '#262c48', '#3b4366', '#5c678f'], .1); rampa('corbata', ['#3a0510', '#7c0f1c', '#b81d2b', '#dc3a3c', '#ff7a66'], .4, 20)
rampa('fucsia', ['#5a0838', '#9a1260', '#dd2a88', '#f653a6', '#ff9ccb'], .4, 20); rampa('canas', ['#4a4658', '#7a7688', '#aaa6b4', '#d6d2da', '#f6f3f6'], .3, 12)
rampa('madera2', ['#2a120a', '#542a15', '#844823', '#b06a38', '#d89558'], .16); rampa('felpa', ['#2a0610', '#52101e', '#7e1c2e', '#a83444', '#cf5c62'], .1)
rampa('gris', ['#14141c', '#2a2a36', '#474756', '#6b6b7e', '#9a9aae'], .1); rampa('cafeterno', ['#1c110c', '#382419', '#5a3d2a', '#80593e', '#ab8058'], .08); rampa('oliva', ['#13180f', '#28321f', '#435236', '#647654', '#8fa079'], .08)


def conductor():
    """De frente, con el terno puesto y la mirada en la nada. Las manos quedaron sobre la mesa."""
    def tronco(u, h, w):
        n, t = figuras._saco(u, h, w, 'terno', 'camisa', 5.4); f = (w > 0) & (np.abs(u - .25 * np.sin(h * 5)) < 1.5 + .9 * np.maximum(1.15 - h, -.5) + 1.1 * (np.abs(h - 1.24) < .05)) & (h < 1.42); n[f] = 'corbata'; t[f & (np.abs((h * 22 + u * .5) % 3) < .5)] = .72; t[(w > 0) & (np.abs(np.abs(u - .25 * np.sin(h * 5)) - 1.5 - .9 * np.maximum(1.15 - h, -.5)) < .22) & (h < 1.42)] = .4
        return n.astype(str), t
    tj = Traje(ancho=1.02, gr=.92, cintura=1.06, arruga=1., cuello='zpiel', mano='zpiel', tronco=tronco, brazo=_tramo(9, 'terno', 'terno'), antebrazo=_tramo(.84, 'terno', 'camisa'), muslo=_tramo(9, 'terno', 'terno'), pierna=_tramo(9, 'terno', 'terno'), zapato=('negro', 'negro'))
    q = dict(mundo=(0, 0, 0), pelvis=(0, 74, -8), torax=(1, 108, 0), rc=(-4, 6, 3), rh=(9, 5, -13), cab=(1, 28.5, 3), der=(dict(a=(25, 90, 27), codo=(1, -.4, -.4), palma=(0, -1, .1), m='abierta'), (.3, 0, 1), (16, 6, 8), 0, (.4, 0, 1)), izq=(dict(a=(-29, 90, 24), codo=(-1, -.4, -.4), palma=(0, -1, .1), m='puno'), (-.3, 0, 1), (-14, 6, 0), 0, (-.4, 0, 1)))
    G = giro(0, 0, 0); c = v(*q['torax']) + giro(*q['rc']) @ v(*q['cab']); R = giro(*q['rh']); A = lambda *a: c + R @ v(*a)
    def rostro(P, c_, R_):
        def m(p):
            x, y, z = ((p - c_) @ R_).T; n = np.full(len(p), 'zpiel', object); t = np.ones(len(p), F); f = z > 1
            for s in (1, -1):
                u = x * s - 4.; w = y - .6; t[(u ** 2 / 9 + (w - .1) ** 2 / 5.6 < 1) & f] = .55                       # ojeras hundidas
                al = 1.35 * np.sqrt(np.clip(1 - (u / 2.2) ** 2, 0, 1)); o = (np.abs(u) < 2.2) & (np.abs(w) < al * (1. if s > 0 else .7)) & f; n[o] = 'ojo'; t[o] = 1.
                k = (u + .5 * s) ** 2 + (w - (.35 if s > 0 else -.1)) ** 2; n[o & (k < .85)] = 'corbata'; n[o & (k < .16)] = 'tinta'
                n[(np.abs(np.abs(w) - al * (1. if s > 0 else .7)) < .2) & (np.abs(u) < 2.35) & f] = 'tinta'; n[(np.abs(u) < 3) & (np.abs(w - 3.2 - .3 * s * u * .3) < .5) & f] = 'cejas'
            b = ((x - .4) / 3.7) ** 2 + ((y + 7.2) / 2.5) ** 2; n[(b < 1) & f] = 'tinta'; n[(b < 1) & (y > -6.3 - .5 * (np.abs((x * 1.15) % 1.6 - .8) < .25)) & f] = 'canas'; n[(b < 1) & (y < -8.7) & (np.abs((x * 1.1) % 1.7 - .85) > .28) & f] = 'canas'; t[(b > 1) & (b < 1.45) & f] = .5
            for a_, b_, l in ((6.2, -2.4, 1.6), (-6.4, 5.6, 2.), (2.6, 8.2, 1.7)): g = ((x - a_) / l) ** 2 + ((y - b_) / (l * .7)) ** 2; n[(g < 1) & f] = 'goma'; t[(g > 1) & (g < 1.6) & f] = .6
            t[(np.abs(np.abs(x) - 6.3 - .16 * (y + 3)) < .28) & (y < -1.5) & (y > -8) & f] = .55; return n.astype(str), t
        n0 = len(P); P += [elip(c_ + R_ @ v(0, 3, -.8), (9.1, 10.6, 10.4), m, 'h', 4, R_), elip(c_ + R_ @ v(0, -5.4, 1.6), (6.9, 8.4, 7.4), m, 'h', 5, R_), cono(c_ + R_ @ v(0, 1.4, 8.8), c_ + R_ @ v(.2, -2.6, 10.6), 1.1, 1.6, m, 'h', 2.), *[elip(c_ + R_ @ v(5.2 * s, -1.6, 6.2), (2.6, 1.7, 2.), m, 'h', 2.4, R_) for s in (1, -1)], *[elip(c_ + R_ @ v(8.8 * s, -.4, -.6), (1.4, 2.9, 2.), 'zpiel', 'or%d' % s, 1, R_) for s in (1, -1)]]
        for q_ in P[n0:]: q_.rel = lambda p: .22 * ruido(p, .8, 1)
    P, a = humano(q, tj, rostro); r = np.random.RandomState(4)
    ca = elip(A(0, 4.6, -2), (9.9, 10.6, 11), 'negropelo', 'pe', 1, R); d0 = ca.d; ca.d = lambda p: np.maximum(d0(p), -(np.sqrt((((p - c) @ R)[:, 0] / 9) ** 2 + ((((p - c) @ R)[:, 1] + 1.4) / 10.6) ** 2 + ((((p - c) @ R)[:, 2] - 8) / 11) ** 2) - 1) * 6); ca.rel = 0; P.append(ca)
    for i in range(15):                                             # la gomina no aguantó
        x = -8 + i * 1.15; mechon(P, [A(x, 9.5 + 3 * (1 - (x / 9) ** 2), 5 - abs(x) * .4), A(x * 1.12 + r.normal(0, 1), 14.6 + r.uniform(-1.4, 2) - abs(x) * .3, 6 - abs(x) * .4), A(x * 1.3 + r.normal(0, 2), 15.5 + r.uniform(-3, 4) - abs(x) * .45, 9 - abs(x) * .5)], 2., .5, 'negropelo', 'pelo', 1.4)
    B = lambda *z: v(*q['torax']) + giro(*q['rc']) @ v(*z); P += SIN([caja(B(-7.4, 4.5, 12.4), (1.5, 2, 1.2), .6, 'negro', 'mi', .5), elip(B(-7.4, 7.2, 12.6), (1.2, 1.5, 1.2), 'gris', 'mi', .4), caja(B(9.6, 2.4, 11.6), (3.4, .7, .6), .3, 'camisa', 'pa', .3)])
    m = Marco(-52, 78, 52, 166, 4.2); m.vol(P, pliegue=a, ss=2)
    return m.noche([(0, 150, 90, .5, (1., .95, .95))], (.80, .76, .84))


def micro():
    """La mano que sigue apretando el micrófono cuando ya no hay a quién entrevistar."""
    P = []; f = uni(v(.72, 1., .1)); o = v(-34, -30, 0); mu = o + f * 34; n_ = uni(v(-.8, .6, .35))
    P += [cono(o - f * 60, mu - f * 5, 15.5, 11, 'terno', 'ma', 2), cono(mu - f * 7, mu - f * 1.5, 11.4, 11.4, 'camisa', 'pu', 1), cono(mu - f * 3, mu + f * 6, 8.2, 8.2, 'piel', 'mu', 3)]
    c = mu + f * 17; eje = uni(v(-.42, 1, .25)); s = uni(np.cross(eje, v(0, 0, 1))); d = np.cross(s, eje); q = lambda a, b, z: c + s * a + eje * b + d * z      # el mango cruza el puño
    P += [elip(c + v(-1, -1, -2), (12.4, 11.6, 9.6), 'piel', 'mu', 4)]
    for i in range(4):
        b = 7.4 - i * 5.1; P += [cono(q(-9.5, b, 3.4), q(-3.2, b + .5, 11.2), 3.1, 3., 'piel', f'd{i}', 1.4), cono(q(-3.2, b + .5, 11.2), q(5.4, b - .2, 10.6), 3., 2.6, 'piel', f'd{i}', 1.2)]
        P += [elip(q(7.4, b - .3, 10.6), (1.5, 1.7, 1.3), 'guata', f'u{i}', .4)]
    P += [cono(q(8.4, -7, 2.2), q(9.2, 4.8, 7.), 3.7, 3.4, 'piel', 'pg', 1.6), cono(q(9.2, 4.8, 7.), q(4.2, 13.2, 8.4), 3.3, 2.7, 'piel', 'pg', 1.2)]
    P += [cono(q(0, -33, 1), q(0, 20, 1), 4.6, 5.8, 'negro', 'mango', 1), cono(q(0, -34, 1), q(-3, -52, -4), 2, 1.6, 'negro', 'cable', 1), cono(q(-3, -52, -4), q(-22, -66, -8), 1.6, 1.5, 'negro', 'cable', 1)]
    R = np.stack([s, eje, d], 1).astype(F); P += [caja(q(0, 30, 1), (12.6, 11, 12.6), 1.8, 'fucsia', 'cubo', 1, R), rueda(q(0, 42.6, 1), 8.4, 1.8, .8, 'olla', 'an', .6, np.stack([s, d, eje], 1).astype(F))]
    rej = lambda p: ('gris', np.where((np.abs(((p - c) @ s * 1.) % 2.6 - 1.3) < .42) | (np.abs(((p - c) @ eje) % 2.6 - 1.3) < .42), 1.25, .62).astype(F)); P += [elip(q(0, 55, 1), (12.6, 14, 12.6), rej, 'bola', 1, R)]
    m = Marco(-92, -92, 62, 74, 3.2); m.vol(SIN(P, lambda p: .12 * ruido(p, .5, 1)))
    def f_(D, p, k):
        ce = q(0, 30, 14); g = Image.new('RGBA', (int(60 * k),) * 2, (0, 0, 0, 0)); fu = ImageFont.truetype(RAIZ + '/assets/bungee.ttf', int(8.2 * k)); ImageDraw.Draw(g).text((30 * k, 30 * k), 'SHV', font=fu, fill='#fff6f0', anchor='mm', stroke_width=int(.5 * k), stroke_fill='#5a0838')
        g = g.rotate(np.degrees(np.arctan2(eje[1], eje[0])) - 90, resample=3); X, Y = p(float(ce[0]), float(ce[1])); D._image.alpha_composite(g, (int(X - 30 * k), int(Y - 30 * k)))
    m.dibujo(f_); return m.noche([(20, 40, 70, .5, (1.1, .8, .95))], (.80, .72, .9))


def congreso():
    """La sala desde la última fila. Nueve horas de sesión: varios duermen, dos ya no respiran."""
    m = Marco(-640, 0, 640, 540, 1.25); P = []; H, W_ = m.im.size[::-1]; g = np.linspace(0, 1, H)[:, None, None]; m.im = Image.fromarray((np.ones((H, W_, 3)) * (np.array([58, 18, 34]) * (1 - .55 * g)) + 0).astype(np.uint8)).convert('RGBA')      # la alfombra
    # la testera: muro de madera, tres sillones altos, mesón y banderas
    P += [caja(v(0, 390, -260), (660, 170, 6), 1, tablas('madera2', 46), 'muro', 1), caja(v(0, 262, -250), (660, 7, 8), 2, 'bronce', 'zoc', 1), caja(v(0, 520, -248), (660, 9, 9), 2, 'madera2', 'cor', 1)]
    for x in (-430, -215, 215, 430): P += [caja(v(x, 390, -250), (9, 132, 8), 3, 'madera2', f'pi{x}', 1), caja(v(x, 516, -246), (14, 9, 12), 2, 'bronce', f'ca{x}', 1), elip(v(x, 440, -238), (9, 12, 9), 'ampolleta', f'l{x}', 1), caja(v(x, 425, -240), (5, 6, 5), 2, 'bronce', f'lb{x}', 1)]
    for x in (-86, 0, 86): P += [caja(v(x, 336, -214), (25, 48 + 12 * (x == 0), 9), 8, 'felpa', f'si{x}', 1)]
    P += [caja(v(0, 262, -180), (168, 40, 18), 3, tablas('madera2', 30), 'me', 1), caja(v(0, 304, -176), (178, 5, 26), 2, 'madera2', 'mt', 1), caja(v(0, 226, -140), (236, 30, 16), 3, tablas('madera2', 24), 'mb', 1), caja(v(0, 258, -136), (246, 4.6, 24), 2, 'madera2', 'mc', 1)]
    P += [rueda(v(0, 264, -158), 20, 3, 1.4, 'bronce', 'es', 1), elip(v(0, 264, -154), (12, 12, 3), 'felpa', 'es2', 1)]
    for x in (-120, -56, 60, 124): P += [cono(v(x, 262, -120), v(x + 5, 284, -112), 1.3, 1.1, 'negro', f'mi{x}', .6), elip(v(x + 6, 286, -110), (2.6, 3.4, 2.6), 'gris', f'mi{x}', .6)]
    for s in (1, -1): P += [cono(v(s * 318, 196, -170), v(s * 318, 452, -170), 3, 2.6, 'bronce', f'as{s}', 1), elip(v(s * 318, 458, -170), (5.5, 7, 5.5), 'bronce', f'pu{s}', 1)]
    m.vol(SIN(P, lambda p: .1 * ruido(p, .2, 1)))
    def banderas(d, p, k):
        for s in (1, -1):                                           # recogidas en el asta, como en los salones: los pliegues caen
            x0 = s * 318; n = 7
            d.polygon([p(x0 - s * 7, 443), p(x0 + s * 56, 398), p(x0 + s * 63, 296), p(x0 + s * 2, 226)], fill='#160a18')
            for i in range(n):
                a, b = x0 + s * (-4 + i * 8), x0 + s * (6 + i * 8); y1 = 238 + 5 * np.sin(i * 1.9) + i * 9; ym = 366 - i * 3
                d.polygon([p(a, 440 - i * 6), p(b, 436 - i * 6), p(b + s * 3, ym), p(a + s * 2, ym)], fill=['#2446a6', '#1a3582'][i % 2] if i < 3 else ['#efe6e0', '#c4b8bc'][i % 2]); d.polygon([p(a + s * 2, ym), p(b + s * 3, ym), p(b + s * 5, y1), p(a + s * 3, y1 + 6)], fill=['#c9203a', '#96142a'][i % 2])
            X, Y = p(x0 + s * 8, 412); d.polygon([(X + np.cos(a) * q * k, Y - np.sin(a) * q * k) for i in range(10) for a, q in [(np.pi / 2 + i * np.pi / 5, 7.5 if i % 2 == 0 else 3)]], fill='#ffffff')
    m.dibujo(banderas, 2); m.noche([(x, 440, 90, .75) for x in (-430, -215, 215, 430)] + [(0, 300, 190, .35)], (.62, .52, .62))
    # las filas, de adelante hacia atrás: cada una más cerca, más grande y más abajo
    PELOS = ['negropelo', 'castano', 'canas', 'cobrizo', 'rubio', 'negropelo', 'canas']; TERNOS = ['terno', 'gris', 'cafeterno', 'oliva', 'traje', 'burdeo']; Z = []
    for fila, (y, e, paso, luz) in enumerate(((176, 1., 82, .62), (96, 1.36, 112, .7), (0, 1.8, 148, .78))):
        L = Marco(-640, 0, 640, 540, 1.25); Q = []; n = int(700 / paso) + 1
        for i in range(-n, n + 1):
            x = (i + .5 * (fila % 2)) * paso; k = i * 3 + fila * 7
            if fila < 2 and abs(x) < 26 * e: continue               # el pasillo del medio
            que = 'vacio' if k % 11 == 4 else 'duerme' if k % 4 == 1 else 'zombi' if k % 9 == 2 else 'mira'
            Q += [caja(v(x, y + 22 * e, 14 * e), (26 * e, 34 * e, 6 * e), 8 * e, 'felpa', f'r{i}', 1)]
            if que == 'vacio': continue
            t = TERNOS[k % 6]; pe = 'canas' if que == 'mira' and k % 5 == 0 else PELOS[k % 7]; pi = 'zpiel' if que == 'zombi' else ('piel', 'guata')[k % 2]; la = (1 if k % 2 else -1) if que == 'duerme' else 0; hy = y + (76 - 9 * abs(la)) * e; hx = x + la * 13 * e; R = giro(0, 0, -la * 34)
            Q += [elip(v(x, y + 42 * e, -4 * e), (27 * e, 20 * e, 13 * e), t, f'h{i}', 4), cono(v(x, y + 52 * e, -4 * e), v(hx * .6 + x * .4, y + 62 * e, -4 * e), 7.6 * e, 6.6 * e, pi, f'n{i}', 2), cono(v(x - 8 * e, y + 57 * e, -2 * e), v(x + 8 * e, y + 57 * e, -2 * e), 3 * e, 3 * e, 'camisa', f'q{i}', 1)]
            calva = k % 7 == 3 and que != 'zombi'; col = pi if calva else pe
            Q += [elip(v(hx, hy, -4 * e), (12.4 * e, 14.6 * e, 13 * e), col, f'c{i}', 2, R)] + [elip(v(hx, hy, -4 * e) + R @ v(s * 12.2 * e, -2 * e, 0), (2.2 * e, 4 * e, 2.6 * e), pi, f'o{i}{s}', 1, R) for s in (1, -1)]
            if calva: Q += [elip(v(hx, hy - 6 * e, -2 * e), (12.9 * e, 6.6 * e, 13 * e), pe, f'c2{i}', 2, R)]
            elif k % 5 == 2 and not la: Q += [elip(v(hx, hy + 1 * e, 6 * e), (4.6 * e, 5 * e, 4.4 * e), pe, f'mo{i}', 1), cono(v(hx, hy, 8 * e), v(hx + 3 * e, hy - 20 * e, 9 * e), 4 * e, 1.6 * e, pe, f'mo{i}', 2)]
            if que == 'zombi': Q += [elip(v(hx + 6 * e, hy + 9 * e, 5 * e), (3.6 * e, 2.6 * e, 3 * e), 'goma', f'he{i}', .6), cono(v(x + 27 * e, y + 46 * e, 0), v(x + 38 * e, y + 82 * e, -8 * e), 6 * e, 4.6 * e, t, f'b{i}', 2), ]; W = []; me = v(x + 38 * e, y + 82 * e, -8 * e); figuras.mano(W, me, uni(v(.24, 1, .1)), 'abierta', 'zpiel', f'bm{i}', v(0, 0, 1)); figuras.agranda(W, me, 1.35 * e); Q += W
            if que == 'duerme': Z.append((fila, hx + 14 * e, hy + 16 * e, e))
        Q += [caja(v(s * (13 * e + 350), y + 1 * e, 26 * e), (350, 13 * e, 5 * e), 3, tablas('madera2', 34 * e), f'mes{s}', 1) for s in ((1, -1) if fila < 2 else ())]
        L.vol(SIN(Q, lambda p, e=e: .16 * ruido(p, .4 / e, 1))); L.noche([(0, y + 150, 260, .25)], (luz, luz * .9, luz * 1.02)); m.im.alpha_composite(L.im)
    def zetas(d, p, k):
        for i, (_, x, y, e) in enumerate(Z):
            for j in range(3): f1 = ImageFont.truetype(RAIZ + '/assets/bungee.ttf', int((9 + j * 4) * e * k)); d.text(p(x + (j * 9) * e, y + j * 12 * e), 'Z', font=f1, fill='#fff0c8', anchor='mm', stroke_width=int(1.4 * k), stroke_fill='#1a0f1c')
    return m.dibujo(zetas, 2)


PIEZAS = dict(conductor=(conductor, 'conductor-01'), micro=(micro, 'micro-01'), congreso=(congreso, 'congreso-02'))
if __name__ == '__main__':
    dest = sys.argv[-1]
    if sys.argv[1] == 'juego':
        for n, (_, f) in PIEZAS.items():
            im = Image.open(os.path.join(dest, n + '.png')); im = im.convert('RGB') if n == 'congreso' else im.crop(im.getchannel('A').getbbox()); s = f'{RAIZ}/assets/vispera/{f}.webp'; im.save(s, quality=84, method=6); print(f, im.size, os.path.getsize(s) // 1024, 'KB')
    else:
        for n in sys.argv[1:-1] or PIEZAS: m = PIEZAS[n][0](); m.im.save(os.path.join(dest, n + '.png')); print(n, m.im.size)
