"""Los doce nombres, retratos y estados del selector."""
import asyncio
from playwright.async_api import async_playwright
import ayuda
from ayuda import ok

HOJAS=('abuela','pedrito','soajane','eltono','falzate','elboris','lamami','fiera','lamon','papito','tatan','tiaevelyn')   # B180: los doce, cuadro a cuadro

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
            await pg.evaluate("p1Sprite.decode()")
            await pg.wait_for_function("!guardia.hidden&&SEL.conHoja")
            # Dos tintas planas. Cualquier píxel violeta revela un fundido
            # aunque los valores de continuidad y la duración sean correctos.
            tintas=await pg.evaluate("""id=>{
              const raf=window.requestAnimationFrame,q=[],g=guardia.getContext('2d');
              const copia=g.getImageData(0,0,guardia.width,guardia.height);
              const fin=document.createElement('canvas');fin.width=fin.height=320;
              const f=fin.getContext('2d');f.fillStyle='blue';f.fillRect(0,0,320,320);
              let cancelar,ambos=false;
              try{
                g.save();g.fillStyle='red';g.fillRect(0,0,guardia.width,guardia.height);
                window.requestAnimationFrame=fn=>q.push(fn);
                cancelar=Firma.enlace(id,fin);
                const t=performance.now();
                for(let k=1;k<=13;k++){
                  q.splice(0).forEach(fn=>fn(t+40*k));
                  const d=pasoSaludo.getContext('2d').getImageData(100,30,120,240).data;
                  let rojo=false,azul=false;
                  for(let i=0;i<d.length;i+=4){
                    if(d[i]>0&&d[i+2]>0)return false;
                    rojo||=d[i]===255;azul||=d[i+2]===255;
                  }
                  ambos||=rojo&&azul;
                }
                return ambos;
              }finally{
                cancelar?.();g.restore();g.putImageData(copia,0,0);
                window.requestAnimationFrame=raf;
              }
            }""",ident)
            ok(tintas,ident+" cambia por zonas sin mezclar las dos tintas")
            # Usar cuadros virtuales solo dentro de esta tarea síncrona. Leer la
            # superficie dibujada, no inferir continuidad a partir del reloj.
            # B179: con los pies quietos y un solo traje, guardia y final se parecen mas y el
            # divisor se achica. El mayor paso se divide por lo mismo que en la B178 (la guardia
            # contra el dibujo del saludo de entonces); partida y llegada, por su propio final.
            previo={'pedrito':'02','soajane':'02','eltono':'02'}.get(ident,'01')
            curva=await pg.evaluate("""async previo=>{
              let vara=null;
              if(previo){vara=new Image();vara.src='assets/selector/saludo-'+previo+'.webp';await vara.decode();}
              const raf=window.requestAnimationFrame, queue=[];
              const c=document.createElement('canvas');c.width=96;c.height=96;
              const g=c.getContext('2d',{willReadFrequently:true});
              // Normalizar los dos originales con la misma resolución y centrado
              // del lienzo. Así el redondeo de las anchuras no se mide como salto.
              const ref=document.createElement('canvas');ref.width=ref.height=320;
              const ctx=ref.getContext('2d');
              // Reducir bien: con el filtro corriente, los tatuajes de La Mon bailan solos entre dos tamaños.
              ctx.imageSmoothingEnabled=g.imageSmoothingEnabled=true;ctx.imageSmoothingQuality=g.imageSmoothingQuality='high';
              function pixels(im){
                // Sin redondear: medio pixel de desalineo se leia como diferencia de dibujo.
                const w=320*(im.naturalWidth||im.width)/(im.naturalHeight||im.height);
                ctx.clearRect(0,0,320,320);ctx.drawImage(im,(320-w)/2,0,w,320);
                g.fillStyle='#222';g.fillRect(0,0,96,96);
                g.drawImage(ref,0,0,96,96);
                return g.getImageData(0,0,96,96).data;
              }
              function delta(a,b){
                let s=0;
                for(let i=0;i<a.length;i++)s+=Math.abs(a[i]-b[i]);
                return s/a.length;
              }
              // La guardia respira: segun el instante, la vara cambiaba hasta el doble y el resultado era azar.
              // Se promedia una respiracion larga en vez de tomar un solo momento.
              const goal=pixels(saludoRuta),antes=vara&&pixels(vara),N=100;
              let total=0,medida=0,steps=[];
              for(let k=0;k<N;k++){
                await new Promise(r=>setTimeout(r,50));
                const v=pixels(guardia);total+=delta(v,goal)/N;if(antes)medida+=delta(v,antes)/N;
              }
              if(!antes)medida=total;
              let a=pixels(guardia);
              // Donde solo actua el brazo, la diferencia total es casi puro grano de compresion: la partida y
              // la llegada usan la misma vara. Que el cuadro final sea exacto lo mide test-saludos, pixel a pixel.
              if(!previo.endsWith('-02')&&!previo.startsWith('abuela'))total=Math.max(total,medida);
              try{
                window.requestAnimationFrame=f=>queue.push(f);
                goBtn.click();
                const start=performance.now();
                for(let k=0;k<=36;k++){
                  if(k)queue.splice(0).forEach(f=>f(start+20*k));
                  const im=document.querySelector('#pasoSaludo');
                  if(!im||im.hidden||!im.getBoundingClientRect().height||
                    getComputedStyle(saludoRuta).opacity!=='0')return [];
                  let b=pixels(im);steps.push(delta(a,b));a=b;
                }
                const normal=[steps[0]/total,Math.max(...steps)/medida,steps.filter(x=>x/total>.004).length,delta(a,goal)/total];
                document.dispatchEvent(new KeyboardEvent('keydown',{key:'Escape',bubbles:true}));
                queue.length=0;
                goBtn.click();
                const slow=performance.now();
                for(let k=1;k<=6;k++)queue.splice(0).forEach(f=>f(slow+125*k));
                return normal.concat(delta(pixels(pasoSaludo),goal)/total);
              }finally{
                window.requestAnimationFrame=raf;
                document.dispatchEvent(new KeyboardEvent('keydown',{key:'Escape',bubbles:true}));
              }
            }""",previo and ident+'-'+previo)
            ok(len(curva)==5 and curva[0]<.12 and curva[1]<.35 and curva[2]>=15 and curva[3]<.13,
               ident+" enlaza la guardia con el saludo sin salto y llega al dibujo final",curva)
            ok(len(curva)==5 and curva[4]<.13,ident+" completa el gesto también a ocho cuadros por segundo",curva)
            await pg.wait_for_function("!guardia.hidden && pasoSaludo.hidden")
            estado=await pg.evaluate("""()=>{
              goBtn.click(); goBtn.click(); slots.children[0].click();
              return [SEL.abierta,guardia.hidden,p1Sprite.hidden,!saludoRuta.hidden,
                saludoRuta.currentSrc.split('/').pop(),document.getElementById('pg-sel').dataset.saludando,inicios.length];
            }""")
            ok(estado==[True,True,True,True,'saludo-'+ident+('-03.webp' if ident in HOJAS else '-01.webp'),ident,0],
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
