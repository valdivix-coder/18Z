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
        ok(not errores,"sin errores",errores)
        ok(not malas,"sin recursos perdidos",malas)
        await b.close()
    ayuda.resumen("test-seleccion")

asyncio.run(main())
