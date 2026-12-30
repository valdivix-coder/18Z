#!/usr/bin/env python3
"""El que toma agua, de perfil, de 450 a 624: se acerca, traga (se nota en la garganta) y abre los ojos cuando el agua ya le cambió de sabor. Es la marioneta de game/intro.js con respiración, garganta y luz."""
import sys, os, json, numpy as np, cv2
from rig import *
Q = 2.2; X0, Y0, AN, AL = -60, 60, 1080, 520; W, H = int(AN * Q), int(AL * Q); SAL = T + "/bebe"; TRAGOS = (541, 556, 571, 586, 600)
viejo = lambda f: np.interp(f, [450, 541, 600, 625], [450, 541, 637, 662])      # el mismo movimiento de antes, con menos espera
G = None
def prepara():
    global G
    TB = json.load(open(T + "/tabla.json")); M = json.load(open(T + "/pistas.json")); O = pre(lee(T + "/oficinista.png")); G = TB, M, {n: O[t[2]:t[2] + t[4], t[1]:t[1] + t[3]] for n, t in TB.items() if t[0] == "oficinista"}
def mat(n, t):      # de la lámina a la pantalla
    q = G[0][n]; s, r, x, y = t; a = np.radians(r); kx, ky = q[7] / q[3], q[8] / q[4]; c, d = np.cos(a) * s, np.sin(a) * s; return np.array([[c * kx, -d * ky, c * q[5] - d * q[6] + x - X0], [d * kx, c * ky, d * q[5] + c * q[6] + y - Y0]], np.float64) * Q
def pone(o, n, t): return sobre(o, cv2.warpAffine(G[2][n], mat(n, t), (W, H), flags=cv2.INTER_AREA if False else cv2.INTER_LINEAR))
K = 2.5; LAM = None      # la lámina del ilustrador, rearmada en tres capas: el cuello abajo, la camisa encima y la cabeza sobre las dos. El cuello se estira solo entre la mandíbula y el cuello de la camisa
CABEZA = [(880, 230), (1640, 230), (1640, 900), (1290, 870), (1196, 812), (1184, 745), (1178, 694), (1140, 686), (1108, 657), (1029, 652), (985, 600), (930, 574), (905, 548), (880, 530)]; CUELLO = [(1029, 652), (1108, 657), (1140, 686), (1178, 694), (1184, 745), (1196, 812), (1110, 836), (1036, 838), (1038, 750)]
ATA = [((1100, 640), 1), ((1186, 690), 1), ((1205, 803), 1), ((1112, 834), 0), ((1040, 836), 0), ((1036, 740), .25), ((1110, 745), .5), ((1160, 822), .5)]      # punto del cuello y cuánto sigue a la cabeza
def lamina():
    o = np.zeros((int(560 * K), int(660 * K), 4), np.float32)
    for n in ("o1-torso", "o1-cabeza"): t = G[0][n]; o = sobre(o, cv2.warpAffine(G[2][n], np.float64([[t[7] / t[3] * K, 0, t[5] * K], [0, t[8] / t[4] * K, t[6] * K]]), (o.shape[1], o.shape[0]), flags=cv2.INTER_LINEAR))
    def corta(L, s=1.): m = np.zeros(o.shape[:2], np.uint8); cv2.fillPoly(m, [np.array(L, np.int32)], 255); return cv2.GaussianBlur(m, (0, 0), s).astype(np.float32)[..., None] / 255
    c, n = corta(CABEZA), corta(CUELLO); piel = np.zeros_like(o); cv2.fillPoly(piel, [np.array([(985, 610), (1150, 600), (1206, 690), (1202, 800), (1160, 818), (1112, 832), (1090, 880), (1000, 880)], np.int32)], (64, 143, 245, 255)); cv2.fillPoly(piel, [np.array([(1188, 720), (1270, 760), (1262, 800), (1214, 812), (1186, 806)], np.int32)], (10, 8, 14, 255)); som = corta([(1100, 600), (1230, 660), (1230, 815), (1165, 800), (1150, 715), (1090, 670)], 9) * .42; piel[..., :3] *= 1 - som * (1 - np.array([.55, .42, .50], np.float32)); q = o.copy(); q[..., :3] *= 1 - som * .55; piel = piel * (1 - n) + q * n
    return o * (1 - np.clip(c + n, 0, 1)), o * c, piel
def cuerpo(o, t, c):
    global LAM
    if LAM is None: LAM = lamina()
    to, ca, cu = LAM; m = lambda q: (np.array([[np.cos(np.radians(q[1])) * q[0], -np.sin(np.radians(q[1])) * q[0], q[2] - X0], [np.sin(np.radians(q[1])) * q[0], np.cos(np.radians(q[1])) * q[0], q[3] - Y0]]) * Q) @ np.diag([1 / K, 1 / K, 1]); S = np.array([p for p, _ in ATA], float); w = np.array([v for _, v in ATA])[:, None]; h = np.c_[S, np.ones(len(S))]; Mt, Mc = m(t), m(c); D = (h @ Mt.T) * (1 - w) + (h @ Mc.T) * w
    o = sobre(o, dobla(cu, D, S, W, H)); o = sobre(o, cv2.warpAffine(to, Mt, (W, H), flags=cv2.INTER_LINEAR)); return sobre(o, cv2.warpAffine(ca, Mc, (W, H), flags=cv2.INTER_LINEAR))
def punto(t, x, y): s, r, X, Y = t; a = np.radians(r); return np.array([X + s * (x * np.cos(a) - y * np.sin(a)), Y + s * (x * np.sin(a) + y * np.cos(a))])
def gira(t, px, py, d): s, r, x, y = t; a, b = np.radians(r), np.radians(r + d); return [s, r + d, x + s * (px * np.cos(a) - py * np.sin(a) - px * np.cos(b) + py * np.sin(b)), y + s * (px * np.sin(a) + py * np.cos(a) - px * np.sin(b) - py * np.cos(b))]
BRAZO = [[450, 10], [471, 5.3], [485, -2.3], [499, -12], [513, -24], [527, -33], [541, -36.8], [660, -36.6], [665, -30]]; OJO = [[505, 0], [513, .5], [520, 1], [549, 1], [640, 1], [648, .5], [653, 0]]
def cuadro(f):
    if G is None: prepara()
    M = G[1]; v = viejo(f); t = list(pista(M["torso"], v)); c = list(pista(M["cabeza"], v)); tr = max([np.sin(np.pi * paso(f, a, a + 13)) ** 2 for a in TRAGOS]); re = np.sin(f * .19)
    sa = paso(f, 610, 625) ** 2; t[3] += 1.6 * re - 4 * tr - 12 * sa; t[2] -= 30 * sa; c[3] += 1.1 * re - 7 * tr - 16 * sa; c[1] += -2.6 * tr + .5 * np.sin(f * .13); c[2] += 5 * tr - 36 * sa; c = gira(c, 444, 276, 11 * sa)      # al final se echa atrás: el corte lo toma en movimiento
    o = np.zeros((H, W, 4), np.float32); A = lambda x, y: (punto(t, x, y) - [X0, Y0]) * Q; B = lambda x, y: (punto(c, x, y) - [X0, Y0]) * Q
    o = cuerpo(o, t, c)
    j = pista(OJO, v)[0]
    if j > .05: o = pone(o, "ojo-entre" if j < .75 else "ojo-cerrado", c)
    o = pone(o, "o1-brazo", gira(t, 190, 455, pista(BRAZO, v)[0]))
    for a in TRAGOS:      # la nuez sube y baja por la garganta con cada trago
        u = paso(f, a + 1, a + 14)
        if 0 < u < 1: k = np.sin(np.pi * u); p = B(500, 322) * (1 - u) + (A(416, 336) * .8 + B(500, 322) * .2) * u; q = A(416, 336) - B(500, 322); nn = np.array([-q[1], q[0]]) / np.hypot(*q); nn = nn if nn[1] > 0 else -nn; o = campo(o, [(p[0] - nn[0] * 6, p[1] - nn[1] * 6, 13 * Q, nn[0] * 11 * k * Q, nn[1] * 11 * k * Q, 0, 1 + .20 * k)])
    ch = (np.array([930, 350]) - [X0, Y0]) * Q; g = suave(paso(f, 551, 560)); col = np.array([1., .80, .55]) * (1 - g) + np.array([.07, .95, .42]) * g; pul = .85 + .15 * np.sin(f * .7) + .1 * np.sin(f * 1.7)
    o = alumbra(o, [dict(x=-900, y=-200, color=(.10, .42, 1.), fuerza=.55, radio=4000, borde=1.5, frente=.05), dict(x=float(ch[0]), y=float(ch[1]), color=tuple(col), fuerza=(.42 + .55 * g) * pul, radio=230 * Q, borde=1.35, frente=.10)], ((.62, .42, .52), .32), r=20)
    cv2.imwrite(f"{SAL}/{f:04d}.png", des(o), [cv2.IMWRITE_PNG_COMPRESSION, 1])
if __name__ == "__main__": os.makedirs(SAL, exist_ok=True); reparte(cuadro, [int(v) for v in sys.argv[1:]] or list(range(450, 625)))
