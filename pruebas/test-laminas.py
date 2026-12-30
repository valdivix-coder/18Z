"""B143 · Lo que entregó el ilustrador (fase 1 del encargo nº 5), ya dentro del juego.

Lo que se vigila:
 · la alcantarilla: los cuatro cuadros caen en los pasos de siempre, hay UNA sola tapa en todo momento, y si le pegan a medio salir el hierro queda en su lugar;
 · el Guitarrazo: mismas reglas que antes, la pose del golpe es la que queda congelada en el impacto, no hay guitarras en el aire al recibir un golpe, esquivar
   o caminar, y el acorde marca el alcance real;
 · el cambio de canal se VE (hasta la B142 solo sonaba), según la hora, sin destellos, y no aparece con movimiento reducido;
 · el reportaje de las 08:12, la segunda tele y el extra del quiosco: se entienden solos, no cuentan como pista y salir sigue siendo un toque;
 · la pista del V-17 es solo fondo;
 · sin su hoja, todo vuelve al dibujo de antes.
Que se vea BIEN no lo dice esta prueba: eso se mira en una captura.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image
import ayuda, json, re
import numpy as np
from ayuda import ok

R = Path(ayuda.RAIZ)
INY = (R / "demo.js").read_text(encoding="utf-8").replace("  return {open,prepare", "window.probe=f=>eval(f);return {open,prepare")
BASE = """const paso=(n=1,f)=>{for(let i=0;i<n;i++){if(f&&f(i))return i;freeze=0;next=1e9;tick();}return n;};
const salvo=()=>{p.hp=100;p.inv=9;p.hurt=0;};
const uno=(x,y,o={})=>({x,y,face:Math.sign(p.x-x)||1,runner:false,heavy:false,guard:false,traza:null,hp:99,cool:99,wind:0,hurt:0,stride:0,attack:0,dash:0,warn:0,rest:0,push:0,...o});
const pelea=(i,ola)=>{cancelAnimationFrame(frame);clearInput();assisted=false;route=via.create(hero.id,false,{index:i});reset();mode='fight';route.banner=0;route.locked=true;route.cam=via.sectors[i].gate-430;p.x=430;p.y=421;steps=400;wave=ola-1;foes=[];reserve=[];spawn();};
const solo=(x=480)=>{cancelAnimationFrame(frame);clearInput();assisted=false;route=via.create(hero.id,false,{index:0});reset();mode='fight';route.banner=0;route.locked=true;route.cam=140;p.x=x;p.y=425;steps=500;wave=2;foes=[];reserve=[{role:'walk',edge:1,at:9e9,y:421}];cards=[];};
const espia=(o,k,f)=>{const v=o[k],l=[];o[k]=function(...a){l.push(f?f(...a):1);return v.apply(this,a);};return [l,()=>{o[k]=v;}];};
const cuadro=()=>{next=0;draw();next=1e9;};
"""
PESO = {"estatua-03": 270, "alcantarilla-01": 140, "guitarrazo-01": 300, "acorde-01": 300, "v17-01": 90, "vispera/0812-fondo-01": 320, "vispera/0812-gente-01": 120, "vispera/rasgado-01": 430, "vispera/lechuga-01": 160, "vispera/conductores-04": 80, "vispera/insolito-01": 330, "vispera/ruido-01": 90, "vispera/apagon-01": 40, "vispera/vitrina-01": 220}
ok(all((R / f"assets/{n}.webp").stat().st_size < k * 1024 for n, k in PESO.items()), "ninguna hoja pesa de más", {n: (R / f"assets/{n}.webp").stat().st_size // 1024 for n in PESO})
JS = (R / "game/laminas.js").read_text(encoding="utf-8")
T = json.loads(re.sub(r"(\w+):", r'"\1":', re.search(r"/\*laminas\*/const T=(\{.*?\});/\*fin\*/", JS).group(1)))
DE = {"tapa": "alcantarilla-01", "hierro": "alcantarilla-01", "guitarra": "guitarrazo-01", "acorde": "acorde-01", "derrame": "v17-01", "cartel": "v17-01"}
HOJAS = {n: Image.open(R / f"assets/{n}.webp").convert("RGBA") for n in set(DE.values())}
malos = [(s, i) for s, l in T.items() for i, (x, y, w, h, *_) in enumerate(l) if x + w > HOJAS[DE[s]].width or y + h > HOJAS[DE[s]].height or not HOJAS[DE[s]].crop((x, y, x + w, y + h)).getchannel("A").getbbox()]
ok({s: len(l) for s, l in T.items()} == {"tapa": 4, "hierro": 3, "guitarra": 8, "acorde": 8, "derrame": 3, "cartel": 2} and not malos, "cada recorte existe y tiene dibujo", malos)

# B162 · Un solo verde: el líquido de los charcos y de las alcantarillas tiene los tonos de la palabra ZOMBIES del título
def tono(im, caja=None):
    q = np.asarray((im.crop(caja) if caja else im).convert("RGBA")).reshape(-1, 4).astype(float); q = q[q[:, 3] > 220][:, :3]; mx, mn = q.max(1), q.min(1); s = (mx - mn) / np.maximum(mx, 1)
    r, g, b = q.T; h = np.where(g >= r, 120 - 60 * (r - b) / np.maximum(mx - mn, 1), 60 * (g - b) / np.maximum(mx - mn, 1)); m = (h > 50) & (h < 150) & (s > .8) & (mx > 95); return float(np.median(h[m]))
LOGO = tono(Image.open(R / "assets/logo.webp")); CHARCO = tono(HOJAS["v17-01"]); POZO = tono(HOJAS["alcantarilla-01"])
ok(abs(CHARCO - LOGO) < 12 and abs(POZO - LOGO) < 12, "el agua contaminada es del mismo verde que el título, en los charcos y en las alcantarillas", [round(LOGO), round(CHARCO), round(POZO)])

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox"]); fallos = []

    def nueva(h="lamon", corta=None, **o):
        pg = b.new_page(viewport={"width": 960, "height": 540}, **o); pg.set_default_timeout(15000); pg.on("pageerror", lambda e: fallos.append(str(e)))
        pg.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript", body=INY))
        if corta: pg.route(corta, lambda r: r.abort())
        pg.goto(ayuda.servidor(abiertas=True)); pg.wait_for_timeout(300); pg.evaluate("ended||toTitle()"); pg.wait_for_selector("#title.ready")
        pg.evaluate("async h=>{Alameda.save(h,Alameda.create(h,false).safe);await Arena.open(GRILLA.find(x=>x.id===h),true);probe('cancelAnimationFrame(frame)');}", h); return pg

    run = lambda pg, js: pg.evaluate("s=>probe(s)", "(()=>{" + BASE + js + "})()")
    pg = nueva(); pg.wait_for_function("probe('!!lamina')")

    # ---------- 1 · la alcantarilla ----------
    SALE = "const k='1.2130',edad=()=>route.salio?.[k]==null?-1:steps-route.salio[k],del=()=>foes.find(e=>e.nace?.de==='tapa'),vive=()=>del()?.nace.t??999;"
    r = run(pg, SALE + """const elige=Zombis.elige;Zombis.elige=()=>'senora';pelea(1,2);const hoja=art[4+Alameda.assets.indexOf('alcantarilla-01')],FIERRO=[...Laminas.T.tapa,Laminas.T.hierro[0],Laminas.T.hierro[2]];const v=[],viejo=espia(Entradas,'alcantarilla');let cara=null,quien='nadie';
      for(let i=0;i<600&&edad()<112;i++){salvo();foes.forEach(e=>{if(!e.nace)e.cool=99;});paso();if(edad()<0)continue;const [s,fin1]=espia(Laminas,'sale',(c,h,t)=>Laminas.cuadroTapa(t)),[d,fin2]=espia(ctx,'drawImage',(...a)=>a);cuadro();fin1();fin2();const h=d.filter(a=>a[0]===hoja&&a.length===9&&FIERRO.some(q=>q[0]===a[1]&&q[1]===a[2]));
        cara??=route.salioCara?.[k];if(del())quien=del().traza;v.push([vive(),s.length?s[0]:-1,h.length]);}
      viejo[1]();Zombis.elige=elige;const cambios=[];for(const [t,c] of v)if(!cambios.length||cambios.at(-1)[1]!==c)cambios.push([t,c]);
      return {cambios,una:v.every(q=>q[2]===1),viejo:viejo[0].length,cara,quien};""")
    c = [q[1] for q in r["cambios"]]; t = [q[0] for q in r["cambios"]]
    ok(c == [0, 1, 2, 3, -1] and t[1:] == [24, 34, 53, 999], "los cuatro cuadros caen en los pasos 0, 24, 34 y 53 de su salida, y después retoma su marcha de siempre", r["cambios"])
    ok(r["una"] and r["viejo"] == 0, "hay una sola tapa en todo momento, antes, durante y después", r); ok(r["quien"] is None, "de ahí sale siempre el oficinista, que es a quien se dibujó", r["quien"])
    r = run(pg, SALE + """pelea(1,2);for(let i=0;i<600&&edad()<40;i++){salvo();foes.forEach(e=>{if(!e.nace)e.cool=99;});paso();}const e=del(),antes=[!!e,e.traza];damage(e,18,1,'hit');paso(2,salvo);
      const [s,f1]=espia(Laminas,'sale'),[h,f2]=espia(Laminas,'hierro',(c,o,x,y,z,t,l,d)=>!!d);cuadro();f1();f2();return [...antes,e.hp,!e.nace,s.length,h.includes(false)];""")
    ok(r == [True, None, 18, True, 0, True], "si le pegan a medio salir se levanta ahí mismo, y la boca y la tapa se quedan en la calle", r)
    r = run(pg, "pelea(1,2);const [h,f]=espia(Laminas,'hierro',(c,o,x,y,z,t)=>t);cuadro();f();return [h.length>0,h.every(t=>t===null)];"); ok(r == [True, True], "antes de abrirse se ve cerrada, en su lugar", r)

    # ---------- 2 · el Guitarrazo ----------
    r = run(pg, """solo();foes=[];const v=[];press('hit');let carga=new Set();
      for(let i=0;i<200&&!(p.kind==='power'&&p.cool>0);i++){salvo();paso();const q=posePoder();if(q>=0)carga.add(q);}release('hit');foes=[uno(330,421),uno(640,430),uno(700,425),uno(262,421)];
      const hp0=foes.map(e=>e.hp);for(let n=1;n<=26;n++){v.push([n,p.age,posePoder(),foes.map((e,i)=>e.hp-hp0[i]).join()]);salvo();paso();}
      return {carga:[...carga].sort(),v,cards:cards.length};""")
    pose = {}; [pose.setdefault(q[2], q[0]) for q in r["v"]]
    golpe = next(q for q in r["v"] if q[3] != "0,0,0,0")
    ok(r["carga"] == [0, 1, 2] or r["carga"] == [0, 1], "mientras carga: la guitarra al hombro y el rasgueo", r["carga"])
    ok(golpe[1] == 3 and golpe[2] == 3 and golpe[3] == "-36,-36,0,0", "pega una sola vez, en el paso 3 y con 36, a quien está dentro; y en ese paso ya se ve la pose del golpe", golpe)
    ok([pose.get(i) for i in range(2, 8)] == [1, 3, 7, 11, 16, 20] and r["v"][-1][2] == -1, "las seis poses pasan una sola vez, en orden, y termina en la guardia normal", pose)
    r = run(pg, """const o={};const lanza=()=>{solo();foes=[uno(640,430)];press('hit');for(let i=0;i<200&&!(p.kind==='power'&&p.cool>0);i++){salvo();paso();}release('hit');paso(5,salvo);};
      lanza();o.va=posePoder();p.hurt=.2;o.golpe=posePoder();lanza();paso(12,salvo);o.quieta=posePoder();p.moving=true;o.camina=posePoder();p.moving=false;p.dodge=5;o.esquiva=posePoder();
      solo();press('hit');paso(40,salvo);o.carga=posePoder();release('hit');paso(1,salvo);o.suelta=posePoder();return o;""")
    ok(r["va"] == 3 and r["quieta"] >= 5 and r["golpe"] == r["camina"] == r["esquiva"] == r["suelta"] == -1 and r["carga"] in (0, 1), "al recibir un golpe, caminar, esquivar o soltar el botón no queda ninguna guitarra", r)
    r = run(pg, "return [powers.voz.damage,powers.voz.rx,powers.voz.ry,powers.voz.push,moves.power.wind,moves.power.active,moves.power.recover,hero.power];"); ok(r == [36, 192, 68, 74, 3, 12, 8, "Guitarrazo"], "las reglas del poder son las mismas de siempre", r)
    izq, der = run(pg, "let q;Laminas.pinta({drawImage:(...a)=>{q=a;}},{},'acorde',3);return [-q[5],q[5]+q[7]];"); ok(185 <= izq <= 215 and 185 <= der <= 215 and abs(izq - der) < 14, "el acorde del golpe mide lo que alcanza de verdad: 192 a cada lado", [izq, der])
    r = run(pg, """solo();foes=[];const [a,f]=espia(Laminas,'acorde',(c,h,i,x,y,d,z)=>[i,x,d]);const [g,f2]=espia(Laminas,'cuerpo',(c,h,q,i)=>i);p.face=-1;press('hit');let doble=false;const v=[];
      for(let i=0;i<110;i++){salvo();paso();a.length=g.length=0;cuadro();if(a.length>1||g.length>1)doble=true;if(a.length)v.push([a[0][0],a[0][2],g[0]]);}f();f2();return [doble,v.filter(q=>q[2]!=null).length>30,v.filter(q=>q[2]!=null&&q[0]!==q[2]).length,[...new Set(v.map(q=>q[1]))]];""")
    ok(r == [False, True, 0, [-1]], "un solo acorde y una sola guitarra a la vez, siempre el mismo cuadro y mirando al mismo lado", r)

    # ---------- 3 · la pista del V-17 ----------
    r = run(pg, "const o=[],libre=(x)=>Alameda.decorado.every(d=>Math.abs(d.x-x)>60);for(const [x] of Laminas.RASTRO)o.push(libre(x),Math.abs(x-Estatua.LUGAR.x)>200,Math.abs(x-Alameda.boca)>400);solo();const [d,f]=espia(Laminas,'rastro',(c,h)=>!!h);cuadro();f();return [o.every(Boolean),d];")
    ok(r[0] and r[1] == [True], "el rastro no pasa por nada que se use: ni objetos, ni la estatua, ni la bajada al Metro", r)
    r = run(pg, "solo();route.cam=6560;foes=[];const foto=()=>{cuadro();return ctx.getImageData(0,ctx.canvas.height*.86|0,ctx.canvas.width,30).data;};const a=foto();const b=foto();let n=0;for(let i=0;i<a.length;i++)if(a[i]!==b[i])n++;return n;"); ok(r == 0, "y no se mueve ni brilla", r)

    r = pg.evaluate("""async()=>{const o={};for(const [v,js] of [['combinacion',"route.cam=0;"],['linea2',"route.cam=Linea2.sectors.find(s=>s.id==='toesca').start;route.doors=1;route.anden=1;route.speed=0;route.locked=true;"],['combinacion',"route.cam=1500;"]]){const V={combinacion:Combinacion,linea2:Linea2}[v];
        V.save('lamon',V.create('lamon',false).safe);probe('exit()');await Arena.open(GRILLA.find(x=>x.id==='lamon'),v);probe('cancelAnimationFrame(frame)');
        o[v+(js.includes('1500')?' lejos':'')]=probe("(()=>{"+js+"mode='fight';foes=[];cards=[];const v=Laminas.papel,l=[];Laminas.papel=(c,h,...a)=>{l.push([h?.width,a.at(-1).join(' ')]);return v(c,h,...a);};next=0;draw();next=1e9;Laminas.papel=v;return l;})()");}return o;}""")
    A = HOJAS["v17-01"].width; ok(r == {"combinacion": [[A, "¿ESPUMA? DA AVISO"]], "linea2": [[A, "¿Y EL INFORME?"]], "combinacion lejos": []}, "el papel de la llave está en Los Héroes y en Toesca, y en ninguna otra parte del andén", r)

    # ---------- 4 · los noticieros ----------
    LEE = """window.lee=(p,i)=>{$('lectura').parentElement.classList.add('leyendo');Historia.abrir($('lectura'),p.slice(i),{});};window.luz=async t=>{for(const a of document.getAnimations())if(/hCambio|hCorte/.test(a.animationName)){a.pause();a.currentTime=t;}const e=$('lecEstatica'),s=getComputedStyle(e),q=getComputedStyle(e,'::after'),n=getComputedStyle(e,'::before');
      return [s.visibility,+s.opacity,+q.opacity,q.backgroundImage.includes('rasgado-01'),n.backgroundImage.includes('ruido-01'),q.backgroundPosition,s.display];};window.HE=GRILLA.find(x=>x.id==='lamon');"""
    pg.evaluate(LEE); d = {}
    for i, n in enumerate(("turno", "fonderos", "congreso", "anuncio", "plaza", "estudio", "cadena", "corte")):
        pg.evaluate("i=>lee(Historia.intro(HE),i)", i); d[n] = [pg.evaluate("t=>luz(t)", t) for t in (30, 100, 160, 230, 300, 419.9)]
    ok(all(v[1][0] == "visible" and v[1][1] == 1 and v[1][2] == 1 and v[1][3] and v[1][4] for v in d.values()), "el cambio de canal SE VE: tiene dibujo y está a la vista", {k: v[1] for k, v in d.items()})
    ok(all(v[0][2] == 0 and v[4][2] == 0 and v[5][1] < .02 for v in d.values()), "las bandas duran del 0,06 al 0,26, y a los 0,42 segundos no queda nada", {k: [v[0][2], v[4][2], v[5][1]] for k, v in d.items()})
    grupo = {k: tuple(q[5] for q in v[1:4]) for k, v in d.items()}
    ok(grupo["fonderos"] == grupo["congreso"] and grupo["anuncio"] == grupo["plaza"] and grupo["estudio"] == grupo["cadena"] == grupo["corte"] and len(set(grupo.values())) == 3, "de día la señal se corta limpia, al atardecer se ensucia y de noche se rompe", grupo)
    faltan = pg.evaluate("Promise.all(['rasgado-01','ruido-01','0812-fondo-01','0812-gente-01','lechuga-01','conductores-04','insolito-01','1305-fondo-01','1305-gente-01','1305-brasas-01'].map(n=>fetch('assets/vispera/'+n+'.webp').then(r=>r.ok)))"); ok(all(faltan), "todas las imágenes existen", faltan)
    ok(max(Image.open(R / "assets/vispera/ruido-01.webp").convert("L").getextrema()) < 245, "la nieve no llega a blanco: no hay destello")
    pg.evaluate("lee(Historia.intro(HE),0)"); r = pg.evaluate("[...document.querySelectorAll('.h-video .h-esc,.h-video .h-z')].map(e=>e.classList.contains('h-z')?'zombi':e.style.backgroundImage.match(/0812-\\w+/)[0])")
    ok(r == ["0812-fondo", "zombi", "0812-gente"], "08:12: la calle, un solo zombi y, delante, la fila de oficinistas", r)
    r = pg.evaluate("[...document.querySelectorAll('.h-video .h-esc')].map(e=>{const q=e.getBoundingClientRect();return [Math.round(q.y),Math.round(q.width),Math.round(q.height)]})"); ok(r[0] == r[1], "las dos capas calzan", r)

    # B145 · las 13:05, de día (arte/entregas/TELEVISION-1B.md): el parque se acerca, la entrevista no se mueve y las brasas van pegadas a la parrilla
    r = pg.evaluate('''()=>{lee(Historia.intro(HE),1);const q=[...document.querySelectorAll('.h-t13 .h-esc')].map(e=>[e.style.backgroundImage.match(/1305-\\w+/)?.[0],getComputedStyle(e).animationName,getComputedStyle(e).backgroundColor]),b=document.querySelector('.h-brasas'),s=getComputedStyle(b);
      return {q,zombis:document.querySelectorAll('.h-t13 .h-z').length,x:b.offsetLeft-document.querySelector('.h-t13 .h-esc').offsetLeft,y:b.offsetTop,w:b.offsetWidth,anima:s.animationName,dura:s.animationDuration,vueltas:s.animationTimingFunction};}''')
    ok([v[:2] for v in r["q"]] == [["1305-fondo", "hZoom"], ["1305-gente", "none"]] and r["q"][1][2] == "rgba(0, 0, 0, 0)" and r["zombis"] == 0, "13:05: es de día, con un solo cocinero que ya se convirtió, y sin los zombis sueltos de antes", r)
    ok(abs(r["x"] - 483) <= 1 and r["y"] == 152 and r["w"] == 192 and r["dura"] == "0.33333s, 2s" and "steps(8" in r["vueltas"] and "steps(6" in r["vueltas"], "las brasas caen en su parrilla: 48 cuadros a 24 por segundo", r)
    # Simón, 27 dic: conducen dos, Falsate y el de rulos, y Falsate no sonríe. Desde la B155 es un dibujo del ilustrador hecho así, y no un recorte
    css = (R / "historia.css").read_text(encoding="utf-8"); ok("conductores-04" in css and "conductores-03" not in css and not list((R / "assets/vispera").glob("conductores-0[123].webp")) and "scaleX(-1)" not in css[css.index(".h-live .dupla{"):].split("}")[0], "en el Semanario Paranormal conducen los dos de la lámina aprobada, y no van espejados")
    r = pg.evaluate('''()=>{const t=h=>Historia.tele(GRILLA.find(x=>x.id===h))[1].html,f=t('falzate'),l=t('lamon');return [f.includes('¡Ese soy yo! Pero fíjense en la puerta.'),l.includes('¿Vieron quién se asomó a la puerta?')&&!l.includes('Ese soy yo'),f.replace(/<div class="h-ctx[\\s\\S]*$/,'')===l.replace(/<div class="h-ctx[\\s\\S]*$/,'')];}''')
    ok(r == [True, True, True], "Falsate se reconoce en la tele; los demás ven lo mismo y comentan otra cosa", r)

    # ---------- 5 · el caso de la lechuga ----------
    pg.evaluate("lee(Historia.tele(HE),1)"); t = pg.inner_text("#lecHoja")
    ok(pg.evaluate("Historia.pagina") == "uno" and "¿BROTE ZOMBIE EN LA PARCELA?" in t.replace("\n", " ") and "Testimonio de un agricultor" in t and "FICCIÓN 18Z" in t and "V-17" not in t, "la segunda tele cuenta la denuncia, dice de quién es y que es ficción", t)
    # B148, Simón: «debe verse como un canal que está en espera de comenzar, con un chat en vivo». El chat sigue al de las 08:12: a quien se contagió se le nota
    r = pg.evaluate('''()=>{const m=document.querySelector(".h-live .mini").getBoundingClientRect(),c=document.querySelector(".h-live .chat").getBoundingClientRect(),g=e=>getComputedStyle(e),t=[...document.querySelectorAll(".h-live *")].filter(e=>[...e.childNodes].some(n=>n.nodeType===3&&n.data.trim())).map(e=>parseFloat(g(e).fontSize));
      return [m.width/m.height,m.right<=c.left+1,Math.min(...t),[...document.querySelectorAll(".h-live .chat p")].length,document.querySelector(".h-live .dupla").getBoundingClientRect().left>m.left+m.width*.6];}''')
    ok("Esperando el directo" in t and "En vivo en 2 minutos" in t and "CHAT EN VIVO" in t and "1.818 esperando" in t and 1.75 < r[0] < 1.86 and r[1] and r[2] >= 17 and r[3] >= 6 and r[4], "es un directo por empezar: miniatura, cuenta regresiva, gente esperando y chat al lado", [r, t])
    amanecer = pg.evaluate("[...new DOMParser().parseFromString(Historia.intro(HE)[0].html,'text/html').querySelectorAll('.h-chat b')].map(b=>b.textContent)"); noche = pg.evaluate("[...document.querySelectorAll('.h-live .chat b')].map(b=>b.textContent)")
    ok(len(set(noche) & set(amanecer)) >= 4, "en el chat está la misma gente de las 08:12", [amanecer, noche])
    intro = pg.evaluate("Historia.intro(HE).map(p=>p.html).join(' ')").lower(); ok(not re.search(r"lechuga|v-17|espuma|agricultor", intro), "el reportaje inicial no anticipa nada")
    r = [pg.evaluate("i=>{lee(Historia.kiosco(Alameda.portadas,HE),i);return [$('lecExtra').hidden,Historia.verExtra()]}", i) for i in range(7)]; ok(r == [[True, False]] * 7, "antes de la última hoja nadie ofrece nada", r)
    pg.evaluate("lee(Historia.kiosco(Alameda.portadas,HE),7)"); ok(pg.is_visible("#lecExtra") and pg.is_hidden("#lecSalta") and "CALLE" in pg.inner_text("#lecSigue"), "en la última hoja se puede ver el extra o irse a la calle")
    pg.wait_for_timeout(400); caja = pg.locator("#lecExtra").bounding_box(); pg.click("#lecExtra"); t = pg.inner_text("#lecHoja")
    ok(pg.evaluate("Historia.pagina") == "insolito" and "¡LECHUGA CONTAMINADA" in t and "FICTICIA DE 18Z" in t and "Es la señora del agricultor" in t and min(caja["width"], caja["height"]) >= 44, "un toque lo abre, y quien vio la tele la reconoce", t)
    ok(pg.is_hidden("#lecExtra") and pg.is_visible("#lecSalta") and "agricultor dice" in pg.get_attribute(".h-diario", "aria-label"), "no ofrece otro más, y en voz alta dice quién habla")
    pg.wait_for_timeout(400); pg.click("#lecSigue"); ok(not pg.evaluate("Historia.abierta"), "otro toque, y a la calle")
    q = nueva(); q.evaluate(LEE); q.evaluate("localStorage.removeItem('18z.portadas.v1');probe('leer(Historia.kiosco(Alameda.portadas,hero).slice(7))')"); q.wait_for_timeout(400); q.keyboard.press("e"); t = q.inner_text("#lecHoja")
    ok("Y todavía le quedó hambre" in t and q.evaluate("JSON.parse(localStorage.getItem('18z.portadas.v1'))") == ["zelm"], "sin haber visto la tele el chiste es otro, y el extra no cuenta como portada leída", t)
    q.wait_for_timeout(400); q.keyboard.press("Escape"); ok(q.evaluate("Arena.state.mode") == "fight", "y se sale con Escape como siempre")

    for tecla in ("Enter", " "):
        q.evaluate("probe('leer(Historia.kiosco(Alameda.portadas,hero).slice(7))')"); q.wait_for_timeout(400); q.focus("#lecExtra"); q.keyboard.press(tecla); ok(q.evaluate("Historia.pagina") == "insolito", "con el foco en el botón, la tecla también lo abre: " + repr(tecla), q.evaluate("Historia.pagina")); q.wait_for_timeout(400); q.keyboard.press("Escape")
    q.close()

    # ---------- 6 · movimiento reducido, y sin las hojas ----------
    q = nueva(reduced_motion="reduce"); q.wait_for_function("probe('!!lamina')"); q.evaluate(LEE); q.evaluate("lee(Historia.intro(HE),4)"); ok(q.evaluate("luz(100)")[6] == "none", "con movimiento reducido el canal cambia de una vez"); q.evaluate("lee(Historia.intro(HE),1)"); ok(q.evaluate("['.h-brasas','.h-t13 .h-lento'].map(s=>getComputedStyle(document.querySelector(s)).animationName)") == ["none", "none"], "y a las 13:05 las brasas y el parque quedan quietos")
    r = run(q, "solo();press('hit');const v=new Set();paso(60,()=>{salvo();const i=posePoder();if(i>=0)v.add(i);});return [...v];"); ok(r == [0], "y la carga es una sola pose quieta", r); q.close()
    q = nueva(corta=re.compile(r"guitarrazo-01|acorde-01")); q.wait_for_timeout(400)
    r = run(q, "solo();foes=[uno(640,430)];press('hit');for(let i=0;i<200&&!(p.kind==='power'&&p.age>=3);i++){salvo();paso();}cuadro();return [lamina,posePoder(),foes[0].hp];"); ok(r == [None, -1, 63], "sin su hoja, La Mon pelea igual con el dibujo de antes", r); q.close()
    q = nueva("tatan"); q.wait_for_function("probe('!!lamina')"); r = run(q, "return [lamina.cuerpo===images.get('guitarrazo-01'),posePoder()];"); ok(r == [False, -1], "nadie más carga con la guitarra", r); q.close()
    ok(not fallos, "sin errores", fallos[:3]); b.close()
ayuda.resumen("test-laminas")
