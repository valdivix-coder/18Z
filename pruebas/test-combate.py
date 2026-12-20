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
    def run(body):
        return pg.evaluate('s=>probe(s)', '(()=>{reset();mode="fight";assisted=false;'+body+'})()')
    # Por ID y no por posicion. Las tablas de abajo son por PERSONAJE
    # —el tarot perfora una fila, la voz empuja a los dos lados, el
    # choque golpea de frente—, asi que atarlas al lugar que ocupa cada
    # uno en la grilla las rompia en cuanto el orden paso a alfabetico.
    for i, cid in enumerate(['pedrito', 'lamon', 'eltono']):
        pg.evaluate('c=>Arena.open(GRILLA.find(h=>h.id===c))', cid)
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
                  return !e.guard && e.hp===100-powers[hero.ability].damage"""),"el especial rompe la guardia",i)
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
        else:
            ok(run("""foes=[300,301,-1].map(x=>({x:p.x+x,y:p.y,hp:60,guard:true}));
                      castPower();return !foes[0].guard && foes[0].hp===6 && foes[1].hp===60 && foes[2].hp===60"""),"frente y ruptura de guardia")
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
    pg.evaluate('c=>Arena.open(GRILLA.find(h=>h.id===c))', 'pedrito')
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
    pg.evaluate("probe('exit()')")

    # ========================= LA ESQUIVA =========================
    # Tres tiempos, como todo golpe de este juego: activa (intocable),
    # recupera (tocable y sin atacar) y espera (sin volver a esquivar).
    # Los tres se comprueban, porque quitar cualquiera convierte la
    # esquiva en un boton de invulnerabilidad.
    pg.evaluate('c=>Arena.open(GRILLA.find(h=>h.id===c))', 'pedrito')
    esq = pg.evaluate("""s=>probe(s)""", """(()=>{
      reset();mode='fight';assisted=false;foes=[];
      const r={};
      // un solo toque NO esquiva: camina
      press('left'); r.unSolo=p.esq; release('left');
      // doble toque dentro del plazo SI
      press('left'); release('left'); press('left');
      r.doble=p.esq; r.dirX=Math.round(p.esqX);
      release('left');
      return r;
    })()""")
    ok(esq['unSolo'] == 0, 'un solo toque de direccion no esquiva', esq)
    ok(esq['doble'] > 0, 'el doble toque si', esq)
    ok(esq['dirX'] == -1, 'y se va hacia donde apunta el gesto', esq)

    intocable = pg.evaluate("""s=>probe(s)""", """(()=>{
      reset();mode='fight';
      const e={x:p.x+40,y:p.y,hp:100,hurt:0,cool:0,wind:0,attack:0,stride:0,face:1,heavy:false};
      foes=[e];
      press('left');release('left');press('left');release('left');
      const antes=p.hp;
      hurtPlayer(e,20);                 // golpe en plena esquiva
      const durante=p.hp;
      for(let i=0;i<40;i++)tick();      // pasa la esquiva y la recuperacion
      p.inv=0;
      hurtPlayer(e,20);                 // ya tocable
      return {antes,durante,despues:p.hp};
    })()""")
    ok(intocable['durante'] == intocable['antes'],
       'durante la esquiva no se recibe dano', intocable)
    ok(intocable['despues'] < intocable['durante'],
       'y pasada la esquiva si', intocable)

    bloqueo = pg.evaluate("""s=>probe(s)""", """(()=>{
      reset();mode='fight';
      foes=[{x:p.x+100,y:p.y,hp:100,hurt:0,cool:9,wind:0,attack:0,stride:0,face:-1}];
      press('right');release('right');press('right');release('right');
      // mientras dura la parte activa, atacar no hace nada
      press('hit'); for(let i=0;i<6;i++)combat(); release('hit');
      const enActiva=foes[0].hp;
      while(p.esq>0)tick();
      press('hit'); for(let i=0;i<6;i++)combat(); release('hit');
      const enRecupera=foes[0].hp;
      while(p.esqRec>0)tick();
      p.cool=0;
      foes[0].x=p.x+100;
      press('hit'); for(let i=0;i<20;i++)combat(); release('hit');
      return {enActiva,enRecupera,despues:foes[0].hp,espera:p.esqEspera};
    })()""")
    ok(bloqueo['enActiva'] == 100 and bloqueo['enRecupera'] == 100,
       'no se puede atacar esquivando ni recuperandose', bloqueo)
    ok(bloqueo['despues'] < 100, 'y despues si', bloqueo)

    encadenar = pg.evaluate("""s=>probe(s)""", """(()=>{
      reset();mode='fight';foes=[];
      press('left');release('left');press('left');release('left');
      const uno=p.esquivas;
      while(p.esq>0||p.esqRec>0)tick();
      press('left');release('left');press('left');release('left');
      const dos=p.esquivas;             // la espera todavia corre
      while(p.esqEspera>0)tick();
      press('left');release('left');press('left');release('left');
      return {uno,dos,tres:p.esquivas};
    })()""")
    ok(encadenar['dos'] == encadenar['uno'],
       'no se encadena: la espera lo impide', encadenar)
    ok(encadenar['tres'] == encadenar['uno'] + 1,
       'y cuando la espera termina, vuelve', encadenar)

    # LA RECUPERACION TEMPRANA: esquivar dentro del dolor saca del
    # aturdimiento. Es la otra mitad de lo que el plan pide.
    rescate = pg.evaluate("""s=>probe(s)""", """(()=>{
      reset();mode='fight';
      const e={x:p.x+40,y:p.y,hp:100,face:1,heavy:false};
      foes=[e];
      hurtPlayer(e,10);
      const dolor=p.hurt>0;
      p.inv=0;
      press('left');release('left');press('left');release('left');
      return {dolor, tras:p.hurt, rescates:p.rescates, esq:p.esq};
    })()""")
    ok(rescate['dolor'], 'el golpe aturde', rescate)
    ok(rescate['tras'] == 0 and rescate['esq'] > 0,
       'y esquivar dentro del aturdimiento saca de el', rescate)
    ok(rescate['rescates'] == 1, 'y queda contado como rescate', rescate)
    pg.evaluate("probe('exit()')")
    b.close()
ayuda.resumen("test-combate")
