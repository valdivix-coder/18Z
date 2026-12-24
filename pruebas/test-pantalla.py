"""LA PANTALLA NO SE AMPLIA (B126). El juego se agrandaba solo sobre los botones, quedaba en blanco y se cerraba.

Son cuatro defensas (ver game/pantalla.js) y cada una tiene que alcanzar SOLA, porque ninguna se cumple igual en todos los
telefonos: Safari ignora la etiqueta y hay reportes de que tambien se salta `touch-action` sobre botones de posicion
absoluta. Por eso aqui se APAGAN las demas y se prueba cada una con el resto ausente; y antes de eso se comprueba que sin
ninguna la pagina SI se amplia, que es lo que demuestra que esta medicion ve el fallo.

Son toques sinteticos en Chromium: no certifica un iPhone. Lo que certifica es que el gesto nunca le llega al navegador.
"""
import re, sys
from playwright.sync_api import sync_playwright
import ayuda
from ayuda import ok

ABIERTA = '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
SUELTO = "<style>*{touch-action:auto!important}</style>"
FALSO = "window.Pantalla={ampliada:false,normaliza(){},vigila(){}};"
W, H = 844, 390


def abre(b, meta=None, css=True, guardian=True, wh=(W, H)):
    ctx = b.new_context(viewport={"width": wh[0], "height": wh[1]}, is_mobile=True, has_touch=True, device_scale_factor=2)
    pg = ctx.new_page(); pg.set_default_timeout(12000)
    pg.fallos = []; pg.on("pageerror", lambda e: pg.fallos.append(str(e)))
    def doc(r):
        t = open(ayuda.JUEGO, encoding="utf-8").read().replace('<script src="identidad.js', ayuda.VISTO + '<script src="identidad.js', 1)
        if meta: t = re.sub(r'<meta name="viewport"[^>]*>', meta, t, count=1)
        if not css: t = t.replace("<body>", SUELTO + "<body>", 1)
        pg.visto = t; r.fulfill(content_type="text/html; charset=utf-8", body=t)
    pg.route(re.compile(r":\d+/(inicio\.html)?(\?.*)?$"), doc)
    if not guardian: pg.route("**/game/pantalla.js*", lambda r: r.fulfill(content_type="application/javascript", body=FALSO))
    pg.visto = ""; pg.goto(ayuda.servidor())
    if (meta and meta not in pg.visto) or (not css and SUELTO not in pg.visto): raise SystemExit("la pagina no salio modificada: esta prueba no mediria nada")
    pg.evaluate("ended||toTitle()"); pg.wait_for_selector("#title.ready")
    c = ctx.new_cdp_session(pg)
    def t(k, *q):
        c.send("Input.dispatchTouchEvent", {"type": k, "touchPoints": [{"x": max(1, min(wh[0] - 1, x)), "y": max(1, min(wh[1] - 1, y)), "id": i} for i, (x, y) in enumerate(q)]})
    pg.t, pg.cdp = t, c
    return pg

escala = lambda pg: round(pg.evaluate("visualViewport.scale"), 2)

def pinza(pg, a, b, sep=130):
    antes = escala(pg)
    pg.t("touchStart", a); pg.wait_for_timeout(30); pg.t("touchStart", a, b)
    for k in range(1, 8):
        pg.t("touchMove", (a[0] - sep * k / 7, a[1]), (b[0] + sep * k / 7, b[1])); pg.wait_for_timeout(16)
    pg.t("touchEnd"); pg.wait_for_timeout(220)
    r = escala(pg); return [antes, r]

# El doble toque no se puede ver ampliar aqui: este Chromium lo trae apagado. Se comprueba lo que lo causa: si el navegador
# recibe entero el segundo toque de una seguidilla, puede ampliar; si se lo quitaron (`defaultPrevented`), no hay gesto.
OIDO = """if(!window.oidos)for(const t of ['touchstart','touchend'])addEventListener(t,e=>oidos.push([t,e.defaultPrevented,e.timeStamp]));window.oidos=[]"""
def toques(pg, x, y, n=4):
    pg.evaluate(OIDO)
    for _ in range(n):
        pg.t("touchStart", (x, y)); pg.wait_for_timeout(20); pg.t("touchEnd"); pg.wait_for_timeout(70)
    # solo cuentan los que siguen a otro en menos de 0,43 s: con el equipo cargado, dos toques pueden quedar mas separados y ya no son seguidilla
    return pg.evaluate("""(()=>{const a=oidos.filter(o=>o[0]==='touchstart'),f=oidos.filter(o=>o[0]==='touchend');return f.map((o,i)=>i&&o[2]-f[i-1][2]<430?o[1]||a[i][1]:null).filter(x=>x!==null)})()""")

def pelea(pg):
    pg.evaluate("Arena.open(GRILLA[0],'metro')"); pg.wait_for_function("Arena.state.mode==='fight'"); pg.wait_for_timeout(60)
def seleccion(pg):
    pg.evaluate("SEL.entrar(true)"); pg.wait_for_timeout(200)
def pausa(pg):
    pelea(pg); pg.evaluate("window.dispatchEvent(new Event('blur'))"); pg.wait_for_function("Arena.state.mode==='pause'")
def album(pg):
    pg.evaluate("titleOn(false);album.hidden=false")
def lectura(pg):
    pg.evaluate("Arena.open(GRILLA[0],true)"); pg.wait_for_function("Arena.state.mode==='fight'"); pg.evaluate("window.dispatchEvent(new Event('blur'))"); pg.evaluate("verNoticias.click()"); pg.wait_for_function("Historia.abierta")

LUGARES = [("portada", lambda pg: None), ("seleccion", seleccion), ("pelea", pelea), ("pausa", pausa), ("banda sonora", album), ("lectura", lectura)]
GESTOS = [("dos dedos separados", (W * .3, H * .8), (W * .6, H * .8), 150), ("palanca y boton", (W * .2, H * .8), (W * .82, H * .8), 60),
          ("dos botones juntos", (W * .78, H * .72), (W * .86, H * .9), 90), ("desde el margen", (20, H * .5), (W - 20, H * .9), 15)]

# Por partes, para correrlas a la vez al trabajar: python3 test-pantalla.py codigo|css|etiqueta|resto. Sin nada, corre todo.
PARTE = sys.argv[1] if len(sys.argv) > 1 else ""
toca = lambda n: PARTE in ("", n)

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox"])

    # ---- 0 · la medicion ve el fallo: sin ninguna defensa, dos dedos amplian y nadie frena el segundo toque
    if toca("etiqueta"):
        pg = abre(b, ABIERTA, css=False, guardian=False)
        r = pinza(pg, *GESTOS[0][1:]); ok(r[1] > 1.5, "control: sin defensas dos dedos SI amplian", r); pg.context.close()
        pg = abre(b, ABIERTA, css=False, guardian=False); pelea(pg)
        r = toques(pg, W * .82, H * .8); ok(r and not any(r), "control: sin defensas los golpes seguidos le llegan enteros al navegador", r); pg.context.close()

    # ---- 1 · cada defensa sola, en cada pantalla
    for parte, nombre, k in (("codigo", "solo el codigo (el caso de Safari)", dict(meta=ABIERTA, css=False)), ("css", "solo el CSS", dict(meta=ABIERTA, guardian=False)),
                             ("etiqueta", "solo la etiqueta", dict(css=False, guardian=False)), ("resto", "las cuatro", {})):
        if not toca(parte): continue
        for lugar, ir in LUGARES:
            pg = abre(b, **k); ir(pg)
            if parte == "css":      # hay navegadores que miran el elemento tocado y no a su padre: cada pieza tiene que decirlo
                r = pg.evaluate("""[...document.querySelectorAll('body *')].filter(e=>e.getClientRects().length&&!e.closest('dialog,svg')&&getComputedStyle(e).pointerEvents!=='none'&&getComputedStyle(e).touchAction!=='none').map(e=>e.id||e.className||e.tagName)""")
                ok(not r, f"{nombre} · {lugar}: ninguna pieza a la vista deja el gesto libre", r[:5])
            for g, a, c, s in GESTOS:
                r = pinza(pg, a, c, s); ok(r[1] == 1, f"{nombre} · {lugar} · {g}: no se amplia", r)
            ok(not pg.fallos, f"{nombre} · {lugar}: sin errores", pg.fallos[:2]); pg.context.close()
    if toca("codigo"):
        for lugar, ir in LUGARES:
            pg = abre(b, ABIERTA, css=False); ir(pg)
            for x, y in ((W * .82, H * .8), (W * .97, H * .97), (W * .5, H * .12)):
                r = toques(pg, x, y); ok(r and all(r), f"solo el codigo · {lugar}: del segundo toque en adelante, el navegador no recibe ninguno", [x, y, r])
                if lugar in ("portada", "pausa", "lectura"): break      # el siguiente punto puede cambiar de pantalla
            pg.context.close()

    if toca("resto"):
        # ---- 2 · la ultima red: si algo la amplio igual, vuelve sola; y el escenario no la persigue
        pg = abre(b, ABIERTA); pelea(pg)      # nace sin escala fija: como un telefono que no hizo caso de la etiqueta
        antes = pg.evaluate("stage.getAttribute('style')")
        pg.evaluate("window.pico=1;visualViewport.addEventListener('resize',()=>{pico=Math.max(pico,visualViewport.scale)})")
        pg.cdp.send("Emulation.setPageScaleFactor", {"pageScaleFactor": 3})
        pg.wait_for_function("pico>2.5&&visualViewport.scale<=1.01", timeout=4000)
        ok(True, "una pagina ampliada por fuera vuelve a su tamano"); ok(pg.evaluate("Arena.state.mode") == "fight", "sin cortar la pelea")
        pg.wait_for_timeout(200); ok(pg.evaluate("stage.getAttribute('style')") == antes, "y el escenario queda donde estaba", [antes, pg.evaluate("stage.getAttribute('style')")])
        # un telefono que no obedece: se avisa y se pausa; al volver a 1 se puede seguir
        r = pg.evaluate("""async()=>{const v=visualViewport,s=stage.getAttribute('style');let e=2,movio=0;
          const o=new MutationObserver(()=>movio++);o.observe(stage,{attributes:true,attributeFilter:['style']});
          Object.defineProperty(v,'scale',{configurable:true,get:()=>e});Object.defineProperty(v,'width',{configurable:true,get:()=>422});
          for(let i=0;i<30;i++){v.dispatchEvent(new Event('scroll'));v.dispatchEvent(new Event('resize'));await new Promise(r=>setTimeout(r,16));}
          await new Promise(r=>setTimeout(r,500));
          const q={modo:Arena.state.mode,texto:stats.textContent,movio,igual:stage.getAttribute('style')===s};
          e=1;delete v.width;v.dispatchEvent(new Event('resize'));await new Promise(r=>setTimeout(r,120));retry.click();await new Promise(r=>setTimeout(r,80));
          return {...q,sigue:Arena.state.mode};}""")
        ok(r["modo"] == "pause" and "dos dedos" in r["texto"], "si el telefono no obedece, se pausa y dice como volver", r)
        ok(r["igual"] and r["movio"] == 0, "con la pagina ampliada el escenario no se rehace ni una vez", r); ok(r["sigue"] == "fight", "y despues se sigue jugando", r)
        # ampliada, los dos dedos se devuelven a la persona: es su forma de volver
        r = pg.evaluate("""()=>{const T=n=>[...Array(n)].map((_,i)=>new Touch({identifier:i,target:fight,clientX:100+i*50,clientY:100}));
          const m=()=>{const e=new TouchEvent('touchmove',{bubbles:true,cancelable:true,touches:T(2),changedTouches:T(2)});fight.dispatchEvent(e);return e.defaultPrevented};
          const uno=m();Object.defineProperty(visualViewport,'scale',{configurable:true,get:()=>2});const dos=m();delete visualViewport.scale;return [uno,dos]}""")
        ok(r == [True, False], "dos dedos: se frenan a tamano normal, se permiten si ya quedo ampliada", r)
        # el segundo dedo se frena al APOYAR, aunque caiga sobre un boton de menu, que vive de su clic: hay telefonos que ya no escuchan despues
        r = pg.evaluate("""()=>{const T=(n,el)=>[...Array(n)].map((_,i)=>new Touch({identifier:i,target:el,clientX:100+i*50,clientY:100}));
          const m=(el,n)=>{const e=new TouchEvent('touchstart',{bubbles:true,cancelable:true,touches:T(n,el),changedTouches:T(n,el).slice(-1)});el.dispatchEvent(e);el.dispatchEvent(new TouchEvent('touchend',{bubbles:true,touches:[],changedTouches:T(n,el)}));return e.defaultPrevented};
          return [m(retry,1),m(retry,2),m(fight,1)]}""")
        ok(r == [False, True, True], "un dedo sobre un boton de menu pasa; dos, o uno en la arena, no", r)
        ok(not pg.fallos, "sin errores", pg.fallos[:2]); pg.context.close()

        # ---- 3 · lo que NO se puede perder: los toques rapidos de los menus cuentan todos, y una sola vez
        pg = abre(b); seleccion(pg)
        pg.evaluate("window.clics=[];document.addEventListener('click',e=>clics.push(e.target.closest('button,input,label')?.id||e.target.closest('.slot')?.getAttribute('aria-label')||'?'),true)")
        vistos = []
        for i in (1, 2, 5, 6, 3, 0):
            q = pg.locator("#slots .slot").nth(i).bounding_box(); pg.t("touchStart", (q["x"] + q["width"] / 2, q["y"] + q["height"] / 2)); pg.wait_for_timeout(20); pg.t("touchEnd"); pg.wait_for_timeout(50)
            vistos.append(pg.evaluate("[...slots.children].findIndex(e=>e.getAttribute('aria-pressed')==='true')"))
        r = pg.evaluate("""()=>{const q=[];const f=e=>q.push([e.detail,e.pointerType]);document.addEventListener('click',f,true);const T=[new Touch({identifier:0,target:slots.children[1],clientX:9,clientY:9})];
          for(let i=0;i<2;i++){slots.children[1].dispatchEvent(new TouchEvent('touchstart',{bubbles:true,cancelable:true,touches:T,changedTouches:T}));slots.children[1].dispatchEvent(new TouchEvent('touchend',{bubbles:true,cancelable:true,touches:[],changedTouches:T}))}
          document.removeEventListener('click',f,true);return q}""")
        ok(r and all(x == [1, "touch"] for x in r), "el clic que repone el guardian es igual al de un dedo", r)
        ok(vistos == [1, 2, 5, 6, 3, 0], "seis retratos tocados en medio segundo: los seis responden", vistos); pg.context.close()
        pg = abre(b); pausa(pg)
        def rapido(sel, n):
            q = pg.locator(sel).bounding_box(); x, y = q["x"] + q["width"] / 2, q["y"] + q["height"] / 2
            for _ in range(n): pg.t("touchStart", (x, y)); pg.wait_for_timeout(20); pg.t("touchEnd"); pg.wait_for_timeout(60)
            pg.wait_for_timeout(120)
        pg.evaluate("window.cambios=0;leftHand.addEventListener('change',()=>cambios++)")
        rapido("#leftLabel", 5); ok(pg.evaluate("[cambios,leftHand.checked]") == [5, True], "cinco toques seguidos a una casilla: cinco cambios", pg.evaluate("[cambios,leftHand.checked]"))
        pg.evaluate("window.eleg=0;esqBotones.addEventListener('click',()=>eleg++);void 0")
        rapido("#esqBotones", 4); ok(pg.evaluate("eleg") == 4, "y a un boton de la pausa: cuatro clics, ni uno mas", pg.evaluate("eleg"))
        r = pg.evaluate("""()=>{const q=[];for(const t of ['contextmenu','selectstart','dragstart','dblclick','gesturestart','gesturechange']){const e=new Event(t,{bubbles:true,cancelable:true});fight.dispatchEvent(e);q.push(e.defaultPrevented)}return q}""")
        ok(all(r), "ni menu de pulsacion larga, ni seleccion, ni arrastre, ni el gesto propio de Safari", r); pg.context.close()
        # una lectura se pasa con el dedo, tocando en cualquier parte, tambien con toques seguidos
        pg = abre(b); lectura(pg); p0 = pg.evaluate("Historia.pagina"); pg.wait_for_timeout(420); pg.touchscreen.tap(W * .4, H * .4); pg.wait_for_timeout(120); p1 = pg.evaluate("Historia.pagina")
        pg.wait_for_timeout(300); pg.touchscreen.tap(W * .4, H * .4); pg.wait_for_timeout(120); ok(p0 != p1 and pg.evaluate("Historia.pagina") not in (p0, p1), "la lectura avanza tocando la hoja", [p0, p1, pg.evaluate("Historia.pagina")]); pg.context.close()
        # las ventanas que se desplazan, se desplazan
        pg = abre(b, wh=(640, 330)); pelea(pg)
        pg.evaluate("Postal.open({stage:1,hero:GRILLA[0],score:10,kills:1,combo:1,seconds:9,assist:false,win:true})"); pg.wait_for_timeout(300)
        pg.evaluate("postal.style.maxHeight='150px'"); alto = pg.evaluate("[postal.scrollHeight,postal.clientHeight]")
        q = pg.locator("#postal").bounding_box(); x, y = q["x"] + q["width"] * .75, q["y"] + q["height"] * .8
        pg.t("touchStart", (x, y))
        for k in range(1, 9): pg.t("touchMove", (x, y - 12 * k)); pg.wait_for_timeout(16)
        pg.t("touchEnd"); pg.wait_for_timeout(200)
        ok(alto[0] > alto[1] and pg.evaluate("postal.scrollTop") > 20, "la postal se puede desplazar con el dedo", [alto, pg.evaluate("postal.scrollTop")]); pg.context.close()

        # ---- 4 · en computador no se toca nada: clic derecho y Ctrl siguen siendo de la persona
        ctx = b.new_context(viewport={"width": 1280, "height": 720}); pg = ctx.new_page(); pg.goto(ayuda.servidor())
        r = pg.evaluate("()=>{const f=(t,o)=>{const e=new (t==='wheel'?WheelEvent:Event)(t,{bubbles:true,cancelable:true,...o});document.body.dispatchEvent(e);return e.defaultPrevented};return [f('contextmenu'),f('wheel',{ctrlKey:true})]}")
        ok(r == [False, False], "en computador quedan el menu y el zoom del navegador", r)
    r = re.search(r'name="viewport" content="([^"]+)"', open(ayuda.JUEGO, encoding="utf-8").read()).group(1)
    ok("FIJA='" + r + "'" in open(ayuda.RAIZ + "/game/pantalla.js", encoding="utf-8").read(), "la etiqueta y el guardian piden la misma escala", r)
    b.close()
ayuda.resumen("test-pantalla")
