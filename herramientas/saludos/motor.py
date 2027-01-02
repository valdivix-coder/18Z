"""Motor de marionetas de los saludos del selector (B179).

Trabaja en un cuadro de 900 x 900, con la figura ajustada por alto y centrada,
igual que el selector. Una capa viene siempre de UN dibujo: nunca se suman dos
tintas. Entre un dibujo y el siguiente se cambia la pieza entera en un cuadro,
con las articulaciones y los rasgos ya puestos en el mismo lugar.
"""
import os
import cv2
import numpy as np
from scipy.interpolate import CubicHermiteSpline, PchipInterpolator

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
N = 900


# ------------------------------------------------------------ imagen
def leer(ruta):
    """RGBA con alfa premultiplicada, en coma flotante."""
    a = cv2.imread(os.path.join(RAIZ, ruta), cv2.IMREAD_UNCHANGED).astype(np.float32) / 255
    if a.shape[2] == 3:
        a = np.dstack([a, np.ones(a.shape[:2], np.float32)])
    a[..., :3] *= a[..., 3:]
    return a


def centrar(a, n=N):
    w = round(n * a.shape[1] / a.shape[0])
    b = np.clip(cv2.resize(a, (w, n), interpolation=cv2.INTER_CUBIC if a.shape[0] < n else cv2.INTER_AREA), 0, 1)
    f = np.zeros((n, n, 4), np.float32)
    x = (n - w) // 2
    f[:, x:x + w] = b
    return f


def sobre(fondo, capa):
    """Pinta `capa` encima, en el mismo lienzo."""
    fondo *= 1 - capa[..., 3:]
    fondo += capa
    return fondo


def contorno(pts, suave=True, n=(N, N), borde=.7):
    """Mascara de un poligono; `suave` lo redondea pasando por los puntos."""
    p = np.array(pts, float)
    if suave:
        q = []
        k = len(p)
        for i in range(k):
            a, b, c, d = p[i - 1], p[i], p[(i + 1) % k], p[(i + 2) % k]
            for t in np.linspace(0, 1, 8, endpoint=False):
                q.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
        p = np.array(q)
    m = np.zeros(n, np.uint8)
    cv2.fillPoly(m, [np.round(p * 16).astype(np.int32)], 255, cv2.LINE_AA, 4)
    return cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), borde)


def recorta(img, pts, **k):
    return img * contorno(pts, n=img.shape[:2], **k)[..., None]


def quita(img, *masc):
    r = img.copy()
    for m in masc:
        r *= (1 - m)[..., None]
    return r


def entera(img, r=4):
    """Solo las manchas con cuerpo: fuera las hebras de contorno que deja un recorte."""
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
    a = (img[..., 3] > .3).astype(np.uint8)
    n, lab, est, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(a, cv2.MORPH_OPEN, k), connectivity=4)
    m = np.isin(lab, [i for i in range(1, n) if est[i, cv2.CC_STAT_AREA] > 900]).astype(np.float32)
    return img * cv2.GaussianBlur(cv2.dilate(m, np.ones((5, 5))), (0, 0), .6)[..., None]


def cuerpo(img, huecos, relleno, debajo=None, orilla=7, aire=None):
    """Cuerpo sin brazos ni cabeza. Lo que tapaban sale de `relleno` (el otro dibujo en la misma postura).
    `aire`: donde el dibujo no tiene nada detras del brazo, para no inventarle tela."""
    h = np.max(huecos, 0)
    h = cv2.GaussianBlur(cv2.dilate(h, np.ones((orilla, orilla))), (0, 0), .8)
    if aire is not None: h = h * (1 - contorno(aire))
    f = entera(relleno) * h[..., None]
    if debajo is not None: f = sobre(debajo.copy(), f)
    return sobre(f, entera(quita(img, *huecos)))


def cose(img, pts):
    """Rellena con la tela vecina lo que quedo sin dibujo dentro de `pts` (tapado en las dos poses)."""
    f = (contorno(pts) > .5) & (img[..., 3] < .98)
    c = (np.clip(img[..., :3] / np.maximum(img[..., 3:], 1e-3), 0, 1) * 255).astype(np.uint8)
    c = cv2.inpaint(c, cv2.dilate(f.astype(np.uint8), np.ones((5, 5))), 7, cv2.INPAINT_TELEA).astype(np.float32) / 255
    r = img.copy()
    r[f] = np.dstack([c, np.ones((N, N), np.float32)])[f]
    return r


def dentro(capa, otra, orilla=3):
    """Deja de `capa` solo lo que cabe en la silueta de `otra`: sin doble borde mientras conviven saco y pantalon."""
    return capa * cv2.GaussianBlur(cv2.dilate(otra[..., 3], np.ones((orilla, orilla))), (0, 0), .5)[..., None]


def piel(img):
    """Mascara de la piel: anaranjada y clara."""
    c = img[..., :3] / np.maximum(img[..., 3:], 1e-3)
    b, g, r = c[..., 0], c[..., 1], c[..., 2]
    m = ((r > .55) & (r - b > .2) & (g > .3) & (g < .9 * r) & (g > b) & (img[..., 3] > .9)).astype(np.float32)
    return cv2.GaussianBlur(m, (0, 0), 1)


def tono_piel(img, ref, zona_ref, fuerza=1.):
    """Lleva la piel de `img` al color medio de la piel de `ref`, sin tocar pelo, ojos ni ropa."""
    m, q = piel(img), piel(ref) * zona_ref
    al = img[..., 3:]
    c = img[..., :3] / np.maximum(al, 1e-3)
    k = np.median(ref[q > .9][:, :3], 0) / np.median(c[m > .9], 0)
    c = np.clip(c * (1 + (k - 1) * fuerza * m[..., None]), 0, 1)
    return np.dstack([c * al, al])


# ------------------------------------------------------------ movimiento
def clave(*pares):
    """Curva que pasa por (ms, valor) sin pasarse, con velocidad continua y que parte y termina quieta."""
    t, v = np.array([p[0] for p in pares], float), np.array([p[1] for p in pares], float)
    d = PchipInterpolator(t, v, axis=0).derivative()(t)
    d[0] = d[-1] = 0
    f = CubicHermiteSpline(t, v, d, axis=0)
    return lambda x: f(np.clip(x, t[0], t[-1]))


def giro(a, A, rot=0., s=1., sy=None, eje=0.):
    """Matriz 2x3: el punto `a` del dibujo cae en `A`. `rot` en grados (positivo, como el reloj).
    Con `sy` la pieza se acorta a lo largo de la direccion `eje` (escorzo)."""
    r = np.deg2rad(rot)
    L = np.array([[np.cos(r), -np.sin(r)], [np.sin(r), np.cos(r)]]) * s
    if sy is not None:
        e = np.deg2rad(eje)
        E = np.array([[np.cos(e), -np.sin(e)], [np.sin(e), np.cos(e)]])
        L = L @ E @ np.diag([1, sy]) @ E.T
    return np.hstack([L, (np.array(A, float) - L @ np.array(a, float))[:, None]])


def aplica(M, p):
    return M[:, :2] @ np.array(p, float) + M[:, 2]


def rigida(img, M):
    r = cv2.warpAffine(img, M, (N, N), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT)
    return limpia(r)


def limpia(r):
    a = np.clip(r[..., 3:], 0, 1)
    r[..., 3:] = a
    r[..., :3] = np.clip(r[..., :3], 0, a)
    return r


def _mls(v, p, q):
    """Minimos cuadrados moviles, semejanza. Lleva los puntos `p` a `q`; `v` complejo."""
    P, Q = p[:, 0] + 1j * p[:, 1], q[:, 0] + 1j * q[:, 1]
    w = 1 / (np.abs(v[..., None] - P) ** 2 + 1e-3) ** 1.25
    s = w.sum(-1)
    pc, qc = (w * P).sum(-1) / s, (w * Q).sum(-1) / s
    ph, qh = P - pc[..., None], Q - qc[..., None]
    a = (w * np.conj(ph) * qh).sum(-1) / (w * np.abs(ph) ** 2).sum(-1)
    return a * (v - pc) + qc


def mueve(pts, p, q):
    v = np.atleast_2d(np.array(pts, float))
    r = _mls(v[:, 0] + 1j * v[:, 1], np.array(p, float), np.array(q, float))
    return np.stack([r.real, r.imag], -1)


def malla(img, p, q, tam=(N, N), paso=10):
    """Dobla `img` de modo que los puntos `p` del dibujo queden en `q`."""
    p, q = np.array(p, float), np.array(q, float)
    h, w = tam[0] // paso + 1, tam[1] // paso + 1
    gy, gx = np.mgrid[0:h, 0:w] * float(paso)
    r = _mls(gx + 1j * gy, q, p)
    H, W = tam
    # remuestrear la malla con los nodos exactamente en multiplos de `paso`
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32) / paso
    mx = cv2.remap(r.real.astype(np.float32), xx, yy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    my = cv2.remap(r.imag.astype(np.float32), xx, yy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    return limpia(cv2.remap(img, mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT))


def sin_fondo(tile, tol=.16, semillas=((0, 0), (511, 0), (0, 200), (511, 200)), rincones=0):
    """Saca el fondo plano de un cuadro de `gestos.png` desde los bordes."""
    c = (tile[..., :3] * 255).astype(np.uint8)
    m = np.zeros((c.shape[0] + 2, c.shape[1] + 2), np.uint8)
    d = (int(tol * 255),) * 3
    for s in semillas:
        cv2.floodFill(c.copy(), m, s, 0, d, d, 4 | (255 << 8) | cv2.FLOODFILL_MASK_ONLY | cv2.FLOODFILL_FIXED_RANGE)
    f = m[1:-1, 1:-1].astype(np.float32) / 255
    if rincones:                                          # el fondo que se ve entre los rizos
        f = np.maximum(f, (np.abs(tile[..., :3] - tile[2, 2, :3]).max(-1) < rincones).astype(np.float32))
    f = cv2.GaussianBlur(cv2.dilate(f, np.ones((3, 3))), (0, 0), .8)
    return tile * (1 - f)[..., None]


def iguala(img, zona, ref, zona_ref, fuerza=1.):
    """Lleva el tono medio y el contraste de `img` a los de otra zona (misma tinta, otro dibujo)."""
    def est(a, z):
        m = (z > .5) & (a[..., 3] > .95)
        return a[m][:, :3].mean(0), a[m][:, :3].std(0)
    (ma, sa), (mb, sb) = est(img, zona), est(ref, zona_ref)
    k = 1 + (np.clip(sb / sa, .6, 1.7) - 1) * fuerza
    al = img[..., 3:]
    col = img[..., :3] / np.maximum(al, 1e-4)
    col = np.clip((col - ma) * k + ma + (mb - ma) * fuerza, 0, 1)
    return np.dstack([col * al, al])


def nitidez(img, r=1.6, k=.8):
    b = cv2.GaussianBlur(img, (0, 0), r)
    o = img + (img - b) * k
    o[..., 3] = img[..., 3]
    return limpia(o)


def rasgos(w, RG, RS, pie_g, pie_s, pie, rot):
    """Donde va cada rasgo de la cara a una fraccion `w` del giro, con el cuello clavado en `pie`."""
    de = np.array(pie_g, float) * (1 - w) + np.array(pie_s, float) * w
    H = giro(de, pie, rot)
    return (H[:, :2] @ (RG * (1 - w) + RS * w).T).T + H[:, 2]


def piel_plana(pts, color):
    c = np.zeros((N, N, 4), np.float32); c[...] = (*color, 1)
    return c * contorno(pts)[..., None]


class Tono:
    """Los dos dibujos no tienen el mismo tinte de tela. Mientras dura la preparacion, la tela de la
    guardia se acerca a la del saludo; cuando cambia la pieza, el color ya es el mismo."""
    def __init__(self, g, s, *telas):
        """`telas`: (que pixeles son, zona donde se mide, piezas de la guardia que la llevan)."""
        def color(a): return a[..., :3] / np.maximum(a[..., 3:], 1e-3)
        self.g, self.t = g, []
        cg, cs = color(g['cuerpo']), color(s['cuerpo'])
        for tela, zona, claves in telas:
            z = contorno(zona) > .5
            mg, ms = z & tela(cg) & (g['cuerpo'][..., 3] > .95), z & tela(cs) & (s['cuerpo'][..., 3] > .95)
            k = np.clip(cs[ms].mean(0) / cg[mg].mean(0), .6, 1.6)
            for c in claves:
                self.t.append((c, k, cv2.GaussianBlur(tela(color(g[c])).astype(np.float32), (0, 0), 1)[..., None]))

    def __call__(self, w):
        if w <= 0: return self.g
        r = {c: a.copy() for c, a in self.g.items()}
        for c, k, m in self.t:
            r[c][..., :3] = np.minimum(r[c][..., :3] * (1 + (k - 1) * w * m), r[c][..., 3:])
        return r


OSCURA = lambda c: c.max(-1) < .42                     # trajes y pantalones negros
PIERNAS = [(150, 540), (750, 540), (760, 820), (140, 820)]


# En tiempo de pantalla. Despues del gesto nadie queda congelado: una inspiracion lenta hasta que se sale de la pantalla.
respiro = clave((690, 0), (1010, 1), (1100, 1))
