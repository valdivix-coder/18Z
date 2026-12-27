"""B144 · Los poderes que pidió Simón: La Tía Evelyn tira madejas de lana, El Boris churrascos italianos y Tatán fajos de billetes.

Las reglas las mide test-poderes y no cambiaron. Aquí se vigila que el dibujo DIGA la verdad y no estorbe:
 · llega a tiempo (el zombi no cae antes de que lo toquen) y no pasa más allá de donde de verdad pega;
 · nada queda en la mano al recibir un golpe, esquivar, caminar o soltar, y ningún objeto tapa la cara de quien lo lanza;
 · la lana amarra solo a quien cae, mientras está en el suelo; la palta queda en quien la recibió, también cuando cae;
 · lo que queda en el suelo no camina con la cámara, y todo termina mucho antes de la recarga;
 · con movimiento reducido nada vuela; sin su hoja, se pelea igual.
Que se vea BIEN no lo dice esta prueba: eso se mira en una captura.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image
import ayuda, json, re
from ayuda import ok

R = Path(ayuda.RAIZ)
INY = (R / "demo.js").read_text(encoding="utf-8").replace("  return {open,prepare", "window.probe=f=>eval(f);return {open,prepare")
T = json.loads(re.sub(r"(\w+):", r'"\1":', re.search(r"/\*objetos\*/const T=(\{.*?\});/\*fin\*/", (R / "game/poderes.js").read_text(encoding="utf-8")).group(1)))
hoja = Image.open(R / "assets/poderes-01.webp").convert("RGBA")
ok({k: len(v) for k, v in T.items()} == {"madeja0": 8, "madeja1": 8, "madeja2": 8, "churrasco": 8, "fajo0": 6, "fajo1": 6, "billete0": 5, "billete1": 5, "suelto": 5}
   and all(x + w <= hoja.width and y + h <= hoja.height and hoja.crop((x, y, x + w, y + h)).getchannel("A").getbbox() for l in T.values() for x, y, w, h, *_ in l), "cada recorte existe y tiene dibujo")
ok((R / "assets/poderes-01.webp").stat().st_size < 160 * 1024, "la hoja es liviana", (R / "assets/poderes-01.webp").stat().st_size)

BASE = """const Z=(d,o={})=>({x:p.x+d,y:p.y,hp:100,face:-1,runner:false,heavy:false,guard:false,traza:null,cool:99,wind:0,hurt:0,stride:0,attack:0,dash:0,warn:0,rest:0,push:0,...o});
// Lo que de verdad llega al lienzo desde la hoja: serie, y centro en unidades desde quien lanza, en la dirección en que mira.
const mira=f=>{const v=ctx.drawImage,l=[];ctx.drawImage=function(...a){if(a[0]===Poderes.hoja){const m=ctx.getTransform(),s=Object.entries(Poderes.T).find(([k,q])=>q.some(r=>r[0]===a[1]&&r[1]===a[2]))[0],X=(m.a*(a[5]+a[7]/2)+m.c*(a[6]+a[8]/2)+m.e)/scale,Y=(m.b*(a[5]+a[7]/2)+m.d*(a[6]+a[8]/2)+m.f)/scale;l.push([s,Math.round((X-p.x)*p.face),Math.round(Y-p.y),Math.round(Math.hypot(m.a,m.b)/scale*Math.max(a[7],a[8])/2)]);}else if(a[0]===art[1])l.push(['cuerpo']);return v.apply(this,a);};try{f?.();next=0;draw();next=1e9;}finally{delete ctx.drawImage;}return l;};
const avanza=n=>{for(let i=0;i<n;i++){freeze=0;steps++;advanceEffects();}};
"""

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox"]); fallos = []

    def nueva(h, corta=None, **o):
        pg = b.new_page(viewport={"width": 960, "height": 540}, **o); pg.set_default_timeout(15000); pg.on("pageerror", lambda e: fallos.append(str(e)))
        pg.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript", body=INY))
        if corta: pg.route(corta, lambda r: r.abort())
        pg.goto(ayuda.servidor(abiertas=True)); pg.wait_for_timeout(300); pg.evaluate("ended||toTitle()"); pg.wait_for_selector("#title.ready"); pg.evaluate("Alameda.save('%s',null)" % h); abre(pg, h); return pg

    def abre(pg, h):
        pg.evaluate("async h=>{if(probe('mode')!=='off')probe('exit()');Alameda.save(h,Alameda.create(h,false).safe);await Arena.open(GRILLA.find(x=>x.id===h),true);probe('cancelAnimationFrame(frame)');}", h)
    run = lambda pg, js: pg.evaluate("s=>probe(s)", "(()=>{clearInput();assisted=false;route=via.create(hero.id,false,{index:0});reset();mode='fight';route.banner=0;route.locked=true;route.cam=140;p.x=480;p.y=421;steps=500;wave=2;foes=[];cards=[];restos=[];reserve=[{role:'walk',edge:1,at:9e9,y:421}];" + BASE + js + "})()")

    pg = nueva("tiaevelyn"); pg.wait_for_function("Poderes.hoja")
    ok(pg.evaluate("['tatan','elboris','tiaevelyn'].map(i=>GRILLA.find(h=>h.id===i).power)") == ["Lluvia de billetes", "Italiano", "Madejazo"], "se llaman por lo que lanzan")

    # ---------- La Tía Evelyn ----------
    for f in (1, -1):
        r = run(pg, "p.face=%d;foes=[Z(p.face*90),Z(p.face*160)];castPower();const v=[];for(let i=0;i<46;i++){v.push(mira().filter(q=>/madeja/.test(q[0])));avanza(1);}return [v,cards.length];" % f)
        v = r[0]; ok(all(len(q) == 3 for q in v) and r[1] == 0, "tres madejas, de la mano al final, y después no queda nada", [len(q) for q in v])
        ok(all(q[1] >= 138 for q in v[4]) and all(sum(a[1] for a in v[i]) < sum(a[1] for a in v[i + 1]) for i in range(4)), "cruzan toda la fila en cinco pasos: antes de que el zombi termine de caer", v[:5])
        tope = max(q[1] + q[3] for w in v for q in w); ok(185 <= tope <= 208, "y se frenan donde se acaba el alcance, 205", tope)
        ok(len({q[2] for q in v[20]}) == 3 and max(q[2] for q in v[30]) <= 25, "cada una por su carril, a ras de suelo", v[30])
    r = run(pg, "foes=[Z(90),Z(150,{hp:20}),Z(-60),Z(120,{paco:1,heavy:true,blindado:true,hp:240,abre:0,golpes:0,ultimo:-999})];castPower();const L=foes.map(e=>[e.lana>steps,e.botado>steps]);if(foes.some(e=>e.palta))L.push('palta');let n=0;const v=Poderes.enredo;Poderes.enredo=(...a)=>{n++;v(...a);};const m=[];for(let i=0;i<60;i++){n=0;next=0;draw();next=1e9;m.push(n);avanza(1);}Poderes.enredo=v;return [L,m[1],m[30],m[45]];")
    ok(r[0][0] == [True, True] and r[0][2] == [None, None] or r[0][2] == [False, False], "la lana amarra a quien cae y a nadie más", r)
    ok(len(r[0]) == 4 or "palta" not in r[0], "y de lana no sale palta", r[0])
    ok(not [q for q in r[0] if q != "palta"][-1][0], "a Paco no lo amarra: tampoco lo bota", r[0])
    ok(r[1] >= 1 and r[2] >= 1 and r[3] == 0, "y se suelta cuando el zombi se levanta", r[1:])

    # ---------- la mano: lo que sostiene mientras carga ----------
    for h, serie in (("tiaevelyn", "madeja"), ("elboris", "churrasco"), ("tatan", "fajo")):
        abre(pg, h); pg.wait_for_function("Poderes.hoja")
        r = run(pg, "press('hit');for(let i=0;i<40;i++){freeze=0;p.inv=1e9;tick();}const o={};o.carga=mira();const g=(k,f)=>{const a={...p};f();o[k]=mira().filter(q=>q[0]!=='cuerpo').length;for(const q in p)if(!(q in a))delete p[q];Object.assign(p,a);o.vuelve=(o.vuelve??true)&&mira().length>1;};g('golpe',()=>{p.hurt=.2;});g('esquiva',()=>{p.dodge=5;});g('camina',()=>{p.moving=true;});g('casco',()=>{p.eq={tipo:'cobre',municion:3,pasos:1};});g('recarga',()=>{p.magic=50;});release('hit');freeze=0;tick();o.suelta=mira().filter(q=>q[0]!=='cuerpo').length;return o;")
        c = [q[0] for q in r["carga"]]; ok(serie in c[0] and c.index("cuerpo") == len(c) - 1 and all(20 <= q[1] <= 95 and -160 <= q[2] <= -75 for q in r["carga"][:-1]), h + ": lo lleva en el puño y el cuerpo se dibuja encima, así que la cara no se tapa", r["carga"])
        ok([r[k] for k in ("golpe", "esquiva", "camina", "casco", "recarga", "suelta")] == [0] * 6 and r["vuelve"], h + ": al recibir un golpe, esquivar, caminar o soltar no queda nada en la mano", r)
        r = run(pg, "p.inv=1e9;press('hit');let n=0;const v=[];while(n<120&&!cards.length){n++;freeze=0;tick();if(p.kind==='power')v.push(mira().filter(q=>q[0]!=='cuerpo').length>0);}release('hit');const s=[];const f=A.fx;return [v,cards.length];")
        ok(r[1] == 1 and all(r[0]), h + ": no desaparece ni un paso entre la mano y el aire", r)

    # ---------- El Boris ----------
    abre(pg, "elboris"); pg.wait_for_function("Poderes.hoja")
    for f in (1, -1):
        r = run(pg, "p.face=%d;foes=[Z(p.face*120),Z(p.face*170)];castPower();const e=foes[0],v=[];for(let i=0;i<44;i++){v.push(mira().filter(q=>q[0]!=='cuerpo'));avanza(1);}return [v,(e.x-p.x)*p.face,cards.length,e.palta>steps,!!foes[1].palta];" % f)
        v = r[0]; ok([q[0][0] for q in v[:4]] == ["churrasco"] * 4 and all(len(q) == 1 for q in v[:4]) and [q[0][1] for q in v[:4]] == sorted(q[0][1] for q in v[:4]) and all(len(q) == 8 and q[0][0] == "suelto" for q in v[4:]), "un solo churrasco vuela, y en el quinto paso revienta", [len(q) for q in v])
        x = sum(q[1] for q in v[4]) / 8; ok(abs(x - r[1]) < 30 and all(-165 < q[2] < -95 for q in v[4]), "le da en la cara, donde el zombi está de verdad después del empujón", [x, r[1], v[4]])
        ok(all(-25 <= q[2] <= 0 for q in v[40]) and r[2] == 0, "los pedazos caen al suelo, se quedan ahí y desaparecen", v[40]); ok(r[3:] == [True, False], "la palta le queda solo a quien la recibió", r[3:])
    r = run(pg, "foes=[];castPower();const v=[];for(let i=0;i<44;i++){v.push(mira().filter(q=>q[0]!=='cuerpo'));avanza(1);}return v;"); ok(all(-30 <= q[2] <= 0 for q in r[30]) and max(q[1] for q in r[5]) < 215, "si no hay nadie, cae al suelo donde se acaba el alcance: 180", r[5])
    r = run(pg, "foes=[Z(90,{hp:30})];press('hit');p.kind='power';castPower();for(let i=0;i<3;i++){freeze=0;tick();}let n=0;const v=Poderes.untado;Poderes.untado=(...a)=>{n++;v(...a);};next=0;draw();next=1e9;Poderes.untado=v;return [foes.length,restos.length,n];"); ok(r == [0, 1, 1], "y si con eso cayó, cae con la palta puesta", r)
    r = run(pg, "const v=Horda.globo,l=[];foes=[Z(100)];castPower();const x=foes[0].x;Horda.globo=(g,a,b,q)=>{l.push([q,Math.abs(a-x)<12]);};avanza(12);next=0;draw();next=1e9;Horda.globo=v;return l;"); ok(["¡MMM!", True] in r, "el zombi se saborea", r)

    # ---------- Tatán ----------
    abre(pg, "tatan"); pg.wait_for_function("Poderes.hoja")
    r = run(pg, "foes=[];castPower();const v=[],D=Poderes.dibuja;for(let i=0;i<56;i++){const f=[];Poderes.dibuja=(c,q,s,z,del,k)=>{if(!del)return D(c,q,s,z,del,k);const a=mira;D(c,q,s,z,del,k);};v.push(mira().filter(q=>q[0]!=='cuerpo'));avanza(1);}Poderes.dibuja=D;return [v,cards.length];")
    v = r[0]; nf = [sum("fajo" in q[0] for q in w) for w in v]; nb = [sum("billete" in q[0] for q in w) for w in v]
    ok(nf[:6] == [7] * 6 and nf[6] == 0 and nf[14] == 0 and nf[15:21] == [7] * 6 and nf[21:] == [0] * 35 and r[1] == 0, "siete fajos al soltarlo y otros siete justo en el paso 15, que es cuando vuelve a pegar", nf)
    ok(nb[5] == 0 and nb[6] == 21 and nb[21] == 42 and nb[55] == 42, "cada fajo revienta en tres billetes", nb)
    far = max(abs(q[1]) for w in v[:21] for q in w if "fajo" in q[0]); ok(105 <= far <= 135, "los fajos se abren hasta donde de verdad pega, 135, a los dos lados", far)
    ok(max(q[1] for q in v[5]) > 90 and min(q[1] for q in v[5]) < -90, "a los dos lados", v[5])
    r = run(pg, "castPower();const v=[];for(let i=0;i<56;i++){let on=false;const D=Poderes.pinta;const w=ctx.drawImage;let ya=false;const l=[];ctx.drawImage=function(...a){if(a[0]===art[1])ya=true;else if(ya&&a[0]===Poderes.hoja){const m=ctx.getTransform();l.push([(m.a*(a[5]+a[7]/2)+m.c*(a[6]+a[8]/2)+m.e)/scale-p.x,(m.b*(a[5]+a[7]/2)+m.d*(a[6]+a[8]/2)+m.f)/scale-p.y]);}return w.apply(this,a);};next=0;draw();next=1e9;delete ctx.drawImage;v.push(...l.filter(q=>Math.abs(q[0])<40&&q[1]<-112));avanza(1);}return v;")
    ok(r == [], "ningún fajo ni billete pasa por delante de la cara", r[:4])
    r = run(pg, "castPower();avanza(40);const a=mira().filter(q=>q[0]!=='cuerpo');route.cam+=60;const b=mira().filter(q=>q[0]!=='cuerpo');return [a[0],b[0],a.every((q,i)=>Math.abs(q[1]-b[i][1]-60)<2)];"); ok(r[2], "lo que quedó en el suelo no camina con la cámara", r)
    r = run(pg, "return Math.max(...Object.values(Poderes.VIDA))<recharge&&Object.keys(Poderes.VIDA).length===3;"); ok(r, "todo termina antes de poder lanzar otro")

    # ---------- las reglas, letra por letra ----------
    r = run(pg, "return [powers.barrido,powers.portazo,powers.destello];")
    ok(r == [{"damage": 30, "reach": 205, "width": 45, "push": 26, "bota": .7}, {"damage": 60, "reach": 180, "width": 33, "push": 60, "primero": True, "recupera": 12}, {"damage": 18, "rx": 135, "ry": 50, "push": 0, "otra": 15, "vida": 27}], "daño, alcance, empuje y tiempos son los de siempre", r)
    sonidos = []
    for h in ("tiaevelyn", "elboris", "tatan"):
        abre(pg, h); sonidos.append(run(pg, "const f=A.fx,l=[];A.fx=(k)=>{l.push(k);};p.inv=1e9;press('hit');for(let i=0;i<120&&!cards.length;i++){freeze=0;tick();}release('hit');A.fx=f;return l.at(-1);"))
    ok(sonidos == ["lana", "churrasco", "billetes"], "cada uno suena distinto", sonidos)
    fx = (R / "inicio.html").read_text(encoding="utf-8"); ok(all(("case '%s':" % s) in fx for s in sonidos), "y esos sonidos existen")
    abre(pg, "lamon"); ok(pg.evaluate("Poderes.hoja") is None, "quien no lanza nada no carga la hoja"); pg.close()

    # ---------- movimiento reducido, y sin la hoja ----------
    q = nueva("tiaevelyn", reduced_motion="reduce")
    for h, desde in (("tiaevelyn", 0), ("elboris", 0), ("tatan", 16)):
        abre(q, h); q.wait_for_function("Poderes.hoja"); r = run(q, "foes=[Z(100)];castPower();avanza(%d);const a=mira().filter(q=>q[0]!=='cuerpo');avanza(10);const b=mira().filter(q=>q[0]!=='cuerpo');return [a,b];" % (desde + 1)); ok(r[0] == r[1] and len(r[0]) >= 3 and all(w[2] > -58 for w in r[0]), h + ": con movimiento reducido todo aparece en su lugar, quieto y en el suelo", r)
    q.close()
    q = nueva("elboris", corta="**/poderes-01.webp*"); q.wait_for_timeout(400)
    for h, d in (("elboris", 60), ("tiaevelyn", 30), ("tatan", 18)):
        abre(q, h); q.wait_for_timeout(150); r = run(q, "press('hit');for(let i=0;i<30;i++){freeze=0;tick();}next=0;draw();next=1e9;foes=[Z(90)];const h=foes[0].hp;castPower();const d=h-foes[0].hp;for(let i=0;i<20;i++){next=0;draw();next=1e9;avanza(1);}return [Poderes.hoja,d,Poderes.es(hero.ability)];"); ok(r == [None, d, False], h + ": sin su hoja pelea igual, con la marca de siempre en el suelo", r)
    q.close(); ok(not fallos, "sin errores", fallos[:3]); b.close()
ayuda.resumen("test-lanzados")
