"""Los ocho nombres, retratos y estados del selector."""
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
        ok(len(rep)==8 and await pg.locator('.slot').count()==8, "exactamente ocho")
        ok(await pg.locator('.slot.playable').count()==4, "jugables identificados")
        ok(await pg.evaluate("[...slots.querySelectorAll('img')].every(im=>im.naturalWidth>0)"),"rostros cargados")
        for w,h in [(844,390),(640,360),(1440,900)]:
            await pg.set_viewport_size({"width":w,"height":h})
            for i,p in enumerate(rep):
                await ayuda.tocar_casilla(pg,i)
                await pg.evaluate("p1Sprite.decode()")
                d=await pg.evaluate("""()=>{
                  const r=p1Sprite.getBoundingClientRect(),box=p1Box.getBoundingClientRect();
                  return {src:p1Sprite.getAttribute('src'),nom:p1NameTxt.textContent,
                   active:!goBtn.disabled, fits:r.left>=box.left-.5&&r.bottom<=box.bottom+.5&&r.right<=box.right+.5,
                   count:slots.querySelectorAll('[aria-pressed=true]').length,
                   label:goBtn.getBoundingClientRect().bottom<=innerHeight};
                }""")
                ok(d['nom']==p['nom'].upper() and d['src']=='assets/p-'+p['id']+'.webp',"nombre y figura",d)
                ok(d['active']==p['power'],
                   "solo combaten los que tienen poder, caigan donde caigan",d)
                ok(d['count']==1 and d['fits'] and d['label'],"una selección, figura y botón visibles",d)
        ok(not errores,"sin errores",errores)
        ok(not malas,"sin recursos perdidos",malas)
        await b.close()
    ayuda.resumen("test-seleccion")

asyncio.run(main())
