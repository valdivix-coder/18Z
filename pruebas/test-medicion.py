"""A02. Instrumentación de la simulación real solo durante la prueba."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import ayuda
from ayuda import ok

source=(Path(ayuda.RAIZ)/'demo.js').read_text()
def after(marker,js):
    global source
    assert source.count(marker)==1, marker
    source=source.replace(marker,marker+'\n'+js)

after('window.Arena = (() => {',"""
    let stats, startPress;
    function event(type,data){
      if(stats.events.length>=600)stats.events.shift();
      stats.events.push({type,steps,...data});
    }
    window.readStats=()=>stats;
    window.advanceSecond=()=>{
      cancelAnimationFrame(frame);
      const base=last;
      for(let i=1;i<=120;i++){
        loop(base+i*1000/120);
        cancelAnimationFrame(frame);
      }
      return stats;
    };
    window.checkDamage=()=>{
      p.hp=5; p.inv=0; hurtPlayer({face:1},10);
      for(let i=0;i<605;i++)event('sample',{i});
      p.hp=5; p.inv=0; hurtPlayer({face:1},10);
      return stats.events;
    };
""")
after('function reset(){','stats={callbacks:0,ticks:0,draws:0,events:[]};startPress=null;')
after('function loop(time){','if(active())stats.callbacks++;')
after('function tick(){','stats.ticks++;')
after('function draw(){','stats.draws++;')
after('queued={name,ttl:10};','startPress={name,time:performance.now()};')
after(',...box,cuerpo?cuerpo.x:-w/2+adjust,cuerpo?cuerpo.y:-h+4,w,cuerpo?cuerpo.alto:h);',"""
    if(player && idx>=3 && startPress?.name===p.kind){
      event('pose',{attack:p.kind,ms:performance.now()-startPress.time});
      startPress=null;
    }
""")
after('function clearInput(){','startPress=null;')
after('function hurtPlayer(e,amount){',"""
    if(!p.inv)event('damage',{before:p.hp,amount:Math.min(amount,p.hp)});
""")
after('function exit(change=false){','stats=null;startPress=null;')
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=ayuda.chromium_path(),args=['--no-sandbox'])
    pg=browser.new_page(viewport=dict(width=844,height=390))
    pg.route('**/demo.js*',lambda r:r.fulfill(content_type='application/javascript',body=source))
    pg.goto(ayuda.servidor())
    pg.click('#casaIr'); pg.click('#skip')
    pg.evaluate('void Arena.open(SEL.last,false)')
    pg.wait_for_function("Arena.state.mode==='fight'")
    pg.keyboard.press('j')
    pg.wait_for_function('readStats().events.some(e=>e.type==="pose")')
    pose=pg.evaluate('readStats().events.find(e=>e.type==="pose")')
    print('Primer puño en Chromium local, ms',round(pose['ms'],1))
    ok(pose['attack']=='hit' and pose['ms']>=0,'latencia de primera pose',pose)
    pg.click('#pause')
    before=pg.evaluate('readStats()')
    pg.wait_for_timeout(3000)
    ok(pg.evaluate('readStats()')==before,'tres segundos sin simular ni dibujar durante pausa')
    afterStats=pg.evaluate('()=>{retry.click();return advanceSecond()}')
    ok(afterStats['callbacks']-before['callbacks']==120,'120 llamadas sintéticas')
    ok(59<=afterStats['ticks']-before['ticks']<=61,'simulación fija en un segundo')
    ok(59<=afterStats['draws']-before['draws']-1<=61,'dibujo separado del reloj de pantalla')
    events=pg.evaluate('checkDamage()')
    ok(len(events)==600 and events[0]['i']==6,'historial limitado a 600 registros')
    ok(events[-1]['before']==5 and events[-1]['amount']==5,'daño efectivo antes de recuperar vida')
    pg.evaluate('pause.click();document.getElementById("exit").click()')
    ok(pg.evaluate('readStats()===null'),'limpieza al salir')

    # ---------- EL MEDIDOR DE LA ETAPA A ----------
    # El plan pide medir en aparatos reales y eso no se puede hacer desde
    # aqui. Lo que si se comprueba es que el teléfono PUEDA medirse solo:
    # que el panel exista, que no estorbe a quien juega, y que los
    # numeros que muestra sean los del aparato y no cero.
    ok(pg.evaluate("document.getElementById('medida').hidden"),
       'el panel de medicion no se ve mientras se juega')
    ok(pg.evaluate("!document.querySelector('#title button#medidaAbrir')"),
       'y no gasta un boton de la portada')
    pg.evaluate("version.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))")
    ok(pg.evaluate("document.getElementById('medida').hidden"),
       'un toque suelto en el rotulo no lo abre')
    for _ in range(3):
        pg.evaluate("version.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))")
        pg.wait_for_timeout(90)
    ok(not pg.evaluate("document.getElementById('medida').hidden"),
       'tres toques seguidos en el rotulo lo abren')
    txt = pg.evaluate("document.getElementById('medidaTxt').textContent")
    print(txt.replace('\n', ' | '))
    for linea in ['primer cuadro', 'retardo del toque', 'hasta la pelea',
                  'fps mediana', 'peor cuadro', 'vueltas de segundo plano',
                  'errores', 'arranque']:
        ok(linea in txt, 'el informe trae «%s»' % linea)
    # Los numeros tienen que ser del aparato, no ceros de relleno: si el
    # medidor se desconectara del lazo del juego —ya paso, porque un
    # `const` de guion clasico no queda en `window`— esto cae.
    import re
    m = re.search(r'cuadros medidos: (\d+)', txt)
    ok(bool(m) and int(m.group(1)) > 30,
       'midio cuadros de verdad durante la pelea', m and m.group(1))
    m = re.search(r'primer cuadro: (\d+) ms', txt)
    ok(bool(m) and int(m.group(1)) > 0, 'y el primer cuadro trae su tiempo', txt)
    ok('18-Z · B' in txt, 'y dice que version se midio')
    pg.evaluate("document.getElementById('medidaCerrar').click()")
    ok(pg.evaluate("document.getElementById('medida').hidden"), 'y se cierra')
    browser.close()
ayuda.resumen('test-medicion')
