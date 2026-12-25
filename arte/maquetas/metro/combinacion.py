#!/usr/bin/env python3
"""La combinación de Los Héroes, pintada: el andén de la Línea 1, la escalera, la mezanina y el andén de la Línea 2. `python3 combinacion.py <zona>… <carpeta>`.
Cuatro láminas que se tocan. En todas el 0 es donde el piso toca la pared y y va hacia ARRIBA; el piso baja hasta −181.
  l1       x 0…960      del mundo, desde y = 0     (960 × 540)
  escalera x 960…1536   desde y = −216             (576 × 756)  sube 216 unidades: 24 peldaños de 24 × 9
  mezanina x 1536…2112  desde y = −216             (576 × 540)
  l2       x 2112…3072  desde y = −216             (960 × 540)  lo transparente deja ver la ciudad"""
import andenes
from andenes import *
from andenes import guirnalda as banderines
PEND = 216 / 576


class Lona:
    """Un lienzo con sus coordenadas: los ayudantes de los andenes miden contra las mismas variables."""
    def __init__(s, ancho, y0, y1):
        s.a, s.y0, s.y1 = ancho, y0, y1; s.m = Marco(0, y0, ancho, y1, E); s.W, s.H = s.m.im.size
        s.X = ((np.arange(s.W) + .5) / E)[None] * np.ones((s.H, 1)); s.U = (y1 - (np.arange(s.H) + .5) / E)[:, None] * np.ones((1, s.W))
        for k, q in dict(A=ancho, ALTO=y1, W=s.W, H=s.H, XX=s.X, UU=s.U, PISO=0).items(): setattr(andenes, k, q)

    def pon(s, rgb, a=None):
        a = np.full((s.H, s.W, 1), 255.) if a is None else a[..., None] * 255.; s.m.im = Image.fromarray(np.concatenate([rgb, a], 2).clip(0, 255).astype(np.uint8), 'RGBA'); return s.m


def suelo(L, cols, sem, fondo=0, franja='#ffd866', dx=0):
    """El piso donde se pelea, en fuga: baldosa grande, manchas, la franja con botones pegada a la pared y flechas amarillas."""
    k = np.clip((fondo - L.U) / 181, 0, 1); g = onda(L.H, L.W, 26, 22, sem, 3) * .8 + onda(L.H, L.W, 6, 7, sem + 1, 4); rgb = mezcla(cols, 1.5 + .5 * tramos(g, (-.2, .05, .28), .16) / 1.5 + .75 * k)      # manchas suaves: aquí se pelea
    f = ((fondo - L.U).clip(0) / 181) ** .82 * 6; x = (L.X + dx) / 80; j = (np.abs(x - np.round(x)) * 80 < .6) | (np.abs(f - np.round(f)) * 30 < .55); rgb[j] *= .66; rgb[(np.abs(x - np.round(x)) * 80 - 1.4 < .5) & ~j] *= 1.06
    y = fondo - L.U; s = (y > 4) & (y < 17); b = (((L.X + dx) % 11) - 5.5) ** 2 + ((y - 10.5) * 1.4) ** 2; fr = np.ones(rgb.shape) * G(franja) * .78; fr[b < 13] = G(franja); fr[(b > 13) & (b < 20) & (y > 10.5)] = G('#8b5427'); rgb[s] = fr[s]
    rgb[(y > 3.2) & (y < 4.4)] = G('#fff0a0'); rgb *= np.interp(k, [0, .08, .5, 1], [.62, .92, 1.04, .8])[..., None]; return rgb


def flecha(d, p, k, x, y, t=1., col='#ffc728'):
    d.polygon([p(x - 26 * t, y + 3.4 * t), p(x + 4 * t, y + 3.4 * t), p(x + 1 * t, y + 9 * t), p(x + 24 * t, y), p(x - 3 * t, y - 9 * t), p(x + 1 * t, y - 3.4 * t), p(x - 26 * t, y - 3.4 * t)], fill=col, outline=TIN)


def pilar(x, y1, r=24, mat='cemento', cap='amarillo2', y0=-22, z=-6):
    return [rueda(v(x, (y0 + y1) / 2, z), r, (y1 - y0) / 2, 2, mat, f'pi{x}', 1, giro(0, 90, 0)), rueda(v(x, y0 + 6, z), r + 4, 9, 2, cap, f'pb{x}', 1, giro(0, 90, 0)), rueda(v(x, y1 - 8, z), r + 4, 8, 2, cap, f'pc{x}', 1, giro(0, 90, 0)), rueda(v(x, 160, z), r + .8, 11, .6, cap, f'pf{x}', .4, giro(0, 90, 0))]


def jinete(c, e=1., g='ca', B='bronces', espada=True, lado=0):
    """Un caballo parado en dos patas y su jinete, de bronce. `e` lo agranda; `lado` inclina."""
    R = giro(0, 0, lado); q = lambda x, y, z=0: c + R @ v(x * e, y * e, z * e); K = lambda *a: cono(a[0], a[1], a[2] * e, a[3] * e, B, g, a[4] * e); L = lambda a, r, k, rr=None: elip(a, tuple(i * e for i in r), B, g, k * e, R @ rr if rr is not None else R)
    P = [L(q(-4, 0), (25, 13.5, 12), 6, giro(0, 0, 24)), L(q(-20, -9), (13, 14, 11), 7), K(q(15, 9), q(28, 30), 10, 6.4, 6), K(q(27, 32), q(42, 25), 6.6, 3.8, 4), L(q(43, 24), (4, 3.8, 3.6), 3), K(q(26, 37), q(27, 43), 2, .8, 1.5)]
    for z in (6, -6): P += [K(q(-22, -14, z), q(-30 + z * .4, -28, z), 7, 4, 4), K(q(-30 + z * .4, -28, z), q(-22 + z, -40, z), 3.8, 3, 2), K(q(14, 2, z), q(30 + z, 2 + z * .7, z), 5.4, 3.4, 3), K(q(30 + z, 2 + z * .7, z), q(33 + z, -11 + z * .7, z), 3.2, 2.6, 2)]
    P += [K(q(-32, -2), q(-46, -8), 4, 5, 4), K(q(-46, -8), q(-48, -30), 5, 2, 4)] + [K(q(12 + i * 3.4, 16 + i * 5.4), q(5 + i * 3.4, 15 + i * 5.4), 3.4, 1.6, 2) for i in range(5)]
    g = g + 'j'; P += [K(q(-4, 14), q(-6, 36), 8, 8.6, 4), L(q(-5, 34), (10, 8, 7), 4), L(q(-3, 51), (6, 7.4, 6.4), 2), caja(q(-3, 57), (9.4 * e, 1.6 * e, 5 * e), 1.2 * e, B, g, 1.5 * e, R), K(q(-2, 38, 8), q(16, 50, 9), 4, 3, 2), K(q(16, 50, 9), q(27, 63, 9), 3, 2.4, 2), K(q(-2, 14, 9), q(6, -4, 11), 6, 4, 3), K(q(6, -4, 11), q(2, -19, 12), 4, 3, 2), K(q(-12, 34, -4), q(-30, 16, -8), 6, 11, 5)]
    if espada: P.append(cono(q(27, 63, 9), q(52, 88, 10), 1.8 * e, .7 * e, 'oro', g + '2', .5))
    return P


def tren(m, x0, tono, col):
    """El tren detenido, con la puerta del medio abierta y la luz prendida. Del borde del andén hacia arriba: −5 a 234."""
    VE = ((16, 122), (134, 240), (414, 520), (532, 626)); PU = (256, 398)
    def dentro(d, p, k):
        d.rectangle((*p(x0 + 8, 212), *p(x0 + 628, 8)), fill='#141226')
        for a, b in (*VE, PU): d.rectangle((*p(x0 + a, 206), *p(x0 + b, 14)), fill='#2a2742'); d.rectangle((*p(x0 + a, 206), *p(x0 + b, 196)), fill='#fff2c0'); d.rectangle((*p(x0 + a, 196), *p(x0 + b, 186)), fill='#8d86a0')
        for a, b in VE:
            for x in range(int(a) + 14, int(b), 27): d.rounded_rectangle((*p(x0 + x - 12, 118), *p(x0 + x + 12, 70)), 4 * k, fill=TIN); d.rounded_rectangle((*p(x0 + x - 10, 116), *p(x0 + x + 10, 70)), 3 * k, fill='#b52b40'); d.rectangle((*p(x0 + x - 6, 113), *p(x0 + x + 6, 110)), fill='#f08078')
            for x in range(int(a) + 20, int(b), 30): d.line([p(x0 + x, 190), p(x0 + x, 172)], fill=TIN, width=int(1.6 * k)); d.polygon([p(x0 + x - 6, 160), p(x0 + x, 173), p(x0 + x + 6, 160)], outline='#e0445a', fill=None, width=int(2 * k))
            d.polygon([p(x0 + a + 12, 196), p(x0 + a + 34, 196), p(x0 + a + 14, 88), p(x0 + a - 2, 88)], fill=(190, 224, 255, 70))
        a, b = PU; d.rectangle((*p(x0 + a, 186), *p(x0 + b, 30)), fill='#5a5572'); d.rectangle((*p(x0 + a, 116), *p(x0 + b, 30)), fill='#3b3754')
        for x in (280, 327, 374): d.rounded_rectangle((*p(x0 + x - 20, 112), *p(x0 + x + 20, 44)), 5 * k, fill=TIN); d.rounded_rectangle((*p(x0 + x - 18, 110), *p(x0 + x + 18, 74)), 4 * k, fill='#c83348'); d.rounded_rectangle((*p(x0 + x - 18, 72), *p(x0 + x + 18, 54)), 3 * k, fill='#8e2136')
        d.polygon([p(x0 + a, 30), p(x0 + b, 30), p(x0 + b, 4), p(x0 + a, 4)], fill='#6d6786'); d.line([p(x0 + 306, 186), p(x0 + 306, 24)], fill=TIN, width=int(5 * k)); d.line([p(x0 + 306, 186), p(x0 + 306, 24)], fill='#dfe5f2', width=int(2.6 * k))
        for i in range(6): X_ = x0 + 270 + i * 21; d.polygon([p(X_, 16 + i % 3 * 3), p(X_ + 9, 18 + i % 3 * 3), p(X_ + 7, 12 + i % 3 * 3), p(X_ - 2, 11 + i % 3 * 3)], fill=('#e6dcc8', '#b84a50', '#e6dcc8')[i % 3], outline=TIN)
    m.dibujo(dentro); hoyos = [(x0 + (a + b) / 2, (b - a) / 2, 141, 58) for a, b in VE] + [(x0 + (PU[0] + PU[1]) / 2, (PU[1] - PU[0]) / 2, 104, 100)]
    def mat(p):
        n = np.full(len(p), 'acero', object); t = np.ones(len(p), F); y = p[:, 1]; n[(y < 68) & (y > 42)] = tono; n[(y < 41) & (y > 38)] = 'camisa'; n[y < 14] = 'negro'; t[np.abs(((p[:, 0] - x0) % 53) - 26) < .5] = .7
        for a, b in VE: t[(np.abs(p[:, 0] - x0 - (a + b) / 2) < (b - a) / 2 + 3) & (np.abs(y - 141) < 61)] = .45
        return n.astype(str), t
    q = caja(v(x0 + 318, 114, 0), (319, 121, 9), 9, mat, 'tr', 1); d0 = q.d
    def d_(p):
        o = d0(p)
        for cx, w, cy, h in hoyos: a = np.abs(p[:, 0] - cx) - w + 7; b = np.abs(p[:, 1] - cy) - h + 7; o = np.maximum(o, -(np.hypot(np.maximum(a, 0), np.maximum(b, 0)) + np.minimum(np.maximum(a, b), 0) - 7))
        return o
    q.d = d_; P = [q, caja(v(x0 + 318, 230, 3), (322, 6, 10), 3, 'acero', 'te', 1), caja(v(x0 + 327, 211, 9), (74, 6, 4), 2, 'negro', 'dn', .5), caja(v(x0 + 327, 211, 13), (60, 2.4, 1), 1, 'ampolleta', 'lz', .3), caja(v(x0 + 327, 3, 10), (74, 3, 5), 1, 'amarillo2', 'um', .4)]
    for s, c in ((1, PU[1]), (-1, PU[0])): P += [caja(v(x0 + c + s * 5, 104, 8), (4.4, 100, 4), 1.4, 'acero', f'ho{s}', .5), cono(v(x0 + c - s * 8, 60, 10), v(x0 + c - s * 8, 166, 10), 2, 2, 'amarillo2', f'pm{s}', .4)]
    for a in (22, 140, 420, 540): P += [caja(v(x0 + a + 26, 27, 9), (30, 3, 2), 1, 'negro', f'rj{a}', .3)]
    m.vol(SIN(P)); m.dibujo(lambda d, p, k: (d.ellipse((*p(x0 + 226, 72), *p(x0 + 252, 46)), fill=TIN), d.ellipse((*p(x0 + 228, 70), *p(x0 + 250, 48)), fill=col), manos(d, p, k, ((x0 + 90, 40, 1.6, 9), (x0 + 452, 60, 1.7, 8), (x0 + 474, 48, 1.6, 6), (x0 + 580, 142, 1.7, 9)))))
    return m


HORM = ['#1a1826', '#2c2938', '#45404f', '#625c68', '#837b82']; ROJA = (1.5, .36, .3)


def cinta(d, p, k, x0, x1, y0, y1, sube=0., paso=66, dos=()):
    """La franja amarilla que lleva a la Línea 2: es la misma que se ve desde el tren."""
    Y = lambda x, y: y + (x - x0) * sube
    d.polygon([p(x0, Y(x0, y1 + 2)), p(x1, Y(x1, y1 + 2)), p(x1, Y(x1, y0 - 2)), p(x0, Y(x0, y0 - 2))], fill=TIN); d.polygon([p(x0, Y(x0, y1)), p(x1, Y(x1, y1)), p(x1, Y(x1, y0)), p(x0, Y(x0, y0))], fill='#ffc728'); d.polygon([p(x0, Y(x0, y0 + 4)), p(x1, Y(x1, y0 + 4)), p(x1, Y(x1, y0)), p(x0, Y(x0, y0))], fill='#c48a10'); m_ = (y0 + y1) / 2 + 1; h = (y1 - y0) * .34
    for x in np.arange(x0 + 34, x1 - 20, paso):
        if any(abs(x - q) < 40 for q in dos): continue
        d.polygon([p(x - 15, Y(x, m_ + h)), p(x + 1, Y(x, m_)), p(x - 15, Y(x, m_ - h)), p(x - 4, Y(x, m_ - h)), p(x + 14, Y(x, m_)), p(x - 4, Y(x, m_ + h))], fill='#16141f')
    for q in dos: d.ellipse((*p(q - 14, Y(q, m_) + 14), *p(q + 14, Y(q, m_) - 14)), fill='#16141f'); letra(d, p, k, q, Y(q, m_), '2', 18, '#ffc728', '#16141f', .2)


def muro(L, sem, techo=316, sube=0.):
    c = liso(HORM, sem); y = L.U - L.X * sube; j = (np.abs(L.X % 110 - 55) < .8) | (np.abs(y % 74 - 73) < .8); c[j] *= .62; h = np.hypot(L.X % 110 - 11, y % 74 - 12); c[h < 2] *= .45; s = np.clip(y / 24, 0, 1); c *= (.55 + .45 * s)[..., None]
    t = y > techo; c[t] = (G('#14121e') * (1 + .5 * np.clip((y - techo) / 60, 0, 1))[..., None])[t]; c[np.abs(y - techo) < 1.4] = G(TIN); q = (y > techo + 9) & (y < techo + 15) & (np.abs(L.X % 192 - 96) < 62); c[q] = G('#ff6a5a'); return c


def l1():
    L = Lona(960, -181, 359); m = L.pon(np.where((L.U > 0)[..., None], muro(L, 41), suelo(L, ['#201e2c', '#38343f', '#565059', '#77707a', '#99919a'], 10)))
    m.dibujo(lambda d, p, k: (cinta(d, p, k, 0, 960, 196, 234, dos=(640, 846)), [d.line([p(x, 1), p(x + 24, 12)], fill='#16141f', width=int(9 * k)) for x in range(-40, 960, 58)] and None))
    m.dibujo(lambda d, p, k: d.rectangle((*p(0, 13), *p(960, 11.6)), fill=TIN)); tren(m, -96, 'rojop', '#e22640')
    P = [caja(v(722, 26, -2), (74, 27, 26), 2, 'marmol', 'pe', 1), caja(v(722, 55, -2), (66, 5, 22), 1.6, 'marmol', 'pe', 2), caja(v(722, 26, 25), (44, 12, 1), .6, 'bronces', 'pl', .4)] + jinete(v(716, 120, 0), 1.45)
    vol_en(m, SIN(P), [(722, 0, 92)]); Q = pilar(578, 330) + pilar(914, 330)
    for i, (x, y, mt, w, h, a) in enumerate(((632, -20, 'cuero', 20, 13, 0), (606, 6, 'verdep', 15, 11, 8), (836, -16, 'azulm', 18, 14, -4), (868, -20, 'rojop', 15, 11, 9), (848, 12, 'amarillo2', 15, 10, 5))): Q += maleta(x, y, 14 - i, mt, w, h, a, f'm{i}')
    Q += bolsa(812, -26, 18, 'camisa') + mochila(664, -26, 16, 'verdep'); vol_en(m, SIN(Q), [(578, -24, 34), (914, -24, 34), (626, -20, 40), (850, -18, 48)])
    def f(d, p, k):
        letra(d, p, k, 722, 26, '¡VIVA EL 18!', 9, '#ffec9a', '#0d1a1a', .4); banderines(d, p, k, 604, 300, 890, 292, 34, 17); banderines(d, p, k, 650, 172, 806, 210, 34, 10); volantin(d, p, k, 640, 128, 20, 0, .5, 7); volantin(d, p, k, 860, 150, 19, 3, -.4, 7)
        manos(d, p, k, ((626, 176, 1.9, 9), (838, 96, 1.9, 9), (862, 84, 1.8, 7), (944, 150, 1.8, 9)))
        r = np.random.RandomState(6)
        for i in range(17): x, y = r.uniform(10, 950), r.uniform(-168, -24); t = 1.1 + .7 * (-y / 181); d.polygon([p(x - 9 * t, y), p(x + 6 * t, y + 4 * t), p(x + 9 * t, y - 3 * t), p(x - 6 * t, y - 6 * t)], fill=('#d4c8ae', '#b84a50', '#d4c8ae', '#4a62a8')[i % 4], outline=TIN)
        for x in range(82, 960, 218): flecha(d, p, k, x, -137, 1.)
    m.dibujo(f); return m.noche([(x, 330, 100, .75, ROJA) for x in (96, 288, 480, 672, 864)] + [(231, 110, 120, .55, (1.2, 1.05, .8)), (231, -40, 120, .42, (1.2, 1.05, .8)), (722, 130, 96, .7, (1.05, 1., .8)), (740, -90, 200, .2)], (.58, .52, .64))


def escalera():
    """El relieve de los jinetes sube con la escalera. Debajo, los 24 peldaños, con su fondo para pelear y su cara de adelante."""
    L = Lona(576, -181, 575); y = L.U - L.X * PEND; w = muro(L, 43, 316, PEND); n = np.floor(L.X / 24); al = n * 9; k = al - L.U          # k: cuánto baja desde el borde de atrás de cada peldaño
    g = onda(L.H, L.W, 16, 20, 9, 3) * .8 + onda(L.H, L.W, 4, 6, 8, 4); h = np.clip(k / 150, 0, 1); pi = mezcla(['#201e2c', '#38343f', '#565059', '#77707a', '#99919a'], 1.55 + .5 * tramos(g, (-.2, .05, .28), .16) / 1.5 + .7 * h) * (.93 + .1 * (n % 2))[..., None]
    fx = L.X - n * 24; pi[fx < 2.2] = G('#fff0a0') * .95; pi[(fx >= 2.2) & (fx < 5.4)] = G('#d99a1c'); pi[fx > 21.6] *= .55; b = ((L.X % 12) - 6) ** 2 + ((k - 6) * 1.3) ** 2; pi[(k < 12) & (k > 0)] = G('#c9962e'); pi[(b < 14) & (k < 12) & (k > 0)] = G('#ffe07a')
    fr = liso(['#0e0d18', '#191724', '#272433', '#383444', '#4c4758'], 44) * np.interp(k, [150, 156, 200, 420], [.5, 1.15, .9, .5])[..., None]; fr[np.abs(L.X % 96 - 1) < 1.2] *= .5; fr[(k > 150) & (k < 155)] = G('#0c0913'); fr[(k > 155) & (k < 160)] = G('#8a6a10')
    m = L.pon(np.where((k < 0)[..., None], w, np.where((k < 150)[..., None], pi, fr))); Y = lambda x: x * PEND
    m.dibujo(lambda d, p, q: cinta(d, p, q, 0, 576, 226, 262, PEND, 72, dos=(140, 428)))
    P = [cono(v(-30, Y(-30) + 62, -4), v(610, Y(610) + 62, -4), 9, 9, 'marmol', 'cor', 1)]
    for i, x in enumerate((104, 292, 480)): P += jinete(v(x, Y(x) + 126, 0), 1.16, f'c{i}', espada=i != 1, lado=8)
    antes = np.asarray(m.im).copy(); m.vol(SIN(P)); Q = []                      # el pasamanos va delante del relieve
    Q += [cono(v(-20, Y(-20) + 111, 16), v(600, Y(600) + 111, 16), 5, 5, 'acero', 'ba', .6)] + [cono(v(x, Y(x) + 2, 16), v(x, Y(x) + 111, 16), 3.4, 3.4, 'acero', f'bb{x}', .5) for x in range(12, 576, 96)]
    m.vol(SIN(Q)); a = np.asarray(m.im).copy(); a[k > 1] = antes[k > 1]; m.im = Image.fromarray(a, 'RGBA')
    def f(d, p, q):
        banderines(d, p, q, 24, Y(24) + 224, 216, Y(216) + 214, 30, 11); banderines(d, p, q, 330, Y(330) + 220, 560, Y(560) + 214, 34, 13); volantin(d, p, q, 206, Y(206) + 176, 20, 1, .5, 7); volantin(d, p, q, 392, Y(392) + 178, 19, 2, -.3, 7)
        manos(d, p, q, ((40, Y(40) + 168, 1.8, 9), (560, Y(560) + 176, 1.8, 9)))
        for x, u in ((70, 60), (190, 96), (260, 40), (370, 110), (470, 66), (540, 100)): z = np.floor(x / 24) * 9 - u; d.polygon([p(x - 9, z), p(x + 7, z + 4), p(x + 9, z - 4), p(x - 7, z - 7)], fill='#d4c8ae' if x % 20 else '#b84a50', outline=TIN)
    m.dibujo(f); return m.noche([(x, Y(x) + 330, 96, .75, ROJA) for x in (96, 288, 480)] + [(x, Y(x) + 140, 74, .5, (1.05, 1., .8)) for x in (104, 292, 480)] + [(300, Y(300) - 80, 200, .22)], (.58, .52, .64))


def mezanina():
    """Arriba: el plano de la red, el puesto de completos abandonado y la máquina de tarjetas con la pantalla rota."""
    L = Lona(576, -181, 359); m = L.pon(np.where((L.U > 0)[..., None], muro(L, 47), suelo(L, ['#26222e', '#423c46', '#645b62', '#887d80', '#aca09e'], 16)))
    m.dibujo(lambda d, p, k: (cinta(d, p, k, 0, 576, 196, 234, dos=(66, 330)), [d.line([p(x, 1), p(x + 24, 12)], fill='#16141f', width=int(9 * k)) for x in range(-20, 576, 58)] and None)); m.dibujo(lambda d, p, k: d.rectangle((*p(0, 13), *p(576, 11.6)), fill=TIN))
    P = [caja(v(262, 106, -2), (122, 66, 5), 3, 'acero', 'ma', 1), caja(v(262, 106, 4), (114, 58, 1), 1, 'lona2', 'mb', .5)] + [cono(v(262 + s * 96, -6, 0), v(262 + s * 96, 44, 0), 4, 4, 'acero', f'mp{s}', .5) for s in (1, -1)]
    m.vol(SIN(P))
    def plano(d, p, k):
        letra(d, p, k, 262, 152, 'RED DE METRO', 10, '#24263c', '#e4d2a8', .2)
        for i, c in enumerate(('#dc1936', '#e9a619', '#11775f', '#58559c', '#2a8fc0')): y = 138 - i * 15; Q = [p(160, y), p(232, y), p(270, 62 + i * 17), p(364, 62 + i * 17)]; d.line(Q, fill=TIN, width=int(6.4 * k), joint='curve'); d.line(Q, fill=c, width=int(4.2 * k), joint='curve'); [d.ellipse((*p(x - 2.6, y + 2.6), *p(x + 2.6, y - 2.6)), fill='#fff6e2', outline=TIN) for x in range(168, 232, 16)]
        d.ellipse((*p(243, 113), *p(261, 95)), outline='#b5202b', width=int(2.4 * k)); letra(d, p, k, 306, 146, 'AQUÍ NO', 9, '#b5202b', '#e4d2a8', .2, 8)
    m.dibujo(plano); K = [caja(v(462, 42, 6), (62, 42, 16), 2, tablas('tablablanca', 14, colores=['tablaroja', 'tablablanca', 'tablaazul']), 'pu', 1), caja(v(462, 86, 8), (68, 3.4, 20), 1.4, 'tabla', 'pt', 1)] + [cono(v(462 + s * 60, 86, 0), v(462 + s * 60, 176, 0), 3, 3, 'acero', f'po{s}', .5) for s in (1, -1)] + [caja(v(462, 181, 4), (74, 11, 22), 4, tablas('tablaroja', 18, colores=['tablaroja', 'tablablanca']), 'to', 1)]
    K += [rueda(v(430, 98, 12), 9, 9, 1.4, 'olla', 'ol', .8, giro(0, 90, 0)), rueda(v(452, 96, 14), 5, 7, 1, 'plast', 'k1', .5, giro(0, 90, 0)), rueda(v(466, 96, 14), 5, 7, 1, 'amarillo2', 'k2', .5, giro(0, 90, 0)), elip(v(494, 94, 14), (17, 5, 6), 'lona2', 'pn', 1), elip(v(494, 97, 15), (18, 3.4, 4), 'plast', 'pv', .6)]
    K += [caja(v(104, 62, 0), (27, 62, 14), 3, 'azulm', 'mq', 1), caja(v(104, 88, 13), (19, 18, 2), 1.4, 'tinta', 'mp', .4), caja(v(104, 52, 13), (15, 6, 2), 1, 'acero', 'mr', .4), caja(v(104, 120, 4), (29, 7, 15), 2, 'amarillo2', 'mt', 1)] + pilar(26, 330) + pilar(566, 330)
    K += maleta(168, -20, 14, 'cuero', 19, 13, 6) + bolsa(200, -26, 16, 'camisa') + valla(330, -24, 40, 74) + bolsa(390, -22, 16, 'rojop'); vol_en(m, SIN(K), [(462, -4, 76), (104, -2, 36), (26, -24, 34), (566, -24, 34), (184, -20, 34), (330, -22, 34)])
    def f(d, p, k):
        letra(d, p, k, 462, 181, 'COMPLETOS', 14.5, '#fff6e2'); letra(d, p, k, 104, 90, 'SIN', 9, '#ff7a6a', TIN, .3); letra(d, p, k, 104, 79, 'SALDO', 9, '#ff7a6a', TIN, .3); d.line([p(90, 104), p(102, 90), p(97, 82), p(114, 72)], fill=(220, 236, 255, 200), width=int(1.2 * k))
        banderines(d, p, k, 52, 300, 300, 296, 30, 15); banderines(d, p, k, 300, 296, 542, 300, 34, 15); volantin(d, p, k, 372, 150, 19, 0, .4, 7); manos(d, p, k, ((160, 172, 1.8, 9), (398, 116, 1.8, 9), (74, 108, 1.7, 7)))
        for x, y, i in ((60, -60, 0), (150, -120, 1), (240, -50, 0), (350, -100, 2), (420, -150, 0), (520, -70, 1)): d.polygon([p(x - 12, y), p(x + 8, y + 5), p(x + 12, y - 4), p(x - 8, y - 9)], fill=('#d4c8ae', '#b84a50', '#4a62a8')[i], outline=TIN)
        for x in (82, 300, 518): flecha(d, p, k, x, -137)
    m.dibujo(f); return m.noche([(x, 330, 100, .72, (1.35, .7, .45)) for x in (96, 288, 480)] + [(462, 140, 70, .5, (1.3, .95, .55)), (262, 110, 90, .4), (290, -90, 220, .24)], (.58, .52, .64))


def l2():
    """Se sale al aire: hormigón bajo la autopista, la ciudad detrás y el tren de la Línea 2 esperando con la puerta abierta."""
    L = Lona(960, -181, 359); con = liso(['#2c2836', '#4a4352', '#6f6670', '#968a8c', '#bdb0a8'], 51); con[(np.abs(L.X % 110 - 55) < .8) | (np.abs(L.U % 62 - 61) < .8)] *= .6; con *= np.clip(.6 + L.U / 60, .6, 1)[..., None]; techo = (L.U > 304); con[techo] = (G('#26222e') * (.9 + .5 * (L.U - 304) / 55)[..., None])[techo]; con[np.abs(L.U - 304) < 1.4] = G(TIN); q = (L.U > 312) & (L.U < 318) & (np.abs(L.X % 192 - 96) < 62); con[q] = G('#ffe0a0')
    a = np.ones((L.H, L.W)); a[(L.U > 66) & (L.U < 304)] = 0; m = L.pon(np.where((L.U > 0)[..., None], con, suelo(L, ['#3b3542', '#5a525c', '#857a80', '#aea29e', '#d0c4b8'], 18, dx=0)), a)
    m.dibujo(lambda d, p, k: ([d.line([p(x, 1), p(x + 24, 12)], fill='#c48a10', width=int(9 * k)) for x in range(-20, 960, 58)] and None)); P = []
    for x in (60, 300, 470): P += [cono(v(x, -26, -4), v(x, 214, -4), 19, 16, 'cemento', f'pi{x}', 3)] + [cono(v(x, 208, -4), v(x + s * 58, 318, -4), 14, 17, 'cemento', f'pi{x}', 8) for s in (1, -1)] + [rueda(v(x, 110, -4), 19, 9, .8, 'amarillo2', f'pf{x}', .5, giro(0, 90, 0))]
    P += [cono(v(-10, y, 2), v(520, y, 2), 2.8, 2.8, 'acero', f'ba{y}', .4) for y in (72, 88)] + [cono(v(x, 0, 2), v(x, 88, 2), 2.2, 2.2, 'acero', f'bv{x}', .4) for x in range(10, 480, 34)]
    vol_en(m, SIN(P), [(60, -24, 34), (300, -24, 34), (470, -24, 34)]); tren(m, 484, 'amarillo2', '#ffd100'); K = banca(200, -14, 56, 'amarillo2') + mochila(168, 22, 4, 'rojop') + bolsa(248, -28, 14, 'camisa') + maleta(402, -20, 12, 'azulm', 20, 14, -5) + maleta(378, -22, 16, 'cuero', 16, 11, 8) + valla(118, -20, 40, 80)
    vol_en(m, SIN(K), [(200, -16, 62), (392, -20, 40), (118, -20, 30)])
    def f(d, p, k):
        d.rectangle((*p(136, 214), *p(268, 118)), fill=TIN); d.rectangle((*p(139, 211), *p(265, 121)), fill='#1d2a5a'); letra(d, p, k, 202, 194, 'AL PARQUE', 14.5, '#ffd100', '#1d2a5a', .2); letra(d, p, k, 202, 172, 'O A LA CASA', 11.5, '#fff6e2', '#1d2a5a', .2); letra(d, p, k, 202, 146, 'USTED DECIDE', 11, '#ffd100', '#1d2a5a', .2)
        for x in (150, 254): d.line([p(x, 304), p(x, 214)], fill=TIN, width=int(2.4 * k))
        banderines(d, p, k, 60, 286, 300, 280, 34, 15); banderines(d, p, k, 310, 280, 470, 280, 24, 10); volantin(d, p, k, 400, 168, 21, 0, .4, 8); volantin(d, p, k, 94, 190, 18, 2, -.4, 8); r = np.random.RandomState(9)
        for i in range(18): x, y = r.uniform(10, 950), r.uniform(-168, -26); t = 1.1 + .7 * (-y / 181); d.polygon([p(x - 9 * t, y), p(x + 6 * t, y + 4 * t), p(x + 9 * t, y - 3 * t), p(x - 6 * t, y - 6 * t)], fill=('#d4c8ae', '#b84a50', '#d4c8ae', '#4a62a8')[i % 4], outline=TIN)
        for x in (160, 378, 596): flecha(d, p, k, x, -137)
    m.dibujo(f); return m.noche([(x, 316, 100, .7, (1.35, .92, .45)) for x in (96, 288, 480, 672, 864)] + [(811, 110, 120, .6, (1.2, 1.05, .8)), (811, -40, 130, .45, (1.2, 1.05, .8)), (400, -90, 220, .24)], (.58, .52, .66))


ZONAS = dict(l1=l1, escalera=escalera, mezanina=mezanina, l2=l2)
if __name__ == '__main__':
    for n in sys.argv[1:-1] or ZONAS: m = ZONAS[n](); m.im.save(os.path.join(sys.argv[-1], f'co-{n}.png')); print(n, m.im.size, flush=True)
