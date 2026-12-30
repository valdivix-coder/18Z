#!/usr/bin/env python3
"""Los doce retratos, recortados de sus láminas originales y animados: `luchadores.py [quién] [cuadros...]`. La cabeza se mueve entera, como una pieza rígida: los rasgos no se deforman. El cuello y los
hombros la siguen con retraso, y la luz les cruza la cara al entrar."""
import sys, os, numpy as np, cv2
from rig import *
I = RAIZ + "/arte/entregas/"; P = I + "intro-agua/pulso/"; R_ = I + "intro-agua/ritmo/"; S = 720; Z = {}
# lámina, recorte, elipse de la cabeza (en el recorte llevado a 720), color de su luz
Q = {"elboris": (P + "alerta.webp", (627, 0, 1254, 627), (345, 260, 235, 290)), "papito": (P + "alerta.webp", (0, 0, 627, 627), (365, 260, 215, 290)), "eltono": (P + "alerta.webp", (0, 627, 627, 1254), (360, 270, 215, 290)), "falzate": (P + "alerta.webp", (627, 627, 1254, 1254), (350, 290, 285, 300)),
     "abuela": (P + "alarma.webp", (0, 0, 612, 612), (380, 260, 260, 270)), "soajane": (P + "alarma.webp", (630, 0, 1254, 612), (300, 250, 230, 250)), "pedrito": (P + "alarma.webp", (0, 632, 627, 1254), (350, 215, 230, 250)), "tatan": (P + "alarma.webp", (627, 632, 1254, 1254), (355, 270, 200, 260)),
     "fiera": (P + "fiera.webp", (0, 0, 1254, 1254), (360, 235, 250, 270)), "tiaevelyn": (R_ + "evelyn.png", None, (355, 215, 250, 250)), "lamami": (I + "lamami/gestos.png", (1536, 0, 2048, 512), (360, 230, 250, 270)), "lamon": (I + "lamon/gestos.png", (1024, 0, 1536, 512), (300, 235, 290, 270))}
ORDEN = ["elboris", "papito", "eltono", "falzate", "abuela", "fiera", "lamami", "lamon", "soajane", "tiaevelyn", "pedrito", "tatan"]
def recorta(n):
    if n in Z: return Z[n]
    f, c, e = Q[n]; im = lee(f)[..., :3]; im = im if c is None else im[c[1]:c[3], c[0]:c[2]]; im = cv2.resize(im, (S, S), interpolation=cv2.INTER_CUBIC if im.shape[0] < S else cv2.INTER_AREA); h = w = S
    fondo = np.median(np.r_[im[4:60, 6:40].reshape(-1, 3), im[4:60, -40:-6].reshape(-1, 3)], 0); d = np.abs(im.astype(np.float32) - fondo).max(-1); d = cv2.GaussianBlur(d, (0, 0), .8); t = (10 if n in ("pedrito", "tatan") else 17) if fondo.sum() < 200 else 34; lib = (d < t).astype(np.uint8)
    m = np.zeros((h + 2, w + 2), np.uint8); q = lib.copy()
    for x in range(0, w, 4):
        if q[2, x]: cv2.floodFill(q, m, (x, 2), 2)
    for y in range(0, int(h * .8), 4):
        for x in (2, w - 3):
            if q[y, x]: cv2.floodFill(q, m, (x, y), 2)
    a = (q != 2).astype(np.uint8); num, l, s, _ = cv2.connectedComponentsWithStats(a); g = 1 + s[1:, 4].argmax(); a = (l == g).astype(np.uint8); num, l, s, _ = cv2.connectedComponentsWithStats(((d < (7 if fondo.sum() < 200 else 40)) & (a > 0)).astype(np.uint8))      # los huecos cerrados por donde se ve el fondo
    if n in ("soajane", "lamon", "abuela", "fiera"):
        for i in range(1, num):
            if s[i, 4] > (900 if fondo.sum() < 200 else 260): a[cv2.dilate((l == i).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0] = 0
    a = a.astype(np.uint8); a = cv2.erode(a, np.ones((3, 3), np.uint8)); al = cv2.GaussianBlur(a.astype(np.float32), (0, 0), .9) * 255
    o = np.dstack([im.astype(np.float32), al]);
    if n == "tatan":      # la aureola brilla sola: se dibuja aparte, en el motor
        o[:92, 150:600, 3] *= (np.arange(92)[:, None] > 73)
    if n == "tiaevelyn":      # su chaqueta es casi del verde del agua: la luz del incendio la entibia
        hs = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); v = ((hs[..., 0] > 30) & (hs[..., 0] < 50) & (hs[..., 1] > 120)).astype(np.float32); v = cv2.GaussianBlur(v, (0, 0), 1)[..., None]; l = o[..., 1:2] / 255; o[..., :3] = o[..., :3] * (1 - v) + l * np.array([58, 150, 196], np.float32) * v
    o[..., :3] *= o[..., 3:] / 255; Z[n] = o, relieve(o, 22); return Z[n]
res = lambda t, w=.42, z=.15: 0. if t <= 0 else 1 - np.exp(-z * t) * np.cos(w * t)
sen = lambda t, c, f=0.: np.sin(2 * np.pi * (t / c + f)); qui = lambda t, a, b: 1 - suave(paso(t, a, b))
GESTO = {      # tiempo desde que entra -> cabeza (corrimiento, giro, porte) y hombros
 "elboris": lambda t: (24 * res(t - 3) + 5 * sen(t, 5) * qui(t, 8, 22), 6 * res(t - 3) + 3 * sen(t, 4) * qui(t, 8, 22), 3.5 * res(t - 3) + 1.5 * sen(t, 5, .2) * qui(t, 8, 22), 1 + .07 * res(t - 3), 5),      # avisa: se echa adelante y sacude
 "papito": lambda t: (-9 * res(t - 5), 16 * qui(t, 0, 6) - 13 * res(t - 5), -3.5 * res(t - 5), 1.05 - .06 * res(t - 5), -9 * res(t - 5)),      # atónito: se va para atrás
 "eltono": lambda t: (2 * sen(t, 4) * qui(t, 10, 24) * paso(t, 3, 10), 13 * suave(paso(t, 2, 16)), 0, 1 + .05 * suave(paso(t, 2, 26)), -7 * suave(paso(t, 3, 18))),      # aprieta y avanza
 "falzate": lambda t: (6 * res(t - 4), 20 * qui(t, 0, 7) - 14 * res(t - 5), 5 * qui(t, 0, 7) - 6 * res(t - 5), 1.02, 0),      # levanta la cabeza
 "abuela": lambda t: (16 * res(t - 3) + 3 * sen(t, 4), 5 + 2.4 * sen(t, 3.4), 2.5 * res(t - 3) + 1.1 * sen(t, 5), 1 + .05 * res(t - 3), 5 * sen(t, 4) * qui(t, 6, 24) - 6),      # tiembla de rabia
 "fiera": lambda t: (-14 * qui(t, 0, 5) + 12 * res(t - 5), -4 * res(t - 5), -4 * qui(t, 0, 5) + 4 * res(t - 5), 1 + .04 * res(t - 5), -4 * res(t - 8)),      # va a interrumpir
 "lamami": lambda t: (13 * np.sin(t * .55) * np.exp(-t * .07), -6 * res(t - 3), 3.4 * np.sin(t * .55 + .4) * np.exp(-t * .07), 1.01, -7 * res(t - 4)),      # niega
 "lamon": lambda t: (10 - 16 * suave(paso(t, 3, 15)), 0, 5 - 10.5 * suave(paso(t, 3, 16)), 1 + .03 * suave(paso(t, 3, 24)), 3 * sen(t, 25)),      # ladea y desafía
 "soajane": lambda t: (12 * np.exp(-((t - 5) / 3.2) ** 2) + 13 * np.exp(-((t - 15) / 3.4) ** 2), -5 * np.exp(-((t - 5) / 3.2) ** 2) - 6 * np.exp(-((t - 15) / 3.4) ** 2), 2 - 4.5 * np.exp(-((t - 5) / 3.2) ** 2) - 5 * np.exp(-((t - 15) / 3.4) ** 2), 1 + .03 * np.exp(-((t - 15) / 4) ** 2), -5 * np.exp(-((t - 15) / 4) ** 2)),      # llama dos veces
 "tiaevelyn": lambda t: (0, 18 - 24 * suave(paso(t, 1, 14)), 2.5 - 3.5 * suave(paso(t, 1, 14)), 1 + .02 * suave(paso(t, 4, 24)), 8 - 14 * suave(paso(t, 2, 15))),      # se yergue
 "pedrito": lambda t: (3 * suave(paso(t, 3, 24)), -12 + 25 * suave(paso(t, 2, 24)), -2.5 + 6 * suave(paso(t, 2, 24)), 1, 5 * suave(paso(t, 3, 24))),      # baja la cabeza
 "tatan": lambda t: (3 * sen(t, 3.2) * qui(t, 6, 20), 9 - 24 * res(t - 2, .5, .13), 2.5 * sen(t, 4) * qui(t, 6, 20), 1.0, -13 * res(t - 2, .5, .15))}      # salta del susto
def cuadro(a):
    n, t = a; im, N = recorta(n); cx, cy, rx, ry = Q[n][2]; dx, dy, g, s, ho = GESTO[n](t); dy += 1.6 * sen(t, 40); y, x = np.mgrid[0:S, 0:S].astype(np.float32)
    # rígida dentro de la elipse; se apaga hacia los hombros, y desde el cuello gira
    rho = np.sqrt(((x - cx - dx) / rx) ** 2 + ((y - cy - dy) / ry) ** 2); w = 1 - np.clip((rho - 1.0) / .62, 0, 1); w = w * w * (3 - 2 * w); w = np.where(y < cy, 1 - np.clip((rho - 1.35) / .6, 0, 1), w).astype(np.float32); px, py = cx, cy + ry * .95; an = -np.radians(g); ux, uy = x - px - dx, y - py - dy; Xc = (np.cos(an) * ux - np.sin(an) * uy) / s + px; Yc = (np.sin(an) * ux + np.cos(an) * uy) / s + py
    X = x * (1 - w) + Xc * w; Y = (y - ho * np.clip((y - cy) / 200, 0, 1)) * (1 - w) + Yc * w; im2 = np.pad(im, ((0, 40), (0, 0), (0, 0)), mode="edge"); o = cv2.remap(im2, X.astype(np.float32), Y.astype(np.float32), cv2.INTER_CUBIC, borderValue=(0, 0, 0, 0)).clip(0, 255); NN = tuple(cv2.remap(v, X.astype(np.float32), Y.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE) for v in N)
    lado = 1 if ORDEN.index(n) % 2 == 0 else -1; b = suave(paso(t, -1, 12)); lx = S / 2 + lado * (1100 - 1500 * b); fu = 1.5 * np.exp(-max(0, t - 1) * .16) + .42; pa = .85 + .1 * sen(t, 7) + .07 * sen(t, 3.1)
    o = alumbra(o, [dict(x=float(lx), y=80., color=(.42, .80, 1.), fuerza=fu, radio=780, borde=1.3, frente=.18), dict(x=S / 2 - lado * 760., y=840., color=(.05, .34, 1.), fuerza=.85 * pa, radio=760, borde=1.7, frente=.02)], ((.64, .32, .46), .46), N=NN)
    cv2.imwrite(f"{T}/luchador/{ORDEN.index(n):02d}{t:02d}.png", des(o), [cv2.IMWRITE_PNG_COMPRESSION, 1])
if __name__ == "__main__":
    os.makedirs(T + "/luchador", exist_ok=True); q = sys.argv[1:]; L = [q[0]] if q and q[0] != "todos" else ORDEN; F = [int(v) for v in q[1:]] or list(range(30)); reparte(cuadro, [(n, t) for n in L for t in F])
