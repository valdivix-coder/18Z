"""B145 · Formato beat em up: nadie llega al final de una etapa solo caminando (game/cercos.js).

Lo que se vigila:
 · quien solo mantiene la flecha derecha, incluso sin morir nunca, se queda en la primera pantalla cerrada de cada etapa;
 · peleando, casi nunca hay más de cuatro segundos seguidos de calle vacía (arriba de un tren, ocho);
 · la pantalla se cierra, nadie sale de ella, y se abre recién al caer el último; entonces aparece la flecha y no antes;
 · un cerco NO es un punto de control: al perder una vida se pelea de nuevo, una sola vez, y una partida guardada de antes sigue sirviendo;
 · la horda de Los Héroes se puede dejar pasar, pero al tren no se sube nadie sin pelear en el andén;
 · la flecha no parpadea, queda quieta con movimiento reducido y no tapa el marcador ni los botones.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
import ayuda
from ayuda import ok

INY = (Path(ayuda.RAIZ) / "demo.js").read_text(encoding="utf-8").replace("  return {open,prepare", "window.probe=f=>eval(f);return {open,prepare")
VIAS = ("Alameda", "Metro", "Combinacion", "Linea2", "Ramadas", "Fonda")
# Camina y nada más. No muere: así se mide si la calle deja pasar, no si alcanza la vida.
CAMINA = """(()=>{cancelAnimationFrame(frame);press('right');let t=0;const k=kills,x0=route.cam+p.x;for(;t<5400;t++){if(mode==='lectura'){release('right');LEE;press('right');}if(route.stairs||route.cleared||mode==='result')break;p.hp=100;p.inv=9;freeze=0;tick();}
  release('right');return {sale:!!(route.stairs||route.cleared||mode==='result'),avanzo:Math.round(route.cam+p.x-x0),pasa:route.safe.index,mata:kills-k,cierra:!!route.locked,gente:foes.length+reserve.length};})()"""
# Pelea de mentira: borra a cada rival apenas aparece y camina. Lo que queda es la calle vacía entre una pelea y otra.
VACIO = """(()=>{cancelAnimationFrame(frame);press('right');let t=0,libre=0,peor=0,cerradas=0,antes=false,ante=0;
  for(;t<60000;t++){if(mode==='lectura'){release('right');LEE;press('right');}if(route.stairs||route.cleared||mode==='result'||route.duelo||(route.tren&&t>600))break;p.hp=100;p.inv=9;if(via===Fonda&&route.safe.index===4&&!foes.length){ante++;libre=0;}
    if((route.via==='metro'||route.via==='linea2')&&foes.some(e=>e.pasajero||e.apagon)&&t%40===0)foes=foes.filter(e=>!e.pasajero&&!e.apagon);
    if(route.locked){if(!antes)cerradas++;peor=Math.max(peor,libre);libre=0;foes=[];reserve=[];release('right');}else{press('right');if(foes.length){peor=Math.max(peor,libre);libre=0;}else libre++;}
    antes=route.locked;freeze=0;TOMA;tick();}
  release('right');return [Math.max(peor,libre)/60,cerradas,Math.round(t/60),ante/60];})()"""
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox"]); fallos = []
    def nueva(**k):
        pg = b.new_context(viewport={"width": 844, "height": 390}, **k).new_page(); pg.set_default_timeout(30000); pg.on("pageerror", lambda e: fallos.append(str(e)[:200])); pg.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript", body=INY))
        pg.goto(ayuda.servidor(abiertas=True)); pg.evaluate("ended||toTitle(true)"); pg.wait_for_selector("#title.ready"); return pg
    def abre(pg, v, limpia=True):
        pg.evaluate("async ([v,l])=>{const V={Alameda,Metro,Combinacion,Linea2,Ramadas,Fonda}[v];if(probe('mode')!=='off')probe('exit()');if(l)V.save('lamon',null);await Arena.open(GRILLA.find(x=>x.id==='lamon'),v.toLowerCase());probe('cancelAnimationFrame(frame)');Historia.abierta&&Historia.saltar();probe('cancelAnimationFrame(frame)')}", [v, limpia])
    run = lambda pg, js: pg.evaluate("s=>probe(s)", "(()=>{" + js + "})()")
    pg = nueva()
    r = {}
    for v in VIAS: abre(pg, v); r[v] = pg.evaluate("s=>probe(s)", CAMINA.replace("LEE", ayuda.LEE))
    ok(not any(q["sale"] for q in r.values()), "en ninguna etapa se llega al final solo con la flecha derecha", r)
    ok(all(r[v]["pasa"] == 0 and r[v]["mata"] == 0 and r[v]["cierra"] and r[v]["gente"] > 0 for v in ("Alameda", "Ramadas", "Fonda")), "la primera pantalla se cierra con gente adentro y no deja pasar", {v: r[v] for v in ("Alameda", "Ramadas", "Fonda")})
    r = {}
    for v in VIAS: abre(pg, v); r[v] = [round(x, 1) for x in pg.evaluate("s=>probe(s)", VACIO.replace("LEE", ayuda.LEE).replace("TOMA;", ayuda.TOMA))]
    ok(all(r[v][0] <= 4.3 for v in ("Alameda", "Ramadas", "Fonda")) and r["Combinacion"][0] <= 5.5, "a pie, nunca hay más de cuatro segundos de calle vacía (en la combinación, cinco: la horda ya se ve al fondo)", r)
    ok(0 < r["Fonda"][3] < 8.5 and pg.evaluate("Fonda.recogidas(Fonda.create('lamon',false)).filter(q=>q.x>5600).length") >= 1, "la única pausa larga es la antesala del jefe de la Fonda, que tiene el corazón y las armas", r["Fonda"])
    ok(all(r[v][0] <= 8.2 for v in ("Metro", "Linea2")), "arriba del tren, nunca más de ocho", r)
    ok(r["Alameda"][1] >= 11 and r["Ramadas"][1] >= 7 and r["Fonda"][1] >= 7, "la pantalla se cierra muchas veces por etapa", {k: v[1] for k, v in r.items()})

    # ---------- una pantalla cerrada, paso a paso ----------
    LLEGA = "const A1=via.cercos.find(q=>q.i===1);route.safe.index=1;route.hechos=new Set();route.cerco=null;route.locked=false;mode='fight';cards=[];route.banner=0;foes=[];reserve=[];route.wait=0;route.cam=A1.x-420;p.x=400;p.y=424;const paso=n=>{for(let i=0;i<n;i++){p.hp=Math.max(p.hp,1);p.inv=9;freeze=0;tick();}};press('right');paso(20);release('right');"
    for v in ("Alameda", "Ramadas"):
        abre(pg, v)
        r = run(pg, LLEGA + "const cam=route.cam,a=[route.locked,route.cerco?.id===A1.id,route.safe.index];paso(60);const n=foes.length+reserve.length;press('right');paso(200);release('right');const b=[Math.round(route.cam-cam),p.x<=930,route.locked,foes.length+reserve.length];const hp=p.hp=50,sc=route.safe.hp;let g=0;const vio=[];while(route.cerco&&g++<4000){vio.push(route.libre==null);for(const e of foes)if(!e.nace)e.hp=0;paso(1);}return [a,n,b,g<4000,vio.every(Boolean),route.libre!=null,route.safe.index,p.hp-1,route.hechos.has(A1.id)];")
        ok(r[0] == [True, True, 1] and r[1] > 0 and r[2][:3] == [0, True, True] and r[2][3] > 0, f"{v}: al llegar se cierra, sueltan a su gente y la cámara no se mueve", r)
        ok(r[3] and r[4] and r[5] and r[6] == 1 and r[8], f"{v}: se abre al caer el último, la flecha aparece recién ahí, y no cuenta como puerta", r)
    abre(pg, "Alameda")
    r = run(pg, LLEGA + "const id=route.cerco.id,guardado=JSON.stringify(Alameda.load('lamon'));paso(30);p.hp=50;while(route.cerco){for(const e of foes)if(!e.nace)e.hp=0;paso(1);}const vida=p.hp;press('right');paso(90);const otra=route.cerco?.id===id;return [vida,otra,guardado===JSON.stringify(Alameda.load('lamon'))];")
    ok(r[0] == 64 and not r[1] and r[2], "despejar la pantalla devuelve 14 de vida, no se repite al seguir, y no escribe un punto de control", r)
    r = run(pg, "route.hechos=new Set(['c1400']);const l=[...via.cercos].filter(q=>q.i===1).map(q=>q.id);const s={...Alameda.create('lamon',false)};return [s.hechos===undefined||s.hechos.size===0,l,Object.keys(s.safe).some(k=>/cerco|hechos/.test(k))]")
    ok(r[0] and len(r[1]) >= 1 and not r[2], "al retomar, los cercos del tramo se pelean de nuevo, y la partida guardada no cambia de forma", r)
    r = pg.evaluate("()=>[Alameda,Ramadas,Fonda,Combinacion].map(v=>[v.id,(v.cercos||[]).map(q=>[q.i,q.x]),v.sectors.map(s=>s.gate)])")
    ok(all(all((i == 0 or g[i - 1] < x) and (i >= len(g) or g[i] is None or x < g[i]) for i, x in c) for _, c, g in r) and all(len({x for _, x in c}) == len(c) for _, c, _ in r), "cada pantalla cerrada queda entre dos puertas, y ninguna se repite", r)

    # ---------- Los Héroes ----------
    abre(pg, "Combinacion")
    r = run(pg, "const V=Combinacion,j=()=>({x:400,y:424}),va=(horda,hechos,cam)=>{const r={...route,safe:{...route.safe,index:1},horda,hechos:new Set(hechos),cerco:null,locked:false,stairs:0,cam};const q=j();for(let i=0;i<900&&!r.locked&&!r.stairs;i++){q.x+=4;V.travel(r,q);}return [!!r.locked,r.cerco?.id??null,!!r.stairs];};"
                "const c=va(undefined,[],1900).slice();return [c,va({fase:'pasa',premio:false},[],1900),va({fase:'fin',premio:true},[],1900),va({fase:'fin',premio:true},[c[1]],1900)];")
    ok(r[0][0] and r[0][1] and r[2] == r[0] and not r[1][0] and not r[1][2] and r[3] == [False, None, True], "la horda se puede dejar pasar; al tren no se sube nadie sin pelear en el andén de la Línea 2", r)

    # ---------- la flecha ----------
    r = pg.evaluate("""()=>{const c=document.createElement('canvas');c.width=960;c.height=540;const g=c.getContext('2d',{willReadFrequently:true});const f=(n,q)=>{g.clearRect(0,0,960,540);Cercos.flecha(g,n,q);const d=g.getImageData(0,0,960,540).data;let x0=960,x1=0,y0=540,y1=0,s=0;for(let i=3;i<d.length;i+=4)if(d[i]>20){const k=(i-3)/4,x=k%960,y=k/960|0;x0=Math.min(x0,x);x1=Math.max(x1,x);y0=Math.min(y0,y);y1=Math.max(y1,y);s+=d[i];}return [x0,x1,y0,y1,s];};
      const v=[];for(let n=20;n<150;n+=2)v.push(f(n,false)[4]);const a=f(40,true),b=f(97,true);return [f(60,false),Math.max(...v)/Math.min(...v),a.join()===b.join(),f(Cercos.DURA+20,false)[4]];}""")
    ok(r[0][0] > 700 and r[0][1] < 960 and r[0][2] > 150 and r[0][3] < 330, "se ve a la derecha, bajo el marcador y sobre los botones", r[0])
    ok(r[1] < 1.12 and r[2] and r[3] == 0, "late sin parpadear, con movimiento reducido queda quieta, y se va sola", r[1:])
    r = run(pg, "const L=[];route.libre=steps;foes=[];route.locked=false;L.push(conFlecha());foes=[{x:1,y:1}];L.push(conFlecha());foes=[];route.locked=true;L.push(conFlecha());route.locked=false;return L.map(v=>typeof v==='number'?v>=0:!!v)")
    ok(r[0] and not r[1] and not r[2], "con rivales o con la pantalla cerrada no hay flecha", r)
    ok(not fallos, "sin errores", fallos[:3]); b.close()
ayuda.resumen("test-cercos")
