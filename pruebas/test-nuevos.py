"""B146 · Los cuatro poderes que vienen (game/nuevos.js): se prueban en PRUEBAS con cuerpo prestado, y nadie los puede elegir en el juego.

Los números son los del encargo nº 6: aquí se mide que el motor haga exactamente eso, a los dos lados, y que quien no fue tocado no reciba nada."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import ayuda
from ayuda import ok
from PIL import Image
from playwright.sync_api import sync_playwright
R = Path(ayuda.RAIZ)
INY = (R / "demo.js").read_text(encoding="utf-8").replace("  return {open,prepare", "window.probe=f=>eval(f);return {open,prepare")
Z = "const Z=(d,o={})=>({x:p.x+d,y:p.y,hp:200,face:-1,runner:false,heavy:false,guard:false,traza:null,cool:0,wind:0,hurt:0,stride:0,attack:0,dash:0,warn:0,rest:0,push:0,...o});"
# Se quedan donde están: solo corre el poder. Devuelve cuánto se le quitó a cada uno, paso a paso.
CORRE = Z + "const corre=(n,cada)=>{for(let i=0;i<n;i++){steps++;advanceEffects();cada?.(i);}};const quita=()=>foes.map(e=>200-e.hp);cards=[];steps=1000;freeze=0;"
im = Image.open(R / "assets/nuevos-01.webp"); ok((R / "assets/nuevos-01.webp").stat().st_size < 90_000 and im.mode == "RGBA" and all((R / f"assets/nuevo-{i}.webp").stat().st_size < 20_000 for i in ("papito", "abuela", "fiera")), "los dibujos son livianos y recortados")

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox"]); fallos = []
    def nueva(lab=False, red=False):
        c = b.new_context(viewport={"width": 844, "height": 390}, has_touch=True, is_mobile=True, reduced_motion="reduce" if red else "no-preference"); pg = c.new_page(); pg.set_default_timeout(15000); pg.on("pageerror", lambda e: fallos.append(str(e)))
        pg.add_init_script(ayuda.SIN_AVISO); pg.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript", body=INY)); pg.goto(ayuda.servidor(abiertas=not lab) + ("?niveles=1" if lab else "")); pg.wait_for_function("window.Arena"); pg.evaluate("ended||toTitle(true)"); pg.wait_for_selector("#title.ready"); return pg
    def abre(pg, quien):
        pg.evaluate("async id=>{if(probe('mode')!=='off')probe('exit()');const h=GRILLA.find(x=>x.id===id)||Nuevos.prestado(id,GRILLA);Alameda.save(h.id,null);await Arena.open(h,'alameda');probe('cancelAnimationFrame(frame)');}", quien); pg.wait_for_function("!!Nuevos.hoja")
        pg.evaluate("Historia.abierta&&Historia.cerrar(true)"); pg.evaluate("s=>probe(s)", "mode='fight';route.locked=true;route.cam=300;p.x=430;p.y=425;p.inv=1e9;foes=[];reserve=[{role:'walk',edge:1,at:9e9,y:421}];")
    run = lambda pg, s: pg.evaluate("s=>probe(s)", "(()=>{" + CORRE + s + "})()")
    pg = nueva()

    # ---------- nadie los tiene ----------
    r = pg.evaluate("()=>[GRILLA.map(h=>h.id).sort().join(),GRILLA.some(h=>h.nuevo)||GRILLA.filter(h=>Nuevos.es(h.ability)).map(h=>h.id).join()!=='soajane',document.querySelectorAll('[data-poder]').length,Object.values(Nuevos.GENTE).map(g=>GRILLA.some(h=>h.id===g.cuerpo)&&!GRILLA.some(h=>h.nom===g.nom))]")
    ok(r[0] == "elboris,eltono,falzate,lamami,lamon,pedrito,soajane,tatan,tiaevelyn" and not r[1] and r[2] == 0 and all(r[3]), "de los cuatro solo La Soa Jané ya se elige (B159): los otros tres todavía no se pueden elegir", r)
    r = pg.evaluate("()=>{const L=PERSONAJES.length;return [Object.keys(Nuevos.PODERES).map(k=>[k,Nuevos.PODERES[k].damage,Nuevos.PODERES[k].reach])]}")[0]
    ok(r == [["guagua", 20, 300], ["panal", 18, 220], ["plumas", 14, 260], ["gallina", 12, 300]], "daño y alcance son los del encargo", r)
    cajas = pg.evaluate("Nuevos.T"); ok(set(cajas) == {"burbuja", "guagua", "panal", "pluma", "gallina", "volando"} and all(im.crop((q[0], q[1], q[0] + q[2], q[1] + q[3])).getchannel("A").getbbox() and q[0] + q[2] <= im.width for q in cajas.values()), "cada recorte cae sobre su dibujo", cajas)

    # ---------- La Soa Jané · Guaguazo ----------
    abre(pg, "soajane")
    for f in (1, -1):
        r = run(pg, "p.face=%d;foes=[Z(p.face*150),Z(p.face*290),Z(p.face*120,{y:p.y+50}),Z(-p.face*90),Z(p.face*460),Z(p.face*620)];castPower();const c=cards[0],orden=[];corre(90,()=>{const q=quita();orden.push(q.filter(v=>v).length);});return [quita(),orden,c.toco.length,c.estado,foes.map(e=>e.push)];" % f)
        ok(r[0] == [20, 20, 20, 0, 0, 0] and r[2] == 3 and r[3] == "revienta" and r[4] == [0] * 6, "Guaguazo: parte por el primero de frente y rebota a los dos más cercanos, 20 a cada uno, mirando a " + ("la derecha" if f > 0 else "la izquierda"), r)
        ok([r[1].index(k) for k in (1, 2, 3)] == sorted({r[1].index(k) for k in (1, 2, 3)}), "de a uno: se ve el rebote", r[1][:40])
    r = run(pg, "p.face=1;const l=[];for(const g of [[Z(310)],[Z(290)],[Z(100,{y:p.y+44})],[Z(100)],[]]){foes=g;cards=[];castPower();corre(200);l.push([quita(),cards.length]);}foes=[Z(100,{hp:10}),Z(240)];cards=[];castPower();corre(6);foes=foes.filter(e=>e.hp>0);corre(60);l.push(foes.map(e=>200-e.hp));return l;")
    ok([q[0] for q in r[:5]] == [[0], [20], [0], [20], []] and all(q[1] == 0 for q in r[:5]) and r[5] == [20], "llega a 300 y no más, no toca otro carril, sin nadie también termina, y si el primero muere sigue al otro", r)

    # ---------- El Papito · Pañalazo ----------
    abre(pg, "papito")
    for f in (1, -1):
        r = run(pg, "p.face=%d;foes=[Z(p.face*170),Z(p.face*240),Z(p.face*90),Z(p.face*275),Z(p.face*170,{y:p.y+40})];castPower();const c=cards[0],l=[];corre(170,()=>l.push(quita()));return [l[c.llega-2],l[c.llega-1],l[c.llega+118],l[c.llega+119],l.at(-1),c.llega,cards.length];" % f)
        # cae sobre el primero de frente, que está a 90: la nube cubre de 0 a 180
        ok(r[0] == [0] * 5 and r[1] == r[2] == [18, 0, 18, 0, 0] and r[3] == r[4] == [36, 0, 36, 0, 0] and r[6] == 0, "Pañalazo: 18 al caer y otros 18 a los dos segundos, a quien esté en la nube", r)
    r = run(pg, "p.face=1;foes=[];castPower();const c=cards[0];corre(c.llega);const x=c.cx-p.x-piso(),q=Z(x+300);foes=[q];corre(60);q.x=p.x+x+20;corre(59);const a=200-q.hp;corre(1);const b=200-q.hp;foes=[Z(x)];foes[0].x=p.x;return [x,a,b,p.hp>0,c.estado];")
    ok(abs(r[0] - 220) < 8 and r[1:] == [0, 18, True, "aclara"], "sin nadie cae a 220; quien entra tarde a la nube recibe solo el segundo", r)

    # ---------- La Abuela · Plumazo ----------
    abre(pg, "abuela")
    for f in (1, -1):
        r = run(pg, "p.face=%d;foes=[Z(p.face*80,{wind:.3}),Z(p.face*250,{y:p.y+70}),Z(p.face*60,{y:p.y+45}),Z(p.face*275),Z(-p.face*50),Z(p.face*200,{runner:true,warn:20})];castPower();corre(60);return [quita(),foes.map(e=>!!(e.wind||e.warn)),foes.map(e=>+(e.cool||0).toFixed(1)),foes.map(e=>(e.cosquillas||0)>steps-60),cards.length];" % f)
        ok(r[0] == [14, 14, 0, 0, 0, 14] and r[1] == [False] * 6 and r[2] == [1.2, 1.2, 0, 0, 0, 1.2] and r[3] == [True, True, False, False, False, True] and r[4] == 0, "Plumazo: 14 una sola vez a cada uno del abanico, que se abre con la distancia, y les corta el ataque", r)

    # ---------- La Fiera · Lanzamiento de gallina ----------
    abre(pg, "fiera")
    for f in (1, -1):
        r = run(pg, "p.face=%d;const S=[],fx=A.fx;A.fx=k=>S.push(k);foes=[Z(p.face*210),Z(p.face*250),Z(-p.face*60)];castPower();const c=cards[0],l=[],e=[];corre(200,()=>{l.push(200-foes[0].hp);e.push(c.estado);foes[0].x+=p.face*.4;});A.fx=fx;return [quita(),[...new Set(l)],[...new Set(e)],cards.length,S.filter(k=>k==='pico').length];" % f)
        ok(r == [[36, 0, 0], [0, 12, 24, 36], ["va", "pica", "vuelve", "posada"], 0, 3], "Gallina: tres picotazos de 12, todos al primero aunque se mueva, y vuelve", r)
    r = run(pg, "p.face=1;const l=[];foes=[Z(150,{hp:20}),Z(200)];castPower();const c=cards[0];let n=0;while(c.pico<2&&n++<200)corre(1);foes=foes.filter(e=>e.hp>0);corre(2);l.push(c.estado,c.pico,200-foes[0].hp);cards=[];foes=[Z(310)];castPower();corre(200);l.push(200-foes[0].hp,cards.length);return l;")
    ok(r == ["vuelve", 2, 0, 0, 0], "si el primero cae, no la agarra con otro: vuelve; y a 310 no llega", r)

    # ---------- lo que nunca debe pasar ----------
    r = {}
    for q in ("soajane", "papito", "abuela", "fiera"):
        abre(pg, q)
        r[q] = run(pg, "p.hp=70;const f=[Z(90,{nace:{de:'techo',t:30,x0:0,y0:0}}),Z(120,{jefe:null,paco:1,heavy:true,blindado:true,hp:240,abre:0,golpes:0,ultimo:-999,guard:false})];foes=f;castPower();let max=0,nan=false;corre(260,()=>{max=Math.max(max,cards.length);nan||=cards.some(c=>!Number.isFinite(c.W)||!Number.isFinite(c.Y));});const a=[f[0].hp,p.hp,cards.length,nan,Number.isFinite(f[1].hp),!f[1].cosquillas||true];route.cam+=200;foes=[];castPower();route.cam-=150;corre(260);return a.concat([cards.length]);")
    ok(all(v[0] == 200 and v[1] == 70 and v[2] == 0 and not v[3] and v[4] and v[6] == 0 for v in r.values()), "ninguno toca a quien todavía viene en el aire ni a quien lo lanza, y todos terminan aunque se mueva la cámara", r)
    abre(pg, "soajane"); r = run(pg, "foes=[Z(200)];castPower();const c=cards[0];corre(5);const antes=c.W-piso(),pantalla=foes[0].x;route.cam+=100;foes[0].x-=100;const despues=c.W-piso();corre(40);return [Math.round(antes-despues),200-foes[0].hp];")
    ok(r == [100, 20], "lo que vuela no camina con la cámara", r)

    # ---------- el dibujo ----------
    for red in (False, True):
        p2 = nueva(red=red) if red else pg; q = {}
        for i in ("soajane", "papito", "abuela", "fiera"):
            abre(p2, i); q[i] = run(p2, "foes=[Z(140)];const v=ctx.drawImage;let n=0,mal=0;ctx.drawImage=function(...a){if(a[0]===Nuevos.hoja){n++;const m=ctx.getTransform();if(![m.a,m.d,m.e,m.f].every(Number.isFinite))mal++;}return v.apply(this,a);};const l=[];castPower();for(let i=0;i<160&&cards.length;i++){n=0;next=0;draw();l.push(n);steps++;advanceEffects();}delete ctx.drawImage;const g=ctx.globalAlpha;return [l.length,l.filter(k=>k).length,mal,g];")
        ok(all(v[1] >= .9 * v[0] and v[2] == 0 and v[3] == 1 for v in q.values()), "se ve de principio a fin" + (" también con movimiento reducido" if red else ""), q)
        if red:      # el reloj de la nube avanza de verdad (`age`) y se mira todo lo que dibuja: el pañal, y también los globos y su borde
            abre(p2, "papito"); r = run(p2, "foes=[];castPower();const c=cards[0];corre(70);const F=()=>{const m=[],v=ctx.drawImage,o=ctx.ellipse;const R=(...k)=>m.push(k.map(q=>Math.round(q*50)/50).join());ctx.drawImage=function(...a){if(a[0]===Nuevos.hoja){const t=ctx.getTransform();R(t.a,t.b,t.e,t.f);}return v.apply(this,a);};ctx.ellipse=function(...a){R(...a);return o.apply(this,a);};next=0;draw();delete ctx.drawImage;delete ctx.ellipse;return m;};const a=F(),e=c.estado;c.age+=7;const b=F();return [e,a.length>=10,a.join('|')===b.join('|')];")
            ok(r == ["nube", True, True], "y con movimiento reducido la nube y el pañal quedan quietos", r)
    abre(pg, "fiera"); r = run(pg, "const l=[],v=ctx.drawImage;ctx.drawImage=function(...a){if(a[0]===Nuevos.hoja)l.push(1);return v.apply(this,a);};press('hit');const m=[];for(let i=0;i<120&&!cards.length;i++){l.length=0;freeze=0;tick();next=0;draw();m.push(l.length);}release('hit');delete ctx.drawImage;return [m.slice(0,8).some(k=>k),m.slice(20,60).every(k=>k===1),cards.length];")
    ok(r == [False, True, 1], "mientras carga la lleva en la mano", r)
    r = run(pg, "return [art[3].src.split('/').pop(),hero.nom,hero.id]"); ok(r == ["nuevo-fiera.webp", "La Fiera", "lamon"], "el marcador muestra su cara y su nombre", r)

    # ---------- en el sitio de PRUEBAS ----------
    lab = nueva(lab=True); lab.wait_for_selector("#niveles", state="attached"); r = lab.evaluate("[...document.querySelectorAll('[data-poder]')].map(b=>[b.dataset.poder,b.textContent])")
    ok([q[0] for q in r] == ["papito", "abuela", "fiera"] and r[0][1] == "Pañalazo · El Papito", "el menú de PRUEBAS ofrece a los tres que faltan", r)
    lab.evaluate("niveles.open||niveles.showModal()"); lab.tap("[data-poder=papito]"); lab.wait_for_function("Arena.state.mode==='fight'"); r = lab.evaluate("probe('[hero.nuevo,route.via,route.safe.index,route.notice||\"\",niveles.open]')")
    ok(r[0] == "papito" and r[1] == "alameda" and r[2] == 1 and "PRESTADO" in r[3] and not r[4], "un toque y ya se está peleando con el poder; avisa que el cuerpo es prestado", r)
    caja = lab.evaluate("(()=>{niveles.open||niveles.showModal();const r=niveles.getBoundingClientRect(),l=[...niveles.querySelectorAll('button')].map(b=>b.getBoundingClientRect());return [r.top>=0&&r.bottom<=innerHeight,l.every(b=>b.width>40&&b.height>=36),niveles.scrollHeight-niveles.clientHeight]})()")
    ok(caja[0] and caja[1] and caja[2] <= 0, "el menú cabe en el teléfono", caja)
    ok(not fallos, "sin errores", fallos[:3]); b.close()
ayuda.resumen("test-nuevos")
