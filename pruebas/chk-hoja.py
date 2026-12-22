"""
HOJA DE PELEA — que el revisor del canal de arte acepte lo bueno y rechace lo malo.

`herramientas/hoja.py` decide si una hoja entregada sirve. Un revisor que dice
«cumple» a todo es peor que no tenerlo: aqui se rompe a proposito una hoja buena,
de una forma por caso, y cada una tiene que caer por SU motivo.
"""
import json, os, sys, tempfile
import ayuda
from ayuda import ok
sys.path.insert(0, os.path.join(ayuda.RAIZ, "herramientas"))
import numpy as np
from PIL import Image, ImageDraw
import hoja

REF = os.path.join(ayuda.RAIZ, "arte", "referencias")
M = (255, 0, 255)


def prueba(im):
    with tempfile.TemporaryDirectory() as d:
        r = os.path.join(d, "x.png")
        im.save(r)
        return hoja.revisar(r)[0]


def main():
    buena = Image.open(os.path.join(REF, "ejemplo-hoja-pedrito.png")).convert("RGB")
    for n in ("ejemplo-hoja-pedrito", "ejemplo-hoja-lamon", "actual-hoja-eltono",
              "maqueta-elboris", "maqueta-tatan", "guia-poses"):
        f = hoja.revisar(os.path.join(REF, n + ".png"))[0]
        ok(not f, f"{n} cumple: el ejemplo respeta lo que se pide", f)
    ok(not prueba(buena.resize((3072, 2048), Image.LANCZOS)), "el doble exacto tambien sirve")

    def cae(im, motivo, que):
        f = prueba(im)
        ok(any(motivo in x for x in f), que, f)

    cae(buena.resize((1254, 1254)), "tiene que medir", "otra medida no pasa")
    b = Image.new("RGB", buena.size, "white")
    a = np.array(buena); b = np.array(b); m = hoja.figura(a); b[m] = a[m]
    cae(Image.fromarray(b), "fondo", "un fondo blanco no pasa")
    x = buena.copy(); x.paste(M, (1024, 0, 1536, 512))
    cae(x, "rodilla: no hay", "una pose que falta no pasa")
    x = buena.copy(); ImageDraw.Draw(x).text((40, 40), "GUARDIA", fill=(0, 0, 0), font_size=30)
    cae(x, "suelta", "un texto escrito encima no pasa")
    x = buena.copy(); c = buena.crop((512, 0, 1024, 512)); x.paste(M, (512, 0, 1024, 512)); x.paste(c, (512, -22))
    cae(x, "pies", "un pie fuera del piso no pasa")
    x = buena.copy(); c = buena.crop((0, 512, 512, 1024)).resize((420, 420)); x.paste(M, (0, 512, 512, 1024)); x.paste(c, (46, 594))
    cae(x, "alto", "una figura mas chica no pasa")
    x = buena.copy(); c = buena.crop((0, 512, 512, 1024)).transpose(Image.FLIP_LEFT_RIGHT); x.paste(c, (0, 512))
    cae(x, "derecha", "un puño hacia la izquierda no pasa")
    x = buena.copy(); c = buena.crop((512, 512, 1024, 1024)); x.paste(M, (512, 512, 1024, 1024)); x.paste(c.crop((0, 0, 470, 512)), (554, 512))
    cae(x, "borde", "una patada que llega al borde no pasa")

    # la hoja de caminar: seis cuadros, la cabeza quieta y la zancada que abre y cierra
    def celda(i): return buena.crop((512 * (i % 3), 512 * (i // 3), 512 * (i % 3) + 512, 512 * (i // 3) + 512))
    def cara(c):
        m = hoja.figura(np.array(c)); ys = np.where(m.any(1))[0]; y = ys.min(); h = ys.max() + 1 - y
        return int(np.where(m[y:y + int(h * .14)].any(0))[0].max()), int(ys.max())
    def marcha(orden, corre=0):
        im = Image.new("RGB", (1536, 1024), M)
        for i, k in enumerate(orden):
            c = celda(k); x, pie = cara(c); m = hoja.figura(np.array(c))
            ex = np.where(m.any(0))[0]
            dx = 300 - x + (corre if i == 4 else 0)
            im.paste(c.crop((int(ex.min()), 0, int(ex.max()) + 1, 512)), (512 * (i % 3) + int(ex.min()) + dx, 512 * (i // 3) + 487 - pie))
        with tempfile.TemporaryDirectory() as d:
            r = os.path.join(d, "x.png"); im.save(r); return hoja.revisar(r, hoja.MARCHA)[0]
    f = marcha([1, 1, 2, 1, 1, 2]); ok(not f, "una hoja de caminar bien hecha cumple", f)
    f = marcha([1, 1, 2, 1, 1, 2], -60); ok(any("cabeza" in x for x in f), "si la cabeza se corre, no pasa", f)
    f = marcha([2, 1, 2, 2, 1, 2]); ok(any("zancada" in x for x in f), "si la zancada no se abre, no pasa", f)

    t = np.array(hoja.transparente(buena))
    v = t[..., 3] > 200
    mag = np.minimum(t[..., 0], t[..., 2]).astype(int) - t[..., 1]
    ok((mag[v] > 105).mean() < .0005, "al quitar el fondo no queda magenta en el cuerpo", float((mag[v] > 105).mean()))
    ok(t[0, 0, 3] == 0 and t[300, 250, 3] == 255, "el fondo queda transparente y el cuerpo opaco")

    J = json.load(open(os.path.join(ayuda.RAIZ, "arte", "personajes.json"), encoding="utf-8"))
    s = open(ayuda.JUEGO, encoding="utf-8").read()
    for p in J["personajes"]:
        ok(f'id:"{p["id"]}", nom:"{p["nombre"]}"' in s, f"{p['id']}: el encargo y el juego lo llaman igual")
        ok(all(os.path.exists(os.path.join(ayuda.RAIZ, r)) for r in p["referencias"]), f"{p['id']}: sus referencias existen", p["referencias"])
    ayuda.resumen("chk-hoja")


main()
