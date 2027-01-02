"""Lamina de cuadros para revisar: python3 ver.py soajane [desde hasta paso] [x0 y0 x1 y1 escala] salida"""
import sys, importlib
from motor import *


def lamina(m, ts, caja=(0, 0, N, N), esc=.34, cols=6):
    fs = []
    for t in ts:
        f = m.cuadro(t)
        c = f[..., :3] + (1 - f[..., 3:]) * np.array((.43, .31, .27), np.float32)
        x0, y0, x1, y1 = caja
        c = cv2.resize(c[y0:y1, x0:x1], None, fx=esc, fy=esc, interpolation=cv2.INTER_AREA)
        c = (c * 255).astype(np.uint8).copy()
        cv2.putText(c, str(round(t)), (4, 16), 0, .5, (0, 255, 255), 1, cv2.LINE_AA)
        fs.append(c)
    while len(fs) % cols: fs.append(np.zeros_like(fs[0]))
    return np.vstack([np.hstack(fs[i:i + cols]) for i in range(0, len(fs), cols)])


if __name__ == '__main__':
    m = importlib.import_module(sys.argv[1])
    a, b, p = map(float, sys.argv[2:5])
    caja = tuple(map(int, sys.argv[5:9])) if len(sys.argv) > 9 else (100, 0, 800, 900)
    esc = float(sys.argv[9]) if len(sys.argv) > 9 else .42
    cols = int(sys.argv[10]) if len(sys.argv) > 10 else 6
    cv2.imwrite('/home/claude/w/v.png', lamina(m, np.arange(a, b + 1, p), caja, esc, cols))
