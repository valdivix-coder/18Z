"""Escenarios de inicio restringido, controles y tres oleadas, sin modificar el estado del combate."""
import asyncio
from playwright.async_api import async_playwright
import ayuda
from ayuda import ok


async def main():
    async with async_playwright() as pw:
        b = await ayuda.navegador(pw, args=["--autoplay-policy=document-user-activation-required"])
        pg = await b.new_page(viewport={"width":844,"height":390},has_touch=True)
        errors=[]
        pg.on("pageerror",lambda err: errors.append(str(err)))
        await pg.goto(ayuda.servidor())
        await pg.tap("#casaIr")
        await pg.wait_for_function('vid.currentTime > 0.25')
        ok(await pg.evaluate('playing && A.live() && !vid.cinta.muted'), 'un toque: corre la intro y suena la música')
        await pg.tap("#sndBtn"); await pg.tap("#sndBtn"); before=await pg.evaluate("vid.currentTime"); await pg.wait_for_timeout(200)
        ok(await pg.evaluate("vid.currentTime") > before and await pg.evaluate("A.on"), "silenciar y encender no detiene ni rebobina la intro")
        await pg.tap("#skip")
        await pg.wait_for_selector("#title.ready")
        ok(await pg.evaluate("!document.querySelector('#cast')"),"portada sin reparto")
        await pg.evaluate('void Arena.open(SEL.last,false)')
        await pg.wait_for_function("Arena.state.mode==='fight'")
        ok(await pg.evaluate("report.hidden"),"juego rápido directo")
        await pg.keyboard.down("ArrowRight")
        await pg.wait_for_timeout(310)
        await pg.keyboard.up("ArrowRight")
        ok(await pg.evaluate("Arena.state.x>306"),"se mueve")
        await pg.tap("#kick")
        await pg.wait_for_function("Arena.state.attack==='kick'")
        ok(await pg.evaluate("Arena.state.attack==='kick'"),"patada táctil")
        await pg.wait_for_timeout(550)
        await pg.tap("#hit")
        await pg.wait_for_function("Arena.state.attack==='hit'")
        ok(await pg.evaluate("Arena.state.charge===0 && A.cue==='cerro'"),"puño corto, tema de Santa Lucía")
        await pg.tap("#pause")
        state=await pg.evaluate("Arena.state")
        await pg.wait_for_timeout(350)
        ok(state['mode']=='pause' and state==await pg.evaluate("Arena.state"),"pausa inmóvil")
        # Acelerar solo el reloj de fotogramas para repetir dos partidas completas.
        await pg.evaluate('''()=>{
          const raf=window.requestAnimationFrame;
          let t=performance.now();
          window.requestAnimationFrame=fn=>raf.call(window,()=>fn(t+=100));
        }''')
        await pg.tap("#retry")
        await pg.wait_for_function("Arena.state.mode==='result'",timeout=60000)
        ok(await pg.evaluate("Arena.state.hp===0"),"derrota sin combatir")
        await pg.tap("#share")
        await pg.wait_for_selector("#bajar")
        ok(await pg.evaluate("resumenLogro.textContent.includes('Nuevo intento')"),"derrota sin insignia de victoria")
        await pg.click("#cerrarPostal")
        await pg.tap("#retry")
        ok(await pg.evaluate("Arena.state.wave===1 && Arena.state.hp===100"),"reintento limpio")
        await pg.keyboard.down("s")
        await pg.wait_for_function("Arena.state.steps>=180")
        ok(await pg.evaluate("Arena.state.attacks===1"),"K sostenida solo inicia una patada")
        await pg.wait_for_function("Arena.state.mode==='result'",timeout=60000)
        ok(await pg.evaluate("Arena.state.hp===0"),"sin victoria sosteniendo S")
        await pg.keyboard.up("s")
        await pg.tap("#retry")
        await pg.evaluate("""()=>{
          let last=-40,turn=0;
          function play(){
            const s=Arena.state;
            if(s.mode!=='fight')return;
            if(s.steps<13)document.dispatchEvent(new KeyboardEvent('keydown',{key:'ArrowRight'}));
            else document.dispatchEvent(new KeyboardEvent('keyup',{key:'ArrowRight'}));
            if(s.steps-last>=17){
              const key=s.wave===1 || turn++%3===0?'s':'a';
              for(const type of ['keydown','keyup'])document.dispatchEvent(new KeyboardEvent(type,{key}));
              last=s.steps;
            }
            requestAnimationFrame(play);
          }
          play()
        }""")
        await pg.wait_for_function("Arena.state.mode==='result'",timeout=60000)
        result=await pg.evaluate("Arena.state")
        ok(result['kills']==9 and result['hp']>0,"victoria activa de nueve bajas",result)
        await pg.tap("#share")
        await pg.wait_for_selector("#bajar")
        ok(await pg.evaluate("tarjeta.height===1920 && tarjeta.width===1080 && resumenLogro.textContent.includes(Arena.state.score)"),"historia con marcador real")
        async with pg.expect_download() as event:
            await pg.click("#bajar")
        download=await event.value
        with open(await download.path(),"rb") as f:
            ok(f.read(8)==b"\x89PNG\r\n\x1a\n","descarga PNG")
        await pg.tap("#post")
        await pg.wait_for_selector("#bajar")
        ok(await pg.evaluate("tarjeta.height===1350 && tarjeta.width===1080"),"post 4:5")
        await pg.keyboard.press("Escape")
        ok(await pg.evaluate("!postal.open && Arena.state.mode==='result'"),"cerrar sin salir del resultado")
        await pg.tap("#exit")
        ok(await pg.evaluate("arena.hidden && !document.querySelector('#cta').disabled"),"volver")
        await pg.tap("#sndBtn")
        await pg.reload()
        ok(await pg.evaluate("!A.on"),"se recuerda el silencio")
        await pg.wait_for_selector("#title.ready")
        ok(await pg.evaluate("skip.hidden && vid.paused"),"no repetir intro")
        await pg.tap("#cta")
        await pg.wait_for_timeout(600)
        await ayuda.tocar_casilla(pg,await pg.evaluate("GRILLA.findIndex(c=>c.id==='pedrito')"))
        await pg.wait_for_selector("#guardia")
        pose=await pg.evaluate("guardia.toDataURL()")
        await pg.wait_for_timeout(280)
        ok(pose!=await pg.evaluate("guardia.toDataURL()"),"cambia la guardia")
        await pg.tap("#goBtn")
        await pg.wait_for_function("Arena.state.mode==='fight'")
        ok(await pg.evaluate("!SEL.abierta && !arena.hidden"),"entrada por selector")
        ok(not errors,"sin errores JS",errors[:2])
        await b.close()
    ayuda.resumen("test-demo")

asyncio.run(main())
