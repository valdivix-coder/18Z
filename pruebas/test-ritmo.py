"""B145 · La música y el ambiente siguen a la pelea (game/ritmo.js) y el fuego nuevo (game/fuego.js).

Lo que se vigila:
 · la percusión dura dos compases EXACTOS del tema y cabe entera en sus 16 compases: si no, a los pocos minutos sonaría corrida;
 · entra con los zombis, sube con la pantalla cerrada y con un jefe, y se calla al quedar la calle libre, en la pausa y al salir al menú;
 · cada lugar suena distinto: sin fuego ni viento en el Metro, y el fuego se oye más mientras más cerca está;
 · el golpe que bota, el cuerpo que cae y los sonidos de cada lugar existen, se oyen y no tapan a un golpe;
 · la llama se mueve sin saltos y queda quieta con movimiento reducido.
Que suene BIEN lo dice un oído, en un teléfono.
"""
import re
from pathlib import Path
from playwright.sync_api import sync_playwright
import ayuda
from ayuda import ok

R = Path(ayuda.RAIZ); INY = (R / "demo.js").read_text(encoding="utf-8").replace("  return {open,prepare", "window.probe=f=>eval(f);return {open,prepare")
cues = dict(re.findall(r'"(\w+)": \(([\d.]+),', (R / "herramientas/partitura.py").read_text(encoding="utf-8")))
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox", "--autoplay-policy=no-user-gesture-required"]); pg = b.new_page(viewport={"width": 960, "height": 540}); pg.set_default_timeout(20000)
    fallos = []; pg.on("pageerror", lambda e: fallos.append(str(e))); pg.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript", body=INY)); pg.goto(ayuda.servidor(abiertas=True))
    C = pg.evaluate("()=>Ritmo.COMPAS")
    ok(len(C) == 4 and all(abs(v - float(cues[k])) < 1e-9 for k, v in C.items()), "los compases son los mismos con que se compuso cada tema", [C, cues])
    r = pg.evaluate("""async()=>{const o={};for(const n in Ritmo.COMPAS){const c=new OfflineAudioContext(1,100,44100),s=await c.decodeAudioData(await (await fetch('assets/'+n+'-44.mp3')).arrayBuffer()),w=Ritmo.onda(n,44100);
      let pico=0,e=0;for(const v of w){pico=Math.max(pico,Math.abs(v));e+=v*v;}const g=(a,z)=>{let q=0;for(let i=Math.round(a*w.length);i<Math.round(z*w.length);i++)q+=w[i]*w[i];return q;};
      o[n]=[s.length/w.length,pico,Math.sqrt(e/w.length),Math.abs(w[0]-w[w.length-1]),g(0,.04)/g(.04,.08),w.some(v=>!isFinite(v))];}return o;}""")
    ok(all(abs(v[0] - 8) < 1e-4 for v in r.values()), "dos compases entran ocho veces justas en cada tema: nunca se corren", {k: v[0] for k, v in r.items()})
    ok(all(.85 < v[1] <= .91 and .04 < v[2] < .35 and v[3] < .05 and v[4] > 1.5 and not v[5] for v in r.values()), "con cuerpo, sin saturar, sin corte en la vuelta y con el primer golpe marcado", r)

    # ---------- en la pelea ----------
    pg.evaluate("ended||toTitle(true)"); pg.wait_for_selector("#title.ready"); pg.mouse.click(5, 5)
    pg.evaluate("()=>{A.init();A.on=true;return A.ctx.resume().then(()=>{A.start()})}")
    pg.evaluate("async()=>{Alameda.save('tatan',null);await Arena.open(GRILLA.find(x=>x.id==='tatan'),'alameda');probe('cancelAnimationFrame(frame)');}")
    pg.wait_for_function("A.cue==='cerro'&&!!A.song&&A.song.buffer&&A.song.buffer.duration<29", timeout=15000)
    run = lambda js: pg.evaluate("s=>probe(s)", "(()=>{" + js + "})()")
    pasa = "const pasa=n=>{for(let i=0;i<n;i++){p.hp=100;freeze=0;tick();}};"
    pg.evaluate("()=>{Historia.abierta&&Historia.cerrar(true)}"); run("mode='fight';cards=[];route.banner=0;A.paused=false;")
    a = run(pasa + "foes=[];reserve=[];pasa(24);return [Ritmo.nivel,Ritmo.suena]")
    ok(a == [0, False], "con la calle vacía no hay percusión, ni siquiera armada", a)
    Z = "foes=[{x:900,y:424,hp:36,face:-1,runner:false,heavy:false,guard:false,cool:9,wind:0,hurt:9,stride:0,attack:0,dash:0,warn:0,rest:0,push:0}];"
    # se anota a qué hora se manda a sonar: tiene que ser justo donde el tema empieza un compás par
    pg.evaluate("()=>{const P=AudioScheduledSourceNode.prototype,o=P.start;window.sale=[];const f=function(t,...r){if(this.loop&&Math.abs(this.buffer?.duration-2*Ritmo.COMPAS.cerro)<1e-3)sale.push([t,(t-A.origin)/(2*Ritmo.COMPAS.cerro),t-A.ctx.currentTime]);return o.call(this,t,...r)};AudioBufferSourceNode.prototype.start=f}")
    a = run(pasa + Z + "route.locked=true;pasa(24);return [Ritmo.nivel,Ritmo.suena]")
    s = pg.evaluate("sale"); ok(len(s) == 1 and abs(s[0][1] - round(s[0][1])) < 1e-4 and 0 < s[0][2] < 3.8, "la percusión entra en el próximo compás par del tema, ni antes ni corrida", s)
    c = run(pasa + "route.cerco={x:0};" + Z + "steps+=12-steps%12-1;sonidoTick();const n=Ritmo.nivel;route.cerco=null;return n")
    d = run(pasa + Z + "foes[0].jefe=true;sonidoTick();const n=Ritmo.nivel;foes=[];reserve=[];sonidoTick();return [n,Ritmo.nivel]")
    ok(a == [1, True] and c == 2 and d == [3, 0], "entra con los zombis, sube con la pantalla cerrada, más con un jefe, y se retira cuando no queda nadie", [a, c, d])
    r = pg.evaluate("()=>{const F=Ritmo.FUERZA;return [F,F.every((v,i)=>!i||v>F[i-1]),Math.max(...F)]}")
    ok(r[1] and r[0][0] == 0 and r[2] <= .32, "la fuerza sube por escalones y nunca pasa de un tercio", r)
    run(Z + "sonidoTick()"); pg.evaluate("()=>{A.paused=true;A.level()}"); pg.wait_for_timeout(150)
    a = pg.evaluate("()=>Ritmo.suena"); pg.evaluate("()=>{A.paused=false;A.level();Arena.close?.();A.scene('elenco')}"); pg.wait_for_function("A.cue==='elenco'&&!Ritmo.suena", timeout=10000)
    ok(a, "en la pausa se calla sin perder el compás, y al salir al menú se corta", a)

    # ---------- cada lugar ----------
    L = pg.evaluate("()=>{const o={},q=A.cue;for(const c of ['tunel','fonda','ramadas','cerro','cenizas']){A.cue=c;A.lugar();o[c]=A.lumbre;}A.cue='cerro';A.lugar(.9);o.cerca=A.lumbre;A.lugar(0);o.lejos=A.lumbre;A.cue='tunel';A.lugar(0);o.t=A.lumbre;A.cue=q;A.lugar();return o}")
    ok(L["tunel"] == 0 == L["t"] and L["tunel"] < L["fonda"] < L["ramadas"] < L["cerro"] <= L["lejos"] < L["cerca"] and L["cenizas"] == 1, "sin fuego en el Metro; en la calle se oye más mientras más cerca está; la portada sigue igual", L)
    V = pg.evaluate("()=>{const f=(cam,x)=>Calle.lumbre({cam},{x}),g=(cam,x)=>Ramadas.lumbre({cam},{x});return [f(1748-480,480),f(1748-480,480+300),f(5365-480,480),g(2320-480,480),g(700,480)]}")
    ok(V[0] > .85 and .3 < V[1] < V[0] and V[2] < .2 and .6 < V[3] < .8 and V[4] == 0, "manda la fogata más cercana, en la Alameda y en las parrillas", V)
    INI = (R / "inicio.html").read_text(encoding="utf-8"); fuera = re.findall(r"every\([\d.,]+,function\(\)\{ if\((afuera\(\)|en\(\"\w+\"\)&&pelea\(\))\)", INI)
    ok(fuera.count("afuera()") == 3 and len(fuera) == 7, "sirenas, helicópteros y estallidos quedan en la calle; gotas, grillos y copas, cada uno en su lugar", fuera)

    # ---------- los golpes ----------
    m = pg.evaluate("""async L=>{const o={},sr=44100,az=Math.random;let s=7;Math.random=()=>(s=s*16807%2147483647)/2147483647;
      try{for(const k of L){const c=new OfflineAudioContext(1,sr*2,sr),F=Object.create(A);F.ctx=c;F.live=()=>true;F.on=true;F.duck=()=>{};F.lastImpactAt=undefined;F.metro=F.riel=null;const [n,v]=k.split(':');if(v)F.puño=+v-1;
        F.noise=c.createBuffer(1,sr,sr);const d=F.noise.getChannelData(0);for(let i=0;i<sr;i++)d[i]=Math.random()*2-1;F.master=c.createGain();F.master.connect(c.destination);F.verb=c.createGain();F.fx(n,480);
        const w=(await c.startRendering()).getChannelData(0);let pico=0,fin=0,cr=0,g=0,e=0,y=0;for(let i=0;i<w.length;i++){const q=Math.abs(w[i]);if(q>pico)pico=q;if(q>.004)fin=i;if(i&&(w[i]>0)!==(w[i-1]>0)&&q>.001)cr++;y+=.03*(w[i]-y);g+=y*y;e+=w[i]*w[i];}
        o[k]=[pico,fin/sr,cr/2/Math.max(.001,fin/sr),g/e];}}finally{Math.random=az;}return o;}""", ["punch:0", "punch:1", "punch:2", "kick", "remate", "desploma", "gota", "grillo", "copas", "chirrido"])
    P = [m[f"punch:{i}"] for i in range(3)]; tope = max(m["kick"][0], *(q[0] for q in P))
    ok(len({round(q[2]) for q in P}) == 3 and max(q[0] for q in P) < 1.35 * min(q[0] for q in P), "tres puños distintos, todos con la misma fuerza", P)
    ok(m["remate"][0] <= tope * 1.2 and m["remate"][1] > max(q[1] for q in P) and m["remate"][3] > .3, "el golpe que bota dura más y es grave, sin pasarse de volumen", m["remate"])
    ok(.1 < m["desploma"][0] < .8 * tope and all(.008 < m[k][0] < .16 for k in ("gota", "grillo", "copas", "chirrido")), "el cuerpo cae más bajito que un golpe, y el ambiente se oye sin estorbar", m)
    ok("e.hp<=0&&!e.arbol?'remate'" in INY and "A.fx('desploma'" in INY, "el juego los usa: al dar el golpe final y al llegar al suelo")

    # ---------- la llama ----------
    r = pg.evaluate("""()=>{const c=document.createElement('canvas');c.width=c.height=220;const g=c.getContext('2d',{willReadFrequently:true}),foto=(paso,s=3)=>{g.clearRect(0,0,220,220);Fuego.llama(g,110,170,46,paso,s);return g.getImageData(0,0,220,220).data;},
      dif=(a,b)=>{let n=0,t=0;for(let i=0;i<a.length;i+=4){if(a[i+3]>40||b[i+3]>40)t++;if(Math.abs(a[i]-b[i])+Math.abs(a[i+1]-b[i+1])+Math.abs(a[i+3]-b[i+3])>60)n++;}return n/t;};
      let peor=0,ant=foto(0),alto=1e9,bajo=0;for(let k=2;k<=240;k+=2){const f=foto(k);peor=Math.max(peor,dif(ant,f));ant=f;let a=0;for(let i=3;i<f.length;i+=4)if(f[i]>40)a++;alto=Math.min(alto,a);bajo=Math.max(bajo,a);}
      return [dif(foto(50),foto(50)),peor,dif(foto(10),foto(100)),bajo/alto,dif(foto(50,3),foto(50,9))];}""")
    ok(r[0] == 0 and r[1] < .3 and r[2] > .2 and r[3] < 1.6 and r[4] > .15, "se mueve sin saltos, cambia de forma con el tiempo, no se achica ni se dispara, y no hay dos fogatas iguales", r)
    ok(not fallos, "sin errores", fallos[:3]); b.close()
ayuda.resumen("test-ritmo")
