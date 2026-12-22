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
    P = mascara((w, H), m["atras"]); base = t.copy(); t[..., 3] *= 1-P
    for j in range(int(min(p[1] for p in m["atras"])), int(max(p[1] for p in m["atras"]))+1):
        izq = borde_en(m["borde"], j); llenos = np.where(base[j, m["eje"]:, 3] > 120)[0]
        if j < m["borde"][0][1] or not len(llenos): continue
        cortes = np.where(np.diff(llenos) > 3)[0]; der = m["eje"]+llenos[cortes[0]] if len(cortes) else m["eje"]+llenos[-1]
        if j <= m["borde"][-1][1]+2:
            for i in range(int(izq)-14, m["eje"]):
                k = P[j, i]
                if k <= 0: continue
                if i < izq-2:
                    continue
                s = m["eje"]+(m["eje"]-i)*(der-m["eje"])/(m["eje"]-izq); s0 = int(min(der-1, s)); c = base[j, s0].copy()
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
    # fuera las motas: solo queda el pedazo grande de cada parte
    for q in (t, brazo):
        lab, n = ndimage.label(q[..., 3] > 40); g = np.bincount(lab.ravel()); g[0] = 0
        q[(lab != g.argmax()) & (lab > 0)] = 0
        q[(lab == 0) & (ndimage.binary_dilation(lab == g.argmax(), iterations=2) == 0)] = 0
    return a, np.clip(t, 0, 255).astype(np.uint8), np.clip(brazo, 0, 255).astype(np.uint8)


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
    L1, L2 = float(np.hypot(cx-fx, cy-fy)), float(np.hypot(px-cx, py-cy))
    A, u, v = pieza((fx, fy), (cx, cy), -r-2, L1+ro+2); A *= np.clip(np.where(u > L1, ro+.5-np.hypot(u-L1, v), 1), 0, 1)[..., None]
    B, u, v = pieza((cx, cy), (px, py), -ro-2, w-cx); B *= np.clip(np.where(u < 0, ro+.5-np.hypot(u, v), 1), 0, 1)[..., None]
    def listo(q):
        q = q.copy(); a = np.maximum(q[..., 3:], 1e-3); q[..., :3] = q[..., :3]*255/a; q[q[..., 3] < 3] = 0; return np.clip(q, 0, 255).astype(np.uint8)
    return listo(A), listo(B), r+2, ro+2, L1, L2, ro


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


def main(ver=None):
    A = atlas(); datos = {}; L = []
    for h, m in MARCAS.items():
        caja = A[h][3]; a, t, b = separa(h, caja); w = caja[2]; H = min(caja[3], 214); t = t[:H]
        (nx, ny), (fx, fy) = m["hombro"]; up, fo, ux, vx, L1, L2, ro = recta(b, m); fo2 = sin_tatuaje(fo) if h == "elboris" else None
        P = [up, fo]+([fo2] if fo2 is not None else []); hoja = Image.new("RGBA", (w+4+max(q.shape[1] for q in P), H)); hoja.paste(Image.fromarray(t), (0, 0)); R_ = []
        for i, q in enumerate(P): hoja.paste(Image.fromarray(q), (w+4, i*64)); R_.append([w+4, i*64, q.shape[1], q.shape[0]])
        d = R / f"assets/cuerpo-{h}.webp"; hoja.save(d, quality=93, method=6)
        datos[h] = dict(torso=[w, H], alto=R_[0], bajo=R_[1], cerca=R_[2] if fo2 is not None else R_[1], ox=[ux, round(vx, 1)], largo=[round(L1, 1), round(L2, 1)], codo=round(ro, 1), hombros=[[nx, ny], [fx, fy]], eje=m["eje"], caja=caja[2:])
        L.append((h, hoja, d.stat().st_size//1024))
    print({h: k for h, _, k in L}); js = R / "game/cuerpos.js"
    if js.exists():
        s = js.read_text(encoding="utf-8"); i, j = s.index("/*<datos>*/")+11, s.index("/*</datos>*/")
        js.write_text(s[:i]+"{\n"+",\n".join(f"    {h}:{json.dumps(v, separators=(',', ':'))}" for h, v in datos.items())+"}"+s[j:], encoding="utf-8")
    if ver:
        W = Image.new("RGB", (4*640, 2*360), "#9a9aac")
        for i, (h, o, _) in enumerate(L):
            o = o.resize((int(o.width*1.45), int(o.height*1.45)), 3); W.paste(o, ((i % 4)*640, (i//4)*360+8), o)
        W.save(ver)


if __name__ == "__main__":
    main(sys.argv[2] if len(sys.argv) > 2 else None)
