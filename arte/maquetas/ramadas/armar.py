#!/usr/bin/env python3
"""Pinta un lugar entero y lo deja en el juego. `python3 armar.py ramadas|lugares|fonda|metro|combinacion carpeta [--pega]`: los PNG quedan en la carpeta; con `--pega` reusa los que ya están.
ramadas → assets/ramadas-cielo.webp, assets/ramadas-01.webp y la tabla de game/ramadas.js. lugares → assets/ramadas-02.webp (lo reconocible del parque y los carteles) y su tabla en game/ramadas.js. fonda → assets/fonda-01.webp, assets/fonda-gente.webp y las de game/fonda.js.
combinacion → assets/combina-01.webp, assets/combina-02.webp y la tabla ZONAS de game/andenes.js.
metro → assets/andenes-l1.webp, assets/andenes-l2.webp y assets/publico-01.webp, con las tablas de game/andenes.js y game/publico.js."""
import json, re, subprocess
from concurrent.futures import ThreadPoolExecutor
from taller import *
AQUI = os.path.dirname(os.path.abspath(__file__)); LUGAR, D = [a for a in sys.argv[1:] if a != '--pega']; os.makedirs(D, exist_ok=True)
REPITE = ('bosque', 'suelo', 'pasto', 'guirnalda', 'muro')           # lo que se repite conserva su ancho exacto y lleva margen


def pinta_todo(L):
    if '--pega' in sys.argv: return
    with ThreadPoolExecutor(4) as t: list(t.map(lambda q: subprocess.run([sys.executable, os.path.join(AQUI, q[0]), q[1], D], check=True, capture_output=True), L))


def marcos(archivo):
    """De cada función: esquina izquierda, alto del borde de arriba sobre su apoyo y px por unidad. Se leen de su propio `Marco(…)`."""
    o = {}
    for trozo in re.split(r'\n(?=def )', open(os.path.join(AQUI, archivo), encoding='utf-8').read()):
        q = re.match(r'def (\w+)', trozo); k = re.search(r'Marco\((-?\d+), (-?\d+), (-?\d+), (-?\d+)(?:, ([\d.]+))?\)', trozo)
        if q and k: o[q[1]] = (int(k[1]), int(k[4]), float(k[5] or ESC))
    return o


def hoja(nombres, marco, archivo, calidad):
    """Acomoda las piezas en estantes, de alta a baja. Devuelve {pieza: [x, y, ancho, alto, borde izquierdo, altura, px por unidad]}."""
    ims = []
    for n in nombres:
        im = Image.open(os.path.join(D, n + '.png')).convert('RGBA'); x0, y1, e = marco(n); bx = im.getchannel('A').getbbox(); b = 0
        if n in REPITE: bx = (0, bx[1], im.width, bx[3])
        c = im.crop(bx)
        if n in REPITE:                                                # el margen trae el dibujo que sigue: ni la compresión ni el escalado dejan una línea en la unión
            b = 10; d = Image.new('RGBA', (c.width + b * 2, c.height))
            for o in (-c.width, 0, c.width): d.paste(c, (b + o, 0))
            c = d
        ims.append((n, c, x0 + bx[0] / e, y1 - bx[1] / e, e, b))
    ims.sort(key=lambda q: -q[1].height); x = y = alto = 0; T = {}; P = []; libre = []
    for n, im, x0, y1, e, m in ims:
        hueco = next((h for h in libre if h[2] >= im.width and h[3] >= im.height), None)      # primero se llenan los restos de los estantes anteriores
        if hueco: X, Y = hueco[:2]; libre.remove(hueco); libre += [(X + im.width + 2, Y, hueco[2] - im.width - 2, im.height), (X, Y + im.height + 2, hueco[2], hueco[3] - im.height - 2)]
        else:
            if x + im.width > 2040: libre.append((x, y, 2040 - x, alto)); x = 0; y += alto + 2; alto = 0
            X, Y = x, y; x += im.width + 2; alto = max(alto, im.height)
            if im.height + 24 < alto: libre.append((X, Y + im.height + 2, im.width, alto - im.height - 2))
        P.append((im, X, Y)); T[n] = [X + m, Y, im.width - m * 2 + (m > 0), im.height, round(x0, 1), round(y1, 1), round(e, 4)]
    H = Image.new('RGBA', (max(px + im.width for im, px, _ in P), y + alto))
    for im, px, py in P: H.paste(im, (px, py))
    f = f'{RAIZ}/assets/{archivo}.webp'; H.save(f, quality=calidad, method=6, alpha_quality=90); print(archivo, H.size, os.path.getsize(f) // 1024, 'KB', round(H.width * H.height * 4 / 2 ** 20, 1), 'MB abierta'); return T


def anota(js, marca, tabla, nombre):
    f = f'{RAIZ}/game/{js}.js'; s = open(f, encoding='utf-8').read(); t = f'  /*{marca}*/const {nombre}=' + json.dumps(tabla, separators=(',', ':')) + ';/*fin*/'
    assert s.count(f'/*{marca}*/') == 1, f'falta la marca {marca} en {js}.js'; open(f, 'w', encoding='utf-8').write(re.sub(rf'  /\*{marca}\*/.*?/\*fin\*/', lambda _: t, s, flags=re.S))


SUELTOS = dict(bosque=(0, 190, 1.3), suelo=(0, 0, 1.3), pasto=(0, 16, 1.6), humo=(-48, 48, 1.), foco=(-16, 16, 2.), charco=(-160, 40, 1.), charcofrio=(-160, 40, 1.), muro=(0, 394, 1.3))
if LUGAR == 'ramadas':
    from piezas import PIEZAS
    from fondo import CAPAS
    pinta_todo([('piezas.py', n) for n in PIEZAS] + [('fondo.py', n) for n in CAPAS]); M = marcos('piezas.py')
    de = lambda n: 'ramada' if n.startswith('ramada') else 'suelto' if n.startswith('vol') else 'eucalipto' if n.startswith('arbol') else {'rueda': 'rueda18'}.get(n, n)
    T = hoja([*PIEZAS, *(c for c in CAPAS if c != 'cielo')], lambda n: SUELTOS.get(n) or M[de(n)], 'ramadas-01', 84); anota('ramadas', 'piezas', T, 'PIEZAS')
    Image.open(os.path.join(D, 'cielo.png')).save(RAIZ + '/assets/ramadas-cielo.webp', quality=82, method=6)
elif LUGAR == 'lugares':
    from lugares import PIEZAS
    pinta_todo([('lugares.py', n) for n in PIEZAS]); M = marcos('lugares.py')
    T = hoja(list(PIEZAS), lambda n: M[{'n': 'nombre', 'z': 'pizarra', 'p': 'aviso'}[n[0]] if n[1] == '-' else n], 'ramadas-02', 84); anota('ramadas', 'lugares', T, 'LUGARES')
elif LUGAR == 'metro':
    sys.path.insert(0, os.path.join(AQUI, '../metro'))
    from publico import CUADROS, NOMBRES, K, DENS
    from andenes import L1, L2
    pinta_todo([('../metro/publico.py', n) for n in NOMBRES] + [('../metro/andenes.py', n) for n in (*L1, *L2)])
    T = hoja([f'{n}.{p}{i}' for n in NOMBRES for p, i in CUADROS], lambda n: (-66 * K, 196 * K, DENS), 'publico-01', 86); anota('publico', 'gente', T, 'CUADROS'); F_ = {}
    for archivo, L in (('andenes-l1', L1), ('andenes-l2', L2)):          # una franja por estación, con ocho columnas de vuelta para que la unión no se note
        ims = [Image.open(os.path.join(D, f'an-{n}.png')) for n in L]; w, h = ims[0].size; H_ = Image.new('RGBA', (w + 8, (h + 4) * len(ims)))
        for i, (n, im) in enumerate(zip(L, ims)):
            y = i * (h + 4) + 2; F_[n] = y
            for x in (0, w): H_.paste(im, (x, y))
            for q in (-1, -2): H_.paste(H_.crop((0, y, w + 8, y + 1)), (0, y + q)); H_.paste(H_.crop((0, y + h - 1, w + 8, y + h)), (0, y + h - 1 - q))
        f = f'{RAIZ}/assets/{archivo}.webp'; H_.save(f, quality=80, method=6, alpha_quality=90); print(archivo, H_.size, os.path.getsize(f) // 1024, 'KB', round(H_.width * H_.height * 4 / 2 ** 20, 1), 'MB abierta')
    anota('andenes', 'andenes', F_, 'FILAS')
elif LUGAR == 'combinacion':                                             # cuatro láminas que se tocan, de a dos por hoja: ninguna pasa de 1254 px de ancho
    pinta_todo([('../metro/combinacion.py', n) for n in ('l1', 'escalera', 'mezanina', 'l2')]); T = {}
    for archivo, L in (('combina-01', (('l1', 0, 0), ('l2', 2112, -216))), ('combina-02', (('escalera', 960, -216), ('mezanina', 1536, -216)))):
        ims = [Image.open(os.path.join(D, f'co-{n}.png')) for n, *_ in L]; H_ = Image.new('RGBA', (ims[0].width, sum(i.height + 4 for i in ims))); y = 2
        for (n, wx, wy), im in zip(L, ims):
            H_.paste(im, (0, y)); H_.paste(im.crop((0, 0, im.width, 1)), (0, y - 1)); H_.paste(im.crop((0, im.height - 1, im.width, im.height)), (0, y + im.height)); T[n] = [int(archivo[-1]) - 1, y, im.width, im.height, wx, wy, im.width / 1.25, im.height / 1.25]; y += im.height + 4
        f = f'{RAIZ}/assets/{archivo}.webp'; H_.save(f, quality=82, method=6, alpha_quality=90); print(archivo, H_.size, os.path.getsize(f) // 1024, 'KB', round(H_.width * H_.height * 4 / 2 ** 20, 1), 'MB abierta')
    anota('andenes', 'zonas', T, 'ZONAS')
else:
    from salon import PIEZAS
    from gente import CUADROS, DENS
    OTRAS = [('piezas.py', 'guirnalda'), ('fondo.py', 'foco'), ('fondo.py', 'charco')]
    pinta_todo([('gente.py', n) for n in CUADROS] + [('salon.py', n) for n in PIEZAS] + OTRAS); M = {**marcos('piezas.py'), **marcos('salon.py')}
    T = hoja([*PIEZAS, *(n for _, n in OTRAS)], lambda n: SUELTOS.get(n) or M[re.sub(r'\d$', '', n)], 'fonda-01', 84); anota('fonda', 'piezas', T, 'PIEZAS')
    from gente import K
    T = hoja([f'{n}.{i}' for n in CUADROS for i in range(len(CUADROS[n]))], lambda n: (-72 * K, 196 * K, DENS), 'fonda-gente', 86); anota('fonda', 'gente', T, 'GENTE')
