"""B141 · Por dónde llegan los zombis, la Alameda más dura y la Alameda hecha un caos.

Lo que se vigila:
 · nadie aparece de golpe: en las cuatro etapas cada zombi llega caminando desde fuera del cuadro, por una puerta, o sale de algo que ya se veía (un tendido,
   una alcantarilla, el techo de la micro); mientras llega no ataca ni se puede agarrar, y si quien juega está pegado a un borde entran por el otro;
 · la Alameda crece por tramos (cuántos, cuántos a la vez, cuántos atacan juntos), pero dos avisos nunca salen pegados y todo golpe se evita;
 · con asistencia sigue como antes; las partidas guardadas de versiones anteriores se cargan;
 · apretar puño sin moverse ya no alcanza, y quien esquiva la termina;
 · el caos es solo fondo: no tapa lo que se lee ni se usa, no parpadea, se congela en pausa y queda quieto con movimiento reducido;
 · El Toño tiene el mismo poder que Falsate.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image
import ayuda, json, re
from ayuda import ok

R = Path(ayuda.RAIZ)
INY = (R / "demo.js").read_text(encoding="utf-8").replace("  return {open,prepare", "window.probe=f=>eval(f);return {open,prepare")
BASE = """const V={alameda:Alameda,metro:Metro,combinacion:Combinacion,ramadas:Ramadas,fonda:Fonda};
const pelea=(id,i,ola,x=430)=>{cancelAnimationFrame(frame);clearInput();assisted=false;route=via.create(hero.id,false,i?{index:i}:undefined);reset();mode='fight';route.banner=0;route.locked=true;
  if(id==='alameda')route.cam=Math.min(via.sectors[i].gate-430,via.length-960);p.x=x;p.y=421;p.hp=100;steps=400;wave=ola-1;foes=[];reserve=[];spawn();};
const paso=(n=1,f)=>{for(let i=0;i<n;i++){if(f&&f(i))return i;freeze=0;tick();}return n;};
const salvo=()=>{p.hp=100;p.inv=9;p.hurt=0;};
const uno=(x,y,o={})=>({x,y,face:Math.sign(p.x-x)||1,runner:false,heavy:false,guard:false,traza:null,hp:36,cool:0,wind:0,hurt:0,stride:0,attack:0,dash:0,warn:0,rest:0,push:0,...o});
"""
MAPA = re.search(r"const COSAS=\[(.*?)\n  \];", (R / "game/calle.js").read_text(encoding="utf-8"), re.S).group(1)
HOJA = Image.open(R / "assets/calle-01.webp").convert("RGBA")
ok((R / "assets/calle-01.webp").stat().st_size < 620_000 and HOJA.getpixel((2, 2))[3] == 0, "la hoja del caos es liviana y recortada", HOJA.size)

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox"]); fallos = []

    def nueva(**o):
        pg = b.new_page(viewport={"width": 960, "height": 540}, **o); pg.set_default_timeout(15000); pg.on("pageerror", lambda e: fallos.append(str(e)))
        pg.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript", body=INY))
        pg.goto(ayuda.servidor(abiertas=True)); pg.wait_for_timeout(300); pg.evaluate("ended||toTitle()"); pg.wait_for_selector("#title.ready"); return pg

    run = lambda pg, js: pg.evaluate("s=>probe(s)", "(()=>{" + BASE + js + "})()")

    def abre(pg, via, h="lamon"):
        pg.evaluate("""async([h,via])=>{if(probe('mode')!=='off')probe('exit()');const V={alameda:Alameda,metro:Metro,combinacion:Combinacion,ramadas:Ramadas,fonda:Fonda}[via];V.save(h,V.create(h,false).safe);await Arena.open(GRILLA.find(x=>x.id===h),via);probe('cancelAnimationFrame(frame)');}""", [h, via])

    pg = nueva()

    # ---------- 1 · nadie aparece de golpe ----------
    for via in ("alameda", "ramadas", "fonda"):
        abre(pg, via)
        r = run(pg, "const id='" + via + """';const malos=[],n={borde:0,suelo:0,tapa:0,techo:0,baile:0,ventana:0};
          for(let i=0;i<via.sectors.length;i++)for(let ola=1;ola<=via.sectors[i].waves.length;ola++){
            const vistos=new Set(),antes=new Map();pelea(id,i,ola);
            for(let t=0;t<900&&(reserve.length||foes.length);t++){
              for(const e of foes){
                if(e.jefe)continue;
                if(!vistos.has(e)){vistos.add(e);
                  if(e.nace){n[e.nace.de]++;}
                  else if(e.entra!=null&&(e.x<=-60||e.x>=1020))n.borde++;
                  else malos.push([id,i,ola,Math.round(e.x)]);}
                const a=antes.get(e);if(a!=null&&!e.dash&&!e.lanza&&!e.hurt&&Math.abs(e.x-a)>4.2)malos.push(['salta',id,i,ola,Math.round(a),Math.round(e.x)]);antes.set(e,e.x);
                if(Entradas.llega(e)&&(e.wind>0||e.warn||e.attack||e.dash||e.esc))malos.push(['ataca entrando',id,i,ola]);
                if(!Entradas.llega(e)&&vistos.size&&e.edad==null)e.edad=t;
                if(e.edad!=null&&t-e.edad>40)e.hp=0;
              }
              salvo();paso();
            }
            if(foes.length||reserve.length)malos.push(['quedaron',id,i,ola,foes.length]);
          }
          return [malos.slice(0,6),n];""")
        ok(not r[0] and r[1]["borde"] > 5, via + ": todos llegan desde fuera del cuadro o de algo que ya se veía, y ninguno ataca mientras llega", r)
        if via == "alameda": ok(r[1]["suelo"] >= 4 and r[1]["tapa"] >= 2 and r[1]["techo"] >= 2 and r[1]["ventana"] == 0, "en la Alameda además se levantan de la vereda, salen de las alcantarillas y saltan de la micro", r[1])
        if via == "fonda": ok(r[1]["baile"] == 6 and r[1]["techo"] == 5 and r[1]["suelo"] >= 1, "en la Fonda salen de la pista de cueca, saltan el mesón y la tarima, y se levantan del piso", r[1])
    abre(pg, "combinacion"); r = run(pg, "pelea('combinacion',0,1);return foes.map(e=>[e.x,e.entra]);")
    ok(all(q[0] in (-80, 1040) and q[1] in (60, 900) for q in r) and r, "en Los Héroes también entran caminando", r)
    abre(pg, "metro"); r = run(pg, "pelea('metro',0,1);const a=foes.map(e=>[e.nace?.de,[150,480,810].includes(e.x)]),x=foes[0].x;let quieto=true,ataca=false;const n=paso(60,()=>{salvo();const e=foes[0];if(e.nace&&e.x!==x)quieto=false;if(e.nace&&(e.wind||e.warn))ataca=true;return !e.nace;});return [a,n,quieto,ataca];")
    ok(all(q == ["puerta", True] for q in r[0]) and 18 <= r[1] <= 30 and r[2] and not r[3], "en el Metro bajan por la puerta, desde el fondo, y no de la nada", r)

    abre(pg, "alameda")
    r = run(pg, "const o=[];for(const x of [905,60,430]){pelea('alameda',1,1,x);const v=new Set();paso(260,()=>{salvo();p.x=x;for(const e of foes)if(e.entra!=null)v.add(e.entra);});o.push([...v].sort());}return o;")
    ok(r[0] == [60] and r[1] == [900] and len(r[2]) == 2, "pegado a un borde, entran por el otro; al medio, por los dos", r)
    r = run(pg, "pelea('alameda',0,1);foes=[{...uno(1000,421),entra:900}];reserve=[];p.x=905;foes[0].x=970;const a=!!canGrab();foes[0].x=1000;damage(foes[0],18,1,'hit');const e=foes[0],b=[e.hp,e.x];let min=2000;paso(8,()=>{salvo();min=Math.min(min,e.x);});return [a,b,min>924];")
    ok(r == [False, [18, 1000], True], "a quien viene entrando no se lo agarra, pero el golpe le llega y no lo teletransporta al borde", r)

    r = {}
    for via in ("alameda", "metro"):
        abre(pg, via)
        r[via] = run(pg, "pelea('" + via + "',0,1);reserve=[{role:'walk',edge:1,at:steps+900,y:421}];p.inv=0;p.hp=1;hurtPlayer({face:1},10);paso(2);const m=mode;$('retry').onclick();cancelAnimationFrame(frame);let x=0;const a=[m,mode,reserve.length,foes.length];paso(1500,()=>{salvo();x+=!route.locked&&foes.length>0;});return [...a,x];")
    ok(all(v == ["life", "fight", 0, 0, 0] for v in r.values()), "al perder una vida, los que faltaban por llegar no aparecen después en plena calle ni dejan el tren detenido", r)
    abre(pg, "alameda")

    # ---------- 2 · los que salen de la calle ----------
    r = run(pg, """const o=[];route=via.create(hero.id,false);const t0=via.tendidos(route);pelea('alameda',0,2);const s=reserve.find(q=>q.de==='suelo')||null,cam=route.cam;
      paso(80,()=>{salvo();return foes.some(e=>e.nace);});const e=foes.find(e=>e.nace);o.push(t0.some(q=>q.x===Math.round(cam+e.x)&&q.y===e.y),via.tendidos(route).some(q=>q.x===Math.round(cam+e.x)));
      const td=[];const n=paso(100,()=>{salvo();td.push(Entradas.tendido(e));return !e.nace;});o.push(td[0],td.at(-1),Math.max(...td.map((v,i)=>i?Math.abs(v-td[i-1]):0)),n);return o;""")
    ok(r[0] is True and r[1] is False and r[2] == 1 and r[3] == 0 and r[4] < .08 and 60 <= r[5] <= 66, "el tendido se ve desde antes, en el mismo lugar, y se levanta de a poco en un segundo", r)
    r = run(pg, """const o=[];pelea('alameda',0,2);foes=[];reserve=[];const pega=(de,t)=>{const e=uno(600,421,{nace:{de,t,x0:560,y0:203}});foes=[e];damage(e,18,1,'hit');return [e.hp,!e.nace];};
      return [pega('suelo',3),pega('tapa',10),pega('tapa',40),pega('techo',40),pega('techo',60),pega('puerta',2),pega('baile',18),pega('baile',30)];""")
    q = run(pg, """const o=[];for(const [de,t] of [['tapa',6],['techo',36]])for(const f of [
        e=>{p.eq=Equipo.nuevo('cobre');proy=[{tipo:'cobre',fase:'vuela',x0:e.x-60,x:e.x-60,y:e.y,dir:1,edad:8,alt:90}];},e=>{castPower();},e=>{proy=[{tipo:'bazuca',x0:e.x-40,x:e.x-40,y:e.y,dir:1,edad:0,vel:9,alc:200,alt:60}];}]){
        pelea('alameda',1,1);foes=[];reserve=[];const e=uno(560,421,{nace:{de,t,x0:560,y0:203}});delete e.push;foes=[e];f(e);paso(14,()=>{salvo();});o.push([e.hp,Number.isFinite(e.x),e.x]);p.eq=null;proy=[];expl=[];cards=[];}return o;""")
    ok(all(x[0] == 36 and x[1] and x[2] == 560 for x in q), "tampoco lo tocan un lingote, el poder ni una explosión, y no se corre de su lugar", q)
    ok(r == [[18, True], [36, False], [18, True], [36, False], [18, True], [18, True], [36, False], [18, True]], "se le pega en cuanto se ve: el golpe lo levanta; bajo la tapa, en el aire o a media vuelta de cueca todavía no", r)
    r = run(pg, """const c=via.create(hero.id,false);const m=Calle.COSAS.find(q=>q[1]==='micro'),w=[0,0,...Calle.caja('micro').slice(2)],out=[];
      for(const ola of [1,2]){pelea('alameda',2,ola);paso(300,()=>{salvo();return foes.some(e=>e.nace?.de==='techo');});const e=foes.find(e=>e.nace?.de==='techo'),x=route.cam+e.nace.x0;out.push(x>m[0]-w[2]/2+40&&x<m[0]+w[2]/2-20,e.nace.y0>Calle.PIE-w[3]&&e.nace.y0<Calle.PIE-w[3]+40);}
      const t=via.tapas(c);return [out,t.length>=3,t.every(q=>q.desde===null)];""")
    ok(r == [[True] * 4, True, True], "los que saltan parten de arriba de la micro, y las tapas parten cerradas", r)
    r = run(pg, """const o=[];pelea('alameda',1,2);paso(300,()=>{salvo();return foes.some(e=>e.nace?.de==='tapa');});const e=foes.find(e=>e.nace?.de==='tapa'),q=via.tapas(route).find(q=>q.desde!=null);
      return [q&&q.x===Math.round(route.cam+e.x)&&q.y===e.y,Entradas.blanco(e),(paso(30,()=>salvo()),Entradas.blanco(e))];""")
    ok(r == [True, False, True], "la tapa que se abre es la que está justo ahí", r)
    r = run(pg, """const o=[];pelea('alameda',4,2);const a=foes.length;let n=0;paso(700,()=>{salvo();for(const e of foes)if(!e.paco&&!Entradas.llega(e))e.hp=0;n=Math.max(n,foes.length);});
      const P=foes.find(e=>e.paco);const b=[a,reserve.length,foes.length,!!P];P.hp=1;P.guard=false;P.abre=9;damage(P,99,1,'kick');paso(60,()=>salvo());return [...b,route.papelX>7100,route.safe.index];""")
    ok(r == [1, 0, 1, True, True, 5], "Paco Zombie llega solo y después le llegan refuerzos; al vencerlos a todos cae su carta y termina la etapa", r)
    r = run(pg, """pelea('alameda',4,2);const P=foes[0];paso(30,()=>salvo());P.x=600;delete P.entra;P.hp=1;P.guard=false;damage(P,99,1,'kick');const a=[route.safe.index,reserve.length];paso(700,()=>{salvo();for(const e of foes)if(!Entradas.llega(e))e.hp=0;});return [...a,route.safe.index,!!route.sueltas?.some(q=>q.tipo==='completo')||p.hp===100];""")
    ok(r == [4, 3, 5, True], "si Paco cae antes, sus refuerzos igual llegan y la etapa termina cuando no queda nadie", r)

    # ---------- 3 · la Alameda más dura, pero justa ----------
    r = run(pg, "return [via.sectors.map((s,i)=>[s.waves.flat().length,via.tope({safe:{index:i}}),via.manos({safe:{index:i}}),via.ritmo({safe:{index:i}})]),via.BAJAS];")
    S = r[0]
    ok(S[0][0] <= 6 and S[0][1:] == [3, 1, 1] and all(S[i][0] <= S[i + 1][0] for i in range(3)) and S[3][0] >= 14 and sum(s[0] for s in S) >= 40, "empieza suave en La Moneda y crece hasta la plaza", S)
    ok(max(s[1] for s in S) == 6 and max(s[2] for s in S) == 3 and max(s[3] for s in S) < 1.5 and r[1][0] == [0, 3, 7, 13, 20, 23], "a lo más seis a la vez y tres atacando, y el paso no llega a una vez y media", r)
    r = run(pg, """const am=e=>e.wind>0||e.warn>0||e.dash>0||e.esc?.fase==='aviso'||e.esc?.fase==='activo';const o=[];
      for(const [i,ola] of [[1,1],[2,1],[3,1],[3,3],[4,1]]){pelea('alameda',i,ola);const ya=new WeakSet();let ult=-99,junta=999,mas=0,n=0;
        paso(1500,()=>{salvo();for(const e of foes){if(am(e)&&!ya.has(e)){ya.add(e);junta=Math.min(junta,steps-ult);ult=steps;n++;}else if(!am(e))ya.delete(e);}mas=Math.max(mas,foes.filter(am).length);});o.push([i,junta>=24,mas,via.manos(route),n]);}return o;""")
    ok(all(q[1] and q[2] <= q[3] and q[4] > 12 for q in r) and max(q[2] for q in r) >= 2, "pueden atacar dos o tres, pero entre un aviso y otro pasan siempre 24 pasos o más", r)
    r = run(pg, """const o={};const arma=(i=1,d=150)=>{pelea('alameda',i,1);reserve=[];foes=[uno(p.x+d,421)];p.inv=0;paso(3);return foes[0];};
      const mide=(f,i)=>{const e=arma(i);const lanza=!!e.lanza,x=e.x;paso(70,t=>f&&f(t,e));return [lanza,100-p.hp,Math.round(x-e.x)];};
      o.quieto=mide();o.esquiva=mide((t,e)=>{if(e.lanza&&e.wind<12*dt&&!p.dodge&&!p.dodgeCool){press('dodge');release('dodge');}});
      o.pie=mide((t,e)=>{if(t===8)press('down');if(t===30)release('down');});release('down');
      o.patada=mide((t,e)=>{if(t===6){p.x=e.x-120;press('kick');release('kick');}});
      o.puño=[2,1].map(i=>{const e=arma(i);p.x=e.x-90;p.combo=0;damage(e,18,1,'hit');return [e.hp,e.wind>0];});
      const z=arma(3);p.combo=2;damage(z,18,1,'hit');o.remate=z.wind;
      o.descansa=(()=>{pelea('alameda',1,1);reserve=[];foes=[uno(p.x+150,421)];let ult=-1,m=999,n=0,antes=false;paso(900,()=>{salvo();const e=foes[0];if(e.lanza&&!antes){if(ult>=0)m=Math.min(m,steps-ult);ult=steps;n++;}antes=!!e.lanza;p.x=Math.max(120,e.x-150);p.y=e.y;});return [n,m];})();
      o.lejos=(()=>{pelea('alameda',0,1);reserve=[];foes=[uno(p.x+150,421)];paso(10);return !!foes[0].lanza;})();return o;""")
    ok(r["quieto"][0] and r["quieto"][1] == 10 and r["quieto"][2] > 40, "el zarpazo se avisa, cruza y pega lo mismo que cualquier manotazo", r["quieto"])
    ok(r["esquiva"][0] and r["esquiva"][1] == 0 and r["pie"][1] == 0 and r["patada"][1] == 0, "se evita con la esquiva, saliendo a pie de la franja, o cortándolo con una patada", r)
    ok(r["descansa"][0] >= 3 and r["descansa"][1] >= 80, "después de un zarpazo descansa: no los encadena", r["descansa"])
    ok(r["puño"] == [[18, True], [18, False]] and r["remate"] == 0 and r["lejos"] is False, "desde Santa Lucía el puño suelto duele pero no lo corta; el remate sí; en La Moneda no hay zarpazos", r)
    r = run(pg, """const en=(dx,dy)=>{pelea('alameda',1,1);reserve=[];foes=[uno(p.x+150,421)];p.inv=0;paso(3);const e=foes[0];if(!e.lanza)return null;const z=hondo(e.y),L=ABALANZA.desde*z;
        paso(200,()=>{p.x=e.lx-L+dx;p.y=421+dy;return !e.lanza;});return 100-p.hp;};
      const dibuja=(()=>{pelea('alameda',1,1);reserve=[];foes=[uno(p.x+150,421)];paso(3);const e=foes[0],R=CanvasRenderingContext2D.prototype,F=R.strokeRect,o=[];R.strokeRect=function(x,y,w,h){const m=this.getTransform();o.push([Math.round((m.a*x+m.e)/scale),Math.round((m.a*(x+w)+m.e)/scale),Math.round((m.d*y+m.f)/scale),Math.round((m.d*(y+h)+m.f)/scale)]);return F.call(this,x,y,w,h);};next=0;draw();R.strokeRect=F;
        const L=ABALANZA.desde*hondo(e.y);return o.some(q=>Math.abs(Math.min(q[0],q[1])-(e.lx-L))<2&&Math.abs(q[2]-(e.y-24))<2&&Math.abs(q[3]-(e.y+24))<2);})();
      return [en(20,0),en(4,0),en(-6,0),en(20,22),en(20,-22),en(20,26),en(20,-26),dibuja];""")
    ok(r == [10, 10, 0, 10, 10, 0, 0, True], "la franja roja es exactamente lo que pega: adentro duele, un paso afuera no", r)
    r = run(pg, """const doble=f=>{pelea('alameda',3,1);reserve=[];foes=[uno(p.x+150,421),uno(p.x-150,421,{cool:.4})];p.inv=0;paso(130,f);return 100-p.hp;};let hizo=0;
      return [doble(),doble(t=>{const e=foes.filter(e=>e.wind>0).sort((a,b)=>a.wind-b.wind)[0];if(e&&!p.dodgeCool&&!p.dodge&&e.wind<12*dt){hizo++;press('dodge');release('dodge');}else if(e&&p.dodgeCool&&!p.dodge){const sube=e.y-36,baja=e.y+36,l=baja>467||(sube>=381&&Math.abs(p.y-sube)<Math.abs(p.y-baja))?'up':'down';release(l==='up'?'down':'up');if(Math.abs(p.y-e.y)<36)press(l);else release(l);}else{release('up');release('down');}}),hizo];""")
    ok(r[0] >= 10 and r[1] == 0 and r[2] >= 1, "dos seguidos, uno por cada lado, también se evitan los dos", r)
    r = run(pg, """assisted=true;const o=[];for(let i=1;i<5;i++)for(let k=1;k<=via.sectors[i].waves.length;k++){pelea('alameda',i,k);assisted=true;foes=[];wave=k-1;spawn();let m=0,l=0,a=0;const t=foes.length+reserve.length;
      paso(700,()=>{salvo();m=Math.max(m,foes.length);l+=foes.filter(e=>e.lanza).length;a=Math.max(a,foes.filter(e=>e.wind>0||e.warn||e.dash).length);});o.push([t,m,l,a]);}assisted=false;return o;""")
    ok(all(q[0] <= 3 and q[1] <= 3 and q[2] == 0 and q[3] <= 1 for q in r), "con asistencia: tres como máximo, atacan de a uno y sin zarpazos", r)
    r = pg.evaluate("""()=>{const v=(i,k,s=1200)=>{localStorage.setItem('18z.run.v1.zz',JSON.stringify({...Alameda.create('zz',false).safe,index:i,kills:k,score:s}));return Alameda.load('zz')?.kills??null;};
      const o=[[0,3,7,13,20,24].map((k,i)=>v(i,k)),v(5,23),Alameda.BAJAS[1].map((k,i)=>v(i,k)),v(2,2),v(2,99),v(0,1),v(5,30,41000),v(3,14.5)];localStorage.removeItem('18z.run.v1.zz');return o;}""")
    N = r[2]
    ok(r[0] == [0, 3, 7, 13, 20, 24] and r[1] == 23 and all(x is not None for x in N) and r[3:] == [None, None, None, 30, None], "se cargan las partidas de antes y las de ahora; un número imposible no", r)

    # Dos jugadores simulados: uno solo aprieta puño y patada sin moverse; el otro reacciona a un cuarto de segundo y esquiva seis de cada diez.
    BOT = """((bueno,semilla)=>{const C=Armas.cobre;if(semilla!==1234)Armas.cobre=null;Aliados.hojas.bailarin=null;let s=semilla;const azar=()=>(s=s*16807%2147483647)/2147483647;const visto=new Map();let dano=0,vidas=0,h0=p.hp,pega=0,t=0;
      const suelta=()=>{for(const k of ['left','right','up','down'])release(k);},toca=k=>{press(k);release(k);};
      for(;t<40000&&vidas<9&&!route.cleared;t++){
        if(p.hp<h0)dano+=h0-p.hp;h0=p.hp;
        if(!active()){if(mode==='lectura')LEE;else if(route.cleared)break;else{vidas++;route.safe.lives=3;reset();mode='fight';h0=p.hp;visto.clear();suelta();}continue;}
        if(!foes.every(e=>Number.isFinite(e.x+e.y)))throw Error('un rival quedó sin lugar');
        suelta();
        if(!route.locked||!foes.length){if(!route.locked){if(route.safe.index===5&&!route.safe.papel){const w=papelX()-route.cam-p.x;if(Math.abs(w)>8)press(w>0?'right':'left');if(p.y>427)press('up');else if(p.y<421)press('down');}else press('right');}}
        else if(!bueno){if(t%18===0)toca(t%54===0?'kick':'hit');}
        else{let e=null,m=1e9;for(const o of foes){if(o.hp<=0||o.nace||o.x<30||o.x>930)continue;const d=Math.abs(o.x-p.x)+2.2*Math.abs(o.y-p.y);if(d<m){m=d;e=o;}}
          for(const o of foes){const am=o.wind>0?'w':o.warn?'c':o.esc?.fase==='aviso'?'e':'';const v=visto.get(o);if(!am){visto.delete(o);continue;}if(!v||v.am!==am){visto.set(o,{am,t,va:azar()<.6});continue;}
            const falta=am==='c'?o.warn:am==='e'?o.esc.t:o.wind*60;if(v.va&&t-v.t>=15&&falta<14&&Math.abs(o.x-p.x)<(am==='c'?290:215)&&Math.abs(o.y-p.y)<36&&!p.dodgeCool&&!p.dodge&&!p.grip)toca('dodge');}
          if(e&&!p.dodge&&!p.hurt){const gx=e.x-p.x,gy=e.y-p.y;if(Math.abs(gy)>16)press(gy>0?'down':'up');if(Math.abs(gx)>96||Math.sign(gx)!==p.face&&Math.abs(gx)>6)press(gx>0?'right':'left');
            if(Math.abs(gx)<=110&&Math.abs(gy)<=24&&Math.sign(gx)===p.face&&t>=pega&&!p.cool){toca(e.runner&&!e.exposed||e.wind>0&&!e.guard?'kick':'hit');pega=t+(azar()<.22?26:7);}}}
        TOMA;tick();if(mode==='lectura')LEE;}
      Armas.cobre=C;suelta();return [dano,vidas,!!route.cleared,Math.round(t/60)];})""".replace("LEE", ayuda.LEE).replace("TOMA", ayuda.TOMA)
    r = {}
    for bueno in ("false", "true"):
        r[bueno] = []
        for h, sem in (("lamon", 7), ("elboris", 99), ("tatan", 1234)): abre(pg, "alameda", h); r[bueno].append(run(pg, "return " + BOT + "(" + bueno + "," + str(sem) + ");"))
    media = lambda v: sum(x[0] for x in v) / len(v)
    ok(media(r["false"]) > 220 and sum(x[1] for x in r["false"]) >= 2, "apretar puño sin moverse ya no alcanza: antes de la B141 perdía 108 de vida en toda la Alameda y ninguna vida", r["false"])
    ok(all(x[2] and x[1] <= 1 for x in r["true"]) and 25 < media(r["true"]) < 200, "quien se mueve y esquiva la termina, y ahora le cuesta", r["true"])

    # ---------- 4 · el caos es solo fondo ----------
    r = pg.evaluate("()=>[Calle.PIEZAS,[...Calle.COSAS.map(c=>{const b=Calle.caja(c[1]);return [c[0],c[1],c[2]?-b[0]-b[2]:b[0],b[2]];}),...Calle.PUESTOS.map(c=>{const b=Calle.caja(c[1]);return [c[0],c[1],b[0],b[2]];})],Calle.PIE,Alameda.muro,Alameda.bcd,Alameda.boca,Alameda.portadas.length,Alameda.decorado.map(d=>[d.x,d.y,d.id])]")
    P, C, PIE, muro, bcd, boca = r[:6]
    ok(all(x + w <= HOJA.width and y + h <= HOJA.height and HOJA.crop((x, y, x + w, y + h)).getchannel("A").getbbox() for l in P.values() for x, y, w, h, *_ in l), "cada recorte de la hoja existe y tiene dibujo", [P, HOJA.size])
    libre = lambda a, z: [c[:2] for c in C if c[0] + c[2] + c[3] > a and c[0] + c[2] < z]
    ok(not libre(muro["x"], muro["x"] + muro["w"]) and not libre(bcd["x"], bcd["x"] + bcd["w"]) and not libre(boca - 190, boca + 190), "ni los diarios, ni el letrero, ni la bajada del Metro quedan tapados", [libre(muro["x"], muro["x"] + muro["w"]), libre(bcd["x"], bcd["x"] + bcd["w"]), libre(boca - 190, boca + 190)])
    ok(len(C) >= 10 and sum(c[0] > 4500 for c in C) >= 5 and any(c[1] == "micro" for c in C) and MAPA.count("\n") >= 10 and not libre(2330, 2550), "hay algo destruido en toda la calle, y más cerca de la plaza", len(C))
    abre(pg, "alameda")
    pinta = "const foto=()=>{next=0;draw();return ctx.getImageData(0,0,ctx.canvas.width,ctx.canvas.height).data;};const dif=(a,b)=>{let n=0;for(let i=0;i<a.length;i+=4)if(Math.abs(a[i]-b[i])+Math.abs(a[i+1]-b[i+1])+Math.abs(a[i+2]-b[i+2])>24)n++;return n/(a.length/4);};"
    r = run(pg, pinta + "pelea('alameda',3,1);foes=[];reserve=[];const a=foto(),b=foto();steps+=18;const c=foto();return [dif(a,b),dif(a,c)];")
    ok(r[0] == 0 and .002 < r[1] < .2, "en pausa no se mueve nada; con el tiempo, el fuego y el humo sí", r)
    r = run(pg, """pelea('alameda',3,1);foes=[];reserve=[];const L=[];for(let i=0;i<120;i++){steps++;next=0;draw();const w=ctx.canvas.width,h=ctx.canvas.height,v=[];for(const [x,y] of [[70,250],[330,250],[560,250]]){const d=ctx.getImageData(x*w/960,y*h/540,180*w/960,130*h/540).data;let s=0;for(let k=0;k<d.length;k+=16)s+=d[k]*.3+d[k+1]*.59+d[k+2]*.11;v.push(s/(d.length/16)/255);}L.push(v);}
      let peor=0,cruces=0;for(let z=0;z<3;z++){const s=L.map(v=>v[z]),lo=Math.min(...s),hi=Math.max(...s);peor=Math.max(peor,hi-lo);}return [peor];""")
    ok(r[0] < .1, "el fuego no parpadea: la luz de cada zona cambia menos de un décimo en dos segundos", r)
    r = run(pg, "pelea('alameda',3,1);foes=[];reserve=[];const e0=JSON.stringify([p.hp,p.x,score,kills]);const v=new Set();paso(900,()=>{salvo();route.wait=0;route.safe.index=3;for(const q of route.publico?.l||[])v.add(q.quien+q.modo+q.dir);});return [v.size,[...v].every(x=>x.includes('corre')),route.publico.l.every(q=>q.y<=381),kills];")
    ok(r[0] >= 4 and r[1] and r[2] and r[3] == 0, "la gente se arranca por detrás, sin meterse en la pelea", r)
    pr = nueva(reduced_motion="reduce"); abre(pr, "alameda")
    r = run(pr, pinta + "pelea('alameda',3,1);foes=[];reserve=[];const a=foto();steps+=40;const b=foto();pelea('alameda',0,2);const e=()=>foes.find(e=>e.nace);paso(80,()=>{salvo();return !!e();});const q=e(),n=paso(100,()=>{salvo();return !q.nace;});return [dif(a,b),n];")
    ok(r[0] < .0005 and 60 <= r[1] <= 66, "con movimiento reducido el caos queda quieto, y las entradas duran lo mismo", r)
    pr.close()

    # ---------- 5 · El Toño con el rayo de Falsate ----------
    r = pg.evaluate("()=>{const f=id=>{const h=GRILLA.find(x=>x.id===id);return [h.power,h.ability,h.tip];};return [f('eltono'),f('falzate')];}"); ok(r[0] == r[1] and r[0][1] == "rayo", "El Toño y Falsate tienen el mismo poder, con el mismo nombre", r)
    golpe = {}
    for h in ("eltono", "falzate"):
        pg.evaluate("h=>{probe(\"mode!=='off'&&exit()\");return Arena.open(GRILLA.find(x=>x.id===h),false);}", h); pg.evaluate("probe('cancelAnimationFrame(frame)')")
        golpe[h] = run(pg, "reset();mode='fight';assisted=false;const o=[];for(const s of [1,-1]){p.x=480;p.face=s;foes=[80,200,330,350,-60].map(d=>uno(480+s*d,421,{hp:200}));foes.push(uno(480+s*150,460,{hp:200}));castPower();paso(0);for(let i=0;i<20;i++)advanceEffects();o.push(foes.map(e=>[200-e.hp,Math.round((e.x-480)*s)]));}return o;")
    ok(golpe["eltono"] == golpe["falzate"] and [q[0] for q in golpe["eltono"][0]] == [36, 36, 36, 0, 0, 0], "mismo daño, mismo alcance y mismo ancho, hacia los dos lados", golpe)
    ok("choque:{" not in INY, "la onda de choque ya no queda en el juego")
    ok(not fallos, "sin errores", fallos[:3]); b.close()
ayuda.resumen("test-entradas")
