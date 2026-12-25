#!/usr/bin/env python3
"""Lo grande del parque: cielo con cordillera, el bosque del fondo, la tierra apisonada y el humo. `python3 fondo.py <capa>… <carpeta>`"""
from taller import *
G = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], F)


def onda(H, W, fx, fy, semilla, oct=5, vuelta=True):
    """Ruido suave de octavas; con `vuelta`, el borde derecho calza con el izquierdo."""
    r = np.random.RandomState(semilla); o = np.zeros((H, W), F); a = 1.; t = 0
    for k in range(oct):
        nx, ny = max(2, int(fx * 2 ** k)), max(2, int(fy * 2 ** k)); g = r.uniform(-1, 1, (ny + 3, nx)).astype(F)
        x = np.arange(W) / W * nx; y = np.arange(H) / H * ny; i, j = x.astype(int), y.astype(int); u, w = x - i, y - j; u = u * u * (3 - 2 * u); w = (w * w * (3 - 2 * w))[:, None]
        A = g[np.ix_(j, i % nx)] * (1 - u) + g[np.ix_(j, (i + 1) % nx)] * u; B = g[np.ix_(j + 1, i % nx)] * (1 - u) + g[np.ix_(j + 1, (i + 1) % nx)] * u; o += a * (A * (1 - w) + B * w); t += a; a *= .52
    return o / t


def tramos(x, cortes, blando=.012):
    """De un valor continuo a pisos con borde casi seco: el color por zonas del juego."""
    return sum(np.clip((x - c) / blando + .5, 0, 1) for c in cortes)


def mezcla(col, t):
    C = np.stack([G(c) for c in col]); t = np.clip(t, 0, len(col) - 1.001); i = t.astype(int); return C[i] + (C[i + 1] - C[i]) * (t - i)[..., None]


def cielo():
    e = 1.3; W, H = int(1530 * e), int(394 * e); Y = np.linspace(0, 1, H)[:, None] * np.ones((1, W)); r = np.random.RandomState(8)
    rgb = mezcla(['#120c34', '#1d1149', '#371a63', '#5f2371', '#983470', '#d65a5c', '#f59a55'], np.interp(Y, [0, .2, .4, .55, .68, .8, .9], range(7)))
    est = r.uniform(0, 1, (H, W)) > .99935; est &= Y < .5; b = nd.gaussian_filter(est.astype(F), .62) * 2.6; rgb += (b * np.clip(1.1 - Y * 2, 0, 1))[..., None] * G('#fff2d8')
    n = onda(H, W, 5, 13, 3, 6) + .35 * onda(H, W, 16, 40, 4, 4) - .16 + .42 * np.exp(-((Y - .5) / .2) ** 2); luz = n - np.roll(n, int(5 * e), 0)       # nubes echadas, encendidas por abajo
    t = tramos(n, (.17, .27)) ; m = np.clip(t, 0, 1)[..., None] * .82; base = mezcla(['#241452', '#4b1f69', '#8a2f6f', '#d9535a', '#ff9d52'], np.interp(Y, [.05, .3, .5, .68, .82], range(5)))
    osc = np.where((t > 1.5)[..., None], base * .72, base); fil = np.clip((-luz - .035) / .03, 0, 1)[..., None] * np.clip((Y - .22) * 4, 0, 1)[..., None]; osc = osc + (mezcla(['#b8406e', '#ff9a58', '#ffd27a'], np.interp(Y, [.3, .6, .8], range(3))) - osc) * fil * .8
    rgb = rgb * (1 - m) + osc * m
    # cordillera: dos filos con nieve; la cara que mira al poniente todavía guarda color
    X = np.arange(W)
    for k, (alto, amp, sem, nieve) in enumerate(((.60, .20, 21, 1), (.72, .11, 22, 0))):
        f = onda(1, W, 7 + 3 * k, 1, sem, 8)[0]; f = np.abs(f) * -1.5 + .35; cres = (alto - amp * (f - f.min()) / (f.max() - f.min())) * H; yy = np.arange(H)[:, None]; dentro = yy > cres
        prof = (yy - cres) / H; pend = np.gradient(nd.gaussian_filter1d(cres, 2.2)); g = onda(H, W, 40, 12, sem + 5, 5); corre = (X[None] + (yy - cres) * np.where(pend > 0, .95, -.95)).astype(int) % W; g2 = onda(H, W, 26, 9, sem + 9, 5); cara = pend[corre] * .5 + np.take_along_axis(g2, corre, 1) * .95 + g * .5 + .08
        c = mezcla(['#241748', '#3a2260', '#5b3078', '#8a4584'] if k == 0 else ['#1a1038', '#27164a', '#3a1e58', '#54286a'], 1.5 + tramos(cara, (-.35, .05, .42)) - 1.)
        if nieve: s = (prof < .055 + .05 * g + .03 * np.sin(X / 23.)[None]); c = np.where(s[..., None], mezcla(['#6a4f9a', '#a47fb8', '#f0b3b4', '#ffe0c2'], 1 + tramos(cara, (-.1, .25))), c)
        borde = np.clip(1.4 - np.abs(yy - cres), 0, 1); a = np.clip(yy - cres + .5, 0, 1)[..., None]; rgb = rgb * (1 - a) + c * a; rgb *= 1 - borde[..., None] * .55
        rgb = rgb + (G('#a8406e') - rgb) * (a[..., 0] * np.clip((yy / H - .66) * 2.6, 0, .5))[..., None]
    im = Image.fromarray(rgb.clip(0, 255).astype(np.uint8)).convert('RGBA'); g = Image.new('RGBA', im.size); d = ImageDraw.Draw(g)      # la ciudad, al pie
    x = -10
    while x < W:
        w = r.randint(int(16 * e), int(38 * e)); h = int(r.choice([26, 34, 46, 62, 84], p=[.25, .3, .22, .15, .08]) * e); y0 = int(H * .83) - h; d.rectangle((x, y0, x + w, H), fill=['#1b1038', '#221344', '#2a174c'][r.randint(3)], outline='#0f0a22')
        for wy in range(y0 + 5, int(H * .83), 6):
            for wx in range(x + 4, x + w - 4, 5):
                if r.uniform() < .3: d.rectangle((wx, wy, wx + 2, wy + 2), fill=['#ffcf6a', '#ffb052', '#ffe7ae'][r.randint(3)])
        x += w + r.randint(0, int(12 * e))
    im.alpha_composite(g); return im.convert('RGB')


def bosque():
    """Árboles del parque a contraluz con las luces de la feria entre medio. Se repite cada 960."""
    e = 1.3; A = 960; m = Marco(0, 0, A, 190, e); r = np.random.RandomState(31); S0 = [(r.uniform(0, A), r.uniform(74, 132), r.uniform(20, 34)) for _ in range(44)]
    def f(d, p, k):
        for x, y, _ in S0:
            for o in (-A, 0, A): q = p(x + o, y); b = p(x + o + 3, 0); d.line((*q, *b), fill='#0f0a24', width=int(3.6 * k))
    m.dibujo(f); P = [(x + o, y + r.normal(0, 6), q) for x, y, q in S0 for o in (-A, 0, A) if -60 < x + o < A + 60]
    for t, (rad, dy) in enumerate(((1., 0), (.8, -26))): pass
    r2 = np.random.RandomState(5); M = [(x + dx, y + dy, q * f_) for x, y, q in S0 for dx, dy, f_ in ((0, 0, 1), (q * .7, -12, .7), (-q * .7, -10, .72), (0, -24, .6))]
    m.hojas([(x + o, y, q) for x, y, q in M for o in (-A, 0, A) if -50 < x + o < A + 50], 15, 77, .9, luz=(.2, 1))
    m.hojas([(x, 20 + r2.normal(0, 7), 21) for x in range(-20, A + 40, 20)], 13, 78, -.6)
    m.noche([(x, y, 46, .55) for x, y in ((90, 40), (330, 52), (560, 36), (800, 50))], (.30, .25, .50))
    a = np.asarray(m.im, F).copy(); a[..., :3] = a[..., :3] * .8 + G('#4a1f5c') * .2; W = a.shape[1]; w = int(24 * e); m.im = Image.fromarray(a.clip(0, 255).astype(np.uint8), 'RGBA')
    L = [(r.uniform(0, A), r.uniform(14, 74)) for _ in range(90)]
    def g(d, p, k):
        for i, (x, y) in enumerate(L): q = p(x, y); c = 1.5 * k * (1 + i % 3 * .3); d.ellipse((q[0] - c, q[1] - c, q[0] + c, q[1] + c), fill=['#ffd98a', '#ffb45a', '#fff0c0', '#ff8a6a'][i % 4])
    return m.dibujo(g).brillo(L, 8, a=.5).im


def suelo():
    """Tierra apisonada: huellas, piedras, aserrín, servilletas y tapas. Se repite cada 960; arriba está más lejos y todo se achica."""
    e = 1.3; W, H = int(960 * e), int(159 * e); yy = np.linspace(0, 1, H)[:, None]; prof = 1 / (1.9 - 1.05 * yy); fila = np.cumsum(1 / prof[:, 0]); fila = fila / fila[-1]
    r = np.random.RandomState(12); alto = np.zeros((H, W), F); X = np.arange(W)
    base = onda(H * 2, W, 9, 7, 5, 6); fino = onda(H * 2, W, 90, 60, 6, 3); j = (fila * (2 * H - 1)).astype(int); alto = base[j] * .62 + fino[j] * .42
    R = np.asarray(mezcla(['#2f1a33', '#4a2a3c', '#653b43', '#80504b', '#9a6a55'], 2.05 + tramos(alto, (-.3, -.12, .08, .26), .05) * .62 - 1.25 + (1 - yy) * .5), F)
    dy = np.gradient(nd.gaussian_filter(alto, (.8, 1.2), mode=('nearest', 'wrap')), axis=0); R += (np.clip(dy * 9, -1, 1) * 26)[..., None] * np.array([1, .82, .8])
    im = Image.fromarray(R.clip(0, 255).astype(np.uint8)).convert('RGBA'); ss = 3; g = Image.new('RGBA', (W * ss, H * ss)); d = ImageDraw.Draw(g)
    def elipse(x, y, a, b, c):
        for o in (-W, 0, W): d.ellipse(((x + o - a) * ss, (y - b) * ss, (x + o + a) * ss, (y + b) * ss), fill=c)
    for i in range(430):                                               # piedras con su luz y su sombra
        t = r.uniform(.03, 1); y = t * H; k = (.5 + .8 * t) * e; a = r.choice([1.2, 1.8, 2.6, 4.2], p=[.45, .33, .17, .05]) * k; x = r.uniform(0, W); c = r.randint(3)
        elipse(x + a * .3, y + a * .4, a * 1.25, a * .66, (24, 12, 30, 190)); elipse(x, y, a, a * .6, ['#7b5560', '#8f6a63', '#674656'][c]); elipse(x - a * .2, y - a * .2, a * .55, a * .26, ['#b08a80', '#c39c82', '#93707a'][c])
    for i in range(520):                                               # aserrín y paja
        t = r.uniform(.02, 1); k = (.5 + .8 * t) * e; x, y = r.uniform(0, W), t * H; a = r.uniform(0, 3.14); l = r.uniform(1.5, 5) * k; q = (np.cos(a) * l, np.sin(a) * l * .5)
        for o in (-W, 0, W): d.line(((x + o) * ss, y * ss, (x + o + q[0]) * ss, (y + q[1]) * ss), fill=[(214, 160, 96, 210), (176, 120, 78, 200), (236, 196, 128, 200)][i % 3], width=max(1, int(k * ss * .6)))
    for i in range(30):                                                # huellas de quienes salieron corriendo, todas para el mismo lado
        t = r.uniform(.1, 1); k = (.5 + .8 * t) * e; x, y = r.uniform(0, W), t * H; elipse(x, y, 7.5 * k, 2.6 * k, (38, 18, 38, 120)); elipse(x + 10 * k, y, 3.2 * k, 2.2 * k, (38, 18, 38, 120))
    for i in range(20):                                                # servilletas y vasos aplastados
        t = r.uniform(.06, .98); k = (.5 + .8 * t) * e; x, y = r.uniform(0, W), t * H; a = r.uniform(0, 6.28); P = [(np.cos(a + q) * 6.4 * k * w, np.sin(a + q) * 3.1 * k * w) for q, w in ((0, 1), (1.3, .8), (2.7, 1.1), (4.2, .85), (5.2, 1))]
        for o in (-W, 0, W):
            d.polygon([((x + o + u + 1.5) * ss, (y + w + 1.6) * ss) for u, w in P], fill=(24, 12, 30, 150)); d.polygon([((x + o + u) * ss, (y + w) * ss) for u, w in P], fill=['#d8c6c0', '#b84a50', '#d8c6c0', '#4a62a8', '#cfa85c'][i % 5]); d.polygon([((x + o + u) * ss, (y + w) * ss) for u, w in P[:3]], fill=['#f0e0d2', '#cf6460', '#f0e0d2', '#6b84c4', '#e6c67c'][i % 5])
    im.alpha_composite(g.resize(im.size, Image.LANCZOS)); a = np.asarray(im.convert('RGB'), F); a *= np.interp(yy, [0, .05, .4, 1], [.55, .8, 1.02, .82])[..., None]
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))


def pasto():
    """Matas de pasto ralo en el borde de la tierra: atan los puestos al suelo. Se repite cada 960."""
    e = 1.6; m = Marco(0, -8, 960, 16, e); r = np.random.RandomState(6); C = ['#1c2c2c', '#2c4a36', '#4b6a3e', '#7f8a4a', '#b9a75c']
    dens = onda(1, 960, 14, 1, 3, 4)[0]; M = [(x, r.uniform(-7, 1), r.uniform(4, 13) * np.clip(.65 + dens[int(x)] * 2, .15, 1.25)) for x in r.uniform(0, 960, 1500)]; M.sort(key=lambda q: -q[1])
    def f(d, p, k):
        for i, (x, y, l) in enumerate(M):
            a = r.normal(0, .5); w = .9
            for o in (-960, 0, 960):
                if not -20 < x + o < 980: continue
                P = [p(x + o - w, y), p(x + o + a * l * .4 - w * .4, y + l * .6), p(x + o + a * l, y + l), p(x + o + a * l * .4 + w * .6, y + l * .55), p(x + o + w, y)]; d.polygon(P, fill=C[min(4, max(0, int(l / 3.1 + (i % 3) - 1)))], outline='#120c1e' if l > 8 else None)
    return m.dibujo(f).noche([(x, 30, 90, .35) for x in range(60, 960, 170)], (.66, .56, .8)).im


def charco(c, a):
    """La luz de un puesto sobre la tierra."""
    W, H = 320, 80; yy, xx = np.mgrid[0:H, 0:W]; q = np.hypot((xx - W / 2) / (W / 2), (yy - H / 2) / (H / 2)); f = np.clip(1 - q, 0, 1) ** 1.5; f += (np.random.RandomState(1).uniform(-.5, .5, f.shape) / 255 * 2) * (f > 0)
    return Image.fromarray(np.dstack([np.ones((H, W, 3)) * G(c), f * a * 255]).clip(0, 255).astype(np.uint8), 'RGBA')


def foco():
    """Una ampolleta encendida con su halo."""
    m = Marco(-16, -16, 16, 16, 2.); ampolletas(m, [(0, 3)], 2.7); A = np.asarray(m.im, F).copy(); W = A.shape[0]; yy, xx = np.mgrid[0:W, 0:W] - (W - 1) / 2; f = np.clip(1 - np.hypot(xx, yy) / (W / 2), 0, 1) ** 2.1 * .62
    al = A[..., 3] / 255; o = al + f * (1 - al); c = (A[..., :3] * al[..., None] + G('#ffc060') * (f * (1 - al))[..., None]) / np.maximum(o, 1e-3)[..., None]; return Image.fromarray(np.dstack([c, o * 255]).clip(0, 255).astype(np.uint8), 'RGBA')


def humo():
    e = 96; yy, xx = np.mgrid[0:e, 0:e] / (e / 2) - 1; n = onda(e, e, 3, 3, 9, 4); a = np.clip(1.05 - np.hypot(xx, yy) - .45 * np.abs(n) + .15 * n, 0, 1); t = np.clip(.55 - yy * .5 + n * .5, 0, 1)
    c = mezcla(['#5a3f70', '#8d6a92', '#c9a0a8'], t * 2); return Image.fromarray(np.concatenate([c, (np.clip(a * 1.5, 0, 1) * 235)[..., None]], 2).clip(0, 255).astype(np.uint8), 'RGBA')


CAPAS = dict(cielo=cielo, bosque=bosque, suelo=suelo, humo=humo, pasto=pasto, foco=foco, charco=lambda: charco('#ffb45a', .5), charcofrio=lambda: charco('#a8dcff', .5))
if __name__ == '__main__':
    for n in sys.argv[1:-1] or CAPAS: im = CAPAS[n](); im.save(os.path.join(sys.argv[-1], n + '.png')); print(n, im.size)
