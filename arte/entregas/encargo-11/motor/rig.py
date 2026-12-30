#!/usr/bin/env python3
"""Las figuras que se mueven de verdad. Una lámina, unos puntos marcados sobre ella y la posición de esos puntos en cada cuadro: la tela, la piel y el pelo de entremedio se estiran con suavidad
(lámina delgada, TPS). Con dos láminas y los mismos puntos en las dos, una se vuelve la otra sin que se vean dobles. Escribe los cuadros en una carpeta; el motor los toma por número."""
import os, json, numpy as np, cv2
from concurrent.futures import ProcessPoolExecutor
RAIZ = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + "/../../../.."); T = os.environ.get("B11", "/tmp/w/T")
def lee(f): im = cv2.imread(f, cv2.IMREAD_UNCHANGED); return im if im.shape[2] == 4 else np.dstack([im, np.full(im.shape[:2], 255, np.uint8)])
def pre(im): o = im.astype(np.float32); o[..., :3] *= o[..., 3:] / 255; return o
def des(o): a = np.maximum(o[..., 3:], 1e-3); r = o.copy(); r[..., :3] = o[..., :3] * 255 / a; return np.clip(r + .5, 0, 255).astype(np.uint8)
def tps(D, S, W, H, paso=14):
    """Para cada pixel del dibujo de salida, de qué punto de la lámina viene. `D`: los puntos en la salida; `S`: los mismos en la lámina."""
    D = np.asarray(D, float); S = np.asarray(S, float); n = len(D); U = lambda r2: r2 * np.log(r2 + 1e-9); K = U(((D[:, None] - D[None]) ** 2).sum(-1)); P = np.c_[np.ones(n), D]
    A = np.block([[K + np.eye(n) * 4., P], [P.T, np.zeros((3, 3))]]); C = np.linalg.solve(A, np.r_[S, np.zeros((3, 2))])
    gx, gy = np.meshgrid(np.linspace(0, W - 1, W // paso + 2), np.linspace(0, H - 1, H // paso + 2)); q = np.c_[gx.ravel(), gy.ravel()]
    M = U(((q[:, None] - D[None]) ** 2).sum(-1)) @ C[:n] + np.c_[np.ones(len(q)), q] @ C[n:]
    m = M.reshape(*gx.shape, 2).astype(np.float32); return cv2.resize(m, (W, H), interpolation=cv2.INTER_CUBIC) if False else sube(m, W, H)
def sube(m, W, H):      # la malla gruesa, llevada a cada pixel con sus orillas exactas
    h, w = m.shape[:2]; x, y = np.meshgrid(np.linspace(0, w - 1, W, dtype=np.float32), np.linspace(0, h - 1, H, dtype=np.float32)); return cv2.remap(m, x, y, cv2.INTER_LINEAR)
def dobla(im, D, S, W, H): return cv2.remap(im, tps(D, S, W, H), None, cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0)).clip(0, 255)
def campo(im, controles, W=None, H=None):
    """Empujones locales: cada control es (x, y, radio, dx, dy, giro en grados, escala). Lo que está lejos no se mueve."""
    h, w = im.shape[:2]; x, y = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32)); X, Y = x.copy(), y.copy()
    for cx, cy, r, dx, dy, g, s in controles:
        rx, ry = r if isinstance(r, (tuple, list)) else (r, r); k = np.exp(-(((x - cx - dx) / rx) ** 2 + ((y - cy - dy) / ry) ** 2)); a = -np.radians(g); ux, uy = x - cx - dx, y - cy - dy
        X += k * ((np.cos(a) * ux - np.sin(a) * uy) / s + cx - x); Y += k * ((np.sin(a) * ux + np.cos(a) * uy) / s + cy - y)
    return cv2.remap(im, X, Y, cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0)).clip(0, 255)
def sobre(a, b): return b + a * (1 - b[..., 3:] / 255)
# la misma curva entre claves que usa game/intro.js
def pista(K, f):
    if f <= K[0][0]: return K[0][1:]
    if f >= K[-1][0]: return K[-1][1:]
    i = 0
    while K[i + 1][0] < f: i += 1
    lado = lambda a, b: 0 if a * b <= 0 else 2 * a * b / (a + b); a, b = K[i], K[i + 1]; p = K[i - 1] if i else a; q = K[i + 2] if i + 2 < len(K) else b; h = b[0] - a[0]; t = (f - a[0]) / h; u, w = t * t, t ** 3; o = []
    for j in range(1, len(a)):
        d = (b[j] - a[j]) / h; m = d if p is a else lado((a[j] - p[j]) / (a[0] - p[0]), d); r = d if q is b else lado(d, (q[j] - b[j]) / (q[0] - b[0])); o.append((2 * w - 3 * u + 1) * a[j] + (w - 2 * u + t) * h * m + (3 * u - 2 * w) * b[j] + (w - u) * h * r)
    return o
lim = lambda v, a=0., b=1.: a if v < a else b if v > b else v
paso = lambda f, a, b: lim((f - a) / (b - a)); suave = lambda t: t * t * (3 - 2 * t)
def reparte(fn, F, k=2):
    with ProcessPoolExecutor(k) as p: list(p.map(fn, F, chunksize=4))
def relieve(im, r=16):
    """Un volumen aproximado: la silueta desenfocada da la curva grande y la tinta, la chica. Devuelve hacia dónde mira cada pixel."""
    a = im[..., 3].astype(np.float32) / 255; l = cv2.cvtColor(im[..., :3].astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32) / 255; h = cv2.GaussianBlur(a, (0, 0), r) * 2.2 + cv2.GaussianBlur(l * a, (0, 0), r * .55) * .9
    nx = -cv2.Sobel(h, cv2.CV_32F, 1, 0, ksize=3) * r * .55; ny = -cv2.Sobel(h, cv2.CV_32F, 0, 1, ksize=3) * r * .55; n = np.sqrt(nx * nx + ny * ny + 1); return nx / n, ny / n, 1 / n
def alumbra(im, luces, sombra=None, r=16, N=None):
    """`im` con alfa ya multiplicado. Cada luz: dict(x, y, color BGR 0..1, fuerza, radio, borde). La sombra (color BGR, fuerza) cae donde ninguna luz llega. La tinta negra sigue negra."""
    nx, ny, nz = N if N is not None else relieve(im, r); h, w = im.shape[:2]; x, y = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32)); o = im.copy(); tot = np.zeros((h, w), np.float32); suma = np.zeros((h, w, 3), np.float32)
    for q in luces:
        dx, dy = q["x"] - x, q["y"] - y; d = np.sqrt(dx * dx + dy * dy) + 1; cae = 1 / (1 + (d / q["radio"]) ** 2); k = np.clip((nx * dx + ny * dy) / d * q.get("borde", 1) + nz * q.get("frente", .25), 0, 1.4) * cae * q["fuerza"]; tot += k; suma += k[..., None] * np.array(q["color"], np.float32)
    if sombra: c, s = sombra; k = (np.clip(1 - tot * 1.5, 0, 1) * s)[..., None]; o[..., :3] *= 1 - k * (1 - np.array(c, np.float32))
    lum = o[..., :3].max(-1, keepdims=True) / 255; o[..., :3] += suma * (o[..., :3] * 1.1 + 70 * lum * o[..., 3:] / 255) ; o[..., :3] = np.minimum(o[..., :3], o[..., 3:]); return o
