#!/usr/bin/env python3
"""Lámina del encargo nº 10: las 29 cabezas de La Fiera, en qué archivo viene cada una y dónde se ve en el juego. `python3 arte/maquetas/fiera-donde.py`"""
import os
from PIL import Image, ImageDraw, ImageFont
R = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + "/../.."); D = R + "/arte/entregas/fiera/"; F = lambda n, f="bungee": ImageFont.truetype(f"{R}/assets/{f}.ttf", n)
W, H = 2000, 1480; o = Image.new("RGB", (W, H), "#17122b"); d = ImageDraw.Draw(o)
def caja(x, y, w, h, t, s): d.rounded_rectangle((x, y, x + w, y + h), 14, fill="#2a2246"); d.text((x + 16, y + 10), t, font=F(23), fill="#b6ee2c"); d.text((x + 16, y + 40), s, font=F(21, "dmsans-500"), fill="#e9e2ff")
def pon(im, x, y, w, h): im = im.convert("RGBA"); b = im.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox(); im = im.crop(b); im.thumbnail((w, h), Image.LANCZOS); o.paste(im, (x + (w - im.width) // 2, y + h - im.height), im)
def cabezas(n, cols, filas, x, y, w, h, alto=.5):
    im = Image.open(D + n + ".png").convert("RGBA"); a, b = im.width // cols, im.height // filas; k = w // (cols * filas)
    for i in range(cols * filas):
        c = im.crop((i % cols * a, i // cols * b, i % cols * a + a, i // cols * b + b)); q = c.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox(); t = c.crop((q[0], q[1], q[2], q[1] + int((q[3] - q[1]) * alto))); pon(t, x + i * k + 4, y, k - 8, h)
d.text((30, 18), "LA FIERA · LAS 29 CABEZAS", font=F(38), fill="#fff6dc")
caja(20, 80, 480, 500, "cara.png · 1", "La grilla para elegir y el marcador"); pon(Image.open(D + "cara.png"), 40, 160, 440, 400)
caja(520, 80, 480, 500, "retrato.png · 1", "La selección en grande y la intro, dos veces"); pon(Image.open(D + "retrato.png"), 540, 160, 440, 400)
caja(1020, 80, 960, 500, "gestos.png · 4", "Sus comentarios en noticieros, televisor y diarios"); g = Image.open(D + "gestos.png").convert("RGB")
for i in range(4): m = g.crop((i * 512, 0, i * 512 + 512, 512)).resize((222, 222), Image.LANCZOS); o.paste(m, (1042 + i * 232, 240))
caja(20, 600, 970, 270, "hoja.png · 6", "La pelea: guardia, paso, rodilla, puño, patada y poder"); cabezas("hoja", 3, 2, 30, 680, 950, 180)
caja(1010, 600, 970, 270, "caminar.png · 6", "Caminar por la calle"); cabezas("caminar", 3, 2, 1020, 680, 950, 180)
caja(20, 890, 1310, 270, "poder.png · 8", "Lanzamiento de gallina"); cabezas("poder", 4, 2, 30, 970, 1290, 180)
caja(1350, 890, 630, 270, "torsos.png · 3", "Con las seis armas: frente, tres cuartos y perfil"); cabezas("torsos", 3, 1, 1360, 970, 610, 180, .62)
caja(20, 1180, 1960, 280, "CÓMO SE VE AL LADO DEL ELENCO", "Los demás se reconocen de un vistazo, incluso a este tamaño")
for i, q in enumerate("elboris papito eltono falzate abuela fiera lamami lamon soajane tiaevelyn pedrito tatan".split()):
    m = Image.open(f"{R}/assets/f-{q}.webp").convert("RGBA"); x = 32 + i * 162; d.rectangle((x, 1262, x + 154, 1444), fill="#ffb24a" if q == "fiera" else "#4a3f6e"); m.thumbnail((250, 178), Image.LANCZOS); m = m.crop((max(0, m.width // 2 - 75), 0, min(m.width, m.width // 2 + 75), m.height)); o.paste(m, (x + 77 - m.width // 2, 1444 - m.height), m)
o.save(R + "/arte/referencias/encargo-10/donde.webp", quality=84, method=6)
