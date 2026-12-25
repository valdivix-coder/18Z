#!/usr/bin/env python3
"""Pintor de piezas al estilo del juego: cada figura es un volumen (primitivas que se funden), se ilumina una vez y se pinta con
rampas de color, pliegues, sombra propia y contorno negro. Sale a la misma densidad que las hojas del juego (2,5 px por unidad).

Unidades del juego: los luchadores miden 177. x a la derecha, y hacia ARRIBA, z hacia quien mira. No forma parte del juego.
"""
import numpy as np
from scipy import ndimage as nd
from PIL import Image

F = np.float32
v = lambda *a: np.array(a, F)
uni = lambda a: a / (np.linalg.norm(a) + 1e-9)
mez = lambda a, b, k: a + (b - a) * k
hexa = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], F) / 255


def giro(yaw=0, pitch=0, roll=0):
    """Matriz: primero roll (ladeo), luego pitch (hacia adelante +), luego yaw (hacia la derecha +). En grados."""
    a, b, c = np.radians([yaw, pitch, roll])
    Y = np.array([[np.cos(a), 0, np.sin(a)], [0, 1, 0], [-np.sin(a), 0, np.cos(a)]])
    X = np.array([[1, 0, 0], [0, np.cos(b), -np.sin(b)], [0, np.sin(b), np.cos(b)]])
    Z = np.array([[np.cos(c), -np.sin(c), 0], [np.sin(c), np.cos(c), 0], [0, 0, 1]])
    return (Y @ X @ Z).astype(F)


# ---------- volúmenes ----------
class Prim:
    def __init__(s, d, centro, radio, mat, grupo, k=3.):
        s.d, s.c, s.r, s.mat, s.g, s.k, s.rel = d, centro, radio, mat, grupo, k, None      # `rel`: relieve propio (pelo, plumas); None usa el de la figura


def cono(a, b, ra, rb, mat, g, k=3.):
    ba = b - a; l2 = float(ba @ ba) + 1e-9

    def d(p):
        pa = p - a; h = np.clip(pa @ ba / l2, 0, 1)
        return np.sqrt(((pa - h[:, None] * ba) ** 2).sum(1)) - (ra + (rb - ra) * h)
    return Prim(d, (a + b) / 2, l2 ** .5 / 2 + max(ra, rb), mat, g, k)


def elip(c, r, mat, g, k=3., R=None):
    r = v(*r); R = np.eye(3, dtype=F) if R is None else R

    def d(p):
        q = (p - c) @ R; k0 = np.sqrt(((q / r) ** 2).sum(1)); k1 = np.sqrt(((q / (r * r)) ** 2).sum(1)) + 1e-6
        return k0 * (k0 - 1) / k1
    return Prim(d, c, float(r.max()), mat, g, k)


def caja(c, b, red, mat, g, k=1., R=None, cuna=0.):
    """Caja redondeada. `cuna`: cuánto se angosta hacia arriba (lingote)."""
    b = v(*b) - red; R = np.eye(3, dtype=F) if R is None else R

    def d(p):
        q = (p - c) @ R
        if cuna:
            q = q.copy(); f = 1 + cuna * (q[:, 1] / b[1]); q[:, 0] *= f; q[:, 2] *= f
        q = np.abs(q) - b
        return np.sqrt((np.maximum(q, 0) ** 2).sum(1)) + np.minimum(q.max(1), 0) - red
    return Prim(d, c, float(np.linalg.norm(b)) + red + 1, mat, g, k)


def rueda(c, r, h, red, mat, g, k=1., R=None):
    """Cilindro redondeado con el eje en z local."""
    R = np.eye(3, dtype=F) if R is None else R

    def d(p):
        q = (p - c) @ R; a = np.sqrt(q[:, 0] ** 2 + q[:, 1] ** 2) - r + red; b = np.abs(q[:, 2]) - h + red
        return np.minimum(np.maximum(a, b), 0) + np.sqrt(np.maximum(a, 0) ** 2 + np.maximum(b, 0) ** 2) - red
    return Prim(d, c, (r * r + h * h) ** .5, mat, g, k)


def aro(c, r, t, mat, g, k=1., R=None, ey=1.):
    R = np.eye(3, dtype=F) if R is None else R

    def d(p):
        q = (p - c) @ R; a = np.sqrt(q[:, 0] ** 2 + (q[:, 1] / ey) ** 2) - r
        return np.sqrt(a * a + q[:, 2] ** 2) - t
    return Prim(d, c, r * max(1, ey) + t, mat, g, k)


def campana(c, R, y0, y1, r0, r1, ez, mat, g, abre=0., pliegues=0, k=1.5, grueso=1.1):
    """Tela que cuelga: falda o faldón, entre las alturas y0 (arriba) e y1 (abajo) del marco R. `abre`: medio ancho de la abertura al frente."""
    def d(p):
        q = (p - c) @ R; h = np.clip((y0 - q[:, 1]) / (y0 - y1), 0, 1); z = q[:, 2] / ez; r = r0 + (r1 - r0) * h
        if pliegues: r = r * (1 + .045 * h * np.sin(np.arctan2(z, q[:, 0]) * pliegues))
        o = np.maximum(np.abs(np.sqrt(q[:, 0] ** 2 + z * z) - r) - grueso, np.maximum(q[:, 1] - y0, y1 - q[:, 1]))
        if abre: o = np.maximum(o, np.where(q[:, 2] > 0, abre * (.5 + .9 * h) - np.abs(q[:, 0]), -9))
        return o * .75
    return Prim(d, c + R[:, 1] * (y0 + y1) / 2, max(r0, r1) + abs(y0 - y1) / 2 + 1, mat, g, k)


def codo(a, c, l1, l2, polo):
    """Articulación del medio de dos huesos, doblada hacia `polo`. Si no alcanza, acerca la punta."""
    u = c - a; L = float(np.linalg.norm(u)); m = (l1 + l2) * .995
    if L > m: c = a + u * (m / L); L = m; u = c - a
    u = u / L; x = (l1 * l1 - l2 * l2 + L * L) / (2 * L); h = max(0., l1 * l1 - x * x) ** .5
    w = polo - u * float(polo @ u)
    return a + u * x + uni(w) * h, c


# ---------- ruido barato: suma de ondas en direcciones fijas ----------
_r = np.random.RandomState(18)
_K = [(_r.normal(size=(7, 3)).astype(F), _r.uniform(0, 6.28, 7).astype(F)) for _ in range(4)]


def ruido(p, f, i=0):
    K, a = _K[i]; q = p * f
    return np.sin(q @ K.T + a + 1.7 * np.sin(q @ K[::-1].T * .6 + a[::-1])).mean(1)


# ---------- pintura ----------
RAMPAS = {}


def rampa(n, cols, brillo=0., fuerza=24):
    RAMPAS[n] = (np.stack([hexa(c) for c in cols]), brillo, fuerza)


rampa('rojo', ['#3a0510', '#6e0c1b', '#a81526', '#d22433', '#ee4a48'], .3, 40)
rampa('azul', ['#090f38', '#121f66', '#1d379c', '#2d53c6', '#527de6'], .3, 40)
rampa('blanco', ['#6f6a7c', '#a49fae', '#d3cfd6', '#efebe8', '#ffffff'], .1)
rampa('ojo', ['#a9b4c8', '#ccd6e4', '#eef3fa', '#ffffff', '#ffffff'], .5, 60)
rampa('negro', ['#07060b', '#14121b', '#24212e', '#383444', '#5a5569'], .35, 30)
rampa('pano', ['#06050a', '#110f18', '#1f1c29', '#312d3e', '#4c475d'])
rampa('tinta', ['#060409', '#08060c', '#0b0810', '#100c16', '#17121e'])
rampa('goma', ['#3c0a14', '#63101d', '#8b1a29', '#b02a35', '#c8443f'])
rampa('piel', ['#6b3420', '#97522f', '#c67d4c', '#e2a06c', '#f7c794'], .12)
rampa('guata', ['#8a4a35', '#b87150', '#e09b74', '#f4bd97', '#ffdcc0'], .15)
rampa('rubor', ['#8a3a35', '#b85a50', '#e07f74', '#f29a8c', '#ffb8a8'])
rampa('cobre', ['#3f1408', '#7d2f12', '#b9551f', '#e27b3a', '#ffb67c'], .95, 14)
rampa('saco', ['#4a3722', '#7a6241', '#ab926c', '#d0ba94', '#ebdfc2'])
rampa('tela', ['#59707f', '#8ea7b3', '#c2d6dc', '#e6f1f0', '#ffffff'], .08)
rampa('raya', ['#2f6f8f', '#4a94b4', '#74bcd6', '#9bd7e8', '#c4ecf4'])
rampa('panal', ['#77788c', '#aeb0c0', '#dcdde4', '#f5f5f5', '#ffffff'], .1)
rampa('caca', ['#2b1607', '#46260d', '#673b16', '#875322', '#a56d33'])
rampa('cinta', ['#0f4f86', '#1b72b5', '#2f97d8', '#5bb8ea', '#93d6f7'])
rampa('gallina', ['#6d6a80', '#a5a1b1', '#d9d5da', '#f4f0ec', '#ffffff'], .06)
rampa('cresta', ['#5e0a12', '#961220', '#cf2130', '#ee3f45', '#ff7a72'], .3)
rampa('pico', ['#7a3a05', '#b05f0b', '#e08c1a', '#f7b339', '#ffd97a'], .3)
rampa('madera', ['#3d2210', '#5f3a1c', '#8a5a2e', '#b07c45', '#d0a066'], .1)
rampa('cuero', ['#6d5d45', '#9c8a68', '#cdbb94', '#e9dbb9', '#fbf3dc'])
rampa('bronce', ['#5a3b08', '#8f6412', '#c9962a', '#f0c64f', '#fff0a4'], .9, 16)
rampa('pelo', ['#07060b', '#13101a', '#221c2c', '#372f45', '#5b5170'], .3, 14)

LUZ = uni(v(-.52, .68, .62)); CONTRA = uni(v(.8, .25, -.45)); MEDIA = uni(LUZ + v(0, 0, 1))


def pinta(prims, x0, y0, x1, y1, esc=2.5, ss=2, pliegue=None, fundido=None, contorno=1.7, lineas=True):
    """Devuelve una imagen RGBA del rectángulo (x0,y0)-(x1,y1), con y hacia arriba. `pliegue(p)`: relieve en unidades."""
    s = esc * ss; W, H = int(round((x1 - x0) * s)), int(round((y1 - y0) * s))
    X = x0 + (np.arange(W, dtype=F) + .5) / s; Y = y1 - (np.arange(H, dtype=F) + .5) / s
    zmax = max(p.c[2] + p.r for p in prims) + 2; zmin = min(p.c[2] - p.r for p in prims) - 2
    prof = np.full((H, W), -999, F); idp = np.full((H, W), -1, np.int32); nor = np.zeros((H, W, 3), F); oc = np.ones((H, W), F); idg = np.full((H, W), -1, np.int32)
    rgb = np.zeros((H, W, 3), F); grupos = {g: i for i, g in enumerate(dict.fromkeys(p.g for p in prims))}; T = 40

    for q in prims:
        if q.rel is None: q.rel = pliegue or 0

    def mapa(p, ps, cual=False, rel=False):
        """Distancia a la escena: dentro de un grupo las piezas se funden, entre grupos se cortan."""
        mejor = np.full(len(p), 1e9, F); quien = np.zeros(len(p), np.int32); por = {}
        for i, q in ps: por.setdefault(q.g, []).append((i, q))
        for g, l in por.items():
            d = None; crudo = None
            for i, q in l:
                e = q.d(p).astype(F)
                if rel and q.rel: e = e + q.rel(p).astype(F)
                if d is None: d = e; crudo = e.copy(); w = np.full(len(p), i, np.int32)
                else:
                    h = np.clip(.5 + .5 * (d - e) / q.k, 0, 1); d = d + (e - d) * h - q.k * h * (1 - h)
                    if cual: m = e < crudo; w[m] = i; crudo[m] = e[m]
            m = d < mejor; mejor[m] = d[m]
            if cual: quien[m] = w[m]
        return (mejor, quien) if cual else mejor

    for ty in range(0, H, T):
        for tx in range(0, W, T):
            xs, ys = X[tx:tx + T], Y[ty:ty + T]; cx, cy = xs.mean(), ys.mean(); rt = np.hypot(xs[-1] - xs[0], ys[-1] - ys[0]) / 2
            ps = [(i, q) for i, q in enumerate(prims) if np.hypot(q.c[0] - cx, q.c[1] - cy) < q.r + rt + q.k + 1]
            if not ps: continue
            gx, gy = np.meshgrid(xs, ys); P = np.stack([gx.ravel(), gy.ravel(), np.full(gx.size, zmax, F)], 1); viva = np.arange(len(P)); toca = np.zeros(len(P), bool)
            for _ in range(90):
                d = mapa(P[viva], ps); P[viva, 2] -= d * .8; h = d < .02; toca[viva[h]] = True; viva = viva[~h & (P[viva, 2] > zmin)]
                if not len(viva): break
            if not toca.any(): continue
            q = P[toca]; _, w = mapa(q, ps, True); e = .12
            f = lambda r: mapa(r, ps, rel=True)
            n = np.zeros_like(q)
            for k in (v(1, -1, -1), v(-1, -1, 1), v(-1, 1, -1), v(1, 1, 1)): n += k * f(q + k * e)[:, None]
            n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-9
            ao = np.clip(mapa(q + n * 5, ps) / 5, 0, 1) * .6 + np.clip(mapa(q + n * 1.8, ps) / 1.8, 0, 1) * .4
            som = np.ones(len(q), F)                                    # sombra propia, corta y blanda
            for t in (4, 8, 13, 20): som = np.minimum(som, np.clip(.5 + mapa(q + n * 1. + LUZ * t, ps) / (t * .22), 0, 1))
            luz = np.clip(n @ LUZ, -1, 1) * .5 + .5; luz = luz * (.42 + .58 * ao) * (.66 + .34 * som) + .055 * ruido(q, .22, 1) + .03 * ruido(q, .9, 2)
            col = np.zeros((len(q), 3), F)
            for i in np.unique(w):
                m = w == i; pm = q[m]; mats = prims[i].mat; r = mats(pm) if callable(mats) else mats
                nombres, tinte = r if isinstance(r, tuple) else (r, None)
                sub = np.zeros((len(pm), 3), F)
                for nom in ([nombres] if isinstance(nombres, str) else np.unique(nombres)):
                    z = slice(None) if isinstance(nombres, str) else nombres == nom
                    R, br, fz = RAMPAS[str(nom)]; t = np.clip((luz[m][z] - .19) / .77, 0, .999) * (len(R) - 1); a = t.astype(int); g = t - a
                    g = np.clip((g - .5) / .42 + .5, 0, 1); c = R[a] + (R[np.minimum(a + 1, len(R) - 1)] - R[a]) * g[:, None]       # tramos de color, no degradado
                    if br:
                        es = np.clip(n[m][z] @ MEDIA, 0, 1) ** fz * ao[m][z] * som[m][z]; es = np.clip((es - .55) / .25, 0, 1) * br; c = c + (1 - c) * es[:, None]
                    co = np.clip(n[m][z] @ CONTRA, 0, 1) ** 2.2; co = np.clip((co - .25) / .3, 0, 1) * .34; c = c + (hexa('#c07bd8') - c) * co[:, None] * .8
                    sub[z] = c
                col[m] = sub if tinte is None else sub * tinte[:, None]
            I = np.nonzero(toca)[0]; yy, xx = ty + I // len(xs), tx + I % len(xs)
            prof[yy, xx] = q[:, 2]; idp[yy, xx] = w; idg[yy, xx] = [grupos[prims[i].g] for i in w]; rgb[yy, xx] = col; nor[yy, xx] = n; oc[yy, xx] = ao
    lleno = idp >= 0; a = lleno.astype(F)
    if lineas:                                                          # línea interior donde una pieza tapa a otra
        z = np.where(lleno, prof, zmin); k = max(3, int(round(.55 * s)) | 1); salto = nd.maximum_filter(z, k) - z
        filo = np.clip((salto - 3.2) / 2.6, 0, 1) * lleno
        borde = (nd.maximum_filter(idg, k) != nd.minimum_filter(idg, k)) & lleno; filo = np.maximum(filo, np.clip((salto - .9) / 1.2, 0, 1) * borde)
        hondo = np.clip((.34 - oc) / .22, 0, 1) * lleno * .7; filo = np.maximum(filo, hondo)
        rgb = rgb * (1 - filo[..., None]) + hexa('#0a0710') * filo[..., None]
    r = contorno * s; dist = nd.distance_transform_edt(~lleno); tinta = np.clip(r - dist + .5, 0, 1); dentro = nd.distance_transform_edt(lleno); fil = np.clip(.45 * s - dentro + .5, 0, 1) * lleno
    rgb = rgb * (1 - fil[..., None]) + hexa('#0a0710') * fil[..., None]
    out = np.where(lleno[..., None], rgb, hexa('#0a0710')); al = np.maximum(a, tinta)
    pre = np.concatenate([out * al[..., None], al[..., None]], 2); H2, W2 = H // ss * ss, W // ss * ss
    pre = pre[:H2, :W2].reshape(H2 // ss, ss, W2 // ss, ss, 4).mean((1, 3)); al = pre[..., 3:]; c = pre[..., :3] / np.maximum(al, 1e-4)
    c = np.clip(c + .35 * (c - nd.gaussian_filter(c, (.8, .8, 0))), 0, 1)                                                 # el arte del juego es nítido
    return Image.fromarray((np.concatenate([c, al], 2) * 255 + .5).clip(0, 255).astype(np.uint8), 'RGBA')
