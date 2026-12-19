"""Prueba en memoria del mismo tick del juego. El acceso interno solo existe en esta página de prueba."""
from playwright.sync_api import sync_playwright
from pathlib import Path
import ayuda
from ayuda import ok

with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    pg=b.new_page(viewport=dict(width=960,height=540))
    code=(Path(ayuda.RAIZ)/'demo.js').read_text()
    hook="""window.probe=(fn)=>eval(fn);"""
    pg.route('**/demo.js*',lambda r:r.fulfill(content_type='application/javascript',body=code.replace('  return {open,prepare',hook+'  return {open,prepare')))
    pg.goto(ayuda.servidor())
    pg.evaluate("toTitle()")
    pg.wait_for_selector('#title.ready')
    def run(body):
        return pg.evaluate('s=>probe(s)', '(()=>{reset();mode="fight";assisted=false;'+body+'})()')
    for i in range(3):
        pg.evaluate('i=>Arena.open(GRILLA[i])',i)
        for sign in [1,-1]:
            hp=run(f"p.x=480;p.face={sign};"+"""
              foes=[100,-90,400].map(d=>({x:p.x+p.face*d,y:p.y,hp:100}));
              castPower();for(let j=0;j<90;j++)advanceEffects();
              return foes.map(e=>100-e.hp)
            """)
            ok(hp==[[48,0,48],[36,36,0],[54,0,0]][i],"alcance y daño por orientación",(i,sign,hp))
        for key in ['','k','jk','activo','ayuda']:
            result=run("""const key='%s';assisted=key==='ayuda';
              if(key==='jk')press('hit');
              if(['k','jk','ayuda'].includes(key))press('kick');
              let warns=0;
              for(let t=0;t<9000 && active();t++){
                if(key==='activo'){
                  if(t===0)press('right');
                  if(t===13)release('right');
                  const warn=foes.find(e=>e.warn);
                  if(warn && !keys.has('up') && !keys.has('down')){
                    warns++;press(p.y>424?'up':'down');
                  }
                  if(!warn){release('up');release('down');}
                  if(t%%25===0 && !warn){press('kick');release('kick');}
                }
                tick();
              }
              return {...Arena.state,warns}
            """%key)
            print(i,key,result['hp'],result['kills'],result['warns'])
            if key=='activo':
                ok(result['kills']==9 and result['hp']>0 and result['warns']>0,'victoria con desplazamiento y esquiva',result)
            elif key=='ayuda':
                ok(result['attacks']>2,'repetición asistida')
            else:
                ok(result['hp']==0 and result['mode']=='result','sin victoria pasiva',(i,key,result))
        if i==0:
            ok(run("""while(foes[0].x-p.x>moves.kick.range && steps<600)tick();
                      return steps===195"""),"primer blanco a 3,25 segundos sin desplazamiento")
            ok(run("""let e=foes[0];damage(e,5,1,'hit');damage(e,5,1,'hit');
                      hurtPlayer(e,10);return p.best===2 && p.chain===0"""),"racha de impactos termina al recibir daño")
            for length,count in [(71,0),(72,1),(300,1)]:
                ok(run(f"press('hit');for(let i=0;i<{length};i++)combat();release('hit');combat();combat();return cards.length")==count,'límite de carga',length)
            ok(run("press('hit');for(let i=0;i<55;i++)combat();press('kick');return held===0 && fired"),'cancelación por patada')
            ok(run("press('hit');for(let i=0;i<55;i++)combat();hurtPlayer(foes[0],10);return held===0 && fired"),'cancelación por daño')
            ok(run("""press('hit');for(let i=0;i<72;i++)combat();combat();combat();
                      for(let i=0;i<300;i++)tick();return p.attacks===2"""),"mantener J cinco segundos no repite")
            ok(run("""let r=foes[0];r.runner=true;r.x=540;r.y=p.y;r.cool=0;
                      tick();const y=r.y;press('up');for(let i=0;i<54;i++)tick();
                      return r.rest===42 && r.y===y && p.hp===100 && Math.abs(r.x-300)<.01"""),"esquiva y recuperación de la carga")
            ok(run("""let r=foes[0];r.runner=true;r.x=540;r.y=p.y;r.cool=0;
                      for(let i=0;i<58;i++)tick();return p.hp===88"""),"carga inflige daño una vez")
        elif i==1:
            ok(run("""foes=[[0,0],[192,0],[0,68],[0,69]].map(([x,y])=>({x:p.x+x,y:p.y+y,hp:60}));
                      castPower();return foes.map(e=>e.hp).join()==='24,24,24,60'"""),"centro y borde del pulso")
        else:
            ok(run("""foes=[300,301,-1].map(x=>({x:p.x+x,y:p.y,hp:60,guard:true}));
                      castPower();return !foes[0].guard && foes[0].hp===6 && foes[1].hp===60 && foes[2].hp===60"""),"frente y ruptura de guardia")
        pg.evaluate("probe('exit()')")
    b.close()
ayuda.resumen("test-combate")
