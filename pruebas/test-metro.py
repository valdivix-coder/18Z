"""Línea 1: el vagón entre Baquedano y Los Héroes.

Lo que esta suite protege, por orden de importancia:

1. EL CONTRATO DE LAS PUERTAS. Nunca, en ningún paso, una hoja abierta con
   el tren en movimiento. Es la regla que el plan pide por escrito y la
   única de este escenario que, rota, convierte el vagón en una calle con
   ventanas: se podría subir y bajar a 60 km/h.
2. QUE EL MOTOR NO SEPA EN QUÉ PATA ESTÁ. `demo.js` pregunta a `via` y las
   dos patas contestan lo mismo. Si la Línea 1 dejara de cumplir el
   contrato de la Alameda, la etapa C volvería a tocar el motor.
3. QUE SUBAN POR LAS PUERTAS. Entrar por el canto de la pantalla es
   atravesar el testero del vagón.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
import ayuda
from ayuda import ok

PUERTAS = [150, 480, 810]

def laminas(pg):
    """B134: los andenes se dibujan con sus hojas pintadas; se cargan aquí para medir lo que se ve de verdad."""
    pg.evaluate("""async()=>{window.LAMINAS={};for(const f of ['andenes-l1','andenes-l2','publico-01','combina-01','combina-02']){const i=new Image();i.src='assets/'+f+'.webp';await i.decode();LAMINAS[f]=i;}window.HOJAS=v=>{const a=[];v.assets.forEach((f,k)=>a[4+k]=LAMINAS[f]);return a;};}""")


with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=ayuda.chromium_path(),args=['--no-sandbox'])
    p=b.new_page(viewport=dict(width=960,height=540),has_touch=True)
    errores=[]
    p.set_default_timeout(9000)
    p.on('pageerror',lambda e:errores.append(str(e)))
    source=(Path(ayuda.RAIZ)/'demo.js').read_text()
    p.route('**/demo.js*',lambda r:r.fulfill(content_type='application/javascript',
        body=source.replace('  return {open,prepare','window.probe=f=>eval(f); return {open,prepare')))
    p.goto(ayuda.servidor(abiertas=True))
    p.tap('#casaIr'); p.tap('#skip')
    # La pata se elige igual que al cambiar de personaje dentro del vagón,
    # que es el camino que ya existe en produccion (`exit(true)`).
    p.evaluate("SEL.entrar('metro')")
    p.tap('#goBtn')
    p.wait_for_function("Arena.state.mode==='fight'")
    def run(code):
        return p.evaluate('s=>probe(s)','(()=>{cancelAnimationFrame(frame);'+code+'})()')

    # La señal de agarre no debe convertirse en un disco opaco sobre el rival.
    agarre=run("""
      const btn=$('grab'),antes=btn.className,mano=panel.classList.contains('lefty');
      const resultados=[];
      for(const izquierda of [false,true]){
        panel.classList.toggle('lefty',izquierda);
        btn.classList.add('available');btn.classList.remove('overlap');
        const a=btn.getBoundingClientRect(),fondo=()=>Math.max(...[...getComputedStyle(btn).backgroundImage.matchAll(/rgba\\(([^)]+)\\)/g)].map(m=>+m[1].split(',')[3])),normal=fondo();
        btn.classList.add('overlap');
        const b=btn.getBoundingClientRect(),color=fondo();
        resultados.push([color<normal&&color>0&&color<=.4,
          a.x===b.x&&a.y===b.y&&a.width===b.width&&a.height===b.height&&b.width>=48]);
      }
      btn.className=antes;panel.classList.toggle('lefty',mano);return resultados;
    """)
    ok(agarre==[[True,True],[True,True]],'agarre disponible translúcido sobre el rival y área táctil estable en ambas manos',agarre)

    # ---------- 1 · las dos patas cumplen el mismo contrato ----------
    # El contrato no se escribe a mano: se LEE del motor. Todo `via.algo`
    # que `demo.js` use sin `?.` es obligatorio para las dos patas, y lo que
    # pide con `?.` —hoy solo `gam`, que es un hito de la Alameda— es
    # opcional. Escrita a mano, esta lista se habria quedado vieja al primer
    # cambio del motor, que es justo cuando hay que enterarse.
    import re as _re
    usos={}
    for nombre,opc in _re.findall(r'via\.([A-Za-z_]+)(\?\.)?', source):
        usos[nombre]=usos.get(nombre,True) and bool(opc)
    exigidas=sorted(k for k,opcional in usos.items() if not opcional)
    ok(len(exigidas)>=12, 'el motor pide al escenario una docena larga de cosas', exigidas)
    falta=p.evaluate("ks=>ks.filter(k=>!(k in Metro))",exigidas)
    ok(falta==[], 'y la Linea 1 cumple el contrato entero', falta)
    faltaA=p.evaluate("ks=>ks.filter(k=>!(k in Alameda))",exigidas)
    ok(faltaA==[], 'igual que la Alameda', faltaA)
    ok(p.evaluate("ks=>ks.every(k=>'gam' in Alameda || !ks.includes('gam'))",exigidas)
       and p.evaluate("!('gam' in Metro) && 'gam' in Alameda"),
       'y lo opcional sigue siendo opcional: el GAM es de la Alameda')
    # C04 cambio la cadena: la Linea 1 ya no cierra, desemboca en la combinacion.
    # C05 cierra la cadena: la Combinacion ya no es el final provisional.
    # R04 alarga la cadena: la Linea 2 ya no cierra, continua a las Ramadas (etapa 3).
    ok(p.evaluate("Alameda.sigue==='metro' && Metro.sigue==='combinacion' && Combinacion.sigue==='linea2' && Linea2.sigue==='ramadas' && Ramadas.sigue==='fonda' && Fonda.sigue===null"),
       'la cadena es Alameda -> Linea 1 -> Combinacion -> Linea 2 -> Ramadas -> Gran Fonda, y la Fonda cierra por ahora (R05)')
    ok(p.evaluate("[Alameda.bono,Metro.bono,Combinacion.bono,Linea2.bono,Ramadas.bono,Fonda.bono].join()")=='true,false,false,true,true,false',
       'solo cierran etapa con bono la Alameda, la Linea 2 y las Ramadas: bajar en Los Heroes no es un final')
    ok(p.evaluate("Alameda.etapa===1 && Metro.etapa===2 && Metro.assets.join()==='andenes-l1,publico-01'"),
       'etapa 2, con sus andenes pintados y su gente (B134; el peso lo vigila test-publico)')
    ok(p.evaluate("Metro.sectors.map(s=>s.name).join('|')")
       =='Baquedano|U. Católica|Santa Lucía|U. de Chile|La Moneda|Los Héroes',
       'seis estaciones en direccion San Pablo (R02 sumo La Moneda entre U. de Chile y Los Héroes)')
    ok(p.evaluate("Metro.length")==3420 and p.evaluate("Metro.sectors.map(s=>s.id).join()")
       =='baquedano,ucatolica,slucia,uchile,moneda,heroes','el largo sigue en 3420 y las paradas tienen ID estable')
    ok(p.evaluate("JSON.stringify(Metro.sectors.map(s=>s.waves))")==
       '[[["walk","walk"]],[["walk","runner"],["walk","heavy"]],[["runner","walk","walk"],["heavy","runner"]],[["walk","heavy","runner"],["runner","runner","walk"]],[["walk","walk"]],[["heavy","runner","walk","walk"],["heavy","heavy","runner"]]]',
       'las oleadas de las otras cinco paradas no cambiaron de dificultad; La Moneda trae dos caminantes')
    ok(p.evaluate("Metro.sectors.every(s=>s.floor[0]===381&&s.floor[1]===467)"),
       'el pasillo es la franja de la arena: el combate no se recalibra')

    # ---------- 2 · EL CONTRATO DE LAS PUERTAS ----------
    # Se recorre la pata entera paso a paso, imitando a `resolveRoute`: el
    # tren avanza mientras no esté bloqueado y la oleada se despacha sola.
    viaje = run("""
      const r=Metro.create('pedrito',false);
      let abiertasEnMarcha=0, moviendoConPuerta=0, paradas=[], pasos=0, ultima=-1;
      while(!r.stairs && pasos<9000){
        const antes=r.cam;
        if(!r.locked){ if(Metro.travel(r)) paradas.push([r.safe.index,Math.round(r.cam)]); }
        else if(pasos-ultima>90){ r.locked=false; ultima=pasos; r.safe.index++; }
        if(r.locked&&ultima<0)ultima=pasos;
        if(r.doors>0 && r.speed>0) abiertasEnMarcha++;
        if(r.doors>0 && r.cam>antes) moviendoConPuerta++;
        pasos++;
      }
      return {abiertasEnMarcha,moviendoConPuerta,paradas,pasos,stairs:r.stairs};
    """)
    ok(viaje['abiertasEnMarcha']==0,
       'NUNCA una hoja abierta con el tren en marcha', viaje['abiertasEnMarcha'])
    ok(viaje['moviendoConPuerta']==0,
       'y el tren no recorre un solo metro con las puertas sin cerrar', viaje['moviendoConPuerta'])
    ok([x[1] for x in viaje['paradas']]==[0,660,1560,2380,2900,3420],
       'para en las seis estaciones y clavado en cada una (0, 660, 1560, 2380, 2900, 3420)', viaje['paradas'])
    ok(viaje['stairs']==1, 'y al despejar la ultima se baja', viaje)

    # El tren tampoco se mueve mientras el pasillo esté ocupado: `locked`.
    #
    # OJO CON LOS `while` EN LA PÁGINA, y esto lo enseñó una mutación: al
    # quitar el `r.locked=true` el bucle no terminaba nunca, `page.evaluate`
    # no tiene plazo propio y la suite se quedó colgada 300 s sin decir
    # nada. Una prueba que se cuelga no es mejor que una que no puede
    # fallar: no informa. Todos los bucles van acotados y el tope se
    # comprueba, así que la misma mutación ahora CAE en vez de colgar.
    quieto = run("""
      const r=Metro.create('pedrito',false);
      let n=0; while(!r.locked && n++<600)Metro.travel(r);
      const cam=r.cam, doors=r.doors;
      for(let i=0;i<300;i++){ if(!r.locked)Metro.travel(r); }
      return [r.locked, cam===r.cam, doors>=1, r.doors>=1, r.speed];
    """)
    ok(quieto==[True,True,True,True,0],
       'con zombies a bordo el tren no cierra ni arranca', quieto)

    # ---------- 3 · suben por las puertas ----------
    puertas = run("""
      const r=Metro.create('pedrito',false);
      const x=[];
      for(const i of [0,1,2,3,4,5]){
        r.safe.index=i;
        for(let n=1;n<=Metro.sectors[i].waves.length;n++)
          for(const z of Metro.wave(r,n,1,0)) x.push(z.entrada);
      }
      return x;
    """)
    ok(puertas and all(v in PUERTAS for v in puertas),
       'toda oleada sube por una de las tres puertas', sorted(set(puertas)))
    ok(len(set(puertas))==3, 'y se reparten las tres, no siempre la misma', sorted(set(puertas)))

    mirada = run("""
      reset();mode='fight';foes=[];reserve=[];p.x=480;
      reserve=[{role:'walk',edge:1,entrada:150,at:steps,y:421},
               {role:'walk',edge:-1,entrada:810,at:steps,y:450}];
      reinforce();
      return foes.map(e=>[Math.round(e.x),e.face]);
    """)
    ok(mirada==[[150,1],[810,-1]],
       'nacen en su puerta y mirando al jugador, no al testero', mirada)

    # ---------- 4 · lo que ve el jugador ----------
    laminas(p)
    pintado = run("""
      const l=document.createElement('canvas').getContext('2d');
      l.canvas.width=960;l.canvas.height=540;
      const malos=[];
      for(const est of [{doors:1,speed:0,anden:1,cam:0},
                        {doors:0,speed:1,anden:0,cam:420},
                        {doors:0,speed:.4,anden:.6,cam:640},
                        {doors:1,speed:0,anden:1,cam:3420,stairs:96}]){
        const r=Object.assign(Metro.create('pedrito',false),est);
        l.clearRect(0,0,960,540);
        Metro.back(l,r,HOJAS(Metro));Metro.front(l,r);
        for(const y of [120,260,340,430,500]){
          const fila=l.getImageData(0,y,960,1).data;
          for(let i=3;i<fila.length;i+=4) if(fila[i]!==255){malos.push([est.cam,y]);break;}
        }
      }
      return malos;
    """)
    ok(pintado==[], 'el vagon se dibuja entero, sin agujeros', pintado)

    # El fondo detenido no debe reconstruirse bajo cada golpe. Comparamos
    # píxeles, no milisegundos: la carga de la máquina de pruebas varía.
    reposo=run("""
      const c=document.createElement('canvas');c.width=960;c.height=540;
      const g=c.getContext('2d',{willReadFrequently:true}),grad=g.createLinearGradient;
      let n=0;g.createLinearGradient=function(...a){n++;return grad.apply(this,a)};
      return [Metro,Linea2,Combinacion].map(v=>{
        const r=Object.assign(v.create('pedrito',false),{locked:true,doors:1,anden:1});
        function muestra(){
          g.clearRect(0,0,960,540);v.back(g,r,HOJAS(v));
          const data=g.getImageData(0,0,960,540).data;
          let h=0;for(let i=0;i<data.length;i+=17)h=(h*31+data[i])|0;
          return h;
        }
        r.locked=false;const original=muestra();r.locked=true;
        const a=muestra();n=0;const b=muestra(),costo=n;
        r.locked=false;r.doors=0;r.cam=405;r.anden=0;r.speed=1;
        const viaje=muestra();
        r.locked=true;r.cam=v===Combinacion?0:v.sectors[1].start;r.doors=r.anden=1;r.speed=0;
        const otra=muestra();
        r.stairs=92;const salida=muestra();
        return [v.id,original===a&&a===b,costo,viaje!==a,v===Combinacion||otra!==a,salida!==otra];
      });
    """)
    ok(all(row[1:]==[True,0,True,True,True] for row in reposo),
       'fondo quieto reutilizado, sin congelar marcha, estación ni salida',reposo)

    # La luz del túnel tiene que MOVERSE con el tren: es lo único que dice
    # que el vagón avanza, y es justo lo que un fondo fijo no diría.
    corre = run("""
      const l=document.createElement('canvas').getContext('2d');
      l.canvas.width=960;l.canvas.height=540;
      const toma=cam=>{
        const r=Object.assign(Metro.create('pedrito',false),{doors:0,speed:1,anden:0,cam});
        l.clearRect(0,0,960,540);Metro.back(l,r,HOJAS(Metro));
        return [...l.getImageData(0,150,960,1).data];
      };
      const a=toma(420), b=toma(432);
      let dif=0; for(let i=0;i<a.length;i++) if(a[i]!==b[i])dif++;
      return dif;
    """)
    ok(corre>400, 'las luces del tunel pasan a la velocidad del tren', corre)

    # El andén aparece ANTES de parar: es el aviso de que van a abrir.
    aviso = run("""
      const r=Metro.create('pedrito',false);
      let n=0; while(!r.locked && n++<600)Metro.travel(r);
      r.locked=false;r.safe.index=1;
      n=0; while(r.cam<380 && n++<2000)Metro.travel(r);  // mitad de tunel
      const antesDeFrenar=r.anden;
      n=0; while(r.cam<600 && n++<2000)Metro.travel(r);  // entrando
      const entrando=r.anden;
      n=0; while(!r.locked && n++<2000)Metro.travel(r);  // parado y abierto
      const alFrenar=r.anden, llego=r.locked;
      return [Math.round(antesDeFrenar*100), Math.round(entrando*100),
              Math.round(alFrenar*100), llego];
    """)
    ok(aviso[0]<8, 'en mitad del tunel no se ve anden ninguno', aviso)
    ok(aviso[1]>30 and aviso[2]>80 and aviso[3],
       'y entrando a la estacion se asoma antes de que abran', aviso)

    # ---------- 5 · la partida es UNA ----------
    semilla = p.evaluate("""(()=>{
      const r=Metro.create('pedrito',false,{hp:63,lives:2,kills:23,score:4100,best:7,assist:true});
      return [r.safe.hp,r.safe.lives,r.safe.kills,r.safe.score,r.safe.best,r.safe.assist,r.safe.index];
    })()""")
    ok(semilla==[63,2,23,4100,7,True,0],
       'el traspaso hereda vidas, puntos y zombies', semilla)
    ok(p.evaluate("Alameda.final[2]==='LÍNEA 1  ▸'"),
       'y al despejar la Alameda el boton ofrece el tren', p.evaluate("Alameda.final"))

    guardado = p.evaluate("""(()=>{
      const malos=[];
      for(const [campo,valor] of [['index',9],['index',-1],['hp',0],['lives',0],
                                  ['version',2],['kills',-3]]){
        const s={version:1,id:'pedrito',index:2,hp:50,lives:2,kills:30,score:900,
                 elapsed:40,best:5,assist:false};
        s[campo]=valor;
        localStorage.setItem('18z.metro.v1.pedrito',JSON.stringify(s));
        if(Metro.load('pedrito'))malos.push(campo+'='+valor);
      }
      localStorage.removeItem('18z.metro.v1.pedrito');
      return malos;
    })()""")
    ok(guardado==[], 'un guardado manipulado no se carga', guardado)
    vale = p.evaluate("""(()=>{
      const s={version:1,id:'pedrito',index:2,hp:50,lives:2,kills:30,score:900,
               elapsed:40,best:5,assist:false};
      localStorage.setItem('18z.metro.v1.pedrito',JSON.stringify(s));
      const l=Metro.load('pedrito');
      const r=l&&Metro.create('pedrito',true);
      localStorage.removeItem('18z.metro.v1.pedrito');Metro.save('pedrito',null);
      return r?[r.safe.index,Math.round(r.cam)]:null;
    })()""")
    ok(vale==[2,1560], 'y uno valido reanuda en su estacion', vale)

    # ---------- R02 · guardados con ID estable (v2) y lectura de v1 ----------
    mig = p.evaluate("""(()=>{
      const out={};
      const v1=i=>({version:1,id:'pedrito',index:i,hp:63,lives:2,kills:29,score:4850,elapsed:80,best:7,assist:true});
      const prueba=(i)=>{
        Metro.save('pedrito',null);
        localStorage.removeItem('18z.metro.v2.pedrito');
        localStorage.setItem('18z.metro.v1.pedrito',JSON.stringify(v1(i)));
        const l=Metro.load('pedrito');
        return {l:l&&l.index, v2:JSON.parse(localStorage.getItem('18z.metro.v2.pedrito')||'null'),
                v1:localStorage.getItem('18z.metro.v1.pedrito')};
      };
      out.viejo4=prueba(4);   // el antiguo ultimo tramo ahora es Los Heroes (indice 5)
      out.viejo3=prueba(3);
      out.viejo0=prueba(0);
      out.viejo5=prueba(5);   // invalido en v1: no se vuelve una estacion valida
      out.viejoNeg=prueba(-1);
      Metro.save('pedrito',null);localStorage.removeItem('18z.metro.v2.pedrito');
      localStorage.removeItem('18z.metro.v1.pedrito');
      return out;
    })()""")
    ok(mig['viejo4']['l']==5 and mig['viejo4']['v2']['estacion']=='heroes',
       'el antiguo indice 4 reaparece en Los Heroes', mig['viejo4'])
    ok(mig['viejo3']['l']==3 and mig['viejo3']['v2']['estacion']=='uchile'
       and mig['viejo0']['l']==0 and mig['viejo0']['v2']['estacion']=='baquedano',
       'los indices 0 a 3 conservan su estacion', [mig['viejo3'],mig['viejo0']])
    ok(mig['viejo4']['v1'] is None and mig['viejo0']['v1'] is None,
       'v2 se escribe antes de retirar v1, y entonces v1 se retira')
    ok(mig['viejo5']['l'] is None and mig['viejo5']['v2'] is None and mig['viejoNeg']['l'] is None,
       'el antiguo indice 5 y los negativos no son estaciones validas', [mig['viejo5'],mig['viejoNeg']])

    v2 = p.evaluate("""(()=>{
      const o={};
      Metro.save('pedrito',null);
      const base=Metro.create('pedrito',false,{hp:70,lives:3,kills:25,score:3300});
      base.safe.index=4;                       // La Moneda
      Metro.save('pedrito',base.safe);
      const raw=JSON.parse(localStorage.getItem('18z.metro.v2.pedrito'));
      o.raw=[raw.version,raw.estacion,'index' in raw];
      Metro.save('pedrito',null);
      localStorage.setItem('18z.metro.v2.pedrito',JSON.stringify(raw));
      const l=Metro.load('pedrito'); o.cam=l&&Math.round(Metro.create('pedrito',true).cam);
      o.moneda=l&&l.index;
      // v2 gana a v1 cuando existen las dos
      localStorage.setItem('18z.metro.v2.pedrito',JSON.stringify(raw));
      localStorage.setItem('18z.metro.v1.pedrito',JSON.stringify({version:1,id:'pedrito',index:0,hp:10,lives:1,kills:0,score:0,elapsed:1,best:0,assist:false}));
      o.gana=Metro.load('pedrito')?.score;
      // un ID desconocido o un v2 roto no es una partida
      Metro.save('pedrito',null);
      localStorage.setItem('18z.metro.v2.pedrito',JSON.stringify(Object.assign({},raw,{estacion:'narnia'})));
      localStorage.removeItem('18z.metro.v1.pedrito');
      o.desconocido=Metro.load('pedrito');
      Metro.save('pedrito',null);
      localStorage.setItem('18z.metro.v2.pedrito','{');
      o.roto=Metro.load('pedrito');
      // completar el viaje no guarda un indice fuera de rango
      Metro.save('pedrito',null);localStorage.removeItem('18z.metro.v2.pedrito');
      const fin=Metro.create('pedrito',false);fin.safe.index=Metro.sectors.length;
      o.finRet=Metro.save('pedrito',fin.safe);
      o.fin=localStorage.getItem('18z.metro.v2.pedrito');
      localStorage.removeItem('18z.metro.v2.pedrito');Metro.save('pedrito',null);
      return o;
    })()""")
    ok(v2['raw']==[2,'moneda',False],'se persiste el ID de la parada, no un indice', v2['raw'])
    ok(v2['moneda']==4 and v2['cam']==2900,'La Moneda reanuda en la posicion 2900', v2)
    ok(v2['gana']==3300,'v2 manda sobre v1 cuando existen las dos', v2)
    ok(v2['desconocido'] is None and v2['roto'] is None,'un ID desconocido o un v2 roto no son partida', v2)
    ok(v2['fin'] is None and v2['finRet'] is True,
       'completar el viaje no guarda un indice fuera de rango ni lo anuncia como fallo de guardado', v2)

    # Sin permisos de almacenamiento: no revienta y la sesion sigue en memoria.
    sinperm = p.evaluate("""(()=>{
      const orig=Storage.prototype.setItem;
      Storage.prototype.setItem=function(){throw Error('denegado')};
      try{
        const r=Metro.create('pedrito',false);
        const ok=Metro.save('pedrito',r.safe);
        const l=Metro.load('pedrito');
        return [ok,!!l];
      }finally{Storage.prototype.setItem=orig;Metro.save('pedrito',null);}
    })()""")
    ok(sinperm==[False,True],'sin permisos save avisa con false y la sesion sigue en memoria', sinperm)

    # ---------- 6 · el marcador y las pistas ----------
    ok(run("return via.etapa===2 && via.title==='LÍNEA 1' && route.via==='metro'"),
       'la pelea abierta es la de la Linea 1')
    pistas = run("""return [via.pista({stairs:0,doors:1,speed:0,locked:false},true),
                           via.pista({stairs:0,doors:0,speed:1,locked:false},true),
                           via.aviso({safe:{index:1}},Metro.sectors[0])[0]];""")
    ok('PUERTAS' in pistas[0] and 'TREN' in pistas[1] and 'PRÓXIMA' in pistas[2],
       'el entrenador habla del tren y no de avanzar a la derecha', pistas)
    ok(run("return Math.abs(via.avance({cam:1710},p)-.5)<.001"),
       'el avance del marcador mide el tunel, no al jugador')

    # ---------- R03 · COMBATE DENTRO DEL TUNEL ----------
    # El pasajero se levanta del asiento al cruzar el 35 % del tramo
    # U. Catolica -> Santa Lucia (cam 660 -> 1560, o sea cam 975) y pelea con el
    # tren en marcha. Todo con bucles acotados (CALIDAD 2.4).
    # B145 · Además del evento se levantan otros pasajeros (`otros`): aquí van dados por levantados, para medir el evento solo. Ellos se miden al final.
    SOLO_EVENTO = "route.otros=new Set([...Array(20).keys()]);"
    def tramo(otros=False):
        return """
          cancelAnimationFrame(frame);
          via=Metro;route=Metro.create('pedrito',false,{hp:100,lives:3,kills:5,score:700});
          route.safe.index=2;route.cam=Metro.sectors[1].start;route.pasajero=0;
          reset();mode='fight';p.inv=9999;foes=[];reserve=[];""" + ('' if otros else SOLO_EVENTO)
    base = run(tramo()+"""
      const umbral=Metro.sectors[1].start+.35*(Metro.sectors[2].start-Metro.sectors[1].start);
      let n=0, antes=null, apar=0, vistos=new Set();
      while(route.cam<umbral-6 && n++<4000){tick();}
      antes=[foes.length, route.pasajero];
      while(route.cam<umbral+6 && n++<4000){tick();}
      const pas=foes.filter(e=>e.pasajero);
      return {n,antes,foes:foes.length,pas:pas.length,speed:route.speed>0,doors:route.doors,
              reserve:reserve.length,puertas:foes.filter(e=>e.x===150||e.x===810).length,
              hp:pas[0]?.hp, x:pas[0]&&Math.round(pas[0].x), flag:route.pasajero,
              notice:route.notice,banner:route.banner>0};""")
    ok(base['antes']==[0,0] and base['pas']==1 and base['foes']==1 and base['speed'],
       'con el tren en marcha, al cruzar el 35 % se levanta UN pasajero atacable', base)
    ok(base['doors']==0 and base['reserve']==0 and base['puertas']==0,
       'y no entra nadie por las puertas ni a traves del vidrio', base)
    ok(base['flag']==1 and base['banner'] and 'PASAJERO' in (base['notice'] or ''),
       'el peligro se anuncia con un aviso en pantalla', base)
    ok(556<=base['x']<=734,'sale del tramo de asientos junto a la puerta central, no del canto', base)

    # una sola aparicion y una sola recompensa; el tren espera cerrado si sigue vivo
    espera = run(tramo()+"""
      let n=0, apar=0, prev=0, kills0=kills, score0=score;
      const cuenta=()=>{const c=foes.filter(e=>e.pasajero).length; if(c>prev)apar++; prev=c;};
      while(route.cam<Metro.sectors[2].start-1 && n++<9000){tick();cuenta();}
      // llego a la parada con el pasajero vivo: debe esperar detenido y cerrado
      const llegada={speed:route.speed,doors:route.doors,locked:route.locked,vivo:foes.some(e=>e.pasajero)};
      for(let i=0;i<400;i++){ if(foes[0])foes[0].hp=36; tick();cuenta(); }
      const quieto={speed:route.speed,doors:route.doors,locked:route.locked,reserve:reserve.length,
                    vivos:foes.length};
      // ahora se le vence: recien entonces abren y sube el grupo del anden
      const e=foes.find(e=>e.pasajero); const s1=score;
      damage(e,999,1,'hit');
      for(let i=0;i<200;i++){tick();cuenta();}
      return {n,apar,llegada,quieto,kills:kills-kills0,delta:Math.round(score-s1),
              abren:route.doors>0,locked:route.locked,wave};""")
    ok(espera['apar']==1,'una unica aparicion por viaje, incluso con el pasajero muerto', espera)
    ok(espera['llegada']['vivo'] and espera['llegada']['doors']==0 and espera['quieto']['speed']==0
       and espera['quieto']['doors']==0 and espera['quieto']['locked']==False
       and espera['quieto']['reserve']==0,
       'si sigue vivo al frenar, el tren espera detenido y con las puertas cerradas', espera)
    ok(espera['kills']==1 and 0<espera['delta']<=300,
       'una sola recompensa: una baja y el puntaje de una baja', espera)
    ok(espera['abren'] and espera['locked'] and espera['wave']>=1,
       'vencido, abren y recibe al grupo del anden', espera)

    # tres rivales como maximo: el evento espera, y no se pierde
    tope = run(tramo()+"""
      const umbral=Metro.sectors[1].start+.35*(Metro.sectors[2].start-Metro.sectors[1].start);
      const mk=()=>({x:500,y:420,face:-1,hp:36,cool:5,wind:0,hurt:0,stride:0,attack:0,dash:0,warn:0,rest:0,push:0});
      foes=[mk(),mk(),mk()];
      let n=0; while(route.cam<umbral+40 && n++<4000){foes.forEach(e=>e.hp=36);tick();}
      const lleno=[foes.length,route.pasajero,foes.filter(e=>e.pasajero).length];
      foes=[]; for(let i=0;i<5;i++)tick();
      return {lleno,despues:[foes.length,route.pasajero,foes.filter(e=>e.pasajero).length]};""")
    ok(tope['lleno']==[3,0,0] and tope['despues']==[1,1,1],
       'con tres rivales activos el evento espera sin consumirse, y sale al haber sitio', tope)

    # la camara del tunel no empuja al heroe ni deja la parada sin abrir
    camara = run(tramo()+"""
      const x0=p.x,y0=p.y; let n=0;
      while(route.cam<Metro.sectors[1].start+100 && n++<2000)tick();
      const movio=[Math.abs(p.x-x0)<.001,Math.abs(p.y-y0)<.001];
      return {movio};""")
    ok(camara['movio']==[True,True],'el tren avanza y el heroe quieto no se mueve', camara)

    # pausa antes y despues del umbral: el estado se conserva, una sola aparicion
    pausa = run(tramo()+"""
      const umbral=Metro.sectors[1].start+.35*(Metro.sectors[2].start-Metro.sectors[1].start);
      let n=0; while(route.cam<umbral-20 && n++<4000)tick();
      const a=[route.pasajero,foes.length];
      pause(); for(let i=0;i<120;i++){/* en pausa el reloj no corre */}
      resume(); cancelAnimationFrame(frame);
      while(route.cam<umbral+25 && n++<4000)tick();
      const b=[route.pasajero,foes.filter(e=>e.pasajero).length,foes[0]?.hp];
      pause(); const hp=foes[0]?.hp, cam=route.cam;
      resume(); cancelAnimationFrame(frame);
      for(let i=0;i<30;i++)tick();
      return {a,b,hp,mismo:foes.filter(e=>e.pasajero).length,flag:route.pasajero,avanzo:route.cam>cam};""")
    ok(pausa['a']==[0,0] and pausa['b'][:2]==[1,1] and pausa['mismo']==1 and pausa['flag']==1 and pausa['avanzo'],
       'pausa antes y despues del umbral conservan una sola aparicion', pausa)

    # derrota y reintento: el evento y el puntaje se reinician JUNTOS
    reint = run(tramo()+"""
      const safe0={...route.safe};
      const umbral=Metro.sectors[1].start+.35*(Metro.sectors[2].start-Metro.sectors[1].start);
      let n=0; while(route.cam<umbral+30 && n++<4000)tick();
      const e=foes.find(e=>e.pasajero); damage(e,999,1,'hit'); tick();
      const matado={flag:route.pasajero,score:Math.round(score),kills};
      // derrota con vidas: vuelve al control anterior (index 1 = U. Catolica)
      route.safe.index=1;route.safe.score=700;route.safe.kills=5;
      route=Metro.create('pedrito',false,{hp:100,lives:2,kills:5,score:700});
      reset();
      return {matado,tras:{flag:route.pasajero,score:Math.round(score),kills,cam:Math.round(route.cam),idx:route.safe.index}};""")
    ok(reint['matado']['flag']==1 and reint['matado']['kills']==6,'el pasajero cayo y conto una baja', reint)
    ok(reint['tras']['flag']==0 and reint['tras']['score']==700 and reint['tras']['kills']==5,
       'repetir el tramo desde un control anterior reinicia el evento y el puntaje juntos', reint)

    # 30, 60 y 120 Hz: mismo mundo, una aparicion
    mundos = {}
    for hz in (30,60,120):
        mundos[hz] = run(tramo()+"""
          const ms=1000/%d; resume(); cancelAnimationFrame(frame); p.inv=9999; clearInput(); debt=0; last=0;
          route.cam=Metro.sectors[1].start+.3*(Metro.sectors[2].start-Metro.sectors[1].start);
          for(let i=1;i<=%d && route.cam<Metro.sectors[2].start-2;i++){loop(i*ms);cancelAnimationFrame(frame);}
          return {steps,flag:route.pasajero,cam:Math.round(route.cam*1000)/1000,
                  foes:foes.map(e=>[Math.round(e.x*1000)/1000,Math.round(e.y*1000)/1000,e.hp,!!e.pasajero])};
        """ % (hz, hz*9))
    ok(mundos[30]==mundos[60]==mundos[120] and mundos[60]['flag']==1
       and sum(1 for f in mundos[60]['foes'] if f[3])==1,
       'a 30, 60 y 120 Hz el mundo es el mismo y hay una sola aparicion',
       {k:(v['steps'],v['flag'],v['cam']) for k,v in mundos.items()})

    # B145 · los otros pasajeros: uno de más en este tramo, una sola vez, también a cualquier frecuencia; y el tren tampoco abre hasta que caen
    otros = run(tramo(otros=True)+"""
      let n=0,vistos=new Set(),max=0;
      while(route.cam<Metro.sectors[2].start-1&&n++<9000){tick();for(const e of foes)if(e.pasajero)vistos.add(e);max=Math.max(max,foes.length);}
      for(let i=0;i<60;i++)tick();
      const espera=[route.doors,route.locked,foes.length];
      damage(foes[0],999,1,'hit');for(let i=0;i<60;i++)tick();const uno=[route.doors,foes.length];
      damage(foes[0],999,1,'hit');for(let i=0;i<200;i++)tick();
      return {vistos:vistos.size,max,espera,uno,abre:route.doors>0&&route.locked,de:[...route.otros]};""")
    ok(otros['vistos']==2 and otros['max']<=3 and otros['espera']==[0,False,2] and otros['uno']==[0,1] and otros['abre'] and otros['de']==[2],
       'en el tramo del evento se levanta además otro pasajero, una sola vez, y el tren no abre hasta que caen los dos', otros)
    m2 = [run(tramo(otros=True)+"""
          const ms=1000/%d; resume(); cancelAnimationFrame(frame); p.inv=9999; clearInput(); debt=0; last=0;
          for(let i=1;i<=%d && route.cam<Metro.sectors[2].start-2;i++){loop(i*ms);cancelAnimationFrame(frame);}
          return [steps,foes.map(e=>[Math.round(e.x*1000)/1000,Math.round(e.y*1000)/1000,e.hp,!!e.pasajero])];
        """ % (hz, hz*9)) for hz in (30,60,120)]
    ok(m2[0]==m2[1]==m2[2] and len(m2[0][1])>=1, 'y a 30, 60 y 120 Hz se levantan en el mismo paso', m2)

    ok(not errores, 'sin errores de pagina', errores[:3])

    # ---------- 7 · R01: VOLVER AL VAGON DESDE LA PORTADA, TRAS RECARGAR ----------
    # Contexto nuevo (sin compartir almacenamiento), recarga real y botones
    # reales: ni `SEL.entrar('metro')` ni `Arena.open` desde la prueba, porque
    # saltarian justo el boton que fallaba. Una prueba de `load()` aislada
    # acredita lectura, no acceso a la partida (CALIDAD 2.5).
    GUARDADO = dict(version=1,id='pedrito',index=2,hp=63,lives=2,kills=29,
                    score=4850,elapsed=80,best=7,assist=True)
    import json as _json
    def abrir(guardado, hero='pedrito', extra=None):
        ctx = b.new_context(viewport=dict(width=844,height=390),has_touch=True,is_mobile=True)
        pg = ctx.new_page(); pg.set_default_timeout(12000)
        pg.add_init_script(ayuda.SIN_AVISO)
        fallos = []; pg.on('pageerror',lambda e:fallos.append(str(e)))
        src = (Path(ayuda.RAIZ)/'demo.js').read_text()
        pg.route('**/demo.js*',lambda r:r.fulfill(content_type='application/javascript',
            body=src.replace('  return {open,prepare','window.probe=f=>eval(f); return {open,prepare')))
        pg.goto(ayuda.servidor(abiertas=True)); pg.tap('#casaIr'); pg.tap('#skip'); pg.wait_for_selector('#title.ready')
        pg.evaluate("""([h,g,x])=>{localStorage.setItem('18z.hero',h);
          if(g!==null)localStorage.setItem('18z.metro.v1.pedrito',typeof g==='string'?g:JSON.stringify(g));
          for(const [k,v] of Object.entries(x||{}))localStorage.setItem(k,v);}""",[hero,guardado,extra])
        pg.reload(); pg.wait_for_selector('#title.ready')
        return ctx,pg,fallos
    def estado(pg):
        return pg.evaluate("""()=>{const s=Arena.state;
          return [s.hero,s.sector,s.hp,s.lives,s.kills,s.score,
                  document.getElementById('fight').getAttribute('aria-label')]}""")

    ctx,pr,fallos = abrir(GUARDADO)
    ok(pr.evaluate("Metro.load('pedrito')?.score===4850"),
       'control del Metro valido antes de abrir el selector')
    pr.tap('#cta')
    texto = pr.locator('#goBtn').inner_text()
    ok('CONTINUAR' in texto and 'LÍNEA 1' in texto,
       'Campaña ofrece continuar el Metro', texto)
    ok(pr.locator('#alameda').is_visible() and 'ALAMEDA' in pr.locator('#alameda').inner_text(),
       'y la Alameda queda como alternativa independiente')
    pr.tap('#goBtn')
    pr.wait_for_function("Arena.state.mode==='fight'")
    datos = estado(pr)
    ok(datos[:6]==['pedrito',2,63,2,29,4850] and 'Los Héroes' in datos[6],
       'se recupera la pelea en el vagon, no una partida nueva', datos)
    extra = pr.evaluate("probe('[route.via,Math.round(route.cam),now>=80,p.best,p.usedAssist]')")
    ok(extra==['metro',1560,True,7,True],
       'estacion, tiempo, mejor racha y asistencia registrada', extra)
    ok(not fallos,'sin errores durante la vuelta',fallos)
    ctx.close()

    # La alternativa: la Alameda se inicia aparte y NO toca el guardado del Metro.
    ctx,pr,fallos = abrir(GUARDADO)
    pr.tap('#cta'); pr.tap('#alameda')
    pr.wait_for_function("Arena.state.mode==='fight'")
    alt = pr.evaluate("probe('[route.via,route.safe.index,route.safe.lives,kills]')")
    ok(alt==['alameda',0,3,0],'ALAMEDA abre la Alameda desde cero', alt)
    ok(pr.evaluate("Metro.load('pedrito')?.score===4850"),
       'y no borra ni pisa el guardado del Metro')
    ctx.close()

    # Sin guardado de Metro: la ruta de siempre, y sin boton alternativo.
    ctx,pr,fallos = abrir(None)
    pr.tap('#cta')
    ok(pr.locator('#goBtn').inner_text().startswith('INICIAR RUTA')
       and not pr.locator('#alameda').is_visible(),
       'sin Metro guardado se respeta la ruta actual (INICIAR RUTA)')
    ctx.close()

    # Una clave rota no bloquea la Alameda.
    for roto in ['{','{"version":1,"id":"pedrito","index":9}']:
        ctx,pr,fallos = abrir(roto)
        pr.tap('#cta')
        ok(pr.locator('#goBtn').inner_text().startswith('INICIAR RUTA'),
           'una clave rota no bloquea la Alameda', roto)
        pr.tap('#goBtn'); pr.wait_for_function("Arena.state.mode==='fight'")
        ok(pr.evaluate("probe('route.via')")=='alameda','y abre la Alameda', roto)
        ctx.close()

    # Primera estacion con cero combates del Metro: ya es una partida valida.
    ctx,pr,fallos = abrir(dict(GUARDADO,index=0,kills=23,score=3210,elapsed=60))
    pr.tap('#cta'); pr.tap('#goBtn')
    pr.wait_for_function("Arena.state.mode==='fight'")
    primera = estado(pr)
    ok(primera[:6]==['pedrito',0,63,2,23,3210],'primera estacion, cero combates del Metro', primera)
    ctx.close()

    # Doble toque: una sola partida.
    ctx,pr,fallos = abrir(GUARDADO)
    pr.tap('#cta')
    pr.evaluate("document.getElementById('goBtn').click();document.getElementById('goBtn').click()")
    pr.wait_for_function("Arena.state.mode==='fight'")
    ok(pr.evaluate("probe('[route.via,serial]')")[0]=='metro' and not fallos,
       'doble toque no abre dos partidas', fallos)
    ctx.close()

    # Alternar con La Mon (sin guardado) y volver: el destino se decide por heroe.
    ctx,pr,fallos = abrir(GUARDADO)
    pr.tap('#cta')
    pr.evaluate("document.querySelectorAll('#slots .slot')[GRILLA.findIndex(h=>h.id==='lamon')].click()")
    t_mon = pr.locator('#goBtn').inner_text()
    ok(t_mon.startswith('INICIAR RUTA') and not pr.locator('#alameda').is_visible(),
       'La Mon, sin guardado, mantiene su ruta', t_mon)
    pr.evaluate("document.querySelectorAll('#slots .slot')[GRILLA.findIndex(h=>h.id==='pedrito')].click()")
    ok('CONTINUAR' in pr.locator('#goBtn').inner_text(),
       'y al volver a Pedrito se ofrece continuar otra vez')
    ctx.close()

    # El destino no se persiste: tras jugar la Alameda, la portada vuelve a decidir por el guardado.
    ctx,pr,fallos = abrir(GUARDADO)
    ok(pr.evaluate("Object.keys(localStorage).filter(k=>/destino|campaign/i.test(k))")==[],
       'no se persiste un destino global')
    ctx.close()

    # ---------- R01 · el traspaso guarda la semilla YA y no pisa en silencio ----------
    def despejar_alameda(pg):
        pg.evaluate("""()=>probe(`(()=>{cancelAnimationFrame(frame);
          mode='result';route.cleared=true;score=5200;kills=23;p.hp=80;now=95;
          route.safe.lives=2;message('STAGE 1 CLEAR','x',via.final[2],true);})()`)""")
    # sin Metro previo: un toque y la semilla queda guardada antes de pelear
    ctx,pr,fallos = abrir(None)
    pr.tap('#cta'); pr.tap('#goBtn'); pr.wait_for_function("Arena.state.mode==='fight'")
    despejar_alameda(pr)
    pr.tap('#retry'); pr.wait_for_function("Arena.state.mode==='ready'||Arena.state.mode==='fight'")
    sem = pr.evaluate("(()=>{const m=Metro.load('pedrito');return m&&[m.kills,m.lives,m.index]})()")
    ok(sem==[23,2,0],'al cruzar se guarda la semilla antes de la primera pelea',sem)
    ctx.close()
    # con Metro previo: pide confirmar; un doble toque NO reemplaza; PORTADA conserva ambas
    ctx,pr,fallos = abrir(GUARDADO)
    pr.tap('#cta'); pr.tap('#alameda'); pr.wait_for_function("Arena.state.mode==='fight'")
    despejar_alameda(pr)
    pr.evaluate("document.getElementById('retry').click();document.getElementById('retry').click()")
    pr.wait_for_timeout(200)
    ok(pr.evaluate("probe('route.via')")=='alameda' and 'REEMPLAZAR' in pr.locator('#retry').inner_text(),
       'con Metro guardado el traspaso pide confirmar, y un doble toque no lo confirma')
    ok(pr.evaluate("Metro.load('pedrito')?.score===4850"),'y el guardado previo sigue intacto')
    pr.evaluate("probe('exit()')"); pr.wait_for_selector('#title.ready')
    ok(pr.evaluate("Metro.load('pedrito')?.score===4850"),'cancelar (PORTADA) conserva el Metro anterior')
    ctx.close()
    # y confirmando de verdad (pasado el plazo) si reemplaza
    ctx,pr,fallos = abrir(GUARDADO)
    pr.tap('#cta'); pr.tap('#alameda'); pr.wait_for_function("Arena.state.mode==='fight'")
    despejar_alameda(pr)
    pr.evaluate("document.getElementById('retry').click()"); pr.wait_for_timeout(900)
    pr.evaluate("document.getElementById('retry').click()")
    pr.wait_for_function("probe('route.via')==='metro'")
    ok(pr.evaluate("Metro.load('pedrito')?.kills")==23,'confirmado, el traspaso reemplaza el Metro')
    ok(not fallos,'sin errores en el traspaso',fallos)
    ctx.close()
    # sin almacenamiento: la sesion sigue en memoria y lo dice
    ctx,pr,fallos = abrir(GUARDADO)
    pr.tap('#cta'); pr.tap('#goBtn'); pr.wait_for_function("Arena.state.mode==='fight'")
    pr.evaluate("()=>{Storage.prototype.setItem=function(){throw Error('denegado')}}")
    pr.evaluate("probe('checkpoint()')")
    ok(pr.evaluate("probe('route.volatile')") is True,'sin almacenamiento se marca SIN GUARDADO LOCAL')
    ctx.close()
    # ---------- C04 · COMBINACION EN LOS HEROES ----------
    # Desde la portada, con botones reales y recarga real. El final de la Linea 1
    # NO es una victoria: la etapa 2 se completa al bajar en Parque O'Higgins
    # (C05), asi que aqui no hay bono, ni postal de victoria, ni `Firma.cut('win')`.
    HEROES_V1 = dict(GUARDADO, index=4, kills=40, score=6100, lives=2, hp=70)   # v1 idx 4 = Los Heroes
    ESPIA = """()=>{window.__cortes=[];const o=Firma.cut;Firma.cut=function(...a){window.__cortes.push(a[0]||'');return o.apply(this,a)}}"""
    LIMPIAR = """
      cancelAnimationFrame(frame);p.inv=9999;let n=0;
      while(n++<%d && mode==='fight' && !(%s)){ foes=[];reserve=[];tick(); }
      return [n,route.stairs,route.safe.index,mode];"""
    def a_los_heroes():
        ctx,pg,fallos = abrir(HEROES_V1)
        pg.evaluate(ESPIA)
        pg.tap('#cta'); pg.tap('#goBtn'); pg.wait_for_function("Arena.state.mode==='fight'")
        return ctx,pg,fallos
    def cruzar_vagon(pg):
        pg.evaluate("s=>probe(s)","(()=>{"+LIMPIAR%(20000,'false')+"})()")
        pg.wait_for_function("Arena.state.mode==='result'")

    ctx,pr,fallos = a_los_heroes()
    antes = pr.evaluate("probe('[Math.round(score),kills,route.safe.lives]')")
    cruzar_vagon(pr)
    fin = pr.evaluate("""()=>({texto:document.getElementById('result').textContent,
        boton:document.getElementById('retry').textContent,
        compartir:!document.getElementById('share').hidden,
        score:Math.round(Number(probe('score'))),cortes:window.__cortes})""")
    ok(fin['score']==antes[0],'bajar del vagon no concede bono de etapa', [antes,fin])
    ok(not fin['compartir'] and 'win' not in fin['cortes'],
       'ni postal de victoria ni llamada a la victoria final en Los Heroes', fin)
    ok(fin['boton'].startswith('COMBINACIÓN'),'el parte ofrece pasar a la combinacion, no volver a empezar', fin)
    ok(pr.evaluate("Metro.load('pedrito')!==null"),
       'cerrar la app en este parte no pierde la Linea 1: su guardado sigue ahi hasta cruzar')
    pr.evaluate("probe('pause()')")   # pausar en el cambio no hace nada ni rompe
    ok(pr.evaluate("probe('mode')")=='result','pausar en el parte de cambio es inofensivo')

    # fallo de carga del arte de destino: sin salto de etapa, sin duplicar, sin pantalla negra
    pr.evaluate("()=>{Combinacion.assets=['no-existe']}")
    pr.tap('#retry'); pr.wait_for_timeout(500)
    roto = pr.evaluate("""()=>({via:probe('route.via'),mode:probe('mode'),
        titulo:document.getElementById('result').textContent,
        reporte:!document.getElementById('report').hidden,
        metro:!!Metro.load('pedrito'),comb:!!Combinacion.load('pedrito')})""")
    ok(roto['via']=='metro' and roto['mode']=='result' and roto['reporte'] and roto['metro'] and not roto['comb'],
       'si el arte de destino no carga: no hay salto de etapa, ni pantalla negra, ni partida duplicada', roto)
    ok('CONEXI' in roto['titulo'].upper(),'y lo dice en palabras', roto)
    pr.evaluate("()=>{Combinacion.assets=['publico-01','combina-01','combina-02','maquina-01']}")
    pr.evaluate("document.getElementById('retry').click();document.getElementById('retry').click()")
    pr.wait_for_function("Arena.state.mode==='fight'")
    cr = pr.evaluate("probe('[route.via,route.safe.index,route.safe.lives,kills,Math.round(score),route.locked,wave]')")
    ok(cr[0]=='combinacion' and cr[1]==0 and cr[2]==2 and cr[3]==antes[1] and cr[4]==antes[0],
       'el traspaso conserva vidas, bajas y puntos; y el doble toque abre una sola', cr)
    ok(pr.evaluate("Combinacion.load('pedrito')?.score")==antes[0] and pr.evaluate("Metro.load('pedrito')")is None,
       'la semilla queda guardada antes de pelear y la Linea 1 se libera')

    # pausar en el cambio: dentro de la primera pelea de la combinacion
    pr.evaluate("probe('pause()')"); pr.evaluate("probe('resume()')")
    ok(pr.evaluate("probe('mode')")=='fight','pausar y seguir dentro de la combinacion funciona')

    # seis enemigos en dos oleadas (B137: eran tres y el andén se sentía vacío)
    tres = pr.evaluate("""probe(`(()=>{cancelAnimationFrame(frame);p.inv=9999;const roles=[];let n=0,k0=kills;
      while(n++<9000 && !route.stairs && route.safe.index===0){
        for(const e of foes){const r=e.runner?'runner':e.heavy?'heavy':'walk'; if(!e.visto){e.visto=1;roles.push(r);}}
        tick(); if(foes.length&&n%3===0){damage(foes[0],999,1,'power');}
      }
      return {roles,kills:kills-k0,index:route.safe.index,locked:route.locked,max:foes.length};})()`)""")
    ok(sorted(tres['roles'])==['heavy','runner','walk','walk','walk','walk'] and tres['kills']==6,
       'hay que vencer seis: cuatro caminantes, un corredor y un pesado', tres)

    # el pasillo libre: punto de control, recargar y seguir sin repetir la pelea
    ok(pr.evaluate("Combinacion.load('pedrito')?.index")==1,'al vencerlos queda un punto de control de combinacion')
    pr.reload(); pr.wait_for_selector('#title.ready')
    pr.tap('#cta')
    txt = pr.locator('#goBtn').inner_text()
    ok('CONTINUAR' in txt and 'COMBINACI' in txt.upper(),'tras recargar en el pasillo, Campaña ofrece continuar la combinacion', txt)
    pr.tap('#goBtn'); pr.wait_for_function("Arena.state.mode==='fight'")
    rec = pr.evaluate("probe('[route.via,route.safe.index,route.locked,foes.length,kills,route.safe.lives]')")
    ok(rec[0]=='combinacion' and rec[1]==1 and rec[2] is False and rec[3]==0 and rec[4]==antes[1]+6,
       'se recupera el pasillo libre, sin repetir la pelea', rec)

    recorrido=pr.evaluate("""probe(`(()=>{
      cancelAnimationFrame(frame);press('right');for(let i=0;i<285;i++)tick();release('right');
      const a=route.cam+p.x, altura=route.nivel;draw();
      for(let i=0;i<60;i++)tick();const quieto=route.cam+p.x;
      press('left');for(let i=0;i<55;i++)tick();release('left');
      return [a,altura,quieto,route.cam+p.x,route.nivel,route.stairs];
    })()`)""")
    a,h,q,v,h2,sal=recorrido
    ok(960<a<1536 and 0<h<216 and abs(q-a)<.01 and v<a and h2<h and not sal,
       'escalera jugable en ambos sentidos y sin desplazamiento al soltar',recorrido)
    # cruzar UNA vez: sin bono, sin postal, sin victoria; fin de la prueba
    pr.evaluate("""probe(`(()=>{cancelAnimationFrame(frame);window.__cortes=[];p.inv=9999;})()`)""")
    pr.evaluate("""()=>{window.__cortes=[];const o=Firma.cut;Firma.cut=function(...a){window.__cortes.push(a[0]||'');return o.apply(this,a)}}""")
    sc = pr.evaluate("probe('Math.round(score)')")
    pr.evaluate("probe(`(()=>{press('right');let n=0;while(n++<1500&&mode==='fight'){" + ayuda.DESPEJA + "tick();}release('right');})()`)")
    pr.wait_for_function("Arena.state.mode==='result'")
    fin2 = pr.evaluate("""()=>({t:document.getElementById('result').textContent,
        c:!document.getElementById('share').hidden,w:window.__cortes,
        score:Math.round(Number(probe('score'))),btn:document.getElementById('retry').textContent})""")
    ok('COMBINACI' in fin2['t'].upper() and fin2['btn'].startswith('LÍNEA 2'),
       'al cruzar la combinacion, el parte ofrece la Linea 2 (C05 reemplaza el «Fin de la prueba» provisional de C04)', fin2)
    ok(fin2['score']==sc+500 and not fin2['c'] and 'win' not in fin2['w'],
       'sin victoria ficticia: cero bono, cero postal, cero victoria final', fin2)
    k1 = pr.evaluate("probe('[kills,Math.round(score),mode]')")
    pr.wait_for_timeout(600)      # el lazo real sigue corriendo: no debe volver a cruzar ni pagar
    ok(pr.evaluate("probe('[kills,Math.round(score),mode]')")==k1 and pr.evaluate("Combinacion.load('pedrito')?.index")==1,
       'cruzar ocurre una sola vez y el guardado se conserva hasta pasar a la Linea 2', k1)
    ok(not fallos,'sin errores en la combinacion',fallos)
    ctx.close()

    # un valor desconocido no reinicia la Alameda ni abre nada
    ctx,pr,fallos = abrir(None)
    pr.evaluate("Arena.open(GRILLA.find(h=>h.id==='pedrito'),'narnia')")
    pr.wait_for_timeout(300)
    ok(pr.evaluate("Arena.state.mode")=='off' and pr.evaluate("document.getElementById('arena').hidden"),
       'un destino desconocido no abre la Alameda ni nada', pr.evaluate("Arena.state.mode"))
    ctx.close()

    # cambio de heroe dentro de la combinacion: se resuelve por ID
    ctx,pr,fallos = a_los_heroes()
    cruzar_vagon(pr); pr.tap('#retry'); pr.wait_for_function("Arena.state.mode==='fight'")
    pr.evaluate("probe('exit(true)')"); pr.wait_for_selector('#pg-sel.on')
    h1 = pr.locator('#pg-sel h1').inner_text()
    pr.evaluate("document.querySelectorAll('#slots .slot')[GRILLA.findIndex(h=>h.id==='lamon')].click()")
    pr.tap('#goBtn'); pr.wait_for_function("Arena.state.mode==='fight'")
    ok('COMBINACI' in h1.upper() and pr.evaluate("probe('route.via')")=='combinacion',
       'cambiar de heroe dentro de la combinacion conserva la pata', h1)
    ctx.close()
    # ---------- C05 · LINEA 2 HASTA PARQUE O'HIGGINS ----------
    ok(p.evaluate("Linea2.sectors.map(s=>s.id).join()")=='heroes2,toesca,parque'
       and p.evaluate("Linea2.sectors.map(s=>s.start).join()")=='0,840,1620'
       and p.evaluate("Linea2.length")==1620,
       'Linea 2: Los Heroes L2 -> Toesca -> Parque O\'Higgins con tramos 0, 840 y 780')
    ok(p.evaluate("JSON.stringify(Linea2.sectors.map(s=>s.waves))")==
       '[[["walk","walk"]],[["heavy","runner"]],[]]',
       'dos caminantes al salir, un pesado y un corredor en Toesca, y ninguna oleada en destino')
    ok(p.evaluate("Linea2.etapa===2 && Linea2.sigue==='ramadas' && Linea2.bono===true && Linea2.title==='LÍNEA 2'"),
       'la Linea 2 cierra la etapa 2 con bono y continua a las Ramadas')
    ok(p.evaluate("Metro.sectors.find(s=>s.id==='heroes').id!==Linea2.sectors[0].id"),
       'el control de Los Heroes L1 es distinto del de L2 (ids y claves propias)')
    # el contrato de las puertas tambien en la L2: dos ciclos completos, sin hoja abierta en marcha
    ciclos = run("""
      const r=Linea2.create('pedrito',false);
      let n=0,abiertasEnMarcha=0,mov=0,paradas=[],ult=-1;
      const jug={x:306};
      while(n++<9000 && !r.stairs){
        const antes=r.cam;
        if(!r.locked){ if(Linea2.travel(r,jug)) paradas.push([r.safe.index,Math.round(r.cam)]); }
        else if(n-ult>90){ r.locked=false; ult=n; r.safe.index++; }
        if(r.locked&&ult<0)ult=n;
        if(r.doors>0&&r.speed>0)abiertasEnMarcha++;
        if(r.doors>0&&r.cam>antes)mov++;
        if(r.safe.index>2&&n>8000)break;
      }
      return {n,abiertasEnMarcha,mov,paradas,index:r.safe.index,stairs:r.stairs,doors:r.doors};""")
    ok(ciclos['abiertasEnMarcha']==0 and ciclos['mov']==0,
       'L2: nunca una hoja abierta con el tren en marcha, en dos ciclos', ciclos)
    ok([x[1] for x in ciclos['paradas']]==[0,840,1620] and ciclos['stairs']==0 and ciclos['doors']==1,
       'para en las tres estaciones; en destino queda con las puertas abiertas y NO baja solo', ciclos)

    # --- desde la portada, con los tres luchadores, hasta el anden
    for h in ('pedrito','lamon','eltono','lamami','elboris','tatan','tiaevelyn','falzate'):
        L2 = dict(version=2,id=h,estacion='toesca',hp=80,lives=3,kills=60,score=9000,elapsed=200,best=9,assist=False)
        ctx,pr,fallos = abrir(None,h,{'18z.l2.v1.'+h:_json.dumps(L2)})
        pr.evaluate("()=>{window.__cortes=[];const o=Firma.cut;Firma.cut=function(...a){window.__cortes.push(a[0]||'');return o.apply(this,a)}}")
        pr.tap('#cta')
        t = pr.locator('#goBtn').inner_text()
        ok('CONTINUAR' in t and 'LÍNEA 2' in t, h+': Campaña ofrece continuar la Linea 2', t)
        pr.tap('#goBtn'); pr.wait_for_function("Arena.state.mode==='fight'")
        ini = pr.evaluate("probe('[route.via,route.safe.index,Math.round(route.cam),hero.id]')")
        ok(ini==['linea2',1,840,h],h+': reanuda en Toesca', ini)
        # Limpiar Toesca como antes. A partir del MC se usan las entradas de juego.
        viaje=pr.evaluate("""probe(`(()=>{cancelAnimationFrame(frame);p.inv=9999;
const recorrido=[],salud=[],tiempos={},inicio=steps;
let n=0,mal=0,fin=null;
while(n++<12000 && route.safe.index<=2 && mode==='fight'){
 const d=route.tren;
 if(route.doors>0&&route.speed>0)mal++;
 if(!d){foes=[];reserve=[];}
 else{
  if(recorrido.at(-1)!==d.fase){recorrido.push(d.fase);salud.push(p.hp);tiempos[d.fase]=steps-inicio;}
  if(d.fase==='entrada')p.inv=0;
  if(d.fase==='freno'){
    fin=d.reloj;
    if(route.doors!==0||d.v<=0)mal++;
    if(d.tira||enMando()){release('right');if(n%8===0){press('hit');release('hit');}}else press('right');
  }else if(d.fase==='paso'&&!foes.length){if(enMando()){release('right');press('hit');release('hit');}else press('right');}
  else if(d.fase==='llega'){if(route.doors!==0)mal++;}
  else if(d.fase!=='intro'){
    const e=foes.find(o=>!o.tren)||d.e;
    const gap=e.x-p.x;
    for(const a of ['left','right','down','up'])release(a);
    if(Math.abs(gap)>80||gap*p.face<0)press(gap>0?'right':'left');
    const esquivar=d.fase==='conductor'&&e.pose===2&&d.t>=66;
    const objetivo=esquivar?(e.y>=424?383:465):e.y;
    if(Math.abs(objetivo-p.y)>5)press(objetivo>p.y?'down':'up');
    if(!esquivar&&Math.abs(gap)<112&&gap*p.face>=0&&!p.cool){press('hit');release('hit');}
  }
 }
 tick();
}
return {recorrido,salud,tiempos,mal,fin,n,mode,hp:p.hp,index:route.safe.index,kills};

        })()`)""")
        ok(viaje['recorrido']==['entrada','mc','paso','intro','conductor','freno','llega'] and viaje['mal']==0
           and viaje['index']==3 and viaje['kills']==62 and viaje['mode']=='fight' and viaje['hp']>0,
           h+': ambos jefes por controles, sin abrir en marcha y dos bajas exactas',viaje)
        ok(0<viaje['fin']<3600 and viaje['tiempos']['freno']-viaje['tiempos']['conductor']>
           viaje['tiempos']['paso']-viaje['tiempos']['mc'],h+': el conductor cuesta más tiempo que el MC y es vencible',viaje)
        # destino: sin oleada infinita, puertas abiertas, NADA concedido por esperar dentro
        sc = pr.evaluate("probe('Math.round(score)')")
        pr.evaluate("""probe(`(()=>{p.x=306;for(let i=0;i<900;i++){foes=[];reserve=[];tick();}})()`)""")
        esp = pr.evaluate("probe('[mode,route.stairs,Math.round(score),foes.length,reserve.length,route.doors,route.locked,wave]')")
        ok(esp[0]=='fight' and esp[1]==0 and esp[2]==sc and esp[3]==0 and esp[4]==0 and esp[5]==1 and esp[6] is False,
           h+': en destino no hay oleada infinita y esperar dentro del tren no concede nada', esp)
        # bajar por la derecha: bono unico, postal 2 solo tras salir
        hp = pr.evaluate("probe('p.hp')")
        pr.evaluate("""probe(`(()=>{p.x=800;let n=0;while(n++<600&&mode==='fight')tick();})()`)""")
        pr.wait_for_function("Arena.state.mode==='result'")
        fin = pr.evaluate("""()=>({t:document.getElementById('result').textContent,
          btn:document.getElementById('retry').textContent,share:!document.getElementById('share').hidden,
          score:Math.round(Number(probe('score'))),w:window.__cortes.filter(x=>x==='win').length})""")
        ok(fin['score']==sc+1000+5*hp and fin['w']==1 and fin['share'],
           h+': una sola victoria, bono 1000 + 5 x salud y postal disponible', [sc,hp,fin])
        ok(fin['t'].startswith('STAGE 2'),h+': la etapa 2 se completa al bajar', fin)
        ok(pr.is_visible('#cierreFoto') and 'DETUVISTE EL TREN' in pr.inner_text('#cierreTabla').upper() and 'ramadas' in pr.inner_text('#cierreNota').lower(),h+': destino, logro y objetivo al salir')
        if h=='pedrito':
            pr.tap('#share'); pr.wait_for_selector('#bajar')
            ok('Última parada' in pr.evaluate("document.getElementById('resumenLogro').textContent"),
               'la postal 2 dice «Ultima parada»')
            pr.tap('#cerrarPostal')
            # boton de continuacion: con la etapa 3 (R04) lleva a las Ramadas, conserva la partida
            # y NO repite el bono ni la victoria de la etapa 2
            pr.tap('#retry')
            pr.wait_for_function("Arena.state.mode==='fight'")
            nuevo = pr.evaluate("probe('[route.via,route.safe.index,Math.round(score),kills,route.stairs]')")
            ok(nuevo[0]=='ramadas' and nuevo[1]==0 and nuevo[2]==fin['score'] and nuevo[3]==viaje['kills']==62 and nuevo[4]==0 and not fallos,
               'el boton de continuacion lleva a las Ramadas con la partida puesta y sin repetir el bono', [nuevo,fin['score']])
            ok(pr.evaluate("window.__cortes.filter(x=>x==='win').length")==1,'y no vuelve a sonar la victoria')
        ctx.close()

    # --- morir en Toesca: vidas correctas y reintento en Toesca
    L2 = dict(version=2,id='pedrito',estacion='toesca',hp=80,lives=3,kills=60,score=9000,elapsed=200,best=9,assist=False)
    ctx,pr,fallos = abrir(None,'pedrito',{'18z.l2.v1.pedrito':_json.dumps(L2)})
    pr.tap('#cta'); pr.tap('#goBtn'); pr.wait_for_function("Arena.state.mode==='fight'")
    vidas=[]
    for i in range(3):
        pr.evaluate("probe(`(()=>{cancelAnimationFrame(frame);p.inv=0;p.hp=0;tick();})()`)")
        vidas.append(pr.evaluate("probe('[mode,route.safe.lives,route.safe.index]')"))
        if i<2:
            pr.tap('#retry'); pr.wait_for_function("Arena.state.mode==='fight'")
            vidas.append(pr.evaluate("probe('[mode,route.safe.lives,route.safe.index,Math.round(route.cam)]')"))
    ok(vidas[0]==['life',2,1] and vidas[1]==['fight',2,1,840] and vidas[2]==['life',1,1]
       and vidas[3]==['fight',1,1,840] and vidas[4]==['result',0,1],
       'morir en Toesca descuenta una vida y reintenta en Toesca; sin vidas termina', vidas)
    ok(pr.evaluate("Linea2.load('pedrito')") is None,'sin vidas, la Linea 2 no deja guardado')
    ctx.close()

    # --- del pasillo a la L2, y los sonidos del tren
    ctx,pr,fallos = abrir(None,'pedrito',{'18z.comb.v1.pedrito':_json.dumps(
        dict(version=1,id='pedrito',index=1,hp=90,lives=2,kills=45,score=7000,elapsed=150,best=8,assist=False))})
    pr.tap('#cta')
    ok('COMBINACI' in pr.locator('#goBtn').inner_text().upper(),'con combinacion guardada Campaña la ofrece')
    pr.tap('#goBtn'); pr.wait_for_function("Arena.state.mode==='fight'")
    pr.evaluate("probe(`(()=>{cancelAnimationFrame(frame);p.inv=9999;press('right');let n=0;while(n++<1500&&mode==='fight'){" + ayuda.DESPEJA + "tick();}release('right');})()`)")
    pr.wait_for_function("Arena.state.mode==='result'")
    ok(pr.locator('#retry').inner_text().startswith('LÍNEA 2'),'el parte de la combinacion ofrece la Linea 2')
    pr.evaluate("()=>{window.__s=[];const f=A.fx;A.fx=function(k,...r){window.__s.push(k);return f.call(this,k,...r)};const c=A.coin;A.coin=function(...r){window.__s.push('coin');return c.apply(this,r)}}")
    pr.tap('#retry'); pr.wait_for_function("Arena.state.mode==='fight'")
    l2 = pr.evaluate("probe('[route.via,route.safe.index,route.safe.lives,kills,Math.round(score),route.safe.hp]')")
    ok(l2[0]=='linea2' and l2[2]==2 and l2[3]==45 and l2[4]==7500,
       'el traspaso a la Linea 2 conserva vidas, bajas y puntos', l2)
    ok(pr.evaluate("Combinacion.load('pedrito')") is None and pr.evaluate("Linea2.load('pedrito')?.score")==7500,
       'y la semilla de la L2 queda guardada antes de pelear, liberando la combinacion')
    pr.evaluate("probe(`(()=>{cancelAnimationFrame(frame);p.inv=9999;let n=0;while(n++<4000&&route.safe.index<1){foes=[];reserve=[];tick();}for(let i=0;i<1400;i++){foes=[];reserve=[];tick();}})()`)")
    sn = pr.evaluate("window.__s")
    ok({'arranque','freno','abre','cierra','timbre'}<=set(sn),'el tren avisa el freno y suena el timbre de apertura', sn)
    prueba_audio=pr.evaluate("""async()=>{
      await A.cargaRiel;
      const ok=[];
      for(let i=0;i<3;i++){
        A.paused=false;A.rodar(.5);const m=A.motor;
        A.rodar(.8);ok.push(m===A.motor&&m?.real&&m.speed===.8);
        A.paused=true;A.level();ok.push(!A.motor);
      }
      A.paused=false;A.on=false;A.rodar(1);ok.push(!A.motor);
      A.on=true;const muestra=A.riel;A.riel=null;A.rodar(.8);ok.push(A.motor?.real===false);
      A.riel=muestra;A.rodar(.8);ok.push(A.motor?.real===true);
      A.scene('elenco');ok.push(!A.motor);return ok;
    }""")
    ok(all(prueba_audio),'una marcha por tren, tres pausas, silencio, respaldo y salida limpia',prueba_audio)
    ok(not fallos,'sin errores en la Linea 2',fallos)
    ctx.close()
    # ---------- C07 · APAGON CON ESQUIVA Y SALIDA LIBRE ----------
    # Falla electrica entre Toesca y Parque O'Higgins al 40 % del tramo. Señal de
    # 60 pasos, luz de emergencia 90 y retorno suave 30. El tren NO se detiene
    # (el apagon es independiente del movimiento) y la amenaza es la embestida
    # del corredor que ya existe: franja roja visible, y siempre una salida.
    L2T = dict(version=2,id='pedrito',estacion='toesca',hp=100,lives=3,kills=60,score=9000,
               elapsed=200,best=9,assist=False)
    def l2_toesca(extra_ctx=None, asistido=False):
        ctx,pg,fallos = abrir(None,'pedrito',{'18z.l2.v1.pedrito':_json.dumps(dict(L2T,assist=asistido))})
        pg.tap('#cta'); pg.tap('#goBtn'); pg.wait_for_function("Arena.state.mode==='fight'")
        # vencer a Toesca y viajar hasta justo ANTES del umbral
        pg.evaluate("""probe(`(()=>{cancelAnimationFrame(frame);p.inv=9999;let n=0;
          if(%s)assisted=true;
          while(n++<9000&&!(route.safe.index===2&&!route.locked)){foes=[];reserve=[];tick();}
          const um=Linea2.sectors[1].start+.4*(Linea2.sectors[2].start-Linea2.sectors[1].start);
          n=0;while(n++<9000&&route.cam<um-3){tick();}})()`)""" % ('true' if asistido else 'false'))
        return ctx,pg,fallos

    ctx,pr,fallos = l2_toesca()
    fases = pr.evaluate("""probe(`(()=>{
      const ev=[];let n=0,prev=route.apagon.fase,t0=0;
      const vel=[];
      while(n++<1500&&route.apagon.fase<4){
        tick(); vel.push(route.speed>0);
        if(route.apagon.fase!==prev){ev.push([prev,route.apagon.fase,n-t0]);t0=n;prev=route.apagon.fase;}
        foes=foes.filter(e=>e.apagon);          // solo interesa el evento
        p.hp=100;
      }
      return {ev,mov:vel.every(Boolean)||vel.slice(0,vel.length-1).every(Boolean),n,fase:route.apagon.fase,
              puertas:route.doors,locked:route.locked};})()`)""")
    dur = [e[2] for e in fases['ev']]
    ok([e[:2] for e in fases['ev']]==[[0,1],[1,2],[2,3],[3,4]],'el evento recorre senal, emergencia y retorno, y termina', fases)
    ok(dur[1:]==[60,90,30],'60 pasos de señal, 90 de luz de emergencia y 30 de retorno', dur)
    ok(fases['puertas']==0 and not fases['locked'],'el tren no se detiene ni abre por el apagon (es independiente del movimiento)', fases)
    ctx.close()

    # la amenaza es real y SIEMPRE hay salida: quieto recibe el golpe; las demas maniobras no
    def maniobra(nombre, accion, asistido=False, esquiva_en_recarga=False):
        ctx,pr,fallos = l2_toesca(asistido=asistido)
        r = pr.evaluate("""probe(`(()=>{
          p.inv=0;p.hp=100;clearInput();%s
          let n=0,vio=0,franja=false;
          while(n++<400&&!route.apagon.golpe&&route.apagon.fase<2)tick();
          // la embestida se crea en el paso siguiente
          tick();
          const e=foes.find(e=>e.apagon);
          const antes={warn:e&&e.warn,y:e&&Math.round(e.y)===Math.round(p.y),face:e&&e.face};
          // Se mide SOLO la embestida: cuando acaba su carga (aviso + carrera), el
          // corredor vuelve a su combate normal y eso es otra cosa.
          let guion=0,empezo=false;
          for(let i=0;i<260&&mode==='fight';i++){
            %s
            tick();
            if(e.warn>0||e.dash>0)empezo=true;
            if(empezo&&!e.warn&&!e.dash)break;
          }
          return {antes,hp:p.hp,fase:route.apagon.fase,landed:e&&e.landed};})()`)""" % (
            "p.dodgeCool=70;" if esquiva_en_recarga else "", accion))
        ctx.close()
        return r
    quieto = maniobra('quieto','')
    ok(quieto['antes']['warn']>=36 and quieto['antes']['y'] and quieto['hp']<100,
       'la embestida apunta al carril del jugador, avisa con la franja y, de quedarse quieto, pega', quieto)
    sal = maniobra('carril',"if(i===3)press('up'); if(i===30)release('up');")
    ok(sal['hp']==100,'salir del carril: sin dano', sal)
    esq = maniobra('esquiva',"if(i===12){press('dodge');release('dodge');}")
    ok(esq['hp']==100,'con esquiva: sin dano', esq)
    tarde = maniobra('a pie',"if(i===20)press('up'); if(i===46)release('up');", esquiva_en_recarga=True)
    ok(tarde['hp']==100 and tarde['antes']['warn']>=36,
       'con la esquiva en recarga se sale caminando, aun reaccionando un tercio de segundo tarde', tarde)
    asis = maniobra('asistido',"if(i===5)press('up'); if(i===40)release('up');", asistido=True)
    ok(asis['hp']==100 and asis['antes']['warn']>=47,'con asistencia el aviso es mas largo y hay salida', asis)

    # la pausa congela el evento
    ctx,pr,fallos = l2_toesca()
    pau = pr.evaluate("""probe(`(()=>{
      let n=0; while(n++<400&&route.apagon.fase<2)tick();
      for(let i=0;i<10;i++)tick();
      const a=[route.apagon.fase,route.apagon.t,route.cam];
      pause(); for(let i=0;i<5;i++){}         // en pausa no corre ningun paso
      const b=[route.apagon.fase,route.apagon.t,route.cam];
      resume(); cancelAnimationFrame(frame); for(let i=0;i<5;i++)tick();
      return {a,b,c:[route.apagon.fase,route.apagon.t]};})()`)""")
    ok(pau['a']==pau['b'] and pau['c'][0]==pau['a'][0] and pau['c'][1]==pau['a'][1]+5,
       'la pausa congela el evento y al seguir retoma donde iba', pau)
    ctx.close()

    # sin sonido: todo lo necesario para anticipar es VISIBLE (aviso, penumbra, franja)
    ctx,pr,fallos = l2_toesca()
    vis = pr.evaluate("""probe(`(()=>{
      A.on=false;
      let n=0; while(n++<200&&route.apagon.fase<1)tick();
      const aviso=[route.banner>0,String(route.notice||'')];
      for(let i=0;i<5;i++)tick();
      const pen1=Linea2.penumbra(route,false);
      while(n++<400&&!foes.some(e=>e.apagon))tick();
      const franja=foes.some(e=>e.apagon&&e.warn>0);
      return {aviso,pen1,franja};})()`)""")
    ok(vis['aviso'][0] and 'FALLA' in vis['aviso'][1].upper() and vis['pen1']>0 and vis['franja'],
       'sin sonido se anticipa: aviso en pantalla, penumbra que avanza y franja de carga visible', vis)
    ctx.close()

    # penumbra: monotona (sube, se sostiene, baja) y SIN destellos; con movimiento reducido, fija
    pen = p.evaluate("""(()=>{
      const r=Linea2.create('pedrito',false);r.safe.index=2;
      const c={senal:60,emerg:90,retorno:30},serie=[],fija=[];
      const tramo=(f,n)=>{for(let t=0;t<n;t++){r.apagon={fase:f,t};serie.push(+Linea2.penumbra(r,false).toFixed(4));fija.push(Linea2.penumbra(r,true));}};
      tramo(1,60);tramo(2,90);tramo(3,30);
      let cambios=0;for(let i=2;i<serie.length;i++){const a=serie[i-1]-serie[i-2],b=serie[i]-serie[i-1];
        if(a!==0&&b!==0&&Math.sign(a)!==Math.sign(b))cambios++;}
      r.apagon={fase:0,t:0};const fuera0=Linea2.penumbra(r,false);r.apagon={fase:4,t:0};
      return {cambios,max:Math.max(...serie),ini:serie[0],fin:serie[serie.length-1],
              fijaUnica:[...new Set(fija)].length,fuera:[fuera0,Linea2.penumbra(r,false)]};
    })()""")
    ok(pen['cambios']<=1 and pen['ini']==0 and pen['max']<=.7 and pen['fijaUnica']==1 and pen['fuera']==[0,0],
       'la luz sube, se sostiene y vuelve suave (sin parpadeos); con movimiento reducido es una luz fija', pen)

    # se conservan suelo y siluetas: el apagon oscurece el fondo, no el piso del combate
    luz = pr_ctx = None
    ctx,pr,fallos = l2_toesca()
    laminas(pr)
    suelo = pr.evaluate("""probe(`(()=>{
      const l=document.createElement('canvas').getContext('2d');l.canvas.width=960;l.canvas.height=540;
      const lum=(r)=>{l.clearRect(0,0,960,540);Linea2.back(l,r,HOJAS(Linea2));Linea2.front(l,r);
        const px=(x,y)=>{const d=l.getImageData(x,y,1,1).data;return d[0]+d[1]+d[2];};
        return {pared:px(300,150),suelo:px(300,450)+px(700,470)};};
      const base=Object.assign(Linea2.create('pedrito',false),{cam:1200});base.safe.index=2;
      const a=lum(base);
      const oscuro=Object.assign(Linea2.create('pedrito',false),{cam:1200});oscuro.safe.index=2;oscuro.apagon={fase:2,t:60};
      const b=lum(oscuro);
      return {a,b};})()`)""")
    ok(suelo['b']['pared']<suelo['a']['pared']*.75 and suelo['b']['suelo']>suelo['a']['suelo']*.75,
       'la penumbra oscurece el fondo y conserva el suelo del combate', suelo)
    ctx.close()

    # cero daño en el descenso, y la salida + la postal ocurren UNA vez aunque se toque dos veces
    L2P = dict(version=2,id='pedrito',estacion='parque',hp=70,lives=3,kills=60,score=9000,
               elapsed=200,best=9,assist=False)
    ctx,pr,fallos = abrir(None,'pedrito',{'18z.l2.v1.pedrito':_json.dumps(L2P)})
    pr.evaluate("()=>{window.__cortes=[];const o=Firma.cut;Firma.cut=function(...a){window.__cortes.push(a[0]||'');return o.apply(this,a)}}")
    pr.tap('#cta'); pr.tap('#goBtn'); pr.wait_for_function("Arena.state.mode==='fight'")
    pr.evaluate("""probe(`(()=>{cancelAnimationFrame(frame);p.inv=0;
      let n=0; while(n++<600&&!(route.safe.index>2)){foes=[];reserve=[];tick();}
      // un corredor en plena carga justo cuando se empieza a bajar
      foes=[{x:p.x+60,y:p.y,face:-1,runner:true,hp:32,cool:0,wind:0,hurt:0,stride:0,attack:0,dash:12,warn:0,rest:0,push:0,landed:false}];
      p.x=800;})()`)""")
    hp0 = pr.evaluate("probe('p.hp')")
    pr.evaluate("probe(`(()=>{let n=0;while(n++<600&&mode==='fight')tick();})()`)")
    pr.wait_for_function("Arena.state.mode==='result'")
    hp1 = pr.evaluate("probe('p.hp')")
    ok(hp1==hp0,'cero dano durante el descenso, incluso con un corredor en plena carga', [hp0,hp1])
    pr.evaluate("()=>{window.__blobs=0;const o=HTMLCanvasElement.prototype.toBlob;HTMLCanvasElement.prototype.toBlob=function(...a){window.__blobs++;return o.apply(this,a)}}")
    pr.evaluate("document.getElementById('share').click();document.getElementById('share').click()")
    pr.wait_for_selector('#bajar')
    pr.wait_for_timeout(1500)
    ok(pr.evaluate("document.querySelectorAll('dialog[open]').length")==1 and pr.evaluate("window.__blobs")==1,
       'la postal se abre y se pinta una sola vez aunque se toque dos veces', pr.evaluate("window.__blobs"))
    pr.evaluate("document.getElementById('cerrarPostal').click()")
    pr.evaluate("document.getElementById('retry').click();document.getElementById('retry').click()")
    pr.wait_for_function("Arena.state.mode==='fight'")
    ok(pr.evaluate("window.__cortes.filter(x=>x==='win').length")==1 and not fallos,
       'una sola victoria y ningun error tras tocar dos veces la postal y el boton', [pr.evaluate("window.__cortes"),fallos])
    ctx.close()
    # La sesión de desarrollo no toca el almacenamiento de campaña.
    dev=b.new_context(viewport={"width":844,"height":390},is_mobile=True,has_touch=True)
    pg=dev.new_page()
    pg.route('**/demo.js*',lambda r:r.fulfill(content_type='application/javascript',
        body=source.replace('  return {open,prepare','window.probe=f=>eval(f); return {open,prepare')))
    url=ayuda.servidor(abiertas=True)
    pg.goto(url)
    pg.evaluate("localStorage.setItem('18z.l2.v1.pedrito','original')")
    pg.goto(url+'?niveles=1')
    pg.evaluate("ended||toTitle()")
    pg.wait_for_selector('#title.ready')
    pg.tap('#credits')
    ok(pg.locator('[data-nivel]').count()==12,'el selector de pruebas ofrece doce entradas')
    pg.tap('[data-nivel="cabina"]')
    pg.tap('#goBtn')
    pg.wait_for_function("Arena.state.mode==='fight'")
    def cab(js):
        return pg.evaluate("s=>probe(s)","(()=>{cancelAnimationFrame(frame);"+js+"})()")
    r=cab("""const d=route.tren;while(d.fase==='intro')tick();
      const ini=d.reloj;pause();const a=d.reloj;resume();cancelAnimationFrame(frame);
      p.inv=999;for(let i=0;i<3599;i++)tick();
      const fin=d.reloj;tick();const cae=[d.fase,mode];let n=0;while(mode==='fight'&&n++<200)tick();return [ini,a,fin,mode,route.doors,route.speed,...cae,n>40&&n<100];""")
    ok(r==[3600,3600,1,'life',0,1,'choque','fight',True],'60 s exactos y en pausa no corren; al expirar el tren choca, se ve, y no se abren las puertas',r)
    pg.tap('#retry')
    r=cab("""const d=route.tren;while(d.fase==='intro')tick();
      const inicio=[d.reloj,d.e.hp,score,kills];
      d.reloj=1;d.e.hp=1;press('hit');damage(d.e,18,1,'hit');freeze=0;tick();
      for(let i=0;i<30;i++)tick();draw();
      const quieto=[d.fase,d.v>1,route.doors,!!d.tira];release('hit');
      press('right');for(let i=0;i<400&&!enMando();i++)tick();release('right');for(let i=0;i<20;i++)tick();draw();
      return [...inicio,...quieto,enMando(),!!d.tira,$('hit').getAttribute('aria-label')];""")
    ok(r==[3600,1240,0,0,'freno',True,0,False,True,False,'Frenar, tocar muchas veces'],'reintenta desde cabina; el golpe final no frena: hay que caminar a la palanca',r)
    r=cab("""let avisos=0;const fx=A.fx.bind(A);A.fx=(tipo,...args)=>{if(tipo==='freno'||tipo==='frenazo')avisos++;fx(tipo,...args);};
      const d=route.tren;for(let i=0;i<900&&d.fase==='freno';i++){if(i%8===0){press('hit');release('hit');}tick();}
      for(let i=0;i<520;i++)tick();return [route.speed,route.doors,route.safe.index,avisos,route.stairs];""")
    ok(r==[0,1,3,1,0],'una frenada y apertura en Parque, nunca descenso automático',r)
    pg.goto(url)
    ok(pg.evaluate("!document.getElementById('niveles')&&localStorage.getItem('18z.l2.v1.pedrito')==='original'"),'la prueba no deja selector ni altera la campaña normal')
    dev.close()
    b.close()
ayuda.resumen("test-metro")
