"""Dibuja las hojas de paso de la seleccion: assets/selector/paso-<id>-NN.webp y el saludo final.

    python3 herramientas/saludos/hornear.py            # los que tienen marioneta
    python3 herramientas/saludos/hornear.py abuela     # uno

El cuadro 0 es la guardia intacta. El ultimo es el saludo. Escribe la tabla PASOS en identidad.js.
Despues hay que sellar (herramientas/sellar.py)."""
import importlib, json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from motor import *
from PIL import Image

ELENCO = ['abuela', 'pedrito', 'soajane', 'eltono', 'falzate', 'elboris', 'lamami', 'fiera', 'lamon', 'papito', 'tatan', 'tiaevelyn']
VERSION, SALUDO = '01', '03'
ALTO = 440
COLS = 8
TIEMPOS = [*range(0, 601, 20), 630, 660, 685, 710, 770, 830, 890, 950, 1010]
ASENTADO = 710


def pil(f):
    al = f[..., 3:]
    c = np.dstack([np.clip(f[..., :3] / np.maximum(al, 1e-4), 0, 1)[..., ::-1], al])
    return Image.fromarray((c * 255 + .5).astype(np.uint8), 'RGBA')


def reduce(f, n):
    return limpia(cv2.resize(f, (n, n), interpolation=cv2.INTER_AREA))


def hornea(i):
    m = importlib.import_module(i)
    ch = [reduce(m.G, ALTO)] + [reduce(m.cuadro(t), ALTO) for t in TIEMPOS[1:]]
    a = np.max([c[..., 3] for c in ch], 0) > .02
    xs = np.where(a.any(0))[0]
    x0, x1 = max(0, xs[0] - 1), min(ALTO, xs[-1] + 2)
    w = int(x1 - x0)
    filas = -(-len(ch) // COLS)
    hoja = Image.new('RGBA', (w * COLS, ALTO * filas))
    for k, c in enumerate(ch): hoja.paste(pil(c[:, x0:x1]), (k % COLS * w, k // COLS * ALTO))
    ruta = f'assets/selector/paso-{i}-{VERSION}.webp'
    hoja.save(os.path.join(RAIZ, ruta), quality=82, alpha_quality=90, method=6)
    fin = pil(reduce(m.cuadro(ASENTADO), 752))           # la pose asentada, antes de respirar
    caja = fin.getbbox(); mx = min(caja[0], 752 - caja[2])          # recorte simetrico: el selector centra la imagen
    fin.crop((mx, 0, 752 - mx, 752)).save(os.path.join(RAIZ, f'assets/selector/saludo-{i}-{SALUDO}.webp'), quality=88, method=6)
    print(i, hoja.size, os.path.getsize(os.path.join(RAIZ, ruta)) // 1024, 'KB')
    return [int(x0), w]


if __name__ == '__main__':
    js = os.path.join(RAIZ, 'identidad.js')
    s = open(js, encoding='utf-8').read()
    viejo = json.loads(re.search(r'const PASOS=(\{.*?\});', s).group(1))
    figura = viejo.get('figura', {})
    for i in sys.argv[1:] or ELENCO: figura[i] = hornea(i)
    tabla = json.dumps(dict(alto=ALTO, cols=COLS, t=TIEMPOS, figura=figura), separators=(',', ':'))
    open(js, 'w', encoding='utf-8').write(re.sub(r'const PASOS=\{.*?\};', lambda _: f'const PASOS={tabla};', s))
