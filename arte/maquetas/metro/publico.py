#!/usr/bin/env python3
"""La gente del Metro: seis personas con susto. `python3 publico.py <quien>… <carpeta>`; sin nombres, todas.
Cada una deja diez cuadros: `mira0-1` (de pie, mirando a los lados), `sienta0-1` (acurrucada con los pies arriba del asiento) y `corre0-5`.
El origen va entre los pies; en `sienta`, en el borde del asiento. Todas miran a la derecha al correr."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../ramadas'))
from taller import *
from figuras import humano, cara, Traje, _tramo, melena, mechon
import gente
K, DENS = .8, 1.5                                     # cuatro quintos de un luchador; px por unidad de pantalla
S, C, TAU = (lambda a: float(np.sin(a))), (lambda a: float(np.cos(a))), 2 * np.pi

rampa('jean', ['#0e1530', '#1b2850', '#2e4275', '#4c659c', '#8096c4']); rampa('jean2', ['#15161f', '#262833', '#3b3e4c', '#585c6c', '#858a9a'])
rampa('mostaza', ['#5a3208', '#94590f', '#cd8a1c', '#efb53a', '#ffe07e']); rampa('terno', ['#0f1a2e', '#1c2f4e', '#2f4a74', '#4d6c9c', '#8aa6cc'])
rampa('chaleco', ['#2c1b14', '#4e3223', '#775036', '#a0734f', '#cba47a']); rampa('beige', ['#4f4238', '#7d6a58', '#ab967e', '#d3c1a5', '#f3e6cc'])
rampa('canas', ['#5c5a68', '#8b8996', '#b8b6c0', '#dedce2', '#ffffff'], .1, 14); rampa('rojo18', ['#4a0712', '#86101f', '#c01f2c', '#e4483f', '#ff8a70'])
rampa('lila', ['#2a1846', '#47296f', '#6f489f', '#9b74c6', '#cba9ea']); rampa('castano', ['#1d0d0a', '#3b1d13', '#65341f', '#92542f', '#c08650'], .3, 16)


def grito(P, c, R, abre=1.):
    """Boca abierta y ojos grandes: se lee como susto aunque la persona mida la mitad que un luchador."""
    P += SIN([elip(c + R @ v(0, -6.9, 8.6), (2.3, 1.5 + 2.1 * abre, 1.5), 'tinta', 'bo', .3, R), elip(c + R @ v(0, -8.2 - .7 * abre, 8.9), (1.4, .9, 1.1), 'labio', 'bo2', .2, R)])


def pelo_corto(P, c, R, mat):
    q = elip(c + R @ v(0, 3.9, -1.6), (9.9, 10.6, 11), mat, 'pe', 1, R); d0 = q.d
    q.d = lambda p: np.maximum(d0(p), -(np.sqrt((((p - c) @ R)[:, 0] / 9.) ** 2 + ((((p - c) @ R)[:, 1] + 1.6) / 10.4) ** 2 + ((((p - c) @ R)[:, 2] - 8) / 11) ** 2) - 1) * 6); q.rel = 0; P.append(q)


def gorro(P, c, R, mat, visera=True):
    q = elip(c + R @ v(0, 5.4, -.8), (10.2, 8.8, 11.2), mat, 'go', 1, R); d0 = q.d; q.d = lambda p: np.maximum(d0(p), 3.4 - ((p - c) @ R)[:, 1]); q.rel = 0; P.append(q)
    if visera: P += SIN([caja(c + R @ v(0, 4.4, 12.6), (6.4, .8, 5.2), .8, mat, 'vi', .5, R)])


def _liso(mat): return lambda u, h, w: (np.full(len(u), mat), np.ones(len(u), F))
def _abierto(tela, dentro, corbata=None):
    def f(u, h, w):
        n = np.full(len(u), tela, object); a = (w > 0) & (np.abs(u) < 1.6 + 5.4 * np.clip(h - .1, 0, 1)); n[a] = dentro
        if corbata: n[a & (np.abs(u) < 1.7) & (h < 1.02)] = corbata
        t = np.ones(len(u), F); t[(w > 0) & (np.abs(np.abs(u) - 1.6 - 5.4 * np.clip(h - .1, 0, 1)) < .5)] = .5; return n.astype(str), t
    return f


def _persona(tj, piel='piel', **cu):
    def f(q, pelo, extra=None, abre=1.):
        def cab(P, c, R):
            cara(P, c, R, piel=piel, **{**dict(sonrie=.0, ceno=-.9), **cu}); grito(P, c, R, abre); pelo(P, c, R)
            if extra: extra(P, c, R)
        return humano(q, tj, cab)
    return f


NEG = ('negro', 'negro')
QUIEN = dict(
    oficina=(_persona(Traje(pata=1.12, ancho=.82, busto=.6, gr=.78, cadera=.86, arruga=.6, tronco=_abierto('terno', 'camisa'), brazo=_tramo(9, 'terno', 'terno'), antebrazo=_tramo(.86, 'terno', 'piel'), muslo=_tramo(9, 'terno', 'terno'), pierna=_tramo(9, 'terno', 'terno'), ruedo=6.2, zapato=NEG), labio='labio', ancha=.95, mandi=.92, pest=1),
             lambda P, c, R: melena(P, c, R, 'castano', largo=20, ola=1.4)),
    jubilado=(_persona(Traje(pata=1.06, ancho=.98, gr=.84, panza=1, cintura=1.12, arruga=.7, tronco=_abierto('chaleco', 'camisa'), brazo=_tramo(9, 'camisa', 'camisa'), antebrazo=_tramo(.86, 'camisa', 'piel'), muslo=_tramo(9, 'beige', 'beige'), pierna=_tramo(9, 'beige', 'beige'), ruedo=6.8, zapato=NEG), bigote='canas', ceja='canas', lentes='negro', ancha=1.02),
              lambda P, c, R: (pelo_corto(P, c, R, 'canas'), gorro(P, c, R, 'chaleco', False), P.extend(SIN([caja(c + R @ v(0, 4.6, 10.6), (6.6, .9, 3.4), .8, 'chaleco', 'vi', .5, R)])))),
    polola=(_persona(Traje(pata=1.12, ancho=.86, busto=.5, gr=.84, cadera=.9, arruga=.8, tronco=_liso('mostaza'), brazo=_tramo(9, 'mostaza', 'mostaza'), antebrazo=_tramo(.88, 'mostaza', 'piel'), muslo=_tramo(9, 'jean', 'jean'), pierna=_tramo(9, 'jean', 'jean'), zapato=('camisa', 'camisa')), labio='labio', ancha=.95, mandi=.92, pest=1),
            lambda P, c, R: melena(P, c, R, 'negropelo', largo=32, ola=2.2)),
    joven=(_persona(Traje(pata=1.15, ancho=.92, gr=.84, arruga=.8, tronco=_liso('rojo18'), brazo=_tramo(.6, 'rojo18', 'pielv'), antebrazo=_tramo(9, 'pielv', 'pielv'), muslo=_tramo(9, 'jean2', 'jean2'), pierna=_tramo(9, 'jean2', 'jean2'), ruedo=6.4, zapato=('camisa', 'rojo18'), cuello='pielv', mano='pielv'), piel='pielv', barba=.6),
           lambda P, c, R: (pelo_corto(P, c, R, 'negropelo'), gorro(P, c, R, 'terno'))),
)


def _mano(x, y, z, codo, m='abierta', palma=(0, 0, 1), sube=0): return dict(a=(x, y, z), codo=codo, palma=palma, m=m, sube=sube)


def corre(f, alto=True):
    """Seis pasos de carrera a todo dar: el cuerpo se va adelante y los brazos, arriba."""
    s, c = S(f), C(f); pie = lambda a: (5 + 30 * max(0, S(a)) ** 1.2, 30 * C(a) - 6)
    (yd, zd), (yi, zi) = pie(f), pie(f + np.pi); salto = 4 * abs(S(f)); ty = 74 + salto
    br = (dict(der=_mano(22, 158 + 8 * s, 24 + 6 * c, (1, -.2, -.3), sube=6), izq=_mano(-20, 152 - 9 * s, 30 - 6 * c, (-1, -.2, -.3), sube=6)) if alto else
          dict(der=_mano(17, 104 + 10 * max(0, -c), 22 - 26 * c, (.6, -.2, -1), 'puno', sube=1), izq=_mano(-17, 104 + 10 * max(0, c), 22 + 26 * c, (-.6, -.2, -1), 'puno', sube=1)))
    return dict(mundo=(66, 0, 0), pelvis=(1.5 * s, ty, -6), torax=(-1.5 * s, ty + 29, 8), rp=(0, 14, 4 * s), rc=(8 * c, 18, -4 * s), rh=(-16, -8, 0), cab=(0, 28.4, 5),
                der=(br['der'], (.1, 0, 1), (7, yd, zd), 0, (.1, -.5 * max(0, -c), 1)), izq=(br['izq'], (-.1, 0, 1), (-7, yi, zi), 0, (-.1, -.5 * max(0, c), 1)))


def mira(k):
    """De pie, encogida, las manos en la cara; mira a un lado y al otro."""
    l = 1 if k else -1
    return dict(mundo=(14 * l, 0, 0), pelvis=(1.5 * l, 74, -2), torax=(1. * l, 102, 5), rp=(0, 4, 2 * l), rc=(0, 12, 2 * l), rh=(20 * l, 2, 5 * l), cab=(0, 27, 3.5),
                der=(_mano(10, 124 + 2 * k, 19, (1, -1, .1), palma=(-1, 0, .3), sube=5), (-.15, 0, 1), (10, 6, 3), 0, (.15, 0, 1)), izq=(_mano(-10, 124 + 2 * (1 - k), 19, (-1, -1, .1), palma=(1, 0, .3), sube=5), (.15, 0, 1), (-10, 6, -2), 0, (-.25, 0, 1)))


def sienta(k):
    """Con los pies arriba del asiento, abrazada a las rodillas."""
    l = 1 if k else -1
    return dict(mundo=(10, 0, 0), pelvis=(0, 13, -12), torax=(.6 * l, 42 + .8 * k, 2), rp=(0, 0, 0), rc=(0, 10, 1.5 * l), rh=(16 * l, 8, 4 * l), cab=(0, 26.5, 3.5),
                der=(_mano(7, 29, 31, (1, -.6, .2), 'puno', palma=(-1, 0, 0), sube=3), (.16, 1, .25), (8, 5, 14), 0, (.1, 0, 1)), izq=(_mano(-7, 33, 31, (-1, -.6, .2), 'puno', palma=(1, 0, 0), sube=3), (-.16, 1, .25), (-8, 5, 14), 0, (-.1, 0, 1)))


CUADROS = [('mira', 0), ('mira', 1), ('sienta', 0), ('sienta', 1)] + [('corre', i) for i in range(6)]
NOMBRES = [*QUIEN, 'huasa', 'huaso']


def uno(quien, pose, i):
    q = dict(mira=mira, sienta=sienta, corre=lambda j: corre(j / 6 * TAU, quien not in ('jubilado', 'joven')))[pose](i); abre = 1. if pose == 'corre' else .35
    if quien in QUIEN: f, pelo = QUIEN[quien]; P, a = f(q, pelo, abre=abre)
    else:
        P, a = gente.china(q, 'flor1') if quien == 'huasa' else gente.huaso(q, 'mantaa', dict(sonrie=0, ceno=-.9, bigote='cejas')); G, c, R = gente.cabeza(q); grito(P, c, R, abre)
    m = Marco(-66, -6, 66, 196, DENS * K); m.vol(P, pliegue=a, ss=3); return m.noche([(0, 230, 130, .5, (1., .95, .9)), (30, 90, 90, .15)], (.60, .54, .70))


if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    L = [(n, p, i) for n in (sys.argv[1:-1] or NOMBRES) for p, i in CUADROS]
    with ProcessPoolExecutor(2) as t:
        for (n, p, i), m in zip(L, t.map(uno, *zip(*L))): m.im.save(os.path.join(sys.argv[-1], f'{n}.{p}{i}.png'))
