#!/usr/bin/env python3
"""Del encargo nº 5 al juego: reduce, recorta y escribe los recortes de lo que entrega el ilustrador (B143).

    python3 arte/maquetas/encargo5/integra.py        # todo; tarda menos de un minuto
    python3 arte/maquetas/encargo5/integra.py 1b     # solo lo del 27 de diciembre: las 13:05, Falsate en la tele y la franja de fuego (B145)

Lee `arte/entregas/`, escribe `assets/` y las tablas entre marcas de `game/estatua.js` y `game/laminas.js`. No dibuja nada: si el ilustrador corrige una
hoja, se cambia el PNG y se corre de nuevo. Los nombres llevan número porque los teléfonos guardan el arte por nombre: si cambia el dibujo, sube el número.
Cada recorte es [x, y, ancho, alto, x0, y0]: dónde está en la hoja y dónde cae respecto del ancla, en unidades del juego."""
import json, os, re, sys
import numpy as np
from PIL import Image
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); E = os.path.join(RAIZ, "arte/entregas/"); A = os.path.join(RAIZ, "assets/")
abre = lambda r: Image.open(E + r).convert("RGBA")
def guarda(im, nombre, q=88, **k):
    im.save(A + nombre + ".webp", quality=q, method=6, alpha_quality=92, **k); print(f"{nombre}: {im.size[0]} x {im.size[1]}, {os.path.getsize(A + nombre + '.webp') // 1024} KB")
def escribe(archivo, marca, tabla):
    p = os.path.join(RAIZ, archivo); s = open(p, encoding="utf-8").read()
    s, n = re.subn(rf"/\*{marca}\*/.*?/\*fin\*/", lambda m: f"/*{marca}*/{tabla}/*fin*/", s, flags=re.S); assert n == 1, (archivo, marca); open(p, "w", encoding="utf-8").write(s)
def reduce_(im, k):      # con el alfa premultiplicado: sin esto los bordes se manchan con el color de lo transparente
    a = np.asarray(im).astype(np.float32); a[..., :3] *= a[..., 3:] / 255; w, h = round(im.width * k), round(im.height * k)
    b = np.stack([np.asarray(Image.fromarray(a[..., i]).resize((w, h), Image.LANCZOS)) for i in range(4)], -1).clip(0, 255); m = b[..., 3:] > .5
    b[..., :3] = np.where(m, b[..., :3] * 255 / np.maximum(b[..., 3:], .5), 0); return Image.fromarray(b.clip(0, 255).round().astype(np.uint8), "RGBA")
def hoja(im, celdas, tam, ancla, pxu, dens, cuales, ancho):
    """Recorta cada celda a lo dibujado y las acomoda en filas. `pxu`: píxeles del original por unidad del juego; `dens`: los que quedan."""
    k = dens / pxu; n, _ = celdas; w, h = tam; piezas = []
    for i in cuales:
        c = im.crop(((i % n) * w, (i // n) * h, (i % n + 1) * w, (i // n + 1) * h)); r = reduce_(c, k); x0, y0, x1, y1 = r.getchannel("A").point(lambda v: 255 if v > 6 else 0).getbbox(); r = r.crop((x0, y0, x1, y1))
        piezas.append((r, round((x0 - ancla[0] * k) / dens, 1), round((y0 - ancla[1] * k) / dens, 1)))
    orden = sorted(range(len(piezas)), key=lambda i: -piezas[i][0].height); x = y = alto = 0; sitio = {}
    for i in orden:
        r = piezas[i][0]
        if x and x + r.width > ancho: x, y, alto = 0, y + alto + 2, 0
        sitio[i] = (x, y); x += r.width + 2; alto = max(alto, r.height)
    H = Image.new("RGBA", (max(sitio[i][0] + piezas[i][0].width for i in sitio), y + alto)); T = []
    for i, (r, dx, dy) in enumerate(piezas): H.paste(r, sitio[i]); T.append([*sitio[i], r.width, r.height, dx, dy])
    return H, T
tabla = lambda t: json.dumps(t, separators=(",", ":"))

def estatua():
    # 1 unidad del juego (antes de TALLA) = 640/144 píxeles del original: es la escala que probó el ilustrador. El cajón y el tarro siguen siendo los provisionales.
    H, T = hoja(abre("alameda/estatua.png"), (5, 2), (640, 1024), (320, 960), 1 / .225, 2.5, range(10), 1300)
    N = ["quieta0", "quieta1", "mira0", "venia0", "venia1", "saluda0", "saluda1", "saluda2", "saluda3", "arregla"]; C = {n: t + [2.5] for n, t in zip(N, T)}
    P = {"cajon": (0, 132, 59, -33, -27.5), "tarro0": (134, 48, 48, -12, -22), "tarro1": (184, 53, 72, -13, -34)}; cosas = Image.open(os.path.join(RAIZ, "arte/maquetas/alameda/estatua-cosas.png")).convert("RGBA")
    B = Image.new("RGBA", (H.width, H.height + 74)); B.paste(H, (0, 0)); x = 0
    for n, (de, w, h, dx, dy) in P.items(): B.paste(cosas.crop((de, 0, de + w, h)), (x, H.height + 2)); C[n] = [x, H.height + 2, w, h, dx, dy, 2]; x += w + 2
    guarda(B, "estatua-02"); escribe("game/estatua.js", "estatua", "const CUADROS=" + tabla(C) + ";")

def tapa():
    H, T = hoja(abre("alameda/entra-alcantarilla.png"), (4, 2), (512, 640), (256, 600), 440 / 162, 2.17, range(4), 1500)      # solo la fila del oficinista: la del obrero es una prueba
    Z, U = hoja(abre("alameda/alcantarilla-piezas.png"), (3, 1), (512, 256), (256, 128), 440 / 162 * 458 / 292, 2.17, range(3), 1500)      # vienen más grandes que en los cuadros: 458 px contra 292
    B = Image.new("RGBA", (max(H.width, Z.width), H.height + Z.height + 2)); B.paste(H, (0, 0)); B.paste(Z, (0, H.height + 2)); guarda(B, "alcantarilla-01")
    return T, [[u[0], u[1] + H.height + 2, *u[2:]] for u in U]

def guitarra():
    H, T = hoja(abre("lamon/poder.png"), (4, 2), (768, 640), (384, 600), 440 / 177, 2.17, range(8), 1700); guarda(H, "guitarrazo-01")
    F, U = hoja(abre("lamon/poder-efecto.png"), (4, 2), (1024, 640), (512, 450), 2.5, 1.75, range(8), 1500); guarda(F, "acorde-01"); return T, U

def pista():
    d = abre("alameda/derrame-muestras.png"); c = abre("alameda/derrame-carteles.png"); D, T = hoja(d, (4, 1), (512, 256), (256, 128), 512 / 135, 2.17, range(3), 1200)
    K, U = hoja(c, (2, 1), (896, 896), (448, 448), 896 / 142, 2.6, range(2), 1200); B = Image.new("RGBA", (max(D.width, K.width), D.height + K.height + 2)); B.paste(D, (0, 0)); B.paste(K, (0, D.height + 2)); guarda(B, "v17-01"); return T, [[u[0], u[1] + D.height + 2, *u[2:]] for u in U]

def noticias():
    V = "vispera/"
    guarda(Image.open(E + "noticias/0812-fondo.png").convert("RGB").resize((1600, 675), Image.LANCZOS), V + "0812-fondo-01", 82); guarda(reduce_(abre("noticias/0812-gente.png"), .5), V + "0812-gente-01", 86)
    r = reduce_(abre("interferencia/rasgado.png"), .4); guarda(r, V + "rasgado-01", 80)
    guarda(Image.open(E + "transmisiones/agricultor.png").convert("RGB"), V + "agricultor-01", 84); guarda(Image.open(E + "diarios/insolito.png").convert("L").convert("RGB"), V + "insolito-01", 72)
    # la nieve no la entregó: grano gris hecho aquí, provisional, hasta `interferencia/ruido`
    g = np.random.default_rng(18); n = np.kron(g.integers(0, 255, (180, 160)), np.ones((1, 2)))[:180, :320] * .55 + g.integers(0, 115, (180, 320)); guarda(Image.fromarray(n.clip(0, 205).astype(np.uint8)).convert("RGB"), V + "nieve-01", 55)

def dupla():
    """El Semanario Paranormal tiene DOS conductores (Simón, 27 dic): Falsate y el de rulos. El panel del ilustrador traía tres; aquí se rearma con los dos
    que quedan, más grandes. Las caras no se tocan: Falsate sale de su retrato aprobado y el otro, recortado de `conductores.png`."""
    from PIL import ImageDraw, ImageFilter
    f = np.asarray(Image.open(E + "falzate/retrato.png").convert("RGB")).astype(np.float32); R, G, B = f[..., 0], f[..., 1], f[..., 2]; k = np.minimum(R, B) - G      # el magenta, con el borde suave y sin tinte
    a = (255 - (k - 40) * 255 / 120).clip(0, 255); lim = np.maximum(k, 0) * (a < 255); q = np.dstack([R - lim, G, B - lim, a]).clip(0, 255).astype(np.uint8)
    f = reduce_(Image.fromarray(q, "RGBA").crop((150, 155, 860, 760)), 1.5)
    c = abre("transmisiones/conductores.png").crop((20, 290, 440, 838)); m = Image.new("L", (840, 1096))
    ImageDraw.Draw(m).polygon([(0, 0), (520, 0), (560, 44), (606, 84), (630, 134), (652, 150), (638, 236), (648, 296), (684, 332), (684, 402), (660, 462), (656, 560), (640, 700), (690, 744), (766, 794), (766, 1096), (0, 1096)], fill=255); c = np.asarray(c).copy()
    c[..., 3] = np.minimum(c[..., 3], np.asarray(m.resize((420, 548), Image.BOX)))
    v = Image.new("L", (840, 1096)); ImageDraw.Draw(v).polygon([(634, 300), (684, 330), (684, 404), (634, 432)], fill=255); v = np.asarray(v.resize((420, 548), Image.BOX)) > 127; c[v & (c[..., :3].max(-1) > 60)] = (112, 40, 118, 255)      # por el lente se ve el fondo del panel, no la camisa de quien ya no está
    c = reduce_(Image.fromarray(c, "RGBA"), 1.25); T = Image.new("RGBA", (880, 868))
    for im, x, y in ((f, -277, 14), (c, 362, 205)):      # cada uno con su filo verde, como en el panel original
        o = Image.new("L", T.size); o.paste(im.getchannel("A"), (x, y)); o = o.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(1)); L = Image.new("RGBA", T.size, "#b8ff30"); L.putalpha(o); T.alpha_composite(L)
        w = Image.new("RGBA", T.size); w.paste(im, (x, y)); T.alpha_composite(w)
    return T

def entrega_1b():
    """arte/entregas/TELEVISION-1B.md y AUDITORIA-B145.md. Las dos hojas animadas son pixeles contados: van sin pérdida y sin cambiarles el tamaño."""
    V = "vispera/"
    guarda(Image.open(E + "noticias/1305-fondo.png").convert("RGB").resize((1600, 675), Image.LANCZOS), V + "1305-fondo-01", 82); guarda(reduce_(abre("noticias/1305-gente.png"), .5), V + "1305-gente-01", 86)
    guarda(reduce_(dupla(), .62), V + "conductores-03", 86)
    for de, a, mide in (("noticias/1305-brasas.png", V + "1305-brasas-01", (1280, 384)), ("fuego/carril-18.png", "carril-01", (1380, 192))):
        im = abre(de); assert im.size == mide, (de, im.size); im.save(A + a + ".webp", lossless=True, quality=100, method=6, exact=True); print(a, im.size, os.path.getsize(A + a + ".webp") // 1024, "KB")

if __name__ == "__main__":
    if sys.argv[1:] == ["1b"]: entrega_1b(); sys.exit()
    estatua(); t, u = tapa(); g, f = guitarra(); d, k = pista(); noticias(); entrega_1b()
    escribe("game/laminas.js", "laminas", "const T={tapa:" + tabla(t) + ",hierro:" + tabla(u) + ",guitarra:" + tabla(g) + ",acorde:" + tabla(f) + ",derrame:" + tabla(d) + ",cartel:" + tabla(k) + "};")
