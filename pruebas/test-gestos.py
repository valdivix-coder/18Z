"""Entrada con teclado, ratón y pantalla táctil."""
import asyncio
from playwright.async_api import async_playwright
import ayuda
from ayuda import ok

async def main():
    async with async_playwright() as pw:
        b, pg, errores, malas = await ayuda.abrir(pw)
        await ayuda.al_titulo(pg, 900)
        await pg.click('#cta')
        ok(await pg.evaluate("SEL.abierta"),"entrar por portada")
        # Lo que se comprueba es LA REGLA de navegacion —derecha suma
        # uno y la lista da la vuelta; arriba y abajo cambian de fila, y son
        # tres: `VECINO`, con las fichas que de verdad caben en la primera—,
        # no los nombres que hoy caen en cada casilla. Escrito con
        # nombres fijos, el orden alfabetico de la grilla rompio cinco
        # comprobaciones de golpe sin que la navegacion tuviera nada.
        VECINO = ("([k,dir])=>{const y=[...document.querySelectorAll('#slots .slot')].map(e=>e.offsetTop),n=y.length,"
                  "C=y.filter(v=>v===y[0]).length;const j=k+dir*C;return GRILLA[j<0||j>=n?k:j].nom.toUpperCase()}")
        async def nombre_en(off):
            return await pg.evaluate(
                "o=>GRILLA[(GRILLA.findIndex(h=>h.nom.toUpperCase()===p1NameTxt.textContent)"
                "+o+GRILLA.length)%GRILLA.length].nom.toUpperCase()", off)
        esp = await nombre_en(1)
        await pg.keyboard.press("ArrowRight")
        ok(await pg.evaluate("p1NameTxt.textContent")==esp, "derecha", esp)
        esp = await pg.evaluate(f"({VECINO})([GRILLA.findIndex(h=>h.nom.toUpperCase()===p1NameTxt.textContent),1])")
        await pg.keyboard.press("ArrowDown")
        ok(await pg.evaluate("p1NameTxt.textContent")==esp, "abajo", esp)
        # Las doce fichas ya pelean. Simular una vacante solo durante este caso negativo.
        ok(await pg.evaluate("GRILLA.length===12 && GRILLA.every(h=>h.power)"),"doce disponibles")
        poder = await pg.evaluate("()=>{const h=GRILLA.find(h=>h.id==='falzate'),v=h.power;h.power=false;return v}")
        await ayuda.tocar_casilla(pg, await pg.evaluate("GRILLA.findIndex(h=>!h.power)"))
        ok(await pg.evaluate("GRILLA[(GRILLA.findIndex("
                             "h=>h.nom.toUpperCase()===p1NameTxt.textContent))].power")
           in (None, False),
           "y esa casilla es una ficha, no un jugable")
        ok(await pg.evaluate("SEL.abierta && goBtn.disabled && !available.hidden"),"ficha sin combate")
        await pg.keyboard.press("Enter")
        ok(await pg.evaluate("SEL.abierta && !goBtn.disabled"),"ver jugables sin empezar partida")
        await pg.evaluate("v=>{GRILLA.find(h=>h.id==='falzate').power=v}",poder)
        await pg.keyboard.press("Escape")
        ok(await pg.evaluate("!SEL.abierta"),"Escape cierra")
        # El foco queda donde lo dejo `salir()` —el boton de portada—, y
        # de ahi depende que Enter abra: el manejador global se aparta
        # cuando hay un boton enfocado y deja que el click de teclado de
        # ESE boton haga el trabajo. Se fija el foco a proposito en vez
        # de confiar en lo que quedo de los pasos anteriores, que es de
        # donde venia que esta comprobacion fallara a veces.
        # Y se espera a que la portada vuelva a estar ARMADA: `salir()`
        # la rehace, y un boton deshabilitado no recibe ni el evento
        # —es la misma regla que ya obligo a usar `aria-disabled` en
        # CONTINUAR—. Sin esta espera, el Enter caia en el vacio.
        await pg.wait_for_function("!document.getElementById('cta').disabled", timeout=4000)
        await pg.evaluate("document.getElementById('cta').focus()")
        await pg.keyboard.press("Enter")
        # Se ESPERA el estado en vez de leerlo en el acto: `SEL.entrar()`
        # monta la grilla y arranca la guardia procedural del personaje
        # seleccionado, asi que el cuadro siguiente al Enter puede llegar
        # tarde. Leyendolo de inmediato, la prueba fallaba a veces por el
        # reloj y no por la app.
        try:
            await pg.wait_for_function("SEL.abierta", timeout=4000)
        except Exception:
            pass
        ok(await pg.evaluate("SEL.abierta"),"Enter abre")
        # Cada flecha se mide desde una casilla CONOCIDA, tocada justo
        # antes, en vez de encadenar movimientos relativos. Encadenando,
        # un solo paso que no se aplique corre todas las expectativas y
        # fallan tres comprobaciones por un motivo que no es el suyo.
        async def desde(id_base, tecla, salto):
            # Cada caso ABRE el selector si hiciera falta. Encadenado
            # detras de los pasos anteriores, un Escape o un Enter que
            # cayera donde no corresponde dejaba el selector cerrado y
            # las tres comprobaciones fallaban por algo que no estaban
            # mirando. Cada una se para sola.
            if not await pg.evaluate("SEL.abierta"):
                await pg.evaluate("SEL.entrar()")
                await pg.wait_for_function("SEL.abierta", timeout=4000)
                await pg.wait_for_timeout(300)
            k = await ayuda.indice(pg, id_base)
            await ayuda.tocar_casilla(pg, k)
            await pg.wait_for_timeout(160)
            esperado = await pg.evaluate(VECINO, [k, -1 if tecla=="ArrowUp" else 1]) if salto is None else await pg.evaluate(
                "([k,o])=>GRILLA[(k+o+GRILLA.length)%GRILLA.length].nom.toUpperCase()",
                [k, salto])
            await pg.keyboard.press(tecla)
            await pg.wait_for_timeout(160)
            return esperado, await pg.evaluate(
                "SEL.abierta ? p1NameTxt.textContent : 'SELECTOR CERRADO'")
        e1, r1 = await desde("pedrito", "ArrowLeft", -1)
        ok(r1 == e1, "izquierda circular", {"esperado": e1, "real": r1})
        e2, r2 = await desde("elboris", "ArrowUp", None)
        ok(r2 == e2, "arriba en la primera fila respeta el borde", {"esperado": e2, "real": r2})
        e3, r3 = await desde("pedrito", "ArrowDown", None)
        ok(r3 == e3, "abajo en la tercera fila respeta el borde", {"esperado": e3, "real": r3})
        # Y la eleccion no se mueve sola: el panel arranca una animacion
        # procedural al elegir, y si algo la reiniciara volveria al
        # personaje por defecto sin que nadie toque nada.
        antes = await pg.evaluate("p1NameTxt.textContent")
        await pg.wait_for_timeout(1200)
        ok(await pg.evaluate("p1NameTxt.textContent") == antes,
           "y la eleccion no cambia sola", antes)
        esp = antes
        # Se toca el PANEL y no `#p1Sprite`: en cuanto la guardia
        # procedural arranca, la imagen pasa a opacidad 0 —la dibuja el
        # lienzo de al lado— y Playwright la da por invisible. Lo que
        # esta prueba quiere decir es «un toque en el fondo del panel no
        # cambia la eleccion», y ese fondo es `#p1Box`.
        await pg.evaluate("""document.getElementById('p1Box')
          .dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))""")
        ok(await pg.evaluate("SEL.abierta") and
           await pg.evaluate("p1NameTxt.textContent")==esp,"fondo no cambia elección",esp)
        await pg.click('#back')
        ok(await pg.evaluate("!SEL.abierta && arena.hidden"),"volver")
        # ---------- R07 · una accion por gesto y una sola pantalla interactiva (N1 a N4) ----------
        ctx = await b.new_context(viewport={"width": 844, "height": 390}, has_touch=True, is_mobile=True)
        pt = await ctx.new_page(); pt.set_default_timeout(9000)
        fallos = []; pt.on("pageerror", lambda e: fallos.append(str(e)))
        liberar_carga = asyncio.Event()
        async def _tarde(r):
            await liberar_carga.wait()
            await r.continue_()
        await pt.route("**/assets/combate-pedrito.webp*", _tarde)
        await pt.goto(ayuda.servidor()); await pt.tap("#casaIr"); await pt.tap("#skip"); await pt.wait_for_selector("#title.ready")
        ses = await ctx.new_cdp_session(pt)
        async def centro(sel):
            bb = await pt.locator(sel).bounding_box()
            return bb["x"] + bb["width"] / 2, bb["y"] + bb["height"] / 2
        async def toque(ev, *pts):
            await ses.send("Input.dispatchTouchEvent", dict(type=ev, touchPoints=[dict(x=x, y=y, id=i) for i, x, y in pts]))
        async def abrir_selector():
            if not await pt.evaluate("SEL.abierta"):
                await pt.evaluate("SEL.entrar(true)"); await pt.wait_for_function("SEL.abierta"); await pt.wait_for_timeout(500)
        # N1 · apoyo en VOLVER, arrastre fuera y cancelacion: el selector se conserva
        await abrir_selector()
        x, y = await centro("#back")
        await toque("touchStart", (1, x, y)); await toque("touchMove", (1, x + 140, y - 90)); await toque("touchEnd")
        ok(await pt.evaluate("SEL.abierta"), "N1 apoyar en VOLVER, arrastrar fuera y soltar conserva el selector")
        await toque("touchStart", (1, x, y)); await toque("touchCancel")
        ok(await pt.evaluate("SEL.abierta"), "N1 un toque cancelado por el sistema no cierra el selector")
        bb = await pt.locator("#back").bounding_box()
        ok(bb["width"] > 60, "N1 (el boton es lo bastante ancho para probar los bordes)", bb)
        ix, iy = bb["x"] + 8, bb["y"] + bb["height"] / 2
        await toque("touchStart", (1, ix, iy)); await toque("touchMove", (1, ix + 40, iy)); await toque("touchEnd")
        ok(await pt.evaluate("SEL.abierta"), "N1 un arrastre de mas de 12 px, aunque acabe dentro del boton, no confirma")
        ex_, ey_ = bb["x"] + bb["width"] - 3, bb["y"] + bb["height"] / 2
        await toque("touchStart", (1, ex_, ey_)); await toque("touchMove", (1, ex_ + 9, ey_)); await toque("touchEnd")
        ok(await pt.evaluate("SEL.abierta"), "N1 soltar a pocos px pero FUERA del boton tampoco confirma")
        await pt.evaluate("""()=>{const b=document.getElementById('back');
          b.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,pointerType:'touch',pointerId:9,clientX:20,clientY:20}));
          b.dispatchEvent(new PointerEvent('pointerup',{bubbles:true,pointerType:'touch',pointerId:9,clientX:700,clientY:20}));
          b.dispatchEvent(new PointerEvent('click',{bubbles:true,pointerType:'touch',detail:1}));}""")
        ok(await pt.evaluate("SEL.abierta"), "N1 el clic compatible de un contacto cancelado no navega")
        await toque("touchStart", (1, x, y)); await toque("touchMove", (1, x + 6, y + 4)); await toque("touchEnd", )
        ok(not await pt.evaluate("SEL.abierta"), "N1 soltar dentro del mismo boton (hasta 12 px) si vuelve")
        await abrir_selector()
        await pt.keyboard.press("Escape")
        ok(not await pt.evaluate("SEL.abierta"), "N1 Escape deliberado sigue volviendo a portada")
        await abrir_selector(); await pt.focus("#back"); await pt.keyboard.press("Enter")
        ok(not await pt.evaluate("SEL.abierta"), "N1 la activacion accesible de VOLVER (teclado) sigue funcionando")
        await abrir_selector()
        gx, gy = await centro("#goBtn")
        await toque("touchStart", (1, gx, gy)); await toque("touchMove", (1, gx - 160, gy - 80)); await toque("touchEnd")
        ok(await pt.evaluate("SEL.abierta && arena.hidden"), "N1 arrastrar fuera de «iniciar» no lanza la pelea")
        if not await pt.evaluate("arena.hidden"):       # (antes del arreglo la pelea arrancaba: se reinicia para seguir midiendo)
            await pt.reload(); await pt.wait_for_selector("#title.ready")
        # N2 · un contacto, una transicion: el clic compatible de la misma secuencia se consume
        cuenta = await pt.evaluate("""()=>{window.__n=0;const b=document.createElement('button');b.id='probar';b.textContent='x';
          b.style.cssText='position:fixed;left:2px;top:2px;width:60px;height:60px;z-index:99999';document.body.appendChild(b);
          alTocar(b,()=>window.__n++);return 0;}""")
        await pt.evaluate("""()=>{const b=document.getElementById('probar');
          b.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,pointerType:'touch',pointerId:7}));
          b.dispatchEvent(new PointerEvent('click',{bubbles:true,pointerType:'touch',detail:0}));}""")
        ok(await pt.evaluate("window.__n") == 1, "N2 el clic tardio de detalle cero de la misma secuencia no repite la accion", await pt.evaluate("window.__n"))
        await pt.evaluate("window.__n=0")
        await pt.locator("#probar").focus(); await pt.keyboard.press("Enter")
        ok(await pt.evaluate("window.__n") == 1, "N2 Enter en un boton enfocado activa exactamente una vez")
        await pt.evaluate("window.__n=0")
        await pt.tap("#probar"); await pt.tap("#probar")
        ok(await pt.evaluate("window.__n") == 2, "N2 dos toques nuevos y deliberados siguen valiendo sin espera artificial", await pt.evaluate("window.__n"))
        await pt.evaluate("document.getElementById('probar').remove()")
        # N3 · Enter durante «Preparando la pelea…» con la descarga retardada
        await abrir_selector()
        await pt.evaluate("document.querySelectorAll('#slots .slot')[GRILLA.findIndex(h=>h.id==='pedrito')].click()")
        await pt.tap("#goBtn")
        await pt.wait_for_function("Arena.state.mode==='loading'")
        await pt.evaluate("document.activeElement&&document.activeElement.blur()")
        await pt.keyboard.press("Enter"); await pt.keyboard.press("Enter")
        await pt.keyboard.down("Enter"); await pt.keyboard.down("Enter"); await pt.keyboard.up("Enter")
        mode = await pt.evaluate("Arena.state.mode")
        await pt.evaluate("document.getElementById('retry').click()")
        mode = await pt.evaluate("Arena.state.mode")
        ok(mode == "loading", "N3 ni siquiera una activacion programatica del boton oculto reanuda durante la carga", mode)
        ok(mode == "loading", "N3 Enter (y su repeticion) durante la carga no abre una pelea prematura", mode)
        ok(not fallos, "N3 y no deja errores sin tratar", fallos)
        liberar_carga.set()
        await pt.wait_for_function("Arena.state.mode==='fight'", timeout=12000)
        ok(await pt.evaluate("Arena.state.hero==='pedrito' && Arena.state.hp>0"), "N3 al terminar la carga la pelea empieza una sola vez, con el jugador listo")
        # N4 · salir y reabrir 30 veces por las vias de siempre: exactamente una pantalla interactiva
        async def pantallas():
            return await pt.evaluate("""()=>[SEL.abierta,!arena.hidden,!album.hidden,
              title.classList.contains('ready')&&!SEL.abierta&&arena.hidden&&album.hidden].filter(Boolean).length""")
        malos = []; albumes = 0
        for i in range(30):
            if await pt.evaluate("!arena.hidden"):
                await pt.tap("#pause"); await pt.wait_for_function("Arena.state.mode==='pause'")
                await pt.tap("#change" if i % 3 == 0 else "#exit")
                await pt.wait_for_timeout(260)
            if i % 5 == 4:
                await pt.evaluate("A.on||sndBtn.click()")
                if await pt.evaluate("SEL.abierta"):
                    await pt.tap("#back"); await pt.wait_for_timeout(300)
                try:
                    await pt.wait_for_function("!listen.disabled&&!listen.hidden&&!SEL.abierta", timeout=5000)
                    await pt.tap("#listen"); await pt.wait_for_timeout(200)
                    albumes += 1
                    if await pantallas() != 1: malos.append((i, "album"))
                    await pt.tap("#closeAlbum"); await pt.wait_for_timeout(200)
                except Exception as e:
                    malos.append((i, "album no disponible", str(e)[:60]))
            if await pantallas() != 1: malos.append((i, "tras salir", await pantallas()))
            if not await pt.evaluate("SEL.abierta"):
                await pt.evaluate("SEL.entrar(true)"); await pt.wait_for_function("SEL.abierta"); await pt.wait_for_timeout(180)
            await pt.tap("#goBtn"); await pt.wait_for_function("Arena.state.mode==='fight'", timeout=12000)
            if await pantallas() != 1: malos.append((i, "en pelea", await pantallas()))
        ok(not malos, "N4 treinta ciclos de entrar y salir (con album, pausa y cambio de personaje): siempre exactamente una pantalla interactiva", malos[:4])
        ok(albumes >= 5, "N4 el album se visito en los ciclos previstos", albumes)
        ok(not fallos, "N4 sin errores en los treinta ciclos", fallos[:3])
        await ctx.close()
        ok(not errores,"sin errores JS",errores)
        ok(not malas,"sin respuestas malas",malas)
        await b.close()
    ayuda.resumen("test-gestos")

asyncio.run(main())
