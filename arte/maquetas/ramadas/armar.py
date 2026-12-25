#!/usr/bin/env python3
"""Pinta todo el parque y lo deja en el juego: `assets/ramadas-cielo.webp`, `assets/ramadas-01.webp` y la tabla PIEZAS de `game/ramadas.js`.
`python3 armar.py carpeta` pinta los PNG ahí y arma la hoja; con `--pega` reusa los que ya están."""
import json, re, subprocess
from concurrent.futures import ThreadPoolExecutor
from taller import *
from piezas import PIEZAS
from fondo import CAPAS
AQUI = os.path.dirname(os.path.abspath(__file__)); D = [a for a in sys.argv[1:] if a != '--pega'][0]; os.makedirs(D, exist_ok=True)
if '--pega' not in sys.argv:
    L = [('piezas.py', n) for n in PIEZAS] + [('fondo.py', n) for n in CAPAS]
    with ThreadPoolExecutor(4) as t: list(t.map(lambda q: subprocess.run([sys.executable, os.path.join(AQUI, q[0]), q[1], D], check=True, capture_output=True), L))
# marco de cada pieza: esquina izquierda y altura del borde de arriba sobre su apoyo, en unidades, y px por unidad
fijos = dict(bosque=(0, 190, 1.3), suelo=(0, 0, 1.3), pasto=(0, 16, 1.6), humo=(-48, 48, 1.), foco=(-16, 16, 2.), charco=(-160, 40, 1.), charcofrio=(-160, 40, 1.))
marcos = {}; src = open(os.path.join(AQUI, 'piezas.py'), encoding='utf-8').read()
for trozo in re.split(r'\n(?=def )', src):
    q = re.match(r'def (\w+)', trozo); k = re.search(r'Marco\((-?\d+), (-?\d+), (-?\d+), (-?\d+)(?:, ([\d.]+))?\)', trozo)
    if q and k: marcos[q[1]] = (int(k[1]), int(k[4]), float(k[5] or ESC))
de = {**{n: 'ramada' for n in PIEZAS if n.startswith('ramada')}, 'rueda': 'rueda18', 'arbol0': 'eucalipto', 'arbol1': 'eucalipto', **{f'vol{i}': 'suelto' for i in range(4)}}
ims = []
for n in [*PIEZAS, *(c for c in CAPAS if c != 'cielo')]:
    im = Image.open(os.path.join(D, n + '.png')).convert('RGBA'); x0, y1, e = fijos.get(n) or marcos[de.get(n, n)]; bx = im.getchannel('A').getbbox()
    if n in ('bosque', 'suelo', 'pasto', 'guirnalda'): bx = (0, bx[1], im.width, bx[3])          # lo que se repite conserva su ancho exacto
    c = im.crop(bx); borde = 0
    if n in ('bosque', 'suelo', 'pasto', 'guirnalda'):                 # margen con el dibujo que sigue: ni la compresión ni el escalado dejan una línea en la unión
        borde = 10; d = Image.new('RGBA', (c.width + borde * 2, c.height))
        for o in (-c.width, 0, c.width): d.paste(c, (borde + o, 0))
        c = d
    ims.append((n, c, x0 + bx[0] / e, y1 - bx[1] / e, e, borde))
ims.sort(key=lambda q: -q[1].height); A = 2040; x = y = alto = 0; T = {}; P = []
for n, im, x0, y1, e, m in ims:
    if x + im.width > A: x = 0; y += alto + 2; alto = 0                # al estante siguiente
    P.append((im, x, y)); T[n] = [x + m, y, im.width - m * 2 + (m > 0), im.height, round(x0, 1), round(y1, 1), e]; x += im.width + 2; alto = max(alto, im.height)
H = Image.new('RGBA', (max(px + im.width for im, px, _ in P), y + alto))
for im, px, py in P: H.paste(im, (px, py))
H.save(RAIZ + '/assets/ramadas-01.webp', quality=84, method=6, alpha_quality=90); Image.open(os.path.join(D, 'cielo.png')).save(RAIZ + '/assets/ramadas-cielo.webp', quality=82, method=6)
f = RAIZ + '/game/ramadas.js'; s = open(f, encoding='utf-8').read(); t = '  /*piezas*/const PIEZAS=' + json.dumps(T, separators=(',', ':')) + ';/*fin*/'
assert s.count('/*piezas*/') == 1, 'falta la marca en ramadas.js'
open(f, 'w', encoding='utf-8').write(re.sub(r'  /\*piezas\*/.*?/\*fin\*/', lambda _: t, s, flags=re.S))
print(H.size, *(os.path.getsize(RAIZ + '/assets/' + a) // 1024 for a in ('ramadas-01.webp', 'ramadas-cielo.webp')), 'KB', H.width * H.height * 4 // 2 ** 20, 'MB abierta')
