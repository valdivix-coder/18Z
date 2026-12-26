#!/usr/bin/env python3
"""Lo que devuelve la vida: el completo italiano que suelta un jefe, la sopaipilla de los demás y la lata de la máquina. `python3 energia.py carpeta` pinta y escribe assets/energia-02.webp."""
from taller import *
rampa('pan2', ['#7a3f12', '#b26a22', '#dc9a42', '#f4c26a', '#ffe7ac'], .22, 14); rampa('miga', ['#c79a5a', '#e2c084', '#f4deae', '#fff2cf', '#ffffff'], .05)
rampa('vienesa', ['#5c140c', '#96281a', '#c8442a', '#e76c44', '#ffa57c'], .7, 16); rampa('palta', ['#2c5a14', '#4c8a22', '#7ab53a', '#a8d65c', '#dcf59a'], .35, 18)
rampa('tomate', ['#6e0a0e', '#a81a1c', '#de3a30', '#fb6a50', '#ffb09a'], .7, 18); rampa('mayo', ['#c9b98c', '#e6dab2', '#fbf4d8', '#ffffff', '#ffffff'], .5, 20)
rampa('sopa', ['#8a4208', '#c2701a', '#ec9f34', '#ffc65e', '#ffe9a6'], .4, 16); rampa('papel', ['#8f8798', '#bcb4bf', '#e4dde0', '#fbf7f4', '#ffffff'])


def inclina(P, grados):
    """Vista un poco desde arriba, como se mira algo que está en el suelo."""
    R = giro(0, grados, 0)
    for q in P:
        d, m = q.d, q.mat; q.d = lambda p, d=d: d(p @ R); q.c = R @ q.c
        if callable(m): q.mat = lambda p, m=m: m(p @ R)
    return P


def completo():
    """Pan, vienesa, tomate, palta y la mayo en zigzag. 60 de largo."""
    m = Marco(-40, -12, 40, 30, 3.); r = np.random.RandomState(2)
    P = [elip(v(0, 7, 7), (31, 8.6, 8.4), 'pan2', 'p1', 1), elip(v(0, 8.6, -6), (31, 9.6, 8), 'pan2', 'p2', 1), elip(v(0, 11, 0), (28, 5, 6), 'miga', 'mi', 1), cono(v(-31, 13, 0), v(31, 13, 0), 5.2, 5.2, 'vienesa', 'vi', 1)]
    P += [caja(v(r.uniform(-24, 24), 15.6 + r.uniform(0, 1.6), r.uniform(-4, 6)), (2.4, 2., 2.4), .9, 'tomate', f't{i}', .6, giro(r.uniform(0, 90), r.uniform(-20, 20), 0)) for i in range(24)]
    P += [elip(v(x, 17.6 + r.uniform(-.6, .8), r.uniform(-2, 3)), (5.2, 3.2, 4.8), 'palta', 'pa', 2.2) for x in np.arange(-23, 24, 5.4)]
    Z = [v(-24 + i * 4.4, 20.8 + .4 * (i % 2), 5.4 if i % 2 else -2.8) for i in range(12)]; P += [cono(a, b, 1.5, 1.5, 'mayo', 'ma', .8) for a, b in zip(Z, Z[1:])]
    P += [caja(v(0, 1.4, 2), (26, 3, 11), 1.2, 'papel', 'pp', 1)]
    m.vol(inclina(SIN(P), 34)); return m


def sopaipilla():
    """Masa frita con hoyitos y su pebre al medio."""
    m = Marco(-22, -8, 22, 26, 3.); R = giro(0, -52, 0); c = v(0, 8, 0); r = np.random.RandomState(5)
    def d(p):
        q = (p - c) @ R; a = np.sqrt(q[:, 0] ** 2 + q[:, 1] ** 2); h = 3.2 + .5 * np.cos(a * .3); o = np.sqrt(np.maximum(a - 13.5, 0) ** 2 + np.maximum(np.abs(q[:, 2]) - h + 1.6, 0) ** 2) - 2.4
        for k in range(5): o = np.maximum(o, 1.3 - np.sqrt((q[:, 0] - 9.6 * np.cos(k * 1.257 + .3)) ** 2 + (q[:, 1] - 9.6 * np.sin(k * 1.257 + .3)) ** 2))
        return o * .8
    P = [Prim(d, c, 18, 'sopa', 's', 1)] + [elip(c + R @ v(r.normal(0, 2.6), r.normal(0, 2.6), 4.4), (2.1, 1.9, 1.5), ['tomate', 'palta', 'mayo'][i % 3], f'p{i}', .8) for i in range(14)]
    m.vol(SIN(P)); return m


def lata():
    """La bebida que suelta la máquina de la combinación: fría, con su estrella y la argolla."""
    m = Marco(-14, -6, 14, 34, 3.); R = giro(0, -16, 9); G9 = R @ giro(0, 90, 0); c = v(0, 14, 0)
    m.vol(SIN([rueda(c, 8.6, 12.4, 1.8, 'tomate', 'cu', 1, G9), rueda(c + R @ v(0, 13.4, 0), 7.4, 1.3, .7, 'papel', 'ta', .6, G9), rueda(c + R @ v(0, -13.2, 0), 7.4, 1.1, .6, 'papel', 'ba', .6, G9), rueda(c + R @ v(0, 4.4, 0), 8.9, 1.1, .3, 'mayo', 'fr', .3, G9), rueda(c + R @ v(0, -6, 0), 8.9, .8, .3, 'mayo', 'fs', .3, G9), elip(c + R @ v(0, 15.2, 1.6), (2.6, .7, 1.7), 'papel', 'ar', .4)]))
    def f(d, p, k):
        x0, y0 = (R @ v(0, 12.9, 0))[:2] + v(0, 0, 0)[:2]; e = [(x0 - .9 + (3.6 if i % 2 == 0 else 1.5) * np.sin(i * np.pi / 5), y0 + (3.6 if i % 2 == 0 else 1.5) * np.cos(i * np.pi / 5)) for i in range(10)]; d.polygon([p(*q) for q in e], fill='#fff6db')
        for x, y, t in ((-5.4, 20, 1), (5.2, 9, .8), (3.8, 22, .7), (-3.8, 5.6, .8)): d.ellipse((*p(x - t * .7, y + t), *p(x + t * .7, y - t)), fill=(226, 246, 255, 235))
    return m.dibujo(f)


if __name__ == '__main__':
    L = [completo().im, sopaipilla().im, lata().im]; H = Image.new('RGBA', (sum(i.width for i in L), max(i.height for i in L))); [H.paste(i, (sum(q.width for q in L[:n]), H.height - i.height)) for n, i in enumerate(L)]
    H.save(RAIZ + '/assets/energia-02.webp', quality=92, method=6); H.resize((H.width * 3, H.height * 3), 3).save(os.path.join(sys.argv[-1], 'energia.png')); print([i.size for i in L], H.size)
