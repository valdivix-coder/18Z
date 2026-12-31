#!/usr/bin/env python3
"""El que tomó agua, de 625 a 824, en un solo plano: el susto, el ahogo, el contagio que le sube por la piel y la cabeza que gira hasta que se le encienden los ojos. No hay reemplazos: las tres láminas
del ilustrador comparten 60 puntos y una se convierte en la otra mientras la cabeza se mueve."""
import sys, os, json, numpy as np, cv2
from rig import *
Q = 2.2; X0, Y0, AN, AL = 300, -60, 860, 640; W, H = int(AN * Q), int(AL * Q)
P = {      # punto: susto (A), giro (C), zombi (D). Medidos sobre cada lámina llevada a 1000 de ancho
 "h1": ((800, 8), (670, 5), (660, 5)), "h2": ((600, 80), (478, 58), (482, 58)), "h3": ((528, 188), (392, 185), (402, 185)), "h4": ((545, 290), (405, 290), (420, 290)), "h5": ((585, 335), (455, 385), (445, 390)), "h6": ((925, 45), (800, 50), (800, 50)), "h7": ((992, 148), (872, 165), (880, 165)), "h8": ((960, 262), (845, 270), (855, 265)),
 "o1": ((630, 226), (478, 250), (466, 248)), "o2": ((650, 316), (495, 338), (480, 333)), "f1": ((800, 100), (650, 105), (640, 100)), "f2": ((700, 235), (520, 235), (505, 235)),
 "cL1": ((770, 163), (572, 165), (562, 150)), "cL2": ((820, 143), (610, 150), (605, 136)), "cL3": ((868, 175), (668, 178), (665, 152)), "eL1": ((783, 196), (572, 198), (570, 188)), "eLa": ((812, 176), (608, 190), (602, 166)), "eLb": ((818, 211), (612, 212), (602, 197)), "eL2": ((852, 204), (650, 208), (634, 188)),
 "cR1": ((905, 190), (705, 188), (702, 180)), "cR2": ((942, 196), (792, 200), (786, 194)), "eR1": ((902, 218), (710, 212), (710, 212)), "eRa": ((918, 210), (745, 212), (736, 198)), "eRb": ((920, 246), (748, 240), (736, 230)), "eR2": ((934, 236), (776, 240), (766, 220)),
 "n1": ((886, 200), (685, 195), (680, 178)), "n2": ((888, 250), (664, 238), (662, 222)), "n3": ((916, 262), (706, 250), (697, 238)), "m1": ((818, 332), (598, 328), (582, 318)), "m2": ((872, 290), (660, 280), (650, 258)), "m3": ((901, 330), (706, 338), (695, 335)), "m4": ((855, 372), (655, 364), (650, 352)), "m5": ((860, 322), (658, 300), (650, 290)), "m6": ((858, 350), (652, 338), (648, 326)),
 "b1": ((850, 440), (640, 436), (650, 416)), "b2": ((896, 416), (716, 425), (716, 415)), "b3": ((690, 372), (505, 378), (498, 378)), "b4": ((760, 415), (560, 418), (560, 405)), "k1": ((745, 280), (560, 275), (545, 265)), "k2": ((944, 292), (790, 320), (790, 300)),
 "u1": ((578, 340), (456, 392), (446, 396)), "u2": ((790, 465), (708, 455), (708, 455)), "u3": ((645, 592), (602, 628), (598, 630)), "u4": ((680, 470), (560, 505), (560, 505)), "t1": ((640, 648), (612, 668), (605, 685)), "t2": ((565, 1000), (610, 1085), (608, 1095)), "q1": ((795, 622), (780, 630), (778, 640)),
 "s1": ((300, 370), (250, 445), (232, 478)), "s2": ((130, 560), (95, 625), (90, 650)), "s3": ((45, 690), (35, 755), (30, 790)), "s4": ((18, 830), (10, 875), (5, 935)), "s5": ((130, 965), (110, 1062), (125, 1085)), "r1": ((886, 572), (935, 612), (940, 632)), "r2": ((896, 705), (956, 720), (960, 725)), "r3": ((830, 880), (966, 838), (972, 850)), "r4": ((775, 995), (985, 1000), (990, 1010)), "g1": ((505, 555), (445, 580), (440, 590)), "g2": ((545, 520), (490, 505), (480, 520)), "g3": ((420, 680), (350, 690), (345, 715)), "p1": ((400, 990), (380, 1060), (380, 1070)), "p2": ((700, 830), (760, 850), (760, 860))}
N = list(P); I = {n: i for i, n in enumerate(N)}; CARA = [n for n in N if n[0] in "hofcenmbk"]
def laminas():
    TB = json.load(open(T + "/tabla.json")); M = json.load(open(T + "/pistas.json")); O = pre(lee(T + "/oficinista.png"))
    def pieza(n): t = TB[n]; return O[t[2]:t[2] + t[4], t[1]:t[1] + t[3]], t
    def arma(torso, brazo):      # el torso con su antebrazo puesto encima, como en el juego
        a, t = pieza(torso); a = a.copy(); 
        if brazo:
            b, u = pieza(brazo); k = t[3] / t[7]; x, y = round((u[5] - t[5]) * k), round((u[6] - t[6]) * k); kb = (u[7] * k) / u[3]; b = cv2.resize(b, None, fx=kb, fy=kb, interpolation=cv2.INTER_AREA); h = min(b.shape[0], a.shape[0] - y); w = min(b.shape[1], a.shape[1] - x); a[y:y + h, x:x + w] = sobre(a[y:y + h, x:x + w], b[:h, :w])
        return a, t
    o = []
    for j, (tr, br, pi, f) in enumerate((("o2-torso", "o2-brazo", "o2", 700), ("giro1", None, "giro1", 738), ("o3-torso", "o3-brazo", "o3", 760))):
        im, t = arma(tr, br); s, r, x, y = pista(M[pi], f); a = np.radians(r); S = np.array([[P[n][j][0] * im.shape[1] / 1000, P[n][j][1] * im.shape[1] / 1000] for n in N]); u = S * (t[7] / t[3]) + [t[5], t[6]]; E = np.c_[x + s * (u[:, 0] * np.cos(a) - u[:, 1] * np.sin(a)), y + s * (u[:, 0] * np.sin(a) + u[:, 1] * np.cos(a))]
        if j == 1: g = cv2.GaussianBlur(im, (0, 0), 1.1); im = np.clip(im * 1.7 - g * .7, 0, 255); im[..., :3] = np.minimum(im[..., :3], im[..., 3:])
        # la baba se dibuja aparte, para que cuelgue de verdad: aquí se borra de la lámina
        k = im.shape[1] / 1000; x0, x1, y0, y1 = [round(v * k) for v in ((845, 910, 366, 482), (640, 712, 358, 480), (632, 706, 342, 470))[j]]; z = im[y0:y1, x0:x1]; m = ((z[..., 1] > 130) & (z[..., 1] > z[..., 2] * 1.35) & (z[..., 1] > z[..., 0] * 1.5)).astype(np.uint8); m = cv2.dilate(m, np.ones((7, 7), np.uint8)); u8 = z.clip(0, 255).astype(np.uint8); im = im.copy(); im[y0:y1, x0:x1, :3] = cv2.inpaint(u8[..., :3].copy(), m, 5, cv2.INPAINT_TELEA); im[y0:y1, x0:x1, 3] = np.where(m > 0, cv2.GaussianBlur(cv2.inpaint(u8[..., 3].copy(), m, 5, cv2.INPAINT_TELEA).astype(np.float32), (0, 0), 1), z[..., 3]); im[..., :3] = np.minimum(im[..., :3], im[..., 3:])
        o.append((im, S, E))
    return o
def verde(im, k=1.):      # la piel, y solo la piel, al color del zombi
    q = im.copy(); b, g, r = q[..., 0], q[..., 1], q[..., 2]; m = np.maximum(r, 1); s = (m - b) / m; piel = (r > g) & (g > b * .98) & (s > .56) & (g > r * .40) & (g < r * .96) & (r > 40); a = cv2.GaussianBlur(piel.astype(np.float32), (0, 0), .8)[..., None] * k; l = .34 * r + .58 * g + .08 * b
    v = np.dstack([l * .33, l * .90, l * .95, q[..., 3]]); return q * (1 - a) + v * a
L = None
def prepara():
    global L
    L = laminas(); A, C, D = L; L.append(verde(A[0])); L.append(verde(C[0], .75))
resorte = lambda t, w=.42, z=.16: 0. if t <= 0 else 1 - np.exp(-z * t) * np.cos(w * t)
bulto = lambda f, a, b, c: suave(paso(f, a, b)) * (1 - suave(paso(f, b, c)))
def gira(p, c, g): a = np.radians(g); q = p - c; return np.c_[q[:, 0] * np.cos(a) - q[:, 1] * np.sin(a), q[:, 0] * np.sin(a) + q[:, 1] * np.cos(a)] + c
def cabeza(f):      # giro, corrimiento y cuánto aprieta los ojos
    e = 1 - resorte(f - 625, .40, .17); arc = [bulto(f, a, a + 7, a + 22) for a in (648, 673, 698)]; k = arc[0] * .55 + arc[1] * .8 + arc[2] * 1.; tr = paso(f, 655, 720) * (1 - paso(f, 742, 752))
    r = -9 * e + 3.6 * k - 6 * bulto(f, 716, 728, 744) + 1.1 * tr * np.sin(f * 1.9) + 1.0 * np.sin(f * .11) + (3. * np.sin((f - 750) * .072) + 1.3 * np.sin((f - 750) * .19)) * suave(paso(f, 752, 775)) + 5 * suave(paso(f, 796, 824))
    dx = 26 * e + 6 * k + 1.3 * tr * np.sin(f * 2.3 + 1) - 10 * bulto(f, 716, 728, 744) + 10 * suave(paso(f, 798, 824)); dy = 34 * e + 8 * k - 5 * bulto(f, 720, 731, 748) + 1. * tr * np.sin(f * 2.9) + 3 * np.sin((f - 750) * .09) * paso(f, 752, 775) + 12 * suave(paso(f, 800, 824))
    cierra = max(arc[0] * .8, arc[1], suave(paso(f, 694, 703))) * (1 - paso(f, 727, 733)); return r, dx, dy, cierra, k, tr
def puntos(f):
    A, C, D = (L[i][2] for i in range(3)); p = paso(f, 714, 749); p = p * p * (3 - 2 * p); u = lim(p * 2); v = lim(p * 2 - 1); B = (A + (C - A) * u) if p < .5 else (C + (D - C) * v); B = B.copy(); cu = B[I["u3"]] * .5 + B[I["u1"]] * .5
    r, dx, dy, ci, k, tr = cabeza(f); r2, dx2, dy2, *_ = cabeza(f - 3)      # el pelo llega tres cuadros después
    for n in CARA:
        a, b, c = (r2, dx2, dy2) if n[0] == "h" else (r, dx, dy); i = I[n]; B[i] = gira(B[i:i + 1], cu, a)[0] + [b, c]
    for n in ("u1", "u2", "u4"): i = I[n]; B[i] = gira(B[i:i + 1], cu, r * .35)[0] + [dx * .3, dy * .3]
    # los ojos se aprietan y las cejas bajan; el párpado de abajo sube a su encuentro
    for l in "LR":
        a, b = B[I[f"e{l}a"]].copy(), B[I[f"e{l}b"]].copy(); m = a * .35 + b * .65; B[I[f"e{l}a"]] = a + (m - a) * .60 * ci; B[I[f"e{l}b"]] = b + (m - b) * .60 * ci
        for n in (f"c{l}1", f"c{l}2", f"c{l}3"):
            if n in I: B[I[n]] = B[I[n]] + [0, 4 * ci]
    abre = 1 + .10 * np.sin(f * .16) - .22 * ci + .30 * bulto(f, 722, 734, 756) + (.16 + .13 * np.sin((f - 750) * .13)) * paso(f, 752, 770); alto = B[I["m4"]] - B[I["m2"]]; ej = alto * (abre - 1)
    for n, q in (("m4", 1), ("m6", .85), ("b1", .9), ("b2", .7), ("b4", .4), ("m1", .35), ("m3", .35)): B[I[n]] += ej * q
    # hombros y pecho: respira corto, se contrae en cada arcada y al final respira lento y ronco
    res = (3.4 * np.sin(f * .33) * (1 - paso(f, 700, 730)) + 5.5 * np.sin((f - 750) * .085) * paso(f, 745, 775)); e = 1 - resorte(f - 628, .34, .14)
    for n, q in (("s1", 1), ("s2", .8), ("s3", .45), ("r1", 1), ("r2", .6), ("q1", .7), ("u3", .5), ("t1", .6), ("g1", .8), ("g2", .9), ("g3", .5)): B[I[n]] += [(-1 if n[0] == "s" else 1) * (abs(res) * .25 - 5 * k) * q + 16 * e * q, -res * q - 7 * k * q + 24 * e * q + 8 * suave(paso(f, 726, 748)) * q]
    for n in ("g1", "g2"): B[I[n]] += [5 * np.sin(f * .9) * tr * .6 + 6 * k, 4 * np.sin(f * 1.3) * tr * .6 + 6 * k]      # el puño tironea el cuello de la camisa
    return B
def cuadro(f):
    if L is None: prepara()
    im = {}; E = (puntos(f) - [X0, Y0]) * Q; oj = [[-300, -300], [W + 300, -300], [-300, H + 500], [W + 300, H + 500]]
    def saca(j, lam):      # fuera de la figura el dibujo sigue la misma traslación, para que las orillas no se tuerzan
        S = L[j][1]; c = np.linalg.lstsq(np.c_[E, np.ones(len(E))], S, rcond=None)[0]; ex = np.c_[np.array(oj, float), np.ones(4)] @ c; return dobla(lam, np.r_[E, oj], np.r_[S, ex], W, H)
    w1 = float(f >= 723); w2 = suave(paso(f, 740, 743)); o = None
    if w1 < 1:
        a = saca(0, L[0][0]); u = paso(f, 652, 722)
        if u > 0:      # el frente del contagio sube desde el cuello: primero la garganta, después la mandíbula, la mejilla y la frente
            g = saca(0, L[3]); y, x = np.mgrid[0:H, 0:W].astype(np.float32); c = (puntos(f)[[I["u4"]]][0] - [X0, Y0]) * Q; dx, dy = (x - c[0]) / Q, (y - c[1]) / Q; an = np.arctan2(dy, dx); d = np.hypot(dx * 1.05, dy * np.where(dy > 0, 1.5, .82)); on = 13 * np.sin(an * 7 + 1) + 8 * np.sin(an * 17 + f * .06) + 6 * np.sin(d * .11 + an * 5); R = 330 * u ** 1.25; m = np.clip((R + on - d) / 7, 0, 1); orla = np.clip(1 - np.abs(R + on - d - 4) / 9, 0, 1) * (g[..., 2] > 60) * (np.abs(a[..., 2] - g[..., 2]) + np.abs(a[..., 0] - g[..., 0]) > 14)
            a = a * (1 - m[..., None]) + g * m[..., None]; q = (orla * .55)[..., None]; a[..., :3] = a[..., :3] * (1 - q) + np.array([17, 200, 120], np.float32) * q * a[..., 3:] / 255
        o = a
    if w1 > 0 and w2 < 1: c = saca(1, L[4]); o = c if o is None or w1 >= 1 else o * (1 - w1) + c * w1
    if w2 > 0: d = saca(2, L[2][0]); o = d if w2 >= 1 else o * (1 - w2) + d * w2
    if 717 < f < 731:      # la cabeza gira de golpe: el cuadro guarda el recorrido, como en una cámara
        z = max(1, int(round(2 + 12 * np.sin(np.pi * paso(f, 717, 731))))); K = np.zeros((z, z), np.float32); K[np.arange(z), np.clip(np.round(np.arange(z) * .42 + z * .29).astype(int), 0, z - 1)] = 1; K = K.T; o = cv2.filter2D(o, -1, K / K.sum())
    # la luz: el sol bajo por la izquierda, y el verde del chorro que le pega en la cara cuando el agua ya viene mala
    ch = (np.array([1010, 330]) - [X0, Y0]) * Q; pul = .85 + .10 * np.sin(f * .17) + .04 * np.sin(f * .31)
    o = alumbra(o, [dict(x=-900, y=60, color=(.10, .42, 1.), fuerza=.55, radio=4000, borde=1.5, frente=.05), dict(x=float(ch[0]), y=float(ch[1]), color=(.07, .95, .42), fuerza=.95 * pul, radio=330 * Q, borde=1.35, frente=.10)], ((.62, .42, .52), .34), r=20)
    cv2.imwrite(f"{SAL}/{f:04d}.png", des(o), [cv2.IMWRITE_PNG_COMPRESSION, 1]); B = puntos(f); return f, [[round(float(v), 1) for v in B[I[f"e{l}{s}"]]] for l in "LR" for s in "ab"] + [[round(float(v), 1) for v in B[I[n]]] for n in ("m4", "m3", "b2", "u4")]
SAL = T + "/acto"
if __name__ == "__main__":
    os.makedirs(SAL, exist_ok=True); F = [int(v) for v in sys.argv[1:]] or list(range(625, 825))
    with ProcessPoolExecutor(2) as p: R = dict(p.map(cuadro, F, chunksize=3))
    f = SAL + "/ojos.json"; J = json.load(open(f)) if os.path.exists(f) else {}; J.update({str(k): v for k, v in R.items()}); open(f + "~", "w").write(json.dumps(J)); os.replace(f + "~", f)
