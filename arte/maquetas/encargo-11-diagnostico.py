#!/usr/bin/env python3
"""Las láminas del encargo nº 11: `encargo-11-diagnostico.py <video de la intro> <carpeta>`. Una fila por problema, seis cuadros por fila, con su número."""
import os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont
RAIZ = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + "/../.."); L = lambda n: ImageFont.truetype(RAIZ + "/assets/dmsans-500.ttf", n); T = lambda n: ImageFont.truetype(RAIZ + "/assets/bungee.ttf", n)
# título, qué se ve, cuadros y, si hace falta mirar de cerca, el recorte en el lienzo de 1280 x 540
A = [("1 · EL VOLANTÍN SE QUEDA PEGADO A LA PANTALLA", "Entre 224 y 225 cambia todo el mundo y él sigue en el mismo lugar.", (150, 190, 212, 224, 225, 240), None),
     ("2 · EL SALTO AL TOCAR EL AGUA", "En 300 desaparecen de golpe el hilo, la sombra y el temblor del papel. Después cuelga quieto antes de hundirse.", (297, 299, 300, 303, 308, 318), (500, 226, 800, 426)),
     ("3 · EL OFICINISTA CAMBIA DE POSE, NO SE MUEVE", "Cuatro reemplazos de dibujo de un cuadro para otro: 675, 709, 728 y 748.", (674, 675, 708, 709, 727, 728), None),
     ("4 · FUNDIDOS QUE SE VEN DOBLES", "El parque se funde con la vereda, y una camisa con la otra.", (796, 802, 808, 814, 820, 826), None)]
B = [("5 · RECORTES QUE SE MECEN", "En las noticias solo se mueven el brazo del café, el vapor y el micrófono. El resto gira uno o dos grados sobre los pies.", (1056, 1130, 1214, 1290, 1386, 1404), None),
     ("6 · LOS LUCHADORES SON FOTOS QUIETAS", "Entra la franja y la cara no hace nada: entre 1700 y 1780 no se mueve.", (1512, 1524, 1548, 1670, 1700, 1780), None),
     ("7 · EL GRUPO ES UNA SOLA LÁMINA", "Aparecen ya puestos y nadie respira hasta que cae la gota.", (1799, 1800, 1825, 1850, 1900, 1920), None),
     ("8 · LA EXPLOSIÓN", "Un rayo quieto y el mismo dibujo de salpicadura, agrandado de .26 a 1.2.", (2016, 2022, 2025, 2031, 2037, 2043), None),
     ("9 · EL TÍTULO", "Nace por un recorte, y la segunda línea aparece fundida con la salpicadura que se va.", (2043, 2046, 2049, 2052, 2055, 2064), None)]
def saca(v, n, t): p = f"{t}/{n}.png"; os.path.exists(p) or subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{max(0, n / 60 - .002):.4f}", "-i", v, "-frames:v", "1", p], check=True); return Image.open(p).convert("RGB")
def hoja(v, filas, salida):
    t = tempfile.mkdtemp(); w = 400; F = []
    for ti, q, cu, rec in filas:
        im = [saca(v, n, t) for n in cu]; k = im[0].width / 1280; im = [i.crop([round(c * k) for c in rec]) if rec else i for i in im]; h = round(w * im[0].height / im[0].width); F.append((ti, q, cu, [i.resize((w, h), Image.LANCZOS) for i in im], h))
    o = Image.new("RGB", (6 * (w + 8) + 24, sum(f[4] + 100 for f in F) + 20), "#120a22"); d = ImageDraw.Draw(o); y = 14
    for ti, q, cu, im, h in F:
        d.text((16, y), ti, font=T(26), fill="#B5F644"); d.text((16, y + 34), q, font=L(24), fill="#FFF6DC")
        for i, (n, m) in enumerate(zip(cu, im)): x = 16 + i * (w + 8); o.paste(m, (x, y + 72)); d.rectangle([x, y + 72, x + 62, y + 98], fill="#120a22"); d.text((x + 6, y + 72), str(n), font=L(20), fill="#B5F644")
        y += h + 100
    o.save(salida, quality=84, method=6)
if __name__ == "__main__": hoja(sys.argv[1], A, sys.argv[2] + "/diagnostico-1.webp"); hoja(sys.argv[1], B, sys.argv[2] + "/diagnostico-2.webp")
