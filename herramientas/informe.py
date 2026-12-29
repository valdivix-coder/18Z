#!/usr/bin/env python3
"""Informe ejecutivo de UNA pagina en PDF: la ruta del proyecto como un recorrido.

Simon lo pidio al cierre de CADA entrega: que se hizo, en que estamos y que falta, de un vistazo.
Los avances salen de la tabla de avance.py (la misma del tablero) y lo propio de la entrega, de
plan/entrega.json, asi que el informe no puede contradecir al plan.

    python3 herramientas/informe.py salida.pdf
"""
import base64, html, json, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(AQUI)
sys.path[:0] = [AQUI, os.path.join(RAIZ, "pruebas")]
import avance, ayuda

T, H, L, O, F, A = "#120e23", "#fff6e3", "#b6ee2c", "#f0ad1e", "#d92f55", "#2a6fb8"
e = html.escape
b64 = lambda r: base64.b64encode(open(os.path.join(RAIZ, r), "rb").read()).decode()

def paradas():
    P = avance.PLAN
    base = (P[0][1] + P[1][1])
    orden = [("Base y demo", base)] + [(n, t) for (_, t), n in zip(P[2:], ["En teléfono", "Alameda", "Metro", "Ramadas", "Gran Fonda", "Refuerzos"], strict=True)]
    return orden

def canal(t):
    if t[2] == "Simón": return "tel"
    return "arte" if t[0].endswith("jugable") else "cod"

CORTO = {"Cinco arranques fríos y cinco calientes en iPhone": "Arranque iPhone", "Lo mismo en un Android de gama media": "Arranque Android",
 "Póster antes de 1,5 s, medido en aparato": "Póster en 1,5 s", "Pelea en menos de 3 s, medido en aparato": "Pelea en 3 s",
 "60 fps en gama media, 30 en modo reducido": "60 cuadros/seg.", "Errores al volver de segundo plano, en aparato": "Volver a la app",
 "Diarios y noticieros que se leen y se comentan": "Diarios", "Saco de lingotes de CODELKO": "Saco de CODELKO", "El bailarín de rojo y azul baja a ayudar": "El bailarín", "Los chinchineros espantan a los zombis": "Chinchineros", "El Papito jugable": "El Papito",
 "La Camilita jugable": "La Camilita", "La Abuela jugable": "La Abuela", "La Fiera jugable": "La Fiera",
 "Las tres armas en los siete cuerpos": "Armas en siete cuerpos", "Al omitir el diálogo solo Lucía ataca": "Duelo con La Vieja Lucía",
 "Victoria y final oscuro con registros separados": "Victoria y final", "Metro: MC Zombie, conductor y frenada": "Jefe del Metro"}
COL = {"cod": A, "arte": F, "tel": O}

def ruta(d):
    ps = paradas(); X0, X1, Y = 78, 1000, 92; paso = (X1 - X0) / len(ps); s = []
    xs = [X0 + i * paso for i in range(len(ps))]; fin = X1
    s.append(f'<path d="M{X0} {Y}H{fin}" stroke="#d9cfb8" stroke-width="16" stroke-linecap="round"/>')
    for i, (n, t) in enumerate(ps):
        k = sum(q[1] for q in t) / len(t)
        a = xs[i]; b = a + paso * k
        s.append(f'<path d="M{a} {Y}H{b}" stroke="{T}" stroke-width="16"/><path d="M{a} {Y}H{b}" stroke="{L}" stroke-width="9"/>')
    for i, (n, t) in enumerate(ps):
        x = xs[i]; h = sum(q[1] for q in t); cerrada = n in d.get("cerradas", []); lleno = h == len(t) and not cerrada; aqui = n == d["aqui"]      # cerrada: hecha, pero no se ofrece todavia a quien juega (B138)
        s.append(f'<circle cx="{x}" cy="{Y}" r="19" fill="{L if lleno else H}" stroke="{T}" stroke-width="5"/>')
        if lleno: s.append(f'<path d="M{x-8} {Y}l6 7 11 -13" fill="none" stroke="{T}" stroke-width="5"/>')
        s.append(f'<text x="{x-19}" y="{Y+46}" class="bg" font-size="14.5">{e(n)}</text>')
        cuenta = "Reglas listas" if cerrada else f'<tspan font-weight="700" fill="{T}">{h} de {len(t)}</tspan> · {round(100*h/len(t))} %'
        s.append(f'<text x="{x-19}" y="{Y+64}" font-size="12" fill="#5a5168">{cuenta}</text>')
        y = Y + 86
        for q in t:
            if q[1]: continue
            c = COL[canal(q)]
            s.append(f'<circle cx="{x-14}" cy="{y-4}" r="4.5" fill="none" stroke="{c}" stroke-width="2.6"/><text x="{x-4}" y="{y}" font-size="12.6" fill="{T}">{e(CORTO.get(q[0], q[0].replace(" jugable", "")+(" jugable" if "jugable" in q[0] else "")))}</text>')
            y += 21
        if cerrada: s.append(f'<text x="{x-19}" y="{Y+86}" font-size="12.6" font-weight="700" fill="{F}">En desarrollo</text><text x="{x-19}" y="{Y+104}" font-size="12.6" fill="#5a5168">Cerrada por ahora</text>')
        elif h == len(t): s.append(f'<text x="{x-19}" y="{Y+86}" font-size="12.6" fill="{F if n in d.get("fondo", []) else "#5a5168"}">{"Fondo provisional" if n in d.get("fondo", []) else "Tramo cerrado"}</text>')
        if aqui:
            m = x if n in d.get("fondo", []) or d["falta"].get("arte") or i + 1 < len(ps) and ps[i + 1][0] in d.get("cerradas", []) else x + paso * h / len(t)      # con el fondo a medias se sigue en esa parada, no en la que viene
            s.append(f'<path d="M{m} {Y-13}l-9 -14h18z" fill="{F}"/><rect x="{m-112}" y="{Y-56}" width="124" height="29" rx="4" fill="{F}"/><text x="{m-50}" y="{Y-37}" text-anchor="middle" class="bg" font-size="13" fill="#fff">ESTAMOS AQUÍ</text>')
    s.append(f'<path d="M{fin} {Y+22}V{Y-44}" stroke="{T}" stroke-width="5"/><path d="M{fin+2} {Y-44}h52l-12 13 12 13h-52z" fill="{O}" stroke="{T}" stroke-width="3"/><text x="{fin-19}" y="{Y+46}" class="bg" font-size="14.5">Final</text><text x="{fin-19}" y="{Y+64}" font-size="12" fill="#5a5168">Lanzamiento</text>')
    return f'<svg viewBox="40 24 1040 322" width="100%">{"".join(s)}</svg>'

def pagina():
    d = json.load(open(os.path.join(RAIZ, "plan", "entrega.json"), encoding="utf-8"))
    tareas = [q for _, t in avance.PLAN for q in t]; h = sum(q[1] for q in tareas); n = len(tareas)
    cuenta = {c: sum(1 for q in tareas if not q[1] and canal(q) == c) for c in COL}
    ver = re.search(r'BUILD\s*=\s*"?(\d+)', open(os.path.join(RAIZ, "sw.js")).read()).group(1)
    li = lambda xs: "".join(f"<li>{e(x)}</li>" for x in xs)
    pct = f"{100*h/n:.0f}"
    # Un canal sin pendientes no se dibuja. `pausa`: lo que Simón sacó de la cuenta, dicho aparte para que el porcentaje no engañe.
    filas = "".join(f'<tr><td style="color:{t}">{cuenta[c]}</td><td>{e(d["falta"][c])}</td></tr>' for c, t in (("cod", A), ("arte", F), ("tel", "#b87b00")) if cuenta[c])
    if d["falta"].get("arte") and not cuenta["arte"]: filas += f'<tr><td style="color:{F}">+</td><td>{e(d["falta"]["arte"])}</td></tr>'      # no está en las tareas contadas: se dice igual
    pausa = f'<p style="margin-top:7px;font-size:12px;color:#5a5168"><b>En pausa, fuera de la cuenta:</b> {e(d["pausa"])}</p>' if d.get("pausa") else ""
    arte = f'<span><i style="border-color:{F}"></i>Falta arte</span>' if cuenta["arte"] else ""
    return f'''<!doctype html><meta charset="utf-8"><style>
@font-face{{font-family:Bungee;src:url(data:font/ttf;base64,{b64("assets/bungee.ttf")})}}
@page{{size:A4 landscape;margin:0}}*{{box-sizing:border-box;margin:0}}
body{{width:297mm;height:209.5mm;overflow:hidden;background:{H};color:{T};font:400 13.4px/1.45 Inter,"DejaVu Sans",sans-serif;-webkit-print-color-adjust:exact;display:flex;flex-direction:column}}
.bg{{font-family:Bungee;font-weight:400}}
header{{background:{T};color:{H};display:flex;align-items:center;gap:22px;padding:13px 34px;border-bottom:6px solid {L}}}
header img{{height:62px}}header h1{{font:400 21.5px/1.18 Bungee;flex:1;text-wrap:balance}}header p{{font-size:11px;color:#c9c0da;text-align:right;line-height:1.5}}
main{{flex:1;padding:14px 34px 0;display:flex;flex-direction:column}}
h2{{font:400 15px Bungee;margin-bottom:6px}}
.leyenda{{display:flex;gap:20px;font-size:12px;color:#5a5168;align-items:center}}.leyenda i{{display:inline-block;width:10px;height:10px;border-radius:9px;border:2.6px solid;margin-right:6px;vertical-align:-1px}}
.top{{display:flex;justify-content:space-between;align-items:baseline}}
.cols{{display:grid;grid-template-columns:1.12fr 1fr 1fr;gap:26px;margin-top:auto;padding:13px 0 14px;border-top:2px solid {T}}}
ul{{padding-left:15px}}li{{margin-bottom:4px}}li::marker{{color:{F}}}
.kpi{{display:flex;align-items:flex-end;gap:10px;margin-bottom:6px}}.kpi b{{font:400 40px/.95 Bungee;white-space:nowrap}}.kpi span{{font-size:12.4px;color:#5a5168;line-height:1.4}}
.falta{{width:100%;border-collapse:collapse}}.falta td{{padding:4px 0;border-bottom:1px solid #d9cfb8;vertical-align:top}}.falta td:first-child{{font:400 17px Bungee;width:34px}}
footer{{background:{T};color:{H};padding:11px 34px;display:flex;justify-content:space-between;align-items:center;font-size:12px}}footer a{{color:{T};background:{L};font:400 14px Bungee;text-decoration:none;padding:7px 14px;border-radius:4px}}
</style><header><img src="data:image/webp;base64,{b64("assets/logo.webp")}"><h1>{e(d["titulo"])}</h1><p>Informe de avance<br>{e(d["fecha"])}<br>Versión B{ver}</p></header>
<main><div class="top"><h2>La ruta del proyecto</h2><div class="leyenda"><span><i style="background:{L};border-color:{T}"></i>Hecho</span><span><i style="border-color:{A}"></i>Falta programar</span>{arte}<span><i style="border-color:{O}"></i>Falta medir en teléfono</span></div></div>
{ruta(d)}
<div class="cols"><section><h2>Qué se hizo</h2><ul>{li(d["hecho"])}</ul></section>
<section><h2>En qué estamos</h2><div class="kpi"><b>{pct} %</b><span>{h} de {n} tareas del plan cerradas.<br>{avance.SUITES} grupos de pruebas automáticas.</span></div><p>{e(d["ahora"])}</p></section>
<section><h2>Qué falta: {n-h} tareas</h2><table class="falta">{filas}</table>{pausa}</section></div></main>
<footer><span>{e(d["probar"])}</span><a href="{e(d.get("enlace","https://18-z.vercel.app"))}">{e(d.get("boton","18-z.vercel.app"))}</a></footer>'''

def main():
    from playwright.sync_api import sync_playwright
    sal = sys.argv[1] if len(sys.argv) > 1 else "informe.pdf"
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox"]); p = b.new_page(viewport={"width": 1123, "height": 794})
        p.set_content(pagina(), wait_until="load"); p.evaluate("document.fonts.ready")
        corte = p.evaluate("[...document.querySelectorAll('main,section,header')].some(x=>x.scrollHeight>x.clientHeight+1)||document.body.scrollHeight>document.body.clientHeight+1")
        if corte: b.close(); sys.exit("El texto no cabe en una pagina: acorta plan/entrega.json")
        p.pdf(path=sal, prefer_css_page_size=True, print_background=True); b.close()
    n = len(re.findall(rb"/Type\s*/Page[^s]", open(sal, "rb").read()))
    if n != 1: sys.exit(f"El informe salio con {n} paginas")
    print(sal, "· 1 página")
if __name__ == "__main__": main()
