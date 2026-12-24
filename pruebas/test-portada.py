"""Marca original, intro, narrador y reproductor de las seis composiciones."""
import asyncio
from playwright.async_api import async_playwright
import ayuda
from ayuda import ok

async def main():
    async with async_playwright() as pw:
        b,pg,errores,malas=await ayuda.abrir(pw,con_audio=True)
        await pg.wait_for_function('vid.currentTime>0')
        await pg.wait_for_function('!!A.song && vid.currentTime>.45')
        ok(await pg.evaluate('Math.abs(A.ctx.currentTime-A.origin-vid.currentTime)<.20'),"reloj del prólogo")
        ok(await pg.evaluate('Math.abs(vid.duration-7.5)<.06'),"duración de apertura")
        await pg.wait_for_function('!!A.narrator',timeout=13000)
        ok(await pg.evaluate("A.cue==='cenizas' && A.narrator.buffer.duration>=14.9"),"locución del título")
        await pg.wait_for_timeout(1200)
        ok(await pg.evaluate("A.track.gain.value<.36 && A.titleUntil>A.ctx.currentTime"),"la música cede a la voz")
        await pg.wait_for_function("!A.narrator && A.track.gain.value>.60",timeout=6000)
        ok(await pg.evaluate("A.cue==='cenizas'"),"regresa la música después del título")
        ok(await pg.evaluate("logoWrap.firstElementChild.src.endsWith('/logo.webp') && !document.querySelector('#cast')"),"logo clásico")
        ok(await pg.evaluate("roster.hidden && cta.textContent.includes('JUGAR') && !document.body.innerText.includes('PRÁCTICA')"),"sin partida guardada no se ofrece seguir, y la practica no existe")
        # con partida guardada aparece SEGUIR, y con el nombre mas largo sigue cabiendo
        await pg.evaluate("roster.hidden=false;roster.textContent='SEGUIR · LA TÍA EVELYN'")
        for w,h in [(640,360),(844,390),(1024,768),(1440,900)]:
            await pg.set_viewport_size(dict(width=w,height=h))
            await pg.wait_for_timeout(100)
            ok(await pg.evaluate("""()=>{
              const box=id=>document.getElementById(id).getBoundingClientRect();
              return box('logoWrap').bottom<box('cta').top && box('listen').bottom<=innerHeight &&
                box('listen').top>box('cta').bottom && box('listen').right<box('roster').left && box('credits').right<box('listen').left;
            }"""),"sin solapamiento",w)
        await pg.click('#listen')
        ok(await pg.locator('#tracks button').count()==6,"seis pistas")
        for name in ['elenco','tunel','ramadas','fonda','cerro','cenizas']:
            await pg.click('[data-cue='+name+']')
            await pg.wait_for_function("async()=> A.song?.buffer===await A.cache.get(A.cue)",timeout=4500)
            ok(await pg.evaluate("A.cache.size<=3"),"límite de temas en memoria: voces y dos",name)
            ok(await pg.evaluate("A.cue")==name and await pg.evaluate("A.song.buffer.duration>20 && !A.fighting"),"pista disponible",name)
        await pg.keyboard.press('Escape')
        ok(await pg.evaluate("album.hidden && !cta.disabled"),"regreso al título")
        ok(not errores and not malas,"sin errores",(errores,malas))
        await b.close()
    ayuda.resumen("test-portada")

asyncio.run(main())
