#!/usr/bin/env python3
"""Un encargo del ilustrador: qué falta y si lo entregado calza. La lista de piezas es arte/encargo-N.json; la explicación, arte/ENCARGO-N.md. Sin número, el 7.

    python3 herramientas/encargo.py                  # qué falta, fase por fase
    python3 herramientas/encargo.py revisar          # mide todo lo entregado
    python3 herramientas/encargo.py revisar tatan    # solo lo que tenga «tatan» en la ruta
    python3 herramientas/encargo.py 9 revisar        # lo mismo, del encargo nº 9 (la intro)
    python3 herramientas/encargo.py guias            # vuelve a dibujar las plantillas de arte/referencias/encargo-5/, encargo-6/ y encargo-7/

Mide lo que se puede medir: tamaño, fondo, celdas vacías, repetidas o cortadas, y dónde pisan los pies. No sabe si el dibujo es bueno: eso se mira."""
import json, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
Image.MAX_IMAGE_PIXELS = None
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NUM = sys.argv.pop(1) if len(sys.argv) > 1 and sys.argv[1].isdigit() else "7"
E = json.load(open(os.path.join(RAIZ, f"arte/encargo-{NUM}.json"), encoding="utf-8")); CARPETA = os.path.join(RAIZ, E["carpeta"])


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
            for j, (al, fo, t) in enumerate(((335, 34, "Falsate y El Toño 335"), (300, 33, "La Soa Jané y La Fiera 300"), (260, 60, "La Abuela 260"), (205, 45, "La Tía Evelyn 205"))): d.rectangle((cx, 450 - fo * 2.5, cx + al * 2.5, 450 + fo * 2.5), outline=("#8a6fd0", "#2f7fa0", V, "#c98b1b")[j], width=4); d.text((620, 60 + j * 40), t, fill=("#8a6fd0", "#2f7fa0", V, "#c98b1b")[j], font=letra(30))
        im.save(f"{sal}/{nombre}.png")
    print("plantillas en", os.path.relpath(sal, RAIZ))
    sal = os.path.join(RAIZ, "arte/referencias/encargo-6"); os.makedirs(sal, exist_ok=True)
    im, d = lienzo(1000, 500); zona(d, 0, 0, 2000, 262, V, "Asoma siempre por encima de las ramadas"); zona(d, 740, 262, 1260, 980, V, "Entre dos ramadas"); zona(d, 0, 262, 740, 980, "#666666", "Tapado casi siempre", abajo=True); zona(d, 1260, 262, 2000, 980, "#666666", "Tapado casi siempre", abajo=True); d.line((0, 490, 1000, 490), fill=T, width=3); im.save(f"{sal}/guia-lugar.png")
    for nombre, hoja, w, h, t in (("guia-cara", "f-tatan", 1316, 800, "Mismo encuadre que Tatán: la cabeza a esta altura, los hombros cortados por abajo"), ("guia-nota", "vispera/nota-tatan", 3172, 1984, "El papel no cambia de lugar ni de tamaño: cambian las manos, las mangas y lo que lleva en la muñeca")):
        k = 1200 / w; im, d = lienzo(1200, int(h * k)); f = Image.open(os.path.join(RAIZ, f"assets/{hoja}.webp")).convert("RGBA").resize(im.size); f.putalpha(f.getchannel("A").point(lambda v: v * 5 // 10)); im.paste(f, (0, 0), f); d.rectangle((0, 0, im.width - 1, im.height - 1), outline=T, width=4)
        d.rectangle((0, im.height - 44, im.width, im.height), fill="#17141add"); d.text((16, im.height - 38), t, fill="#fff6e2", font=letra(24)); im.save(f"{sal}/{nombre}.png")
    print("y en", os.path.relpath(sal, RAIZ)); guias7()


# ---------- encargo nº 7 ----------
AZUL, ROJO, BLANCO = "#0039A6", "#D52B1E", "#FFFFFF"      # el decreto dice «azul turquí» y no fija un tono de pantalla: estos son el punto de partida
def estrella(d, x, y, r, giro=0): d.polygon([(x + (r if i % 2 == 0 else r * .382) * np.sin(np.pi * i / 5 + giro), y - (r if i % 2 == 0 else r * .382) * np.cos(np.pi * i / 5 + giro)) for i in range(10)], fill=BLANCO)
def bandera(d, x, y, l, parada=False):
    """La bandera según el Decreto 1534: alto = 2/3 del largo; cuadrado azul de medio alto junto al asta; estrella al centro, de la mitad de su lado."""
    h = l * 2 / 3; q = h / 2
    if parada: d.rectangle((x, y, x + h, y + l), fill=ROJO); d.rectangle((x, y, x + q, y + l), fill=BLANCO); d.rectangle((x, y, x + q, y + q), fill=AZUL); estrella(d, x + q / 2, y + q / 2, q / 4, -np.pi / 2); d.rectangle((x, y, x + h, y + l), outline="#17141a", width=2)
    else: d.rectangle((x, y, x + l, y + h), fill=BLANCO); d.rectangle((x, y + q, x + l, y + h), fill=ROJO); d.rectangle((x, y, x + q, y + q), fill=AZUL); estrella(d, x + q / 2, y + q / 2, q / 4); d.rectangle((x, y, x + l, y + h), outline="#17141a", width=2)
def cota(d, x0, y0, x1, y1, texto, dx=8, dy=6): d.line((x0, y0, x1, y1), fill="#2f8f4e", width=3); [d.line(((a - 7, b, a + 7, b) if x0 == x1 else (a, b - 7, a, b + 7)), fill="#2f8f4e", width=3) for a, b in ((x0, y0), (x1, y1))]; d.text(((x0 + x1) / 2 + dx, (y0 + y1) / 2 + dy), texto, fill="#17141a", font=letra(22))


def guias7():
    sal = os.path.join(RAIZ, "arte/referencias/encargo-7"); os.makedirs(sal, exist_ok=True); T, V, M = "#d6304a", "#2f8f4e", "#8a6fd0"
    im, d = lienzo(1600, 1000); d.text((40, 24), "LA BANDERA · una sola en todo el juego", fill="#17141a", font=letra(34)); bandera(d, 90, 120, 690)
    cota(d, 90, 610, 780, 610, "largo: 3", -40, 8); cota(d, 806, 120, 806, 580, "alto: 2", 12, -12); cota(d, 90, 96, 320, 96, "azul: 1/3 del largo, cuadrado", 130, -14); cota(d, 262, 178, 262, 293, "", 0, 0); d.text((336, 222), "estrella: mitad del lado, al centro", fill="#17141a", font=letra(22))
    d.text((90, 660), "Arriba: azul junto al asta y blanco. Abajo: rojo, de lado a lado.", fill="#17141a", font=letra(24)); d.text((90, 694), "La estrella tiene cinco puntas, una hacia arriba. Es una sola.", fill="#17141a", font=letra(24))
    bandera(d, 990, 120, 480, True); d.text((990, 616), "Colgada: el azul arriba,", fill="#17141a", font=letra(24)); d.text((990, 648), "a la izquierda de quien mira", fill="#17141a", font=letra(24))
    d.rectangle((1400, 116, 1408, 640), fill="#8a6335"); d.ellipse((1392, 98, 1416, 122), fill="#f0bf45"); d.polygon([(1408, 130), (1500, 160), (1488, 400), (1520, 590), (1408, 560)], fill=ROJO); d.polygon([(1408, 130), (1452, 144), (1446, 330), (1408, 330)], fill=AZUL); d.polygon([(1452, 144), (1500, 160), (1494, 330), (1446, 330)], fill=BLANCO); estrella(d, 1427, 232, 24, .1); d.text((1330, 664), "En asta: el azul,", fill="#17141a", font=letra(22)); d.text((1330, 692), "siempre pegado al palo", fill="#17141a", font=letra(22))
    d.text((40, 764), "HOY, EN EL JUEGO · no las repitas", fill=T, font=letra(28)); x = 40
    for f, b in (("vispera/podio", (505, 140, 605, 480)), ("vispera/congreso-02", (310, 85, 440, 370)), ("intro-frame0", (30, 50, 200, 260)), ("intro-frame0", (240, 755, 460, 900)), ("intro-frame0", (1555, 820, 1720, 925))):
        m = Image.open(os.path.join(RAIZ, f"assets/{f}.webp")).convert("RGB").crop(b); k = min(250 / m.width, 180 / m.height); m = m.resize((int(m.width * k), int(m.height * k))); im.paste(m, (x, 808)); d.line((x, 808, x + m.width, 808 + m.height), fill=T, width=5); d.line((x + m.width, 808, x, 808 + m.height), fill=T, width=5); x += m.width + 24
    d.text((x + 6, 830), "Sin blanco · franjas de más", fill="#17141a", font=letra(24)); d.text((x + 6, 866), "Azul lejos del asta", fill="#17141a", font=letra(24)); d.text((x + 6, 902), "Parece de otro país", fill="#17141a", font=letra(24)); im.save(f"{sal}/guia-bandera.png")

    im = Image.new("RGB", (960, 540), "#1b2036"); d = ImageDraw.Draw(im, "RGBA")
    for r, col, tx in (((320, 70, 820, 520), V, "Cara del agricultor"), ((850, 215, 1230, 675), V, "La lechuga mordida"), ((1610, 190, 1880, 470), V, "La puerta y ella"), ((40, 520, 1320, 835), T, "TITULAR (lo escribe el juego)"), ((35, 850, 1140, 1025), T, "«Esperando el directo» (juego)"), ((1330, 500, 1920, 1080), M, "miniatura-conductores")):
        q = [v / 2 for v in r]; d.rectangle(q, fill=col + "66", outline=col, width=3); d.text((q[0] + 8, q[1] + 6), tx, fill="#ffffff", font=letra(17))
    d.text((12, 8), "miniatura-fondo · 1920 × 1080", fill="#ffffff", font=letra(18)); im.save(f"{sal}/guia-miniatura.png")

    for nombre, titulo, zonas in (("guia-intro", "INTRO y PORTADA · 3200 × 1350", (((400, 20, 2800, 1280), V, "Lo que se ve SIEMPRE"), ((875, 137, 2325, 1000), T, "Portada: aquí va el título"), ((1170, 1062, 2030, 1190), T, "Portada: JUGAR"), ((430, 1160, 830, 1300), T, "botón"), ((2380, 40, 2780, 330), T, "sonido"))),
                                  ("guia-seleccion", "FONDO DE SELECCIÓN · 3200 × 1350", (((240, 60, 1980, 1310), T, "La grilla de retratos: aquí, oscuro y tranquilo"), ((2060, 60, 2960, 900), V, "Quien elegiste: tarima y foco"), ((2060, 900, 2960, 1310), T, "nombre y botón"))),
                                  ("guia-cierre", "CIERRE DE ETAPA · 3200 × 1350", (((430, 50, 1370, 1330), T, "Quien ganó, de cuerpo entero"), ((1380, 80, 2200, 370), T, "título"), ((1380, 390, 2740, 1080), T, "cuentas y nota: tranquilo y oscuro"), ((2230, 40, 2790, 370), V, "LA PISTA"), ((430, 1130, 2790, 1330), T, "botones")))):
        im, d = lienzo(1600, 710)
        for r, col, tx in zonas: zona(d, *r, col, tx)
        d.rectangle((0, 675, 1600, 710), fill="#17141a"); d.text((12, 679), titulo + " · hasta esta línea", fill="#ffd45b", font=letra(22))
        im.save(f"{sal}/{nombre}.png")

    im, d = lienzo(1536, 640); f = Image.open(os.path.join(RAIZ, "assets/zombi-huaso-01.webp")).convert("RGBA"); k = f.width // 3; h = f.height // 2; f = f.crop((0, 0, k, h)); b = f.getbbox(); f = f.crop(b); f = f.resize((int(f.width * 240 / f.height), 240)); f.putalpha(f.getchannel("A").point(lambda v: v * 4 // 10))
    for i, n in enumerate(("1 · Camina", "2 · Camina, otra pierna", "3 · Aviso", "4 · PEGA", "5 · Su otro ataque", "6 · Se abre: es el momento", "7 · Cambia: a media vida", "8 · Cae")):
        x, y = (i % 4) * 384, (i // 4) * 320; d.rectangle((x, y, x + 383, y + 319), outline="#17141a", width=2); d.line((x + 6, y + 300, x + 378, y + 300), fill=T, width=3); d.text((x + 10, y + 6), n, fill="#17141a", font=letra(20)); d.text((x + 10, y + 30), "mira a la izquierda", fill="#5a5560", font=letra(16))
        if i in (0, 1): im.paste(f, (x + 192 - f.width // 2, y + 300 - 240), f)
    d.text((1300, 572), "pies en y = 600 · alto 480", fill=T, font=letra(17)); im.save(f"{sal}/guia-jefe.png"); print("y en", os.path.relpath(sal, RAIZ))


if __name__ == "__main__":
    q = sys.argv[1:]
    if not q: lista()
    elif q[0] == "revisar": sys.exit(1 if lista(q[1] if len(q) > 1 else None, True) else 0)
    elif q[0] == "guias": guias()
    else: print(__doc__)
