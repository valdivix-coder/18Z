#!/usr/bin/env python3
"""El plan por frentes (plan/FRENTES.md), en porcentaje y en un grafico de una pagina. Lee plan/frentes.json.

    python3 herramientas/frentes.py                 # el avance, en texto
    python3 herramientas/frentes.py salida.png      # el grafico
"""
import html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import integracion as I
D = json.load(open(os.path.join(I.RAIZ, "plan", "frentes.json"), encoding="utf-8")); e = html.escape

def main():
    F = [(f["nombre"], f["tareas"], sum(q[1] for q in f["tareas"]), len(f["tareas"])) for f in D["frentes"]]; h, n = sum(q[2] for q in F), sum(q[3] for q in F); P = D["piezas"]
    if len(sys.argv) < 2:
        for a, _, k, m in F: print(f"{a}: {k} de {m} · {I.pct(k, m)}")
        print(f"Tareas: {h} de {n} · {I.pct(h, n)}   Piezas de arte: {P['listas']} de {P['total']} · {I.pct(P['listas'], P['total'])}"); return
    base = I.pagina(); cab, resto = base.split("<header>", 1); ver = re.search(r"Versión B(\d+)", resto)[1]; logo = re.search(r'<img src="([^"]+)"', resto)[1]
    barra = lambda k, m: f'<div class="b"><i style="width:{100 * k / m:.2f}%"></i></div>'
    arriba = lambda t, k, m: f'<div><h2>{t}</h2><p><b>{I.pct(k, m)}</b> {k} de {m}</p>{barra(k, m)}</div>'
    ficha = lambda t: f'<i class="t {"si" if t[1] else "va" if t[0] == D["sigue"] else ""}">{"✓ " if t[1] else ""}{e(t[0])}</i>'
    fila = lambda a, l, k, m: f'<section><div class="s"><b>{e(a)}</b>{barra(k, m)}<strong>{I.pct(k, m)}</strong><small>{k} de {m}</small></div><p>{"".join(map(ficha, l))}</p></section>'
    pag = cab.replace("</style>", """.k{grid-template-columns:1fr 1fr;align-items:end}.k div p b{font-size:44px!important}section{padding:18px 40px;border-bottom:1px solid #d9cfb8}.s{display:grid;grid-template-columns:330px 1fr 78px 66px;gap:16px;align-items:center}.s b{font-size:20px}
section p{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}.t{font-style:normal;font-size:16px;padding:5px 12px;border:2px solid #b9ad93;border-radius:4px;color:#5a5168}.t.si{border-color:#120e23;background:#b6ee2c;color:#120e23}.t.va{border-color:#120e23;background:#ffcf61;color:#120e23}</style>""")
    pag += f'<header><img src="{logo}"><h1>{e(D["titulo"])}</h1><p>{e(D["fecha"])}<br>Versión B{ver}</p></header><div class="k">{arriba("Tareas del plan", h, n)}{arriba("Arte dentro del juego", P["listas"], P["total"])}</div>'
    pag += "".join(fila(*q) for q in F) + f'<footer><span>{e(D["pendiente"])}</span><b>Sigue: {e(D["sigue"])}</b></footer>'
    import ayuda
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox"]); p = b.new_page(viewport={"width": 1080, "height": 400}, device_scale_factor=2)
        p.set_content(pag, wait_until="load"); p.evaluate("document.fonts.ready"); p.screenshot(path=sys.argv[1], full_page=True); b.close()
    print(sys.argv[1])

if __name__ == "__main__": main()
