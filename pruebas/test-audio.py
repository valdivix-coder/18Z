"""
AUDIO — que el ambiente no se corte y que el boton no se pegue.

El boton de sonido ya estuvo roto dos veces y las dos costaron rondas:
 · se apretaba una vez y quedaba pegado, porque se forzaba A.on=true
   ANTES de alternar, asi que la alternancia siempre terminaba en apagado
 · resume() es asincrono y lo que dependia de el corria en la linea
   siguiente, cuando todavia no estaba vivo
Y el requisito de producto: el ambiente de la portada SIGUE sonando en la
pantalla de seleccion. Si alguien corta el audio al cambiar de pantalla,
esto cae.
"""
import asyncio
from playwright.async_api import async_playwright
import ayuda
from ayuda import ok

async def main():
    async with async_playwright() as pw:
        b, pg, errores, malas = await ayuda.abrir(pw, con_audio=True)
        await ayuda.al_titulo(pg)

        async def estado():
            return await pg.evaluate("""({vivo:A.live(), on:A.on, arrancado:A.started,
              vol:A.master?Math.round(A.master.gain.value*100)/100:null,
              ctx:A.ctx?A.ctx.state:null})""")

        e = await estado()
        ok(e["vivo"], "el audio quedo vivo", e)
        ok(e["arrancado"], "el ambiente arranco")
        ok(e["vol"] > 0.5, "suena a volumen pleno", e["vol"])

        # --- el ambiente NO se corta en ninguna transicion ---
        await ayuda.a_seleccion(pg)
        e = await estado()
        ok(e["ctx"] == "running" and e["vol"] > 0.5, "sigue sonando en la seleccion", e)
        await ayuda.tocar_casilla(pg, 0)
        await pg.wait_for_timeout(500)
        e = await estado()
        ok(e["ctx"] == "running" and e["vol"] > 0.5, "sigue sonando al elegir personaje", e)
        await ayuda.tocar(pg, "#goBtn")
        await pg.wait_for_timeout(1600)
        e = await estado()
        ok(e["ctx"] == "running" and e["vol"] > 0.5, "sigue sonando al volver al titulo", e)

        # --- el boton alterna de verdad, seis veces seguidas ---
        vols = []
        for _ in range(6):
            await ayuda.tocar(pg, "#sndBtn")
            await pg.wait_for_timeout(330)
            vols.append(await pg.evaluate("Math.round(A.master.gain.value*100)/100"))
        alterna = all((vols[i] > 0.4) != (vols[i+1] > 0.4) for i in range(len(vols)-1))
        ok(alterna, "el boton de sonido alterna en los seis toques, sin pegarse", vols)
        # dejarlo encendido
        if await pg.evaluate("!A.on"):
            await ayuda.tocar(pg, "#sndBtn"); await pg.wait_for_timeout(330)

        # --- el boton dice en que estado esta ---
        pint = await pg.evaluate("""(()=>{const s=document.getElementById('sndBtn');
          return {on:s.classList.contains('on'), muted:s.classList.contains('muted'),
                  locked:s.classList.contains('locked'),
                  pressed:s.getAttribute('aria-pressed'), label:s.getAttribute('aria-label')};})()""")
        ok(pint["on"] and not pint["muted"] and not pint["locked"],
           "encendido, el boton se pinta encendido", pint)
        ok(pint["pressed"] == "true", "y lo dice para quien no ve la pantalla", pint["pressed"])

        # --- todos los sonidos de la seleccion existen y no revientan ---
        for s in ["fx", "clang", "pick", "deny", "goHit", "coin", "blip", "golpe", "step", "riser"]:
            tipo = await pg.evaluate(f"typeof A.{s}")
            ok(tipo == "function", f"existe el sonido A.{s}()", tipo)
        err = await pg.evaluate("""(()=>{ try{ A.fx("power"); A.clang(1); A.pick();
            A.deny(); A.goHit(); return null; }catch(e){ return String(e); } })()""")
        ok(err is None, "los sonidos de la seleccion se ejecutan sin reventar", err)

        # --- irse de la app suspende el contexto (el punto naranja de iOS) ---
        await pg.evaluate("Object.defineProperty(document,'hidden',{value:true,configurable:true});"
                          "document.dispatchEvent(new Event('visibilitychange'))")
        await pg.wait_for_timeout(400)
        ok(await pg.evaluate("A.ctx.state") != "running",
           "irse de la app suspende el audio", await pg.evaluate("A.ctx.state"))

        ok(not errores, "sin errores de JavaScript", errores[:2])
        await b.close()

        # ============ EL SONIDO ARRANCA CON EL PRIMER GESTO, SEA CUAL SEA ============
        # Ningun navegador deja sonar sin un gesto, asi que lo que se
        # puede garantizar es que NINGUN gesto se desperdicie. Varios
        # botones cortan la propagacion a proposito —`alTocar` lo hace
        # para todos—, de modo que el permiso que el navegador acababa de
        # dar se perdia si el primer toque caia en uno que no llamara a
        # `wakeAudio()` a mano. Se comprueba la PROPIEDAD sobre todos los
        # botones de la portada y no sobre una lista escrita: el boton
        # que alguien agregue manana entra solo.
        for boton in await botones_de_portada(pw):
            b2, pg2, _, _ = await abrir_sin_autoplay(pw)
            await pg2.evaluate("i=>document.getElementById(i)"
                               ".dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))",
                               boton)
            await pg2.wait_for_timeout(500)
            ok(await pg2.evaluate("A.live()"),
               "el primer toque en «%s» destraba el sonido" % boton)
            await b2.close()

        # UN TOQUE, UNA ACCION. `alTocar` escucha `pointerdown` Y `click`,
        # y el guardia que evitaba la doble ejecucion miraba `e.detail`:
        # el click sintetico de un toque tactil llega con detail 0, se
        # colaba, y el boton se ejecutaba dos veces. En el de sonido eso
        # era encender y silenciar en el mismo toque. Se mide por el
        # resultado —tres toques tienen que dar oye / no oye / oye—
        # porque contar llamadas exigiria instrumentar el juego.
        b4, pg4, _, _ = await abrir_sin_autoplay(pw)
        estados = []
        for _ in range(3):
            await pg4.tap("#sndBtn")
            await pg4.wait_for_timeout(450)
            estados.append(await pg4.evaluate("A.on && A.live() && A.started"))
        ok(estados == [True, False, True],
           "un toque es una accion: el boton de sonido alterna de a uno",
           estados)
        await b4.close()

        # Y el aviso de encender el sonido se va solo en cuanto suena.
        b3, pg3, _, _ = await abrir_sin_autoplay(pw)
        ok(not await pg3.evaluate("enableAudio.hidden"), "sin gesto todavia, la portada dice como encender el sonido")
        await pg3.tap("#cta"); await pg3.wait_for_timeout(400)
        ok(await pg3.evaluate("enableAudio.hidden && A.live()"), "y el aviso se va con el primer toque, sea cual sea")
        await b3.close()
    ayuda.resumen("test-audio")


async def abrir_sin_autoplay(pw):
    """Como llega un telefono: sin permiso de reproduccion automatica."""
    b = await ayuda.navegador(pw, args=["--autoplay-policy=document-user-activation-required"])
    pg = await b.new_page(viewport={"width": 844, "height": 390}, has_touch=True)
    err = []
    pg.on("pageerror", lambda e: err.append(str(e)))
    await pg.goto(ayuda.servidor())
    # como quien vuelve a una partida cortada: la portada sin haber tocado nada todavia (en una apertura normal el toque de la casa ya encendio el sonido)
    await pg.evaluate("toTitle(true)"); await pg.wait_for_timeout(900)
    return b, pg, err, None


async def botones_de_portada(pw):
    b, pg, _, _ = await abrir_sin_autoplay(pw)
    ids = await pg.evaluate("""[...document.querySelectorAll('button[id]')]
        .filter(x=>!x.closest('[hidden]') && !x.closest('#arena') &&
                   !x.closest('#pg-sel') && x.offsetParent)
        .map(x=>x.id)""")
    await b.close()
    return ids

asyncio.run(main())
