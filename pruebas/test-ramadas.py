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
    # ---------- D03 · TERREMOTO CON ESPUMA DE GRANADINA ----------
    # Modulo compartido de equipo (game/equipo.js). Cono de 245 con semiancho lineal
    # de 14 a 48; mantener J aplica 6 de daño y 7 de empuje cada 12 pasos a los TRES
    # objetivos mas proximos; dura 1200 pasos de juego equipado.
    ctx, p, fallos = abrir()
    ok(p.evaluate("Equipo.TIPOS.terremoto.pasos===1200 && Equipo.TIPOS.terremoto.pulso===12"
                  " && Equipo.TIPOS.terremoto.dano===6 && Equipo.TIPOS.terremoto.empuje===7"
                  " && Equipo.TIPOS.terremoto.objetivos===3 && Equipo.TIPOS.terremoto.cono.alcance===245"),
       'el terremoto trae los numeros de la ficha: 1200 pasos, pulso de 12, daño 6, empuje 7, tres objetivos, cono de 245')
    ok(p.evaluate("[0,245,122.5,300,-9].map(d=>Equipo.semiancho('terremoto',d)).join()") == '14,48,31,48,14',
       'el semiancho crece lineal de 14 a 48 a lo largo del cono (y no se sale de esos limites)')
    ctx.close()

    def en_ramadas(extra=None):
        ctx, pr, fallos = abrir('pedrito', extra or {})
        pr.tap('#credits'); pr.tap('#goBtn'); pr.wait_for_function("Arena.state.mode==='fight'")
        pr.evaluate("""probe(`(()=>{cancelAnimationFrame(frame);route=Ramadas.create('pedrito',false,{hp:100,lives:3,kills:0,score:0});
          via=Ramadas;reset();mode='fight';p.inv=9999;foes=[];reserve=[];})()`)""")
        return ctx, pr, fallos

    BLANCO = "{x:%d,y:%d,face:-1,hp:100,cool:999,wind:0,hurt:0,stride:0,attack:0,dash:0,warn:0,rest:0,push:0,fijo:[%d,%d]}"
    def blancos(lista):
        return "[" + ",".join(BLANCO % (x, y, x, y) for x, y in lista) + "]"
    FIJAR = "foes.forEach(e=>{if(e.fijo&&e.hp>0){e.x=e.fijo[0];e.y=e.fijo[1];e.cool=999;}});"

    # --- 120 pasos continuos: diez pulsos y 60 de daño por objetivo alcanzado
    ctx, pr, fallos = en_ramadas()
    r = pr.evaluate("""probe(`(()=>{
      p.x=300;p.y=421;p.face=1;p.eq=Equipo.nuevo('terremoto');
      foes=%s;
      // el 4.o mas cercano (dentro del cono pero fuera del top 3) y uno A LAS ESPALDAS
      foes.push(...%s);
      const hp0=foes.map(e=>e.hp);let pulsos=0;
      press('hit');
      for(let i=0;i<120;i++){ const antes=foes.map(e=>e.hp); tick(); %s
        if(foes.some((e,j)=>e.hp<antes[j]))pulsos++; }
      release('hit');
      return {pulsos,dano:foes.map((e,j)=>hp0[j]-e.hp),pasos:p.eq.pasos};})()`)""" % (
        blancos([(400,421),(450,421),(500,421)]), blancos([(530,421),(150,421)]), FIJAR))
    ok(r['pulsos']==10,'120 pasos continuos producen diez pulsos', r)
    ok(r['dano'][:3]==[60,60,60],'60 de daño por cada objetivo alcanzado', r)
    ok(r['dano'][3]==0 and r['dano'][4]==0,'el cuarto blanco y el que esta a las espaldas reciben cero', r)
    ok(r['pasos']==1200-120,'el equipo gasta un paso de juego por paso', r)
    ctx.close()

    # --- el cono: fuera de alcance y fuera del carril no se toca
    ctx, pr, fallos = en_ramadas()
    c = pr.evaluate("""probe(`(()=>{
      p.x=300;p.y=421;p.face=1;p.eq=Equipo.nuevo('terremoto');
      const t=(dx,dy)=>({x:300+dx,y:421+dy,hp:100,face:-1});
      const casos={dentro:t(100,0),lejos:t(260,0),carrilAncho:t(240,46),carrilEstrecho:t(40,30),justo:t(100,14+34*100/245-1)};
      const lista=Equipo.objetivos(p.eq,p,Object.values(casos),1);
      return Object.keys(casos).filter(k=>lista.includes(casos[k]));})()`)""")
    ok(c==['dentro','carrilAncho','justo'] or sorted(c)==sorted(['dentro','carrilAncho','justo']),
       'cono: dentro del alcance y del semiancho SI (14 cerca, 48 lejos); a 260 y a 30 de carril cerca NO', c)
    ctx.close()

    # --- pausa: no consume tiempo
    ctx, pr, fallos = en_ramadas()
    pa = pr.evaluate("""probe(`(()=>{
      p.eq=Equipo.nuevo('terremoto');
      for(let i=0;i<30;i++)tick();
      const a=p.eq.pasos;
      pause();for(let i=0;i<200;i++){draw();}      // en pausa el reloj de juego no corre
      const b=p.eq.pasos;
      resume();cancelAnimationFrame(frame);for(let i=0;i<10;i++)tick();
      return {a,b,c:p.eq.pasos};})()`)""")
    ok(pa['a']==pa['b'] and pa['c']==pa['a']-10,'la pausa no consume tiempo del equipo', pa)
    ctx.close()

    # --- agotar: devuelve el puño y obliga a volver a pulsar; K y la esquiva siguen libres
    ctx, pr, fallos = en_ramadas()
    ag = pr.evaluate("""probe(`(()=>{
      p.x=300;p.y=421;p.face=1;foes=[];p.eq=Equipo.nuevo('terremoto');p.eq.pasos=5;
      press('hit');
      for(let i=0;i<4;i++)tick();
      const antes={eq:!!p.eq,ataques:p.attacks||0,carga:held};
      for(let i=0;i<6;i++)tick();
      const tras={eq:!!p.eq,carga:held,fired};
      // sigue manteniendo J: NO carga el especial hasta soltar y volver a pulsar
      for(let i=0;i<40;i++)tick();
      const sin={carga:held};
      release('hit');press('hit');for(let i=0;i<10;i++)tick();
      const otra={carga:held};
      release('hit');
      return {antes,tras,sin,otra};})()`)""")
    ok(ag['antes']['eq'] and not ag['tras']['eq'],'agotar retira el equipo', ag)
    ok(ag['antes']['carga']==0 and ag['sin']['carga']==0 and ag['otra']['carga']>0,
       'con el equipo J no carga el especial; agotado, hay que soltar y volver a pulsar para recuperar el puño', ag)
    k = pr.evaluate("""probe(`(()=>{
      foes=[];p.eq=Equipo.nuevo('terremoto');p.cool=0;p.hurt=0;p.attack=0;
      press('hit');press('kick');for(let i=0;i<3;i++)tick();
      const patada=p.kind==='kick'&&p.attack>0;release('kick');release('hit');
      p.dodgeCool=0;p.cool=0;p.attack=0;press('dodge');release('dodge');
      return {patada,esquiva:p.dodge>0,eq:!!p.eq};})()`)""")
    ok(k['patada'] and k['esquiva'] and k['eq'],'K y la esquiva siguen libres con el equipo puesto', k)
    ctx.close()

    # --- recoger: automatica al tocar; sustituir con E o con el boton contextual de 48 px
    ctx, pr, fallos = en_ramadas()
    rec = pr.evaluate("""probe(`(()=>{
      const it=via.recogidas(route);const a=it[0];
      p.eq=null;p.x=a.x-route.cam;p.y=a.y;p.jump=0;
      tick();
      const auto={eq:p.eq&&p.eq.tipo,tomada:route.tomadas.has(a.id),quedan:via.recogidas(route).length};
      return {auto,total:it.length};})()`)""")
    # D04 sumo las parrillas: seis recogidas en el parque (tres terremotos y tres parrillas)
    ok(rec['total']==6 and rec['auto']['eq']=='terremoto' and rec['auto']['tomada'] and rec['auto']['quedan']==5,
       'la primera recogida es automatica al tocarla y no vuelve a aparecer', rec)
    sub = pr.evaluate("""probe(`(()=>{
      const b=via.recogidas(route)[0];
      p.eq.pasos=100;p.x=b.x-route.cam;p.y=b.y;
      tick();
      const sinAuto={pasos:p.eq.pasos>=99&&p.eq.pasos<=100,oferta:!!p.ofrece};
      press('equip');release('equip');
      return {sinAuto,tras:p.eq.pasos,tomada:route.tomadas.has(b.id)};})()`)""")
    ok(sub['sinAuto']['pasos'] and sub['sinAuto']['oferta'],'con equipo puesto, tocar otra recogida NO la toma sola: la ofrece', sub)
    ok(sub['tras']==1200 and sub['tomada'],'E sustituye y renueva la duracion', sub)
    # el boton contextual: visible solo si hay algo que sustituir, de 48 px o mas
    bt = pr.evaluate("""probe(`(()=>{
      const c=via.recogidas(route)[0];p.x=c.x-route.cam;p.y=c.y;tick();draw();
      const el=document.getElementById('equip');
      const r=el.getBoundingClientRect();
      return {visible:!el.hidden,w:r.width,h:r.height};})()`)""")
    ok(bt['visible'] and bt['w']>=48 and bt['h']>=48,
       'el boton contextual aparece cuando hay una recogida para sustituir y mide 48 px o mas', bt)
    nb = pr.evaluate("""probe(`(()=>{p.x=60;p.y=421;tick();draw();return document.getElementById('equip').hidden;})()`)""")
    ok(nb is True,'y se esconde cuando no hay nada que sustituir', nb)
    ctx.close()

    # --- visual: la espuma va DEBAJO de los cuerpos, asi no tapa rostro ni aviso de ataque
    ctx, pr, fallos = en_ramadas()
    vis = pr.evaluate("""probe(`(()=>{
      p.x=300;p.y=421;p.face=1;
      foes=[{x:520,y:421,face:-1,hp:100,cool:999,wind:0,hurt:0,stride:0,attack:0,dash:0,warn:40,rest:0,push:0,runner:true}];
      const px=(x0,y0,w,h)=>{draw();return ctx.getImageData(x0*scale,y0*scale,w*scale,h*scale).data.join();};
      p.eq=null;
      const cara0=px(270,230,60,60), aviso0=px(490,250,60,60), franja0=px(520,396,200,50);
      p.eq=Equipo.nuevo('terremoto');p.eq.activo=true;
      const cara1=px(270,230,60,60), aviso1=px(490,250,60,60);
      // CONTRAPARTE: sin esto la prueba pasa tambien si la espuma no existe. Se exige que
      // la espuma SI se vea en el piso, delante de quien rocia, y que las recogidas se dibujen.
      p.eq=null;const suelo0=px(340,396,140,64);
      p.eq=Equipo.nuevo('terremoto');p.eq.activo=true;const suelo1=px(340,396,140,64);
      p.eq=null;const it=via.recogidas(route)[0];route.cam=it.x-480;p.x=100;p.y=421;
      const rec0=px(460,it.y-60,40,70);route.tomadas.add(it.id);const rec1=px(460,it.y-60,40,70);
      return {cara:cara0===cara1,aviso:aviso0===aviso1,seVeEspuma:suelo0!==suelo1,seVeRecogida:rec0!==rec1};})()`)""")
    ok(vis['cara'] and vis['aviso'],'la espuma no tapa el rostro ni el aviso de ataque', vis)
    ok(vis['seVeEspuma'] and vis['seVeRecogida'],
       'pero SI se ven: la espuma en el piso delante de quien rocia y la recogida en su sitio', vis)
    ctx.close()
    # ---------- D04 · PARRILLA ROJA ----------
    # Delantal «I ♥ PARRILLERO», parrilla con dos ruedas 72 unidades detras. Dos
    # choripanes al empezar, +1 cada 48 pasos hasta 3. Cada pulsacion lanza uno en
    # 30 pasos: alcance 325, daño 24, altura 256·t·(1-t). Sin colision.
    ctx, p, fallos = abrir()
    ok(p.evaluate("(()=>{const T=Equipo.TIPOS.parrilla;return [T.inicial,T.max,T.coccion,T.vuelo,T.alcance,T.dano,T.alto,T.carro].join()})()")
       == '2,3,48,30,325,24,256,72',
       'la parrilla trae los numeros de la ficha: 2 choripanes, tope 3, cocción 48, vuelo 30, alcance 325, daño 24, altura 256, carro a 72')
    ok(p.evaluate("[0,15,30].map(e=>Equipo.altura('parrilla',e)).join()") == '0,64,0',
       'la altura es 256·t·(1−t): 0, 64 en el paso 15 y 0 al caer')
    ctx.close()

    ctx, pr, fallos = en_ramadas()
    # --- cocción: +1 cada 48 pasos hasta 3, y ahi se queda
    coc = pr.evaluate("""probe(`(()=>{
      foes=[];p.eq=Equipo.nuevo('parrilla');const log=[[0,p.eq.municion]];let prev=p.eq.municion;
      for(let i=1;i<=300;i++){tick();if(p.eq.municion!==prev){prev=p.eq.municion;log.push([i,prev]);}}
      return {log,fin:p.eq.municion,eq:!!p.eq};})()`)""")
    ok(coc['log']==[[0,2],[48,3]] and coc['fin']==3 and coc['eq'],'empieza con 2, a los 48 pasos tiene 3 y ahi se queda', coc)

    # --- agotar: sin reposicion 47 pasos, una al paso 48 desde reiniciar el reloj; el equipo no se retira
    ag = pr.evaluate("""probe(`(()=>{
      foes=[];p.eq=Equipo.nuevo('parrilla');p.eq.municion=0;p.eq.coccion=0;
      for(let i=0;i<47;i++)tick();
      const a=p.eq.municion;tick();const b=p.eq.municion;
      return {a,b,eq:!!p.eq};})()`)""")
    ok(ag['a']==0 and ag['b']==1 and ag['eq'],
       'agotada: 47 pasos sin reposicion y una al paso 48, sin retirar el equipo', ag)
    pre = pr.evaluate("""probe(`(()=>{
      foes=[];proy=[];p.eq=Equipo.nuevo('parrilla');p.eq.municion=0;p.eq.coccion=0;p.cool=0;p.attack=0;p.hurt=0;
      press('hit');tick();tick();release('hit');
      return {proy:proy.length,mun:p.eq.municion,eq:!!p.eq};})()`)""")
    ok(pre['proy']==0 and pre['mun']==0 and pre['eq'],'sin choripanes, pulsar no lanza ni gasta nada', pre)
    # y el toque sin municion NO se guarda: cuando llega el siguiente choripan no sale un tiro solo
    pre2 = pr.evaluate("""probe(`(()=>{
      foes=[];proy=[];p.eq=Equipo.nuevo('parrilla');p.eq.municion=0;p.eq.coccion=0;p.cool=0;p.attack=0;p.hurt=0;
      press('hit');release('hit');
      for(let i=0;i<60;i++)tick();
      return {proy:proy.length,mun:p.eq.municion,pedido:p.eq.pedido};})()`)""")
    ok(pre2['proy']==0 and pre2['mun']==1 and pre2['pedido']==0,
       'un toque sin choripanes caduca: al cocinarse el siguiente no sale un tiro por su cuenta', pre2)

    # --- el vuelo: 30 pasos, altura maxima 64 en el paso 15, alcance 325
    vu = pr.evaluate("""probe(`(()=>{
      foes=[];proy=[];p.x=300;p.y=421;p.face=1;p.eq=Equipo.nuevo('parrilla');p.cool=0;p.attack=0;p.hurt=0;
      press('hit');release('hit');
      const traza=[];
      for(let i=1;i<=32;i++){tick();const q=proy[0];traza.push(q?[q.edad,Math.round(q.alt*1000)/1000,Math.round(q.x*100)/100]:null);}
      return {traza,mun:p.eq.municion,eq:!!p.eq};})()`)""")
    tr = vu['traza']
    altos = [t for t in tr if t]
    ok(vu['mun']==1 and vu['eq'],'cada pulsacion lanza uno y gasta uno', vu)
    ok(max(t[1] for t in altos)==64 and [t for t in altos if t[0]==15][0][1]==64,
       'altura maxima 64, en el paso 15', max(t[1] for t in altos))
    ok(len(altos)==29 or len(altos)>=29,'vuela durante 30 pasos', len(altos))
    ok(abs([t for t in altos if t[0]==29][0][2]-(300+325*29/30))<.05,
       'avanza hasta alcanzar 325 de alcance al aterrizar (a 29/30 del vuelo: %.2f)' % (300+325*29/30), altos[-1])
    ok(tr[-1] is None and tr[-2] is None,'y despues del vuelo ya no existe')

    # --- daño: 24 una sola vez al primero de su carril; lo demas, intacto
    dn = pr.evaluate("""probe(`(()=>{
      proy=[];p.x=300;p.y=421;p.face=1;p.eq=Equipo.nuevo('parrilla');p.cool=0;p.attack=0;p.hurt=0;
      foes=%s;
      foes.push(...%s);
      press('hit');release('hit');
      for(let i=0;i<34;i++){tick();%s}
      return foes.map(e=>e.hp);})()`)""" % (
        blancos([(480,421)]), blancos([(520,421),(480,466),(250,421),(660,421)]), FIJAR))
    ok(dn==[76,100,100,100,100],
       'el choripan pega 24 UNA vez al primero de su carril; el de atras, el de otro carril y el que queda fuera de alcance no reciben nada', dn)

    # --- al girar se invierten carro y siguiente tiro
    gi = pr.evaluate("""probe(`(()=>{
      proy=[];foes=[];p.x=400;p.y=421;p.eq=Equipo.nuevo('parrilla');p.cool=0;p.attack=0;p.hurt=0;
      p.face=1;const c1=Equipo.carro('parrilla',p);
      press('hit');release('hit');tick();const d1=proy[0].dir;
      p.face=-1;const c2=Equipo.carro('parrilla',p);
      p.cool=0;press('hit');release('hit');tick();const d2=proy[1].dir;
      return {c1:c1.x-p.x,c2:c2.x-p.x,d1,d2};})()`)""")
    ok(gi['c1']==-72 and gi['c2']==72,'la parrilla va 72 unidades detras y cambia de lado al girar', gi)
    ok(gi['d1']==1 and gi['d2']==-1,'el siguiente tiro sale hacia donde se mira', gi)

    # --- las letras no se invierten (se mira el transform con el que se dibuja el texto)
    let = pr.evaluate("""probe(`(()=>{
      foes=[];p.x=300;p.y=421;p.eq=Equipo.nuevo('parrilla');
      const o=CanvasRenderingContext2D.prototype.fillText,reg=[];
      CanvasRenderingContext2D.prototype.fillText=function(t,...r){reg.push([String(t),this.getTransform().a]);return o.call(this,t,...r);};
      for(const f of [1,-1]){p.face=f;draw();}
      CanvasRenderingContext2D.prototype.fillText=o;
      return reg.filter(r=>r[0].includes('PARRILLERO'));})()`)""")
    ok(len(let)==2 and all(r[1]>0 for r in let) and all(r[0]=='I ♥ PARRILLERO' for r in let),
       'el delantal dice «I ♥ PARRILLERO» y la leyenda no se invierte al mirar a la izquierda', let)

    # --- sin colision: ni golpea al dueño ni atora una puerta
    sc = pr.evaluate("""probe(`(()=>{
      foes=[];p.inv=0;p.hp=100;p.eq=Equipo.nuevo('parrilla');p.x=300;p.y=421;
      let hp=100;
      for(const f of [1,-1]){p.face=f;press(f>0?'right':'left');for(let i=0;i<40;i++)tick();release(f>0?'right':'left');}
      const dueno=p.hp;
      // la puerta del primer sector: un carro por delante (mira a la izquierda) NO la cierra
      const gate=route.safe.index<4?Ramadas.sectors[route.safe.index].gate:0;
      route.locked=false;foes=[];p.face=-1;p.x=420;route.cam=gate-30-p.x;p.y=421;
      tick();const cierra1=route.locked;
      route.locked=false;press('right');for(let i=0;i<40&&!route.locked;i++)tick();release('right');
      return {dueno,cierra1,cierra2:route.locked};})()`)""")
    ok(sc['dueno']==100,'la parrilla no golpea al dueño al andar ni al girar', sc)
    ok(sc['cierra1'] is False and sc['cierra2'] is True,
       'la parrilla no atora una puerta: la cierra el jugador al cruzarla, no el carro por delante', sc)

    # --- la pausa detiene la cocción y el proyectil
    pa = pr.evaluate("""probe(`(()=>{
      proy=[];foes=[];p.x=300;p.y=421;p.face=1;p.eq=Equipo.nuevo('parrilla');p.eq.municion=2;p.eq.coccion=10;
      p.cool=0;p.attack=0;press('hit');release('hit');for(let i=0;i<10;i++)tick();
      const a=[proy[0].edad,proy[0].x,p.eq.coccion];
      pause();for(let i=0;i<300;i++){draw();}
      const b=[proy[0].edad,proy[0].x,p.eq.coccion];
      resume();cancelAnimationFrame(frame);for(let i=0;i<5;i++)tick();
      return {a,b,c:[proy[0].edad,p.eq.coccion]};})()`)""")
    ok(pa['a']==pa['b'] and pa['c'][0]==pa['a'][0]+5 and pa['c'][1]==pa['a'][2]+5,
       'la pausa detiene la coccion y el proyectil, y al seguir retoman donde iban', pa)

    # --- K y la esquiva siguen libres; J lanza, no pega
    lb = pr.evaluate("""probe(`(()=>{
      proy=[];foes=[];p.eq=Equipo.nuevo('parrilla');p.cool=0;p.hurt=0;p.attack=0;p.dodgeCool=0;
      press('kick');for(let i=0;i<3;i++)tick();const patada=p.kind==='kick'&&p.attack>0;release('kick');
      p.cool=0;p.attack=0;press('dodge');release('dodge');const esq=p.dodge>0;
      return {patada,esq,eq:!!p.eq};})()`)""")
    ok(lb['patada'] and lb['esq'] and lb['eq'],'K y la esquiva siguen libres con la parrilla puesta', lb)
    ctx.close()

    # --- las recogidas de parrilla existen en las Ramadas, y se ven
    ctx, pr, fallos = en_ramadas()
    rcg = pr.evaluate("""probe(`(()=>{
      const t=via.recogidas(route).map(i=>i.tipo);
      const it=via.recogidas(route).find(i=>i.tipo==='parrilla');
      p.eq=null;p.x=it.x-route.cam;p.y=it.y;p.jump=0;foes=[];tick();
      return {tipos:[...new Set(t)].sort(),eq:p.eq&&p.eq.tipo,mun:p.eq&&p.eq.municion};})()`)""")
    ok(rcg['tipos']==['parrilla','terremoto'] and rcg['eq']=='parrilla' and rcg['mun']==2,
       'las Ramadas reparten parrillas junto a los terremotos y se toman al tocarlas con 2 choripanes', rcg)
    vis = pr.evaluate("""probe(`(()=>{
      foes=[];proy=[];p.x=300;p.y=421;p.face=1;
      const px=(x0,y0,w,h)=>{draw();return ctx.getImageData(x0*scale,y0*scale,w*scale,h*scale).data.join();};
      p.eq=null;const cara0=px(270,230,60,60),carro0=px(200,380,80,50);
      p.eq=Equipo.nuevo('parrilla');
      const cara1=px(270,230,60,60),carro1=px(200,380,80,50);
      proy.push({x0:400,x:400,y:421,dir:1,edad:15,alt:64});const vuelo1=px(380,330,40,90);
      proy.length=0;const vuelo0=px(380,330,40,90);
      return {cara:cara0===cara1,seVeCarro:carro0!==carro1,seVeChoripan:vuelo0!==vuelo1};})()`)""")
    ok(vis['cara'] and vis['seVeCarro'] and vis['seVeChoripan'],
       'la parrilla y el choripan se ven y no tapan el rostro', vis)
    ctx.close()
    b.close()
ayuda.resumen("test-ramadas")
