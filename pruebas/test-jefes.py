"""B158 · Los cuerpos propios de Paco Zombie, El Emperador, La Vieja Lucía y su gente, y los tres cierres de etapa.

Es solo dibujo, y eso es lo que se vigila:
 · con las hojas nuevas y sin ellas, la pelea es la MISMA paso a paso (posiciones, vida, avisos y daño);
 · cada estado del combate tiene su pose, y la pose la manda el estado: en la furia de Lucía el orden cambia y el dibujo lo sigue;
 · nada se duplica: ni el escudo, ni la sartén, ni la carta de Paco; quien ya trae la inclinación dibujada no se inclina otra vez;
 · de pie miden lo de siempre, pisan donde pisaban y miran a quien juega;
 · si una hoja no llega vuelve el cuerpo de antes, y cada una se carga solo en su etapa;
 · los cierres traen su lugar detrás, las cuentas se leen igual y el final no lleva ninguno.
"""
import re
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image
import ayuda
from ayuda import ok

RAIZ = Path(ayuda.RAIZ)
INY = (RAIZ / "demo.js").read_text(encoding="utf-8").replace("  return {open,prepare", "window.probe=f=>eval(f);return {open,prepare")
HOJAS = {"paco-01": 9, "emperador-01": 8, "lucia-01": 8, "gente-01": 8}
# anota qué recorte se dibuja de cada hoja nueva, con la transformación que tenía el lienzo
ESPIA = """window.V=[];{const o=CanvasRenderingContext2D.prototype.drawImage;CanvasRenderingContext2D.prototype.drawImage=function(i,...r){
  const n=(i.src||'').match(/assets\\/((?:paco|emperador|lucia|gente)-01)/)?.[1];if(n&&r.length===8){const m=this.getTransform();V.push([n,r.slice(0,4).join(),r.slice(4),Math.round(Math.atan2(m.b,m.a*Math.sign(m.a*m.d||1))*1000)/1000,Math.sign(m.a),Math.round((m.f+m.d*(r[5]+r[7]))/m.d)]);}
  return o.call(this,i,...r)};}"""

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox"])

    def nueva(sin=False, quieto=False):
        pg = b.new_context(viewport={"width": 844, "height": 390}, is_mobile=True, has_touch=True, reduced_motion="reduce" if quieto else "no-preference").new_page(); pg.set_default_timeout(15000)
        pg.fallos = []; pg.pedidas = []; pg.on("pageerror", lambda e: pg.fallos.append(str(e))); pg.on("request", lambda r: pg.pedidas.append(r.url.split("/")[-1]))
        pg.add_init_script(ESPIA); pg.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript", body=INY))
        if sin: pg.route(re.compile("(paco|emperador|lucia|gente)-01"), lambda r: r.abort())
        pg.goto(ayuda.servidor(abiertas=True)); pg.evaluate("ended||toTitle(true)"); pg.wait_for_selector("#title.ready"); return pg
    run = lambda pg, js: pg.evaluate("s=>probe(s)", "(()=>{cancelAnimationFrame(frame);" + js + "})()")
    def alameda(pg):
        pg.evaluate("""async()=>{if(probe('mode')!=='off')probe('exit()');Alameda.save('pedrito',{version:1,id:'pedrito',hp:100,lives:3,kills:14,score:1000,elapsed:1,best:0,assist:false,index:4});await Arena.open(GRILLA.find(x=>x.id==='pedrito'),true)}""")
    def fonda(pg, lucia=False):
        pg.evaluate("""async()=>{if(probe('mode')!=='off')probe('exit()');Fonda.save('pedrito',{version:1,id:'pedrito',hp:100,lives:3,kills:14,score:1000,elapsed:1,best:0,assist:false,index:4,consumos:['corazon','arma'],mesas:{}});await Arena.open(GRILLA.find(x=>x.id==='pedrito'),'fonda')}""")
        run(pg, "press('right');for(let i=0;i<900&&!route.duelo;i++)tick();release('right');" + ("entraLucia();" if lucia else "") + "return 0;")
    # `cual(serie)`: qué poses de esa serie se dibujaron en el último cuadro
    CUAL = "const cual=(s,f)=>{freeze=0;bursts=[];V=[];if(f)f();draw();return V.filter(v=>v[0]===Jefes.HOJA[s]).map(v=>Jefes.CUERPOS[s].findIndex(q=>q.slice(0,4).join()===v[1])).filter(i=>i>=0);};"
    PACO = "const nace=(x=560,m={})=>{foes=[{x,y:430,hp:240,face:-1,runner:false,heavy:true,guard:true,blindado:true,paco:1,abre:0,golpes:0,ultimo:-999,saluda:0,cool:9,wind:0,hurt:0,stride:0,attack:0,dash:0,warn:0,rest:0,push:0,...m}];reserve=[];Object.assign(p,{x:330,y:430,face:1,inv:0,hp:100});return foes[0];};"

    # ---------- 1 · las hojas ----------
    pg = nueva(); T = pg.evaluate("Jefes.CUERPOS")
    ok({k: len(v) for k, v in T.items()} == {"paco": 9, "emperador": 8, "lucia": 8, "agente": 3, "seguidora": 3, "relevo": 2}, "nueve poses de Paco, ocho de cada jefe, tres de cada refuerzo y dos de la sartén", {k: len(v) for k, v in T.items()})
    A = {n: Image.open(RAIZ / f"assets/{n}.webp").convert("RGBA") for n in HOJAS}; H = pg.evaluate("Jefes.HOJA"); D = {"paco": 2.17, "agente": 2.17, "seguidora": 2.17}
    malos = [(s, i) for s, l in T.items() for i, (x, y, w, h, *_) in enumerate(l) if x + w > A[H[s]].width or y + h > A[H[s]].height or A[H[s]].crop((x, y, x + w, y + h)).getchannel("A").point(lambda v: 255 if v > 6 else 0).getbbox() is None]
    ok(not malos, "cada recorte cae dentro de su hoja y trae un cuerpo", malos)
    ok(all(a.width * a.height * 4 < 8.2e6 for a in A.values()), "ninguna hoja pasa de 8 MB en memoria", {n: a.size for n, a in A.items()})
    alto = lambda s, i: T[s][i][3] / D.get(s, 2.034)
    m = {s: round(alto(s, i)) for s, i in (("paco", 6), ("emperador", 1), ("lucia", 1), ("agente", 1), ("seguidora", 1))}
    ok(all(abs(m[s] - v) <= 9 for s, v in {"paco": 212, "emperador": 236, "lucia": 236, "agente": 182, "seguidora": 182}.items()), "de pie miden lo de siempre: 212, 236 y 182", m)
    pies = {(s, i): round(q[5] + q[3] / D.get(s, 2.034), 1) for s, l in T.items() for i, q in enumerate(l)}
    ok(all(-3 <= v <= 5 for v in pies.values()), "todas las poses pisan el mismo suelo", {k: v for k, v in pies.items() if not -3 <= v <= 5})
    def papel(i):
        x, y, w, h = T["paco"][i][:4]; q = A["paco-01"].crop((x + 132, y + 122, x + 205, y + 184)).tobytes()
        return sum(1 for r, g, z, a in zip(q[::4], q[1::4], q[2::4], q[3::4]) if a > 200 and r > 205 and g > 195 and z > 165)
    ok(papel(7) > 700 and papel(8) < papel(7) * .12, "la última pose de Paco es la misma, ya sin la carta en la mano", [papel(7), papel(8)])

    # ---------- 2 · Paco ----------
    alameda(pg)
    ok("paco-01.webp" in pg.pedidas and not {"lucia-01.webp", "emperador-01.webp", "gente-01.webp"} & set(pg.pedidas), "en la Alameda se carga solo Paco", [u for u in pg.pedidas if "-01.webp" in u][-6:])
    r = run(pg, CUAL + PACO + """const o={};let e=nace();o.camina=[0,.21].map(s=>cual('paco',()=>{e.stride=s;}));o.junto=cual('paco',()=>{e.x=400;e.stride=0;});
      for(const [n,m] of Object.entries({aviso:{esc:{fase:'aviso',t:20,dir:-1,y:430}},empuja:{esc:{fase:'activo',t:4,dir:-1,y:430}},queda:{esc:{fase:'expuesto',t:40,dir:-1,y:430},guard:false},abierto:{abre:90,guard:false}}))o[n]=cual('paco',()=>nace(440,m));
      const F={fase2:true,guard:false,hp:110,pierde:steps-60};o.pierde=cual('paco',()=>nace(560,{...F,pierde:steps+165}));o.avisa=cual('paco',()=>nace(560,{...F,warn:20}));o.corre=cual('paco',()=>nace(560,{...F,dash:9}));o.cansado=cual('paco',()=>nace(560,{...F,rest:20}));o.sigue=[0,.21].map(s=>cual('paco',()=>nace(560,{...F,stride:s})));return o;""")
    ok(r == {"camina": [[0], [1]], "junto": [1], "aviso": [2], "empuja": [3], "queda": [5], "abierto": [5], "pierde": [5], "avisa": [6], "corre": [4], "cansado": [6], "sigue": [[4], [6]]}, "cada momento de Paco tiene su pose, una sola vez por cuadro", r)
    r = run(pg, CUAL + PACO + """let e=nace(440,{esc:{fase:'aviso',t:20,dir:-1,y:430}}),n=0;const o=dibujaEscudo;cual('paco');const a=V.map(v=>v[3]);nace(560,{fase2:true,guard:false,pierde:0,warn:20});cual('paco');a.push(V[0][3]);nace(560,{fase2:true,guard:false,pierde:0,dash:9});cual('paco');a.push(V[0][3]);
      const lado=[-1,1].map(f=>{e=nace(f<0?560:120,{face:f,y:430});cual('paco');return [V[0][4],V[0][5]];});return [a,lado];""")
    ok(all(abs(v) < .03 for v in r[0]), "nadie lo inclina de nuevo: el aviso y la carrera ya vienen dibujados", r[0]); ok(r[1][0][0] != r[1][1][0], "mira hacia quien juega, por los dos lados", r[1])
    src = (RAIZ / "demo.js").read_text(encoding="utf-8")
    ok("!a.fase2&&!cuerpo)dibujaEscudo" in src and "a.jefe==='lucia'&&!cuerpo" in src, "ni un segundo escudo ni una segunda sartén encima del dibujo")
    r = run(pg, CUAL + """foes=[];reserve=[];route.safe.index=5;route.safe.papel=false;route.papelX=route.cam+500;route.papelDe=430;const o=[2,8,16,24].map(t=>cual('paco',()=>{route.papelT=steps-t;}));o.push(cual('paco',()=>{route.papelT=steps-27;}),cual('paco',()=>{route.papelT=steps-400;}),cual('paco',()=>{route.safe.papel=true;}),cual('paco',()=>{route.papelT=null;}));return o;""")
    ok(r == [[6], [6], [7], [7], [8], [8], [8], [8]], "vencido: se queda con las manos vacías, se sienta con la carta y, cuando ella vuela al suelo, ya no la tiene", r)

    # ---------- 3 · los jefes ----------
    fonda(pg)
    ok({"emperador-01.webp", "lucia-01.webp", "gente-01.webp"} <= set(pg.pedidas) and not pg.evaluate("Jefes.tiene('paco')"), "en la Gran Fonda, los jefes y su gente; a Paco se le suelta")
    r = pg.evaluate("[['emperador',1],['lucia',1],['agente',1],['seguidora',1]].map(([s,i])=>{const c=Jefes.cuerpo(s,i,1),k=Jefes.cuerpo(s,i,.8);return [Math.round(c.alto),c.h,Math.round(k.alto/c.alto*100)];})")
    ok(all(abs(a - h) <= 9 and k == 80 for a, h, k in r) and [h for _, h, _ in r] == [236, 236, 182, 182], "y así se dibujan en la pelea: ni más grandes ni más chicos, y se achican al alejarse", r)
    r = run(pg, CUAL + "const e=foes.find(o=>o.jefe),d=route.duelo,o={};e.x=600;p.x=330;for(const [n,t] of [['aviso0',0],['aviso',53],['carga0',54],['carga',89],['sinaire0',90],['sinaire',233],['desfila',300]])o[n]=cual('emperador',()=>{d.t=t;d.llama=undefined;e.stride=0;});o.paso=cual('emperador',()=>{e.stride=.21;});o.llama=cual('emperador',()=>{d.t=236;d.llama=steps;});return o;")
    ok(r == {"aviso0": [2], "aviso": [2], "carga0": [3], "carga": [3], "sinaire0": [5], "sinaire": [5], "desfila": [0], "paso": [1], "llama": [4]}, "El Emperador: bastón, carga, sin aire, chasquido y desfile, justo en sus pasos", r)
    r = run(pg, CUAL + "const d=route.duelo;p.inv=1e9;foes=foes.filter(o=>o.jefe);reserve=[];d.t=234;d.llama=undefined;tick();const a=[d.llama!=null];d.t=Jefes.EMPERADOR.ciclo+233;d.llama=undefined;foes.push(...[0,1].map(i=>({x:200+i*400,y:421,hp:36,face:1,agente:true,cool:9,wind:0,hurt:0,stride:0,attack:0,dash:0,warn:0,rest:0,push:0})));reserve=[];tick();tick();a.push(d.llama!=null);return a;")
    ok(r == [True, False], "chasquea solo si de verdad llama a alguien", r)
    r = run(pg, CUAL + "route.duelo.t=300;const g=(m)=>{foes=foes.filter(o=>o.jefe).concat({x:430,y:421,hp:36,face:-1,agente:true,cool:9,wind:0,hurt:0,stride:0,attack:0,dash:0,warn:0,rest:0,push:0,...m});};return ['agente','seguidora'].map(s=>[{},{stride:.21},{wind:.2},{attack:9}].map(m=>cual(s,()=>g({...m,dama:s==='seguidora'}))));")
    ok(r == [[[0], [1], [0], [2]]] * 2, "el agente da su puño y la seguidora su carterazo solo al atacar", r)
    r = run(pg, CUAL + "iniciaRelevo();relevoPag=0;const a=[cual('emperador'),cual('relevo'),cual('lucia')];relevoPag=1;a.push(cual('emperador'),cual('relevo'));return a;")
    ok(r == [[0], [0], [], [6], [1]], "el relevo: ella levanta la sartén, y al bajarla él se encoge", r)
    q = run(pg, "relevoPag=1;V=[];draw();const c=V.find(v=>v[0]==='emperador-01'),s=V.find(v=>v[0]==='gente-01');return [c,s];")
    fonda(pg, True)
    r = run(pg, CUAL + "const e=foes.find(o=>o.jefe),d=route.duelo,o={};e.x=640;p.x=350;o.entra=[cual('lucia',()=>{d.espera=50;e.stride=0;}),cual('emperador')];d.espera=0;for(const [n,orden] of [['calma',['sacos','seguidoras','fuego']],['furia',['fuego','seguidoras','sacos']]]){d.orden=orden;o[n]=[['sacos',10],['sacos',60],['sacos',150],['seguidoras',10],['seguidoras',80],['fuego',10],['fuego',70],['fuego',110]].map(([m,t])=>cual('lucia',()=>{d.i=orden.indexOf(m);d.t=t;d.sacos=[];e.stride=0;})[0]);}o.sin=cual('emperador').length;return o;")
    P = [2, 3, 0, 6, 0, 4, 4, 5]
    ok(r == {"entra": [[0], [7]], "calma": P, "furia": P, "sin": 0}, "La Vieja Lucía: cielo, orden, pañuelo, cachetes y sin aire, en el orden que toque; mientras entra, él se va de espaldas", r)
    r = run(pg, CUAL + "caeLucia();return [2,8,14,22,60].map(t=>cual('lucia',()=>{route.fin.t=t;}));")
    ok(r == [[5], [5], [7], [7], [7]], "vencida, se dobla y queda de rodillas en los mismos 22 pasos", r)

    # ---------- 4 · los cierres ----------
    def cierre(v):
        pg.evaluate("async v=>{if(probe('mode')!=='off')probe('exit()');await Arena.open(GRILLA.find(x=>x.id==='lamon'),v==='alameda'?true:v)}", v)
        run(pg, "kills=48;now=512;score=18450;route.stairs=95;route.entryX=p.x;route.entryY=p.y;descend();return 0;"); pg.wait_for_timeout(300)
        return pg.evaluate("[document.getElementById('report').dataset.fondo||'',(getComputedStyle(document.getElementById('report')).backgroundImage.match(/cierre-\\w+-01/)||[''])[0],getComputedStyle(document.getElementById('report')).backgroundPosition.split(',').pop().trim(),document.getElementById('stats').textContent.includes('48 ZOMBIES')]")
    r = {v: cierre(v) for v in ("alameda", "linea2", "ramadas", "metro")}
    ok(r["alameda"][:2] == ["alameda", "cierre-alameda-01"] and r["linea2"][:2] == ["metro", "cierre-metro-01"] and r["ramadas"][:2] == ["ramadas", "cierre-ramadas-01"], "cada etapa cierra con el lugar al que se llegó", r)
    ok(all(r[v][2] == "100% 0%" and r[v][3] for v in ("alameda", "linea2", "ramadas")) and r["metro"][:2] == ["", ""], "lo dibujado va arriba a la derecha, las cuentas siguen, y cambiar de línea no es un cierre", r)
    ok({"cierre-alameda-01.webp", "cierre-metro-01.webp", "cierre-ramadas-01.webp"} <= set(pg.pedidas), "y las tres láminas existen")
    cierre("alameda"); r = pg.evaluate("probe(`(()=>{message('SIN CONEXIÓN','x','REINTENTAR');return [report.dataset.fondo||'',report.classList.contains('cierre')]})()`)"); ok(r == ["", False], "un aviso encima del cierre no se queda con su fondo", r)
    pg.evaluate("probe('exit()')"); alameda(pg); r = pg.evaluate("(()=>{dispatchEvent(new Event('blur'));const x=document.getElementById('report');return [probe('mode'),x.hidden,x.dataset.fondo||'']})()"); ok(r == ["pause", False, ""], "al volver a pelear, la pausa no trae el fondo del cierre", r)
    r = run(pg, "via=Fonda;route=Fonda.create('pedrito',false);route.final={bono:0};return [!!fondoCierre()];"); ok(r == [False], "el final no lleva fondo nuevo", r)
    ok(not pg.fallos, "sin errores de página", pg.fallos[:3])

    # ---------- 5 · la misma pelea, con y sin los dibujos ----------
    PELEA = """const S=()=>JSON.stringify([foes.map(e=>[e.x,e.y,e.hp,e.face,e.esc,e.abre,e.warn,e.dash,e.rest,e.cool,e.attack,e.wind,e.stride]),p.x,p.y,p.hp,p.inv,route.duelo&&{...route.duelo,llama:0},reserve.length,score,kills]);
      let q=1;Math.random=()=>(q=q*16807%2147483647)/2147483647;const o=[];for(let i=0;i<N;i++){if(i%47===3)press('hit');if(i%47===9)release('hit');if(i%130===60)press('kick');if(i%130===64)release('kick');if(i%90===10)press('right');if(i%90===30)release('right');p.hp=Math.max(p.hp,40);tick();if(i%7===0)draw();if(i%60===0)o.push(S());}return o;"""
    sin = nueva(sin=True); R = []
    for g in (pg, sin):
        alameda(g); a = run(g, "steps=1000;now=16;" + PACO + "nace(520,{cool:0});route.locked=true;" + PELEA.replace("N;", "1500;")); t = [g.evaluate("Jefes.tiene('paco')")]
        fonda(g); c = run(g, "steps=1000;now=16;const j=foes.find(e=>e.jefe);foes=[j];reserve=[];j.x=640;p.x=300;p.y=421;route.duelo.t=0;route.duelo.grito=0;" + PELEA.replace("N;", "1200;"))
        fonda(g, True); d = run(g, "steps=1000;now=16;p.x=300;p.y=421;route.duelo.grito=0;" + PELEA.replace("N;", "1400;")); t.append(g.evaluate("Jefes.tiene('lucia')")); R.append((a, c, d, t))
    ok(R[0][3] == [True, True] and R[1][3] == [False, False] and not sin.fallos, "sin las hojas la pelea parte igual, con el cuerpo de antes", [R[0][3], R[1][3], sin.fallos[:2]])
    ok(R[0][0] == R[1][0] and len(set(R[0][0])) > 15, "Paco: 1.500 pasos idénticos con y sin su dibujo nuevo", len(set(R[0][0])))
    ok(R[0][1] == R[1][1] and R[0][2] == R[1][2] and len(set(R[0][2])) > 15, "El Emperador y La Vieja Lucía: también idénticos", [len(set(R[0][1])), len(set(R[0][2]))])
    r = run(sin, "V=[];draw();return V.length;"); ok(r == 0, "y ahí no se dibuja ni un pedazo de las hojas nuevas", r)
    sin.close(); q2 = nueva(quieto=True); fonda(q2, True)
    r = run(q2, "const e=foes.find(o=>o.jefe),d=route.duelo;d.espera=0;d.i=0;d.t=60;d.sacos=[];const o=new Set();for(let s=0;s<8;s++){e.stride=s*.07;V=[];draw();o.add(JSON.stringify(V.map(v=>v.slice(1))));}return o.size;"); ok(r == 1, "con movimiento reducido el gesto se queda quieto", r)
    b.close()

ayuda.resumen("test-jefes")
