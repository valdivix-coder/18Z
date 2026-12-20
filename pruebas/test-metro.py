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

with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=ayuda.chromium_path(),args=['--no-sandbox'])
    p=b.new_page(viewport=dict(width=960,height=540),has_touch=True)
    errores=[]
    p.set_default_timeout(9000)
    p.on('pageerror',lambda e:errores.append(str(e)))
    source=(Path(ayuda.RAIZ)/'demo.js').read_text()
    p.route('**/demo.js*',lambda r:r.fulfill(content_type='application/javascript',
        body=source.replace('  return {open,prepare','window.probe=f=>eval(f); return {open,prepare')))
    p.goto(ayuda.servidor())
    p.tap('#skip')
    # La pata se elige igual que al cambiar de personaje dentro del vagón,
    # que es el camino que ya existe en produccion (`exit(true)`).
    p.evaluate("SEL.entrar('metro')")
    p.tap('#goBtn')
    p.wait_for_function("Arena.state.mode==='fight'")
    def run(code):
        return p.evaluate('s=>probe(s)','(()=>{cancelAnimationFrame(frame);'+code+'})()')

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
    ok(p.evaluate("Alameda.sigue==='metro' && Metro.sigue===null"),
       'la Alameda sigue en la Linea 1, y la Linea 1 cierra la cadena')
    ok(p.evaluate("Alameda.etapa===1 && Metro.etapa===2 && Metro.assets.length===0"),
       'etapa 2, y sin un solo recurso nuevo que descargar')
    ok(p.evaluate("Metro.sectors.map(s=>s.name).join('|')")
       =='Baquedano|U. Católica|Santa Lucía|U. de Chile|Los Héroes',
       'cinco estaciones en direccion San Pablo')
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
    ok([x[1] for x in viaje['paradas']]==[0,660,1560,2380,3420],
       'para en las cinco estaciones y clavado en cada una', viaje['paradas'])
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
      for(const i of [0,1,2,3,4]){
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
        Metro.back(l,r);Metro.front(l,r);
        for(const y of [120,260,340,430,500]){
          const fila=l.getImageData(0,y,960,1).data;
          for(let i=3;i<fila.length;i+=4) if(fila[i]!==255){malos.push([est.cam,y]);break;}
        }
      }
      return malos;
    """)
    ok(pintado==[], 'el vagon se dibuja entero, sin agujeros', pintado)

    # La luz del túnel tiene que MOVERSE con el tren: es lo único que dice
    # que el vagón avanza, y es justo lo que un fondo fijo no diría.
    corre = run("""
      const l=document.createElement('canvas').getContext('2d');
      l.canvas.width=960;l.canvas.height=540;
      const toma=cam=>{
        const r=Object.assign(Metro.create('pedrito',false),{doors:0,speed:1,anden:0,cam});
        l.clearRect(0,0,960,540);Metro.back(l,r);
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

    ok(not errores, 'sin errores de pagina', errores[:3])
    b.close()
ayuda.resumen("test-metro")
