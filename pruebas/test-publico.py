"""B134 · Los andenes del Metro, cada uno con lo suyo, y la gente de fondo que de repente sale corriendo.

Lo que se vigila:
 · las nueve estaciones se distinguen SIN leer el letrero: ninguna se parece a otra;
 · la franja se repite sin que se note la unión, no deja agujeros en la Línea 1 y en la Línea 2 deja ver la ciudad;
 · el nombre se lee en las ventanas y no lo tapan las correas;
 · la gente es solo fondo: la misma pelea, con ella y sin ella, da EXACTAMENTE lo mismo; no se guarda y no toca el azar;
 · nunca pisa la franja donde se pelea, nunca son más de nueve y desde el andén solo se ve por puertas y ventanas;
 · corre cuando suben los zombis, cuando uno se le acerca y, cada tanto, porque sí; siempre alejándose;
 · en pausa se congela, y con movimiento reducido está quieta;
 · en Los Héroes sube la escalera pisando los peldaños;
 · la combinación pintada (B136) calza con el recorrido: cada peldaño dibujado está a la altura en que se camina, no hay huecos en
   ningún punto del viaje y los letreros quedan debajo del marcador.
Que se vea BIEN no lo dice esta prueba: eso se mira en una captura.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image, ImageChops, ImageStat
import ayuda
from ayuda import ok

R = Path(ayuda.RAIZ)
INY = (R / "demo.js").read_text(encoding="utf-8").replace("  return {open,prepare", "window.probe=f=>eval(f);return {open,prepare")
BASE = """const Z=(x,y=430,o={})=>({x,y,face:-1,hp:400,cool:999,wind:0,hurt:0,stride:0,attack:0,dash:0,warn:0,rest:0,push:0,...o});
const para=(i,o={})=>{cancelAnimationFrame(frame);mode='fight';Object.assign(route,{cam:via.sectors[i].start,doors:1,anden:1,speed:0,lean:0,locked:true,banner:0,publico:null,tren:null,detenido:false,...o});route.safe.index=i;if(route.apagon)route.apagon.fase=4;wave=99;reserve=[];next=1e9;p.hp=100;p.x=480;p.y=440;foes=[];proy=[];};
const marcha=(cam=300,o={})=>{para(1);Object.assign(route,{cam,doors:0,anden:0,speed:1,locked:false,...o});};
const paso=(n=1,f)=>{for(let i=0;i<n;i++){freeze=0;next=1e9;p.inv=9;p.hp=100;for(const e of foes)e.cool=99;f&&f(i);tick();}};
const gente=()=>route.publico.l;
const foto=(h=540)=>{draw();return ctx.getImageData(0,0,960*scale,h*scale);};
/* Lo que cambia entre el cuadro con la gente y sin ella: caja en unidades del juego y puntos fuera de `deja(x,y)`. */
const mancha=(deja=()=>true)=>{const a=foto(),g=gente();route.publico.l=[];const b=foto();route.publico.l=g;const W=a.width,c=[1e9,1e9,-1,-1];let n=0,fuera=0;
  for(let i=0;i<a.data.length;i+=4)if(Math.abs(a.data[i]-b.data[i])+Math.abs(a.data[i+1]-b.data[i+1])+Math.abs(a.data[i+2]-b.data[i+2])>18){const x=i/4%W/scale,y=(i/4/W|0)/scale;n++;if(!deja(x,y))fuera++;c[0]=Math.min(c[0],x);c[1]=Math.min(c[1],y);c[2]=Math.max(c[2],x);c[3]=Math.max(c[3],y);}
  return {n,fuera,x:c[0],y:c[1],x1:c[2],y1:c[3]};};
"""

# ---------- 1 · los dibujos ----------
L1, L2 = ["baquedano", "ucatolica", "slucia", "uchile", "moneda", "heroes"], ["heroes2", "toesca", "parque"]
filas, peso, abierto = {}, 0, 0
import json, re
F = json.loads(re.search(r"/\*andenes\*/const FILAS=(\{.*?\});/\*fin\*/", (R / "game/andenes.js").read_text(encoding="utf-8"))[1])
ok(sorted(F) == sorted(L1 + L2), "hay una franja por estación", F)
for hoja, ids in (("andenes-l1", L1), ("andenes-l2", L2), ("publico-01", [])):
    f = R / f"assets/{hoja}.webp"; im = Image.open(f).convert("RGBA"); peso += f.stat().st_size; abierto += im.width * im.height * 4 / 2 ** 20
    ok(im.width <= (1254 if ids else 2048), f"{hoja}: cabe en los teléfonos que no abren imágenes gigantes", im.size)
    for i in ids: filas[i] = im.crop((0, F[i], 1237, F[i] + 352))
    for i in ids:
        a, b = im.crop((0, F[i], 6, F[i] + 352)).convert("RGB"), im.crop((1237, F[i], 1243, F[i] + 352)).convert("RGB")
        ok(max(ImageStat.Stat(ImageChops.difference(a, b)).mean) < 9, f"{i}: la franja calza al repetirse", ImageStat.Stat(ImageChops.difference(a, b)).mean)
ok(peso < 1_000_000 and abierto < 24, "los tres dibujos juntos son livianos", (peso, round(abierto, 1)))
ok(all(filas[i].getchannel("A").getextrema()[0] > 250 for i in L1), "en la Línea 1, bajo tierra, no hay agujeros")
for i in L2:
    a = filas[i].getchannel("A"); cielo = sum(v < 30 for v in a.crop((0, 0, 1237, 250)).tobytes()) / (1237 * 250); suelo = a.crop((0, 262, 1237, 352)).getextrema()[0]
    ok(.12 < cielo < .7 and suelo > 250, f"{i}: se ve la ciudad por arriba y el piso está entero", (round(cielo, 2), suelo))
# Se distinguen sin leer: lo que asoma por las tres puertas, en chico y sin el nombre. La distancia se mide entre TODOS los pares.
def seña(im):
    c = Image.new("RGB", (3 * 24, 40), "#6a4a78")
    for k, x in enumerate((77, 407, 737)): v = im.crop((int(x * 1.25), 20, int((x + 146) * 1.25), 335)).resize((24, 40)); c.paste(v, (k * 24, 0), v)
    return c
S = {i: seña(im) for i, im in filas.items()}
D = {(a, b): sum(ImageStat.Stat(ImageChops.difference(S[a], S[b])).mean) / 3 for a in S for b in S if a < b}
ok(min(D.values()) > 26, "las nueve estaciones se distinguen sin leer el nombre", sorted((round(v), *k) for k, v in D.items())[:4])

# La combinación: cuatro zonas en dos hojas
Z = json.loads(re.search(r"/\*zonas\*/const ZONAS=(\{.*?\});/\*fin\*/", (R / "game/andenes.js").read_text(encoding="utf-8"))[1])
H = [Image.open(R / f"assets/combina-0{n}.webp").convert("RGBA") for n in (1, 2)]
ok(max(h.width for h in H) <= 1254 and sum(h.width * h.height * 4 for h in H) < 11.5 * 2 ** 20 and sum((R / f"assets/combina-0{n}.webp").stat().st_size for n in (1, 2)) < 400_000, "la combinación son dos hojas livianas", [h.size for h in H])
ok(sorted((z[4], z[4] + z[6]) for z in Z.values()) == [(0, 960), (960, 1536), (1536, 2112), (2112, 3072)], "las cuatro zonas se tocan y cubren los 3.072 del recorrido", Z)
def color(zona, wx, wy): h, y, w, al, x0, y0, *_ = Z[zona]; return H[h].getpixel((min(w - 1, int((wx - x0) * 1.25)), y + int((wy - y0) * 1.25)))
oro = lambda c: c[0] > 105 and c[0] > c[2] * 1.9 and c[1] > c[2] * 1.25
mal = [n for n in range(24) if sum(oro(color("escalera", 960 + 24 * n + dx, 359 - 9 * n + dy)) for dx in (9, 12, 15) for dy in (3, 6, 9)) < 5 or sum(oro(color("escalera", 960 + 24 * n + dx, 359 - 9 * n - 6)) for dx in (9, 12, 15)) > 1]
ok(not mal, "los 24 peldaños pintados están a la altura en que se camina: 9 por cada 24", mal)
ok(all(color("mezanina", x, 143 + d)[3] > 250 and color("l2", x + 576, 143 + d)[3] > 250 for x in range(1540, 2110, 30) for d in (2, 60, 170)) and color("l2", 2308, 40)[3] < 30 and color("l2", 2540, -20)[3] < 30, "arriba el piso está entero, y en el andén de la Línea 2 se ve la ciudad")

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox"]); fallos = []

    def nueva(**o):
        pg = b.new_page(viewport={"width": 960, "height": 540}, **o); pg.set_default_timeout(15000); pg.on("pageerror", lambda e: fallos.append(str(e)))
        pg.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript", body=INY))
        pg.goto(ayuda.servidor()); pg.wait_for_timeout(300); pg.evaluate("ended||toTitle()"); pg.wait_for_selector("#title.ready"); return pg

    run = lambda pg, js: pg.evaluate("s=>probe(s)", "(()=>{" + BASE + js + "})()")

    def abre(pg, via):
        pg.evaluate("""async v=>{if(probe('mode')!=='off')probe('exit()');({metro:Metro,linea2:Linea2,combinacion:Combinacion})[v].save('lamon',null);await Arena.open(GRILLA.find(x=>x.id==='lamon'),v);}""", via)
        pg.wait_for_function("probe('mode')==='fight'"); pg.evaluate("probe('cancelAnimationFrame(frame)')")

    pg = nueva()
    # ---------- 2 · en el juego ----------
    LETRA_ = """const o=[],L=CanvasRenderingContext2D.prototype,T=L.fillText;const lee=()=>{o.length=0;L.fillText=function(s,x,y,...k){const M=this.getTransform();o.push([s,Math.round((M.a*x+M.e)/scale),Math.round((M.d*y+M.f)/scale)]);return T.call(this,s,x,y,...k);};};"""
    for via, ids in (("metro", L1), ("linea2", L2)):
        abre(pg, via)
        r = run(pg, LETRA_ + "const v=[];for(let i=0;i<via.sectors.length;i++){para(i,{publico:{l:[]}});fondosMetro.delete(route);lee();draw();L.fillText=T;const n=via.parada(route).nombre;v.push([n,o.filter(q=>q[0]===n&&q[2]>225&&q[2]<262).length]);}return v")
        ok(len(r) == len(ids) and all(n >= 3 for _, n in r) and len({x for x, _ in r}) == len(ids), f"{via}: el nombre de cada estación va en sus ventanas, abajo, donde no hay correas", r)
        r = run(pg, "const v=[];for(let i=0;i<via.sectors.length;i++){para(i,{publico:{l:[]}});const f=foto();let s=0;for(let j=3;j<f.data.length;j+=4)if(f.data[j]!==255)s++;v.push(s);}return v")
        ok(sum(r) == 0, f"{via}: detenido, no queda ningún punto sin pintar", r)
        r = run(pg, """const v=via.sectors.map((s,i)=>{para(i,{publico:{l:[]}});draw();const d=ctx.getImageData(410*scale,150*scale,140*scale,150*scale).data,m=[];for(let k=0;k<d.length;k+=4*97)m.push(d[k],d[k+1],d[k+2]);return m;});
          let peor=999;for(let a=0;a<v.length;a++)for(let b=0;b<a;b++)peor=Math.min(peor,v[a].reduce((n,q,k)=>n+Math.abs(q-v[b][k]),0)/v[a].length);return Math.round(peor)""")
        ok(r > 18, f"{via}: y en el juego cada parada muestra la suya: por la puerta del medio no hay dos iguales", r)
        r = run(pg, """const l=document.createElement('canvas').getContext('2d',{willReadFrequently:true});l.canvas.width=960;l.canvas.height=540;const k=via===Metro?1:2,o=[];
          for(const s of via.sectors)for(const off of [0,500,-310]){l.clearRect(0,0,960,540);Andenes.pinta(l,art[4+via.assets.indexOf('andenes-l'+k)],s.id,off,0,960,'X',k);let n=0;for(const y of [k===1?130:320,310,350,378]){const d=l.getImageData(0,y,960,1).data;for(let i=3;i<d.length;i+=4)if(d[i]<250)n++;}o.push(n);}return o""")
        ok(sum(r) == 0, f"{via}: corrido hacia un lado, la unión no deja ranuras", r)
    # el andén se mueve CON el tren al frenar: a 40 unidades de llegar está corrido 160
    abre(pg, "metro")
    r = run(pg, "return [40,3,0].map(d=>{para(2,{cam:via.sectors[2].start-d,doors:0,speed:.5});return [via.parada(route).id,via.parada(route).off];}).concat([(()=>{para(2,{cam:via.sectors[2].start+30,doors:0});route.safe.index=3;return [via.parada(route).id,via.parada(route).off];})()])")
    ok(r == [["slucia", 160], ["slucia", 12], ["slucia", 0], ["slucia", -120]], "el andén entra por la derecha, se detiene en su sitio y se va por la izquierda", r)

    # ---------- 3 · es solo fondo ----------
    SOLA = """const juega=con=>{const azar=Math.random,yo=Publico.paso,quien=Zombis.elige;let s=11,q=0,pide=0;Math.random=()=>{pide++;return (s=s*16807%2147483647)/2147483647;};Zombis.elige=rol=>rol==='runner'?null:[null,'escolar','senora'][q++%3];
        if(!con)Publico.paso=r=>{r.publico={l:[]};};
        try{route=via.create('lamon',false);reset();cancelAnimationFrame(frame);mode='fight';if(route.apagon)route.apagon.fase=4;let vistos=0;const o=[];
          for(let i=0;i<4200;i++){if(mode!=='fight')break;p.hp=Math.max(p.hp,61);const f=foes.reduce((m,e)=>!m||Math.abs(e.x-p.x)<Math.abs(m.x-p.x)?e:m,null);keys.clear();if(f){p.face=Math.sign(f.x-p.x)||1;p.y+=Math.max(-3,Math.min(3,f.y-p.y));}
            if(i%9===0){press(i%27?'hit':'kick');release(i%27?'hit':'kick');}if(f&&Math.abs(f.x-p.x)>70)press(f.x<p.x?'left':'right');else{release('left');release('right');}freeze=0;tick();vistos=Math.max(vistos,route.publico?.l.length||0);
            if(i%300===0)o.push([i,Math.round(p.x),Math.round(route.cam),p.hp,kills,score,wave,route.safe.index,foes.map(e=>[Math.round(e.x),Math.round(e.y),e.hp]).join(';')].join());}
          o.push([steps,kills,score,route.safe.index,Math.round(route.cam),pide].join());return [o,vistos,kills,JSON.stringify(route.safe)];}finally{Math.random=azar;Publico.paso=yo;Zombis.elige=quien;}};
      const a=juega(true),b=juega(false),I=a[0].findIndex((v,i)=>v!==b[0][i]);return [I<0&&a[3]===b[3],a[1],b[1],a[2],a[0][I]||a[0].at(-1),b[0][I]||b[0].at(-1),a[3].includes('publico')]"""
    r = run(pg, SOLA)
    ok(r[0] and r[1] >= 4 and r[2] == 0 and r[3] >= 6 and not r[6], "la misma pelea, con gente y sin ella, da lo mismo paso a paso; no pide azar ni se guarda", r)
    peor = {}
    for via in ("metro", "linea2", "combinacion"):
        abre(pg, via)
        peor[via] = run(pg, """route=via.create('lamon',false);reset();cancelAnimationFrame(frame);mode='fight';let y=0,n=0,co=0,mal=0,alto=0;const C=Publico.CUADROS;for(const k in C)alto=Math.max(alto,C[k][5]);
          for(let i=0;i<5200&&mode==='fight';i++){freeze=0;p.hp=100;p.inv=9;if(i%3===0)foes.splice(0,i%240===0?1:0);if(via===Combinacion&&!route.locked){p.x=Math.max(p.x,492);}tick();if(!route.publico||route.stairs)break;const l=route.publico.l;n=Math.max(n,l.length);co=Math.max(co,l.filter(q=>q.modo==='corre').length);for(const q of l){y=Math.max(y,q.y);if(q.asiento===645||!Number.isFinite(q.x+q.y+q.f))mal++;}}return [y,n,co,mal,alto,steps]""")
    ok(all(v[0] <= 380 and v[1] <= 9 and v[3] == 0 and v[4] < 172 and v[2] >= 1 for v in peor.values()), "nunca pisan la franja de pelea (381), nunca son más de nueve y alguien corre en los tres tramos", peor)

    # ---------- 4 · cuándo corren ----------
    abre(pg, "metro")
    r = run(pg, "para(1);paso(2);const l=[...gente()].filter(q=>q.sitio==='anden'),a=l.map(q=>q.modo).join(),caras=gente().map(q=>q.quien);foes=[Z(480)];paso(150);const c=l.map(q=>[q.modo,q.dir,Math.sign(q.x-480)]);paso(170);return [a,c,gente().filter(q=>l.includes(q)).length,caras.length-new Set(caras).size]")
    ok(r[0] == "mira,mira,mira,mira" and all(m == "corre" and d == s for m, d, s in r[1]) and r[2] == 0 and r[3] == 0, "al abrirse las puertas miran un momento y después corren, lejos del zombi, hasta perderse; nadie está dos veces", r)
    r = run(pg, "para(3);foes=[Z(480)];let olas=0,antes=new Set();const cuando=new Set();const lados=new Set();for(let i=0;i<1500;i++){paso();for(const q of gente())if(q.sitio==='anden'&&!antes.has(q)){antes.add(q);if(q.modo==='corre'&&(q.x<0||q.x>960)){olas++;lados.add(q.dir);cuando.add(i);}}}return [olas,[...lados].length,cuando.size]")
    ok(r[0] >= 6 and r[1] == 2 and 4 <= r[2] <= 10, "mientras se pelea pasan corriendo más, para los dos lados y de repente: no es un desfile", r)
    r = run(pg, """const o=[];for(const x of [-70,70]){marcha();route.publico=null;paso();const P=route.publico;P.l=[];P.espera=9999;P.partio=true;const q={quien:'joven',sitio:'coche',modo:'sienta',x:369,y:320,asiento:369,t:0,f:0,v:5,dir:1,miedo:0,aguante:20,harto:9999};P.l.push(q);p.x=900;foes=[];paso(60);const solo=q.modo;foes=[Z(369+x)];paso(12);const aguanta=q.modo;paso(20);o.push([solo,aguanta,q.modo,q.dir,q.y]);paso(200);o.push(P.l.includes(q));}
      return o""")
    ok(r == [["sienta", "sienta", "corre", 1, 379], False, ["sienta", "sienta", "corre", -1, 379], False], "sentada, aguanta un momento con el zombi al lado y arranca para el otro lado", r)
    r = run(pg, "marcha();foes=[];p.x=60;let t=0;const ya=new Set();let entra=0,sienta=0;for(let i=0;i<2600;i++){route.cam=300;paso();for(const q of gente()){if(!ya.has(q)){ya.add(q);if(q.modo==='corre')entra++;}else if(q.entro===undefined&&q.modo==='sienta'&&q.f>0){q.entro=1;sienta++;}}}return [ya.size,entra,sienta]")
    ok(r[0] >= 5 and r[1] >= 3 and r[2] >= 2, "en marcha, sin que nadie las toque, unas se van corriendo y otras llegan y se sientan", r)
    r = run(pg, """para(1);paso();const P=route.publico;P.l=[{quien:'huasa',sitio:'coche',modo:'sienta',x:369,y:320,asiento:369,t:0,f:0,v:5,dir:1,miedo:99,aguante:1,harto:9999}];P.espera=9999;P.prox=9999;foes=[Z(330)];const q=P.l[0],v=[];paso(70,()=>v.push([q.sitio,Math.round(q.y)].join()));return [q.sitio,q.modo,q.y,v.includes('coche,379'),Math.max(...v.map(s=>+s.split(',')[1]))]""")
    ok(r[0] == "anden" and r[1] == "corre" and r[2] == 338 and r[3] and r[4] <= 379, "con la puerta abierta, se baja por ella y sigue corriendo por el andén", r)
    abre(pg, "linea2")
    r = run(pg, "marcha(1000);paso(3);const n=gente().filter(q=>q.sitio==='coche').length;route.tren={fase:'mc',t:0,n:0,v:1,e:Z(700)};const T=pasoTren;let v=[];for(let i=0;i<260;i++)Publico.paso(route,via,[],p);return [n,gente().filter(q=>q.sitio==='coche').length]")
    ok(r[0] >= 1 and r[1] == 0, "con los jefes del tren no queda nadie en el vagón", r)

    # ---------- 5 · dónde se ve ----------
    abre(pg, "metro")
    r = run(pg, """const d=73,V=(x,y)=>[-15,315,645,975].some(c=>x>=c-75&&x<=c+75&&y>=123&&y<=262)||[150,480,810].some(c=>x>=c-74&&x<=c+74&&y>=115&&y<=376);const o=[];
      for(const [doors,cam] of [[1,0],[.5,0],[0,22]]){para(1,{doors,locked:doors===1,cam:via.sectors[1].start-cam});route.publico={s:5,q:0,est:'ucatolica',l:[]};for(let x=20;x<960;x+=62)route.publico.l.push({quien:Publico.QUIEN[x%6],sitio:'anden',modo:x%4?'corre':'mira',x,y:340,t:0,f:x%6,dir:1});const m=mancha(V);o.push([m.n>3000,m.fuera]);}return o""")
    ok(all(a and f == 0 for a, f in r), "desde el andén solo se ven por las ventanas y el vano de las puertas", r)
    r = run(pg, """para(1,{doors:0,cam:via.sectors[1].start-300,anden:0,speed:1,locked:false});route.publico={s:5,q:0,est:null,l:[{quien:'polola',sitio:'coche',modo:'corre',x:480,y:379,t:0,f:2,dir:-1}]};p.x=900;const m=mancha();return [m.y1<=383,m.y1-m.y>90,m.y1-m.y<172]""")
    ok(r == [True, True, True], "quien corre por el vagón va detrás de la pelea y es más chico que un luchador", r)
    r = run(pg, "para(2);foes=[Z(600)];paso(60);const a=JSON.stringify(gente());pause();for(let i=0;i<30;i++)draw();const c=JSON.stringify(gente());mode='fight';return [a===c,gente().some(q=>q.modo==='corre')]")
    ok(r == [True, True], "en pausa se quedan en el aire, tal cual", r)
    q = nueva(reduced_motion="reduce"); abre(q, "metro")
    r = run(q, "para(2);draw();foes=[Z(600)];paso(3);const f=l=>JSON.stringify(l.map(q=>[q.quien,q.sitio,q.modo,q.x,q.y])),a=f(gente()),i=mancha();paso(700);const j=mancha();return [a===f(gente()),gente().length,gente().every(q=>q.modo!=='corre'),i.n>1500,Math.abs(i.n-j.n)<i.n*.02]")
    ok(r[0] and r[1] >= 3 and r[2] and r[3] and r[4], "con movimiento reducido están, pero nadie corre ni tiembla", r); q.close()

    # ---------- 6 · Los Héroes ----------
    abre(pg, "combinacion")
    r = run(pg, """reset();cancelAnimationFrame(frame);mode='fight';foes=[];reserve=[];next=1e9;route.locked=true;route.cam=0;wave=9;paso(3);const l=[...gente()],v=[];foes=[Z(300)];paso(120);const suben=l.filter(q=>q.x>960&&q.x<1536);
      for(const q of suben)v.push(Math.round(via.altura(q.x)));const m0=l.filter(q=>q.modo==='mira').length;route.locked=false;route.safe.index=1;foes=[];const vistos=new Set(),arriba=l.filter(q=>q.x>1536);let antes=0;for(let c=0;c<2100;c+=6){route.cam=c;p.x=490;if(via.asoma(route,p))route.horda={t:0};else if(route.horda)route.horda.t++;else antes+=arriba.filter(q=>q.modo==='corre').length;Publico.paso(route,via,[],p);for(const q of gente())if(q.modo==='corre')vistos.add(q);}const huyen=arriba.map(q=>q.modo==='corre'?q.dir:0).join();for(let i=0;i<200;i++){route.horda.t++;Publico.paso(route,via,[],p);}route.horda=null;return [l.length,suben.length,v.every(h=>h>0&&h<216),m0,vistos.size,gente().length,l.every(q=>q.x<2935),arriba.length>=4&&antes===0&&/^(-1,?)+$/.test(huyen)]""")
    ok(r[0] == 8 and r[1] >= 1 and r[2] and r[3] >= 5 and r[4] >= 5 and r[5] == 0 and r[6] and r[7], "en Los Héroes, abajo huyen escalera arriba; arriba esperan y salen corriendo hacia quien juega cuando aparece la horda; todos se pierden", r)
    r = run(pg, """const o=[];for(const x of [700,1250,1900]){route.cam=x-400;route.nivel=via.altura(x);p.x=900;p.y=460;foes=[];route.publico={s:5,q:0,puestos:true,l:[{quien:'oficina',sitio:'pasillo',modo:'mira',x,y:378,t:0,f:0,dir:1}]};const m=mancha();o.push([Math.abs(m.y1-379)<5,Math.abs((m.x+m.x1)/2-400)<14]);}return o""")
    ok(r == [[True, True]] * 3, "pisan el suelo abajo, en la escalera y arriba", r)
    r = run(pg, """const o=[];route.publico={l:[],puestos:true};route.stairs=0;route.locked=false;for(let cam=0;cam<=2112;cam+=132){route.cam=cam;route.nivel=via.altura(cam+490);const l=document.createElement('canvas').getContext('2d',{willReadFrequently:true});l.canvas.width=960;l.canvas.height=540;via.back(l,route,art);const d=l.getImageData(0,72,960,468).data;let n=0;for(let i=0;i<d.length;i+=4)if(d[i]===16&&d[i+1]===19&&d[i+2]===36)n++;o.push(n);}return o""")
    ok(max(r) < 60, "en todo el recorrido no asoma el fondo vacío", r)
    r = run(pg, LETRA_ + """const v=[];for(const [cam,s] of [[0,'Los Héroes'],[300,'Combinación  →'],[1400,'Hospital El Pino  →'],[2000,'Los Héroes'],[2112,'Hospital El Pino  →']]){route.cam=cam;route.nivel=via.altura(cam+490);const l=document.createElement('canvas').getContext('2d');l.canvas.width=960*scale;l.canvas.height=540*scale;l.scale(scale,scale);lee();via.back(l,route,art);L.fillText=T;v.push(o.filter(q=>q[0]===s&&q[1]>200&&q[1]<900).map(q=>q[2]));}return v""")
    ok(all(v and min(v) > 92 and max(v) < 130 for v in r), "los letreros de la combinación se leen debajo del marcador", r)
    ok(not fallos, "sin errores", fallos[:3]); b.close()
ayuda.resumen("test-publico")
