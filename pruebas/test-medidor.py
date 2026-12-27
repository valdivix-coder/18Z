"""B146 · «Medir este teléfono» (medidor.js): un botón en PRUEBAS, y el teléfono hace solo lo que piden A06 a A11.

Aquí se corre entero con números chicos. No acredita ningún teléfono: comprueba que mida de verdad, que no dé por bueno lo que no pudo medir y que no
toque la partida de nadie."""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import ayuda
from ayuda import ok
from playwright.sync_api import sync_playwright
R = Path(ayuda.RAIZ); M = (R / "medidor.js").read_text(encoding="utf-8"); INI = (R / "inicio.html").read_text(encoding="utf-8"); V = json.loads((R / "vercel.json").read_text(encoding="utf-8"))
ok('<script src="medidor.js' not in INI and "medidor.js" not in (R / "sw.js").read_text(encoding="utf-8"), "quien juega nunca baja el medidor: se trae recién con el botón")
limpia = [h for q in V["headers"] for h in q["headers"] if h["key"] == "Clear-Site-Data"]
ok(len(limpia) == 1 and limpia[0]["value"] == '"cache"' and [q["source"] for q in V["headers"] if any(h["key"] == "Clear-Site-Data" for h in q["headers"])] == ["/limpia.txt"] and (R / "limpia.txt").exists(), "lo que se vacía es la caché de archivos, y solo al pedirlo: nunca las partidas", limpia)
ok("localStorage" not in re.sub(r"//[^\n]*", "", M), "el medidor no lee ni escribe donde viven las partidas")

VUELVE = """async ms=>{const pon=v=>{Object.defineProperty(document,'hidden',{value:v,configurable:true});document.dispatchEvent(new Event('visibilitychange'));};pon(true);await new Promise(r=>setTimeout(r,ms));pon(false);}"""
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox"]); fallos = []
    c = b.new_context(viewport={"width": 844, "height": 390}, has_touch=True, is_mobile=True); pg = c.new_page(); pg.set_default_timeout(20000); pg.on("pageerror", lambda e: fallos.append(str(e)))
    # una partida guardada de verdad, en el sitio normal
    pg.goto(ayuda.servidor()); pg.wait_for_function("window.Arena"); pg.evaluate("localStorage.setItem('18z.prueba','intacta')"); ok(pg.evaluate("!document.getElementById('medirTel')&&typeof Medidor==='undefined'"), "en el juego normal no existe")
    raiz = pg.url.split("?")[0]; pg.goto(raiz + "?niveles=1&pares=2&seg=3&fuera=1#elegir"); pg.wait_for_selector("#medirTel"); pg.evaluate("niveles.open||niveles.showModal()"); pg.tap("#medirTel")
    vistos = set()
    for _ in range(400):
        try:
            t = pg.evaluate("document.querySelector('#medidor span')?.textContent||''"); vistos.add(t)
            if pg.evaluate("!!document.getElementById('medSalir')"): break
        except Exception: pass      # se estaba recargando
        pg.wait_for_timeout(60)
    ok({"Arranque 1 de 4", "Arranque 4 de 4", "Un minuto de pelea", "Un minuto con movimiento reducido"} <= vistos, "se recarga solo, pelea solo y dice en qué va", sorted(vistos))
    e = pg.evaluate("Medidor.lee()"); F = e["filas"]
    ok(len(F) == 4 and [f["frio"] for f in F] == [True, False, True, False] and all(0 < f["portada"] < 20000 and f["portada"] >= f["fcp"] and 0 < f["pelea"] < 20000 and 20 <= f["hz"] <= 260 and f["err"] == 0 for f in F), "cada arranque trae su portada, su pelea y la frecuencia de la pantalla", F)
    ok(all(e[k]["cuadros"] > 60 and e[k]["fps"] > 20 and e[k]["peor"] >= e[k]["p95"] >= 5 and e[k]["poderes"] >= 1 and not e[k]["err"] for k in ("pelea", "quieto")), "los dos minutos se pelean de verdad, con especial, y cuentan cuadros", [e["pelea"], e["quieto"]])
    J = lambda: {q[0]: q[2] for q in pg.evaluate("Medidor.juicio(Medidor.lee())")}
    j = J(); ok(j["A11"] is None and j["A09"] is True, "lo que falta se dice: no se da por cumplido", j)

    # lo que decide si cumple, con datos puestos a mano
    casos = pg.evaluate("""()=>{const f=(o={})=>({frio:false,red:false,fcp:300,portada:900,control:900,pelea:1500,hz:60,err:0,...o}),b={t:0,filas:[f({frio:true,red:true}),f(),f({frio:true,red:true}),f()],pelea:{fps:60},quieto:{fps:60},salidas:[0,1,2].map(i=>({id:'x',seg:30,mal:[]}))},
      j=o=>Object.fromEntries(Medidor.juicio({...b,...o}).map(q=>[q[0],q[2]]));
      return {bien:j({}),lenta:j({filas:[...b.filas.slice(0,3),f({portada:1600})]}),pelea:j({filas:[...b.filas.slice(0,3),f({pelea:3100})]}),nunca:j({filas:[...b.filas.slice(0,3),f({pelea:null})]}),sinFrio:j({filas:b.filas.map(q=>({...q,red:false}))}),cojo:j({pelea:{fps:44}}),sinQuieto:j({quieto:{error:'x'}}),
        salio:j({salidas:[b.salidas[0],b.salidas[1],{id:'x',seg:30,mal:['no volvió en pausa']}]}),dos:j({salidas:b.salidas.slice(0,2)}),raro:j({raro:'sí'})};}""")
    ok(all(v is True for v in casos["bien"].values()), "con todo bien, todo cumple", casos["bien"])
    ok(casos["lenta"]["A08"] is False and casos["pelea"]["A09"] is False and casos["nunca"]["A09"] is False and casos["cojo"]["A10"] is False and casos["salio"]["A11"] is False and casos["raro"]["A11"] is False, "manda el peor caso: una sola muestra mala basta para que no cumpla", casos)
    ok(casos["sinFrio"]["A06 y A07"] is None and casos["sinFrio"]["A08"] is None and casos["sinQuieto"]["A10"] is None and casos["dos"]["A11"] is None, "un arranque frío que no vino de la red no cuenta como frío, y lo que no se midió queda en duda", casos)

    # ---------- salir y volver ----------
    pg.tap("#medSalir"); pg.wait_for_function("/Sal a la pantalla/.test(document.querySelector('#medidor span')?.textContent)"); pg.evaluate(VUELVE, 200); pg.wait_for_selector("#medSalir")
    ok("Hacen falta 1" in pg.inner_text("#medidor") and not (pg.evaluate("Medidor.lee().salidas") or [None])[0], "si volvió antes de tiempo, esa salida se repite", pg.inner_text("#medidor")[-120:])
    for i in range(3):
        pg.tap("#medSalir"); pg.wait_for_function("/Sal a la pantalla/.test(document.querySelector('#medidor span')?.textContent)")
        if i: pg.wait_for_timeout(250)
        antes = pg.evaluate("[Arena.state.mode,Arena.state.charge>0,Arena.state.sector]")
        if i == 1: ok(antes[0] == "fight" and antes[1], "la segunda sale con el puño cargando", antes)
        if i == 2: ok(antes[0] == "fight", "la tercera, desde la cabina del tren", antes)
        pg.evaluate(VUELVE, 1150); pg.wait_for_function("document.querySelector('#medidor h2')")
    s = pg.evaluate("Medidor.lee().salidas"); ok([q["id"] for q in s] == ["portada", "carga", "frenada"] and all(q["mal"] == [] and q["seg"] >= 1 for q in s), "las tres vuelven en pausa, sin cargar, en el mismo lugar y sin errores", s)
    ok(pg.evaluate("document.querySelectorAll('[data-raro]').length") == 2, "y pregunta lo único que la máquina no puede oír"); pg.tap('[data-raro="no"]')
    ok(J()["A11"] is True, "con las tres bien y sin sonido raro, A11 cumple", J())
    t = pg.evaluate("Medidor.texto(Medidor.lee())"); filas = t.split("--- plan/mediciones.csv\n")[1].split("\n"); cab = (R / "plan/mediciones.csv").read_text(encoding="utf-8").split("\n")[0].split(",")
    ok(len(filas) == 4 + 2 + 3 and all(len(f.split(",")) == len(cab) for f in filas) and filas[0].split(",")[cab.index("poster_visible_ms")] == str(F[0]["portada"]) and "B1" in t.split("\n")[0], "el texto que se envía trae las filas listas para la planilla, con sus mismas columnas", filas[:2])
    caja = pg.evaluate("(()=>{const r=medidor.getBoundingClientRect();return [r.top>=0,r.bottom<=innerHeight,medidor.scrollWidth<=medidor.clientWidth,[...medidor.querySelectorAll('button')].every(b=>b.getBoundingClientRect().height>=40)]})()"); ok(all(caja), "el resultado cabe en el teléfono", caja)
    pg.tap("#medFuera"); pg.wait_for_function("!location.search"); pg.wait_for_function("window.Arena")
    ok(pg.evaluate("[localStorage.getItem('18z.prueba'),sessionStorage.getItem('18z.medidor.v1')]") == ["intacta", None], "al terminar vuelve al juego normal, con la partida tal como estaba")
    ok(not fallos, "sin errores", fallos[:3]); b.close()
ayuda.resumen("test-medidor")
