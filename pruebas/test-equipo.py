"""D06 · Las armas en los nueve cuerpos.

La matriz de la ficha: 8 luchadores × 3 equipos × 2 orientaciones (48), cada una a las tres profundidades (381, 421 y 467), y
ademas las cuatro armas de la calle. Lo que se vigila:
 · bate, letrero y semaforo se toman con DOS manos: en cada paso del golpe, y al caminar, las dos caen sobre el mango; los brazos
   no se estiran para alcanzar, y cuando cae el daño la punta ya esta adelante;
 · el choripan sale de la reja en la mano, y se suelta adelante sin pasar por la cara;
 · el arma se ve, va del lado que corresponde y cambia de lado al girar; el rostro queda libre;
 · los textos no se leen al reves; al caminar nada salta; ;
 · la empanada sale de la boca del tubo, y el alcance y el daño son los de siempre;
 · al agotarse no queda rastro, y en pausa nada se mueve. Medir el cuerpo cuesta una vez, en la carga.
Que se vea BIEN no lo dice esta prueba: eso se mira en una captura.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
import ayuda
from ayuda import ok

INY = (Path(ayuda.RAIZ) / "demo.js").read_text(encoding="utf-8").replace("  return {open,prepare", "window.probe=f=>eval(f);return {open,prepare")
# `nace` deja la escena vacia y quieta; `huella` compara dos cuadros y dice cuanto cambio, hacia que lado y si toco la cara.
BASE = """const nace=(y,cara)=>{cancelAnimationFrame(frame);clearInput();reset();mode='fight';p.x=480;p.y=y;p.face=cara;foes=[];reserve=[];next=1e9;now=0;steps=500;draw();};
const foto=()=>{const n=next;next=0;draw();next=n;return ctx.getImageData(0,0,ctx.canvas.width,490*scale);};
const ancla=(i=0)=>{const c=anclas.get(art[1]).fijas[i],b=atlas[hero.id][i],z=hondo(p.y),e=177*z/b[3],P=q=>[p.x+p.face*(-b[2]*e/2+offsets[hero.id][i]+q[0]*e),p.y-177*z+4+q[1]*e];return {z,cima:P(c.cima),cinta:P(c.cinta),mano:P(c.mano)};};
// Con `vacio` (la misma escena sin nadie) la cara cuenta solo por DENTRO: el borde suavizado de la silueta cambia aunque el arma pase por detrás de la cabeza.
const huella=(a,b,c,vacio)=>{let n=0,sx=0,cara=0,arriba=0;const es=i=>Math.abs(a.data[i]-vacio.data[i])+Math.abs(a.data[i+1]-vacio.data[i+1])+Math.abs(a.data[i+2]-vacio.data[i+2])>=24;const W=a.width,x0=c.cima[0],y0=c.cima[1];for(let y=(p.y-205)*scale|0;y<a.height;y++)for(let x=(p.x-190)*scale|0;x<(p.x+190)*scale;x++){const i=(y*W+x)*4;
  if(Math.abs(a.data[i]-b.data[i])+Math.abs(a.data[i+1]-b.data[i+1])+Math.abs(a.data[i+2]-b.data[i+2])>30){n++;const X=x/scale,Y=y/scale;sx+=X;const u=(X-x0)*p.face/c.z,v=(Y-y0)/c.z;if(u>-6&&u<13&&v>9&&v<33&&(!vacio||[0,-4,4,-W*4,W*4].every(k=>es(i+k))))cara++;}}
  return {n:Math.round(n/scale/scale/c.z/c.z),lado:n?(sx/n-p.x)*p.face:0,cara};};
const MUDO=['tanque','arnes','correa','mangueraBombero','lanza','delantal','tambor','manilla','tubo','fogonazo','choripan','empanada','rastro','chorro','charco'];
const desnudo=f=>{const g={};for(const k of MUDO){g[k]=Armas[k];Armas[k]=()=>{};}const b=Cuerpos.brazo,e=Cuerpos.estela,d=Alameda.dibujaArma;Cuerpos.brazo=Cuerpos.estela=Alameda.dibujaArma=()=>{};try{return f();}finally{Object.assign(Armas,g);Cuerpos.brazo=b;Cuerpos.estela=e;Alameda.dibujaArma=d;}};
const en=(M,q)=>{const v=M.transformPoint(new DOMPoint(q[0],q[1]));return [v.x/scale,v.y/scale];};
/* `mira` dibuja un cuadro y anota lo que importa: cada mano (centro, giro de la muñeca, cuanto cierra atravesada) y donde quedo la
   pieza. `sobre` da la posicion de un punto de la pantalla en las coordenadas de la pieza. */
const mira=(f=()=>draw())=>{const R=[],pon=(o,k,g)=>{const v=o[k];R.push(()=>o[k]=v);o[k]=g(v);},o={manos:[],pan:null},M={};
  pon(Cuerpos,'brazo',v=>(g,i,D,U,B,k,que)=>{if(que!=='brazo')o.manos[k?0:1]??={H:en(g.getTransform(),B.H),muneca:Math.abs(B.muneca),cierra:B.cierra,estira:B.estira,abre:(()=>{const a=Math.atan2(B.S[1]-B.E[1],B.S[0]-B.E[0]),b=Math.atan2(B.W[1]-B.E[1],B.W[0]-B.E[0]);return Math.round(Math.abs(Math.atan2(Math.sin(a-b),Math.cos(a-b)))*180/Math.PI);})(),E:en(g.getTransform(),B.E)};return v(g,i,D,U,B,k,que);});
  pon(Alameda,'dibujaArma',v=>(g,...k)=>{M.larga=g.getTransform();return v(g,...k);});for(const n of ['lanza','tubo'])pon(Armas,n,v=>(g,...k)=>{M[n]=g.getTransform();return v(g,...k);});
  pon(Armas,'mangueraBombero',v=>(g,O,P,th,C,a)=>{o.manga={P:en(g.getTransform(),P),C:en(g.getTransform(),C),th};return v(g,O,P,th,C,a);});pon(Armas,'tanque',v=>(g,n,...k)=>{const m=g.getTransform();o.tanque={arriba:en(m,[0,-34]),abajo:en(m,[0,34]),nivel:n};return v(g,n,...k);});
  pon(Armas,'manilla',v=>(g,x,y,a)=>{M.manilla=[en(g.getTransform(),[x,y]),a];return v(g,x,y,a);});
  pon(Armas,'choripan',v=>g=>{const m=g.getTransform(),q=en(m,[0,0]);if(q[1]>200&&Math.hypot(m.a,m.b)/scale>.74)o.pan=q;return v(g);});
  try{f();}finally{for(const r of R)r();}
  const T=M.larga||M.lanza||M.tubo,I=T?.inverse();o.manilla=M.manilla;o.largo=T?Math.hypot(T.a,T.b)/scale/hondo(p.y):1;o.sobre=q=>{const v=I.transformPoint(new DOMPoint(q[0]*scale,q[1]*scale));return [v.x,v.y];};o.punta=(x,y=0)=>en(T,[x,y]);return o;};
/* Lo que se VE: cuanta mano asoma en su sitio, y cuanta pieza sale por cada lado del puño. */
const disco=(a,b,[x,y],r)=>{let n=0;const W=a.width;for(let Y=(y-r)*scale|0;Y<(y+r)*scale;Y++)for(let X=(x-r)*scale|0;X<(x+r)*scale;X++){if(Math.hypot(X/scale-x,Y/scale-y)>r)continue;const i=(Y*W+X)*4;if(Math.abs(a.data[i]-b.data[i])+Math.abs(a.data[i+1]-b.data[i+1])+Math.abs(a.data[i+2]-b.data[i+2])>30)n++;}return Math.round(n/scale/scale);};
const sinManos=f=>{const v=Cuerpos.brazo;Cuerpos.brazo=(g,i,D,U,B,k,que='todo')=>que==='mano'?0:v(g,i,D,U,B,k,'brazo');try{return f();}finally{Cuerpos.brazo=v;}};
const sinPieza=f=>{const a=Armas.lanza,b=Armas.tubo,c=Alameda.dibujaArma,d=Armas.manilla,e=Armas.mangueraBombero;Armas.mangueraBombero=Armas.lanza=Armas.tubo=Armas.manilla=Alameda.dibujaArma=()=>{};try{return f();}finally{Armas.mangueraBombero=e;Armas.lanza=a;Armas.tubo=b;Armas.manilla=d;Alameda.dibujaArma=c;}};
"""

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox"])
    pg = b.new_page(viewport={"width": 960, "height": 540}); pg.set_default_timeout(15000)
    fallos = []; pg.on("pageerror", lambda e: fallos.append(str(e)))
    pg.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript", body=INY))
    pg.goto(ayuda.servidor()); pg.wait_for_timeout(300); pg.evaluate("ended||toTitle()"); pg.wait_for_selector("#title.ready")
    run = lambda js: pg.evaluate("s=>probe(s)", "(()=>{" + BASE + js + "})()")
    HS = pg.evaluate("GRILLA.filter(h=>h.power).map(h=>h.id)")
    ok(len(HS) == 9, "nueve luchadores", HS)
    for h in HS:
        pg.evaluate("async h=>{if(probe('mode')!=='off')probe('exit()');await Arena.open(GRILLA.find(x=>x.id===h),false);}", h)
        # ---------- las medidas ----------
        m = run("nace(421,1);const c=anclas.get(art[1]),o=[];for(const i of [0,3]){const a=ancla(i);o.push([a.cima[0]-p.x,p.y-a.cima[1],a.cinta[0]-p.x,a.mano[0]-p.x,p.y-a.mano[1]].map(Math.round));}return [c.fijas.length,c.marcha.length,o]")
        g, q = m[2]
        ok(m[:2] == [6, 8] and abs(g[0]) < 14 and 165 < g[1] < 176 and abs(g[2]) < 14 and 28 < g[3] < 62 and 105 < g[4] < 146 and 60 < q[3] < 105 and 115 < q[4] < 148, h + ": coronilla, cintura y puño medidos sobre sus seis poses y su marcha", m)
        # ---------- 3 equipos x 2 lados x 3 profundidades ----------
        # `a` es el mismo cuerpo, en la misma pose, con las armas y los brazos mudos: la diferencia es lo que se lleva puesto.
        for eq, minimo in (("terremoto", 3000), ("parrilla", 5000), ("bazuca", 1500)):
            r = run("const o=[];for(const cara of [1,-1])for(const y of [381,421,467]){nace(y,cara);const c=ancla(3),antes=foto();p.eq=Equipo.nuevo('%s');const a=desnudo(foto),f=foto();p.eq=null;o.push({...huella(a,f,c),queda:huella(antes,foto(),c).n});}return o" % eq)
            ok(all(v["n"] > minimo and v["cara"] <= 4 for v in r), f"{h} + {eq}: se ve, hacia los dos lados y a las tres profundidades, con el rostro libre", r)
            ok(max(v["n"] for v in r) < min(v["n"] for v in r) * 1.35, f"{h} + {eq}: mide lo mismo respecto del cuerpo en cualquier parte del piso", [v["n"] for v in r])
            ok(all(v["queda"] == 0 for v in r), f"{h} + {eq}: al quitarlo no queda rastro", [v["queda"] for v in r])
        # ---------- las de la calle: las manos EN el mango, en cada paso del golpe ----------
        r = run("""const o=[];via=Alameda;for(const id of ['bate','letrero','semaforo','baston'])for(const cara of [1,-1]){nace(421,cara);p.arma={id,usos:2};const T=armaDe(id),v={id,lejos:0,fuera:0,estira:0,cara:0,salto:0,n:0};let ant=null;
          const px=p.x;p.x=-600;const vacio=foto();p.x=px;press('hit');release('hit');for(let i=0;i<=T.wind+T.active+T.recover+1;i++){if(i)tick();const m=mira(),c=ancla(3),f=foto(),d=desnudo(foto);v.n++;v.cara=Math.max(v.cara,huella(d,f,c,vacio).cara);
            const manos=Cuerpos.LARGAS[id].una?[m.manos[0]]:m.manos;for(const q of manos){const L=m.sobre(q.H);v.lejos=Math.max(v.lejos,Math.abs(L[1]));v.muneca=Math.max(v.muneca||0,q.muneca);if(m.largo>.75)v.cierra=Math.max(v.cierra||0,q.cierra);if(L[0]<(id==='bate'||id==='baston'?-9:-37)||L[0]>{bate:26,baston:16,letrero:84,semaforo:58}[id])v.fuera++;}
            for(const q of m.manos)v.estira=Math.max(v.estira,q.estira);if(p.attack&&p.age===T.wind)v.toca=Math.round((m.punta(Cuerpos.LARGAS[id].filo[1])[0]-p.x)*cara);
            const g=m.punta(0);if(ant)v.salto=Math.max(v.salto,Math.hypot(g[0]-ant[0],g[1]-ant[1]));ant=g;}
          o.push(v);p.arma=null;}return o""")
        ok(all(v["n"] > 15 and v["lejos"] < 2.6 and v["fuera"] == 0 for v in r), h + ": bate, letrero y semáforo a DOS manos y el bastón a una, sobre el mango en todos los pasos del golpe", r)
        ok(all(v["estira"] <= 1.101 for v in r), h + ": los brazos no se alargan para alcanzar", [(v["id"], v["estira"]) for v in r])
        ok(all(v["cara"] <= 6 for v in r), h + ": el golpe entero deja el rostro libre", [(v["id"], v["cara"]) for v in r])
        # (hasta 6 de 456, por dentro de la silueta. Antes era 22 y contaba el borde suavizado, que cambia aunque el arma pase por detras de la cabeza)
        ok(all(v["toca"] > T for v, T in zip(r, (100, 100, 128, 128, 145, 145, 105, 105))), h + ": en el paso en que cae el daño, la punta ya está adelante", [(v["id"], v["toca"]) for v in r])
        ok(all(v["muneca"] <= .95 for v in r), h + ": en el golpe la muñeca no gira más de lo que gira una muñeca", [(v["id"], round(v["muneca"], 2)) for v in r])
        # ---------- COMO SE TOMA: quieto, usando, caminando (un ciclo entero) y esquivando, con las seis cosas de dos manos ----------
        # La mano cae en SU empuñadura, cierra atravesada, se ve entera, y la pieza asoma por los dos lados del puño.
        r = run("""const o=[];via=Alameda;for(const id of ['terremoto','bazuca','parrilla','bate','letrero','semaforo'])for(const cara of [1,-1]){
          const v={id,cara,n:0,lejos:0,cierra:0,muneca:0,visible:999,asoma:999,codo:0};let ant=null;
          const mide=foto2=>{const m=mira();v.n++;let pares;
            if(id==='terremoto')pares=[[0,m.manga.P,...[-15].map(d=>[m.manga.P[0]+p.face*Math.cos(m.manga.th)*d*hondo(p.y),m.manga.P[1]+Math.sin(m.manga.th)*d*hondo(p.y)])],[1,m.punta(0,0),m.punta(-4.5,ladoA),m.punta(4,ladoB)]];
            else if(id==='bazuca')pares=[0,1].map(k=>[k,m.punta(Armas.PUNOS[k]-1,17),m.punta(Armas.PUNOS[k],3),null]);
            else if(id==='parrilla'){if(!m.manilla)return;const [q,a]=m.manilla,z=hondo(p.y),P=d=>[q[0]+p.face*Math.cos(a)*d*z,q[1]+Math.sin(a)*d*z];pares=[[0,q,P(12),P(-13)]];}
            else pares=[0,1].map(k=>{const L=m.sobre(m.manos[k].H);return [k,m.punta(L[0]),id==='bate'||k?null:m.punta(L[0]+20),id==='bate'||!k?null:m.punta(L[0]-13)];});
            for(const [k,ideal] of pares){const q=m.manos[k];v.lejos=Math.max(v.lejos,Math.hypot(q.H[0]-ideal[0],q.H[1]-ideal[1]));v.cierra=Math.max(v.cierra,q.cierra);v.muneca=Math.max(v.muneca,q.muneca);}
            if(foto2){const f=foto(),s=sinManos(foto),t=sinPieza(foto);for(const [k,,A,B] of pares){v.visible=Math.min(v.visible,disco(f,s,m.manos[k].H,10));for(const L of [A,B])if(L)v.asoma=Math.min(v.asoma,disco(f,t,L,5));}}
            const c=m.manos.map(q=>[q.E[0]-p.x,q.E[1]-p.y]);if(ant&&foto2!==0)for(const k of [0,1])v.codo=Math.max(v.codo,Math.hypot(c[k][0]-ant[k][0],c[k][1]-ant[k][1]));ant=c;};
          const ladoA=13,ladoB=-13;nace(421,cara);if(Equipo.TIPOS[id])p.eq=Equipo.nuevo(id);else p.arma={id,usos:2};
          mide(true);if(id==='terremoto'){press('hit');for(let i=0;i<10;i++){tick();now+=1/60;}mide(true);release('hit');for(let i=0;i<12;i++)tick();}
          ant=null;const d=cara>0?'right':'left';press(d);for(let i=0;i<50;i++){tick();if(i%5===4)mide(i%10===9);}release(d);ant=null;press('dodge');release('dodge');for(let i=0;i<5;i++)tick();mide(true);ant=null;for(let i=0;i<20;i++)tick();mide(true);o.push(v);p.eq=null;p.arma=null;}return o""")
        ver = [(v["id"], v["cara"], {k: round(v[k], 2) for k in ("lejos", "cierra", "muneca", "visible", "asoma", "codo")}) for v in r]
        ok(all(v["n"] >= 11 and v["lejos"] < 1.6 for v in r), h + ": cada mano cae en su empuñadura, quieto, caminando y esquivando", ver)
        ok(all(v["cierra"] < (.72 if v["id"] in ("letrero", "semaforo") else .5) and v["muneca"] <= .76 for v in r), h + ": el puño cierra atravesado sobre lo que toma, con la muñeca en su rango", ver)
        ok(all(v["visible"] > 130 for v in r), h + ": los puños se ven enteros, nada los tapa", ver)
        ok(all(v["asoma"] > 9 for v in r), h + ": lo que se empuña asoma por los dos lados del puño", ver)
        ok(all(v["codo"] < 10 for v in r), h + ": al caminar los codos no saltan de lado", ver)
        # ---------- UN BATEADOR DIESTRO ----------
        r = run("""const o=[];via=Alameda;for(const id of ['bate','letrero','semaforo'])for(const cara of [1,-1]){nace(421,cara);p.arma={id,usos:2};const T=armaDe(id),v={id,cruza:0,orden:99,junta:[99,0],avanza:[],T:T.wind};press('hit');release('hit');
          const z=hondo(421),X=q=>Math.round((q[0]-p.x)*cara/z),Y=q=>Math.round((p.y-q[1])/z);
          for(let i=0;i<=T.wind+T.active+T.recover;i++){if(i)tick();const m=mira(),[c,l]=m.manos,a=m.sobre(c.H)[0],b=m.sobre(l.H)[0];v.orden=Math.min(v.orden,a-b);v.junta=[Math.min(v.junta[0],a-b),Math.max(v.junta[1],a-b)];
            const s=(p,q,r)=>(q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0]);if(s(c.E,c.H,l.E)*s(c.E,c.H,l.H)<0&&s(l.E,l.H,c.E)*s(l.E,l.H,c.H)<0){const A=c.H[0]-c.E[0],B=c.H[1]-c.E[1],C=l.H[0]-l.E[0],D=l.H[1]-l.E[1],k=((l.E[0]-c.E[0])*D-(l.E[1]-c.E[1])*C)/(A*D-B*C),q=[c.E[0]+A*k,c.E[1]+B*k],r=Math.min(Math.hypot(q[0]-c.H[0],q[1]-c.H[1]),Math.hypot(q[0]-l.H[0],q[1]-l.H[1]))/z;if(r>12){v.cruza++;(v.en??=[]).push([i,Math.round(r)]);}}
            const M=[(c.H[0]+l.H[0])/2,(c.H[1]+l.H[1])/2],P=m.punta(Cuerpos.LARGAS[id].filo[1]);if(!i)v.guardia=[X(M),Y(M),X(P),Y(P)];if(i<=T.wind)v.avanza.push(X(M));if(p.attack&&p.age===T.wind)v.toca=[X(M),Y(M),X(P),Y(P),c.abre,l.abre];if(i===T.wind+T.active)v.sale=[X(M),Y(M),X(P),Y(P)];}
          o.push(v);p.arma=null;}return o""")
        ok(all(v["orden"] > 9 for v in r), h + ": la mano de atrás arriba y la de adelante en la base; no se cambian nunca", r)
        ok(all(v["junta"][1] - v["junta"][0] < 1.5 and v["junta"][1] < 24 for v in r), h + ": las dos manos van juntas todo el golpe", [v["junta"] for v in r])
        ok(all(v["cruza"] == 0 for v in r), h + ": los antebrazos no se cruzan en ningún paso", [(v["id"], v["cruza"], v.get("en"), v["T"]) for v in r])
        ok(all(v["guardia"][0] < -3 and 96 < v["guardia"][1] < 132 and v["guardia"][2] < v["guardia"][0] - 15 and v["guardia"][3] > v["guardia"][1] + 45 for v in r), h + ": en guardia, manos al hombro de atrás y la punta arriba y atrás", [v["guardia"] for v in r])
        ok(all(v["toca"][0] > 28 and v["toca"][2] > v["toca"][0] + 55 and abs(v["toca"][3] - v["toca"][1]) < 45 and min(v["toca"][4:]) >= 95 for v in r), h + ": en el contacto, los dos brazos extendidos en V y el arma horizontal adelante", [v["toca"] for v in r])
        ok(all(v["sale"][2] > v["sale"][0] and v["sale"][3] > v["sale"][1] + 14 for v in r), h + ": a la salida la punta termina arriba y por delante", [v["sale"] for v in r])
        # ---------- UN BOMBERO ----------
        r = run("""const o=[];for(const cara of [1,-1])for(const usa of [0,1,2]){nace(421,cara);p.eq=Equipo.nuevo('terremoto');const d=cara>0?'right':'left';if(usa===1){press('hit');for(let i=0;i<14;i++){tick();now+=1/60;}}if(usa===2){press(d);for(let i=0;i<17;i++)tick();}
          const m=mira(),z=hondo(421),[c,l]=m.manos,q=m.punta(Armas.UNION,Armas.ALTO),h=Cuerpos.DATOS[hero.id].hombros[0][1]*177/Cuerpos.DATOS[hero.id].caja[1];release('hit');release(d);
          o.push({usa,separa:Math.round(Math.hypot(c.H[0]-l.H[0],c.H[1]-l.H[1])/z),atras:Math.round((l.H[0]-c.H[0])*cara/z),baja:Math.round((c.H[1]-l.H[1])/z),mano:Math.hypot(m.manga.P[0]-c.H[0],m.manga.P[1]-c.H[1]),union:Math.hypot(q[0]-m.manga.C[0],q[1]-m.manga.C[1]),arriba:Math.round((p.y-m.tanque.arriba[1])/z-(173-h)),abajo:Math.round((p.y-m.tanque.abajo[1])/z),lado:Math.round((m.tanque.arriba[0]-p.x)*cara/z)});}return o""")
        ok(all(v["mano"] < 1.2 and v["union"] < .5 for v in r), h + ": la mano de atrás toma la manguera, y la manguera llega entera al pitón", r)
        ok(all(36 <= v["separa"] <= 66 and v["atras"] > 30 and v["baja"] > 5 for v in r), h + ": como un bombero: una mano adelante, a un brazo, y la otra junto a la cadera", r)
        ok(all(-4 <= v["arriba"] <= 11 and 74 <= v["abajo"] <= 96 and v["lado"] < -14 for v in r), h + ": la mochila va pegada a la espalda, de los hombros a la cintura", r)
        # ---------- la parrilla: la mano va a la reja, trae el choripan y lo suelta adelante ----------
        r = run("""const o=[];for(const cara of [1,-1]){nace(421,cara);p.eq=Equipo.nuevo('parrilla');const z=hondo(421),q=[];press('hit');tick();release('hit');for(let i=0;i<13;i++){if(i)tick();const m=mira(),c=m.pan,H=m.manos[0].H;q.push([Math.round(c?Math.hypot(c[0]-H[0],c[1]-H[1]):-1),Math.round((c?c[0]-p.x:0)*cara/z),Math.round(c?(p.y-c[1])/z:0),huella(desnudo(foto),foto(),ancla(3)).cara]);}o.push(q);}return o""")
        for q in r:
            mano = q[:4]; vuelo = q[5:]
            ok(all(0 <= v[0] < 9 for v in mano) and q[0][1] < -28 and 60 < q[0][2] < 92, h + ": toma el choripán de la reja y lo lleva en la mano", q)
            ok(all(abs(b[1] - a[1]) < 60 and abs(b[2] - a[2]) < 60 for a, b in zip(q, q[1:])) and vuelo[-1][1] > 100 and all(v[3] <= 9 for v in q), h + ": lo suelta adelante, sin saltos y sin pasar por la cara", q)
        # ---------- al caminar no salta ----------
        r = run("""nace(421,1);p.eq=Equipo.nuevo('terremoto');const G=Armas.tanque,o=[];Armas.tanque=(g,...k)=>{const M=g.getTransform();const c=anclas.get(art[1]),an=p.moving?c.marcha[marchaDe(art[1],atlas[hero.id][1]).orden[Math.floor(p.stride*12+1e-6)%10]]:c.fijas[3],b=p.moving?[384,354,marchaDe(art[1],atlas[hero.id][1]).dx]:[atlas[hero.id][3][2],atlas[hero.id][3][3],offsets[hero.id][3]*atlas[hero.id][3][3]/177/hondo(p.y)],cab=(-b[0]/2+b[2]+an.cima[0])*177*hondo(p.y)/b[1];o.push([M.e/scale-p.x-cab,p.y-M.f/scale,Math.hypot(M.a,M.b)/scale]);return G(g,...k);};
          try{p.moving=false;draw();press('right');for(let i=0;i<30;i++){tick();draw();}}finally{Armas.tanque=G;release('right');p.eq=null;}return o""")
        ok(len(r) == 31 and max(abs(v[0] - r[0][0]) for v in r) < 13 and max(abs(v[1] - r[0][1]) for v in r) < 7 and max(abs(v[2] - r[0][2]) for v in r) < .01, h + ": la mochila sigue la espalda al caminar (medida desde la cabeza), sin saltos ni cambios de tamaño", [r[0], max(abs(v[0] - r[0][0]) for v in r), max(abs(v[1] - r[0][1]) for v in r)])
        # ---------- lo que se lanza ----------
        r = run("""const o=[];for(const cara of [1,-1]){nace(421,cara);p.eq=Equipo.nuevo('bazuca');const F=Armas.empanada,T=Armas.tubo;let q=null,boca=null;
          Armas.empanada=(g,k)=>{const M=g.getTransform();if(k===1.1)q=[M.e/scale,M.f/scale];return F(g,k);};Armas.tubo=(g,a)=>{const B=g.getTransform().transformPoint(new DOMPoint(Armas.BOCA,0));boca=[B.x/scale,B.y/scale];return T(g,a);};
          try{press('hit');tick();draw();release('hit');}finally{Armas.empanada=F;Armas.tubo=T;}o.push({n:proy.length,d:q&&Math.round(Math.hypot(q[0]-boca[0],q[1]-boca[1])),hacia:q&&(q[0]-p.x)*cara>40});}return o""")
        ok(all(v["n"] == 1 and v["d"] is not None and v["d"] < 34 and v["hacia"] for v in r), h + ": la empanada sale de la boca del tubo", r)
    # ---------- el orden del golpe: cadera, tronco, manos, punta ----------
    r = pg.evaluate("""()=>['bate','letrero','semaforo','baston'].map(id=>{const T=Alameda.armas[id],L=Cuerpos.LARGAS[id],top=[0,0,0,0],en=[0,0,0,0];let a=null;for(let t=T.wind*.42;t<=T.wind+1e-6;t+=T.wind/200){const q=Cuerpos.golpe(id,t,T),v=[q.px,q.gira,q.g[0],[q.g[0]+q.d[0]*L.filo[1],q.g[1]+q.d[1]*L.filo[1],q.d[2]*L.filo[1]]];
      if(a)v.forEach((x,i)=>{const s=i<3?Math.abs(x-a[i]):Math.hypot(...x.map((y,k)=>y-a[3][k]));if(s>top[i]){top[i]=s;en[i]=t/T.wind;}});a=v;}return [id,...en.map(x=>+x.toFixed(2))];})""")
    ok(all(v[1] <= v[2] <= v[3] <= v[4] and v[4] > .85 for v in r), "el golpe se arma como en el béisbol: primero la cadera, luego el tronco, las manos y al final la punta", r)
    r = pg.evaluate("""()=>{const o=[];for(const id in Cuerpos.LARGAS){const T=Alameda.armas[id];let peor=0,salto=0,a=null;for(let t=-1;t<=T.wind+T.active+T.recover;t+=.05){const q=Cuerpos.golpe(id,t,T);peor=Math.max(peor,Math.abs(Math.hypot(...q.d)-1));if(a&&t>=0)salto=Math.max(salto,Math.hypot(q.g[0]-a[0],q.g[1]-a[1]));a=q.g;}o.push([id,peor,salto]);}return o;}""")
    ok(all(v[1] < 1e-6 and v[2] < 3 for v in r), "el arma no cambia de largo en el espacio: solo se ve más corta cuando apunta a quien mira", r)
    # ---------- el terremoto se vacia ----------
    r = run("""const o=[];nace(421,1);const D=Armas.tanque,c=document.createElement('canvas');c.width=60;c.height=110;const g=c.getContext('2d',{willReadFrequently:true});for(const n of [1,.75,.5,.25,0]){g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,60,110);g.translate(30,60);D(g,n,0,0);const d=g.getImageData(8,34,42,52).data;let k=0;for(let i=0;i<d.length;i+=4)if(d[i]>150&&d[i+1]<125&&d[i+2]<105)k++;o.push(k);}
      p.eq=Equipo.nuevo('terremoto');const T=Equipo.TIPOS.terremoto.pasos,v=[];for(const q of [T,T/2,T/10|0]){p.eq.pasos=q;v.push(mira().tanque.nivel);}return [o,v]""")
    ok(all(a > b * 1.25 for a, b in zip(r[0], r[0][1:])) and r[0][-1] < 40, "el terremoto de la mochila baja a la vista hasta quedar vacío", r[0])
    ok([round(x, 1) for x in r[1]] == [1, .5, .1], "el nivel es el tiempo que queda", r[1])
    # ---------- textos, agotamiento, pausa y costo ----------
    r = run("""const o=[],F=CanvasRenderingContext2D.prototype.fillText;CanvasRenderingContext2D.prototype.fillText=function(t,...k){if(['I','PARRILLERO','SANTA LUCÍA'].includes(t)){const M=this.getTransform();o.push([t,this.canvas===ctx.canvas,M.a*M.d-M.b*M.c>0]);}return F.call(this,t,...k);};
      try{for(const cara of [1,-1]){nace(421,cara);p.eq=Equipo.nuevo('parrilla');draw();p.eq=null;via=Alameda;p.arma={id:'letrero',usos:3};draw();p.arma=null;}}finally{CanvasRenderingContext2D.prototype.fillText=F;}return o""")
    ok(len(r) == 6 and all(v[1] and v[2] for v in r), "delantal y letrero se leen derechos mirando a los dos lados", r)
    r = run("nace(421,1);foes=[{x:700,y:421,hp:100,face:-1,cool:99,wind:0,hurt:0,stride:0,attack:0,dash:0,warn:0,rest:0,push:0}];p.eq=Equipo.nuevo('bazuca');let n=0;for(let i=0;i<600&&p.eq;i++){if(i%8===0){press('hit');release('hit');}const a=p.eq.municion;tick();if(!p.eq||p.eq.municion<a)n++;foes[0].hp=100;foes[0].x=700;}return [n,p.eq,steps-500]")
    ok(r[0] == 6 and r[1] is None and r[2] > 160, "seis empanadas y vuelve el puño, con la separación de siempre", r)
    r = run("nace(421,1);p.eq=Equipo.nuevo('parrilla');for(let i=0;i<20;i++)tick();pause();const a=foto(),s=p.eq.coccion,b=foto();let d=0;for(let i=0;i<a.data.length;i+=4)if(a.data[i]!==b.data[i])d++;const v=[d,p.eq.coccion===s];resume();cancelAnimationFrame(frame);return v")
    ok(r == [0, True], "en pausa el humo, las brasas y la cocción se detienen", r)
    r = run("const o=[];for(let i=0;i<3;i++){anclas.delete(art[1]);const t=performance.now();preparaAnclas();o.push(performance.now()-t);}nace(421,1);p.eq=Equipo.nuevo('parrilla');draw();const t=performance.now();for(let i=0;i<60;i++)draw();return [Math.min(...o),(performance.now()-t)/60]")
    ayuda.nota("medir el cuerpo: %.0f ms, una vez · un cuadro con delantal: %.1f ms" % tuple(r))
    ok(r[0] < 400 and r[1] < 16, "medir el cuerpo cuesta una vez en la carga, y vestirlo cabe en un cuadro", r)
    ok(not fallos, "sin errores de JavaScript", fallos[:3])
    b.close()
ayuda.resumen("test-equipo")
