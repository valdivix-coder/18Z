#!/usr/bin/env python3
"""
HOJA DE PELEA — revisar y convertir las seis poses que entrega el canal de arte.

    python3 herramientas/hoja.py revisar  arte/entregas/elboris/hoja.png
    python3 herramientas/hoja.py retrato  arte/entregas/falzate/retrato.png
    python3 herramientas/hoja.py caminar  arte/entregas/elboris/caminar.png
    python3 herramientas/hoja.py convertir elboris
    python3 herramientas/hoja.py todo

`revisar` mide lo que el juego necesita: tamaño, fondo magenta, seis figuras
enteras y separadas, pies en el piso, altura pareja y golpes hacia la derecha.
Sale con 0 si cumple y con 1 si algo falla. NO juzga parecido ni belleza: eso se
mira en `vista.png`.

`convertir` quita el magenta y deja, junto a la hoja, `arena-<id>.webp` (el atlas
de 1152 x 768 que lee demo.js), `cajas.txt` (la linea lista para `atlas`) y
`vista.png` (las seis poses al tamaño real del juego y ampliadas, al lado de
Pedrito). Si tambien esta `caminar.png`, deja `camina-<id>.webp` y `caminar.gif`,
que la muestra andando. No toca assets/ ni demo.js: la integracion es otro paso.

`todo` revisa y convierte lo que haya en arte/entregas/. Es lo que corre GitHub
cada vez que se sube un dibujo.
"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
POSES = ["guardia", "paso", "rodilla", "puño", "patada", "poder"]
MARCHA = ["contacto 1", "apoyo 1", "cruce 1", "contacto 2", "apoyo 2", "cruce 2"]
ANCHO, ALTO = 1536, 1024
MARGEN = 10                 # px libres a cada borde de la celda
CUERPO = (430, 492)         # alto de cada figura; Pedrito, La Mon y El Toño van de 446 a 477
PISO = 10                   # diferencia maxima entre los pies de una misma fila
PAREJO = 30                 # diferencia maxima de alto entre las seis


def figura(rgb):
    """True donde hay dibujo. El fondo es magenta: rojo y azul altos, verde bajo."""
    a = rgb.astype(int)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    return ~((np.minimum(r, b) - g > 105) & (np.abs(r - b) < 80))


def carga(ruta):
    im = Image.open(ruta)
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        f = Image.new("RGB", im.size, (255, 0, 255))
        f.paste(im, (0, 0), im)
        im = f
    return im.convert("RGB")


def piezas(m):
    """Islas de dibujo de una mascara: [(area, x0, y0, x1, y1)] de mayor a menor."""
    lab, k = ndimage.label(m, np.ones((3, 3)))
    if not k:
        return []
    area = ndimage.sum(m, lab, range(1, k + 1))
    c = ndimage.find_objects(lab)
    return sorted(((int(n), s[1].start, s[0].start, s[1].stop, s[0].stop)
                   for n, s in zip(area, c)), reverse=True)


def fondo(a):
    """Cuanto del borde de la imagen es de verdad magenta parejo."""
    b = np.concatenate([a[:4].reshape(-1, 3), a[-4:].reshape(-1, 3),
                        a[:, :4].reshape(-1, 3), a[:, -4:].reshape(-1, 3)]).astype(int)
    return float((np.abs(b - [255, 0, 255]).max(1) <= 30).mean())


def revisar(ruta, poses=POSES):
    """Devuelve (fallas, cajas). Las cajas van en coordenadas de 1536 x 1024."""
    im = carga(ruta)
    malas, cajas = [], []
    if im.size not in ((ANCHO, ALTO), (ANCHO * 2, ALTO * 2)):
        return [f"mide {im.width} x {im.height}; tiene que medir {ANCHO} x {ALTO}"
                f" (o el doble exacto, {ANCHO * 2} x {ALTO * 2})"], []
    if im.width != ANCHO:
        im = im.resize((ANCHO, ALTO), Image.LANCZOS)
    a = np.array(im)
    f = fondo(a)
    if f < .985:
        malas.append(f"el fondo no es magenta parejo #FF00FF: solo el {f:.0%} del borde lo es")
        if f < .5:
            return malas, []
    m = figura(a)
    lado = 512
    for i, pose in enumerate(poses):
        ox, oy = lado * (i % 3), lado * (i // 3)
        p = piezas(m[oy:oy + lado, ox:ox + lado])
        if not p or p[0][0] < 15000:
            malas.append(f"{pose}: no hay una figura entera en su celda")
            continue
        n, x0, y0, x1, y1 = p[0]
        cajas.append((i, ox + x0, oy + y0, x1 - x0, y1 - y0))
        if min(x0, y0, lado - x1, lado - y1) < MARGEN:
            malas.append(f"{pose}: toca el borde de su celda o queda cortada"
                         f" (deja {MARGEN} px libres por lado)")
        otras = [q for q in p[1:] if q[0] >= 60]
        if otras:
            malas.append(f"{pose}: hay {len(otras)} cosa(s) suelta(s) aparte del cuerpo"
                         f" (texto, sombra, efecto o un pedazo separado),"
                         f" la mayor cerca de x={ox + otras[0][1]}, y={oy + otras[0][2]}")
        if not CUERPO[0] <= y1 - y0 <= CUERPO[1]:
            malas.append(f"{pose}: mide {y1 - y0} px de alto; va entre {CUERPO[0]} y {CUERPO[1]}")
        if i >= 3 and poses is POSES:          # el golpe sale hacia la derecha del tronco
            c = m[oy + y0:oy + y1, ox + x0:ox + x1]
            col = np.where(c[int(c.shape[0] * .35):int(c.shape[0] * .5)].sum(0) > 0)[0]
            pie = np.where(c[int(c.shape[0] * .93):].any(0))[0]
            eje = (pie.min() + pie.max()) / 2
            arriba = np.where(c[:int(c.shape[0] * .5)].any(0))[0]
            if len(col) and arriba.max() - eje < (eje - arriba.min()) * 1.15:
                malas.append(f"{pose}: el golpe no sale hacia la derecha")
    if len(cajas) == 6:
        altos = [c[4] for c in cajas]
        if max(altos) - min(altos) > PAREJO:
            malas.append(f"las figuras no tienen la misma altura: de {min(altos)} a {max(altos)} px")
        for fila in (0, 1):
            pies = [c[2] + c[4] for c in cajas[fila * 3:fila * 3 + 3]]
            if max(pies) - min(pies) > PISO:
                malas.append(f"fila {fila + 1}: los pies no pisan la misma linea"
                             f" (y = {', '.join(map(str, pies))})")
        if poses is MARCHA:
            caras = []
            for i, x, y, w, h in cajas:
                col = np.where(m[y:y + int(h * .14), x:x + w].any(0))[0]
                caras.append(x + int(col.max()) - 512 * (i % 3))
            if max(caras) - min(caras) > 40:
                malas.append("la cabeza cambia de lugar de una celda a otra"
                             f" ({max(caras) - min(caras)} px): caminando se veria temblar")
            anchos = [c[3] for c in cajas]
            for a_, b_, n in ((0, 2, "1"), (3, 5, "2")):
                if anchos[a_] < anchos[b_] * 1.2:
                    malas.append(f"contacto {n}: la zancada no esta mas abierta que el cruce")
    return malas, cajas


def revisar_retrato(ruta):
    im = carga(ruta)
    a = np.array(im)
    malas = []
    if im.size != (1024, 1536):
        malas.append(f"mide {im.width} x {im.height}; tiene que medir 1024 x 1536")
    if fondo(a) < .985:
        malas.append("el fondo no es magenta parejo #FF00FF")
        return malas
    p = piezas(figura(a))
    if not p:
        return malas + ["no hay figura"]
    n, x0, y0, x1, y1 = p[0]
    if not 1100 <= y1 - y0 <= 1290:
        malas.append(f"la figura mide {y1 - y0} px de alto; va entre 1100 y 1290")
    if min(x0, y0, im.width - x1, im.height - y1) < 20:
        malas.append("la figura toca el borde o queda cortada")
    if [q for q in p[1:] if q[0] >= 120]:
        malas.append("hay cosas sueltas aparte del cuerpo")
    return malas


def transparente(im):
    """Quita el magenta y su reflejo en el contorno. Devuelve RGBA."""
    a = np.array(im).astype(float)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    m = figura(a)
    cerca = ndimage.binary_dilation(~m, iterations=2) & m
    tinte = np.clip(np.minimum(r, b) - g, 0, None)          # cuanto magenta quedo mezclado
    alfa = np.where(m, 255., 0.)
    alfa = np.where(cerca, 255. * (1 - np.clip((tinte - 12) / 150., 0, 1)), alfa)
    for canal in (0, 2):
        a[..., canal] = np.where(cerca, a[..., canal] - tinte, a[..., canal])
    return Image.fromarray(np.dstack([np.clip(a, 0, 255), alfa]).astype("uint8"), "RGBA")


def atlas(ruta):
    """De la hoja magenta al atlas transparente de 1152 x 768 y sus seis cajas."""
    im = carga(ruta)
    # se quita el fondo a tamaño completo y despues se achica: al reves, el magenta se mezcla
    pre = np.array(transparente(im)).astype(float)
    pre[..., :3] *= pre[..., 3:] / 255.
    chico = np.array(Image.fromarray(np.clip(pre, 0, 255).astype("uint8"), "RGBA")
                     .resize((1152, 768), Image.LANCZOS)).astype(float)
    k = np.maximum(chico[..., 3:], 1) / 255.
    chico[..., :3] = np.clip(chico[..., :3] / k, 0, 255)
    at = Image.fromarray(chico.astype("uint8"), "RGBA")
    al = np.array(at)[..., 3] > 40
    cajas = []
    for i in range(6):
        ox, oy = 384 * (i % 3), 384 * (i // 3)
        n, x0, y0, x1, y1 = piezas(al[oy:oy + 384, ox:ox + 384])[0]
        cajas.append([ox + x0, oy + y0, x1 - x0, y1 - y0])
    return at, cajas


def convertir(cid):
    d = os.path.join(RAIZ, "arte", "entregas", cid)
    hoja, pasos = os.path.join(d, "hoja.png"), os.path.join(d, "caminar.png")
    if not (os.path.exists(hoja) or os.path.exists(pasos)):
        return [f"no hay hoja.png ni caminar.png en arte/entregas/{cid}/"]
    malas = [f"hoja.png · {f}" for f in (revisar(hoja)[0] if os.path.exists(hoja) else [])]
    malas += [f"caminar.png · {f}" for f in (revisar(pasos, MARCHA)[0] if os.path.exists(pasos) else [])]
    if malas:
        return malas
    lineas = []
    if os.path.exists(hoja):
        at, cajas = atlas(hoja)
        at.save(os.path.join(d, f"arena-{cid}.webp"), "WEBP", quality=90, method=6)
        vista(at, cajas).save(os.path.join(d, "vista.png"))
        lineas.append(("atlas", cajas))
    if os.path.exists(pasos):
        at, cajas = atlas(pasos)
        at.save(os.path.join(d, f"camina-{cid}.webp"), "WEBP", quality=90, method=6)
        andando(at).save(os.path.join(d, "caminar.gif"), save_all=True, duration=83, loop=0,
                         append_images=[andando(at, i) for i in range(1, 6)])
        lineas.append(("marcha", cajas))
    with open(os.path.join(d, "cajas.txt"), "w", encoding="utf-8") as f:
        for n, cajas in lineas:
            f.write(f"{n} · {cid}:[" + ",".join("[" + ",".join(map(str, c)) + "]" for c in cajas) + "]\n")
    return []


def andando(at, i=0):
    V = Image.new("RGB", (384, 384), (24, 19, 45))
    ox, oy = 384 * (i % 3), 384 * (i // 3)
    t = at.crop((ox, oy, ox + 384, oy + 384))
    V.paste(t, (0, 0), t)
    return V


def todo():
    base, mal, n = os.path.join(RAIZ, "arte", "entregas"), 0, 0
    for cid in sorted(os.listdir(base)):
        d = os.path.join(base, cid)
        if not os.path.isdir(d):
            continue
        for archivo, mide in (("retrato.png", revisar_retrato), ("hoja.png", lambda r: revisar(r)[0]),
                              ("caminar.png", lambda r: revisar(r, MARCHA)[0])):
            r = os.path.join(d, archivo)
            if os.path.exists(r):
                f = mide(r)
                n += 1
                mal += bool(f)
                print(f"{'NO CUMPLE' if f else 'CUMPLE   '}  {cid}/{archivo}")
                for x in f:
                    print("      ·", x)
        if any(os.path.exists(os.path.join(d, a)) for a in ("hoja.png", "caminar.png")):
            convertir(cid)
    print(f"{n} dibujo(s) entregado(s), {mal} por corregir")
    return 1 if mal else 0


def vista(at, cajas):
    """Lo que hay que MIRAR: tamaño real sobre la noche y sobre el dia, y ampliado."""
    ped = Image.open(os.path.join(RAIZ, "assets", "combate-pedrito.webp")).convert("RGBA")
    pc = [51, 11, 278, 350]
    V = Image.new("RGB", (1500, 1010), (24, 19, 45))
    d = ImageDraw.Draw(V)
    d.rectangle((0, 200, 1500, 400), fill=(196, 178, 150))

    def pon(im, c, x, pie, alto):
        e = alto / c[3]
        t = im.crop((c[0], c[1], c[0] + c[2], c[1] + c[3])).resize(
            (max(1, round(c[2] * e)), alto), Image.LANCZOS)
        V.paste(t, (round(x - t.width / 2), pie - alto), t)
    for pie in (190, 390):
        pon(ped, pc, 110, pie, 177)
        for i, c in enumerate(cajas):
            pon(at, c, 300 + i * 205, pie, 177)
    for i, c in enumerate(cajas):
        pon(at, c, 260 + (i % 3) * 490, 700 + (i // 3) * 300, 290)
    return V


def main():
    if sys.argv[1:] == ["todo"]:
        return todo()
    if len(sys.argv) < 3 or sys.argv[1] not in ("revisar", "retrato", "caminar", "convertir"):
        print(__doc__)
        return 2
    que, x = sys.argv[1:3]
    malas = {"revisar": lambda: revisar(x)[0], "retrato": lambda: revisar_retrato(x),
             "caminar": lambda: revisar(x, MARCHA)[0], "convertir": lambda: convertir(x)}[que]()
    for f in malas:
        print("  FALLA ", f)
    print("NO CUMPLE" if malas else "CUMPLE",
          "" if malas or que != "convertir" else f"· mira lo que quedo en arte/entregas/{x}/")
    return 1 if malas else 0


if __name__ == "__main__":
    sys.exit(main())
