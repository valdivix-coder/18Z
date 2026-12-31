#!/usr/bin/env python3
"""El que toma agua, de perfil, de 450 a 624: se acerca, traga (se nota en la garganta) y abre los ojos cuando el agua ya le cambió de sabor. Es la marioneta de game/intro.js con respiración, garganta y luz."""
import sys, os, json, numpy as np, cv2
from rig import *
from concurrent.futures import ProcessPoolExecutor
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
    # las venas verdes del cuello no van todavía: el agua sigue limpia
    B8 = o[..., :3].clip(0, 255).astype(np.uint8); hv = cv2.cvtColor(B8, cv2.COLOR_BGR2HSV); v = ((hv[..., 0] > 19) & (hv[..., 0] < 60) & (hv[..., 1] > 110) & (hv[..., 2] > 90)).astype(np.uint8); z = np.zeros(o.shape[:2], np.uint8); cv2.fillPoly(z, [np.array([(1015, 640), (1125, 650), (1175, 700), (1190, 800), (1100, 850), (1015, 850)], np.int32)], 1); v = cv2.dilate(v * z, np.ones((5, 5), np.uint8)); o[..., :3] = np.where(v[..., None] > 0, cv2.inpaint(B8.copy(), v, 5, cv2.INPAINT_TELEA), o[..., :3])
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
# --- la boca abierta: la mandíbula gira desde la articulación, bajo la oreja, y por delante de la comisura el dibujo se parte en dos labios
BISAGRA, COMISURA, FRENTE = np.array([1195., 662.]), np.array([1424., 745.]), np.array([1466., 741.]); TOPE = 24.; BOCAS = {}
def giro(p, a, c=BISAGRA): a = np.radians(a); q = np.asarray(p, float) - c; return np.stack([q[..., 0] * np.cos(a) - q[..., 1] * np.sin(a), q[..., 0] * np.sin(a) + q[..., 1] * np.cos(a)], -1) + c
def boca(a):      # la cabeza con la mandíbula `a` grados abajo
    a = round(a * 2) / 2
    if a in BOCAS: return BOCAS[a]
    ca = LAM[1]; h, w = ca.shape[:2]
    if a < .4: BOCAS[a] = ca; return ca
    m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [np.array([(1402, 746), (1424, 730), (1441, 737), (1443, 752), (1424, 760)], np.int32)], 255); q = ca.clip(0, 255).astype(np.uint8); ca = ca.copy(); k = cv2.GaussianBlur(m, (0, 0), 1.5).astype(np.float32)[..., None] / 255; ca[..., :3] = ca[..., :3] * (1 - k) + cv2.inpaint(q[..., :3].copy(), m, 7, cv2.INPAINT_TELEA) * k      # la comisura vieja se borra
    y, x = np.mgrid[0:h, 0:w].astype(np.float32); P = np.stack([x, y], -1); sm = lambda v: np.clip(v, 0, 1) ** 2 * (3 - 2 * np.clip(v, 0, 1))
    linea = lambda X: np.interp(X, [BISAGRA[0], COMISURA[0], FRENTE[0], 1560], [BISAGRA[1] + 20, COMISURA[1], FRENTE[1], FRENTE[1] - 6])
    def peso(q, abajo): s = sm((q[..., 0] - COMISURA[0] + 4) / 22); d = q[..., 1] - linea(q[..., 0]); k = sm(np.abs(d) / 62) * np.sign(d); v = .5 + .5 * k; v = v * (1 - s) + (1. if abajo else 0.) * s; return v * sm((q[..., 0] - 1176) / 110)
    def copia(abajo):
        q = P.copy()
        for _ in range(9): v = peso(q, abajo)[..., None]; q = P - (giro(q, a) - q) * v
        im = cv2.remap(ca, q[..., 0].astype(np.float32), q[..., 1].astype(np.float32), cv2.INTER_LINEAR); d = q[..., 1] - linea(q[..., 0]); m = np.clip((d if abajo else -d) + (.5 if abajo else 1.5), 0, 1); return im * m[..., None]
    j, u = copia(True), copia(False); S = 4; I = np.zeros((h, w, 4), np.float32); x0, y0, x1, y1 = 1380, 690, 1500, 880; z = np.zeros(((y1 - y0) * S, (x1 - x0) * S, 4), np.uint8); T_ = lambda L: [((np.asarray(L, float) - [x0, y0]) * S).round().astype(np.int32)]
    C = giro(COMISURA, a * .5); U = [C, (C + [1438, 742]) / 2 + [0, -1], (1446, 741), (1460, 742)]; B = [giro(p, a) for p in ((1458, 747), (1446, 747), (1434, 747))]; f = (np.array(U[-1]) + B[0]) / 2 + [-7, 0]
    cv2.fillPoly(z, T_(U + [f] + B), (18, 8, 52, 255), cv2.LINE_AA)                                                       # el fondo de la boca
    le = [giro(p, a * .90) for p in ((1457, 738), (1447, 733), (1436, 737), (1430, 747), (1444, 752), (1457, 750))]; cv2.fillPoly(z, T_(le), (72, 62, 214, 255), cv2.LINE_AA); cv2.polylines(z, T_(le[:4]), False, (30, 16, 90, 255), 5, cv2.LINE_AA)      # la lengua
    di = [(1442, 742.5), (1447, 742), (1459, 742), (1458, 750), (1452, 751.5), (1446, 751), (1442, 749.5)]; cv2.fillPoly(z, T_(di), (226, 244, 250, 255), cv2.LINE_AA); cv2.polylines(z, T_(di[3:]), False, (12, 8, 18, 255), 5, cv2.LINE_AA)
    for X in (1447.5, 1453.5): cv2.polylines(z, T_([(X, 743), (X, 750)]), False, (120, 130, 150, 255), 3, cv2.LINE_AA)
    zz = pre(cv2.resize(z, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA).astype(np.float32)); I[y0:y1, x0:x1] = zz; o = sobre(sobre(sobre(I, j), u), I)
    t = np.zeros_like(z); cv2.polylines(t, T_(U + [(1466, 739)]), False, (8, 6, 12, 255), 13, cv2.LINE_AA); cv2.polylines(t, T_([C] + B[::-1] + [giro((1466, 743), a)]), False, (8, 6, 12, 255), 13, cv2.LINE_AA); t = pre(cv2.resize(t, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA).astype(np.float32)); o[y0:y1, x0:x1] = sobre(o[y0:y1, x0:x1], t); BOCAS[a] = o; return o
def cuerpo(o, t, c, ab=0.):
    global LAM
    if LAM is None: LAM = lamina()
    to, _, cu = LAM; ca = boca(ab * TOPE); m = lambda q: (np.array([[np.cos(np.radians(q[1])) * q[0], -np.sin(np.radians(q[1])) * q[0], q[2] - X0], [np.sin(np.radians(q[1])) * q[0], np.cos(np.radians(q[1])) * q[0], q[3] - Y0]]) * Q) @ np.diag([1 / K, 1 / K, 1]); S = np.array([p for p, _ in ATA], float); w = np.array([v for _, v in ATA])[:, None]; h = np.c_[S, np.ones(len(S))]; Mt, Mc = m(t), m(c); D = (h @ Mt.T) * (1 - w) + (h @ Mc.T) * w
    o = sobre(o, dobla(cu, D, S, W, H)); o = sobre(o, cv2.warpAffine(to, Mt, (W, H), flags=cv2.INTER_LINEAR)); return sobre(o, cv2.warpAffine(ca, Mc, (W, H), flags=cv2.INTER_LINEAR))
def pose(r, bx, by, rt, s=1.05):      # la cabeza se ubica por la boca; el tronco, por la base del cuello
    c = [s, r, 0, 0]; c[2], c[3] = np.array([bx, by]) - punto(c, 1452 / K, 765 / K); n = punto(c, 444, 276); t = [s, rt, 0, 0]; t[2], t[3] = n - punto(t, 444, 276); return t, c
BRAZO = [[450, 10], [471, 5.3], [485, -2.3], [499, -12], [513, -24], [527, -33], [541, -36.8], [660, -36.6], [665, -30]]; OJO = [[505, 0], [513, .5], [520, 1], [549, 1], [640, 1], [648, .5], [653, 0]]
TRAGOS = (560, 582, 603)
def estado(f):
    u = suave(paso(f, 462, 523)); M = G[1]; t0, c0 = list(pista(M["torso"], 450)), list(pista(M["cabeza"], 450)); re = np.sin((f - 450) * .075)
    if f < 525: t1, c1 = pose(-39, 893, 337, 4); L = lambda a, b: [p + (q - p) * u for p, q in zip(a, b)]; c = L(c0, c1); t = L(t0, t1); n = punto(c, 444, 276) - punto(t, 444, 276); t[2] += n[0]; t[3] += n[1]; ab = suave(paso(f, 500, 524)) * .8
    else: at = suave(paso(f, 609, 625)); t, c = pose(-54 + .5 * re + 14 * at, 930 + .03 * (f - 525) - 20 * at, 343 + .7 * re - 5 * at, 4 + .3 * re, 1.05); ab = 1.
    return t, c, ab
OJO = [[498, 0], [506, .5], [514, 1], [606, 1], [609, .5], [612, 0]]; BR = [[450, 10], [470, 5], [500, -14], [524, -33], [624, -33]]
def cuadro(f):
    if G is None: prepara()
    t, c, ab = estado(f); o = np.zeros((H, W, 4), np.float32); B = lambda x, y: (punto(c, x, y) - [X0, Y0]) * Q; A = lambda x, y: (punto(t, x, y) - [X0, Y0]) * Q
    o = cuerpo(o, t, c, ab); j = pista(OJO, f)[0]
    if j > .05: o = pone(o, "ojo-entre" if j < .75 else "ojo-cerrado", c)
    o = pone(o, "o1-brazo", gira(t, 190, 455, pista(BR, f)[0]))
    for a in TRAGOS:      # traga sin mover la cabeza: solo sube y baja la nuez
        u = paso(f, a, a + 15)
        if 0 < u < 1: k = np.sin(np.pi * u); p = B(494, 326) * (1 - u) + (A(425, 336) * .7 + B(494, 326) * .3) * u; q = A(425, 336) - B(494, 326); nn = np.array([-q[1], q[0]]) / np.hypot(*q); nn = nn if nn[1] > 0 else -nn; o = campo(o, [(p[0] - nn[0] * 6, p[1] - nn[1] * 6, 12 * Q, nn[0] * 7 * k * Q, nn[1] * 7 * k * Q, 0, 1 + .10 * k)])
    ch = (np.array([930, 350]) - [X0, Y0]) * Q; g = suave(paso(f, 551, 560)); col = np.array([1., .80, .55]) * (1 - g) + np.array([.07, .95, .42]) * g; pul = .85 + .10 * np.sin(f * .17) + .04 * np.sin(f * .31)
    o = alumbra(o, [dict(x=-900, y=-200, color=(.10, .42, 1.), fuerza=.55, radio=4000, borde=1.5, frente=.05), dict(x=float(ch[0]), y=float(ch[1]), color=tuple(col), fuerza=(.42 + .55 * g) * pul, radio=230 * Q, borde=1.35, frente=.10)], ((.62, .42, .52), .32), r=20)
    cv2.imwrite(f"{SAL}/{f:04d}.png", des(o), [cv2.IMWRITE_PNG_COMPRESSION, 1]); an = ab * TOPE; return f, [[round(float(v), 1) for v in punto(c, p[0] / K, p[1] / K)] for p in (giro(COMISURA, an * .5), giro((1462, 748), an), giro((1476, 752), an), giro((1430, 829), an), (1462, 741), giro((1434, 748), an))]      # comisura, borde y punta del labio de abajo, mentón y labio de arriba: con esto el agua sabe dónde caer
if __name__ == "__main__":
    os.makedirs(SAL, exist_ok=True); F = [int(v) for v in sys.argv[1:]] or list(range(450, 625))
    with ProcessPoolExecutor(2) as p: R = dict(p.map(cuadro, F, chunksize=3))
    f = SAL + "/boca.json"; J = json.load(open(f)) if os.path.exists(f) else {}; J.update({str(k): v for k, v in R.items()}); open(f + "~", "w").write(json.dumps(J)); os.replace(f + "~", f)
