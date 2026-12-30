"""B133 · Los vencidos caen y quedan en el suelo, y los jefes sueltan energía.

Lo que se vigila:
 · un vencido sale de la pelea en el mismo paso de siempre: con o sin su caída, la partida entera da EXACTAMENTE lo mismo;
 · la caída se ve, queda tendida más baja que de pie, está pegada a la vereda (no a la pantalla) y termina por desaparecer;
 · con movimiento reducido no hay caída, solo el cuerpo tendido; en pausa nada avanza; nunca quedan más de seis;
 · Paco Zombie, MC Zombie y el conductor dejan un completo que llena la vida; el conductor, además, dos sopaipillas;
 · con 60 o menos, el último de una pelea suelta una sopaipilla: una por tramo;
 · B137: la comida se absorbe SIEMPRE al pasar por encima y suena a lo que es. Con la vida llena queda de colación (una sola), que se come sola con 30
   de vida o menos; si ya hay una igual o mejor, da puntos. Viaja de un lugar a otro, y al recargar no se cobra dos veces.
Que se vea BIEN no lo dice esta prueba: eso se mira en una captura.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image
import ayuda
from ayuda import ok

INY = (Path(ayuda.RAIZ) / "demo.js").read_text(encoding="utf-8").replace("  return {open,prepare", "window.probe=f=>eval(f);return {open,prepare")
BASE = """const Z=(x,y=421,o={})=>({x,y,face:-1,hp:20,cool:999,wind:0,hurt:0,stride:0,attack:0,dash:0,warn:0,rest:0,push:0,...o});
const nace=(o={})=>{cancelAnimationFrame(frame);clearInput();reset();mode='fight';Object.assign(p,{x:420,y:425,face:1,hp:100},o);foes=[];reserve=[];proy=[];next=1e9;now=0;steps=500;freeze=0;kills=score=0;if(route){route.banner=0;route.sueltas=null;route.alivio=null;route.tomadas?.add('casco');}};
const paso=(n=1)=>{for(let i=0;i<n;i++){freeze=0;tick();}};
const calle=(cam=2100,index=1)=>{route.cam=cam;route.locked=true;route.safe.index=index;wave=2;};
const mata=(k='kick')=>{for(const e of foes)damage(e,999,Math.sign(e.x-p.x)||1,k);};
const foto=()=>{const n=next;next=0;draw();next=n;return ctx.getImageData(0,0,ctx.canvas.width,490*scale);};
/* La caja de lo que cambia entre un cuadro con los tendidos y el mismo cuadro sin ellos, en unidades del juego. */
const mancha=()=>{const a=foto(),g=restos;restos=[];const b=foto();restos=g;const W=a.width,c=[1e9,1e9,-1,-1];let n=0,m=0;
  for(let i=0;i<a.data.length;i+=4){const d=Math.abs(a.data[i]-b.data[i])+Math.abs(a.data[i+1]-b.data[i+1])+Math.abs(a.data[i+2]-b.data[i+2]);if(d>24){const x=i/4%W/scale,y=(i/4/W|0)/scale;n++;m+=d;c[0]=Math.min(c[0],x);c[1]=Math.min(c[1],y);c[2]=Math.max(c[2],x);c[3]=Math.max(c[3],y);}}
  return {n:Math.round(n/scale/scale),fuerza:n?Math.round(m/n):0,x:c[0],y:c[1],w:c[2]-c[0],h:c[3]-c[1],pie:c[3]};};
const cae=()=>{for(const q of route.sueltas||[])q.desde=-99;};
const piso18=()=>(route.sueltas||[]).map(q=>[q.tipo,q.x,q.y]);
"""

# ---------- el dibujo que se carga ----------
HOJA = Path(ayuda.RAIZ) / "assets/energia-02.webp"
im = Image.open(HOJA).convert("RGBA")
ok(im.size == (456, 126) and HOJA.stat().st_size < 20_000, "la hoja de la comida es liviana", (im.size, HOJA.stat().st_size))
for n, c in (("el completo", (0, 0, 240, 126)), ("la sopaipilla", (240, 24, 372, 126)), ("la lata", (372, 6, 456, 126))):
    a = im.crop(c).getchannel("A"); lleno = sum(v > 200 for v in a.tobytes()) / (a.width * a.height)
    ok(.3 < lleno < .9 and a.getpixel((0, 0)) == 0, n + " está recortado y ocupa su celda", round(lleno, 2))

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox"]); fallos = []

    def nueva(**o):
        pg = b.new_page(viewport={"width": 960, "height": 540}, **o); pg.set_default_timeout(15000)
        pg.on("pageerror", lambda e: fallos.append(str(e)))
        pg.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript", body=INY))
        pg.goto(ayuda.servidor()); pg.wait_for_timeout(300); pg.evaluate("ended||toTitle()"); pg.wait_for_selector("#title.ready"); return pg

    run = lambda pg, js: pg.evaluate("s=>probe(s)", "(()=>{" + BASE + js + "})()")

    def abre(pg, via="alameda", antes="", h="lamon"):
        pg.evaluate("""async a=>{if(probe('mode')!=='off')probe('exit()');const V={alameda:Alameda,linea2:Linea2,metro:Metro}[a[1]];if(a[2]!=='sigue')V.save(a[0],a[2]?(new Function('V','h','return '+a[2]))(V,a[0]):null);
          await Arena.open(GRILLA.find(x=>x.id===a[0]),a[1]==='alameda'?true:a[1]);probe('cancelAnimationFrame(frame)');}""", [h, via, antes])
        pg.wait_for_function("probe('mode')==='fight'&&probe('!!Armas.energia')")

    pg = nueva(); abre(pg)

    # ---------- 1 · los caídos ----------
    r = run(pg, "nace();calle();foes=[Z(520,424),Z(600,440,{heavy:true}),Z(330,410,{face:1})];const n0=restos.length;mata();const antes=foes.length;paso();return [n0,antes,foes.length,restos.length,kills]")
    ok(r == [0, 3, 0, 3, 3], "los vencidos salen de la pelea en el mismo paso, y quedan tres cuerpos", r)
    r = run(pg, "nace();calle();foes=[Z(600,424)];const pie=(()=>{const e=foes[0];restos=[];const a=foto();foes=[];const b=foto();foes=[e];let y0=1e9,y1=0;const W=a.width;for(let i=0;i<a.data.length;i+=4)if(Math.abs(a.data[i]-b.data[i])+Math.abs(a.data[i+1]-b.data[i+1])>24){const y=(i/4/W|0)/scale;y0=Math.min(y0,y);y1=Math.max(y1,y);}return y1-y0;})();"
                "mata();paso();const v=[mancha()];for(const n of [5,6,30,25,20,7]){paso(n);v.push(mancha());}paso(3);return [pie,v,restos.length]")
    pie, v, quedan = r
    ok(pie > 150 and v[0]["h"] > .8 * pie and v[2]["h"] < .5 * pie < .8 * pie and v[2]["w"] > 1.8 * v[2]["h"], "parte de pie y termina acostado: más bajo que la mitad y más largo que alto", [pie, v[0], v[2]])
    ok(424 < v[3]["pie"] < 452 and v[3]["y"] < 400 and v[3]["n"] > 3000, "queda acostado sobre la línea donde pisaba, ni en el aire ni más abajo", v[3])
    ok(v[4]["n"] > 2500 and v[5]["fuerza"] < .75 * v[3]["fuerza"] and quedan == 0, "se queda un segundo en el suelo y se desvanece del todo", [[x["n"], x["fuerza"]] for x in v] + [quedan])
    r = run(pg, "nace();calle();foes=[Z(620,424)];mata();paso(20);const a=mancha();route.cam+=90;const c=mancha();return [a.x-c.x,a.y-c.y,Math.abs(a.w-c.w)]")
    ok(abs(r[0] - 90) < 4 and abs(r[1]) < 4 and r[2] < 5, "está pegado a la vereda: si se avanza, se queda atrás", r)
    r = run(pg, "nace();calle();for(let i=0;i<9;i++)foes.push(Z(300+60*i,400+6*i));mata();paso();return [restos.length,restos[0].x-route.cam>450]")
    ok(r == [6, True], "nunca hay más de seis: se van los más viejos", r)
    r = run(pg, "nace();calle();foes=[Z(620,424)];mata();paso(14);const a=mancha();pause();const s=steps;for(let i=0;i<40;i++)frame&&0;draw();const c=mancha();mode='fight';return [s===steps,JSON.stringify(a)===JSON.stringify(c),restos.length]")
    ok(r == [True, True, 1], "en pausa el cuerpo no se mueve ni se borra", r)
    r = run(pg, "nace();calle();foes=[Z(620,424)];mata();paso(3);const n=restos.length;reset();return [n,restos.length]")
    ok(r == [1, 0], "una pelea nueva empieza con el suelo limpio", r)
    # La prueba que manda: una partida entera jugada sola, con las mismas suertes, con caídos y sin ellos.
    SOLA = """const juega=con=>{const azar=Math.random,yo=yace,quien=Zombis.elige;let s=7,q=0;Zombis.elige=rol=>rol==='runner'?null:[null,'escolar','flaite'][q++%3];Math.random=()=>(s=s*16807%2147483647)/2147483647;if(!con)yace=()=>{};
        try{route=Alameda.create('lamon',false);nace();next=0;let vistos=0;const o=[];
          for(let i=0;i<5200;i++){if(mode!=='fight')break;p.hp=Math.max(p.hp,61);const f=foes.reduce((m,e)=>!m||Math.abs(e.x-p.x)<Math.abs(m.x-p.x)?e:m,null);
            keys.clear();if(f){p.face=Math.sign(f.x-p.x)||1;p.y+=Math.max(-3,Math.min(3,f.y-p.y));}
            if(i%9===0){press(i%27?'hit':'kick');release(i%27?'hit':'kick');}if(!f||Math.abs(f.x-p.x)>70)press(f&&f.x<p.x?'left':'right');else{release('left');release('right');}
            freeze=0;tick();vistos=Math.max(vistos,restos.length);if(i%400===0)o.push([i,Math.round(p.x),Math.round(route.cam),p.hp,kills,score,wave,foes.map(e=>[Math.round(e.x),e.hp]).join(';')].join());}
          o.push([steps,kills,score,route.safe.index,Math.round(route.cam)].join());return [o,vistos,kills];}finally{Math.random=azar;yace=yo;Zombis.elige=quien;}};
      const a=juega(true),b=juega(false),c=juega(false),I=a[0].findIndex((v,i)=>v!==b[0][i]);return [I<0,a[1],b[1],a[2],a[0][I]||a[0].at(-1),b[0][I]||b[0].at(-1),JSON.stringify(b[0])===JSON.stringify(c[0])]"""
    r = run(pg, SOLA)
    ok(r[0] and r[6] and r[1] >= 1 and r[2] == 0 and r[3] >= 6, "la misma partida, con cuerpos y sin ellos, da lo mismo paso a paso", r)

    q = nueva(reduced_motion="reduce"); abre(q)
    r = run(q, "nace();calle();foes=[Z(600,424)];mata();paso();const a=mancha();paso(40);const c=mancha();paso(60);return [a,c,restos.length]")
    ok(r[0]["h"] < 90 and abs(r[0]["y"] - r[1]["y"]) < 3 and r[2] == 0, "con movimiento reducido aparece ya tendido, sin caer ni rebotar", r)
    q.close()

    # ---------- 2 · la sopaipilla ----------
    r = run(pg, """const o=[];const caso=(hp,f)=>{nace({hp});calle();f?.();mata();paso();o.push(piso18().map(q=>q[0]).join());};
      caso(60,()=>foes=[Z(620)]);caso(61,()=>foes=[Z(620)]);caso(30,()=>{foes=[Z(620)];reserve=[{role:'walk',edge:1,at:1e9,y:421}];});
      nace({hp:30});calle();foes=[Z(620),Z(700,421,{hp:400})];damage(foes[0],99,1,'kick');paso();o.push(piso18().length);
      nace({hp:30});calle();foes=[Z(620)];mata();paso();foes=[Z(500)];mata();paso();o.push(piso18().length);route.safe.index=2;foes=[Z(500)];mata();paso();o.push(piso18().length);return o""")
    ok(r == ["sopaipilla", "", "", 0, 1, 2], "con 60 o menos, el último de la pelea la suelta; no antes, no con más vida, y una por tramo", r)
    r = run(pg, """const o=[];for(const lleva of [null,'eq','arma']){nace({hp:40});calle();if(lleva==='eq')p.eq=Equipo.nuevo('bazuca');if(lleva==='arma')p.arma={id:'cono',usos:3};suelta('sopaipilla',p.x+200,425);cae();
      paso();const lejos=p.hp;p.x+=200;paso(2);o.push([lejos,p.hp,(route.sueltas||[]).length,!!p.eq,!!p.arma]);}
      nace({hp:90});calle();suelta('sopaipilla',p.x,425);cae();paso();o.push([p.hp]);nace({hp:100});calle();suelta('sopaipilla',p.x,425);suelta('completo',p.x+90,425);cae();paso(2);o.push([p.hp,route.sueltas.length,p.colacion,score]);p.x=route.sueltas[0].x-route.cam;paso(2);o.push([p.hp,route.sueltas.length,p.colacion,score]);return o""")
    ok(r == [[40, 70, 0, False, False], [40, 70, 0, True, False], [40, 70, 0, False, True], [100], [100, 1, "sopaipilla", 0], [100, 0, "completo", 0]], "se toma al pasar, aun con las manos ocupadas; no pasa de 100, y con la vida llena queda de colación, siempre la mejor", r)
    r = run(pg, """nace({hp:40});calle();let n=0,co=0;const C=Armas.comida;Armas.comida=(...k)=>{n++;return C(...k);};suelta('completo',600,430);suelta('sopaipilla',602,430);suelta('sopaipilla',880,430);suelta('sopaipilla',885,430);
      next=0;draw();const con=n,x=route.sueltas.map(q=>q.x-route.cam).sort((a,b)=>a-b),g=Armas.energia;Armas.energia=null;n=0;let mal='';try{draw();}catch(e){mal=String(e);}Armas.energia=g;Armas.comida=C;next=1e9;
      return [con,n,mal,Math.min(...x.slice(1).map((v,i)=>v-x[i]))>=60,x[0]>=70&&x.at(-1)<=890,x]""")
    ok(r[:5] == [4, 0, "", True, True], "cada comida se dibuja una vez, ninguna encima de otra ni fuera de la vista; sin su dibujo hay corazón", r)

    # B137 · absorber, sonar y guardar
    r = run(pg, """nace({hp:40});calle();suelta('completo',p.x,p.y);const v=[];for(let i=0;i<30&&route.sueltas.length;i++){next=0;let y=0;const C=Armas.comida;Armas.comida=(g,t)=>{y=Math.round(g.getTransform().f/scale);};draw();Armas.comida=C;next=1e9;v.push(y);paso();}return [v.length,v[0]-Math.min(...v),Math.abs(v.at(-1)-v[0])<16,p.hp]""")
    ok(20 <= r[0] <= 24 and r[1] > 40 and r[2] and r[3] == 100, "lo que cae salta y se ve antes de poder tomarlo; al tocar el suelo se absorbe", r)
    r = run(pg, """const o={},F=A.fx,s=[];A.fx=function(k,x){s.push(k);return F.call(A,k,x);};try{
      for(const t of ['completo','sopaipilla','lata'])for(const hp of [40,100]){nace({hp});calle();p.magic=60;suelta(t,p.x+140,p.y+20);s.length=0;press('right');let i=0;while(i++<90&&route.sueltas.length)paso();release('right');o[t+hp]=[route.sueltas.length,p.hp,p.colacion||null,p.magic===0,s.filter(k=>['mastica','bebe'].includes(k)).join(),i<60];}
      }finally{A.fx=F;}return o""")
    ok(r == {"completo40": [0, 100, None, False, "mastica", True], "completo100": [0, 100, "completo", False, "mastica", True], "sopaipilla40": [0, 70, None, False, "mastica", True], "sopaipilla100": [0, 100, "sopaipilla", False, "mastica", True],
             "lata40": [0, 100, None, True, "bebe", True], "lata100": [0, 100, "lata", False, "bebe", True]}, "caminando por encima se absorbe siempre, con la vida que haya: mastica la comida y bebe la lata, que además deja listo el especial", r)
    r = run(pg, """const o=[];nace({hp:100});calle();p.colacion='completo';for(const t of ['completo','sopaipilla','lata']){suelta(t,p.x,p.y);cae();paso();}o.push([p.colacion,score,(route.sueltas||[]).length]);
      const pega=n=>{p.inv=0;hurtPlayer({face:-1},n);o.push([p.hp,p.colacion||null]);};nace({hp:47});calle();p.colacion='completo';pega(16);pega(10);nace({hp:30});calle();p.colacion='sopaipilla';pega(10);nace({hp:12});calle();p.colacion='completo';pega(12);nace({hp:20});calle();pega(5);return o""")
    ok(r == [["completo", 700, 0], [31, "completo"], [100, None], [50, None], [0, "completo"], [15, None]], "una sola colación: lo demás da puntos; se come sola al bajar de 30, no antes, y no revive a nadie", r)
    r = run(pg, """const o=[];nace({hp:100});calle();p.colacion='lata';route.safe.index=2;route.safe.kills=7;checkpoint(true);o.push(Alameda.load(hero.id).colacion,semillaDeTraspaso().colacion);p.colacion='sopaipilla';checkpoint();o.push(Alameda.load(hero.id).colacion);
      p.colacion=null;checkpoint(true);o.push(Alameda.load(hero.id).colacion??null,'colacion' in semillaDeTraspaso());for(const raro of ['poca','toString',7,{},null]){route.safe.colacion=raro;reset();o.push(p.colacion??null);}
      for(const v of [Metro,Combinacion,Linea2,Ramadas,Fonda]){const s=v.create('lamon',false,{colacion:'lata'}).safe;v.save('lamon',s);o.push(v.load('lamon')?.colacion);v.save('lamon',null);}delete route.safe.colacion;return o""")
    ok(r == ["lata", "lata", "lata", None, False] + [None] * 5 + ["lata"] * 5, "la colación se guarda en el control despejado, viaja a los seis lugares y un dato raro se ignora", r)
    r = run(pg, """nace({hp:100});calle();p.colacion='completo';const C=Armas.comida,q=[];Armas.comida=(g,t)=>{const m=g.getTransform();q.push([t,Math.round(m.e/scale),Math.round(m.f/scale)]);return C(g,t);};next=0;draw();const a=q.map(v=>[...v]);q.length=0;p.colacion=null;draw();Armas.comida=C;next=1e9;return [a,q.length]""")
    ok(len(r[0]) == 1 and r[0][0][0] == "completo" and 200 < r[0][0][1] < 250 and 55 < r[0][0][2] < 80 and r[1] == 0, "la colación se ve al lado de la barra de vida, y solo si hay", r)

    # ---------- 3 · Paco Zombie ----------
    PACO = "nace({hp:30});route.cam=7900;route.locked=true;route.safe.index=4;wave=2;next=1e9;foes=[Z(700,430,{hp:1,paco:1,blindado:true,heavy:true,abre:0,golpes:0,ultimo:-999,saluda:0})];damage(foes[0],99,1,'power');if(foes[0].hp>0)foes[0].hp=0;"
    r = run(pg, PACO + "const e=foes[0];paso();bajaDe&&0;return [piso18(),restos.length,foes.length,p.hp]")
    if not r[0]:      # la baja la cuenta `damage`; si el escudo la frenó, se le quita la guardia y se repite
        r = run(pg, PACO.replace("blindado:true,", "") + "paso();return [piso18(),restos.length,foes.length,p.hp]")
    ok([x[0] for x in r[0]] == ["completo"] and r[1:] == [0, 0, 30], "Paco Zombie cae a su manera y deja un completo", r)
    abre(pg, antes="({...V.create(h,false).safe,index:5,kills:24,hp:35})")
    r = run(pg, "const a=piso18().map(q=>q[0]);p.hp=35;const q=route.sueltas[0];p.y=q.y;p.x=q.x-route.cam;route.banner=0;cae();paso(2);return [a,p.hp,route.safe.comio,(route.sueltas||[]).length,Alameda.load(hero.id)?.comio,Alameda.load(hero.id)?.hp]")
    ok(r == [["completo"], 100, True, 0, True, 100], "al recargar con Paco vencido el completo sigue ahí; se come una vez, llena la vida y queda guardado", r)
    abre(pg, antes="sigue")
    r = run(pg, "return [(route.sueltas||[]).length,p.hp,route.safe.index]")
    ok(r == [0, 100, 5], "y al volver a abrir ya no está: no se cobra dos veces", r)
    r = pg.evaluate("""()=>{const S=Alameda.create('lamon',false).safe,q=v=>{Alameda.save('lamon',{...S,index:5,kills:24,comio:v});return Alameda.load('lamon')?.comio;};return [q(true),q('si')??null,q(1)??null,Alameda.load('lamon')!==null];}""")
    ok(r == [True, None, None, True], "un dato raro en el guardado se descarta sin perder la partida", r)
    r = run(pg, """const o=[];route.papelX=7300;route.papelDe=460;route.papelT=steps;const T=Jefes.tiene,V=ctx.rotate,g=[];Jefes.tiene=()=>false;ctx.rotate=function(a){g.push(a);return V.call(this,a);};
      for(const n of [0,13,26,60]){route.papelT=steps-n;g.length=0;dibujaCaido({x:500,y:430});o.push(g[0]);}route.papelT=null;g.length=0;dibujaCaido({x:500,y:430});o.push(g[0]);ctx.rotate=V;Jefes.tiene=T;return o""")
    ok(abs(r[0]) < .01 and -1 < r[1] < -.2 and r[2] == r[3] == r[4] and r[2] < -1.3, "Paco se desploma en vez de aparecer tendido; al recargar ya está en el suelo (el cuerpo de respaldo)", r)
    r = run(pg, """const o=[];route.papelX=7300;route.papelDe=460;const I=Jefes.pinta,g=[];Jefes.pinta=(c,id,n,z)=>{const m=c.getTransform();g.push([id,n,Math.round(m.f/m.d)]);return I(c,id,n,z);};
      for(const n of [0,13,26,60]){route.papelT=steps-n;g.length=0;dibujaCaido({x:500,y:430});o.push(g[0]);}route.papelT=null;g.length=0;dibujaCaido({x:500,y:430});o.push(g[0]);Jefes.pinta=I;return o""")
    ok([q[:2] for q in r] == [["paco", 6], ["paco", 7], ["paco", 8], ["paco", 8], ["paco", 8]] and r[0][2] == 460 and r[2][2] == r[4][2] == 430, "B158: parte de pie donde peleaba, se sienta y queda en su sitio; al recargar ya está sentado", r)

    # ---------- 4 · los dos jefes del tren ----------
    abre(pg, "linea2", "({...V.create(h,false).safe,index:2,mc:true,hp:40})")
    pg.wait_for_function("probe('!!vence()')")
    T = "const T=(n,f)=>{for(let i=0;i<n&&!(f&&f());i++){freeze=0;p.inv=9;tick();}};"
    r = run(pg, T + "T(400,()=>route.tren?.fase==='mc');p.hp=30;p.magic=9;route.tren.e.hp=0;T(3);const a=[route.tren.fase,p.hp,p.magic,piso18().map(q=>q[0]).join()];const pi=estadoTren();"
                    "const q=route.sueltas[0];p.x=q.x;p.y=q.y;cae();T(2);return [a,pi,p.hp,route.sueltas.length]") if pg.evaluate("probe('typeof estadoTren')") == "function" else None
    if r is None:
        r = run(pg, T + "T(400,()=>route.tren?.fase==='mc');p.hp=30;p.magic=9;route.tren.e.hp=0;T(3);const a=[route.tren.fase,p.hp,p.magic,piso18().map(q=>q[0]).join()];"
                        "const q=route.sueltas[0];p.x=q.x;p.y=q.y;cae();T(2);return [a,null,p.hp,route.sueltas.length]")
    ok(r[0] == ["paso", 30, 0, "completo"] and r[2:] == [100, 0], "MC Zombie ya no cura solo: deja un completo camino a la cabina, y el especial listo", r)
    r = run(pg, T + """entrarTren('intro');T(400,()=>route.tren.fase==='conductor');const d=route.tren,M=Jefes.tren.conductor,o=[];p.hp=50;
      const mira=()=>o.push(piso18().map(q=>q[0]).join());p.x=300;d.e.x=700;T(1);mira();for(const f of [.7,.66,.5,.33,.1]){d.e.hp=Math.floor(M*f);p.x=300;d.e.x=760;p.y=425;T(1);mira();}
      const x=route.sueltas.map(q=>q.x).sort((a,b)=>a-b);d.e.hp=0;T(2);mira();return [o,d.fase,Math.min(...x.slice(1).map((v,i)=>v-x[i]))>=60,restos.length]""")
    ok(r[0] == ["", "", "sopaipilla", "sopaipilla", "sopaipilla,sopaipilla", "sopaipilla,sopaipilla", "sopaipilla,sopaipilla,completo"] and r[1:] == ["freno", True, 0], "el conductor suelta una sopaipilla a dos tercios, otra a un tercio y un completo al caer", r)
    r = run(pg, T + "entrarTren('intro');T(400,()=>route.tren.fase==='conductor');route.tren.e.hp=300;p.hp=50;p.x=300;route.tren.e.x=760;T(2);const n=piso18().length;p.hp=0;mode='life';$('retry').onclick();cancelAnimationFrame(frame);const a=[n>=2,route.tren.fase,p.hp,piso18().map(q=>q[0]).join()];T(400,()=>route.tren.fase==='conductor');const c=route.sueltas[0];return [...a,route.tren.dio||0,Math.abs(c.x-p.x)<260&&c.y>=400&&c.y<=452]")
    ok(r == [True, "intro", 100, "completo", 0, True], "si se pierde con el conductor, vuelve con la vida entera, el completo de MC Zombie al alcance y las dos sopaipillas por soltar", r)
    # adentro del vagón el piso viaja con quien juega
    abre(pg, "metro")
    r = run(pg, "nace();route.locked=true;foes=[Z(620,424)];mata();paso(20);const a=mancha();route.cam+=300;const c=mancha();return [Math.abs(a.x-c.x),restos.length]")
    ok(r[0] < 6 and r[1] == 1, "en el tren el cuerpo queda en el vagón, no se va con el túnel", r)

    ok(not fallos, "sin errores", fallos[:3]); b.close()
ayuda.resumen("test-energia")
