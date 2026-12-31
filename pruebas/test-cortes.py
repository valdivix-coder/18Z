"""LOS CORTES · que nada saque de la pelea sin querer, y que un corte no se lleve la partida.

Reportado: «la pantalla se va a blanco y se reinicia la portada». Dos caminos llevan ahi:
 1. el gesto «atras» del telefono, que nace en el mismo canto donde vive la palanca. En B103 dejaba la pagina en blanco
    (caso reproducido con `history.back()`); ahora pausa;
 2. que el sistema mate la pagina (memoria, otra app). No se puede impedir ni oir, pero la siguiente carga nota que la
    anterior no se despidio y ofrece seguir. Aqui se mata de verdad con `chrome://crash`.
No prueba un iPhone: el gesto del canto se mira por su contrato (el toque llega cancelado), no con un dedo.
"""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
import ayuda
from ayuda import ok

INY = (Path(ayuda.RAIZ) / "demo.js").read_text(encoding="utf-8").replace("  return {open,prepare", "window.probe=f=>eval(f);return {open,prepare")

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox"])
    U = ayuda.servidor(); fallos = []

    def contexto():
        c = b.new_context(viewport={"width": 844, "height": 390}, is_mobile=True, has_touch=True); c.add_init_script("window.TODO_ABIERTO=true"); return c      # corta tambien en la Fonda, que hoy esta en desarrollo

    def pagina(ctx, espera="#title.ready"):
        pg = ctx.new_page(); pg.set_default_timeout(12000); pg.on("pageerror", lambda e: fallos.append(str(e)))
        pg.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript", body=INY))
        pg.goto(U)
        if espera == "#title.ready" and pg.evaluate("!skip.hidden"): pg.tap("#casaIr"); pg.tap("#skip")
        pg.wait_for_selector(espera); return pg

    def pelea(pg, h="pedrito", via="true"):
        pg.evaluate("h=>Arena.open(GRILLA.find(x=>x.id===h),%s)" % via, h)
        pg.wait_for_function("Arena.state.mode==='fight'")
    atras = lambda pg: (pg.evaluate("()=>{setTimeout(()=>history.back(),0)}"), pg.wait_for_timeout(350))
    modo = lambda pg: pg.evaluate("window.Arena?Arena.state.mode:'fuera'")

    # ---------- 1 · el gesto «atras» ----------
    ctx = contexto(); pg = pagina(ctx); pelea(pg)
    atras(pg); ok(modo(pg) == "pause", "en plena pelea, «atras» pausa: no deja la pantalla en blanco", [pg.url, modo(pg)])
    pg.tap("#retry"); pg.wait_for_function("Arena.state.mode==='fight'")
    atras(pg); ok(modo(pg) == "pause", "y sigue protegido despues de reanudar", modo(pg))
    atras(pg); ok(modo(pg) == "off" and pg.evaluate("arena.hidden && title.classList.contains('ready')"), "desde la pausa, «atras» lleva a la portada", modo(pg))
    pelea(pg, "lamon", "false"); atras(pg); ok(modo(pg) == "pause", "una segunda pelea tambien esta protegida", modo(pg))
    pg.tap("#retry"); pg.wait_for_function("Arena.state.mode==='fight'")
    pg.evaluate("probe('(()=>{cancelAnimationFrame(frame);p.hp=0;tick();})()')"); m0 = modo(pg)
    atras(pg); atras(pg); ok(m0 in ("result", "life") and modo(pg) == m0, "en el resultado, «atras» no pierde la pantalla", [m0, modo(pg)])
    pg.evaluate("probe('exit()')"); n = pg.evaluate("history.length")
    for _ in range(4): pelea(pg, "pedrito", "false"); pg.evaluate("probe('exit()')")
    ok(pg.evaluate("history.length") <= n + 1, "pelear muchas veces no acumula entradas en el historial", [n, pg.evaluate("history.length")])
    # el canto: el toque llega cancelado sobre los controles, y NO sobre los botones que viven de su clic
    pelea(pg, "pedrito", "false")
    r = pg.evaluate("""()=>{const t=(el,x)=>{const o=new Touch({identifier:1,target:el,clientX:x,clientY:200});const e=new TouchEvent('touchstart',{changedTouches:[o],touches:[o],bubbles:true,cancelable:true});el.dispatchEvent(e);return e.defaultPrevented;};
      return [t(pad,10),t(fight,5),t(fight,innerWidth-5),t(fight,300),t(document.getElementById('pause'),innerWidth-10)]}""")
    ok(r == [True, True, True, True, False], "peleando, el navegador no recibe ningun toque —ni en los cantos ni al centro—; el boton de Pausa si, que vive de su clic", r)
    pg.evaluate("probe('pause()')"); r = pg.evaluate("""()=>{const o=new Touch({identifier:1,target:fight,clientX:5,clientY:200});const e=new TouchEvent('touchstart',{changedTouches:[o],touches:[o],bubbles:true,cancelable:true});fight.dispatchEvent(e);return e.defaultPrevented}""")
    ok(r is True, "y en pausa el lienzo tampoco se lo entrega: ahi tambien se podia ampliar", r)
    ctx.close()

    # ---------- 2 · la pagina muere en plena pelea ----------
    ctx = contexto(); pg = pagina(ctx)
    SEM = dict(version=1, id="lamon", hp=70, lives=2, kills=5, score=2222, elapsed=30, best=3, assist=False, index=2, consumos=[], mesas={})
    pg.evaluate("s=>Fonda.save('lamon',s)", SEM); pelea(pg, "lamon", "'fonda'"); pg.wait_for_timeout(300)
    marca = pg.evaluate("JSON.parse(localStorage.getItem('18z.viva.v1'))")
    ok(marca and marca["hero"] == "lamon" and marca["via"] == "fonda" and marca["fin"] is None, "peleando hay una marca viva: quien, donde y sin despedida", marca)
    pg.evaluate("(()=>{const m=JSON.parse(localStorage.getItem('18z.viva.v1'));m.t=5;localStorage.setItem('18z.viva.v1',JSON.stringify(m))})()"); pg.wait_for_timeout(3500)
    ok(pg.evaluate("Date.now()-JSON.parse(localStorage.getItem('18z.viva.v1')).t") < 3600, "la marca se renueva mientras se pelea: vence por abandono, no por pelea larga")
    try: pg.goto("chrome://crash", timeout=2500)
    except Exception: pass
    p2 = pagina(ctx, "#retomo:not([hidden])")
    t = p2.evaluate("[retomoTit.textContent,retomoTxt.textContent,document.activeElement.id]")
    ok("CORTÓ" in t[0] and "La Mon" in t[1] and t[2] == "retomoSi", "tras un corte de verdad, la portada ofrece seguir y dice con quien y donde", t)
    ok(p2.evaluate("(()=>{const a=retomo.getBoundingClientRect();return document.elementFromPoint(20,20).closest('#retomo')&&document.elementFromPoint(420,360).closest('#retomo')?1:0})()") == 1, "y tapa todo lo demas")
    p2.touchscreen.tap(30, 30); p2.wait_for_timeout(200)
    ok(p2.evaluate("!SEL.abierta && !retomo.hidden"), "un toque al aire no abre otra cosa por debajo")
    c = p2.evaluate("Rastro.cortes()")
    ok(c["n"] == 1 and c["hero"] == "lamon" and "cortes del teléfono: 1" in p2.evaluate("MEDIDA.texto()"), "el corte queda anotado en la medicion local", c)
    p2.tap("#retomoSi"); p2.wait_for_function("Arena.state.mode==='fight'")
    e = p2.evaluate("(()=>{const s=Arena.state;return [s.hero,s.sector,s.lives,s.hp]})()")
    ok(e == ["lamon", 2, 2, 70], "SEGUIR vuelve al mismo luchador, tramo, vidas y salud", e)
    p2.reload(); p2.wait_for_selector("#retomo:not([hidden])")
    ok("ESPERA" in p2.inner_text("#retomoTit") and p2.evaluate("Rastro.cortes().n") == 1, "recargar en plena pelea tambien ofrece seguir, sin contarlo como corte", p2.inner_text("#retomoTit"))
    p2.keyboard.press("Escape")
    ok(p2.evaluate("retomo.hidden && !SEL.abierta && Arena.state.mode==='off'"), "Escape va a la portada")
    p2.reload(); p2.wait_for_selector("#title.ready"); p2.wait_for_timeout(200)
    ok(p2.evaluate("retomo.hidden"), "se ofrece una sola vez")
    ok(p2.evaluate("Fonda.load('lamon').hp") == 70, "y decir que no NO borra la partida guardada")

    # ---------- 3 · cuando NO hay que ofrecer ----------
    pelea(p2, "pedrito", "false"); p2.evaluate("probe('exit()')")
    ok(p2.evaluate("localStorage.getItem('18z.viva.v1')") is None, "salir a la portada borra la marca")
    pelea(p2, "pedrito", "false"); p2.evaluate("probe('pause()')"); p2.reload(); p2.wait_for_selector("#title.ready"); p2.wait_for_timeout(200)
    ok(p2.evaluate("retomo.hidden"), "irse desde la pausa es a proposito: arranque de siempre")
    AHORA = p2.evaluate("Date.now()")
    for nombre, v in (("de hace una hora", dict(v=1, hero="lamon", via="fonda", lugar="x", t=AHORA - 3600e3, fin=None)), ("del futuro", dict(v=1, hero="lamon", via=None, lugar="x", t=AHORA + 9e8, fin="oculta")),
                      ("de un luchador que no pelea", dict(v=1, hero="reserva", via=None, lugar="x", t=AHORA, fin="oculta")), ("rota", "{no"), ("de otro formato", dict(v=9, hero=1))):
        p2.evaluate("v=>localStorage.setItem('18z.viva.v1',v)", v if isinstance(v, str) else json.dumps(v)); p2.reload(); p2.wait_for_selector("#title.ready"); p2.wait_for_timeout(150)
        ok(p2.evaluate("retomo.hidden && localStorage.getItem('18z.viva.v1')===null"), "una marca " + nombre + " se ignora y se limpia")
    p2.evaluate("v=>localStorage.setItem('18z.viva.v1',v)", json.dumps(dict(v=1, hero="lamami", via=None, lugar="Santa Lucía", t=p2.evaluate("Date.now()"), fin="oculta"))); p2.reload(); p2.wait_for_selector("#title.ready"); p2.wait_for_timeout(200)
    ok(p2.evaluate("retomo.hidden && localStorage.getItem('18z.viva.v1')===null"), "una marca de la practica, que ya no existe, no ofrece nada: la portada queda libre")
    p2.evaluate("v=>localStorage.setItem('18z.viva.v1',v)", json.dumps(dict(v=1, hero="lamami", via="alameda", lugar="Alameda", t=p2.evaluate("Date.now()"), fin="oculta"))); p2.reload(); p2.wait_for_selector("#retomo:not([hidden])")
    p2.keyboard.press("Enter"); p2.wait_for_function("Arena.state.mode==='fight'")
    ok(p2.evaluate("Arena.state.hero") == "lamami", "Enter tambien sigue")
    ctx.close()

    # ---------- 4 · la memoria que se devuelve, y la que NO se bota ----------
    ctx = contexto(); pg = ctx.new_page(); pg.set_default_timeout(15000); pg.on("pageerror", lambda e: fallos.append(str(e))); pedidos = []
    pg.on("request", lambda q: pedidos.append(q.url.split("/")[-1]))
    pg.goto(U); pg.tap("#casaIr"); pg.wait_for_function("vid.currentTime>.2"); pg.tap("#skip"); pg.wait_for_selector("#title.ready"); pg.wait_for_timeout(1000)
    ok(pg.evaluate("document.querySelector('#vid canvas').width===1 && !vid.cinta && !vid.lista && vid.paused"), "terminada la intro se suelta todo lo que abrió")
    pg.evaluate("startVideo()"); pg.wait_for_function("vid.currentTime>.2")
    ok(len([x for x in pedidos if x.startswith("volantin")]) == 1, "y repetir la intro la vuelve a tocar desde la memoria, sin bajarla otra vez", pedidos[-5:])
    pg.evaluate("toTitle()"); pg.wait_for_selector("#title.ready")
    pg.evaluate("Arena.open(GRILLA.find(x=>x.id==='eltono'),false)"); pg.wait_for_function("Arena.state.mode==='fight'"); pg.evaluate("document.getElementById('pause').click();document.getElementById('exit').click()")
    n = len([x for x in pedidos if "eltono" in x and x.startswith(("combate", "camina"))]); pg.evaluate("Arena.open(GRILLA.find(x=>x.id==='lamon'),false)"); pg.wait_for_function("Arena.state.mode==='fight'"); pg.evaluate("document.getElementById('pause').click();document.getElementById('exit').click()")
    pg.evaluate("Arena.open(GRILLA.find(x=>x.id==='eltono'),false)"); pg.wait_for_function("Arena.state.mode==='fight'")
    ok(n == 2 and len([x for x in pedidos if "eltono" in x and x.startswith(("combate", "camina"))]) == 2, "volver a un luchador no baja ni descomprime sus dibujos otra vez", n)
    r = pg.evaluate("""async()=>{A.init();for(const c of ['cenizas','elenco','cerro'])await A.buffer(c);const tres=[...A.cache.keys()];await A.buffer('fonda');return [['cenizas','elenco','cerro'].every(x=>tres.includes(x)),A.cache.size]}""")
    ok(not r[0] and r[1] <= 3, "en memoria quedan la que suena, la que viene y las voces: ni un tema mas", r)
    ctx.close()
    ok(not fallos, "sin errores de JavaScript", fallos[:3])
    b.close()
ayuda.resumen("test-cortes")
