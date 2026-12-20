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
        await pg.keyboard.press("Enter")
        ok(await pg.evaluate("SEL.abierta"),"Enter abre")
        esp = await nombre_en(-1)
        await pg.keyboard.press("ArrowLeft")
        ok(await pg.evaluate("p1NameTxt.textContent")==esp,"izquierda circular",esp)
        esp = await nombre_en(-4)
        await pg.keyboard.press("ArrowUp")
        ok(await pg.evaluate("p1NameTxt.textContent")==esp,"arriba",esp)
        await pg.click("#p1Sprite")
        ok(await pg.evaluate("SEL.abierta") and
           await pg.evaluate("p1NameTxt.textContent")==esp,"fondo no cambia elección",esp)
        await pg.click('#back')
        ok(await pg.evaluate("!SEL.abierta && arena.hidden"),"volver")
        ok(not errores,"sin errores JS",errores)
        ok(not malas,"sin respuestas malas",malas)
        await b.close()
    ayuda.resumen("test-gestos")

asyncio.run(main())
