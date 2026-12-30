#!/usr/bin/env python3
"""El guion gráfico del encargo 11: `guion.py <carpeta de cuadros de la entrega 2> <guion.jpg>`."""
import os, sys, textwrap
from PIL import Image, ImageDraw, ImageFont
RAIZ = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + "/../../../.."); L = lambda n: ImageFont.truetype(RAIZ + "/assets/dmsans-500.ttf", n); T = lambda n: ImageFont.truetype(RAIZ + "/assets/bungee.ttf", n)
A = [("1 · EL VOLANTÍN", [(12, "0 a 74", "El primer cuadro", "El volantín ya está encima y tironea del hilo. El sol cruza la ciudad."),
      (79, "75", "Se corta", "En el primer golpe de la canción, a 1,25 segundos."), (160, "76 a 191", "Cae planeando", "Una sola simulación desde aquí hasta el fondo del río."),
      (209, "192 a 239", "La cámara cae detrás", "Los techos se estiran hasta volverse el cielo del río. Sin corte."), (285, "240 a 324", "La protesta", "Puños, gritos, lienzos con viento, cuatro carteles y una olla. El papel pasa por delante."),
      (333, "325 a 449", "Toca, flota y se hunde", "Una punta toca y salpica. Se moja y el dibujo del agua lo va tapando.")]),
     ("2 · EL QUE TOMA AGUA", [(500, "450 a 524", "Tiene sed", "Se agacha. El cuello, la camisa y la cabeza son un solo dibujo que se dobla."), (563, "525 a 624", "Traga, y sale verde", "Cinco tragos. El agua cambia en 552 y su luz le pega en la cara."),
      (650, "625 a 699", "El ahogo", "Un solo plano. Tres arcadas, la mano tirando del cuello."), (712, "652 a 722", "El contagio sube", "De la garganta a la frente, por la piel."), (735, "723 a 749", "Gira la cabeza", "El giro lleva el arrastre de una cámara."), (770, "750 a 824", "Ya no es él", "Se le encienden los ojos en el golpe.")]),
     ("3 · LLEGA A LA ALAMEDA", [(900, "825 a 974", "La selfie", "Aquí van las banderas, con el sol y el flash encima."), (1010, "975 a 1049", "La Alameda", "Paneo y carteles intactos."), (1120, "1050 a 1149", "08:12", "El café. Los números de la hora corren."),
      (1250, "1200 a 1299", "20:15", "La prensa. Nadie mira a quien lleva la cámara."), (1390, "1350 a 1417", "21:03", "La mano que sujeta el micrófono."), (1433, "1418 a 1449", "El micrófono cae", "Golpea abajo, rebota y queda en el suelo.")]),
     ("4 · LOS DOCE", [(1512, "1500 a 1524", "Uno por pulso", "25 cuadros para cada uno, con el mismo tamaño y su nombre."), (1687, "1525 a 1799", "Cada uno con su gesto", "La cabeza se mueve entera. No se deforma ningún rasgo."), (1850, "1800 a 1912", "Frente al agua", "Plantan los pies en 1825 y 1850.")]),
     ("5 · EL AGUA ES EL TÍTULO", [(1935, "1913 a 1950", "La gota", "Igual que hoy: mismo camino, cuadro y sonido."), (2014, "1950 a 2024", "Todo se encoge", "La luz baja y las ondas se devuelven."), (2026, "2025 a 2027", "El golpe", "Tres cuadros como viñeta."),
      (2040, "2028 a 2045", "El agua revienta", "Nace de la poza y tapa el cuadro."), (2066, "2046 a 2081", "El agua es el título", "Las letras salen del mismo líquido."), (2088, "2082 a 2094", "EN EL", "Una sola pincelada."),
      (2098, "2092 a 2100", "18", "Cae con todo su peso, a compás."), (2145, "2122 a 2172", "La poza escurre", "Se va por abajo."), (2300, "2173 a 2324", "El reposo", "Termina igual que el menú.")])]
W, C, m = 1860, 3, 24; w = (W - m * (C + 1)) // C; h = round(w * 540 / 1280); caja = h + 176
filas = sum(-(-len(p) // C) for _, p in A); o = Image.new("RGB", (W, 120 + len(A) * 74 + filas * caja + 20), "#120a22"); d = ImageDraw.Draw(o)
d.text((m, 24), "GUION GRÁFICO", font=T(48), fill="#FFF6DC"); d.text((W - m, 40), "Encargo 11 · 38,75 segundos · los números son cuadros de la entrega 2", font=L(27), fill="#FFB45A", anchor="ra"); y = 112
for t, P in A:
    d.text((m, y + 12), t, font=T(34), fill="#B5F644"); y += 74
    for i, (f, r, n, q) in enumerate(P):
        x = m + i % C * (w + m); Y = y + i // C * caja; o.paste(Image.open(f"{sys.argv[1]}/{f + 1:06d}.jpg").resize((w, h), Image.LANCZOS), (x, Y)); d.text((x, Y + h + 8), n, font=L(31), fill="#FFF6DC"); d.text((x, Y + h + 46), "Cuadros " + r if " a " in r else "Cuadro " + r, font=L(23), fill="#FFB45A")
        for k, l in enumerate(textwrap.wrap(q, 46)[:3]): d.text((x, Y + h + 76 + 29 * k), l, font=L(24), fill="#D9CFE6")
    y += -(-len(P) // C) * caja
o.save(sys.argv[2], quality=86); print(o.size)
