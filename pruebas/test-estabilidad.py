"""R10 · LA ESTABILIDAD COMO CONTROL PERMANENTE (la matriz I, N, V y S, repetida).

R06–R09 cerraron cada incidente con su caso. Aqui se repite en bloque, por mano, lo que la ficha
pide para que una regresion no vuelva a colarse:

 · 100 secuencias de dedos por mano (pad, ataque, dedo perdido de varias maneras, direccion opuesta)
 · 30 navegaciones por mano (portada, selector, pelea, pausa, doble toque) con UNA sola pantalla activa
 · 20 interrupciones por mano (oculta, pierde el foco, gira, pagehide) con la entrada soltada, la
   pelea en pausa, el reloj quieto y UN solo bucle al volver; y un cambio de tamano de la barra del
   navegador, que NO es una rotacion

Las secuencias son pseudoaleatorias con SEMILLA FIJA: una falla dice cual fue su semilla y sus pasos,
asi que se reproduce. Cada comprobacion distingue la causa (que variante de final, que paso) y mira la
RECUPERACION (el siguiente apoyo valido), no solo que no haya error.

Esto corre en un navegador de escritorio con toques sinteticos: NO certifica ningun telefono. La
validacion fisica (A11) se registra aparte en plan/A11-HARDWARE.md y no se da por hecha.
"""
import random
from pathlib import Path
from playwright.sync_api import sync_playwright
import ayuda
from ayuda import ok

SRC = (Path(ayuda.RAIZ) / "demo.js").read_text()
SECUENCIAS, NAVEGACIONES, INTERRUPCIONES = 100, 30, 20
FINALES = ["normal", "elemento perdido", "cancelado", "cuenta de dedos"]


def contexto(browser, lefty):
    ctx = browser.new_context(viewport={"width": 844, "height": 390}, is_mobile=True, has_touch=True)
    pg = ctx.new_page(); pg.set_default_timeout(12000)
    fallos = []; pg.on("pageerror", lambda e: fallos.append(str(e)))
    pg.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript",
        body=SRC.replace("  return {open,prepare", "window.probe=f=>eval(f); return {open,prepare")))
    pg.goto(ayuda.servidor()); pg.tap("#casaIr"); pg.tap("#skip"); pg.wait_for_selector("#title.ready")
    pg.evaluate("localStorage.setItem('18z.hero','pedrito')"); pg.reload(); pg.wait_for_selector("#title.ready")
    return ctx, pg, fallos


def a_la_pelea(pg, lefty):
    pg.evaluate("SEL.last=GRILLA.find(h=>h.id==='pedrito');SEL.entrar(true)"); pg.wait_for_timeout(450)
    pg.tap("#goBtn"); pg.wait_for_function("Arena.state.mode==='fight'")
    pg.evaluate("l=>arena.classList.toggle('lefty',l)", lefty)
    pg.evaluate("probe('p.inv=9999')")


def estado(pg):
    return pg.evaluate("""probe(`({dx:dx,dy:dy,stick:stick,owners:controls.size,hit:keys.has('hit'),kick:keys.has('kick'),
      right:keys.has('right'),left:keys.has('left'),charge:held,mode:mode})`)""")


with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox"])
    for lefty in (False, True):
        mano = "zurda" if lefty else "diestra"
        ctx, pg, fallos = contexto(b, lefty)
        a_la_pelea(pg, lefty)
        ses = ctx.new_cdp_session(pg)

        def centro(sel, dx=0):
            bb = pg.locator(sel).bounding_box()
            return bb["x"] + bb["width"] / 2 + dx, bb["y"] + bb["height"] / 2

        def toque(tipo, *pts):
            try:
                ses.send("Input.dispatchTouchEvent", dict(type=tipo, touchPoints=[dict(x=x, y=y, id=i) for i, x, y in pts]))
            except Exception as err:
                if tipo == "touchStart" or "Must send a TouchStart" not in str(err): raise   # soltar sin dedos no es un error

        def mundo():
            return pg.evaluate("probe('Math.round(route.cam+p.x)')")

        def pasos(n):
            pg.evaluate("n=>probe('(()=>{cancelAnimationFrame(frame);for(let i=0;i<'+n+';i++)tick();})()')", n)

        pg.evaluate("""()=>{window.__perder=false;
          for(const t of ['pointerup','pointercancel','lostpointercapture'])for(const el of [pad,hit,kick])
            el.addEventListener(t,e=>{if(window.__perder)e.stopImmediatePropagation()},true);
          for(const t of ['pointerup','pointercancel','lostpointercapture'])
            window.addEventListener(t,e=>{if(window.__perderTodo)e.stopImmediatePropagation()},true);}""")

        # ---------- 100 secuencias de dedos ----------
        rng = random.Random(1800 + (1 if lefty else 0))
        malas = []
        nid = 10
        for n in range(SECUENCIAS):
            pg.evaluate("probe('route.cam=0;p.x=420;p.y=420;p.attack=p.cool=p.hurt=p.recover=p.height=0;held=0;queued=null')")
            dir1 = rng.choice([1, -1]); ataque = rng.choice(["hit", "kick", None]); final = rng.choice(FINALES)
            orden_fin = rng.choice(["pad primero", "ataque primero"])
            if final == "cuenta de dedos":
                ataque = None                    # sin otro dedo vivo la cuenta SI es fiable: cero dedos, cero contactos
            traza = dict(n=n, dir1=dir1, ataque=ataque, final=final, orden=orden_fin)
            nid += 3
            fp = (nid, *centro("#pad", 22 * dir1))
            toque("touchStart", fp)
            pasos(2)
            e = estado(pg)
            if not (e["dx"] * dir1 > .3 and e["stick"] is not None):
                malas.append((traza, "el pad no tomo el dedo", e)); toque("touchEnd"); continue
            fa = None
            if ataque:
                fa = (nid + 1, *centro("#" + ataque))
                toque("touchStart", fp, fa)
            # el dedo del pad termina (o pasa lo que se esta probando)
            if final == "elemento perdido":
                pg.evaluate("window.__perder=true")
            if final == "cancelado":
                toque("touchCancel")
                fa = None                        # el cancelado se lleva TODOS los contactos
            elif final == "cuenta de dedos":
                pg.evaluate("window.__perderTodo=true")      # se pierden los finales de puntero hasta en la ventana
                toque("touchEnd", fp)
            else:
                toque("touchEnd", fp)
            pg.evaluate("window.__perder=false;window.__perderTodo=false")
            e = estado(pg)
            # CAUSA 1: movimiento residual tras perder el dedo del pad
            if e["dx"] != 0 or e["dy"] != 0 or e["stick"] is not None:
                malas.append((traza, "residuo del pad tras soltar", e))
            # CAUSA 2: el otro dedo (si sigue vivo) NO se toca; si se cancelo todo, no queda nada
            if fa and final != "cancelado":
                if ataque and not e[ataque]:
                    malas.append((traza, "el ataque del otro dedo se perdio", e))
            if final == "cancelado" and (e["hit"] or e["kick"] or e["owners"]):
                malas.append((traza, "cancelar dejo contactos vivos", e))
            # RECUPERACION: el siguiente apoyo, en la direccion OPUESTA, manda en el primer paso libre
            f2 = (nid + 2, *centro("#pad", -22 * dir1))
            vivos = [fa] if (fa and final != "cancelado") else []
            toque("touchStart", *vivos, f2)
            x0 = mundo(); e2 = estado(pg); pasos(8)
            camina = (ataque != "kick") or None      # una patada en curso detiene la marcha: eso es del juego, no un residuo
            if not (e2["dx"] * dir1 < -.3 and (camina is None or mundo() * dir1 < x0 * dir1)):
                malas.append((traza, "la direccion opuesta no se tomo al instante", e2, [x0, mundo()],
                              pg.evaluate("probe(`({a:p.attack,h:p.hurt,r:p.recover,l:route.locked,g:!!p.grip,c:p.cool,f:foes.length,fz:freeze,mv:p.moving,k:[...keys]})`)")))
            # todo termina en el orden elegido y no queda NADA
            if orden_fin == "pad primero":
                toque("touchEnd", f2); toque("touchEnd", *vivos) if vivos else None
            else:
                toque("touchEnd", *vivos) if vivos else None; toque("touchEnd", f2)
            toque("touchEnd")
            e3 = estado(pg)
            if e3["dx"] or e3["dy"] or e3["stick"] is not None or e3["owners"] or e3["hit"] or e3["kick"] or e3["right"] or e3["left"]:
                malas.append((traza, "quedo algo vivo al terminar", e3))
        ok(not malas, f"{SECUENCIAS} secuencias de dedos por mano sin incidentes ({mano})", malas[:3])
        ok(not fallos, f"secuencias {mano}: cero errores sin tratar", fallos[:2])
        ctx.close()

        # ---------- 30 navegaciones ----------
        ctx, pg, fallos = contexto(b, lefty)
        malas = []

        def pantallas():
            return pg.evaluate("""()=>[SEL.abierta,!arena.hidden,!album.hidden,
              title.classList.contains('ready')&&!SEL.abierta&&arena.hidden&&album.hidden].filter(Boolean).length""")
        for n in range(NAVEGACIONES):
            tipo = n % 5
            if pg.evaluate("!arena.hidden"):
                pg.tap("#pause"); pg.wait_for_function("Arena.state.mode==='pause'")
                pg.tap("#change" if n % 2 else "#exit"); pg.wait_for_timeout(260)
            if not pg.evaluate("SEL.abierta"):
                pg.evaluate("SEL.entrar(true)"); pg.wait_for_function("SEL.abierta"); pg.wait_for_timeout(300)
            if tipo == 0:                       # entrar y volver
                pg.tap("#back"); pg.wait_for_timeout(300)
                if pantallas() != 1: malas.append((n, "tras volver", pantallas()))
                continue
            if tipo == 1:                       # doble toque deliberado sobre iniciar: UNA pelea
                bb = pg.locator("#goBtn").bounding_box()
                pg.touchscreen.tap(bb["x"] + bb["width"] / 2, bb["y"] + bb["height"] / 2)
                pg.touchscreen.tap(bb["x"] + bb["width"] / 2, bb["y"] + bb["height"] / 2)
            else:
                pg.tap("#goBtn")
            pg.wait_for_function("Arena.state.mode==='fight'", timeout=12000)
            if pantallas() != 1: malas.append((n, "en pelea", pantallas()))
            pg.wait_for_timeout(120)
            if pg.evaluate("Arena.state.mode") != "fight": malas.append((n, "la pelea no se sostuvo", pg.evaluate("Arena.state.mode")))
        ok(not malas, f"{NAVEGACIONES} navegaciones por mano con una sola pantalla activa ({mano})", malas[:3])
        ok(not fallos, f"navegaciones {mano}: cero errores sin tratar", fallos[:2])
        ctx.close()

        # ---------- 20 interrupciones ----------
        ctx, pg, fallos = contexto(b, lefty)
        a_la_pelea(pg, lefty)
        ses = ctx.new_cdp_session(pg)
        malas = []
        TIPOS = ["oculta", "foco", "giro", "pagehide", "barra"]
        for n in range(INTERRUPCIONES):
            tipo = TIPOS[n % 5]
            if pg.evaluate("Arena.state.mode") != "fight":
                pg.tap("#retry"); pg.wait_for_function("Arena.state.mode==='fight'")
            pg.evaluate("probe('route.cam=0;p.x=420;p.y=420;p.inv=9999')")
            fp = (1, *centro("#pad", 22)); fa = (2, *centro("#hit"))
            toque("touchStart", fp); toque("touchStart", fp, fa); pasos(30)
            pg.evaluate("probe('frame=requestAnimationFrame(loop)')")
            antes = pg.evaluate("Arena.state.steps")
            if tipo == "oculta":
                pg.evaluate("()=>{Object.defineProperty(document,'hidden',{configurable:true,get:()=>true});document.dispatchEvent(new Event('visibilitychange'))}")
            elif tipo == "foco":
                pg.evaluate("window.dispatchEvent(new Event('blur'))")
            elif tipo == "giro":
                pg.set_viewport_size({"width": 390, "height": 844})
            elif tipo == "pagehide":
                pg.evaluate("window.dispatchEvent(new Event('pagehide'))")
            else:
                pg.set_viewport_size({"width": 844, "height": 360})     # la barra del navegador NO es una rotacion
            pg.wait_for_timeout(250)
            e = estado(pg)
            if tipo == "barra":
                if e["mode"] != "fight": malas.append((n, tipo, "una barra del navegador no debe pausar", e["mode"]))
                toque("touchEnd")
                pg.set_viewport_size({"width": 844, "height": 390}); pg.wait_for_timeout(150)
                continue
            if e["mode"] != "pause": malas.append((n, tipo, "no quedo en pausa", e["mode"]))
            if e["dx"] or e["stick"] is not None or e["owners"] or e["hit"] or e["charge"]:
                malas.append((n, tipo, "entrada sin soltar tras la interrupcion", e))
            p1 = pg.evaluate("Arena.state.steps"); pg.wait_for_timeout(300)
            if pg.evaluate("Arena.state.steps") != p1: malas.append((n, tipo, "el reloj corrio en pausa"))
            toque("touchEnd")
            if tipo == "oculta":
                pg.evaluate("()=>{delete document.hidden;document.dispatchEvent(new Event('visibilitychange'))}")
            if tipo == "giro":
                pg.set_viewport_size({"width": 844, "height": 390}); pg.wait_for_timeout(200)
            pg.tap("#retry"); pg.wait_for_function("Arena.state.mode==='fight'")
            s0 = pg.evaluate("Arena.state.steps"); pg.wait_for_timeout(400)
            av = pg.evaluate("Arena.state.steps") - s0
            if not (0 < av < 40): malas.append((n, tipo, "no corre UN solo bucle al volver", av))
            e = estado(pg)
            if e["dx"] or e["owners"] or e["hit"]: malas.append((n, tipo, "residuo al volver", e))
        ok(not malas, f"{INTERRUPCIONES} interrupciones por mano sin incidentes ({mano})", malas[:3])
        ok(not fallos, f"interrupciones {mano}: cero errores sin tratar", fallos[:2])
        ctx.close()
    b.close()
ayuda.resumen("test-estabilidad")
