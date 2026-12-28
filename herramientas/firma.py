#!/usr/bin/env python3
"""La firma de Neuralia con la marea, que abre el juego (B140). `python3 herramientas/firma.py CARPETA_DE_LA_MARCA` la escribe dentro de `#casa`, en inicio.html.

Todo el dibujo sale del archivo oficial (kit/1_logos/svg/neuralia_horizontal_con_bajada_color_sobre_oscuro.svg), copiado tal cual: isotipo, letras, bajada, color y medidas.
Si la marca cambia ese archivo, el juego NO se entera solo: hay que volver a correr esto, poner al día las huellas de `test-casa` y sellar.
La marea es la de kit/3_marea/marea.html en su versión horizontal: tres olas por color, del oscuro al de la marca, con las alturas 9/8/7 que pide la guía (sección 7).
Hasta la B148 la bajada se dibujaba aquí, porque la oficial iba en minúscula. Desde la guía 2.3 la oficial es la que pidió Simón: con las dos iniciales en mayúscula,
y a la vista en línea con la N y con la A (guía 2.7: DM Sans SemiBold, 6 unidades adentro por lado, un ajuste óptico). Las letras de NEURALIA son Montserrat ExtraBold sin retoques."""
import math, os, re, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VERDE, CIAN = ("#1D7F58", "#27B873", "#3EE08F"), ("#16708F", "#1AA3C9", "#2BD4F0")
OLAS = ((520, 9, 2, -24), (430, 8, .9, -8), (300, 7, 0, 0))      # largo, altura, fase, adelanto: las de la guía
FONDO = 330


def ola(l, a, f):
    """La misma cresta que kit/3_marea: un coseno con dos armónicos. Un punto cada veinteavo de ola, unidos por curvas."""
    eta = lambda x: -a * (math.cos(2 * math.pi * x / l + f) + .26 * math.cos(2 * (2 * math.pi * x / l + f)) + .12 * math.cos(3 * (2 * math.pi * x / l + f) + 1))
    paso = l / 40; n = lambda v: f"{v:.1f}".rstrip("0").rstrip("."); x = -60; d = f"M-60,{FONDO}V{n(eta(x))}"
    while x < 1200 + l: x += paso; d += f"L{n(x)},{n(eta(x))}"
    return d + f"V{FONDO}Z"


def junta(t):
    """Los trazos de un color en UNO solo, para el recorte de las olas. Con varios, WebKit recorta con una máscara completa en cada cuadro y se queda con unos
    200 MB por el resto de la partida; con uno recorta por el trazo y no guarda nada. El dibujo es el mismo. Los tres del isotipo vienen corridos 96."""
    def corre(d):
        o = []
        for c, n in re.findall(r"([A-Z])([^A-Z]*)", d):
            v = [float(x) for x in re.findall(r"-?\d*\.?\d+", n)]; assert c in "MAZ"
            for i in ({"M": (0, 1), "A": (5, 6), "Z": ()}[c]): v[i] += 96
            o.append(c + " ".join(f"{x:.2f}".rstrip("0").rstrip(".") for x in v))
        return "".join(o)
    return '<path d="' + "".join(corre(d) if x else d for d, x in re.findall(r'<path d="([^"]+)"( transform="translate\(96,96\)")?/>', t)) + '"/>'


def arma(marca):
    s = open(os.path.join(marca, "kit/1_logos/svg/neuralia_horizontal_con_bajada_color_sobre_oscuro.svg"), encoding="utf-8").read()
    iso = re.search(r'<g transform="translate\(96,96\)">(.*?)</g>', s).group(1); color = lambda t, c: "".join(re.findall(rf'(<path d="[^"]+") fill="{c}"/>', t)).replace('"<', '"/><') + "/>"
    mueve = lambda t: t.replace("/>", ' transform="translate(96,96)"/>'); letras = s.split("</g>", 1)[1]
    formas = {c: mueve(color(iso, c)) + color(letras, c) for c in (VERDE[2], CIAN[2])}
    todo = "".join(f'<g fill="{c}">{t}</g>' for c, t in formas.items())
    olas = lambda tonos: "".join(f'<g transform="translate(0,{y})"><path class="ola o{i}" style="--l:{l};--T:{2.7 * math.sqrt(l / 300):.2f}s" fill="{t}" d="{ola(l, a, f)}"/></g>' for i, ((l, a, f, y), t) in enumerate(zip(OLAS, tonos)))
    mar = "".join(f'<g clip-path="url(#casa{n})"><g class="sube"><g class="vaiven"><g class="ladeo">{olas(t)}</g></g></g></g>' for n, t in (("Verde", VERDE), ("Cian", CIAN)))
    palabras = re.findall(r'<path d="([^"]+)" fill="(#\w+)"/>', letras.split('<g transform="translate(0,0)">')[1]); tinta = {c for _, c in palabras}
    assert len(palabras) == 4 and len(tinta) == 1, "la bajada oficial son cuatro palabras de un solo color"
    txt = "".join(f'<path style="--i:{i}" d="{d}"/>' for i, (d, _) in enumerate(palabras)); caja = re.search(r'viewBox="([^"]+)"', s).group(1)
    return (f'<svg role="img" aria-label="Neuralia, Laboratorio de Inteligencia Artificial" xmlns="http://www.w3.org/2000/svg" viewBox="{caja}">'
            f'<defs><clipPath id="casaVerde">{junta(formas[VERDE[2]])}</clipPath><clipPath id="casaCian">{junta(formas[CIAN[2]])}</clipPath></defs>\n'
            f'<g class="tenue">{todo}</g>\n<g class="mar">{mar}</g>\n<g class="llena">{todo}</g>\n<g class="bajada" fill="{tinta.pop()}">{txt}</g></svg>')


if __name__ == "__main__":
    svg = arma(sys.argv[1]); h = os.path.join(RAIZ, "inicio.html"); s = open(h, encoding="utf-8").read()
    n, veces = re.subn(r'(<div id="casa">\n<div>)<svg .*?</svg>', lambda m: m.group(1) + svg, s, flags=re.S); assert veces == 1
    open(h, "w", encoding="utf-8").write(n); print(len(svg), "bytes")
