#!/usr/bin/env python3
"""Los nueve andenes del viaje, cada uno con lo suyo y con lo que dejó tirado el 17 de septiembre. `python3 andenes.py <estación>… <carpeta>`.
Una franja de 990 que se repite: x = 0…960 es lo que se ve con el tren detenido. y hacia ARRIBA: 0 es el borde del andén (y = 382 en pantalla),
79 donde el piso toca la pared y 282 el cielo raso. Lo que se ve son tres puertas (x = 150, 480 y 810, de 146) y las ventanas entre ellas,
con centro en 315, 645 y 975, desde los 116 hacia arriba. Lo que cada estación tiene de propio va ahí."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../ramadas'))
from taller import *
from fondo import onda, tramos, mezcla, G
from piezas import volantin, COLV
from salon import bandera
from figuras import cara, humano, Traje, _tramo, agranda
A, ALTO, E = 990, 282, 1.25; W, H = int(A * E), int(ALTO * E); PISO = 79
X = (np.arange(W) + .5) / E; U = ALTO - (np.arange(H)[:, None] + .5) / E; XX = X[None] * np.ones((H, 1)); UU = U * np.ones((1, W))
FUENTE = lambda t: ImageFont.truetype(RAIZ + '/assets/bungee.ttf', max(6, int(t))); TIN = '#0c0913'
S, C, TAU = (lambda a: float(np.sin(a))), (lambda a: float(np.cos(a))), 2 * np.pi

rampa('marmol', ['#6b6478', '#9c94a0', '#cbc3c4', '#ece5dc', '#ffffff'], .35, 24); rampa('oro', ['#4a2c08', '#85530f', '#c4871d', '#efba3c', '#ffec9a'], .9, 16)
rampa('cemento', ['#24222f', '#3c3a4a', '#5b5868', '#7f7b88', '#aaa5ab']); rampa('acero', ['#23253a', '#454a66', '#767d9a', '#adb4c9', '#f0f3fa'], .7, 18)
rampa('azulm', ['#0b1c4a', '#173a86', '#2a63bd', '#5a96e0', '#a9d2ff'], .2); rampa('amarillo2', ['#5a3a04', '#9c6a08', '#dca514', '#ffcf2e', '#fff08a'], .4, 18)
rampa('m_ocre', ['#3b1a10', '#7a3a1a', '#b96a28', '#e3a043', '#ffd98a']); rampa('m_rojo', ['#2e0a12', '#661420', '#a52a2a', '#d65a3a', '#f79a68']); rampa('m_azul', ['#0c1430', '#1a2f5e', '#335a8e', '#5f8fb8', '#a9cfdf'])
rampa('m_hueso', ['#4a3428', '#80614a', '#b8957a', '#e0c4a2', '#fff0d2']); rampa('bronces', ['#0d1a1a', '#1d3936', '#37615a', '#64938a', '#a6cfc0'], .5, 18); rampa('lona2', ['#6a5636', '#96805a', '#c2ab80', '#e4d2a8', '#fff3d0'])
rampa('cuero', ['#1d0f10', '#3e2020', '#6b3a30', '#9a5c44', '#c98b66'], .2); rampa('hojav', ['#0c2a20', '#18503a', '#2f7f4c', '#62ab57', '#b4d86c']); rampa('agua', ['#17406a', '#2a6f9c', '#56a8c8', '#a4dcea', '#ffffff'], .8, 12)
rampa('rojop', ['#3f0710', '#7a0f1c', '#b5202b', '#dc4538', '#ff8d6c']); rampa('verdep', ['#0b2b2c', '#174c49', '#2b746b', '#54a08d', '#93cdb0'], .3, 20); rampa('plast', ['#4a0f1c', '#8c1c30', '#d13a48', '#f2706a', '#ffc0ac'], .5, 16)


# ---------- paredes y pisos ----------
def azulejos(cols, w, h, semilla=1, corrido=.5, junta='#20182c', brillo=.12, u0=PISO):
    """Cerámica: cada pieza con su tono, un filo de luz arriba y la junta oscura. Calza al dar la vuelta si `w` divide a 990."""
    fila = np.floor((UU - u0) / h); x = XX / w + corrido * (fila % 2); c = np.floor(x) % round(A / w); fx, fy = x - np.floor(x), (UU - u0) / h - fila
    az = np.sin(c * 127.1 + fila * 311.7 + semilla * 7.7) * 43758.5453; az -= np.floor(az); t = 1.2 + az * 1.5 + .35 * onda(H, W, 6, 3, semilla, 4) * 2
    rgb = mezcla(cols, t); b = np.clip(1.1 - np.minimum(1 - fy, 1) * h / 2.2, 0, 1) * brillo + np.clip(1 - fx * w / 2, 0, 1) * brillo * .5; rgb = rgb + (255 - rgb) * b[..., None]
    j = (np.minimum(fx, 1 - fx) * w < .62) | (np.minimum(fy, 1 - fy) * h < .62); rgb[j] = G(junta); return rgb


def liso(cols, semilla, fx=8, fy=4, t0=1.6, amp=2.2, dur=.05):
    return mezcla(cols, t0 + amp * nd.gaussian_filter(tramos(onda(H, W, fx, fy, semilla, 6), (-.22, -.06, .1, .26), dur) / 4 - .5, .6))


def piso(cols, semilla=3, franja='#ffd866', huella=1):
    """Baldosa grande en fuga, la franja amarilla con sus botones y el canto claro."""
    k = np.clip((PISO - UU) / PISO, 0, 1); f = 1 / (1.9 - .95 * k); x = (XX - 495) / (.55 + .45 * k); g = onda(H, W, 60, 30, semilla, 3) * .8 + onda(H, W, 9, 6, semilla + 1, 4)
    rgb = mezcla(cols, 1.5 + .9 * tramos(g, (-.2, .05, .28), .06) / 1.5 + .7 * k); z = np.cumsum(np.ones(H)[:, None] * f, 0)
    jx = np.abs((XX + (k - .5) * 0) % 82.5 - 41.25) < .5; jy = np.abs(((UU / 1.) ** 1.15) % 21 - 10) < .5; rgb[jx | jy] *= .68
    s = (UU > 20) & (UU < 32); b = ((XX % 11) - 5.5) ** 2 + ((UU - 26) * 1.5) ** 2; fr = np.ones((H, W, 1)) * G(franja) * .78; fr[b < 13] = G(franja); fr[(b > 13) & (b < 20) & (UU < 26)] = G('#8b5427'); rgb[s] = fr[s]
    rgb[(UU > 31.2) & (UU < 32)] = G('#fff0a0'); c = UU < 9; rgb[c] = (G('#e9e2cf') * (.8 + .2 * (UU / 9))[..., None])[c]; rgb[(UU > 8.2) & (UU < 9.4)] = G('#5a4a5a'); return rgb


def base(pared, suelo, techo='#241f33', luz='#fff3cf', zocalo=None):
    m = Marco(0, 0, A, ALTO, E); rgb = np.where((UU > PISO)[..., None], pared, suelo); s = np.clip((UU - PISO) / 15, 0, 1); rgb = np.where((UU > PISO)[..., None], rgb * (.62 + .38 * s)[..., None], rgb * (.6 + .4 * np.clip((PISO - UU) / 11, 0, 1))[..., None])
    if zocalo is not None: z = (UU > PISO) & (UU < PISO + 12); rgb[z] = (G(zocalo) * (.7 + .3 * (UU - PISO) / 12)[..., None])[z]; rgb[(UU > PISO + 11) & (UU < PISO + 12.4)] = G(TIN)
    t = UU > 262; rgb[t] = (G(techo) * (.8 + .5 * ((UU - 262) / 20))[..., None])[t]; rgb[(UU > 261) & (UU < 263)] = G(TIN)
    if luz:                                                             # tubos encendidos, uno sobre cada vano
        q = (UU > 265) & (UU < 270) & (np.abs(XX % 165 - 82.5) < 56); rgb[q] = G(luz)
    m.im = Image.fromarray(np.concatenate([rgb, np.full((H, W, 1), 255.)], 2).clip(0, 255).astype(np.uint8), 'RGBA'); return m


def vuelta(P):
    """Lo que se pasa de un borde se repite en el otro."""
    return P


# ---------- cosas sueltas ----------
def letra(d, p, k, x, y, s, t, col='#fff6e2', borde=TIN, g=.9, giro_=0):
    f = FUENTE(t * k)
    if giro_:
        w = int(f.getlength(s) + 8 * k); h = int(t * 1.6 * k); g_ = Image.new('RGBA', (w, h)); ImageDraw.Draw(g_).text((w / 2, h / 2), s, font=f, fill=col, anchor='mm', stroke_width=int(g * k), stroke_fill=borde); g_ = g_.rotate(giro_, expand=True, resample=Image.BICUBIC); X_, Y_ = p(x, y); d._image.alpha_composite(g_, (int(X_ - g_.width / 2), int(Y_ - g_.height / 2)))
    else: d.text(p(x, y), s, font=f, fill=col, anchor='mm', stroke_width=int(g * k), stroke_fill=borde)


def guirnalda(d, p, k, x0, y0, x1, y1, cae, n=11, cols=('#cf2446', '#fff3da', '#2a4fb0'), t=8.5):
    y = lambda q: y0 + (y1 - y0) * q - cae * 4 * q * (1 - q); d.line([p(x0 + (x1 - x0) * q, y(q)) for q in np.linspace(0, 1, 25)], fill=TIN, width=max(1, int(1.3 * k)))
    for i in range(n):
        q = (i + .5) / n; x, Y = x0 + (x1 - x0) * q, y(q); c = cols[i % len(cols)]; d.polygon([p(x - t, Y + .8), p(x + t, Y + .8), p(x, Y - t * 2.15)], fill=TIN); d.polygon([p(x - t + 1.6, Y - .5), p(x + t - 1.6, Y - .5), p(x, Y - t * 1.82)], fill=c); d.polygon([p(x + 1, Y - .5), p(x + t - 1.6, Y - .5), p(x, Y - t * 1.82)], fill='#%02x%02x%02x' % tuple(int(v_ * .72) for v_ in G(c)))


def papeles(d, p, k, semilla, n=16, xs=None, cols=('#e6dcc8', '#d8c6c0', '#b84a50', '#4a62a8', '#e6dcc8')):
    r = np.random.RandomState(semilla)
    for i in range(n):
        x = r.uniform(*(xs or (0, A))); y = r.uniform(36, 76); e = .7 + .6 * (76 - y) / 40; a = r.uniform(0, 6.28); w, h = r.uniform(4, 8) * e, r.uniform(2, 3.4) * e; ca, sa = C(a), S(a) * .45
        q = [p(x + u * ca - z * sa, y + u * sa + z * abs(ca) + z * .4) for u, z in ((-w, -h), (w, -h), (w, h), (-w, h))]; d.polygon([(a_ + 1.2 * k, b_ + 1.2 * k) for a_, b_ in q], fill=(20, 12, 28, 120)); d.polygon(q, fill=cols[i % len(cols)], outline=TIN)


def manos(d, p, k, L, col=(112, 30, 40, 235)):
    """Manos marcadas en la pared, que resbalan: alguien se afirmó ahí."""
    for x, y, t, baja in L:
        d.ellipse((*p(x - 4.7 * t, y + 4.2 * t), *p(x + 4.7 * t, y - 4.6 * t)), fill=col)
        for i, (u, z, l) in enumerate(((-3.4, 3, 5.4), (-1.3, 4, 7), (1., 4, 6.8), (3.1, 3, 5.2), (4.6, -1, 4.2))): d.line([p(x + u * t, y + z * t * .4), p(x + (u * 1.35 + (1.6 if i == 4 else 0)) * t, y + (z + l * (.45 if i == 4 else 1)) * t)], fill=col, width=int(2.3 * t * k))
        for u in (-2.6, -.6, 1.6): d.line([p(x + u * t, y - 2 * t), p(x + u * t * .9, y - (4 + baja) * t)], fill=col[:3] + (150,), width=int(1.3 * t * k))


def bolsa(x, y, z, mat='camisa', g=None, t=1.):
    g = g or f'bo{x}'; return SIN([elip(v(x, y + 8 * t, z), (8.6 * t, 8.4 * t, 6.4 * t), mat, g, 2), cono(v(x, y + 15 * t, z), v(x + 2 * t, y + 22 * t, z), 3 * t, 1.6 * t, mat, g, 2.5), elip(v(x + 3 * t, y + 23 * t, z), (3.6 * t, 2.4 * t, 2.4 * t), mat, g, 1.5)])


def maleta(x, y, z, mat='cuero', w=17, h=12, a=0, g=None):
    g = g or f'ma{x}{y}'; R = giro(8, 0, a); c = v(x, y + h, z); q = lambda *b: c + R @ v(*b)
    return SIN([caja(c, (w, h, 6), 2.4, mat, g, 1, R), caja(q(-w * .5, 0, .4), (1.5, h + .7, 6.4), .6, 'oro', g + 'a', .3, R), caja(q(w * .5, 0, .4), (1.5, h + .7, 6.4), .6, 'oro', g + 'b', .3, R), aro(q(0, h + 1.6, 0), 4.2, 1.2, 'negro', g + 'c', .4, R)])


def mochila(x, y, z, mat, g=None):
    g = g or f'mo{x}{y}'; return SIN([elip(v(x, y + 10, z), (9, 11, 6), mat, g, 3), elip(v(x, y + 6, z + 4.6), (6.4, 5.4, 3.4), mat, g + 'b', 1), caja(v(x, y + 11.4, z + 7), (5.4, .7, .8), .4, 'oro', g + 'c', .2), aro(v(x, y + 21, z), 3, 1, 'negro', g + 'd', .4)])


def columna(x, r=15, mat='cemento', y1=264, cap='acero', z=-14):
    return [rueda(v(x, (PISO + y1) / 2 - 6, z), r, (y1 - PISO) / 2 + 8, 1.4, mat, f'co{x}', 1, giro(0, 90, 0)), rueda(v(x, PISO + 1, z), r + 3, 6, 1.4, cap, f'cb{x}', 1, giro(0, 90, 0)), rueda(v(x, y1 - 4, z), r + 3, 5, 1.4, cap, f'cc{x}', 1, giro(0, 90, 0))]


def banca(x, y=58, w=42, mat='plast', cae=0):
    R = giro(0, 0, cae); c = v(x, y + 17, -4); P = [caja(c + R @ v(0, 0, 0), (w, 2.4, 9), 1.6, mat, f'bn{x}', 1, R), caja(c + R @ v(0, 14, -8), (w, 8, 2), 1.6, mat, f'bn{x}', 2, R)]
    return SIN(P + [cono(c + R @ v(s * w * .75, -2, 0), c + R @ v(s * w * .8, -17, 4), 2, 1.7, 'acero', f'bp{x}{s}', .5) for s in (1, -1)])


def valla(x, y, w=44, cae=0.):
    """Valla de fierro de las que ponen en los desfiles."""
    R = giro(0, 0, cae); c = v(x, y, 0); q = lambda u, h, z=0: c + R @ v(u, h, z); P = [cono(q(-w, 6), q(-w, 42), 1.8, 1.8, 'acero', f'va{x}', .6), cono(q(w, 6), q(w, 42), 1.8, 1.8, 'acero', f'va{x}', .6), cono(q(-w, 42), q(w, 42), 1.8, 1.8, 'acero', f'va{x}', .6), cono(q(-w, 9), q(w, 9), 1.5, 1.5, 'acero', f'va{x}', .6)]
    P += [cono(q(-w + 2 * w * i / 9, 9), q(-w + 2 * w * i / 9, 42), 1., 1., 'acero', f'va{x}', .4) for i in range(1, 9)]; return SIN(P + [cono(q(s * w * .7, 7, -7), q(s * w * .7, 1, 8), 1.7, 1.7, 'acero', f'vp{x}{s}', .5) for s in (1, -1)])


def vol_en(m, P, sombra=()):
    """Pinta volúmenes con su sombra echada en el piso."""
    m.dibujo(lambda d, p, k: [d.ellipse((*p(x - w, y + w * .13 + 2), *p(x + w, y - w * .13 - 2)), fill=(16, 9, 24, 130)) for x, y, w in sombra]); return m.vol(P)


# ---------- LÍNEA 1 ----------
def baquedano():
    """La plaza se metió abajo: la escalera ancha, la luz del atardecer, la reja a medio bajar y las vallas."""
    m = base(azulejos(['#0f3436', '#1b5451', '#2c776c', '#4b9a86', '#7cc0a4'], 33, 15, 1), piso(['#3a3a48', '#5b5a68', '#86838c', '#b0aaa8', '#cfc8c0']), '#1d2430', zocalo='#143133')
    def boca(d, p, k):                                                   # el hueco: cielo, la estatua de la plaza y las palmeras
        d.rectangle((*p(392, 262), *p(568, PISO)), fill='#0b0a14')
        for i in range(60): t = i / 59; c = mezcla(['#3a1c62', '#8d2f70', '#e0604f', '#ffb45c', '#ffe39a'], np.array([[t * 4]]))[0, 0]; d.rectangle((*p(400, 260 - i * 1.6), *p(560, 258 - i * 1.6)), fill=tuple(int(q) for q in c))
        o = '#22122e'; Y = 178
        d.polygon([p(464, Y - 14), p(470, Y + 16), p(496, Y + 16), p(502, Y - 14)], fill=o); d.ellipse((*p(465, Y + 38), *p(499, Y + 24)), fill=o)
        for a, b, w in (((470, Y + 28), (467, Y + 15), 3.4), ((476, Y + 27), (478, Y + 15), 3.2), ((491, Y + 27), (490, Y + 15), 3.4), ((495, Y + 29), (503, Y + 21), 3), ((494, Y + 33), (505, Y + 45), 6), ((503, Y + 45), (512, Y + 41), 5), ((466, Y + 33), (460, Y + 22), 2.6), ((481, Y + 36), (482, Y + 52), 6.4), ((482, Y + 48), (494, Y + 45), 2.6), ((480, Y + 38), (485, Y + 27), 3)): d.line([p(*a), p(*b)], fill=o, width=int(w * k))
        d.ellipse((*p(478, Y + 62), *p(487, Y + 53)), fill=o)
        for x, h in ((414, 58), (548, 44)):
            d.line([p(x, Y - 12), p(x + 3, Y + h)], fill=o, width=int(3 * k))
            for a in np.linspace(-.3, np.pi + .3, 9): d.line([p(x + 3, Y + h), p(x + 3 + 10 * C(a), Y + h + 7 * S(a) + 2), p(x + 3 + 18 * C(a), Y + h + 5 * S(a) - 5)], fill=o, width=int(2.2 * k), joint='curve')
    m.dibujo(boca); P = []
    for i in range(13): y = PISO + 3 + i * 7.6; P.append(caja(v(480, y, -6 - i * 9), (86 - i * .5, 4.2, 8), .7, lambda p, y=y: (np.where(p[:, 1] > y + 2.6, 'amarillo2', 'cemento'), None), f'es{i}', .4))
    P += [caja(v(480 + s * 90, 170, -10), (9, 96, 14), 1.4, 'cemento', f'mu{s}', 1) for s in (1, -1)] + [caja(v(480, 256, 2), (100, 9, 16), 1.4, 'acero', 'dn', 1)]
    P += [cono(v(480 + s * 70, 108, 6), v(480 + s * 66, 214, -60), 2.4, 2., 'oro', f'pa{s}', .5) for s in (1, -1)]
    # la reja, forzada: quedó a medio bajar y con un hoyo
    P += [cono(v(398 + i * 11, 248, 4), v(398 + i * 11 + (5 if i > 9 else 0), 228 + (i % 3) * 2 + 8 * (i in (10, 11)), 4), 1.4, 1.4, 'acero', 're', .5) for i in range(16)] + [cono(v(394, y, 4), v(566, y - 1, 4), 1.4, 1.4, 'acero', 're', .5) for y in (243, 235)]
    vol_en(m, SIN(P)); vol_en(m, valla(120, 50, 44, 5) + valla(196, 42, 40, -64) + columna(232) + columna(730) + columna(892) + banca(330, 60) + bolsa(286, 50, 4, 'rojop') + valla(662, 52, 40), [(120, 50, 50), (330, 58, 46), (662, 52, 44), (810, 60, 40)])
    q = [caja(v(810, 142, -4), (36, 66, 14), 3, 'rojop', 'vm', 1), caja(v(803, 154, 9), (24, 44, 2.4), 1.4, 'tinta', 'vv', .4), caja(v(839, 150, 10), (5, 14, 2), 1, 'acero', 'vb', .4), caja(v(806, 88, 10), (22, 6, 2.6), 1, 'tinta', 'vc', .4)]
    for i in range(4):
        for j in range(4):
            if (i + j * 3) % 5: q.append(rueda(v(788 + j * 10, 182 - i * 19, 11), 3.1, 6, 1, ('plast', 'amarillo2', 'azulm', 'verdep')[(i + j) % 4], f'l{i}{j}', .5, giro(0, 90, 0)))
    m.vol(SIN(q + [rueda(v(770 + 13 * i, 50 + (i * 7) % 12, 8), 3.4, 6, 1, ('plast', 'amarillo2', 'azulm')[i % 3], f'lt{i}', .5, giro(70 + i * 30, 0, 0)) for i in range(6)]))
    def f(d, p, k):
        d.line([p(790, 196), p(806, 160), p(799, 150), p(822, 118)], fill=(230, 240, 255, 190), width=int(1.2 * k)); d.line([p(806, 160), p(824, 172)], fill=(230, 240, 255, 170), width=int(1 * k))
        d.rounded_rectangle((*p(268, 226), *p(362, 190)), 3 * k, fill=TIN); d.rounded_rectangle((*p(270, 224), *p(360, 192)), 2 * k, fill='#0f6a4a'); letra(d, p, k, 315, 214, 'SALIDA', 13); letra(d, p, k, 315, 200, 'PLAZA  »', 10, '#d9ffd0')
        guirnalda(d, p, k, 566, 232, 726, 196, 22, 10); guirnalda(d, p, k, 78, 238, 224, 170, 6, 9); volantin(d, p, k, 688, 168, 19, 0, .5, 6); volantin(d, p, k, 28, 190, 17, 2, -.4, 6)
        manos(d, p, k, ((604, 166, 1.7, 9), (626, 152, 1.6, 6), (90, 128, 1.6, 6), (208, 200, 1.5, 5))); papeles(d, p, k, 3, 20)
    m.dibujo(f); return m.noche([(480, 236, 74, .95, (1.35, .78, .42)), (480, 80, 90, .45, (1.3, .7, .36)), (810, 150, 46, .5, (1.1, .8, .7)), (150, 262, 90, .5, (.8, 1., .95)), (315, 262, 90, .55, (.8, 1., .95)), (645, 262, 90, .5, (.8, 1., .95)), (960, 262, 80, .5, (.8, 1., .95))], (.50, .50, .62))


def ucatolica():
    """Azul y blanco, y una librería de andén que se vino abajo: hay apuntes hasta en la vía."""
    p0 = azulejos(['#8f9ab8', '#b7c1d6', '#d8dfea', '#eef2f6', '#ffffff'], 22.5, 22.5, 2, 0, '#5c6584'); az = azulejos(['#0c1f54', '#173a86', '#2456ae', '#3f7bd0', '#79a9ea'], 22.5, 22.5, 3, 0, '#0c1230')
    fr = ((UU > 191.5) & (UU < 236.5)) | ((UU > PISO) & (UU < PISO + 22.5)); m = base(np.where(fr[..., None], az, p0), piso(['#39405c', '#56607e', '#7f89a4', '#a9b1c4', '#cdd3de']), '#1a2140')
    LOMO = ['rojop', 'azulm', 'verdep', 'amarillo2', 'lona2', 'plast', 'cuero', 'marmol']; r = np.random.RandomState(5); P = [caja(v(480, 158, -10), (84, 82, 3), 1, 'tabla', 'fo', 1)] + [caja(v(480 + s * 84, 158, 0), (4, 84, 13), 1, 'tabla', f'la{s}', 1) for s in (1, -1)]
    for j, y in enumerate((84, 118, 152, 186)):
        cae = -9 if j == 2 else 0; R = giro(0, 0, cae); P.append(caja(v(480, y - (4 if cae else 0), 0), (82, 2.6, 12), .8, 'tabla', f'es{j}', 1, R)); x = 404.
        while x < 554:
            w = r.uniform(2.4, 4.6); h = r.uniform(10, 14.4); x += w
            if r.uniform() < (.45 if j == 2 else .82): q = v(x, y + (x - 480) * float(np.tan(np.radians(cae))) * 1 + 2.4 + h - (4 if cae else 0), 2); P.append(caja(q, (w - .3, h, 7.5), .6, LOMO[r.randint(8)], f'l{j}{int(x)}', .3, giro(0, 0, r.choice([0, 0, 0, -7, 9]))))
            x += w
    P += [caja(v(480, 246, 6), (92, 10, 16), 2, tablas('tablaazul', 20), 'to', 1)]
    vol_en(m, SIN(P), [(480, 78, 100)]); Q = []
    for i in range(34):                                                    # el cerro de libros
        x = 480 + r.normal(0, 34); y = 48 + max(0, 24 - abs(x - 480) * .5) * r.uniform(0, 1); Q.append(caja(v(x, y, 10 + r.uniform(-8, 12)), (r.uniform(7, 11), 2.2, r.uniform(5, 8)), .7, LOMO[r.randint(8)], f'q{i}', .3, giro(r.uniform(-50, 50), 12, r.uniform(-16, 16))))
    vol_en(m, SIN(Q), [(480, 48, 58)]); vol_en(m, columna(232, 12, 'azulm') + columna(400, 12, 'azulm') + columna(560, 12, 'azulm') + columna(730, 12, 'azulm') + columna(892, 12, 'azulm') + mochila(176, 48, 4, 'verdep') + mochila(118, 54, 0, 'rojop') + mochila(142, 44, 12, 'amarillo2') + banca(322, 60, 42, 'azulm') + mochila(300, 78, 0, 'plast') + banca(648, 60, 42, 'azulm') + mochila(846, 46, 6, 'azulm'), [(145, 48, 48), (322, 58, 46), (648, 58, 46), (846, 46, 14)])
    def f(d, p, k):
        letra(d, p, k, 480, 246, 'LIBRERÍA', 15); d.rectangle((*p(98, 184), *p(202, 112)), fill=TIN); d.rectangle((*p(101, 181), *p(199, 115)), fill='#1f4a3c'); d.rectangle((*p(101, 181), *p(199, 177)), fill='#a9713a')
        for i, (s, t) in enumerate((('PRUEBA DE', 9.5), ('ANATOMÍA', 13), ('SUSPENDIDA', 9.5), ('POR ANATOMÍA', 8))): letra(d, p, k, 150, 166 - i * 13.6, s, t, ('#eaf5e6', '#ffe28a', '#eaf5e6', '#cfe6d6')[i], '#1f4a3c', .3)
        d.polygon([p(764, 238), p(858, 232), p(860, 178), p(812, 170), p(766, 184)], fill=TIN); d.polygon([p(767, 235), p(855, 229), p(857, 181), p(812, 173), p(769, 187)], fill='#f2ecdc'); letra(d, p, k, 811, 216, 'FONDA', 14, '#b5202b', '#f2ecdc', .3, 3); letra(d, p, k, 812, 199, 'MECHONA', 13, '#1b3a86', '#f2ecdc', .3, 3); letra(d, p, k, 812, 185, 'HOY 18:00', 8, '#33293c', '#f2ecdc', .2, 3)
        guirnalda(d, p, k, 238, 238, 392, 236, 15, 10, ('#ffffff', '#2456ae', '#cf2446')); guirnalda(d, p, k, 568, 236, 722, 206, 12, 10, ('#ffffff', '#2456ae', '#cf2446')); volantin(d, p, k, 20, 196, 18, 3, .3, 7); volantin(d, p, k, 690, 170, 16, 1, -.6, 6)
        manos(d, p, k, ((600, 160, 1.7, 9), (358, 172, 1.6, 7), (208, 210, 1.5, 6))); papeles(d, p, k, 7, 46, cols=('#f2ecdc', '#ffffff', '#e6dcc8', '#dfe6f4', '#f2ecdc')); r_ = np.random.RandomState(9)
        for i in range(11): x, y = r_.uniform(80, 900), r_.uniform(112, 224); a = r_.uniform(0, 6); w = 6.5; q = [p(x + u * C(a) - z * S(a), y + u * S(a) * .6 + z * C(a)) for u, z in ((-w, -4), (w, -3), (w * .9, 4), (-w * .9, 5))]; d.polygon(q, fill='#fbf7ec', outline=TIN)      # hojas en el aire
    m.dibujo(f); return m.noche([(x, 262, 88, .62, (.95, 1., 1.15)) for x in (0, 165, 330, 660, 825, 990)] + [(480, 230, 74, .7, (1.2, .9, .55))], (.50, .52, .68))


def slucia():
    """El cerro bajó al andén: azulejos azules con el Santa Lucía pintado, helechos por todos lados y una pileta que nadie cerró."""
    im = Image.new('RGB', (W * 2, H * 2), '#e9f0f4'); d = ImageDraw.Draw(im); p = lambda x, y: (x * E * 2, (ALTO - y) * E * 2); B = ['#0f2c74', '#1f4fa6', '#4d83cc', '#93b8e4', '#cfe0f2']; r = np.random.RandomState(4)
    for o in (-A, 0, A):
        d.polygon([p(o + x, y) for x, y in ((0, 150), (90, 178), (150, 162), (240, 206), (330, 176), (420, 214), (520, 186), (610, 218), (700, 180), (800, 208), (900, 170), (990, 150), (990, 79), (0, 79))], fill=B[4])      # la cordillera
        d.polygon([p(o + x, y) for x, y in ((40, 79), (90, 112), (170, 128), (240, 150), (300, 160), (360, 184), (430, 190), (500, 206), (560, 198), (610, 176), (690, 162), (760, 134), (850, 118), (930, 98), (960, 79))], fill=B[2])   # el cerro
        d.polygon([p(o + x, y) for x, y in ((120, 79), (200, 110), (320, 122), (410, 150), (520, 156), (600, 140), (700, 116), (820, 100), (900, 79))], fill=B[1])
        for x, y, w, h in ((455, 198, 26, 34), (500, 204, 20, 44), (536, 198, 24, 28), (300, 156, 22, 26), (664, 160, 22, 24)):       # torres y almenas
            d.rectangle((*p(o + x - w / 2, y + h), *p(o + x + w / 2, y - 8)), fill=B[3], outline=B[0], width=3)
            for i in range(4): d.rectangle((*p(o + x - w / 2 + i * w / 3.5, y + h + 5), *p(o + x - w / 2 + i * w / 3.5 + w / 7, y + h)), fill=B[0])
            d.rectangle((*p(o + x - 3, y + h - 8), *p(o + x + 3, y + h - 18)), fill=B[0])
        for x0, y0, x1, y1 in ((210, 118, 470, 168), (470, 168, 330, 186), (560, 150, 760, 122)): d.line([p(o + x0, y0), p(o + (x0 + x1) / 2, (y0 + y1) / 2 + 8), p(o + x1, y1)], fill=B[4], width=10, joint='curve')      # senderos
    for i in range(300): x, y = r.uniform(60, 930), r.uniform(82, 176); s = r.uniform(5, 12); d.ellipse((*p(x - s, y + s), *p(x + s, y - s)), fill=B[r.randint(0, 3)], outline=B[0]); d.line([p(x, y), p(x, y - s - 4)], fill=B[0], width=3)
    for i in range(16): x, y = r.uniform(0, A), r.uniform(214, 244); d.arc((*p(x - 9, y + 5), *p(x, y - 5)), 200, 350, fill=B[0], width=3); d.arc((*p(x, y + 5), *p(x + 9, y - 5)), 190, 340, fill=B[0], width=3)
    mur = np.asarray(im.resize((W, H), Image.LANCZOS), F); w = 15; fx, fy = XX / w % 1, (UU - PISO) / w % 1; cx, cy = np.floor(XX / w) % 66, np.floor((UU - PISO) / w); az = np.sin(cx * 91.7 + cy * 57.3) * 4375.5; az -= np.floor(az); mur = mur * (.86 + .16 * az)[..., None]
    b_ = (cy < 1) | ((UU > 244) & (UU < 262)); f_ = (np.abs(fx - .5) + np.abs(fy - .5)); mur = np.where(b_[..., None], np.where((f_ < .27)[..., None], G('#f0b63a'), np.where((f_ < .42)[..., None], G('#1f4fa6'), G('#e9f0f4'))), mur)      # guarda
    mur = mur + (255 - mur) * (np.clip(1 - fy * 0 - (1 - fy) * w / 2, 0, 1) * .25)[..., None]; mur[(np.minimum(fx, 1 - fx) * w < .55) | (np.minimum(fy, 1 - fy) * w < .55)] = G('#6e83a8')
    m = base(mur, piso(['#2c4550', '#456470', '#6d8d90', '#9ab4ac', '#c4d4c4'], 6), '#15302c')
    P = [rueda(v(480, 58, 0), 62, 9, 3, 'marmol', 'pi', 2, giro(0, 90, 0)), rueda(v(480, 68, 0), 55, 1.4, 1, 'agua', 'ag', 1, giro(0, 90, 0)), cono(v(480, 60, 0), v(480, 112, 0), 11, 7, 'marmol', 'pt', 3), rueda(v(480, 114, 0), 32, 4, 2.6, 'marmol', 'pt', 4, giro(0, 90, 0)), rueda(v(480, 118.6, 0), 28, 1.2, 1, 'agua', 'a2', 1, giro(0, 90, 0)), cono(v(480, 116, 0), v(480, 146, 0), 6, 4, 'marmol', 'p2', 2), elip(v(480, 152, 0), (9, 8, 9), 'marmol', 'p2', 3)]
    m.dibujo(lambda d, p, k: d.ellipse((*p(398, 60), *p(562, 34)), fill=(30, 70, 110, 150))); vol_en(m, SIN(P), [(480, 50, 74)])
    def chorro(d, p, k):
        for s in (1, -1):
            for q, a in ((22, 190), (30, 120)): d.line([p(480 + s * q * t, 157 + 26 * t - (74 if q == 22 else 66) * t * t) for t in np.linspace(0, 1, 12)], fill=(222, 246, 255, a), width=int(1.7 * k), joint='curve')
            for x in (26, 30, 34): d.line([p(480 + s * x, 114), p(480 + s * (x + 3), 70)], fill=(200, 236, 250, 150), width=int(1.4 * k))
        for i in range(26): x, y = 480 + r.normal(0, 40), r.uniform(38, 74); d.ellipse((*p(x - 1.2, y + 1.2), *p(x + 1.2, y - 1.2)), fill=(230, 250, 255, 210))
    m.dibujo(chorro); vol_en(m, columna(232, 11, 'marmol') + columna(730, 11, 'marmol') + columna(892, 11, 'marmol') + SIN([caja(v(x, 60, -6), (w_, 13, 11), 2, 'ladrillo', f'jr{x}', 1) for x, w_ in ((150, 58), (322, 44), (645, 58), (820, 46), (985, 40), (-5, 40))]) + bolsa(218, 40, 6, 'camisa') + maleta(752, 40, 6, 'rojop', 15, 11, 5), [(150, 50, 64), (322, 50, 50), (645, 50, 64), (820, 50, 52)])
    m.hojas([(x + r.normal(0, 3), 84 + r.uniform(0, 26), 17) for c, w_ in ((150, 56), (322, 42), (645, 56), (820, 44), (985, 34), (5, 30)) for x in np.arange(c - w_, c + w_ + 1, 13)], 21, 6, -.2, 'hojav')
    m.hojas([(x + r.normal(0, 4), 260 - r.uniform(0, 8) - q * 11, 11 - q * .9) for x in (30, 92, 206, 262, 372, 420, 540, 584, 706, 764, 858, 940) for q in range(3 + int(x * 7) % 5)], 14, 8, 1.6, 'hojav')
    def f(d, p, k):
        guirnalda(d, p, k, 238, 232, 392, 214, 24, 10); volantin(d, p, k, 612, 198, 19, 1, .5, 7); volantin(d, p, k, 838, 206, 18, 0, -.3, 7); manos(d, p, k, ((352, 172, 1.7, 8), (694, 176, 1.6, 6), (116, 170, 1.6, 7))); papeles(d, p, k, 12, 14)
    m.dibujo(f); return m.noche([(x, 262, 90, .66, (.9, 1.08, .92)) for x in (0, 165, 330, 480, 660, 825, 990)] + [(480, 110, 70, .5, (.7, 1.1, 1.3))], (.50, .56, .62))


def uchile():
    """Todo el muro es un mural: caras enormes, manos en alto y la cordillera. Quedó el andamio puesto."""
    n = onda(H, W, 5, 3, 21, 6); q = onda(H, W, 14, 8, 22, 5); t = 1.7 + 2.2 * (tramos(n + .5 * q, (-.3, -.1, .1, .3), .03) / 4 - .4); rgb = mezcla(['#3a140f', '#7a2c18', '#b85426', '#e08c3a', '#f8c768'], t)
    for x, y, r_, c in ((315, 214, 40, '#ffe08a'), (645, 120, 70, '#7a1c22'), (975, 210, 52, '#274a78'), (-15, 210, 52, '#274a78')): h = np.hypot(XX - x, UU - y); rgb = np.where((h < r_)[..., None], G(c) * (.86 + .3 * (n > 0))[..., None], rgb); rgb[(np.abs(h - r_) < 1.6)] = G(TIN)
    m = base(rgb, piso(['#3c2a34', '#5e4448', '#87685f', '#b0907c', '#d2b69c'], 8), '#2a1820', zocalo='#33161a')
    def fondo_(d, p, k):
        for c, L in (('#2b5a86', ((180, 79), (250, 186), (286, 150), (330, 206), (380, 140), (420, 79))), ('#8f2430', ((540, 79), (590, 170), (622, 146), (668, 212), (712, 150), (752, 79))), ('#d9c39a', ((870, 79), (930, 176), (960, 150), (1010, 200), (1060, 79)))):
            for o in (0, -A): Q = [p(x + o, y) for x, y in L]; d.polygon(Q, fill=c); d.line(Q, fill=TIN, width=int(2.4 * k), joint='curve'); d.polygon([p(L[3][0] + o, L[3][1]), p(L[3][0] + o - 14, L[3][1] - 22), p(L[3][0] + o - 2, L[3][1] - 16), p(L[3][0] + o + 12, L[3][1] - 24)], fill='#fff0d2')
        for i in range(24): a = i / 24 * TAU; d.line([p(315 + 44 * C(a), 214 + 44 * S(a)), p(315 + (60 if i % 2 else 72) * C(a), 214 + (60 if i % 2 else 72) * S(a))], fill='#ffe08a' if i % 2 else '#f39a3c', width=int(4 * k))
    m.dibujo(fondo_); antes = m.im.copy(); P = []
    for x, y, mat, yaw, e in ((150, 168, 'm_hueso', 24, 5.4), (480, 170, 'm_rojo', -6, 6.), (812, 170, 'm_azul', -28, 5.4)):       # las caras
        L = []; R = giro(yaw, 0, 0); c = v(x, y, 0); n0 = len(L); cara(L, c, R, piel=mat, ceja='tinta', labio=('m_rojo' if mat != 'm_rojo' else 'm_ocre'), sonrie=.0, ceno=-.4); L += [cono(c + v(0, -10, -3), c + v(0, -26, -5), 6, 8, mat, 'h', 4)]; pe = elip(c + R @ v(0, 4.4, -2.6), (10, 10.6, 11), 'tinta', 'pe' + mat, 1, R); d0 = pe.d
        pe.d = lambda p, d0=d0, c=c, R=R: np.maximum(d0(p), -(np.sqrt((((p - c) @ R)[:, 0] / 9.2) ** 2 + ((((p - c) @ R)[:, 1] + 1.6) / 10.4) ** 2 + ((((p - c) @ R)[:, 2] - 8) / 11) ** 2) - 1) * 6); L.append(pe)
        for q_ in L[n0:]: q_.g = q_.g + mat; q_.rel = 0
        P += agranda(L, c, e) or L
    m.vol(P); Q = []
    for x, y, a, mat, g in ((272, 130, 10, 'm_rojo', 1), (356, 140, -8, 'm_hueso', 2), (592, 150, 6, 'm_ocre', 3), (694, 138, -12, 'm_azul', 4), (936, 128, 8, 'm_ocre', 5)):      # manos en alto
        R = giro(0, 0, a); c = v(x, y, 4); w = lambda *b: c + R @ v(*b); Q += [cono(w(0, -52, 0), w(0, 0, 0), 11, 8.6, mat, f'mn{g}', 4), elip(w(0, 12, 0), (13, 14, 6), mat, f'mn{g}', 4)] + [cono(w(u, 20, 0), w(u * 1.5, 20 + l, 1), 3.9, 3., mat, f'mn{g}', 1.6) for u, l in ((-9, 24), (-3, 31), (3.4, 29), (9.4, 21))] + [cono(w(11, 6, 1), w(23, 20, 3), 4.4, 3.4, mat, f'mn{g}', 2)]
    m.vol(SIN(Q)); y0 = int((ALTO - PISO) * E); m.im.paste(antes.crop((0, y0, W, H)), (0, y0)); T = []      # el mural termina donde empieza el piso
    for x in (758, 862): T += [cono(v(x, 44, 14), v(x, 250, 14), 2.6, 2.6, 'acero', f'an{x}', .5), cono(v(x, 60, -8), v(x, 250, -8), 2.4, 2.4, 'acero', f'ao{x}', .5)]
    for y in (100, 176): T += [cono(v(752, y, 15), v(868, y, 15), 2.4, 2.4, 'acero', f'ah{y}', .5)]
    T += [cono(v(758, 102, 15), v(862, 174, 15), 2, 2, 'acero', 'ad', .5), caja(v(810, 106, 4), (60, 3, 14), .8, 'tabla', 'ta', .5)]
    for x, y, c in ((784, 109, 'plast'), (806, 109, 'azulm'), (836, 109, 'amarillo2'), (770, 44, 'amarillo2'), (802, 50, 'azulm'), (590, 52, 'plast')): T += [rueda(v(x, y + 8, 6), 7.4, 8, 1.2, 'olla', f'ta{x}', .8, giro(0, 90, 0)), rueda(v(x, y + 16.4, 6), 6.6, 1, .8, c, f'tp{x}', .3, giro(0, 90, 0))]
    T += columna(232, 10, 'cemento') + columna(400, 10, 'cemento') + columna(560, 10, 'cemento') + columna(730, 10, 'cemento') + banca(322, 58, 42, 'amarillo2') + bolsa(176, 46, 4, 'camisa') + maleta(116, 46, 2, 'cuero', 17, 12, -4)
    vol_en(m, SIN(T), [(810, 48, 62), (322, 58, 46), (145, 46, 44), (590, 52, 12)])
    def f(d, p, k):
        for x, y, c, w in ((800, 40, '#2a63bd', 30), (604, 46, '#d13a48', 20), (772, 38, '#efba3c', 16)): d.ellipse((*p(x - w, y + w * .22), *p(x + w, y - w * .22)), fill=c)
        guirnalda(d, p, k, 78, 240, 224, 238, 16, 10); guirnalda(d, p, k, 566, 238, 724, 226, 18, 10); volantin(d, p, k, 690, 214, 18, 2, .4, 7); manos(d, p, k, ((116, 118, 1.6, 6), (436, 124, 1.7, 9), (528, 116, 1.6, 6)), (32, 96, 60, 235)); papeles(d, p, k, 15, 18)
    m.dibujo(f); return m.noche([(x, 262, 96, .72, (1.2, .98, .72)) for x in (0, 165, 330, 480, 660, 825, 990)] + [(480, 150, 90, .3)], (.56, .48, .56))


def moneda():
    """Mármol, bronce y cuadros de medio Chile. La alfombra quedó puesta para un anuncio que nadie dio."""
    v1 = onda(H, W, 7, 4, 31, 6); ve = np.abs(v1 + .4 * onda(H, W, 20, 9, 32, 4)); rgb = mezcla(['#7c7484', '#b4abb4', '#ddd5d2', '#f4eee4', '#ffffff'], 2.5 + 1.2 * v1); rgb = np.where((ve < .018)[..., None], G('#8f8494'), rgb); jx = np.abs(XX % 82.5 - 41.2) < .6; jy = np.abs((UU - PISO) % 46 - 45) < .7; rgb[jx | jy] = G('#7f7686')
    m = base(rgb, piso(['#4b4654', '#766e78', '#a59b9e', '#cfc5be', '#f0e8dc'], 9), '#332a30', zocalo='#5a3a16')
    def cuadro(d, p, k, x0, x1, y0, y1, cual):
        d.rectangle((*p(x0 - 9, y1 + 9), *p(x1 + 9, y0 - 9)), fill=TIN); d.rectangle((*p(x0 - 7, y1 + 7), *p(x1 + 7, y0 - 7)), fill='#c4871d'); d.rectangle((*p(x0 - 4, y1 + 4), *p(x1 + 4, y0 - 4)), fill='#85530f'); d.rectangle((*p(x0 - 7, y1 + 7), *p(x1 + 7, y1 + 5)), fill='#ffec9a'); w, h = x1 - x0, y1 - y0; q = lambda u, z: p(x0 + u * w, y0 + z * h)
        ci = {'volcan': ('#2f5f9e', '#8fc0e4', '#ffe3b0'), 'desierto': ('#4a3a86', '#d86a5a', '#ffc070'), 'torres': ('#274a78', '#79a9c8', '#e4e8dc')}[cual]
        for i in range(40): t = i / 39; c = mezcla(list(ci), np.array([[t * 2]]))[0, 0]; d.rectangle((*q(0, 1 - t * .7), *q(1, 1 - (t + .05) * .7 - .02)), fill=tuple(int(z) for z in c))
        if cual == 'volcan':
            d.polygon([q(.12, .36), q(.42, .84), q(.5, .82), q(.56, .86), q(.9, .36)], fill='#4c5c86'); d.polygon([q(.33, .7), q(.42, .84), q(.5, .82), q(.56, .86), q(.67, .7), q(.6, .64), q(.53, .71), q(.46, .6), q(.4, .68)], fill='#ffffff'); d.rectangle((*q(0, .4), *q(1, .2)), fill='#3f7ea6')
            for i in range(9): d.line([q(.1 + i * .09, .36 - (i % 4) * .035), q(.2 + i * .09, .36 - (i % 4) * .035)], fill='#a9d2ea', width=int(1.2 * k))
            d.polygon([q(0, .2), q(0, .3), q(.3, .24), q(1, .3), q(1, 0), q(0, 0)], fill='#2c5a34')
            for i in range(9): x = .05 + i * .115; d.polygon([q(x - .04, .08), q(x, .36 - (i % 3) * .05), q(x + .04, .08)], fill='#173a2a')
        elif cual == 'desierto':
            d.polygon([q(0, .4), q(.2, .56), q(.34, .48), q(.55, .66), q(.75, .5), q(1, .6), q(1, .3), q(0, .3)], fill='#7a3450'); d.rectangle((*q(0, .4), *q(1, 0)), fill='#d98a48'); d.polygon([q(0, .3), q(.4, .38), q(1, .24), q(1, 0), q(0, 0)], fill='#b8622e'); d.ellipse((*q(.68, .92), *q(.8, .74)), fill='#fff0c0')
            for x, h_ in ((.22, .42), (.78, .34)): d.line([q(x, .1), q(x, .1 + h_)], fill='#2f5a3a', width=int(4.6 * k)); d.line([q(x, .26), q(x + .06, .28), q(x + .06, .4)], fill='#2f5a3a', width=int(3.4 * k), joint='curve')
        else:
            d.polygon([q(0, .36), q(.14, .5), q(.24, .46), q(.32, .9), q(.4, .62), q(.46, .94), q(.55, .6), q(.63, .86), q(.72, .5), q(1, .42), q(1, .2), q(0, .2)], fill='#56607e'); d.polygon([q(.32, .9), q(.29, .74), q(.35, .7)], fill='#e4e8f0'); d.polygon([q(.46, .94), q(.43, .78), q(.5, .74)], fill='#e4e8f0'); d.rectangle((*q(0, .34), *q(1, .12)), fill='#2f8f96'); d.polygon([q(0, .14), q(.5, .2), q(1, .1), q(1, 0), q(0, 0)], fill='#8a7a34')
    m.dibujo(lambda d, p, k: [cuadro(d, p, k, 262, 368, 136, 224, 'volcan'), cuadro(d, p, k, 592, 698, 136, 224, 'desierto'), cuadro(d, p, k, 928, 1034, 136, 224, 'torres'), cuadro(d, p, k, 928 - A, 1034 - A, 136, 224, 'torres')])
    P = [caja(v(480, 158, -12), (66, 84, 8), 1.4, 'marmol', 'pr', 1), caja(v(480, 144, -2), (44, 68, 6), 1, 'tablavieja', 'pu', 1), caja(v(480, 144, 5), (1.2, 68, 1), .4, 'tinta', 'pj', .3), caja(v(480, 238, 2), (74, 6, 16), 1.6, 'marmol', 'fr', 1), caja(v(480, 250, 0), (58, 6, 12), 1.6, 'marmol', 'fr', 2)] + [elip(v(480 + s * 6, 140, 7), (2.4, 2.4, 2.4), 'oro', f'ma{s}', .3) for s in (1, -1)]
    P += [caja(v(480 + s * 22, y, 5), (15, 14, 1.6), 1, 'tabla', f'cu{s}{y}', .4) for s in (1, -1) for y in (104, 142, 182)]
    m.vol(SIN(P)); alf = lambda d, p, k: (d.polygon([p(438, 84), p(522, 84), p(566, 32), p(394, 32)], fill='#6a0f1c'), d.polygon([p(441, 84), p(519, 84), p(561, 33), p(399, 33)], fill='#b5202b'), d.polygon([p(446, 84), p(449, 84), p(411, 33), p(406, 33)], fill='#efba3c'), d.polygon([p(514, 84), p(511, 84), p(549, 33), p(554, 33)], fill='#efba3c'), [d.line([p(441 - i * 8, 84 - i * 10), p(519 + i * 8, 84 - i * 10)], fill='#8c1622', width=int(1 * k)) for i in range(1, 5)])
    m.dibujo(alf); Q = []
    for s in (1, -1):
        for x, y, z in ((56, 72, -4), (78, 40, 10)): X_ = 480 + s * x; Q += [cono(v(X_, y, z), v(X_, y + 40, z), 2.4, 2.2, 'oro', f'po{X_}', .5), elip(v(X_, y + 43, z), (4, 4, 4), 'oro', f'po{X_}', 1), rueda(v(X_, y, z), 8, 1.6, .8, 'oro', f'po{X_}', 1, giro(0, 90, 0))]
        if s > 0: Q += [cono(v(480 + 56 + 22 * a, 110 - 32 * a - 26 * a * (1 - a) * 1.6, 0), v(480 + 56 + 22 * b, 110 - 32 * b - 26 * b * (1 - b) * 1.6, 0), 2.6, 2.6, 'rojop', 'cor', 1) for a, b in zip(np.linspace(0, .9, 9), np.linspace(.1, 1, 9))]
    for i, (x, y) in enumerate(((772, 46), (798, 44), (826, 46), (852, 44), (786, 58), (812, 58), (840, 58), (800, 70), (826, 70))): Q.append(elip(v(x, y + 6, 10 - (y - 44) * .4), (15, 7.4, 9), 'saco', f'sa{i}', .8, giro(0, 0, (i % 3 - 1) * 5)))      # sacos de arena
    Q += [caja(v(150, 82, 0), (22, 30, 12), 2, tablas('tabla', 12), 'pd', 1), caja(v(150, 116, 2), (27, 4, 15), 1.4, 'tabla', 'pe', 1), rueda(v(150, 88, 13), 11, 1.4, .8, 'oro', 'pf', .5)] + [cono(v(146, 118, 4), v(138, 142, 8), 1.1, 1.1, 'negro', 'mi', .4), elip(v(137, 145, 8), (3.4, 4, 3.4), 'negro', 'mi', .8), cono(v(154, 118, 4), v(161, 140, 8), 1.1, 1.1, 'negro', 'mj', .4), elip(v(162, 143, 8), (3.4, 4, 3.4), 'negro', 'mj', .8)]
    Q += columna(232, 14, 'marmol', cap='oro') + columna(730, 14, 'marmol', cap='oro') + columna(892, 14, 'marmol', cap='oro') + columna(398, 14, 'marmol', cap='oro') + columna(562, 14, 'marmol', cap='oro')
    vol_en(m, SIN(Q), [(150, 52, 32), (812, 46, 58), (402, 40, 10), (558, 40, 10)])
    def f(d, p, k):
        bandera(d, p, k, 412, 236, 34, 74, 1.4) if False else None
        for x in (96, 204): d.line([p(x, 52), p(x, 236)], fill=TIN, width=int(4 * k)); d.line([p(x, 52), p(x, 236)], fill='#c4871d', width=int(2.2 * k)); d.ellipse((*p(x - 3.4, 242), *p(x + 3.4, 235)), fill='#ffec9a', outline=TIN)
        bandera(d, p, k, 98, 232, 44, 30, 1.6); bandera(d, p, k, 160, 232, 42, 30, 1.6); bandera(d, p, k, 776, 236, 72, 48, 2.2)
        letra(d, p, k, 150, 104, 'HOY 22:30', 6, '#ffec9a', TIN, .4); guirnalda(d, p, k, 238, 246, 392, 246, 9, 11); guirnalda(d, p, k, 568, 246, 724, 244, 9, 11); volantin(d, p, k, 846, 176, 17, 1, .6, 6); manos(d, p, k, ((452, 172, 1.6, 8), (506, 160, 1.7, 9), (870, 206, 1.5, 6), (388, 118, 1.5, 4))); papeles(d, p, k, 18, 14)
    m.dibujo(f); return m.noche([(x, 262, 96, .66, (1.12, 1., .82)) for x in (0, 165, 330, 480, 660, 825, 990)] + [(315, 236, 50, .3), (645, 236, 50, .3)], (.50, .47, .60))


def heroes():
    """Bajo tierra y con la luz de emergencia: la estatua de bronce, la escalera mecánica trabada y las flechas a la Línea 2."""
    m = base(liso(['#1a1826', '#2c2938', '#45404f', '#625c68', '#837b82'], 41), piso(['#201e2c', '#33303e', '#4d4855', '#6b6470', '#8c8488'], 10), '#14121e', luz='#7a2a2a', zocalo='#8a6a10')
    def flechas(d, p, k):
        d.rectangle((*p(0, 246), *p(A, 206)), fill=TIN); d.rectangle((*p(0, 244), *p(A, 208)), fill='#ffc728'); d.rectangle((*p(0, 212), *p(A, 208)), fill='#c48a10')
        for x in (262, 592, 922): d.ellipse((*p(x - 14, 240), *p(x + 14, 212)), fill='#16141f'); letra(d, p, k, x, 226, '2', 18, '#ffc728', '#16141f', .2); letra(d, p, k, x + 58, 226, 'COMBINA', 13, '#16141f', '#ffc728', .1)
        for x in (100, 150, 200, 760, 810, 860): d.polygon([p(x - 15, 238), p(x + 1, 226), p(x - 15, 214), p(x - 4, 214), p(x + 14, 226), p(x - 4, 238)], fill='#16141f')
        for x in np.arange(-40, A, 60): d.line([p(x, 79), p(x + 26, 91)], fill='#16141f', width=int(11 * k))
    m.dibujo(flechas); P = [caja(v(480, 90, -8), (52, 22, 24), 2, 'marmol', 'pe', 1), caja(v(480, 114, -8), (46, 5, 21), 1.4, 'marmol', 'pe', 2), caja(v(480, 90, 17), (30, 9, 1), .6, 'bronces', 'pl', .4)]
    c = v(478, 158, -8); q = lambda x, y, z=0: c + v(x, y, z); B = 'bronces'; g = 'ca'                       # el caballo, parado en dos patas
    P += [elip(q(-4, 0), (25, 13.5, 12), B, g, 6, giro(0, 0, 24)), elip(q(-20, -9), (13, 14, 11), B, g, 7), cono(q(15, 9), q(28, 30), 10, 6.4, B, g, 6), cono(q(27, 32), q(42, 25), 6.6, 3.8, B, g, 4), elip(q(43, 24), (4, 3.8, 3.6), B, g, 3), cono(q(26, 37), q(27, 43), 2, .8, B, g, 1.5)]
    for z in (6, -6): P += [cono(q(-22, -14, z), q(-30 + z * .4, -28, z), 7, 4, B, g, 4), cono(q(-30 + z * .4, -28, z), q(-22 + z, -40, z), 3.8, 3, B, g, 2), cono(q(14, 2, z), q(30 + z, 2 + z * .7, z), 5.4, 3.4, B, g, 3), cono(q(30 + z, 2 + z * .7, z), q(33 + z, -11 + z * .7, z), 3.2, 2.6, B, g, 2)]
    P += [cono(q(-32, -2), q(-46, -8), 4, 5, B, g, 4), cono(q(-46, -8), q(-48, -30), 5, 2, B, g, 4)] + [cono(q(12 + i * 3.4, 16 + i * 5.4), q(5 + i * 3.4, 15 + i * 5.4), 3.4, 1.6, B, g, 2) for i in range(5)]
    P += [cono(q(-4, 14), q(-6, 36), 8, 8.6, B, 'ji', 4), elip(q(-5, 34), (10, 8, 7), B, 'ji', 4), elip(q(-3, 51), (6, 7.4, 6.4), B, 'ji', 2), caja(q(-3, 57), (9.4, 1.6, 5), 1.2, B, 'ji', 1.5), cono(q(-2, 38, 8), q(16, 50, 9), 4, 3, B, 'ji', 2), cono(q(16, 50, 9), q(27, 63, 9), 3, 2.4, B, 'ji', 2), cono(q(27, 63, 9), q(52, 88, 10), 1.6, .7, 'oro', 'ji2', .5), cono(q(-2, 14, 9), q(6, -4, 11), 6, 4, B, 'ji', 3), cono(q(6, -4, 11), q(2, -19, 12), 4, 3, B, 'ji', 2), cono(q(-12, 34, -4), q(-30, 16, -8), 6, 11, B, 'cp', 5)]
    vol_en(m, SIN(P), [(480, 68, 62)]); T = []
    m.dibujo(lambda d, p, k: (d.polygon([p(748, 70), p(876, 70), p(876, 250), p(862, 250)], fill=TIN), d.polygon([p(756, 73), p(873, 73), p(873, 244), p(866, 242)], fill='#5f6582'), d.polygon([p(812, 73), p(873, 73), p(873, 160)], fill='#474c66')))
    for i in range(15): T.append(caja(v(770 + i * 7.2, PISO - 6 + i * 11, -6 - i), (7, 5, 20), .7, lambda p, i=i: (np.where(p[:, 1] > PISO - 6 + i * 11 + 3.6, 'amarillo2', 'acero'), None), f'e{i}', .4))
    for z, s in ((16, 0), (-22, 6)): T += [cono(v(758 + s, 92, z), v(866 + s, 254, z - 14), 4.4, 4.4, 'negro', f'pm{z}', 1), cono(v(758 + s, 82, z), v(866 + s, 244, z - 14), 7, 7, 'acero', f'pn{z}', 1)]
    r = np.random.RandomState(3)
    for i, (x, y, mt, w, h, a) in enumerate(((116, 44, 'cuero', 20, 13, 0), (156, 42, 'azulm', 17, 15, 4), (194, 46, 'rojop', 16, 12, -8), (130, 70, 'verdep', 18, 11, 6), (170, 72, 'amarillo2', 15, 10, -5), (150, 92, 'plast', 14, 9, 10), (312, 50, 'cuero', 18, 13, 3), (344, 46, 'azulm', 14, 10, -14), (662, 50, 'rojop', 17, 12, 5))): T += maleta(x, y, 8 - i * .6, mt, w, h, a, f'm{i}')
    T += columna(232, 16, 'cemento', cap='amarillo2') + columna(398, 16, 'cemento', cap='amarillo2') + columna(562, 16, 'cemento', cap='amarillo2') + columna(730, 16, 'cemento', cap='amarillo2') + columna(892, 16, 'cemento', cap='amarillo2') + mochila(620, 50, 4, 'verdep') + bolsa(286, 48, 4, 'camisa')
    vol_en(m, SIN(T), [(154, 44, 62), (324, 48, 44), (650, 50, 44), (812, 64, 50)])
    def f(d, p, k):
        letra(d, p, k, 480, 90, '¡VIVA EL 18!', 6, '#ffec9a', '#0d1a1a', .3); guirnalda(d, p, k, 428, 196, 540, 236, 26, 8); guirnalda(d, p, k, 572, 200, 726, 188, 16, 10); guirnalda(d, p, k, 238, 204, 392, 176, 10, 10); volantin(d, p, k, 344, 150, 18, 0, .5, 7); volantin(d, p, k, 962, 162, 18, 3, -.4, 7); volantin(d, p, k, 962 - A, 162, 18, 3, -.4, 7)
        manos(d, p, k, ((596, 164, 1.7, 9), (618, 152, 1.6, 7), (690, 170, 1.6, 8), (270, 160, 1.7, 8), (102, 180, 1.6, 8), (196, 168, 1.6, 8))); papeles(d, p, k, 22, 22)
    m.dibujo(f); return m.noche([(x, 266, 74, .7, (1.5, .36, .3)) for x in (82, 247, 412, 578, 742, 908)] + [(480, 170, 66, .8, (1.05, 1., .8)), (262, 226, 44, .3), (592, 226, 44, .3), (812, 150, 80, .5, (.8, .9, 1.1)), (150, 80, 60, .35)], (.52, .46, .58))


# ---------- LÍNEA 2 (a la intemperie: lo transparente deja ver la ciudad que pasa) ----------
def hueco(m, L):
    """Abre la pared: por ahí se ve la ciudad que ya se mueve detrás."""
    a = np.asarray(m.im).copy()
    for x0, x1, y0, y1 in L:
        for o in (-A, 0, A): a[(XX + o > x0) & (XX + o < x1) & (UU > y0) & (UU < y1)] = 0
    m.im = Image.fromarray(a, 'RGBA'); return m


def heroes2():
    """Hormigón bajo la autopista, con la calle a la vista. Taparon la salida con carros de supermercado."""
    con = liso(['#2c2836', '#4a4352', '#6f6670', '#968a8c', '#bdb0a8'], 51); j = (np.abs(XX % 110 - 55) < .8) | (np.abs((UU - PISO) % 52 - 51) < .8); con[j] *= .6; ho = np.hypot(XX % 110 - 55 - 44, (UU - PISO) % 52 - 26); con[ho < 1.8] *= .45
    m = base(con, piso(['#3b3542', '#5a525c', '#857a80', '#aea29e', '#d0c4b8'], 11), '#26222e', luz='#ffe0a0', zocalo='#c48a10'); hueco(m, [(240, 392, 122, 262), (570, 722, 122, 262), (900, 1052, 122, 262), (412, 548, 150, 262)]); P = []
    for x in (232, 398, 562, 730, 892): P += [cono(v(x, PISO - 8, -4), v(x, 210, -4), 14, 12, 'cemento', f'pi{x}', 3)] + [cono(v(x, 206, -4), v(x + s * 34, 268, -4), 11, 13, 'cemento', f'pi{x}', 6) for s in (1, -1)] + [rueda(v(x, 118, -4), 14.6, 7, .8, 'amarillo2', f'pf{x}', .5, giro(0, 90, 0))]
    P += [cono(v(-10, y, 4), v(1000, y, 4), 2.2, 2.2, 'acero', f'ba{y}', .4) for y in (122, 134)] + [cono(v(x, 80, 4), v(x, 134, 4), 1.8, 1.8, 'acero', f'bv{x}', .4) for x in range(255, 1000, 33) if not (400 < x < 410)]
    def carro(x, y, a, g):
        R = giro(14, 0, a); q = lambda *b: v(x, y, 6) + R @ v(*b); K = [cono(q(-18, 14, z), q(20, 18, z), 1.1, 1.1, 'acero', g, .3) for z in (-8, 8)] + [cono(q(-22, 34, z), q(22, 38, z), 1.3, 1.3, 'acero', g, .3) for z in (-10, 10)]
        for i in range(8): u = -20 + i * 5.8; K += [cono(q(u * .86, 14.6 + i * .5, 8), q(u, 34.6 + i * .5, 10), .8, .8, 'acero', g, .3)]
        for h_ in (20, 27): K += [cono(q(-20, h_, 9), q(21, h_ + 3.6, 9), .8, .8, 'acero', g, .3)]
        return K + [cono(q(-22, 34, -10), q(-29, 42, -10), 1.4, 1.4, 'plast', g + 'm', .3), cono(q(-22, 34, 10), q(-29, 42, 10), 1.4, 1.4, 'plast', g + 'm', .3), cono(q(-29, 42, -10), q(-29, 42, 10), 2, 2, 'plast', g + 'm', .3), cono(q(-18, 14, 8), q(-17, 4, 8), 1.2, 1.2, 'acero', g, .3), cono(q(18, 17, 8), q(18, 5, 8), 1.2, 1.2, 'acero', g, .3)] + [rueda(q(u, 3.4, 8), 3.4, 1.3, .6, 'negro', g + f'r{u}', .3, R) for u in (-17, 18)]
    P += carro(126, 40, 0, 'c1') + carro(178, 40, 4, 'c2') + carro(146, 74, -8, 'c3') + carro(196, 78, 14, 'c4') + bolsa(150, 60, 6, 'camisa', 'b1') + bolsa(118, 60, 6, 'plast', 'b2') + carro(822, 42, -62, 'c5') + bolsa(780, 40, 4, 'camisa', 'b3') + bolsa(858, 44, 0, 'camisa', 'b4') + banca(480, 56, 48, 'amarillo2') + mochila(452, 74, 2, 'rojop')
    vol_en(m, SIN(P), [(152, 42, 66), (822, 44, 50), (480, 54, 52)])
    def f(d, p, k):
        d.rectangle((*p(98, 236), *p(202, 168)), fill=TIN); d.rectangle((*p(101, 233), *p(199, 171)), fill='#f2ecdc'); d.rectangle((*p(101, 233), *p(199, 216)), fill='#b5202b'); letra(d, p, k, 150, 224.6, 'SE ACABÓ', 11.5); letra(d, p, k, 150, 204, 'EL CARBÓN', 13, '#33293c', '#f2ecdc', .2); letra(d, p, k, 150, 185, 'Y EL HIELO', 11.5, '#b5202b', '#f2ecdc', .2)
        d.rectangle((*p(764, 236), *p(856, 160)), fill=TIN); d.rectangle((*p(767, 233), *p(853, 163)), fill='#1d2a5a'); letra(d, p, k, 810, 218, 'MIRE', 13, '#ffd100', '#1d2a5a', .2); letra(d, p, k, 810, 200, 'ANTES DE', 10.5, '#fff6e2', '#1d2a5a', .2); letra(d, p, k, 810, 182, 'MORDER', 14, '#ffd100', '#1d2a5a', .2)
        guirnalda(d, p, k, 240, 250, 392, 236, 22, 10); guirnalda(d, p, k, 572, 240, 724, 252, 26, 10); volantin(d, p, k, 640, 176, 19, 0, .4, 8); volantin(d, p, k, 330, 168, 17, 2, -.4, 8); manos(d, p, k, ((118, 148, 1.7, 8), (188, 150, 1.6, 8), (838, 146, 1.6, 7))); papeles(d, p, k, 25, 26)
    m.dibujo(f); return m.noche([(x, 262, 84, .72, (1.35, .92, .45)) for x in (82, 247, 412, 578, 742, 908)], (.54, .47, .62))


def toesca():
    """Las diagonales azules de siempre y la barricada de sillas que armaron los que estudian al frente."""
    m = base(liso(['#1b2444', '#27335c', '#3a4a7a', '#566a9a', '#8096be'], 61), piso(['#2c3350', '#454e6e', '#6b7492', '#959db4', '#bec4d2'], 13), '#1a2140', luz='#d6ecff', zocalo='#ffd100'); hueco(m, [(240, 392, 126, 262), (570, 722, 126, 262), (900, 1052, 126, 262)])
    P = [q for x0 in (232, 562, 892, 232 - A + 330 * 2) for q in (cono(v(x0 + 8, 108, 0), v(x0 + 158, 262, 0), 7.4, 7.4, 'azulm', f'd{x0}', .6), cono(v(x0 + 158, 108, -10), v(x0 + 8, 262, -10), 7.4, 7.4, 'azulm', f'e{x0}', .6)) if x0 in (232, 562, 892)]
    P += [cono(v(892 - A + 8, 108, 0), v(892 - A + 158, 262, 0), 7.4, 7.4, 'azulm', 'dw', .6), cono(v(892 - A + 158, 108, -10), v(892 - A + 8, 262, -10), 7.4, 7.4, 'azulm', 'ew', .6)]
    P += [caja(v(x, 170, -2), (9, 94, 9), 1.6, 'azulm', f'p{x}', 1) for x in (232, 398, 562, 730, 892, 64)] + [caja(v(495, 112, 2), (510, 5, 5), 1, 'azulm', 'vg', 1)]
    r = np.random.RandomState(17)
    def silla(x, y, z, a, mt, g):
        R = giro(r.uniform(-30, 30), 0, a); q = lambda *b: v(x, y, z) + R @ v(*b); return [caja(q(0, 16, 0), (9, 1.6, 8), 1, mt, g, .6, R), caja(q(0, 30, -7.4), (9, 6, 1.6), 1, mt, g + 'r', .6, R)] + [cono(q(s * 8, 16, w), q(s * 9, 0, w * 1.1), 1.2, 1.2, 'acero', g + 'p', .3) for s in (1, -1) for w in (7, -7)] + [cono(q(s * 8, 16, -7), q(s * 8, 32, -7.6), 1.2, 1.2, 'acero', g + 'p', .3) for s in (1, -1)]
    for i in range(17): x = 480 + (i % 6 - 2.5) * 25 + r.normal(0, 4); f_ = i // 6; P += silla(x, 44 + f_ * 25 + r.uniform(0, 4), 14 - f_ * 9, r.choice([0, 178, 64, -70, 24, -30]), ('plast', 'amarillo2', 'azulm', 'verdep')[i % 4], f's{i}')
    P += [caja(v(446, 122, -4), (34, 2.4, 12), 1, 'tabla', 'me', .5, giro(6, 0, 14)), caja(v(520, 126, -6), (32, 2.4, 12), 1, 'tabla', 'mf', .5, giro(-6, 0, -20))]
    for cx in (142, 836):                                                    # dos bicicletas botadas
        for s in (-1, 1): P += [aro(v(cx + s * 24, 60, 8), 17, 1.8, 'negro', f'ru{cx}{s}', .4), aro(v(cx + s * 24, 60, 8), 15, .8, 'acero', f'rv{cx}{s}', .3)] + [cono(v(cx + s * 24, 60, 8), v(cx + s * 24 + 15 * C(a), 60 + 15 * S(a), 8), .4, .4, 'acero', f'rv{cx}{s}', .2) for a in np.linspace(0, TAU, 9)[:-1]]
        t = 'plast' if cx < 400 else 'amarillo2'; b = [(-24, 0), (-6, -2), (-10, 24), (18, 26), (24, 0)]; P += [cono(v(cx + b[i][0], 60 + b[i][1], 10), v(cx + b[j_][0], 60 + b[j_][1], 10), 1.7, 1.7, t, f'cu{cx}', .4) for i, j_ in ((0, 1), (1, 2), (2, 0), (1, 3), (2, 3), (3, 4))] + [cono(v(cx + 18, 86, 10), v(cx + 16, 96, 10), 1.6, 1.6, 'acero', f'cu{cx}', .4), cono(v(cx + 10, 97, 10), v(cx + 25, 95, 10), 1.8, 1.8, 'negro', f'ma{cx}', .4), cono(v(cx - 17, 89, 10), v(cx - 4, 89, 10), 2.8, 2, 'negro', f'as{cx}', .5)]
    vol_en(m, SIN(P), [(480, 46, 84), (142, 44, 46), (836, 44, 46)])
    def f(d, p, k):
        letra(d, p, k, 150, 214, 'NO', 34, '#ff5a7a', '#12142a', 2.2, 6); letra(d, p, k, 150, 180, 'MUERDAS', 20, '#8ef0c8', '#12142a', 2, 6); letra(d, p, k, 150, 154, 'PREGUNTA', 13, '#ffe066', '#12142a', 1.6, 6)
        letra(d, p, k, 810, 214, 'CLASES', 21, '#ffe066', '#12142a', 2, -5); letra(d, p, k, 810, 190, 'NO HAY', 17, '#ff5a7a', '#12142a', 1.8, -5); letra(d, p, k, 810, 164, 'HAMBRE SÍ', 15, '#8ef0c8', '#12142a', 1.8, -5)
        d.polygon([p(408, 236), p(552, 230), p(550, 196), p(410, 200)], fill=TIN); d.polygon([p(411, 233), p(549, 227), p(547, 199), p(413, 203)], fill='#f2ecdc'); letra(d, p, k, 480, 215.6, 'EN TOMA', 18, '#b5202b', '#f2ecdc', .3, 2)
        guirnalda(d, p, k, 240, 236, 392, 250, 20, 10); guirnalda(d, p, k, 572, 250, 724, 240, 14, 10); volantin(d, p, k, 356, 160, 18, 1, .4, 7); volantin(d, p, k, 612, 170, 18, 3, -.4, 7); volantin(d, p, k, 34, 176, 18, 0, .3, 7); manos(d, p, k, ((430, 176, 1.7, 7), (530, 172, 1.6, 7), (196, 128, 1.6, 6))); papeles(d, p, k, 28, 30)
    m.dibujo(f); return m.noche([(x, 262, 88, .74, (.72, .95, 1.35)) for x in (82, 247, 412, 578, 742, 908)], (.52, .52, .72))


def parque():
    """La última: huele a carbón. Banderines, ampolletas, el parque detrás de la reja y un puesto que alcanzó a prender la parrilla."""
    m = base(liso(['#4a2418', '#6d3a24', '#955634', '#c07a48', '#e6a868'], 71), piso(['#40302e', '#614a40', '#8c6c56', '#b8937069'[:7], '#dcbb92'], 14), '#2c1a1c', luz='#ffd98a', zocalo='#8c1622'); hueco(m, [(240, 392, 118, 262), (570, 722, 118, 262), (900, 1052, 118, 262), (84, 220, 122, 262)])
    r = np.random.RandomState(23); pt = [(x + o, y, w) for x, y, w in [(x, r.uniform(122, 168), r.uniform(18, 30)) for x in list(range(236, 400, 17)) + list(range(566, 730, 17)) + list(range(896, 1000, 17)) + list(range(0, 70, 17)) + list(range(84, 224, 20))] for o in (0,)]
    m.hojas(pt, 17, 31, .5, 'hoja'); P = [cono(v(x, 84, 0), v(x, 158, 0), 1.7, 1.7, 'fierro', 'rj', .3) for x in list(range(80, 226, 12)) + list(range(238, 396, 12)) + list(range(568, 728, 12)) + list(range(898, 1000, 12)) + list(range(0, 66, 12))] + [cono(v(x0, y, 0), v(x1, y, 0), 2, 2, 'fierro', 'rk', .4) for y in (100, 150) for x0, x1 in ((76, 394), (566, 728), (896, 1000), (-10, 66))]
    P += [caja(v(x, 170, -2), (10, 94, 9), 1.6, tablas('tablaroja', 200), f'p{x}', 1) for x in (232, 398, 562, 730, 892)]
    # el puesto del medio: mostrador, techo de ramas, la parrilla prendida
    P += [cono(v(480 + s * 70, 44, 6), v(480 + s * 70, 236, 6), 5, 4.4, 'tronco', f'pa{s}', 1) for s in (1, -1)] + [caja(v(480, 74, 4), (74, 26, 10), 1.4, tablas('tablablanca', 14, colores=['tablaroja', 'tablablanca', 'tablaazul']), 'mo', 1), caja(v(480, 102, 6), (80, 3, 15), 1.2, 'tabla', 'mt', 1), caja(v(456, 113, 4), (36, 7, 11), 3, 'fierro', 'pr', 1), caja(v(456, 121, 4), (35, 1.4, 11), .6, 'brasa', 'br', .4)]
    P += [cono(v(426 + i * 12, 125, 14), v(426 + i * 12, 125, -8), .8, .8, 'acero', f'an{i}', .2) for i in range(6)] + [elip(v(426 + i * 12, 126.5, z), (3.4, 3, 3.4), ('carne', 'verde', 'carne', 'lona2')[(i + j) % 4], f'ac{i}{j}', .5) for i in range(6) for j, z in enumerate((-4, 2, 8, 13))]
    for i, x in enumerate((506, 520, 534)): P += [rueda(v(x, 113, 8), 5, 8, 1, 'marmol', f'va{x}', .6, giro(0, 90, 0)), elip(v(x, 122.4, 8), (4.8, 3, 4.8), ('plast', 'marmol', 'plast')[i], f'vh{x}', .6)]
    P += [caja(v(810, 142, -8), (46, 66, 12), 2, tablas('tablaazul', 23), 'bo', 1), caja(v(810, 160, 5), (30, 24, 2), 1, 'tinta', 'bv', .4), caja(v(810, 130, 9), (36, 2.6, 7), 1, 'tabla', 'bm', .4)] + barriles() + mochila(330, 48, 4, 'azulm') + bolsa(300, 46, 6, 'camisa') + banca(645, 56, 44, 'plast', 4) + mochila(858, 44, 10, 'verdep')
    vol_en(m, SIN(P), [(480, 46, 86), (154, 46, 52), (645, 54, 46), (316, 46, 30), (820, 60, 54)])
    m.hojas([(x, 240 + r.normal(0, 4), 15) for x in range(404, 560, 13)], 17, 33, .7, 'hojav')
    def f(d, p, k):
        d.rounded_rectangle((*p(418, 222), *p(542, 188)), 4 * k, fill=TIN); d.rounded_rectangle((*p(421, 219), *p(539, 191)), 3 * k, fill='#b5202b'); letra(d, p, k, 480, 205, 'ANTICUCHOS', 14.5, '#ffe08a'); letra(d, p, k, 810, 222, 'BOLETERÍA', 11.5, '#fff6e2'); letra(d, p, k, 810, 160, 'VUELVO', 11, '#ffe08a', TIN, .4); letra(d, p, k, 810, 146, 'EL 20', 11, '#ffe08a', TIN, .4)
        guirnalda(d, p, k, 76, 256, 226, 250, 20, 11); guirnalda(d, p, k, 236, 256, 396, 256, 28, 12); guirnalda(d, p, k, 566, 256, 728, 256, 28, 12); guirnalda(d, p, k, 896, 256, 990, 236, 10, 7); guirnalda(d, p, k, 0, 236, 66, 256, 8, 5)
        volantin(d, p, k, 276, 184, 19, 0, .3, 8); volantin(d, p, k, 672, 188, 20, 1, -.4, 8); volantin(d, p, k, 150, 188, 18, 2, .5, 8); volantin(d, p, k, 26, 184, 18, 3, .2, 8); papeles(d, p, k, 31, 26, cols=('#e6dcc8', '#cf2446', '#2a4fb0', '#fff3da')); manos(d, p, k, ((790, 100, 1.6, 5), (842, 106, 1.6, 5)))
        for i in range(9): a = i * .9; x, y = 452 + 7 * S(a) + i * .7, 131 + i * 5; w = 3.6 + i * .5; d.ellipse((*p(x - w, y + w * .8), *p(x + w, y - w * .8)), fill=(214, 200, 206, max(10, 74 - i * 5)))
    m.dibujo(f)
    for x0, x1 in ((236, 396), (566, 728), (406, 556)): m = ampolletas(m, colgante(x0, x1, 250 if x0 != 406 else 236, 9, 9))
    m.brillo([(456, 122)], 30, (255, 130, 40), .5); return m.noche([(x, 256, 82, .74, (1.35, .92, .45)) for x in (0, 150, 316, 480, 647, 812, 960)] + [(456, 124, 44, .9, (1.5, .7, .25))], (.52, .44, .56))


def barriles():
    from piezas import barril, botella
    return barril(124, 40, 4, 19, 24, 'b1') + barril(176, 42, 2, 18, 23, 'b2') + botella(117, 64, 6) + botella(131, 64, 2, .9, 'tinto') + botella(176, 65, 4, 1., 'verde')


L1 = dict(baquedano=baquedano, ucatolica=ucatolica, slucia=slucia, uchile=uchile, moneda=moneda, heroes=heroes); L2 = dict(heroes2=heroes2, toesca=toesca, parque=parque)
if __name__ == '__main__':
    for n in sys.argv[1:-1] or [*L1, *L2]: m = {**L1, **L2}[n](); m.im.save(os.path.join(sys.argv[-1], f'an-{n}.png')); print(n, m.im.size, flush=True)
