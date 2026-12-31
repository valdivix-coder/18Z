#!/usr/bin/env python3
"""La hora del día en los fondos: el Mapocho a mediodía, la plaza a las cuatro y el café al caer la tarde. Parte de los fondos originales y escribe las láminas de trabajo; no toca el arte original.
El dibujo es el mismo: cambian el color del cielo, la luz y las sombras."""
import os, sys, numpy as np, cv2
from rig import T, lee, RAIZ
A = RAIZ + "/arte/entregas/"; s_ = lambda v, a, b: np.clip((v - a) / (b - a), 0, 1) ** 2 * (3 - 2 * np.clip((v - a) / (b - a), 0, 1))
def tono(im):      # tono (grados, con los rojos en negativo), saturación y valor
    h = cv2.cvtColor((im / 255).astype(np.float32), cv2.COLOR_BGR2HSV); H = h[..., 0]; return np.where(H > 300, H - 360, H), h[..., 1], h[..., 2]
def cielo(im, alto, tope=27):      # dónde hay cielo naranja o rojo: por su color, y solo sobre la cordillera
    H, S, V = tono(im); m = s_(H, -34, -26) * (1 - s_(H, tope, tope + 5)) * s_(V, .45, .62) * s_(S, .5, .65); y = np.arange(im.shape[0], dtype=np.float32)[:, None] / im.shape[0]; m = m * (1 - s_(y, alto - .012, alto)); m = cv2.morphologyEx(m.astype(np.float32), cv2.MORPH_CLOSE, np.ones((3, 3))); return cv2.GaussianBlur(m, (0, 0), .7), H, S, V, y
def cambia(im, m, H, V, y, alto, arriba, abajo, nube, k=.62):
    u = np.clip(y / alto, 0, 1)[..., None]; base = np.array(arriba, np.float32) * (1 - u) + np.array(abajo, np.float32) * u; n = (1 - s_(H, -4, 14))[..., None] * k; c = base * (1 - n) + np.array(nube, np.float32) * n; c = c * np.clip(.80 + .22 * V[..., None], 0, 1.02); return im * (1 - m[..., None]) + c * m[..., None]
def luz(im, m, matriz, gana=1., sube=0.):      # el resto de la escena, con otra luz. `matriz` va en orden azul, verde, rojo
    o = im @ np.array(matriz, np.float32).T; o = 255 * np.clip(o / 255, 0, 1.6) ** (1 / gana); o = o + sube * (1 - o / 255); return im * m[..., None] + o * (1 - m[..., None])
MEDIODIA = [[.92, .20, .00], [.02, 1.04, .06], [.05, .26, .74]]; TARDE = [[.95, .06, .00], [.00, 1.05, .03], [.02, .08, .95]]
def gente(o, cual):      # las personas, en la misma luz que su fondo (color premultiplicado)
    M = dict(mediodia=[[.94, .14, .00], [.02, 1.03, .05], [.04, .20, .80]], ocaso=[[.60, .06, .08], [.02, .62, .10], [.04, .14, .90]])[cual]; g = dict(mediodia=1.10, ocaso=1.)[cual]; a = np.maximum(o[..., 3:], 1e-3); c = np.clip((o[..., :3] / a) @ np.array(M, np.float32).T * g, 0, 1); return np.dstack([(c * a).astype(np.float32), o[..., 3]])
def rio():
    im = lee(A + "intro-agua/rio-fondo.png")[..., :3].astype(np.float32)
    # el sol bajo se va: a mediodía está sobre nuestras cabezas
    m, H, S, V, y = cielo(im, .175); x = np.arange(im.shape[1], dtype=np.float32)[None] / im.shape[1]; sol = ((H > 38) & (S > .6) & (V > .9) & (np.hypot((x - .350) * 3200, (y - .118) * 1350) < 86) & (y < .148)).astype(np.float32); sol = cv2.GaussianBlur(cv2.dilate(sol, np.ones((7, 7))), (0, 0), 1.2); H = np.where(sol > .1, 24, H); V = np.where(sol > .1, .97, V); m = np.maximum(m, sol); halo = cielo(im, .175, 47)[0] * s_(x, .27, .30) * (1 - s_(x, .43, .46)); m = np.maximum(m, halo)
    # y el cielo que se ve bajo el puente
    w, H2, _, V2, _ = cielo(im, .70); bajo = (y > .47) & (y < .60) & (x > .33) & (x < .60); m = np.where(bajo, w, m)
    o = luz(im, m, MEDIODIA, 1.16, 5); o = cambia(o, np.where(bajo, 0, m), H, V, y, .175, (226, 166, 62), (236, 222, 170), (250, 250, 244)); o = cambia(o, np.where(bajo, m, 0), H2, V2, y, .60, (240, 226, 178), (240, 226, 178), (250, 250, 244)); return o
def plaza():
    im = lee(A + "intro-agua/llave-fondo.png")[..., :3].astype(np.float32); m, H, S, V, y = cielo(im, .30, 25); x = np.arange(im.shape[1], dtype=np.float32)[None] / im.shape[1]; m = m * s_(x + .55 * np.maximum(0, .16 - y), .15, .17); o = luz(im, m, TARDE, 1.08, 2); return cambia(o, m, H, V, y, .27, (214, 158, 74), (120, 206, 250), (190, 226, 252), .55)
OCASO = [[.62, .05, .10], [.02, .60, .12], [.04, .16, .92]]
def cafe():
    im = lee(T + "/n0812.png"); al = im[..., 3:].astype(np.float32); im = im[..., :3].astype(np.float32); H, S, V = tono(im); y = np.arange(im.shape[0], dtype=np.float32)[:, None] / im.shape[0]; Hh = np.where(H < 0, H + 360, H); m = s_(Hh, 186, 192) * (1 - s_(Hh, 206, 214)) * s_(V, .80, .88) * s_(S, .16, .24) * (1 - s_(y, .27, .30)); m = cv2.GaussianBlur(cv2.morphologyEx(m.astype(np.float32), cv2.MORPH_CLOSE, np.ones((5, 5))), (0, 0), .8); o = luz(im, m, OCASO, .92)
    u = np.clip(y / .28, 0, 1)[..., None]; c = np.array((112, 44, 92), np.float32) * (1 - u) ** 1.2 + np.array((40, 126, 250), np.float32) * (1 - (1 - u) ** 1.2); o = o * (1 - m[..., None]) + c * m[..., None]; F = np.array((.10, .42, 1.)); o = o + 34 * F * np.clip(1 - np.abs(y - .34) / .22, 0, 1)[..., None]; return np.dstack([o, al])
if __name__ == "__main__":
    q = sys.argv[1:] or ["rio", "plaza", "cafe"]; g = lambda n, o: cv2.imwrite(f"{T}/{n}.png", np.clip(o, 0, 255).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 1])
    if "rio" in q: g("lecho", rio())
    if "plaza" in q: g("llave", plaza())
    if "cafe" in q: os.path.exists(T + "/cafe-dia.png") or cv2.imwrite(T + "/cafe-dia.png", cv2.imread(T + "/n0812.png", -1)); cv2.imwrite(T + "/n0812.png", cv2.imread(T + "/cafe-dia.png", -1)); g("n0812", cafe())
