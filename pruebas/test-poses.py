"""B153 · Las poses del ilustrador para cinco poderes: Tarot, Lluvia de billetes, Lanitas y los dos Rayos.

Es dibujo, así que lo primero que se mide es que NO cambie la pelea: la vida de cada rival, paso a paso, es la misma con lámina y sin ella.
Después, que el dibujo diga la verdad y no estorbe:
 · la pose que se ve al pegar es la que suelta; todas pasan una vez, en orden, y al recibir un golpe, caminar o esquivar no queda ninguna;
 · hay un solo cuerpo, y nada repetido: ni el fajo de antes en el puño, ni dos aureolas;
 · el rayo sale de la mano dibujada, y pasa por delante de lo que está más atrás;
 · las cartas alcanzan al proyectil de verdad y no pasan a quien todavía no tocan; ni un arcano ni un 18 se ven al revés;
 · cada uno baja solo su lámina, y sin ella pelea igual.
Que se vean BIEN no lo dice esta prueba: eso se mira en una captura.
"""
import json, re
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
import ayuda
from ayuda import ok

R = Path(ayuda.RAIZ)
INY = (R / "demo.js").read_text(encoding="utf-8").replace("  return {open,prepare", "window.probe=f=>eval(f);return {open,prepare")
JS = (R / "game/laminas.js").read_text(encoding="utf-8")
P = json.loads(re.sub(r"(\w+):", r'"\1":', re.search(r"/\*poses\*/const P=(\{.*?\});/\*fin\*/", JS).group(1)))
QUIENES = ["pedrito", "tatan", "tiaevelyn", "eltono", "falzate", "soajane", "papito", "abuela", "fiera"]; HOJAS = {q: Image.open(R / f"assets/pose-{q}-01.webp").convert("RGBA") for q in QUIENES}
ok({k: len(v) for k, v in P.items()} == {**{q: 8 for q in QUIENES}, "carta": 8}, "ocho poses por luchador y las ocho cartas", {k: len(v) for k, v in P.items()})
ok(all((R / f"assets/{n}.webp").stat().st_size < k * 1024 for n, k in [(f"pose-{q}-01", 230) for q in QUIENES] + [("cartas-01", 40)]), "ninguna hoja pesa de más")
pies = {q: [round(y0 + h / 2.17, 1) for _, _, _, h, _, y0 in P[q]] for q in QUIENES}; ok(all(abs(v) < 1.6 for l in pies.values() for v in l), "todas pisan en la misma línea", pies)
ok(all(HOJAS[q].crop((x, y, x + w, y + h)).getchannel("A").getbbox() == (0, 0, w, h) for q in QUIENES for x, y, w, h, *_ in P[q]), "cada recorte existe y no trae aire de sobra")

BASE = """const Z=(d,o={})=>({x:p.x+d*p.face,y:p.y,hp:200,face:-p.face,runner:false,heavy:false,guard:false,traza:null,cool:99,wind:0,hurt:0,stride:0,attack:0,dash:0,warn:0,rest:0,push:0,...o});
const paso=()=>{freeze=0;next=1e9;p.hp=100;p.inv=9;p.hurt=0;foes.forEach(e=>{e.cool=99;});tick();};const cuadro=()=>{next=0;draw();next=1e9;};
const carga=()=>{press('hit');const v=[];for(let i=0;i<200&&!(p.kind==='power'&&p.cool>0);i++){paso();v.push(posePoder());}return v;};
// Todo lo que llega al lienzo en un cuadro: [qué hoja, cuál recorte, x e y del centro desde los pies en la dirección en que mira, si está espejado]
const mira=()=>{const o=ctx.drawImage,l=[],Q=lamina?.cuerpo,E=lamina?.extra;ctx.drawImage=function(...a){const m=ctx.getTransform(),en=(t,s)=>t[s]?.findIndex(r=>r[0]===a[1]&&r[1]===a[2]);let q=null;
  if(a[0]===art[1])q=['cuerpo',0];else if(Q&&a[0]===Q)q=['pose',en(Laminas.T,hero.id)];else if(E&&a[0]===E&&hero.id==='pedrito')q=['carta',en(Laminas.T,'carta')];else if(Poderes.hoja&&a[0]===Poderes.hoja){const s=Object.keys(Poderes.T).find(k=>en(Poderes.T,k)>=0);q=[s,en(Poderes.T,s)];}
  if(q){const X=a[5]+a[7]/2,Y=a[6]+a[8]/2;l.push([...q,Math.round(((m.a*X+m.c*Y+m.e)/scale-p.x)*p.face),Math.round((m.b*X+m.d*Y+m.f)/scale-p.y),m.a*m.d-m.b*m.c<0,Math.round(100*Math.atan2(m.b,m.a))]);}return o.apply(this,a);};cuadro();ctx.drawImage=o;return l;};
"""

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox"]); fallos = []

    def nueva(h, corta=None, **o):
        pg = b.new_page(viewport={"width": 960, "height": 540}, **o); pg.set_default_timeout(15000); pg.on("pageerror", lambda e: fallos.append(str(e))); pg.pide = []; pg.on("request", lambda r: pg.pide.append(r.url.split("/")[-1].split("?")[0]))
        pg.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript", body=INY))
        if corta: pg.route(corta, lambda r: r.abort())
        pg.goto(ayuda.servidor(abiertas=True)); pg.wait_for_timeout(300); pg.evaluate("ended||toTitle()"); pg.wait_for_selector("#title.ready"); pg.evaluate("Alameda.save('%s',null)" % h); abre(pg, h, not corta); return pg

    def abre(pg, h, espera=True):
        pg.evaluate("async h=>{if(probe('mode')!=='off')probe('exit()');Alameda.save(h,Alameda.create(h,false).safe);await Arena.open(GRILLA.find(x=>x.id===h),true);probe('cancelAnimationFrame(frame)');}", h)
        if espera: pg.wait_for_function("probe('!!lamina&&(!Poderes.QUIEN[hero.id]||!!Poderes.hoja)')")
    run = lambda pg, js, cam=140: pg.evaluate("s=>probe(s)", "(()=>{clearInput();assisted=false;route=via.create(hero.id,false,{index:0});reset();mode='fight';route.banner=0;route.locked=true;route.cam=%d;p.x=480;p.y=421;steps=500;wave=2;foes=[];cards=[];restos=[];bursts=[];reserve=[{role:'walk',edge:1,at:9e9,y:421}];" % cam + BASE + js + "})()")

    pg = nueva("pedrito")
    for h in QUIENES:
        abre(pg, h)
        # ---------- la pelea es la misma ----------
        PELEA = "p.face=%d;carga();foes=[Z(100),Z(173),Z(300),Z(-90),Z(150,{y:p.y+33}),Z(120,{paco:1,heavy:true,blindado:true,hp:240,abre:0,golpes:0,ultimo:-999})];const v=[];for(let i=0;i<95;i++){paso();cuadro();v.push(foes.map(e=>[e.hp,Math.round(e.x),e.y,!!(e.botado>steps)]).join('|')+p.cool+'/'+p.attack+'/'+p.x);}return v;"
        for f in (1, -1):
            con = run(pg, PELEA % f); sin = run(pg, "const L=lamina;lamina=null;try{" + PELEA % f + "}finally{lamina=L;}"); ok(con == sin and len(set(con)) > 3, f"{h}, hacia {'la derecha' if f > 0 else 'la izquierda'}: la misma pelea, paso a paso, con lámina y sin ella", [i for i, (a, c) in enumerate(zip(con, sin)) if a != c][:3])
        # ---------- las poses ----------
        r = run(pg, "const c=carga().filter(q=>q>=0),v=[];foes=[Z(120)];const hp=foes[0].hp;for(let n=0;n<%d;n++){v.push([posePoder(),cards.length,foes[0].hp<hp]);paso();}return [c,v];" % (160 if h == "fiera" else 26))
        c = [q for i, q in enumerate(r[0]) if not i or q != r[0][i - 1]]; ok(c in ([0, 1], [0, 1, 2]), h + ": mientras carga prepara y después apunta, una sola vez", c)
        q = [w[0] for w in r[1]]; s = [x for i, x in enumerate(q) if not i or x != q[i - 1]]; ok(s == [2, 3, 4, 5, -1, 6, 7, -1] if h == "fiera" else [x for x in s if x >= 2] == [2, 3, 4, 5, 6, 7] and s[-1] == -1, h + ": anticipa, suelta, sigue y vuelve a la guardia, cada pose una vez" + (", y la recibe en el brazo" if h == "fiera" else ""), s)
        ok(next(w[0] for w in r[1] if w[1]) == 3, h + ": lo suelta la pose que suelta", r[1][:6])
        r = run(pg, "const o={};const g=(k,f)=>{run0();o[k+'0']=posePoder();const a={...p};f();o[k]=[posePoder(),mira().filter(q=>q[0]==='pose').length,mira().filter(q=>q[0]==='cuerpo').length];for(const q in p)if(!(q in a))delete p[q];Object.assign(p,a);};const run0=()=>{p.cool=p.attack=0;p.magic=0;cards=[];clearInput();press('hit');for(let i=0;i<45;i++)paso();};g('golpe',()=>{p.hurt=.2;});g('esquiva',()=>{p.dodge=5;});g('camina',()=>{p.moving=true;});return o;")
        ok(r["golpe"] == [-1, 0, 1] and r["esquiva"] == [-1, 0, 0 if h == "abuela" else 1] and r["camina"][:2] == [-1, 0] and all(r[k + "0"] == 1 for k in ("golpe", "esquiva", "camina")), h + ": al recibir un golpe, esquivar o caminar vuelve al dibujo normal en ese paso", r)      # La Abuela esquiva con su corrida, que sale de la hoja de caminar (B162)
        r = run(pg, "press('hit');const v=[];for(let i=0;i<110;i++){paso();const l=mira();v.push([l.filter(q=>q[0]==='pose').length,l.filter(q=>q[0]==='cuerpo').length,posePoder()>=0,!cards.length&&l.some(q=>/madeja|fajo|bonsai|carta/.test(q[0]))]);}return v;")
        ok(all((w[0], w[1]) == ((1, 0) if w[2] else (0, 1)) for w in r) and sum(w[2] for w in r) > 60, h + ": siempre hay un cuerpo, y uno solo", [w for w in r if w[0] + w[1] != 1][:3]); ok(not any(w[3] for w in r), h + ": lo que carga ya viene en sus manos: no se dibuja otro")

    # ---------- Rayos: de la mano, y por delante de lo que está más atrás ----------
    for h, l in (("eltono", ((588, 252), (577, 238))), ("falzate", ((586, 245), (574, 240)))):
        abre(pg, h); r = run(pg, "return [0,5,6,11].map(e=>Laminas.origen(hero.id,e));"); B = [[(x - 384) * 177 / 440, (y - 600) * 177 / 440 + 4] for x, y in l]
        ok(all(abs(a - c) < .01 for u, w in zip(r, [B[0], B[0], B[1], B[1]]) for a, c in zip(u, w)), h + ": el rayo parte donde el ilustrador midió la mano", r)
        for i, (x, y) in enumerate(B):
            X, Y, w, a, x0, y0 = P[h][3 + i]; px, py = X + (x - x0) * 2.17, Y + (y - 4 - y0) * 2.17; m = HOJAS[h].crop((int(px - 9), int(py - 9), int(px + 9), int(py + 9))).getchannel("A").getbbox(); ok(m is not None, h + f": y ahí hay una mano dibujada, pose {4 + i}", [px, py])
        for f in (1, -1):
            r = run(pg, "p.face=%d;carga();for(let i=0;i<9&&!cards.length;i++)paso();const M=[],o=Path2D.prototype.moveTo;Path2D.prototype.moveTo=function(x,y){if(!this.de){this.de=[x,y];}return o.call(this,x,y);};const e=[];const S=ctx.stroke;let n=0;ctx.stroke=function(q){if(q instanceof Path2D&&['#fffbff','#f4fff6'].includes(ctx.strokeStyle)){const m=ctx.getTransform();e.push(['rayo',m.a>0]);M.push(q.de);}return S.apply(this,arguments);};const D=ctx.drawImage;ctx.drawImage=function(...a){if(a[0]===lamina.cuerpo)e.push('quien');else if(a[0]===Estatua.hoja||a[0]?.src?.includes?.('estatua'))e.push('estatua');return D.apply(this,a);};cuadro();ctx.stroke=S;ctx.drawImage=D;Path2D.prototype.moveTo=o;return [e,M[0]];" % f, 2050); de = r[1]; r = r[0]
            ok([q for q in r if q != "estatua"] == ["quien", ["rayo", f > 0]] and "estatua" in r and r.index("estatua") < r.index("quien"), h + ": un solo rayo, después del cuerpo y de la estatua viviente", r)
            ok(abs(de[0] - B[0][0]) < .01 and abs(de[1] - B[0][1]) < .01, h + ": y el trazo parte en esa mano", [de, B[0]])
    r = run(pg, "carga();for(let i=0;i<9&&!cards.length;i++)paso();const a=cards[0].mano;lamina=null;return [a];"); abre(pg, "eltono"); r += run(pg, "const L=lamina;lamina=null;carga();for(let i=0;i<9&&!cards.length;i++)paso();const a=cards[0].mano;lamina=L;return [a];"); ok(r == [True, False], "si lo lanzó con el dibujo de antes, sale de donde salía", r)

    # ---------- Pedrito ----------
    abre(pg, "pedrito")
    for f in (1, -1):
        r = run(pg, "p.face=%d;carga();for(let i=0;i<9&&!cards.length;i++)paso();foes=[Z(173),Z(334)];cards[0].tope=173;const v=[];while(cards.length){const c=cards[0];v.push([c.age,Math.round((c.x-c.base)*c.dir),mira().filter(q=>q[0]==='carta'&&q[1]<4),bursts.filter(q=>q.tarot).length,foes.map(e=>e.hp).join()]);paso();}return v;" % f)
        ok(all(len(w[2]) == 3 and len({q[1] for q in w[2]}) == 3 and not any(q[4] for q in w[2]) for w in r), "tres cartas distintas de la mano al final, y ningún arcano al revés", r[0])
        ok(abs(r[0][2][-1][2] - 94) < 12 and r[0][2][-1][3] < -120, "salen de la palma", r[0][2]); ok(all(abs(max(q[2] for q in w[2]) - w[1]) <= 4 for w in r if w[0] >= 23), "y desde el paso 23 van donde va el proyectil de verdad", [(w[0], w[1], max(q[2] for q in w[2])) for w in r if w[0] >= 23][:4])
        ok(all(max(q[2] for q in w[2]) <= 173 for w in r if w[4] == "200,200") and any(w[4] == "152,200" for w in r) and r[-1][4] == "152,152", "ninguna pasa a quien todavía no toca", [w[4] for w in r][::12]); ok(max(w[3] for w in r) == 1, "una sola chispa por rival, la de la hoja", max(w[3] for w in r))
    r = run(pg, "foes=[Z(60)];castPower();const v=[];while(foes[0].hp===200){v.push(Math.max(...mira().filter(q=>q[0]==='carta'&&q[1]<4).map(q=>q[2])));advanceEffects();}return v;"); ok(r and max(r) <= 60, "a quemarropa tampoco: el abanico sale más corto", r)
    r = run(pg, "const v=[];for(let i=0;i<5;i++){cards=[];castPower();v.push(mira().filter(q=>q[0]==='carta'&&q[1]<4).map(q=>q[1]).sort().join());}return v;"); ok(len(set(r[:4])) == 4 and r[0] == r[4], "cada lanzamiento parte por otro arcano, y los cuatro se turnan", r)

    # ---------- Tatán ----------
    abre(pg, "tatan")
    r = run(pg, "p.face=-1;carga();const o=ctx.ellipse,v=[];for(let i=0;i<40;i++){paso();const l=mira();v.push([posePoder(),l.filter(q=>/fajo|billete|estrella/.test(q[0])&&q[4]).length,l.filter(q=>/fajo|billete|estrella/.test(q[0])).length]);}return v;"); ok(not any(w[1] for w in r) and sum(w[2] for w in r) > 200, "mirando a la izquierda ningún 18 se ve al revés", r[:4])
    r = run(pg, "const cabeza=(i)=>{const [x,y,w,h,x0,y0]=Laminas.T.tatan[i],[cx,cy]=Laminas.CORONILLA[i];return [cx,cy-4-y0,cx-x0,w/2.17];};const v=[],E=ctx.ellipse;press('hit');for(let i=0;i<110;i++){paso();let n=0;ctx.ellipse=function(...a){if(ctx.strokeStyle==='#fffbe0'||ctx.fillStyle==='#ffd84a')n++;return E.apply(this,a);};cuadro();v.push(n);}ctx.ellipse=E;return [Laminas.CORONILLA.map((q,i)=>cabeza(i)),[...new Set(v)]];")
    ok(len(r[1]) == 1, "la aureola es una sola, en la guardia, cargando y al soltar", r[1]); ok(all((-1 <= q[1] <= 14 or i == 5) and 0 < q[2] < q[3] for i, q in enumerate(r[0])), "y va sobre su cabeza en las ocho poses", r[0])
    ok(set(x for x in pg.pide if x.startswith(("pose-", "cartas-"))) == {f"pose-{q}-01.webp" for q in QUIENES} | {"cartas-01.webp"}, "se bajó cada lámina"); pg.close()

    pg = nueva("eltono"); ok([x for x in pg.pide if x.startswith(("pose-", "cartas-", "guitarrazo"))] == ["pose-eltono-01.webp"], "cada uno baja solo la suya", [x for x in pg.pide if "pose" in x])
    abre(pg, "lamami", False); pg.wait_for_timeout(200); ok(pg.evaluate("probe('lamina')") is None, "y quien no tiene lámina no se queda con la de otro"); pg.close()

    # ---------- movimiento reducido, y sin la lámina ----------
    pg = nueva("pedrito", reduced_motion="reduce"); r = run(pg, "const c=[...new Set(carga().filter(q=>q>=0))];for(let i=0;i<9&&!cards.length;i++)paso();const v=[];for(let i=0;i<20;i++){paso();v.push(mira().filter(q=>q[0]==='carta').map(q=>q[1]+':'+q[3]+':'+q[5]).join());}return [c,[...new Set(v)].length];"); ok(r[0] in ([0], [0, 2]) and r[1] == 1, "con movimiento reducido no cambia de pose al cargar, y las cartas van quietas en su línea", r); pg.close()
    pg = nueva("pedrito", re.compile(r"pose-|cartas-|poderes-02")); pg.wait_for_timeout(400)
    for h, n in (("pedrito", 48), ("tatan", 18), ("tiaevelyn", 30), ("eltono", 36), ("falzate", 36)):
        abre(pg, h, False); pg.wait_for_timeout(120); r = run(pg, "carga();for(let i=0;i<9&&!cards.length;i++)paso();foes=[Z(110)];cards=[];castPower();for(let i=0;i<16;i++){cuadro();advanceEffects();if(foes[0].hp<200)break;}cuadro();return [lamina,posePoder(),200-foes[0].hp];"); ok(r[0] is None and r[1] == -1 and r[2] == n, h + ": sin su lámina pelea igual, con el dibujo de antes", r)
    pg.close(); ok(not fallos, "sin errores", fallos[:3]); b.close()
ayuda.resumen("test-poses")
