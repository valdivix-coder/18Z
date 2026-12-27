#!/usr/bin/env python3
"""El encargo vigente del ilustrador (el nº 6): qué falta y si lo entregado calza. La lista de piezas es arte/encargo-6.json; la explicación, arte/ENCARGO-6.md.

    python3 herramientas/encargo.py                  # qué falta, fase por fase
    python3 herramientas/encargo.py revisar          # mide todo lo entregado
    python3 herramientas/encargo.py revisar tatan    # solo lo que tenga «tatan» en la ruta
    python3 herramientas/encargo.py guias            # vuelve a dibujar las plantillas de arte/referencias/encargo-5/ y encargo-6/

Mide lo que se puede medir: tamaño, fondo, celdas vacías, repetidas o cortadas, y dónde pisan los pies. No sabe si el dibujo es bueno: eso se mira."""
import json, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
Image.MAX_IMAGE_PIXELS = None
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = json.load(open(os.path.join(RAIZ, "arte/encargo-6.json"), encoding="utf-8")); CARPETA = os.path.join(RAIZ, E["carpeta"])


def abre(ruta):
    """Devuelve el color y qué es fondo: lo transparente o lo magenta."""
    a = np.asarray(Image.open(ruta).convert("RGBA")).astype(np.int16)
    return a[..., :3], (a[..., 3] < 24) | ((a[..., 0] > 200) & (a[..., 1] < 70) & (a[..., 2] > 200)), a[..., 3]


def revisa(p, ruta):
    c, vacio, alfa = abre(ruta); alto, ancho = vacio.shape; W, H = p["mide"]; mal = []
    k = ancho / W
    if abs(alto / H - k) > .002 or k < 1: return [f"mide {ancho} × {alto} y tiene que medir {W} × {H} (o más, con la misma proporción)"]
    if p["fondo"] == "lleno" and vacio.mean() > .0005: mal.append(f"tiene que llenar todo: {vacio.mean():.1%} está transparente o magenta")
    if p["fondo"] == "mezcla" and (c.max(2) - c.min(2)).mean() > 10: mal.append("tiene que ser gris: el color lo pone el juego")
    if p["fondo"] == "recorte" and not .02 < vacio.mean() < .995: mal.append(f"el fondo no está recortado, o la pieza está vacía ({vacio.mean():.0%} de fondo)")
    if "hueco" in p:
        x0, y0, x1, y1 = (int(v * k) for v in p["hueco"]); fuera = vacio.copy(); fuera[y0:y1, x0:x1] = False
        if vacio[y0:y1, x0:x1].mean() < .985: mal.append("la pantalla no está calada por completo")
        if fuera.mean() > .02: mal.append("hay transparencia fuera de la pantalla")
    if "celdas" in p:
        n, m = p["celdas"]; w, h = ancho // n, alto // m; aire = int(p.get("aire", 12) * k); antes = []
        for i in range(n * m):
            s = np.s_[(i // n) * h:(i // n + 1) * h, (i % n) * w:(i % n + 1) * w]; v = vacio[s]; q = f"celda {i + 1}"; t = np.where(v[..., None], 0, c[s])
            if p["fondo"] == "recorte":
                if (~v).mean() < .003: mal.append(q + ": está vacía"); continue
                if aire and not (v[:aire].all() and v[-aire:].all() and v[:, :aire].all() and v[:, -aire:].all()): mal.append(q + f": toca el borde (deja {aire} px libres)")
                if "pies" in p:
                    pisa = np.flatnonzero((~v).sum(1) > 6 * k)[-1] / k
                    if abs(pisa - p["pies"]) > 14: mal.append(q + f": pisa en y = {pisa:.0f} y tiene que pisar en {p['pies']}")
            chica = t[::max(1, h // 90), ::max(1, w // 90)]
            for j, o in enumerate(antes):
                if o.shape == chica.shape and abs(o - chica).mean() < .6: mal.append(q + f": repite la {j + 1}")
            antes.append(chica)
    return mal


def lista(filtro=None, medir=False):
    hay = malas = 0
    for f in E["fases"]:
        ps = [p for p in E["piezas"] if p["archivo"] in f.get("piezas", []) or p["f"] == f["n"]]; ps = [p for p in ps if not filtro or filtro in p["archivo"]]
        if not ps: continue
        ya = [p for p in ps if os.path.exists(os.path.join(CARPETA, p["archivo"]))]; print(f"\nFase {f['n']} · {f['titulo']}: {len(ya)} de {len(ps)}")
        for p in ps:
            if p not in ya: print("   falta      ", p["archivo"], f"· {p['mide'][0]} × {p['mide'][1]}" + (f" · {p['celdas'][0]} × {p['celdas'][1]} celdas" if "celdas" in p else "")); continue
            if not medir: print("   entregada  ", p["archivo"]); continue
            mal = revisa(p, os.path.join(CARPETA, p["archivo"])); hay += 1; malas += bool(mal); print("   CORRIGE    " if mal else "   CUMPLE     ", p["archivo"])
            for x in mal[:8]: print("                 ·", x)
    if medir: print(f"\n{hay} medidas, {malas} por corregir. Lo que cumple todavía hay que mirarlo.")
    return malas


# ---------- las plantillas ----------
def letra(n): return ImageFont.truetype(os.path.join(RAIZ, "assets/dmsans-500.ttf"), n)
def lienzo(w, h): im = Image.new("RGB", (w, h), "#e9e4d8"); return im, ImageDraw.Draw(im, "RGBA")
def zona(d, x0, y0, x1, y1, color, texto, k=.5, abajo=False):
    r = [v * k for v in (x0, y0, x1, y1)]; d.rectangle(r, fill=color + "55", outline=color, width=3); d.text((r[0] + 12, r[3] - 40 if abajo else r[1] + 8), texto, fill="#17141a", font=letra(25))
def franja(x, ancho, ancla, corre=0):
    """Dónde cae en el dibujo algo pegado a un borde, en el teléfono más angosto (960) y en el más ancho (1280)."""
    v = [(x if ancla == "izq" else W - x - ancho) + (1280 - W) / 2 for W in (960, 1280)]; return min(v) * 2.5, (max(v) + ancho) * 2.5


def guias():
    sal = os.path.join(RAIZ, "arte/referencias/encargo-5"); os.makedirs(sal, exist_ok=True); T, V = "#d6304a", "#2f8f4e"
    for nombre, titulo, sube in (("guia-noticia", "13:05 · 18:40 · 21:03 · 21:50", 0), ("guia-cadena", "20:15 · 22:30: el juego sube el dibujo 115 px", 46)):
        im, d = lienzo(1600, 675); y = lambda v: (v + sube) * 2.5
        if sube: zona(d, 0, 0, 3200, 115, "#666666", "No se ve")
        a, b = franja(26, 225, "izq"); zona(d, a, y(22), b, y(77), T, "Canal"); a, b = franja(92, 190, "der"); zona(d, a, y(22), b, y(101), T, "En vivo y hora")
        a, b = franja(0, 600, "izq"); zona(d, 0, y(244), b, y(391), T, "Titular: siempre a la izquierda"); zona(d, 0, y(391), 3200, y(427), T, "Cintillo"); zona(d, 0, y(435), 3200, 1350, T, "Comentario y botones")
        zona(d, 1900, y(108), 2780, y(388), V, "AQUÍ va lo importante"); zona(d, 520, y(84), 1860, y(240), V, "Segundo foco"); d.text((620, 10), titulo, fill="#17141a", font=letra(25)); im.save(f"{sal}/{nombre}.png")
    im, d = lienzo(1600, 675); zona(d, 833, 115, 2367, 940, V, "Lo que se ve SIEMPRE"); zona(d, 571, 115, 2629, 940, "#8a6fd0", "Ancho"); zona(d, 571, 683, 2020, 940, T, "Titular"); d.text((520, 10), "08:12 · Turno AM: se ve dentro de una ventana", fill="#17141a", font=letra(25)); im.save(f"{sal}/guia-0812.png")
    im, d = lienzo(1600, 675); d.rectangle((320, 36, 1280, 474), fill="#ff00ff"); d.text((470, 230), "Pantalla calada: 640, 72 → 2560, 948", fill="#17141a", font=letra(32)); zona(d, 0, 1088, 3200, 1350, T, "Comentario y botones"); zona(d, 0, 200, 575, 1060, V, "Más televisores"); zona(d, 2625, 200, 3200, 1060, V, "Más televisores"); im.save(f"{sal}/guia-vitrina.png")
    im, d = lienzo(1536, 640); nombres = ("1 · Carga A", "2 · Carga B", "3 · Anticipa", "4 · PEGA", "5 · Sigue", "6 · Extremo", "7 · Vuelve", "8 · Guardia"); pasos = ("mantiene el puño", "se alterna con 1", "pasos 1 a 3", "pasos 4 a 6", "pasos 7 a 10", "pasos 11 a 15", "pasos 16 a 19", "pasos 20 a 23")
    for i, (a, b) in enumerate(zip(nombres, pasos)):
        x, y = (i % 4) * 384, (i // 4) * 320; d.rectangle((x, y, x + 383, y + 319), outline="#17141a", width=2); d.line((x + 6, y + 300, x + 378, y + 300), fill=T, width=3); d.line((x + 192, y + 80, x + 192, y + 300), fill="#17141a44", width=2); d.line((x + 150, y + 80, x + 234, y + 80), fill=V, width=3); d.text((x + 10, y + 6), a, fill="#17141a", font=letra(24)); d.text((x + 10, y + 36), b, fill="#5a4a38", font=letra(19))
    im.save(f"{sal}/guia-poder.png")
    for nombre, cx, elipses in (("guia-efecto-centro", 512, ((480, 170, "La Mon"), (388, 138, "La Mami"), (338, 125, "Tatán"))), ("guia-efecto-frente", 128, ())):
        im, d = lienzo(1024, 640); d.line((0, 450, 1024, 450), fill=T, width=3); d.ellipse((cx - 10, 440, cx + 10, 460), fill="#17141a"); d.rectangle((cx - 70, 10, cx + 70, 450), outline="#17141a", width=3); d.text((cx - 62, 16), "Luchador", fill="#17141a", font=letra(26))
        for j, (rx, ry, t) in enumerate(elipses): d.ellipse((cx - rx, 450 - ry, cx + rx, 450 + ry), outline=(V, "#2f7fa0", "#c98b1b")[j], width=4); d.text((700, 60 + j * 40), t, fill=(V, "#2f7fa0", "#c98b1b")[j], font=letra(30))
        if not elipses:
            for j, (al, fo, t) in enumerate(((335, 34, "Falsate y El Toño 335"), (300, 33, "El Boris, La Soa Jané y La Fiera 300"), (260, 60, "La Abuela 260"), (205, 45, "La Tía Evelyn 205"))): d.rectangle((cx, 450 - fo * 2.5, cx + al * 2.5, 450 + fo * 2.5), outline=("#8a6fd0", "#2f7fa0", V, "#c98b1b")[j], width=4); d.text((620, 60 + j * 40), t, fill=("#8a6fd0", "#2f7fa0", V, "#c98b1b")[j], font=letra(30))
        im.save(f"{sal}/{nombre}.png")
    print("plantillas en", os.path.relpath(sal, RAIZ))
    sal = os.path.join(RAIZ, "arte/referencias/encargo-6"); os.makedirs(sal, exist_ok=True); A_ = "#2f7fa0"
    # El árbol de El Boris: 4 px por unidad del juego. El zombi (177) se para en la rama que está a 97 del suelo.
    im, d = lienzo(1536, 1280); nombres = ("1 · Brota: macetero reventado", "2 · A medio crecer", "3 · Entero, capa de ATRÁS", "4 · Solo la rama de ADELANTE", "5 · El letrero, en blanco", "6 · Se seca y cae la hoja")
    for i, t in enumerate(nombres):
        x, y = (i % 3) * 512, (i // 3) * 640; d.rectangle((x, y, x + 511, y + 639), outline="#17141a", width=2); d.line((x + 6, y + 600, x + 506, y + 600), fill=T, width=3); d.text((x + 14, y + 10), t, fill="#17141a", font=letra(24))
        if i in (2, 3): d.rectangle((x + 196, y + 52, x + 316, y + 406), outline=A_, width=4); d.text((x + 326, y + 200), "el zombi", fill=A_, font=letra(24)); d.line((x + 90, y + 406, x + 420, y + 406), fill=V, width=5); d.text((x + 96, y + 412), "aquí pisa: y = 812", fill=V, font=letra(22))
        if i == 4: d.rectangle((x + 178, y + 284, x + 334, y + 368), outline=V, width=4); d.text((x + 176, y + 250), "letras del juego", fill=V, font=letra(22))
    im.save(f"{sal}/guia-arbol.png")
    im, d = lienzo(1000, 500); zona(d, 0, 0, 2000, 262, V, "Asoma siempre por encima de las ramadas"); zona(d, 740, 262, 1260, 980, V, "Entre dos ramadas"); zona(d, 0, 262, 740, 980, "#666666", "Tapado casi siempre", abajo=True); zona(d, 1260, 262, 2000, 980, "#666666", "Tapado casi siempre", abajo=True); d.line((0, 490, 1000, 490), fill=T, width=3); im.save(f"{sal}/guia-lugar.png")
    im, d = lienzo(1536, 768)
    for i in range(18):
        x, y = (i % 6) * 256, (i // 6) * 256; d.rectangle((x, y, x + 255, y + 255), outline="#17141a", width=2); d.line((x + 6, y + 245, x + 250, y + 245), fill=T, width=3); al = (70, 130, 205)[i // 6]; d.ellipse((x + 128 - al * .42, y + 245 - al, x + 128 + al * .42, y + 251), outline="#f06a1c", width=4); d.text((x + 10, y + 6), f"{('Chico', 'Mediano', 'Grande')[i // 6]} · {i % 6 + 1}", fill="#17141a", font=letra(20))
    im.save(f"{sal}/guia-fuego.png")
    for nombre, hoja, w, h, t in (("guia-cara", "f-tatan", 1316, 800, "Mismo encuadre que Tatán: la cabeza a esta altura, los hombros cortados por abajo"), ("guia-nota", "vispera/nota-tatan", 3172, 1984, "El papel no cambia de lugar ni de tamaño: cambian las manos, las mangas y lo que lleva en la muñeca")):
        k = 1200 / w; im, d = lienzo(1200, int(h * k)); f = Image.open(os.path.join(RAIZ, f"assets/{hoja}.webp")).convert("RGBA").resize(im.size); f.putalpha(f.getchannel("A").point(lambda v: v * 5 // 10)); im.paste(f, (0, 0), f); d.rectangle((0, 0, im.width - 1, im.height - 1), outline=T, width=4)
        d.rectangle((0, im.height - 44, im.width, im.height), fill="#17141add"); d.text((16, im.height - 38), t, fill="#fff6e2", font=letra(24)); im.save(f"{sal}/{nombre}.png")
    print("y en", os.path.relpath(sal, RAIZ))


if __name__ == "__main__":
    q = sys.argv[1:]
    if not q: lista()
    elif q[0] == "revisar": sys.exit(1 if lista(q[1] if len(q) > 1 else None, True) else 0)
    elif q[0] == "guias": guias()
    else: print(__doc__)
