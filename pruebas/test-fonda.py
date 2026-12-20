"""La Gran Fonda Gran: entrada a la etapa 4 (R05).

Escenario de interior de aspecto PROVISIONAL. Cuatro grupos de 4, 4, 3 y 3 con
reserva y como maximo tres activos a la vez; un corredor libre de 70 unidades; control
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

    def abrir(hero='pedrito', extra=None):
        ctx = b.new_context(viewport=dict(width=844, height=390), has_touch=True, is_mobile=True)
        pg = ctx.new_page(); pg.set_default_timeout(12000)
        fallos = []; pg.on('pageerror', lambda e: fallos.append(str(e)))
        pg.route('**/demo.js*', lambda r: r.fulfill(content_type='application/javascript',
            body=SRC.replace('  return {open,prepare', 'window.probe=f=>eval(f); return {open,prepare')))
        pg.goto(ayuda.servidor()); pg.tap('#skip'); pg.wait_for_selector('#title.ready')
        pg.evaluate("""([h,x])=>{localStorage.setItem('18z.hero',h);
          for(const [k,v] of Object.entries(x||{}))localStorage.setItem(k,v);}""", [hero, extra])
        pg.reload(); pg.wait_for_selector('#title.ready')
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
        pr.tap('#credits'); pr.tap('#goBtn'); pr.wait_for_function("Arena.state.mode==='fight'")
        return ctx, pr, fallos

    ctx, p, fallos = abrir()
    # ---------- 1 · forma del escenario ----------
    ok(p.evaluate("Fonda.sectors.map(s=>s.id).join()") == 'puerta,pista,mesas,escenario,grieta',
       'cinco sectores: la puerta, la pista, las mesas, el escenario y la grieta')
    ok(p.evaluate("Fonda.sectors.slice(0,4).map(s=>s.waves.reduce((n,w)=>n+w.length,0)).join()") == '4,4,3,3'
       and p.evaluate("Fonda.sectors[4].waves.length") == 0,
       'cuatro grupos de 4, 4, 3 y 3, y la grieta sin pelea')
    ok(p.evaluate("Fonda.sectors.every(s=>s.waves.every(w=>w.every(r=>['walk','heavy','runner'].includes(r))))"),
       'solo caminante, pesado y corredor')
    ok(p.evaluate("Fonda.etapa===4 && Fonda.bono===false && Fonda.sigue===null && Fonda.conserva===true"
                  " && Fonda.music==='fonda' && Fonda.provisional===true && Fonda.interior===true"),
       'etapa 4, interior, aspecto provisional, sin bono hasta que haya jefe y con el control conservado')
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
        pr.tap('#credits'); pr.tap('#goBtn'); pr.wait_for_function("Arena.state.mode==='fight'")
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

    # ---------- 3 · cuatro grupos, con reserva y maximo tres activos ----------
    ctx, pr, fallos = a_la_fonda({})   # Campaña sin guardados: arranca la Alameda; se reemplaza la ruta a mano
    pr.evaluate("probe(`(()=>{cancelAnimationFrame(frame);route=Fonda.create('pedrito',false,{hp:100,lives:3,kills:0,score:0,best:0});via=Fonda;reset();mode='fight';})()`)")
    g = pr.evaluate("""probe(`(()=>{
      cancelAnimationFrame(frame);p.inv=9999;
      const grupos=[],maxActivos=[],muertos=[];let n=0,idx=0,max=0;
      press('right');
      while(n++<60000&&mode==='fight'&&route.safe.index<4){
        if(route.locked){
          if(grupos[route.safe.index]===undefined){grupos[route.safe.index]=reserve.length+foes.length;max=0;}
          release('right');
          // pelea de verdad: el jugador los vence uno a uno (los mas cercanos)
          max=Math.max(max,foes.length);
          // se les vence de a uno cada 20 pasos (con el poder, que ni el corredor esquiva ni el pesado bloquea),
          // asi la reserva tiene tiempo de llenar el tope de tres activos
          if(foes.length&&n%20===0){damage(foes[0],999,1,'power');}
          maxActivos[route.safe.index]=max;
        }else press('right');
        tick();
        if(route.locked)max=Math.max(max,foes.length),maxActivos[route.safe.index]=max;
      }
      release('right');
      return {grupos,maxActivos,idx:route.safe.index,n};})()`)""")
    ok(g['grupos']==[4,4,3,3],'las cuatro puertas traen grupos de 4, 4, 3 y 3', g)
    ok(all(m<=3 for m in g['maxActivos']) and len(g['maxActivos'])==4,
       'y nunca hay mas de tres rivales activos a la vez: el resto espera en reserva', g)
    ok(g['idx']==4, 'despejados los cuatro, se llega a la grieta', g)
    ok(pr.evaluate("Fonda.load('pedrito')?.index")==4,
       'se crea el control previo a la grieta (el guardado queda en «grieta»)')
    ok(pr.evaluate("JSON.parse(localStorage.getItem('18z.fonda.v1.pedrito')).sector")=='grieta','y se guarda por ID de sector, no por posicion')
    ctx.close()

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
      p.x=c.x-route.cam;p.y=c.y;p.jump=0;tick();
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
      p.x=a.x-route.cam;p.y=a.y;p.jump=0;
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
    pr.tap('#credits'); pr.tap('#goBtn'); pr.wait_for_function("Arena.state.mode==='fight'")
    rec = pr.evaluate('''probe(`[p.eq&&p.eq.tipo,via.recogidas(route).filter(i=>i.tipo!=="corazon").length,route.safe.consumos]`)''')
    ok(rec[0]=='parrilla' and rec[1]==0 and 'arma' in rec[2],
       'al recargar conserva el arma elegida y NO vuelve a ofrecer la eleccion (sin recompensas duplicadas)', rec)
    ctx.close()

    # --- la parada explicita: sin victoria, sin bono, sin postal; el control se conserva
    ctx, pr, fallos = a_la_fonda(fonda('pedrito', hp=100, consumos=['corazon','arma']))
    espiar(pr)
    sc = pr.evaluate("probe('Math.round(score)')")
    pr.evaluate("""probe(`(()=>{cancelAnimationFrame(frame);foes=[];p.inv=9999;route.cam=6040;p.x=700;   // junto a la grieta
      let n=0;while(n++<600&&mode==='fight')tick();})()`)""")
    pr.wait_for_function("Arena.state.mode==='result'")
    fin = pr.evaluate("""()=>({t:document.getElementById('result').textContent,share:!document.getElementById('share').hidden,
      w:window.__c.filter(x=>x==='win').length,score:Math.round(Number(probe('score'))),btn:document.getElementById('retry').textContent})""")
    ok('FIN DE LA PRUEBA' in fin['t'].upper() and fin['score']==sc and not fin['share'] and fin['w']==0,
       'hasta que haya jefe se detiene como prueba: sin victoria, sin bono y sin postal final', fin)
    ok(pr.evaluate("Fonda.load('pedrito')?.index")==4,'y el control sigue guardado en la grieta')
    pr.tap('#retry'); pr.wait_for_function("Arena.state.mode==='fight'")
    vuelta = pr.evaluate("probe('[route.via,route.safe.index,route.safe.consumos]')")
    ok(vuelta[0]=='fonda' and vuelta[1]==4 and sorted(vuelta[2])==['arma','corazon'],
       '«otra vez» vuelve al control de la grieta, con los consumos marcados', vuelta)
    ok(not fallos,'sin errores en la parada explicita', fallos)
    ctx.close()

    # ---------- 5 · guardados: viejos, rotos y cambio de heroe ----------
    for nombre, malo in [('sector desconocido', fonda('pedrito', sector='narnia')),
                         ('JSON roto', {'18z.fonda.v1.pedrito': '{'}),
                         ('vidas imposibles', fonda('pedrito', lives=0))]:
        ctx, pr, fallos = abrir('pedrito', malo)
        pr.tap('#credits')
        ok(not pr.locator('#goBtn').inner_text().startswith('CONTINUAR · GRAN'),
           'un guardado de la Fonda roto ('+nombre+') no bloquea la campaña', pr.locator('#goBtn').inner_text())
        ctx.close()
    ctx, pr, fallos = abrir('pedrito', fonda('pedrito', consumos=['corazon', 'basura', 7, 'corazon']))
    pr.tap('#credits'); pr.tap('#goBtn'); pr.wait_for_function("Arena.state.mode==='fight'")
    ok(pr.evaluate("probe('route.safe.consumos')")==['corazon'],
       'los consumos desconocidos o repetidos se limpian sin tirar la partida')
    ctx.close()
    ctx, pr, fallos = abrir('pedrito', {**fonda('pedrito'), **fonda('lamon', sector='mesas', hp=70)})
    pr.tap('#credits')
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
      const r=Fonda.create('pedrito',false,{consumos:['corazon']});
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

    # ---------- 6 · aspecto provisional, por capas ----------
    ctx, p, fallos = abrir()
    capas = p.evaluate("""(()=>{
      const mk=()=>{const l=document.createElement('canvas').getContext('2d');l.canvas.width=960;l.canvas.height=540;return l;};
      const out={huecos:[],frenteCentro:0};
      for(const cam of [0,1400,2800,4200,5600]){
        const r=Object.assign(Fonda.create('pedrito',false),{cam});
        const l=mk();Fonda.back(l,r,[]);
        for(const y of [60,200,340,430,510]){
          const f=l.getImageData(0,y,960,1).data;
          for(let i=3;i<f.length;i+=4)if(f[i]!==255){out.huecos.push([cam,y]);break;}
        }
        const f=mk();Fonda.front(f,r);
        const d=f.getImageData(200,100,560,400).data;let o=0;
        for(let i=3;i<d.length;i+=4)if(d[i]>0)o++;
        out.frenteCentro+=o;
      }
      return out;})()""")
    ok(capas['huecos']==[],'el interior se dibuja entero, sin agujeros', capas['huecos'])
    ok(capas['frenteCentro']==0,'delante de la zona de combate no hay nada', capas)
    ctx.close()
    b.close()
ayuda.resumen("test-fonda")
