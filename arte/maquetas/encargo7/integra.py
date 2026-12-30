#!/usr/bin/env python3
"""Del encargo nº 7 al juego: reduce, recorta y escribe los recortes de lo que entregó el ilustrador.

    python3 arte/maquetas/encargo7/integra.py poderes      # fase 1 (B153): las poses de cinco poderes, las madejas, los fajos y las cartas
    python3 arte/maquetas/encargo7/integra.py intro        # fase 2 (B154, B161): los planos dibujados de la apertura
    python3 arte/maquetas/encargo7/integra.py seleccion    # fase 2 (B154): el escenario de la selección y los iconos de poder
    python3 arte/maquetas/encargo7/integra.py patrio       # fase 2 (B154): banderas, guirnaldas, volantines, adornos y comida
    python3 arte/maquetas/encargo7/integra.py historia     # fase 3 (B155): noticieros, cambio de canal, vitrina, Semanario, diarios y gestos
    python3 arte/maquetas/encargo7/integra.py calle        # fase 4 (B157): fachadas, lo que quedó botado en la Alameda, los vecinos, los golpes y quién se levanta
    python3 arte/maquetas/encargo7/integra.py jefes        # fase 5 (B158): Paco, El Emperador, La Vieja Lucía, su gente y los tres cierres de etapa
    python3 arte/maquetas/encargo7/integra.py luchador soajane    # fase 7 (B159): un luchador nuevo entero, de sus trece archivos al juego

Lee `arte/entregas/`, escribe `assets/` y las tablas entre marcas de `game/`. No dibuja nada: si el ilustrador corrige una hoja, se cambia el PNG, se corre
de nuevo y sube el número del nombre, porque los teléfonos guardan el arte por nombre. Las herramientas son las del encargo nº 5."""
import json, os, sys
import numpy as np
from PIL import Image
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(AQUI, "../encargo5"))
from integra import A, E, RAIZ, abre, escribe, guarda, hoja, reduce_, tabla
POSES = ["pedrito", "tatan", "tiaevelyn", "eltono", "falzate"]


def recorte(im, k, dens, ancla=(.5, .5)):
    """Un objeto suelto: reducido, recortado a su tinta y medido desde su centro, en unidades del juego."""
    r = reduce_(im, k); x0, y0, x1, y1 = r.getchannel("A").point(lambda v: 255 if v > 6 else 0).getbbox(); c = r.crop((x0, y0, x1, y1)); return c, round((x0 - r.width * ancla[0]) / dens, 1), round((y0 - r.height * ancla[1]) / dens, 1)


def junta(piezas, ancho):
    """Estantes, de mayor a menor. `piezas`: (serie, imagen, x0, y0). Devuelve la hoja y sus tablas, en el orden en que llegaron."""
    x = y = alto = 0; sitio = {}
    for i in sorted(range(len(piezas)), key=lambda i: -piezas[i][1].height):
        r = piezas[i][1]
        if x and x + r.width > ancho: x, y, alto = 0, y + alto + 2, 0
        sitio[i] = (x, y); x += r.width + 2; alto = max(alto, r.height)
    H = Image.new("RGBA", (max(sitio[i][0] + p[1].width for i, p in enumerate(piezas)), y + alto)); T = {}
    for i, (s, r, dx, dy) in enumerate(piezas): H.paste(r, sitio[i]); T.setdefault(s, []).append([*sitio[i], r.width, r.height, dx, dy])
    return H, T


def tinte(im, tono, sat=1., luz=1.):
    """La madeja vino solo en violeta; sus hermanas llevan los colores que el mismo ilustrador les puso en `poder-efecto`. Cambia el tono, no el tejido."""
    a = np.asarray(im).copy(); h = np.asarray(Image.fromarray(a[..., :3]).convert("HSV")).astype(np.float32); h[..., 0] = tono; h[..., 1] = (h[..., 1] * sat).clip(0, 255); h[..., 2] = (h[..., 2] * luz).clip(0, 255)
    a[..., :3] = np.asarray(Image.fromarray(h.astype(np.uint8), "HSV").convert("RGB")); return Image.fromarray(a, "RGBA")


def poderes():
    P = {}
    for q in POSES:      # el cuerpo entero, con lo que lleva en las manos. 440 px del original son los 177 de un luchador
        H, P[q] = hoja(abre(q + "/poder.png"), (4, 2), (768, 640), (384, 600), 440 / 177, 2.17, range(8), 1700); guarda(H, "pose-" + q + "-01")
    c = abre("pedrito/cartas.png"); H, C = junta([("carta", *recorte(c.crop((i % 4 * 512, i // 4 * 512, i % 4 * 512 + 512, i // 4 * 512 + 512)), 140 / 512, 140 / 46)) for i in range(8)], 620); P["carta"] = C["carta"]; guarda(H, "cartas-01")
    escribe("game/laminas.js", "poses", "const P=" + "{" + ",".join(k + ":" + tabla(v) for k, v in P.items()) + "};")

    # Lo que vuela: 2,9 px por unidad. Cada madeja mide 35 unidades y cada fajo 42, como los que reemplazan, así que nada llega más lejos que antes.
    D = 2.9; L = []; m = abre("tiaevelyn/madeja.png"); celda = lambda im, i, w=512, h=512, n=4: im.crop((i % n * w, i // n * h, i % n * w + w, i // n * h + h))
    for s, t in (("madeja0", None), ("madeja1", (236, .92, 1.12)), ("madeja2", (146, .78, 1.2))):
        for i in range(8): q = celda(m, i); L.append((s, *recorte(tinte(q, *t) if t else q, 35.2 * D / 484, D)))
    e = abre("tiaevelyn/poder-efecto.png"); u = celda(e, 7, 1024, 640)      # las tres hebras, enteras, de su último cuadro; los ovillos van aparte
    for i, (y0, y1, x1) in enumerate(((453, 492, 475), (405, 442, 506), (514, 554, 475))):
        h = u.crop((210, y0, x1, y1)); r, dx, dy = recorte(h, .4 * D, D, (0, .5)); L.append((f"hebra{i}", r, dx, dy))
    n = abre("tiaevelyn/enredo.png")
    for i in range(3): L.append(("enredo", *recorte(celda(n, i, n=3), .5, 256 / 120.4)))      # la celda mide 0,68 del alto de un zombie de 177
    f = abre("tatan/fajo.png")
    for s, l in (("fajo0", (0, 2)), ("fajo1", (1, 3)), ("billete0", (5, 7)), ("billete1", (6,))):
        for i in l: L.append((s, *recorte(celda(f, i), (42 if s < "c" and s[0] == "f" else 32) * D / 430, D)))
    g = celda(abre("tatan/poder-efecto.png"), 2, 1024, 640); x, y = 261, 216; g = g.crop((x - 68, y - 68, x + 68, y + 68)); g.paste((0, 0, 0, 0), (0, 129, 71, 136)); L.append(("estrella", *recorte(g, .4 * D * 1.15, D)))      # el estallido corregido en la 4C
    B = Image.open(os.path.join(AQUI, "../poderes/poderes-01.webp")).convert("RGBA")      # el árbol de El Boris no cambia: es de Claude (arte/maquetas/poderes/objetos.py)
    for s, l in json.load(open(os.path.join(AQUI, "../poderes/poderes-01.json"))).items():
        if s in ("bonsai", "pedazo", "arbol"): L += [(s, B.crop((q[0], q[1], q[0] + q[2], q[1] + q[3])), q[4], q[5]) for q in l]
    H, T = junta(L, 1320); guarda(H, "poderes-02"); escribe("game/poderes.js", "objetos", "const T={" + ",".join(k + ":" + tabla(v) for k, v in T.items()) + "};")
    if "ver" in sys.argv: W = Image.new("RGBA", H.size, "#5a5470"); W.alpha_composite(H); W.convert("RGB").save(sys.argv[-1])


def intro():
    """Los planos dibujados de la apertura, en piezas sueltas para que cada una se mueva sola (B154). El paneo por la Alameda sale de `arte/maquetas/intro/intro60.py`
    y el elenco, de sus retratos. 810 px de alto: 1,5 por unidad del juego.
    B164 · El agua, del río al título (encargo 9): el Mapocho en la ciudad, el oficinista con la boca verde, los charcos del final, la última gota y la portada con
    su líquido. El río y la llave son el clip que animó el ilustrador (`arte/maquetas/intro-agua/clip.py`).
    Escribe las tablas de game/intro.js: `T`, [x, y, ancho, alto] en unidades, con el origen en la esquina del dibujo de 1280 x 540; `G`, la gota, medida desde donde toca el suelo."""
    from PIL import ImageDraw
    K = .6; T = {}; W9 = "intro-agua/"; os.makedirs(A + "intro", exist_ok=True)
    def lleno(n, a, encima=None):
        im = Image.open(E + n).convert("RGBA"); encima and im.alpha_composite(abre(encima)); guarda(im.convert("RGB").resize((1920, 810), Image.LANCZOS), a, 80)
    def pieza(nombre, im, x=0, y=0, q=84, v="01"):
        b = im.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox(); r = reduce_(im.crop(b), K); guarda(r, f"intro/{nombre}-{v}", q); T[nombre] = [round(v * .4, 1) for v in (x + b[0], y + b[1], b[2] - b[0], b[3] - b[1])]
    def parte(im, poligono):
        m = Image.new("L", im.size); ImageDraw.Draw(m).polygon(poligono, fill=255); a = np.asarray(im).copy(); d = a.copy(); m = np.asarray(m) > 0; a[~m, 3] = 0; d[m, 3] = 0; return Image.fromarray(a, "RGBA"), Image.fromarray(d, "RGBA")
    lleno("intro/1-fondo.png", "intro/1-fondo-02", W9 + "ciudad-rio.png"); lleno("intro/2-fondo.png", "intro/2-fondo-01"); lleno("intro/4-fondo.png", "intro/4-fondo-02", W9 + "junta-charcos.png")
    pieza("tejados", abre("intro/1-medio.png")); f = abre("intro/1-frente.png"); B = abre("patrio/banderas.png")      # la bandera de este plano es la de `patrio/banderas` al 88 %: flamea con sus tres cuadros
    w, h = 870, 660; W = Image.new("RGBA", (3 * w, h))
    for i in (1, 2, 3): W.alpha_composite(reduce_(B.crop((i * 1024, 0, i * 1024 + 1024, 737)), .88).crop((0, 0, w - 0, 649)), ((i - 1) * w, 0))
    r = reduce_(W, K); guarda(r, "intro/bandera-01", 86); T["bandera"] = [69.7 * .4, 92.6 * .4, w * .4, h * .4]; pieza("asta", f.crop((0, 738, 1100, 1350)), 0, 738)
    # El volantín de lunares, con el cabo de hilo que le queda al cortarse; el resto del hilo, hasta el techo, es otra pieza. La curva es una sola: antes del corte no se nota la unión.
    X, Y = 2095, 500; P = [(X, Y), (X + 14, Y + 190), (X + 52, Y + 560), (X + 118, Y + 690), (X + 210, Y + 800), (X + 268, 1350)]; C = 96
    c = [tuple(sum(k * q[e] for k, q in zip(((1 - t) ** 5, 5 * t * (1 - t) ** 4, 10 * t * t * (1 - t) ** 3, 10 * t ** 3 * (1 - t) ** 2, 5 * t ** 4 * (1 - t), t ** 5), P)) for e in (0, 1)) for t in np.linspace(0, 1, 700)]
    def cuerda(l):
        o = Image.new("RGBA", (3200, 1350)); d = ImageDraw.Draw(o)
        for g, k in ((11, "#1a1423"), (5, "#fff3a6")): d.line(l, fill=k, width=g, joint="curve")
        return o
    corte = next(i for i, q in enumerate(c) if q[1] > Y + C); v = reduce_(abre(W9 + "volantin.png"), 455 / 800); cometa = cuerda(c[:corte + 1]); cometa.alpha_composite(v, (round(X - v.width * .5), round(Y - v.height * .975))); pieza("cometa", cometa, v="02"); pieza("hilo", cuerda(c[corte:]), v="02")
    T["estrella"] = [round((c[corte][0] - 65) * .4, 1), round((c[corte][1] - 55) * .4, 1), 52.4, 44.4]
    zombie, pareja = parte(abre(W9 + "selfie-medio.png"), [(2700, 0), (2700, 1350), (2316, 1350), (2306, 1320), (2281, 1270), (2256, 1210), (2231, 1160), (2221, 1130), (2196, 1060), (2171, 1008), (2134, 982), (2086, 972), (2082, 940), (2064, 900), (2064, 0)]); pieza("oficinista", zombie, v="02"); pieza("pareja", pareja)
    pieza("quiosco", abre("intro/2-frente.png")); pieza("muro", abre("intro/4-medio.png")); escribe("game/intro.js", "piezas", "const T=" + tabla(T) + ";")
    # La última gota: cae, toca, revienta y se escurre. Cada una medida desde el punto donde toca el suelo.
    g = abre(W9 + "gota.png"); G = {}
    for i, (n, x, y, k) in enumerate((("cae", 400, 574, .5), ("toca", 400, 554, .6), ("corona", 400, 580, .75), ("charco", 400, 575, .9))):
        q = g.crop((i * 800, 0, i * 800 + 800, 800)); b = q.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox(); guarda(reduce_(q.crop(b), k), f"intro/gota-{n}-01", 86); G[n] = [b[0] - x, b[1] - y, b[2] - b[0], b[3] - b[1]]
    escribe("game/intro.js", "gota", "const G=" + tabla(G) + ";")
    p = Image.open(A + "portada-02.webp").convert("RGBA"); p.alpha_composite(reduce_(abre(W9 + "portada-verde.png"), p.width / 3840)); guarda(p.convert("RGB"), "portada-03", 86)
    print("total", sum(os.path.getsize(A + "intro/" + q) for q in os.listdir(A + "intro")) // 1024, "KB")


def seleccion():
    """El escenario donde se elige al personaje y los doce iconos de poder. El 13 es el arbolito de El Boris, que sale de su propia hoja de poder."""
    guarda(Image.open(E + "seleccion/fondo.png").convert("RGB").resize((1920, 810), Image.LANCZOS), "seleccion-01", 80)
    im = abre("seleccion/poderes.png"); o = Image.new("RGBA", (384, 384)); C = 512
    for i in range(12):
        c = im.crop((i % 4 * C, i // 4 * C, i % 4 * C + C, i // 4 * C + C)); c = c.crop(c.getchannel("A").getbbox()); k = 88 / max(c.size); c = reduce_(c, k); o.alpha_composite(c, (i % 4 * 96 + (96 - c.width) // 2, i // 4 * 96 + (96 - c.height) // 2))
    b = Image.open(A + "poderes-02.webp").convert("RGBA").crop((435, 458, 530, 574)); b = reduce_(b, 88 / 116); o.alpha_composite(b, ((96 - b.width) // 2, 288 + (96 - b.height) // 2)); guarda(o, "iconos-01", 90)


def patrio():
    """Lo chileno, uno solo para todo el juego (B154): banderas, guirnaldas, volantines y adornos en `patrio-01`, y la comida en `comida-01`.
    Tablas como las de las Ramadas: [x, y, ancho, alto, borde izquierdo, altura, píxeles por unidad], medidas desde el punto donde se apoya o cuelga."""
    D = 1.7; L = []; celda = lambda im, i, w=512, h=512, n=4: im.crop((i % n * w, i // n * h, i % n * w + w, i // n * h + h))
    def pon(n, im, k, ancla): r, dx, dy = recorte(im, k * D, D, ancla); L.append((n, r, dx, dy))
    v = abre("patrio/volantines.png")
    for i in range(8): pon(("vol0", "vol1", "vol2", "vol3", "volperfil", "volcable", "carrete", "volcortado")[i], celda(v, i), 62 / 430, (.5, .5))
    b = abre("patrio/banderas.png"); K = 74 / 860; asta = (77 / 1024, 737 / 768)      # 74 unidades de paño: con ese asta, al alto de un farol
    pon("extendida", celda(b, 0, 1024, 768), 124 / 912, (.5, .5))
    for i in (1, 2, 3): pon(f"flamea{i - 1}", celda(b, i, 1024, 768), K, asta)
    pon("colgada", celda(b, 4, 1024, 768), 118 / 680, (.5, .06))
    for i in (5, 6): pon(("interior0", "interior1")[i - 5], celda(b, i, 1024, 768), 108 / 740, (.5, .97))
    pon("gastada", celda(b, 7, 1024, 768), K, asta)
    a = abre("patrio/adornos.png")
    for i in range(8): pon(("escarapela", "copihue", "remolino", "farol", "chupalla", "espuela", "cacho", "herradura")[i], celda(a, i), (34, 40, 40, 46, 44, 38, 44, 36)[i] / 460, (.5, .02) if i in (1, 3) else (.5, .5))
    g = abre("patrio/guirnaldas.png")      # las tres primeras se repiten cada 1024 px; el laurel, solo entero
    for i in range(4): w = 4096 if i == 3 else 1024; r = g.crop((0, i * 256, w, i * 256 + 256)).resize((2048 if i == 3 else 512, 128), Image.LANCZOS); y = r.getchannel("A").getbbox(); L.append((("banderines", "triangulos", "ampolletas", "laurel")[i], r.crop((0, y[1], r.width, y[3])), 0, 0))
    H, T = junta(L, 2048); guarda(H, "patrio-01")
    fila = lambda q, d: [*q[:4], q[4], round(-q[5], 1), d]; P = {n: fila(l[0], 1.6 if n in ("banderines", "triangulos", "ampolletas", "laurel") else D) for n, l in T.items()}
    c = abre("patrio/comida.png"); D, L = 3, []
    for i in range(8): pon(("empanada", "terremoto", "choripan", "completo", "sopaipilla", "anticucho", "mote", "chicha")[i], celda(c, i), (46, 62, 40, 74, 48, 50, 44, 48)[i] / 460, (.5, .5))
    H, T = junta(L, 520); guarda(H, "comida-01"); C = {n: fila(l[0], D) for n, l in T.items()}
    escribe("game/patrio.js", "piezas", "const PIEZAS=" + json.dumps(P, separators=(",", ":")) + ",COMIDA=" + json.dumps(C, separators=(",", ":")) + ";")
    if "ver" in sys.argv: W = Image.new("RGBA", H.size, "#5a5470"); W.alpha_composite(H); W.convert("RGB").save(sys.argv[-1])


# El gesto de cada quien, por página (guías 4F a 4I). Los otros tres traen el suyo con su frase, en arte/entregas/<quien>/comentarios.json.
GESTOS = {
    "lamon": {1: "turno plaza ajuste mercurio planb", 2: "fonderos estudio cuarta siglo yahora insolito", 3: "congreso anuncio repite tercera segunda zelm", 4: "cadena uno insolito+"},
    "tatan": {1: "turno fonderos ajuste mercurio planb", 2: "estudio cuarta siglo yahora insolito", 3: "congreso anuncio plaza repite tercera segunda zelm", 4: "cadena uno insolito+"},
    "tiaevelyn": {1: "fonderos plaza ajuste mercurio planb", 2: "estudio cuarta siglo yahora insolito", 3: "turno congreso anuncio repite tercera segunda zelm", 4: "cadena uno insolito+"},
    "eltono": {1: "turno fonderos plaza mercurio planb", 2: "estudio cuarta siglo yahora insolito", 3: "congreso anuncio repite ajuste tercera segunda zelm", 4: "cadena uno insolito+"}}
VOCES = ["pedrito", "lamami", "falzate"]


def historia():
    """Fase 3 (B155): los noticieros de la tarde y la noche, el cambio de canal, la vitrina, el Semanario, los diarios y las caras de quien comenta."""
    V, N, D = "vispera/", "noticias/", "diarios/"
    def lleno(o, a, w=1600, q=80): im = Image.open(E + o).convert("RGB"); guarda(im.resize((w, round(w * im.height / im.width)), Image.LANCZOS), V + a, q)
    def suelto(o, a, w, q=86): im = abre(o); guarda(reduce_(im, w / im.width), V + a, q)
    for h in ("1840", "2015", "2103", "2150", "2230"): lleno(f"{N}{h}-fondo.png", h + "-fondo-01")
    for h in ("1840", "2015"): suelto(f"{N}{h}-gente.png", h + "-gente-01", 1600)
    suelto(N + "2015-piloto.png", "2015-piloto-01", 256); suelto(N + "2103-mano.png", "2103-mano-01", 836); suelto(N + "2150-conductor.png", "2150-conductor-01", 1428); lleno(N + "carta-de-ajuste.png", "carta-01")
    # el cambio de canal
    r = Image.open(E + "interferencia/ruido.png").convert("L"); H = Image.new("L", (640, 360))      # cuatro nieves distintas, en puntos gruesos: se amplían sin suavizar
    for i in range(4): x, y = i % 2 * 1024, i // 2 * 576; H.paste(r.crop((x, y, x + 1024, y + 576)).resize((320, 180), Image.BOX).point(lambda v: max(0, min(205, round((v - 128) * 2.4 + 118)))), (i % 2 * 320, i // 2 * 180))
    guarda(H.convert("RGB"), V + "ruido-01", 42); suelto("interferencia/apagon.png", "apagon-01", 1280, 70); lleno("interferencia/escondidos.png", "escondidos-01", 800, 72)
    c = np.asarray(Image.open(E + "interferencia/cristal.png").convert("L").resize((1280, 540), Image.LANCZOS)); a = np.zeros((540, 1280, 4), np.uint8); a[..., :3] = 255; a[..., 3] = np.where(c > 3, c, 0); guarda(Image.fromarray(a, "RGBA"), V + "cristal-01", 60)      # venía para sumarse en modo trama, que en el teléfono obliga a rehacer la pantalla: blanco con esa transparencia da lo mismo
    suelto("transmisiones/vitrina.png", "vitrina-01", 1600); lleno("transmisiones/miniatura-fondo.png", "lechuga-01", 1080); suelto("transmisiones/miniatura-conductores.png", "conductores-04", 400); lleno("transmisiones/avatares.png", "avatares-01", 288, 88)
    # el quiosco
    for n, w in (("mercurio", 640), ("tercera", 1720), ("cuarta", 640), ("segunda", 760), ("siglo", 1720), ("yahora", 500), ("zelm", 660)): lleno(f"{D}{n}.png", f"diario-{n}-01", w, 82)
    suelto(D + "planb.png", "diario-planb-01", 400)
    for n in ("diario", "revista"):      # el papel venía para multiplicar: negro con lo que le falta para ser blanco da lo mismo
        c = np.asarray(Image.open(f"{E}{D}papel-{n}.png").convert("L").resize((1032, 499), Image.LANCZOS)); a = np.zeros((499, 1032, 4), np.uint8); a[..., 3] = (255 - c) // 3 * 3; Image.fromarray(a, "RGBA").save(f"{A}{V}papel-{n}-01.webp", quality=30, alpha_quality=35, method=6)
    # las caras: 192 x 163, una por archivo. Cada quien baja solo las suyas
    os.makedirs(A + "gestos", exist_ok=True); T = {}
    for q in [*GESTOS, *VOCES]:
        h = Image.open(f"{E}{q}/gestos.png").convert("RGB")
        for i in range(4):
            c = h.crop((i * 512, 0, i * 512 + 512, 512))
            if q == "tatan": c = c.resize((180, 180), Image.LANCZOS); o = Image.new("RGB", (192, 180)); o.paste(c.crop((0, 0, 1, 180)).resize((6, 180)), (0, 0)); o.paste(c.crop((179, 0, 180, 180)).resize((6, 180)), (186, 0)); o.paste(c, (6, 0)); c = o      # la aureola necesita aire
            else: c = c.resize((192, 192), Image.LANCZOS)
            y = 14 if q == "lamon" else 0; guarda(c.crop((0, y, 192, y + 163)), f"gestos/{q}-{i + 1}-01", 90)
        if q in GESTOS: T[q] = {p: n for n, l in GESTOS[q].items() for p in l.split()}
        else: T[q] = {c["id"] + ("+" if c.get("vioTele") else ""): [c["celda"], c["texto"]] for c in json.load(open(f"{E}{q}/comentarios.json"))["comentarios"]}
        assert len(T[q]) == 20, q
    for f in sorted(os.listdir(os.path.join(AQUI, "voces"))): T[f[:-5]] = json.load(open(os.path.join(AQUI, "voces", f)))      # los luchadores nuevos: caras y frases propias
    escribe("game/historia.js", "voces", "const VOCES=" + json.dumps(T, ensure_ascii=False, separators=(",", ":")).replace("},", "},\n    ") + ";")


def calle():
    """Fase 4 (B157): la Alameda. Fachadas, el caos de cada tramo, los puestos de la vereda, dos vecinos, el humo, los golpes y los que se levantan."""
    from PIL import ImageDraw
    AL = "alameda/"; D = 1.5; L = []
    def corta(im, pol, dentro=True):      # deja solo lo de adentro del polígono (o solo lo de afuera)
        m = Image.new("L", im.size); ImageDraw.Draw(m).polygon(pol, fill=255); m = np.asarray(m) > 0; a = np.asarray(im).copy(); a[~m if dentro else m, 3] = 0; return Image.fromarray(a, "RGBA")
    celda = lambda im, i, n, w=512, h=512: im.crop((i % n * w, i // n * h, i % n * w + w, i // n * h + h))
    def pon(n, im, u, x, y):      # `u`: unidades del juego por píxel del original; (x, y): el punto que pisa la calle
        r = reduce_(im, u * D); x0, y0, x1, y1 = r.getchannel("A").point(lambda v: 255 if v > 6 else 0).getbbox(); L.append((n, r.crop((x0, y0, x1, y1)), round(x0 / D - x * u, 1), round(y0 / D - y * u, 1)))
    # ---- lo que quedó botado: cada pieza apoyada en y 880 de su lámina ----
    c = abre(AL + "micro-santa-lucia.webp"); b = c.getchannel("A").point(lambda v: 255 if v > 6 else 0).getbbox(); L.append(("micro", c.crop(b), round(b[0] / D - 269, 1), round(b[1] / D - 250, 1)))      # la que midió el ilustrador para el techo por donde se camina (MICRO.md)
    c = abre(AL + "caos-2-centro.png"); U = 697 / 2400; pon("sillas", c.crop((0, 0, 1000, 900)), U, 420, 880); pon("volantines", c.crop((1500, 0, 2400, 900)), U, 510, 880)
    c = abre(AL + "caos-3-cerro.png"); U = 692 / 2400; c = corta(c, [(1140, 0), (1400, 0), (1400, 440), (1285, 540), (1234, 606), (1222, 640), (1214, 650), (1205, 640), (1193, 600), (1182, 565), (1168, 530), (1140, 500)], False)      # el humo pintado se va: sube el de verdad
    pon("choque", c, U, 1212, 880); pon("verde", corta(c, [(250, 0), (1190, 0), (1190, 580), (1212, 640), (1214, 700), (1208, 780), (1204, 900), (470, 900), (440, 860), (410, 830), (393, 803), (318, 792), (276, 767), (250, 680)]), U, 740, 880); pon("rojo", corta(c, [(1232, 0), (2075, 0), (2075, 770), (2050, 800), (2044, 830), (2044, 900), (1212, 900), (1212, 780), (1216, 720), (1216, 640), (1232, 610)]), U, 1640, 880)
    c = abre(AL + "caos-4-plaza.png"); U = 809 / 2400; pon("tambores", corta(c, [(100, 0), (560, 0), (560, 520), (516, 620), (516, 664), (440, 812), (425, 900), (100, 900)]), U, 330, 880)
    pon("fonda", corta(c, [(1376, 0), (1860, 0), (1860, 395), (1410, 395), (1376, 340)], False), U, 1200, 880)      # sin su paño: flamea el mismo de toda la calle
    c = abre(AL + "caos-5-metro.png"); U = 1056 / 2400; pon("patrulla", c.crop((0, 0, 800, 900)), U, 345, 880); pon("vallas", c.crop((1650, 0, 2400, 900)), U, 400, 880)
    # ---- los puestos de la vereda ----
    c = abre(AL + "detalles.png")
    for i, (n, w) in enumerate((("mote", 121), ("flores", 133), ("lustrabotas", 119), ("paradero", 209), ("farol", 150), ("escano", 170), ("quiosco", 145), ("sopaipillas", 118))): pon(n, celda(c, i, 4), w / 512, 256, 490)
    # ---- dos vecinos que se arrancan, el humo que se deshace y lo que se lleva el viento ----
    c = abre(AL + "vecinos.png")
    for i in range(8): pon(("tele", "carro")[i // 4], celda(c, i, 4), 118 / 430, 256, 482)
    c = abre(AL + "humo-y-papeles.png")
    for i in range(6): pon("humo", celda(c, i, 6), 1 / 5.4, 256, 472)
    for i in range(6): q = celda(c, i + 6, 6); pon("volantin", q.crop((0, 0, 512, 322)), 34 / 256, 256, 190); pon("papel", q.crop((0, 322, 512, 512)), 30 / 220, 256, 84)
    H, T = junta(L, 1400); guarda(H, "calle-01", 86); print(H.size); escribe("game/calle.js", "piezas", "const PIEZAS=" + json.dumps(T, separators=(",", ":")) + ",DENS=" + str(D) + ";")
    if "ver" in sys.argv: W = Image.new("RGBA", H.size, "#5a5470"); W.alpha_composite(H); W.convert("RGB").save(sys.argv[-1] + "calle.png")

    # ---- las fachadas ----
    guarda(Image.open(E + AL + "lugar-chile.png").convert("RGB").resize((1254, 413), Image.LANCZOS), "alameda-chile-02", 86)
    guarda(Image.open(E + AL + "lugar-uc.png").convert("RGB").resize((1254, 413), Image.LANCZOS).crop((338, 0, 915, 413)), "alameda-uc-01", 86)      # el cuerpo del centro, con el Cristo: 550 unidades de calle
    c = abre(AL + "a-lo-lejos.png"); V = os.path.join(AQUI, "../alameda/")
    def asoma(im, cual, k, x, pie, tapa):      # pone el hito en el horizonte. `tapa(rgb, X, Y)` dice qué queda por delante
        r = reduce_(celda(c, cual, 3, 1024, 1024), k); X0, Y0 = round(x - r.width / 2), round(pie - 992 * k); o = np.asarray(im).copy(); n = im.convert("RGBA"); n.alpha_composite(r, (X0, max(0, Y0)), (0, max(0, -Y0))) if X0 >= 0 else None
        n = np.asarray(n.convert("RGB")); Y, X = np.indices(o.shape[:2]); f = o.astype(int); m = (Y < pie) & ~tapa(f, X, Y) & (abs(X - x) <= r.width / 2); o[m] = n[m]; return Image.fromarray(o)
    verde = lambda f: (f[..., 1] > f[..., 2] + 4) & (f[..., 0] < 215)      # hojas de palma y de árbol
    tejados = lambda X, Y, L: np.any([(X >= a) & (X <= b) & (Y >= t) for a, b, t in L], 0)      # los edificios que quedan delante
    m = Image.open(V + "alameda-centro.webp").convert("RGB"); m = asoma(m, 0, .145, 331, 146, lambda f, X, Y: Y > 126); guarda(m, "alameda-centro-02", 88)
    o = Image.open(V + "alameda-oriente.webp").convert("RGB"); o = asoma(o, 1, .15, 757, 695, lambda f, X, Y: verde(f) | tejados(X, Y, [(704, 744, 684), (715, 727, 678), (738, 776, 663), (752, 768, 658), (776, 800, 667)]) | ((X < 692) & (Y > 640)))
    o = asoma(o, 2, .155, 1028, 681, lambda f, X, Y: verde(f) | tejados(X, Y, [(1000, 1018, 675)])); guarda(o, "alameda-oriente-02", 88)

    # ---- la estatua viviente: su cajón, su tarro y su billete ----
    v = Image.open(A + "estatua-02.webp") if os.path.exists(A + "estatua-02.webp") else Image.open(V + "estatua-02.webp"); v = v.convert("RGBA"); J = open(os.path.join(RAIZ, "game/estatua.js"), encoding="utf-8").read()
    C = json.loads(J.split("/*estatua*/const CUADROS=")[1].split(";/*fin*/")[0]); C = {n: q for n, q in C.items() if n not in ("cajon", "tarro0", "tarro1", "billete")}; alto = max(q[1] + q[3] for q in C.values()) + 2
    c = abre(AL + "estatua-cosas.png"); K = []
    for i, (n, w, y) in enumerate((("cajon", 72, 365), ("tarro0", 45, 452), ("tarro1", 45, 452), ("billete", 40, 256))): r, dx, dy = recorte(celda(c, i, 4), w * 2.5 / 512, 2.5, (.5, y / 512)); K.append((n, r, dx, dy))
    H, T = junta(K, v.width); B = Image.new("RGBA", (v.width, alto + H.height)); B.paste(v.crop((0, 0, v.width, alto - 1)), (0, 0)); B.paste(H, (0, alto)); guarda(B, "estatua-03")
    C |= {n: [l[0][0], l[0][1] + alto, *l[0][2:], 2.5] for n, l in T.items()}; escribe("game/estatua.js", "estatua", "const CUADROS=" + tabla(C) + ";")

    # ---- quién se levanta de la vereda y quién sale por la vitrina: oficinista y obrero ----
    P = []; k = 440 / 162
    for n, a in (("suelo", "entra-suelo.png"), ("ventana", "entra-ventana.png")):
        c = abre(AL + a)
        for i in range(8): r, dx, dy = recorte(celda(c, i, 4, 512, 640), 2.17 / k, 2.17, (.5, 600 / 640)); P.append((n, r, dx, dy))
    # ---- los golpes: puño, patada y objeto roto ----
    H, T = junta(P, 1300); guarda(H, "levanta-01"); c = abre("efectos/impactos.png"); P = []
    for i in range(18): r, dx, dy = recorte(celda(c, i, 6), 116 * 1.6 / 512, 1.6, (.71, .46) if 5 < i < 12 else (.5, .5)); P.append((("puno", "patada", "roto")[i // 6], r, dx, dy))
    G, U = junta(P, 900); guarda(G, "golpes-01", 84); escribe("game/laminas.js", "levanta", "const V={" + ",".join(n + ":" + tabla(l) for n, l in {**T, **U}.items()) + "};")


def sin_carta(c):
    """La octava pose de Paco sin el papel: en el juego la carta planea hasta la vereda y ahí se recoge, y no puede estar en los dos lados. Tapa el papel con el
    negro del chaleco que tiene al lado, siguiendo el cuello; la mano y todo lo demás quedan como vinieron."""
    from PIL import ImageDraw, ImageFilter
    c = c.copy(); z = 4; M = Image.new("L", (c.width * z, c.height * z)); d = ImageDraw.Draw(M); q = [(322, 383), (361, 380), (398, 441), (393, 446), (349, 445), (317, 396)]
    d.polygon([(x * z, y * z) for x, y in q], fill=255); M = M.resize(c.size, Image.LANCZOS)
    P = Image.new("RGBA", c.size, "#2f2929"); e = ImageDraw.Draw(P); e.line([(338, 384), (371, 442)], fill="#453c3b", width=6); e.line([(352, 384), (384, 436)], fill="#0d0a0b", width=4); e.line([(324, 398), (352, 442)], fill="#0d0a0b", width=4)
    c.paste(P.filter(ImageFilter.GaussianBlur(.8)), (0, 0), M); return c


def jefes():
    """Nueve poses de Paco (la última es la octava sin la carta), ocho de cada jefe, tres de cada refuerzo y las dos de la sartén. Los pies, en (384, 600); de pie miden 480 px,
    que en el juego son 212 (Paco), 236 (los jefes) y 182 (los refuerzos): los mismos altos de antes, para que nada quede más cerca ni más lejos. La sartén es solo de la escena."""
    celda = lambda im, i: im.crop((i % 4 * 768, i // 4 * 640, i % 4 * 768 + 768, i // 4 * 640 + 640)); T = {}
    def lamina(nombre, lista, ancho):      # lista: (serie, celda, unidades de 480 px, densidad)
        P = [(s, *recorte(c, d * u / 480, d, (.5, 600 / 640))) for s, c, u, d in lista]; H, t = junta(P, ancho); guarda(H, nombre, 86); T.update(t)
    paco, emp, luc, gen = (abre("jefes/" + n + ".png") for n in ("paco", "emperador", "lucia", "gente")); L = [celda(paco, i) for i in range(8)]; L.append(sin_carta(L[7])); DJ = round(480 / 236, 3)
    lamina("paco-01", [("paco", c, 212, 2.17) for c in L], 1500)
    lamina("emperador-01", [("emperador", celda(emp, i), 236, DJ) for i in range(8)], 1500)
    lamina("lucia-01", [("lucia", celda(luc, i), 236, DJ) for i in range(8)], 1300)
    lamina("gente-01", [(("agente", "seguidora")[i // 3], celda(gen, i), 182, 2.17) for i in range(6)] + [("relevo", celda(gen, i), 236, DJ) for i in (6, 7)], 1500)
    escribe("game/jefes.js", "cuerpos", "const CUERPOS={" + ",".join(k + ":" + tabla(v) for k, v in T.items()) + "};")
    for n in ("alameda", "metro", "ramadas"):      # el fondo del cierre: la acción va arriba y a la derecha, y la interfaz encima de lo oscuro
        im = abre("narrativa/cierre-" + n + ".png").convert("RGB"); im.resize((1600, round(im.height * 1600 / im.width)), Image.LANCZOS).save(A + "cierre-" + n + "-01.webp", quality=80, method=6); print("cierre-" + n, os.path.getsize(A + "cierre-" + n + "-01.webp") // 1024, "KB")


NUEVOS = {"soajane": dict(alto=482, objeto="guagua"), "papito": dict(alto=510, objeto="panal"), "abuela": dict(alto=492, objeto="plumas"), "fiera": dict(alto=500, objeto="gallina", pose=84, paso={3: 4})}      # `alto`: el del retrato en la selección, por tamaño de cabeza (la banda va de 470 a 530). `pose`: la calidad de su hoja de poder, si pesa de más. `paso`: cuántos px se corre un cuadro de la marcha para que la cara no salte


def corre_paso(q, corre):
    """Corre de lado un cuadro de la marcha dentro de su celda de 384 x 384 (tres por fila)."""
    p = f"{A}camina-{q}.webp"; m = np.array(Image.open(p).convert("RGBA"))
    for i, d in corre.items():
        y, x = i // 3 * 384, i % 3 * 384; c = m[y:y + 384, x:x + 384]; assert not c[:, -d:, 3].any(); c[:] = np.roll(c, d, 1)
    Image.fromarray(m).save(p, quality=90, method=6, alpha_quality=95)


def luchador(q):
    """Un luchador nuevo entero (B159). Lo que no sale solo: sus marcas en `herramientas/cuerpo.py` (MARCAS, CINTURA), sus puños en `game/cuerpos.js` (MANOS, APOYO)
    y su línea en `atlas`, `offsets`, `PASOS`, `PUNO`, `CASCO`, `LAMINA` y la voz de `demo.js`. La receta, paso a paso, en plan/LUCHADORES.md."""
    import re, shutil, subprocess
    N = NUEVOS[q]; D = E + q + "/"; correr = lambda *a: subprocess.run([sys.executable, *a], cwd=RAIZ, check=True)
    correr("herramientas/hoja.py", "convertir", q)
    for a, b in (("arena-", "combate-"), ("camina-", "camina-")): shutil.move(D + a + q + ".webp", A + b + q + ".webp")
    for f in ("caminar.gif", "vista.png"): os.path.exists(D + f) and os.remove(D + f)
    print(open(D + "cajas.txt").read()); os.remove(D + "cajas.txt")
    correr("herramientas/cuerpo.py", "--piezas", q, "01")
    if N.get("paso"): corre_paso(q, N["paso"])
    r = Image.open(D + "retrato.png").convert("RGBA"); r = r.crop(r.getchannel("A").point(lambda v: 255 if v > 6 else 0).getbbox()); h = round(N["alto"] * 1.512); k = h / r.height; p = reduce_(r, k)
    guarda(p, "p-" + q); print(f'  w:{round(p.width / 1.512)}, h:{N["alto"]}')
    guarda(reduce_(Image.open(D + "cara.png").convert("RGBA"), 200 / 800), "f-" + q, 90)
    Image.open(D + "nota.png").convert("RGBA").resize((793, 496), Image.LANCZOS).save(f"{A}vispera/nota-{q}.webp", quality=88, method=6)
    g = Image.open(D + "gestos.png").convert("RGB")
    for i in range(4): guarda(g.crop((i * 512, 0, i * 512 + 512, 512)).resize((192, 192), Image.LANCZOS).crop((0, 0, 192, 163)), f"gestos/{q}-{i + 1}-01", 90)
    marcas = lambda archivo, marca, objeto: json.loads(re.sub(r"(\w+):", r'"\1":', re.search(rf"/\*{marca}\*/const \w+=(.*?);?/\*fin\*/", open(os.path.join(RAIZ, archivo), encoding="utf-8").read(), re.S)[1].rstrip(";")))
    H, t = hoja(abre(q + "/poder.png"), (4, 2), (768, 640), (384, 600), 440 / 177, 2.17, range(8), 1700); guarda(H, f"pose-{q}-01", N.get("pose", 88)); P = marcas("game/laminas.js", "poses", "P"); P[q] = t
    escribe("game/laminas.js", "poses", "const P={" + ",".join(k + ":" + tabla(v) for k, v in P.items()) + "};")
    O = OBJETOS[N["objeto"]](q); H, T = junta(O, 1100); guarda(H, f"objeto-{q}-01"); print(H.size, {k: len(v) for k, v in T.items()})
    V = json.loads(re.search(r"/\*voces\*/const VOCES=(.*?);/\*fin\*/", open(os.path.join(RAIZ, "game/historia.js"), encoding="utf-8").read(), re.S)[1]); V[q] = json.load(open(os.path.join(AQUI, "voces", q + ".json"))); assert len(V[q]) == 20
    escribe("game/historia.js", "voces", "const VOCES=" + json.dumps(V, ensure_ascii=False, separators=(",", ":")).replace("},", "},\n    ") + ";")
    escribe("game/nuevos.js", N["objeto"], "const " + N["objeto"].upper() + "={" + ",".join(k + ":" + tabla(v) for k, v in T.items()) + "};")


def _guagua(q):
    """La burbuja mide 74 unidades, como la que se probó. La estela viene a 2,5 px por unidad y se ancla en el centro de su aro, que es donde va la burbuja."""
    D = 2.2; o = abre(q + "/objeto.png"); e = abre(q + "/poder-efecto.png"); c = lambda im, i, w, h: im.crop((i % 4 * w, i // 4 * h, i % 4 * w + w, i // 4 * h + h)); k = 74 / 416; L = []
    for i in range(6): L.append(("burbuja", *recorte(c(o, i, 512, 512), k * D, D)))
    for i, n in ((6, "sentada"), (7, "gatea")): L.append((n, *recorte(c(o, i, 512, 512), 62 / 411 * D, D, (.5, 455 / 512))))
    for i, (x, y) in enumerate(((225, 444), (339, 419), (523, 398), (705, 425), (765, 448), (744, 453), (695, 450), (621, 474))): L.append(("estela", *recorte(c(e, i, 1024, 640), D / 2.5, D, (x / 1024, y / 640))))
    return L


def _panal(q):
    """El pañal mide 44 unidades en el aire, algo más que en la mano. En las cuatro del vuelo gira el pañal y no su olor: se ancla en el centro del pañal. La nube, 150 de ancho.
    La estela viene a 2,5 px por unidad y se ancla en su punta, que es donde va el pañal. Del suelo solo se usan las burbujas: el borde de lo que pega lo dibuja el juego."""
    D = 2.2; o = abre(q + "/objeto.png"); e = abre(q + "/poder-efecto.png"); c = lambda im, i, w, h: im.crop((i % 4 * w, i // 4 * h, i % 4 * w + w, i // 4 * h + h)); k = 44 / 270; L = []
    for i, (x, y) in enumerate(((305, 300), (262, 275), (285, 285), (278, 275))): L.append(("vuelo", *recorte(c(o, i, 512, 512), k * D, D, (x / 512, y / 512))))
    L.append(("abre", *recorte(c(o, 4, 512, 512), 84 / 423 * D, D, (256 / 512, 400 / 512))))
    for i, y in ((5, 338), (6, 406), (7, 355)): L.append(("nube", *recorte(c(o, i, 512, 512), 150 / 435 * D, D, (.49, y / 512))))
    for i, (x, y) in enumerate(((232, 260), (322, 244), (454, 312), (604, 470))): L.append(("estela", *recorte(c(e, i, 1024, 640), D / 2.5, D, (x / 1024, y / 640))))
    for i, y in ((5, 532), (6, 532), (7, 532)): h = c(e, i, 1024, 640); h.paste((0, 0, 0, 0), (0, y, 1024, 640)); L.append(("gotas", *recorte(h, D / 2.5, D, (678 / 1024, 580 / 640))))
    return L


def _plumas(q):
    """La pluma mide 62 unidades de punta a punta. Las cuatro primeras son un giro de media vuelta, ancladas en el medio del cañón; la quinta se dobla contra el zombie y las otras tres son las que caen.
    De la hoja del efecto sale una estela por carril (cuadro 5) y sus estrellas (cuadros 6 a 8), cada una en su franja: así cada pluma lleva la suya. El quinto carril viene cortado por el borde y usa el cuarto."""
    D = 2.2; o = abre(q + "/objeto.png"); e = abre(q + "/poder-efecto.png"); c = lambda im, i, w, h: im.crop((i % 4 * w, i // 4 * h, i % 4 * w + w, i // 4 * h + h)); k = 62 / 540; L = []
    for i, z in ((0, 1.1), (1, .93), (2, 1.08), (3, .93)): L.append(("vuelo", *recorte(c(o, i, 512, 512), k * z * D, D)))
    L.append(("dobla", *recorte(c(o, 4, 512, 512), k * D, D)))
    for i in (5, 6, 7): L.append(("cae", *recorte(c(o, i, 512, 512), 66 / 440 * D, D)))
    cortes = (240, 325, 402, 484, 562)
    for i, n in ((4, "estela"), (5, "chispa"), (6, "chispa"), (7, "chispa")):
        for j in range(4):
            if n == "chispa" and j not in (0, 2): continue
            h = c(e, i, 1024, 640); h = h.crop((0, cortes[j], 1024, cortes[j + 1])); b = h.getchannel("A").point(lambda v: 255 if v > 24 else 0).getbbox(); h = h.crop(b)
            L.append((n, *recorte(h, 1 / 2.5 * D, D, (.86, .5) if n == "estela" else (.5, .5))))
    return L


def _gallina(q):
    """La gallina mide 45 unidades parada, como en los brazos de La Fiera, y algo más en el aire para que se lea. `vuelta` ya viene mirando a la izquierda. Parada se ancla en las patas.
    De la hoja del efecto salen las estelas, ancladas en la punta que va pegada a la gallina, y las tres estrellas del picotazo."""
    D = 2.2; o = abre(q + "/objeto.png"); e = abre(q + "/poder-efecto.png"); g = abre(q + "/gallina.png"); c = lambda im, i, w, h: im.crop((i % 4 * w, i // 4 * h, i % 4 * w + w, i // 4 * h + h)); k = .145; L = []
    for i in range(4): L.append(("vuelo", *recorte(c(o, i, 512, 512), k * D, D)))
    L.append(("patas", *recorte(c(o, 4, 512, 512), k * D, D))); L.append(("pico", *recorte(c(o, 5, 512, 512), k * D, D, (.5, 420 / 512))))
    for i in (6, 7): L.append(("vuelta", *recorte(c(o, i, 512, 512), k * D, D)))
    for i in range(4): L.append(("espera", *recorte(c(g, i, 512, 512), 45 / 394 * D, D, (.5, 490 / 512))))
    for i, x, n in ((1, 469, "estela"), (2, 679, "estela"), (7, 336, "regreso"), (6, 637, "regreso")): L.append((n, *recorte(c(e, i, 1024, 640), D / 2.5, D, (x / 1024, 352 / 640))))
    for i, x, y in ((3, 860, 304), (4, 868, 276), (5, 870, 316)): h = c(e, i, 1024, 640).crop((x - 112, y - 112, x + 112, y + 112)); L.append(("golpe", *recorte(h, D / 2.5, D)))
    return L


OBJETOS = {"guagua": _guagua, "panal": _panal, "plumas": _plumas, "gallina": _gallina}


if __name__ == "__main__":
    if sys.argv[1:2] == ["poderes"]: poderes()
    elif sys.argv[1:2] == ["intro"]: intro()
    elif sys.argv[1:2] == ["seleccion"]: seleccion()
    elif sys.argv[1:2] == ["patrio"]: patrio()
    elif sys.argv[1:2] == ["historia"]: historia()
    elif sys.argv[1:2] == ["calle"]: calle()
    elif sys.argv[1:2] == ["jefes"]: jefes()
    elif sys.argv[1:2] == ["luchador"]: luchador(sys.argv[2])
    else: print(__doc__)
