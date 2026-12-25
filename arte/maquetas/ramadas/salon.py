#!/usr/bin/env python3
"""La Gran Fonda por dentro: muro, piso, barra, escenario, puerta, mesas y faroles. `python3 salon.py <pieza>… <carpeta>`"""
from taller import *
from piezas import botella, barril, olla, empanadas, volantin, guirnalda
from fondo import onda, mezcla, tramos, G, foco, charco
rampa('cobre2', ['#3f1408', '#7d2f12', '#b9551f', '#e27b3a', '#ffb67c'], .9, 14); rampa('paja2', ['#6d4a1c', '#9f732e', '#cfa04a', '#ecc873', '#ffecaf'], .1)
rampa('cortina', ['#2a0410', '#560b1c', '#8a1526', '#bd2c34', '#e65a4c'], .08); rampa('cuadro', ['#5a0d18', '#96182a', '#cf3038', '#ee6250', '#ff9a80']); rampa('lona', ['#6e6473', '#a69aa2', '#dacfca', '#fbf1e4', '#ffffff'])
rampa('chicha', ['#5a2a08', '#9a5312', '#d98c22', '#f6bb45', '#ffe48e'], .8, 22)
BUNG = lambda t: ImageFont.truetype(RAIZ + '/assets/bungee.ttf', int(t))


def bandera(d, p, k, x, y, w, h, onda_=2.6):
    """La bandera chilena, con su estrella, colgada de dos puntas."""
    n = 22; T = np.linspace(0, 1, n); f = lambda u, q: p(x + u * w + 1.2 * np.sin(q * 5 + u * 3) * q, y - q * h - onda_ * np.sin(u * np.pi * 3) * (.3 + q) - 3 * np.sin(u * np.pi))
    pol = lambda u0, u1, q0, q1: [f(u0 + (u1 - u0) * t, q0) for t in T] + [f(u0 + (u1 - u0) * t, q1) for t in T[::-1]]
    d.line(pol(0, 1, 0, 1) + pol(0, 1, 0, 1)[:1], fill='#0d0a16', width=int(3 * k)); d.polygon(pol(0, 1, 0, .52), fill='#f7efe2'); d.polygon(pol(0, 1, .5, 1), fill='#cf2338'); d.polygon(pol(0, .34, 0, .5), fill='#27479f')
    c = f(.17, .25); r = h * .15 * k; d.polygon([(c[0] + r * (1 if i % 2 == 0 else .4) * np.sin(i * np.pi / 5), c[1] - r * (1 if i % 2 == 0 else .4) * np.cos(i * np.pi / 5)) for i in range(10)], fill='#fffaf0')


def ventana(d, p, k, x0, y0, x1, y1):
    X0, Y0 = p(x0, y1); X1, Y1 = p(x1, y0); H = Y1 - Y0; C = ['#150e3a', '#241452', '#451d66', '#7c2c6e', '#c24f5e']
    for i, c in enumerate(C): d.rectangle((X0, Y0 + H * i / 6.4, X1, Y0 + H * (i + 1.6) / 6.4), fill=c)
    r = np.random.RandomState(3)
    for _ in range(26): a, b = r.uniform(X0, X1), r.uniform(Y0, Y0 + H * .45); d.ellipse((a, b, a + k * .7, b + k * .7), fill='#ffeccc')
    M = [(X0, Y1)] + [(X0 + (X1 - X0) * t, Y0 + H * (.62 - .16 * abs(np.sin(t * 5 + 1)) - .05 * np.sin(t * 17))) for t in np.linspace(0, 1, 30)] + [(X1, Y1)]; d.polygon(M, fill='#33205e')
    d.polygon([(X0, Y1)] + [(X0 + (X1 - X0) * t, Y0 + H * (.76 - .05 * abs(np.sin(t * 19)))) for t in np.linspace(0, 1, 40)] + [(X1, Y1)], fill='#120c26')
    for i in range(22): a, b = r.uniform(X0 + 4, X1 - 4), r.uniform(Y0 + H * .78, Y1 - 4); q = r.uniform(.7, 1.5) * k; d.ellipse((a - q, b - q, a + q, b + q), fill=['#ffd98a', '#ffb45a', '#fff0c0'][i % 3])


def muro():
    """Cuatro vanos de 240: ventana al parque, repisa, bandera y pared con chupallas y pailas. Se repite cada 960."""
    A = 960; m = Marco(0, 0, A, 394, 1.3); hueco = lambda p: (np.abs(p[:, 0] - 120) < 62) & (np.abs(p[:, 1] - 186) < 58)
    pared = caja(v(480, 160, -14), (520, 172, 4), 1, lambda p: tablas('tabla', 16)(p), 'pa', 1); d0 = pared.d; pared.d = lambda p: np.maximum(d0(p), np.minimum(62 - np.abs(p[:, 0] - 120), 58 - np.abs(p[:, 1] - 186)))
    m.dibujo(lambda d, p, k: ventana(d, p, k, 52, 122, 188, 250)); P = [pared, caja(v(480, 35, -8), (520, 36, 4), 1, tablas('tablaroja', 24), 'zo', 1), caja(v(480, 73, -4), (520, 3.6, 7), 1.4, tablas('tabla', 120), 'ri', 1)]
    for x in range(0, A + 1, 240): P += [cono(v(x, -4, 0), v(x, 330, 0), 10, 8.6, 'tronco', f'p{x}', 1), caja(v(x, 268, 3), (12, 3.4, 12), 2, 'saco', f'a{x}', 1)] + [cono(v(x, 254, 2), v(x + s * 46, 306, 2), 5, 4.6, 'tronco', f't{x}{s}', 1) for s in (1, -1)]
    P += [cono(v(-20, 312, 6), v(A + 20, 312, 6), 9, 9, 'tronco', 'v1', 1)]
    for x0, x1, y0, y1 in ((56, 184, 127, 127), (56, 184, 245, 245), (56, 56, 124, 248), (184, 184, 124, 248), (120, 120, 126, 246), (56, 184, 186, 186)): P.append(caja(v((x0 + x1) / 2, (y0 + y1) / 2, -6), ((x1 - x0) / 2 + 4.4, (y1 - y0) / 2 + 4.4, 5) if (x0 in (56, 184) and x0 == x1) or y0 in (127, 245) and x0 != x1 else ((x1 - x0) / 2 + 2, (y1 - y0) / 2 + 2, 3), 1, 'tablablanca', 'ma', .6))
    P.append(caja(v(360, 150, -4), (88, 3, 11), 1, 'tabla', 'rep', 1)); P.append(caja(v(360, 208, -4), (88, 3, 11), 1, 'tabla', 'rep2', 1))
    for i, x in enumerate(range(286, 440, 21)): P += botella(x, 153, -3, 1.02 + .08 * (i % 3), ('verde', 'tinto', 'chicha')[i % 3]); P += botella(x + 6, 211, -3, .92, ('chicha', 'verde', 'tinto')[i % 3]) if i % 2 == 0 else SIN([rueda(v(x + 4, 219, -3), 6.4, 7.6, 1.4, 'saco', f'ti{x}', 1, giro(0, 90, 0))])
    for x in (560, 640):                                                                    # herraduras, con la boca hacia arriba para que no se caiga la suerte
        h = aro(v(x, 118, -5), 10, 2.5, 'olla', f'he{x}', 1, None, 1.18); h.d = (lambda d_, x=x: lambda p: np.maximum(d_(p), np.minimum(p[:, 1] - 119, 6.4 - np.abs(p[:, 0] - x))))(h.d); P += SIN([h])
    for i, (x, y) in enumerate(((776, 216), (842, 192), (906, 220))): R = giro(0, 8, 8 * (i - 1)); P += SIN([rueda(v(x, y, -4), 25, 1.6, 1, 'paja2', f'ch{i}', 1, R), elip(v(x, y, 0), (12.5, 12.5, 8), 'paja2', f'ch{i}', 1.5), aro(v(x, y, 1.4), 12, 1.6, 'noche2', f'cc{i}', .6, R)])
    for i, x in enumerate((784, 834, 890)): r_ = (14, 18, 13)[i]; P += SIN([rueda(v(x, 128, -4), r_, 2.6, 1.4, 'cobre2', f'pc{i}', 1), rueda(v(x, 128, -1), r_ * .74, 1.6, .8, 'cobre2', f'pd{i}', 1), cono(v(x, 128 + r_, -4), v(x, 128 + r_ + 20, -4), 2, 1.7, 'fierro', f'pe{i}', 1)])
    for i, x in enumerate((214, 268, 454, 508, 700, 742)):                                  # ristras de ají, junto a los postes
        for j in range(7): q = v(x + (3 if j % 2 else -3), 236 - j * 9, 6); P += SIN([cono(q, q + v(5 if j % 2 else -5, -9, 1), 2.6, .7, 'nacar2' if i % 3 else 'verde', f'aj{i}{j}', .5)])
    m.vol(SIN(P)); m.dibujo(lambda d, p, k: bandera(d, p, k, 528, 262, 144, 96))
    r = np.random.RandomState(14); m.hojas([(x + o + r.normal(0, 6), 372 + r.normal(0, 8), 30) for x in np.arange(12, A, 24) for o in (0,)] + [(x, 372, 30) for x in (-12, A + 12)], 19, 51, .3)
    m.hojas([(x, 344 + (i * 7 % 11), 15) for i, x in enumerate(range(-6, A + 12, 16))], 16, 52, 1.2)
    return m.noche([(x, 286, 86, .72) for x in (0, 240, 480, 720, 960)] + [(120, 186, 60, .12, (.7, .6, 1.3)), (360, 180, 80, .2), (850, 170, 90, .2)], (.44, .35, .46)).im


rampa('noche2', ['#07060d', '#13111c', '#231f2e', '#393345', '#5c5469'], .2); rampa('nacar2', ['#6a0a12', '#a3141d', '#d92b2b', '#f4573f', '#ff9a72'], .7, 16)


def duela():
    """Piso de tablas largas, con aserrín, manchas de vino y serpentinas. Se repite cada 960."""
    e = 1.3; W, H = int(960 * e), int(159 * e); r = np.random.RandomState(3); filas = [0]; h = 13.
    while filas[-1] < 159: filas.append(filas[-1] + h); h *= 1.17
    y = (np.arange(H) + .5) / e; i = np.searchsorted(filas, y, 'right') - 1; X = np.arange(W) / e; tono = np.zeros((H, W), F); junta = np.zeros((H, W), bool)
    for k in range(len(filas) - 1):
        m = i == k; cortes = np.sort((np.arange(4) * 240 + r.uniform(-70, 70) + r.uniform(-40, 40, 4)) % 960); t = np.searchsorted(cortes, X) % 4; v_ = r.uniform(-.55, .55, 4)[t]; tono[m] = v_
        for c in cortes: junta[np.ix_(m, np.abs((X - c + 480) % 960 - 480) < 1.)] = True
        junta |= (np.abs(y - filas[k + 1]) < .9)[:, None]
    veta = onda(H * 3, W, 8, 160, 5, 4)[::3]; n = tono + veta * 1.7; C = mezcla(['#2c1420', '#4a2226', '#6e352b', '#8f4b33', '#b06a41'], 1.9 + tramos(n, (-.6, -.2, .15, .5), .08) * .5 - 1. + np.linspace(.35, .5, H)[:, None])
    brillo = np.exp(-((y[:, None] - np.array(filas)[i][:, None] - 1.8) / 1.2) ** 2); C += (brillo * 20)[..., None] * np.array([1, .75, .6]); C[junta] = C[junta] * .38
    im = Image.fromarray(C.clip(0, 255).astype(np.uint8)).convert('RGBA'); ss = 3; g = Image.new('RGBA', (W * ss, H * ss)); d = ImageDraw.Draw(g)
    for q in range(8):
        x, t = r.uniform(0, W), r.uniform(.1, .95); a = r.uniform(14, 34) * (.5 + .7 * t)
        for o in (-W, 0, W): d.ellipse(((x + o - a) * ss, (t * H - a * .2) * ss, (x + o + a) * ss, (t * H + a * .2) * ss), fill=(58, 10, 28, 95))
    for q in range(900):
        t = r.uniform(.02, 1); k = (.5 + .8 * t) * e; x = r.normal(r.choice([.15, .5, .8]) * W, W * .09); a = r.uniform(0, 3.1); l = r.uniform(1, 3.2) * k
        for o in (-W, 0, W): d.line(((x + o) * ss, t * H * ss, (x + o + np.cos(a) * l) * ss, (t * H + np.sin(a) * l * .5) * ss), fill=[(232, 178, 108, 190), (200, 138, 82, 170), (250, 212, 150, 190)][q % 3], width=max(1, int(k * ss * .5)))
    for q in range(11):
        t = r.uniform(.05, .95); k = (.5 + .8 * t) * e; x = r.uniform(0, W); f = r.uniform(0, 6); c = ['#cf2f3f', '#f3e6d2', '#3a5cb4'][q % 3]
        for o in (-W, 0, W): P = [((x + o + u * 3.4 * k) * ss, (t * H + 2.6 * k * np.sin(u * 1.5 + f)) * ss) for u in np.linspace(0, 7, 24)]; d.line([(a + 3, b + 4) for a, b in P], fill=(20, 8, 24, 130), width=int(2. * k * ss * .6)); d.line(P, fill=c, width=int(2. * k * ss * .6))
    im.alpha_composite(g.resize(im.size, Image.LANCZOS)); a = np.asarray(im.convert('RGB'), F); a *= np.interp(np.linspace(0, 1, H), [0, .05, .4, 1], [.5, .78, 1., .8])[:, None, None]; return Image.fromarray(a.clip(0, 255).astype(np.uint8))


def mantel(p):
    n = np.where(((np.floor(p[:, 0] / 7) + np.floor(p[:, 2] / 7) + np.floor(p[:, 1] / 7)) % 2) > .5, 'cuadro', 'lona'); return n, np.ones(len(p), F)


def jarra(x, y, z, g, e=1.):
    return SIN([rueda(v(x, y + 9 * e, z), 6.4 * e, 9 * e, 1.6, 'chicha', g, 1, giro(0, 90, 0)), rueda(v(x, y + 18.4 * e, z), 6.6 * e, 1.8 * e, .9, 'lona', g + 'e', 1, giro(0, 90, 0)), aro(v(x + 8 * e, y + 9 * e, z), 5 * e, 1.3 * e, 'olla', g + 'a', .5)])


def mesa(est):
    """Mesa larga con mantel. 0 servida, 1 golpeada, 2 partida. El origen, al medio y en el suelo."""
    m = Marco(-92, -6, 92, 92); P = []
    if est < 2:
        in_ = 0 if est == 0 else -4.5; R = giro(0, 0, in_); A = lambda x, y, z: v(0, 52, 0) + R @ v(x, y, z)
        P = [caja(A(0, 0, 0), (74, 3, 22), 1.2, 'tabla', 'ta', 1, R), caja(A(0, 1.4, 0), (52 if est == 0 else 40, 2.6, 23.4), 1, mantel, 'mn', 1, R), caja(A(0, -8, 23), (52 if est == 0 else 40, 10, 1.2), .8, mantel, 'mf', 1, R)]
        for s in (1, -1): P += [cono(A(s * 60, -2, 12), v(s * 66, -2, 18), 3.6, 3.2, 'tronco', f'p{s}', 1), cono(A(s * 60, -2, -12), v(s * 54, -2, -14), 3.4, 3., 'tronco', f'q{s}', 1)]
        if est: P += [cono(v(-58, 4, 24), v(-34, 1, 30), 3, 2.6, 'tronco', 'rota', 1)]
        P += jarra(-34, 56 + (1 if est else 0), 6, 'j1') if est == 0 else SIN([cono(v(-40, 59, 8), v(-22, 57.6, 12), 6., 6., 'chicha', 'jt', 1)])
        P += [q for q in empanadas(6, 55 if est == 0 else 54.5, 8, 4 if est == 0 else 2)] + botella(44, 55 if est == 0 else 51.5, 2, 1.1, 'verde') + (jarra(62, 55, 8, 'j2', .85) if est == 0 else [])
    else:
        for s in (1, -1): R = giro(0, 6, -s * 24); c = v(s * 40, 21, 0); P += [caja(c, (38, 3, 22), 1.2, 'tabla', f't{s}', 1, R), caja(c + R @ v(-s * 6, 1.6, 0), (20, 2.4, 23), .8, mantel, f'm{s}', 1, R)] + SIN([cono(c + R @ v(-s * 38, 0, -18 + j * 9), c + R @ v(-s * (44 + 5 * (j % 2)), 2, -17 + j * 9), 2.6, .4, 'tabla', f'as{s}{j}', .5) for j in range(5)])
        P += [cono(v(-74, 3, 22), v(-34, 3, 30), 3.4, 3, 'tronco', 'r1', 1), cono(v(26, 3, 26), v(60, 4, 20), 3.4, 3, 'tronco', 'r2', 1)] + SIN([elip(v(4, 4, 30), (7.2, 4.2, 5.4), 'masa', 'e1', 1), elip(v(17, 4, 27), (7, 4, 5.4), 'masa', 'e2', 1), cono(v(-20, 5, 31), v(-6, 5, 34), 5, 4.6, 'verde', 'bo', 1)])
    m.vol(SIN(P, lambda p: .12 * ruido(p, .5, 1))); return m.noche([(0, 130, 90, .75)], (.62, .5, .58))


def barra():
    """La barra: barriles acostados atrás, pipeños y jarras arriba, y el letrero."""
    m = Marco(-226, -6, 226, 280); P = [caja(v(0, 40, 16), (206, 41, 8), 1, tablas('tabla', 17), 'fr', 1), caja(v(0, 12, 25), (206, 5, 3), 1, 'tablaroja', 'pi', 1), caja(v(0, 83, 18), (214, 4, 18), 1.6, tablas('tabla', 70), 'cu', 1)]
    for x in range(-172, 173, 86): P.append(caja(v(x, 45, 24), (34, 24, 2), 1, 'tablaroja', f'pn{x}', 1))
    atras = [caja(v(0, 134, -34), (200, 134, 3), 1, tablas('quincha', 15), 'fo', 1)] + [caja(v(0, y, -26), (196, 2.6, 10), 1, 'tabla', f'r{y}', 1) for y in (150, 196)]
    for x in range(-150, 151, 60): atras += barril(x, 114, -14, 23, 15, acostado=True) + SIN([cono(v(x, 98, 2), v(x, 96, 9), 2, 1.6, 'bronce', f'll{x}', .5)])
    for i, x in enumerate(range(-180, 184, 20)): atras += botella(x, 153, -24, 1.05 + .1 * (i % 2), ('verde', 'tinto', 'chicha')[i % 3])
    for i, x in enumerate(range(-172, 176, 43)): atras += SIN([elip(v(x, 211, -24), (13, 14, 11), 'chicha' if i % 2 else 'verde', f'dj{x}', 2), cono(v(x, 222, -24), v(x, 232, -24), 4, 3, 'chicha' if i % 2 else 'verde', f'dj{x}', 2)])
    m.vol(SIN(atras)); 
    P += [q for i, x in enumerate((-176, -156, -40, -18, 120, 142)) for q in jarra(x, 87, 20, f'ja{x}')] + empanadas(-96, 87, 20, 6) + olla(66, 87, 16, 15, 11)
    for x in (178, 196): P += botella(x, 87, 18, 1., 'tinto')
    m.vol(SIN(P)); luces = [(-130, 176, 70, .75), (0, 176, 76, .8), (130, 176, 70, .75), (0, 60, 120, .28)]; m.noche(luces, (.46, .36, .46))
    def f(d, p, k):
        x0, y0 = p(-86, 274); x1, y1 = p(86, 236); d.rounded_rectangle((x0 - 2 * k, y0 - 2 * k, x1 + 2 * k, y1 + 2 * k), 6 * k, fill='#0d0a16'); d.rounded_rectangle((x0, y0, x1, y1), 5 * k, fill='#f0b43c'); d.rounded_rectangle((x0 + 3 * k, y0 + 3 * k, x1 - 3 * k, y1 - 3 * k), 4 * k, fill='#9c1c2c')
        d.text(p(0, 255), 'TERREMOTOS', font=BUNG(20 * k), fill='#fff0cf', anchor='mm', stroke_width=int(1.2 * k), stroke_fill='#3a0710')
    m.dibujo(f); return m.brillo([(x, 176) for x in (-130, 0, 130)], 40, a=.18)


def escenario():
    """El escenario de la banda. El borde izquierdo de la tarima va en x = 0; el piso, a 78."""
    m = Marco(-66, -6, 446, 262); P = [caja(v(190, 37, 14), (198, 38, 8), 1, tablas('tablaroja', 22, colores=['tablaroja', 'tablablanca', 'tablaazul', 'tablablanca']), 'fr', 1), caja(v(190, 77, 0), (204, 3.6, 30), 1.4, tablas('tabla', 30), 'ta', 1)]
    def tela(p): x = p[:, 0]; return 'cortina', (1 + .24 * np.sin(x * .42) + .1 * np.sin(x * .93)).astype(F)
    q = caja(v(190, 160, -34), (196, 84, 3), 1, tela, 'co', 1); d0 = q.d; q.d = lambda p: (d0(p) - 2.6 * np.sin(p[:, 0] * .42)) * .6; P.append(q)
    for s, x in ((-1, 4), (1, 376)): P += [cono(v(x, 78, 8), v(x, 240, 8), 7, 6.4, 'tronco', f'p{s}', 1)] + [caja(v(x - s * 0 + s * 42, 34 + j * 62, 6), (22, 30, 16), 2, lambda p: ('noche2', (1 + .2 * ruido(p, .3, 1)).astype(F)), f'pa{s}{j}', 1) for j in (0, 1)] + SIN([rueda(v(x + s * 42, 28 + j * 62, 22), 14, 2, 1, 'fierro', f'c{s}{j}', 1) for j in (0, 1)] + [rueda(v(x + s * 42, 28 + j * 62, 24), 5.4, 1.6, 1, 'olla', f'd{s}{j}', 1) for j in (0, 1)] + [rueda(v(x + s * 42, 52 + j * 62, 22), 6, 2, 1, 'fierro', f'e{s}{j}', 1) for j in (0, 1)])
    P += [caja(v(190, 238, 12), (200, 20, 5), 2, lambda p: (np.where((np.abs(p[:, 0] - 190) > 194) | (np.abs(p[:, 1] - 238) > 15), 'bronce', 'tablaroja'), None), 'le', 1)]
    for x in range(24, 380, 37): P += SIN([rueda(v(x, 84, 26), 5, 4, 1, 'fierro', f'f{x}', 1, giro(0, -40, 0))])
    m.vol(SIN(P)); luz = [(x, 96, 46, .55, (1.4, .95, .5)) for x in (60, 190, 320)] + [(190, 238, 130, .7)]; m.noche(luz, (.46, .36, .46))
    def f(d, p, k):
        x, y = p(190, 238)
        for dx, c in ((2.4, '#3a0710'), (0, '#fff0cf')): d.text((x + dx * k, y + dx * k), 'GRAN FONDA GRAN', font=BUNG(25 * k), fill=c, anchor='mm', stroke_width=int(1.2 * k), stroke_fill='#25060d')
        for a in range(24, 380, 37): q = p(a, 88); e = 3.4 * k; d.ellipse((q[0] - e, q[1] - e * .7, q[0] + e, q[1] + e * .7), fill='#fff3c8')
    m.dibujo(f); L = [(x, 256) for x in range(4, 380, 24)]; ampolletas(m, L, 2.5); return m.brillo([(x, y - 3) for x, y in L] + [(x, 90) for x in range(24, 380, 37)], 13, a=.45)


def puerta():
    """La entrada: el hueco grande que da al parque, con su cortina de cintas."""
    m = Marco(-134, -6, 134, 292); m.dibujo(lambda d, p, k: ventana(d, p, k, -92, 0, 92, 232)); P = [cono(v(s * 104, -4, 10), v(s * 104, 262, 10), 11, 9.6, 'tronco', f'p{s}', 1) for s in (1, -1)] + [cono(v(-128, 250, 12), v(128, 250, 12), 10, 10, 'tronco', 'di', 1)]
    m.vol(SIN(P, lambda p: .22 * ruido(p, .45, 1)))
    def f(d, p, k):
        for i, x in enumerate(np.linspace(-90, 90, 21)):
            l = 150 if abs(x) > 60 else 40 + abs(x) * .7; P_ = [p(x + 2.4 * np.sin(t * 6 + i), 240 - l * t) for t in np.linspace(0, 1, 14)]; c = ['#cf2f3f', '#f3e6d2', '#3a5cb4'][i % 3]; d.line(P_, fill='#0d0a16', width=int(8.6 * k)); d.line(P_, fill=c, width=int(6.4 * k))
    m.dibujo(f); r = np.random.RandomState(6); m.hojas([(x + r.normal(0, 4), 268 + r.normal(0, 4), 16) for x in range(-112, 116, 17)], 16, 71, .4); return m.noche([(-104, 262, 80, .7), (104, 262, 80, .7), (0, 60, 90, .3, (.8, .7, 1.2))], (.56, .46, .62))


def cartel():
    """El letrero de la pista, colgado de la viga con cadenas."""
    m = Marco(-150, -6, 150, 108); P = [caja(v(0, 32, 0), (140, 28, 5), 3, lambda p: (np.where((np.abs(p[:, 0]) > 134) | (np.abs(p[:, 1] - 32) > 22), 'bronce', 'tablaazul'), None), 'c', 1)] + [cono(v(s * 104, 60, 0), v(s * 104, 104, 0), 1.7, 1.7, 'fierro', f'k{s}', 1) for s in (1, -1)]
    m.vol(SIN(P)); m.noche([(0, 60, 130, .7)], (.52, .42, .52))
    def f(d, p, k):
        x, y = p(0, 32)
        for dx, c in ((2.4, '#0b1238'), (0, '#fff0cf')): d.text((x + dx * k, y + dx * k), 'SE BAILA CUECA', font=BUNG(23 * k), fill=c, anchor='mm', stroke_width=int(1.2 * k), stroke_fill='#0b1238')
    m.dibujo(f); L = [(x, y) for y in (58, 13) for x in range(-126, 127, 28)]; ampolletas(m, L[:10], 2.4); ampolletas(m, L[10:], 2.4); return m.brillo([(x, y - 3) for x, y in L], 12, a=.4)


def farol(c):
    """Farol de papel con sus aros, encendido por dentro. Cuelga: el origen es el punto de arriba."""
    m = Marco(-52, -96, 52, 4, 1.5); C = [('#ffcf61', '#fff0b8', '#c9831f'), ('#e8404a', '#ffb08a', '#8c1226'), ('#f4ead6', '#ffffff', '#b59b86'), ('#5fae5a', '#d8f2a0', '#256238')][c]
    a = np.asarray(m.im, F).copy(); H, W = a.shape[:2]; X = m.r[0] + (np.arange(W) + .5) / m.e; Y = m.r[3] - (np.arange(H) + .5) / m.e; q = np.clip(1 - np.hypot(X[None], Y[:, None] + 46) / 50, 0, 1) ** 2 * .5; a[..., :3] = G(C[0]); a[..., 3] = q * 255; m.im = Image.fromarray(a.clip(0, 255).astype(np.uint8), 'RGBA')
    def f(d, p, k):
        d.line([p(0, 4), p(0, -26)], fill='#0d0a16', width=int(1.6 * k)); E = lambda r, h, col, dx=0, dy=0: d.ellipse((*p(dx - r, -46 + dy + h), *p(dx + r, -46 + dy - h)), fill=col)
        E(18.8, 21.8, '#0d0a16'); E(17, 20, C[2]); E(15, 18.6, C[0], -1, 1); E(9, 14, C[1], -2, 1)
        for h in (-13, -6.5, 0, 6.5, 13): w = 17 * np.sqrt(1 - (h / 20) ** 2); d.arc((*p(-w, -46 + h + 3.4), *p(w, -46 + h - 3.4)), 0, 180, fill=C[2], width=max(1, int(1.1 * k)))
        for y in (-26, -66): d.rounded_rectangle((*p(-7, y + 2.6), *p(7, y - 2.6)), 1.4 * k, fill='#2a1620', outline='#0d0a16', width=int(k))
        for x in (-3, 0, 3): d.line([p(x, -68), p(x * 1.5, -82)], fill=C[0], width=int(1.4 * k))
    return m.dibujo(f)


def fardo():
    """Dos fardos de pasto para sentarse."""
    m = Marco(-62, -4, 62, 70); r = lambda p: .7 * ruido(p * v(.25, 1, 1), .9, 1)
    def paja(p): return 'paja2', np.where(np.abs(np.abs((p[:, 0] + 4) % 58 - 29) - 14) < 1.1, .45, 1 + .2 * ruido(p * v(.3, 1, 1), 1.2, 2)).astype(F)
    P = [caja(v(0, 17, 0), (54, 17, 20), 4, paja, 'f1', 1), caja(v(8, 48, -2), (40, 14, 18), 4, paja, 'f2', 1, giro(12, 0, 3))]
    for q in P: q.rel = r
    m.vol(P); return m.noche([(0, 120, 90, .7)], (.6, .48, .56))


PIEZAS = {'muro': muro, 'suelo': duela, 'barra': barra, 'escenario': escenario, 'puerta': puerta, 'cartel': cartel, 'fardo': fardo, **{f'mesa{i}': (lambda i=i: mesa(i)) for i in range(3)}, **{f'farol{i}': (lambda i=i: farol(i)) for i in range(4)}}
if __name__ == '__main__':
    for n in sys.argv[1:-1] or PIEZAS: q = PIEZAS[n](); im = q.im if isinstance(q, Marco) else q; im.save(os.path.join(sys.argv[-1], n + '.png')); print(n, im.size)
