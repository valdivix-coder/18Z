#!/usr/bin/env python3
"""Las láminas de la intro de 36,25 s.  `piezas.py` escribe las del juego en assets/intro y la tabla en game/intro.js;  `piezas.py maestra <carpeta>` escribe las mismas, al
tamaño en que las entregó el ilustrador, para exportar el video. Todo se mide en unidades del lienzo de 1280 x 540: {pieza: [lámina, x, y, ancho y alto en la lámina, x, y, ancho y alto en el plano]}."""
import os, sys, json
from PIL import Image, ImageDraw
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from marioneta import piezas as oficinista, recorta
RAIZ = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + "/../../.."); E = RAIZ + "/arte/entregas/"; A = RAIZ + "/assets/"; Z = E + "intro-agua/"
abre = lambda f: Image.open(E + f).convert("RGBA")
reduce_ = lambda im, k: im if abs(k - 1) < .001 else im.convert("RGBa").resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.LANCZOS).convert("RGBA")
caja = lambda im: im.getchannel("A").point(lambda v: 255 if v > 6 else 0).getbbox()

def atlas(l, ancho):
    l = sorted(l, key=lambda q: -q[1].height); W = ancho; x = y = h = 0; T = {}; pos = []
    for n, im, u in l:
        if x + im.width + 4 > W: x, y, h = 0, y + h + 4, 0
        pos.append((im, x, y)); T[n] = [x, y, im.width, im.height, *[round(v, 2) for v in u]]; x += im.width + 4; h = max(h, im.height)
    o = Image.new("RGBA", (W, y + h));
    for im, x, y in pos: o.alpha_composite(im, (x, y))
    return o, T

def arma(maestra):
    D = 2.5 if maestra else 1.5; T = {}; L = {}      # píxeles por unidad
    def lleno(n, im): L[n] = im.convert("RGB") if maestra else im.convert("RGB").resize((1920, 810), Image.LANCZOS)
    def suelta(l, n, im, d, x=0, y=0, tope=None):      # `im` a `d` píxeles por unidad, con su esquina en (x, y)
        b = caja(im); c = im.crop(b); t = min(d, tope or D); l.append((n, reduce_(c, t / d), (x + b[0] / d, y + b[1] / d, c.width / d, c.height / d)))
    def junta(n, l, W): L[n], t = atlas(l, W); T.update({k: [n, *v] for k, v in t.items()})
    # 1 · Santiago
    c = abre("intro/1-fondo.png"); c.alpha_composite(abre("intro-agua/ciudad-rio.png")); lleno("ciudad", c); l = []
    suelta(l, "tejados", abre("intro/1-medio.png"), 2.5, tope=2.5 if maestra else 1.7); f = abre("intro/1-frente.png"); suelta(l, "asta", recorta(f, [(0, 0), (133, 0), (133, 1350), (0, 1350)]), 2.5)
    b = abre("patrio/banderas.png").crop((1024, 0, 2048, 768)); suelta(l, "bandera", b.crop((0, 0, 1024, 649)), 2.5 / .88, 69.7 * .4, 92.6 * .4)
    v = abre("intro-agua/continuidad/volantin.png"); suelta(l, "volantin", v, 4); suelta(l, "mojado", abre("intro-agua/continuidad/rio-flota.png").crop((800, 0, 1600, 640)), 1600 / 340)
    suelta(l, "estrella", Image.open(os.path.dirname(os.path.abspath(__file__)) + "/estrella.png").convert("RGBA"), 1.5); suelta(l, "tarro", abre("intro-agua/continuidad/rio-flota.png").crop((0, 0, 800, 640)), 800 / 170)
    fr = abre("intro-agua/rio-frente.png"); suelta(l, "tubo", fr.crop((1700, 0, 2780, 1080)), 2.5, 680, 0)
    for n, x in (("piedras-i", 0), ("piedras-d", 2780)): suelta(l, n, fr.crop((x, 1080, x + 420, 1350)) if x else fr.crop((0, 900, 440, 1350)), 2.5, x / 2.5, 432 if x else 360)
    junta("santiago", l, 3400 if maestra else 2200)
    # 2 · El Mapocho: el lecho con el puente y su gente, y las cuatro celdas del agua
    c = abre("intro-agua/rio-fondo.png"); c.alpha_composite(abre("intro-agua/rio-gente.png")); lleno("rio", c); g = abre("intro-agua/rio-agua.png"); q = [g.crop((i % 2 * 1600, i // 2 * 675, i % 2 * 1600 + 1600, i // 2 * 675 + 675)) for i in range(4)]
    y = min(k.getchannel('A').point(lambda v: 255 if v > 90 else 0).getbbox()[1] for k in q) - 6; l = []
    for i, k in enumerate(q): k = k.crop((0, y, 1600, 675)); l.append((f"agua{i}", reduce_(k, 1 if maestra else .8), (0, y / 1.25, 1280, (675 - y) / 1.25)))
    junta("agua", l, 3208 if maestra else 2568)
    # 3 · La llave y el oficinista
    lleno("llave", abre("intro-agua/llave-fondo.png")); l = []
    for n, (im, x, y, d) in oficinista(Z).items(): suelta(l, n, im, d, x, y, tope=2.5 if maestra else 1.5)
    gi = Image.open(Z + "pulso/giro.webp").convert("RGBA")
    for i in (0, 1): suelta(l, f"giro{i}", gi.crop((i * 965, 0, i * 965 + 965, 815)), 1)
    junta("oficinista", l, 4000 if maestra else 2400)
    # 4 · La foto
    lleno("foto", abre("intro/2-fondo.png")); l = []; m = abre("intro-agua/selfie-medio.png")
    suelta(l, "pareja", recorta(m, [(2700, 0), (2700, 1350), (2316, 1350), (2306, 1320), (2281, 1270), (2256, 1210), (2231, 1160), (2221, 1130), (2196, 1060), (2171, 1008), (2134, 982), (2086, 972), (2082, 940), (2064, 900), (2064, 0)], False), 2.5, tope=2.5 if maestra else 2)
    k = abre("intro/2-frente.png"); suelta(l, "quiosco", k.crop((0, 0, 640, 1350)), 2.5); suelta(l, "guirnalda", k.crop((640, 0, 3200, 1350)), 2.5, 256, 0); junta("pareja", l, 2600 if maestra else 2100)
    # 5 · Todos juntos, y la última gota
    c = abre("intro/4-fondo.png"); c.alpha_composite(abre("intro-agua/junta-charcos.png")); lleno("junta", c); l = []; suelta(l, "muro", abre("intro/4-medio.png"), 2.5); g = abre("intro-agua/gota.png")
    for i, (n, x, y, t) in enumerate((("cae", 400, 574, .5), ("toca", 400, 554, .6), ("corona", 400, 580, 1.1), ("charco", 400, 575, .9))): suelta(l, n, g.crop((i * 800, 0, i * 800 + 800, 800)), 1, -x, -y, tope=1 if maestra else min(1, t))
    junta("gota", l, 3300 if maestra else 1924)
    return L, T

if __name__ == "__main__":
    M = sys.argv[1:2] == ["maestra"]; L, T = arma(M)
    if M:
        S = sys.argv[2]; os.makedirs(S, exist_ok=True)
        for n, im in L.items(): im.save(f"{S}/{n}.png", compress_level=1)
        json.dump(T, open(S + "/tabla.json", "w"))
    else:
        for n, im in L.items(): im.save(A + f"intro/{n}-03.webp", quality=76 if im.mode == "RGB" else 84, method=6); print(n, im.size, os.path.getsize(A + f"intro/{n}-03.webp") // 1024, "KB")
        Image.open(Z + "pulso/franjas.webp").convert("RGB").save(A + "intro/rostros-03.webp", quality=88, method=6); print("rostros", os.path.getsize(A + "intro/rostros-03.webp") // 1024, "KB")
        import re; f = RAIZ + "/game/intro.js"; s = open(f).read(); t = json.dumps(T, separators=(",", ":")); s, n = re.subn(r"/\*piezas\*/.*?/\*fin\*/", lambda _: "/*piezas*/const P=" + t + ";/*fin*/", s, count=1, flags=re.S); n and open(f, "w").write(s); print("tabla", "escrita" if n else "FALTA LA MARCA")
