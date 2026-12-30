#!/usr/bin/env python3
"""El paneo de la Alameda a 60 cuadros. Desde la B165 no va directo al juego: lo usa arte/maquetas/intro-pulso/exporta.py para armar el clip con sus tres noticias. `python3 intro60.py` lee intro-30.mp4 (150 cuadros, el original) y escribe alameda-60.mp4, el paneo de la intro: 448 cuadros en 7,47 s.

El original dura 5 s y en el juego se estira a 7,5: a 60 por segundo son TRES cuadros por cada uno del original, parejos. La versión anterior iba a 48, que no
calza con ninguna pantalla de 60 (repite uno de cada cuatro) y además traía cuatro cuadros duplicados. Los intermedios los calcula ffmpeg siguiendo el movimiento,
en cuatro tramos a la vez. Un minuto y medio."""
import os, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.abspath(AQUI + '/../../..'); A = AQUI + '/intro-30.mp4'; W, H, T = 1280, 720, 38
MOV = 'minterpolate=fps=60:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:me=epzs:vsbmc=1:scd=none'
crudo = lambda f, *vf: np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, *(['-vf', *vf] if vf else []), '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-'], capture_output=True, check=True).stdout, np.uint8).reshape(-1, W * H * 3 // 2)
desde = [0, T - 3, 2 * T - 3, 3 * T - 3]
tramo = lambda n: crudo(A, f'trim=start_frame={desde[n]}:end_frame={min(150, (n + 1) * T + 3)},setpts=(N/20)/TB,fps=20,{MOV}') if n < 4 else crudo(A, f'trim=start_frame=138,setpts=(N/20)/TB,fps=20,tpad=stop_mode=clone:stop=6,{MOV}')

if __name__ == '__main__':
    with ThreadPoolExecutor(4) as t: P = list(t.map(tramo, range(5)))
    O = crudo(A); F = np.empty((448, W * H * 3 // 2), np.uint8)
    for k in range(448):
        n = min(3, k // (3 * T)); l = k - 3 * desde[n]; F[k] = P[n][l] if l < len(P[n]) - 1 else P[4][k - 3 * 138]
    luz = F[:, :W * H].astype(np.int16)
    assert all(np.abs(luz[k] - O[k // 3, :W * H].astype(np.int16)).mean() < 1.2 for k in range(0, 448, 3)), 'un cuadro original no cayó en su sitio'
    assert min(np.abs(luz[k] - luz[k - 1]).mean() for k in range(1, 448)) > .5, 'hay cuadros repetidos'
    sal = AQUI + '/alameda-60.mp4'; tmp = tempfile.mkdtemp()
    base = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-s', f'{W}x{H}', '-r', '60', '-i', '-', '-an', '-c:v', 'libx264', '-preset', 'slow', '-tune', 'animation', '-profile:v', 'high', '-level', '3.2', '-b:v', '3050k', '-maxrate', '5200k', '-bufsize', '6000k', '-g', '120', '-bf', '2', '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-color_range', 'tv', '-passlogfile', tmp + '/p']
    subprocess.run(base + ['-pass', '1', '-f', 'null', '/dev/null'], input=F.tobytes(), check=True); subprocess.run(base + ['-pass', '2', '-movflags', '+faststart', sal], input=F.tobytes(), check=True)
    print(sal, os.path.getsize(sal))
