"""Marca original, intro, golpe del logo y reproductor de las seis composiciones."""
import asyncio
from playwright.async_api import async_playwright
import ayuda
from ayuda import ok

async def main():
    async with async_playwright() as pw:
        b,pg,errores,malas=await ayuda.abrir(pw,con_audio=True)
        await pg.wait_for_function('vid.currentTime>0')
        await pg.wait_for_function('vid.currentTime>.45')
        ok(await pg.evaluate('!!vid.cinta && !vid.cinta.muted && !A.song'),"la intro suena con su propio sonido, y nada más encima")
        ok(await pg.evaluate('Math.abs(vid.duration-40.25)<.001'),"duración de apertura")
        await pg.wait_for_timeout(700); await pg.evaluate('skip.click()'); await pg.wait_for_function('A.golpeHasta>0',timeout=6000)      # saltada, el logo cae con su golpe; vista entera la mide test-intro
        await pg.wait_for_timeout(500)
        ok(await pg.evaluate("A.cue==='cenizas' && A.track.gain.value<.36 && A.golpeHasta>A.ctx.currentTime"),"la música cede al golpe del logo")
        await pg.wait_for_function("A.golpeHasta<A.ctx.currentTime && A.track.gain.value>.60",timeout=6000)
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
            # B161 · la portada es la de siempre, con sus letreros pintados en la escena: se leen enteros y ningún botón los tapa. [x0, y0, x1, y1] del dibujo
            r=await pg.evaluate("""()=>{const e=stage.getBoundingClientRect(),z=e.width/STAGE_W,W=STAGE_W,u=x=>{const q=x.getBoundingClientRect();return [(q.left-e.left)/z,(q.top-e.top)/z,(q.right-e.left)/z,(q.bottom-e.top)/z]};
              const k=Math.max(W/still.naturalWidth,540/still.naturalHeight),w=still.naturalWidth*k,h=still.naturalHeight*k,[px,py]=getComputedStyle(still).objectPosition.split(' ').map(v=>parseFloat(v)/100),L={santiago:[.063,.053,.207,.297],chile:[.073,.22,.173,.41],caos:[.093,.475,.2,.635]};
              return {W,src:still.src.split('/').pop(),pega:document.querySelectorAll('.lienzo').length,l:Object.values(L).map(q=>[(W-w)*px+q[0]*w,(540-h)*py+q[1]*h,(W-w)*px+q[2]*w,(540-h)*py+q[3]*h]),bot:[cta,roster,credits,listen].map(u),llena:w>=W-.1&&h>=540-.1}}""")
            pisa=lambda a,b:a[0]<b[2] and b[0]<a[2] and a[1]<b[3] and b[1]<a[3]
            ok(r['src']=='portada-03.webp' and r['pega']==0 and r['llena'],"la portada de siempre llena la pantalla, sin letreros pegados encima",[w,r['src']])
            ok(all(q[0]>=0 and q[1]>=0 and q[2]<=r['W'] and q[3]<=540 and not any(pisa(q,b) for b in r['bot']) for q in r['l']),"«Santiago resiste», «Chile no se rinde» y «Yo prefiero el caos» se ven enteros",[w,r['l'],r['bot']])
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
