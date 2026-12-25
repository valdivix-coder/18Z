#!/usr/bin/env python3
"""Pinta las hojas de los aliados: el bailarín (F03) y los chinchineros (F04), con el mismo pintor de las láminas.

    python3 aliados.py muestra salida.png bailarin|padre|hijo    mira los cuadros
    python3 aliados.py juego                                     escribe assets/bailarin-01.webp, assets/chinchineros-01.webp y game/cuadros.js

Dos puntos por unidad, como las hojas de los luchadores. Cada cuadro se recorta a su tinta; el origen queda en los pies.
"""
import copy, json, math, os, sys
from multiprocessing import Pool
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import figuras
from figuras import RAIZ, humano, BAILARIN, mascara, chinchinero
from pintor import pinta, giro, v

ESC = 2.
CHICO = .64                                                                                       # el hijo mide dos tercios del padre
S, C = math.sin, math.cos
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
    """Vuelta completa tomado del fierro, con el cuerpo estirado. El fierro pasa por el origen."""
    q = copy.deepcopy(figuras.POSES['poste']); a = 360. * i / n; r = math.radians(a); x, y, _ = q['en']
    q['mundo'] = (a, 0, 78 + 4 * S(r)); q['en'] = (x * C(r), y + 5 * S(r), -x * S(r)); return q


def cuerda(k):
    """Baja por la soga: las dos manos arriba y las piernas enganchadas. La soga pasa por x = 0."""
    return dict(mundo=(38, 0, 0), pelvis=(-3, 70, -7), torax=(-2, 101, -8), rp=(0, -6, 4), rc=(0, -4, -3), rh=(6 - 20 * k, 10, 0), cab=(-2, 28, 1),
                der=(MANO(3, 152 - 12 * k, 3, (1, -.2, .2), 'puno', sube=5), (.6, 0, 1), (8, 24 + 6 * k, 10), 0, (.2, -.8, .5)), izq=(MANO(-2, 140 + 12 * k, 4, (-1, -.2, .2), 'puno', sube=4), (-.6, 0, 1), (-6, 30 - 4 * k, 6), 0, (-.1, -.8, .5)), punta=1)


BOLA = dict(mundo=(66, 0, 0), en=(0, 24, 0), pelvis=(0, 44, -10), torax=(0, 66, 5), rp=(0, 50, 0), rc=(0, 62, 0), rh=(0, 40, 0), cab=(0, 25, 8),
            der=(MANO(11, 40, 23, (1, .2, -.3), 'puno'), (.2, 1, .7), (8, 25, 7), 0, (0, -.5, 1)), izq=(MANO(-11, 40, 23, (-1, .2, -.3), 'puno'), (-.2, 1, .7), (-8, 25, 7), 0, (0, -.5, 1)), punta=1)
CAE = dict(mundo=(40, 0, 0), pelvis=(0, 47, -8), torax=(0, 74, 6), rp=(0, 26, 0), rc=(0, 24, 0), rh=(-10, -14, 0), cab=(0, 28, 5),
           der=(MANO(25, 60, 20, (1, 0, -.5)), (.8, 0, 1), (17, 6, 4), 0, (.5, 0, 1)), izq=(MANO(-29, 92, -10, (-1, -.2, -.4)), (-.8, 0, 1), (-17, 6, -2), 0, (-.5, 0, 1)))

TAU = 2 * math.pi
BAILA = [('baile%d' % i, baile(TAU * i / 8)) for i in range(8)] + [('camina%d' % i, camina(TAU * i / 6)) for i in range(6)] + [('cadera%d' % i, caderazo(i)) for i in range(4)] \
    + [('poste%d' % i, poste(i, 8)) for i in range(8)] + [('cuerda%d' % i, cuerda(i)) for i in range(2)] + [('bola0', BOLA), ('cae0', CAE), ('pose0', figuras.POSES['frente'])]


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
    if n.startswith('poste'): r = (-150, 40, 150, 178)
    k = CHICO if quien == 'hijo' else 1.; e = ESC * k                                                 # el hijo se pinta ya a su tamaño
    im = pinta(P, *r, e, ss, pliegue=ar); b = im.getbbox(); return n, im.crop(b), (r[0] * k + b[0] / ESC, r[3] * k - b[1] / ESC)      # la esquina de arriba, en unidades


def cuadros(quien, ss=2):
    L = [('bailarin', n, q, ss) for n, q in BAILA] if quien == 'bailarin' else [(quien, n, q, ss) for n, q in CHINCHI[quien]]
    with Pool(4) as po: return po.map(pinta_uno, L, chunksize=1)


def hoja(ims, ancho=1500):
    """Acomoda en filas, de alto a bajo. Devuelve la hoja y la tabla {cuadro: [x, y, w, h, x0, y0]}."""
    x = y = alto = 0; T = {}
    for n, i, o in sorted(ims, key=lambda q: -q[1].height):
        if x + i.width + 2 > ancho: x = 0; y += alto + 2; alto = 0
        T[n] = [x, y, i.width, i.height, round(o[0], 1), round(o[1], 1)]; x += i.width + 2; alto = max(alto, i.height)
    W = Image.new('RGBA', (max(t[0] + t[2] for t in T.values()), y + alto))
    for n, i, _ in ims: W.paste(i, tuple(T[n][:2]))
    return W, T


def juego():
    b = cuadros('bailarin'); p = [('padre.' + n, i, o) for n, i, o in cuadros('padre')]; h = [('hijo.' + n, i, o) for n, i, o in cuadros('hijo')]; tabla = {}
    for nombre, ims in (('bailarin', b), ('chinchineros', p + h)):
        W, T = hoja(ims); f = f'{RAIZ}/assets/{nombre}-01.webp'; W.save(f, quality=92, method=6, exact=False); tabla[nombre] = T; print(nombre, W.size, os.path.getsize(f))
    with open(RAIZ + '/game/cuadros.js', 'w', encoding='utf-8') as g:
        g.write('// Generado por arte/maquetas/refuerzos/aliados.py: no editar a mano. [x, y, ancho, alto] en la hoja y la esquina de arriba, en unidades, con el origen en los pies.\nconst CUADROS=' + json.dumps(tabla, separators=(',', ':')) + ';\n')


if __name__ == '__main__':
    if sys.argv[1] == 'juego': juego()
    else:
        ims = cuadros(sys.argv[3], 1); w = 300 if any(n.startswith('poste') for n, *_ in ims) else 250; n = 8; F = Image.new('RGB', (w * n, 420 * ((len(ims) + n - 1) // n)), (126, 104, 140))
        for k, (nom, i, o) in enumerate(ims): F.paste(i, (int(w * (k % n) + w / 2 + o[0] * ESC), int(420 * (k // n) + 395 - o[1] * ESC)), i)
        F.save(sys.argv[2])
