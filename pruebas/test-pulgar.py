"""R11: movimiento libre en CSS, propiedad por zona y recuperación del contacto.

La fábrica se obtiene solo mediante inyección del arnés. No habilita un modo
incompleto en producción. R12 conectará su vector y el clasificador de ataques.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
import ayuda
from ayuda import ok

src = (Path(ayuda.RAIZ) / 'demo.js').read_text()
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=['--no-sandbox'])
    pg = browser.new_page(viewport={'width':844,'height':390}, has_touch=True)
    pg.route('**/demo.js*', lambda r:r.fulfill(content_type='application/javascript',
        body=src.replace('  return {open,prepare', 'window.probe=f=>eval(f); window.crearPulgar=typeof crearPulgar==="function"?crearPulgar:null; return {open,prepare')))
    pg.goto(ayuda.servidor())
    pg.wait_for_function('!!window.Arena')
    ok(pg.evaluate("typeof crearPulgar==='function'"), 'R11 existe el controlador libre en el arnés')
    if pg.evaluate("typeof crearPulgar==='function'"):
        results = pg.evaluate('''()=>{
          const out=[];
          const check=(name,fn)=>{try{out.push([name,!!fn()]);}catch(e){out.push([name,false,String(e)]);}};
          for(const w of [568,640,844])for(const left of [false,true]){
            const rect={left:10,top:20,right:10+w,bottom:340};
            const g=crearPulgar();
            const x=left?10+w*.75:10+w*.25,y=160;
            const start=(id=1,xx=x,excluded=false)=>g.begin(id,xx,y,rect,left,excluded);
            check('origen libre '+w+left,()=>start()&&g.vector.x===0&&g.vector.y===0);
            for(const d of [5,7,8,36]){
              g.reset();start();g.move(1,x+d,y);
              const expected=d<8?0:Math.min(1,(d-5)/31);
              check('umbral '+d+' '+w+left,()=>Math.abs(g.vector.x-expected)<1e-9);
            }
            g.move(1,x+45,y);
            check('origen móvil 44 '+w+left,()=>Math.abs(g.snapshot.move.x-(x+1))<1e-9);
            g.move(1,x+6,y);
            check('histéresis al volver '+w+left,()=>g.vector.x===0);
            g.move(1,x-8,y);
            check('inversión '+w+left,()=>g.vector.x<0);
            const ax=left?10+w*.25:10+w*.75;
            check('segundo dueño '+w+left,()=>g.begin(2,ax,y,rect,left));
            check('tercero ignorado '+w+left,()=>!g.begin(3,x,y,rect,left));
            g.move(1,ax,y);
            check('cruzar no cambia función '+w+left,()=>g.snapshot.move.id===1&&g.snapshot.action.id===2);
            g.end(2);
            check('fin aislado '+w+left,()=>g.snapshot.move.id===1&&!g.snapshot.action);
            g.end(1);g.end(1);
            check('suelta idempotente '+w+left,()=>!g.snapshot.move&&g.vector.x===0&&g.vector.y===0);
            start();g.move(1,x,rect.top-1);
            check('salir cancela '+w+left,()=>!g.snapshot.move&&!g.move(1,x,y));
            check('borde y UI excluidos '+w+left,()=>!g.begin(4,rect.left+11,y,rect,left)&&!start(5,x,true));
            g.reset();start();g.move(1,x+20,y+20);
            check('diagonal acotada '+w+left,()=>Math.hypot(g.vector.x,g.vector.y)<=1);
            const snap=g.snapshot;if(snap.move)snap.move.id=99;
            check('estado no mutable '+w+left,()=>g.snapshot.move?.id===1);
            g.reset();check('pausa neutral '+w+left,()=>!g.snapshot.move&&!g.snapshot.action&&g.vector.x===0);
          }
          check('medidas inválidas rechazadas',()=>!crearPulgar().begin(1,50,50,{left:0,top:0,right:0,bottom:100},false));
          return out;
        }''')
        for name, passed, *detail in results:
            ok(passed, 'R11 '+name, detail)
    if pg.evaluate("typeof crearPulgar==='function'"):
        pg.tap('#casaIr'); pg.tap('#skip')
        pg.wait_for_selector('#title.ready')
        pg.evaluate('void Arena.open(SEL.last,false)')
        pg.wait_for_function("Arena.state.mode==='fight'")
        states=[]
        for hz in (30,60,120):
            state=pg.evaluate("""hz=>probe(`(()=>{
              reset();resume();cancelAnimationFrame(frame);
              foes=[];reserve=[];next=0;
              const g=crearPulgar(),r={left:0,top:0,right:640,bottom:360};
              g.begin(1,100,180,r);g.move(1,136,180);
              let carry=0;
              for(let f=0;f<${hz};f++){
                carry+=60/${hz};
                while(carry>=1){const v=g.vector;dx=v.x;dy=v.y;tick();carry--;}
              }
              const moved=p.x;g.end(1);dx=g.vector.x;dy=g.vector.y;tick();
              const stopped=p.x;
              g.begin(2,100,180,r);g.move(2,64,180);dx=g.vector.x;dy=g.vector.y;tick();
              const reversed=p.x;
              pause();g.reset();dx=g.vector.x;dy=g.vector.y;
              return {moved,stopped,reversed,neutral:dx===0&&dy===0&&mode==='pause'};
            })()` )""", hz)
            states.append(state)
            ok(abs(state['moved']-524)<0.01, 'R11 velocidad del motor a '+str(hz)+' Hz', state)
            ok(state['moved']==state['stopped'] and state['reversed']<state['stopped'] and state['neutral'],
               'R11 motor se detiene e invierte sin deriva a '+str(hz)+' Hz',state)
        ok(states[0]==states[1]==states[2], 'R11 mismo desplazamiento a 30 60 y 120 Hz',states)
    browser.close()
ayuda.resumen('test-pulgar')
