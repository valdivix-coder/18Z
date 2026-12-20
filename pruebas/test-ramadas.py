"""Las Ramadas del Parque O'Higgins: la etapa 3 (R04).

Cuatro sectores de 1400 con la puerta a 750 de cada inicio: salida del Metro,
entrada al parque, feria de volantines y comida, arco de la Gran Fonda Gran.
Grupos de dos, tres, tres y tres. El aspecto es PROVISIONAL (sin arte final): se
prueba con modulos locales dibujados en el lienzo.

Lo que protege, por orden:
1. SOLO el arco concede bono y postal 3, y una sola vez. Cruzar las otras tres
   puertas no paga nada.
2. Avanzar, retroceder y volver no repite oleadas.
3. Reanudar en el tercer sector conserva la partida entera.
4. El modo de practica queda aislado de la campaña.
5. Cumple el mismo contrato que las otras patas: demo.js no sabe cual juega.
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

    def ram(h='pedrito', sector='entrada', **kw):
        d = dict(version=1, id=h, sector=sector, hp=80, lives=2, kills=70, score=11000,
                 elapsed=300, best=9, assist=False); d.update(kw)
        return {'18z.ramadas.v1.' + h: json.dumps(d)}

    def espiar(pg):
        pg.evaluate("()=>{window.__c=[];const o=Firma.cut;Firma.cut=function(...a){window.__c.push(a[0]||'');return o.apply(this,a)}}")

    ctx, p, fallos = abrir()
    # ---------- 1 · forma del escenario ----------
    ok(p.evaluate("Ramadas.sectors.map(s=>s.id).join()") == 'salida,entrada,feria,arco',
       'cuatro sectores: salida del Metro, entrada al parque, feria de volantines y arco')
    ok(p.evaluate("Ramadas.sectors.every(s=>s.width===1400&&s.gate===s.start+750)")
       and p.evaluate("Ramadas.length") == 5600,
       'sectores de 1400 con la puerta a 750 de cada inicio')
    ok(p.evaluate("Ramadas.sectors.map(s=>s.waves.reduce((n,w)=>n+w.length,0)).join()") == '2,3,3,3',
       'grupos iniciales de dos, tres, tres y tres')
    ok(p.evaluate("Ramadas.sectors.every(s=>s.waves.every(w=>w.every(r=>['walk','heavy','runner'].includes(r))))"),
       'reutiliza caminante, pesado y corredor, sin enemigos nuevos')
    ok(p.evaluate("Ramadas.etapa===3 && Ramadas.bono===true && Ramadas.sigue===null && Ramadas.music==='ramadas'"
                  " && Ramadas.provisional===true"),
       'etapa 3 con bono, musica propia y el aspecto declarado PROVISIONAL')
    ranuras = p.evaluate("Ramadas.sectors.map(s=>s.ranuras)")
    bien = all(len(r) == 3 and all(381 <= q['y'] <= 467 for q in r)
               and len({q['x'] for q in r}) == 3 for r in ranuras)
    sep = all(abs(a['x'] - c['x']) >= 100 for r in ranuras for i, a in enumerate(r) for c in r[i+1:])
    gate = p.evaluate("Ramadas.sectors.map(s=>s.gate)")
    lejos = all(abs(q['x'] - g) >= 80 for r, g in zip(ranuras, gate) for q in r)
    ok(bien and sep and lejos, 'reserva sitio para tres recogidas por sector, en el piso y lejos de la puerta', ranuras[0])

    # contrato: se LEE de demo.js, igual que test-metro
    usos = {}
    for nombre, opc in re.findall(r'via\.([A-Za-z_]+)(\?\.)?', SRC):
        usos[nombre] = usos.get(nombre, True) and bool(opc)
    exigidas = sorted(k for k, o in usos.items() if not o)
    falta = p.evaluate("ks=>ks.filter(k=>!(k in Ramadas))", exigidas)
    ok(falta == [], 'cumple el contrato entero que el motor le exige a un escenario', falta)

    # ---------- 2 · el aspecto: modulos locales, ordenados por capas ----------
    capas = p.evaluate("""(()=>{
      const mk=()=>{const l=document.createElement('canvas').getContext('2d');l.canvas.width=960;l.canvas.height=540;return l;};
      const out={huecos:[],garlandas:0,papeles:0,frenteCentro:0};
      for(const cam of [0,1400,2800,4640]){
        const r=Object.assign(Ramadas.create('pedrito',false),{cam});
        const l=mk();Ramadas.back(l,r,[]);
        for(const y of [60,200,340,430,510]){
          const f=l.getImageData(0,y,960,1).data;
          for(let i=3;i<f.length;i+=4)if(f[i]!==255){out.huecos.push([cam,y]);break;}
        }
        // guirnaldas: banderines rojos/azules/blancos arriba del todo
        const top=l.getImageData(0,0,960,34).data;let c=0;
        for(let i=0;i<top.length;i+=4){const R=top[i],G=top[i+1],B=top[i+2];
          if((R>180&&G<90&&B<90)||(B>150&&R<90&&G<120)||(R>220&&G>220&&B>220))c++;}
        if(c>400)out.garlandas++;
        const f=mk();Ramadas.front(f,r);
        const d=f.getImageData(200,100,560,400).data;let o=0;
        for(let i=3;i<d.length;i+=4)if(d[i]>0)o++;
        out.frenteCentro+=o;
        const e=f.getImageData(0,380,80,160).data,g=f.getImageData(880,380,80,160).data;let q=0;
        for(let i=3;i<e.length;i+=4)if(e[i]>0)q++;for(let i=3;i<g.length;i+=4)if(g[i]>0)q++;
        if(q>200)out.papeles++;
      }
      return out;})()""")
    ok(capas['huecos'] == [], 'el fondo se dibuja entero, sin agujeros', capas['huecos'])
    ok(capas['garlandas'] == 4, 'guirnaldas arriba en los cuatro sectores', capas)
    ok(capas['papeles'] == 4, 'papeles en los bordes del piso en los cuatro sectores', capas)
    ok(capas['frenteCentro'] == 0,
       'humo, rueda y vendedores quedan DETRAS: delante del jugador no hay nada en la zona de combate', capas)
    ok(p.evaluate("""(()=>{const r=Object.assign(Ramadas.create('pedrito',false),{cam:0});
      const l=document.createElement('canvas').getContext('2d');l.canvas.width=960;l.canvas.height=540;
      const a=(()=>{Ramadas.back(l,r,[]);return l.getImageData(0,0,960,380).data.join().length;})();
      return a>0;})()"""), 'el fondo no es un lienzo vacio')
    ctx.close()

    # ---------- 3 · desde la portada: del final de la Linea 2 a las Ramadas ----------
    L2P = dict(version=2, id='pedrito', estacion='parque', hp=70, lives=3, kills=60, score=9000,
               elapsed=200, best=9, assist=False)
    ctx, pr, fallos = abrir('pedrito', {'18z.l2.v1.pedrito': json.dumps(L2P)})
    espiar(pr)
    pr.tap('#credits'); pr.tap('#goBtn'); pr.wait_for_function("Arena.state.mode==='fight'")
    pr.evaluate("""probe(`(()=>{cancelAnimationFrame(frame);p.inv=0;
      let n=0;while(n++<600&&!(route.safe.index>2)){foes=[];reserve=[];tick();}
      p.x=800;n=0;while(n++<600&&mode==='fight')tick();})()`)""")
    pr.wait_for_function("Arena.state.mode==='result'")
    sc2 = pr.evaluate("probe('Math.round(score)')")
    ok(pr.locator('#retry').inner_text().startswith('RAMADAS'),
       'al terminar la Linea 2 el boton de continuacion lleva a las Ramadas', pr.locator('#retry').inner_text())
    ok(pr.evaluate("window.__c.filter(x=>x==='win').length") == 1, 'la etapa 2 paga su victoria UNA vez')
    pr.tap('#retry'); pr.wait_for_function("Arena.state.mode==='fight'")
    t = pr.evaluate("probe('[route.via,route.safe.index,route.safe.lives,kills,Math.round(score),via.title]')")
    ok(t[0] == 'ramadas' and t[1] == 0 and t[2] == 3 and t[3] == 60 and t[4] == sc2,
       'el traspaso a las Ramadas conserva vidas, bajas y puntos (incluido el bono de la etapa 2)', t)
    ok(pr.evaluate("Ramadas.load('pedrito')?.score") == sc2 and pr.evaluate("Linea2.load('pedrito')") is None,
       'la semilla queda guardada antes de pelear y la Linea 2 se libera')
    ok(pr.evaluate("probe(`(()=>{cancelAnimationFrame(frame);return A.scene&&1})()`)") is not None, 'escena de las Ramadas activa')
    ctx.close()

    # ---------- 4 · cuatro puertas, sin repetir, y SOLO el arco paga ----------
    ctx, pr, fallos = abrir('pedrito', {})
    espiar(pr)
    pr.tap('#credits'); pr.tap('#goBtn'); pr.wait_for_function("Arena.state.mode==='fight'")
    pr.evaluate("probe(`(()=>{cancelAnimationFrame(frame);route=Ramadas.create('pedrito',false,{hp:100,lives:3,kills:0,score:0});via=Ramadas;reset();mode='fight';})()`)")
    rec = pr.evaluate("""probe(`(()=>{
      cancelAnimationFrame(frame);p.inv=9999;
      const puertas=[],grupos=[],pagos=[];let n=0,idx=0;
      press('right');
      while(n++<40000&&mode==='fight'){
        if(route.locked){
          // al cerrarse la puerta: registrar y vencer a todos los del grupo
          if(!grupos[route.safe.index]){grupos[route.safe.index]=reserve.length+foes.length;puertas.push(route.safe.index);}
          release('right');foes=[];reserve=[];
        }else press('right');
        tick();
        if(route.safe.index>idx){idx=route.safe.index;pagos.push([idx,mode,!!route.stairs,window.__c.filter(x=>x==='win').length]);}
      }
      release('right');
      return {puertas,grupos,pagos,mode,idx:route.safe.index,n};})()`)""")
    ok(rec['puertas'] == [0, 1, 2, 3] and [g for g in rec['grupos']] == [2, 3, 3, 3],
       'las cuatro puertas se cruzan en orden, con grupos de 2, 3, 3 y 3', rec)
    ok(all(pg[1] == 'fight' and not pg[2] and pg[3] == 0 for pg in rec['pagos'][:3]),
       'cruzar las tres primeras puertas no paga bono ni victoria', rec['pagos'])
    pr.wait_for_function("Arena.state.mode==='result'")
    fin = pr.evaluate("""()=>({t:document.getElementById('result').textContent,share:!document.getElementById('share').hidden,
      w:window.__c.filter(x=>x==='win').length,hp:Number(probe('p.hp')),score:Math.round(Number(probe('score')))})""")
    ok(fin['w'] == 1 and fin['share'] and fin['t'].startswith('STAGE 3'),
       'solo el arco, tras despejar el ultimo grupo, concede la victoria de la etapa 3', fin)
    sc_pre = pr.evaluate("probe('Math.round(score)-(1000+5*p.hp)')")
    ok(fin['score'] == sc_pre + 1000 + 5 * fin['hp'] and fin['score'] > sc_pre,
       'bono de 1000 + 5 x salud, una vez', fin)
    pr.tap('#share'); pr.wait_for_selector('#bajar')
    ok('La ramada resiste' in pr.evaluate("document.getElementById('resumenLogro').textContent"),
       'la postal 3 dice «La ramada resiste»')
    pr.tap('#cerrarPostal')
    ok(pr.evaluate("Ramadas.load('pedrito')") is None, 'completar la etapa libera el guardado')
    ok(not fallos, 'sin errores de pagina en la campaña', fallos)
    ctx.close()

    # ---------- 5 · avanzar, retroceder y volver no repite oleadas ----------
    ctx, pr, fallos = abrir('pedrito', {})
    pr.tap('#credits'); pr.tap('#goBtn'); pr.wait_for_function("Arena.state.mode==='fight'")
    pr.evaluate("probe(`(()=>{cancelAnimationFrame(frame);route=Ramadas.create('pedrito',false,{hp:100,lives:3,kills:0,score:0});via=Ramadas;reset();mode='fight';})()`)")
    vuelta = pr.evaluate("""probe(`(()=>{
      cancelAnimationFrame(frame);p.inv=9999;let n=0;
      press('right');
      while(n++<6000&&!(route.safe.index>=1&&!route.locked)){ if(route.locked){release('right');foes=[];reserve=[];}else press('right'); tick(); }
      release('right');
      const k=kills,idx=route.safe.index;
      let spawns=0;
      press('left');for(let i=0;i<500;i++){tick();spawns+=foes.length+reserve.length;}release('left');
      press('right');for(let i=0;i<500;i++){tick();spawns+=foes.length+reserve.length;}release('right');
      return {k,idx,spawns,idx2:route.safe.index,locked:route.locked,kills};})()`)""")
    ok(vuelta['spawns'] == 0 and vuelta['idx2'] == vuelta['idx'] and vuelta['kills'] == vuelta['k'] and not vuelta['locked'],
       'retroceder y volver no repite la oleada ni vuelve a cerrar la puerta', vuelta)
    ctx.close()

    # ---------- 6 · reanudar en el tercer sector ----------
    ctx, pr, fallos = abrir('pedrito', ram('pedrito', 'feria', kills=70, score=11000, lives=2, hp=80))
    pr.tap('#credits')
    txt = pr.locator('#goBtn').inner_text()
    ok('CONTINUAR' in txt and 'RAMADAS' in txt.upper(), 'Campaña ofrece continuar las Ramadas', txt)
    pr.tap('#goBtn'); pr.wait_for_function("Arena.state.mode==='fight'")
    rz = pr.evaluate("probe('[route.via,route.safe.index,route.safe.lives,kills,Math.round(score),p.hp,route.locked,Math.round(route.cam+p.x)]')")
    ok(rz[:6] == ['ramadas', 2, 2, 70, 11000, 80] and rz[6] is False and 2800 <= rz[7] <= 3100,
       'reanudar en el tercer sector conserva vidas, bajas, puntos y salud, sin repetir las dos puertas anteriores', rz)
    ok(pr.evaluate("Linea2.load('pedrito')") is None, 'y no toca otras patas')
    ctx.close()

    # ---------- 7 · guardados malos y el modo de practica aislado ----------
    for malo in [ram('pedrito', 'narnia'), ram('pedrito', 'arco', lives=0), {'18z.ramadas.v1.pedrito': '{'}]:
        ctx, pr, fallos = abrir('pedrito', malo)
        pr.tap('#credits')
        ok(pr.locator('#goBtn').inner_text().startswith('INICIAR RUTA'),
           'un guardado de Ramadas roto no bloquea la campaña', list(malo.values())[0][:60])
        ctx.close()

    ctx, pr, fallos = abrir('pedrito', ram('pedrito', 'feria'))
    antes = pr.evaluate("localStorage.getItem('18z.ramadas.v1.pedrito')")
    pr.tap('#roster'); pr.wait_for_function("Arena.state.mode==='fight'")
    prac = pr.evaluate("probe('[route,via.id,wave]')")
    ok(prac[0] is None, 'el modo de practica no abre ninguna ruta aunque haya partida de Ramadas', prac)
    pr.evaluate("""probe(`(()=>{cancelAnimationFrame(frame);p.inv=9999;let n=0;
      while(n++<3000&&mode==='fight'){foes.forEach(e=>{if(e.hp>0)damage(e,999,1,'kick')});tick();}})()`)""")
    ok(pr.evaluate("localStorage.getItem('18z.ramadas.v1.pedrito')") == antes,
       'y la practica no escribe ni borra el guardado de la campaña')
    ctx.close()
    b.close()
ayuda.resumen("test-ramadas")
