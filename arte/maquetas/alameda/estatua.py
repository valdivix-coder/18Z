#!/usr/bin/env python3
"""La estatua viviente frente a la Universidad de Chile (B142): una persona pintada de verde bronce, arriba de un cajón de feria, con su tarro.
    python3 estatua.py muestra salida.png [cuadros]     mira los cuadros
    python3 estatua.py juego x cajon,tarro              escribe estatua-cosas.png: el cajón y los tarros, que siguen siendo provisionales
Mismo pintor que quienes ayudan. Origen: el suelo, al centro del cajón. Desde la B143 las poses son las del ilustrador (arte/entregas/alameda/estatua.png): estas quedan de referencia."""
import json, os, re, sys
from multiprocessing import Pool
A = os.path.dirname(os.path.abspath(__file__)); [sys.path.insert(0, os.path.join(A, d)) for d in ('../ramadas', '../refuerzos')]
from taller import *
from figuras import humano, cara, Traje, _tramo
from aliados import hoja
from gente import cabeza
ESC = 2.; CAJON = 25
rampa('patina', ['#0f2b2b', '#1d5049', '#38806f', '#6bb39a', '#b9ead0'], .22, 26); rampa('patinac', ['#1c4a45', '#2f6f64', '#55a08c', '#8ccbb2', '#d2f5e2'], .16, 24); rampa('patinao', ['#0b2023', '#14393a', '#27605a', '#458c7d', '#7cc0a8'], .2, 24)
rampa('llama', ['#c5400f', '#f0761a', '#ffa92e', '#ffd75a', '#fff6c8'], .9, 6); rampa('lata', ['#2b2f3f', '#565d74', '#8f97ad', '#c9cfde', '#ffffff'], .9, 16)
rampa('billete', ['#1d4a34', '#2f7a50', '#4bab6f', '#8fdba5', '#d8ffe4'], .1); rampa('cajon', ['#3a2410', '#66421d', '#97683a', '#c39457', '#e8c083'], .08)
M_ = lambda x, y, z, codo, m='abierta', palma=(0, 0, 1), sube=0: dict(a=(x, y, z), codo=codo, palma=palma, m=m, sube=sube)


def _toga(u, h, w):
    """La túnica cruza el pecho en diagonal: bandas de tela, no una polera."""
    t = np.ones(len(u), F); d = (u * .62 + h * 27) % 8.2; t[(d < 1.3)] = .74; t[(d > 1.3) & (d < 3.)] = 1.14
    c = np.abs(h * 27 - 24 - u * .75); t[c < .7] = .45; return np.full(len(u), 'patina'), t


def estatua(q, ojos=0, tabla='brazo', sonrie=.2):
    """`ojos`: 0 cerrados, 1 abiertos. `tabla`: en el brazo o colgada de la cintura."""
    tj = Traje(pata=1.0, ancho=.84, busto=.55, gr=.64, cadera=.8, arruga=.28, tronco=_toga, brazo=_tramo(9, 'patina', 'patina'), antebrazo=_tramo(.5, 'patina', 'patinac'), muslo=_tramo(9, 'patinao', 'patinao'), pierna=_tramo(9, 'patinao', 'patinao'), zapato=('blanco', 'rojo'), mano='patinac', cuello='patinac')
    P, a = humano(q, tj, lambda P, c, R: cara(P, c, R, piel='patinac', ceja='patinao', labio='patinao', sonrie=sonrie, ancha=.95, mandi=.92)); G, c, R = cabeza(q); L = lambda *z: c + R @ v(*z)
    if not ojos: P += SIN([elip(L(s * 3.75, .75, 9.0), (2.5, 1.55, 1.1), 'patinac', f'pa{s}', .3, R) for s in (1, -1)] + [cono(L(s * 3.75 - 1.9, -.2, 9.9), L(s * 3.75 + 1.9, -.2, 9.9), .32, .32, 'patinao', f'pe{s}', .2) for s in (1, -1)])
    q1 = elip(L(0, 4., -2.4), (10.4, 10.6, 11.4), 'patinao', 'pe', 1, R); d0 = q1.d; q1.d = lambda p: np.maximum(d0(p), -(np.sqrt((((p - c) @ R)[:, 0] / 8.8) ** 2 + ((((p - c) @ R)[:, 1] + 1.6) / 10.2) ** 2 + ((((p - c) @ R)[:, 2] - 8) / 11) ** 2) - 1) * 6); P += SIN([q1, elip(L(0, 1, -12.4), (5.4, 5., 4.4), 'patinao', 'mo', 1, R)])
    aR = R @ giro(0, 80, 0); P += SIN([aro(L(0, 8.2, -.4), 10.2, 1.5, 'patina', 'co', .6, aR), aro(L(0, 6.0, -.2), 10.6, 1.1, 'patinac', 'co', .6, aR)])          # la corona y sus siete puntas
    for g in (-78, -52, -26, 0, 26, 52, 78):
        s_, c_ = np.sin(np.radians(g)), np.cos(np.radians(g)); b = L(9.4 * s_, 9 + 1.6 * c_, 5.5 * c_); P += SIN([cono(b, L(23 * s_, 12.5 + 14.5 * c_, 7 * c_), 2.5, .7, 'patinac', f'r{g}', .5)])
    pel = G @ v(*q['pelvis']); Rp = G @ giro(*q.get('rp', (0, 0, 0)))                                                                               # la túnica larga: asoman las zapatillas
    P += [campana(pel, Rp, 13, -60, 13., 25., 1.05, 'patina', 'fa', 0., 13, 2.2, 1.3), campana(pel, Rp, 16, -14, 13.2, 18.4, 1.06, 'patinac', 'fa2', 0., 9, 1.6, 1.)]
    P[-1].rel = P[-2].rel = lambda p: .34 * ruido(p, .16, 1) + .3 * np.sin(p[:, 0] * .55 + 1.4 * ruido(p, .1, 2)) * np.clip((pel[1] - p[:, 1]) / 40, 0, 1)
    # la antorcha, siempre en la mano derecha
    ho = G @ (v(*q['torax']) + v(16, 9, 0)); mu = G @ v(*q['der'][0]['a']); f = uni(q.get('ant', v(0, 1, 0))); g = mu + uni(mu - ho) * 5; e = lambda k: g + f * k
    P += SIN([cono(e(-13), e(9), 1.7, 2.7, 'patina', 'an', .5), cono(e(9), e(14.5), 3., 6.4, 'patinac', 'an', .6), *[elip(e(15) , (6.8, 1.7, 6.8), 'patina', 'an', .6)], elip(e(20.5), (5.2, 6.2, 5.2), 'llama', 'ff', 1.6), cono(e(22), e(34), 4.2, .7, 'llama', 'ff', 2.4), cono(e(20) + v(3.2, 0, 0), e(27.5) + v(5, 0, 0), 2.2, .5, 'llama', 'ff', 1.6), cono(e(20) - v(3.2, 0, 0), e(28.5) - v(4.6, 0, 0), 2.2, .5, 'llama', 'ff', 1.6)])
    if tabla == 'brazo': mz = G @ v(*q['izq'][0]['a']); Rt = G @ giro(-30, -8, -14); P += SIN([caja(mz + Rt @ v(0, 5, 3.4), (8.2, 11.5, 1.5), .9, 'patinac', 'ta', .5, Rt), caja(mz + Rt @ v(0, 5, 5.), (6., 9.2, .5), .4, 'patina', 'ta2', .3, Rt)])
    else: Rt = Rp @ giro(-34, 0, 9); m = pel + Rp @ v(-16.5, 0, 9); P += SIN([caja(m, (7.6, 11, 1.5), .9, 'patinac', 'ta', .5, Rt), caja(m + Rt @ v(0, 0, 1.5), (5.6, 9, .5), .4, 'patina', 'ta2', .3, Rt)])
    return P, a


PIES = lambda q: dict(q, der=(q['der'], (.2, 0, 1), (8, 5.5, 3), 0, (.35, 0, 1)), izq=(q['izq'], (-.2, 0, 1), (-8, 5.5, 0), 0, (-.35, 0, 1)))
ARRIBA = dict(der=M_(22, 157, 5, (1, .1, -.2), 'puno', sube=6), izq=M_(-13, 92, 15, (-1, -.7, -.3), 'puno', palma=(1, 0, 0)))
QUIETA = PIES(dict(mundo=(20, 0, 0), pelvis=(-1.5, 72.5, 0), torax=(.5, 102.5, 0), rp=(0, 0, -2), rc=(0, 0, 2), rh=(4, -4, 0), cab=(0, 29, 1.5), **ARRIBA))
def saluda(k):
    w = [-1, .4, 1, .4][k]; b = [0, .6, 1, .6][k]                                                              # la mano va y viene; el cuerpo la acompaña a tirones, como un robot
    return PIES(dict(mundo=(14, 0, 0), pelvis=(1.5 * w, 72.4 - .5 * b, 0), torax=(-1.5 * w, 102.4 - .5 * b, 1), rp=(0, 0, 3 * w), rc=(0, 0, -4 * w), rh=(-4, 2, 7 * w), cab=(0, 28.8, 2), der=M_(27, 122 + 5 * b, 17, (1, -.8, -.2), 'puno', sube=2), izq=M_(-27 - 7 * w, 146 - 2 * b, 11, (-1, -.5, -.1), palma=(0, 0, 1), sube=5)))
def venia(k):
    y = [100, 93][k]; z = [9, 20][k]; p = [20, 44][k]
    return PIES(dict(mundo=(24, 0, 0), pelvis=(0, 71.5, -3 - 3 * k), torax=(0, y, z), rp=(0, 2, 0), rc=(0, p, 0), rh=(0, 14 + 10 * k, 0), cab=(0, 26.5, 7), der=M_(33 + 3 * k, 108 - 8 * k, 10 + 6 * k, (1, -.6, -.6), 'puno', sube=1), izq=M_(-3, 88 - 5 * k, 24 + 9 * k, (-1, -.5, .1), palma=(0, 0, -1)), ant=v(.35, 1, .1)))
CUADROS = [('quieta0', QUIETA, 0, 'brazo', .2), ('quieta1', dict(QUIETA, rh=(26, -2, 0)), 1, 'brazo', .2), ('mira0', dict(QUIETA, rh=(24, 26, 4), torax=(1.5, 101, 3), rc=(0, 9, 3)), 1, 'brazo', 1.2), ('venia0', venia(0), 0, 'cinto', 1.2), ('venia1', venia(1), 0, 'cinto', 1.2)] + [(f'saluda{k}', saluda(k), 1, 'cinto', 1.3) for k in range(4)]


def base():
    """El cajón de la feria, con una huincha tricolor. De lejos parece un pedestal; de cerca, no."""
    R = giro(16, 0, 0); m = Marco(-40, -6, 40, 32, ESC); T = tablas('cajon', 8.6, 1)
    P = [caja(R @ v(0, 12, 0), (27, 11.6, 13), 1., T, 'c', .6, R)] + [caja(R @ v(x, 12, 13.6), (3.1, 12.2, 1.3), .6, 'cajon', f'p{x}', .4, R) for x in (-24, 24)] + [caja(R @ v(0, 24.2, 0), (28.6, 1.3, 14.6), .6, 'cajon', 't', .4, R)]
    m.vol(P, ss=3)
    def f(d, p, k):
        for i, c in enumerate(('#2a53b8', '#f2ece0', '#c8232f')): d.polygon([p(-18.6, 17 - i * 3.2), p(24, 15.4 - i * 3.2), p(24, 12.6 - i * 3.2), p(-18.6, 14.2 - i * 3.2)], fill=c, outline='#1a1016', width=max(1, int(.4 * k)))
    return m.dibujo(f)


def tarro(con):
    m = Marco(-20, -5, 20, 40, ESC); P = [cono(v(0, 1, 0), v(0, 19, 0), 7.6, 9.4, 'lata', 'l', .4), aro(v(0, 19, 0), 9.2, 1.1, 'lata', 'b', .4, giro(0, 90, 0)), aro(v(0, 5, 0), 8.3, .8, 'lata', 'b2', .4, giro(0, 90, 0))]
    c0 = P[0].d; P[0].d = lambda p: np.maximum(c0(p), np.maximum(-p[:, 1], p[:, 1] - 19))
    if con: P += [caja(v(x, 22 + abs(x) * .2, -1 + x * .2), (5.6, 8.4, .5), .4, 'billete', f'b{x}', .3, giro(18 * (x > 0) - 12, -8, -x * 3.4)) for x in (-4, 4.4)]
    m.vol(P, ss=3)
    def f(d, p, k): d.ellipse((*p(-5.4, 15.4), *p(5.4, 4.6)), fill='#f6ecd2', outline='#1a1016', width=max(1, int(.7 * k))); d.text(p(0, 9.7), '$', font=ImageFont.truetype(RAIZ + '/assets/bungee.ttf', int(9.6 * k)), fill='#a3121c', anchor='mm')
    return m.dibujo(f)


def uno(a):
    n, *r = a
    if n == 'cajon': m = base()
    elif n.startswith('tarro'): m = tarro(n == 'tarro1')
    else: P, ar = estatua(*r); m = Marco(-70, -10, 70, 206, ESC); m.im = pinta(P, *m.r, ESC, 2, pliegue=ar); m.im = m.im.crop((0, 0, int(140 * ESC), int(216 * ESC)))
    b = m.im.getbbox(); return n, m.im.crop(b), (m.r[0] + b[0] / ESC, m.r[3] - b[1] / ESC)


TODO = CUADROS + [('cajon',), ('tarro0',), ('tarro1',)]
if __name__ == '__main__':
    L = [q for q in TODO if len(sys.argv) < 4 or q[0].startswith(tuple(sys.argv[3].split(',')))]
    with Pool(4) as t: ims = t.map(uno, L, chunksize=1)
    if sys.argv[1] == 'muestra':
        n = 6; w = 300; H = Image.new('RGB', (w * n, 460 * ((len(ims) + n - 1) // n)), '#7e688c')
        for k, (nom, i, o) in enumerate(ims): H.paste(i, (int(w * (k % n) + w / 2 + o[0] * ESC), int(460 * (k // n) + 435 - o[1] * ESC)), i)
        H.save(sys.argv[2])
    else:
        # solo el cajón y los dos tarros, en fila: las poses ya son las del ilustrador (B143) y las arma ../encargo5/integra.py
        cosas = [i for n, i, _ in ims if n in ('cajon', 'tarro0', 'tarro1')]; B = Image.new('RGBA', (sum(i.width + 2 for i in cosas) - 2, max(i.height for i in cosas))); x = 0
        for i in cosas: B.paste(i, (x, 0)); x += i.width + 2
        B.save(A + '/estatua-cosas.png'); print(B.size)
