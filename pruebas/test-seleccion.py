"""Los doce nombres, retratos y estados del selector."""
import asyncio
from playwright.async_api import async_playwright
import ayuda
from ayuda import ok

async def main():
    async with async_playwright() as pw:
        b,pg,errores,malas=await ayuda.abrir(pw)
        await ayuda.al_titulo(pg,500)
        await ayuda.a_seleccion(pg,500)
        rep=await ayuda.grilla(pg)
        ok(len(rep)==12 and await pg.locator('.slot').count()==12, "exactamente doce")
        ok(await pg.locator('.slot.playable').count()==12, "jugables identificados")
        ok(await pg.evaluate("[...slots.querySelectorAll('img')].every(im=>im.naturalWidth>0)"),"rostros cargados")
        ok(await pg.evaluate("""()=>!document.querySelector('#proximos') &&
          !document.getElementById('pg-sel').innerText.toUpperCase().includes('CAMILITA') &&
          !PERSONAJES.some(p=>p.nom==='La Camilita')"""),"La Camilita sigue en pausa y fuera del selector")
        for w,h in [(844,390),(640,360),(1440,900)]:
            await pg.set_viewport_size({"width":w,"height":h}); await pg.wait_for_timeout(350)
            d=await pg.evaluate("""()=>{const R=e=>e.getBoundingClientRect(),s=R(slots),t=R(stage);
              const cajas=[R(document.getElementById('back')),R(p1Hint),R(goBtn)];
              return cajas.every((c,i)=>c.top>s.bottom+2&&c.bottom<=t.bottom+1&&c.left>=t.left&&
                (!i||c.left>cajas[i-1].right))&&new Set([...slots.children].map(x=>R(x).top)).size===3}""")
            ok(d,"tres filas y pie sin solapes",[w,h])
            antes=await pg.evaluate("p1NameTxt.textContent")
            await pg.locator("#p1Power").click(force=True)
            ok(await pg.evaluate("p1NameTxt.textContent")==antes and await pg.evaluate("SEL.abierta"),"tocar la información no elige ni abre nada",antes)
            for i,p in enumerate(rep):
                await ayuda.tocar_casilla(pg,i)
                await pg.evaluate("p1Sprite.decode()")
                d=await pg.evaluate("""()=>{
                  const r=p1Sprite.getBoundingClientRect(),box=p1Box.getBoundingClientRect();
                  return {actual:p1Sprite.currentSrc,src:p1Sprite.getAttribute('src'),nom:p1NameTxt.textContent,
                   active:!goBtn.disabled, fits:r.left>=box.left-.5&&r.bottom<=box.bottom+.5&&r.right<=box.right+.5,
                   count:slots.querySelectorAll('[aria-pressed=true]').length,
                   label:goBtn.getBoundingClientRect().bottom<=innerHeight};
                }""")
                ok(d['nom']==p['nom'].upper() and d['src']=='assets/p-'+p['id']+'.webp',"nombre y figura",d)
                esperado=('selector/p-'+p['id']+'-01' if p['id'] in ('papito','fiera') else 'p-'+p['id'])
                ok(d['actual'].endswith('/assets/'+esperado+'.webp'), "variante de tarima correcta", d)
                ok(d['active']==p['power'],
                   "solo combaten los que tienen poder, caigan donde caigan",d)
                ok(d['count']==1 and d['fits'] and d['label'],"una selección, figura y botón visibles",d)
        # 8C. Observar las confirmaciones sin entrar en combate. test-transiciones
        # y test-gestos recorren además la salida real con teclado y toque.
        await pg.evaluate("window.inicios=[]; window.abrirReal=Arena.open; Arena.open=(h,r)=>inicios.push([h.id,r]); void 0")
        for ident in ["elboris","lamon","falzate","eltono","tiaevelyn","soajane","fiera","papito","pedrito","tatan","lamami","abuela"]:
            await ayuda.tocar_casilla(pg,await ayuda.indice(pg,ident))
            await pg.evaluate("saludoRuta.decode()")
            estado=await pg.evaluate("""()=>{
              goBtn.click(); goBtn.click(); slots.children[0].click();
              return [SEL.abierta,guardia.hidden,p1Sprite.hidden,!saludoRuta.hidden,
                saludoRuta.currentSrc.split('/').pop(),document.getElementById('pg-sel').dataset.saludando,inicios.length];
            }""")
            ok(estado==[True,True,True,True,'saludo-'+ident+('-02.webp' if ident=='pedrito' else '-01.webp'),ident,0],
               ident+" confirma una vez y no cambia de retrato",estado)
            await pg.evaluate("document.dispatchEvent(new KeyboardEvent('keydown',{key:'Escape',bubbles:true}))")
            ok(await pg.evaluate("SEL.abierta && saludoRuta.hidden && !p1Sprite.hidden && !inicios.length"),
               ident+" cancela sin perder la selección")
        await pg.wait_for_timeout(1230)
        ok(await pg.evaluate("SEL.abierta&&!inicios.length"),"ningún saludo cancelado inicia una pelea tardía")
        await pg.evaluate("""()=>{
          goBtn.click();
          Object.defineProperty(document,'hidden',{configurable:true,value:true});
          document.dispatchEvent(new Event('visibilitychange'));
        }""")
        await pg.wait_for_timeout(1200)
        ok(await pg.evaluate("SEL.abierta&&!saludoRuta.hidden&&!inicios.length"),"en segundo plano se pausa el saludo")
        await pg.evaluate("delete document.hidden; document.dispatchEvent(new Event('visibilitychange')); goBtn.click()")
        await pg.wait_for_timeout(900)
        ok(await pg.evaluate("SEL.abierta&&!saludoRuta.hidden&&!inicios.length&&goBtn.textContent.includes('ELEGIDA')"),
           "se ve el saludo al volver y no se acorta por el segundo toque")
        await pg.wait_for_timeout(380)
        ok(await pg.evaluate("!SEL.abierta && inicios.length===1 && inicios[0][0]==='abuela' && inicios[0][1]===true"),
           "al volver abre una vez el destino original")
        await pg.evaluate("""()=>{
          SEL.entrar(true); REDUCE=true; goBtn.click(); REDUCE=false;
        }""")
        ok(await pg.evaluate("!SEL.abierta && saludoRuta.hidden && inicios.length===2"),"sin espera con movimiento reducido")
        await pg.evaluate("""()=>{
          SEL.entrar(true); saludoRuta.removeAttribute('src'); goBtn.click();
        }""")
        ok(await pg.evaluate("!SEL.abierta && saludoRuta.hidden && inicios.length===3"),"si falta ilustración abre de inmediato")
        await pg.evaluate("Arena.open=abrirReal; void 0")
        ok(not errores,"sin errores",errores)
        ok(not malas,"sin recursos perdidos",malas)
        await b.close()
    ayuda.resumen("test-seleccion")

asyncio.run(main())
