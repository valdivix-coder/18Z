"""Los nueve nombres, retratos y estados del selector."""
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
        ok(len(rep)==9 and await pg.locator('.slot').count()==9, "exactamente nueve")
        ok(await pg.locator('.slot.playable').count()==9, "jugables identificados")
        ok(await pg.evaluate("[...slots.querySelectorAll('img')].every(im=>im.naturalWidth>0)"),"rostros cargados")
        # Los cuatro en pausa (Simón, 25 dic): solo su nombre. Nada de retrato, poder, aviso ni gesto.
        q=await pg.evaluate("""()=>({noms:[...proximos.children].map(e=>e.innerText.trim()),mas:proximos.querySelectorAll('img,button,a,[tabindex]').length,
          enlista:PROXIMOS.filter(n=>PERSONAJES.some(p=>p.nom===n)).length,texto:document.getElementById('pg-sel').innerText.toUpperCase()})""")
        ok(q['noms']==["EL PAPITO","LA ABUELA","LA CAMILITA","LA FIERA"] and q['mas']==0,"los cuatro en pausa muestran solo su nombre",q['noms'])
        ok(q['enlista']==0 and not any(x in q['texto'] for x in ("PRÓXIMAMENTE","PAÑAL","GALLINA","PLUMA","GUAGUA")),"no entran al reparto que pelea ni se anuncia su poder")
        for w,h in [(844,390),(640,360),(1440,900)]:
            await pg.set_viewport_size({"width":w,"height":h}); await pg.wait_for_timeout(350)
            d=await pg.evaluate("""()=>{const R=e=>e.getBoundingClientRect(),s=R(slots),b=R(document.getElementById('back')),v=R(document.getElementById('stage')),o=[];
              for(const e of proximos.children){const r=R(e),t=R(e.firstChild);if(r.top<s.bottom+2||r.bottom>b.top-2||r.left<v.left||r.right>R(document.getElementById('choice')).left)o.push('tapa algo: '+e.innerText);if(t.left<r.left+1||t.right>r.right-1)o.push('cortado: '+e.innerText);}
              const L=c=>{const f=c.map(x=>{x/=255;return x<=.03928?x/12.92:((x+.055)/1.055)**2.4});return .2126*f[0]+.7152*f[1]+.0722*f[2]},n=getComputedStyle(proximos.children[0]).color.match(/[\d.]+/g).slice(0,3).map(Number);
              if((L(n)+.05)/(L([30,22,50])+.05)<4.5)o.push('no se lee');return o;}""")
            ok(not d,"los cuatro nombres enteros, legibles y sin tapar nada",[w,h,d])
            antes=await pg.evaluate("p1NameTxt.textContent")
            for k in range(4):
                c=await pg.locator("#proximos li").nth(k).bounding_box(); await pg.mouse.click(c['x']+c['width']/2,c['y']+c['height']/2)
            await pg.wait_for_timeout(60)
            ok(await pg.evaluate("p1NameTxt.textContent")==antes and await pg.evaluate("SEL.abierta"),"tocar un nombre en pausa no elige ni abre nada",antes)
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
