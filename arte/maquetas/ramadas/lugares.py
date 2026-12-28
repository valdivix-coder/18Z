#!/usr/bin/env python3
"""Lo que hace reconocible al Parque O'Higgins (B145): la arena techada, la Elipse, la Cúpula, el Pueblito y la montaña rusa de los juegos.
Van detrás de las ramadas, con su propia profundidad. `python3 lugares.py <pieza>… <carpeta>`.
Es una interpretación provisional: la forma de cúpula de la arena y del teatro está confirmada; lo demás lo revisa el ilustrador con fotos (`arte/ENCARGO-7.md`)."""
from taller import *
from piezas import pano
E = 1.25


def letra(d, k, p, x, y, t, cuerpo, relleno='#ffe3a0', borde='#1a1020', grueso=1.4, fuente='bungee.ttf'):
    f = ImageFont.truetype(f'{RAIZ}/assets/{fuente}', int(cuerpo * k)); d.text(p(x, y), t, font=f, fill=relleno, anchor='mm', stroke_width=int(grueso * k), stroke_fill=borde)


def luces(m, P, r=1.8, col=('#ffe08a', '#ff7d6b'), cada=3):
    def f(d, p, k):
        for i, (x, y) in enumerate(P): q = p(x, y); e = r * k; d.ellipse((q[0] - e, q[1] - e, q[0] + e, q[1] + e), fill=col[0] if i % cada else col[1])
    return m.dibujo(f)


def gajos(c, n, paneles, mat='olla', junta=.62):
    """Material de una cúpula: gajos que suben al centro y anillos."""
    def m(p):
        q = p - c; a = np.arctan2(q[:, 2], q[:, 0]) / (2 * np.pi) * n; r = np.sqrt(q[:, 0] ** 2 + q[:, 2] ** 2) / paneles
        t = 1 + .06 * np.sin(np.floor(a) * 5.3 + np.floor(r) * 2.1); t[(np.abs(a - np.round(a)) < .045) | (np.abs(r - np.round(r)) < .05)] = junta; return mat, t.astype(F)
    return m


def tambor(y0, y1, r, mat, g):
    """Un cilindro parado, entre dos alturas."""
    return Prim(lambda p: np.maximum(np.sqrt(p[:, 0] ** 2 + p[:, 2] ** 2) - r, np.abs(p[:, 1] - (y0 + y1) / 2) - (y1 - y0) / 2) * .9, v(0, (y0 + y1) / 2, 0), r + y1 - y0, mat, g, 1)


DOMO = elip(v(0, 106, 0), (204, 84, 204), 'olla', 'x').d


def arena():
    """El recinto techado: un tambor de hormigón con pilares, y encima la cúpula baja. La función de hoy se suspendió."""
    m = Marco(-236, -6, 236, 214, 1.5); P = [tambor(-4, 8, 216, 'concreto', 'zo'), tambor(0, 106, 186, 'tablaazul', 'ta')]
    aleros = [tambor(102, 114, 214, 'concreto', 'al'), tambor(48, 55, 198, 'concreto', 'an')]
    cupula = Prim(lambda p: np.maximum(DOMO(p), 110 - p[:, 1]), v(0, 130, 0), 210, gajos(v(0, 106, 0), 40, 46), 'cu', 1)
    pilares = []
    for i in range(24):
        a = (i + .5) * np.pi / 12
        if np.sin(a) < -.15: continue
        q = v(np.cos(a), 0, np.sin(a)); pilares.append(cono(q * 212 + v(0, 0, 0), q * 199 + v(0, 106, 0), 6, 7.5, 'concreto', f'pi{i}', 1))
    P += [*aleros, cupula, elip(v(0, 190, 0), (20, 7, 20), 'concreto', 'tapa', 1), caja(v(0, 74, 206), (104, 24, 5), 2, 'tinta', 'pan', 1), caja(v(0, 23, 200), (62, 22, 12), 1.5, 'tablaazul', 'ent', 1)]
    m.vol(SIN(P))
    def f(d, p, k):
        d.rectangle((*p(-98, 93), *p(98, 55)), fill='#1a0d33'); letra(d, k, p, 0, 82, 'HOY: LA FIESTA DEL 18', 12.6, '#ffd75e', '#3a1230', .6); letra(d, k, p, 0, 65, 'FUNCIÓN SUSPENDIDA', 13.4, '#ff6a5a', '#3a0a18', .6)
        for i in range(4): d.rectangle((*p(-50 + i * 26, 38), *p(-28 + i * 26, 2)), fill='#ffe2a0' if i != 2 else '#2a1a30', outline='#120a1c', width=int(1.6 * k))
        for i in range(-6, 7):
            if abs(i) < 4: continue
            for y in (28, 78): d.rectangle((*p(i * 27 - 8, y + 11), *p(i * 27 + 8, y - 11)), fill=['#ffcf7a', '#4a2f5c', '#e8955a'][(i + y) % 3])
    m.dibujo(f); m.noche([(0, 74, 90, .75, (1.15, .7, .8)), (0, 16, 70, .8), (-150, 40, 60, .35), (150, 40, 60, .35), (0, 200, 150, .3, (.9, .8, 1.2))], (.42, .37, .70))
    L = [(204 * np.cos(a), 108 + 84 * np.sin(a) * .98) for a in np.linspace(.06, np.pi - .06, 25)]; luces(m, L, 1.9, ('#fff2c8', '#ff9a6b'), 4); return m.brillo(L, 9, a=.45).brillo([(0, 74)], 90, (255, 120, 90), .16)


def cupula():
    """El teatro La Cúpula: media esfera blanca de paneles, con una entrada de luces y banderines de circo."""
    m = Marco(-206, -6, 206, 268, 1.25); c = v(0, 18, 0); R = 184
    def triangulos(p):
        q = p - c; a = np.arctan2(q[:, 2], q[:, 0]) / (2 * np.pi) * 28; h = np.arcsin(np.clip(q[:, 1] / R, 0, 1)) / (np.pi / 2) * 8; f = np.floor(h); u = a + (f % 2) * .5; w = h - f
        t = 1 + .1 * np.sin(np.floor(u) * 4.7 + f * 2.9); j = np.minimum(np.abs(u - np.floor(u) - w / 2), np.abs(u - np.floor(u) - 1 + w / 2)); t[(w < .07) | (j < .05)] = .58; return 'tablablanca', t.astype(F)
    P = [Prim(lambda p: np.maximum(np.sqrt(((p - c) ** 2).sum(1)) - R, 14 - p[:, 1]), c, R + 2, triangulos, 'cu', 1), tambor(-4, 13, 192, 'concreto', 'zo')]
    P += [caja(v(0, 40, 176), (74, 42, 16), 3, 'tablaroja', 'en', 1), caja(v(0, 90, 184), (88, 16, 9), 3, 'tablaazul', 'mar', 1), caja(v(0, 33, 192), (58, 33, 3), 1, 'tinta', 'hue', 1)]
    P += [cono(v(s * 80, 0, 192), v(s * 80, 76, 192), 5, 5, 'bronce', f'co{s}', 1) for s in (1, -1)] + [cono(v(0, 200, 0), v(0, 256, 0), 2.6, 2, 'fierro', 'ma', 1)]
    m.vol(SIN(P))
    def f(d, p, k):
        letra(d, k, p, 0, 90, 'LA CÚPULA', 17.5, '#fff2cf', '#7a1220', 1.4)
        for i, x in enumerate((-42, -14, 14, 42)): d.rectangle((*p(x - 11, 58), *p(x + 11, 2)), fill=['#ffdf9a', '#ffcf7a', '#3b1c33', '#ffdf9a'][i], outline='#1a0c1c', width=int(1.6 * k))
        d.polygon([p(1, 256), p(1, 236), p(38, 246)], fill='#d23046', outline='#160a18')
        for s in (1, -1):                                              # banderines desde la punta hasta el borde
            for i in range(11):
                t = (i + .5) / 11; x = s * t * 172; y = 204 - 26 * 4 * t * (1 - t) * .16 - t * t * 118 + 8; e = 8.5; d.polygon([p(x - e, y), p(x + e, y - s * 6 * t), p(x, y - 17)], fill=['#cf2446', '#ffcf61', '#2a4fb0'][i % 3], outline='#160a18')
    m.dibujo(f); m.noche([(0, 40, 80, 1.1), (0, 92, 60, .6), (-110, 110, 90, .3, (1.1, .8, 1.1)), (110, 110, 90, .3, (1.1, .8, 1.1))], (.43, .38, .72))
    L = [(x, 107) for x in range(-84, 85, 14)] + [(x, 74) for x in range(-84, 85, 14)]; luces(m, L, 2.2); return m.brillo(L, 11, a=.5).brillo([(0, 30)], 70, a=.25)


def elipse():
    """La Elipse: la tribuna de la Parada Militar, vacía, con los mástiles y las banderas."""
    m = Marco(-262, -6, 318, 262, 1.25); P = []
    for i in range(7): P.append(caja(v(0, 9 + i * 10, 40 - i * 13), (214 - i * 3, 5.4, 12), 1, 'concreto' if i % 2 else 'tablablanca', f'g{i}', 1))
    P += [caja(v(0, 6, 60), (230, 7, 10), 1.5, 'concreto', 'zo', 1), caja(v(0, 74, -52), (206, 66, 4), 1, 'tablaazul', 'fo', 1)]
    P += [cono(v(x, 0, 52), v(x, 142, 40), 4.6, 4.2, 'olla', f'c{x}', 1) for x in (-196, -98, 0, 98, 196)] + [caja(v(0, 148, 0), (226, 5, 62), 2.4, 'olla', 'te', 1), caja(v(0, 143, 62), (228, 12, 3), 1.6, 'tablaroja', 'fr', 1)]
    P += [cono(v(x, 0, 66), v(x, 252, 66), 2.8, 2, 'olla', f'm{x}', 1) for x in (-240, -147, 147, 240)]
    m.vol(SIN(P))
    def f(d, p, k):
        letra(d, k, p, 0, 143, 'LA ELIPSE', 17, '#fff2cf', '#5a0a16', 1.)
        for j, x in enumerate((-240, -147, 147, 240)):                 # la bandera cuelga con dos ondas: la noche casi no tiene viento
            n = 16; W = 66; H = 42; Y = lambda u, w: 248 - w * H - 7 * np.sin(u * 5.2 + j) * u - u * u * 9; X = lambda u: x + 2 * np.sign(W) + W * u
            def franja(u0, u1, w0, w1, c): U = np.linspace(u0, u1, n); d.polygon([p(X(u), Y(u, w0)) for u in U] + [p(X(u), Y(u, w1)) for u in U[::-1]], fill=c)
            franja(0, 1, -.03, 1.03, '#120a18'); franja(.02, .98, .02, .5, '#f3ebe4'); franja(.02, .98, .5, .98, '#c9203a'); franja(.02, .34, .02, .5, '#2446a6')
            cx, cy = X(.18), Y(.18, .26); d.polygon([p(cx + np.cos(a) * r * 1., cy + np.sin(a) * r) for i in range(10) for a, r in [(np.pi / 2 + i * np.pi / 5, 6.6 if i % 2 == 0 else 2.7)]], fill='#ffffff')
        d.polygon([p(-54, 124), p(54, 121), p(52, 84), p(-52, 88)], fill='#efe2cc', outline='#160a18')       # un lienzo al medio, a medio soltar
        letra(d, k, p, 0, 112, 'DESFILE', 14, '#8d1630', '#efe2cc', 0); letra(d, k, p, 0, 97, 'SUSPENDIDO', 12.6, '#8d1630', '#efe2cc', 0)
    m.dibujo(f); return m.noche([(0, 130, 120, .5), (-196, 60, 70, .3), (196, 60, 70, .3), (0, 20, 160, .25), (-190, 235, 80, .35, (1, .9, 1)), (190, 235, 80, .35, (1, .9, 1))], (.42, .37, .7))


def pueblito():
    """El Pueblito: casas de adobe con tejas, corredor y puertas de color."""
    m = Marco(-286, -6, 286, 206, 1.4); P = []; T = []
    casas = [(-172, 84, 96, 'tablaazul'), (0, 92, 112, 'tablaroja'), (174, 82, 94, 'verde')]
    adobe = lambda p: ('tablablanca', (1 - .1 * np.clip(ruido(p, .09, 2), 0, 1) - .16 * (p[:, 1] < 20)).astype(F))
    for i, (x, w, h, col) in enumerate(casas):
        P += [caja(v(x, h / 2, -30), (w, h / 2 + 2, 30), 2, adobe, f'mu{i}', 1), caja(v(x, 9, 1), (w + .6, 9, 1.6), .8, 'tablaazul' if i != 1 else 'ladrillo', f'zo{i}', 1)]
        for lado in (1,):
            R = giro(0, 34, 0); teja = lambda p, x=x: ('ladrillo', (.74 + .34 * np.abs(np.sin((p[:, 0] - x) * np.pi / 11.)) - .3 * (np.abs((p[:, 1] * 1.6) % 17) < 2.2)).astype(F))
            P.append(caja(v(x, h + 27, 2), (w + 13, 3.6, 52), 2, teja, f'te{i}', 1, R=R))
        P += [cono(v(x - w - 10, h + 54, -38), v(x + w + 10, h + 54, -38), 6, 6, 'ladrillo', f'cu{i}', 1), caja(v(x, h - 2, 42), (w + 10, 3, 3), 1, 'tronco', f'vi{i}', 1)]
        P += [cono(v(x + s * (w - 2), 0, 42), v(x + s * (w - 2), h - 4, 42), 4.2, 3.6, 'tronco', f'pi{i}{s}', 1) for s in (-1, -.33, .33, 1)]
        P += [caja(v(x + (-24 if i % 2 else 22), 33, 2), (15, 33, 2), 1, tablas(col if col != 'verde' else 'tablavieja', 7), f'pu{i}', 1)]
    m.vol(SIN(P))
    def f(d, p, k):
        for i, (x, w, h, col) in enumerate(casas):
            for dx in ((30, 62) if i % 2 else (-58, -26)):
                X = x + dx * .8; d.rectangle((*p(X - 12, 62), *p(X + 12, 32)), fill='#ffcf7a', outline='#2a1410', width=int(2 * k))
                for q in (-4, 4): d.line((*p(X + q, 62), *p(X + q, 32)), fill='#2a1410', width=int(1.2 * k))
        d.rounded_rectangle((*p(-66, 104), *p(66, 80)), 3 * k, fill='#4a2a18', outline='#140a10', width=int(2 * k)); letra(d, k, p, 0, 92, 'EL PUEBLITO', 15.5, '#ffe3a0', '#1a0c10', 1.)
        for x, t, w in ((-172, 'ARTESANÍA', 46), (174, 'MOTE CON HUESILLO', 74)): d.rounded_rectangle((*p(x - w, 90), *p(x + w, 73)), 2 * k, fill='#5a3420', outline='#140a10', width=int(1.6 * k)); letra(d, k, p, x, 81.4, t, 10, '#ffe3a0', '#1a0c10', .7)
    m.dibujo(f); L = [(x, 78 + (4 if abs(x) < 95 else 0)) for x in range(-246, 250, 41)]; m.noche([(x, 50, 70, .85) for x in (-190, -20, 150)] + [(0, 92, 50, .5)], (.42, .36, .68)); luces(m, L, 2.6, ('#ffe6a4', '#ffe6a4')); return m.brillo(L, 15, a=.5)


def montana():
    """La montaña rusa de los juegos, detenida con el carro a medio subir."""
    m = Marco(-236, -4, 236, 252, 1.1); X = np.linspace(-226, 226, 60); alto = lambda x: 96 + 78 * np.sin((x + 60) / 58.) * np.clip((x + 260) / 200, .3, 1) + 34 * np.sin(x / 31. + 1)
    Y = np.array([max(26, alto(x)) for x in X]); P = []
    for i in range(0, 60, 3):
        for z in (8, -8): P.append(cono(v(X[i], 0, z), v(X[i], Y[i], z), 1.7, 1.5, 'tablablanca', f'c{z}', .8))
        if i + 3 < 60:
            h = min(Y[i], Y[i + 3]); n = max(1, int(h // 32))
            for j in range(n): a, b = h * j / n, h * (j + 1) / n; P.append(cono(v(X[i], a if j % 2 else b, 8), v(X[i + 3], b if j % 2 else a, 8), 1., 1., 'tablablanca', 'cx', .5)); P.append(cono(v(X[i], b, 8), v(X[i + 3], b, 8), 1., 1., 'tablablanca', 'cx', .5))
    for i in range(59):
        for z in (9, -9): P.append(cono(v(X[i], Y[i] + 3, z), v(X[i + 1], Y[i + 1] + 3, z), 2.6, 2.6, 'tablaroja', f'r{z}', 1))
    j = 33
    for q in range(4):
        i = j + q * 3; a = np.arctan2(Y[i + 1] - Y[i - 1], X[i + 1] - X[i - 1]); P.append(caja(v(X[i], Y[i] + 13, 0), (9.6, 7, 10), 3, ['bronce', 'tablaazul', 'tablaroja', 'tablaazul'][q], f'ca{q}', 1, R=giro(0, 0, np.degrees(a))))
    m.vol(SIN(P)); L = [(X[i], Y[i] - 3) for i in range(0, 60, 2)]; m.noche([(-120, 90, 110, .35), (100, 120, 110, .4)], (.40, .34, .70)); luces(m, L, 1.9); return m.brillo(L, 9, a=.45)


# ---------- carteles ----------
# Nombre de cada ramada: va colgado del techo. (texto, medio ancho, tablas, letras). Se escriben derechos aunque la ramada vaya invertida.
NOMBRES = dict(replica=('LA RÉPLICA', 70, 'tablaazul', '#ffe08a'), mordida=('DOÑA MORDIDA', 84, 'tablaroja', '#fff2cf'), trago=('EL ÚLTIMO TRAGO', 96, 'tabla', '#ffe3a0'),
               cometa=('DON COMETA', 74, 'tablablanca', '#a5142c'), vegano=('ANTICUCHOS EL VEGANO', 116, 'tabla', '#ffd75e'), emboque=('TROMPOS Y EMBOQUES', 108, 'tablaazul', '#fff2cf'),
               cacho=('CHICHA EN CACHO', 98, 'tablaroja', '#ffe08a'), choripan=('LA CHORIPANERA', 90, 'tablablanca', '#1d3a86'))


def nombre(n):
    t, w, mat, col = NOMBRES[n]; m = Marco(-124, -20, 124, 34, 1.6); osc = '#1a0c12' if mat != 'tablablanca' else '#fff6e2'
    P = [caja(v(0, 0, 0), (w, 15, 3), 1.6, tablas(mat, 10, 1), 'ta', 1), caja(v(0, 0, -1), (w + 2.6, 17.4, 2.4), 1.6, 'tronco', 'ma', 1)] + [cono(v(s * w * .72, 14, 0), v(s * w * .7, 32, -4), 1.1, 1.1, 'saco', f'c{s}', .6) for s in (1, -1)]
    m.vol(SIN(P, lambda p: .2 * ruido(p, .6, 1)))
    m.dibujo(lambda d, p, k: letra(d, k, p, 0, 0, t, 17.5, col, osc, 1.1)); return m.noche([(-w * .5, 12, 50, .7), (w * .5, 12, 50, .7)], (.6, .52, .8))


def pizarra(lineas, x=44):
    """Una pizarra de caballete: los precios y la letra chica."""
    m = Marco(-58, -5, 58, 92, 1.8); P = [caja(v(0, 46, 0), (x, 33, 2.4), 1.4, 'tabla', 'ma', 1), caja(v(0, 46, 2), (x - 4.6, 28.6, 1.6), .8, 'tinta', 'pi', 1)] + [cono(v(s * (x - 3), 82, -1), v(s * (x + 5), 0, 3), 2.6, 2.6, 'tabla', f'p{s}', 1) for s in (1, -1)] + [cono(v(s * 20, 70, -6), v(s * 22, 2, -26), 2.2, 2.2, 'tronco', f'q{s}', 1) for s in (1, -1)]
    m.vol(SIN(P))
    def f(d, p, k):
        n = len(lineas)
        for i, (t, c, col) in enumerate(lineas): letra(d, k, p, 0, 46 + (n - 1) * 6.4 - i * 12.8, t, c, col, '#0c0810', 0)
    m.dibujo(f); return m.noche([(0, 70, 60, .8)], (.66, .58, .84))


def senal():
    """El letrero municipal: hacia dónde queda cada cosa."""
    m = Marco(-66, -5, 66, 156, 1.7); P = [cono(v(0, -2, -3), v(0, 150, -3), 3.6, 3.4, 'olla', 'po', 1)]; T = ['ELIPSE', 'LA CÚPULA', 'EL PUEBLITO', 'FONDAS']
    for i in range(4): P.append(caja(v(4, 136 - i * 21, 1), (52, 8.8, 1.8), 1.2, 'verde' if i < 3 else 'tablaroja', f's{i}', 1))
    m.vol(SIN(P))
    def f(d, p, k):
        for i, t in enumerate(T): y = 136 - i * 21; letra(d, k, p, -2, y, t, 10.6, '#fff6e2', '#0c1a14', .3); d.polygon([p(43, y + 5), p(43, y - 5), p(52, y)], fill='#fff6e2')
    m.dibujo(f); return m.noche([(0, 110, 60, .6)], (.72, .64, .86))


def aviso(lineas, col='#efe2cc', tinta='#2a1420', w=46):
    """Un papel pegado en la reja."""
    m = Marco(-56, -4, 56, 66, 1.8)
    def f(d, p, k):
        h = len(lineas) * 11 + 8; y0 = 58; d.polygon([p(-w + 1.6, y0 - 2), p(w + 2, y0 - 4), p(w, y0 - h - 3), p(-w + 2, y0 - h)], fill='#0c081499'); d.polygon([p(-w, y0), p(w, y0 - 1.6), p(w - 1.4, y0 - h), p(-w + 1, y0 - h + 1.4)], fill=col, outline='#160a18')
        for i, (t, c) in enumerate(lineas): letra(d, k, p, 0, y0 - 9.6 - i * 11, t, c, tinta, col, 0)
        for x in (-w + 4, w - 4): d.rectangle((*p(x - 5, y0 + 2), *p(x + 5, y0 - 3)), fill='#d9b45ecc')
    m.dibujo(f); return m.noche([(0, 40, 60, .45)], (.74, .66, .88))


def bano():
    """Un baño químico. Alguien entró antes de que empezara todo."""
    m = Marco(-40, -5, 40, 150, 1.6); P = [caja(v(0, 66, 0), (30, 66, 24), 3, 'tablaazul', 'cu', 1), caja(v(0, 137, 0), (33, 6, 27), 4, 'tablablanca', 'te', 1), caja(v(0, 3, 0), (33, 4, 27), 1.5, 'fierro', 'ba', 1), caja(v(0, 62, 24), (22, 52, 1.6), 1.4, 'tablablanca', 'pu', 1), caja(v(16, 60, 26), (2.4, 5, 1.6), .8, 'fierro', 'ma', 1)]
    m.vol(SIN(P))
    def f(d, p, k):
        letra(d, k, p, 0, 124, 'BAÑO $500', 9.6, '#fff2cf', '#0b1238', .8); d.rectangle((*p(-15, 98), *p(15, 84)), fill='#a5142c', outline='#160a18'); letra(d, k, p, 0, 91, 'OCUPADO', 6.4, '#fff2cf', '#a5142c', 0)
        letra(d, k, p, 0, 74, 'DESDE', 7.4, '#7a2030', '#e8ddcd', 0); letra(d, k, p, 0, 65, 'EL 17', 9, '#7a2030', '#e8ddcd', 0)
        for x, y in ((-10, 40), (-6, 43), (-2, 43.5), (2, 42)): d.line((*p(x, y), *p(x + 1.4, y - 13)), fill='#5f8f3a', width=int(1.7 * k))     # los rasguños los hizo desde adentro
    m.dibujo(f); return m.noche([(0, 124, 50, .5)], (.6, .54, .82))


Y_, B_ = '#ffd75e', '#f4ecdf'
CARTELES = {**{'n-' + n: (lambda n=n: nombre(n)) for n in NOMBRES}, 'senal': senal, 'bano': bano,
            'z-terremoto': lambda: pizarra([('TERREMOTO', 11, Y_), ('$4.000', 11, B_), ('RÉPLICA $2.500', 8, B_), ('LEVANTARTE: GRATIS', 6, '#ff9a8a')]),
            'z-pino': lambda: pizarra([('EMPANADAS', 11, Y_), ('DE PINO $2.500', 8, B_), ('¿QUÉ PINO?', 9.4, '#ff9a8a'), ('NO PREGUNTE', 8.4, B_)]),
            'z-fia': lambda: pizarra([('HOY NO SE FÍA', 8.6, B_), ('MAÑANA SÍ', 11, Y_), ('SI HAY MAÑANA', 8, '#ff9a8a')]),
            'z-hilo': lambda: pizarra([('SIN HILO CURADO', 7.6, Y_), ('EL CURADO', 9.6, B_), ('ES MI COMPADRE', 7.8, B_)]),
            'z-choripan': lambda: pizarra([('CHORIPÁN', 12, Y_), ('$1.500', 11, B_), ('CON DEDO: $1.200', 7, '#ff9a8a')]),
            'p-marido': lambda: aviso([('SE PERDIÓ', 11), ('MI MARIDO', 11), ('RESPONDE A «GUATÓN»', 6.8), ('NO SE ACERQUE', 8)]),
            'p-muertos': lambda: aviso([('PROHIBIDO', 11), ('ENTRAR CON', 9), ('BOTELLAS, PERROS', 7.6), ('O MUERTOS', 11)], '#f0c64f')}


PIEZAS = dict(arena=arena, cupula=cupula, elipse=elipse, pueblito=pueblito, montana=montana, **CARTELES)
if __name__ == '__main__':
    dest = sys.argv[-1]
    for n in sys.argv[1:-1] or list(PIEZAS): m = PIEZAS[n](); m.im.save(os.path.join(dest, n + '.png')); print(n, m.im.size, m.r)
