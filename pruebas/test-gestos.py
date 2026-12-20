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
        # uno, abajo suma una fila de cuatro, y la lista da la vuelta—,
        # no los nombres que hoy caen en cada casilla. Escrito con
        # nombres fijos, el orden alfabetico de la grilla rompio cinco
        # comprobaciones de golpe sin que la navegacion tuviera nada.
        async def nombre_en(off):
            return await pg.evaluate(
                "o=>GRILLA[(GRILLA.findIndex(h=>h.nom.toUpperCase()===p1NameTxt.textContent)"
                "+o+GRILLA.length)%GRILLA.length].nom.toUpperCase()", off)
        esp = await nombre_en(1)
        await pg.keyboard.press("ArrowRight")
        ok(await pg.evaluate("p1NameTxt.textContent")==esp, "derecha", esp)
        esp = await nombre_en(4)
        await pg.keyboard.press("ArrowDown")
        ok(await pg.evaluate("p1NameTxt.textContent")==esp, "abajo", esp)
        ok(await pg.evaluate("GRILLA[(GRILLA.findIndex("
                             "h=>h.nom.toUpperCase()===p1NameTxt.textContent))].power")
           in (None, False),
           "y esa casilla es una ficha, no un jugable")
        ok(await pg.evaluate("SEL.abierta && goBtn.disabled && !available.hidden"),"ficha sin combate")
        await pg.keyboard.press("Enter")
        ok(await pg.evaluate("SEL.abierta && !goBtn.disabled"),"ver jugables sin empezar partida")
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
            esperado = await pg.evaluate(
                "([k,o])=>GRILLA[(k+o+GRILLA.length)%GRILLA.length].nom.toUpperCase()",
                [k, salto])
            await pg.keyboard.press(tecla)
            await pg.wait_for_timeout(160)
            return esperado, await pg.evaluate(
                "SEL.abierta ? p1NameTxt.textContent : 'SELECTOR CERRADO'")
        e1, r1 = await desde("pedrito", "ArrowLeft", -1)
        ok(r1 == e1, "izquierda circular", {"esperado": e1, "real": r1})
        e2, r2 = await desde("elboris", "ArrowUp", -4)
        ok(r2 == e2, "arriba da la vuelta por arriba", {"esperado": e2, "real": r2})
        e3, r3 = await desde("pedrito", "ArrowDown", 4)
        ok(r3 == e3, "abajo da la vuelta por abajo", {"esperado": e3, "real": r3})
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
        ok(not errores,"sin errores JS",errores)
        ok(not malas,"sin respuestas malas",malas)
        await b.close()
    ayuda.resumen("test-gestos")

asyncio.run(main())
