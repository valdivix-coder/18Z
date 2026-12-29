"""B144 · Los poderes que pidió Simón: La Tía Evelyn tira madejas de lana y Tatán fajos de billetes. B145: El Boris lanza un bonsái de ciprés en vez de churrascos.

Las reglas las mide test-poderes y no cambiaron. Aquí se vigila que el dibujo DIGA la verdad y no estorbe:
 · llega a tiempo (el zombi no cae antes de que lo toquen) y no pasa más allá de donde de verdad pega;
 · nada queda en la mano al recibir un golpe, esquivar, caminar o soltar, y ningún objeto tapa la cara de quien lo lanza;
 · la lana amarra solo a quien cae, mientras está en el suelo; el árbol crece donde está el zombi, y si lo vence lo deja arriba y después cae;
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
hoja = Image.open(R / "assets/poderes-02.webp").convert("RGBA")
ok({k: len(v) for k, v in T.items()} == {"madeja0": 8, "madeja1": 8, "madeja2": 8, "bonsai": 8, "hebra0": 1, "hebra1": 1, "hebra2": 1, "enredo": 3, "fajo0": 2, "fajo1": 2, "billete0": 2, "billete1": 1, "estrella": 1, "pedazo": 4, "arbol": 2}
   and all(x + w <= hoja.width and y + h <= hoja.height and hoja.crop((x, y, x + w, y + h)).getchannel("A").getbbox() for l in T.values() for x, y, w, h, *_ in l), "cada recorte existe y tiene dibujo")
ok((R / "assets/poderes-02.webp").stat().st_size < 300 * 1024, "la hoja es liviana", (R / "assets/poderes-02.webp").stat().st_size)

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
    ok(pg.evaluate("['tatan','elboris','tiaevelyn'].map(i=>GRILLA.find(h=>h.id===i).power)") == ["Lluvia de billetes", "Arbolito", "Lanitas"], "se llaman por lo que lanzan")

    # ---------- La Tía Evelyn ----------
    for f in (1, -1):
        r = run(pg, "p.face=%d;foes=[Z(p.face*90),Z(p.face*160)];castPower();const v=[];for(let i=0;i<46;i++){v.push(mira().filter(q=>/madeja/.test(q[0])));avanza(1);}return [v,cards.length];" % f)
        v = r[0]; ok(all(len(q) == 3 for q in v) and r[1] == 0, "tres madejas, de la mano al final, y después no queda nada", [len(q) for q in v])
        ok(all(q[1] >= 138 for q in v[4]) and all(sum(a[1] for a in v[i]) < sum(a[1] for a in v[i + 1]) for i in range(4)), "cruzan toda la fila en cinco pasos: antes de que el zombi termine de caer", v[:5])
        tope = max(q[1] + q[3] for w in v for q in w); ok(185 <= tope <= 208, "y se frenan donde se acaba el alcance, 205", tope)
        ok(len({q[2] for q in v[20]}) == 3 and max(q[2] for q in v[30]) <= 25, "cada una por su carril, a ras de suelo", v[30])
    r = run(pg, "foes=[Z(90),Z(150,{hp:20}),Z(-60),Z(120,{paco:1,heavy:true,blindado:true,hp:240,abre:0,golpes:0,ultimo:-999})];castPower();const L=foes.map(e=>[e.lana>steps,e.botado>steps]);if(foes.some(e=>e.arbol!=null))L.push('arbol');let n=0;const v=Poderes.enredo;Poderes.enredo=(...a)=>{n++;v(...a);};const m=[];for(let i=0;i<60;i++){n=0;next=0;draw();next=1e9;m.push(n);avanza(1);}Poderes.enredo=v;return [L,m[1],m[30],m[45]];")
    ok(r[0][0] == [True, True] and r[0][2] == [None, None] or r[0][2] == [False, False], "la lana amarra a quien cae y a nadie más", r)
    ok("arbol" not in r[0], "y de lana no sale un árbol", r[0])
    ok(not [q for q in r[0] if q != "arbol"][-1][0], "a Paco no lo amarra: tampoco lo bota", r[0])
    ok(r[1] >= 1 and r[2] >= 1 and r[3] == 0, "y se suelta cuando el zombi se levanta", r[1:])

    # ---------- la mano: lo que sostiene mientras carga, si todavía no llega su lámina (con ella, lo trae dibujado: test-poses) ----------
    for h, serie in (("tiaevelyn", "madeja"), ("elboris", "bonsai"), ("tatan", "fajo")):
        abre(pg, h); pg.wait_for_function("Poderes.hoja")
        r = run(pg, "lamina=null;press('hit');for(let i=0;i<40;i++){freeze=0;p.inv=1e9;tick();}const o={};o.carga=mira();const g=(k,f)=>{const a={...p};f();o[k]=mira().filter(q=>q[0]!=='cuerpo').length;for(const q in p)if(!(q in a))delete p[q];Object.assign(p,a);o.vuelve=(o.vuelve??true)&&mira().length>1;};g('golpe',()=>{p.hurt=.2;});g('esquiva',()=>{p.dodge=5;});g('camina',()=>{p.moving=true;});g('casco',()=>{p.eq={tipo:'cobre',municion:3,pasos:1};});g('recarga',()=>{p.magic=50;});release('hit');freeze=0;tick();o.suelta=mira().filter(q=>q[0]!=='cuerpo').length;return o;")
        c = [q[0] for q in r["carga"]]; ok(serie in c[0] and c.index("cuerpo") == len(c) - 1 and all(20 <= q[1] <= 95 and -160 <= q[2] <= -75 for q in r["carga"][:-1]), h + ": lo lleva en el puño y el cuerpo se dibuja encima, así que la cara no se tapa", r["carga"])
        ok([r[k] for k in ("golpe", "esquiva", "camina", "casco", "recarga", "suelta")] == [0] * 6 and r["vuelve"], h + ": al recibir un golpe, esquivar, caminar o soltar no queda nada en la mano", r)
        r = run(pg, "lamina=null;p.inv=1e9;press('hit');let n=0;const v=[];while(n<120&&!cards.length){n++;freeze=0;tick();if(p.kind==='power')v.push(mira().filter(q=>q[0]!=='cuerpo').length>0);}release('hit');const s=[];const f=A.fx;return [v,cards.length];")
        ok(r[1] == 1 and all(r[0]), h + ": no desaparece ni un paso entre la mano y el aire", r)

    # ---------- El Boris ----------
    abre(pg, "elboris"); pg.wait_for_function("Poderes.hoja")
    NADA = ".filter(q=>q[0]!=='cuerpo')"
    for f in (1, -1):
        r = run(pg, "p.face=%d;foes=[Z(p.face*180),Z(p.face*240)];const e=foes[0];castPower();const c=cards[0],n=c.llega,v=[],h=[];for(let i=0;i<Poderes.VIDA.arbol+2;i++){v.push(mira()%s);h.push(e.hp);avanza(1);}return [v,h,n,cards.length,foes[1].hp];" % (f, NADA))
        v, h, n = r[:3]; vuela = [[q for q in w if q[0] == "bonsai"] for w in v]
        ok(all(len(q) == 1 for q in vuela[:n]) and not any(vuela[n:]) and [q[0][1] for q in vuela[:n]] == sorted(q[0][1] for q in vuela[:n]) and 120 < vuela[n - 1][0][1] < 200, "un solo bonsái cruza el aire, siempre hacia adelante, y desaparece al tocar", [n, vuela[: n + 1]])
        ok(h[:n] == [100] * n and h[n] == 40 and r[4] == 100, "el daño entra en el mismo paso en que toca, y solo al primero", [n, h[: n + 2], r[4]])
        a = [[q for q in w if q[0] == "arbol"] for w in v]; ok(not any(a[:n]) and all(len(q) >= 1 for q in a[n : n + 100]) and abs(a[n + 40][0][1] - 180) < 45 and r[3] == 0, "ahí mismo crece el árbol, se queda un rato y se va", [a[n], a[n + 40], r[3]])
        ok(max(q[2] for w in v[n + 40 : n + 90] for q in w if q[0] == "pedazo") <= 14 and sum(q[0] == "pedazo" for q in v[n + 40]) == 7, "los cascos del macetero caen y quedan en el suelo", v[n + 40])
    r = [run(pg, "p.face=%d;const e=Z(p.face*140);foes=[e];castPower();const x=e.x,n=cards[0].llega;for(let i=0;i<n+1;i++)avanza(1);return [100-e.hp,e.push,e.x-x];" % f) for f in (1, -1)]
    ok(r == [[60, 0, 0]] * 2, "le cae encima: 60 de daño y se queda en su sitio, sin empujón, mirando a los dos lados", r)
    r = run(pg, "foes=[];castPower();const c=cards[0],v=[];for(let i=0;i<40;i++){v.push(mira()%s);avanza(1);}return [v,c.llega,c.X-piso()-p.x,!!c.victima];" % NADA)
    ok(r[1] <= 7 and abs(r[2] - 300) < 3 and not r[3] and all(q[1] <= 330 for w in r[0] for q in w if q[0] == "bonsai"), "sin nadie enfrente crece donde se acaba el alcance: 300", [r[1], r[2]])
    SUBE = "foes=[Z(120,{hp:30})];p.kind='power';castPower();const n=cards[0].llega,y=[];for(let i=0;i<n;i++){freeze=0;tick();}const w=Poderes.altura;let alto=null;Poderes.altura=(...a)=>alto=w(...a);const v=Horda.globo,g=[];Horda.globo=(c,a,b,q)=>{g.push(q);};for(let i=0;i<90;i++){alto=null;next=0;draw();next=1e9;y.push(alto==null?null:Math.round(alto));freeze=0;tick();}Poderes.altura=w;Horda.globo=v;return [foes.length,kills,y,g.includes('¡QUÉ VISTA!'),restos.length];"
    r = run(pg, SUBE); y = r[2]
    ok(r[0] == 0 and r[1] == 1 and y[0] < 40 and all(90 <= q <= 125 for q in y[14:48]) and 0 in y[60:72] and r[3], "a quien vence lo sube al árbol, se queda mirando la vista y después cae", r)
    r = run(pg, "foes=[Z(140,{hp:30})];castPower();const c=cards[0];for(let i=0;i<c.llega+30;i++){freeze=0;tick();}const v=ctx.drawImage,l=[];const t=ctx.fillText,L=[];ctx.fillText=function(a,...b){L.push(a);return t.call(this,a,...b);};ctx.drawImage=function(...a){if(a[0]===Poderes.hoja){const q=Poderes.T.arbol.findIndex(r=>r[0]===a[1]&&r[1]===a[2]);if(q>=0)l.push('arbol'+q);}else if(l.length===1&&a[0]!==Poderes.hoja)l.push('zombi');return v.apply(this,a);};next=0;draw();next=1e9;delete ctx.drawImage;delete ctx.fillText;return [l,L.includes('NO')&&L.includes('SUBIR')];")
    ok(r[0][0] == "arbol0" and "zombi" in r[0] and r[0][-1] == "arbol1" and r[1], "el tronco va detrás del zombi y una rama por delante; y el letrero dice NO SUBIR", r)
    r = run(pg, "foes=[Z(120,{hp:30})];castPower();const c=cards[0];for(let i=0;i<c.llega+20;i++){freeze=0;tick();}const a=c.X-piso();route.cam+=60;const b=c.X-piso();return [Math.round(a-b),restos[0]?Math.round(restos[0].x-c.X):null];"); ok(r[0] == 60 and abs(r[1]) < 6, "el árbol y quien quedó arriba no caminan con la cámara", r)

    # ---------- Tatán ----------
    abre(pg, "tatan"); pg.wait_for_function("Poderes.hoja")
    r = run(pg, "foes=[];castPower();const v=[],D=Poderes.dibuja;for(let i=0;i<56;i++){const f=[];Poderes.dibuja=(c,q,s,z,del,k)=>{if(!del)return D(c,q,s,z,del,k);const a=mira;D(c,q,s,z,del,k);};v.push(mira().filter(q=>q[0]!=='cuerpo'));avanza(1);}Poderes.dibuja=D;return [v,cards.length];")
    v = r[0]; nf = [sum("fajo" in q[0] for q in w) for w in v]; nb = [sum("billete" in q[0] for q in w) for w in v]
    ok(nf[:6] == [7] * 6 and nf[6] == 0 and nf[14] == 0 and nf[15:21] == [7] * 6 and nf[21:] == [0] * 35 and r[1] == 0, "siete fajos al soltarlo y otros siete justo en el paso 15, que es cuando vuelve a pegar", nf)
    ok(nb[7] == 0 and nb[8] == 21 and nb[23] == 42 and nb[55] == 42 and [sum(q[0] == "estrella" for q in w) for w in v][5:9] == [0, 7, 7, 7], "cada fajo revienta en una estrella y suelta tres billetes", nb)
    far = max(abs(q[1]) for w in v[:21] for q in w if "fajo" in q[0]); ok(105 <= far <= 135, "los fajos se abren hasta donde de verdad pega, 135, a los dos lados", far)
    ok(max(q[1] for q in v[5]) > 90 and min(q[1] for q in v[5]) < -90, "a los dos lados", v[5])
    r = run(pg, "castPower();const v=[];for(let i=0;i<56;i++){let on=false;const D=Poderes.pinta;const w=ctx.drawImage;let ya=false;const l=[];ctx.drawImage=function(...a){if(a[0]===art[1])ya=true;else if(ya&&a[0]===Poderes.hoja){const m=ctx.getTransform();l.push([(m.a*(a[5]+a[7]/2)+m.c*(a[6]+a[8]/2)+m.e)/scale-p.x,(m.b*(a[5]+a[7]/2)+m.d*(a[6]+a[8]/2)+m.f)/scale-p.y]);}return w.apply(this,a);};next=0;draw();next=1e9;delete ctx.drawImage;v.push(...l.filter(q=>Math.abs(q[0])<40&&q[1]<-112));avanza(1);}return v;")
    ok(r == [], "ningún fajo ni billete pasa por delante de la cara", r[:4])
    r = run(pg, "castPower();avanza(40);const a=mira().filter(q=>q[0]!=='cuerpo');route.cam+=60;const b=mira().filter(q=>q[0]!=='cuerpo');return [a[0],b[0],a.every((q,i)=>Math.abs(q[1]-b[i][1]-60)<2)];"); ok(r[2], "lo que quedó en el suelo no camina con la cámara", r)
    r = run(pg, "return Math.max(...Object.values(Poderes.VIDA))<recharge&&Object.keys(Poderes.VIDA).length===3;"); ok(r, "todo termina antes de poder lanzar otro")

    # ---------- las reglas, letra por letra ----------
    r = run(pg, "return [powers.barrido,powers.arbol,powers.destello];")
    ok(r == [{"damage": 30, "reach": 205, "width": 45, "push": 26, "bota": .7}, {"damage": 60, "reach": 300, "width": 33, "push": 0, "primero": True, "recupera": 12, "vuelo": 46}, {"damage": 18, "rx": 135, "ry": 50, "push": 0, "otra": 15, "vida": 27}], "daño, alcance, empuje y tiempos son los de siempre", r)
    sonidos = []
    for h in ("tiaevelyn", "elboris", "tatan"):
        abre(pg, h); sonidos.append(run(pg, "const f=A.fx,l=[];A.fx=(k)=>{l.push(k);};p.inv=1e9;press('hit');for(let i=0;i<120&&!cards.length;i++){freeze=0;tick();}release('hit');A.fx=f;return l.at(-1);"))
    ok(sonidos == ["lana", "arbolito", "billetes"], "cada uno suena distinto", sonidos)
    fx = (R / "inicio.html").read_text(encoding="utf-8"); ok(all(("case '%s':" % s) in fx for s in sonidos), "y esos sonidos existen")
    abre(pg, "lamon"); ok(pg.evaluate("Poderes.hoja") is None, "quien no lanza nada no carga la hoja"); pg.close()

    # ---------- movimiento reducido, y sin la hoja ----------
    q = nueva("tiaevelyn", reduced_motion="reduce")
    for h, desde in (("tiaevelyn", 0), ("elboris", 6), ("tatan", 16)):
        abre(q, h); q.wait_for_function("Poderes.hoja"); r = run(q, "foes=[Z(100)];castPower();avanza(%d);const N=q=>q[0]!=='cuerpo'&&q[0]!=='enredo',a=mira().filter(N);avanza(10);const b=mira().filter(N);return [a,b];" % (desde + 1)); ok(r[0] == r[1] and len(r[0]) >= 3 and all(w[2] > -58 or w[0] == "arbol" for w in r[0]), h + ": con movimiento reducido todo aparece en su lugar, quieto y en el suelo", r)
    q.close()
    q = nueva("elboris", corta="**/poderes-02.webp*"); q.wait_for_timeout(400)
    for h, d in (("elboris", 60), ("tiaevelyn", 30), ("tatan", 18)):
        abre(q, h); q.wait_for_timeout(150); r = run(q, "press('hit');for(let i=0;i<30;i++){freeze=0;tick();}next=0;draw();next=1e9;foes=[Z(90)];const h=foes[0].hp;castPower();avanza(cards.at(-1).llega||0);const d=h-foes[0].hp;for(let i=0;i<20;i++){next=0;draw();next=1e9;avanza(1);}return [Poderes.hoja,d,Poderes.es(hero.ability)];"); ok(r == [None, d, False], h + ": sin su hoja pelea igual, con la marca de siempre en el suelo", r)
    q.close(); ok(not fallos, "sin errores", fallos[:3]); b.close()
ayuda.resumen("test-lanzados")
