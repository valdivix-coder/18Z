"""Marca original, intro, golpe del logo y reproductor de las seis composiciones."""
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
        ok(await pg.evaluate('Math.abs(vid.duration-7.467)<.03'),"duración de apertura")
        await pg.wait_for_function('A.golpeHasta>0',timeout=13000)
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
            # B154 · los cuatro lienzos del dibujo: letra viva que cabe en su tela y no se mete debajo del logo ni de los botones
            r=await pg.evaluate("""()=>{const e=stage.getBoundingClientRect(),z=e.width/STAGE_W,u=x=>{const q=x.getBoundingClientRect();return [(q.left-e.left)/z,(q.top-e.top)/z,(q.right-e.left)/z,(q.bottom-e.top)/z]};
              return {W:STAGE_W,l:[...document.querySelectorAll('.lienzo')].map(x=>{const R=document.createRange();R.selectNodeContents(x);const g=x.style.transform;x.style.transform='none';const a=x.getBoundingClientRect(),t=R.getBoundingClientRect(),cabe=t.left>=a.left+2*z&&t.right<=a.right-2*z&&t.top>=a.top-1&&t.bottom<=a.bottom+1;x.style.transform=g;
                return {dice:x.innerText.replace(/\\s+/g,' ').trim()||x.textContent,cabe,caja:u(x),ve:getComputedStyle(x).visibility==='visible'}}),cta:u(cta),roster:u(roster),foto:u(still)}}""")
            ok([q['dice'] for q in r['l']][:3]==['SANTIAGO RESISTE','CHILE NO SE RINDE','YO PREFIERO EL CAOS A ESTA REALIDAD TAN CHARCHA'] and r['l'][3]['dice']=='ZOMBIE PAL QUE LEE',"los lienzos dicen lo que pidió Simón",[q['dice'] for q in r['l']])
            ok(all(q['cabe'] for q in r['l']),"y lo que dicen cabe en su tela",w)
            ok(all(q['caja'][0]>-2 and q['caja'][2]<r['W']+2 for q in r['l'] if q['ve']) and [q['ve'] for q in r['l']]==[True]*3+[r['W']>=1080],"el que se lee está entero en la pantalla; el que se corta queda en blanco",r)
            ok(r['foto'][0]<=0 and r['foto'][2]>=r['W'],"y la portada llena la pantalla de borde a borde",r['foto'])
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
