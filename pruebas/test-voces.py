"""B155 · El día que se descompone: quién comenta, con qué cara, y cómo se rompe la señal.

 · cada luchador tiene su reacción en las veinte lecturas (guías 4F a 4L del ilustrador, aprobadas por Simón), y Pedrito, La Mami y Falsate además hablan con
   su propia voz: palabra por palabra la de arte/entregas/<quien>/comentarios.json;
 · nunca se ve la cara de la página anterior, y si el dibujo no llega queda el retrato de siempre, con su frase;
 · quien narra sin haber elegido a nadie (NADIE) usa el retrato de Pedrito pero NO habla por él; El Boris, que no tiene gestos, tampoco;
 · al cambiar de canal lo de antes sigue a la vista hasta que la pantalla se cierra en un punto. La página ya es la nueva para todo lo demás;
 · se oscurece una sola vez, sin destellos; los tres cuadros escondidos salen donde van, y con movimiento reducido no hay nada de esto;
 · la transmisión cabe justa en el hueco de la vitrina, y en el chat cada quien lleva su cara.
"""
import io, json, re
from pathlib import Path
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
import ayuda
from ayuda import ok

R = Path(ayuda.RAIZ); JS = (R / "game/historia.js").read_text(encoding="utf-8")
V = json.loads(re.search(r"/\*voces\*/const VOCES=(\{.*?\});/\*fin\*/", JS, re.S).group(1))
PAG = {"intro": "turno fonderos congreso anuncio plaza estudio cadena".split(), "tele": "repite uno ajuste".split(), "kiosco": "mercurio tercera cuarta segunda siglo planb yahora zelm".split()}
TODAS = sum(PAG.values(), []) + ["insolito", "insolito+"]
ok(set(V) == {"lamon", "tatan", "tiaevelyn", "eltono", "pedrito", "lamami", "falzate", "soajane", "papito", "abuela"} and all(sorted(v) == sorted(TODAS) for v in V.values()), "diez luchadores, cada uno con su reacción en las veinte lecturas", {k: len(v) for k, v in V.items()})
for q in ("pedrito", "lamami", "falzate"):
    c = {x["id"] + ("+" if x.get("vioTele") else ""): [x["celda"], x["texto"]] for x in json.loads((R / f"arte/entregas/{q}/comentarios.json").read_text(encoding="utf-8"))["comentarios"]}
    ok(V[q] == c and all(len(t) <= 86 for _, t in c.values()), f"{q}: sus veinte frases, palabra por palabra las aprobadas, y ninguna pasa de dos líneas")
ok(all(V[q]["cadena"] == 4 and V[q]["uno"] == 4 and V[q]["insolito+"] == 4 and V[q]["cuarta"] == 2 for q in ("lamon", "tatan", "tiaevelyn", "eltono")) and V["lamon"]["plaza"] == 1 and V["tatan"]["plaza"] == 3 and V["tiaevelyn"]["turno"] == 3 and V["eltono"]["ajuste"] == 3, "el susto llega con la cadena vacía y con la mujer de la puerta; la risa, con la empaná")
caras = sorted((R / "assets/gestos").glob("*.webp")); ok(len(caras) == 40 and all(Image.open(x).size == (192, 163) and x.stat().st_size < 12_000 for x in caras), "40 caras livianas: cada quien baja solo las suyas", len(caras))

ABRE = "([q,g,i])=>{const h=q?GRILLA.find(x=>x.id===q):undefined;arena.hidden=false;stage.classList.add('fighting','leyendo');const p={intro:()=>Historia.intro(h),tele:()=>Historia.tele(h),kiosco:()=>Historia.kiosco(Alameda.portadas,h)}[g]();Historia.abrir($('lectura'),p.slice(i),{});}"
VE = """()=>{const c=document.querySelector('.h-capa:not(.antes) .h-ctx'),i=c.querySelector('img'),p=c.querySelector('p'),b=i.getBoundingClientRect(),r=c.getBoundingClientRect(),t=p.getBoundingClientRect(),k=$('lecPie').getBoundingClientRect(),g=document.createRange();g.selectNodeContents(p);const q=g.getBoundingClientRect();
  return {src:i.src.split('/').slice(-2).join('/'),lista:i.complete&&i.naturalWidth>0,dice:p.textContent,cabe:q.bottom<=r.bottom&&q.top>=r.top&&q.right<=k.left,caja:[+(b.width/b.height).toFixed(2),b.left>r.left,b.bottom<r.bottom]}}"""

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox"]); fallos = []

    def nueva(ancho=844, alto=390, red=None, **o):
        pg = b.new_context(viewport={"width": ancho, "height": alto}, service_workers="block", **o).new_page(); pg.set_default_timeout(10000); pg.pide = []
        pg.on("pageerror", lambda e: fallos.append(str(e))); pg.on("request", lambda r: pg.pide.append(r.url.split("/assets/")[-1]))
        if red: red(pg)
        pg.goto(ayuda.servidor(abiertas=True)); pg.evaluate("ended||toTitle(true)"); pg.wait_for_selector("#title.ready"); return pg

    # ---------- la cara y la frase, en las veinte lecturas de cada uno, en el teléfono más chico ----------
    pg = nueva(640, 360, reduced_motion="reduce")
    for q in V:
        mal = []; pg.pide.clear()
        for g, l in PAG.items():
            for i, n in enumerate(l):
                pg.evaluate(ABRE, [q, g, i]); v = V[q][n]; cara, frase = v if isinstance(v, list) else (v, None)
                try: pg.wait_for_function("s=>document.querySelector('.h-ctx img').src.endsWith(s)", arg=f"/gestos/{q}-{cara}-01.webp", timeout=3000)
                except Exception: pass
                r = pg.evaluate(VE)
                if r["src"] != f"gestos/{q}-{cara}-01.webp" or not r["lista"] or (frase and r["dice"] != frase) or not r["cabe"] or r["caja"] != [1.18, True, True]: mal.append((n, r))
        ok(not mal, f"{q}: en las 18 páginas pone la cara que corresponde, dice lo suyo y cabe", mal[:2])
        ok({x for x in pg.pide if x.startswith("gestos/")} <= {f"gestos/{q}-{k}-01.webp" for k in range(1, 5)}, f"{q}: solo se bajan sus caras")
    for q in ("falzate", "pedrito"):      # el extra: recuerda si vio la segunda tele. En esta página ya se vio
        pg.evaluate(ABRE, [q, "kiosco", 7]); pg.wait_for_timeout(380); pg.evaluate("Historia.verExtra()"); r = pg.evaluate(VE); ok(r["dice"] == V[q]["insolito+"][1], f"{q}: en el extra reconoce a la mujer de la tele", r["dice"])
    pg.context.close(); pg = nueva(); pg.evaluate(ABRE, ["falzate", "kiosco", 7]); pg.wait_for_timeout(380); pg.evaluate("Historia.verExtra()"); ok(pg.evaluate(VE)["dice"] == V["falzate"]["insolito"][1], "y si no la vio, no hace como que la conoce")

    # ---------- quien no tiene gestos ----------
    for q, base in ((None, "f-pedrito"), ("elboris", "f-elboris")):
        pg.evaluate(ABRE, [q, "intro", 0]); pg.wait_for_timeout(250); r = pg.evaluate(VE); ok(r["src"] == f"assets/{base}.webp" and r["dice"].startswith("Caña, dicen."), ("quien narra sin haber elegido" if not q else "El Boris") + ": el retrato y el comentario de siempre, no los de otro", r)
    ok(pg.evaluate("Historia.intro({...GRILLA.find(x=>x.id==='lamami'),nuevo:'soajane'})[0].html.includes('Caña, dicen.')"), "un luchador nuevo que pide prestado el cuerpo no pide prestada la voz")

    # ---------- llega tarde, o no llega ----------
    lentas = []; q = nueva(red=lambda p: p.route("**/gestos/lamon-1-01.webp", lambda r: lentas.append(r)))
    q.evaluate(ABRE, ["lamon", "intro", 0]); q.wait_for_timeout(200); ok(q.evaluate(VE)["src"] == "assets/f-lamon.webp", "mientras baja se ve el retrato de siempre, nunca un hueco")
    q.wait_for_timeout(200); q.evaluate("Historia.avanzar()"); q.wait_for_function("document.querySelector('.h-capa:not(.antes) .h-ctx img').src.includes('lamon-2')"); [r.continue_() for r in lentas]; q.wait_for_timeout(400)
    ok(q.evaluate(VE)["src"] == "gestos/lamon-2-01.webp", "si la cara de la página anterior llega tarde, se bota"); q.context.close()
    q = nueva(red=lambda p: p.route("**/gestos/**", lambda r: r.abort())); q.evaluate(ABRE, ["pedrito", "intro", 0]); q.wait_for_timeout(300); r = q.evaluate(VE)
    ok(r["src"] == "assets/f-pedrito.webp" and r["dice"] == V["pedrito"]["turno"][1], "sin el dibujo queda el retrato, y la frase es la suya", r); q.context.close()

    # ---------- el cambio de canal ----------
    MUEVE = "t=>{for(const a of document.getAnimations())if(/^h(Cambio|Nieve|Apagon|Oculto|Antes|Corte[ABC])$/.test(a.animationName)){a.pause();a.currentTime=t}}"
    DEJA = "()=>{const s=setTimeout;window.setTimeout=(f,t,...a)=>t===440?0:s(f,t,...a);Historia.avanzar();window.setTimeout=s;}"
    ESTA = "()=>{const a=document.querySelector('.h-capa.antes'),o=getComputedStyle(document.querySelector('#lecEstatica .oculto'));return [Historia.pagina,a&&getComputedStyle(a).visibility,a&&a.getAttribute('aria-hidden'),a&&a.inert,+o.opacity>0,o.backgroundPosition,lecSigue.textContent.trim()]}"
    pg.evaluate(ABRE, ["lamon", "intro", 0]); ORDEN = PAG["intro"] + ["corte"]; luces = {}; estado = {}
    for i in range(7):
        pg.wait_for_timeout(520); pg.evaluate(DEJA); n = ORDEN[i + 1]; estado[n] = []; luces[n] = []
        for t in (40, 70, 110, 140, 170, 200, 240, 280, 330, 419): pg.evaluate(MUEVE, t); estado[n].append(pg.evaluate(ESTA)); luces[n].append(float(np.asarray(Image.open(io.BytesIO(pg.screenshot())).convert("L").crop((0, 0, 560, 300))).mean()))
        pg.evaluate("document.querySelector('.h-capa.antes')?.remove();for(const a of document.getAnimations())if(a.playState==='paused')a.play()")
    ok(all(e[0][0] == n and e[0][1:4] == ["visible", "true", True] and e[4][1] == "visible" and e[5][1] == "hidden" for n, e in estado.items()), "la página es la nueva desde el toque; lo de antes se ve hasta que la pantalla se cierra, y nadie puede tocarlo ni oírlo", {n: [x[:2] for x in e][:6] for n, e in estado.items()})
    sube = {n: [i for i in range(1, 10) if l[i] > l[i - 1] + 25] for n, l in luces.items()}
    ok(all(min(l) < 6 and l.index(min(l)) in (4, 5) and len(s) <= 2 and all(i >= 5 for i in s) for l, s in zip(luces.values(), sube.values())), "se oscurece una sola vez, al medio, y vuelve sin destellar", [{n: [round(x) for x in l] for n, l in luces.items()}, sube])
    ok({n: (e[1][4], e[1][5]) for n, e in estado.items() if e[1][4]} == {"estudio": (True, "0px 0px"), "cadena": (True, "0px 50%"), "corte": (True, "0px 100%")} and not any(x[4] for e in estado.values() for k, x in enumerate(e) if k != 1), "la mano, la silla y los músicos: un cuadro cada uno, antes de que se cierre", {n: [x[4] for x in e] for n, e in estado.items()})
    pg.evaluate(ABRE, ["lamon", "intro", 0]); pg.wait_for_timeout(400); pg.evaluate("Historia.avanzar()"); pg.wait_for_timeout(560); ok(pg.evaluate("[document.querySelectorAll('.h-capa').length,getComputedStyle(lecEstatica).visibility]") == [1, "hidden"], "y después no queda nada de lo anterior")
    for _ in range(3): pg.wait_for_timeout(352); pg.evaluate("Historia.avanzar()")
    ok(pg.evaluate("document.querySelectorAll('.h-capa').length") <= 2, "pasando rápido nunca se acumulan"); pg.evaluate("Historia.cerrar()"); ok(pg.evaluate("lecHoja.childElementCount") == 0, "al cerrar se suelta todo"); pg.wait_for_timeout(500)

    # ---------- la vitrina ----------
    vit = np.asarray(Image.open(R / "assets/vispera/vitrina-01.webp").convert("RGBA"))[..., 3]
    for w, h in ((844, 390), (960, 540), (1280, 540)):
        q = nueva(w, h); q.evaluate(ABRE, ["lamon", "tele", 1]); r = q.evaluate("()=>{const a=document.querySelector('.h-vitrina').getBoundingClientRect(),p=document.querySelector('.h-pantalla').getBoundingClientRect(),k=1600/a.width;return [(p.left-a.left)*k,(p.top-a.top)*k,(p.right-a.left)*k,(p.bottom-a.top)*k,a.left<=0&&a.right>=innerWidth]}")
        x0, y0, x1, y1 = (int(round(v)) for v in r[:4]); hueco = vit[y0 + 4:y1 - 4, x0 + 4:x1 - 4]; borde = [vit[y0 - 6, (x0 + x1) // 2], vit[y1 + 6, (x0 + x1) // 2], vit[(y0 + y1) // 2, x0 - 6], vit[(y0 + y1) // 2, x1 + 6]]
        ok((hueco < 30).mean() > .985 and min(int(v) for v in borde) > 200 and r[4], f"{w}×{h}: la transmisión llena justo el hueco de la vitrina, y la tienda llega a los bordes", [round(float((hueco < 30).mean()), 3), [int(v) for v in borde], r])
        if w == 844:
            c = q.evaluate("[...document.querySelectorAll('.h-live .h-av')].map(e=>{const [x,y]=getComputedStyle(e).backgroundPosition.split(' ').map(parseFloat);return Math.round(x*3/100)+Math.round(y/100)*4+1})"); ok(c == [8, 5, 2, 8, 4, 5, 7, 1], "en el chat cada quien lleva su cara, y a los contagiados se les nota", c)
        q.context.close()

    # ---------- nada se corre hacia el lado (B156) ----------
    q = nueva(); CORRE = "ids=>ids.filter(i=>{const e=$(i);e.scrollLeft=99;e.scrollTop=99;const r=e.scrollLeft||e.scrollTop;e.scrollLeft=e.scrollTop=0;return r})"
    q.evaluate("SEL.entrar(true)"); q.wait_for_timeout(500); r = q.evaluate("(()=>{const p=$('pg-sel'),x=back.getBoundingClientRect().x;slots.children[7].scrollIntoView({block:'center',inline:'center'});return [p.scrollWidth>p.clientWidth,Math.abs(back.getBoundingClientRect().x-x)]})()"); c = q.evaluate(CORRE, ["stage", "pg-sel"])
    ok(not c and r[1] < .01, "la selección no se corre, aunque su fondo sea más ancho", [c, r]); q.context.close()
    q = nueva(); q.evaluate(ABRE, ["pedrito", "intro", 0]); c = []
    for i in range(6):
        if i: q.evaluate("Historia.avanzar()"); q.wait_for_timeout(480)
        c += q.evaluate(CORRE, ["stage", "lectura", "lecHoja"])
    ok(not c, "ninguna hoja de la historia se corre, aunque su lámina sea más grande", c); q.context.close()

    # ---------- movimiento reducido ----------
    q = nueva(reduced_motion="reduce"); q.evaluate(ABRE, ["lamon", "intro", 4]); q.wait_for_timeout(400); q.evaluate("Historia.avanzar()"); r = q.evaluate("[document.querySelectorAll('.h-capa').length,getComputedStyle(lecEstatica).display,getComputedStyle(document.querySelector('.h-conductor')).backgroundPosition,lectura.getAnimations({subtree:true}).length]")
    ok(r == [1, "none", "0px 100%", 0] or r == [1, "none", "0% 100%", 0], "con movimiento reducido el canal cambia de una vez, y el conductor queda mirando fijo", r); q.context.close()
    ok(not fallos, "sin errores", fallos[:3]); b.close()
ayuda.resumen("test-voces")
