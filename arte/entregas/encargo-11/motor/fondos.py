#!/usr/bin/env python3
"""Un solo retoque de fondo: el quiosco del café queda sin sus seis banderines (Simón: pocas banderas y en lugares precisos). Se rellenan con la madera de sus costados. No toca el arte original."""
import numpy as np, cv2
from rig import T, lee
from exporta11 import RAIZ
def cafe():
    im = lee(RAIZ + "/arte/entregas/noticias/0812-fondo.png")[..., :3].astype(np.float32); o = im.copy(); rng = np.random.default_rng(3)
    for a, b, y0, y1, pend in ((176, 312, 78, 254, 0), (380, 502, 172, 310, 0), (562, 668, 194, 316, 0), (728, 834, 200, 336, 0), (926, 1031, 250, 364, 0), (1106, 1212, 222, 344, 0)):
        for y in range(y0, y1):
            s = np.interp(y, [120, 240, 330], [.150, .075, .02]); xs = np.arange(a, b); u = (xs - a) / (b - a); L = lambda x, q: im[np.clip(np.round(q).astype(int), 0, im.shape[0] - 1), x]
            izq, der = L(a - 5, y - s * (xs - a + 5)), L(b + 5, y + s * (b + 5 - xs)); m = np.clip(min((y - y0) / 5, (y1 - y) / 5), 0, 1); w = (np.clip(np.minimum(xs - a, b - xs) / 4, 0, 1) * m)[:, None]; n = izq * (1 - u)[:, None] + der * u[:, None] + rng.normal(0, 3, (b - a, 1)); o[y, a:b] = o[y, a:b] * (1 - w) + n * w
    cv2.imwrite(T + "/n0812.png", np.clip(o, 0, 255).astype(np.uint8))
if __name__ == "__main__": cafe()
