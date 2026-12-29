"""Las Ramadas del Parque O'Higgins: la etapa 3 (R04).

Cuatro sectores de 1400 con la puerta a 750 de cada inicio: salida del Metro,
entrada al parque, feria de volantines y comida, arco de la Gran Fonda Gran.
Grupos de dos, tres, tres y tres. Desde B132 el parque esta pintado: se prueba con
sus dibujos de verdad, los mismos dos archivos que baja el telefono.

Lo que protege, por orden:
1. SOLO el arco concede bono y postal 3, y una sola vez. Cruzar las otras tres
   puertas no paga nada.
2. Avanzar, retroceder y volver no repite oleadas.
3. Reanudar en el tercer sector conserva la partida entera.
4. El banco de pruebas queda aislado de la campaña.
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
        pg.add_init_script(ayuda.SIN_AVISO)
        fallos = []; pg.on('pageerror', lambda e: fallos.append(str(e)))
        pg.route('**/demo.js*', lambda r: r.fulfill(content_type='application/javascript',
            body=SRC.replace('  return {open,prepare', 'window.probe=f=>eval(f); return {open,prepare')))
        pg.goto(ayuda.servidor(abiertas=True)); pg.tap('#casaIr'); pg.tap('#skip'); pg.wait_for_selector('#title.ready')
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
    # B144: eran 11 en total, en un minuto. Ahora la tercera etapa pide tanto como la primera.
    ok(p.evaluate("Ramadas.sectors.map(s=>s.waves.map(w=>w.length).join('+')).join()") == '3+4,4+5,5+5+6,5+6+6',
       'dos y tres oleadas por puerta, cada vez mas gente: 7, 9, 16 y 17')
    ok(p.evaluate("Ramadas.sectors.every(s=>s.waves.flat().every(r=>['walk','heavy','runner'].includes(r.role||r)))"),
       'reutiliza caminante, pesado y corredor, sin enemigos nuevos')
    # quien sale del parque mismo: a la vista en su puerta, lejos de quien juega y sin tapar lo que se recoge; los del techo, sobre una ramada
    r = p.evaluate("""()=>{const R=[];Ramadas.sectors.forEach((s,i)=>s.waves.forEach((w,j)=>w.forEach(q=>{if(!q.de)return;const x=q.x-(s.gate-430),r=Ramadas.recogidas({}).filter(o=>Math.hypot((o.x-q.x)/1.6,o.y-q.y)<44).map(o=>o.id);
      const t=Ramadas.puestos.some(([n,px])=>n.startsWith('ramada')&&Math.abs(q.x-70-px)<120);R.push([i,j,q.de,x>=60&&x<=900,Math.abs(q.x-s.gate)>=(q.de==='suelo'?150:80),q.de==='suelo'?r.length:0,q.y>=396&&q.y<=448,q.de!=='techo'||t]);})));return R;}""")
    ok(len(r) == 9 and {q[2] for q in r} == {'suelo', 'techo'} and all(q[3] and q[4] and not q[5] and q[6] and q[7] for q in r), 'los que se levantan del pasto y los que saltan de un techo estan donde se ven', r)
    ok(p.evaluate("""()=>{const r=Ramadas.create('lamon',false,{});return [0,1,2,3].map(i=>{r.safe.index=i;return [Ramadas.tope(r),Ramadas.manos(r),Ramadas.ritmo(r)];});}""") == [[4, 2, 1.2], [4, 2, 1.3], [5, 3, 1.4], [6, 3, 1.45]],
       'caben hasta seis a la vez y atacan hasta tres, como en la Alameda')
    ok(p.evaluate("Ramadas.sectors.map(s=>s.waves.map((w,j)=>{const r=Ramadas.create('lamon',false,{});r.safe.index=Ramadas.sectors.indexOf(s);return Ramadas.wave(r,j+1,1,0,true).length;}).every(n=>n<=3)).join()") == 'true,true,true,true',
       'con asistencia vienen a lo mas tres por oleada')
    # R05: las Ramadas dejaron de cerrar la cadena; continuan a la Gran Fonda (etapa 4).
    ok(p.evaluate("Ramadas.etapa===3 && Ramadas.bono===true && Ramadas.sigue==='fonda' && Ramadas.music==='ramadas'"
                  " && !Ramadas.provisional && Ramadas.assets.join()==='ramadas-cielo,ramadas-01,ramadas-02'"),
       'etapa 3 con bono, musica propia y el parque pintado (ya no es provisional)')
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

    # ---------- 2 · el parque pintado ----------
    # `foto(cam, extra)`: el fondo con sus dibujos reales. `sin`: piezas que se quitan de la hoja para saber que hacia cada una.
    p.evaluate("""async()=>{const trae=n=>new Promise((ok,no)=>{const i=new Image();i.onload=()=>ok(i);i.onerror=no;i.src='assets/'+n+'.webp';});
      window.ART=[,,,,await trae('ramadas-cielo'),await trae('ramadas-01'),await trae('ramadas-02')];Patrio.hoja=await trae('patrio-01');      // B154: las guirnaldas y los volantines son los de todo el juego

      window.foto=(cam,{sin=[],...extra}={})=>{const l=document.createElement('canvas').getContext('2d',{willReadFrequently:true});l.canvas.width=960;l.canvas.height=540;
        const P=sin[0] in Patrio.PIEZAS?Patrio.PIEZAS:Ramadas.piezas,g={};for(const n of sin){g[n]=P[n];delete P[n];}
        Ramadas.back(l,Object.assign(Ramadas.create('pedrito',false),{cam,paso:180},extra),ART);Object.assign(P,g);return l;};
      window.cambia=(a,b,x,y,w,h)=>{const A=a.getImageData(x,y,w,h).data,B=b.getImageData(x,y,w,h).data;let n=0;for(let i=0;i<A.length;i+=4)if(Math.abs(A[i]-B[i])+Math.abs(A[i+1]-B[i+1])+Math.abs(A[i+2]-B[i+2])>30)n++;return n;};}""")
    capas = p.evaluate("""(()=>{
      const out={huecos:[],garlandas:0,papeles:0,frenteCentro:0,sinCielo:[]};
      for(const cam of [0,1400,2800,4640]){
        const l=foto(cam);
        for(const y of [60,200,340,384,430,510]){
          const f=l.getImageData(0,y,960,1).data;
          for(let i=3;i<f.length;i+=4)if(f[i]!==255){out.huecos.push([cam,y]);break;}
        }
        if(cambia(l,foto(cam,{sin:['banderines']}),0,0,960,34)>1500)out.garlandas++;
        const cielo=ART[4];ART[4]=null;const nc=cambia(l,foto(cam),0,110,960,190);if(nc<20000)out.sinCielo.push([cam,nc]);ART[4]=cielo;
        const r=Object.assign(Ramadas.create('pedrito',false),{cam}),c=document.createElement('canvas');c.width=960;c.height=540;const f=c.getContext('2d');Ramadas.front(f,r);
        const d=f.getImageData(0,0,960,540).data;for(let i=3;i<d.length;i+=4)if(d[i]>0)out.frenteCentro++;
        // B147: esta prueba EXIGIA papeles en los bordes de la pantalla, y asi protegia el error: no se quedaban atras. Ahora van en el suelo.
        f.clearRect(0,0,960,540);Ramadas.challa(f,cam,Ramadas.length);const e=f.getImageData(0,392,960,144).data;let q=0;for(let i=3;i<e.length;i+=4)if(e[i]>0)q++;
        if(q>150)out.papeles++;
      }
      return out;})()""")
    ok(capas['huecos'] == [], 'el fondo se dibuja entero, sin agujeros', capas['huecos'])
    ok(capas['sinCielo'] == [], 'la cordillera y el cielo se ven en los cuatro sectores', capas)
    ok(capas['garlandas'] == 4, 'guirnaldas arriba en los cuatro sectores', capas)
    ok(capas['papeles'] == 4, 'papel picado en el suelo en los cuatro sectores', capas)
    ok(capas['frenteCentro'] == 0,
       'humo, rueda y vendedores quedan DETRAS: delante del jugador no hay nada, en toda la pantalla', capas)
    hoja = p.evaluate("""(()=>{const P=Ramadas.piezas,W=ART[5].width,H=ART[5].height;return {W,H,mb:(W*H+ART[4].width*ART[4].height)*4/1048576,
      fuera:Object.entries(P).filter(([n,[x,y,w,h]])=>x<0||y<0||x+w>W||y+h>H).map(q=>q[0]),
      faltan:[...new Set(Ramadas.puestos.map(q=>q[0]))].filter(n=>!P[n]),
      bajo:[0,900,1500,2300,3100,3900,4640].map(cam=>cambia(foto(cam,{sin:['charco','charcofrio']}),foto(cam,{sin:[...new Set(Ramadas.puestos.map(q=>q[0])),'poste','charco','charcofrio']}),0,398,960,142))};})()""")
    ok(hoja['fuera'] == [] and hoja['faltan'] == [], 'cada pieza esta en la hoja y ningun puesto pide una que no existe', hoja)
    ok(max(hoja['W'], hoja['H']) <= 2048 and hoja['mb'] < 19, 'cabe en un telefono: lado de hasta 2048 y menos memoria que las tres laminas de la Alameda', hoja)
    ok(max(hoja['bajo']) == 0, 'ningun puesto se mete en el piso donde se pelea (solo su luz)', hoja['bajo'])
    donde = p.evaluate("""(()=>{const o={};[['metro',0],['porton',1400],['ramada-volantin',2800],['arco',4640]].forEach(([n,cam],k)=>{const a=foto(cam),b=foto(cam,{sin:[n]});o[n]=cambia(a,b,0,110,960,270);});
      const i=Ramadas.puestos.findIndex(q=>q[0]==='arco'),A=Ramadas.puestos[i],P=Ramadas.piezas;const caja=([n,x])=>[x-P[n][2]/P[n][6]/2,x+P[n][2]/P[n][6]/2];
      o.tapan=Ramadas.puestos.slice(i+1).filter(q=>caja(q)[0]<caja(A)[1]&&caja(q)[1]>caja(A)[0]).map(q=>q[0]);
      o.enSuSitio=A[1]===Ramadas.length-300;return o;})()""")
    ok(all(donde[n] > 15000 for n in ('metro', 'porton', 'ramada-volantin', 'arco')),
       'cada sector se reconoce sin leer el marcador: la salida del Metro, el porton, los volantines y el arco', donde)
    ok(donde['tapan'] == [] and donde['enSuSitio'], 'el arco esta donde se cruza y nada tapa su letrero', donde)
    vivo = p.evaluate("""(()=>{const n=(e)=>cambia(foto(3200,{paso:60,...e}),foto(3200,{paso:138,...e}),0,0,960,390);
      let peor=0,malo=0;for(let c=700;c<=1240;c+=60){const l=foto(c);for(const y of [430,470,520]){const f=l.getImageData(0,y,960,1).data;let s=0;for(let i=4;i<f.length;i+=4){const d=Math.abs(f[i]-f[i-4]);s=Math.max(s,d);}peor=Math.max(peor,s);}
        const x=((960-c%960)%960);if(x>3&&x<957){let a=0;for(let y=400;y<530;y++){const q=l.getImageData(x-2,y,5,1).data;a+=Math.min(q[0],q[16])-q[8];}malo=Math.max(malo,a/130);}}
      return {mueve:n({}),quieto:n({reducido:true}),malo};})()""")
    ok(vivo['mueve'] > 400, 'el humo, las brasas y los volantines se mueven', vivo)
    ok(vivo['quieto'] == 0, 'con movimiento reducido no se mueve nada', vivo)
    ok(vivo['malo'] < 5, 'el piso se repite sin una linea oscura en la union', vivo)
    capas2 = p.evaluate("""(()=>{const cuenta=cam=>{const l=document.createElement('canvas').getContext('2d');l.canvas.width=960;l.canvas.height=540;let n=0;const d=l.drawImage;l.drawImage=function(...a){n++;return d.apply(this,a);};
      Ramadas.back(l,Object.assign(Ramadas.create('pedrito',false),{cam,paso:180}),ART);return n;};let m=0;for(let c=0;c<=4640;c+=80)m=Math.max(m,cuenta(c));return m;})()""")
    ok(capas2 <= 110, 'el fondo pide pocos dibujos por cuadro', capas2)

    # B145 · los lugares del Parque O'Higgins y los carteles (assets/ramadas-02.webp)
    r = p.evaluate('''(()=>{const L=Ramadas.lugares,H=ART[6],c=document.createElement('canvas');c.width=H.width;c.height=H.height;const g=c.getContext('2d',{willReadFrequently:true});g.drawImage(H,0,0);
      const llena=([x,y,w,h])=>{const d=g.getImageData(x,y,w,h).data;let n=0;for(let i=3;i<d.length;i+=16)if(d[i]>200)n++;return n/(d.length/16);},o={vacias:Object.entries(L).filter(([n,q])=>q[0]+q[2]>H.width||q[1]+q[3]>H.height||llena(q)<.08).map(q=>q[0])};
      const ramadas=Ramadas.puestos.filter(q=>q[0].startsWith('ramada')),N=ramadas.map(q=>q[3]);o.sinNombre=N.filter(n=>!L[n]).length;o.repite=N.length-new Set(N).size;o.sueltos=Ramadas.carteles.filter(q=>!L[q[0]]).map(q=>q[0]);
      const sin=(cam,ns)=>{const g={};for(const n of ns){g[n]=L[n];delete L[n];}const l=foto(cam);Object.assign(L,g);return l;};
      o.ve=Ramadas.lejos.map(([n])=>[n,...Ramadas.sectors.map(s=>cambia(foto(s.gate-430),sin(s.gate-430,[n]),0,40,960,346))]);
      o.piso=[0,900,1700,2600,3120,3900,4640].map(cam=>cambia(foto(cam),sin(cam,Object.keys(L)),0,396,960,144));
      const art=ART[6];ART[6]=undefined;try{foto(1720);o.sinHoja=true;}catch(e){o.sinHoja=String(e);}ART[6]=art;return o;})()''')
    ok(r['vacias'] == [] and r['sinNombre'] == 0 and r['repite'] == 0 and r['sueltos'] == [], 'cada ramada tiene su propio nombre, y cada lugar y cartel existe y tiene dibujo', r)
    ok([q[0] for q in r['ve']] == ['arena', 'elipse', 'cupula', 'pueblito'] and all(q[1 + i] > 6000 and q[1 + i] == max(q[1:]) for i, q in enumerate(r['ve'])), 'en cada tramo asoma su lugar: la arena, la Elipse, La Cupula y El Pueblito', r['ve'])
    ok(max(r['piso']) == 0 and r['sinHoja'] is True, 'ninguno se mete en el piso donde se pelea, y sin esa hoja el parque se dibuja igual', [r['piso'], r['sinHoja']])
    ctx.close()

    # ---------- 3 · desde la portada: del final de la Linea 2 a las Ramadas ----------
    L2P = dict(version=2, id='pedrito', estacion='parque', hp=70, lives=3, kills=60, score=9000,
               elapsed=200, best=9, assist=False)
    ctx, pr, fallos = abrir('pedrito', {'18z.l2.v1.pedrito': json.dumps(L2P)})
    espiar(pr)
    pr.tap('#cta'); pr.tap('#goBtn'); pr.wait_for_function("Arena.state.mode==='fight'")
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
    pr.tap('#cta'); pr.tap('#goBtn'); pr.wait_for_function("Arena.state.mode==='fight'")
    pr.evaluate("probe(`(()=>{cancelAnimationFrame(frame);route=Ramadas.create('pedrito',false,{hp:100,lives:3,kills:0,score:0});via=Ramadas;reset();mode='fight';})()`)")
    rec = pr.evaluate("""probe(`(()=>{
      cancelAnimationFrame(frame);p.inv=9999;
      const puertas=[],grupos=[],pagos=[],cercos=[];let n=0,idx=0;
      press('right');
      while(n++<40000&&mode==='fight'){
        if(route.locked){
          // al cerrarse la puerta: registrar y vencer a todos los del grupo
          if(route.cerco){if(!cercos.includes(route.cerco.id))cercos.push(route.cerco.id);}      // B145: una pantalla más entre puerta y puerta
          else if(!grupos[route.safe.index]){grupos[route.safe.index]=reserve.length+foes.length;puertas.push(route.safe.index);}
          release('right');foes=[];reserve=[];
        }else press('right');
        tick();
        if(route.safe.index>idx){idx=route.safe.index;pagos.push([idx,mode,!!route.stairs,window.__c.filter(x=>x==='win').length]);}
      }
      release('right');
      return {puertas,grupos,pagos,cercos,mode,idx:route.safe.index,n};})()`)""")
    ok(rec['cercos'] == ['c1450', 'c2850', 'c4250'], 'entre puerta y puerta se cierra una pantalla mas, una vez cada una, y no paga nada', rec['cercos'])
    ok(rec['puertas'] == [0, 1, 2, 3] and [g for g in rec['grupos']] == [3, 4, 5, 5],
       'las cuatro puertas se cruzan en orden, y la primera oleada trae 3, 4, 5 y 5', rec)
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
    pr.tap('#cta'); pr.tap('#goBtn'); pr.wait_for_function("Arena.state.mode==='fight'")
    pr.evaluate("probe(`(()=>{cancelAnimationFrame(frame);route=Ramadas.create('pedrito',false,{hp:100,lives:3,kills:0,score:0});via=Ramadas;reset();mode='fight';})()`)")
    vuelta = pr.evaluate("""probe(`(()=>{
      cancelAnimationFrame(frame);p.inv=9999;let n=0;
      press('right');
      while(n++<6000&&!(route.safe.index>=1&&!route.locked)){ if(route.locked){release('right');foes=[];reserve=[];}else press('right'); tick(); }
      release('right');
      const k=kills,idx=route.safe.index;
      let spawns=0;
      press('left');for(let i=0;i<500;i++){tick();spawns+=foes.length+reserve.length;}release('left');
      press('right');for(let i=0;i<330;i++){tick();spawns+=foes.length+reserve.length;}release('right');
      return {k,idx,spawns,idx2:route.safe.index,locked:route.locked,kills};})()`)""")
    ok(vuelta['spawns'] == 0 and vuelta['idx2'] == vuelta['idx'] and vuelta['kills'] == vuelta['k'] and not vuelta['locked'],
       'retroceder y volver no repite la oleada ni vuelve a cerrar la puerta', vuelta)
    ctx.close()

    # ---------- 6 · reanudar en el tercer sector ----------
    ctx, pr, fallos = abrir('pedrito', ram('pedrito', 'feria', kills=70, score=11000, lives=2, hp=80))
    pr.tap('#cta')
    txt = pr.locator('#goBtn').inner_text()
    ok('CONTINUAR' in txt and 'RAMADAS' in txt.upper(), 'Campaña ofrece continuar las Ramadas', txt)
    pr.tap('#goBtn'); pr.wait_for_function("Arena.state.mode==='fight'")
    rz = pr.evaluate("probe('[route.via,route.safe.index,route.safe.lives,kills,Math.round(score),p.hp,route.locked&&route.cerco?.i!==2,Math.round(route.cam+p.x)]')")      # se retoma dentro de la pantalla cerrada de ese tramo (B145): puede cerrarse en el primer paso
    ok(rz[:6] == ['ramadas', 2, 2, 70, 11000, 80] and rz[6] is False and 2800 <= rz[7] <= 3100,
       'reanudar en el tercer sector conserva vidas, bajas, puntos y salud, sin repetir las dos puertas anteriores', rz)
    ok(pr.evaluate("Linea2.load('pedrito')") is None, 'y no toca otras patas')
    ctx.close()

    # ---------- 7 · guardados malos y el banco de pruebas aislado ----------
    for malo in [ram('pedrito', 'narnia'), ram('pedrito', 'arco', lives=0), {'18z.ramadas.v1.pedrito': '{'}]:
        ctx, pr, fallos = abrir('pedrito', malo)
        pr.tap('#cta')
        ok(pr.locator('#goBtn').inner_text().startswith('INICIAR RUTA'),
           'un guardado de Ramadas roto no bloquea la campaña', list(malo.values())[0][:60])
        ctx.close()

    ctx, pr, fallos = abrir('pedrito', ram('pedrito', 'feria'))
    antes = pr.evaluate("localStorage.getItem('18z.ramadas.v1.pedrito')")
    pr.evaluate('void Arena.open(SEL.last,false)'); pr.wait_for_function("Arena.state.mode==='fight'")
    prac = pr.evaluate("probe('[route,via.id,wave]')")
    ok(prac[0] is None, 'el banco de pruebas no abre ninguna ruta aunque haya partida de Ramadas', prac)
    pr.evaluate("""probe(`(()=>{cancelAnimationFrame(frame);p.inv=9999;let n=0;
      while(n++<3000&&mode==='fight'){foes.forEach(e=>{if(e.hp>0)damage(e,999,1,'kick')});tick();}})()`)""")
    ok(pr.evaluate("localStorage.getItem('18z.ramadas.v1.pedrito')") == antes,
       'y no escribe ni borra el guardado de la campaña')
    ctx.close()
    # ---------- D03 · TERREMOTO CON ESPUMA DE GRANADINA ----------
    # Modulo compartido de equipo (game/equipo.js). Cono de 245 con semiancho lineal
    # de 14 a 48; mantener J aplica 6 de daño y 7 de empuje cada 12 pasos a los TRES
    # objetivos mas proximos; dura 1800 pasos de juego equipado (30 s desde F02).
    ctx, p, fallos = abrir()
    ok(p.evaluate("Equipo.TIPOS.terremoto.pasos===1800 && Equipo.TIPOS.terremoto.pulso===12"
                  " && Equipo.TIPOS.terremoto.dano===6 && Equipo.TIPOS.terremoto.empuje===7"
                  " && Equipo.TIPOS.terremoto.objetivos===3 && Equipo.TIPOS.terremoto.cono.alcance===245"),
       'el terremoto trae los numeros de la ficha: 1800 pasos, pulso de 12, daño 6, empuje 7, tres objetivos, cono de 245')
    ok(p.evaluate("[0,245,122.5,300,-9].map(d=>Equipo.semiancho('terremoto',d)).join()") == '14,48,31,48,14',
       'el semiancho crece lineal de 14 a 48 a lo largo del cono (y no se sale de esos limites)')
    ctx.close()

    def en_ramadas(extra=None):
        ctx, pr, fallos = abrir('pedrito', extra or {})
        pr.tap('#cta'); pr.tap('#goBtn'); pr.wait_for_function("Arena.state.mode==='fight'")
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
    ok(r['pasos']==1800-120,'el equipo gasta un paso de juego por paso', r)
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
      p.eq=null;p.x=a.x-route.cam;p.y=a.y;
      tick();
      const auto={eq:p.eq&&p.eq.tipo,tomada:route.tomadas.has(a.id),quedan:via.recogidas(route).length};
      return {auto,total:it.length};})()`)""")
    # D04 sumo las parrillas y D05 las bazucas: nueve recogidas (tres de cada tipo)
    ok(rec['total']==9 and rec['auto']['eq']=='terremoto' and rec['auto']['tomada'] and rec['auto']['quedan']==8,
       'la primera recogida es automatica al tocarla y no vuelve a aparecer', rec)
    sub = pr.evaluate("""probe(`(()=>{
      const b=via.recogidas(route)[0];
      p.eq.pasos=100;p.x=b.x-route.cam;p.y=b.y;
      tick();
      const sinAuto={pasos:p.eq.pasos>=99&&p.eq.pasos<=100,oferta:!!p.ofrece};
      press('equip');release('equip');
      return {sinAuto,tras:p.eq.pasos,tomada:route.tomadas.has(b.id)};})()`)""")
    ok(sub['sinAuto']['pasos'] and sub['sinAuto']['oferta'],'con equipo puesto, tocar otra recogida NO la toma sola: la ofrece', sub)
    ok(sub['tras']==1800 and sub['tomada'],'E sustituye y renueva la duracion', sub)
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

    # --- visual: el chorro sale del pico y nunca tapa rostro ni aviso de ataque
    ctx, pr, fallos = en_ramadas()
    vis = pr.evaluate("""probe(`(()=>{
      p.x=300;p.y=421;p.face=1;
      foes=[{x:520,y:421,face:-1,hp:100,cool:999,wind:0,hurt:0,stride:0,attack:0,dash:0,warn:40,rest:0,push:0,runner:true}];
      const px=(x0,y0,w,h)=>{draw();return ctx.getImageData(x0*scale,y0*scale,w*scale,h*scale).data.join();};
      p.eq=Equipo.nuevo('terremoto');p.eq.activo=true;const mu={b:Cuerpos.brazo,c:Armas.chorro,m:Armas.mangueraDos,g:Armas.garrafa,p:Armas.pistola};Cuerpos.brazo=Armas.chorro=Armas.mangueraDos=Armas.garrafa=Armas.pistola=()=>{};
      const cara0=px(294,254,19,26);Cuerpos.brazo=mu.b;Object.assign(Armas,{chorro:mu.c,mangueraDos:mu.m,garrafa:mu.g,pistola:mu.p});      // el mismo cuerpo, sin el equipo
      p.eq=null;const aviso0=px(490,250,60,60), franja0=px(520,396,200,50);
      p.eq=Equipo.nuevo('terremoto');p.eq.activo=true;
      const cara1=px(294,254,19,26), aviso1=px(490,250,60,60);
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
      CanvasRenderingContext2D.prototype.fillText=function(t,...r){if(this.canvas===ctx.canvas)reg.push([String(t),this.getTransform().a]);return o.call(this,t,...r);};
      for(const f of [1,-1]){p.face=f;draw();}
      CanvasRenderingContext2D.prototype.fillText=o;
      return reg.filter(r=>r[0]==='I'||r[0]==='PARRILLERO');})()`)""")
    ok([r[0] for r in let]==['I','PARRILLERO']*2 and all(r[1]>0 for r in let),      # el corazon es un dibujo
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
      p.eq=null;p.x=it.x-route.cam;p.y=it.y;foes=[];tick();
      return {tipos:[...new Set(t)].sort(),eq:p.eq&&p.eq.tipo,mun:p.eq&&p.eq.municion};})()`)""")
    ok(rcg['tipos']==['bazuca','parrilla','terremoto'] and rcg['eq']=='parrilla' and rcg['mun']==2,
       'las Ramadas reparten parrillas junto a los terremotos y se toman al tocarlas con 2 choripanes', rcg)
    vis = pr.evaluate("""probe(`(()=>{
      foes=[];proy=[];p.x=300;p.y=421;p.face=1;
      const px=(x0,y0,w,h)=>{draw();return ctx.getImageData(x0*scale,y0*scale,w*scale,h*scale).data.join();};
      p.eq=null;const carro0=px(200,380,80,50);
      p.eq=Equipo.nuevo('parrilla');
      const mu={d:Armas.delantal,b:Cuerpos.brazo};Armas.delantal=Cuerpos.brazo=()=>{};const cara0=px(294,254,19,26);Armas.delantal=mu.d;Cuerpos.brazo=mu.b;      // el mismo cuerpo, sin delantal ni brazos
      const cara1=px(294,254,19,26),carro1=px(200,380,80,50);
      proy.push({x0:400,x:400,y:421,dir:1,edad:15,alt:64});const vuelo1=px(380,330,40,90);
      proy.length=0;const vuelo0=px(380,330,40,90);
      return {cara:cara0===cara1,seVeCarro:carro0!==carro1,seVeChoripan:vuelo0!==vuelo1};})()`)""")
    ok(vis['cara'] and vis['seVeCarro'] and vis['seVeChoripan'],
       'la parrilla y el choripan se ven y no tapan el rostro', vis)
    ctx.close()
    # ---------- D05 · BAZUCA DE SEIS EMPANADAS ----------
    # Tubo corto de cobre y empanada con repulgue dorado. Seis lanzamientos separados
    # por 33 pasos como minimo, 540 por segundo (9 por paso), alcance 440. Estalla ante
    # el primer blanco o al alcance. Daño redondeado de 46 − 22·radio/88 hasta radio 88
    # (inclusive). El dueño queda excluido.
    ctx, p, fallos = abrir()
    ok(p.evaluate("(()=>{const T=Equipo.TIPOS.bazuca;return [T.inicial,T.espera,T.vel,T.alcance,T.dano,T.menos,T.radio].join()})()")
       == '6,33,540,440,46,22,88',
       'la bazuca trae los numeros de la ficha: 6 empanadas, espera 33, 540 por segundo, alcance 440, daño 46, −22, radio 88')
    ok(p.evaluate("[0,44,88,89].map(r=>Equipo.danoBazuca(r)).join()") == '46,35,24,0',
       'a distancia 0, 44, 88 y 89 produce 46, 35, 24 y 0 (el radio 88 entra, el 89 no)')
    ok(p.evaluate("[0,10,30,60,87.9,88.01,300].map(r=>Equipo.danoBazuca(r)).join()") == '46,44,39,31,24,0,0',
       'redondeado, y cero fuera del radio')
    ctx.close()

    ctx, pr, fallos = en_ramadas()
    # --- el estallido contra blancos a 0, 44, 88 y 89 del centro; el dueño, en el centro, no recibe nada
    es = pr.evaluate("""probe(`(()=>{
      foes=%s;proy=[];p.inv=0;p.hp=100;p.x=600;p.y=421;
      const hp0=foes.map(e=>e.hp);
      estallar({tipo:'bazuca',x:600,y:421,dir:1});
      return {dano:foes.map((e,i)=>hp0[i]-e.hp),dueno:p.hp};})()`)""" % blancos([(600,421),(644,421),(688,421),(689,421)]))
    ok(es['dano']==[46,35,24,0],'a 0, 44, 88 y 89 unidades del estallido: 46, 35, 24 y 0', es)
    ok(es['dueno']==100,'el dueño queda excluido aunque este en el centro', es)

    # --- el tiro: 9 por paso, un solo impacto, estalla ante el primero
    ti = pr.evaluate("""probe(`(()=>{
      foes=%s;proy=[];expl=[];p.x=300;p.y=421;p.face=1;p.eq=Equipo.nuevo('bazuca');p.cool=0;p.attack=0;p.hurt=0;
      press('hit');release('hit');
      const xs=[];let n=0;
      for(let i=1;i<=60;i++){tick();%s if(proy[0])xs.push([proy[0].edad,proy[0].x]);}
      return {xs:xs.slice(0,5),hp:foes.map(e=>e.hp),vivos:proy.length,expl:expl.length,mun:p.eq.municion};})()`)""" % (
        blancos([(520,421),(700,421)]), FIJAR))
    ok([round(x[1]-300,3) for x in ti['xs']]==[9,18,27,36,45],'vuela a 540 por segundo: 9 unidades por paso', ti['xs'])
    d1 = 100 - ti['hp'][0]
    ok(37 <= d1 <= 46 and ti['hp'][1]==100,
       'estalla ante el PRIMER blanco, una sola vez, y el de atras queda fuera del radio', ti)
    ok(ti['vivos']==0 and ti['mun']==5,'despues del estallido no queda proyectil y se gasto una empanada', ti)

    # --- sin blancos: estalla al alcance (440)
    al = pr.evaluate("""probe(`(()=>{
      foes=[];proy=[];expl=[];p.x=300;p.y=421;p.face=1;p.eq=Equipo.nuevo('bazuca');p.cool=0;p.attack=0;p.hurt=0;
      press('hit');release('hit');let n=0,ult=null,e=null;
      for(let i=1;i<=80;i++){tick();if(proy[0])ult=[proy[0].edad,proy[0].x];if(!proy.length&&!n)n=i;
        if(expl.length&&!e)e=expl.map(q=>[Math.round(q.x*100)/100,q.y]);}
      return {n,ult,e};})()`)""")
    ok(al['e'] and abs(al['e'][0][0]-740)<.01 and al['n']==49,
       'sin blanco, estalla al alcance de 440 (a los ~49 pasos)', al)

    # el estallido se ve unos pasos y desaparece (no se acumula ni queda pegado al piso)
    vida = pr.evaluate("""probe(`(()=>{
      expl=[];estallar({tipo:'bazuca',x:500,y:421,dir:1});
      const t0=expl[0].t;tick();tick();tick();const t3=expl.length?expl[0].t:null;
      for(let i=0;i<20;i++)tick();
      return {t0,t3,fin:expl.length};})()`)""")
    ok(vida['t0']==0 and vida['t3']==3 and vida['fin']==0,
       'el estallido envejece a paso de juego y desaparece (no queda pegado en el piso)', vida)

    # --- separacion minima de 33 pasos; los intentos prematuros no gastan municion
    sp = pr.evaluate("""probe(`(()=>{
      foes=[];proy=[];p.x=300;p.y=421;p.face=1;p.eq=Equipo.nuevo('bazuca');p.cool=0;p.attack=0;p.hurt=0;
      press('hit');release('hit');tick();                       // paso 1: sale el primero
      const a=p.eq.municion;
      for(const k of [4,12,20]){while((p.eq.espera||0)>33-k)tick();press('hit');release('hit');tick();}   // prematuros
      const b=p.eq.municion,esp=p.eq.espera;
      while(p.eq.espera>0)tick();                              // se cumple la separacion
      const c=p.eq.municion;
      press('hit');release('hit');tick();
      return {a,b,c,d:p.eq.municion,esp};})()`)""")
    ok(sp['a']==5 and sp['b']==5 and sp['c']==5 and sp['d']==4,
       'los intentos prematuros no gastan municion; cumplidos los 33 pasos, sale el siguiente', sp)

    # --- tras el sexto: se conserva el proyectil hasta estallar y vuelve el puño, sin un septimo tiro
    se = pr.evaluate("""probe(`(()=>{
      foes=[];proy=[];expl=[];p.x=300;p.y=421;p.face=1;p.eq=Equipo.nuevo('bazuca');p.eq.municion=1;p.cool=0;p.attack=0;p.hurt=0;
      press('hit');release('hit');tick();
      const tras={eq:!!p.eq,vuelan:proy.length};
      for(let i=0;i<10;i++)tick();
      const vuela={n:proy.length};
      // J ya golpea con el puño (hay que volver a pulsar) y no sale ningun septimo tiro
      press('hit');tick();tick();
      const puno={cargaOAtaque:held>0||p.attack>0||!!queued,nuevos:proy.length};
      release('hit');
      for(let i=0;i<60;i++)tick();
      return {tras,vuela,puno,fin:{n:proy.length,expl:expl.length}};})()`)""")
    ok(se['tras']['vuelan']==1 and not se['tras']['eq'] and se['vuela']['n']==1,
       'al lanzar la sexta se retira el equipo pero el proyectil sigue en vuelo', se)
    ok(se['puno']['nuevos']==1 and se['puno']['cargaOAtaque'],'y J vuelve a ser el puño: no sale un septimo tiro', se)
    ok(se['fin']['n']==0,'el proyectil conservado llega a estallar', se)

    # --- la pausa congela el vuelo y la espera
    pa = pr.evaluate("""probe(`(()=>{
      foes=[];proy=[];p.x=300;p.y=421;p.face=1;p.eq=Equipo.nuevo('bazuca');p.cool=0;p.attack=0;p.hurt=0;
      press('hit');release('hit');for(let i=0;i<8;i++)tick();
      const a=[proy[0].edad,proy[0].x,p.eq.espera];
      pause();for(let i=0;i<300;i++)draw();
      const b=[proy[0].edad,proy[0].x,p.eq.espera];
      resume();cancelAnimationFrame(frame);for(let i=0;i<4;i++)tick();
      return {a,b,c:[proy[0].edad,p.eq.espera]};})()`)""")
    ok(pa['a']==pa['b'] and pa['c'][0]==pa['a'][0]+4 and pa['c'][1]==pa['a'][2]-4,
       'la pausa congela el vuelo y la espera entre tiros', pa)

    # --- K y la esquiva libres con la bazuca
    lb = pr.evaluate("""probe(`(()=>{
      proy=[];foes=[];p.eq=Equipo.nuevo('bazuca');p.cool=0;p.hurt=0;p.attack=0;p.dodgeCool=0;
      press('kick');for(let i=0;i<3;i++)tick();const patada=p.kind==='kick'&&p.attack>0;release('kick');
      p.cool=0;p.attack=0;press('dodge');release('dodge');const esq=p.dodge>0;
      return {patada,esq,eq:!!p.eq};})()`)""")
    ok(lb['patada'] and lb['esq'] and lb['eq'],'K y la esquiva siguen libres con la bazuca', lb)

    # --- se ve: tubo, empanada, estallido y contador (y no tapan el rostro)
    vis = pr.evaluate("""probe(`(()=>{
      foes=[];proy=[];expl=[];p.x=300;p.y=421;p.face=1;
      const px=(x0,y0,w,h)=>{draw();return ctx.getImageData(x0*scale,y0*scale,w*scale,h*scale).data.join();};
      p.eq=null;const cuerpo0=px(300,270,90,60);
      p.eq=Equipo.nuevo('bazuca');
      const tb=Armas.tubo,br=Cuerpos.brazo;Armas.tubo=Cuerpos.brazo=()=>{};const cara0=px(294,254,19,26);Armas.tubo=tb;Cuerpos.brazo=br;      // el mismo cuerpo, sin el tubo
      const cara1=px(294,254,19,26),cuerpo1=px(300,270,90,60),hud6=px(20,112,215,26);
      p.eq.municion=5;const hud5=px(20,112,215,26);p.eq.municion=6;
      proy.push({tipo:'bazuca',x0:400,x:400,y:421,dir:1,edad:10,alt:48});const emp1=px(380,352,40,44);
      proy.length=0;const emp0=px(380,352,40,44);
      expl.push({x:500,y:421,t:3});const bum1=px(420,380,160,70);expl.length=0;const bum0=px(420,380,160,70);
      return {cara:cara0===cara1,tubo:cuerpo0!==cuerpo1,contador:hud6!==hud5,empanada:emp0!==emp1,estallido:bum0!==bum1};})()`)""")
    ok(vis['cara'] and vis['tubo'] and vis['contador'] and vis['empanada'] and vis['estallido'],
       'se ven el tubo, la empanada, el estallido y el contador de empanadas, sin tapar el rostro', vis)

    # --- las Ramadas reparten bazucas
    rz = pr.evaluate("""probe(`(()=>{
      const it=via.recogidas(route).find(i=>i.tipo==='bazuca');p.eq=null;p.x=it.x-route.cam;p.y=it.y;foes=[];tick();
      return {eq:p.eq&&p.eq.tipo,mun:p.eq&&p.eq.municion};})()`)""")
    ok(rz['eq']=='bazuca' and rz['mun']==6,'las bazucas se toman al tocarlas, con seis empanadas', rz)
    ctx.close()
    # ---------- D07 · GUARDAR LA CARGA AL CRUZAR EL ARCO ----------
    # El equipo viaja con la partida: se guarda en el punto de control (version, tipo,
    # municion, tiempo, coccion y espera, en enteros acotados), se restituye al perder
    # una vida SIN rellenar, no se transfiere a otro heroe, y al dejar el nivel se
    # desechan los proyectiles en vuelo. Lo imposible se rechaza sin tirar salud ni puntaje.
    ctx, p, fallos = abrir()
    ok(p.evaluate("Equipo.guardable(null)") is None and p.evaluate("Equipo.restaurar(null)") is None
       and p.evaluate("Equipo.restaurar(undefined)") is None,
       'sin equipo no hay nada que guardar ni que restituir')
    ESTADOS = {
        'terremoto (un segundo de chorro)': "{tipo:'terremoto',pasos:60,pulso:5,activo:true}",
        'bazuca (cuatro tiros restantes)':  "{tipo:'bazuca',pasos:900,municion:4,espera:12,coccion:0,pedido:3}",
        'parrilla (vacia, a un paso de cocer)': "{tipo:'parrilla',pasos:700,municion:0,coccion:47,pedido:0}",
    }
    for nombre, lit in ESTADOS.items():
        g = p.evaluate("(()=>{const e=Object.assign(Equipo.nuevo(%s.tipo),%s);return Equipo.guardable(e)})()" % (lit, lit))
        ok(g is not None and g['v']==1 and set(g)=={'v','tipo','municion','pasos','coccion','espera'},
           nombre+': se guarda solo version, tipo, municion, tiempo, coccion y espera, sin objetos de la escena', g)
        ok(all(isinstance(g[c], int) for c in ('v','municion','pasos','coccion','espera')),
           nombre+': todo en enteros', g)
        ida = p.evaluate("(()=>{const e=Object.assign(Equipo.nuevo(%s.tipo),%s);const g=Equipo.guardable(e);return Equipo.guardable(Equipo.restaurar(g))})()" % (lit, lit))
        ok(ida == g, nombre+': guardar, restaurar y volver a guardar da lo mismo (ida y vuelta)', [g, ida])
    imposibles = p.evaluate("""(()=>{
      const b={v:1,tipo:'bazuca',municion:4,pasos:900,coccion:0,espera:12};
      const malos={version:{...b,v:2},tipo:{...b,tipo:'lanzallamas'},municionMucha:{...b,municion:99},municionNeg:{...b,municion:-1},
        bazucaVacia:{...b,municion:0},decimal:{...b,pasos:12.5},texto:{...b,pasos:'900'},pasosCero:{...b,pasos:0},
        pasosDeMas:{...b,pasos:5000},esperaDeMas:{...b,espera:34},nan:{...b,municion:NaN},
        terremotoConMunicion:{v:1,tipo:'terremoto',municion:3,pasos:60,coccion:0,espera:0},
        parrillaLlenaCociendo:{v:1,tipo:'parrilla',municion:3,pasos:60,coccion:20,espera:0},
        parrillaCoccionMala:{v:1,tipo:'parrilla',municion:1,pasos:60,coccion:48,espera:0},
        arreglo:[1,2],cadena:'bazuca',numero:7};
      return Object.keys(malos).filter(k=>Equipo.restaurar(malos[k])!==null);})()""")
    ok(imposibles == [], 'los campos imposibles se rechazan (version, tipo, rangos, decimales, texto, NaN, mezclas)', imposibles)
    # y la partida que los trae NO se tira: ni al leer un guardado ni al recibir una semilla de otro escenario
    sa = p.evaluate("""(()=>{
      const mal={v:1,tipo:'bazuca',municion:99,pasos:900,coccion:0,espera:0};
      const sem=Ramadas.create('pedrito',false,{hp:70,score:5000,kills:3,eq:mal}).safe;
      localStorage.setItem('18z.ramadas.v1.pedrito',JSON.stringify({version:1,id:'pedrito',sector:'feria',hp:64,lives:2,
        kills:71,score:12345,elapsed:5,best:2,assist:false,eq:mal}));
      const l=Ramadas.load('pedrito');localStorage.removeItem('18z.ramadas.v1.pedrito');
      return {semEq:sem.eq,semHp:sem.hp,semScore:sem.score,eq:l.eq,hp:l.hp,score:l.score,idx:l.index};})()""")
    ok(sa['semEq'] is None and sa['semHp']==70 and sa['semScore']==5000,
       'una semilla con carga imposible pierde la carga, no la salud ni el puntaje', sa)
    ok(sa['eq'] is None and sa['hp']==64 and sa['score']==12345 and sa['idx']==2,
       'un guardado con carga imposible la deja en null dentro de la propia partida, con salud y puntaje intactos', sa)
    ctx.close()

    def partida_con(eq_literal, h='pedrito', sector='feria', **kw):
        d = dict(version=1, id=h, sector=sector, hp=80, lives=3, kills=70, score=11000,
                 elapsed=300, best=9, assist=False); d.update(kw)
        if eq_literal is not None:
            d['eq'] = eq_literal
        return {'18z.ramadas.v1.' + h: json.dumps(d)}

    # --- se guarda en el punto de control y vuelve tras recargar, tal cual
    for nombre, lit in ESTADOS.items():
        ctx, pr, fallos = en_ramadas()
        pr.evaluate("""probe(`(()=>{cancelAnimationFrame(frame);foes=[];p.inv=9999;
          p.eq=Object.assign(Equipo.nuevo(%s.tipo),%s);
          const antes=Equipo.guardable(p.eq);window.__antes=antes;
          // cruzar la primera puerta y despejar el grupo: ahi se toma el punto de control
          press('right');let n=0;
          while(n++<9000&&!(route.safe.index>=1&&!route.locked)){ if(route.locked){release('right');foes=[];reserve=[];}else press('right');
            if(p.eq){p.eq.pasos=%s.pasos;if(p.eq.municion!==undefined)p.eq.municion=%s.municion||0;p.eq.coccion=%s.coccion||0;p.eq.espera=%s.espera||0;}
            tick(); }
          release('right');})()`)""" % ((lit,)*6))
        g = pr.evaluate("JSON.parse(localStorage.getItem('18z.ramadas.v1.pedrito')).eq")
        esperado = pr.evaluate("window.__antes")
        # el reloj siguio corriendo entre el momento de fijar y el del punto de control: se compara tipo y que sea ENTERO acotado
        ok(g is not None and g['tipo']==esperado['tipo'] and g['v']==1,
           nombre+': el punto de control guarda el equipo', g)
        pr.reload(); pr.wait_for_selector('#title.ready')
        pr.tap('#cta'); pr.tap('#goBtn'); pr.wait_for_function("Arena.state.mode==='fight'")
        # La foto restituida es EXACTA; el equipo vivo ya corre (el juego sigue entre el «continuar» y esta
        # lectura), asi que solo se exige que el tiempo haya BAJADO desde la foto —nunca subido— y que
        # no sea un equipo nuevo de fabrica.
        vuelta = pr.evaluate("probe('[route.safe.eq,p.eq&&Equipo.guardable(p.eq)]')")
        foto, vivo = vuelta
        T0 = pr.evaluate("Equipo.TIPOS[%r].pasos" % g['tipo'])
        ok(foto == g and vivo is not None and vivo['tipo']==g['tipo'] and vivo['pasos']<=g['pasos']
           and g['pasos']-vivo['pasos']<=600 and (g['pasos']<T0) and vivo['pasos']<T0,
           nombre+': al recargar y continuar vuelve el MISMO equipo, sin rellenar', [g, vivo])
        if g['tipo']!='terremoto':
            tope = pr.evaluate("Equipo.TIPOS[%r].max||Equipo.TIPOS[%r].inicial" % (g['tipo'], g['tipo']))
            ok(vivo['municion']<=tope and (g['tipo']=='parrilla' or vivo['municion']==g['municion']),
               nombre+': la municion no se rellena por encima de lo guardado', [g, vivo])
        ctx.close()

    # --- arco sin equipo: no hay carga y no se inventa una
    ctx, pr, fallos = abrir('pedrito', partida_con(None, sector='feria'))
    pr.tap('#cta'); pr.tap('#goBtn'); pr.wait_for_function("Arena.state.mode==='fight'")
    ok(pr.evaluate("probe('p.eq')") is None, 'una partida sin equipo sigue siendo valida y arranca sin equipo')
    ctx.close()

    # --- partidas anteriores (sin campo eq) siguen validas; un eq imposible se descarta SIN tirar salud ni puntaje
    for nombre, eq in [('sin el campo eq', None),
                       ('con un equipo imposible', {'v':1,'tipo':'bazuca','municion':99,'pasos':900,'coccion':0,'espera':0}),
                       ('con basura en eq', 'hola'),
                       ('con eq de otra version', {'v':7,'tipo':'terremoto','pasos':10,'municion':0,'coccion':0,'espera':0})]:
        ctx, pr, fallos = abrir('pedrito', partida_con(eq, hp=64, score=12345, kills=71, lives=2))
        pr.tap('#cta'); pr.tap('#goBtn'); pr.wait_for_function("Arena.state.mode==='fight'")
        r = pr.evaluate("probe('[p.eq,p.hp,Math.round(score),kills,route.safe.lives]')")
        ok(r == [None, 64, 12345, 71, 2], 'partida '+nombre+': sin equipo, pero salud, puntaje, bajas y vidas intactos', r)
        ctx.close()

    # --- perder una vida restituye el equipo del punto de control: ni se rellena ni conserva lo gastado
    EQ4 = {'v':1,'tipo':'bazuca','municion':4,'pasos':900,'coccion':0,'espera':0}
    ctx, pr, fallos = abrir('pedrito', partida_con(EQ4, sector='feria', score=11000, lives=3))
    pr.evaluate("()=>{window.__c=[];const o=Firma.cut;Firma.cut=function(...a){window.__c.push(a[0]||'');return o.apply(this,a)}}")
    pr.tap('#cta'); pr.tap('#goBtn'); pr.wait_for_function("Arena.state.mode==='fight'")
    pr.evaluate("""probe(`(()=>{cancelAnimationFrame(frame);foes=[];p.inv=0;
      // gasta dos empanadas y luego muere
      p.eq.municion=2;p.eq.pasos=300;
      p.hp=0;tick();})()`)""")
    ok(pr.evaluate("probe('mode')")=='life','perder la vida abre la pantalla de continuar')
    sc_antes = pr.evaluate("probe('Math.round(route.safe.score)')")
    pr.tap('#retry'); pr.wait_for_function("Arena.state.mode==='fight'")
    rr = pr.evaluate("probe('[Equipo.guardable(p.eq),route.safe.lives,Math.round(score),Equipo.guardable(Equipo.restaurar(route.safe.eq))]')")
    ok(rr[0] is not None and rr[0]['municion']==4 and 860<=rr[0]['pasos']<=900 and rr[1]==2,
       'tras perder la vida vuelve el equipo del punto de control: 4 tiros, ni los 6 de fabrica ni los 2 que quedaban', rr)
    ok(rr[2]==sc_antes and pr.evaluate("window.__c.filter(x=>x==='win').length")==0,
       'y reintentar no cobra bono ni victoria adicionales', [rr[2], sc_antes])
    ctx.close()

    # --- no se transfiere a otro heroe: el guardado es por personaje
    ctx, pr, fallos = abrir('lamon', {**partida_con(None, 'lamon', sector='feria'), **partida_con(EQ4, 'pedrito', sector='feria')})
    pr.tap('#cta'); pr.tap('#goBtn'); pr.wait_for_function("Arena.state.mode==='fight'")
    ok(pr.evaluate("probe('[hero.id,p.eq]')") == ['lamon', None],
       'el equipo de Pedrito no pasa a La Mon: cada heroe lleva su propia carga')
    ctx.close()

    # --- cruzar el arco: la carga sale con su traspaso, bien formada, y los proyectiles en vuelo se desechan
    for nombre, lit in ESTADOS.items():
        ctx, pr, fallos = en_ramadas()
        r = pr.evaluate("""probe(`(()=>{cancelAnimationFrame(frame);foes=[];p.inv=9999;
          p.eq=Object.assign(Equipo.nuevo(%s.tipo),%s);
          route.safe.index=4;route.cam=4640;p.x=700;p.y=421;
          proy.push({tipo:'bazuca',x0:500,x:500,y:421,dir:1,edad:3,alt:48,vel:9,alc:440});     // uno en pleno vuelo
          let n=0;while(n++<400&&mode==='fight'){tick();}
          return {mode,carga:route.carga,semilla:semillaDeTraspaso(),proy:proy.length,expl:expl.length};})()`)""" % (lit, lit))
        ok(r['mode']=='result' and r['proy']==0 and r['expl']==0,
           nombre+': al dejar el nivel se desechan los proyectiles en vuelo', r)
        ok(r['carga'] is not None and r['carga']==r['semilla']['eq'] and r['semilla']['eq']['v']==1,
           nombre+': la carga viaja en la semilla del traspaso', r)
        ctx.close()
    ctx, pr, fallos = en_ramadas()
    r = pr.evaluate("""probe(`(()=>{cancelAnimationFrame(frame);foes=[];p.inv=9999;p.eq=null;
      route.safe.index=4;route.cam=4640;p.x=700;p.y=421;
      let n=0;while(n++<400&&mode==='fight'){tick();}
      return {mode,carga:route.carga,semilla:semillaDeTraspaso()};})()`)""")
    ok(r['mode']=='result' and r['carga'] is None and r['semilla']['eq'] is None,
       'arco sin equipo: no hay carga y el traspaso no inventa una', r)
    ctx.close()
    b.close()
ayuda.resumen("test-ramadas")
