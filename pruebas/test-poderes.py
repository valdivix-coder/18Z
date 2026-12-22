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
    pg.goto(ayuda.servidor()); pg.tap("#skip"); pg.wait_for_selector("#title.ready")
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
    # ---------- C02 · El Boris, «Portazo»: 60 al primero a 180 de frente, fondo 33, 12 pasos mas de recuperacion ----------
    abre("elboris")
    for f in (1, -1):
        r = run("p.face=%d;const f=p.face;foes=[Z(f*150),Z(f*90),Z(f*-40),Z(f*60,{y:p.y+34})];castPower();return foes.map(e=>[100-e.hp,Math.round((e.x-p.x)*f)])" % f)
        ok(r == [[0, 150], [60, 150], [0, -40], [0, 60]], "solo el PRIMERO de frente: ni el de atras, ni el de la espalda, ni el de otro carril", r)
        r = run("p.face=%d;const f=p.face;foes=[Z(f*179)];castPower();const a=100-foes[0].hp;foes=[Z(f*182)];castPower();return [a,100-foes[0].hp]" % f)
        ok(r == [60, 0], "alcanza hasta 180", r)
    r = run("foes=[Z(80,{y:p.y+33}),Z(70,{y:p.y+34})];castPower();return foes.map(e=>100-e.hp)")
    ok(r == [60, 0], "el fondo es 33", r)
    r = run("foes=[Z(60,{hp:0}),Z(90)];castPower();return [100-foes[1].hp,kills]")
    ok(r == [60, 0], "un caido no hace de puerta", r)
    r = run("foes=[Z(90,{heavy:true,guard:true,hp:60})];castPower();return [foes[0].guard,foes[0].hp]")
    ok(r == [False, 0], "rompe la guardia y tumba a un pesado", r)
    cb = run("attack('power');const a=p.cool-p.attack;p.attack=p.cool=0;attack('hit');const b=p.cool-p.attack;p.attack=p.cool=0;attack('kick');return [a,b,p.cool-p.attack]")
    ok(cb == [20, 7, 13], "12 pasos mas de recuperacion SOLO en el especial; puño y patada no cambian", cb)
    r = run("for(const toco of [0,1]){foes=toco?[Z(90)]:[];cards=[];castPower();for(let i=0;i<16;i++){draw();advanceEffects();}}return cards.length")
    ok(r == 0, "la puerta se dibuja, con y sin blanco, y desaparece", r)
    abre("eltono")
    r = run("foes=[Z(90),Z(150)];castPower();attack('power');return [foes.map(e=>100-e.hp),p.cool-p.attack]")
    ok(r == [[54, 54], 8], "El Toño sigue alcanzando a toda la fila, con su recuperacion", r)

    # contra las jefas tambien pega, sin tocar su reloj
    pg.evaluate("""async()=>{if(probe('mode')!=='off')probe('exit()');Fonda.save('lamami',{version:1,id:'lamami',hp:100,lives:3,kills:14,score:1000,elapsed:1,best:0,assist:false,index:4,consumos:['corazon','arma'],mesas:{}});
      await Arena.open(GRILLA.find(x=>x.id==='lamami'),'fonda');}""")
    r = pg.evaluate("s=>probe(s)", "(()=>{cancelAnimationFrame(frame);reset();mode='fight';press('right');for(let i=0;i<900&&!route.duelo;i++)tick();release('right');const e=foes.find(o=>o.jefe);p.x=e.x-80;p.y=e.y;const h=e.hp,c=e.cool,t=route.duelo.t;castPower();return [Fonda.duelo('lamami'),h-e.hp,e.cool===c,route.duelo.t===t]})()")
    ok(r[0] == "emperador" and r[1] in (5, 4, 18) and r[2:] == [True, True], "La Mami llega al Emperador, lo daña con su regla y no le toca el reloj", r)
    ok(not fallos, "sin errores de JavaScript", fallos[:2])
    b.close()
ayuda.resumen("test-poderes")
