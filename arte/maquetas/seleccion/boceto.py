#!/usr/bin/env python3
"""Boceto y guía de la selección de 3 filas por 4 (encargo nº 8). NO es arte final ni entra al juego: arma las referencias del ilustrador con
recortes del módulo original (`assets/sel-mod.webp`, 16 sep 2026) y las medidas del lienzo de hoy.

    python3 arte/maquetas/seleccion/boceto.py      # escribe arte/referencias/encargo-8/{boceto,guia,original}.webp
"""
import base64, io, os, sys
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
R = Path(__file__).resolve().parents[3]; A = R / "assets"; S = R / "arte/referencias/encargo-8"
sys.path.insert(0, str(R / "pruebas")); import ayuda

def uri(im):
    b = io.BytesIO(); im.save(b, "PNG"); return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()
abre = lambda p: Image.open(p).convert("RGBA")
M = abre(A / "sel-mod.webp"); recorta = lambda *c: uri(M.crop(c))
W, H = 1170, 540                                   # un teléfono de hoy, en unidades del juego: siempre 540 de alto
X0, Y0, CW, CH, GX, GY = 40, 104, 160, 112, 10, 8  # la grilla
NOMBRES = [("elboris", "EL BORIS"), ("eltono", "EL TOÑO"), ("abuela", "LA ABUELA"), ("falzate", "FALSATE"), ("fiera", "LA FIERA"), ("lamami", "LA MAMI"), ("lamon", "LA MON"), ("papito", "EL PAPITO"), ("soajane", "LA SOA JANÉ"), ("tiaevelyn", "LA TÍA EVELYN"), ("pedrito", "PEDRITO"), ("tatan", "TATÁN")]
CARA = lambda q: uri(abre(A / f"f-{q}.webp")) if (A / f"f-{q}.webp").exists() else uri(abre(R / f"arte/entregas/{q}/cara.png").resize((400, round(400 * abre(R / f"arte/entregas/{q}/cara.png").height / abre(R / f"arte/entregas/{q}/cara.png").width))))
FALTAN = {"abuela", "fiera", "papito"}; ELEGIDO = "soajane"
celda = lambda i: (X0 + i % 4 * (CW + GX), Y0 + i // 4 * (CH + GY))

def estrella(cx, cy, r, c):
    import math
    return f'<polygon fill="{c}" points="' + " ".join(f"{cx + (r if k % 2 == 0 else r * .4) * math.sin(k * math.pi / 5):.1f},{cy - (r if k % 2 == 0 else r * .4) * math.cos(k * math.pi / 5):.1f}" for k in range(10)) + '"/>'

def plataforma(x, y):
    """Losa de asfalto con canto de fierro remachado, estrella al centro y la cinta colgando. `y` es donde se apoyan las suelas."""
    rem = "".join(f'<circle cx="{k}" cy="{74 + abs(k - 180) * -.05:.1f}" r="3.4" fill="#8f8a92" stroke="#17131c" stroke-width="1.6"/>' for k in range(34, 340, 28) if abs(k - 180) > 34)
    return f'''<svg style="left:{x - 180}px;top:{y - 34}px" width="360" height="150" viewBox="0 0 360 150">
    <path d="M30 66 L14 108 L64 132 L296 132 L346 108 L330 66Z" fill="#2a262e" stroke="#0d0a12" stroke-width="4"/>
    <path d="M52 86v44M96 90v42M264 90v42M308 86v44" stroke="#5f5963" stroke-width="7"/><path d="M52 86v44M96 90v42M264 90v42M308 86v44" stroke="#a0532a" stroke-width="2" opacity=".8"/>
    <ellipse cx="180" cy="36" rx="174" ry="34" fill="#49454d" stroke="#0d0a12" stroke-width="4"/><path d="M6 36 v24 a174 34 0 0 0 348 0 v-24 a174 34 0 0 1 -348 0Z" fill="#3c3740" stroke="#0d0a12" stroke-width="4"/>
    <ellipse cx="180" cy="35" rx="158" ry="27" fill="none" stroke="#f0b43c" stroke-width="3" stroke-dasharray="26 12" opacity=".75"/>
    <path d="M60 30l26 6 12-8 30 9M210 48l24-7 16 8 34-10M150 22l18 5 22-7" fill="none" stroke="#1c1920" stroke-width="2.4"/>{rem}
    {"".join(f'<path d="M22 {82 + 10 * k} C80 {116 + 10 * k} 130 {112 + 10 * k} 180 {96 + 10 * k} S290 {116 + 10 * k} 338 {82 + 10 * k}" fill="none" stroke="{c}" stroke-width="11"/>' for k, c in enumerate(("#2350a8", "#efe8dc", "#b3262c")))}
    <circle cx="180" cy="96" r="29" fill="#4d4750" stroke="#0d0a12" stroke-width="4"/>{estrella(180, 97, 22, "#cfc6bd")}{estrella(180, 97, 12, "#efe8dc")}</svg>'''

def pagina(guia):
    b64 = lambda p, t: f"data:{t};base64," + base64.b64encode(Path(p).read_bytes()).decode()
    f = f"@font-face{{font-family:Bungee;src:url({b64(A / 'bungee.ttf', 'font/ttf')})}}"
    c = ""
    for i, (q, n) in enumerate(NOMBRES):
        x, y = celda(i); e = q == ELEGIDO; z = q in FALTAN
        c += f'<div class="c{" e" if e else ""}{" z" if z else ""}" style="left:{x}px;top:{y}px;width:{CW}px;height:{CH}px"><img src="{CARA(q)}"><i></i><b>{n}</b></div>'
    fondo = uri(abre(R / "assets/seleccion-01.webp"))
    medio = 950; piso = 346
    T = f'''<!doctype html><meta charset=utf8><style>{f}*{{box-sizing:border-box}}body{{margin:0;width:{W}px;height:{H}px;overflow:hidden;position:relative;font-family:Bungee,sans-serif;color:#fff;background:#0d0716 url({fondo}) 50% 50%/auto 100%}}body>*{{position:absolute}}
    .c{{background:linear-gradient(#1b2f5e,#0c1530)}}.c img{{position:absolute;left:8px;top:8px;width:{CW - 16}px;height:{CH - 36}px;object-fit:contain;object-position:50% 100%}}.c i{{position:absolute;inset:0;border:14px solid transparent;border-image:url({recorta(272, 155, 436, 312)}) 20 fill;border-image:url({recorta(272, 155, 436, 312)}) 20/12px}}
    .c b{{position:absolute;left:9px;right:9px;bottom:8px;height:23px;background:#2a2930;border-top:2px solid #6b6570;font:400 14px/21px Bungee;text-align:center;white-space:nowrap}}.e{{box-shadow:0 0 0 4px #c3ff39,0 0 24px #c3ff39aa}}.e b{{background:#c3ff39;color:#111320}}.z img{{filter:brightness(.16)}}.z b{{color:#8d8796}}
    h1{{margin:0;left:52px;top:33px;width:650px;text-align:center;font:400 33px/36px Bungee;color:#f4e6c8;text-shadow:0 3px #5a1a14}}.g{{outline:2px dashed #38f0ff}}.t{{font:700 13px/15px sans-serif;color:#38f0ff;background:#000c;padding:2px 5px}}</style>'''
    T += f'<div style="left:30px;top:4px;width:694px;height:98px;background:url({recorta(118, 12, 1068, 156)}) 0 0/100% 100%"></div><div style="left:150px;top:28px;width:450px;height:44px;background:#2d2c33"></div><h1>ELIGE TU PERSONAJE</h1>{c}'
    T += plataforma(medio, piso) + f'<img src="{uri(abre(A / "p-soajane.webp"))}" style="left:{medio - 110}px;top:{piso - 274}px;width:220px;height:280px;object-fit:contain;object-position:50% 100%">'
    pl = recorta(1092, 672, 1592, 780); bt = recorta(1088, 784, 1600, 910)
    T += f'<div style="left:760px;top:{462 - 6}px;width:380px;height:76px;background:url({bt}) 0 0/100% 100%"></div><div style="left:800px;top:476px;width:300px;height:36px;background:#2a2621;text-align:center;font:400 25px/36px Bungee;color:#ffd886">INICIAR RUTA ▸</div>'
    T += f'<div style="left:{medio - 150}px;top:14px;width:300px;height:52px;background:url({pl}) 0 0/100% 100%;text-align:center;font:400 23px/52px Bungee">LA SOA JANÉ</div><div style="left:40px;top:470px;width:160px;height:48px;background:url({pl}) 0 0/100% 100%;text-align:center;font:400 18px/48px Bungee">‹ VOLVER</div><div style="left:220px;top:474px;font:700 17px/40px sans-serif;color:#ffe597">Guaguazo · Rebota en hasta tres</div>'
    if guia:
        def m(x, y, w, h, t): return f'<div class="g" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"></div><div class="t" style="left:{x + 4}px;top:{y + 4}px">{t}</div>'
        T += '<div style="inset:0;background:#0009"></div>' + m(30, 4, 694, 98, "titulo · 694 × 98 · el texto lo pone el juego") + "".join(m(*celda(i), CW, CH, f"casilla {CW} × {CH}" if i == 0 else str(i + 1)) for i in range(12)) + m(medio - 180, piso - 34, 360, 150, "plataforma · 360 × 150") + f'<div style="left:{medio - 190}px;top:{piso}px;width:380px;border-top:3px solid #ff4fa0"></div><div class="t" style="left:{medio - 70}px;top:{piso - 20}px;color:#ff8ac4">suelas</div>' + m(medio - 150, 14, 300, 52, "placa · 300 × 52") + m(760, 456, 380, 76, "boton · 380 × 76") + m(40, 470, 160, 48, "volver · 160 × 48")
    return T

if __name__ == "__main__":
    S.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox"]); pg = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=1.5)
        for n, g in (("boceto", 0), ("guia", 1)):
            pg.set_content(pagina(g)); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300); pg.screenshot(path=str(S / "x.png")); Image.open(S / "x.png").convert("RGB").save(S / f"{n}.webp", quality=88, method=6)
        b.close()
    (S / "x.png").unlink(); q = Image.new("RGB", M.size, (13, 7, 22)); q.paste(M, (0, 0), M); q.resize((1254, 706)).save(S / "original.webp", quality=86, method=6)
    print(*(f"{x.name} {x.stat().st_size // 1024} KB" for x in sorted(S.iterdir())), sep="\n")
