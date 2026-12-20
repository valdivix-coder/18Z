"""Portada, selector, cambio de jugador y audio en cada estado."""
import asyncio
from playwright.async_api import async_playwright
import ayuda
from ayuda import ok

async def main():
    async with async_playwright() as pw:
        b,pg,errores,malas=await ayuda.abrir(pw,con_audio=True)
        await ayuda.al_titulo(pg,1500)
        await pg.wait_for_function("!!A.song")
        await pg.evaluate("window.introSong=A.song")
        await pg.click("#cta")
        ok(await pg.evaluate("introSong!==A.song && A.cue==='elenco' && !fx.classList.contains('on') && selFx.classList.contains('on')"),"tema propio, un solo fuego")
        for cid in ['pedrito','lamon','eltono']:
            # por ID y no por posicion: la grilla va alfabetica
            await ayuda.tocar_casilla(pg,await ayuda.indice(pg,cid))
            await pg.keyboard.press("Enter")
            await pg.wait_for_function("Arena.state.mode==='fight'",timeout=4500)
            ok(await pg.evaluate("Arena.state.hero")==cid,"luchador correcto",cid)
            ok(await pg.evaluate("!SEL.abierta && A.cue==='cerro' && A.fighting && !selFx.classList.contains('on')"),"tema de combate sin fuego de menú en arena")
            ok(await pg.evaluate('report.hidden'), 'combate sin segunda confirmación')
            await pg.keyboard.down("j")
            await pg.wait_for_function("Arena.state.cooldown>0",timeout=4500)
            ok(await pg.evaluate("Arena.state.attack==='power' && A.live() && !!A.song"),"especial con música",cid)
            await pg.keyboard.up("j")
            await pg.keyboard.press("Escape")
            ok(await pg.evaluate("Arena.state.mode==='pause' && A.paused"),"atenuación activada")
            await pg.click("#change")
            await pg.wait_for_function("!!A.song")
            ok(await pg.evaluate("SEL.abierta && !!A.song && arena.hidden"),"vuelta al selector")
        await pg.click("#back")
        ok(await pg.evaluate("!SEL.abierta && !replayBtn.hidden && fx.classList.contains('on')"),"volver a portada")
        await pg.click("#roster")
        await pg.wait_for_function("Arena.state.mode==='fight'",timeout=4500)
        ok(await pg.evaluate("Arena.state.hero==='eltono'"),"juego rápido recuerda elección")
        ok(not errores,"sin errores",errores)
        ok(not malas,"sin recursos perdidos",malas)
        await b.close()
    ayuda.resumen("test-transiciones")

asyncio.run(main())
