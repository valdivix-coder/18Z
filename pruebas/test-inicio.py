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
    page.add_init_script(ayuda.SIN_AVISO)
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
    page.tap('#casaIr'); page.tap('#skip')
    page.wait_for_selector('#title.ready')
    page.wait_for_timeout(800)
    targets('cta','listen','sndBtn')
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
          const boxes=[grab,kick,hit,dodge,pad].map(b=>b.getBoundingClientRect());
          return boxes.every((a,i)=>boxes.slice(i+1).every(b=>a.right<=b.left||b.right<=a.left||
            a.bottom<=b.top||b.bottom<=a.top));
        }''',left),'cinco controles sin solapamiento',left)
    page.evaluate("arena.classList.remove('lefty')")
    page.tap('#kick')
    page.wait_for_function("Arena.state.attack==='kick'")
    ok(page.evaluate("!Arena.state.height&&!document.getElementById('jump')"),'la patada sale de un toque, de pie, y no hay botón de salto')
    page.wait_for_timeout(700)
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
    page.wait_for_function("!roster.hidden")
    ok(page.evaluate("vid.paused && roster.textContent==='SEGUIR · LA MON'"),'vuelta directa con el personaje guardado')
    targets('roster','cta','listen')
    page.tap('#roster');page.wait_for_function("Arena.state.mode==='fight'")
    ok(page.evaluate("Arena.state.hero==='lamon'&&Arena.state.sector===0"),'SEGUIR entra de un toque a su campaña');page.tap('#pause');page.tap('#exit')
    page.evaluate('void Arena.open(SEL.last,false)')
    page.wait_for_function("Arena.state.mode==='fight'")
    ok(page.evaluate("Arena.state.hero==='lamon' && Arena.state.assisted && arena.classList.contains('lefty')"),'un toque y preferencias conservadas')
    for w,h in [(844,390),(1280,720),(1366,768),(640,360)]:
        page.set_viewport_size(dict(width=w,height=h))
        page.wait_for_function('''([w,h])=>innerWidth===w && innerHeight===h &&
          Math.abs(stage.getBoundingClientRect().height-Math.min(w*540/parseFloat(stage.style.width),h))<1''',arg=[w,h])
        targets('pause','hit','kick','dodge','grab','sndBtn')
        ok(page.evaluate("pad.getBoundingClientRect().left>kick.getBoundingClientRect().right"),'zurdo sin solapamiento')
    page.tap('#dodge')
    page.wait_for_function('Arena.state.dodgeCool>0')
    ok(page.evaluate("dodge.getBoundingClientRect().left>kick.getBoundingClientRect().right"),'esquiva táctil zurda separada')
    page.wait_for_function('Arena.state.dodge===0')
    session=page.context.new_cdp_session(page)
    # La pagina no se amplia (game/pantalla.js): aunque alguien pida 1,75, los botones quedan donde estaban y enteros a la vista.
    for factor in (1.75,1.25,1):
        session.send('Emulation.setPageScaleFactor',{'pageScaleFactor':factor})
        page.wait_for_timeout(140)
        ok(page.evaluate("""factor=>{
          const v=visualViewport;
          return Math.abs(v.scale-1)<.02 && [stage,fight,pad,hit,kick,dodge,grab,pause,sndBtn].every(el=>{
            const r=el.getBoundingClientRect();
            return r.width>0 && r.left>=v.offsetLeft-1 && r.top>=v.offsetTop-1 &&
                   r.right<=v.offsetLeft+v.width+1 && r.bottom<=v.offsetTop+v.height+1;
          });
        }""",factor),'combate completo aunque se pida ampliar',factor)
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
    page.evaluate("localStorage.setItem('18z.hero','reserva')")
    page.reload()
    page.wait_for_selector('#title.ready')
    ok(page.evaluate("SEL.last.id==='pedrito'"),'preferencia no jugable se descarta')
    page.tap('#replayBtn')
    page.wait_for_function("vid.currentTime>.1")
    ok(page.evaluate("!ended && !vid.paused"),'se puede repetir la intro')
    # ---------- R06 · soltar siempre y volver a tomar el control (I1 a I5) ----------
    SRC=(Path(ayuda.RAIZ)/'demo.js').read_text()
    def combate(lefty):
        ctx=browser.new_context(viewport={'width':844,'height':390},is_mobile=True,has_touch=True)
        pg=ctx.new_page();pg.set_default_timeout(9000)
        pg.add_init_script(ayuda.SIN_AVISO)
        fallos=[];pg.on('pageerror',lambda e:fallos.append(str(e)))
        pg.route('**/demo.js*',lambda r:r.fulfill(content_type='application/javascript',
            body=SRC.replace('  return {open,prepare','window.probe=f=>eval(f); return {open,prepare')))
        pg.goto(ayuda.servidor());pg.tap('#casaIr'); pg.tap('#skip');pg.wait_for_selector('#title.ready')
        pg.evaluate("localStorage.setItem('18z.hero','pedrito')");pg.reload();pg.wait_for_selector('#title.ready')
        pg.tap('#cta');pg.tap('#goBtn');pg.wait_for_function("Arena.state.mode==='fight'")
        pg.evaluate("l=>{arena.classList.toggle('lefty',l)}",lefty)
        pg.evaluate("probe('p.inv=9999')")
        ses=ctx.new_cdp_session(pg)
        def pt(nombre,i,dx=0):
            b=pg.locator('#'+nombre).bounding_box()
            return dict(x=b['x']+b['width']/2+dx,y=b['y']+b['height']/2,id=i)
        def toque(ev,*puntos):
            ses.send('Input.dispatchTouchEvent',dict(type=ev,touchPoints=list(puntos)))
        return ctx,pg,fallos,pt,toque
    def eje(pg):return pg.evaluate("probe('[dx,dy,stick,keys.has(\\'hit\\'),keys.has(\\'kick\\'),pad.firstElementChild.style.transform,controls.size]')")
    def esperar(pg,pasos=3,reanudar=True):
        pg.evaluate("([n,r])=>probe('(()=>{cancelAnimationFrame(frame);for(let i=0;i<'+n+';i++)tick();if('+r+')frame=requestAnimationFrame(loop);})()')",[pasos,'true' if reanudar else 'false'])
    def x_mundo(pg):return pg.evaluate("probe('Math.round(route.cam+p.x)')")
    BLOQUEA="""for(const t of ['pointerup','pointercancel','lostpointercapture'])for(const el of [pad,hit,kick])el.addEventListener(t,e=>e.stopImmediatePropagation(),true);"""
    for lefty in (False,True):
        mano='zurda' if lefty else 'diestra'
        # I1 · derecha -> puño con otro dedo -> el primero termina SIN que el elemento lo sepa -> izquierda con un dedo nuevo
        ctx,pg,fallos,pt,toque=combate(lefty)
        pg.evaluate("probe('route.cam=0;p.x=300;p.y=420')")
        f1=pt('pad',1,22);toque('touchStart',f1);esperar(pg,3)
        ok(eje(pg)[0]>.3,'I1 '+mano+': el pad empuja a la derecha')
        f2=pt('hit',2);toque('touchStart',f1,f2)
        pg.evaluate(BLOQUEA)                       # el elemento pierde sus finales; solo los ve el documento
        toque('touchEnd',f1)                       # el primer dedo se va fuera del elemento
        e=eje(pg)
        ok(e[0]==0 and e[1]==0 and e[2] is None and e[5] in ('','translate(0px, 0px)'),'I1 '+mano+': eje, dueño y perilla a cero al instante',e)
        ok(e[3] is True,'I1 '+mano+': el puño del otro dedo sigue intacto',e)
        f3=pt('pad',3,-22);toque('touchStart',f2,f3)
        ok(eje(pg)[0]<-.3,'I1 '+mano+': la dirección opuesta se acepta en el primer paso libre',eje(pg))
        x0=x_mundo(pg);esperar(pg,12)
        ok(x_mundo(pg)<x0,'I1 '+mano+': la marcha va hacia atrás',[x0,x_mundo(pg)])
        toque('touchEnd')
        ok(not fallos,'I1 '+mano+': sin errores',fallos)
        ctx.close()
        # I2 · cancelación, pérdida de captura, final duplicado y orden invertido
        for variante in ('cancel','captura','duplicado','orden','solo_touch'):
            ctx,pg,fallos,pt,toque=combate(lefty)
            if variante=='orden':
                f2=pt('hit',2);toque('touchStart',f2);f1=pt('pad',1,22);toque('touchStart',f2,f1)
                pg.evaluate(BLOQUEA);toque('touchEnd',f2)
                e=eje(pg)
                ok(e[3] is False and e[0]>.3,'I2 '+mano+' orden invertido: el puño termina y el pad sigue vivo',e)
                toque('touchEnd')
            else:
                f1=pt('pad',1,22);toque('touchStart',f1)
                if variante=='captura':
                    pg.evaluate("probe('pad.releasePointerCapture(stick)')")
                    pg.evaluate(BLOQUEA)
                    toque('touchEnd')
                elif variante=='solo_touch':
                    # los finales de puntero se pierden hasta en el documento; solo llega el fin del toque, sin dedos
                    pg.evaluate("()=>{for(const t of ['pointerup','pointercancel','lostpointercapture'])window.addEventListener(t,e=>e.stopImmediatePropagation(),true)}")
                    toque('touchEnd')
                elif variante=='cancel':
                    pg.evaluate(BLOQUEA);toque('touchCancel')
                else:
                    viejo=pg.evaluate("probe('stick')")
                    toque('touchEnd',f1);f3=pt('pad',3,-22);toque('touchStart',f3)
                    ok(eje(pg)[2]!=viejo,'I2 '+mano+' duplicado: el nuevo dedo es otro dueño',[viejo,eje(pg)[2]])
                    pg.evaluate("id=>{for(const t of ['pointerup','pointercancel','lostpointercapture'])document.dispatchEvent(new PointerEvent(t,{pointerId:id,pointerType:'touch',bubbles:true}))}",viejo)
                e=eje(pg)
                if variante=='duplicado':
                    ok(e[0]<-.3 and e[2] is not None,'I2 '+mano+' duplicado: una terminación antigua no cancela al nuevo dueño',e)
                    toque('touchEnd')
                else:
                    ok(e[0]==0 and e[2] is None and e[6]==0,'I2 '+mano+' '+variante+': cero dueños huérfanos',e)
            e=eje(pg)
            ok(e[0]==0 and e[2] is None and e[6]==0 and e[3] is False,'I2 '+mano+' '+variante+': al terminar todo no queda nada',e)
            ok(not fallos,'I2 '+mano+' '+variante+': sin errores',fallos)
            ctx.close()
        # I2 · un movimiento de raton sin boton activo es un final perdido (el boton se soltó fuera de la ventana)
        ctx,pg,fallos,pt,toque=combate(lefty)
        ses2=ctx.new_cdp_session(pg);c=pt('pad',0,22)
        ses2.send('Input.dispatchMouseEvent',dict(type='mousePressed',x=c['x'],y=c['y'],button='left',buttons=1,clickCount=1))
        ok(eje(pg)[0]>.3,'I2 '+mano+' raton: el pad empuja con el ratón apretado',eje(pg))
        ses2.send('Input.dispatchMouseEvent',dict(type='mouseMoved',x=c['x']+5,y=c['y'],button='none',buttons=0))
        e=eje(pg);ok(e[0]==0 and e[2] is None,'I2 '+mano+' raton: moverse sin boton activo reconcilia el final perdido',e)
        ok(not fallos,'I2 '+mano+' raton: sin errores',fallos)
        ctx.close()
        # I3 · captura que falla (pad y patada), después un apoyo válido sostenido 10 s
        ctx,pg,fallos,pt,toque=combate(lefty)
        pg.evaluate("()=>{window.__n=0;const o=pad.setPointerCapture.bind(pad);pad.setPointerCapture=function(i){if(window.__n++===0)throw new DOMException('x','InvalidStateError');return o(i)}}")
        f1=pt('pad',1,22);toque('touchStart',f1);toque('touchEnd')
        e=eje(pg)
        ok(e[2] is None and e[0]==0,'I3 '+mano+': si la captura del pad falla no queda el pad ocupado',e)
        f2=pt('pad',2,22);toque('touchStart',f2)
        ok(eje(pg)[0]>.3,'I3 '+mano+': el siguiente apoyo válido funciona',eje(pg))
        pg.wait_for_timeout(10200)
        e=eje(pg);ok(e[0]>.3 and e[2] is not None,'I3 '+mano+': el apoyo sano sigue vivo tras 10 s sin moverse',e)
        toque('touchEnd')
        pg.evaluate("()=>{window.__k=0;const o=kick.setPointerCapture.bind(kick);kick.setPointerCapture=function(i){if(window.__k++===0)throw new DOMException('x','InvalidStateError');return o(i)}}")
        k1=pt('kick',4);toque('touchStart',k1);toque('touchEnd')
        e=eje(pg);ok(e[4] is False and e[6]==0,'I3 '+mano+': si la captura de la patada falla tampoco queda ocupada',e)
        k2=pt('kick',5);toque('touchStart',k2)
        ok(eje(pg)[6]==1,'I3 '+mano+': y la siguiente patada se toma',eje(pg));toque('touchEnd')
        ok(not fallos,'I3 '+mano+': sin errores sin tratar',fallos)
        ctx.close()
        # I4 · pausar con carga y con un pedido de bazuca pendiente
        ctx,pg,fallos,pt,toque=combate(lefty)
        pg.evaluate("probe('cancelAnimationFrame(frame)')")
        f1=pt('pad',1,22);f2=pt('hit',2);toque('touchStart',f1,f2);esperar(pg,71,False)
        ok(pg.evaluate("Arena.state.charge")>1,'I4 '+mano+': tras 71 pasos hay carga')
        pg.evaluate("probe('pause()')")
        toque('touchEnd')
        pg.evaluate("probe('resume()')");esperar(pg,5)
        e=eje(pg)
        ok(pg.evaluate("Arena.state.charge")==0 and e[0]==0 and e[3] is False,'I4 '+mano+': tras la pausa no hay carga ni deriva',e)
        ctx.close()
        ctx,pg,fallos,pt,toque=combate(lefty)
        pg.evaluate("probe('cancelAnimationFrame(frame);p.eq=Equipo.nuevo(\\'bazuca\\');p.eq.espera=3;p.eq.pedido=8;kills=0;proy.length=0;pause();resume();cancelAnimationFrame(frame)')")
        esperar(pg,10)
        ok(pg.evaluate("probe('[p.eq.pedido,p.eq.municion,proy.length]')")==[0,6,0],'I4 '+mano+': el pedido de bazuca no sobrevive a la pausa (cero tiros)',pg.evaluate("probe('[p.eq.pedido,p.eq.municion,proy.length]')"))
        ctx.close()
        # I5 · tecla y toque comparten el movimiento y el puño sin pisarse
        ctx,pg,fallos,pt,toque=combate(lefty)
        pg.keyboard.down('ArrowRight');f1=pt('pad',1,22);toque('touchStart',f1);toque('touchEnd')
        ok(pg.evaluate("probe('keys.has(\\'right\\')')") is True and eje(pg)[0]==0,'I5 '+mano+': soltar el dedo conserva la flecha',eje(pg))
        pg.keyboard.up('ArrowRight')
        ok(pg.evaluate("probe('keys.has(\\'right\\')')") is False,'I5 '+mano+': soltar la tecla la apaga')
        pg.keyboard.down('a');h=pt('hit',2);toque('touchStart',h);toque('touchEnd')
        ok(eje(pg)[3] is True,'I5 '+mano+': soltar el botón NO suelta el puño que sostiene la tecla A',eje(pg))
        pg.keyboard.up('a')
        ok(eje(pg)[3] is False,'I5 '+mano+': y soltar la tecla lo suelta')
        toque('touchStart',pt('hit',3));pg.keyboard.down('a');pg.keyboard.up('a')
        ok(eje(pg)[3] is True,'I5 '+mano+': soltar la tecla NO suelta el puño del dedo',eje(pg));toque('touchEnd')
        f1=pt('pad',4,22);toque('touchStart',f1)
        pg.evaluate("probe('pause()')");pg.evaluate("l=>{leftHand.checked=l;arena.classList.toggle('lefty',l)}",not lefty);toque('touchEnd')
        pg.evaluate("probe('resume()')");esperar(pg,4)
        ok(eje(pg)[0]==0 and eje(pg)[2] is None,'I5 '+mano+': invertir la mano en pausa no deja desplazamiento',eje(pg))
        ok(not fallos,'I5 '+mano+': sin errores',fallos)
        ctx.close()
    ok(not errors,'sin errores',errors)
    browser.close()
ayuda.resumen('test-inicio')
