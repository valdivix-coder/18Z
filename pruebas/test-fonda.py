"""La Gran Fonda Gran: entrada a la etapa 4 (R05).

Escenario de interior; desde B132 se prueba con sus dibujos de verdad. Desde B146, cuatro puertas de 7, 15, 15
y 16 en dos y tres oleadas, hasta cinco activos a la vez, y entradas propias de una fiesta; un corredor libre de 70 unidades; control
previo a la grieta; un corazon que suma 30 (hasta 100) y una eleccion de arma antes del
duelo. Mientras no haya jefe, se detiene EXPLICITAMENTE como prueba: sin victoria, sin
bono y sin postal final.

Y aqui se cierra el pendiente de D07: el RECEPTOR real de la carga. El equipo y el combo
historico que salen del arco de las Ramadas tienen que llegar aqui tal cual.
"""
import json
import re
from pathlib import Path
from playwright.sync_api import sync_playwright
import ayuda
from ayuda import ok

SRC = (Path(ayuda.RAIZ) / 'demo.js').read_text()

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=['--no-sandbox'])

    ARTE = """async()=>{const trae=n=>new Promise((ok,no)=>{const i=new Image();i.onload=()=>ok(i);i.onerror=no;i.src='assets/'+n+'.webp';});window.ART=[,,,,await trae('fonda-01'),await trae('fonda-gente')];}"""

    def abrir(hero='pedrito', extra=None):
        ctx = b.new_context(viewport=dict(width=844, height=390), has_touch=True, is_mobile=True)
        pg = ctx.new_page(); pg.set_default_timeout(12000)
        pg.add_init_script(ayuda.SIN_AVISO)
        fallos = []; pg.on('pageerror', lambda e: fallos.append(str(e)))
        pg.route('**/demo.js*', lambda r: r.fulfill(content_type='application/javascript',
            body=SRC.replace('  return {open,prepare', 'window.probe=f=>eval(f); return {open,prepare')))
        pg.goto(ayuda.servidor(abiertas=True)); pg.tap('#casaIr'); pg.tap('#skip'); pg.wait_for_selector('#title.ready')
        pg.evaluate("""([h,x])=>{localStorage.setItem('18z.hero',h);
          for(const [k,v] of Object.entries(x||{}))localStorage.setItem(k,v);}""", [hero, extra])
        pg.reload(); pg.wait_for_selector('#title.ready')
        pg.evaluate(ARTE)
        return ctx, pg, fallos

    def fonda(h='pedrito', sector='grieta', **kw):
        d = dict(version=1, id=h, sector=sector, hp=60, lives=2, kills=90, score=15000,
                 elapsed=400, best=11, assist=False, consumos=[]); d.update(kw)
        return {'18z.fonda.v1.' + h: json.dumps(d)}

    def espiar(pg):
        pg.evaluate("()=>{window.__c=[];const o=Firma.cut;Firma.cut=function(...a){window.__c.push(a[0]||'');return o.apply(this,a)}}")

    def a_la_fonda(extra=None, hero='pedrito'):
        """Campaña -> continuar -> pelea ya dentro de la Fonda."""
        ctx, pr, fallos = abrir(hero, extra)
        pr.tap('#cta'); pr.tap('#goBtn'); pr.wait_for_function("Arena.state.mode==='fight'")
        return ctx, pr, fallos

    ctx, p, fallos = abrir()
    # ---------- 1 · forma del escenario ----------
    ok(p.evaluate("Fonda.sectors.map(s=>s.id).join()") == 'puerta,pista,mesas,escenario,grieta',
       'cinco sectores: la puerta, la pista, las mesas, el escenario y la grieta')
    ok(p.evaluate("Fonda.sectors.slice(0,4).map(s=>s.waves.reduce((n,w)=>n+w.length,0)).join()") == '7,15,15,16'
       and p.evaluate("Fonda.sectors[4].waves.length") == 0,
       'cuatro puertas de 7, 15, 15 y 16, y la grieta sin pelea')
    ok(p.evaluate("Fonda.sectors.every(s=>s.waves.every(w=>w.every(r=>['walk','heavy','runner'].includes(r.role||r)&&(!r.de||['baile','techo','suelo'].includes(r.de)))))"),
       'solo caminante, pesado y corredor')
    ok(p.evaluate("Fonda.etapa===4 && Fonda.bono===false && Fonda.sigue===null && Fonda.conserva===true"
                  " && Fonda.music==='fonda' && !Fonda.provisional && Fonda.assets.join()==='fonda-01,fonda-gente,carril-01' && Fonda.interior===true"),
       'etapa 4, interior, pintada, sin bono de parte (la victoria la paga el duelo) y con el control conservado')
    libre = p.evaluate("""(()=>{let min=999;
      for(const s of Fonda.sectors)for(let x=s.start;x<s.start+s.width;x+=10)min=Math.min(min,Fonda.corredorLibre(s,x));
      return min;})()""")
    ok(libre >= 70, 'siempre queda un corredor libre de 70 unidades o mas (aun con las mesas reservadas)', libre)
    ok(p.evaluate("Fonda.corredor")==70,'y el corredor esta declarado en 70')

    usos = {}
    for nombre, opc in re.findall(r'via\.([A-Za-z_]+)(\?\.)?', SRC):
        usos[nombre] = usos.get(nombre, True) and bool(opc)
    exigidas = sorted(k for k, o in usos.items() if not o)
    falta = p.evaluate("ks=>ks.filter(k=>!(k in Fonda))", exigidas)
    ok(falta == [], 'cumple el contrato entero que el motor le exige a un escenario', falta)
    ctx.close()

    # ---------- 2 · EL RECEPTOR REAL DE LA CARGA (cierra el pendiente de D07) ----------
    EQS = {
        'sin equipo': "null",
        'terremoto': "Object.assign(Equipo.nuevo('terremoto'),{pasos:700})",
        'parrilla': "Object.assign(Equipo.nuevo('parrilla'),{pasos:500,municion:1,coccion:20})",
        'bazuca': "Object.assign(Equipo.nuevo('bazuca'),{pasos:900,municion:4,espera:10})",
    }
    for nombre, lit in EQS.items():
        ctx, pr, fallos = abrir('pedrito', {})
        espiar(pr)
        pr.tap('#cta'); pr.tap('#goBtn'); pr.wait_for_function("Arena.state.mode==='fight'")
        pr.evaluate("""probe(`(()=>{cancelAnimationFrame(frame);route=Ramadas.create('pedrito',false,{hp:100,lives:3,kills:50,score:8000,best:11});
          via=Ramadas;reset();mode='fight';p.inv=9999;foes=[];reserve=[];
          p.eq=%s;route.safe.index=4;route.cam=4640;p.x=700;p.y=421;
          let n=0;while(n++<400&&mode==='fight')tick();
          window.__carga=Equipo.guardable(p.eq);})()`)""" % lit)
        pr.wait_for_function("Arena.state.mode==='result'")
        sc0 = pr.evaluate("probe('Math.round(score)')")
        w0 = pr.evaluate("window.__c.filter(x=>x==='win').length")
        carga = pr.evaluate("window.__carga")
        ok(pr.locator('#retry').inner_text().startswith('GRAN FONDA'),
           nombre+': el parte del arco ofrece entrar a la Gran Fonda', pr.locator('#retry').inner_text())
        pr.tap('#retry'); pr.wait_for_function("Arena.state.mode==='fight'")
        rz = pr.evaluate("probe('[route.via,route.safe.index,route.safe.lives,kills,Math.round(score),p.best,p.eq&&Equipo.guardable(p.eq),route.safe.eq]')")
        ok(rz[0]=='fonda' and rz[1]==0 and rz[2]==3 and rz[3]==50 and rz[4]==sc0 and rz[5]==11,
           nombre+': entra con la partida puesta y el combo historico (mejor racha 11)', rz)
        if carga is None:
            ok(rz[6] is None and rz[7] is None, nombre+': sin carga no se inventa equipo', rz)
        else:
            vivo = rz[6]
            ok(rz[7]==carga and vivo is not None and vivo['tipo']==carga['tipo'] and vivo['pasos']<=carga['pasos']
               and carga['pasos']-vivo['pasos']<=600,
               nombre+': EL RECEPTOR recibe la carga de D07 tal cual (el tiempo solo pudo bajar)', [carga, rz[6], rz[7]])
        ok(pr.evaluate("window.__c.filter(x=>x==='win').length")==w0==1,
           nombre+': entrar a la Fonda no cobra otro bono ni otra victoria', w0)
        ok(pr.evaluate("Fonda.load('pedrito')?.score")==sc0 and pr.evaluate("Ramadas.load('pedrito')") is None,
           nombre+': la semilla queda guardada antes de pelear y las Ramadas se liberan')
        ctx.close()

    # ---------- 3 · cuatro puertas, con reserva y a lo mas cinco activos ----------
    ctx, pr, fallos = a_la_fonda({})   # Campaña sin guardados: arranca la Alameda; se reemplaza la ruta a mano
    pr.evaluate("probe(`(()=>{cancelAnimationFrame(frame);route=Fonda.create('pedrito',false,{hp:100,lives:3,kills:0,score:0,best:0});via=Fonda;reset();mode='fight';})()`)")
    g = pr.evaluate("""probe(`(()=>{
      cancelAnimationFrame(frame);p.inv=9999;
      const grupos=[0,0,0,0],vistos=new Set(),maxActivos=[];let n=0,max=0,de=-1;
      press('right');
      while(n++<60000&&mode==='fight'&&route.safe.index<4){
        if(route.cerco){release('right');foes=[];reserve=[];}      // las pantallas cerradas entre puertas (B145) se miden en test-cercos
        else if(route.locked){
          if(de!==route.safe.index){de=route.safe.index;max=0;}
          for(const e of foes)if(!vistos.has(e)){vistos.add(e);grupos[de]++;}
          release('right');
          // pelea de verdad: el jugador los vence uno a uno (los mas cercanos)
          max=Math.max(max,foes.length);
          // se vence a uno (con el poder, que ni el corredor esquiva ni el pesado bloquea) recien cuando la pista esta llena
          // o ya no queda reserva: asi se ve el tope de cada tramo
          if(n%20===0&&(!reserve.length||foes.length>=Fonda.tope(route))){const e=foes.find(Entradas.blanco);if(e)damage(e,999,1,'power');}
          maxActivos[route.safe.index]=max;
        }else press('right');
        tick();
        if(route.locked&&!route.cerco)max=Math.max(max,foes.length),maxActivos[route.safe.index]=max;
      }
      release('right');
      return {grupos,maxActivos,idx:route.safe.index,n};})()`)""")
    ok(g['grupos']==[7,15,15,16],'las cuatro puertas sueltan a 7, 15, 15 y 16, y no falta ninguno', g)
    ok(g['maxActivos']==[4,4,5,5],
       'hasta cuatro a la vez en la entrada y la pista, y cinco despues: el resto espera en reserva', g)
    ok(g['idx']==4, 'despejados los cuatro, se llega a la grieta', g)
    ok(pr.evaluate("Fonda.load('pedrito')?.index")==4,
       'se crea el control previo a la grieta (el guardado queda en «grieta»)')
    ok(pr.evaluate("JSON.parse(localStorage.getItem('18z.fonda.v1.pedrito')).sector")=='grieta','y se guarda por ID de sector, no por posicion')
    ctx.close()

    # ---------- 3b · B146: la fiesta muerde ----------
    ctx, pr, fallos = a_la_fonda({})
    pr.evaluate("probe(`(()=>{cancelAnimationFrame(frame);route=Fonda.create('pedrito',false,{hp:100,lives:3,kills:0,score:0,best:0});via=Fonda;reset();mode='fight';})()`)"); pr.evaluate("async()=>{await Zombis.trae('fonda',n=>new Promise((ok,no)=>{const i=new Image();i.onload=()=>ok(i);i.onerror=no;i.src='assets/'+n+'.webp';}))}")
    q = pr.evaluate("""(()=>{const l=Entradas.salidas(Fonda.sectors,Fonda.cercos),b=l.filter(q=>q.de==='baile').map(q=>q.x),t=l.filter(q=>q.de==='techo'),P=Fonda.banda.parejas,barra=Fonda.puestos.find(q=>q[0]==='barra')[1],E=Fonda.banda.x;
      return {par:b.length===8&&b.every(x=>P.some(c=>Math.abs(c-x)===31)),libre:P.filter(c=>b.includes(c-31)).every(c=>!Fonda.sectors.some(s=>(s.reservas||[]).some(m=>c+62>m.x&&c-62<m.x+m.w))),
        salta:t.length===5&&t.every(q=>{const x=q.x-70;return Math.abs(x-barra)<216||x>E-61&&x<E+445;}),traje:l.filter(q=>q.de==='baile').map(q=>q.traza).join()};})()""")
    ok(q['par'] and q['libre'] and q['traje'] == ','.join(['huaso', 'china'] * 4), 'cada pareja que se convierte es una que ya bailaba, sin una mesa delante: huaso y china', q)
    ok(q['salta'], 'los que saltan parten desde el meson o desde la tarima, no del aire', q)
    q = pr.evaluate("""probe(`(()=>{const o={};for(const reducido of [false,true]){route.safe.index=0;route.cerco=null;route.salio={};route.cam=320;route.locked=true;p.x=430;p.y=430;p.inv=1e9;foes=[];reserve=[];restos=[];cards=[];route.reducido=reducido;wave=1;spawn();
        const l=[],hum=document.createElement('canvas').getContext('2d');hum.canvas.width=960;hum.canvas.height=540;
        const uno=t=>{const v=hum.drawImage;let h=0;hum.drawImage=function(...a){if(a[0]===ART[5]){const m=hum.getTransform(),x=m.e+m.a*(a[5]+a[7]/2);if(Math.abs(x-(900-31-320))<34&&m.f>370)h=Math.max(h,Math.abs(m.a));}return v.apply(this,a);};route.paso=steps;Fonda.back(hum,route,ART);hum.drawImage=v;
          const e=foes.find(e=>e.nace&&e.nace.clave==='0.869'),c={globalAlpha:1,s:1,translate(){},scale(a){this.s*=a;},rotate(){}};let z=0;if(e){Entradas.postura(c,e,1,170,reducido);z=reducido?+(c.globalAlpha>0):c.s;}return [t,+h.toFixed(2),+z.toFixed(2)];};
        for(let t=0;t<47;t++){l.push(uno(t));freeze=0;tick();}o[reducido?'quieto':'mueve']=l;route.salio={};}
      return o;})()`)""")
    m = q['mueve']; giro = next(i for i, v in enumerate(m) if v[1] < .1)
    ok(m[0][1] == 1 and m[0][2] == 0 and 10 <= giro <= 15 and all(a[1] >= b[1] for a, b in zip(m, m[1:])) and all(v[1] == 0 for v in m[giro + 1:]), 'quien baila da la vuelta hasta quedar de canto y no vuelve a aparecer', m[:18])
    ok(all((v[1] > 0) != (v[2] > 0) for v in m if v[0] != giro) and all(a[2] <= b[2] + .001 for a, b in zip(m[:30], m[1:30])) and .95 < m[44][2] <= 1, 'y de esa misma vuelta sale el zombi: nunca se ven los dos, ni falta alguno', [v for v in m if (v[1] > 0) == (v[2] > 0)])
    ok(all(v[1] == 0 for v in q['quieto']), 'con movimiento reducido no hay giro: uno reemplaza al otro', q['quieto'][:4])
    q = pr.evaluate("""probe(`(()=>{const f=(i,h)=>{route.safe.index=i;route.salio={};route.hechos=new Set(h);route.cam=2460;const v=ctx.drawImage;let n=0;ctx.drawImage=function(...a){if(a[0]===ART[5]&&Math.abs(ctx.getTransform().e/scale-(3280-2460))<45)n++;return v.apply(this,a);};route.reducido=false;Fonda.back(ctx,route,ART);delete ctx.drawImage;return n;};
      const T=i=>({safe:{index:i}});return {antes:f(2,[]),despues:f(2,['c2850']),luego:f(3,[]),jefe:[Fonda.tope(T(4)),Fonda.manos(T(4)),Fonda.ritmo(T(4)),Fonda.firmes(T(4))],
        armas:[0,3,4].map(i=>Fonda.recogidas(Fonda.create('pedrito',false,{index:i})).map(q=>q.tipo).sort().join())};})()`)""")
    ok(q['antes'] >= 1 and q['despues'] == 0 and q['luego'] == 0, 'quien ya se fue a pelear no aparece bailando despues', q)
    ok(q['jefe'] == [3, 1, 1, False], 'con los jefes nada cambia: las reglas nuevas son solo del salon', q['jefe'])
    ok(q['armas'] == ['bazuca,bazuca,corazon,parrilla,parrilla,terremoto,terremoto'] * 2 + ['bazuca,corazon,parrilla,terremoto'], 'en el salon hay tres cosas para defenderse; en la antesala, lo de siempre', q['armas'])
    ok(not fallos, 'sin errores en la fiesta', fallos[:3]); ctx.close()

    # ---------- 4 · en la grieta: corazon, eleccion de arma y la parada explicita ----------
    ctx, pr, fallos = a_la_fonda(fonda('pedrito', hp=50, best=11))
    espiar(pr)
    rg = pr.evaluate("probe('[route.via,route.safe.index,p.hp,p.best,route.locked,foes.length,Math.round(route.cam+p.x)]')")
    ok(rg[0]=='fonda' and rg[1]==4 and rg[2]==50 and rg[3]==11 and rg[4] is False and rg[5]==0,
       'continuar reanuda en la grieta con la salud y el combo del control, sin repetir las peleas', rg)
    hearts = pr.evaluate("""probe(`(()=>{
      const l=via.recogidas(route);
      const corazon=l.filter(i=>i.tipo==='corazon').length,armas=l.filter(i=>i.tipo!=='corazon').map(i=>i.tipo).sort();
      return {corazon,armas};})()`)""")
    ok(hearts['corazon']==1 and hearts['armas']==['bazuca','parrilla','terremoto'],
       'en la grieta se ofrece un corazon y una eleccion entre las tres armas', hearts)
    # el corazon: +30 y nunca pasa de 100
    co = pr.evaluate("""probe(`(()=>{
      cancelAnimationFrame(frame);foes=[];p.inv=9999;
      const c=via.recogidas(route).find(i=>i.tipo==='corazon');
      p.x=c.x-route.cam;p.y=c.y;tick();
      return {hp:p.hp,safeHp:route.safe.hp,consumos:route.safe.consumos,quedan:via.recogidas(route).filter(i=>i.tipo==='corazon').length};})()`)""")
    ok(co['hp']==80 and co['safeHp']==80 and co['consumos']==['corazon'] and co['quedan']==0,
       'el corazon suma 30, se marca como consumido y no vuelve a aparecer', co)
    ctx.close()
    ctx, pr, fallos = a_la_fonda(fonda('pedrito', hp=90))
    tope = pr.evaluate("""probe(`(()=>{cancelAnimationFrame(frame);foes=[];p.inv=9999;
      const c=via.recogidas(route).find(i=>i.tipo==='corazon');p.x=c.x-route.cam;p.y=c.y;tick();return p.hp;})()`)""")
    ok(tope==100,'con 90 de salud el corazon deja en 100, no en 120', tope)
    ctx.close()

    # --- la eleccion de arma: nunca se toma sola; elegir una descarta las otras; no se duplica al recargar
    ctx, pr, fallos = a_la_fonda(fonda('pedrito', hp=60))
    el = pr.evaluate("""probe(`(()=>{
      cancelAnimationFrame(frame);foes=[];p.inv=9999;p.eq=null;
      const armas=via.recogidas(route).filter(i=>i.tipo!=='corazon');
      const a=armas.find(i=>i.tipo==='parrilla');
      p.x=a.x-route.cam;p.y=a.y;
      for(let i=0;i<5;i++)tick();
      const sinElegir={eq:p.eq,oferta:p.ofrece&&p.ofrece.tipo,quedan:via.recogidas(route).filter(i=>i.tipo!=='corazon').length};
      press('equip');release('equip');
      const tras={eq:p.eq&&p.eq.tipo,consumos:route.safe.consumos,quedan:via.recogidas(route).filter(i=>i.tipo!=='corazon').length};
      return {sinElegir,tras};})()`)""")
    ok(el['sinElegir']['eq'] is None and el['sinElegir']['oferta']=='parrilla' and el['sinElegir']['quedan']==3,
       'las armas se OFRECEN al tocarlas (E o boton), no se toman solas: es una eleccion', el)
    ok(el['tras']['eq']=='parrilla' and 'arma' in el['tras']['consumos'] and el['tras']['quedan']==0,
       'elegir una descarta las otras dos y marca el consumo', el)
    gd = pr.evaluate("JSON.parse(localStorage.getItem('18z.fonda.v1.pedrito'))")
    ok('arma' in gd['consumos'] and gd['eq'] and gd['eq']['tipo']=='parrilla',
       'la eleccion queda guardada en el control (arma elegida y consumo)', gd)
    pr.reload(); pr.wait_for_selector('#title.ready')
    pr.tap('#cta'); pr.tap('#goBtn'); pr.wait_for_function("Arena.state.mode==='fight'")
    rec = pr.evaluate('''probe(`[p.eq&&p.eq.tipo,via.recogidas(route).filter(i=>i.tipo!=="corazon").length,route.safe.consumos]`)''')
    ok(rec[0]=='parrilla' and rec[1]==0 and 'arma' in rec[2],
       'al recargar conserva el arma elegida y NO vuelve a ofrecer la eleccion (sin recompensas duplicadas)', rec)
    ctx.close()

    # --- E06: vencida Lucia, el cierre: victoria, bono y postal; el control se suelta (el detalle vive en test-final)
    ctx, pr, fallos = a_la_fonda(fonda('pedrito', hp=100, consumos=['corazon','arma']))
    espiar(pr)
    sc = pr.evaluate("probe('Math.round(score)')")
    # E04: antes de la parada esta el Emperador; su relevo no es una victoria (lo cubre test-jefe)
    pr.evaluate("""probe(`(()=>{cancelAnimationFrame(frame);foes=[];p.inv=9999;route.cam=6040;p.x=700;   // junto a la grieta
      let n=0;while(n++<30&&!foes.some(e=>e.jefe))tick();foes[0].hp=301;golpeJefe(foes[0],99,1,'hit');freeze=0;tick();cierraRelevo();cancelAnimationFrame(frame);foes[0].hp=1;golpeJefe(foes[0],9,1,'hit');freeze=0;
      p.inv=9999;p.x=700;n=0;while(n++<600&&mode==='fight')tick();})()`)""")
    pr.wait_for_function("Arena.state.mode==='lectura'"); pr.evaluate("Historia.saltar()")
    fin = pr.evaluate("""()=>({t:document.getElementById('result').textContent,share:!document.getElementById('share').hidden,
      w:window.__c.filter(x=>x==='win').length,score:Math.round(Number(probe('score'))),btn:document.getElementById('retry').textContent})""")
    ok(fin['t']=='¡SANTIAGO RESISTE!' and 1000<fin['score']-sc<=1500 and fin['share'] and fin['w']==1,
       'vencer a la ultima jefa cierra el juego: victoria, bono una vez y postal', fin)
    ok(pr.evaluate("Fonda.load('pedrito')") is None and pr.evaluate("Finales.leer('pedrito').victoria.n")==1,'el control se suelta y la victoria queda en el historial')
    pr.wait_for_timeout(650); pr.tap('#retry'); pr.wait_for_function("Arena.state.mode==='fight'")
    vuelta = pr.evaluate("probe('[route.via,route.safe.index,score]')")
    ok(vuelta==['alameda',0,0], '«jugar de nuevo» empieza otra campaña en la Alameda', vuelta)
    ok(not fallos,'sin errores en el cierre', fallos)
    ctx.close()

    # ---------- 5 · guardados: viejos, rotos y cambio de heroe ----------
    for nombre, malo in [('sector desconocido', fonda('pedrito', sector='narnia')),
                         ('JSON roto', {'18z.fonda.v1.pedrito': '{'}),
                         ('vidas imposibles', fonda('pedrito', lives=0))]:
        ctx, pr, fallos = abrir('pedrito', malo)
        pr.tap('#cta')
        ok(not pr.locator('#goBtn').inner_text().startswith('CONTINUAR · GRAN'),
           'un guardado de la Fonda roto ('+nombre+') no bloquea la campaña', pr.locator('#goBtn').inner_text())
        ctx.close()
    ctx, pr, fallos = abrir('pedrito', fonda('pedrito', consumos=['corazon', 'basura', 7, 'corazon']))
    pr.tap('#cta'); pr.tap('#goBtn'); pr.wait_for_function("Arena.state.mode==='fight'")
    ok(pr.evaluate("probe('route.safe.consumos')")==['corazon'],
       'los consumos desconocidos o repetidos se limpian sin tirar la partida')
    ctx.close()
    ctx, pr, fallos = abrir('pedrito', {**fonda('pedrito'), **fonda('lamon', sector='mesas', hp=70)})
    pr.tap('#cta')
    t1 = pr.locator('#goBtn').inner_text()
    pr.evaluate("document.querySelectorAll('#slots .slot')[GRILLA.findIndex(h=>h.id==='eltono')].click()")
    t2 = pr.locator('#goBtn').inner_text()
    pr.evaluate("document.querySelectorAll('#slots .slot')[GRILLA.findIndex(h=>h.id==='lamon')].click()")
    t3 = pr.locator('#goBtn').inner_text()
    pr.evaluate("document.querySelectorAll('#slots .slot')[GRILLA.findIndex(h=>h.id==='pedrito')].click()")
    t4 = pr.locator('#goBtn').inner_text()
    ok('GRAN FONDA' in t1.upper() and t2.startswith('INICIAR') and 'GRAN FONDA' in t3.upper() and t4==t1,
       'cambiar de heroe y regresar no borra el control de cada uno', [t1, t2, t3, t4])
    pr.evaluate("document.querySelectorAll('#slots .slot')[GRILLA.findIndex(h=>h.id==='lamon')].click()")
    pr.tap('#goBtn'); pr.wait_for_function("Arena.state.mode==='fight'")
    pr.evaluate("probe('exit()')"); pr.wait_for_selector('#title.ready')
    ok(pr.evaluate("Fonda.load('pedrito')?.index")==4 and pr.evaluate("Fonda.load('lamon')?.index")==2,
       'jugar y salir con otro heroe deja intacto el control del primero')
    ctx.close()

    # ---------- 5b · el receptor SANEA la carga; lo consumido no vuelve; la grieta no se salta ----------
    ctx, pr, fallos = abrir()
    san = pr.evaluate("""(()=>{
      const base={hp:77,lives:2,kills:9,score:1234,best:5};
      const bueno=Object.assign(Equipo.nuevo('terremoto'),{pasos:300});
      const malos=[{v:1,tipo:'bazuca',municion:99,pasos:900,coccion:0,espera:0},'hola',{v:7,tipo:'terremoto',pasos:10,municion:0,coccion:0,espera:0}];
      const r=malos.map(e=>{const s=Fonda.create('pedrito',false,Object.assign({},base,{eq:e})).safe;return [s.eq,s.hp,s.score,s.kills,s.lives];});
      const b=Fonda.create('pedrito',false,Object.assign({},base,{eq:Equipo.guardable(bueno)})).safe.eq;
      return {r,bueno:b&&b.tipo,pasos:b&&b.pasos};})()""")
    ok(all(x == [None, 77, 1234, 9, 2] for x in san['r']),
       'el receptor descarta una carga imposible SIN tirar salud, puntaje, bajas ni vidas', san)
    ok(san['bueno'] == 'terremoto' and san['pasos'] == 300, 'y una carga valida llega entera', san)
    segue = pr.evaluate("""(()=>{
      const r=Fonda.create('pedrito',false,{consumos:['corazon'],index:4});
      return Fonda.recogidas(r).map(i=>i.tipo).sort();})()""")
    ok(segue == ['bazuca', 'parrilla', 'terremoto'],
       'con el corazon ya consumido no se vuelve a ofrecer (solo queda la eleccion de arma)', segue)
    inicio = pr.evaluate("""(()=>{
      const out=[];
      for(const index of [0,1,2,3]){
        const r=Fonda.create('pedrito',false,{index});
        r.cam=6040;const pl={x:700};
        Fonda.travel(r,pl);out.push(r.stairs);
      }
      return out;})()""")
    ok(inicio == [0, 0, 0, 0], 'sin haber despejado la pista no se puede cruzar la grieta', inicio)
    ctx.close()
    ctx, pr, fallos = a_la_fonda(fonda('pedrito', hp=60, consumos=['corazon']))
    rec2 = pr.evaluate("probe('via.recogidas(route).map(i=>i.tipo).sort()')")
    ok(rec2 == ['bazuca', 'parrilla', 'terremoto'] and pr.evaluate("probe('p.hp')") == 60,
       'al continuar con el corazon consumido, no hay corazon y la salud no cambia', rec2)
    ctx.close()

    # ---------- 6 · el salon pintado ----------
    ctx, p, fallos = abrir()
    capas = p.evaluate("""(()=>{
      const mk=()=>{const l=document.createElement('canvas').getContext('2d');l.canvas.width=960;l.canvas.height=540;return l;};
      const out={huecos:[],frenteCentro:0};
      for(const cam of [0,1400,2800,4200,5600]){
        const r=Object.assign(Fonda.create('pedrito',false),{cam});
        const l=mk();Fonda.back(l,r,ART);
        for(const y of [60,200,340,384,430,510]){
          const f=l.getImageData(0,y,960,1).data;
          for(let i=3;i<f.length;i+=4)if(f[i]!==255){out.huecos.push([cam,y]);break;}
        }
        const f=mk();Fonda.front(f,r);
        const d=f.getImageData(0,0,960,540).data;let o=0;      // B147: toda la pantalla; el error vivia justo en los bordes que no se miraban
        for(let i=3;i<d.length;i+=4)if(d[i]>0)o++;
        out.frenteCentro+=o;
      }
      return out;})()""")
    ok(capas['huecos']==[],'el interior se dibuja entero, sin agujeros', capas['huecos'])
    ok(capas['frenteCentro']==0,'delante de quien pelea no hay nada, en toda la pantalla', capas)
    hoja = p.evaluate("""(()=>{const P=Fonda.piezas,G=Fonda.gente,o={mb:(ART[4].width*ART[4].height+ART[5].width*ART[5].height)*4/1048576,lado:Math.max(ART[4].width,ART[4].height,ART[5].width,ART[5].height)};
      const fuera=(T,I)=>Object.entries(T).filter(([n,[x,y,w,h]])=>x<0||y<0||x+w>I.width||y+h>I.height).map(q=>q[0]);
      const pisan=T=>{const L=Object.entries(T),m=[];for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++){const a=L[i][1],b=L[j][1];if(a[0]<b[0]+b[2]&&b[0]<a[0]+a[2]&&a[1]<b[1]+b[3]&&b[1]<a[1]+a[3])m.push(L[i][0]+'/'+L[j][0]);}return m;};
      o.fuera=[...fuera(P,ART[4]),...fuera(G,ART[5])];o.pisan=[...pisan(P),...pisan(G),...pisan(Ramadas.piezas)];
      o.faltan=[...new Set(Fonda.puestos.map(q=>q[0])),'mesa0','mesa1','mesa2','escenario','muro','suelo','foco','charco','guirnalda','farol0','farol1','farol2','farol3'].filter(n=>!P[n]);
      o.cuadros=['huaso0','huaso1','china0','china1','pandero','guitarra','acordeon'].map(n=>Object.keys(G).filter(k=>k.startsWith(n+'.')).length);
      const foto=(cam,sin)=>{const l=document.createElement('canvas').getContext('2d',{willReadFrequently:true});l.canvas.width=960;l.canvas.height=540;const g={};for(const n of sin){g[n]=P[n];delete P[n];}
        Fonda.back(l,Object.assign(Fonda.create('pedrito',false),{cam,tema:0}),ART);Object.assign(P,g);return l.getImageData(0,394,960,146).data;};
      o.bajo=[0,900,1500,2300,3080,3900,4500,5600].map(cam=>{const a=foto(cam,[]),b=foto(cam,['puerta','fardo','barra','escenario','mesa0','mesa1','mesa2']);let c=0;for(let i=0;i<a.length;i+=4)if(Math.abs(a[i]-b[i])+Math.abs(a[i+1]-b[i+1])+Math.abs(a[i+2]-b[i+2])>30)c++;return c;});return o;})()""")
    ok(hoja['fuera']==[] and hoja['pisan']==[] and hoja['faltan']==[], 'cada pieza esta en su hoja, ninguna pisa a otra y no falta ninguna', hoja)
    ok(hoja['cuadros']==[6,6,6,6,3,4,5], 'seis cuadros por cada bailarin de cueca, tres del pandero, cuatro de la guitarra y cinco del acordeon', hoja['cuadros'])
    ok(hoja['mb']<19 and hoja['lado']<=2048, 'cabe en un telefono: menos memoria que las laminas de la Alameda', hoja)
    ok(max(hoja['bajo'])==0, 'ningun mueble pasa de los 11 de fondo que se le reservaron: el corredor de 70 queda libre', hoja['bajo'])
    lugar = p.evaluate("""(()=>{const foto=(cam,sin)=>{const l=document.createElement('canvas').getContext('2d',{willReadFrequently:true});l.canvas.width=960;l.canvas.height=540;const P=Fonda.piezas,g=P[sin];if(sin)delete P[sin];
        Fonda.back(l,Object.assign(Fonda.create('pedrito',false),{cam,tema:0}),ART);if(sin)P[sin]=g;return l.getImageData(0,110,960,270).data;};
      const o={};for(const [n,cam] of [['puerta',0],['cartel',1700],['barra',3080],['escenario',4500]]){const a=foto(cam),b=foto(cam,n);let c=0;for(let i=0;i<a.length;i+=4)if(Math.abs(a[i]-b[i])+Math.abs(a[i+1]-b[i+1])+Math.abs(a[i+2]-b[i+2])>30)c++;o[n]=c;}
      let m=0;for(let cam=0;cam<=Fonda.length-960;cam+=90){const l=document.createElement('canvas').getContext('2d');l.canvas.width=960;l.canvas.height=540;let n=0;const d=l.drawImage;l.drawImage=function(...a){n++;return d.apply(this,a);};Fonda.back(l,Object.assign(Fonda.create('pedrito',false),{cam,tema:3}),ART);m=Math.max(m,n);}
      o.dibujos=m;return o;})()""")
    ok(min(lugar['puerta'],lugar['cartel'],lugar['barra'],lugar['escenario'])>8000, 'cada sector se reconoce sin leer el marcador: la puerta, el letrero de la cueca, la barra y el escenario', lugar)
    ok(lugar['dibujos']<=60, 'el salon pide pocos dibujos por cuadro', lugar)
    ctx.close()

    # ---------- 7 · E01: la banda y las parejas, al compas del reloj musical ----------
    ctx, p, fallos = abrir()
    PART = (Path(ayuda.RAIZ) / 'herramientas' / 'partitura.py').read_text()
    bar = float(re.search(r'"fonda":\s*\(([\d.]+),', PART).group(1))
    motivo_p = json.loads(re.search(r'beat=t\+(\[[\d,]+\])\[j\]', PART).group(1))
    en_fonda = re.search(r'if i in \((0,4,8,12)\)', PART)
    info = p.evaluate("Fonda.banda")
    ok(info['compas'] == bar and info['motivo'] == motivo_p and en_fonda is not None,
       'el reloj visual usa el compas y el motivo (re, la, fa, mi) de la partitura, no numeros propios', [info['compas'], info['motivo'], bar, motivo_p])
    dur = float(__import__('subprocess').run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0',
            str(Path(ayuda.RAIZ) / 'assets' / 'fonda-44.mp3')], capture_output=True, text=True).stdout.strip())
    ok(abs(dur - info['bucle']) < .2 and info['bucle'] == 16 * bar, 'el bucle son 16 compases y coincide con la duracion del tema real', [dur, info['bucle']])
    P = lambda t: p.evaluate("t=>Fonda.pulso(t)", t)
    casos = [(0, 0, 0, True, True, 0), (.25, 0, 1, False, False, 1), (.75, 0, 3, True, False, 2), (1.25, 0, 5, False, False, 3),
             (1.5, 1, 0, True, True, -1), (6, 4, 0, True, True, 0), (6.8, 4, 3, True, False, 2), (24, 0, 0, True, True, 0)]
    mal = [(t, P(t)) for t, c, k, a, f_, m in casos
           if not (P(t)['compas'] == c and P(t)['corchea'] == k and P(t)['acento'] == a and P(t)['fuerte'] == f_ and P(t)['motivo'] == m)]
    ok(mal == [], 'el pulso cae donde cae la musica: acentos en corcheas 0 y 3, motivo en los compases 0, 4, 8 y 12', mal)
    ok(P(None)['t'] == 0 and P(float('nan'))['t'] == 0 and P(-1.5)['compas'] == 15, 'un reloj roto o negativo no rompe el pulso')

    def tomar(t, cam_extra=-300, reducido=False, tema=True):
        return p.evaluate("""([t,cam,red,usar])=>{const ex=Fonda.banda.x;
          const r=Object.assign(Fonda.create('pedrito',false),{cam:ex+cam,reducido:red});if(usar)r.tema=t;
          const l=document.createElement('canvas').getContext('2d',{willReadFrequently:true});l.canvas.width=960;l.canvas.height=540;
          Fonda.back(l,r,ART);
          const d=l.getImageData(0,0,960,540).data;let h=0;const alto=[];
          for(let i=0;i<d.length;i+=4){h=(h*31+d[i]*3+d[i+1]*7+d[i+2]*11)>>>0;}
          return {h,piso:Array.from(d.slice(381*960*4)).reduce((a,v,i)=>(a*31+v)>>>0,0),
                  cuenta:c=>0,data:null};}""", [t, cam_extra, reducido, tema])
    # una toma de 20 s a 8 cuadros por segundo: cambia, es periodica de 6 s y no toca el piso de combate
    ts = [i * .125 for i in range(160)]
    tomas = [tomar(t) for t in ts]
    distintas = len({x['h'] for x in tomas[:48]})
    periodica = all(tomas[i]['h'] == tomas[i + 48]['h'] for i in range(0, 112))
    ok(distintas >= 20, 'con sonido: la banda y las parejas se mueven (20 s de toma, no es una imagen fija)', distintas)
    ok(periodica, 'y la toma es periodica con el motivo (cada cuatro compases = 6 s): vuelve al mismo cuadro', None)
    ok(len({x['piso'] for x in tomas}) == 1, 'la banda y las parejas NO tocan el piso de combate (y>=381) en ningun cuadro')
    ok(tomar(0.01)['h'] == tomar(24.01)['h'], 'el bucle cierra: 24 s despues vuelve a la misma pose')
    mudas = {tomar(0, tema=False)['h'] for _ in range(3)}
    ok(len(mudas) == 1, 'sin reloj (sin audio y antes del primer paso) se dibuja una pose fija, sin error')
    red = {tomar(t, reducido=True)['h'] for t in ts[:48]}
    ok(len(red) == 1, 'modo reducido: la pose queda quieta en cualquier momento del tema')
    # identificables: cada instrumento se ve en su sitio y con su color, tambien en reducido
    def instrumentos(red):
        return p.evaluate("""red=>{const ex=Fonda.banda.x;
          const r=Object.assign(Fonda.create('pedrito',false),{cam:ex-300,reducido:red,tema:.01});
          const l=document.createElement('canvas').getContext('2d',{willReadFrequently:true});l.canvas.width=960;l.canvas.height=540;
          Fonda.back(l,r,ART);
          const n=(x0,x1,f)=>{const d=l.getImageData(300+x0,205,x1-x0,60).data;let c=0;for(let i=0;i<d.length;i+=4)if(f(d[i],d[i+1],d[i+2]))c++;return c;};
          const cuero=(R,G,B)=>R>150&&G>.68*R&&G<.92*R&&B>.42*R&&B<.78*R,madera=(R,G,B)=>R>110&&G>.4*R&&G<.72*R&&B<.42*R,rojo=(R,G,B)=>R>110&&G<.45*R&&B<.5*R;
          return {pandero:n(68,104,cuero),guitarra:n(175,222,madera),fuelle:n(268,312,cuero),lados:n(262,318,rojo)};}""", red)
    for red in (False, True):
        col = instrumentos(red); ok(col['pandero'] > 250 and col['guitarra'] > 220 and col['fuelle'] > 60 and col['lados'] > 300,
           'se identifican el pandero, la guitarra y el acordeon por su forma y color' + (' (movimiento reducido)' if red else ''), col)
    # cada integrante se mueve por su cuenta; las parejas tambien cuando el escenario no esta a la vista
    def region(t, x0, x1, y0=200, y1=310, cam=-300):
        return p.evaluate("""([t,cam,x0,x1,y0,y1])=>{const ex=Fonda.banda.x;
          const r=Object.assign(Fonda.create('pedrito',false),{cam:ex+cam,tema:t});
          const l=document.createElement('canvas').getContext('2d',{willReadFrequently:true});l.canvas.width=960;l.canvas.height=540;
          Fonda.back(l,r,ART);const d=l.getImageData(x0,y0,x1-x0,y1-y0).data;let h=0;
          for(let i=0;i<d.length;i++)h=(h*31+d[i])>>>0;return h;}""", [t, cam, x0, x1, y0, y1])
    ok(region(.01, 374, 412, 216, 300) != region(.2, 374, 412, 216, 300), 'el pandero se mueve con el acento', None)
    ok(region(.01, 450, 535, 216, 300) != region(.26, 450, 535, 216, 300), 'la guitarra rasguea corchea a corchea', None)
    ok(region(0, 550, 640, 216, 300) != region(.375, 550, 640, 216, 300), 'el fuelle del acordeon se abre y se cierra dentro del compas', None)
    ok(region(.01, 60, 900, 300, 380, cam=-3000) != region(.2, 60, 900, 300, 380, cam=-3000) if False else
       len({region(t, 0, 960, 290, 380, cam=-2200) for t in (0, .1, .3, .5, .7, .9)}) >= 4,
       'las parejas bailan solas, con el escenario fuera de cuadro', None)
    ok(not fallos, 'dibujar la banda no produce errores', fallos)
    ctx.close()

    # --- el reloj dentro del juego: audio vivo, pausa sin duplicar musica, bucle y reapertura
    ba = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    ca = ba.new_context(viewport=dict(width=844, height=390), has_touch=True, is_mobile=True)
    pa = ca.new_page(); pa.set_default_timeout(12000)
    pa.add_init_script(ayuda.SIN_AVISO)
    fa = []; pa.on('pageerror', lambda e: fa.append(str(e)))
    pa.route('**/demo.js*', lambda r: r.fulfill(content_type='application/javascript',
        body=SRC.replace('  return {open,prepare', 'window.probe=f=>eval(f); return {open,prepare')))
    pa.add_init_script("""window.__ini=0;const o=AudioBufferSourceNode.prototype.start;
      AudioBufferSourceNode.prototype.start=function(...a){if(this.loop&&this.buffer&&Math.abs(this.buffer.duration-24)<.1)window.__ini++;return o.apply(this,a)};""")
    pa.goto(ayuda.servidor(abiertas=True)); pa.tap('#casaIr'); pa.tap('#skip'); pa.wait_for_selector('#title.ready')
    pa.evaluate("""([h,x])=>{localStorage.setItem('18z.hero',h);for(const [k,v] of Object.entries(x))localStorage.setItem(k,v);}""",
                ['pedrito', fonda('pedrito', hp=100, consumos=['corazon', 'arma'])])
    pa.reload(); pa.wait_for_selector('#title.ready')
    pa.tap('#cta'); pa.tap('#goBtn'); pa.wait_for_function("Arena.state.mode==='fight'")
    pa.wait_for_function("A.song&&A.cue==='fonda'&&A.song.buffer&&A.live()&&A.ctx.currentTime>A.origin+.05")      # en el instante cero los dos relojes valen 0 y no se distinguen
    pa.evaluate("window.__ini=1")
    rl = pa.evaluate("probe('[relojTema(),((A.ctx.currentTime-A.origin)%A.song.buffer.duration+A.song.buffer.duration)%A.song.buffer.duration,steps/60]')")
    pa.wait_for_timeout(700)
    rl2 = pa.evaluate("probe('[relojTema(),((A.ctx.currentTime-A.origin)%A.song.buffer.duration+A.song.buffer.duration)%A.song.buffer.duration,steps/60]')")
    ok(abs(rl[0] - rl[1]) < .1 and abs(rl2[0] - rl2[1]) < .1 and rl2[0] != rl[0] and abs(rl[0] - rl[2]) > .001,
       'con el tema sonando, el reloj visual es el del audio (no el de los pasos)', [rl, rl2])
    ok(pa.evaluate("A.song.loop===true"), 'el tema de la Fonda es un bucle')
    ini0 = pa.evaluate("window.__ini")
    fase0 = pa.evaluate("probe('relojTema()')")
    for _ in range(3):
        pa.evaluate("probe('pause()')"); pa.wait_for_timeout(250)
        pa.evaluate("probe('resume()')"); pa.wait_for_timeout(250)
    ok(pa.evaluate("window.__ini") == ini0, 'pausar y reanudar tres veces no arranca otra copia de la musica', [ini0, pa.evaluate("window.__ini")])
    fase1 = pa.evaluate("probe('relojTema()')")
    ok(0.5 < ((fase1 - fase0) + 24.03) % 24.03 < 2.2, 'la fase se conserva a traves de la pausa: la musica no se reinicia', [fase0, fase1])
    pa.evaluate("probe('exit()')"); pa.wait_for_selector('#title.ready')
    pa.tap('#cta'); pa.tap('#goBtn'); pa.wait_for_function("Arena.state.mode==='fight'")
    pa.wait_for_function("A.cue==='fonda'&&A.song&&A.song.buffer&&window.__ini>"+str(ini0))
    pa.wait_for_timeout(600)
    ok(pa.evaluate("window.__ini") == ini0 + 1, 'reabrir la Fonda arranca UNA sola copia del tema', [ini0, pa.evaluate("window.__ini")])
    ok(not fa, 'sin errores con el audio vivo', fa)
    ca.close(); ba.close()

    # --- sin audio, el pulso sale de pasos fijos y avanza con la simulacion
    ctx, pr, fallos = a_la_fonda(fonda('pedrito', hp=100, consumos=['corazon', 'arma']))
    r0 = pr.evaluate("probe('(()=>{const s=A.song;A.song=null;const r=[steps,relojTema()];A.song=s;return r})()')")
    ok(abs(r0[1] - r0[0] / 60) < 1e-9, 'sin tema sonando el reloj es steps/60 (pasos fijos)', r0)
    ctx.close()

    # ---------- 8 · E02: mesas rompibles ----------
    ctx, p, fallos = abrir()
    ok(p.evaluate("Fonda.mesasIds.length")==8 and p.evaluate("Fonda.sectors.slice(0,4).every(s=>s.reservas.length===2)"),
       'dos mesas por sector, ocho en total, con identificador propio')
    ok(p.evaluate("Fonda.MESA_VIDA")==36, 'una mesa aguanta 36 de daño acumulado')
    pura = p.evaluate("""(()=>{
      const r=Fonda.create('pedrito',false),q=Fonda.sectors[0].reservas[0],c=q.x+q.w/2;
      const g=(struck,dano=18)=>Fonda.golpeMesa(r,{x:c-80,y:386,face:1,alcance:121,dano,struck});
      const s1=new Set(),a=g(s1),b=g(s1);            // el MISMO ataque dos veces (dos cuadros): solo cuenta una
      const c2=g(new Set()),d=g(new Set()),lejos=Fonda.golpeMesa(r,{x:c-500,y:386,face:1,alcance:121,dano:18,struck:new Set()});
      const atras=Fonda.golpeMesa(Object.assign(Fonda.create('pedrito',false)),{x:c+200,y:386,face:1,alcance:121,dano:18,struck:new Set()});
      const calle=Fonda.golpeMesa(Fonda.create('pedrito',false),{x:c-80,y:450,face:1,alcance:121,dano:18,struck:new Set()});
      return {a:a.map(x=>[x.antes,x.despues]),b:b.length,c:c2.map(x=>[x.antes,x.despues]),d:d.length,dano:r.mesas[q.id],
              lejos:lejos.length,atras:atras.length,calle:calle.length,otra:Object.keys(r.mesas)};})()""")
    ok(pura['a']==[[0,1]] and pura['b']==0 and pura['c']==[[1,2]] and pura['d']==0 and pura['dano']==36,
       'dos puños (18+18) pasan la mesa de intacta a dañada y de dañada a rota, una sola vez cada paso; la rota ya no recibe', pura)
    ok(pura['lejos']==0 and pura['atras']==0 and pura['calle']==0 and pura['otra']==['puerta:0'],
       'un golpe lejos, de espaldas o desde otra calle no toca ninguna mesa, y solo cambia la golpeada', pura)
    tope = p.evaluate("""(()=>{const r=Fonda.create('pedrito',false),q=Fonda.sectors[1].reservas[1];
      Fonda.golpeMesa(r,{x:q.x+q.w/2-60,y:386,face:1,alcance:155,dano:34,struck:new Set()});
      Fonda.golpeMesa(r,{x:q.x+q.w/2-60,y:386,face:1,alcance:155,dano:34,struck:new Set()});return r.mesas[q.id];})()""")
    ok(tope==36, 'el daño acumulado se topa en 36 aunque el golpe sea mayor', tope)
    libre = p.evaluate("""(()=>{let a=999,b=999;const r=Fonda.create('pedrito',false);
      for(const q of Fonda.sectors.flatMap(s=>s.reservas||[]))r.mesas[q.id]=36;
      for(const s of Fonda.sectors)for(let x=s.start;x<s.start+s.width;x+=10){
        a=Math.min(a,Fonda.corredorLibre(s,x));b=Math.min(b,Fonda.corredorLibre(s,x,r));}
      return [a,b];})()""")
    ok(libre[0]>=70 and libre[1]==86, 'con todas intactas hay paso libre de 70 o mas; con todas rotas no queda nada que ocupe el piso', libre)
    est = p.evaluate("""(()=>{const out=[];
      for(const d of [0,17,18,35,36])out.push(Fonda.estadoMesa(d));return out;})()""")
    ok(est==[0,0,1,1,2], 'umbrales: intacta hasta 17, dañada de 18 a 35, rota desde 36', est)
    # guardados: solo mesas conocidas con enteros de 1 a 36
    ctx.close()
    ctx, pr, fallos = a_la_fonda(fonda('pedrito', sector='mesas', hp=80, mesas={'puerta:0':36,'narnia:9':5,'puerta:1':999,'mesas:0':'x',
                                                                                  'escenario:1':20,'mesas:1':-3,'pista:0':1.5,'pista:1':True}))
    ms = pr.evaluate("probe('route.mesas')")
    ok(ms=={'puerta:0':36,'escenario:1':20}, 'los guardados con mesas desconocidas o imposibles se limpian sin tirar la partida', ms)
    ok(pr.evaluate("probe('route.safe.hp')")==80, 'y la salud del control sigue intacta')
    ctx.close()
    ctx, p, fallos = abrir()
    mal_m = {'puerta:0':36,'narnia:9':5,'puerta:1':999,'mesas:0':'x','escenario:1':20}
    directo = p.evaluate("""m=>{
      const viaCreate=Fonda.create('pedrito',false,{mesas:m}).safe.mesas;
      localStorage.setItem('18z.fonda.v1.pedrito',JSON.stringify({version:1,id:'pedrito',sector:'mesas',hp:60,lives:2,kills:1,score:1,elapsed:1,best:1,assist:false,mesas:m}));
      return {viaCreate,viaLoad:Fonda.load('pedrito').mesas};}""", mal_m)
    ok(directo['viaCreate']=={'puerta:0':36,'escenario:1':20} and directo['viaLoad']=={'puerta:0':36,'escenario:1':20},
       'tanto la semilla del traspaso como la lectura del guardado limpian las mesas por separado', directo)
    ctx.close()
    # partidas anteriores, sin el campo mesas, siguen validas
    ctx, pr, fallos = a_la_fonda(fonda('pedrito', sector='mesas'))
    ok(pr.evaluate("probe('route.mesas')")=={} and not fallos, 'una partida anterior (sin mesas) sigue valida y las trae intactas', fallos)
    ctx.close()

    # en el juego, con los puños de verdad
    ctx, pr, fallos = a_la_fonda(fonda('pedrito', sector='puerta', hp=100))
    pr.evaluate("probe(`(()=>{cancelAnimationFrame(frame);foes=[];reserve=[];p.inv=9999;route.locked=false;route.cam=0;p.x=230;p.y=386;p.face=1;})()`)")
    def puno():
        return pr.evaluate("""probe(`(()=>{press('hit');for(let i=0;i<4;i++)tick();release('hit');for(let i=0;i<26;i++)tick();
          return [route.mesas['puerta:0']||0,Fonda.estadoMesa(route.mesas['puerta:0']),kills,Math.round(score),foes.length,route.locked];})()`)""")
    k0 = pr.evaluate("probe('[kills,Math.round(score)]')")
    u1 = puno(); u2 = puno()
    ok(u1[1]==1 and u1[0]==18 and u2[1]==2 and u2[0]==36,
       'dos puños de verdad rompen la mesa: 18 la deja dañada, 36 rota', [u1, u2])
    ok(u2[2]==k0[0] and u2[3]==k0[1] and u2[4]==0, 'romper una mesa no suma bajas ni puntaje ni crea rivales', [k0, u2])
    u3 = puno()
    ok(u3[0]==36, 'un tercer puño sobre la rota no cambia nada', u3)
    # un impacto no se repite por cuadro: un solo ataque, muchos cuadros, un solo golpe
    cuadros = pr.evaluate("""probe(`(()=>{route.mesas={};press('hit');let n=0;for(let i=0;i<40;i++){tick();}release('hit');
      for(let i=0;i<30;i++)tick();return route.mesas['puerta:0']||0;})()`)""")
    ok(cuadros<=18, 'un solo ataque deja a lo sumo 18 de daño por muchos cuadros que dure su ventana activa', cuadros)
    # no sostiene el bloqueo de la oleada
    lock = pr.evaluate("""probe(`(()=>{route.mesas={};route.locked=true;foes=[];reserve=[];wave=Fonda.sectors[route.safe.index].waves.length;
      const antes=route.locked;for(let i=0;i<40;i++)tick();return [antes,route.locked];})()`)""")
    ok(lock==[True, False], 'con las mesas intactas el bloqueo se suelta apenas no quedan rivales (la mesa no lo sostiene)', lock)
    # sin barreras invisibles: con todas rotas se cruza el sector de lado a lado
    cruce = pr.evaluate("""probe(`(()=>{for(const id of Fonda.mesasIds)route.mesas[id]=36;
      route.locked=false;foes=[];reserve=[];route.cam=0;p.x=230;p.y=386;const w0=route.cam+p.x;
      press('right');for(let i=0;i<260&&!route.locked;i++)tick();release('right');
      return [w0,route.cam+p.x];})()`)""")
    ok(cruce[1]-cruce[0]>300, 'con todas rotas no hay barreras invisibles: se cruza el sector por donde estaban', cruce)
    ok(not fallos, 'romper mesas no produce errores', fallos)
    ctx.close()

    # persistencia: el control se lleva el estado y al continuar siguen rotas
    ctx, pr, fallos = a_la_fonda(fonda('pedrito', sector='puerta', hp=100))
    pr.evaluate("""probe(`(()=>{cancelAnimationFrame(frame);route.mesas['puerta:0']=36;route.mesas['puerta:1']=20;checkpoint();})()`)""")
    gd = pr.evaluate("JSON.parse(localStorage.getItem('18z.fonda.v1.pedrito')).mesas")
    ok(gd=={'puerta:0':36,'puerta:1':20}, 'al cerrar el control se guarda el estado de las mesas', gd)
    pr.reload(); pr.wait_for_selector('#title.ready')
    pr.tap('#cta'); pr.tap('#goBtn'); pr.wait_for_function("Arena.state.mode==='fight'")
    ok(pr.evaluate("probe('route.mesas')")=={'puerta:0':36,'puerta:1':20}, 'y al continuar las mesas siguen como se dejaron', None)
    ctx.close()

    # dibujo: tres estados distintos, y la rota no deja el tablero en pie
    ctx, p, fallos = abrir()
    hs = p.evaluate("""(()=>{const q=Fonda.sectors[0].reservas[0],out=[];
      for(const d of [0,20,36]){const r=Object.assign(Fonda.create('pedrito',false),{cam:q.x-300,tema:0});r.mesas[q.id]=d;
        const l=document.createElement('canvas').getContext('2d',{willReadFrequently:true});l.canvas.width=960;l.canvas.height=540;
        Fonda.back(l,r,ART);const px=l.getImageData(290,335,150,55).data;let h=0;for(let i=0;i<px.length;i++)h=(h*31+px[i])>>>0;
        let tab=0;for(let i=0;i<px.length;i+=4)if(px[i]>120&&px[i+1]<.55*px[i]&&px[i+2]<.55*px[i]&&i/4/150<30)tab++;      // los cuadros rojos del mantel, a la altura del tablero
        out.push([h,tab]);}
      return out;})()""")
    ok(len({h[0] for h in hs})==3, 'intacta, dañada y rota se dibujan distinto', hs)
    ok(hs[2][1] < hs[0][1] * .7, 'la mesa rota deja de ser un tablero entero (cosmetico: ya no sostiene nada)', hs)
    ctx.close()

    # ---------- 9 · E03: la salida especial del Toño ----------
    ctx, p, fallos = abrir()
    d = p.evaluate("""['eltono','ELTONO','eltono ','',null,undefined,'pedrito','lamon','eltono2'].map(i=>Fonda.duelo(i))""")
    ok(d == ['alterno'] + ['emperador'] * 8,
       'solo el ID exacto «eltono» abre el final alternativo; ningun otro valor lo suplanta', d)
    ok(p.evaluate("Fonda.alterno.paginas.length")==3 and p.evaluate("Fonda.alterno.titulo")=='FINAL ALTERNATIVO',
       'la vineta son tres lineas inventadas y el desenlace se titula «Final alternativo»')
    ctx.close()

    # el aviso, ANTES de confirmar; ausente con otros luchadores
    def aviso(hero):
        ctx, pr, f_ = abrir(hero, {})
        pr.tap('#cta')
        pr.wait_for_timeout(500)
        pr.evaluate("""h=>document.querySelectorAll('#slots .slot')[GRILLA.findIndex(x=>x.id===h)].click()""", hero)
        t = pr.evaluate("document.getElementById('p1Final')?.textContent||null")
        vis = pr.evaluate("document.getElementById('pg-sel').classList.contains('on')")
        ctx.close(); return t, vis
    t1, v1 = aviso('eltono')
    ok(v1 and t1 == 'FINAL ALTERNATIVO', 'al elegir a El Toño se avisa «Final alternativo» antes de confirmar', t1)
    ok(aviso('lamon')[0] is None and aviso('pedrito')[0] is None, 'con otros luchadores no hay aviso')

    TON = fonda('eltono', hp=100, consumos=['corazon', 'arma'])

    def a_la_grieta(extra, hero='eltono'):
        ctx, pr, f_ = a_la_fonda(extra, hero)
        espiar(pr)
        sc = pr.evaluate("probe('Math.round(score)')")
        pr.evaluate("""probe(`(()=>{cancelAnimationFrame(frame);foes=[];p.inv=9999;route.cam=6040;p.x=700;
          let n=0;while(n++<600&&mode==='fight'){tick();const j=foes.find(e=>e.jefe);if(j&&!esLucia()){j.hp=301;golpeJefe(j,99,1,'hit');freeze=0;tick();cierraRelevo();cancelAnimationFrame(frame);foes[0].hp=1;golpeJefe(foes[0],9,1,'hit');freeze=0;p.inv=9999;p.x=700;}}})()`)""")
        if hero!='eltono': pr.wait_for_function("Arena.state.mode==='lectura'"); pr.evaluate("Historia.saltar()")
        pr.wait_for_function("Arena.state.mode==='result'")
        return ctx, pr, f_, sc

    def vista(pr):
        return pr.evaluate("""()=>({h:document.getElementById('result').textContent,t:document.getElementById('stats').textContent,
          retry:document.getElementById('retry').textContent,omitir:!document.getElementById('omitir').hidden,
          vineta:!document.getElementById('vineta').hasAttribute('hidden'),share:!document.getElementById('share').hidden,
          w:window.__c.filter(x=>x==='win').length})""")

    # camino 1: verla entera
    ctx, pr, f1, sc = a_la_grieta(TON)
    v = vista(pr)
    ok(v['h']=='FINAL ALTERNATIVO' and v['t'].startswith('«Hijo mío') and v['omitir'] and v['vineta'] and not v['share'],
       'al llegar a la grieta con El Toño no hay jefe: sale la vineta con su primera linea y se puede omitir', v)
    paginas = [v['t']]
    for _ in range(2):
        pr.tap('#retry'); paginas.append(vista(pr)['t'])
    ok(paginas == ['«Hijo mío, has regresado».', '«Sí, maestro».', '«Has perdido. El Toño se ha unido al lado oscuro».'],
       'la secuencia entera son las tres frases de la guia, en orden', paginas)
    pr.tap('#retry')
    fin1 = vista(pr); stats1 = pr.evaluate("document.getElementById('stats').textContent")
    ok(fin1['h']=='FINAL ALTERNATIVO' and 'SE HA UNIDO AL LADO OSCURO' in fin1['t'] and 'SIN VICTORIA NI BONO' in fin1['t']
       and not fin1['omitir'] and not fin1['vineta'] and fin1['share'] and fin1['retry']=='JUGAR DE NUEVO',
       'termina en UN desenlace alternativo: derrota narrativa, sin victoria ni bono, con postal de intento', fin1)
    sc_fin = pr.evaluate("probe('Math.round(score)')")
    ok(sc_fin==sc and fin1['w']==0, 'ni bono ni victoria: el puntaje no sube y no suena el cierre de victoria', [sc, sc_fin, fin1['w']])
    jefes = pr.evaluate("probe('[foes.length,reserve.length,foes.filter(e=>e.boss||e.jefe).length,!!route.jefe,!!route.boss]')")
    ok(jefes==[0,0,0,False,False], 'cero jefes: no se creo ninguno', jefes)
    gd = pr.evaluate("[localStorage.getItem('18z.fonda.v1.eltono'),Finales.leer('eltono')]")
    ok(gd[0] is None and gd[1]['alterno']['n']==1 and 'victoria' not in gd[1],
       'el desenlace queda registrado una vez, aparte de las victorias, y la partida terminada se suelta', gd)
    pr.tap('#share'); pr.wait_for_selector('#postal[open]')
    res = pr.evaluate("document.getElementById('resumenLogro').textContent")
    ok(res.startswith('Nuevo intento'), 'la postal es de intento, no de victoria', res)
    pr.evaluate("document.getElementById('cerrarPostal').click()")
    ok(not f1, 'sin errores viendo la secuencia entera', f1)
    ctx.close()

    # camino 2: omitirla
    ctx, pr, f2, sc = a_la_grieta(TON)
    pr.tap('#omitir')
    fin2 = vista(pr)
    ok(fin2['h']==fin1['h'] and fin2['t'].split('\n')[0]==fin1['t'].split('\n')[0] and fin2['share'] and not fin2['omitir'] and not fin2['vineta']
       and fin2['w']==0 and pr.evaluate("probe('Math.round(score)')")==sc,
       'omitir lleva al MISMO desenlace, sin bono ni victoria', [fin1, fin2])
    ok(pr.evaluate("Finales.leer('eltono').alterno.n")==1 and pr.evaluate("Fonda.load('eltono')") is None
       and pr.evaluate("probe('[foes.length,reserve.length]')")==[0,0],
       'y tambien queda UN registro y cero jefes')
    ok(not f2, 'sin errores al omitir', f2)
    ctx.close()

    # el resto del reparto sigue su ruta normal (los dos duelos y la victoria)
    ctx, pr, f3, sc = a_la_grieta(fonda('lamon', hp=100, consumos=['corazon', 'arma']), 'lamon')
    v = vista(pr)
    ok(v['h']=='¡SANTIAGO RESISTE!' and not v['omitir'] and not v['vineta'] and v['share'] and v['w']==1,
       'La Mon en la misma grieta sigue la ruta normal: sin secuencia alternativa', v)
    ok(pr.evaluate("[Finales.leer('lamon').alterno||null,Finales.leer('lamon').victoria.n]")==[None,1], 'y su historial no lleva desenlace alternativo')
    ctx.close()

    # cambiar de luchador conserva el control anterior y no transfiere nada
    ctx, pr, f4, sc = a_la_grieta({**TON, **fonda('lamon', sector='mesas', hp=70)})
    pr.tap('#omitir'); pr.tap('#change'); pr.wait_for_selector('#pg-sel.on')
    pr.evaluate("document.querySelectorAll('#slots .slot')[GRILLA.findIndex(h=>h.id==='lamon')].click()")
    txt = pr.locator('#goBtn').inner_text()
    ok(txt.startswith('CONTINUAR'), 'tras el final alternativo se puede elegir a La Mon, que continua SU control', txt)
    ok(pr.evaluate("document.getElementById('p1Final')")is None, 'y el aviso desaparece con El Toño')
    pr.tap('#goBtn'); pr.wait_for_function("Arena.state.mode==='fight'")
    rl = pr.evaluate("probe('[route.via,route.safe.id,route.safe.index,route.safe.hp,route.safe.desenlace||null,route.alterno||false]')")
    ok(rl==['fonda','lamon',2,70,None,False], 'La Mon reanuda en SUS mesas, con su salud y sin rastro del final del Toño', rl)
    ton = pr.evaluate("[Finales.leer('eltono').alterno.n,Finales.leer('lamon').alterno||null]")
    ok(ton==[1,None], 'el final del Toño queda en SU historial', ton)
    ok(not f4, 'sin errores al cambiar de luchador', f4)
    ctx.close()

    # no se transfiere suplantando el ID: un guardado de otro luchador bajo mi clave se rechaza
    ctx, p, fallos = abrir()
    sup = p.evaluate("""()=>{
      localStorage.setItem('18z.fonda.v1.lamon',JSON.stringify({version:1,id:'eltono',sector:'grieta',hp:100,lives:3,kills:1,score:1,elapsed:1,best:1,assist:false,desenlace:'alterno'}));
      return [Fonda.load('lamon'),Fonda.create('lamon',true).safe.id,Fonda.create('lamon',true).safe.desenlace||null];}""")
    ok(sup==[None,'lamon',None], 'un guardado con el ID del Toño bajo la clave de otro luchador no se hereda', sup)
    des = p.evaluate("""()=>{localStorage.setItem('18z.fonda.v1.pedrito',JSON.stringify({version:1,id:'pedrito',sector:'grieta',hp:60,lives:2,kills:1,score:1,elapsed:1,best:1,assist:false,desenlace:'basura'}));
      return Fonda.load('pedrito').desenlace===undefined;}""")
    ok(des, 'un valor de desenlace desconocido se descarta sin tirar la partida')
    sem = p.evaluate("[Fonda.create('lamon',false,{desenlace:'basura',hp:55}).safe,Fonda.create('lamon',false,{desenlace:'alterno'}).safe.desenlace]")
    ok(sem[0].get('desenlace') is None and sem[0]['hp']==55 and sem[1] is None, 'tambien la semilla del traspaso valida el desenlace: el alternativo es solo del Toño', sem)
    ctx.close()
    b.close()
ayuda.resumen("test-fonda")
