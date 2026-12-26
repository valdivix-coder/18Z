"""LOS MANDOS EN EL TELEFONO (B126, B139): un simbolo por boton, ni una letra, vidrio para ver el escenario, y que el toque llegue al que la persona quiso.

Pedido de Simon (B139): «elimina las letras de los botones y deja solo un simbolo; optimiza su diseño y su transparencia para ver mejor el escenario».
Las indicaciones enseñan el simbolo junto a su palabra. Con teclado aparece la tecla (lo mide test-teclado).
Y un dedo no es un punto: un toque en el hueco entre dos botones se le entrega al mas cercano.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
import ayuda
from ayuda import ok

SRC = (Path(ayuda.RAIZ) / "demo.js").read_text(encoding="utf-8")
M = ["hit", "kick", "dodge", "grab"]
CAJAS = """()=>Object.fromEntries(['pad','hit','kick','dodge','grab'].map(i=>{const r=$(i).getBoundingClientRect();return [i,[r.left+r.width/2,r.top+r.height/2,r.width/2]]}))"""
VISTA = """i=>{const e=$(i),v=q=>[...e.querySelectorAll(q)].filter(x=>getComputedStyle(x).display!=='none');return {dibujos:v('svg').length,letra:v('b').map(x=>x.textContent).join(''),palabra:e.innerText.trim(),nombre:e.getAttribute('aria-label'),
  ancho:v('svg').map(x=>Math.round(x.getBoundingClientRect().width))[0]||0}}"""

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path())
    for w, h in ((844, 390), (640, 360), (932, 430)):
        ctx = b.new_context(viewport={"width": w, "height": h}, is_mobile=True, has_touch=True)
        pg = ctx.new_page(); pg.set_default_timeout(12000); fallos = []; pg.on("pageerror", lambda e: fallos.append(str(e)))
        pg.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript", body=SRC.replace("  return {open,prepare", "window.probe=f=>eval(f); return {open,prepare")))
        pg.goto(ayuda.servidor(abiertas=True)); pg.evaluate("ended||toTitle()"); pg.wait_for_selector("#title.ready")
        # JUGAR abre el selector y NO elige a nadie: el mismo toque caia sobre el retrato de abajo
        pg.evaluate("window.antes=SEL.last.id"); pg.tap("#cta"); pg.wait_for_timeout(500)
        r = pg.evaluate("[SEL.abierta,GRILLA[[...slots.children].findIndex(e=>e.getAttribute('aria-pressed')==='true')].id,antes]"); ok(r[0] and r[1] == r[2], f"{w}: JUGAR abre el selector con el personaje de siempre", r)
        pg.evaluate("SEL.salir()"); pg.wait_for_timeout(60); pg.touchscreen.tap(w * .5, h * .3); pg.wait_for_timeout(500)
        r = pg.evaluate("[SEL.abierta,GRILLA[[...slots.children].findIndex(e=>e.getAttribute('aria-pressed')==='true')].id,antes]"); ok(r[0] and r[1] == r[2], f"{w}: tocar la portada al aire, igual", r)
        pg.evaluate("SEL.salir();void Arena.open(GRILLA[0],false)"); pg.wait_for_function("Arena.state.mode==='fight'")
        pg.evaluate("probe('foes=[];reserve=[];p.inv=1e9;spawn=()=>{};next=1e9;0')")
        cdp = ctx.new_cdp_session(pg)
        t = lambda k, *q: cdp.send("Input.dispatchTouchEvent", {"type": k, "touchPoints": [{"x": x, "y": y, "id": i} for x, y, i in q]})
        for mano in (False, True):
            pg.evaluate("v=>arena.classList.toggle('lefty',v)", mano); q = pg.evaluate(CAJAS); quien = f"{w} {'zurda' if mano else 'diestra'}"
            ok(all(q[i][2] * 2 >= 52 for i in M), f"{quien}: ningun mando mide menos de 52 px", {i: round(q[i][2] * 2) for i in M})
            ok(all(((q[i][0] - q[j][0]) ** 2 + (q[i][1] - q[j][1]) ** 2) ** .5 >= q[i][2] + q[j][2] + 6 for i in q for j in q if i < j), f"{quien}: ninguno se monta sobre otro")
            # justo FUERA de cada borde, en ocho direcciones: el toque es del mas cercano
            mal = []
            for i in M:
                for dx, dy in ((1, 0), (.7, .7), (0, 1), (-.7, .7), (-1, 0), (-.7, -.7), (0, -1), (.7, -.7)):
                    x, y = q[i][0] + dx * (q[i][2] + 7), q[i][1] + dy * (q[i][2] + 7)
                    if not (2 < x < w - 2 and 2 < y < h - 2): continue
                    suyo = min(q, key=lambda j: ((x - q[j][0]) ** 2 + (y - q[j][1]) ** 2) ** .5 - q[j][2])
                    t("touchStart", (x, y, 1)); a = pg.evaluate("probe('[...controls.keys(),...(stick!=null?[\"pad\"]:[])]')"); t("touchEnd"); d = pg.evaluate("probe('controls.size+(stick!=null?1:0)')")
                    if a != [suyo] or d: mal.append([i, round(x), round(y), suyo, a, d])
            ok(not mal, f"{quien}: un toque en el hueco va al mando mas cercano y se suelta al levantar", mal[:4])
            x, y = q["pad"][0] + (1 if not mano else -1) * (q["pad"][2] + 30), q["pad"][1] - 20
            t("touchStart", (x, y, 1)); r = pg.evaluate("probe('stick!=null&&Math.abs(dx)>.5')"); t("touchEnd"); ok(r, f"{quien}: la palanca responde aunque el pulgar caiga al lado", r)
            t("touchStart", (w * .5, h * .5, 1)); r = pg.evaluate("probe('controls.size+(stick!=null?1:0)')"); t("touchEnd"); ok(r == 0, f"{quien}: en medio de la pantalla no aprieta nada", r)
            # dos pulgares, con golpes rapidos y mal apuntados: cuentan todos
            pg.evaluate("window.toques=0;window.dado??=$('hit').onpointerdown;$('hit').onpointerdown=e=>{toques++;return dado(e)};void 0")
            pad = (q["pad"][0] + 20, q["pad"][1], 1); t("touchStart", pad); n = 12
            for k in range(n):
                f = 1.06 if k % 3 == 0 else .6; a = (q["hit"][0] + (-1 if k % 2 else .3) * q["hit"][2] * f * .7, q["hit"][1] - q["hit"][2] * f * .7, 2 + k)
                t("touchStart", pad, a); pg.wait_for_timeout(14); t("touchEnd", pad); pg.wait_for_timeout(30)
            t("touchEnd"); r = pg.evaluate("[toques,visualViewport.scale]"); ok(r == [n, 1], f"{quien}: doce golpes rapidos con la palanca tomada: los doce llegan y nada se amplia", r)
        pg.evaluate("arena.classList.remove('lefty')")
        # ---- dibujos con el dedo, letras con el teclado
        pg.evaluate("probe('p.recover=0;p.dodgeCool=0;p.cool=0;draw();0')"); r = {i: pg.evaluate(VISTA, i) for i in M}
        ok(all(v["dibujos"] == 1 and v["letra"] == v["palabra"] == "" and v["ancho"] >= 30 and v["nombre"] for v in r.values()), f"{w}: con el dedo, un símbolo grande en cada mando y ni una letra; el nombre queda para quien no ve la pantalla", r)
        # el escenario se ve a traves: del fondo del boton y no de una opinion
        TRANS = """i=>{const c=getComputedStyle($(i)).backgroundImage;return Math.max(...[...c.matchAll(/rgba?\(([^)]+)\)/g)].map(m=>{const q=m[1].split(/[,/ ]+/).filter(Boolean);return q.length>3?+q[3]:1;}))}"""
        r = {i: pg.evaluate(TRANS, i) for i in M + ["pad"]}; ok(all(v <= .36 for v in r.values()), f"{w}: en reposo los mandos dejan pasar dos tercios del escenario o más, hasta en el borde", r)
        pg.evaluate("$('hit').classList.add('pressed')"); r = pg.evaluate(TRANS, "hit"); pg.evaluate("$('hit').classList.remove('pressed')"); ok(r >= .6, f"{w}: y al apretarlos se llenan", r)
        pg.evaluate("probe('p.recover=30;draw();0')"); r = pg.evaluate(VISTA, "dodge"); ok(r["dibujos"] == 1 and not r["palabra"] and r["nombre"] == "Levantarse" and pg.evaluate("getComputedStyle($('dodge').querySelector('.ic.otro')).display") == "block", f"{w}: en el suelo la esquiva cambia de símbolo: levantarse", r)
        pg.evaluate("probe('p.recover=0;p.dodgeCool=60;draw();0')"); r = [pg.evaluate(VISTA, "dodge")] + pg.evaluate("[60,33,3].map(n=>{probe(`p.dodgeCool=${n};draw();0`);return +$('dodge').style.getPropertyValue('--q')})"); ok(r[0]["dibujos"] == 1 and not r[0]["palabra"] and r[1] < .15 and .4 < r[2] < .6 and r[3] > .9, f"{w}: en espera el aro se va llenando, sin números", r)
        pg.evaluate("probe('p.dodgeCool=0;draw();0')")
        # las indicaciones enseñan el simbolo del boton junto a su palabra
        r = pg.evaluate("""probe(`(()=>{const o={};for(const [t,que] of [['TOCA PUÑO PARA GOLPEAR','hit'],['TOCA PATADA PARA ALEJARLOS','kick'],['TOCA ESQUIVA   ↕','dodge'],['TOCA AGARRE PARA LANZAR','grab']]){dicta(t);const s=coach.querySelectorAll('svg');o[que]=[s.length,s[0]?.innerHTML===$(que).querySelector('.ic').innerHTML,coach.textContent.split(/ +/).join(' ')===t.split(/ +/).join(' ')];}dicta('AVANZA');o.nada=coach.querySelectorAll('svg').length;return o})()`)""")
        ok(all(r[i] == [1, True, True] for i in M) and r["nada"] == 0, f"{w}: cada indicación muestra el mismo símbolo del botón, junto a su palabra", r)
        # lo que se toma se ve en el boton
        r = pg.evaluate("""probe(`(()=>{const c=$('equip').querySelector('canvas'),o=[];for(const t of ['cobre','terremoto','parrilla','bazuca']){muestraOferta({tipo:t});o.push([c.toDataURL().length>2000,c.toDataURL(),$('equip').getAttribute('aria-label')]);}return [o.every(q=>q[0]),new Set(o.map(q=>q[1])).size,o.map(q=>q[2])]})()`)""")
        ok(r[0] and r[1] == 4 and all(x.startswith("Tomar ") and len(x) > 9 for x in r[2]), f"{w}: el botón de tomar muestra el dibujo de lo que se toma, distinto para cada cosa", r)
        # si alguien pasa por detras, el mando se aclara
        r = pg.evaluate("""probe(`(()=>{const x=p.x;const v=c=>{p.x=c;draw();return ['hit','kick','dodge','grab'].filter(i=>$(i).classList.contains('overlap'))};const o=[v(200),v(960-74+(STAGE_W-960)/2-10),v(960-302+(STAGE_W-960)/2)];p.x=x;draw();return o})()`)""")
        ok(r[0] == [] and "hit" in r[1] and "dodge" in r[2] and "hit" not in r[2], f"{w}: el mando que tapa a alguien se aclara, y solo ese", r)
        pg.keyboard.press("s"); r = {i: pg.evaluate(VISTA, i) for i in M}; ok([r[i]["letra"] for i in M] == ["A", "S", "D", "ESPACIO"] and all(v["dibujos"] for v in r.values()), f"{w}: si se conecta un teclado, cada símbolo muestra su tecla", r)
        pg.touchscreen.tap(w * .5, h * .5); r = pg.evaluate(VISTA, "hit"); ok(r["dibujos"] == 1 and not r["letra"], f"{w}: y al primer toque, los dibujos", r)
        ok(not fallos, f"{w}: sin errores", fallos[:3]); ctx.close()
    # pausar y tocar otra cosa de inmediato: el segundo toque tambien cuenta (PAUSA se apaga al tocarla y su clic no llega nunca)
    ctx = b.new_context(viewport={"width": 844, "height": 390}, is_mobile=True, has_touch=True); pg = ctx.new_page(); pg.goto(ayuda.servidor(abiertas=True)); pg.evaluate("ended||toTitle()"); pg.wait_for_selector("#title.ready"); mal = []
    for k in range(6):
        pg.evaluate("void Arena.open(GRILLA[0],false)"); pg.wait_for_function("Arena.state.mode==='fight'"); pg.touchscreen.tap(430, 200) if k % 2 else None      # con y sin un toque justo antes
        c1 = pg.locator("#pause").bounding_box(); pg.touchscreen.tap(c1["x"] + 20, c1["y"] + 20); c2 = pg.locator("#exit").bounding_box(); pg.touchscreen.tap(c2["x"] + c2["width"] / 2, c2["y"] + c2["height"] / 2); pg.wait_for_timeout(120)
        if pg.evaluate("Arena.state.mode") != "off": mal.append([k, pg.evaluate("Arena.state.mode")]); pg.wait_for_timeout(600); pg.evaluate("$('exit').click()")
        pg.wait_for_timeout(120 if k < 3 else 500)
    ok(not mal, "pausar y salir de inmediato: los dos toques cuentan, seis de seis", mal); ctx.close()
    # las indicaciones tampoco nombran teclas en el telefono: se leen todas las del codigo que tienen version para dedo
    ctx = b.new_context(viewport={"width": 844, "height": 390}, is_mobile=True, has_touch=True); pg = ctx.new_page()
    pg.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript", body=SRC.replace("  return {open,prepare", "window.probe=f=>eval(f); return {open,prepare")))
    pg.goto(ayuda.servidor(abiertas=True)); pg.evaluate("ended||toTitle()"); malas = []
    for v in ("alameda", "metro", "combinacion", "linea2", "ramadas", "fonda"):
        pg.evaluate("v=>Arena.open(GRILLA[0],v==='alameda'?true:v)", v); pg.wait_for_function("Arena.state.mode==='fight'")
        r = pg.evaluate("""probe(`(()=>{const q=new Set();for(const f of [()=>{p.recover=9},()=>{p.recover=0;p.dodgeCool=9},()=>{p.dodgeCool=0;if(route.via==='alameda')p.arma={id:'bate',usos:2}},()=>{p.arma=null;p.eq=Equipo.nuevo('terremoto')},()=>{p.eq=Equipo.nuevo('parrilla')},()=>{delete p.eq;held=9},()=>{held=0;p.usedHit=1},()=>{p.usedKick=1},()=>{route.banner=0}]){f();draw();q.add(coach.textContent)}return [...q]})()`)""")
        malas += [[v, x] for x in r if __import__("re").search(r"(^|[^A-ZÁÉÍÓÚÑ])[JKLIEASD](?=\s*(/|\s{2}))|WASD|ESPACIO|FLECHAS|FLECHA DERECHA", x)]; pg.evaluate("dispatchEvent(new Event('blur'));$('exit').click()")
    ok(not malas, "ninguna indicacion del telefono nombra una tecla", malas[:4])
    ok(not __import__("re").search(r"\bSALT(A|O|AS|AR)\b(?! INTRO)", SRC + (Path(ayuda.RAIZ) / "game/metro.js").read_text(encoding="utf-8")) and not pg.query_selector("#jump"), "el salto no existe: ni boton, ni indicacion que lo pida")
    pg.evaluate("void Arena.open(GRILLA[0],true)"); pg.wait_for_function("Arena.state.mode==='fight'"); pg.evaluate("dispatchEvent(new Event('blur'))"); r = pg.inner_text("#stats"); ok("Flechas" not in r and " A " not in r and "Puño" in r or "puño" in r, "la pausa tampoco", r)
    b.close()
ayuda.resumen("test-mandos")
