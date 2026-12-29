#!/usr/bin/env python3
"""Hornea los fondos de los noticieros de «La Víspera» (assets/vispera/).

Cada escena es una composición PROVISIONAL hecha con el arte que ya existe, puesta a la hora que le toca:
mañana, tarde, atardecer, noche. El juego solo conoce el NOMBRE del archivo, así que un dibujo definitivo
del ilustrador entra reemplazando el .webp (ver arte/ENCARGO-2.md): no hay que tocar código.

    python3 herramientas/vispera.py            # todas
    python3 herramientas/vispera.py congreso   # una

Medida: lienzo 1600 × 675. Lo importante va entre x=200 y x=1400: en pantallas angostas se recortan los lados.
Las letras NO van en el dibujo: las pone el juego.
"""
import math, os, random, sys, tempfile
from pathlib import Path
RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "pruebas"))
A = (RAIZ / "assets").as_uri()
SAL = RAIZ / "assets" / "vispera"
RECT = {"p1": (0, 0), "p2": (512, 0), "at": (1000, 0), "o1": (0, 512), "o2": (512, 512), "oa": (1000, 512)}


def capa(css): return f'<div style="position:absolute;inset:0;{css}"></div>'
def tile(img, y, w, esc, x=0, top=0, extra=""):
    """Una franja de un atlas: `y` y `w` en píxeles del original, `esc` la escala, `x` cuánto se corre."""
    return f'<div style="position:absolute;inset:{top}px 0 0 0;background:url({A}/{img}.webp) {-x}px {-y*esc}px/{w*esc}px auto no-repeat;{extra}"></div>'
def zombi(cual, x, base, alto, voltea=False, f=""):
    e = alto / 480; sx, sy = RECT[cual]; an = 536 if cual in ("at", "oa") else 480
    return (f'<div style="position:absolute;left:{x}px;top:{base-alto}px;width:{an*e}px;height:{alto}px;background:url({A}/zombi-01.webp) '
            f'{-sx*e}px {-(sy+8)*e}px/{1536*e}px auto no-repeat;{"transform:scaleX(-1);" if voltea else ""}filter:{f or "none"}"></div>')
def fuego(x, y, w, h, o=1):
    """Resplandor de un incendio lejano, detrás de los árboles. (x, y) es el centro de la base."""
    return (f'<div style="position:absolute;left:{x-w*1.5}px;top:{y-h*1.5}px;width:{w*3}px;height:{h*2}px;opacity:{.8*o};mix-blend-mode:color-dodge;background:radial-gradient(closest-side,#ff9a3a,#b83a0a66 55%,#0000)"></div>'
            f'<div style="position:absolute;left:{x-w*.7}px;top:{y-h*.75}px;width:{w*1.4}px;height:{h}px;opacity:{.7*o};mix-blend-mode:screen;background:radial-gradient(closest-side,#ff7a20,#0000)"></div>')
def suelo(top):
    return "".join(f'<div style="position:absolute;left:{i*455}px;top:{top}px;width:456px;height:{540-top}px;background:url({A}/alameda-comercio.webp) 0 -1425px/912px auto no-repeat;{"transform:scaleX(-1)" if i%2 else ""}"></div>' for i in range(3))
def luz(b, s=1.0): return f'backdrop-filter:brightness({b}) saturate({s});'
DIA = capa("background:linear-gradient(#49b4ff,#bfe8ff 55%,#fff3 60%);mix-blend-mode:color;opacity:.7") + capa("background:linear-gradient(#ffffff70,#fff6d040 70%);mix-blend-mode:soft-light") + capa(luz(1.55, 1.15))
TARDE = capa("background:linear-gradient(#63b6e8,#ffe2a8 62%);mix-blend-mode:color;opacity:.62") + capa("background:#ffcf7a;mix-blend-mode:soft-light;opacity:.4") + capa(luz(1.25))
NOCHE = capa("background:linear-gradient(#0a1440,#1a1650 60%,#120a2c);mix-blend-mode:multiply;opacity:.62") + capa("background:#2745b0;mix-blend-mode:color;opacity:.3") + capa(luz(1.12, 1.1))


def calle():
    return tile("alameda-comercio", 484, 960, 1.334, extra="height:474px;") + suelo(474) + DIA

def ramadas():
    return f'<div style="position:absolute;inset:0;background:url({A}/sel-bg.webp) 50% 92%/1340px auto"></div>' + TARDE

def congreso():
    r = random.Random(18); o = ['<svg width="1280" height="540" viewBox="0 0 1280 540" style="position:absolute;inset:0"><defs>'
        '<linearGradient id="m" x2="0" y2="1"><stop stop-color="#5a2f1c"/><stop offset="1" stop-color="#2c140e"/></linearGradient>'
        '<radialGradient id="l" cy=".1" r=".9"><stop stop-color="#ffdf9a" stop-opacity=".75"/><stop offset="1" stop-color="#ffdf9a" stop-opacity="0"/></radialGradient></defs>'
        '<rect width="1280" height="540" fill="url(#m)"/>']
    for i in range(27):
        x = i*48; o.append(f'<rect x="{x}" width="44" height="250" fill="{"#6d3b22" if i%2 else "#64351e"}"/><rect x="{x}" width="3" height="250" fill="#93583380"/>')
    o.append('<rect y="196" width="1280" height="10" fill="#b8803f"/><rect y="206" width="1280" height="44" fill="#1f0f0b"/>')
    # testera: tres sillones, mesa y banderas
    for x, c in ((196, 1), (1060, 1)):
        o.append(f'<path d="M{x} 40v216" stroke="#d9b25a" stroke-width="6"/><path d="M{x} 48q30 14 56 2v70q-26 14-56 2z" fill="#fff"/><path d="M{x} 85q30 14 56 2v36q-26 14-56 2z" fill="#cf2230"/><path d="M{x} 48q12 6 24 6v34q-12 0-24-5z" fill="#1d3f94"/><path d="M{x+11} 60l3 7 7 0-5 5 2 7-7-4-6 4 2-7-5-5 7 0z" fill="#fff"/>')
    o.append('<g stroke="#150a0c" stroke-width="5"><rect x="446" y="176" width="388" height="58" rx="4" fill="#7d4526"/><rect x="432" y="164" width="416" height="16" rx="4" fill="#a8693a"/></g>')
    o.append('<rect width="1280" height="330" fill="url(#l)"/>')
    # hemiciclo de espaldas: cada fila un arco de pupitres; la gente se ve de atrás
    sac, pelo = ["#26304a", "#33283a", "#1f3a3a", "#40333a", "#2b2b3e"], ["#1d1518", "#4a3222", "#8c8a90", "#c7c2be", "#2c2024", "#6b4a2a"]
    for f, (y, s, n) in enumerate(((258, .6, 17), (330, .8, 13), (430, 1.06, 10))):
        paso = 1280/(n-1)
        for i in range(n):
            x = i*paso + r.uniform(-7, 7); k = (x-640)/640; yy = y - 26*(1-k*k)*(f+1)*.45 + 18
            if r.random() < .16: continue                                     # curules vacías
            d = r.random() < .38                                              # dormido: la cabeza cae
            o.append(f'<g transform="translate({x:.0f} {yy:.0f}) scale({s})" stroke="#120a10" stroke-width="5" stroke-linejoin="round"><path d="M-46 46q-2-66 28-72h36q30 6 28 72z" fill="{r.choice(sac)}"/>'
                     f'<g transform="{"translate(16 10) rotate(38)" if d else ""}"><path d="M-9-24h18v-12h-18z" fill="#c98d62"/><ellipse cy="-56" rx="23" ry="27" fill="#d79a6c"/><path d="M-24-52q-4-34 24-34t24 34q-4 22-24 22t-24-22z" fill="{r.choice(pelo)}"/></g></g>')
        a = "".join(f"L{x} {y+30-26*(1-((x-640)/640)**2)*(f+1)*.45+16*s:.0f}" for x in range(0, 1281, 40))
        o.append(f'<path d="M0 560{a}L1280 560z" fill="{["#5d321d","#6b3a20","#7a4425"][f]}" stroke="#150a0c" stroke-width="5"/>'
                 f'<path d="M{a[1:]}" fill="none" stroke="#c08a4c" stroke-width="4" transform="translate(0 5)"/>')
    o.append("</svg>")
    return "".join(o) + zombi("at", 850, 300, 172) + zombi("p1", 250, 312, 166, True) + capa("background:radial-gradient(circle at 50% 30%,#0000 40%,#1a0710b0)")

def moneda(noche=False):
    return tile("alameda-centro-02", 2, 1254, 1.021, extra="height:422px;") + suelo(420) + (NOCHE if noche else capa("background:linear-gradient(#3a1a6a66,#0000 60%,#1a0a2a88)"))

def plaza():
    return tile("alameda-oriente-02", 420, 1254, 1.021, extra="height:420px;") + suelo(418) + NOCHE + fuego(170, 400, 230, 130) + fuego(1100, 396, 220, 120) + fuego(800, 390, 120, 60, .7)

def podio():
    foco = "".join(f'<div style="position:absolute;left:{x}px;top:-60px;width:300px;height:520px;background:linear-gradient(#fff6cf88,#fff6cf00 88%);clip-path:polygon({p});mix-blend-mode:screen"></div>' for x, p in ((330, "0 0,14% 0,100% 100%,40% 100%"), (650, "86% 0,100% 0,60% 100%,0 100%")))
    ban = lambda x: (f'<g transform="translate({x} 0)"><path d="M0 128v330" stroke="#d9b25a" stroke-width="8"/><circle cy="124" r="9" fill="#ffdf8a"/><path d="M4 140q46 30 40 120t-40 110z" fill="#fff"/><path d="M26 250q18 6 18 10-2 80-40 110v-110z" fill="#cf2230"/><path d="M4 140q24 16 34 58-14 10-34 2z" fill="#1d3f94"/><path d="M16 164l4 9 9 1-7 6 2 9-8-5-8 4 3-9-6-6 9-1z" fill="#fff" stroke="none"/></g>')
    pod = ('<svg width="1280" height="540" viewBox="0 0 1280 540" style="position:absolute;inset:0"><path d="M500 430L780 430 1000 540 280 540z" fill="#7a1220"/><path d="M528 430L752 430 930 540 350 540z" fill="#a81c2e"/>'
           '<g stroke="#110a12" stroke-width="6" stroke-linejoin="round">' + ban(420) + ban(824) +
           '<path d="M556 470h168l12 20H544z" fill="#5a3018"/><path d="M572 300h136l-10 172H582z" fill="#8b5128"/><path d="M572 300h30l-4 172h-16z" fill="#a9682f" stroke="none"/><path d="M546 276h188l-14 28H560z" fill="#b9793f"/>'
           '<path d="M606 278l-16-46M640 278v-56M674 278l16-46" fill="none"/><g fill="#2b2b33"><circle cx="588" cy="228" r="12"/><circle cx="640" cy="216" r="12"/><circle cx="692" cy="228" r="12"/></g>'
           '<path d="M640 344l13 27 30 4-22 21 6 30-27-15-27 15 6-30-22-21 30-4z" fill="#ffe9a8"/></g></svg>')
    return moneda(True) + foco + fuego(110, 390, 210, 120) + fuego(1160, 390, 210, 120) + pod

def estudio():
    pan = lambda x, img, y, w: f'<div style="position:absolute;left:{x}px;top:64px;width:320px;height:206px;border:8px solid #14040a;box-shadow:0 0 34px #ff304855;background:url({A}/{img}.webp) {-60}px {-y*.6:.0f}px/{w*.6:.0f}px auto"></div>'
    return capa("background:radial-gradient(circle at 50% 12%,#8f1a2c,#2a0711 72%)") + capa("background:repeating-linear-gradient(90deg,#0000 0 78px,#0003 78px 82px)") + pan(120, "alameda-centro", 0, 1254) + pan(840, "alameda-oriente", 420, 1254) + capa("background:linear-gradient(#0000 60%,#12030a)")


ESCENAS = {"calle": calle, "ramadas": ramadas, "congreso": congreso, "moneda": moneda, "plaza": plaza, "estudio": estudio, "podio": podio}


def main(cuales):
    import ayuda
    from playwright.sync_api import sync_playwright
    from PIL import Image
    SAL.mkdir(exist_ok=True)
    with sync_playwright() as pw, tempfile.TemporaryDirectory() as d:
        b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox", "--allow-file-access-from-files"])
        pg = b.new_page(viewport={"width": 1280, "height": 540}, device_scale_factor=1.25)
        for n in cuales:
            h = Path(d) / f"{n}.html"; h.write_text(f'<body style="margin:0;background:#000"><div style="position:relative;width:1280px;height:540px;overflow:hidden;isolation:isolate">{ESCENAS[n]()}</div>', encoding="utf-8")
            pg.goto(h.as_uri()); pg.wait_for_load_state("networkidle"); png = Path(d) / f"{n}.png"; pg.screenshot(path=str(png))
            im = Image.open(png).convert("RGB"); im.save(SAL / f"{n}.webp", quality=80, method=6)
            print(n, im.size, (SAL / f"{n}.webp").stat().st_size // 1024, "KB")
        b.close()


if __name__ == "__main__":
    main(sys.argv[1:] or list(ESCENAS))
