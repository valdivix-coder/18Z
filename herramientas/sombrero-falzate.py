#!/usr/bin/env python3
"""El sombrero de Falzate, pintado sobre su dibujo.

POR QUE VIVE AQUI Y NO EN UN DIRECTORIO TEMPORAL: es la unica forma de
volver a generar `p-falzate.webp` si hay que corregirlo. El dibujo del
cuerpo es de Simon; esto solo le anade el sombrero, que es el rasgo que
faltaba.

EL MODELO: copa alta y redondeada con ala ancha, al estilo del cantante
de Jamiroquai, en verde lima. No es un adorno al azar — Falzate ya
llevaba el verde lima en su ficha (`#a8d746`) y en el alien de la
polera, asi que el sombrero cierra su paleta en vez de pelearse con
ella.

LO QUE NO SE TOCA: la cara. Los rasgos son de la lamina original y el
parecido es innegociable en este proyecto; el ala se apoya POR ENCIMA
de la ceja, con el pelo asomando por los lados, y la unica huella que
deja sobre el rostro es la sombra proyectada.

    python3 herramientas/sombrero-falzate.py base.webp salida.webp
"""
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
import os, sys

S = 4                 # supermuestreo
SUBE = 96             # cuanto crece el lienzo por arriba (copa alta)
ALA_Y = 46            # la linea del ala, en coordenadas del dibujo base
CX = 251              # centro de la cabeza, medido sobre la lamina

LIMA      = (159, 212, 58)
LIMA_CLARA= (206, 247, 110)
LIMA_OSC  = (74, 109, 22)
SOMBRA    = (40, 58, 14)


def pinta(base, destino):
    src = Image.open(base).convert("RGBA")
    W, H = src.size
    out = Image.new("RGBA", (W, H + SUBE), (0, 0, 0, 0))
    out.alpha_composite(src, (0, SUBE))

    def e(x, y):
        return (x * S, (y + SUBE) * S)

    cap = Image.new("RGBA", (W * S, (H + SUBE) * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(cap)

    # ---------------- la copa ----------------
    # Alta y REDONDEADA, no un cilindro con tapa: el primer intento salio
    # con la copa recta y un ovalo claro arriba, y se leia como sombrero
    # de San Patricio. Y el ala bajo de 92 a 70 de medio ancho —184 px de
    # ala sobre una cabeza de 114 es un sombrero de huaso, no el del
    # cantante—.
    ALTO, ab, aa = 92, 44, 40
    top = ALA_Y - ALTO
    # El cuerpo recto arranca donde la cupula ya alcanzo su ancho
    # maximo (top+32). Arrancando antes, las esquinas del rectangulo
    # asomaban por fuera de la elipse y dejaban dos escalones en los
    # hombros de la copa.
    d.rounded_rectangle([e(CX - aa, top + 30), e(CX + aa, ALA_Y + 4)],
                        radius=4 * S, fill=LIMA)
    d.ellipse([e(CX - aa, top), e(CX + aa, top + 64)], fill=LIMA)

    # VOLUMEN. Los dos tramos —la cupula y el cuerpo recto— comparten
    # la MISMA funcion de color. Con dos gradientes parecidos pero
    # distintos quedaba un parche de luz con canto vivo justo donde se
    # tocaban, y parecia un recorte.
    def tono(t):
        k = max(0.0, 1 - abs(t - 0.30) * 2.4)
        c = tuple(int(LIMA[j] + (LIMA_CLARA[j] - LIMA[j]) * k * .85) for j in range(3))
        if t > 0.70:
            f = (t - 0.70) / 0.30
            c = tuple(int(c[j] + (LIMA_OSC[j] - c[j]) * f * .9) for j in range(3))
        return c + (255,)

    JUNTA = top + 30
    for i in range(aa * 2):
        x = CX - aa + i
        t = i / (aa * 2)
        dy = (1 - (2 * t - 1) ** 2) ** .5
        d.line([e(x, top + 32 - 32 * dy), e(x, JUNTA)], fill=tono(t), width=S)
        d.line([e(x, JUNTA), e(x, ALA_Y + 3)], fill=tono(t), width=S)

    # y la base de la copa se hunde: es lo que la apoya en el ala
    d.ellipse([e(CX - aa, ALA_Y - 16), e(CX + aa, ALA_Y + 8)], fill=LIMA_OSC)
    d.ellipse([e(CX - aa + 2, ALA_Y - 18), e(CX + aa - 2, ALA_Y + 3)], fill=LIMA)

    # ---------------- la cinta ----------------
    d.rectangle([e(CX - ab + 2, ALA_Y - 15), e(CX + ab - 2, ALA_Y)], fill=SOMBRA)
    d.line([e(CX - ab + 2, ALA_Y - 15), e(CX + ab - 2, ALA_Y - 15)],
           fill=LIMA_CLARA + (255,), width=S)

    # ---------------- el ala ----------------
    AW, AH = 70, 15
    d.ellipse([e(CX - AW, ALA_Y - AH), e(CX + AW, ALA_Y + AH)], fill=SOMBRA)
    d.ellipse([e(CX - AW + 3, ALA_Y - AH - 5), e(CX + AW - 3, ALA_Y + AH - 7)], fill=LIMA)
    # El GROSOR del ala sale de dos elipses, la oscura abajo y la clara
    # cinco pixeles mas arriba. El intento anterior le puso dos elipses
    # oscuras en las puntas para que «cayeran» y se leian como dos orejas
    # verdes pegadas a los lados — peor que el disco plano que venia a
    # arreglar.
    d.arc([e(CX - AW + 3, ALA_Y - AH - 5), e(CX + AW - 3, ALA_Y + AH - 7)], 185, 355,
          fill=LIMA_CLARA + (255,), width=2 * S)

    cap = cap.resize((W, H + SUBE), Image.LANCZOS)

    # ---------------- el pelo del fieltro ----------------
    # Rayas verticales cortas DENTRO de la copa, no puas en el contorno.
    # El primer intento dibujo pelusa en toda la silueta y se veia como
    # pasto recortado: lo que da fieltro es la veta, no el borde.
    rnd = np.random.default_rng(1809)
    veta = Image.new("RGBA", (W * S, (H + SUBE) * S), (0, 0, 0, 0))
    dv = ImageDraw.Draw(veta)
    for _ in range(900):
        x = CX - aa + rnd.random() * (aa * 2)
        y = top + 4 + rnd.random() * (ALTO - 4)
        largo = 2 + rnd.random() * 7
        cl = LIMA_CLARA if rnd.random() < .5 else LIMA_OSC
        dv.line([e(x, y), e(x, y + largo)], fill=cl + (46,), width=max(1, int(S * .7)))
    veta = veta.resize((W, H + SUBE), Image.LANCZOS)
    # solo dentro del sombrero
    mv = np.minimum(np.array(veta)[:, :, 3], (np.array(cap)[:, :, 3] > 100) * 255)
    veta.putalpha(Image.fromarray(mv.astype(np.uint8)))

    # grano fino sobre el conjunto
    arr = np.array(cap).astype(np.int16)
    g = rnd.normal(0, 5, (H + SUBE, W, 1))
    arr[:, :, :3] = np.clip(arr[:, :, :3] + g * (arr[:, :, 3:4] > 0), 0, 255)
    cap = Image.fromarray(arr.astype(np.uint8))
    cap = cap.filter(ImageFilter.GaussianBlur(0.5))
    pel = veta

    # ---------------- sombra sobre la frente ----------------
    som = Image.new("RGBA", (W, H + SUBE), (0, 0, 0, 0))
    ds = ImageDraw.Draw(som)
    ds.ellipse([(CX - AW + 10, ALA_Y + SUBE), (CX + AW - 10, ALA_Y + SUBE + 28)],
               fill=(0, 0, 0, 180))
    som = som.filter(ImageFilter.GaussianBlur(6))
    m = (np.array(out)[:, :, 3] > 20).astype(np.uint8) * 255
    som.putalpha(Image.fromarray(np.minimum(np.array(som)[:, :, 3], m)))

    out.alpha_composite(som)
    out.alpha_composite(cap)
    out.alpha_composite(pel)

    # recortar a la tinta: el repositorio exige el dibujo pegado a su caja
    a = np.array(out)
    al = a[:, :, 3] > 40
    ys2, xs2 = np.where(al)
    out = out.crop((xs2.min(), ys2.min(), xs2.max() + 1, ys2.max() + 1))
    out.save(destino, "WEBP", quality=92, method=6)
    return out.size


if __name__ == "__main__":
    base = sys.argv[1] if len(sys.argv) > 1 else "assets/p-falzate.webp"
    dest = sys.argv[2] if len(sys.argv) > 2 else "assets/p-falzate.webp"
    print(pinta(base, dest))
