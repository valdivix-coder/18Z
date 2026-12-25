#!/usr/bin/env python3
"""Pinta las hojas de los aliados: el bailarín (F03) y los chinchineros (F04), con el mismo pintor de las láminas.

    python3 aliados.py muestra salida.png bailarin|padre|hijo    mira los cuadros
    python3 aliados.py juego [bailarin|chinchineros]             escribe assets/bailarin-02.webp, assets/chinchineros-01.webp y game/cuadros.js

Dos puntos por unidad, como las hojas de los luchadores. Cada cuadro se recorta a su tinta; el origen queda en los pies.
"""
import copy, json, math, os, sys
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import figuras
from figuras import RAIZ, humano, BAILARIN, mascara, chinchinero
from pintor import pinta, giro, v, cono, rueda, rampa

ESC = 2.
rampa('camisa2', ['#4b4a5e', '#8b8a9e', '#c4c3cf', '#eceaec', '#ffffff'], .1)
CHICO = .64                                                                                       # el hijo mide dos tercios del padre
S, C = math.sin, math.cos
TAU = 2 * math.pi
MANO = lambda x, y, z, codo, m='abierta', palma=(0, 0, 1), sube=0: dict(a=(x, y, z), codo=codo, palma=palma, m=m, sube=sube)


def baile(f, brio=1.):
    """El meneo: la cadera dibuja un ocho y el cuerpo pasa de medio lado a perfil, que es donde más se nota."""
    s, c = S(f), C(f); per = .5 + .5 * S(f - .6)
    return dict(mundo=(26 + 40 * per, 0, 0), pelvis=(6.5 * s * brio, 68 - 2.6 * abs(c), -2 - 9 * per), torax=(-3.5 * s, 98 - 1.5 * abs(c), 3 + 3 * per), rp=(0, 6 + 20 * per, 9 * s * brio), rc=(0, 4 + 10 * per, -7 * s),
                rh=(-10 - 16 * per, -4, 5 * s), cab=(0, 28.6, 2 + 3 * per),
                der=(MANO(23 + 3 * s, 112 + 19 * s, 15 + 4 * c, (1, -.5, -.3), sube=2 + 2 * s), (.3, 0, 1), (13, 6 + 2.5 * max(0, s), 4 - 5 * per), 0, (.3, 0, 1)),
                izq=(MANO(-23 + 3 * s, 112 - 19 * s, 15 - 4 * c, (-1, -.5, -.3), sube=2 - 2 * s), (-.3, 0, 1), (-13, 6 + 2.5 * max(0, -s), -2 + 5 * per), 0, (-.35, 0, 1)))


def camina(f):
    s, c = S(f), C(f)
    pie = lambda a: (6 + 9 * max(0, S(a)), 15 * C(a))
    (yd, zd), (yi, zi) = pie(f), pie(f + math.pi)
    return dict(mundo=(64, 0, 0), pelvis=(2.5 * s, 68 - 1.6 * C(2 * f), -5), torax=(-1.5 * s, 97 - 1.4 * C(2 * f), 5), rp=(0, 16, 5 * s), rc=(7 * c, 11, -4 * s), rh=(-14, -4, 0), cab=(0, 28.4, 4),
                der=(MANO(17, 92 - 5 * s, 4 - 17 * c, (.5, 0, -1), 'puno'), (.1, 0, 1), (7, yd, zd), 0, (.1, 0, 1)), izq=(MANO(-17, 92 + 5 * s, 4 + 17 * c, (-.5, 0, -1), 'puno'), (-.1, 0, 1), (-7, yi, zi), 0, (-.1, 0, 1)))


def caderazo(k):
    """0 toma vuelo, 1 pega, 2 sostiene, 3 vuelve. Da la espalda al blanco: el golpe sale hacia la derecha."""
    z, pit, yaw, y = [(5, -6, -40, 70), (-19, 34, -72, 65), (-15, 30, -66, 66), (-6, 14, -40, 68)][k]
    return dict(mundo=(yaw, 0, 0), pelvis=(0, y, z), torax=(0, 95 - (4 if k in (1, 2) else 0), 7 if k else -2), rp=(0, pit, 0), rc=(0, pit * .75, 0), rh=(30, -10, 0), cab=(0, 28, 5 if k else 1),
                der=(MANO(17, [104, 122, 120, 110][k], [10, 30, 27, 18][k], (.8, -.7, .2), 'puno'), (.1, 0, 1), (9, 6, 11), 0, (0, 0, 1)), izq=(MANO(-16, [100, 116, 114, 106][k], [6, 32, 28, 18][k], (-.8, -.7, 0), 'puno'), (0, 0, 1), (-10, 6, -7), 0, (0, 0, 1)))


def poste(i, n):
    """Una vuelta entera agarrado del poste, con el cuerpo estirado como bandera. El poste pasa por el origen y las dos manos lo toman, siempre."""
    r = TAU * i / n; ro = 74 + 5 * S(r); Z = giro(0, 0, ro); en = np.array([87., 112 + 4 * S(2 * r), 0]); toma = lambda y: tuple(float(q) for q in Z.T @ (np.array([1.5, y, 4.]) - en))
    x = en[0]; ti = 12 * S(r + .6)                                                                    # las piernas tijeretean mientras gira
    return dict(mundo=(360. * i / n, 0, ro), en=(x * C(r), float(en[1]), -x * S(r)), pelvis=(0, 0, 0), torax=(-4, 30, 0), rp=(0, 0, 6), rc=(0, 0, 8), rh=(-12, 4, -34), cab=(-1, 28, 2),
                der=(dict(a=toma(146), codo=(1, -.2, .2), palma=(0, 0, 1), sube=4), (.6, 0, 1), (20 + ti, -56, 4), 0, (.3, -1, .4)), izq=(dict(a=toma(86), codo=(-1, 0, .2), palma=(0, 0, 1), sube=3), (-.3, 0, 1), (-7 - ti, -64, 2), 0, (0, -1, .4)), punta=1)


def mortal(i):
    """El mortal hacia atrás, en ocho: toma impulso, se estira, se hace bola boca abajo y cae abriéndose. Gira alrededor de la cintura; la altura la pone el juego."""
    a, y, t, br, pi, ab = [(0, 50, 24, (24, 62, -26), (9, 6, 6), 0), (24, 72, -10, (18, 158, -14), (8, 8, -6), 0), (78, 66, -14, (17, 146, -20), (8, 24, 6), .4), (132, 52, 34, (12, 52, 24), (8, 30, 12), 1), (184, 50, 44, (12, 46, 24), (8, 30, 10), 1),
                           (236, 52, 36, (12, 50, 24), (8, 29, 10), 1), (292, 64, 4, (22, 122, 12), (9, 14, 14), .4), (338, 70, 8, (30, 128, 14), (11, 8, 12), 0)][i]
    q = dict(mundo=(62, -a, 0), pelvis=(0, y, -6), torax=(0, y + 27 - (3 if ab else 0), -6 + t * .45), rp=(0, t, 0), rc=(0, t * 1.1, 0), rh=(-8, (-18 if i in (1, 2) else 6), 0), cab=(0, 27.5, 3),
             der=(MANO(br[0], br[1], br[2], (1, -.1, -.3), 'puno' if ab == 1 else 'abierta', sube=3 if br[1] > 110 else 0), (.2, .5 * ab, 1), pi, 0, (.1, -.4 * ab, 1)), izq=(MANO(-br[0], br[1] - 3, br[2], (-1, -.1, -.3), 'puno' if ab == 1 else 'abierta', sube=3 if br[1] > 110 else 0), (-.2, .5 * ab, 1), (-pi[0], pi[1], pi[2] - 4), 0, (-.1, -.4 * ab, 1)), punta=1 if i else 0)
    if i: G = giro(*q['mundo']); q['en'] = tuple(float(u) for u in np.array([0, 72., 0]) - G @ np.array([0, y + 8., 0]))
    return q


rampa('tubo', ['#1a1b2b', '#3d4460', '#727b99', '#aeb6cc', '#f4f7ff'], .8, 16); rampa('disco', ['#4d0712', '#8a0f1d', '#c61e2c', '#e8453f', '#ff8f78'], .3, 18)


def fierro(ss=2):
    """El poste con su disco PARE. Cae del cielo, se clava y ahí se agarra. El origen, en el suelo."""
    P = [cono(v(0, -2, 0), v(0, 262, 0), 4.2, 3.9, 'tubo', 't', .6), rueda(v(0, 2, 0), 17, 3, 1.4, 'tubo', 'b', 1, giro(0, 90, 0)), rueda(v(0, 252, 5), 27.5, 1.6, .8, 'camisa2', 'd', .4), rueda(v(0, 252, 6.4), 25, 1.2, .6, 'disco', 'e', .4)] + [rueda(v(0, y, 8), 2, .8, .4, 'tubo', f'p{y}', .3) for y in (236, 268)]
    corta = lambda q, r_: setattr(q, 'd', (lambda d0: lambda p: np.maximum(d0(p), np.max([np.abs((p[:, 0]) * np.cos(a) + (p[:, 1] - 252) * np.sin(a)) for a in np.arange(4) * np.pi / 4], 0) - r_))(q.d)); corta(P[2], 25.6); corta(P[3], 23)
    for q in P: q.rel = 0
    r = (-34, -6, 34, 286); im = pinta(P, *r, ESC, ss); f = ImageFont.truetype(RAIZ + '/assets/bungee.ttf', int(15.5 * ESC)); d = ImageDraw.Draw(im); d.text(((0 - r[0]) * ESC, (r[3] - 252) * ESC), 'PARE', font=f, fill='#fff6ea', anchor='mm', stroke_width=1, stroke_fill='#4d0712')
    b = im.getbbox(); return 'fierro', im.crop(b), (r[0] + b[0] / ESC, r[3] - b[1] / ESC)


def cuerda(k):
    """Baja por la soga: las dos manos arriba y las piernas enganchadas. La soga pasa por x = 0."""
    return dict(mundo=(38, 0, 0), pelvis=(-3, 70, -7), torax=(-2, 101, -8), rp=(0, -6, 4), rc=(0, -4, -3), rh=(6 - 20 * k, 10, 0), cab=(-2, 28, 1),
                der=(MANO(3, 152 - 12 * k, 3, (1, -.2, .2), 'puno', sube=5), (.6, 0, 1), (8, 24 + 6 * k, 10), 0, (.2, -.8, .5)), izq=(MANO(-2, 140 + 12 * k, 4, (-1, -.2, .2), 'puno', sube=4), (-.6, 0, 1), (-6, 30 - 4 * k, 6), 0, (-.1, -.8, .5)), punta=1)


BOLA = dict(mundo=(66, 0, 0), en=(0, 24, 0), pelvis=(0, 44, -10), torax=(0, 66, 5), rp=(0, 50, 0), rc=(0, 62, 0), rh=(0, 40, 0), cab=(0, 25, 8),
            der=(MANO(11, 40, 23, (1, .2, -.3), 'puno'), (.2, 1, .7), (8, 25, 7), 0, (0, -.5, 1)), izq=(MANO(-11, 40, 23, (-1, .2, -.3), 'puno'), (-.2, 1, .7), (-8, 25, 7), 0, (0, -.5, 1)), punta=1)
CAE = dict(mundo=(40, 0, 0), pelvis=(0, 47, -8), torax=(0, 74, 6), rp=(0, 26, 0), rc=(0, 24, 0), rh=(-10, -14, 0), cab=(0, 28, 5),
           der=(MANO(25, 60, 20, (1, 0, -.5)), (.8, 0, 1), (17, 6, 4), 0, (.5, 0, 1)), izq=(MANO(-29, 92, -10, (-1, -.2, -.4)), (-.8, 0, 1), (-17, 6, -2), 0, (-.5, 0, 1)))

BAILA = [('baile%d' % i, baile(TAU * i / 8)) for i in range(8)] + [('camina%d' % i, camina(TAU * i / 6)) for i in range(6)] + [('cadera%d' % i, caderazo(i)) for i in range(4)] \
    + [('poste%d' % i, poste(i, 8)) for i in range(8)] + [('mortal%d' % i, mortal(i)) for i in range(8)] + [('cuerda%d' % i, cuerda(i)) for i in range(2)] + [('bola0', BOLA), ('cae0', CAE), ('pose0', figuras.POSES['frente'])]


def toca(f, hijo):
    """Un compás: el pie tira del cordel y abre los platillos; la maza y la varilla se turnan sobre el bombo."""
    s, c = S(f), C(f); a, b = (30, 128, 6), (-31, 100, 12)
    if hijo: a, b = (29, 104, 14), (-30, 130, 4)
    q = dict(mundo=((54 if hijo else 58) + 10 * s, 0, 0), pelvis=(2.5 * s, 80 - 2.4 * abs(s), 0), torax=(1 - 2 * s, 110 - 2.4 * abs(s), 9), rp=(0, 6, 4 * s), rc=(5 * s, 14 + 3 * c, -4 * s), rh=(-14, -6 + 5 * c, 4 * s),
             der=(dict(a=(a[0], a[1] + 9 * s, a[2]), codo=(1, -.6, -.3), palma=(0, 0, 1)), (.4, 0, 1), (16, 7 + 15 * max(0, s), 14 - 6 * max(0, s)), 0, (.3, 0, 1)),
             izq=(dict(a=(b[0], b[1] - 9 * s, b[2]), codo=(-1, -.4, -.3), palma=(0, 0, 1)), (-.4, 0, 1), (-15, 6 + 11 * max(0, -s), -8 + 5 * max(0, -s)), 0, (-.4, 0, 1)))
    return q, max(0, s), .5 + .5 * c


def gira(i, n, hijo):
    """La vuelta del chinchinero: un giro entero sobre un pie, con el bombo afuera."""
    a = 360. * i / n; r = math.radians(a); q, _, _ = toca(0, hijo)
    q.update(mundo=(58 - a, 0, 5 * C(r * 2)), pelvis=(0, 82 - 2 * C(r * 2), 0), torax=(0, 111 - 2 * C(r * 2), 10), rc=(0, 18, 0))
    q['der'] = (dict(a=(38, 118, 2), codo=(1, -.6, -.3), palma=(0, 0, 1)), (.4, 0, 1), (13, 7, 3), 0, (.3, 0, 1)); q['izq'] = (dict(a=(-38, 118, 2), codo=(-1, -.6, -.3), palma=(0, 0, 1)), (-.5, 0, 1), (-20, 25 + 5 * S(r * 2), -14), 0, (-.4, -.4, 1))
    return q, .5 + .5 * S(r * 2), .5


CHINCHI = {h: [('toca%d' % i, toca(TAU * i / 6, h == 'hijo')) for i in range(6)] + [('gira%d' % i, gira(i, 8, h == 'hijo')) for i in range(8)] for h in ('padre', 'hijo')}


def pinta_uno(a):
    quien, n, q, ss = a
    if quien == 'bailarin': P, ar = humano(q, BAILARIN, mascara); r = (-90, -8, 90, 175) if n.startswith('poste') else (-62, -8, 62, 172)
    else: P, ar = chinchinero(quien == 'hijo', *q); r = (-66, -8, 66, 204)
    if n.startswith('poste'): r = (-176, 40, 176, 190)
    if n.startswith('mortal'): r = (-100, -30, 100, 178)
    k = CHICO if quien == 'hijo' else 1.; e = ESC * k                                                 # el hijo se pinta ya a su tamaño
    im = pinta(P, *r, e, ss, pliegue=ar); b = im.getbbox(); return n, im.crop(b), (r[0] * k + b[0] / ESC, r[3] * k - b[1] / ESC)      # la esquina de arriba, en unidades


def cuadros(quien, ss=2):
    solo = tuple(sys.argv[4].split(',')) if len(sys.argv) > 4 else ('',)
    L = [('bailarin', n, q, ss) for n, q in BAILA if n.startswith(solo)] if quien == 'bailarin' else [(quien, n, q, ss) for n, q in CHINCHI[quien]]
    with Pool(4) as po: return po.map(pinta_uno, L, chunksize=1)


def acomoda(tam, ancho):
    """Cada recorte va en el primer hueco libre más bajo donde quepa (rectángulos libres máximos). Devuelve las esquinas y el alto usado."""
    libres = [(0, 0, ancho, 10 ** 6)]; puesto = {}
    for n, w, h in sorted(tam, key=lambda q: (-max(q[1], q[2]), -q[1] * q[2])):
        W, H = w + 2, h + 2; x, y = min(((y + H, x, y) for x, y, a, b in libres if a >= W and b >= H))[1:]; puesto[n] = (x, y); L = []
        for a, b, c, d in libres:
            if x >= a + c or x + W <= a or y >= b + d or y + H <= b: L.append((a, b, c, d)); continue
            if x > a: L.append((a, b, x - a, d))
            if x + W < a + c: L.append((x + W, b, a + c - x - W, d))
            if y > b: L.append((a, b, c, y - b))
            if y + H < b + d: L.append((a, y + H, c, b + d - y - H))
        libres = [p for k, p in enumerate(L) if p[2] > 20 and p[3] > 20 and not any(q != p and q[0] <= p[0] and q[1] <= p[1] and q[0] + q[2] >= p[0] + p[2] and q[1] + q[3] >= p[1] + p[3] for q in L) and p not in L[:k]]
    return puesto, max(puesto[n][1] + h for n, _, h in tam)


def hoja(ims):
    """Prueba varios anchos y se queda con la hoja que menos memoria ocupa. Devuelve la hoja y la tabla {cuadro: [x, y, w, h, x0, y0]}."""
    tam = [(n, i.width, i.height) for n, i, _ in ims]; mejor = min((acomoda(tam, a) + (a,) for a in range(900, 1700, 40)), key=lambda q: q[1] * max(q[0][n][0] + w for n, w, _ in tam)); P = mejor[0]
    T = {n: [*P[n], i.width, i.height, round(o[0], 1), round(o[1], 1)] for n, i, o in ims}; W = Image.new('RGBA', (max(t[0] + t[2] for t in T.values()), mejor[1]))
    for n, i, _ in ims: W.paste(i, tuple(T[n][:2]))
    return W, T


def juego(solo=()):
    """Con un nombre (`juego bailarin`) pinta solo esa hoja y conserva la tabla de la otra."""
    f = RAIZ + '/game/cuadros.js'; tabla = json.loads(open(f, encoding='utf-8').read().split('const CUADROS=')[1].rstrip().rstrip(';'))
    for nombre, ver in (('bailarin', '02'), ('chinchineros', '01')):
        if solo and nombre not in solo: continue
        ims = cuadros('bailarin') + [fierro()] if nombre == 'bailarin' else [(h + '.' + n, i, o) for h in ('padre', 'hijo') for n, i, o in cuadros(h)]
        W, T = hoja(ims); f = f'{RAIZ}/assets/{nombre}-{ver}.webp'; W.save(f, quality=88, method=6, exact=False); tabla[nombre] = T; print(nombre, W.size, os.path.getsize(f))
    with open(RAIZ + '/game/cuadros.js', 'w', encoding='utf-8') as g:
        g.write('// Generado por arte/maquetas/refuerzos/aliados.py: no editar a mano. [x, y, ancho, alto] en la hoja y la esquina de arriba, en unidades, con el origen en los pies.\nconst CUADROS=' + json.dumps(tabla, separators=(',', ':')) + ';\n')


if __name__ == '__main__':
    if sys.argv[1] == 'juego': juego(sys.argv[2:])
    else:
        ims = cuadros(sys.argv[3], 1); ims = [q for q in ims if len(sys.argv) < 5 or q[0].startswith(tuple(sys.argv[4].split(',')))]; w = 360 if any(n.startswith('poste') for n, *_ in ims) else 250; n = 8; F = Image.new('RGB', (w * n, 420 * ((len(ims) + n - 1) // n)), (126, 104, 140))
        for k, (nom, i, o) in enumerate(ims): F.paste(i, (int(w * (k % n) + w / 2 + o[0] * ESC), int(420 * (k // n) + 395 - o[1] * ESC)), i)
        F.save(sys.argv[2])
