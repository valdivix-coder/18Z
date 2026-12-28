"""B137 y B138 · La horda que no ataca, la máquina de bebidas y el choque del tren.

Lo que se vigila:
 · la horda aparece una vez, son muchos, vienen derecho y asustan; mientras nadie los toque pasan de largo sin pegar, sin seguir a nadie y sin cortar el paso;
 · la gente que esperaba arriba sale corriendo hacia quien juega, antes que ellos;
 · un golpe a UNO despierta a TODOS: rodean, se turnan (nunca más de tres golpes a la vez), no hay salida hasta vencerlos, y se los puede vencer;
 · la máquina aguanta diez golpes, uno por ataque, va mostrando el daño, y suelta UNA lata; no se cobra dos veces;
 · el conductor: el reloj se ve grande desde el primer segundo, avisa con color y sonido, y si se acaba el tren CHOCA; al reintentar está el completo;
 · la historia dice antes, durante y después que sin freno el tren choca.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image
import ayuda
from ayuda import ok

R = Path(ayuda.RAIZ)
INY = (R / "demo.js").read_text(encoding="utf-8").replace("  return {open,prepare", "window.probe=f=>eval(f);return {open,prepare")
BASE = """const paso=(n=1,f)=>{for(let i=0;i<n;i++){if(f&&f(i))return i;freeze=0;tick();}return n;};
const empieza=(o={})=>{cancelAnimationFrame(frame);clearInput();route=Combinacion.create(hero.id,false,{index:1});reset();mode='fight';route.banner=0;Object.assign(p,{hp:100},o);steps=500;route.paso=steps;};
const vence=(d=9999)=>{for(const e of foes)if(e.horda&&e.hp>0&&Math.abs(e.x-p.x)<d)damage(e,99,Math.sign(e.x-p.x)||1,'kick');};
const hastaHorda=()=>{press('right');const n=paso(900,()=>!!route.horda);release('right');return n;};
const oye=f=>{const F=A.fx,s=[];A.fx=function(k,x){s.push(k);return F.call(A,k,x);};try{f(s);}finally{A.fx=F;}return s;};
const letras=f=>{const P=CanvasRenderingContext2D.prototype,T=P.fillText,o=[];P.fillText=function(t,x,y,...k){const m=this.getTransform();o.push([String(t),Math.round((m.a*x+m.e)/scale),Math.round((m.d*y+m.f)/scale),parseFloat(/([\\d.]+)px/.exec(this.font)[1])*m.d/scale]);return T.call(this,t,x,y,...k);};try{f();}finally{P.fillText=T;}return o;};
"""
HOJA = Image.open(R / "assets/maquina-01.webp").convert("RGBA")
ok(HOJA.size == (1056, 444) and (R / "assets/maquina-01.webp").stat().st_size < 120_000, "la hoja de la máquina son cuatro celdas livianas", HOJA.size)
C4 = [HOJA.crop((264 * i, 0, 264 * i + 264, 444)) for i in range(4)]
ok(all(c.getpixel((2, 2))[3] == 0 and c.getchannel("A").getbbox()[3] > 400 for c in C4) and len({c.tobytes() for c in C4}) == 4, "cada estado es un dibujo distinto, recortado y apoyado abajo")

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox"]); fallos = []

    def nueva(**o):
        pg = b.new_page(viewport={"width": 960, "height": 540}, **o); pg.set_default_timeout(15000); pg.on("pageerror", lambda e: fallos.append(str(e)))
        pg.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript", body=INY))
        pg.goto(ayuda.servidor()); pg.wait_for_timeout(300); pg.evaluate("ended||toTitle()"); pg.wait_for_selector("#title.ready"); return pg

    run = lambda pg, js: pg.evaluate("s=>probe(s)", "(()=>{" + BASE + js + "})()")

    def abre(pg, via, antes="null"):
        pg.evaluate("""async a=>{if(probe('mode')!=='off')probe('exit()');const V={combinacion:Combinacion,linea2:Linea2}[a[0]];V.save('lamon',(new Function('V','h','return '+a[1]))(V,'lamon'));await Arena.open(GRILLA.find(x=>x.id==='lamon'),a[0]);probe('cancelAnimationFrame(frame)');}""", [via, antes])
        pg.wait_for_function("probe('mode')==='fight'")

    pg = nueva(); abre(pg, "combinacion", "({...V.create(h,false).safe,index:1})")

    # ---------- 1 · la horda que pasa de largo ----------
    r = run(pg, """empieza();const antes=!!route.horda;const s=oye(()=>hastaHorda()),H=foes.filter(e=>e.horda);const c={x:route.cam+p.x,n:H.length,fuera:H.every(e=>e.x>960),asoma:!!Combinacion.asoma(route,p),tipos:[...new Set(H.map(e=>e.traza))].sort().join(),carriles:new Set(H.map(e=>Math.round(e.y/12))).size,dentro:H.every(e=>e.y>=381&&e.y<=467),susto:p.susto>steps};
      return [antes,c,s.includes('horda'),Horda.pista(route.horda,foes,p.x)]""")
    ok(r[0] is False and r[1]["n"] == 64 and r[1]["fuera"] and not r[1]["asoma"] and 1390 <= r[1]["x"] < 1420, "arriba de la escalera aparece la horda, una sola vez: sesenta y cuatro, desde fuera de la vista", r[1])
    ok(r[1]["tipos"] == "escolar,escolara" and r[1]["carriles"] >= 7 and r[1]["dentro"] and r[1]["susto"] and r[2] and "VIENEN TODOS" in r[3], "son escolares, ocupan todo el pasillo, se oyen y asustan", r)
    r = run(pg, """empieza();hastaHorda();const o={dichos:[],ping:0,peor:0,giro:0,wind:0,cerca:0,vista:0,pisa:0,ancho:0};const hp=p.hp,pts=score;p.x=490;const s=oye(()=>{for(let i=0;i<1700&&route.horda.fase!=='fin';i++){paso();const t=Horda.pista(route.horda,foes,p.x);if(t&&o.dichos.at(-1)!==t)o.dichos.push(t);
        for(const e of foes){if(e.face!==-1)o.giro++;if(e.wind||e.attack||e.warn)o.wind++;if(Math.abs(e.x-p.x)<60&&Math.abs(e.y-p.y)<20)o.cerca++;}const V=foes.filter(e=>e.x>0&&e.x<960);if(V.length>o.vista)o.vista=V.length;if(V.length>=40)o.pisa++;o.ancho=Math.max(o.ancho,new Set(V.map(e=>Math.floor(e.x/120))).size);}});
      return [o,p.hp-hp,score-pts,kills,route.horda.fase,foes.length,s.filter(k=>k==='mensaje').length,route.notice,!!p.horda,route.stairs]""")
    ok(r[1] == 0 and r[0]["wind"] == 0 and r[0]["giro"] == 0 and r[0]["cerca"] > 20, "quieto en medio del pasillo: pasan rozándolo, ninguno lo mira ni levanta la mano", r[:2])
    ok(r[0]["vista"] >= 48 and r[0]["ancho"] == 8 and r[0]["pisa"] > 240, "es abrumadora: cuarenta o más a la vista durante cuatro segundos o más, de borde a borde de la pantalla", r[0])
    ok(["VIENEN" in r[0]["dichos"][0], "CELULAR" in r[0]["dichos"][1], "NI TE MIRAN" in r[0]["dichos"][2], len(r[0]["dichos"])] == [True, True, True, 3], "primero asusta, después se entiende: tres avisos en orden", r[0]["dichos"])
    ok(r[2] == 500 and r[3] == 0 and r[4] == "fin" and r[5] == 0 and r[6] >= 3 and "PACIENCIA" in r[7], "suenan los celulares; pasó el último, hay premio y no cuentan como bajas", r[2:])
    r = run(pg, "empieza();hastaHorda();let vi=0,pisa=1e9;press('right');const n=paso(2000,()=>{if(route.cerco){vi++;pisa=Math.min(pisa,route.cam+p.x);foes=[];reserve=[];}return route.stairs>0;});release('right');return [route.stairs>0,p.hp,n-vi,route.cam+p.x>=2920,score,vi>0&&pisa>=2550]")
    ok(r[0] and r[1] == 100 and r[2] < 700 and r[3] and r[4] == 500 and r[5], "no cortan el paso: caminando derecho se cruza la horda sin un rasguño y con el premio; recién en el andén de la Línea 2 espera otro grupo (B145)", r)
    r = run(pg, "empieza();hastaHorda();paso(150);const a=foes.map(e=>route.cam+e.x);press('right');p.x=490;const c=route.cam;paso(1);const d=route.cam-c,b=foes.map(e=>route.cam+e.x);release('right');return [d,Math.max(...a.map((v,i)=>Math.abs(v-b[i])))]")
    ok(r[0] > 2 and r[1] < 2, "caminan por el pasillo, no por la pantalla: la cámara no los arrastra", r)
    r = run(pg, """empieza();hastaHorda();paso(120);const n=foes.length;route.cam=1000;route.nivel=via.altura(1000+p.x);const D=[],S=ctx.translate;const y={};for(const X of [1100,1300,1700]){foes=[{...foes[0],x:X-route.cam,y:424}];const t=[];ctx.translate=function(a,c){t.push([Math.round(a),Math.round(c)]);return S.call(this,a,c);};next=0;draw();ctx.translate=S;y[X]=t.some(q=>q[0]===0&&Math.abs(q[1]-(route.nivel-via.altura(X)))<=1);}return Object.values(y)""")
    ok(r == [True, True, True], "en la escalera cada uno pisa su propio peldaño", r)

    # ---------- 2 · se despiertan ----------
    r = run(pg, """empieza();hastaHorda();paso(400,()=>foes.some(e=>Math.abs(e.x-p.x)<70&&Math.abs(e.y-p.y)<20));const e=foes.reduce((m,q)=>Math.abs(q.x-p.x)<Math.abs(m.x-p.x)?q:m);p.face=Math.sign(e.x-p.x)||1;p.y=e.y;const antes=foes.filter(q=>q.alerta).length;press('hit');release('hit');paso(9);
      const d=foes.filter(q=>q.horda&&q.alerta).length,n=foes.filter(q=>q.horda).length,lejos=foes.some(q=>q.x>1000);paso(60);return [antes,d,n,route.horda.fase,foes.every(q=>Math.sign(p.x-q.x)===q.face||Math.abs(q.x-p.x)<6),lejos,foes.some(q=>q.x>930),Horda.pista(route.horda,foes,p.x)]""")
    ok(r[0] == 0 and r[1] == r[2] == 64 and r[3] == "furia" and r[4], "un solo golpe a uno y despiertan todos: se dan vuelta hacia quien juega", r)
    ok(r[5] == r[6] == True, "los que venían lejos llegan caminando: ninguno aparece de golpe en la pantalla", r[5:7])
    r = run(pg, """empieza();hastaHorda();paso(300);damage(foes[0],1,1,'hit');let encima=0,manos=0,golpes=0,hp=p.hp;const cam=route.cam;for(let i=0;i<900;i++){const h=p.hp;p.hp=Math.max(p.hp,60);paso();if(p.hp<h||p.hp<60)golpes++;encima=Math.max(encima,foes.filter(e=>!e.hurt&&Math.abs(e.x-p.x)<=84&&Math.abs(e.y-p.y)<27).length);manos=Math.max(manos,foes.filter(e=>e.wind>0).length);}
      press('right');paso(400);release('right');return [golpes,encima,manos,route.cam===cam,route.stairs,mode]""")
    ok(r[0] >= 5 and r[1] <= 12 and r[2] == 3, "y ahora sí pegan, por turnos: de sesenta y cuatro, pocos encima y nunca más de tres golpes a la vez", r)
    ok(r[3] and not r[4], "con la horda despierta no se puede escapar al tren", r)
    r = run(pg, """empieza();hastaHorda();paso(300);damage(foes[0],1,1,'hit');const o=[];for(let i=0;i<700;i++){p.hp=100;p.x=490;paso();if(i>400&&i%20===0)o.push([foes.filter(e=>e.x>p.x-330&&e.x<p.x).length,foes.filter(e=>e.x>p.x&&e.x<p.x+330).length,foes.filter(e=>e.wind>0&&e.x<p.x).length+foes.filter(e=>e.attack>0&&e.x<p.x).length]);}return [Math.min(...o.map(q=>q[0])),Math.min(...o.map(q=>q[1])),o.some(q=>q[2]>0),foes.every(e=>e.x>=36&&e.x<=924)]""")
    ok(r[0] >= 12 and r[1] >= 12 and r[2] and r[3], "rodean: doce o más por cada lado, y también pegan por la espalda", r)
    r = run(pg, """empieza();hastaHorda();paso(300);damage(foes[0],1,1,'hit');const n=foes.length;let i=0,min=100;for(;i<7000&&mode==='fight'&&foes.length;i++){const f=foes.reduce((m,e)=>Math.abs(e.x-p.x)<Math.abs(m.x-p.x)?e:m);release('up');release('down');if(Math.abs(f.y-p.y)>10)press(f.y>p.y?'down':'up');p.face=Math.sign(f.x-p.x)||1;if(i%13===0){press(i%39?'hit':'kick');release(i%39?'hit':'kick');}paso();min=Math.min(min,p.hp);}clearInput();
      const a=[n,kills,route.horda.fase,mode,min,Math.round(i/60),route.notice];press('right');let vi=0;const m=paso(1400,()=>{if(route.cerco){vi++;foes=[];reserve=[];}return route.stairs>0;});release('right');return [...a,route.stairs>0]""")
    ok(r[0] == r[1] == 64 and r[2] == "fin" and r[3] == "fight" and r[4] > 0 and 10 < r[5] < 90, "se los puede vencer a golpes, todos cuentan, y queda libre el paso", r)
    ok("CAYÓ LA HORDA" in r[6] and r[7], "se avisa y se sigue hasta el tren", r[6:])
    r = run(pg, "empieza();hastaHorda();paso(200);damage(foes[0],1,1,'hit');route.sueltas=[];p.x=60;const o=[];for(let i=1;i<=64;i++){const e=foes.find(q=>q.hp>0);damage(e,99,1,'kick');if(route.sueltas.length>o.length)o.push(i);}return [o,[...new Set(route.sueltas.map(q=>q.tipo))]]")
    ok(r == [[16, 32, 48, 64], ["sopaipilla"]], "como son tantos, uno de cada dieciséis suelta su colación", r)
    r = run(pg, """empieza();hastaHorda();paso(250);const m=()=>{const S=ctx.scale,t=[];ctx.scale=function(a,c){t.push(a);return S.call(this,a,c);};next=0;draw();ctx.scale=S;return t.includes(1.012);},T=[];for(let i=0;i<60;i++){paso();const q=Horda.temblor(route.horda,foes,steps);T.push(q?Math.hypot(...q):0);}
      const viene=m(),L=letras(()=>draw()).find(q=>/PTS/.test(q[0]));damage(foes[0],1,1,'hit');paso(5);const susto=!!Horda.temblor(route.horda,foes,steps);paso(170);const pelea=!!Horda.temblor(route.horda,foes,steps);route.horda.fase='fin';return [viene,Math.max(...T),susto,pelea,m(),L&&L[1]===Math.round(L[1])]""")
    ok(r[0] and 1 < r[1] < 3.2 and r[2] and not r[3] and not r[4], "el piso tiembla cuando vienen y al despertarlos; en la pelea ya no, para que se pueda leer", r)
    r = run(pg, """empieza();hastaHorda();paso(330);const o=[];for(let i=0;i<120;i++){const t=performance.now();paso();next=0;draw();if(i%10===9)ctx.getImageData(0,0,1,1);o.push(performance.now()-t);}o.sort((a,c)=>a-c);return [o[60],o[113],foes.filter(e=>e.x>0&&e.x<960).length]""")
    ok(r[0] < 8 and r[2] >= 40, "con cincuenta a la vista, calcular y dibujar un cuadro toma menos de 8 ms aquí", r)
    r = run(pg, """empieza();hastaHorda();paso(330);const g=()=>{const f=Horda.aqui;let n=null;Horda.aqui=(...a)=>{n=a.slice(1,4);};next=0;draw();Horda.aqui=f;return n;};p.susto=0;p.alivio=0;p.x=490;const a=g();foes=foes.filter(e=>Math.abs(e.x-p.x)>200);const c=g();return [a&&[Math.abs(a[0]-p.x)<1,a[2]===hero.color],c]""")
    ok(r == [[True, True], None], "entre tanta gente una flecha con su color dice dónde está quien juega; sin gente encima, no estorba", r)
    r = run(pg, "empieza();hastaHorda();paso(200);p.hp=1;p.inv=0;damage(foes[0],1,1,'hit');p.y=424;paso(2500,()=>mode!=='fight');const v=[mode,route.safe.lives];$('retry').onclick();cancelAnimationFrame(frame);return [...v,mode,!!route.horda,foes.length,route.maquina.g,route.cam+p.x<400]")
    ok(r == ["life", 2, "fight", False, 0, 0, True], "si la horda gana cuesta una vida, y se vuelve al principio del pasillo con todo en su lugar", r)

    # ---------- 3 · la máquina ----------
    MAQ = "const junto=(dx=-90,y=420,o)=>{empieza(o);route.horda={fase:'fin',t:0};route.cam=2040;route.anterior=undefined;p.x=2497+dx-route.cam;p.y=y;p.face=1;foes=[];};const pega=(k='hit',n=1)=>{for(let i=0;i<n;i++){press(k);release(k);paso(40);}};"
    r = run(pg, MAQ + "junto();const v=[],s=oye(()=>{for(let i=1;i<=9;i++){pega();v.push([route.maquina.g,Maquina.cual(route.maquina),(route.sueltas||[]).length]);}});const s2=oye(()=>{press('hit');release('hit');paso(9);});const a=[route.maquina.g,Maquina.cual(route.maquina),(route.sueltas||[]).map(q=>q.tipo).join()];p.y=466;route.sueltas[0].x+=400;pega('hit',3);p.y=420;pega('hit',2);return [v,a,s.filter(k=>k==='maquina').length,s2.includes('maquinaRota'),(route.sueltas||[]).length,route.maquina.g]")
    ok([x[0] for x in r[0]] == list(range(1, 10)) and [x[1] for x in r[0]] == [1] * 5 + [2] * 4 and all(x[2] == 0 for x in r[0]), "nueve golpes la abollan, uno por ataque, y todavía no suelta nada", r[0])
    ok(r[1] == [10, 3, "lata"] and r[2] == 9 and r[3] and r[4] == 1 and r[5] == 10, "al décimo se revienta con su propio ruido y suelta UNA lata; seguir pegándole no da otra", r[1:])
    r = run(pg, MAQ + """const o={};for(const [n,dx,y,cara,k] of [['patada',-120,420,1,'kick'],['delante',10,430,-1,'hit'],['lejos',-260,420,1,'hit'],['de espaldas',-90,420,-1,'hit'],['carril de abajo',-90,466,1,'hit'],['por el otro lado',95,400,-1,'hit']]){junto(dx,y);p.face=cara;pega(k);o[n]=route.maquina.g;}
      junto();p.arma=null;held=0;press('hit');paso(80);release('hit');o.especial=p.usedPower===true;return o""")
    ok(r["patada"] == 1 and r["delante"] == 1 and r["por el otro lado"] == 1 and r["lejos"] == 0 and r["de espaldas"] == 0 and r["carril de abajo"] == 0, "le pega quien está cerca y de frente, por los dos lados", r)
    r = run(pg, MAQ + "junto(-90,420,{hp:20});p.magic=100;pega('hit',9);press('hit');release('hit');paso(9);const q=route.sueltas[0],d=Math.abs(q.x-(route.cam+p.x)),t=via.pista(route,true);p.x=q.x-route.cam;p.y=q.y;const s=oye(()=>paso(30));return [d<260&&q.x<2890,p.hp,p.magic,s.includes('bebe'),route.sueltas.length,t,via.pista(route,true)]")
    ok(r[0] and r[1:5] == [100, 0, True, 0] and "LATA" in r[5] and "LATA" not in r[6], "la lata cae al lado, se bebe al pasar y deja la energía al máximo y el especial listo", r)
    r = run(pg, MAQ + "junto();const a=letras(()=>{next=0;draw();}).map(q=>q[0]),t0=via.pista(route,true);pega('hit',4);const c=letras(()=>draw()),t4=via.pista(route,true);const ver=[...Maquina.DICE];return [a.includes('¡FRÍAS!'),c.find(q=>q[0]==='INSERTE MONEDA')||null,t0,t4,ver.length]")
    ok(r[0] and r[1] and r[1][3] >= 16 and 150 < r[1][2] < 260 and "MÁQUINA" in r[2] and "6 MÁS" in r[3] and r[4] == 11, "la máquina contesta en letra grande y la pista dice cuántos golpes faltan", r)
    r = run(pg, MAQ + "empieza();route.cam=2200;route.anterior=undefined;route.horda={fase:'fin',t:0};p.x=700;press('right');let vi=0;const n=paso(700,()=>{if(route.cerco){vi++;foes=[];reserve=[];}return route.stairs>0;});release('right');return [route.stairs>0,route.maquina.g]")
    ok(r == [True, 0], "es opcional: se puede seguir de largo", r)

    q = nueva(reduced_motion="reduce"); abre(q, "combinacion", "({...V.create(h,false).safe,index:1})")
    r = run(q, MAQ + "hastaHorda();paso(1700,()=>route.horda.fase==='fin');const a=[p.hp,route.horda.fase];junto();pega('hit',10);draw();const S=ctx.scale,t=[];route.horda=null;hastaHorda();paso(250);ctx.scale=function(a,c){t.push(a);return S.call(this,a,c);};next=0;draw();ctx.scale=S;return [...a,p.colacion,t.includes(1.012)]")
    ok(r == [100, "fin", "lata", False], "con movimiento reducido, lo mismo y sin temblor", r); q.close()

    # ---------- 4 · el reloj y el choque ----------
    abre(pg, "linea2", "({...V.create(h,false).safe,index:2,mc:true})"); pg.wait_for_function("probe('!!vence()')")
    T = "const T=(n,f)=>paso(n,i=>{p.inv=9;return f&&f(i);});const conductor=()=>{if(route.tren)route.tren=null;entrarTren('intro');T(400,()=>route.tren.fase==='conductor');return route.tren;};"
    r = run(pg, T + """T(400,()=>route.tren?.fase==='mc');const d=conductor(),v=[];for(const s of [3600,1800,901,900,300,1]){d.reloj=s;const L=letras(()=>{next=0;draw();});const n=L.filter(q=>q[0]===String(Math.ceil(s/60))).sort((a,c)=>c[3]-a[3])[0];v.push([Math.ceil(s/60),n&&n[3],n&&n[2],L.some(q=>/CHO[CQ]/.test(q[0])),coach.textContent,getComputedStyle(coach).top]);}return v""")
    ok(all(x[1] and x[1] >= 55 and 100 < x[2] < 170 and x[3] for x in r), "los segundos se leen enormes, arriba al centro, y dicen para qué son", r)
    ok(all("ESTRELLA" in x[4] or "CHOCAR" in x[4] for x in r) and "CHOCAR" in r[4][4], "la pista repite lo que está en juego", [x[4] for x in r])
    r = run(pg, T + """const d=conductor();const color=()=>{next=0;draw();const c=ctx.getImageData(12*scale,300*scale,1,1).data;return c[0]-c[2];};d.reloj=1000;const a=color();d.reloj=890;const b=color();d.reloj=16*60+2;const s=oye(()=>{T(60*8);});return [a,b,s.filter(k=>k==='tic').length,s.filter(k=>k==='alarma').length]""")
    ok(r[1] > r[0] + 25 and r[2] == 5 and r[3] == 2, "bajo quince segundos la pantalla se tiñe de rojo y cada segundo suena; bajo diez, la alarma", r)
    r = run(pg, T + """const d=conductor();d.reloj=1;p.hp=70;const vidas=route.safe.lives,s=oye(()=>T(1));const a=[d.fase,mode,foes.length,s.includes('choque')];const L=(T(12),letras(()=>{next=0;draw();}).map(q=>q[0]));const n=T(200,()=>mode!=='fight');draw();return [a,L.includes('¡CRASH!'),n,mode,$('result').textContent,$('stats').textContent,route.safe.lives===vidas,p.hp]""")
    ok(r[0] == ["choque", "fight", 0, True] and r[1] and 40 < r[2] < 100 and r[3] == "life", "si se acaba el tiempo el tren choca: se ve y se oye antes del mensaje", r)
    ok("CHOCÓ" in r[4] and "60 segundos" in r[5] and r[6], "el mensaje dice qué pasó y no cuesta una vida, igual que antes", r[4:])
    r = run(pg, "const o=[];$('retry').onclick();cancelAnimationFrame(frame);o.push(route.tren.fase,p.hp,(route.sueltas||[]).map(q=>q.tipo).join());" + T + "T(400,()=>route.tren.fase==='conductor');const c=route.sueltas[0];o.push(route.tren.reloj>3590);p.hp=40;p.inv=9;route.tren.e.x=900;T(24);press('left');const n=T(90,()=>!route.sueltas.length);release('left');o.push(p.hp,n<80);return o")
    ok(r == ["intro", 100, "completo", True, 100, True], "al reintentar el completo de MC Zombie está ahí, a un segundo de camino, y llena la vida", r)
    r = run(pg, T + """const o=[];for(const [col,hp] of [[null,30],['sopaipilla',100],['lata',100]]){route.tren=null;entrarTren('mc');T(200,()=>route.tren.fase==='mc');p.colacion=col;p.hp=hp;route.tren.e.hp=0;T(2);p.x=route.sueltas[0].x;p.y=route.sueltas[0].y;T(26);entrarTren('intro');T(400,()=>route.tren.fase==='conductor');route.tren.reloj=1;T(200,()=>mode!=='fight');$('retry').onclick();cancelAnimationFrame(frame);o.push([p.colacion||null,route.sueltas.length]);}return o""")
    ok(r == [[None, 1], ["sopaipilla", 1], ["lata", 1]], "se parte con lo que se traía antes de vencer a MC Zombie, más su completo: ni de menos ni doble", r)
    L2 = (R / "game/metro.js").read_text(encoding="utf-8"); D = (R / "demo.js").read_text(encoding="utf-8")
    r = run(pg, "const r=Linea2.create('lamon',false);r.safe.index=2;const v=Linea2.aviso(r,Linea2.sectors[1]);r.safe.index=1;const w=Linea2.aviso(r,Linea2.sectors[0]);return [v[1],v[2]||'',w[2]||'',pistaTren({fase:'paso',t:200}),pistaTren({fase:'paso',t:400})]")
    ok("TREN DETENIDO ADELANTE" in r[1] and r[0] >= 240 and r[2] == "" and "TREN DETENIDO ADELANTE" in r[3] and "CHOCA" in r[4] and "O EL TREN SE ESTRELLA" in D, "la central avisa desde Toesca, lo repite camino a la cabina, y el conductor lo confirma: sin freno, choca", r)
    ok(not fallos, "sin errores", fallos[:3]); b.close()
ayuda.resumen("test-horda")
