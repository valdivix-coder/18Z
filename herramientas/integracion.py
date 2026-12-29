#!/usr/bin/env python3
"""El avance de la integracion del encargo 7, en porcentaje y en un grafico de una pagina.

Simon lo pidio para el cierre de CADA tarea: donde estamos y que falta. Lee plan/integracion-7.json.

    python3 herramientas/integracion.py                 # el avance, en texto
    python3 herramientas/integracion.py salida.png      # el grafico
"""
import base64, html, json, os, re, sys
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); e = html.escape
sys.path.insert(0, os.path.join(RAIZ, "pruebas"))
D = json.load(open(os.path.join(RAIZ, "plan", "integracion-7.json"), encoding="utf-8"))

def ids(t):
    r = []
    for q in t.split():
        a, _, b = q.partition("-"); r += [f"{n:03d}" for n in range(int(a), int(b or a) + 1)]
    return r

def cuentas():
    F = [(f, ids(f["piezas"])) for f in D["fases"]]; todas = [p for _, l in F for p in l]; ya = set(D["listas"])
    if len(todas) != len(set(todas)): sys.exit("Una pieza esta en dos fases")
    if ya - set(todas): sys.exit(f"Listas que no son de ninguna fase: {sorted(ya - set(todas))}")
    return [(f, len(ya & set(l)), len(l)) for f, l in F], len(ya), len(todas)

pct = lambda h, n: f"{100 * h / n:.0f} %" if h in (0, n) else f"{min(99, max(1, round(100 * h / n)))} %"      # 0 y 100 solo cuando es verdad

def pagina():
    F, h, n = cuentas(); b = lambda r: base64.b64encode(open(os.path.join(RAIZ, r), "rb").read()).decode()
    ver = re.search(r'BUILD\s*=\s*"?(\d+)', open(os.path.join(RAIZ, "sw.js")).read()).group(1)
    barra = lambda k, m: f'<div class="b"><i style="width:{100 * k / m:.2f}%"></i></div>'
    fila = lambda i, f, k, m: f'<li class="{"ok" if k == m else "ya" if D["sigue"].startswith(f"Fase {i} ") else ""}"><em>{"✓" if k == m else i}</em><div><b>{e(f["nombre"])}</b><span>{e(f["trae"])}</span></div>{barra(k, m)}<strong>{pct(k, m)}</strong><small>{k} de {m}</small></li>'
    arriba = lambda t, k, m: f'<div><h2>{t}</h2><p><b>{pct(k, m)}</b> {k} de {m}</p>{barra(k, m)}</div>'
    return f'''<!doctype html><html lang="es"><meta charset="utf-8"><style>
@font-face{{font-family:Bu;src:url(data:font/ttf;base64,{b("assets/bungee.ttf")})}}@font-face{{font-family:DM;src:url(data:font/ttf;base64,{b("assets/dmsans-500.ttf")})}}
*{{box-sizing:border-box;margin:0;padding:0}}body{{width:1080px;background:#fff6e3;color:#120e23;font:17px/1.35 DM}}
header{{background:#120e23;color:#fff6e3;display:flex;align-items:center;gap:24px;padding:18px 40px;border-bottom:7px solid #b6ee2c}}header img{{height:74px}}h1{{font:400 27px/1.15 Bu;flex:1}}header p{{text-align:right;font-size:15px;color:#c9c0da}}
.k{{display:grid;grid-template-columns:1fr 1.25fr 1fr;gap:34px;padding:26px 40px 22px;border-bottom:2px solid #120e23;align-items:end}}h2{{font:500 17px DM;color:#5a5168}}.k p{{color:#5a5168;margin:2px 0 8px}}.k p b{{font:400 34px/1.1 Bu;color:#120e23;margin-right:6px}}.k>div:nth-child(2) p b{{font-size:60px}}
.b{{height:16px;border-radius:4px;background:#e2d8c1;overflow:hidden}}.b i{{display:block;height:100%;background:#2a6fb8;border-radius:0 4px 4px 0}}
ul{{list-style:none;padding:14px 40px 6px}}li{{display:grid;grid-template-columns:44px 400px 1fr 78px 78px;gap:16px;align-items:center;padding:11px 12px;border-bottom:1px solid #d9cfb8}}li:last-child{{border:0}}
em{{font:400 19px/40px Bu;text-align:center;width:40px;height:40px;border-radius:50%;border:3px solid #120e23}}.ok em{{background:#b6ee2c}}li.ya{{background:#ffe9b0;border-radius:8px;border-color:transparent}}li b{{display:block;font-size:19px}}li span,small{{color:#5a5168;font-size:15.5px}}strong{{font:400 21px Bu;text-align:right;white-space:nowrap}}small{{text-align:right;white-space:nowrap}}
footer{{background:#120e23;color:#fff6e3;padding:16px 40px;display:flex;justify-content:space-between;gap:30px;font-size:18px}}footer b{{color:#b6ee2c;font-weight:500;text-align:right}}</style>
<header><img src="data:image/webp;base64,{b("assets/logo.webp")}"><h1>{e(D["titulo"])}</h1><p>{e(D["fecha"])}<br>Versión B{ver}</p></header>
<div class="k">{arriba("Dibujado", D["dibujadas"], D["pedidas"])}{arriba("Dentro del juego", h, n)}{arriba("Publicado para todos", D["publicadas"], n)}</div>
<ul>{"".join(fila(i, *q) for i, q in enumerate(F, 1))}</ul><footer><span>{e(D["estado"])}</span><b>Sigue: {e(D["sigue"])}</b></footer>'''

def main():
    F, h, n = cuentas()
    if len(sys.argv) < 2:
        for i, (f, k, m) in enumerate(F, 1): print(f"Fase {i} · {f['nombre']}: {k} de {m} · {pct(k, m)}")
        print(f"Dentro del juego: {h} de {n} · {pct(h, n)}   Dibujado: {D['dibujadas']} de {D['pedidas']}   Publicado: {D['publicadas']}"); return
    import ayuda
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox"]); p = b.new_page(viewport={"width": 1080, "height": 400}, device_scale_factor=2)
        p.set_content(pagina(), wait_until="load"); p.evaluate("document.fonts.ready"); p.screenshot(path=sys.argv[1], full_page=True); b.close()
    print(sys.argv[1])
if __name__ == "__main__": main()
