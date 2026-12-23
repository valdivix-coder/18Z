#!/usr/bin/env python3
"""Los zombis nuevos: de la hoja dibujada al juego, en un comando.

    python3 herramientas/zombi.py lista                 # quiénes faltan, dónde salen y con qué reglas
    python3 herramientas/zombi.py revisar huaso         # mide arte/entregas/zombis/huaso.png (o la ruta que le des)
    python3 herramientas/zombi.py integrar huaso        # la revisa, la deja en assets/ y la anota en game/zombis.js
    python3 herramientas/zombi.py todo                  # revisa todas las entregadas (lo corre GitHub)

La hoja: 1536 x 1024 (o el doble), fondo #FF00FF, seis celdas de 512, mirando a la IZQUIERDA:
contacto 1 · cruce 1 · contacto 2 / cruce 2 · aviso · ataque. La guía es arte/referencias/zombis/guia.png.
Después de integrar: sellar.py, mirar.py zombis y las pruebas.
"""
import json, os, re, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hoja

RAIZ = hoja.RAIZ
JS = os.path.join(RAIZ, "game", "zombis.js")
ENTREGAS = os.path.join(RAIZ, "arte", "entregas", "zombis")
POSES = ["contacto 1", "cruce 1", "contacto 2", "cruce 2", "aviso", "ataque"]
ANDA, ALTO, BAJO = 370, 492, {"aviso": 320, "ataque": 290}      # avisar y atacar pueden agacharse


def fichas():
    s = open(JS, encoding="utf-8").read()
    return {m[1]: dict(nom=m[2], sitios=m[3], papel=m[4], solo="solo:true" in m[0]) for m in re.finditer(
        r"^    (\w+): *\{nom:'([^']+)', *sitios:(\[[^\]]*\]|TREN), *papel:(\[[^\]]*\]).*$", s, re.M)}


def datos():
    m = re.search(r"/\*DATOS\*/(.*?)/\*FIN\*/", open(JS, encoding="utf-8").read(), re.S)
    return dict(re.findall(r"(\w+):(\{hoja:.*?\]\]\})", m[1]))


def revisar(ruta):
    im = hoja.carga(ruta)
    if im.size not in ((1536, 1024), (3072, 2048)):
        return [f"mide {im.width} x {im.height}; tiene que medir 1536 x 1024 o el doble"]
    if im.width != 1536:
        im = im.resize((1536, 1024), Image.LANCZOS)
    a = np.array(im); f = hoja.fondo(a)
    if f < .985:
        return [f"el fondo no es magenta parejo #FF00FF: solo el {f:.0%} del borde lo es"]
    m, malas, C = hoja.figura(a), [], []
    for i, pose in enumerate(POSES):
        ox, oy = 512 * (i % 3), 512 * (i // 3)
        p = hoja.piezas(m[oy:oy + 512, ox:ox + 512])
        if not p or p[0][0] < 15000:
            malas.append(f"{pose}: no hay una figura entera en su celda"); continue
        _, x0, y0, x1, y1 = p[0]; h = y1 - y0
        C.append((i, x0, y0, x1, y1))
        if min(x0, y0, 512 - x1, 512 - y1) < 8:
            malas.append(f"{pose}: toca el borde de su celda o queda cortada (deja 8 px por lado)")
        if [q for q in p[1:] if q[0] >= 60]:
            malas.append(f"{pose}: hay algo suelto aparte del cuerpo (sombra, texto, o un objeto que la mano no toca)")
        if not BAJO.get(pose, ANDA) <= h <= ALTO:
            malas.append(f"{pose}: mide {h} px de alto; va entre {BAJO.get(pose, ANDA)} y {ALTO}")
    if len(C) < 6:
        return malas
    andan = C[:4]; altos = [c[4] - c[2] for c in andan]
    if max(altos) - min(altos) > 30:
        malas.append(f"caminando cambia de altura: de {min(altos)} a {max(altos)} px")
    for fila in (0, 1):
        pies = [c[4] for c in C[fila * 3:fila * 3 + 3]]
        if max(pies) - min(pies) > 10:
            malas.append(f"fila {fila + 1}: los pies no pisan la misma línea (y = {', '.join(map(str, pies))})")
    caras = []
    for i, x0, y0, x1, y1 in andan:
        t = m[512 * (i // 3) + y0:512 * (i // 3) + y0 + int((y1 - y0) * .14), 512 * (i % 3) + x0:512 * (i % 3) + x1]
        caras.append(x0 + int(np.where(t.any(0))[0].min()))
    if max(caras) - min(caras) > 40:
        malas.append(f"la cabeza cambia de lugar al caminar ({max(caras) - min(caras)} px): se vería temblar")
    for u, v, n in ((0, 1, 1), (2, 3, 2)):
        A, B = C[u], C[v]
        if A[3] - A[1] < (B[3] - B[1]) * 1.05:
            malas.append(f"contacto {n}: la zancada no está más abierta que el cruce")
    i, x0, y0, x1, y1 = C[5]; q = m[512:1024, 1024:1536]
    pie = np.where(q[int(y1 - (y1 - y0) * .07):y1].any(0))[0]; eje = (pie.min() + pie.max()) / 2
    alto = np.where(q[y0:y0 + int((y1 - y0) * .5)].any(0))[0]
    if eje - alto.min() < (alto.max() - eje) * 1.15:
        malas.append("ataque: no sale hacia la IZQUIERDA. Los zombis miran a la izquierda en las seis poses")
    return malas


def integrar(cid, ruta=None):
    if cid not in fichas() and cid != "escolarDer":
        return [f"«{cid}» no está en LISTA de game/zombis.js. Están: {', '.join(fichas())}"]
    ruta = ruta or os.path.join(ENTREGAS, cid + ".png")
    if not os.path.exists(ruta):
        return [f"falta {os.path.relpath(ruta, RAIZ)}"]
    malas = revisar(ruta)
    if malas:
        return malas
    at, cajas = hoja.atlas(ruta)
    n = 1                                              # nombre NUEVO en cada entrega: la caché guarda siete días el viejo
    while os.path.exists(os.path.join(RAIZ, "assets", f"zombi-{cid}-{n:02d}.webp")):
        n += 1
    at.save(os.path.join(RAIZ, "assets", f"zombi-{cid}-{n:02d}.webp"), "WEBP", quality=90, method=6)
    eje = round(sum(x + w / 2 - 384 * (i % 3) for i, (x, y, w, h) in enumerate(cajas[:4])) / 4, 1)
    D = datos(); D[cid] = "{hoja:'zombi-%s-%02d',eje:%s,r:%s}" % (cid, n, eje, json.dumps(cajas, separators=(",", ":")))
    s = open(JS, encoding="utf-8").read()
    if cid == "escolarDer":
        # El segundo ángulo se exporta aparte para no sortear otro rival.
        s = open(JS, encoding="utf-8").read()
        s, cambios = re.subn(r"/\*GIRO\*/.*?/\*FIN_GIRO\*/", lambda _: "/*GIRO*/" + D[cid] + "/*FIN_GIRO*/", s)
        if cambios != 1:
            raise ValueError("Falta el registro GIRO de escolar")
        open(JS, "w", encoding="utf-8").write(s)
        return []
    cuerpo = "".join(f"\n    {k}:{v}," for k, v in D.items())
    s = re.sub(r"/\*DATOS\*/.*?/\*FIN\*/", lambda _: "/*DATOS*/" + cuerpo + "\n  /*FIN*/", s, flags=re.S)
    open(JS, "w", encoding="utf-8").write(s)
    print(f"assets/zombi-{cid}-{n:02d}.webp · anotado en game/zombis.js. Falta: sellar.py, mirar.py zombis y las pruebas.")
    return []


def main(a):
    if a[:1] == ["lista"]:
        hay = datos()
        for k, v in fichas().items():
            print(f"{'EN EL JUEGO' if k in hay else 'FALTA      '} {k:10} {v['nom']:20} {v['sitios']:12} {v['papel']}{'  · SOLO ahí' if v['solo'] else ''}")
        return 0
    if a[:1] == ["todo"]:
        mal = 0
        for f in sorted(os.listdir(ENTREGAS)) if os.path.isdir(ENTREGAS) else []:
            if f.endswith(".png") and (f[:-4] in fichas() or f == "escolarDer.png"):
                r = revisar(os.path.join(ENTREGAS, f)); mal += bool(r)
                print("CORREGIR  " if r else "CUMPLE    ", "zombis/" + f, *("\n    - " + x for x in r))
        return 1 if mal else 0
    if len(a) == 2 and a[0] in ("revisar", "integrar"):
        r = integrar(a[1]) if a[0] == "integrar" else revisar(a[1] if os.path.exists(a[1]) else os.path.join(ENTREGAS, a[1] + ".png"))
        print("\n".join("- " + x for x in r) if r else "CUMPLE")
        return 1 if r else 0
    print(__doc__); return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
