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
        await pg.keyboard.press("ArrowRight")
        ok(await pg.evaluate("p1NameTxt.textContent==='LA MON'"), "derecha")
        await pg.keyboard.press("ArrowDown")
        ok(await pg.evaluate("p1NameTxt.textContent==='EL BORIS'"), "abajo")
        ok(await pg.evaluate("SEL.abierta && goBtn.disabled && !available.hidden"),"ficha sin combate")
        await pg.keyboard.press("Enter")
        ok(await pg.evaluate("SEL.abierta && !goBtn.disabled"),"ver jugables sin empezar partida")
        await pg.keyboard.press("Escape")
        ok(await pg.evaluate("!SEL.abierta"),"Escape cierra")
        await pg.keyboard.press("Enter")
        ok(await pg.evaluate("SEL.abierta"),"Enter abre")
        await pg.keyboard.press("ArrowLeft")
        ok(await pg.evaluate("p1NameTxt.textContent==='FALZATE'"),"izquierda circular")
        await pg.keyboard.press("ArrowUp")
        ok(await pg.evaluate("p1NameTxt.textContent==='TATÁN'"),"arriba")
        await pg.click("#p1Sprite")
        ok(await pg.evaluate("SEL.abierta && p1NameTxt.textContent==='TATÁN'"),"fondo no cambia elección")
        await pg.click('#back')
        ok(await pg.evaluate("!SEL.abierta && arena.hidden"),"volver")
        ok(not errores,"sin errores JS",errores)
        ok(not malas,"sin respuestas malas",malas)
        await b.close()
    ayuda.resumen("test-gestos")

asyncio.run(main())
