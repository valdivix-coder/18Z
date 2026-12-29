"""F02 · El casco de minero de CODELKO, sus lingotes y las armas de treinta segundos.

Lo que se vigila:
 · las cuatro armas duran 1800 pasos (30 s) y un guardado de antes, con 1200 o menos, sigue valiendo;
 · en los nueve personajes y a los dos lados: el casco va puesto en TODAS las poses, sigue a la cabeza sin saltos, deja los ojos a la
   vista, y CODELKO nunca se lee al reves; la marca contrasta con su placa;
 · tirar usa los dibujos propios: el lingote va en el puño, se suelta en el paso 7 y nadie arma brazos;
 · un lingote por pulsacion, sin tocar a nadie antes de soltarlo; 34 al primero, que cae, y un rebote de 17 a UNO solo;
 · ocho lingotes y se le cae el casco; en pausa nada corre;
 · el casco aparece una vez en la vereda, se toma con las manos libres, se guarda solo en un control y no viaja al Metro.
Que se vea BIEN no lo dice esta prueba: eso se mira en una captura.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image
import ayuda
from ayuda import ok

INY = (Path(ayuda.RAIZ) / "demo.js").read_text(encoding="utf-8").replace("  return {open,prepare", "window.probe=f=>eval(f);return {open,prepare")
BASE = """const nace=(y=421,cara=1,x=480)=>{cancelAnimationFrame(frame);clearInput();reset();mode='fight';p.x=x;p.y=y;p.face=cara;foes=[];reserve=[];proy=[];next=1e9;now=0;steps=500;freeze=0;if(route){route.banner=0;route.cam=2450;route.locked=true;route.wait=-1e9;route.tomadas.add('C01');}p.eq=Equipo.nuevo('cobre');draw();};
const Z=(x,y=421,o={})=>({x,y,face:-1,hp:100,cool:999,wind:0,hurt:0,stride:0,attack:0,dash:0,warn:0,rest:0,push:0,...o});
const paso=(n=1)=>{for(let i=0;i<n;i++){freeze=0;next=1e9;tick();}};
const tira=()=>{press('hit');release('hit');};
const en=(M,q)=>{const v=M.transformPoint(new DOMPoint(q[0],q[1]));return [v.x/scale,v.y/scale];};
/* Un cuadro, y donde quedo cada cosa: el casco (cuantas veces, si se lee derecho, su ala), los lingotes de la escena y si se armaron brazos. */
const mira=()=>{const o={casco:null,veces:0,derecho:null,lingotes:[],brazos:0},S=Armas.casco,L=Armas.lingote,B=Cuerpos.brazo,D=CanvasRenderingContext2D.prototype.drawImage,n=next;
  Armas.casco=(g,d,k)=>{const M=g.getTransform(),q=en(M,[0,0]);if(q[1]>170){o.veces++;o.casco=q;o.cual=d;o.lee=1;}try{return S(g,d,k);}finally{o.lee=0;}};
  // si se lee derecho lo dice el dibujo final: la celda (la 1 trae la marca invertida) contra el espejo de la pantalla
  CanvasRenderingContext2D.prototype.drawImage=function(i,x,...k){if(i===Armas.cobre&&o.lee){const M=this.getTransform();o.derecho=(x===156)===(M.a*M.d-M.b*M.c<0);}return D.call(this,i,x,...k);};
  Armas.lingote=(g,k)=>{const q=en(g.getTransform(),[0,0]);if(q[1]>170)o.lingotes.push(q);return L(g,k);};Cuerpos.brazo=(...k)=>{o.brazos++;return B(...k);};
  try{next=0;draw();}finally{next=n;Armas.casco=S;Armas.lingote=L;Cuerpos.brazo=B;CanvasRenderingContext2D.prototype.drawImage=D;}return o;};
const foto=()=>{const n=next;next=0;draw();next=n;return ctx.getImageData(0,0,ctx.canvas.width,490*scale);};
const sin=f=>{const S=Armas.casco,L=Armas.lingote;Armas.casco=Armas.lingote=()=>{};try{return f();}finally{Armas.casco=S;Armas.lingote=L;}};
const cambia=(a,b,[x,y],w,h)=>{let n=0;const W=a.width;for(let Y=(y-h)*scale|0;Y<(y+h)*scale;Y++)for(let X=(x-w)*scale|0;X<(x+w)*scale;X++){const i=(Y*W+X)*4;if(Math.abs(a.data[i]-b.data[i])+Math.abs(a.data[i+1]-b.data[i+1])+Math.abs(a.data[i+2]-b.data[i+2])>40)n++;}return Math.round(n/scale/scale);};
// Los ojos: una caja a la altura de las cejas para abajo, desde la frente hacia atras. Medida en el dibujo quieto de cada personaje.
const ojos=()=>{const m=anclas.get(art[1]).fijas[0],b=atlas[hero.id][0],z=hondo(p.y),e=177*z/b[3];return [p.x+p.face*(-b[2]*e/2+offsets[hero.id][0]*z/hondo(p.y)+m.frente[0]*e-7*z),p.y-177*z+4+m.frente[1]*e+OJO[hero.id]*z];};
const OJO={elboris:23,eltono:21,falzate:22,lamami:21,lamon:23,tiaevelyn:21,pedrito:21,tatan:23};
"""

# ---------- el dibujo que se carga: contraste de la marca contra su placa, medido en el archivo ----------
HOJA = Path(ayuda.RAIZ) / "assets/cobre-02.webp"
im = Image.open(HOJA).convert("RGBA")
ok(im.size == (468, 90) and HOJA.stat().st_size < 30_000, "la hoja del casco es liviana", im.size)
lum = lambda c: sum(k * (v / 12.92 if v <= .03928 else ((v + .055) / 1.055) ** 2.4) for k, v in zip((.2126, .7152, .0722), (x / 255 for x in c)))
for n, x0 in (("mirando a la derecha", 0), ("con la marca invertida", 156)):
    px = [im.getpixel((x, y)) for x in range(x0 + 32, x0 + 92) for y in range(20, 60)]
    marca = sorted(lum(q[:3]) for q in px if q[3] > 250 and q[0] - q[2] > 110 and q[1] < 120)
    placa = sorted(lum(q[:3]) for q in px if q[3] > 250 and q[2] > 190)
    c = (placa[len(placa) // 2] + .05) / (marca[len(marca) // 2] + .05) if marca and placa else 0
    ok(len(marca) > 250 and c >= 4.5, f"casco {n}: el naranjo contrasta con su placa (4,5 a 1 o más)", (len(marca), round(c, 2)))
a, b_ = (im.crop((x + 30, 18, x + 94, 62)).convert("L") for x in (0, 156))
dif = lambda p, q: sum(abs(x - y) for x, y in zip(p.tobytes(), q.tobytes())) / (p.width * p.height)
ok(dif(a, b_) > 8, "las dos celdas no son la misma: una trae la marca invertida", dif(a, b_))

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox"])
    pg = b.new_page(viewport={"width": 960, "height": 540}); pg.set_default_timeout(15000)
    fallos = []; pg.on("pageerror", lambda e: fallos.append(str(e)))
    pg.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript", body=INY))
    pg.goto(ayuda.servidor()); pg.wait_for_timeout(300); pg.evaluate("ended||toTitle()"); pg.wait_for_selector("#title.ready")
    run = lambda js: pg.evaluate("s=>probe(s)", "(()=>{" + BASE + js + "})()")

    def abre(h):
        pg.evaluate("async h=>{if(probe('mode')!=='off')probe('exit()');Alameda.save(h,null);await Arena.open(GRILLA.find(x=>x.id===h),true);}", h)
        pg.wait_for_function("Armas.cobre&&(probe('hero.id')==='falzate'||probe('!!piezas'))")

    # ---------- las reglas ----------
    r = pg.evaluate("Object.entries(Equipo.TIPOS).map(([k,T])=>[k,T.pasos])")
    ok(r == [["terremoto", 1800], ["parrilla", 1800], ["bazuca", 1800], ["cobre", 1800]], "las cuatro armas duran 30 segundos de juego", r)
    r = pg.evaluate("""()=>{const e=(tipo,o)=>Equipo.restaurar({v:1,tipo,municion:0,pasos:1200,coccion:0,espera:0,...o});
      return [e('terremoto')?.pasos,e('parrilla',{municion:2,pasos:700})?.pasos,e('bazuca',{municion:6})?.pasos,
        e('cobre',{municion:8,pasos:1800})?.municion,...[{municion:0},{municion:9},{municion:3,espera:31},{municion:3,coccion:1},{municion:3,pasos:1801}].map(o=>e('cobre',o))];}""")
    ok(r == [1200, 700, 1200, 8, None, None, None, None, None], "un guardado de antes vale igual, y uno imposible del casco se descarta", r)
    r = pg.evaluate("""()=>{const q={x:500,y:421},F=(x,y,hp=36)=>({x,y,hp}),ya=F(500,421),n=l=>{const e=Equipo.rebota(q,[ya,...l],ya);return e?[ya,...l].indexOf(e):-1;};
      return [n([]),n([F(560,430),F(540,421),F(620,421)]),n([F(560,421,0),F(640,421)]),n([F(651,421)]),n([F(520,482)]),n([F(350,421)]),n([F(560,481)])];}""")
    ok(r == [-1, 2, 2, -1, -1, 1, 1], "rebota al más próximo de los vivos, hasta 150 de largo y 60 de carril; nunca al mismo", r)
    r = pg.evaluate("[0,7,28].map(n=>Equipo.arco(n).map(Math.round))")
    ok(r[0] == r[1] == [40, 112] and r[2] == [300, 0], "sale de la mano en el paso 7 y cae a los 300 en el 28", r)

    # ---------- los nueve cuerpos ----------
    HS = pg.evaluate("GRILLA.filter(h=>h.power).map(h=>h.id)")
    ok(len(HS) == 9, "nueve luchadores", HS)
    for h in HS:
        abre(h)
        r = run("""const o=[];for(const cara of [1,-1])for(const y of [381,421,467]){nace(y,cara);const v={n:0,uno:true,derecho:true,brazos:0,tira:[],salto:0};let ant=null;
          const mide=()=>{const m=mira(),z=hondo(y);v.n++;v.uno&&=m.veces===1;v.derecho&&=m.derecho===true;v.brazos+=m.brazos;v.tira.push(m.lingotes.length);if(ant)v.salto=Math.max(v.salto,Math.hypot(m.casco[0]-ant[0],m.casco[1]-ant[1])/z);ant=m.casco;return [m,z];};
          mide();press('hit');for(let i=0;i<16;i++){paso();if(!i)release('hit');const [m,z]=mide(),n=desdeTiro();if(n===6||n===7)(v.puño??=[]).push(m.lingotes[0]&&[Math.round((m.lingotes[0][0]-p.x)*cara/z),Math.round((p.y-m.lingotes[0][1])/z)]);}
          o.push(v);}return o""")
        ok(all(v["uno"] and v["n"] == 17 and v["derecho"] for v in r), h + ": el casco va puesto y CODELKO se lee derecho en todos los pasos, a los dos lados", r)
        ok(all(v["brazos"] == 0 for v in r), h + ": tirar usa sus propios dibujos, sin armar brazos", r)
        ok(all(v["tira"][0] == 0 and v["tira"][2:9] == [1] * 7 and max(v["tira"]) == 1 for v in r), h + ": un solo lingote a la vista, primero en el puño y después en el aire", [v["tira"] for v in r])
        ok(all(v["puño"][0] and v["puño"][1] and 66 < v["puño"][0][0] < 112 and 105 < v["puño"][0][1] < 146 and abs(v["puño"][1][0] - v["puño"][0][0]) < 14 and abs(v["puño"][1][1] - v["puño"][0][1]) < 14 for v in r), h + ": el lingote sale del puño estirado, sin saltar", [v["puño"] for v in r])
        r = run("""const o=[];for(const lado of [1,-1]){nace(421,lado);const f=foto(),q=sin(foto),c=ojos(),m=mira().casco;const z=hondo(p.y);o.push([cambia(f,q,c,8,4),cambia(f,q,[m[0],m[1]-9*z],16,8),Math.round((p.y-m[1])/z)]);}return o""")
        ok(all(v[0] <= 14 and v[1] > 380 and 148 < v[2] < 172 for v in r), h + ": el casco cubre la cabeza y deja los ojos a la vista", r)
        r = run("""const o=[];for(const lado of [1,-1]){const d=lado>0?'right':'left';nace(421,lado);press(d);let salto=0,ant=null,bien=true,x0=0,quieta=0;for(let i=0;i<60;i++){paso();const m=mira(),q=[m.casco[0]-p.x,m.casco[1]-p.y];bien&&=m.veces===1&&m.derecho;if(ant&&p.moving&&i>2)salto=Math.max(salto,Math.hypot(q[0]-ant[0],q[1]-ant[1]));ant=p.moving?q:null;
            if(i===30){press('hit');release('hit');}if(i>31&&!p.moving)quieta++;}release(d);o.push([bien,salto,quieta,p.eq.municion]);}return o""")
        ok(all(v[0] and v[1] < 9 and v[2] == 11 and v[3] == 7 for v in r), h + ": camina con el casco sin saltos, y al tirar se planta un instante, como al pegar", r)
        r = run("""const o=[];for(const lado of [1,-1])for(const que of ['kick','power','grip','dodge']){nace(421,lado);
          if(que==='power')Object.assign(p,{attack:12,kind:'power',age:5,mv:moves.power});else if(que==='grip'){foes=[Z(480+50*lado)];press('grab');release('grab');paso(4);}else{press(que);release(que);paso(5);}
          const m=mira(),z=hondo(p.y);o.push([que,m.veces,m.derecho,Math.round((p.y-(p.height||0)*z-m.casco[1])/z),Math.round((m.casco[0]-p.x)*lado/z)]);p.grip=null;}return o""")
        ok(all(v[1] == 1 and v[2] and 120 < v[3] < 175 and -30 < v[4] < 34 for v in r), h + ": al patear, usar el poder, agarrar y esquivar lo sigue llevando en la cabeza", r)
        r = run("nace(421,1);p.eq=null;const a=foto();p.eq=Equipo.nuevo('cobre');const f=foto();p.eq=null;const d=foto();let n=0,m=0;for(let i=0;i<a.data.length;i+=4){if(a.data[i]!==d.data[i])n++;if(a.data[i]!==f.data[i])m++;}return [n,m>800]")
        ok(r == [0, True], h + ": al terminar no queda rastro", r)

    # ---------- el combate ----------
    abre("pedrito")
    r = run("""nace();foes=[Z(700),Z(760),Z(800)];const v=[];tira();for(let i=0;i<70;i++){paso();v.push(foes.map(e=>100-e.hp).join());foes.forEach((e,j)=>{e.x=[700,760,800][j];e.push=0;});}return {fin:v.at(-1),serie:[...new Set(v)],n:p.eq.municion,ataques:p.attacks}""")
    ok(r["fin"] == "34,17,0" and r["serie"] == ["0,0,0", "34,0,0", "34,17,0"], "34 al primero y un solo rebote de 17: el tercero no recibe nada", r)
    ok(r["n"] == 7 and r["ataques"] == 1, "una pulsación gasta un lingote", r)
    r = run("""nace();const e=Z(505);foes=[e];tira();const v=[];for(let i=0;i<12;i++){paso();v.push([desdeTiro(),e.hp]);}return v""")
    ok(all(hp == 100 for n, hp in r if n < 7) and r[-1][1] == 66, "encima del rival tampoco pega antes de soltarlo", r)
    r = run("""const o=[];for(const [dx,dy,lado] of [[325,0,1],[345,0,1],[150,0,-1],[-150,0,1],[150,60,1]]){nace(400,lado);const e=Z(480+dx*lado,400+dy);foes=[e];tira();for(let i=0;i<60;i++){paso();e.x=480+dx*lado;}o.push(100-e.hp);}return o""")
    ok(r == [34, 0, 34, 0, 0], "llega a 300, solo hacia donde mira y en su carril", r)
    r = run("""nace();const e=Z(650);foes=[e];tira();let t=0;while(e.hp===100&&t++<40)paso();const v=[+(e.hurt).toFixed(2),e.botado-steps,e.haciaDonde];paso(30);return [...v,e.hurt>0,(paso(20),e.hurt)]""")
    ok(.66 <= r[0] <= .7 and 40 <= r[1] <= 42 and r[2] == 1 and r[3] is True and r[4] == 0, "al primero lo bota siete décimas de segundo", r)
    r = run("""nace();let lanza=[];for(let i=0;i<400&&p.eq;i++){tira();const a=p.eq.municion;paso();if(p.eq?.municion<a)lanza.push(steps);}const n=proy.filter(q=>q.fase==='vuela').length,c=proy.filter(q=>q.casco).length;press('hit');const f=fired;release('hit');tira();paso(3);return {tiros:lanza.length,min:Math.min(...lanza.slice(1).map((x,i)=>x-lanza[i])),eq:p.eq,n,c,puño:p.kind,ataca:p.attack>0||p.cool>0}""")
    ok(r["tiros"] == 8 and r["min"] >= 30 and r["eq"] is None, "ocho lingotes, separados por medio segundo, y pierde el casco", r)
    ok(r["n"] == 1 and r["c"] == 1 and r["puño"] == "hit" and r["ataca"], "el octavo sigue volando, el casco se le cae y vuelve el puño", r)
    r = run("""nace();let n=0;while(p.eq&&n<2000){paso();n++;}return n""")
    ok(r == 1800, "sin usarlo dura 1800 pasos", r)
    r = run("""nace();foes=[Z(700)];tira();paso(12);pause();const a=[p.eq.pasos,p.eq.espera,proy[0].x],f=foto();for(let i=0;i<30;i++)draw();const g=foto();let d=0;for(let i=0;i<f.data.length;i+=4)if(f.data[i]!==g.data[i])d++;const c=[p.eq.pasos,p.eq.espera,proy[0].x];resume();cancelAnimationFrame(frame);return [a.join()===c.join(),d]""")
    ok(r == [True, 0], "en pausa ni el casco ni el lingote en vuelo se mueven", r)
    r = run("""const o=[];nace();press('dodge');release('dodge');paso(4);tira();paso(3);o.push(p.eq.municion);nace();p.hurt=.2;tira();paso(3);o.push(p.eq.municion);nace();press('kick');release('kick');paso(2);o.push(p.kind,p.eq.municion);return o""")
    ok(r == [8, 8, "kick", 8], "esquivando o golpeado no tira, y la patada sigue libre", r)
    r = run("""nace();foes=[];tira();paso(90);return proy.length""")
    ok(r == 0, "el que no le pega a nadie cae y desaparece", r)
    r = run("""nace();const T=CanvasRenderingContext2D.prototype.fillText,o=[];CanvasRenderingContext2D.prototype.fillText=function(t,...k){o.push(t);return T.call(this,t,...k);};const L=Armas.lingote;let n=0;Armas.lingote=(g,k)=>{if(k===.8)n++;return L(g,k);};try{draw();}finally{CanvasRenderingContext2D.prototype.fillText=T;Armas.lingote=L;}paso(2);next=0;draw();return [o.find(t=>/CASCO/.test(t)),n,coach.textContent]""")
    ok(r[0] == "CASCO MINERO   30 S" and r[1] == 8 and "LANZA LINGOTE" in r[2], "el marcador muestra los segundos y los ocho lingotes, y la pista dice qué hacer", r)

    # ---------- el casco de la vereda ----------
    r = run("""const o={};nace();p.eq=null;route.tomadas.clear();route.locked=false;const L=via.recogidas(route);o.hay=[L.length,L[0].x,L[0].y,L[0].tipo];
      const va=()=>{p.x=L0.x-route.cam;p.y=L0.y;paso();};const L0=L[0];o.sector=via.sectors.findIndex(s=>L0.x<s.gate);
      p.x=L0.x-route.cam-60;p.y=L0.y;paso();o.lejos=!p.eq;va();o.toma=[p.eq?.tipo,p.eq?.municion,via.recogidas(route).length];
      nace();p.eq=null;route.tomadas.clear();p.arma={id:'bate',usos:2};va();const of=p.ofrece;paso();o.ofrece=[!!p.eq,of?.id,of===p.ofrece];press('equip');release('equip');o.cambia=[p.eq?.tipo,p.arma];
      const d=Alameda.decorado.find(o=>o.k==='arma');route.deco.b=[{id:d.id,x:route.cam+600,y:421}];p.x=600;p.y=421;paso();const tiene=p.ofrece?.tipo;press('equip');release('equip');o.vuelta=[tiene,p.arma?.id,p.eq];
      const c=Armas.cobre;Armas.cobre=null;route.tomadas.clear();o.sinDibujo=via.recogidas(route).length;Armas.cobre=c;return o""")
    ok(r["hay"] == [1, 3960, 440, "cobre"] and r["lejos"], "un casco de minero, uno solo, en la vereda después de la Biblioteca", r)
    ok(r["toma"] == ["cobre", 8, 0], "con las manos libres se toma al pasar y no vuelve", r)
    ok(r["ofrece"] == [False, "C01", True] and r["cambia"] == ["cobre", None], "con un arma en la mano solo se ofrece; al aceptar, la suelta", r)
    ok(r["vuelta"][0] == r["vuelta"][1] and r["vuelta"][1] and r["vuelta"][2] is None, "y al tomar un arma de la calle se pierde el casco", r)
    ok(r["sinDibujo"] == 0, "si su dibujo no llegó, no hay casco invisible", r)

    # ---------- lo que se guarda ----------
    r = run("""const o={},G=()=>JSON.parse(localStorage.getItem(Object.keys(localStorage).find(k=>{try{return JSON.parse(localStorage[k])?.id===hero.id&&'index' in JSON.parse(localStorage[k])}catch{return 0}}))||'null');
      nace();route.tomadas.add('C01');p.eq.municion=5;checkpoint();const a=G();o.parcial=[a?.cobre,a?.eq];
      Object.assign(route.safe,{index:3,kills:13});checkpoint(true);const c=G();o.control=[c.cobre,c.eq?.tipo,c.eq?.municion];
      let r2=Alameda.create(hero.id,true);o.vuelve=[r2.safe.cobre,Alameda.recogidas(r2).length,r2.safe.eq?.municion];
      p.eq=null;checkpoint(true);const d=G();o.sin=['eq' in d,d.cobre];
      Alameda.save(hero.id,{...d,eq:{v:1,tipo:'bazuca',municion:3,pasos:900,coccion:0,espera:0},cobre:'si'});const e=Alameda.load(hero.id);o.ajeno=[!!e,'eq' in e,'cobre' in e];
      const viejo={...d};delete viejo.cobre;delete viejo.eq;Alameda.save(hero.id,viejo);o.viejo=[!!Alameda.load(hero.id),Alameda.recogidas(Alameda.create(hero.id,true)).length];
      p.eq=Equipo.nuevo('cobre');o.semilla=semillaDeTraspaso().eq;return o""")
    ok(r["parcial"] == [None, None], "tomarlo no se guarda hasta despejar un sector: perder una vida antes lo devuelve", r)
    ok(r["control"] == [True, "cobre", 5] and r["vuelve"] == [True, 0, 5], "un control despejado guarda el casco tomado y los lingotes que quedan", r)
    ok(r["sin"] == [False, True], "sin casco el guardado queda como los de siempre", r)
    ok(r["ajeno"] == [True, False, False] and r["viejo"] == [True, 1], "un equipo ajeno o una marca rara se descartan sin perder la partida; un guardado viejo trae su casco", r)
    ok(r["semilla"] is None, "el casco no viaja al Metro", r)
    r = run("nace();Object.assign(route,{stairs:95,entryY:421});descend();const q=Recibo.pendiente(hero.id);return [mode,route.carga,q&&q.semilla.eq]")
    ok(r == ["result", None, None], "y al bajar la escalera con lingotes en el casco, se quedan arriba", r)

    # ---------- la etapa entera pasando por el casco ----------
    for h in ("pedrito", "falzate", "lamon"):
        abre(h)
        r = run("""const log=[];let tomo=0,uso=0,guardo=null;mode='fight';cancelAnimationFrame(frame);
          for(let t=0;t<20000&&active();t++){const atras=route.safe.index===5&&!route.safe.papel&&route.cam+p.x>papelX()+20;
            if(route.locked){release('right');release('left');}else if(atras){release('right');press('left');}else{release('left');press('right');}
            // quien ve el casco en la vereda camina hasta el: por la vereda, no solo de largo
            const L=via.recogidas(route)[0],dy=L&&Math.abs(L.x-route.cam-p.x)<200?L.y-p.y:0;release('up');release('down');if(Math.abs(dy)>6)press(dy>0?'down':'up');
            """ + ayuda.PELEA + """
            const old=route.safe.index,a=p.eq?.municion;""" + ayuda.TOMA + """tick();if(p.eq&&a===undefined)tomo++;if(p.eq?.municion<a||(!p.eq&&a))uso++;
            if(mode==='lectura'){release('right');release('left');""" + ayuda.LEE + """;press('right');}
            if(old!==route.safe.index){if(foes.length||reserve.length)throw Error('puerta prematura');log.push(kills);if(route.safe.cobre)guardo??=route.safe.index;}}
          draw();return {mode,hp:p.hp,log,tomo,uso,guardo,carga:route.carga,suma:score}""")
        ok(r["mode"] == "result" and r["hp"] > 0 and r["log"] == pg.evaluate(ayuda.BAJAS), h + ": con el casco la etapa se completa entera, sin saltarse ni duplicar rivales", r)
        ok(r["tomo"] == 1 and r["uso"] >= 4 and r["guardo"] == 3 and r["carga"] is None, h + ": toma el casco una vez, lo usa y no se lo lleva", r)
    # ---------- PRUEBAS lleva directo al casco, y entra en el telefono mas chico ----------
    ctx = b.new_context(viewport={"width": 640, "height": 360}, is_mobile=True, has_touch=True); m = ctx.new_page(); m.set_default_timeout(15000)
    m.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript", body=INY))
    m.goto(ayuda.servidor() + "?niveles=1#elegir"); m.evaluate("ended||toTitle()"); m.wait_for_selector("#title.ready")
    r = m.evaluate("()=>{const d=document.getElementById('niveles');if(!d.open)d.showModal();const c=d.getBoundingClientRect(),B=[...d.querySelectorAll('button')].map(b=>b.getBoundingClientRect());return [B.length,B.every(r=>r.top>=c.top&&r.bottom<=c.bottom&&r.bottom<=innerHeight&&r.height>=36),d.scrollHeight<=d.clientHeight+1];}")
    ok(r[0] == 18 and r[1] and r[2], "los doce destinos de PRUEBAS, los tres poderes y la medición caben sin desplazar en 640 x 360", r)
    m.evaluate("()=>{document.querySelector('[data-nivel=casco]').click();}"); m.evaluate("document.getElementById('goBtn').click()")
    m.wait_for_function("Arena.state.mode==='fight'"); m.wait_for_function("!!Armas.cobre")
    r = m.evaluate("probe(\"[route.via,route.safe.index,kills,via.recogidas(route).length,Math.round(3960-route.cam-p.x),!localStorage.getItem('18z.run.v1.'+hero.id)]\")")
    ok(r[:4] == ["alameda", 2, 7, 1] and 300 < r[4] < 700 and r[5], "«Casco minero» deja a pasos del casco, en una partida aparte", r)
    ctx.close()
    ok(not fallos, "sin errores de JavaScript", fallos[:3])
    b.close()
ayuda.resumen("test-casco")
