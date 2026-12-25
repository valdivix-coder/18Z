"""Las piezas de los refuerzos, pintadas con `pintor.py`: el que baila, los chinchineros, el casco de CODELKO y los poderes.
Medidas en unidades del juego (un luchador mide 177). De aquí salen `assets/cobre-02.webp` (casco) y, con `aliados.py`, los cuadros de quienes ayudan."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import os
from pintor import *

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../.."))


def arrugas(lista, base=.16):
    """Pliegues de tela: abanicos cortos en las articulaciones y un grano leve en todo el resto."""
    def f(p):
        o = base * ruido(p, .33, 0)
        for c, r, u, fr, a in lista:
            q = p - c; g = np.exp(-(q * q).sum(1) / (r * r)); m = g > .03
            if m.any(): z = np.sin((q[m] @ u) * fr + 3.4 * ruido(q[m], .15, 3)); o[m] += a * g[m] * (1 - np.abs(z)) ** 2.2 * -1.15 * (.45 + .55 * (ruido(q[m], .24, 1) > -.1))
        return o
    return f


# ---------- cuerpo humano ----------
class Traje:
    """Colores por zona. Cada método devuelve (nombres de rampa, tinte)."""
    def __init__(s, **k): s.__dict__.update(dict(ancho=1., panza=0, cadera=1., busto=0, falda=None, cintura=1., pata=1., gr=1., ruedo=0, arruga=1., cuello='piel', mano='piel'), **k)


def rombos(a, b, paso=5.2, w=.07, t=.78):
    x = (a + b) / paso; y = (a - b) / paso
    return np.where((np.abs(x - np.round(x)) < w) | (np.abs(y - np.round(y)) < w), t, 1.).astype(F)


def mano(P, m, f, tipo, mat, g, palma):
    """m: muñeca; f: hacia dónde apunta el antebrazo; palma: hacia dónde mira la palma."""
    s = uni(np.cross(f, palma)); n = uni(np.cross(s, f)); R = np.stack([s, n, f], 1)
    if tipo == 'puno':
        P.append(elip(m + f * 4.6, (4.3, 3.9, 4.6), mat, g, 1.6, R))
        for k in (-3.1, -1.05, 1.05, 3.1): P.append(cono(m + f * 7.6 + s * k - n * 2.2, m + f * 6.6 + s * k + n * 3., 1.75, 1.6, mat, g, .7))
        P.append(cono(m + f * 3.4 + s * 3.6 + n * 1.5, m + f * 6.8 + s * .6 + n * 4.2, 1.7, 1.4, mat, g, .6))
    else:
        P.append(elip(m + f * 4.4, (4.1, 2.3, 4.8), mat, g, 1.6, R)); ab = 1.5 if tipo == 'abierta' else 1.05
        for k, l in ((-3., 12.4), (-1., 14.), (1., 13.6), (3., 11.6)):
            a = m + f * 7.4 + s * k; b = m + f * (l - 2.5) + s * k * ab + n * .6; P += [cono(a, b, 1.5, 1.3, mat, g, .5), cono(b, m + f * l + s * k * ab * 1.05 + n * 1.8, 1.3, 1.05, mat, g, .5)]
        P.append(cono(m + f * 2.6 + s * 3.2, m + f * 6.8 + s * 6.4 + n * 1.2, 1.7, 1.25, mat, g, .9))


def zapatilla(P, t, d, up, g, mats):
    """t: tobillo; d: hacia dónde apunta el pie; up: hacia la canilla."""
    d = uni(d - up * float(d @ up)); s = np.cross(up, d); R = np.stack([s, up, d], 1); suela, capa = mats

    def m(p):
        q = (p - t) @ R; n = np.full(len(p), capa, object); n[(np.abs(q[:, 2] - 3.2) < 1.1) & (q[:, 1] > -3.4)] = suela; n[q[:, 1] < -4.9] = 'blanco' if capa != 'negro' else 'tinta'
        ti = np.ones(len(p), F); ti[np.abs(q[:, 1] + 4.6) < .3] = .5
        if capa != 'negro': ti[(q[:, 2] > 5) & (q[:, 2] < 8.5) & (np.abs(q[:, 0]) < 1.7) & (np.abs((q[:, 2] * 1.0) % 1.3 - .6) < .28) & (q[:, 1] > -3)] = .5
        return n.astype(str), ti
    P += [elip(t + d * 5.2 - up * 3., (4.5, 3.5, 9.6), m, g, 2, R), caja(t + d * 4.6 - up * 5.1, (4.6, 1.7, 10.6), 1.4, m, g, 1.2, R), cono(t - up * .5, t - d * 1.6 - up * 2.8, 4.7, 4.6, m, g, 2)]


def humano(q, tj, cabeza):
    """q: postura en el marco del cuerpo. Devuelve (primitivas, pliegues, articulaciones)."""
    G = giro(*q.get('mundo', (0, 0, 0))); O = v(*q.get('en', (0, 0, 0))); A = lambda a: G @ v(*a) + O; M = lambda *a: G @ giro(*a)
    P = []; ar = []; pel = A(q['pelvis']); Rp = M(*q.get('rp', (0, 0, 0))); tor = A(q['torax']); Rc = M(*q.get('rc', (0, 0, 0))); eje = tor - pel; L2 = float(eje @ eje)

    def marco(p):
        h = np.clip((p - pel) @ eje / L2, -.4, 1.5); k = np.clip(h, 0, 1)[:, None]; c = pel + eje * h[:, None]; X_ = Rp[:, 0] * (1 - k) + Rc[:, 0] * k; Z_ = Rp[:, 2] * (1 - k) + Rc[:, 2] * k
        return ((p - c) * X_).sum(1), h, ((p - c) * Z_).sum(1)
    mt = lambda p: tj.tronco(*marco(p)); an = tj.ancho; X = lambda R, a: R @ v(*a)
    P += [elip(pel + X(Rp, (0, 1, 0)), (12.6 * an, 9.5, 9.2), mt, 'c', 5, Rp), cono(pel + eje * .22 + Rp[:, 2] * .8, pel + eje * .66 + Rc[:, 2] * .6, 10. * an * tj.cintura, 10.4 * an * tj.cintura, mt, 'c', 6),
          elip(tor + X(Rc, (0, .5, -.4)), (15 * an, 13.5, 10.2), mt, 'c', 6, Rc), *[elip(tor + X(Rc, (6.6 * s * an, 2.6 - 1.4 * tj.busto, 6.2 + .5 * tj.busto)), (7.4 - .8 * tj.busto, 5.6 + .4 * tj.busto, 4.4 + 1.2 * tj.busto), mt, 'c', 2.4, Rc) for s in (1, -1)]]
    if tj.falda: P += tj.falda(pel, eje, Rp, G)
    if tj.panza: P.append(elip(pel + eje * .38 + Rp[:, 2] * 4.4, (9.5, 9.5, 7.5), mt, 'c', 5, Rp))
    cu = tor + X(Rc, (0, 12.5, -.5)); cz = tor + X(Rc, q.get('cab', (0, 29, 1.5))); Rh = M(*q.get('rh', (0, 0, 0)))
    for s, hN, po, pN, _, pie in ((1, *q['der']), (-1, *q['izq'])):
        ho = tor + X(Rc, (15.6 * s * an, 9 + hN.get('sube', 0), -.6)); P.append(cono(cu + Rc[:, 1] * 1.5, ho, 4.6, 5.6, mt, 'c', 5))
        co, mu = codo(ho, A(hN['a']), 25, 22, G @ v(*hN['codo'])); f = uni(mu - co); g = 'c' if hN.get('une', 1) else 'b%d' % s; u = uni(co - ho)
        mb = lambda p, a=ho, b=co: tj.brazo(((p - a) @ (b - a)) / float((b - a) @ (b - a)), p); ma = lambda p, a=co, b=mu: tj.antebrazo(((p - a) @ (b - a)) / float((b - a) @ (b - a)), p)
        P += [elip(ho + u * 1.5, (7.1 * tj.gr,) * 3, mb, g, 4), cono(ho, co, 5.9 * tj.gr, 4.7 * tj.gr, mb, g, 4), elip(ho + u * 13 + uni(G @ v(0, .3, 1)) * 1.2, (5.7 * tj.gr ** 1.6,) * 3, mb, g, 4), cono(co, mu, 4.9 * tj.gr, 3.4, ma, g, 2.5), elip(co + f * 6.5, (5.4 * tj.gr,) * 3, ma, g, 5)]
        mano(P, mu, f, hN.get('m', 'puno'), tj.mano, 'm%d' % s, G @ v(*hN.get('palma', (0, 0, -1)))); ar += [(co, 8, f, 1.5, .55), (ho + u * 6, 8, u, 1.1, .35), (mu - f * 3, 5, f, 2.2, .4)]
        ca = pel + X(Rp, (7. * s * an, -3.5, 0)); ro, to = codo(ca, A(pN), 32 * tj.pata, 30.5 * tj.pata, G @ v(*po)); w = uni(ro - ca); c = uni(to - ro); atras = -uni(G @ v(*po))
        mm = lambda p, a=ca, b=ro: tj.muslo(((p - a) @ (b - a)) / float((b - a) @ (b - a)), p); mp = lambda p, a=ro, b=to: tj.pierna(((p - a) @ (b - a)) / float((b - a) @ (b - a)), p)
        P += [cono(ca, ro, 10.1 * tj.gr ** .7, 6.7, mm, 'c', 5), elip(ca + w * 14 - atras * 2.2, (8.6 * tj.gr,) * 3, mm, 'c', 6), elip(ro - atras * 1.4, (6.3, 6.3, 6.3), mm, 'c', 3), cono(ro, to, 6.2, 4.1, mp, 'c', 3), elip(ro + c * 10 * tj.pata + atras * 2.4, (5.8, 5.8, 5.8), mp, 'c', 6)]
        if tj.ruedo:                                                    # pantalón recto: cae suelto y termina parejo sobre el zapato
            pr = cono(ro + c * 2, to - c * 1.5, 6.9, tj.ruedo, mp, 'c', 3); dc = pr.d; pr.d = lambda p, dc=dc, t=to - c * 1.5, c=c: np.maximum(dc(p), (p - t) @ c); P.append(pr)
        # La cadera acompaña al muslo: un solo volumen, sin globos.
        P.append(elip(pel + X(Rp, (6.1 * s * an, -2.6, -5.6)) + w * 1.5, (7.7 * tj.cadera, 8.2 * tj.cadera, 7.2 * tj.cadera), mt, 'c', 4.6, Rp))
        zapatilla(P, to - c * 0 + v(0, 0, 0), G @ v(*pie), -c if q.get('punta') else uni(-c * .35 + G @ v(0, 1, 0) * .65), 'z%d' % s, tj.zapato)
        ar += [(ro - atras * 3, 6.5, c, 1.15, .36), (ro + atras * 5, 7, c, 1.6, .5), (ca - atras * 6, 9, uni(w + Rp[:, 0] * .5 * s), 1.0, .5), (to - c * 3, 5, c, 1.7, .36)]
    if tj.cadera:                                                       # de espaldas: una costura al medio, no un hueco
        P.append(elip(pel + X(Rp, (0, -1.5, -5.2)), (5, 8.4, 6.2), mt, 'c', 4, Rp))
    ar += [(pel + eje * .35, 13, uni(eje), 1.15, .42), (tor + X(Rc, (11, 3, 4)), 8, uni(Rc[:, 0] + Rc[:, 1]), 1.1, .4), (tor + X(Rc, (-11, 3, 4)), 8, uni(-Rc[:, 0] + Rc[:, 1]), 1.1, .4)]
    ar = [(a_, b_, c_, d_, e_ * tj.arruga) for a_, b_, c_, d_, e_ in ar]
    P.append(cono(cu - Rc[:, 1] * 2, cz - Rh[:, 1] * 6, 5.4, 5., tj.cuello, 'n', 2)); cabeza(P, cz, Rh)
    return P, arrugas(ar)


# ---------- el bailarín ----------
def _tronco_rojo(u, h, w):
    a = np.interp(h, [.0, .12, .45, .8, .98, 1.5], [9.6, 8.2, 7.2, 10.5, 30, 30]); a = np.where(w < 0, a * .92, a); n = np.full(len(u), 'azul', object); r = (np.abs(u) < a) & (h > .1); n[r] = 'rojo'
    ci = np.abs(h - .07) < .055; n[ci] = 'rojo'; t = np.ones(len(u), F); t[r & (np.abs(u) < .3) & (w > 0) & ((h * 31 % 1.7) < 1.1)] = .5; t[r & (np.abs(np.abs(h - .74) - .004 * u * u * .3) < .011) & (w > 0)] = .6      # costuras de costurera: sin malla, que de lejos parecía otra cosa
    t[(np.abs(np.abs(u) - a) < .34) & (h > .1)] = .38; t[np.abs(np.abs(h - .07) - .055) < .011] = .38                          # costuras
    t[(w < -4) & (np.abs(u) < .34) & (h < .0) & (h > -.33)] = .42; t[(h < -.08) & (np.abs(h + .10 - .0009 * u * u) < .012) & (w > 0) & (np.abs(u) < 8)] = .6
    cie = (w < 0) & (np.abs(u) < .55) & (h > .14); t[cie] = np.where((h[cie] * 31 % 1.5) < .7, .30, 1.25)                       # el cierre
    return n.astype(str), t


def _tramo(corte, arriba, abajo, rombo=None):
    def f(h, p):
        n = np.where(h < corte, arriba, abajo); t = np.ones(len(h), F); t[np.abs(h - corte) < .018] = .35; t[np.abs(h - corte - .07) < .010] = .62
        return n, t
    return f


def mascara(P, c, R):
    def m(p):
        q = (p - c) @ R; n = np.full(len(p), 'rojo', object); t = np.ones(len(p), F); x, y, z = q.T
        t[(np.abs(x) < .32) & ((y * 1.1 % 1.7) < 1.15) & ((z < 0) | (y > 3) | (y < -9))] = .42; t[(np.abs(np.abs(x) - (8.4 + y * .06)) < .3) & (y > -9) & ((y % 1.7) < 1.15)] = .5; t[np.abs(y + 11.6) < .45] = .4
        for s in (1, -1):
            a = x * s - 4.7; b = y - .4; A, B = a * .93 + b * .37, b * .93 - a * .37; k = (A / 4.4) ** 2 + (B / (2.75 + .28 * A)) ** 2; f = z > 0
            n[(k < 1.75) & f] = 'tinta'; n[(k < 1) & f] = 'ojo'; t[(k < 1.75) & f] = 1
        return n.astype(str), t
    P += [elip(c + R @ v(0, 2.6, -.6), (10.1, 11.4, 11.4), m, 'h', 4, R), elip(c + R @ v(0, -5.4, 2.1), (7.9, 8.6, 8.8), m, 'h', 5, R), cono(c + R @ v(0, .5, 9.6), c + R @ v(0, -3.4, 11.2), 1.5, 1.9, m, 'h', 2.2)]


BAILARIN = Traje(ancho=1., panza=0, cadera=1., tronco=_tronco_rojo, brazo=_tramo(.86, 'rojo', 'azul'), antebrazo=_tramo(.42, 'azul', 'rojo'), mano='rojo', muslo=_tramo(9, 'azul', 'azul'), pierna=_tramo(.52, 'azul', 'rojo'), zapato=('rojo', 'blanco'), cuello='piel')
# Postura: `der`/`izq` = (mano, polo de rodilla, tobillo, -, punta del pie). La mano: a=muñeca, codo=hacia dónde dobla.
POSES = {
    'frente': dict(mundo=(-22, 0, 0), pelvis=(3, 71, 0), torax=(-1, 101, 0), rp=(0, 0, 7), rc=(0, 0, -5), rh=(16, 4, 6), cab=(0, 29, 1.5),
                   der=(dict(a=(20, 80, 9), codo=(1, -.1, -.5), palma=(-1, 0, 0), m='abierta'), (.35, 0, 1), (17, 6, 6), 0, (.35, 0, 1)), izq=(dict(a=(-24, 142, 6), codo=(-1, -.3, 0), palma=(0, 0, 1), m='abierta', sube=3), (-.4, 0, 1), (-16, 6, -3), 0, (-.5, 0, 1))),
    'perfil': dict(mundo=(62, 0, 0), pelvis=(0, 67, -8), torax=(0, 95, 6), rp=(0, 24, 0), rc=(0, 16, 0), rh=(-22, -4, 0), cab=(0, 28, 5),
                   der=(dict(a=(15, 78, -8), codo=(.5, .1, -1), palma=(-1, 0, 0), m='abierta'), (.1, 0, 1), (9, 6, -6), 0, (.1, 0, 1)), izq=(dict(a=(-13, 134, -22), codo=(-1, .2, -.4), palma=(0, 0, 1), m='abierta', sube=4), (0, 0, 1), (-9, 6, 9), 0, (0, 0, 1))),
    'espalda': dict(mundo=(158, 0, 0), pelvis=(-3, 71, 0), torax=(1, 101, 1), rp=(0, 6, -7), rc=(0, 2, 5), rh=(-52, 2, 0), cab=(0, 29, 2),
                    der=(dict(a=(24, 141, 4), codo=(1, -.3, 0), palma=(0, 0, 1), m='abierta', sube=3), (.3, 0, 1), (16, 6, -3), 0, (.4, 0, 1)), izq=(dict(a=(-19, 80, 6), codo=(-1, 0, -.6), palma=(1, 0, 0), m='abierta'), (-.3, 0, 1), (-16, 6, 6), 0, (-.4, 0, 1))),
}


POSES.update({
    'caderazo': dict(mundo=(-66, 0, 0), pelvis=(0, 66, -13), torax=(0, 93, 8), rp=(0, 30, 0), rc=(0, 24, 0), rh=(24, -10, 0), cab=(0, 28, 5),
                     der=(dict(a=(15, 122, 30), codo=(.8, -.7, .2), palma=(0, 0, 1)), (.1, 0, 1), (9, 6, 12), 0, (0, 0, 1)), izq=(dict(a=(-14, 116, 32), codo=(-.8, -.7, 0), palma=(0, 0, 1)), (0, 0, 1), (-10, 6, -6), 0, (0, 0, 1))),
    'poste': dict(mundo=(-14, 0, 78), en=(66, 108, 0), pelvis=(0, 0, 0), torax=(-5, 30, 0), rp=(0, 0, 8), rc=(0, 0, 14), rh=(-10, 0, 0), cab=(0, 28, 2),
                  der=(dict(a=(5, 84, 5), codo=(1, -.2, 0), palma=(0, 0, 1), sube=5), (.5, 0, 1), (22, -58, 0), 0, (.2, -1, .5)), izq=(dict(a=(-13, 83, 7), codo=(-1, 0, 0), palma=(0, 0, 1), sube=5), (-.2, 0, 1), (-6, -66, 2), 0, (0, -1, .5)), punta=1),
    'manos': dict(mundo=(14, 0, 180), en=(0, 156, 0), pelvis=(0, 62, 0), torax=(0, 92, 0), rc=(0, 0, 0), rh=(6, 0, 0), cab=(0, 27, 3),
                  der=(dict(a=(17, 146, 4), codo=(1, 0, .3), palma=(0, 0, 1), m='abierta', sube=4), (.8, .4, .6), (56, 24, 6), 0, (1, -.3, .3)), izq=(dict(a=(-17, 146, 4), codo=(-1, 0, .3), palma=(0, 0, 1), m='abierta', sube=4), (-.7, .5, .6), (-50, 38, 8), 0, (-.7, -.8, .3)), punta=1),
})
RECT = {'poste': (-40, 60, 150, 166), 'manos': (-76, -4, 76, 160), 'caderazo': (-56, -6, 44, 162)}


def bailarin(pose, **k):
    P, a = humano(POSES[pose], BAILARIN, mascara); return P, a


# ---------- CODELKO ----------
def logo(alto, letra=True, tono='#e07a28'):
    """Todo en naranjo: el anillo y la cruz del cobre. Adentro va el signo peso; la cruz es un hueso. Devuelve una máscara L."""
    k = alto / 100; W = int(100 * k * (1.24 if letra else .66)); im = Image.new('L', (W * 4, int(alto) * 4), 0); d = ImageDraw.Draw(im); c = W * 2; u = lambda n: n * k * 4; top = 0 if letra else 6
    esc = (.75 if letra else .94); U = lambda n: u(n * esc); Y = lambda n: u(top) + U(n)
    d.ellipse([c - U(29), Y(1), c + U(29), Y(59)], fill=255); d.ellipse([c - U(20.5), Y(9.5), c + U(20.5), Y(50.5)], fill=0)                          # el anillo
    d.rectangle([c - U(4.1), Y(56), c + U(4.1), Y(92)], fill=255)
    def hueso(x0, x1, y, g, n):
        d.rectangle([c + U(x0), Y(y - g), c + U(x1), Y(y + g)], fill=255)
        for x, s in ((x0, -1), (x1, 1)):
            for e in (-1, 1): d.ellipse([c + U(x) + s * U(1) - U(n), Y(y) + e * U(n * .82) - U(n), c + U(x) + s * U(1) + U(n), Y(y) + e * U(n * .82) + U(n)], fill=255)
    hueso(-17, 17, 74, 3.7, 6.)
    for e in (-1, 1): d.ellipse([c + e * U(4.8) - U(6), Y(93) - U(6), c + e * U(4.8) + U(6), Y(93) + U(6)], fill=255)                          # la punta de abajo, también hueso
    f = ImageFont.truetype(RAIZ + '/assets/bungee.ttf', int(U(37))); b = d.textbbox((0, 0), '$', font=f); d.text((c - (b[0] + b[2]) / 2, Y(30) - (b[1] + b[3]) / 2), '$', font=f, fill=255)
    if letra:
        f = ImageFont.truetype(RAIZ + '/assets/bungee.ttf', int(u(25.5))); b = d.textbbox((0, 0), 'CODELKO', font=f); d.text((c - (b[0] + b[2]) / 2, u(99.5) - b[3]), 'CODELKO', font=f, fill=255)
    return im.resize((W, int(alto)), Image.LANCZOS)


_marca = None


def casco(dir=1, tono='amarillo', placa=True):
    """Casco de minero visto a tres cuartos, mirando a la derecha: copa con nervio, ala, visera y la lámpara encendida al frente.
    Origen: el centro de la cabeza a la altura del ala. La marca va del lado de quien mira; con `dir` -1 sale ya invertida, para
    que al dar vuelta el dibujo se lea derecha."""
    global _marca
    if _marca is None: _marca = np.asarray(logo(900), F) / 255
    H, W = _marca.shape; alto = 16.4; ancho = alto * W / H; cx, cy = -5.4, 11.6; copa, marca = tono, 'marca'
    R = giro(52, 0, 0); f = R[:, 2]; l = R[:, 0]                                             # hacia dónde mira y su costado
    def m(p):
        x = (p[:, 0] - cx) * dir * 1.; y = p[:, 1] - cy; i = np.clip(((.5 - y / alto) * H), 0, H - 1).astype(int); j = np.clip((x / ancho + .5) * W, 0, W - 1).astype(int)
        d = (np.abs(y) < alto / 2) & (np.abs(x) < ancho / 2) & (p[:, 2] > 0); k = np.where(d, _marca[i, j], 0) > .5; q = p @ R; t = np.ones(len(p), F)
        t[(np.abs(np.abs(q[:, 0]) - 4.6) < .45) & (p[:, 1] > 6)] = .72                                    # el nervio que cruza la copa
        n = np.where(k, marca, copa).astype(object)
        if placa: e = np.sqrt((x / 14.6) ** 2 + ((y + .2) / 10.) ** 2); n[(e < 1) & ~k & (p[:, 2] > 0)] = 'casblanco'; t[(np.abs(e - 1) < .045) & (p[:, 2] > 0)] = .5
        return n.astype(str), t
    c = lambda q: Prim(lambda p: np.maximum(q.d(p), -p[:, 1] - .5), q.c, q.r, q.mat, q.g, q.k)
    P = [c(elip(v(0, 0, 0), (20.6, 23.4, 23.4), m, 'copa', 1, R))]
    def ala(p):
        q = p @ R; a = np.sqrt((q[:, 0] / 23.6) ** 2 + (q[:, 2] / np.where(q[:, 2] > 0, 31., 25.6)) ** 2) - 1; y = q[:, 1] + .7 + .0035 * np.maximum(q[:, 2] - 10, 0) ** 2
        return np.sqrt(np.maximum(a * 22, 0) ** 2 + np.maximum(np.abs(y) - .7, 0) ** 2) - .9
    P.append(Prim(ala, v(0, 0, 0), 34, copa, 'ala', 1))
    P.append(Prim(lambda p: np.maximum(np.sqrt(((p @ R)[:, 0] / 21.2) ** 2 + ((p @ R)[:, 2] / 24.) ** 2) * 21 - 21, np.abs(p[:, 1] - 2.) - 1.) * .8, v(0, 2., 0), 25, 'cinto', 'cinto', 1))
    L = f * 24.5 + v(0, 11, 0); RL = giro(52, -4, 0)                                          # la lámpara
    P += [caja(f * 21.5 + v(0, 10.5, 0), (5.6, 5.4, 2.6), 1.2, 'negro', 'base', 1, RL), rueda(L, 6.4, 3.1, 1., 'acero', 'lamp', 1, RL), rueda(L + f * 2.4, 4.9, 1.5, .8, 'luz', 'vid', 1, RL)]
    for q in P: q.rel = 0
    return P, None


def lingote(c, R, g='l', e=1.):
    def m(p):
        q = (p - c) @ R / e; t = np.ones(len(p), F); ar = q[:, 1] > 3.1; t[ar & (np.abs(np.abs(q[:, 0]) - 6.4) < .4) & (np.abs(q[:, 2]) < 2.6)] = .6; t[ar & (np.abs(np.abs(q[:, 2]) - 2.6) < .4) & (np.abs(q[:, 0]) < 6.4)] = .6; b_ = (q[:, 0] * .8 + q[:, 1] + 40) % 9; t[(b_ < 1.1) & ~ar] = 1.3; return 'cobre', t
    return [caja(c, (11 * e, 3.7 * e, 5.2 * e), 1., m, g, 1, R, .13)]


# ---------- los poderes ----------
def panal(R=None):
    """Un pañal usado y mal cerrado. 27 de ancho: a escala de la mano que lo tira."""
    R = giro(-16, 20, 0) if R is None else R

    def d(p):
        q = p @ R; x, y, z = q.T; b = (np.sqrt((x / 13.6) ** 2 + (y / 11.) ** 2 + (z / 9.2) ** 2) - 1) * 9.2; borde = 5.2 + .022 * x * x
        o = np.maximum(b, y - borde); o = np.maximum(o, -(np.sqrt((x / 11.6) ** 2 + ((y - 7) / 7.) ** 2 + (z / 7.) ** 2) - 1) * 6.4)
        for s in (1, -1): o = np.maximum(o, 6.6 - np.sqrt((x * .72 - s * 11.4) ** 2 + (y + 8.4) ** 2 + (z * .42) ** 2))                    # las piernas
        return o * .7

    def m(p):
        q = p @ R; x, y, z = q.T; n = np.full(len(p), 'panal', object); t = np.ones(len(p), F); k = ruido(p, .5, 1); borde = 5.2 + .022 * x * x; f = z > 0
        man = (x - .6) ** 2 / 17 + (y + 4.6) ** 2 / 14 + .55 * k; n[(man < 1) & f] = 'caca'; t[(man > 1) & (man < 1.7) & f] = .84
        ad = (np.sqrt((x / 11.9) ** 2 + ((y - 7) / 7.2) ** 2 + (z / 7.2) ** 2) < 1.03) & (y < borde + .3); n[ad & (y < 2.4 + 1.6 * k)] = 'caca'
        for s in (1, -1): c = (np.abs(x * s - 9.) < 3.) & (np.abs(y - 3.1 - .02 * x * x) < 1.9) & f & ~ad; n[c] = 'cinta'; c = (np.abs(x * s - 9.) < 3.4) & (np.abs(y - 3.1 - .02 * x * x) < 2.3) & f & ~ad & (n != 'cinta'); t[c] = .55
        t[(np.abs(y - borde + 1.1) < .25) & ~ad] = .7; pi = np.sqrt((np.abs(x) * .72 - 11.4) ** 2 + (y + 8.4) ** 2 + (z * .42) ** 2); t[(np.abs(pi - 7.7) < .28) & ~ad] = .72; return n.astype(str), t
    return [Prim(d, v(0, 0, 0), 16, m, 'p', 1)], arrugas([(R @ v(8, -3, 6), 7, R @ uni(v(1, 1, 0)), 1.2, .5), (R @ v(-8, -3, 6), 7, R @ uni(v(1, -1, 0)), 1.2, .5)], .16)


def guagua(R=None, cara='rie'):
    """Una guagua envuelta como tamal: 38 de largo contra los 177 de quien la tira."""
    R = giro(-14, 8, 0) if R is None else R; A = lambda *a: R @ v(*a)

    def manta(p):
        q = p @ R; x, y, z = q.T; n = np.full(len(p), 'tela', object); f = (y - x * .55 + 60) % 7.4; n[(f < 1.5) & (y < 4.5)] = 'raya'; t = np.ones(len(p), F)
        t[np.abs(y + 3.5 - x * .9 - .03 * x * x) < .42] = .55; t[(np.abs(y + 11.5 + x * .75) < .36) & (x < 5)] = .62; return n.astype(str), t

    def piel(p):
        q = (p - A(0, 11.4, 2)) @ R; x, y, z = q.T; n = np.full(len(p), 'guata', object); t = np.ones(len(p), F); f = z > 0
        for s in (1, -1):
            n[((x * s - 3.5) ** 2 + (y + 1.7) ** 2 < 2.1) & f] = 'rubor'; o = (x * s - 2.35) / 1.25; n[(np.abs(y - .55 - .55 * (1 - o * o)) < .42) & (np.abs(o) < 1) & f] = 'tinta'
        b = x / 1.7; n[(np.abs(b) < 1) & (y < -1.9) & (y > -1.9 - 1.5 * (1 - b * b)) & f] = 'tinta'; return n.astype(str), t
    P = [elip(A(0, -4, 0), (9.8, 14.5, 8.6), manta, 'm', 4, R), elip(A(0, -15, .5), (6.3, 5.4, 6), manta, 'm', 5, R), elip(A(0, 11, -1.5), (8.8, 8.6, 7.4), manta, 'm', 4, R), elip(A(3, 18.6, -1.2), (2.3, 2.9, 2.2), manta, 'm', 2.6, R),
         elip(A(0, 11.2, 2.), (6.3, 6.3, 6.2), piel, 'cara', 1, R), elip(A(0, 10.4, 8.), (1., .8, .8), 'guata', 'cara', 1, R), cono(A(-.4, 15.9, 6.2), A(1.4, 17.6, 7.2), .8, .35, 'pelo', 'pelo', 1)]
    return P, arrugas([(A(0, 2, 7), 10, A(*uni(v(.4, 1, 0))), 1.1, .7), (A(0, -13, 5), 8, A(1, 0, 0), 1.3, .8), (A(7, 9, 2), 6, A(0, 1, 0), 1.4, .6), (A(-7, 9, 2), 6, A(0, 1, 0), 1.4, .6)], .14)


def gallina(ala=0., R=None):
    """Gallina blanca en pleno vuelo: 44 de alto. `ala`: de -1 (abajo) a 1 (arriba). Mira a la derecha."""
    R = giro(0, 0, 10) if R is None else R; A = lambda *a: R @ v(*a); P = []

    def plu(p):
        q = p @ R; a = q[:, 0] * .9 + 40; b = q[:, 1] * 1. + 40; f = np.floor(b / 2.6); u = (a / 3.4 + .5 * (f % 2)) % 1 - .5; w = (b / 2.6) % 1; t = np.where(w < .16 + .9 * u * u * 1.6, .80, 1.).astype(F); t[q[:, 0] > 9] = 1; return 'gallina', t
    P += [elip(A(0, 0, 0), (13.5, 10.8, 9.4), plu, 'g', 5, R), elip(A(7.5, 3, 0), (8.4, 9, 8), plu, 'g', 5, R), cono(A(10, 6, 0), A(14.6, 18, 0), 6.4, 4.4, plu, 'g', 4), elip(A(15.2, 20.2, 0), (5.2, 5., 4.7), plu, 'g', 2.4, R)]

    def ojo(p):
        q = (p - A(16.6, 21., 4.)) @ R; r = q[:, 0] ** 2 + q[:, 1] ** 2; return np.where(r < .75, 'tinta', np.where(r < 2.1, 'pico', 'cresta')), None
    P.append(elip(A(16.6, 21., 3.9), (1.9, 1.9, 1.3), lambda p: (ojo(p)[0], np.ones(len(p), F)), 'ojo', .5, R))
    P += [cono(A(19.2, 20.2, 0), A(24.2, 19.0, 0), 2.2, .45, 'pico', 'pi', 1), cono(A(18.8, 18.9, 0), A(22.4, 17.4, 0), 1.6, .4, 'pico', 'pi2', 1)]
    for x, y, r in ((11.6, 25.4, 2.1), (14.4, 27.2, 2.5), (17.4, 26.2, 2.1)): P.append(elip(A(x, y, 0), (r, r * 1.35, 1.3), 'cresta', 'cr', 1.4, R))
    P += [elip(A(18.4, 15.2, 1.2), (1.6, 2.9, 1.2), 'cresta', 'ba', 1, R), elip(A(17., 15.4, -1), (1.5, 2.6, 1.2), 'cresta', 'ba', 1, R)]
    for i, a in enumerate((58, 40, 22, 4)): t = np.radians(180 - a); P.append(cono(A(-9, 3, (i - 1.5) * 1.6), A(-9 + np.cos(t) * 16, 3 + np.sin(t) * 15, (i - 1.5) * 2.6), 3.2, 1.9, 'gallina', 'co%d' % i, 1))
    for z, g in ((7.6, 'a'), (-7.6, 'z')):
        for i in range(6):
            t = np.radians(118 + 34 * ala - i * -13); L = 21 - i * 1.7; b = A(2 - i * 1.2, 4, z); P.append(cono(b, b + (R @ v(np.cos(t) * L, np.sin(t) * L, z * .75)), 3.1, 1.55, 'gallina', '%s%d' % (g, i), 1))
    for z in (2.4, -2.4):
        r = A(-1, -9, z); t = A(-6, -15, z); P.append(cono(r, t, 1.5, 1.1, 'pico', 'pt', 1))
        for a in (150, 185, 222): P.append(cono(t, t + R @ v(np.cos(np.radians(a)) * 5, np.sin(np.radians(a)) * 5, 0), 1., .5, 'pico', 'pt', .6))
    return P, lambda p: .22 * ruido(p, .7, 0)


def pluma(largo=30, ancho=8.5, esc=2.5, semilla=1, curva=.16):
    """Pluma de boa, rosada y con barbas sueltas. Se dibuja barba por barba. Apunta a la derecha."""
    r = np.random.RandomState(semilla); k = esc * 4; W, H = int((largo + 8) * k), int((ancho * 2 + 12) * k); im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im); X0, Y0 = 4 * k, H / 2 + curva * largo * k * .35
    eje = lambda t: (X0 + t * largo * k, Y0 - np.sin(t * np.pi * .9) * curva * largo * k); cols = ['#7c1048', '#b81f6c', '#e23f92', '#f76bb0', '#ffa3cf', '#ffd3e8']; B = []
    for i in range(150):
        t = .16 + .84 * (i / 150); an = np.sin(min(1, (t - .1) * 1.15) ** .75 * np.pi) ** .62 * ancho * (1 if i % 11 else .62)
        for s in (1, -1):
            x, y = eje(min(t, .985)); a = an * r.uniform(.84, 1.08) + 1.2; ix = r.uniform(.62, .84) * a; B.append((x, y, x + ix * k + .8 * k, y + s * a * k * .78, s, r.randint(0, 3), t))
    for x, y, u, w, s, c, t in B:
        c = c + (2 if s < 0 else 1) + (1 if t > .75 and s < 0 else 0); d.line([(x, y), (mez(x, u, .55), mez(y, w, .7)), (u, w)], fill=cols[min(5, c)], width=int(1.15 * k), joint='curve')
    q = [eje(t) for t in np.linspace(-.02, .93, 40)]
    for i in range(39): d.line([q[i], q[i + 1]], fill='#8d2a5c', width=int((1.7 - i * .03) * k * .8))
    for i in range(39): d.line([(q[i][0], q[i][1] - .25 * k), (q[i + 1][0], q[i + 1][1] - .25 * k)], fill='#ffe9f3', width=max(1, int((1. - i * .022) * k * .55)))
    al = np.asarray(im)[..., 3] > 90; gr = nd.distance_transform_edt(~al) < 1.6 * k; o = np.zeros((H, W, 4), np.uint8); o[gr] = (10, 7, 16, 255); o = Image.fromarray(o, 'RGBA'); o.alpha_composite(im)      # contorno parejo
    return o.resize((W // 4, H // 4), Image.LANCZOS)


# ---------- caras y pelo ----------
rampa('cejas', ['#0c0710', '#140c16', '#1d1220', '#2a1b2c', '#3a293a']); rampa('labio', ['#5a0f1e', '#8a1a2e', '#b52a40', '#d2465a', '#ee7d88'], .3)
rampa('verde', ['#1f5a3a', '#2f7d50', '#4aa56c', '#6fc48c', '#a3e0b4']); rampa('cafe', ['#1c0d08', '#2c1610', '#40221a', '#5a3428', '#7a4b3a'])
rampa('castano', ['#140a0a', '#27130f', '#40221a', '#623727', '#9a6142'], .3, 12); rampa('cobrizo', ['#2a0a08', '#4e140e', '#7d2716', '#b0452a', '#e07c4a'], .3, 12)
rampa('rubio', ['#4a2c0c', '#7a4e18', '#b07c2c', '#dcab4c', '#f8dc8c'], .3, 12); rampa('negropelo', ['#05040a', '#0f0c19', '#1d182b', '#332b47', '#6a5f88'], .35, 10)
rampa('traje', ['#070a18', '#10162e', '#1b2446', '#2a3560', '#45527f']); rampa('camisa', ['#6d7590', '#a3abc2', '#d3d9e6', '#eef1f7', '#ffffff'])
rampa('burdeo', ['#22060f', '#410c1d', '#66152e', '#8a2341', '#b43f5c']); rampa('jean', ['#0d1a30', '#182c4e', '#274575', '#3a619b', '#5f8ac0'])
rampa('leo', ['#4b2b0c', '#80501a', '#b87c30', '#dca552', '#f5cd84']); rampa('mancha', ['#0d0605', '#1c0d08', '#2e160c', '#472414', '#5e3420']); rampa('boa', ['#6e0f43', '#a81d68', '#dc3a90', '#f669b2', '#ffb0d8'])
rampa('morado', ['#170a2e', '#2b1452', '#452380', '#6338ab', '#8d5fd4']); rampa('barba', ['#4a2a22', '#6b4132', '#8c5a44', '#a8735a', '#c18c70'])


def cara(P, c, R, piel='piel', ojos='cafe', labio=None, ceja='cejas', bigote=None, barba=0, sonrie=.6, ancha=1., mandi=1., lentes=None, pest=0, ceno=0.):
    """Una cara en el marco de la cabeza. Todo lo pintado mide en unidades: un ojo son 3,4 de ancho."""
    def m(p):
        q = (p - c) @ R; x, y, z = q.T; n = np.full(len(p), piel, object); t = np.ones(len(p), F); f = z > 1
        if barba: b = (y < -4.6 + .10 * np.abs(x)) & (y > -15) & (np.abs(ruido(p, 1.6, 2)) * barba > .12); n[b] = 'barba'
        for s in (1, -1):
            u = x * s - 3.95 * ancha; w = y - .7; ex = u / 1.95; al = 1.12 * np.sqrt(np.clip(1 - ex * ex, 0, 1)); o = (np.abs(ex) < 1) & (w < al) & (w > -.82 * al) & f; n[o] = 'ojo'
            ir = ((u - .15 * (1 if s > 0 else -1)) ** 2 + (w - .1) ** 2); n[o & (ir < 1.0)] = ojos; n[o & (ir < .28)] = 'tinta'; n[o & ((u - .45) ** 2 + (w - .5) ** 2 < .10)] = 'ojo'
            pa = (np.abs(ex) < 1.12 + .22 * pest) & (np.abs(w - 1.12 * np.sqrt(np.clip(1 - (ex * .92) ** 2, 0, 1)) - .12 - .22 * pest * np.clip(ex, 0, 1)) < .34 + .18 * pest) & f; n[pa] = 'tinta'; t[(np.abs(ex) < .9) & (np.abs(w + .95 * np.sqrt(np.clip(1 - ex * ex, 0, 1))) < .2) & f] = .66
            ce = (np.abs(u - .2) < 2.75) & (np.abs(w - 3.1 - .42 * (1 - ((u - .4) / 2.6) ** 2) - ceno * u * .22) < .46 - .07 * u) & f; n[ce] = ceja; t[((u + .2) ** 2 / 9 + (y + 3.6) ** 2 / 5 < 1) & f & (n == piel)] *= 1.05
        yb = -6.5 + .05 * sonrie * x * x; an = 3.1 if not labio else 2.7; bo = np.abs(x) < an
        if labio: g = 1.05 * (1 - (x / an) ** 2); n[bo & (y < yb + g * .8) & (y > yb - g * 1.2) & f] = labio
        n[bo & (np.abs(y - yb) < .24) & f] = 'tinta'
        if sonrie > 1: d_ = (np.abs(x) < 2.5) & (y < yb - .1) & (y > yb - 1.35 * (1 - (x / 2.6) ** 2)) & f; n[d_] = 'ojo'
        if bigote: n[(np.abs(x) < 4.4) & (np.abs(y + 4.75 + .045 * x * x) < 1.05 - .12 * np.abs(x)) & f] = bigote
        if lentes:
            for s in (1, -1): k = np.sqrt((x * s - 4.1) ** 2 + (y - .3) ** 2); n[(np.abs(k - 3.35) < .42) & f] = lentes
            n[(np.abs(x) < 1) & (np.abs(y - .8) < .3) & f] = lentes; n[(np.abs(x) > 7.2) & (np.abs(y - .9) < .35) & (z > -2)] = lentes
        return n.astype(str), t
    a = ancha; n0 = len(P)
    P += [elip(c + R @ v(0, 3, -.8), (8.9 * a, 10.4, 10.4), m, 'h', 4, R), elip(c + R @ v(0, -4.6, 1.8), (6.8 * a * mandi, 8.1, 7.6), m, 'h', 5, R), cono(c + R @ v(0, 1.2, 8.9), c + R @ v(0, -2.8, 10.6), 1., 1.45, m, 'h', 2.),
          *[elip(c + R @ v(1.1 * s, -3.1, 9.6), (1., .85, 1.1), m, 'h', 1.2, R) for s in (1, -1)], *[elip(c + R @ v(8.5 * a * s, -.4, -.6), (1.3, 2.7, 1.9), piel, 'or%d' % s, 1, R) for s in (1, -1)]]
    for q_ in P[n0:]: q_.rel = 0


def mechon(P, pts, r0, r1, mat, g, k=1.6):
    n = len(pts) - 1
    for i in range(n): P.append(cono(pts[i], pts[i + 1], mez(r0, r1, i / n), mez(r0, r1, (i + 1) / n), mat, g, k))


def agranda(P, c, k):
    """Agranda unas piezas alrededor de `c`: la cabeza de un niño."""
    for q in P:
        d, m = q.d, q.mat; q.d = lambda p, d=d: k * d(c + (p - c) / k); q.c = c + (q.c - c) * k; q.r *= k
        if callable(m): q.mat = lambda p, m=m: m(c + (p - c) / k)


def melena(P, c, R, mat, largo=34, ola=2.4, vuelo=0., corta=False, partido=2., vol=1.):
    """Casquete partido al lado y mechones que caen por detrás de los hombros y a los costados de la cara."""
    A = lambda *a: c + R @ v(*a); n0 = len(P)
    ca = lambda p: (np.full(len(p), mat), np.where((np.abs((((p - c) @ R)[:, 0] - partido) + .02 * ((p - c) @ R)[:, 1]) < .3) & (((p - c) @ R)[:, 1] > 6), .4, 1.).astype(F))
    q = elip(A(0, 4.4, -1.8), (10.3 * vol, 11.2, 11.5), ca, 'pelo', 2.4, R); d0 = q.d
    q.d = lambda p: np.maximum(d0(p), -(np.sqrt((((p - c) @ R)[:, 0] / 7.9) ** 2 + ((((p - c) @ R)[:, 1] + 3.2) / (10.4)) ** 2 + ((((p - c) @ R)[:, 2] - 9) / 10.5) ** 2) - 1) * 6); P.append(q)      # la frente queda libre
    r = np.random.RandomState(7)
    for s in (1, -1):
        for j in range(5):
            x = s * (7.8 + j * .75) * vol; z = 5.6 - j * 3.; L = largo * (.74 + .07 * j); pts = [A(partido * .6 + s * 2.5, 13.2 - j * .8, z * .5 + 1), A(s * 7.2 * vol, 9.5 - j * .4, z * .9), A(x, 2, z), A(x + s * .5, -6, z)]
            if corta: pts += [A(x + s * .9, -10.5, z - .5), A(x - s * .6, -14.5 + r.uniform(-1, 1), z + .5)]
            else: pts += [A(x + s * (1. + ola * np.sin(t * 7 + j * .9 + s)) - vuelo * t * t * 14, -6 - L * t, z - 3 * t) for t in np.linspace(.2, 1, 6)]
            mechon(P, pts, 2.3, .8 if not corta else 1.5, mat, 'pelo', 2.6)
    for j in range(8):
        x = (-8.4 + 2.4 * j) * vol; pts = [A(x * .6, 9, -8.5), A(x, 0, -11)]
        if corta: pts += [A(x * 1.08, -8, -11), A(x * .98, -14 + r.uniform(-1, 1), -9)]
        else: pts += [A(x + ola * np.sin(t * 6.5 + j * .8) - vuelo * t * t * 16, -4 - largo * t, -10.5 - 2 * t) for t in np.linspace(.2, 1, 5)]
        mechon(P, pts, 2.9, .9 if not corta else 1.7, mat, 'pelo', 2.6)
    h = lambda p: .20 * np.sin(((p - c) @ R)[:, 0] * 3.1 + ((p - c) @ R)[:, 2] * 2.3 + 1.6 * np.sin(((p - c) @ R)[:, 1] * .16)) + .12 * ruido(p, .9, 0)
    for q in P[n0:]: q.rel = h


# ---------- los cuatro que vienen ----------
def _saco(u, h, w, tela, bajo, abre=5.2, largo=-.36, solapa=True):
    n = np.full(len(u), tela, object); t = np.ones(len(u), F); a = abre * np.interp(h, [-.4, .1, .5, 1.1], [1.5, .75, .8, 1.15]); f = (w > 0) & (np.abs(u) < a); n[f] = bajo; t[(w > 0) & (np.abs(np.abs(u) - a) < .32)] = .3
    if solapa: so = (w > 0) & (np.abs(np.abs(u) - a - 2.6 * np.clip(h - .35, 0, 1) * 1.4) < .3) & (h > .4); t[so] = .5
    t[(np.abs(h - largo) < .013)] = .3; return n, t


def _camilita(u, h, w):
    n, t = _saco(u, h, w, 'burdeo', 'camisa'); n[h < -.36] = 'jean'; return n.astype(str), t


def _papito(u, h, w):
    n, t = _saco(u, h, w, 'traje', 'camisa', 4.6); n[h < -.36] = 'traje'; f = (w > 0) & (np.abs(u) < 4.2 * (h - .72) * 1.6) & (h > .72); n[f] = 'piel'; b = (w > 0) & (np.abs(u) < .3) & (h < .72) & (h > -.3); t[b] = .6; return n.astype(str), t


def manchas(p):
    x = (p[:, 0] + .7 * p[:, 2]) / 4.6; y = p[:, 1] / 4.2; f = np.floor(y); x = x + .5 * (f % 2); i = np.floor(x); az = np.sin(i * 12.99 + f * 78.2) * 43.7; j1 = (az % 1 - .5) * .34; j2 = (az * 7.3 % 1 - .5) * .34
    d = np.sqrt((x - i - .5 - j1) ** 2 + ((y - f - .5 - j2) * 1.1) ** 2); ang = np.arctan2(y - f - .5 - j2, x - i - .5 - j1); n = np.full(len(p), 'leo', object); n[(d < .33) & (d > .15) & (np.sin(ang * 2 + az) > -.72)] = 'mancha'; return n


def _fiera(p):
    return manchas(p).astype(str), np.ones(len(p), F)


def _abuela(u, h, w):
    n = np.full(len(u), 'morado', object); t = np.ones(len(u), F); t[(np.abs((h * 31 + .3 * np.abs(u)) % 7) < .5)] = .62; return n.astype(str), t


def _falda(mat, y0, y1, r0, r1, ez=.8, abre=0., pliegues=0):
    return lambda pel, eje, Rp, G: [campana(pel, Rp, y0, y1, r0, r1, ez, mat, 'falda', abre, pliegues)]


def boa(P, c, R, G):
    """Boa de plumas: un collar gordo que cae por delante."""
    r = np.random.RandomState(3); A = lambda *a: c + R @ v(*a); n0 = len(P); pts = [A(np.cos(a) * 15, 8.5 + 2.5 * np.sin(a), 2 + 10.5 * np.sin(a)) for a in np.linspace(-.7, 3.84, 13)]
    pts = [A(10.5, 6 - 40 * t, 15 - 1.5 * t) for t in (1, .84, .68, .52, .36, .2, .06)] + pts + [A(-10.5, 6 - 47 * t, 15 - 1.5 * t) for t in (.06, .2, .34, .48, .62, .78, .92)]
    for i, q in enumerate(pts):
        for _ in range(9): u = uni(r.normal(size=3).astype(F)); u[2] = abs(u[2]); P.append(cono(q, q + uni(u) * r.uniform(3.6, 6.), 2.7, .5, 'boa', 'boa', 1.))
    h = lambda p: .3 * ruido(p, 1.5, 1)
    for q in P[n0:]: q.rel = h


CUATRO = {
    'papito': dict(tj=Traje(pata=1.25, ancho=.98, panza=1, gr=.86, cadera=.86, cintura=1.12, ruedo=6.8, arruga=.7, falda=_falda('traje', 9, -16, 14.2, 16.4, .92, 3.4), tronco=_papito, brazo=_tramo(9, 'traje', 'traje'), antebrazo=_tramo(.86, 'traje', 'camisa'), muslo=_tramo(9, 'traje', 'traje'), pierna=_tramo(9, 'traje', 'traje'), zapato=('negro', 'negro')),
        q=dict(mundo=(30, 0, 0), pelvis=(0, 84, 0), torax=(1, 118, 2), rc=(6, 4, 0), rh=(6, 2, -3), cab=(0, 31, 1.5), der=(dict(a=(29, 128, 22), codo=(.6, -1, -.2), palma=(0, 0, 1), m='abierta'), (.25, 0, 1), (19, 6, 9), 0, (.4, 0, 1)), izq=(dict(a=(-22, 84, 10), codo=(-1, -.2, -.6), palma=(1, 0, 0), m='puno'), (-.3, 0, 1), (-17, 6, -6), 0, (-.4, 0, 1)))),
    'camilita': dict(tj=Traje(pata=1.23, ancho=.80, busto=.6, gr=.80, cadera=.82, arruga=.7, falda=_falda('burdeo', 10, -15, 11.6, 15.6, .95, 4.), tronco=_camilita, brazo=_tramo(9, 'burdeo', 'burdeo'), antebrazo=_tramo(.80, 'burdeo', 'piel'), muslo=_tramo(9, 'jean', 'jean'), pierna=_tramo(.80, 'jean', 'negro'), zapato=('negro', 'negro')),
        q=dict(mundo=(26, 0, 0), pelvis=(0, 83, 0), torax=(0, 115, 1), rp=(0, 0, 4), rc=(4, 2, -4), rh=(8, 2, 3), cab=(0, 30, 1.5), der=(dict(a=(23, 112, 22), codo=(.5, -1, -.2), palma=(0, 1, 0), m='abierta'), (.3, 0, 1), (16, 6, 8), 0, (.4, 0, 1)), izq=(dict(a=(-19, 84, 8), codo=(-1, 0, -.7), palma=(1, 0, 0), m='puno'), (-.3, 0, 1), (-13, 6, -6), 0, (-.5, 0, 1)))),
    'fiera': dict(tj=Traje(pata=1.23, ancho=.80, busto=.6, gr=.80, cadera=.82, arruga=.6, tronco=None, brazo=None, antebrazo=None, muslo=_tramo(9, 'negro', 'negro'), pierna=_tramo(9, 'negro', 'negro'), zapato=('negro', 'negro'), falda=_falda(_fiera, 7, -29, 12.4, 21.5, .92, 0, 0)),
        q=dict(mundo=(28, 0, 0), pelvis=(1, 83, 0), torax=(0, 115, 1), rp=(0, 0, -5), rc=(4, 2, 4), rh=(4, 0, -4), cab=(0, 30, 1.5), der=(dict(a=(27, 134, 18), codo=(.8, -1, -.2), palma=(0, 0, 1), m='abierta'), (.3, 0, 1), (18, 6, 6), 0, (.5, 0, 1)), izq=(dict(a=(-17, 88, 8), codo=(-1, 0, -.7), palma=(1, 0, 0), m='puno'), (-.3, 0, 1), (-13, 6, -4), 0, (-.5, 0, 1)))),
    'abuela': dict(tj=Traje(pata=1.2, ancho=.86, busto=.6, gr=.80, cadera=.82, arruga=.6, tronco=_abuela, brazo=_tramo(9, 'morado', 'morado'), antebrazo=_tramo(.86, 'morado', 'piel'), muslo=_tramo(9, 'negro', 'negro'), pierna=_tramo(9, 'negro', 'negro'), zapato=('negro', 'negro'), falda=_falda('morado', 7, -57, 13., 29, 1.02, 0, 9)),
        q=dict(mundo=(30, 0, 0), pelvis=(0, 81, 0), torax=(2, 112, 3), rc=(4, 6, 0), rh=(4, -2, 4), cab=(0, 30, 2), der=(dict(a=(30, 124, 20), codo=(.6, -1, -.2), palma=(0, 0, 1), m='abierta'), (.1, 0, 1), (12, 6, 6), 0, (.4, 0, 1)), izq=(dict(a=(-31, 118, -4), codo=(-.6, -1, 0), palma=(0, 0, 1), m='abierta'), (-.3, 0, 1), (-14, 6, -6), 0, (-.4, 0, 1)))),
}
CUATRO['fiera']['tj'].tronco = lambda u, h, w: None


def luchador(n):
    D = CUATRO[n]; tj, q = D['tj'], D['q']; G = giro(*q['mundo']); c = G @ v(*q['torax']) + (G @ giro(*q['rc'])) @ v(*q['cab']); R = G @ giro(*q['rh'])
    caras = {'papito': dict(ojos='cafe', barba=1, sonrie=1.4, ancha=1.03, mandi=1.08), 'camilita': dict(ojos='verde', labio='labio', sonrie=.7, ancha=.95, mandi=.92, pest=1), 'fiera': dict(ojos='cafe', labio='labio', sonrie=.4, ancha=.95, mandi=.94, pest=1, ceno=1.), 'abuela': dict(ojos='cafe', labio='labio', sonrie=1.3, ancha=1., mandi=.98, lentes='tinta', pest=.3, ceja='cobrizo')}
    if n == 'fiera': tj.brazo = tj.antebrazo = lambda h, p: _fiera(p)
    P, a = humano(q, tj, lambda P, c_, R_: cara(P, c_, R_, **caras[n]))
    if n == 'fiera':
        for x in P:
            if x.g == 'c' and callable(x.mat) and x.mat.__name__ == '<lambda>' and 'tronco' in x.mat.__code__.co_names: x.mat = _fiera
    if n == 'papito':
        A = lambda *z: c + R @ v(*z)
        for i, (x, z, l) in enumerate([(-6, 6, 7), (-2.5, 8.4, 8), (1.5, 8.6, 8), (5, 6.4, 7)]): mechon(P, [A(x + 1, 11, z - 4), A(x, 14.2, z - 1.6), A(x - 2.2, 12.6, z + 1.4)], 3., 1.3, 'negropelo', 'pelo')
        q_ = elip(A(0, 4.6, -2.2), (9.9, 10.2, 11), 'negropelo', 'pelo', 2, R); d0 = q_.d; q_.d = lambda p: np.maximum(d0(p), -(np.sqrt((((p - c) @ R)[:, 0] / 8.6) ** 2 + ((((p - c) @ R)[:, 1] + 2.4) / 11) ** 2 + ((((p - c) @ R)[:, 2] - 8) / 11.5) ** 2) - 1) * 6); P.append(q_)
    else:
        melena(P, c, R, dict(camilita='castano', fiera='negropelo', abuela='cobrizo')[n], **dict(camilita=dict(largo=36, ola=2.6), fiera=dict(largo=17, ola=.7, partido=0), abuela=dict(corta=True))[n])
    if n == 'camilita': P.append(aro(c + R @ v(1.7, -3.7, 10.2), .85, .28, 'bronce', 'aro', .3, R @ giro(50, 0, 0)))
    if n == 'fiera': P += [aro(c + R @ v(8.8 * s, -6.6, 1.5), 2.9, .55, 'bronce', 'ar%d' % s, .3, R @ giro(20 * s, 0, 0)) for s in (1, -1)]
    if n == 'abuela': boa(P, G @ v(*q['torax']) + v(0, 4, 0), G @ giro(*q['rc']), G)
    rel = a
    return P, rel


# ---------- los chinchineros ----------
def _chaleco(u, h, w):
    n = np.full(len(u), 'pano', object); t = np.ones(len(u), F); a = 1.6 + 7.5 * np.clip(h - .45, 0, 1); f = (w > 0) & (np.abs(u) < a) & (h > .3); n[f] = 'camisa'; t[(w > 0) & (np.abs(np.abs(u) - a) < .3) & (h > .3)] = .4; n[h > 1.22] = 'camisa'
    t[(w > 0) & (np.abs(u) < .3) & (h <= .3) & (h > .02)] = .5; b = (w > 0) & (np.abs(u - .9) < .45) & (np.abs((h * 31) % 4.4 - 2.2) < .5) & (h <= .3) & (h > .02); n[b] = 'bronce'; c = np.abs(h - .0) < .05; n[c] = 'rojo'; return n.astype(str), t


CHIN = Traje(pata=1.2, ancho=.95, gr=.84, cadera=.86, cintura=1.16, ruedo=6.6, arruga=.7, tronco=_chaleco, brazo=_tramo(9, 'camisa', 'camisa'), antebrazo=_tramo(.72, 'camisa', 'piel'), muslo=_tramo(9, 'pano', 'pano'), pierna=_tramo(9, 'pano', 'pano'), zapato=('negro', 'negro'))


def chinchinero(hijo=False, otra=None, abre=0., golpe=0.):
    """`otra`: cambios de postura para animar. `abre`: cuánto se separan los platillos. `golpe`: la maza, pegada al bombo (1) o en el aire (0)."""
    q = dict(mundo=(58, 0, 0), pelvis=(0, 80, 0), torax=(1, 110, 9), rp=(0, 6, 0), rc=(0, 14, 0), rh=(-14, -6, 4), cab=(0, 29.5, 1.5), der=(dict(a=(30, 128, 6), codo=(1, -.6, -.3), palma=(0, 0, 1)), (.4, 0, 1), (16, 9, 14), 0, (.3, 0, 1)), izq=(dict(a=(-31, 100, 12), codo=(-1, -.2, -.4), palma=(0, 0, 1)), (-.4, 0, 1), (-15, 6, -8), 0, (-.4, 0, 1)))
    if hijo: q.update(der=(dict(a=(29, 104, 14), codo=(1, -.4, -.3), palma=(0, 0, 1)), (.4, 0, 1), (15, 6, 4), 0, (.4, 0, 1)), izq=(dict(a=(-30, 130, 4), codo=(-1, -.6, 0), palma=(0, 0, 1)), (-.4, 0, 1), (-16, 10, -4), 0, (-.4, 0, 1)), mundo=(54, 0, 0))
    if otra: q.update(otra)
    G = giro(*q['mundo']); Rc = G @ giro(*q['rc']); T = G @ v(*q['torax']); c = T + Rc @ v(*q['cab']); R = G @ giro(*q['rh']); A = lambda *a: c + R @ v(*a); B = lambda *a: T + Rc @ v(*a)
    P, a = humano(q, CHIN, lambda P, c_, R_: cara(P, c_, R_, bigote=None if hijo else 'cejas', sonrie=1.3 if hijo else .8, ancha=1.03, mandi=.96 if hijo else 1.05)); n0 = len(P)
    P += [elip(A(0, 3.6, -2), (9.7, 10, 10.9), 'negropelo', 'pe', 1, R)]; d0 = P[-1].d; P[-1].d = lambda p: np.maximum(d0(p), -(np.sqrt((((p - c) @ R)[:, 0] / 9.4) ** 2 + ((((p - c) @ R)[:, 1] + 1.) / 10.4) ** 2 + ((((p - c) @ R)[:, 2] - 8) / 11) ** 2) - 1) * 6)
    S = R @ giro(0, 82, 0)                                                                                                 # el sombrero
    P += [rueda(A(0, 9.4, -.6), 15.6, 1.1, 1., 'pano', 'al', .5, S), rueda(A(0, 14.6, -.9), 9.8, 5.6, 2., lambda p: (np.where(np.abs(((p - A(0, 11.6, -.7)) @ R)[:, 1]) < 1.4, 'rojo', 'pano'), None), 'al', 1, S)]
    if hijo: agranda([x for x in P if x.g in ('h', 'or1', 'or-1', 'pe', 'al')], T + Rc @ v(0, 17, 1), 1.34)
    D = Rc @ giro(90, 0, 0); o = B(0, -3, -23)                                                                              # el bombo, a la espalda
    def bom(p):
        q = (p - o) @ D; g_ = np.arctan2(q[:, 1], q[:, 0]); n = np.where(np.abs(q[:, 2]) > 10.4, 'cuero', np.where(np.abs(q[:, 2]) > 8.2, 'rojo', np.where(((g_ * 7 / np.pi + q[:, 2] * .11 * np.sign(np.sin(g_ * 7))) % 1) < .5, 'blanco', 'rojo'))); rr = np.sqrt(q[:, 0] ** 2 + q[:, 1] ** 2); t = np.ones(len(p), F); t[(np.abs(rr - 13.6) < .4) & (np.abs(q[:, 2]) > 10.4)] = .6; t[np.abs(np.abs(q[:, 2]) - 8.2) < .3] = .4; return n, t
    P += [rueda(o, 17, 11, .8, bom, 'bom', 1, D), rueda(B(0, 17.4, -23), 9.4, .7, .5, 'bronce', 'pl1', .5, Rc @ giro(0, 84, 0)), rueda(B(0, 19.8 + 4.2 * abre, -23), 9.4, .7, .5, 'bronce', 'pl2', .5, Rc @ giro(0, 96, 0)), cono(B(0, 13, -23), B(0, 22 + 4 * abre, -23), .8, .8, 'negro', 'pl0')]
    for s, h in ((1, q['der'][0]), (-1, q['izq'][0])):                                                                     # la varilla y la maza
        m = G @ v(*h['a']); u = uni(m - (T + Rc @ v(15 * s, 0, 0))); w = uni(uni(G @ v(.15 * s, .8 - 1.1 * golpe, -.9)) + .3 * u); P.append(cono(m + u * 5 - w * 4, m + u * 5 + w * (30 if s > 0 else 24), .95, .6, 'madera', 'va%d' % s))
        if s < 0: P.append(elip(m + u * 5 + w * 25, (3.4, 3.4, 3.4), 'cuero', 'va%d' % s, .5))
    pie = G @ v(*q['der'][2]) + v(0, 0, -3); P.append(cono(B(0, 20, -23), pie, .42, .42, 'cuero', 'cor'))                   # el cordel, del platillo al taco
    for s in (1, -1): P.append(cono(B(10 * s, 11, 6), B(9 * s, -6, -12), 1.2, 1.2, 'cuero', 'ti%d' % s))
    for x in P[n0:]: x.rel = 0
    return P, a


rampa('marca', ['#9a3400', '#ad3d00', '#ba4300', '#c44900', '#ce5509'])

PIEZAS = {
    'casco': (casco, (-29, -8, 33, 28)), 'cascoi': (lambda: casco(-1), (-29, -8, 33, 28)), 'cascob': (lambda: casco(1, 'casblanco', False), (-29, -8, 33, 28)),
    'panal': (panal, (-18, -16, 18, 14)), 'guagua': (guagua, (-16, -25, 16, 26)), 'gallina': (lambda: gallina(.5), (-34, -26, 30, 40)), 'gallina2': (lambda: gallina(-.7), (-34, -32, 30, 34)),
    'lingote': (lambda: (lingote(v(0, 0, 0), giro(28, 24, 0)), None), (-16, -11, 16, 11)),
}


rampa('amarillo', ['#8a4a05', '#c27a0c', '#eda818', '#ffc933', '#ffe88a'], .5, 30)
rampa('casblanco', ['#8d8794', '#beb9c2', '#e6e2e4', '#fbf8f2', '#ffffff'], .35, 30)
rampa('acero', ['#23222c', '#4a4957', '#7d7c8a', '#b1b0ba', '#e6e6ea'], .6, 20)
rampa('luz', ['#ffd45a', '#ffe58c', '#fff3bf', '#fffbe6', '#ffffff'], .6, 10)
rampa('cinto', ['#5a230a', '#8a3a10', '#b9551f', '#d06a2e', '#e27b3a'], .1)


def donde(n):
    """Rectángulo de una pieza en unidades: (x0, y0, x1, y1), con el origen adentro."""
    if n == 'pluma': return (-19, -14.5, 19, 14.5)
    if n in POSES: return RECT.get(n, (-50, -6, 50, 162))
    if n in CUATRO: return (-56, -6, 56, 186)
    if n in ('padre', 'hijo'): return (-62, -6, 58, 200 if n == 'hijo' else 184)
    return PIEZAS[n][1]


def pieza(n, esc=2.5, ss=2):
    if n == 'pluma': return pluma(esc=esc)
    f = (lambda: bailarin(n)) if n in POSES else (lambda: luchador(n)) if n in CUATRO else (lambda: chinchinero(n == 'hijo')) if n in ('padre', 'hijo') else PIEZAS[n][0]
    P, a = f(); return pinta(P, *donde(n), esc, ss, pliegue=a)


def juego():
    """Lo que ya entró al juego: `assets/cobre-02.webp`, en celdas de 156 x 90 a 2,5 puntos por unidad: el casco mirando a la derecha,
    el mismo con la marca invertida (para dar vuelta el dibujo sin que se lea al revés) y un lingote."""
    from multiprocessing import Pool
    with Pool(3) as po: ims = po.map(pieza, ['casco', 'cascoi', 'lingote'])
    W = Image.new('RGBA', (156 * 3, 90))
    for i, im in enumerate(ims): W.paste(im, (156 * i, 0))
    W.save(RAIZ + '/assets/cobre-02.webp', quality=94, method=6, exact=False); print('assets/cobre-02.webp', [i.size for i in ims], os.path.getsize(RAIZ + '/assets/cobre-02.webp'))


if __name__ == '__main__':                                              # python3 figuras.py salida.png pieza pieza ...
    import sys
    from multiprocessing import Pool
    if sys.argv[1:] == ['juego']: juego(); sys.exit()
    with Pool(4) as po: ims = po.map(pieza, sys.argv[2:])
    k = 3 if max(i.height for i in ims) < 260 else 2
    W = Image.new('RGB', (sum(i.width for i in ims) * k, max(i.height for i in ims) * k), (126, 104, 140)); x = 0
    for i in ims: j = i.resize((i.width * k, i.height * k), Image.NEAREST); W.paste(j, (x, 0), j); x += j.width
    W.save(sys.argv[1])
