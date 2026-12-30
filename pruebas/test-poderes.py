"""LOS PODERES NUEVOS · uno por luchador que se suma (C01 en adelante).

C01 · La Mami, «Respiro»: 18 de daño a ambos lados dentro de 155; corta lo que cada rival prepara (golpe, embestida,
empujon con escudo) y ese rival no empieza otro ataque en 1,5 s; un blanco fuera no recibe nada; no cura, no empuja y
no cambia la recarga comun. Los poderes de los tres iniciales siguen iguales (los mide test-combate).
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
import ayuda
from ayuda import ok

INY = (Path(ayuda.RAIZ) / "demo.js").read_text(encoding="utf-8").replace("  return {open,prepare", "window.probe=f=>eval(f);return {open,prepare")
Z = "const Z=(d,o={})=>({x:p.x+d,y:p.y,hp:100,face:-1,runner:false,heavy:false,guard:false,cool:0,wind:0,hurt:0,stride:0,attack:0,dash:0,warn:0,rest:0,push:0,...o});"

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox"])
    pg = b.new_context(viewport={"width": 844, "height": 390}, is_mobile=True, has_touch=True).new_page(); pg.set_default_timeout(15000)
    fallos = []; pg.on("pageerror", lambda e: fallos.append(str(e)))
    pg.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript", body=INY))
    pg.goto(ayuda.servidor(abiertas=True)); pg.tap("#casaIr"); pg.tap("#skip"); pg.wait_for_selector("#title.ready")
    run = lambda js: pg.evaluate("s=>probe(s)", "(()=>{cancelAnimationFrame(frame);reset();mode='fight';assisted=false;foes=[];reserve=[];next=1e9;p.x=480;p.y=421;" + Z + js + "})()")
    abre = lambda h: pg.evaluate("async h=>{if(probe('mode')!=='off')probe('exit()');await Arena.open(GRILLA.find(x=>x.id===h),false);}", h)

    abre("lamami")
    r = run("foes=[Z(90,{wind:.2}),Z(-120,{runner:true,warn:20}),Z(140,{runner:true,dash:9}),Z(-60,{heavy:true,blindado:true,guard:true,esc:{fase:'aviso',t:20,dir:1,y:421}}),Z(-170,{wind:.2}),Z(20,{y:p.y+60,wind:.2})];p.hp=50;castPower();return foes.map(e=>[100-e.hp,!!(e.wind||e.warn||e.dash||e.esc),e.push]).concat([[p.hp]])")
    ok(r[:4] == [[18, False, 0]] * 4, "a los dos lados: 18 de daño y se corta el golpe, la embestida, la carrera y el empujon con escudo", r)
    ok(r[4] == [0, True, 0] and r[5] == [0, True, 0], "fuera del radio, de lado o de fondo, no pasa nada", r[4:6])
    ok(r[6] == [50], "no cura", r[6])
    for lado in (1, -1):
        r = run("foes=[Z(%d*154),Z(%d*157)];castPower();return foes.map(e=>[100-e.hp,Math.round(e.x-p.x)])" % (lado, lado))
        ok(r == [[18, lado * 154], [0, lado * 157]], "el borde esta en 155 y no empuja", r)
    r = run("p.inv=1e9;foes=[Z(60)];foes[0].cool=0;castPower();let n=0;while(n<400&&!foes[0].wind){n++;tick();}return n")
    ok(88 <= r <= 96, "quien respira no prepara otro golpe hasta 1,5 s despues", r)
    # el poder entero, con la tecla: un solo golpe por blanco y la recarga comun
    r = run("p.inv=1e9;press('hit');for(let i=0;i<30;i++)tick();foes=[Z(70,{cool:99}),Z(-70,{cool:99})];let n=30;while(n<200&&!p.magic){n++;tick();}release('hit');const m=p.magic,h=foes.map(e=>e.hp);for(let i=0;i<60;i++)tick();return [n,m,foes.map(e=>e.hp),kills]")
    ok(r[2] == [82, 82] and 70 <= r[0] <= 90, "manteniendo Puño: cada blanco recibe un solo impacto", r)
    lam = r[1]
    ok(r[3] == 0, "y no inventa bajas", r)
    r = run("foes=[Z(50,{hp:18}),Z(-50,{hp:19})];castPower();const v=kills;castPower();return [v,kills,foes.map(e=>e.hp)]")
    ok(r[:2] == [1, 2] and all(x <= 0 for x in r[2]), "derriba a quien llega a cero, una vez", r)
    a = run("cards=[];foes=[];castPower();for(let i=0;i<16;i++){draw();advanceEffects();}draw();return cards.length")
    ok(a == 0, "el efecto se dibuja y termina solo", a)
    ok(pg.evaluate("(()=>{const h=GRILLA.find(x=>x.id==='lamami');return [h.power,h.ability,h.color]})()") == ["Respiro", "respiro", "#59cbc3"], "ficha: Respiro, con su acento turquesa")

    abre("lamon")
    r = run("foes=[Z(90)];castPower();return [100-foes[0].hp,foes[0].cool,Math.round(foes[0].x-p.x)]")
    ok(r == [36, .55, 164], "la habilidad de una no contamina a la siguiente: La Mon sigue igual", r)
    r = run("p.inv=1e9;foes=[Z(70,{cool:99})];press('hit');let n=0;while(n<200&&!p.usedPower&&!p.magic){n++;tick();}release('hit');return p.magic")
    ok(r == lam, "la recarga es la comun", [r, lam])
    # ---------- C02 · El Boris, «Arbolito» (B145; antes «Portazo» e «Italiano»): 60 al primero a 300 de frente, fondo 33, 12 pasos mas de recuperacion ----------
    CAE = "const cae=()=>{const n=cards.at(-1).llega;for(let i=0;i<n;i++){freeze=0;steps++;advanceEffects();}return n;};"
    abre("elboris")
    for f in (1, -1):
        r = run(CAE + "p.face=%d;const f=p.face;foes=[Z(f*150),Z(f*90),Z(f*-40),Z(f*60,{y:p.y+34})];castPower();const a=foes.map(e=>e.hp).join(),n=cae();return [a,n,...foes.map(e=>[100-e.hp,Math.round((e.x-p.x)*f)])]" % f)
        ok(r[0] == "100,100,100,100" and 3 <= r[1] <= 7 and r[2:] == [[0, 150], [60, 90], [0, -40], [0, 60]], "solo el PRIMERO de frente, y recien cuando el arbol toca: ni el de atras, ni el de la espalda, ni el de otro carril", r)
        r = run(CAE + "p.face=%d;const f=p.face;foes=[Z(f*299)];castPower();cae();const a=100-foes[0].hp;foes=[Z(f*302)];castPower();const n=cae();return [a,100-foes[0].hp,n]" % f)
        ok(r[:2] == [60, 0] and r[2] <= 7, "alcanza hasta 300, y llega en siete pasos o menos", r)
    r = run(CAE + "foes=[Z(80,{y:p.y+33}),Z(70,{y:p.y+34})];castPower();cae();return foes.map(e=>100-e.hp)")
    ok(r == [60, 0], "el fondo es 33", r)
    r = run(CAE + "foes=[Z(60,{hp:0}),Z(90)];castPower();cae();return [100-foes[1].hp,kills]")
    ok(r == [60, 0], "un caido no ataja el arbol", r)
    r = run(CAE + "foes=[Z(120)];const e=foes[0];castPower();foes=[];cae();const a=e.hp;foes=[Z(200,{hp:60})];const q=foes[0];castPower();q.hp=0;foes=foes.filter(e=>e.hp>0);cae();return [a,kills,cards.at(-1).victima??false]")
    ok(r == [100, 0, False], "si el blanco ya no esta cuando llega, el arbol crece vacio: ni dano ni una baja de mas", r)
    r = run(CAE + "foes=[Z(90,{heavy:true,guard:true,hp:60})];castPower();cae();return [foes[0].guard,foes[0].hp]")
    ok(r == [False, 0], "rompe la guardia y tumba a un pesado", r)
    cb = run("attack('power');const a=p.cool-p.attack;p.attack=p.cool=0;attack('hit');const b=p.cool-p.attack;p.attack=p.cool=0;attack('kick');return [a,b,p.cool-p.attack]")
    ok(cb == [20, 7, 13], "12 pasos mas de recuperacion SOLO en el especial; puño y patada no cambian", cb)
    r = run("for(const toco of [0,1]){foes=toco?[Z(90)]:[];cards=[];castPower();for(let i=0;i<Poderes.VIDA.arbol+2;i++){draw();steps++;advanceEffects();}}return cards.length")
    ok(r == 0, "el arbol se dibuja, con y sin blanco, y desaparece", r)
    # ---------- D01 · Tatán, «Lluvia de billetes» (antes «Destello»): dos tandas de 18 separados 15 pasos, radio 135; la aureola es solo dibujo ----------
    abre("tatan")
    r = run("p.inv=1e9;foes=[Z(90,{cool:99}),Z(-130,{cool:99}),Z(137,{cool:99}),Z(20,{y:p.y+52,cool:99})];castPower();freeze=0;const o=[foes.map(e=>100-e.hp)];for(let i=0;i<14;i++){advanceEffects();}o.push(foes.map(e=>100-e.hp));advanceEffects();o.push(foes.map(e=>100-e.hp));for(let i=0;i<41;i++)advanceEffects();o.push(foes.map(e=>100-e.hp),cards.length);return o")
    ok(r == [[18, 18, 0, 0], [18, 18, 0, 0], [36, 36, 0, 0], [36, 36, 0, 0], 0], "dos golpes de 18 a los dos lados, el segundo justo a los 15 pasos, y nunca un tercero; fuera de 135 nada", r)
    r = run("foes=[Z(60,{hp:18}),Z(-60,{hp:30})];castPower();const a=kills;for(let i=0;i<30;i++)advanceEffects();return [a,kills]")
    ok(r == [1, 2], "no duplica bajas: quien cae con el primero no vuelve a caer con el segundo", r)
    r = run("foes=[Z(60)];castPower();reset();mode='fight';foes=[Z(60)];for(let i=0;i<40;i++)advanceEffects();return foes[0].hp")
    ok(r == 100, "si la arena se abandona o se reinicia, el segundo anillo no llega", r)
    r = run("p.inv=1e9;press('hit');for(let i=0;i<30;i++)tick();foes=[Z(70,{cool:99})];let n=30;while(n<200&&!p.magic){n++;tick();}release('hit');for(let i=0;i<60;i++)tick();return [p.magic>0,foes[0].hp]")
    ok(r == [True, 64], "manteniendo Puño salen los dos, y la recarga es la común", r)
    r = run("foes=[Z(60,{heavy:true,guard:true,hp:60})];castPower();for(let i=0;i<20;i++)advanceEffects();return [foes[0].guard,foes[0].hp]")
    ok(r == [False, 24], "rompe la guardia y el segundo entra", r)
    co = pg.evaluate("s=>probe(s)", "(()=>{const k=anclas.get(art[1]),c={fijas:k.fijas.map(q=>q.cima),marcha:k.marcha.map(q=>q.cima)};return [c.fijas.length,c.marcha.length,c.fijas.every((q,i)=>q[0]>10&&q[0]<atlas.tatan[i][2]-10&&q[1]<20),c.marcha.every(q=>q[0]>150&&q[0]<250&&q[1]<20)]})()")
    ok(co == [6, 8, True, True], "la aureola tiene su lugar medido en las seis poses y los ocho cuadros de la marcha", co)
    r = run("for(const k of ['hit','kick','power']){cards=[];attack(k);for(let i=0;i<30;i++){draw();advanceEffects();}}return cards.length")
    ok(r == 0, "se dibuja y termina solo", r)
    # ---------- D02 · La Tía Evelyn, «Lanitas» (antes «Barrido»): 30 de frente hasta 205, fondo 45; bota ----------
    abre("tiaevelyn")
    for f in (1, -1):
        r = run("p.face=%d;const f=p.face;foes=[Z(f*90),Z(f*204),Z(f*207),Z(f*-40),Z(f*60,{y:p.y+44}),Z(f*60,{y:p.y+47})];castPower();return foes.map(e=>[100-e.hp,e.botado>steps])" % f)
        ok(r == [[30, True], [30, True], [0, False], [0, False], [30, True], [0, False]], "bota a TODOS los de enfrente hasta 205 y fondo 45; ni atrás ni más lejos", r)
    r = run("p.inv=1e9;foes=[Z(60)];castPower();foes[0].cool=0;let n=0;while(n<200&&!foes[0].wind&&foes[0].hurt>0){n++;tick();}return n")
    ok(40 <= r <= 50, "quien cae queda en el piso siete décimas, sin atacar", r)
    r = run("foes=[Z(60,{runner:true,dash:9})];castPower();return [foes[0].dash,foes[0].hp]"); ok(r == [0, 70], "tumba a un corredor en plena carrera", r)
    r = run("foes=[Z(60,{heavy:true,guard:true})];castPower();return [foes[0].guard,foes[0].hp]"); ok(r == [False, 70], "rompe la guardia", r)
    r = run("foes=[Z(60,{paco:1,heavy:true,blindado:true,guard:false,hp:240,abre:0,golpes:0,ultimo:-999})];castPower();return [foes[0].hp,!!foes[0].botado]"); ok(r == [210, False], "a Paco Zombie le duele, pero no lo bota", r)
    r = run("foes=[Z(60)];castPower();for(let i=0;i<50;i++){draw();advanceEffects();steps++;}return cards.length"); ok(r == 0, "las madejas y la caída se dibujan y terminan solas", r)
    ok(pg.evaluate("GRILLA.length===10 && GRILLA.every(h=>h.power) && GRILLA.find(h=>h.id==='falzate').ability==='rayo'"), "diez fichas jugables")
    abre("falzate")
    for lado in (1,-1):
        r=run("p.face=%d;foes=[Z(p.face*100),Z(p.face*335),Z(p.face*336),Z(-p.face*80),Z(p.face*120,{y:p.y+35})];castPower();draw();return foes.map(e=>100-e.hp)"%lado)
        ok(r==[36,36,0,0,0],"rayo en línea, alcance y dirección",r)
    abre("eltono")
    r = run("foes=[Z(90),Z(150)];castPower();attack('power');return [foes.map(e=>100-e.hp),p.cool-p.attack]")
    ok(r == [[36, 36], 8], "El Toño alcanza a toda la fila con el rayo de Falsate, con su recuperacion", r)

    # B145 · los colores que aprobo Simon: verde para Falsate, morado para El Toño. Mismo trazo, mismo paso; y al cambiar de luchador no queda nada del otro.
    TRAZO = "foes=[];castPower();const c=cards[0],v=[],f=ctx.stroke;ctx.stroke=function(a){if(a instanceof Path2D&&[22,11,6,2].includes(this.lineWidth)&&this.lineJoin==='round')v.push([this.lineWidth,this.strokeStyle]);return f.apply(this,arguments);};const m=[];for(let i=0;i<12;i++){v.length=0;dibujaRayo(c,powers.rayo);m.push(JSON.stringify(v));c.age++;}delete ctx.stroke;cards=[];return [new Set(m).size,JSON.parse(m[0]),tonoPoder(),hero.power];"
    T_ = {}
    for h in ("eltono", "falzate", "eltono"): abre(h); T_.setdefault(h, []).append(run(TRAZO))
    ok(T_["eltono"][0] == T_["eltono"][1] == [1, [[22, "rgba(131, 42, 255, 0.333)"], [11, "#6923ef"], [6, "#d279ff"], [2, "#fffbff"]], "#6ecaff", "Rayos"], "El Toño lanza el rayo morado de siempre, tambien despues de Falsate", T_["eltono"])
    ok(T_["falzate"][0] == [1, [[22, "rgba(22, 255, 136, 0.333)"], [11, "#006540"], [6, "#48ff83"], [2, "#f4fff6"]], "#48ff83", "Rayos"], "Falsate lo lanza verde, y su carga y su destello tambien", T_["falzate"])

    # contra las jefas tambien pega, sin tocar su reloj
    pg.evaluate("""async()=>{if(probe('mode')!=='off')probe('exit()');Fonda.save('lamami',{version:1,id:'lamami',hp:100,lives:3,kills:14,score:1000,elapsed:1,best:0,assist:false,index:4,consumos:['corazon','arma'],mesas:{}});
      await Arena.open(GRILLA.find(x=>x.id==='lamami'),'fonda');}""")
    r = pg.evaluate("s=>probe(s)", "(()=>{cancelAnimationFrame(frame);reset();mode='fight';press('right');for(let i=0;i<900&&!route.duelo;i++)tick();release('right');const e=foes.find(o=>o.jefe);p.x=e.x-80;p.y=e.y;const h=e.hp,c=e.cool,t=route.duelo.t;castPower();return [Fonda.duelo('lamami'),h-e.hp,e.cool===c,route.duelo.t===t]})()")
    ok(r[0] == "emperador" and r[1] in (5, 4, 18) and r[2:] == [True, True], "La Mami llega al Emperador, lo daña con su regla y no le toca el reloj", r)
    ok(not fallos, "sin errores de JavaScript", fallos[:2])
    b.close()
ayuda.resumen("test-poderes")
