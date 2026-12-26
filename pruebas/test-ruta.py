"""La misma simulación de campaña con reloj manual solo en la página de pruebas."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import ayuda
from ayuda import ok

with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=ayuda.chromium_path(),args=['--no-sandbox'])
    p=b.new_page(viewport=dict(width=960,height=540),has_touch=True)
    errors=[]
    p.set_default_timeout(7500)
    p.on('pageerror',lambda e:errors.append(str(e)))
    source=(Path(ayuda.RAIZ)/'demo.js').read_text()
    p.route('**/demo.js*',lambda r:r.fulfill(content_type='application/javascript',
        body=source.replace('  return {open,prepare','window.probe=f=>eval(f); return {open,prepare')))
    p.goto(ayuda.servidor())
    p.tap('#casaIr'); p.tap('#skip')
    p.tap('#cta')
    p.tap('#goBtn')
    p.wait_for_function("Arena.state.mode==='fight'")
    def run(code):
        return p.evaluate('s=>probe(s)','(()=>{cancelAnimationFrame(frame);'+code+'})()')
    ok(run('return route && !foes.length && !route.locked'),'campaña sin combate prematuro')
    ok(p.evaluate("!Alameda.get('no-existe') && Alameda.sectors.every(s=>s.exit==='clear'||Alameda.get(s.exit))"),'destinos válidos')
    ok(p.evaluate('Alameda.length===9300'),'longitud del mundo')
    # Por ID y no por posicion en la grilla: desde que va alfabetica,
    # «el primer jugable» dejo de ser Pedrito, y mas abajo esta prueba
    # recarga y espera encontrar la partida guardada del personaje por
    # defecto —que sigue siendo Pedrito, el de la demo—.
    ok(run("""const teles=Alameda.decorado.filter(o=>o.t==='tele');
        return teles.length===3 && teles.every(o=>Alameda.lugar(o.x)==='Galería BCD') &&
          Alameda.lugar(570)==='La Moneda' && Alameda.lugar(959)==='La Moneda' &&
          Alameda.lugar(Alameda.muro.x)==='El Kioskito' &&
          Alameda.lugar(2200)==='Universidad de Chile' && Alameda.lugar(3950)==='Biblioteca Nacional' && Alameda.gam(6100) &&
          Alameda.lugar(7170)==='Plaza Baquedano' && Alameda.lugar(8820)==='Metro Baquedano';
        """),'palacio despejado y tres televisores delante de BCD, antes del kiosco')
    ok(run("""const c=document.createElement('canvas').getContext('2d'),capas=[];
        const dibuja=c.drawImage.bind(c);
        c.drawImage=(img,...a)=>{if(a.length===8 && a[7]===394)capas.push([art.indexOf(img),a[4],a[6],a[1]]);
          dibuja(img,...a);};
        Alameda.back(c,{cam:0,stairs:0},art);
        if(capas.length!==1||capas[0][0]!==6)return false;
        for(const cam of [620,870,1070]){
          capas.length=0;Alameda.back(c,{cam,stairs:0},art);
          const tienda=capas.find(([id,x,w])=>id===5 && x+w/2===1350-cam);
          if(!tienda||capas.some(([id,x,w,sy])=>id===6&&sy===2&&x+w>tienda[1]))return false;
        }
        return true;
        """),'la vitrina se mueve con M04 sin superponerse al palacio')
    HEROES = ['pedrito', 'lamon', 'eltono']
    ok(run("""const samples=[];
        const pencil=document.createElement('canvas').getContext('2d');
        pencil.canvas.width=960;pencil.canvas.height=540;
        function visit(cam){
          pencil.clearRect(0,0,960,540);
          Alameda.back(pencil,{cam,stairs:0},art);
          Alameda.front(pencil,{cam},art);
          const row=pencil.getImageData(0,310,960,1).data;
          if(!row.every((v,i)=>i%4!==3||v===255))throw Error('vacío en el fondo');
          return pencil.canvas.toDataURL('image/jpeg',.5);
        }
        const path=[0,600,1140,1860,3060,4020,5270,6200,7720,8340];
        for(const cam of path)samples.push(visit(cam));
        return new Set(samples).size===path.length && path.reverse().every(cam=>visit(cam)===samples.pop());
        """),'fondos continuos y reversibles en las siete transiciones')
    ok(run("""notice('VENDEDOR',260);press('hit');release('hit');return route.banner===0"""),'saltar aviso del vendedor con puño')
    for index,width in [(0,960),(1,640),(2,1280),(0,1280)]:
        p.set_viewport_size(dict(width=width,height=round(width*9/16)))
        p.evaluate('async c=>{probe("exit()");await Arena.open(GRILLA.find(h=>h.id===c),true)}',
                   HEROES[index])
        state=run("""
          const log=[];Zombis.elige=()=>null;Armas.cobre=Aliados.hojas.bailarin=null;      // la ruta clasica, golpe a golpe como siempre: sin el casco (F02) ni ayuda (F03), que tienen su propia prueba
          for(let t=0;t<20000&&active();t++){
            const atras=route.safe.index===5&&!route.safe.papel&&route.cam+p.x>papelX()+20;      // el papel puede quedar a la espalda
            if(route.locked){release("right");release("left");}else if(atras){release("right");press("left");}else{release("left");press("right");}
            """+ayuda.PELEA+"""
            const old=route.safe.index;
            """+ayuda.TOMA+"""tick();
            if(mode==='lectura'){release('right');release('left');"""+ayuda.LEE+""";press('right');}      // el papel: obligatorio
            if(route.cam<0||route.cam>8340)throw Error('cámara');
            if(old!==route.safe.index){
              if(foes.length||reserve.length)throw Error('puerta prematura');
              log.push(kills);
            }
          }
          draw();return {...Arena.state,log}
        """)
        ok(state['mode']=='result' and state['hp']>0 and state['log']==p.evaluate(ayuda.BAJAS),'cinco salidas sin duplicar',state)
        ok(state['kills']*100<state['score']-1000-5*state['hp']<state['kills']*400,'bono único y puntaje',state)      # el valor exacto por baja se mide en test-continuidad
        if width==960: baseline=state
        if index==0:ok(state==baseline,'mismo mundo en dos resoluciones')
        ok(run("return !Alameda.load(hero.id)"),'se libera partida completada')
    p.tap('#share')
    p.wait_for_selector('#bajar',timeout=25000)     # la postal se pinta en vivo: con el equipo cargado pasa de 7 s y termina bien
    ok(p.evaluate("resumenLogro.textContent.includes('Rumbo al Metro')"),'postal de etapa 1')
    p.tap('#cerrarPostal')
    # EL TRASPASO A LA LÍNEA 1. Desde la B61 despejar la Alameda no ofrece
    # «OTRA VEZ» sino subir al tren, y la partida sigue siendo una: vidas,
    # puntos y zombies se heredan. Para volver a probar la Alameda hay que
    # salir a la portada, que es justo lo que esta prueba hace a continuación.
    ok(p.locator('#retry').inner_text().startswith('LÍNEA 1'),
       'despejada la Alameda, el parte ofrece el tren',p.locator('#retry').inner_text())
    p.tap('#retry')
    p.wait_for_function("Arena.state.mode==='fight'")
    ok(run("return [route.via,via.etapa,kills,route.safe.lives,Math.round(route.cam)]")
       ==['metro',2,p.evaluate(ayuda.BAJAS)[-1],3,0],'y sube al tren con la partida puesta',
       run("return [route.via,via.etapa,kills,route.safe.lives]"))
    p.evaluate("probe('exit()')")   # el boton PORTADA vive en el parte, que
    p.wait_for_selector('#title.ready')  # esta escondido mientras se pelea
    # R01: el cruce dejo un Metro guardado, asi que Campaña ofrece continuarlo
    # y la Alameda se vuelve a empezar con su accion explicita.
    p.tap('#cta')
    ok(p.locator('#goBtn').inner_text().startswith('CONTINUAR · LÍNEA 1'),
       'tras cruzar, Campaña ofrece continuar la Línea 1')
    p.tap('#alameda')
    p.wait_for_function("Arena.state.mode==='fight'")
    vuelta=run("return [route.via,route.safe.index,kills,route.safe.lives]")
    ok(vuelta==['alameda',0,0,3],
       'y la Alameda se puede volver a empezar desde la portada',vuelta)
    # El resto de esta suite prueba la Alameda sola: se aparta el Metro guardado.
    p.evaluate("()=>{Metro.save('pedrito',null)}")
    B1=p.evaluate(ayuda.BAJAS)[0]
    ok(run("""press('right');for(let i=0;i<2000&&active();i++){
        if(route.locked){release('right');if(i%20===0){press('kick');release('kick');}}
        tick();if(route.safe.index===1)break;
      }return route.safe.index===1"""),'primer control')
    result=run("""press('left');for(let i=0;i<300;i++)tick();release('left');
        press('right');for(let i=0;i<300;i++)tick();release('right');
        return [route.safe.index,score,route.locked,kills]""")
    ok(result[0]==1 and result[2:]==[False,B1],'retroceso sin repetir el primer combate',result)
    for n in [2,1]:
        life=run("press('right');for(let i=0;i<5000&&active();i++)tick();return Arena.state")
        ok(life['mode']=='life' and life['lives']==n,'descuento de vida',life)
        if n==2:
            p.tap('#retry')
            ok(run('return p.hp===100 && score===route.safe.score && kills===%d'%B1),'restaurar control')
    p.reload()
    p.wait_for_selector('#title.ready')
    p.tap('#cta')
    ok(p.locator('#goBtn').inner_text().startswith('CONTINUAR'),'continuar tras recargar')
    p.tap('#goBtn')
    p.wait_for_function("Arena.state.mode==='fight'")
    ok(run('return route.safe.lives===1 && kills===%d && score===route.safe.score'%B1),'recarga conserva vida y puntos')
    ok(run("press('right');for(let i=0;i<5000&&active();i++)tick();return mode==='result'&&!p.hp&&!Alameda.load(hero.id)"),'derrota en la tercera vida')
    p.reload()
    ok(p.evaluate("""()=>{localStorage.setItem('18z.run.v1.pedrito','{');return !Alameda.load('pedrito')}"""),'guardado corrupto')
    ok(p.evaluate("""()=>{Storage.prototype.setItem=()=>{throw Error('denegado')};
      const s=Alameda.create('lamon',false).safe;
      return !Alameda.save('lamon',s)&&Alameda.load('lamon').lives===3}"""),'sin permiso conserva sesión')
    ok(not errors,'sin errores de navegador',errors)
    b.close()
ayuda.resumen('test-ruta')
