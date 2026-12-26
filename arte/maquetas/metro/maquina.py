#!/usr/bin/env python3
"""La máquina de bebidas del andén de la Línea 2: sana, abollada, a punto y reventada. `python3 maquina.py <carpeta>` pinta y escribe assets/maquina-01.webp.
Cuatro celdas iguales de 132 x 222 unidades a 2 px; el origen es el suelo, al centro. La pantalla va apagada: lo que dice lo escribe `game/metro.js`."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from andenes import *
rampa('chapa', ['#3a0612', '#7d0f20', '#c4202f', '#ea4a3c', '#ff9a78'], .55, 18); rampa('hueco', ['#05040a', '#0d0b16', '#171424', '#221e34', '#2e2946'], .1); rampa('blancom', ['#6e6880', '#a49db0', '#d6cfd6', '#f6f0ea', '#ffffff'], .5, 20)
MATS = ('plast', 'amarillo2', 'azulm', 'verdep', 'blancom'); BOX = (-66, -14, 66, 208)


def lata(c, mt, e, R=None, k=1., n='l'):
    """Una lata parada: el cuerpo y la tapa metálica. `R` la tumba."""
    R = np.eye(3) if R is None else R; c = v(*c); eje = R @ v(0, 1, 0)
    G9 = R @ giro(0, 90, 0); return [rueda(c, 4.3 * k, 6.2 * k, .9 * k, mt, f'{n}{e}', .5, G9), rueda(c + eje * 6.7 * k, 3.7 * k, .7 * k, .4 * k, 'acero', f'{n}t{e}', .35, G9), rueda(c - eje * 6.7 * k, 3.7 * k, .7 * k, .4 * k, 'acero', f'{n}b{e}', .35, G9), rueda(c, 4.5 * k, 1.5 * k, .3 * k, 'blancom' if mt != 'blancom' else 'plast', f'{n}f{e}', .2, G9)]


def pinta_estado(g):
    m = Marco(*BOX, 2.); r = np.random.RandomState(11 + g); R = giro(0, 0, (0, 0, -1.6, 4.2)[g]); roto = g == 3
    m.dibujo(lambda d, p, k: d.ellipse((*p(-58, 5), *p(58, -11)), fill=(12, 7, 20, 165)))
    P = [caja(v(0, 99, -8), (47, 95, 17), 4, 'chapa', 'cu', 1.2), caja(v(0, 3, -6), (43, 5, 16), 1.4, 'hueco', 'pa', .8), caja(v(0, 180, 9), (45, 13, 3.4), 2, 'amarillo2', 'ro', 1)]
    P += [caja(v(-12, 108, 8.6), (31, 56, 2.2), 2, 'hueco', 'vi', .6), caja(v(-12, 32, 9.4), (31, 12, 2.4), 2, 'hueco', 'bo', .8), caja(v(-12, 45.4, 10.6), (32, 1.6, 2.6), .8, 'acero', 'bb', .4), caja(v(-12, 19, 10.6), (32, 1.6, 2.6), .8, 'acero', 'bc', .4)]
    P += [caja(v(-12 + s * 32.6, 108, 9.6), (1.9, 58, 3), 1, 'acero', f'ma{s}', .5) for s in (1, -1)] + [caja(v(-12, 108 + s * 57.4, 9.6), (34, 1.9, 3), 1, 'acero', f'mb{s}', .5) for s in (1, -1)]
    Rp = giro(0, 0, (0, 0, 7, 17)[g]); px = v(33.4, 112, 10.6); P += [caja(px, (10.6, 40, 2.6), 1.6, 'blancom', 'pn', .6, Rp)]      # el tablero: pantalla, teclas y ranura
    P += [caja(px + Rp @ v(0, 25, 2.6), (8.6, 9.6, 1.4), 1, 'hueco', 'pt', .4, Rp)] + [caja(px + Rp @ v(-5 + 5 * i, 7 - 6.4 * j, 3), (1.9, 2.2, 1.2), .6, ('acero', 'amarillo2')[(i + j) % 4 == 3], f'te{i}{j}', .3, Rp) for i in range(3) for j in range(4)] + [caja(px + Rp @ v(0, -25, 2.8), (6, 1.5, 1.4), .5, 'hueco', 'ra', .3, Rp), caja(px + Rp @ v(0, -31.5, 2.8), (6, 3.2, 1.4), .8, 'acero', 'rb', .3, Rp)]
    for j in range(5):                                                      # las repisas y sus latas; las que faltan ya cayeron
        y = 151 - j * 21.6; P.append(caja(v(-12, y - 8.6, 9.4), (29.6, 1., 3), .4, 'acero', f're{j}', .3))
        for i in range(6):
            if roto and r.uniform() < .74 or g == 2 and r.uniform() < .22: continue
            P += lata((-35.4 + i * 9.4, y, 11), MATS[(i // 2 + j * 2) % 5], f'{j}{i}', giro(r.uniform(-24, 24), 0, 0) if g > 1 and r.uniform() < .5 else None, .82)
    P = inclina_(P, R)
    if roto:
        for i, (x, y, z, a) in enumerate(((-44, 4.5, 22, 82), (-26, 4.4, 27, 97), (-3, 4.6, 24, 78), (16, 4.4, 28, 101), (37, 4.6, 23, 84), (52, 4.4, 18, 110))): P += lata((x, y, z), MATS[i % 5], f'z{i}', giro(0, 0, a) if i % 2 else giro(a, 0, 14), .86, 's')
        P += [caja(v(-52, 58, 22), (2.4, 52, 15), 1.6, 'chapa', 'pu', 1, giro(6, 38, 7))]      # la puerta, colgando
    m.vol(SIN(P)); q = lambda p: (lambda x, y: p(*(R @ v(x, y, 0))[:2]))

    def f(d, p, k):
        p = q(p); letra(d, p, k, 0, 179.5, 'BEBIDAS', 15, '#7a1016', '#ffe9a0', .3); W = lambda t: max(1, int(t * k))
        if not roto:
            d.line([p(-38, 158), p(-22, 58)], fill=(255, 255, 255, 60), width=W(6)); d.line([p(-28, 160), p(-14, 70)], fill=(255, 255, 255, 40), width=W(2.4))
        letra(d, p, k, -12, 29, 'EMPUJE', 7.5, '#8f88a4', TIN, .2)
        if g:                                                                # abollones: una sombra honda con su filo de luz
            for x, y, w, h in ((-36, 14, 9, 6), (30, 58, 11, 8), (-2, 191, 15, 4), (38, 156, 7, 10))[:(0, 2, 4, 4)[g]]: [d.ellipse((*p(x - w * q_, y + h * q_), *p(x + w * q_, y - h * q_)), fill=(60, 6, 16, 58)) for q_ in (1, .78, .56)]; d.arc((*p(x - w, y + h), *p(x + w, y - h)), 25, 140, fill=(255, 176, 146, 235), width=W(1.3)); d.line([p(x - w * .9, y + h * .3), p(x - w * .1, y - h * .1), p(x + w * .5, y + h * .5)], fill=(58, 6, 16, 200), width=W(.9))
        G_ = [[(-24, 132), (-40, 150), (-24, 132), (-6, 148), (-24, 132), (-30, 108), (-24, 132), (-4, 118)], [(2, 92), (16, 110), (2, 92), (-22, 100), (2, 92), (-6, 62), (2, 92), (17, 74), (2, 92), (-30, 74), (-41, 80)]]
        if g in (1, 2):
            for L in G_[:g]: d.line([p(*t) for t in L], fill=(232, 244, 255, 225), width=W(1.05)); d.ellipse((*p(L[0][0] - 3, L[0][1] + 3), *p(L[0][0] + 3, L[0][1] - 3)), fill=(240, 248, 255, 200))
        if roto:                                                             # los dientes de vidrio que quedaron en el marco
            for T in (((-43, 165), (-30, 165), (-42, 141)), ((-26, 165), (-12, 165), (-20, 150)), ((19, 165), (19, 138), (6, 164)), ((19, 52), (19, 78), (2, 52)), ((-43, 52), (-43, 70), (-32, 52)), ((-22, 52), (-8, 52), (-16, 63))): d.polygon([p(*t) for t in T], fill=(196, 226, 240, 170), outline=(244, 251, 255, 230))
            for x, y in ((-30, -6), (-12, -9), (8, -7), (26, -10), (44, -5), (-46, -8)): d.polygon([p(x, y), p(x + 5, y + 2.4), p(x + 3, y - 2)], fill=(214, 236, 246, 220))
            d.line([p(27, 78), p(22, 66), p(30, 60), p(24, 48)], fill=(255, 196, 40, 255), width=W(1.6)); d.line([p(33, 74), p(36, 62), p(31, 52)], fill=(70, 150, 230, 255), width=W(1.6))
    m.dibujo(f); return m.noche([(-12, 118, 70, 1.05, (1.05, 1.15, 1.35)), (0, 182, 40, .85, (1.4, 1.05, .5))] if not roto else [(26, 66, 34, .7, (1.4, 1., .5)), (0, 190, 60, .22)], (.66, .58, .74) if not roto else (.6, .52, .7))


def inclina_(P, R):
    """Golpeada, la máquina queda chueca: todo gira junto sobre su base."""
    if np.allclose(R, np.eye(3)): return P
    for q in P:
        d, mt = q.d, q.mat; q.d = lambda p, d=d: d(p @ R); q.c = R @ q.c
        if callable(mt): q.mat = lambda p, mt=mt: mt(p @ R)
    return P


if __name__ == '__main__':
    I = [pinta_estado(g).im for g in range(4)]; w, h = I[0].size; Z = Image.new('RGBA', (w * 4, h)); [Z.paste(i, (w * n, 0)) for n, i in enumerate(I)]
    Z.save(RAIZ + '/assets/maquina-01.webp', quality=90, method=6); F_ = Image.new('RGB', Z.size, '#5a525c'); F_.paste(Z, (0, 0), Z); F_.save(os.path.join(sys.argv[-1], 'maquina.png')); print(Z.size)
