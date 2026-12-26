"""F03 y F04 · Quienes bajan a ayudar: el que baila (Alameda) y los chinchineros (Ramadas del parque).

Lo que se vigila:
 · cada uno en su escenario, una visita por partida, en un tramo sorteado que no cambia al recargar;
 · nunca golpean a quien juega, nunca rematan, no tocan puntaje, racha ni cuenta de zombies, ni a Paco Zombie;
 · el que baila llega por una soga, se queda entre 30 y 45 segundos, usa todos sus movimientos y se va;
 · hace mortales hacia atras, y al girar tiene las dos manos en un poste que se ve: nunca gira tomado del aire; los que lo imitan no atacan y al final se caen;
 · mientras suena el bombo los rivales retroceden y no empiezan golpes, sin salirse de la pantalla;
 · la oleada se gana igual sin ellos, y la etapa entera se completa con ellos;
 · el que baila no tiene nombre, en ningun texto ni archivo del juego.
Que se vea BIEN no lo dice esta prueba: eso se mira en una captura.
"""
import json, re
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image
import ayuda
from ayuda import ok

R = Path(ayuda.RAIZ)
INY = (R / "demo.js").read_text(encoding="utf-8").replace("  return {open,prepare", "window.probe=f=>eval(f);return {open,prepare")
BASE = """const Z=(x,y=421,o={})=>({x,y,face:-1,hp:100,cool:999,wind:0,hurt:0,stride:0,attack:0,dash:0,warn:0,rest:0,push:0,...o});
const paso=(n=1)=>{for(let i=0;i<n;i++){freeze=0;tick();}};
/* Una pelea quieta en el tramo pedido, sin oleadas de por medio: el mundo es el del juego, los rivales los pone la prueba. */
const pelea=(via2,tramo,lista,x=480)=>{cancelAnimationFrame(frame);clearInput();via=via2;route=via.create(hero.id,false,{index:tramo});route.safe.visita=tramo;reset();mode='fight';route.banner=0;route.locked=true;
  const s=via.sectors[tramo];route.cam=Math.max(0,s.gate-390);p.x=x;p.y=421;p.face=1;foes=lista;reserve=[];wave=s.waves.length;now=0;steps=500;p.inv=0;freeze=0;};
"""

# ---------- las hojas ----------
C = json.loads(re.search(r"const CUADROS=(.*);", (R / "game/cuadros.js").read_text(encoding="utf-8")).group(1))
for hoja, ver, n, tope in (("bailarin", "02", 40, 320_000), ("chinchineros", "01", 28, 320_000)):
    f = R / f"assets/{hoja}-{ver}.webp"; im = Image.open(f).convert("RGBA")
    ok(len(C[hoja]) == n and f.stat().st_size < tope and im.size[0] * im.size[1] * 4 < 7 << 20, f"{hoja}: {n} cuadros en una hoja de menos de 7 MB en memoria", (len(C[hoja]), im.size, f.stat().st_size))
    ok(all(x >= 0 and y >= 0 and x + w <= im.size[0] and y + h <= im.size[1] and im.crop((x, y, x + w, y + h)).getbbox() == (0, 0, w, h) for x, y, w, h, *_ in C[hoja].values()), hoja + ": cada recorte cae justo en su dibujo", C[hoja])
pie = lambda q: q[5] - q[3] / 2
b = C["bailarin"]; alto = max(b[f"baile{i}"][5] for i in range(8))
ok(all(-7 < pie(q) < 3 for k, q in b.items() if not k.startswith(("poste", "cuerda", "bola", "mortal"))) and all(-7 < pie(q) < 5 for q in C["chinchineros"].values()), "los pies pisan el suelo en todos los cuadros", {k: pie(q) for k, q in {**b, **C["chinchineros"]}.items()})
talla = float(re.search(r"bailarin:\{.*?talla:([\d.]+)", (R / "game/aliados.js").read_text(encoding="utf-8"))[1])
ok(163 < alto * talla < 174, "el que baila creció un poco (de 148 a 169) y sigue siendo más bajo que un luchador (177)", alto * talla)
im = Image.open(R / "assets/bailarin-02.webp").convert("RGBA"); manos = []
for i in range(8):      # el poste va en x = 0: en las ocho vistas hay una mano arriba y otra abajo sobre esa línea
    x, y, w, h, x0, y0 = b[f"poste{i}"]; a = im.crop((x, y, x + w, y + h)).getchannel("A"); toca = lambda u0, u1: any(a.getpixel((px, py)) > 200 for px in range(max(0, int((-5 - x0) * 2)), min(w, int((5 - x0) * 2))) for py in range(max(0, int((y0 - u1) * 2)), min(h, int((y0 - u0) * 2))))
    manos.append((toca(138, 162), toca(70, 96)))
ok(manos == [(True, True)] * 8, "al girar, las dos manos van puestas en el poste en toda la vuelta", manos)
x, y, w, h, x0, y0 = b["fierro"]; ok(y0 > 260 and abs((x0 * 2 + w / 2)) < 6 and y0 - h / 2 < 2, "el poste es más alto que quien gira y nace en el suelo", b["fierro"])
ok(C["chinchineros"]["hijo.toca0"][5] < .74 * C["chinchineros"]["padre.toca0"][5], "el hijo es más chico que el padre", (C["chinchineros"]["hijo.toca0"][5], C["chinchineros"]["padre.toca0"][5]))
textos = {p.name: p.read_text(encoding="utf-8") for p in [R / "inicio.html", R / "demo.js", R / "sw.js", *sorted((R / "game").glob("*.js"))]}
malos = [(n, m.group()) for n, t in textos.items() for m in [re.search(r"spider|ara[ñn]a|telara|hombre.ara|sensual", t, re.I)] if m]
ok(not malos and not [p for p in (R / "assets").iterdir() if re.search(r"spider|ara[ñn]a", p.name, re.I)], "no se lo nombra en ningún texto ni archivo del juego", malos)

with sync_playwright() as pw:
    nav = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox"])
    pg = nav.new_page(viewport={"width": 960, "height": 540}); pg.set_default_timeout(15000)
    fallos = []; pg.on("pageerror", lambda e: fallos.append(str(e)))
    pg.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript", body=INY))
    pg.goto(ayuda.servidor(abiertas=True)); pg.wait_for_timeout(300); pg.evaluate("ended||toTitle()"); pg.wait_for_selector("#title.ready")
    run = lambda js: pg.evaluate("s=>probe(s)", "(()=>{" + BASE + js + "})()")

    def abre(h, via="alameda"):
        pg.evaluate("""async a=>{if(probe('mode')!=='off')probe('exit()');Alameda.save(a[0],null);if(a[1]==='ramadas')Ramadas.save(a[0],Ramadas.create(a[0],false).safe);
          await Arena.open(GRILLA.find(x=>x.id===a[0]),a[1]==='alameda'?true:a[1]);probe('cancelAnimationFrame(frame)');}""", [h, via])
        pg.wait_for_function("Aliados.lista('%s')" % ("bailarin" if via == "alameda" else "chinchineros"))

    # ---------- el sorteo y lo que se guarda ----------
    r = pg.evaluate("""()=>{const P=[1,2,3],todos=(i)=>[...new Set([0,.2,.34,.5,.67,.9,.9999,1].map(v=>Aliados.sortea(P,i,()=>v)))].sort().join();
      return [todos(0),todos(2),todos(3),todos(4),[0,1,3,4,-1].map(n=>Aliados.valida(n,P)).join()];}""")
    ok(r == ["1,2,3", "2,3", "3", "0", "true,true,true,false,false"], "sale en cualquiera de los tramos que faltan; si ya no queda ninguno, no viene", r)
    r = pg.evaluate("[Alameda.visita.quien,Ramadas.visita.quien,Metro.visita,Fonda.visita].map(q=>q||null)")
    ok(r == ["bailarin", "chinchineros", None, None], "el que baila es de la Alameda y los chinchineros son de las Ramadas del parque", r)
    for via, llave, base in (("Alameda", "18z.run.v1.", "index:2,kills:7"), ("Ramadas", "18z.ramadas.v1.", "index:2,kills:5")):
        r = pg.evaluate("""a=>{const V=eval(a[0]),h='pedrito',f={...V.create(h,false).safe,...a[2]},o={};
          f.visita=3;V.save(h,f);o.igual=[1,2,3,4,5,6].every(()=>V.create(h,true).safe.visita===3);
          const mete=v=>{const g=JSON.parse(localStorage.getItem(a[1]+h));if(v===undefined)delete g.visita;else g.visita=v;localStorage.setItem(a[1]+h,JSON.stringify(g));try{V.save.length}catch{};return V.create(h,true).safe;};
          o.raro=[9,-1,'2',null,1.5,undefined].map(v=>{V.save(h,f);const s=mete(v);return [2,3].includes(s.visita)&&s.kills===f.kills;});
          V.save(h,null);o.varia=new Set(Array.from({length:60},()=>V.create(h,false).safe.visita)).size;return o;}""", [via, llave, {"index": 2, "kills": 7 if via == "Alameda" else 5}])
        ok(r["igual"], via + ": recargar no cambia el lugar", r)
        ok(r["varia"] == 3, via + ": cambia de una partida a otra", r)
        if via == "Ramadas": ok(all(r["raro"]), via + ": un guardado viejo o raro sortea de nuevo sin perder la partida", r)

    # ---------- el que baila ----------
    abre("elboris")
    for tramo in (1, 2, 3):
        r = run("""pelea(Alameda,%d,[Z(250),Z(640,440),Z(760,400)],120);p.inv=1e9;const o={fases:[],baila:0,ataca:0,min:999,suelo:0,cae:0,fin:0,antes:null},k0=kills,s0=score,b0=p.best||0,h0=p.hp;let ult='';
          for(let i=0;i<3400;i++){if(!route.aliado&&!route.visitado&&i===60)o.antes=route.aliado||null;paso();const a=route.aliado;if(a&&a.fase!==ult){o.fases.push(ult=a.fase);}if(a&&!o.llega)o.llega=i;
            for(const e of foes){o.min=Math.min(o.min,e.hp);if(e.baila>0){o.baila++;if(e.wind||e.attack||e.dash)o.ataca++;}if(e.botado>steps)o.suelo++;if(e.x<30||e.x>930)o.sale=1;}
            if(route.visitado&&!a){o.fin=i;break;}}
          o.igual=[kills===k0,score===s0,(p.best||0)===b0,p.hp===h0,foes.length];o.dano=300-foes.reduce((s,e)=>s+e.hp,0);return o""" % tramo)
        ok(r["llega"] == 69 and r["fases"][:3] == ["soga", "cae", "baila"] and r["fases"][-2:] == ["pose", "sube"], f"tramo {tramo}: baja por la soga, y al final posa y vuelve a subir", r)
        ok({"cadera", "invita", "poste", "salto", "mortal"} <= set(r["fases"]) and r["fases"].count("mortal") >= 4 and r["fases"].count("poste") >= 2, f"tramo {tramo}: usa sus cinco movimientos, y los mortales y el poste más de una vez", r["fases"])
        ok(2700 <= r["fin"] - r["llega"] < 3100, f"tramo {tramo}: con rivales en pie se queda cuarenta y cinco segundos", (r["llega"], r["fin"]))
        ok(r["igual"] == [True, True, True, True, 3] and 100 < r["dano"] <= 288 and r["min"] >= 4 and not r.get("sale"), f"tramo {tramo}: ayuda sin tocar a quien juega, ni puntaje, ni racha, ni cuenta de zombies", r)
        ok(r["baila"] > 80 and r["ataca"] == 0 and r["suelo"] > 100, f"tramo {tramo}: quienes lo imitan bailan sin atacar, y se caen", r)
    r = run("""pelea(Alameda,2,[Z(300,421,{hp:36}),Z(420,440,{hp:5}),Z(620,400,{hp:32,runner:true})],120);p.inv=1e9;let m=99;for(let i=0;i<3100;i++){paso();for(const e of foes)m=Math.min(m,e.hp);}return [m,foes.length,Aliados.MINIMO]""")
    ok(r == [4, 3, 4], "nunca remata: el último golpe es de quien juega", r)
    r = run("""pelea(Alameda,2,[Z(500,421,{paco:1,blindado:true,golpes:0,ultimo:-999,saluda:0,abre:0,cool:0})],120);p.inv=1e9;const hp=foes[0].hp;let toco=0,f=new Set();for(let i=0;i<3100;i++){paso();const e=foes[0];if(e.hp!==hp||e.baila||e.botado)toco++;if(route.aliado)f.add(route.aliado.fase);}return [toco,[...f].sort().join()]""")
    ok(r[0] == 0 and "cadera" not in r[1] and "mortal" in r[1], "a Paco Zombie no lo toca: baila sin pegarle", r)
    r = run("""pelea(Alameda,2,[Z(300),Z(640,440)],120);p.inv=1e9;const o={n:0,mal:0,alto:0,cuadros:new Set(),pega:0,sin:0,vueltas:0,caen:0};let u='',a0=null;
      for(let i=0;i<3100;i++){const hp=foes.reduce((s,e)=>s+e.hp,0);paso();const a=route.aliado;if(!a)continue;
        if(a.fase==='mortal'){if(u!=='mortal'){o.n++;if(Math.abs(a.x1-a.x0)>4&&Math.sign(a.x1-a.x0)!==-a.face)o.mal++;}o.alto=Math.max(o.alto,a.alt);o.cuadros.add(Aliados.cuadroDe(a,false));}
        if(a.fase==='poste'){if(u!=='poste')o.vueltas++;const c=Aliados.cuerpos(a).find(q=>q.poste);if(!a.eje||a.eje.k<Aliados.REGLA.bailarin.poste.cae||Math.abs(a.x-a.eje.x)>.01||!c||c.poste!==a.eje)o.sin++;}
        if(u==='mortal'&&a.fase==='cae'&&foes.reduce((s,e)=>s+e.hp,0)<hp)o.pega++;u=a.fase;}
      o.cuadros=[...o.cuadros].sort().join();return o""")
    ok(r["n"] >= 5 and r["mal"] == 0 and r["alto"] > 85 and r["cuadros"] == ",".join(f"mortal{i}" for i in range(8)), "los mortales van siempre hacia atrás, altos y con la vuelta completa", r)
    # B137: en la esquina de Lastarria giraba tomado del poste del fondo, delgado y oscuro: parecía que giraba en el aire. Ahora el suyo se ve SIEMPRE, y detrás de sus manos.
    r2 = run("""pelea(Alameda,2,[Z(560),Z(520,440),Z(620,400)],760);p.inv=1e9;const F=Aliados.dibuja;let gira=0,sin=0,lejos=0;const o=[];Aliados.dibuja=(g,c,...k)=>{o.push(!!c.poste);return F(g,c,...k);};
      try{for(let i=0;i<2600;i++){paso();const a=route.aliado;if(!a||a.fase!=='poste'||a.k%9)continue;gira++;o.length=0;const n=next;next=0;draw();next=n;if(!o.includes(true))sin++;if(Math.abs(a.eje.x-a.x)>.01)lejos++;}}finally{Aliados.dibuja=F;}return [gira>12,sin,lejos]""")
    ok(r2 == [True, 0, 0], "cada vez que gira hay un poste con su disco PARE dibujado, y él está tomado de ese", r2)
    ok(r["pega"] >= 1, "y con el mortal también les pega a los que tiene detrás", r)
    ok(r["vueltas"] >= 2 and r["sin"] == 0, "cada vez que gira hay un poste ya clavado, a la vista, y él está en ese poste", r)
    r = run("""pelea(Alameda,2,[Z(620)],480);p.inv=1e9;paso(120);foes=[];reserve=[];const o={},f=new Set();let t=0;for(let i=0;i<3200;i++){paso();const a=route.aliado;if(!a)break;t=a.t;f.add(a.fase);if(a.fase==='pose'&&!o.pose)o.pose=a.t;}o.t=t;o.f=[...f].sort().join();return o""")
    ok(1800 <= r["pose"] < 2000 and "mortal" in r["f"] and "poste" in r["f"] and "cadera" not in r["f"], "si la pelea termina antes, igual baila treinta segundos, con mortales y poste", r)
    r = run("""const o=[];for(const x of [200,760]){pelea(Alameda,2,[Z(480)],120);route.aliado=Aliados.nuevo('bailarin',mundoAliado);route.visitado=true;const a=route.aliado,M={...mundoAliado,foes,p,steps:0,quedan:true,golpea(){},fx(){}};Object.assign(a,{fase:'baila',k:99,t:200,n:3,x:x,eje:{x:x<480?780:180,y:421,k:99}});M.foes=[Z(x+60)];const viejo=a.eje.x;Aliados.paso(a,M);o.push([a.luego,!!a.ido&&a.ido.x===viejo,Math.abs(a.eje.x-x)<200,a.eje.k<3]);for(let i=0;i<45;i++)Aliados.paso(a,M);o.push(a.ido);}return o""")
    ok(r == [["poste", True, True, True], None] * 2, "si la pelea se movió, el poste viejo se cae y le llega otro donde hace falta", r)
    r = run("""pelea(Alameda,2,[Z(520)],120);p.inv=1e9;let n=0;while(n++<900&&route.aliado?.fase!=='invita')paso();paso(20);const e=foes[0],b=e.baila;p.x=e.x-60;p.y=e.y;p.face=1;p.cool=0;const k=kills;e.hp=10;press('hit');release('hit');paso(12);return [b>0,e.hp<=0,kills-k,route.aliado?.quien]""")
    ok(r == [True, True, 1, "bailarin"], "a quien baila se le puede pegar, y esa baja cuenta para quien juega", r)
    r = run("""const o=[];pelea(Alameda,2,[Z(520)],120);wave=1;for(let i=0;i<300;i++){next=1e9;paso();}o.push(!!route.visitado);
      pelea(Alameda,2,[Z(520)],120);route.safe.visita=3;paso(300);o.push(!!route.visitado);
      pelea(Alameda,2,[Z(520)],120);const h=Aliados.hojas.bailarin;Aliados.hojas.bailarin=null;paso(300);o.push(!!route.visitado);Aliados.hojas.bailarin=h;
      pelea(Alameda,2,[Z(520)],120);paso(200);o.push(!!route.visitado);route.aliado=null;paso(300);o.push(!!route.aliado);return o""")
    ok(r == [False, False, False, True, False], "solo en su tramo y en la última oleada, solo si llegó su dibujo, y una sola vez", r)
    r = run("""pelea(Alameda,2,[Z(520)],120);paso(200);route.safe.lives=3;const v=route.safe.visita;p.hp=0;p.inv=0;paso(1);const s=route.safe.lives;route=via.create(hero.id,true);return [v,s,route.safe.visita,!!route.visitado,!!route.aliado]""")
    ok(r[0] == 2 and r[2] in (1, 2, 3) and r[3:] == [False, False], "al perder una vida el tramo empieza de nuevo, con su visita por delante", r)
    r = run("""pelea(Alameda,2,[Z(520)],120);p.inv=1e9;paso(200);foes=[];reserve=[];const a=route.aliado;let salto=0;press('right');let m=route.cam+a.x,f=a.fase;for(let i=0;i<260&&route.aliado;i++){const q=route.cam+a.x,t=a.fase;paso();if(route.aliado&&t===a.fase&&['baila','pose','sube','cae'].includes(t))salto=Math.max(salto,Math.abs(route.cam+a.x-q));}release('right');return [salto,route.locked,route.cam>3410]""")
    ok(r[0] < .01 and r[1] is False and r[2], "no abre ni cierra la puerta, y es de la calle: al avanzar se queda donde estaba", r)
    r = run("""const o=[];for(const [i,v,ya] of [[3,1,0],[3,3,0],[3,3,1],[4,2,0],[3,0,0]]){pelea(Alameda,3,[],480);route.safe.index=i;route.safe.visita=v;route.visitado=!!ya;route.cam=5600;const M=Aliados.monumento;let n=0;Aliados.monumento=(...k)=>{n++;return M(...k);};const nx=next;next=0;draw();next=nx;Aliados.monumento=M;o.push(n);}return o""")
    ok(r == [1, 0, 1, 1, 0], "después de ayudar queda arriba del monumento de la plaza", r)
    # ---------- el dibujo ----------
    r = run("""const o={};pelea(Alameda,2,[Z(300),Z(640,440)],120);p.inv=1e9;const foto=()=>{const n=next;next=0;draw();next=n;return ctx.getImageData(0,0,ctx.canvas.width,490*scale).data;};
      for(let i=0;i<3100;i++){paso();const a=route.aliado;if(a&&!o[a.fase]&&a.k>=(a.fase==='soga'?60:8)){const f=foto(),D=Aliados.dibuja;Aliados.dibuja=()=>{};const g=foto();Aliados.dibuja=D;let n=0;for(let j=0;j<f.length;j+=4)if(Math.abs(f[j]-g[j])+Math.abs(f[j+1]-g[j+1])+Math.abs(f[j+2]-g[j+2])>40)n++;o[a.fase]=Math.round(n/scale/scale);}}return o""")
    ok(set(r) >= {"soga", "cae", "baila", "va", "cadera", "invita", "poste", "salto", "mortal", "pose", "sube"} and all(v > 1500 for v in r.values()), "se ve en todo lo que hace", r)
    r = run("""const o=[];for(const f of ['soga','baila','invita','poste','salto','va','mortal'])for(const t of [1,2]){const g=document.createElement('canvas').getContext('2d');g.canvas.width=400;g.canvas.height=400;const a={quien:'bailarin',fase:f,k:40,t:40+t*7,n:0,x:200,y:380,face:1,alt:0,eje:{x:200,y:380,k:99,propio:true}};if(f!=='va'&&f!=='baila')a.t=40;for(const c of Aliados.cuerpos(a))Aliados.dibuja(g,c,1,t,true);o.push(g.canvas.toDataURL());}
      return [0,2,4,6,8,10,12].map(i=>o[i]===o[i+1])""")
    ok(all(r), "con movimiento reducido se queda en una pose por movimiento", r)

    # ---------- los chinchineros ----------
    abre("pedrito", "ramadas")
    for tramo in (1, 2, 3):
        r = run("""pelea(Ramadas,%d,[Z(200,421,{cool:0}),Z(700,440,{cool:0}),Z(820,400,{cool:0,runner:true})],480);const o={fases:[],min:999,lejos:0,sale:0,huye:0,golpes:0},k0=kills,s0=score;let u='',h=p.hp;
          for(let i=0;i<1700;i++){p.hp=100;p.hurt=0;paso();const a=route.aliado;if(a){if(!o.llega)o.llega=i;if(a.fase!==u)o.fases.push(u=a.fase);
              if(a.fase==='toca'||a.fase==='gira'){p.x=a.x+30;for(const e of foes){if(Math.abs(e.x-a.x)<200&&!e.hurt){if(e.wind||e.attack||e.warn||e.dash)o.golpes++;}if(p.hp<100)o.lejos++;}}}
            for(const e of foes){o.min=Math.min(o.min,e.hp);if(e.huye)o.huye++;if(e.x<30||e.x>930)o.sale++;}if(route.visitado&&!a){o.fin=i;break;}}
          o.igual=[kills===k0,score===s0,foes.length];return o""" % tramo)
        ok(r["llega"] == 79 and r["fases"][:3] == ["llega", "toca", "gira"] and r["fases"][-1] == "seva", f"tramo {tramo}: entran tocando, dan sus vueltas y se van", r)
        ok(r["golpes"] == 0 and r["lejos"] == 0 and r["huye"] > 200, f"tramo {tramo}: mientras tocan, los de cerca retroceden y nadie golpea dentro de la ronda", r)
        ok(r["sale"] == 0 and 60 <= r["min"] <= 92 and r["igual"] == [True, True, 3], f"tramo {tramo}: nadie sale de la pantalla, y no suman puntaje ni bajas", r)
        ok(650 < r["fin"] - r["llega"] < 1250, f"tramo {tramo}: la visita dura entre once y veinte segundos", (r["llega"], r.get("fin")))
    r = run("""pelea(Ramadas,1,[Z(300)],480);paso(420);const a=route.aliado,e=foes[0];a.fase='toca';a.k=0;e.x=a.x+60;e.y=a.y;e.hurt=0;const x=e.x;paso(60);const l=e.x-x;return [a.fase,Math.round(l)]""")
    ok(55 <= r[1] <= 70, "retroceden caminando, no de un salto", r)
    r = run("""const o=[];for(const q of ['baila','huye']){pelea(Ramadas,1,[Z(540,421,{wind:.2}),Z(420,421,{warn:20,runner:true})],480);route.visitado=true;p.hp=100;for(let i=0;i<50;i++){for(const e of foes){e[q]=2;e.deQuien=480;}paso();}o.push([p.hp,foes.some(e=>e.wind||e.attack||e.warn||e.dash)]);}
      pelea(Ramadas,1,[Z(880),Z(80)],480);route.visitado=true;for(let i=0;i<90;i++){for(const e of foes){e.huye=2;e.deQuien=480;}paso();}o.push(foes.map(e=>Math.round(e.x)));return o""")
    ok(r[:2] == [[100, False], [100, False]], "bailar o retroceder corta el golpe o la carga que ya venía", r)
    ok(r[2] == [900, 60], "y al retroceder se quedan en el borde, dentro de la pantalla", r)
    r = run("""const o={};pelea(Ramadas,1,[Z(700)],480);const foto=()=>{const n=next;next=0;draw();next=n;return ctx.getImageData(0,0,ctx.canvas.width,500*scale).data;};
      for(let i=0;i<1500;i++){paso();const a=route.aliado;if(a&&!o[a.fase]&&a.k>=(a.fase==='llega'?90:12)){const f=foto(),D=Aliados.dibuja,P=Aliados.piso;Aliados.dibuja=()=>{};const g=foto();Aliados.piso=()=>{};const q=foto();Aliados.dibuja=D;Aliados.piso=P;const dif=(u,v)=>{let n=0;for(let j=0;j<u.length;j+=4)if(Math.abs(u[j]-v[j])+Math.abs(u[j+1]-v[j+1])+Math.abs(u[j+2]-v[j+2])>30)n++;return Math.round(n/scale/scale);};o[a.fase]=[dif(f,g),dif(g,q)];}}return o""")
    ok(set(r) == {"llega", "toca", "gira", "seva"} and all(v[0] > 3500 for v in r.values()) and r["toca"][1] > 700 and r["seva"][1] == 0, "se ven los dos, y en el suelo se ve hasta dónde llega la música", r)

    # ---------- las etapas enteras, con visita en cada tramo ----------
    BOT = """const log=[];let vino=0;route.safe.visita=%d;
      for(let t=0;t<20000&&active();t++){const atras=via===Alameda&&route.safe.index===5&&!route.safe.papel&&route.cam+p.x>papelX()+20;
        if(route.locked){release('right');release('left');}else if(atras){release('right');press('left');}else{release('left');press('right');}
        if(route.locked&&t%%18===0){const k=t%%54===0?'kick':'hit';press(k);release(k);}
        const old=route.safe.index;""" + ayuda.TOMA + """tick();if(route.aliado)vino++;
        if(mode==='lectura'){release('right');release('left');LEE;press('right');}
        if(old!==route.safe.index){if(foes.length||reserve.length)throw Error('puerta prematura');log.push(kills);}}
      draw();return [mode,p.hp>0,log,vino>200]""".replace("LEE", ayuda.LEE.replace("%", "%%"))
    for n in (1, 2, 3):
        abre("tiaevelyn"); r = run("via=Alameda;p.hp=100;" + BOT % n)
        ok(r == ["result", True, [3, 7, 13, 20, 24], True], f"la Alameda entera con visita en el tramo {n}: mismos rivales, misma salida", r)
        abre("lamon", "ramadas"); r = run(BOT % n)
        ok(r[0] == "result" and r[1] and r[2] == [2, 5, 8, 11] and r[3], f"las Ramadas enteras con visita en el tramo {n}", r)

    # ---------- PRUEBAS ----------
    ctx = nav.new_context(viewport={"width": 640, "height": 360}, is_mobile=True, has_touch=True)
    for nivel, quien, via in (("baile", "bailarin", "alameda"), ("chinchin", "chinchineros", "ramadas")):
        m = ctx.new_page(); m.set_default_timeout(15000); m.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript", body=INY))
        m.goto(ayuda.servidor(abiertas=True) + "?niveles=1#elegir"); m.evaluate("ended||toTitle()"); m.wait_for_selector("#title.ready")
        m.evaluate("n=>{const d=document.getElementById('niveles');if(!d.open)d.showModal();document.querySelector('[data-nivel='+n+']').click();}", nivel); m.evaluate("document.getElementById('goBtn').click()")
        m.wait_for_function("Arena.state.mode==='fight'"); m.wait_for_function("q=>Aliados.lista(q)", arg=quien)
        r = m.evaluate("s=>probe(s)", "(()=>{cancelAnimationFrame(frame);press('right');let i=0;for(;i<900&&!route.locked;i++)tick();release('right');p.inv=1e9;for(;i<1600&&!route.aliado;i++)tick();return [route.via,route.aliado&&route.aliado.quien,i<900]})()")
        ok(r == [via, quien, True], f"«{nivel}» en PRUEBAS lo trae en la primera pelea", r); m.close()
    ctx.close()
    ok(not fallos, "sin errores de JavaScript", fallos[:3])
    nav.close()
ayuda.resumen("test-aliados")
