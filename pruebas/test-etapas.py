"""B138 · Las etapas 3 y 4 cerradas mientras se desarrollan.

Lo que se vigila, con el juego tal como lo recibe quien juega (nada de atajos):
 · la campaña termina al detener el tren, con un cierre que lo dice y un botón que NO lleva a las Ramadas;
 · ni la portada, ni el selector, ni el recibo, ni una partida cortada, ni pedirlo por código entran a una etapa cerrada;
 · lo que alguien tenía guardado ahí no se toca, se le dice que está guardado, y vuelve entero al abrirlas;
 · abrirlas es cambiar UN número; y el selector de pruebas las sigue ofreciendo a quien desarrolla.
"""
import json, re
from pathlib import Path
from playwright.sync_api import sync_playwright
import ayuda
from ayuda import ok

R = Path(ayuda.RAIZ); HTML = (R / "inicio.html").read_text(encoding="utf-8")
INY = (R / "demo.js").read_text(encoding="utf-8").replace("  return {open,prepare", "window.probe=f=>eval(f);return {open,prepare")
ok(re.findall(r"const ETAPAS_LISTAS=(\d);", HTML) == ["2"] and HTML.count("ETAPAS_LISTAS") == 2, "un solo número decide qué etapas están abiertas")
CON = lambda n: ayuda.servidor(cambia=("const ETAPAS_LISTAS=2;", f"const ETAPAS_LISTAS={n};")).replace("127.0.0.1", "juego.prueba")      # lo que pasara el dia que se abran
GUARDADO = lambda via, **k: json.dumps({"version": 1, "id": "lamon", "index": 1, "hp": 70, "lives": 2, "kills": 60, "score": 9000, "elapsed": 300, "best": 9, "assist": False, "consumos": [], "mesas": {}, **k})

with sync_playwright() as pw:
    # con nombre propio y no «localhost»: en el computador de desarrollo se puede abrir cualquier etapa por codigo, y aqui se mide lo que recibe el publico
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox", "--host-resolver-rules=MAP juego.prueba 127.0.0.1", "--no-proxy-server"]); fallos = []; LOCAL = ayuda.servidor(); U = LOCAL.replace("127.0.0.1", "juego.prueba")

    def nueva(listas=None, sufijo=""):
        ctx = b.new_context(viewport={"width": 844, "height": 390}, is_mobile=True, has_touch=True, service_workers="block"); pg = ctx.new_page(); pg.set_default_timeout(15000); pg.on("pageerror", lambda e: fallos.append(str(e)))
        pg.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript", body=INY))
        pg.goto((LOCAL if sufijo else CON(listas) if listas else U) + sufijo); pg.evaluate("ended||toTitle()"); pg.wait_for_selector("#title.ready"); return pg
    P = lambda pg, js: pg.evaluate("s=>probe(s)", "(()=>{" + js + "})()")
    lugar = lambda pg: (pg.wait_for_function("Arena.state.mode==='fight'"), P(pg, "return [route.via,hero.id]"))[1]
    guardadas = lambda pg: pg.evaluate("Object.fromEntries(Object.entries(localStorage).filter(([k])=>/ramadas|fonda/i.test(k)))")

    # ---------- 1 · el final de lo que hay ----------
    pg = nueva()
    pg.evaluate("async()=>{Linea2.save('lamon',{...Linea2.create('lamon',false).safe,index:2,mc:true,sinMc:true,kills:80,score:9000});await Arena.open(GRILLA.find(x=>x.id==='lamon'),'linea2');}"); lugar(pg)
    r = P(pg, "return [location.hostname,via.id,!!via.sigue,!!siguiente()]")
    ok(r == ["juego.prueba", "linea2", True, False], "la Línea 2 tiene continuación, pero hoy está cerrada", r)
    P(pg, """cancelAnimationFrame(frame);route.tren=null;entrarTren('intro');for(let i=0;i<4000&&mode==='fight';i++){freeze=0;p.inv=9;const f=route.tren?.fase;if(f==='conductor')damage(route.tren.e,999,1,'kick');if(i%7===0){press('hit');release('hit');}
      if(f==='freno'&&!enMando()){release('left');press(p.x<Cabina.MANDO?'right':'left');}else if(f){release('left');release('right');}else{clearInput();p.x=800;}tick();}clearInput();""")
    r = pg.evaluate("[Arena.state.mode,report.innerText,retry.textContent]")
    ok(r[0] == "result" and "CONTINUARÁ" in r[1].upper() and "RAMADAS" in r[1].upper() and "OTRA VEZ" in r[2].upper(), "detener el tren cierra la campaña: lo dice, promete lo que viene y ofrece jugar de nuevo", r)
    ok("RAMADAS  ▸" not in r[1].upper() and "SEGUIR" not in r[2].upper(), "sin ofrecer entrar a lo que no está", r)
    ok(guardadas(pg) == {}, "y sin crear una partida en la etapa cerrada", guardadas(pg))
    pg.wait_for_timeout(800); pg.tap("#retry"); r = lugar(pg)
    ok(r == ["alameda", "lamon"] and P(pg, "return [route.safe.index,score,kills]") == [0, 0, 0], "OTRA VEZ parte otra campaña desde la Alameda", r); pg.context.close()

    # ---------- 2 · quien ya tenia partida en el parque ----------
    for via, clave in (("ramadas", "Ramadas"), ("fonda", "Fonda")):
        pg = nueva(); G = GUARDADO(via)
        pg.evaluate("([c,g])=>{window[c]||0;const s=JSON.parse(g);({Ramadas,Fonda})[c].save('lamon',{...({Ramadas,Fonda})[c].create('lamon',false).safe,...s});localStorage.setItem('18z.hero','lamon');}", [clave, G])
        antes = guardadas(pg); pg.reload(); pg.wait_for_selector("#title.ready"); pg.wait_for_timeout(150)
        ok(antes and pg.evaluate(f"({clave}.load('lamon')||{{}}).score") == 9000, f"{via}: hay partida guardada", antes)
        ok(pg.evaluate("$('roster').hidden || !/RAMADAS|FONDA/i.test($('roster').textContent)"), f"{via}: la portada no ofrece seguir ahí", pg.evaluate("$('roster').textContent"))
        d = pg.evaluate("SEL.destinoDe(GRILLA.find(x=>x.id==='lamon'))"); ok(d not in ("ramadas", "fonda", "recibo", "final"), f"{via}: el destino del luchador no es la etapa cerrada", d)
        pg.tap("#cta"); pg.tap(".slot:nth-child(%d)" % (1 + pg.evaluate("GRILLA.findIndex(h=>h.id==='lamon')"))); pg.wait_for_timeout(250)
        t = pg.inner_text("#pg-sel").upper(); ok("GUARDADA" in t and "VUELVE PRONTO" in t, f"{via}: el selector le dice que su partida está guardada", t[:300])
        pg.tap("#goBtn"); r = lugar(pg); ok(r[0] == "alameda", f"{via}: y al jugar parte una campaña", r)
        pg.evaluate("probe('exit()')")
        for pide in (f"'{via}'", "'recibo'"):
            pg.evaluate("Arena.open(GRILLA.find(x=>x.id==='lamon'),%s)" % pide); r = lugar(pg); ok(r[0] not in ("ramadas", "fonda"), f"{via}: ni pidiéndolo por código ({pide})", r); pg.evaluate("probe('exit()')")
        pg.evaluate("v=>localStorage.setItem('18z.viva.v1',JSON.stringify({v:1,hero:'lamon',via:v,lugar:'x',t:Date.now(),fin:'oculta'}))", via); pg.reload(); pg.wait_for_selector("#title.ready"); pg.wait_for_timeout(200)
        ok(pg.evaluate("retomo.hidden"), f"{via}: una partida cortada ahí tampoco la reabre")
        ok(guardadas(pg) == antes, f"{via}: después de todo eso el guardado sigue idéntico", [antes, guardadas(pg)]); pg.context.close()
        # el dia que se abra
        ctx = b.new_context(viewport={"width": 844, "height": 390}, service_workers="block"); pg = ctx.new_page(); pg.set_default_timeout(15000); pg.on("pageerror", lambda e: fallos.append(str(e)))
        ctx.add_init_script("for(const [k,v] of Object.entries(%s))localStorage.setItem(k,v)" % json.dumps(antes)); pg.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript", body=INY)); pg.goto(CON(4)); pg.evaluate("ended||toTitle()"); pg.wait_for_selector("#title.ready")
        d = pg.evaluate("SEL.destinoDe(GRILLA.find(x=>x.id==='lamon'))"); pg.evaluate("Arena.open(GRILLA.find(x=>x.id==='lamon'),'%s')" % via); r = lugar(pg)
        ok(d == via and r == [via, "lamon"] and P(pg, "return [score,p.hp,route.safe.index]") == [9000, 70, 1], f"{via}: cambiando el número a 4, la partida vuelve donde estaba", [d, r]); ctx.close()

    # ---------- 3 · un numero a la vez, y las pruebas ----------
    pg = nueva(3); ok(pg.evaluate("[etapaAbierta('ramadas'),etapaAbierta('fonda'),etapaAbierta('linea2'),etapaAbierta('alameda')]") == [True, False, True, True], "con 3 se abre solo las Ramadas"); pg.context.close()
    pg = nueva(sufijo="?niveles=1"); ok(pg.evaluate("[etapaAbierta('ramadas'),etapaAbierta('fonda')]") == [True, True], "el selector de pruebas las sigue ofreciendo"); pg.context.close()
    ok(not fallos, "sin errores", fallos[:3]); b.close()
ayuda.resumen("test-etapas")
