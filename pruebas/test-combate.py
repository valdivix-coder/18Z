"""Prueba en memoria del mismo tick del juego. El acceso interno solo existe en esta página de prueba."""
from playwright.sync_api import sync_playwright
from pathlib import Path
import ayuda
from ayuda import ok

with sync_playwright() as pw:
    # La ruta sale de `ayuda`, no escrita a mano: Playwright renombro
    # `chrome-linux` a `chrome-linux64` y esta suite —la unica junto con
    # test-inicio que la traia fija— se cayo entera sin que el juego
    # tuviera nada. Una sola suite con la ruta propia es una suite que se
    # apaga sola el dia que el entorno se mueve.
    b=pw.chromium.launch(executable_path=ayuda.chromium_path(),args=['--no-sandbox'])
    pg=b.new_page(viewport=dict(width=960,height=540))
    code=(Path(ayuda.RAIZ)/'demo.js').read_text()
    hook="""window.probe=(fn)=>eval(fn);"""
    pg.route('**/demo.js*',lambda r:r.fulfill(content_type='application/javascript',body=code.replace('  return {open,prepare',hook+'  return {open,prepare')))
    pg.goto(ayuda.servidor())
    pg.evaluate("toTitle()")
    pg.wait_for_selector('#title.ready')
    # Las reglas se miden con el zombi de siempre. Un escolar mira el celular y no ataca hasta que le pegan (test-zombis lo
    # vigila): cuando el sorteo ponia uno aqui, la carga del corredor no salia y la prueba fallaba de vez en cuando.
    pg.evaluate("Zombis.elige=()=>null")
    def run(body):
        return pg.evaluate('s=>probe(s)', '(()=>{reset();mode="fight";assisted=false;'+body+'})()')
    # Por ID y no por posicion. Las tablas de abajo son por PERSONAJE
    # —el tarot perfora una fila, la voz empuja a los dos lados, el
    # rayo golpea de frente (B141: El Toño tiene el de Falsate)—, asi que atarlas al lugar que ocupa cada
    # uno en la grilla las rompia en cuanto el orden paso a alfabetico.
    for i, cid in enumerate(['pedrito', 'lamon', 'eltono', 'lamami', 'elboris', 'tatan', 'tiaevelyn']):
        pg.evaluate('c=>Arena.open(GRILLA.find(h=>h.id===c),false)', cid)
        for sign in [1,-1]:
            hp=run(f"p.x=480;p.face={sign};"+"""
              foes=[100,-90,400].map(d=>({x:p.x+p.face*d,y:p.y,hp:100}));
              castPower();for(let j=0;j<90;j++)advanceEffects();
              return foes.map(e=>100-e.hp)
            """)
            ok(hp==[[48,0,48],[36,36,0],[36,0,0],[18,18,0],[60,0,0],[36,36,0],[30,0,0]][i],"alcance y daño por orientación",(i,sign,hp))
        ok(run("""
          p.y=424;const y=p.y,h=[];let pasos=0,peor=0,ant=y;
          press('dodge');release('dodge');
          for(let j=0;j<36;j++){
            tick();h.push(p.height||0);if(p.dodge)pasos++;peor=Math.max(peor,Math.abs(p.y-ant));ant=p.y;
            if(j===5||j===17){press('dodge');release('dodge');}
          }
          return Math.max(...h)===0&&pasos===11&&Math.abs(Math.abs(p.y-y)-Math.min(52,467-y))<.01&&peor<9&&!p.dodge&&p.dodgeCool>0;
        """),'la esquiva: doce pasos al carril de al lado, siempre en el suelo y sin encadenar otra')
        ok(run("""
          const r={x:p.x+190,y:p.y,face:-1,warn:5,landed:false};
          foes=[];reserve=[];press('dodge');release('dodge');
          for(let t=0;t<23;t++){tick();runCharge(r,-190);}
          return !r.landed&&p.hp===100&&r.rest===42&&p.inv===0;
        """),'esquivar deja expuesto al corredor sin conceder invulnerabilidad')
        ok(run("""
          const prueba=esquiva=>{p.x=420;p.y=424;p.hp=100;p.inv=p.hurt=p.recover=p.dodge=p.dodgeCool=p.attack=p.cool=0;const r={x:p.x+30,y:p.y,face:-1,warn:0,dash:4,landed:false};
            foes=[];reserve=[];if(esquiva){press('dodge');release('dodge');}for(let t=0;t<4;t++){tick();runCharge(r,-30);}return p.hp;};
          return prueba(false)===88&&prueba(true)===100;
        """),'la esquiva protege desde el primer paso, aun con el corredor ya encima')
        ok(run("""
          let e=foes[0];e.x=p.x+115;e.y=p.y;e.hp=100;
          foes=[e];reserve=[];e.cool=9;const o={x:p.x,y:p.y,hp:e.hp};
          press('jump');release('jump');for(let i=0;i<8;i++)tick();
          const nada=p.x===o.x&&p.y===o.y&&!p.height&&!p.dodge&&!p.attack&&e.hp===o.hp;
          press('kick');release('kick');for(let i=0;i<moves.kick.wind+moves.kick.active;i++){freeze=0;tick();}
          return nada&&e.hp===100-moves.kick.damage&&p.attacks===1&&!document.getElementById('jump');
        """),'el salto ya no existe: no mueve, no protege y no hay botón; la patada pega una vez, de pie')
        for side in (-1,1):
            ok(run("""
              const side=%d;p.x=480;
              const e=foes[0];e.x=p.x+side*86;e.y=p.y;e.wind=.1;
              const otra={...e,x:p.x-side*150,wind:0,cool:5};
              foes.push(otra);
              press('grab');release('grab');
              for(let j=0;j<20;j++){tick();draw();}
              return !p.grip&&e.hp===0&&otra.hp===18&&kills===1&&p.hp===100&&
                     (e.x-p.x)*side<0&&p.face===-side;
            """%side),'lanzar al otro lado y golpear al segundo zombi una vez')
        ok(run("""
          const e=foes[0];e.x=p.x+65;e.y=p.y;e.guard=true;
          if(canGrab())return false;
          e.guard=false;e.dash=8;if(canGrab())return false;
          e.dash=0;e.y=p.y-37;if(canGrab())return false;
          e.y=p.y;e.x=p.x+100;press('grab');
          return !p.grip&&p.missUntil>0&&e.hp===36;
        """),'el agarre respeta escudo, distancia, carril y carga')
        ok(run("""
          const e=foes[0];e.x=p.x+68;e.y=p.y;
          press('grab');release('grab');tick();hurtPlayer({face:1},10);
          for(let t=0;t<25;t++)tick();
          return !p.grip&&e.hp===36&&p.hp===90;
        """),'un golpe cancela el agarre sin daño fantasma')
        ok(run("""
          p.dodgeCool=50;hurtPlayer({face:1},16);freeze=0;
          for(let t=0;t<8;t++)tick();
          const grace=p.inv;
          press('dodge');release('dodge');
          for(let t=0;t<12;t++)tick();
          return !p.recover&&!p.hurt&&!p.dodge&&p.hp===84&&p.inv<grace&&p.y===467&&p.dodgeCool===54;
        """),'levantarse cambia de carril sin curar ni prolongar protección')
        ok(run("""
          hurtPlayer({face:-1},12);freeze=0;
          for(let t=0;t<14;t++)tick();
          if(!p.recover||p.hurt)return false;
          for(let t=0;t<12;t++)tick();
          if(!p.recover)return false;
          tick();return !p.hurt&&!p.recover&&p.hp===88&&p.y===421;
        """),'recuperación automática si no se toca el botón')
        ok(run("""
          hurtPlayer({face:-1},16);freeze=0;
          for(let t=0;t<14;t++)tick();
          press('hit');release('hit');tick();
          return !p.recover&&p.attack>0&&p.kind==='hit';
        """),'el golpe fuerte permite contraatacar con el ritmo original')
        ok(run("""
          p.y=424;press('dodge');release('dodge');
          for(let t=0;t<5;t++)tick();
          const y=p.y,a=p.dodgeTo;
          pause();draw();resume();cancelAnimationFrame(frame);
          if(!active()||p.y!==y||p.dodge!==7||p.dodgeTo!==a)return false;
          for(let t=0;t<7;t++)tick();
          return !p.dodge&&Math.abs(p.y-a)<.01&&p.dodgeCool>0;
        """),'la pausa conserva la esquiva a medias, que termina donde iba y tiene recuperación')
        ok(run("""
          const e=foes[0];e.x=p.x+66;e.y=p.y;
          press('grab');release('grab');press('hit');
          for(let t=0;t<56;t++)tick();
          return !p.grip&&held===0&&kills===1&&p.attacks===1;
        """),'sin carga diferida al tocar puño durante el lanzamiento')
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
                  if(t%%18===0 && !warn){const key=wave===1 || t%%54===0?'kick':'hit';press(key);release(key);}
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
        for button in ['hit','kick']:
            for interval in (15,20,25,30,35):
                result=run("""for(let t=0;t<9000 && active();t++){
                    if(t%%%d===0){press('%s');release('%s');}tick();
                  }return [mode,kills,p.hp]"""%(interval,button,button))
                ok(result[0]=='result' and result[2]==0,'repetición inmóvil',(i,button,interval,result))
        for face in (-1,1):
            ok(run("""p.x=480;p.face=%d;let e=foes[0];e.x=p.x+p.face*106;e.hp=100;
                for(let t=0;t<54;t++){if(t%%18===0){press('hit');release('hit');}tick();}
                return e.hp===32 && p.best===3 && p.attacks===3"""%face),'tres contactos y remate',(i,face))
        ok(run("""let e=foes[0];e.x=p.x+100;e.guard=true;e.hp=100;
                  castPower();for(let i=0;i<20;i++)advanceEffects();
                  return !e.guard && e.hp===100-powers[hero.ability].damage*(powers[hero.ability].otra?2:1)"""),"el especial rompe la guardia",i)
        if i==0:
            ok(run("""$('assist').checked=true;resume();pause();$('assist').checked=false;resume();
                      p.hp=0;tick();return $('stats').textContent.includes('CON ASISTENCIA')"""),'resultados conservan el uso de asistencia')

            ok(run("""while(foes[0].x-p.x>moves.kick.range && steps<600)tick();
                      return steps===195"""),"primer blanco a 3,25 segundos sin desplazamiento")
            ok(run("""let e=foes[0];damage(e,5,1,'hit');damage(e,5,1,'hit');
                      hurtPlayer(e,10);return p.best===2 && p.chain===0"""),"racha de impactos termina al recibir daño")
            for attack,first,last,dmg in [('hit',2,7,18),('kick',6,14,29)]:
                for step in [first-1,first,last,last+1]:
                    hp=run("""foes=[0,1].map(()=>({x:650,y:p.y,hp:100}));
                       attack('%s');
                       for(let i=1;i<=20;i++){
                         if(i===%d)for(const e of foes)e.x=p.x+100;
                         combat();
                       }return foes.map(e=>e.hp)"""%(attack,step))
                    ok(hp==[100-(dmg if step<=last else 0)]*2,'entrada y contacto único',(attack,step,hp))
                ok(run("""let e=foes[0];e.x=p.x+100;attack('%s');
                    for(let i=1;i<%d;i++)combat();return e.hp===36"""%(attack,first)),'anticipación sin daño',attack)
            ok(run("""let e=foes[0];e.guard=true;damage(e,29,1,'kick');
                if(!e.guard||e.hp!==36||score)return false;
                damage(e,18,1,'hit');return !e.guard && e.hp===18"""),'guardia y apertura')
            ok(run("""let e=foes[0];e.runner=true;damage(e,18,1,'hit');
                if(e.hp!==36||score||p.connected)return false;
                e.rest=20;damage(e,18,1,'hit');return e.hp===18 && p.connected"""),'corredor vulnerable al fallar')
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
        elif i==2:
            ok(run("""foes=[335,336,-1].map(x=>({x:p.x+x,y:p.y,hp:60,guard:true}));
                      castPower();return !foes[0].guard && foes[0].hp===24 && foes[1].hp===60 && foes[2].hp===60"""),"frente y ruptura de guardia")
        pg.evaluate("probe('exit()')")

    # ===================== PERSPECTIVA POR PROFUNDIDAD =====================
    # Lo que se fija, y en este orden porque el tercero es el que protege
    # a los otros dos de volverse una regresion:
    #  1. el cuerpo se DIBUJA mas chico al fondo que al frente;
    #  2. el ALCANCE escala con el, porque en este motor una unidad
    #     horizontal es un pixel a cualquier profundidad: si el cuerpo
    #     encogiera y el brazo no, al fondo el brazo se veria mas largo
    #     que el cuerpo;
    #  3. y a la profundidad de REFERENCIA (421) el alcance es exactamente
    #     el de la tabla del plan —121 y 155—, que es lo que deja intacta
    #     la calibracion del encadenado.
    pg.evaluate('c=>Arena.open(GRILLA.find(h=>h.id===c),false)', 'pedrito')
    alto = pg.evaluate("""s=>probe(s)""", """(()=>{
      reset();mode='fight';
      // Se dibuja SOLO el heroe sobre un lienzo limpio. Con `draw()`
      // entero, el HUD ocupaba un alto fijo y se comia la medida: la
      // comprobacion pasaba igual quitando la perspectiva del dibujo
      // —probado—, que es la peor clase de prueba que existe.
      const med=(y)=>{
        p.y=y; foes=[];
        const cv=document.getElementById('fight');
        const g=cv.getContext('2d');
        g.setTransform(scale,0,0,scale,0,0);
        g.clearRect(0,0,960,540);
        sprite(p);
        const d=g.getImageData(0,0,cv.width,cv.height).data;
        let arriba=-1, abajo=-1;
        for(let fy=0;fy<cv.height;fy++){
          let hay=false;
          for(let fx=0;fx<cv.width;fx+=3){
            const i=((fy*cv.width)+fx)*4;
            // el fondo del lienzo es transparente; el heroe es lo unico
            // opaco que se dibuja con foes=[]
            if(d[i+3]>60){hay=true;break;}
          }
          if(hay){ if(arriba<0)arriba=fy; abajo=fy; }
        }
        return abajo-arriba;
      };
      return {fondo:med(381), ref:med(421), frente:med(467)};
    })()""")
    ok(alto['fondo'] < alto['ref'] < alto['frente'],
       'el mismo cuerpo se dibuja mas chico al fondo que al frente', alto)
    ratio = alto['frente'] / max(1, alto['fondo'])
    ok(1.10 < ratio < 1.25,
       'y la diferencia es de un 16 % de punta a punta, no un salto',
       f"frente/fondo = {ratio:.3f}")

    # El alcance: una distancia que llega al frente no llega al fondo.
    tope = pg.evaluate("""s=>probe(s)""", """(()=>{
      reset();mode='fight';
      const pega=(y,d)=>{
        p.y=y; p.x=400; p.face=1; p.cool=0; p.attack=0; p.combo=0; p.hurt=0;
        foes=[{x:p.x+d,y:y,hp:100,hurt:0,cool:9,wind:0,attack:0,stride:0}];
        attack('hit'); for(let i=0;i<20;i++)combat();
        return foes[0].hp<100;
      };
      // Los numeros salen de la tabla y de la escala, no de tantear:
      // 121 al medio, x0,9256 al fondo (112) y x1,0856 al frente (131).
      return {refDentro:pega(421,120), refFuera:pega(421,122),
              frente:pega(467,129), frenteFuera:pega(467,134),
              fondo:pega(381,110), fondoFuera:pega(381,114)};
    })()""")
    ok(tope['refDentro'] and not tope['refFuera'],
       'a la profundidad de referencia el puno alcanza exactamente 121', tope)
    ok(tope['frente'] and not tope['frenteFuera'],
       'al frente alcanza mas lejos: 129 si, 134 ya no', tope)
    ok(tope['fondo'] and not tope['fondoFuera'],
       'y al fondo alcanza menos: 110 si, 114 ya no', tope)
    dodge=run("""
      reserve=[];foes=[];p.y=421;
      press('dodge');release('dodge');
      for(let i=0;i<12;i++)tick();
      const end=p.y;
      press('dodge');release('dodge');
      const blocked=p.dodge===0;
      for(let i=0;i<54;i++)tick();
      press('down');press('dodge');release('dodge');release('down');
      for(let i=0;i<12;i++)tick();
      return [end,blocked,p.y,p.inv,p.attacks||0];
    """)
    ok(dodge==[467,True,415,0,0],'esquiva, recarga y borde sin invulnerabilidad',dodge)
    for use in [True,False]:
        result=run("""
          reserve=[];foes=[];p.y=421;
          const runner={x:p.x+190,y:p.y,face:-1,warn:12,landed:false};
          if(%s)press('dodge');
          for(let i=0;i<30;i++){tick();runCharge(runner,-190);}
          return [p.hp,runner.landed];
        """ % ('true' if use else 'false'))
        ok(result==([100,False] if use else [88,True]),'salir del carril evita la carga',result)
    pg.evaluate("probe('exit()')")

    b.close()
ayuda.resumen("test-combate")
