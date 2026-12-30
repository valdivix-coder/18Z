#!/usr/bin/env python3
"""Separa a cada luchador en TORSO SIN BRAZOS y BRAZO, para que las armas se tomen con las manos de verdad.

Parte de la pose del puño del atlas (`assets/combate-<id>.webp`, cuadro 4): ahi el brazo de adelante esta estirado y limpio.
 1. Borra el brazo de adelante desde la costura del hombro.
 2. Borra el de atras, que cruza el pecho, y reconstruye lo que tapaba ESPEJANDO la otra mitad del torso, fila por fila.
 3. Guarda el brazo recto aparte. El juego lo dobla en el codo (cinematica inversa) y lo usa para los dos lados.

    python3 herramientas/cuerpo.py           # todos → assets/cuerpo-<id>.webp  y  game/cuerpos.js
    python3 herramientas/cuerpo.py --ver x.png    # ademas, una lamina para mirarlos

Los puntos de MARCAS estan en pixeles del recuadro de esa pose. Un luchador nuevo necesita su entrada: contorno del brazo de
atras, borde del costado que queda a la vista, eje del cuerpo, hombros y centro del puño.
"""
import json, re, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
R = Path(__file__).resolve().parent.parent
MARCAS = {
    "falzate": dict(eje=142, atras=[(85,77),(67,85),(52,109),(45,125),(51,151),(68,154),(91,147),(106,128),(122,116),(121,98),(110,94),(100,98),(92,109),(85,99)], borde=[(84,75),(82,91),(82,112),(83,141)], hombro=[(85,92),(184,90)],costura=183,sisa=114,puno=(286,83),r=21),
 "elboris": dict(eje=142, atras=[(94,70),(80,74),(69,89),(55,101),(48,125),(50,146),(65,151),(82,149),(94,139),(103,128),(113,122),(126,125),(134,112),(133,98),(120,90),(107,94),(101,104),(99,88)],
   borde=[(91,73),(85,84),(86,102),(90,122),(93,139)], hombro=[(89,89),(190,86)], costura=184, sisa=112, puno=(299,84), r=21),
 "eltono": dict(eje=136, atras=[(84,72),(75,77),(70,92),(64,110),(53,118),(50,135),(54,150),(68,153),(89,147),(98,139),(107,129),(119,124),(129,112),(128,96),(112,90),(101,97),(97,107),(93,104),(91,90),(88,77)],
   borde=[(82,75),(80,92),(84,116),(89,136),(90,146)], hombro=[(86,92),(188,88)], costura=182, sisa=110, puno=(287,82), r=20),
 "lamami": dict(eje=143, atras=[(79,69),(67,75),(60,90),(52,103),(44,118),(41,135),(48,151),(62,157),(80,153),(92,147),(98,135),(105,127),(115,119),(121,106),(117,95),(104,91),(95,97),(91,106),(89,97),(86,86),(82,74)],
   borde=[(76,72),(74,92),(77,115),(77,134),(72,152)], hombro=[(82,91),(185,89)], costura=178, sisa=115, puno=(275,83), r=22),
 "lamon": dict(eje=132, pelo=True, atras=[(96,64),(107,68),(111,79),(119,83),(123,92),(123,105),(114,109),(103,113),(93,125),(80,132),(68,132),(57,123),(59,107),(69,89),(77,75),(86,66)],
   borde=[(106,74),(101,86),(99,96),(101,106),(106,120)], hombro=[(98,80),(166,75)], costura=162, sisa=90, puno=(279,72), r=16),
 "tiaevelyn": dict(eje=116, tapa=(130,80,148,96), atras=[(68,70),(58,77),(57,92),(50,105),(42,118),(39,130),(44,145),(58,148),(78,142),(88,133),(91,122),(101,116),(109,104),(108,91),(96,85),(85,91),(79,101),(76,104),(75,96),(74,84),(72,74)],
   borde=[(66,74),(64,92),(69,112),(75,132),(76,140)], hombro=[(71,90),(158,86)], costura=151, sisa=102, puno=(257,80), r=17),
 "pedrito": dict(eje=153, atras=[(99,60),(89,69),(84,84),(74,96),(64,110),(57,125),(58,141),(68,149),(91,148),(100,141),(106,129),(117,123),(131,119),(139,106),(135,91),(122,86),(111,91),(106,100),(106,90),(108,78),(104,65)],
   borde=[(96,65),(92,82),(94,105),(98,128),(97,147)], hombro=[(102,84),(206,80)], costura=200, sisa=104, puno=(313,73), r=21),
 "tatan": dict(eje=148, atras=[(86,72),(75,79),(70,93),(64,100),(60,112),(50,125),(47,142),(52,155),(66,160),(85,157),(99,149),(107,137),(121,129),(131,123),(135,108),(131,96),(114,93),(103,101),(100,108),(99,97),(96,84),(90,75)],
   borde=[(84,76),(80,94),(86,118),(91,139),(93,151)], hombro=[(90,94),(197,89)], costura=191, sisa=115, puno=(291,83), r=21),
 "soajane": dict(eje=148, atras=[(98,65),(82,76),(71,92),(60,105),(53,118),(50,130),(55,144),(66,153),(81,153),(96,158),(112,162),(125,161),(132,149),(131,136),(123,128),(110,130),(102,136),(94,128),(95,118),(104,108),(110,99),(110,88),(105,74)],
   borde=[(101,70),(101,88),(99,108),(98,122),(97,136),(89,152),(84,163)], hombro=[(98,88),(192,84)], costura=187, sisa=106, puno=(297,71), r=21),
 "papito": dict(eje=135, espejo=147, atras=[(78,74),(63,76),(55,92),(43,108),(37,125),(30,138),(34,150),(48,159),(60,161),(74,157),(84,159),(97,161),(107,156),(112,146),(109,135),(100,129),(90,131),(80,137),(74,132),(80,121),(86,109),(87,94),(84,80)],
   borde=[(78,74),(81,90),(80,108),(76,126),(69,142),(61,161)], hombro=[(78,88),(174,82)], costura=168, sisa=104, puno=(268,72), r=20),
 "abuela": dict(eje=138, espejo=149, atras=[(98,80),(84,82),(72,93),(63,104),(55,114),(48,127),(49,141),(58,150),(70,157),(84,157),(94,154),(104,158),(118,161),(127,154),(130,140),(126,131),(113,130),(103,137),(92,131),(94,121),(103,110),(110,99),(110,88)],
   borde=[(84,84),(92,98),(98,114),(100,130),(97,146),(90,160)], capa=[(76,86),(69,104),(66,122),(66,140),(66,160)], lado=[(176,100),(178,112),(172,128),(167,150),(172,162)], hombro=[(81,92),(182,85)], costura=177, sisa=107, puno=(277,77), r=21),
 "fiera": dict(eje=142, espejo=150, calca=(98, 126, 135, 160, 0, -36), atras=[(106,74),(95,75),(88,88),(81,94),(73,105),(62,112),(56,124),(58,141),(68,151),(84,152),(98,155),(112,158),(126,158),(133,148),(134,138),(127,130),(118,131),(108,138),(100,133),(97,127),(99,117),(109,110),(115,100),(116,88),(113,78)],
   borde=[(98,76),(101,95),(103,118),(103,136),(98,152),(100,162)], hombro=[(95,92),(188,86)], costura=183, sisa=104, puno=(283,79), r=20),
}
TINTA = np.array([14, 10, 16, 255], np.uint8)


def atlas():
    s = (R / "demo.js").read_text(encoding="utf-8")
    return {m[0]: json.loads(m[1]) for m in re.findall(r"^    (\w+):(\[\[.*?\]\])", s, re.M)}


def mascara(tam, pts, K=4):
    m = Image.new("L", (tam[0]*K, tam[1]*K)); ImageDraw.Draw(m).polygon([(x*K+K/2, y*K+K/2) for x, y in pts], fill=255)
    return np.array(m.resize(tam, Image.LANCZOS)).astype(float)/255


def borde_en(pts, y):
    ys = [p[1] for p in pts]; return float(np.interp(y, ys, [p[0] for p in pts]))


def separa(h, caja):
    m = MARCAS[h]; x, y, w, H = caja
    a = np.array(Image.open(R / f"assets/combate-{h}.webp").convert("RGBA").crop((x, y, x+w, y+H))).astype(float)
    brazo = a.copy(); t = a.copy(); yy, xx = np.mgrid[0:H, 0:w]
    (nx, ny), (fx, fy), (px, py), r = *m["hombro"], m["puno"], m["r"]
    # --- el brazo: un circulo en el hombro y todo lo que sigue hacia la mano
    zona = ((xx-fx)**2+(yy-fy)**2 <= r*r) | ((xx >= fx) & (yy > fy-r-14) & (yy < fy+r+14))
    brazo[~zona] = 0
    # --- torso sin el brazo de adelante: la sisa es una curva entre el hombro y la axila
    alto = np.where(a[:, m["costura"], 3] > 120)[0]; arriba = alto[alto > 40][0]
    curva = m["costura"] + 5*np.sin(np.clip((yy-arriba)/(m["sisa"]-arriba), 0, 1)*np.pi)
    fuera = (xx > curva) & (yy < m["sisa"]+3) & (yy > 45)
    t[fuera] = 0
    linea = np.abs(xx-curva) < 1.6; t[linea & (yy >= arriba) & (yy <= m["sisa"]) & (a[..., 3] > 120)] = TINTA
    # --- torso sin el brazo de atras
    esp = m.get("espejo", m["eje"])                # desde donde se copia el costado sano: con la camisa a la vista conviene correrlo
    P = mascara((w, H), m["atras"]); base = t.copy(); t[..., 3] *= 1-P; ders = {}
    for j in range(40, H):                       # el costado sano, fila por fila; suavizado, para que lo espejado no quede con dientes
        q = np.where(base[j, esp:, 3] > 120)[0]
        if len(q): k = np.where(np.diff(q) > 3)[0]; ders[j] = esp+(q[k[0]] if len(k) else q[-1])
    js = np.array(sorted(ders)); liso = dict(zip(js, ndimage.gaussian_filter1d(np.array([ders[j] for j in js], float), 4)))
    for j in range(int(min(p[1] for p in m["atras"])), int(max(p[1] for p in m["atras"]))+1):
        izq = borde_en(m["borde"], j); llenos = np.where(base[j, esp:, 3] > 120)[0]
        if j < m["borde"][0][1] or not len(llenos): continue
        der = min(liso[j], ders[j], borde_en(m["lado"], j) if m.get("lado") else 999)      # `lado`: hasta donde llega el tronco, si detras asoma la capa
        if j <= m["borde"][-1][1]+2:
            for i in range(int(izq)-14, esp):
                k = P[j, i]
                if k <= 0: continue
                if i < izq-2:
                    continue
                s = esp+(esp-i)*(der-esp)/(esp-izq); s0 = int(min(der-1, s)); u = min(der-1, s)-s0; c = base[j, s0]*(1-u)+base[j, min(w-1, s0+1)]*u
                if m.get("tapa") and m["tapa"][0] <= s0 <= m["tapa"][2] and m["tapa"][1] <= j <= m["tapa"][3]: c = base[m["tapa"][3]+6, s0].copy()
                if i < izq+.6: c = TINTA.astype(float)
                c[3] = 255; t[j, i] = c*k + np.concatenate([t[j, i, :3], [255]])*(1-k)
    # La Mon: detras del brazo sigue el pelo; se teje con mechones del propio dibujo, corridos en diagonal
    if m.get("pelo"):
        for j in range(H):
            for i in range(w):
                k = P[j, i]
                if k <= .02 or i > borde_en(m["borde"], j)-1 or j > 118+(i-52)*.25: continue
                for d in (34, 40, 46, 52, 28, 22, 58, 64):
                    o = base[min(H-1, max(0, j-d//2+8)), max(0, i-d)] if i-d > 0 else base[j, i]
                    if o[3] > 240 and P[min(H-1, max(0, j-d//2+8)), max(0, i-d)] < .01 and o[:3].sum() < 260: break
                else: o = np.array([30, 17, 27, 255.])
                t[j, i, :3] = o[:3]*k+t[j, i, :3]*(1-k); t[j, i, 3] = 255
    # La Fiera: el costado sano lleva la polera negra a la vista. Donde el puño tapaba la chaqueta se calca el cuero de mas arriba. `calca`: [x0, y0, x1, y1, dx, dy].
    if m.get("calca"):
        x0, y0, x1, y1, dx, dy = m["calca"]
        for j in range(y0, y1):
            for i in range(max(x0, int(borde_en(m["borde"], j))+2), x1):
                if P[j, i] > .02: k = P[j, i]; t[j, i, :3] = base[j+dy, i+dx, :3]*k+t[j, i, :3]*(1-k); t[j, i, 3] = 255
    # La Abuela: detras del brazo sigue la capa. Se baja desde el hombro con los pliegues de su propio ruedo, el que asoma mas abajo.
    if m.get("capa"):
        for j in range(m["capa"][0][1], m["capa"][-1][1]+1):
            x0, x1 = borde_en(m["capa"], j), borde_en(m["borde"], j)
            for i in range(int(x0)-1, int(x1)+1):
                k = P[j, i]
                if k <= .02: continue
                u = (i-x0)/max(1, x1-x0); c = base[172, int(66+np.clip(u, 0, 1)*18)].copy() if u > .05 else TINTA.astype(float); c[3] = 255
                t[j, i] = c if k > .5 or t[j, i, 3] < 40 else c*k+t[j, i]*(1-k)
    # fuera las motas: solo queda el pedazo grande de cada parte
    for q in (t, brazo):
        lab, n = ndimage.label(q[..., 3] > 40); g = np.bincount(lab.ravel()); g[0] = 0
        q[(lab != g.argmax()) & (lab > 0)] = 0
        q[(lab == 0) & (ndimage.binary_dilation(lab == g.argmax(), iterations=2) == 0)] = 0
    t = alisa(t, a, P, m); return a, np.clip(t, 0, 255).astype(np.uint8), np.clip(brazo, 0, 255).astype(np.uint8)


def alisa(t, a, P, m):
    """Los cortes de los hombros, como los habria dibujado una mano: contorno liso y parejo, no la huella de la tijera."""
    H, w = t.shape[:2]; llena = t[..., 3] > 120; lisa = ndimage.gaussian_filter(llena.astype(float), 3.4) > .5
    corte = ndimage.binary_dilation((P > .1) | ((a[..., 3] > 120) & ~llena), iterations=9); corte[:58] = False; corte[185:] = False
    if m.get("pelo"): corte[:, :96] = False
    nueva = np.where(corte, lisa, llena); idx = ndimage.distance_transform_edt(~(llena & ~corte | ndimage.binary_erosion(llena, iterations=4)), return_distances=False, return_indices=True)
    pon = nueva & (~llena | (corte & ~ndimage.binary_erosion(llena, iterations=4))); t[pon] = t[idx[0][pon], idx[1][pon]]; t[pon, 3] = 255; t[corte & ~nueva] = 0
    d = ndimage.distance_transform_edt(nueva); borde = nueva & corte & (d < 2.6); t[borde] = TINTA; suave = ndimage.gaussian_filter(nueva.astype(float), .7)
    fila = corte & (np.abs(suave-.5) < .5) & (d < 2); t[fila, 3] = np.minimum(t[fila, 3], 255*np.clip(suave[fila]*1.5, 0, 1)); return t


def recta(b, m):
    """El brazo, en dos piezas con su eje horizontal: hombro → codo y codo → puño. Cada una termina en un disco, asi al doblar el
    codo no se abre un hueco. Devuelve las imagenes, donde esta la articulacion en cada una, sus largos y el grueso del codo."""
    (fx, fy), (px, py), r = m["hombro"][1], m["puno"], m["r"]; H, w = b.shape[:2]
    cx = fx+(px-fx)*.5; col = np.where(b[:, int(cx), 3] > 120)[0]; cy, ro = (col[0]+col[-1])/2, (col[-1]-col[0]+1)/2      # el codo: el centro real de la manga
    im = Image.fromarray(np.dstack([b[..., :3], b[..., 3]])); o = []
    prem = np.array(im).astype(float); prem[..., :3] *= prem[..., 3:]/255
    def pieza(p0, p1, x0, x1):
        a = np.arctan2(p1[1]-p0[1], p1[0]-p0[0]); alto = 60; W = int(x1-x0)
        yy, xx = np.mgrid[0:alto, 0:W]; u, v = xx+x0, yy-alto/2
        X, Y = p0[0]+u*np.cos(a)-v*np.sin(a), p0[1]+u*np.sin(a)+v*np.cos(a)
        q = np.dstack([ndimage.map_coordinates(prem[..., k], [Y, X], order=1, cval=0) for k in range(4)]); return q, u, v
    pal = 23.; L1, L2 = float(np.hypot(cx-fx, cy-fy)), float(np.hypot(px-cx, py-cy)); k = (L2-pal)/L2; mx, my = cx+(px-cx)*k, cy+(py-cy)*k      # la muñeca
    q = np.where(b[:, int(mx), 3] > 120)[0]; rm = min(ro, (q[-1]-q[0]+1)/2)
    A, u, v = pieza((fx, fy), (cx, cy), -r-2, L1+ro+2); A *= np.clip(np.where(u > L1, ro+.5-np.hypot(u-L1, v), 1), 0, 1)[..., None]
    B, u, v = pieza((cx, cy), (px, py), -ro-2, L2-pal+rm+2); B *= np.clip(np.where(u < 0, ro+.5-np.hypot(u, v), np.where(u > L2-pal, L2-pal+2.5-u, 1)), 0, 1)[..., None]
    C, u, v = pieza((mx, my), (px, py), -rm-2, w-mx); C *= np.clip(np.where(u < 0, rm+.5-np.hypot(u, v), 1), 0, 1)[..., None]
    def listo(q):
        q = q.copy(); a = np.maximum(q[..., 3:], 1e-3); q[..., :3] = q[..., :3]*255/a; q[q[..., 3] < 3] = 0; return np.clip(q, 0, 255).astype(np.uint8)
    return listo(A), listo(B), listo(C), [r+2, ro+2, rm+2], [L1, L2-pal, pal], [ro, rm]


def sin_tatuaje(q):
    """El faro va en UN brazo. En el otro, las dos pulseras: asi es el luchador en todos sus demas dibujos."""
    q = q.copy(); f = q.astype(float); piel = (f[..., 0] > 190) & (f[..., 0]-f[..., 2] > 45) & (f[..., 3] > 200); xs = np.where(piel.sum(0) > 8)[0]
    hondo = ndimage.binary_erosion(q[..., 3] > 200, iterations=5); lleno_ = []
    for x in range(xs[0]+3, xs[0]+44):
        ys = np.where(piel[:, x])[0]; rng = np.arange(ys[0], ys[-1]+1)
        for y in rng:
            if hondo[y, x] and not piel[y, x]: lleno_.append((y, x))
    mal = np.zeros(q.shape[:2], bool)
    for y, x in lleno_: mal[y, x] = True
    mal = ndimage.binary_dilation(mal, iterations=2) & hondo; idx = ndimage.distance_transform_edt(mal, return_distances=False, return_indices=True)
    q[mal] = q[idx[0][mal], idx[1][mal]]; s = np.dstack([ndimage.gaussian_filter(q[..., k].astype(float), 1.6) for k in range(3)]); q[mal, :3] = s[mal].astype(np.uint8)
    for x0 in (xs[0]+11, xs[0]+19):
        for x in range(x0, x0+5): q[ndimage.binary_erosion(q[..., 3] > 200, iterations=1)[:, x], x, :3] = (38, 32, 40)
    return q


# Caminando, el tronco va sobre las piernas de la marcha. `y`: a que altura se unen, en el dibujo del puño y en el de la marcha.
# La mano toma la pieza en un punto fijo de su celda (39, 31). Cuanto correr las de quien vino dibujado fuera de ese punto, y cuanto agrandarlas si vinieron mas chicas que las del elenco (38 x 34).
CALCE = {"soajane": (1, -1, 1), "papito": (1, -1, 1.07), "abuela": (0, -1, 1.09), "fiera": (0, -1, 1.09)}
# Opcional: cuanto correr el tronco y su ancho, si el calce medido no basta; o el centro de los ocho cuadros a mano, si el faldon de la chaqueta engaña a la medida (La Soa Jané: sigue a la cabeza de su marcha). `usa`: que cuadro de piernas reemplaza a otro cuando en ese la mano tapa la cadera.
CINTURA = {"falzate": (168,168,{3:7}), "elboris": (166, 169, {3: 7}), "eltono": (166, 168, {3: 7}), "lamami": (168, 171, {3: 7}), "lamon": (160, 164, {7: 3}), "tiaevelyn": (164, 167, {}), "pedrito": (166, 168, {}, -7, .8), "tatan": (166, 168, {3: 7}), "soajane": (168, 171, {3: 7}, [176, 176, 178, 179, 181, 181, 183, 183]), "papito": (164, 168, {3: 7}), "abuela": (166, 170, {3: 7}), "fiera": (162, 167, {3: 7})}


def marchas(h, manos, y, usa):
    """El centro y el medio ancho del cuerpo a la altura de la union, en los ocho cuadros. Las hojas salen de `camina-<id>`."""
    im = np.array(Image.open(R / f"assets/camina-{h}.webp").convert("RGBA")).astype(int); rosa = (im[..., 0] > 90) & (im[..., 0]-im[..., 1] > 60) & (im[..., 2] > im[..., 1]+15); im = im[..., 3]; SUELO = (366, 750); src = [0, 0, 1, 2, 3, 3, 4, 5]; o = []
    for n in range(8):
        i = src[usa.get(n, n)]; z = np.s_[SUELO[i//3]-354:SUELO[i//3], 384*(i % 3):384*(i % 3)+384]; c = (im[z] > 120) & ~(rosa[z] if MARCAS[h].get("capa") else False); x, fy = manos[usa.get(n, n)][:2]; f = c[y].copy()
        yy, xx = np.mgrid[0:354, 0:384]; f &= ~(np.hypot(xx-x, yy-fy) < 20)[y]; q = np.where(f)[0]; g = np.split(q, np.where(np.diff(q) > 2)[0]+1); q = max(g, key=len); o.append((float(q[0]+q[-1])/2, float(q[-1]-q[0])/2))
    return o


def talle(t, yT, eje, k):
    """El tronco de quien camina: desde los hombros hacia la cintura se angosta hasta calzar con las piernas de perfil."""
    H, w = t.shape[:2]; yy, xx = np.mgrid[0:H, 0:w]; u = np.clip((yy-84)/(yT-84), 0, 1); q = 1+(k-1)*(u*u*(3-2*u)); X = eje+(xx-eje)/q
    f = t.astype(float); f[..., :3] *= f[..., 3:]/255; o = np.dstack([ndimage.map_coordinates(f[..., i], [yy, X], order=1, cval=0) for i in range(4)]); al = np.maximum(o[..., 3:], 1e-3); o[..., :3] = o[..., :3]*255/al; o[o[..., 3] < 3] = 0
    return np.clip(o, 0, 255).astype(np.uint8)


def piezas(h, destino):
    """Empaqueta las cinco hojas de dirección de arte. No sustituye el atlas de respaldo."""
    import hoja
    base = R / "arte/entregas" / h
    at = Image.new("RGBA", (960, 532))
    # Cada celda conserva su pivote. No recortar por transparencia.
    def fila(archivo, columnas, filas, tam, y, x=0):
        origen = hoja.carga(base / archivo)
        w, alto = origen.width // columnas, origen.height // filas
        for i in range(filas * columnas):
            u, v = i % columnas * w, i // columnas * alto
            q = np.array(origen.crop((u, v, u+w, v+alto)))
            m = hoja.figura(q)
            if archivo.endswith("mochila.png"):
                m &= ~((q[:, :, 1] > 145) & (q[:, :, 0] < 90) & (q[:, :, 2] < 90))
            pieza = Image.fromarray(q)
            pieza.putalpha(Image.fromarray(m))
            dx, dy, z = CALCE.get(h, (0, 0, 1)) if archivo == "agarres.png" else (0, 0, 1)
            if z != 1:      # desde el pivote, sin salirse de su celda
                e = pieza.width/tam[0]; px, py = 39*e, 31*e; pieza = pieza.transform(pieza.size, Image.AFFINE, (1/z, 0, px-px/z, 0, 1/z, py-py/z), Image.BICUBIC)
            at.paste(pieza.resize(tam, Image.LANCZOS), (x+i*tam[0]+dx, y+dy))
    fila("torsos.png", 3, 1, (192, 180), 0)
    fila("bateo-piernas.png", 3, 1, (320, 228), 184)
    fila("brazos.png", 2, 2, (112, 56), 416)
    fila("agarres.png", 4, 2, (64, 64), 416, 448)
    fila("../objetos/mochila.png", 1, 1, (202, 180), 0, 580)
    at.save(destino, quality=95, method=6)


def main(ver=None):
    A = atlas(); datos = {}; L = []; js = R / "game/cuerpos.js"; fuente = js.read_text(encoding="utf-8")
    for h, m in MARCAS.items():
        caja = A[h][3]; a, t, b = separa(h, caja); w = caja[2]; H = min(caja[3], 214); t = t[:H]
        (nx, ny), (fx, fy) = m["hombro"]; up, fo, ma, ox, la, gr = recta(b, m); fo2 = sin_tatuaje(fo) if h == "elboris" else None
        yT, yM, usa, *aj = CINTURA[h]; manos = json.loads(re.search(h+r":\{m:(\[\[.*?\]\]),", fuente)[1]); ce = marchas(h, manos, yM, usa)
        esc = (354/caja[3]); fila = np.where(t[yT, :, 3] > 120)[0]; mitad = (fila[-1]-fila[0])/2*esc; k = max(.66, min(1, float(np.median([q[1] for q in ce]))/mitad+.02)); pies = aj.pop(0) if aj and isinstance(aj[0], list) else None; dx, k = (aj[0], aj[1]) if aj else (0, k); tm = talle(t, yT, (fila[0]+fila[-1])/2, k)
        P = [up, fo, ma]+([fo2] if fo2 is not None else []); an = max(q.shape[1] for q in P); hoja = Image.new("RGBA", (w*2+8+an, max(H, 64*len(P)))); hoja.paste(Image.fromarray(t), (0, 0)); hoja.paste(Image.fromarray(tm), (w+4+an+4, 0)); R_ = []
        for i, q in enumerate(P): hoja.paste(Image.fromarray(q), (w+4, i*64)); R_.append([w+4, i*64, q.shape[1], q.shape[0]])
        d = R / f"assets/cuerpo-{h}.webp"; hoja.save(d, quality=93, method=6); r1 = lambda v: [round(x, 1) for x in v]
        datos[h] = dict(torso=[w, H], talle=w+8+an, alto=R_[0], bajo=R_[1], cerca=R_[3] if fo2 is not None else R_[1], mano=R_[2], ox=r1(ox), largo=r1(la), grueso=r1(gr), hombros=[[nx, ny], [fx, fy]], eje=m["eje"],
                        une=[yT, yM, round(float(fila[0]+fila[-1])/2, 1)], pie=pies or r1([q[0]+dx for q in ce]), usa=[usa.get(n, n) for n in range(8)], caja=caja[2:])
        L.append((h, hoja, d.stat().st_size//1024)); print(h, "talle %.2f" % k, r1([q[1] for q in ce]), round(mitad))
    print({h: k for h, _, k in L})
    if fuente:
        s = fuente; i, j = s.index("/*<datos>*/")+11, s.index("/*</datos>*/")
        js.write_text(s[:i]+"{\n"+",\n".join(f"    {h}:{json.dumps(v, separators=(',', ':'))}" for h, v in datos.items())+"}"+s[j:], encoding="utf-8")
    if ver:
        W = Image.new("RGB", (3*1100, -(-len(MARCAS)//3)*330), "#9a9aac")
        for i, (h, o, _) in enumerate(L):
            o = o.resize((int(o.width*1.45), int(o.height*1.45)), 3); W.paste(o, ((i % 3)*1100, (i//3)*330+8), o)
        W.save(ver)


if __name__ == "__main__":
    if sys.argv[1:2] == ["--piezas"]:
        # python3 herramientas/cuerpo.py --piezas tatan 01
        h, version = sys.argv[2:]
        piezas(h, R / f"assets/piezas-{h}-{version}.webp")
    else:
        main(sys.argv[2] if len(sys.argv) > 2 else None)
