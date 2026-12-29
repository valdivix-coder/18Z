"""B142 · La estatua viviente de la Universidad de Chile, y la calle más larga con lugares reales.

Lo que se vigila:
 · la estatua no se mueve sola: hay que dejarle un billete, con el mismo botón de leer y de ver, también en plena pelea;
 · cada billete se gasta una vez, del más chico al más grande, y no le quita el vuelto a nadie; sin billetes, el juego lo dice;
 · mientras saluda todos los zombis dejan de atacar y la miran; al terminar vuelven; se les puede pegar igual;
 · es invisible para ellos: no es rival ni blanco, y quien juega tampoco puede pegarle;
 · lo que ya se le dejó viaja en el control, y un control de antes de la calle larga se carga con todo en su lugar;
 · ninguna estación de la Alameda se ve junto a otra, y cada una está al lado de su lugar real;
 · no parpadea, y con movimiento reducido la mano queda quieta.
Que se vea BIEN no lo dice esta prueba: eso se mira en una captura.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image
import ayuda, re
from ayuda import ok

R = Path(ayuda.RAIZ)
INY = (R / "demo.js").read_text(encoding="utf-8").replace("  return {open,prepare", "window.probe=f=>eval(f);return {open,prepare")
BASE = """const L=Estatua.LUGAR,PLATA=['M01','M03','M04','M05'];
const frente=(o={})=>{cancelAnimationFrame(frame);clearInput();assisted=false;route=via.create(hero.id,false,o.pelea?{index:1,kills:3}:{index:2,kills:7});reset();mode='fight';route.banner=0;route.locked=!!o.pelea;route.wait=0;route.cam=L.x-560;
  p.x=o.x??500;p.y=o.y??421;p.hp=100;steps=400;wave=1;foes=[];reserve=o.pelea?[{role:'walk',edge:1,at:9e9,y:421}]:[];proy=[];freeze=0;route.estatua=Estatua.nueva();route.propina=0;route.deco.c=o.plata??PLATA.slice();lecturaTick();};
const paso=(n=1,f)=>{for(let i=0;i<n;i++){if(f&&f(i))return i;freeze=0;tick();}return n;};
const salvo=()=>{p.hp=100;p.inv=9;p.hurt=0;};
const uno=(x,y,o={})=>({x,y,face:Math.sign(p.x-x)||1,runner:false,heavy:false,guard:false,traza:null,hp:36,cool:0,wind:0,hurt:0,stride:0,attack:0,dash:0,warn:0,rest:0,push:0,...o});
const boton=()=>$('mirar').hidden?'':$('mirar').textContent.replace(/^ESPACIO  ·  /,'');
"""
CUADROS = re.search(r"/\*estatua\*/const CUADROS=(\{.*?\});/\*fin\*/", (R / "game/estatua.js").read_text(encoding="utf-8")).group(1)
HOJA, CALLE = Image.open(R / "assets/estatua-03.webp").convert("RGBA"), Image.open(R / "assets/alameda-chile-02.webp")
ok((R / "assets/estatua-03.webp").stat().st_size < 270_000 and (R / "assets/alameda-chile-02.webp").stat().st_size < 230_000 and CALLE.size == (1254, 413), "las dos hojas son livianas y miden lo que el juego espera", [HOJA.size, CALLE.size])

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox"]); fallos = []

    def nueva(h="tatan", **o):
        pg = b.new_page(viewport={"width": 960, "height": 540}, **o); pg.set_default_timeout(15000); pg.on("pageerror", lambda e: fallos.append(str(e)))
        pg.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript", body=INY))
        pg.goto(ayuda.servidor(abiertas=True)); pg.wait_for_timeout(300); pg.evaluate("ended||toTitle()"); pg.wait_for_selector("#title.ready")
        pg.evaluate("async h=>{Alameda.save(h,Alameda.create(h,false).safe);await Arena.open(GRILLA.find(x=>x.id===h),true);probe('cancelAnimationFrame(frame)');}", h); return pg

    run = lambda pg, js: pg.evaluate("s=>probe(s)", "(()=>{" + BASE + js + "})()")
    pg = nueva()

    # ---------- 1 · quieta hasta que le dejan un billete ----------
    r = run(pg, "frente();const v=new Set();let movio=false;paso(700,()=>{salvo();v.add(Estatua.cuadro(route.estatua,steps,false));movio=movio||Estatua.saluda(route.estatua);});return [[...v].sort(),movio,route.propina,Alameda.billetes(route),boton()];")
    ok(r[:3] == [["quieta0", "quieta1"], False, 0], "sin un billete no se mueve: apenas pestañea", r)
    ok(r[3] == [100, 500, 500, 500] and r[4] == "DEJAR $100", "parado al frente aparece el botón, y ofrece primero el billete más chico", r[3:])
    r = run(pg, "const o=[];for(const [x,y] of [[560,421],[485,421],[636,421],[440,421],[700,421],[560,460]]){frente({x,y});o.push(boton());}return o;")
    ok(r == ["DEJAR $100"] * 3 + ["", "", ""], "el botón sale solo al lado de la estatua", r)
    r = run(pg, """frente();const T=vuelto=>Alameda.vuelto(route),o=[];const antes=T();
      for(let i=0;i<6;i++){const id=boton();mirar();lecturaTick();o.push([id,route.propina,Estatua.saluda(route.estatua),boton()]);paso(Estatua.DURA+2,salvo);}return [o,antes,T(),Estatua.saluda(route.estatua)];""")
    ok([q[:3] for q in r[0]] == [["DEJAR $100", 1, True], ["DEJAR $500", 2, True], ["DEJAR $500", 3, True], ["DEJAR $500", 4, True], ["", 4, False], ["", 4, False]], "cada billete se gasta una vez y la hace saludar; cuando se acaban, no hay botón", r[0])
    ok(all(q[3] == "" for q in r[0]), "mientras saluda no se le puede dejar otro encima", r[0])
    ok(r[1] == r[2] and r[1] > 0 and r[3] is False, "dejar billetes no quita el vuelto rescatado, y al final vuelve a quedarse quieta", r[1:])
    r = run(pg, "frente({plata:[]});route.banner=0;paso(1,salvo);guidance();const a=[boton(),coach.textContent];frente({x:760,plata:[]});paso(1,salvo);guidance();return [...a,coach.textContent.includes('BILLETE')];")
    ok(r[0] == "" and "NI UN BILLETE" in r[1] and r[2] is False, "sin billetes el juego lo dice, y solo ahí al lado", r)

    # ---------- 2 · los zombis la miran ----------
    PELEA = "frente({pelea:true,x:500});foes=[uno(300,421),uno(700,421,{runner:true}),uno(820,450,{heavy:true,hp:90}),uno(150,400),uno(532,440)];"      # el ultimo queda entre quien juega y la estatua: tiene que darse vuelta
    r = run(pg, PELEA + "const o={};p.inv=0;let golpes=0,h=p.hp;paso(420,()=>{if(p.hp<h)golpes++;h=p.hp=100;p.hurt=0;p.inv=0;});o.antes=golpes;" + PELEA + """
      paso(6,salvo);const b0=boton();mirar();o.boton=b0;let k=0,mal=[],mira=0,quieto=true;golpes=0;const x0=[];
      paso(Estatua.DURA+1,()=>{const q=route.estatua;if(Estatua.hechiza(q)){k++;if(k>2){for(const [i,e] of foes.entries()){if(e.wind>0||e.warn||e.attack||e.dash||e.lanza||e.esc)mal.push(k);if(e.face!==Math.sign(L.x-route.cam-e.x))mal.push('no mira');if(x0[i]!=null&&x0[i]!==e.x)quieto=false;x0[i]=e.x;}}if(p.hp<100)golpes++;}p.hp=100;p.hurt=0;p.inv=k>2?0:9;});
      o.k=k;o.mal=mal.slice(0,5);o.quieto=quieto;o.durante=golpes;o.fin=Estatua.saluda(route.estatua);golpes=0;h=100;paso(420,()=>{if(p.hp<h)golpes++;h=p.hp=100;p.hurt=0;p.inv=0;});o.despues=golpes;return o;""")
    ok(r["boton"] == "DEJAR $100", "en plena pelea el botón también está", r["boton"])
    ok(r["antes"] > 0 and r["k"] == 332 and not r["mal"] and r["quieto"] and r["durante"] == 0, "mientras saluda, cinco segundos y medio, todos dejan de atacar, no caminan y la miran", r)
    ok(r["fin"] is False and r["despues"] > 0, "cuando termina, vuelven a atacar", r)
    r = run(pg, PELEA + "paso(4,salvo);mirar();paso(40,salvo);foes=[uno(570,421)];p.face=1;p.cool=0;const e=foes[0],k0=kills;let a=null;paso(200,i=>{salvo();if(i%30===0){press('hit');release('hit');}if(a==null&&e.hp<36)a=e.hp;});return [a,e.hp<=0,kills-k0===1];")
    ok(r == [18, True, True], "embobados, se les puede pegar y cuentan igual", r)
    r = run(pg, PELEA + "paso(4,salvo);mirar();paso(30,salvo);const e=uno(-80,421,{entra:60});foes.push(e);const x=e.x;paso(90,salvo);return [e.x>x,!e.wind&&!e.attack];")
    ok(r == [True, True], "quien venía llegando termina de entrar, y recién ahí se queda mirando", r)
    r = run(pg, PELEA + "paso(4,salvo);mirar();paso(40,salvo);guidance();const a=coach.textContent;foes=[];paso(1,salvo);guidance();return [a,coach.textContent.includes('MIRANDO')];")
    ok("MIRANDO" in r[0] and r[1] is False, "la guía avisa que es el momento, solo si hay alguien mirándola", r)

    # ---------- 3 · invisible: ni blanco ni rival ----------
    r = run(pg, """const o=[];frente({pelea:true,x:470});const s0=score,q0=JSON.stringify([route.estatua,route.propina]);for(const k of ['hit','kick','hit','hit']){p.y=400;p.face=1;press(k);release(k);paso(24,salvo);}castPower();paso(40,salvo);
      o.push(score===s0,JSON.stringify([route.estatua,route.propina])===q0,foes.length,!!canGrab(),route.deco.e);return o;""")
    ok(r[:4] == [True, True, 0, False], "ni un puño, ni una patada, ni el poder le hacen nada, y no se la puede agarrar", r)
    r = run(pg, "frente({pelea:true,x:160});foes=[uno(L.x-route.cam+30,400),uno(L.x-route.cam-40,396)];let ataca=0;paso(90,()=>{salvo();for(const e of foes)if(e.x>420&&(e.wind>0||e.attack))ataca++;});return [ataca,foes.every(e=>e.x<L.x-route.cam+30)];")
    ok(r == [0, True], "los zombis pasan por su lado sin tocarla: van por quien juega", r)

    # ---------- 4 · el teclado, el toque y la pausa ----------
    run(pg, "frente();draw();return 0;")
    ok(pg.is_visible("#mirar") and "ESPACIO" in pg.inner_text("#mirar"), "en el computador el botón dice qué tecla es", pg.inner_text("#mirar"))
    pg.keyboard.press("Space"); r = run(pg, "return [route.propina,Estatua.saluda(route.estatua),mode];"); ok(r == [1, True, "fight"], "la espaciadora deja el billete, sin pausar el juego", r)
    r = run(pg, "paso(50,salvo);const k=route.estatua.k;pause();for(let i=0;i<20;i++)draw();const m=route.estatua.k;return [k,m,mode];"); ok(r[0] == r[1] and r[2] == "pause", "en pausa el saludo se detiene donde iba", r)
    mv = nueva(has_touch=True, is_mobile=True); run(mv, "frente({pelea:true});foes=[uno(860,421,{cool:99})];lecturaTick();draw();return 0;"); caja = mv.locator("#mirar").bounding_box()
    libre = mv.evaluate("""()=>{const a=document.getElementById('mirar').getBoundingClientRect();return [...document.querySelectorAll('#arena button')].filter(q=>q.id!=='mirar'&&q.offsetParent).filter(q=>{const c=q.getBoundingClientRect();return c.width&&c.left<a.right&&c.right>a.left&&c.top<a.bottom&&c.bottom>a.top;}).map(q=>q.id||q.className);}""")
    ok(min(caja["width"], caja["height"]) >= 44 and not libre and "ESPACIO" not in mv.inner_text("#mirar"), "en el teléfono se toca con el pulgar y no tapa ningún control", [caja, libre])
    mv.tap("#mirar"); ok(run(mv, "return route.propina;") == 1, "y con un toque se deja"); mv.close()

    # ---------- 5 · lo que se guarda ----------
    r = pg.evaluate("""()=>{const G=(o)=>{Alameda.save('tatan',{version:1,id:'tatan',index:2,hp:80,lives:3,kills:14,score:900,elapsed:60,best:4,assist:false,...o});return Alameda.load('tatan');};
      const D=b=>({v:1,e:{P02:2},c:['M01','M04'],b});return {bien:G({mapa:2,propina:2,deco:D([])}).propina,mal:[0,5,-1,1.5,'2',null].map(q=>G({mapa:2,propina:q}).propina??null),
        viejo:(q=>[q.mapa,q.deco.b.map(z=>z.x)])(G({deco:D([{id:'P02',x:5300,y:421},{id:'K01',x:1500,y:421}])})),nuevo:G({mapa:2,deco:D([{id:'P02',x:5300,y:421}])}).deco.b.map(z=>z.x)};}""")
    ok(r["bien"] == 2 and r["mal"] == [None] * 6, "los billetes dejados viajan en el control; un número raro se descarta sin perder la partida", r)
    ok(r["viejo"] == [2, [6500, 1500]] and r["nuevo"] == [5300], "lo que un control viejo dejó tirado se corre junto con su cuadra, una sola vez", r)
    r = run(pg, "frente();mirar();paso(5,salvo);const a=route.safe.propina??null;Alameda.fotografiar(route,true);return [a,route.safe.propina];"); ok(r == [None, 1], "se anota al despejar el tramo, no antes: perder una vida lo devuelve", r)
    r = run(pg, "frente();route.safe.propina=3;route.safe.deco={v:1,e:{M01:2,M03:2,M04:2,M05:2},c:PLATA.slice(),b:[]};route=via.create(hero.id,false,route.safe);return [route.propina,Alameda.billetes(route)];"); ok(r == [3, [500]], "al retomar quedan los billetes que quedaban", r)

    # ---------- 6 · la calle ----------
    r = pg.evaluate("()=>[1200,2300,3300,4600,5400,6100,6800,7300,8800].map(Alameda.lugar)")
    ok(r == ["Galería BCD", "Universidad de Chile", "Biblioteca Nacional", "Santa Lucía", "El Kioskito", "GAM", "Universidad Católica", "Plaza Baquedano", "Metro Baquedano"], "los lugares reales, en el orden en que están en la Alameda", r)
    fuente = (R / "game/stages.js").read_text(encoding="utf-8"); est = [(int(x), n) for x, n in re.findall(r"\[(\d+),'([^']+)'", re.search(r"const estaciones=\[(.*?)\n  \];", fuente, re.S).group(1))]
    ok([n for _, n in est] == ["La Moneda", "Universidad de Chile", "Santa Lucía", "Universidad Católica", "Baquedano"], "las cinco estaciones de verdad, en orden", est)
    sep = [b_[0] - a[0] for a, b_ in zip(est, est[1:])]; ok(min(sep) >= 1300, "entre una estación y la siguiente hay más de una pantalla de calle", sep)
    ok(abs(est[1][0] - 2440) < 300 and pg.evaluate("Alameda.lugar(Estatua.LUGAR.x)") == "Universidad de Chile", "la estatua está frente a la Universidad de Chile, al lado de su estación", est[1])
    r = run(pg, """const P=via.sectors.map(s=>s.gate),o=[];for(const d of Alameda.decorado)o.push([d.id,Math.abs(d.x-L.x)]);return [P,o.filter(q=>q[1]<110),Math.abs(P[1]-L.x)];""")
    ok(not r[1] and r[2] < 420, "la pelea del Centro es ahí mismo, y nada que se rompa queda encima de la estatua", r)

    # ---------- 7 · el dibujo ----------
    r = pg.evaluate("Estatua.CUADROS"); ok(len(r) == 14 and all(q[0] + q[2] <= HOJA.width and q[1] + q[3] <= HOJA.height and HOJA.crop((q[0], q[1], q[0] + q[2], q[1] + q[3])).getchannel("A").getbbox() for q in r.values()), "cada cuadro existe y tiene dibujo", r)
    r = run(pg, "const v=[],s=[];for(let k=0;k<Estatua.DURA;k++){const n=Estatua.cuadro({k},0,false);if(v.at(-1)!==n)v.push(n);s.push(Estatua.cuadro({k},0,true));}return [v,[...new Set(s)],v.every(n=>Estatua.CUADROS[n])];")
    ok(r[0][:6] == ["quieta1", "mira0", "venia0", "venia1", "venia0", "saluda0"] and r[0][-2:] == ["arregla", "quieta0"] and {"saluda0", "saluda1", "saluda2", "saluda3"} <= set(r[0]) and r[2], "mira el tarro, hace la venia, mueve la mano, se arregla la corona y vuelve a su pose", r[0])
    ok([n for n in r[1] if n.startswith("saluda")] == ["saluda0"], "con movimiento reducido saluda con la mano quieta", r[1])
    r = run(pg, """frente();foes=[];const luz=()=>{next=0;draw();const w=ctx.canvas.width,h=ctx.canvas.height,d=ctx.getImageData(420*w/960,150*h/540,280*w/960,250*h/540).data;let s=0;for(let i=0;i<d.length;i+=64)s+=d[i]*.3+d[i+1]*.59+d[i+2]*.11;return s/(d.length/64)/255;};
      mirar();const v=[];paso(Estatua.DURA,i=>{salvo();if(i%3===0)v.push(luz());});let salto=0;for(let i=1;i<v.length;i++)salto=Math.max(salto,Math.abs(v[i]-v[i-1]));return [salto,Math.max(...v)-Math.min(...v)];""")
    ok(r[0] < .03 and r[1] < .12, "el resplandor entra y sale de a poco: no parpadea", r)
    for h in ("lamon", "falzate"):
        q = nueva(h); r = run(q, "frente();const b0=boton();mirar();paso(Estatua.DURA+1,salvo);return [b0,route.propina,Estatua.saluda(route.estatua)];"); ok(r == ["DEJAR $100", 1, False], h + ": también puede dejarle un billete", r); q.close()
    ok(not fallos, "sin errores", fallos[:3]); b.close()
ayuda.resumen("test-estatua")
