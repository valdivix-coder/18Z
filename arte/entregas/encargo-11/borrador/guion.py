#!/usr/bin/env python3
"""El guion gráfico del encargo 11: `guion.py <carpeta de cuadros del borrador> <guion.jpg>`."""
import os, sys, textwrap
from PIL import Image, ImageDraw, ImageFont
RAIZ = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + "/../../../.."); L = lambda n: ImageFont.truetype(RAIZ + "/assets/dmsans-500.ttf", n); T = lambda n: ImageFont.truetype(RAIZ + "/assets/bungee.ttf", n)
A = [("1 · EL VOLANTÍN", [(0, "0 a 74", "El primer cuadro", "El volantín ya está encima, tirando del hilo con dos tirones. La bandera flamea con el mismo viento."),
      (79, "75", "Se corta", "En el primer golpe de la canción, a 1,25 s. Antes era a 2,5 s."), (152, "76 a 191", "Cae planeando", "Una sola simulación desde aquí hasta el fondo del río."),
      (211, "192 a 239", "La cámara cae detrás", "El papel sale por abajo y la cámara baja de golpe tras él. Sin corte."), (300, "240 a 324", "El Mapocho corre", "El agua avanza hacia nosotros. La gente salta y levanta los puños."),
      (328, "325", "Toca con una punta", "Esa punta se frena y el resto se vuelca. La onda nace ahí."), (384, "326 a 449", "Flota, se moja y se hunde", "La corriente lo arrastra, se oscurece y se va por un borde.")]),
     ("2 · EL AGUA LLEGA A LA LLAVE", [(490, "450 a 524", "Tiene sed", "Se acerca y toma agua limpia."), (562, "525 a 599 · TOMA NUEVA", "Bajo la plaza", "El público ve venir el verde por la cañería. Él todavía no sabe."),
      (622, "600 a 674", "Traga", "Primer plano. El verde entra justo al volver a la llave."), (690, "675 a 699", "El susto", "Primero los ojos. Corte en el golpe, no reemplazo."),
      (723, "700 a 749", "El contagio avanza", "Nace en el cuello y sube por la cara. Es el mismo dibujo de principio a fin."), (768, "750 a 824", "Ya no es él", "Corte seco en el golpe. Se abren los ojos.")]),
     ("3 · LLEGA A LA ALAMEDA", [(880, "825 a 963", "La selfie", "Corte limpio, sin fundido. La pareja se ríe y él se acerca a tropezones."), (966, "964 a 974", "El flash", "La luz sale del teléfono y la imagen queda congelada como foto."),
      (1100, "975 a 1499", "Las noticias, con su hora", "El paneo y los carteles quedan intactos. La hora explica que la tele llegó tarde.")]),
     ("4 · LOS DOCE", [(1583, "1500 a 1649", "Uno por pulso", "Cada franja entra, se abre, hace su gesto y deja lugar. 25 cuadros por persona."), (1709, "1650 a 1799", "Los otros seis", "Mismo tiempo y mismo tamaño para todos."),
      (1826, "1800 a 1912", "Llegan frente al agua", "Plantan los pies en 1825 y 1850. Cada uno respira a su ritmo.")]),
     ("5 · EL AGUA ES EL TÍTULO", [(1935, "1913 a 1949", "La gota", "Igual que hoy: mismo camino, cuadro y sonido. Pero ahora ellos siguen ahí."), (2014, "1950 a 2024", "Todo se encoge", "La luz baja, las ondas se devuelven y suben gotitas."),
      (2026, "2025 a 2027", "El golpe", "Tres cuadros detenidos, en alto contraste, como viñeta."), (2038, "2028 a 2045", "El agua revienta", "Chorros que se estiran, se adelgazan y se cortan."),
      (2068, "2046 a 2080", "El agua es el título", "Las letras salen del mismo líquido. Propuesta: el volantín del comienzo vuelve."), (2102, "2100", "18", "Un segundo golpe, seco y a compás."),
      (2250, "2120 a 2324", "El reposo", "El título completo y quieto, 3,4 segundos. Termina igual que el menú.")])]
W, C, m = 1860, 3, 24; w = (W - m * (C + 1)) // C; h = round(w * 540 / 1280); caja = h + 176
filas = sum(-(-len(p) // C) for _, p in A); o = Image.new("RGB", (W, 120 + len(A) * 74 + filas * caja + 20), "#120a22"); d = ImageDraw.Draw(o)
d.text((m, 24), "GUION GRÁFICO", font=T(48), fill="#FFF6DC"); d.text((W - m, 40), "Encargo 11 · 38,75 segundos · los números son cuadros del borrador", font=L(27), fill="#FFB45A", anchor="ra"); y = 112
for t, P in A:
    d.text((m, y + 12), t, font=T(34), fill="#B5F644"); y += 74
    for i, (f, r, n, q) in enumerate(P):
        x = m + i % C * (w + m); Y = y + i // C * caja; o.paste(Image.open(f"{sys.argv[1]}/{f + 1:06d}.jpg").resize((w, h), Image.LANCZOS), (x, Y)); d.text((x, Y + h + 8), n, font=L(31), fill="#FFF6DC"); d.text((x, Y + h + 46), "Cuadros " + r if " a " in r else "Cuadro " + r, font=L(23), fill="#FFB45A")
        for k, l in enumerate(textwrap.wrap(q, 50)[:3]): d.text((x, Y + h + 76 + 29 * k), l, font=L(24), fill="#D9CFE6")
    y += -(-len(P) // C) * caja
o.save(sys.argv[2], quality=86); print(o.size)
