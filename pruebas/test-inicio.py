"""Primer minuto y segunda visita desde un móvil simulado."""
from playwright.sync_api import sync_playwright
from pathlib import Path
import os
import ayuda
from ayuda import ok
with sync_playwright() as pw:
    # misma razon que en test-combate: la ruta la sabe `ayuda`
    browser=pw.chromium.launch(executable_path=ayuda.chromium_path(),args=['--no-sandbox','--autoplay-policy=document-user-activation-required'])
    page=browser.new_page(viewport={'width':640,'height':360},is_mobile=True,has_touch=True)
    page.set_default_timeout(8000)
    errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.goto(ayuda.servidor())
    def shot(name):
        if os.environ.get('SHOTS'):
            page.wait_for_timeout(440)
            page.screenshot(path=str(Path(ayuda.RAIZ).parent/('ux42-'+name+'.png')))
    def targets(*ids):
        for name in ids:
            rect=page.locator('#'+name).bounding_box()
            ok(rect and rect['x']>=0 and rect['y']>=0 and rect['x']+rect['width']<=page.viewport_size['width']+.1 and min(rect['width'],rect['height'])>=47.99 and rect['y']+rect['height']<=page.viewport_size['height']+.1,'botón visible de 48 px '+name,rect)
    page.tap('#skip')
    page.wait_for_selector('#title.ready')
    page.wait_for_timeout(800)
    targets('roster','cta','listen','sndBtn')
    shot('inicio')
    page.tap('#cta')
    # por ID y no por posicion: la grilla va alfabetica
    page.tap('.slot:nth-child(%d)' % (1 + page.evaluate(
        "GRILLA.findIndex(h=>h.id==='lamon')")))
    targets('goBtn','back')
    shot('selector')
    page.tap('#goBtn')
    page.wait_for_function("Arena.state.mode==='fight'")
    ok(page.evaluate("Arena.state.hero==='lamon' && !coach.hidden"),'entrada inmediata con indicación')
    for left in (False,True):
        ok(page.evaluate('''left=>{
          arena.classList.toggle('lefty',left);
          const boxes=[jump,grab,kick,hit,dodge,pad].map(b=>b.getBoundingClientRect());
          return boxes.every((a,i)=>boxes.slice(i+1).every(b=>a.right<=b.left||b.right<=a.left||
            a.bottom<=b.top||b.bottom<=a.top));
        }''',left),'seis controles sin solapamiento',left)
    page.evaluate("arena.classList.remove('lefty')")
    page.tap('#jump')
    page.wait_for_function('Arena.state.height>0')
    page.tap('#kick')
    ok(page.evaluate("Arena.state.jump>0&&Arena.state.attack==='kick'"),'patada aérea con dos toques')
    page.wait_for_function('Arena.state.jump===0')
    shot('juego')
    page.tap('#pause')
    shot('pausa')
    targets('retry','change','exit')
    page.tap('#leftLabel')
    page.tap('#assistLabel')
    page.tap('#retry')
    ok(page.evaluate("Arena.state.assisted && arena.classList.contains('lefty')"),'preferencias aplicadas')
    page.reload()
    page.wait_for_selector('#title.ready')
    ok(page.evaluate("vid.paused && roster.textContent.includes('LA MON')"),'vuelta directa con el personaje guardado')
    page.tap('#roster')
    page.wait_for_function("Arena.state.mode==='fight'")
    ok(page.evaluate("Arena.state.hero==='lamon' && Arena.state.assisted && arena.classList.contains('lefty')"),'un toque y preferencias conservadas')
    for w,h in [(844,390),(1280,720),(1366,768),(640,360)]:
        page.set_viewport_size(dict(width=w,height=h))
        page.wait_for_function('''([w,h])=>innerWidth===w && innerHeight===h &&
          Math.abs(stage.getBoundingClientRect().height-Math.min(w*540/parseFloat(stage.style.width),h))<1''',arg=[w,h])
        targets('pause','hit','kick','dodge','grab','jump','sndBtn')
        ok(page.evaluate("pad.getBoundingClientRect().left>kick.getBoundingClientRect().right"),'zurdo sin solapamiento')
    page.tap('#dodge')
    page.wait_for_function('Arena.state.dodgeCool>0')
    ok(page.evaluate("dodge.getBoundingClientRect().left>kick.getBoundingClientRect().right"),'esquiva táctil zurda separada')
    page.wait_for_function('Arena.state.dodge===0')
    session=page.context.new_cdp_session(page)
    # El zoom cambia el área visible sin cambiar innerWidth ni causar window.resize.
    for factor in (1.75,1.25,1):
        session.send('Emulation.setPageScaleFactor',{'pageScaleFactor':factor})
        page.wait_for_timeout(140)
        ok(page.evaluate("""factor=>{
          const v=visualViewport;
          return Math.abs(v.scale-factor)<.02 && [stage,fight,pad,hit,kick,dodge,grab,jump,pause,sndBtn].every(el=>{
            const r=el.getBoundingClientRect();
            return r.width>0 && r.left>=v.offsetLeft-1 && r.top>=v.offsetTop-1 &&
                   r.right<=v.offsetLeft+v.width+1 && r.bottom<=v.offsetTop+v.height+1;
          });
        }""",factor),'combate completo con zoom',factor)
    page.evaluate("safeFrame.style.padding='7px 40px 15px 26px';fit()")
    ok(page.evaluate("""()=>{const r=stage.getBoundingClientRect();
      return r.left>=25 && r.right<=innerWidth-39 && r.top>=6 && r.bottom<=innerHeight-14}"""),'zona segura asimétrica')
    page.evaluate("safeFrame.style.padding='';fit()")
    def point(name,i,offset=0):
        box=page.locator('#'+name).bounding_box()
        return dict(x=box['x']+box['width']/2+offset,y=box['y']+box['height']/2,id=i)
    def touch(event,*points):
        session.send('Input.dispatchTouchEvent',dict(type=event,touchPoints=list(points)))
    stick=point('pad',1,20)
    touch('touchStart',stick)
    touch('touchStart',stick,point('hit',2))
    page.wait_for_function('Arena.state.charge>.25')
    touch('touchEnd')
    ok(page.evaluate('Arena.state.x>306 && Arena.state.charge===0'),'mover y cargar simultáneamente')
    page.set_viewport_size(dict(width=360,height=640))
    page.wait_for_function("Arena.state.mode==='pause'")
    page.set_viewport_size(dict(width=640,height=360))
    ok(page.evaluate("Arena.state.mode==='pause' && Arena.state.charge===0"),'girar pausa y limpia')
    page.evaluate("localStorage.setItem('18z.hero','tatan')")
    page.reload()
    page.wait_for_selector('#title.ready')
    ok(page.evaluate("SEL.last.id==='pedrito'"),'preferencia no jugable se descarta')
    page.tap('#replayBtn')
    page.wait_for_function("vid.currentTime>.1")
    ok(page.evaluate("!ended && !vid.paused"),'se puede repetir la intro')
    ok(not errors,'sin errores',errors)
    browser.close()
ayuda.resumen('test-inicio')
