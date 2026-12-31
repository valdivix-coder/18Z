#!/usr/bin/env python3
"""La selfie (825 a 974) y las tres noticias (cuadros 0 a 99 de cada una): `gente.py [pareja|zombi|banderines|cafe|prensa|micro] [cuadros...]`. Cada persona tiene una acción con antes, durante y después."""
import sys, os, json, numpy as np, cv2
from rig import *
import hora
TB = NO = None; Z = {}
def pieza(n, atlas="oficinista", tb=None):
    k = (n, atlas)
    if k not in Z:
        global TB, NO
        if TB is None: TB = json.load(open(T + "/tabla.json")); NO = json.load(open(T + "/noticias.json"))
        im = Z.setdefault(atlas, pre(lee(f"{T}/{atlas}.png")))
        if atlas == "noticias": x, y, w, h = NO[n][:4]
        else: x, y, w, h = TB[n][1:5]
        Z[k] = im[y:y + h, x:x + w].copy()
    return Z[k]
def orla(im, i, a, d, b, copia="b"):      # margen para que el gesto no se corte; hacia abajo se repite la orilla
    o = np.pad(im, ((a, 0), (i, d), (0, 0))); return np.pad(o, ((0, b), (0, 0), (0, 0)), mode="edge" if "b" in copia else "constant")
def guarda(d, f, o, k=1.): os.makedirs(f"{T}/{d}", exist_ok=True); o = o if k == 1 else cv2.resize(o, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); cv2.imwrite(f"{T}/{d}/{f:04d}.png", des(hora.gente(o, "ocaso") if d == "cafe" else o), [cv2.IMWRITE_PNG_COMPRESSION, 1])
sen = lambda f, cada, fa=0.: np.sin(2 * np.pi * (f / cada + fa)); bul = lambda f, a, b, c: suave(paso(f, a, b)) * (1 - suave(paso(f, b, c))); res = lambda t, w=.42, z=.14: 0. if t <= 0 else 1 - np.exp(-z * t) * np.cos(w * t)
def hojas(H, W, f, k=1.):      # la sombra de las hojas que pasa por encima de todos: el mismo sol para la calle y para ellos
    y, x = np.mgrid[0:H, 0:W].astype(np.float32) / k; v = np.sin(x * .011 + y * .006 + f * .016) + np.sin(x * .019 - y * .014 + 1.7 + f * .011) + .7 * np.sin(x * .034 + y * .027 - f * .023); return np.clip((v - .35) * 1.6, 0, 1)
def soleada(o, f, luces, k=1., som=.30, r=18, base=((.62, .42, .55), .30)):
    o = o.copy(); h = hojas(*o.shape[:2], f, k)[..., None] * som; o[..., :3] *= 1 - h * (1 - np.array([.62, .40, .52], np.float32)); return alumbra(o, luces, base, r=r)
FL = lambda f: [0, .55, 1.7, 1.3, .8, .4, .15][int(lim(f - 963, 0, 6))]      # el flash, 964 a 969
def pareja(f0):
    f = min(f0, 966); M = 70; im = orla(pieza("pareja", "pareja"), M, M, M, M); rie = 1 - suave(paso(f, 946, 960)); a = abs(np.sin(np.pi * (f - 825) / 12.5)) * rie; b = abs(np.sin(np.pi * (f - 829) / 12.5)) * rie; ap = suave(paso(f, 876, 902)); po = res(f - 948, .5, .2) if f > 948 else 0; v = sen(f, 46)
    c = [(300, 110, (260, 210), 5 * sen(f, 71) + 10 * bul(f, 915, 930, 946), 6 * sen(f, 53, .2) - 9 * bul(f, 915, 930, 946), 1.6 * sen(f, 62), 1),      # la mano y el teléfono buscan el cuadro
         (650, 330, (165, 185), 6 * ap - 3 * a + 6 * po, -8 * a + 3 - 5 * po, -2.6 * ap + 2.4 * sen(f, 50) * rie - 2 * po, 1), (640, 400, (75, 52), 0, 4 * a, 0, 1 + .10 * a), (880, 470, (170, 190), -15 * ap - 4 * po, -9 * b + 4 + 3 * ap - 4 * po, -5.5 * ap + 2.6 * sen(f, 50, .3) * rie, 1), (900, 545, (70, 55), 0, 4 * b, 0, 1 + .11 * b),
         (1120, 385, 75, 3 * v, -3 * b, 5 * sen(f, 50, .1), 1), (1180, 580, (130, 150), 9 * v + 5 * b, 5 * sen(f, 46, .3), 5 * v, 1), (620, 190, (150, 60), 5 * sen(f, 41, .1), 3 * sen(f, 37), 2 * v, 1), (480, 370, (60, 110), -5 * v, 0, 3 * v, 1), (1090, 565, 38, 3 * sen(f, 25), 0, 8 * sen(f, 25, .1), 1),
         (740, 800, (150, 160), 0, -5 * a - 8 * bul(f, 852, 870, 892), 1.5 * sen(f, 50), 1), (1090, 840, (170, 160), 3 * sen(f, 50, .5), -5 * b - 22 * bul(f, 900, 922, 944), -3 * bul(f, 900, 922, 944), 1), (420, 700, (260, 260), 0, -5 * a, 0, 1 + .008 * a), (1300, 850, (200, 240), 0, -6 * b, 0, 1 + .008 * b)]
    o = campo(im, [(x + M, y + M, r, dx, dy, g, s) for x, y, r, dx, dy, g, s in c]); fl = FL(f0)
    L = [dict(x=2300., y=-500., color=(.12, .50, 1.), fuerza=.62, radio=2600, borde=1.5, frente=.05)] + ([dict(x=520. + M, y=130. + M, color=(.86, .97, 1.), fuerza=1.5 * fl, radio=900, borde=1.2, frente=.45)] if fl else [])
    guarda("pareja", f0, soleada(o, f, L, som=.30 if fl < .5 else .1, base=((.60, .38, .52), .30 if fl < .5 else .72)), .8)
def zombi(f0):
    f = min(f0, 966); M = 60; im = orla(pieza("alcance"), M, M, M, M); p = (f - 825) / 25; s = np.sin(np.pi * p); q = abs(np.sin(np.pi * p)); j = .5 + .5 * sen(f, 37)
    c = [(150, 110, (150, 140), 5 * s, 5 * q, 5.5 * np.sin(np.pi * p - .5), 1), (178, 150, (46, 40), 0, 5 * j, 0, 1 + .10 * j), (540, 560, (110, 170), -26 * np.sin(np.pi * p - .7), -5 * q, 9 * np.sin(np.pi * p - .9), 1), (590, 640, 70, -10 * np.sin(np.pi * p - 1.3), 0, 9 * np.sin(np.pi * p - 1.4), 1), (290, 230, (200, 150), 6 * s, 6 * q, 1.5 * s, 1), (300, 480, (60, 110), -9 * np.sin(np.pi * p - .9), 0, 5 * np.sin(np.pi * p - 1), 1), (350, 660, (150, 130), -8 * s, 0, -2 * s, 1)]
    o = campo(im, [(x + M, y + M, r, dx, dy, g, k) for x, y, r, dx, dy, g, k in c]); fl = FL(f0)
    guarda("zombi", f0, soleada(o, f, [dict(x=1600., y=-500., color=(.12, .50, 1.), fuerza=.62, radio=1800, borde=1.5, frente=.05)] + ([dict(x=-900., y=100., color=(.86, .97, 1.), fuerza=.9 * fl, radio=1100, borde=1.4, frente=.3)] if fl else []), .8, r=12), 1.)
def banderines(f0):
    f = min(f0, 966); im = orla(pieza("guirnalda", "pareja"), 20, 20, 20, 60, ""); H, W = im.shape[:2]; k = ("ban", 0)
    if k not in Z:
        a = im[..., 3] > 60; n = a.sum(0); lib = n < 40; B = []; x = 0
        while x < W:
            if not lib[x]:
                y = x
                while y < W and not lib[y]: y += 1
                if y - x > 90: B.append((x, y))
                x = y
            x += 1
        idx = np.zeros(W, np.float32); top = np.zeros(W, np.float32); cen = np.zeros(W, np.float32); li = [0] + [(B[i][1] + B[i + 1][0]) // 2 for i in range(len(B) - 1)] + [W]
        for i, (x, y) in enumerate(B): idx[li[i]:li[i + 1]] = i; cen[li[i]:li[i + 1]] = (x + y) / 2; top[li[i]:li[i + 1]] = np.argmax(a[:, x + 12:y - 12], 0).min()
        Z[k] = idx, cen, top; print("banderines", len(B)) if f == 825 else None
    idx, cen, top = Z[k]; x, y = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32)); d = np.clip(y - top, 0, None); fa = idx * .9; vi = .82 + .34 * np.sin(f * .025); an = (.17 * np.sin(2 * np.pi * f / 118 - fa) + .05 * np.sin(2 * np.pi * f / 71 - fa * 1.7) - .05) * vi; u = (x - cen); on = 2 * np.pi * (u / 150 - f / 74 + idx * .3); w = np.clip(d / 90, 0, 1); cu = 5 * np.sin(f * .034 + x * .002)      # el mismo aire tranquilo de la escena: la tela va al paso de la gente, no más rápido
    o = cv2.remap(im, (x - d * np.sin(an)).astype(np.float32), (y - w * 5.5 * np.sin(on) * vi - cu).astype(np.float32), cv2.INTER_CUBIC).clip(0, 255)
    # el blanco toma el naranjo del cielo; el rojo y el azul siguen siendo los de la bandera; los pliegues llevan sombra ciruela
    o[..., :3] *= np.array([.70, .87, 1.], np.float32); s = (np.clip(np.cos(on), 0, 1) * .34 * w * vi + np.clip(np.sin(an * 5), 0, 1) * .16)[..., None]; o[..., :3] *= 1 - s * (1 - np.array([.62, .34, .46], np.float32)); b = (np.clip(-np.cos(on), 0, 1) * w * .30)[..., None]; o[..., :3] = np.minimum(o[..., :3] * (1 + b) + b * np.array([10, 40, 70], np.float32) * o[..., 3:] / 255, o[..., 3:]); h = hojas(H, W, f)[..., None] * .34; o[..., :3] *= 1 - h * (1 - np.array([.62, .38, .5], np.float32)); fl = FL(f0)
    if fl: q = (np.exp(-((x - 450) / 900) ** 2) * .26 * fl)[..., None]; o[..., :3] = np.minimum(o[..., :3] * (1 - .3 * min(1, fl)) + q * np.array([200, 235, 255], np.float32) * o[..., 3:] / 255 * .8, o[..., 3:])
    guarda("banderines", f0, o, .7)
# --- las noticias: un solo lienzo por escena, en las medidas de las láminas
def pon(o, im, x, y, giro=0., cx=0., cy=0., s=1.):      # la pieza con su esquina en (x, y), girada alrededor de (cx, cy) de la pieza
    a = np.radians(giro); c, d = np.cos(a) * s, np.sin(a) * s; M = np.array([[c, -d, x + cx - c * cx + d * cy], [d, c, y + cy - d * cx - c * cy]]); return sobre(o, cv2.warpAffine(im, M, (o.shape[1], o.shape[0]), flags=cv2.INTER_LINEAR))
def entera(n):      # el recorte original partió el micrófono de ella y una pata del trípode entre dos piezas: aquí vuelve cada cosa a su dueño
    k = ("entera", n)
    if k not in Z:
        P = {q: pieza(q, "noticias").copy() for q in ("periodista", "tripode", "chico")}; X = {q: NO[q][4:6] for q in P}
        a = np.zeros((900, 420, 4), np.float32); a[:P["periodista"].shape[0], :319] = P["periodista"]; f = P["tripode"][:260, :34].copy(); x, y = X["tripode"][0] - X["periodista"][0], X["tripode"][1] - X["periodista"][1]; a[y:y + 260, x:x + 34] = np.maximum(a[y:y + 260, x:x + 34], f); P["tripode"][:260, :34] = 0
        b = np.zeros((760, 680, 4), np.float32); b[:P["tripode"].shape[0], :587] = P["tripode"]; f = P["chico"][500:, :42].copy(); x, y = X["chico"][0] - X["tripode"][0], X["chico"][1] + 500 - X["tripode"][1]; h = min(f.shape[0], 760 - y); b[y:y + h, x:x + 42] = np.maximum(b[y:y + h, x:x + 42], f[:h]); P["chico"][500:, :42] = 0
        for q, v in (("periodista", a), ("tripode", b), ("chico", P["chico"])): Z[("entera", q)] = v
    return Z[k]
def rigN(n, c, M=60, copia="b"): return campo(orla(entera(n) if n in ("periodista", "tripode", "chico") else pieza(n, "noticias"), M, M, M, M, copia), [(x + M, y + M, r, dx, dy, g, s) for x, y, r, dx, dy, g, s in c])
CAFE = (900, 220, 1520, 860); PRENSA = (900, 220, 1960, 980); MICRO = (1320, 1240)
def cafe(f):
    X, Y, W, H = CAFE; o = np.zeros((H, W, 4), np.float32); toca = lambda c, fa=0: 3.5 * max(0, sen(f, c, fa)) ** 3
    o = pon(o, rigN("fila", [(170, 200, (120, 130), 2 * sen(f, 90), 2 * sen(f, 60), 1.4 * sen(f, 90, .2), 1), (45, 380, (52, 60), 0, -toca(17), 1.5 * toca(17), 1), (400, 130, (120, 130), 1.5 * sen(f, 80), 2.5 * sen(f, 66, .3), 1.2 * sen(f, 80, .1) + 2.5 * bul(f, 60, 72, 92), 1), (325, 320, (52, 60), 0, -toca(23, .3), 1.8 * toca(23, .3), 1), (460, 420, (190, 200), 0, -3 * sen(f, 66, .2), 0, 1 + .005 * sen(f, 66)), (180, 480, (140, 180), 0, -3 * sen(f, 60, .1), 0, 1)]), 926 - X - 60, 269 - Y - 60)
    mira = suave(paso(f, 44, 66)); gr = suave(paso(f, 74, 90)); de = .5 + .5 * sen(f, 58)
    o = pon(o, rigN("zombie", [(150, 140, (150, 150), 26 * mira + 14 * gr + 3 * sen(f, 58), 4 * de - 18 * mira - 4 * gr, -11 * mira - 5 * gr + 2 * sen(f, 58, .2), 1), (130, 232, (48, 42), 0, 4 * de + 13 * gr, 0, 1 + .08 * de + .28 * gr), (115, 330, (90, 110), -4 * mira, 16 * mira + 12 * gr, 9 * mira, 1), (330, 260, (170, 180), 10 * mira + 16 * gr, 3 * sen(f, 58, .1) - 5 * gr, 2 * gr, 1 + .006 * sen(f, 58)), (300, 560, (70, 130), 12 * gr, -4 * gr, -5 * gr, 1), (240, 470, (50, 110), 5 * sen(f, 58, .6), 0, 3 * sen(f, 58, .5), 1)]), 1470 - X - 60, 304 - Y - 60)
    of = res(f - 7, .30, .12) - .10 * bul(f, 0, 5, 12); cu = suave(paso(f, 34, 48)); su = res(f - 70, .38, .13); dx = 72 * (1 - of) + 44 * su + 1.6 * sen(f, 9) * su; dy = 34 * (1 - of) + 26 * su + 1.4 * sen(f, 31) + 1.5 * sen(f, 7) * su
    ella = rigN("ella", [(90, 120, (120, 125), -10 * cu + 34 * su - 6 * of, 3 * sen(f, 62) - 6 * cu - 8 * su, -5 * cu + 11 * su, 1), (42, 158, (30, 26), 0, 2 + 5 * su, 0, 1 + .22 * su), (75, 105, (32, 22), 0, -3 * su, 0, 1 + .14 * su), (320, 170, (80, 130), 12 * sen(f, 44) - 16 * of * (1 - paso(f, 14, 40)) + 26 * bul(f, 72, 82, 99) - 14 * cu, 4 * sen(f, 44, .2) - 8 * bul(f, 72, 80, 99), 6 * sen(f, 44, .1) + 10 * bul(f, 74, 84, 99), 1), (170, 370, (150, 200), -8 * of + 26 * su, -3 * sen(f, 62, .1) - 4 * su, -1.5 * of + 3 * su, 1), (190, 360, (60, 60), 6 * su, -10 * su, 0, 1)])
    ma, va = pieza("manga", "noticias"), pieza("vaso", "noticias"); C, V = np.array([2062, 640.]), np.array([1948, 592.]); C2 = C + [-6 * of + 22 * su, 0]; V2 = V + [dx, dy]; th = np.degrees(np.arctan2(*(V2 - C2)[::-1]) - np.arctan2(*(V - C)[::-1])); l = np.hypot(*(V2 - C2)) / np.hypot(*(V - C)); a = np.radians(th); R = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]]) @ np.diag([l, 1.]); p = C2 - R @ C + R @ np.array([1896, 556.]) - [X, Y]; o = sobre(o, cv2.warpAffine(ma, np.c_[R, p], (W, H), flags=cv2.INTER_LINEAR)); o = pon(o, ella, 1985 - X - 60, 362 - Y - 60); o = pon(o, va, 1788 - X + dx, 475 - Y + dy, 5 * sen(f, 8) * su * .35 + 4 * su, 60, 60)
    o = alumbra(o, [dict(x=2100., y=-900., color=(.46, .72, 1.), fuerza=.46, radio=2400, borde=1.5, frente=.05), dict(x=-500., y=-300., color=(1., .80, .62), fuerza=.30, radio=1700, borde=1.2, frente=.05)], ((.66, .50, .52), .24), r=14); guarda("cafe", f, o, .72)
def prensa(f):
    X, Y, W, H = PRENSA; o = np.zeros((H, W, 4), np.float32); ve = suave(paso(f, 40, 50)); hu = res(f - 56, .30, .12); av = f / 25; paso1 = np.floor(av) + suave(paso(av % 1, .25, .85)); emp = np.sin(np.pi * paso(av % 1, .25, .85)); ac = suave(paso(f, 30, 95))
    o = pon(o, rigN("chico", [(60, 60, (70, 70), 3 * sen(f, 50), 2 * abs(sen(f, 50)), 6 * sen(f, 50, .1), 1), (50, 160, (50, 60), 0, 3 * sen(f, 50), 3 * sen(f, 50, .4), 1), (150, 290, (40, 90), 8 * sen(f, 50, .3), 0, 6 * sen(f, 50, .3), 1), (90, 520, (60, 90), 12 * sen(f, 50), -4 * max(0, sen(f, 50)), 0, 1), (200, 520, (60, 90), -10 * sen(f, 50), -4 * max(0, -sen(f, 50)), 0, 1)], copia=""), 1846 - X - 60 - 60 * f / 99, 481 - Y - 60)
    o = pon(o, rigN("periodista", [(200, 90, (100, 100), 14 * ve - 34 * hu, 4 * sen(f, 60) - 14 * ve + 2 * hu, -13 * ve - 5 * hu, 1), (105, 90, (60, 90), 6 * sen(f, 44) + 20 * bul(f, 57, 66, 92), 0, 8 * sen(f, 44, .1) + 8 * bul(f, 57, 66, 92), 1), (290, 190, (60, 70), -10 * hu, 30 * hu - 5 * ve, 14 * hu, 1), (170, 230, (130, 150), -22 * hu, -3 * sen(f, 60, .1), -3 * hu, 1), (200, 420, (130, 170), -10 * hu, 0, 0, 1)], copia=""), 982 - X - 60 - 14 * hu, 378 - Y - 60)
    gira1 = suave(paso(f, 76, 90)); o = pon(o, rigN("tripode", [(255, 80, (90, 90), 3 * sen(f, 40) + 8 * gira1, 3 * sen(f, 33) - 16 * gira1, 2 * sen(f, 40, .2) - 13 * gira1, 1), (340, 410, (55, 50), 2 * sen(f, 14), 4 * sen(f, 14, .2), 4 * sen(f, 14, .1) * (1 - gira1), 1), (430, 120, (60, 50), 0, 2 * sen(f, 28), 3 * sen(f, 28), 1), (190, 170, (130, 110), 0, -4 * sen(f, 48) - 6 * gira1, 0, 1)], copia=""), 1300 - X - 60, 439 - Y - 60)
    a = 1 + .10 * suave(f / 99); cam = rigN("camara", [(210, 170, (180, 190), -20 * ac + 5 * sen(f, 50), -16 * ac - 10 * emp + 3 * sen(f, 25), 9 * ac + 2 * sen(f, 50), 1), (180, 500, (110, 110), -34 * ac, -44 * ac - 6 * emp, 13 * ac, 1), (190, 335, (90, 80), -26 * ac, -30 * ac, 6 * ac, 1), (440, 160, (190, 170), -10 * ac, -8 * emp, 0, 1), (220, 720, (110, 80), -30 * emp * (np.floor(av) % 2 == 0), -14 * emp * (np.floor(av) % 2 == 0), 0, 1), (380, 720, (110, 80), -30 * emp * (np.floor(av) % 2 == 1), -14 * emp * (np.floor(av) % 2 == 1), 0, 1)], copia=""); o = pon(o, cam, 2121 - X - 60 - 26 * paso1, 368 - Y - 60 - 9 * emp, 1.4 * sen(f, 50), 380, 780, a)
    o = alumbra(o, [dict(x=2300., y=-500., color=(.10, .46, 1.), fuerza=.60 + .05 * sen(f, 17), radio=2000, borde=1.6, frente=.04)], ((.62, .38, .52), .30), r=14); guarda("prensa", f, o, .66)
def mano(f):
    M = 80; im = orla(pieza("mano", "noticias"), M, M, M, M); ap = 1 - suave(paso(f, 24, 38)); tb = ap * (1 + 1.6 * paso(f, 8, 26)); c = [(330, 660, (90, 70), 2.4 * sen(f, 5) * tb, 2 * sen(f, 6) * tb, 0, 1 + .015 * tb * sen(f, 5)), (390, 720, (90, 60), 2 * sen(f, 5, .3) * tb + 8 * (1 - ap), 1.5 * sen(f, 7) * tb + 6 * (1 - ap), 3 * (1 - ap), 1), (230, 700, (110, 110), 0, 3 * sen(f, 6, .5) * tb, 1.4 * sen(f, 8) * tb, 1), (450, 280, (220, 260), 5 * sen(f, 9) * tb * .5, 3 * sen(f, 11) * tb * .5, 1.1 * sen(f, 9, .2) * tb + 5 * (1 - ap), 1)]
    fl = .75 + .25 * sen(f, 11) + .15 * sen(f, 4.3); guarda("mano", f, alumbra(campo(im, [(x + M, y + M, r, dx, dy, g, s) for x, y, r, dx, dy, g, s in c]), [dict(x=1700., y=300., color=(.08, .42, 1.), fuerza=.75 * fl, radio=900, borde=1.5, frente=.05)], ((.70, .40, .50), .26), r=20), .7)
if __name__ == "__main__":
    q = sys.argv[1:]; que = {"pareja": (pareja, range(825, 975)), "zombi": (zombi, range(825, 975)), "banderines": (banderines, range(825, 975)), "cafe": (cafe, range(100)), "prensa": (prensa, range(100)), "mano": (mano, range(100))}
    for n in [q[0]] if q else que: fn, F = que[n]; F = [int(v) for v in q[1:]] or list(F); os.makedirs(f"{T}/{n}", exist_ok=True); reparte(fn, F); print(n, len(F))
