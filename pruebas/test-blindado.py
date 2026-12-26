"""N4 · PACO ZOMBIE, el jefe de la Alameda (antes, R16: el blindado opcional de la plaza).

Lo que se vigila, con plan/vispera/PLAN.md delante:
 · sale SIEMPRE, solo, en la última oleada de Metro Baquedano, y ya no en la plaza;
 · 240 de vida; con escudo la patada rebota y el puño lo abre un rato; no se puede agarrar;
 · empujón: aviso de 42 pasos (54 con asistencia) con carril y dirección fijos, UN daño de 12, 54 pasos expuesto;
   se evita cambiando de carril o saltando; golpearlo duele pero no lo interrumpe; nunca coincide con otro aviso;
 · no se le encadena sin fin: contesta; a media vida pierde el escudo, suelta el bastón (P02, una vez) y carga;
 · al caer: una baja, 500 puntos y el papel, siempre antes de la escalera; el control valida P02.
No hay evaluación humana ni teléfono aquí: es un navegador de escritorio.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
import ayuda
from ayuda import ok

SRC = (Path(ayuda.RAIZ) / "demo.js").read_text()
INY = SRC.replace("  return {open,prepare", "window.probe=f=>eval(f);return {open,prepare")

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox"])

    def nueva():
        ctx = b.new_context(viewport={"width": 844, "height": 390}, is_mobile=True, has_touch=True)
        pg = ctx.new_page(); pg.set_default_timeout(12000)
        fallos = []; pg.on("pageerror", lambda e: fallos.append(str(e)))
        pg.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript", body=INY))
        pg.goto(ayuda.servidor()); pg.tap("#casaIr"); pg.tap("#skip"); pg.wait_for_selector("#title.ready")
        pg.evaluate("h=>localStorage.setItem('18z.hero',h)", "pedrito"); pg.reload(); pg.wait_for_selector("#title.ready")
        pg.evaluate("h=>{SEL.entrar(true);document.querySelectorAll('#slots .slot')[GRILLA.findIndex(x=>x.id===h)].click()}", "pedrito"); pg.wait_for_timeout(450)
        pg.tap("#goBtn"); pg.wait_for_function("Arena.state.mode==='fight'")
        pg.evaluate("probe('cancelAnimationFrame(frame);foes=[];reserve=[];route.safe.index=3;route.safe.kills=13;kills=13;route.locked=false;route.cam=5000;p.x=400;p.y=421;p.face=1;p.inv=0;p.hp=100;0')")
        return ctx, pg, fallos

    # ---------- 1 · donde y como sale ----------
    ctx, pg, fallos = nueva()
    w = pg.evaluate("Alameda.sectors.map(s=>s.waves.map(o=>o.join()))")
    ok(sum(o.split(",").count("paco") for s in w for o in s) == 1 and w[4][-1] == "paco", "solo la plaza lo recibe: ya no; Paco Zombie cierra la etapa, solo, en Metro Baquedano", w)
    r = pg.evaluate("""probe(`(()=>{route.deco.e.P01=2;const o=[1,2].map(n=>via.wave(route,n,1,0).map(x=>x.role).join());route.safe.index=4;const m=[1,2].map(n=>via.wave(route,n,1,0).map(x=>x.role).join());route.safe.index=3;return [o,m];})()`)""")
    ok(r == [["walk,runner,walk", "heavy,walk,runner,walk"], ["walk,runner,heavy", "paco"]], "botar el semáforo ya no cambia a nadie de la plaza", r)
    r = pg.evaluate("""probe(`(()=>{const o=[];for(const a of [false,true]){assisted=a;foes=[];reserve=[{role:'paco',edge:1,at:0,y:421}];reinforce();const e=foes[0];p.x=e.x-60;p.y=e.y;p.cool=0;o.push([e.hp,e.heavy,e.guard,e.paco,canGrab()===null]);}assisted=false;return o;})()`)""")
    ok(r == [[240, True, True, 1, True], [240, True, False, 1, True]], "nace con 240 de vida y escudo (sin escudo con asistencia) y no se puede agarrar", r)
    ctx.close()

    # ---------- 3 · el empujon con escudo ----------
    def blind(pg, asis=False, y="p.y", gap=100):
        return pg.evaluate("""a=>probe(`(()=>{cancelAnimationFrame(frame);assisted=${a.asis};p.inv=0;p.hp=100;p.y=421;p.x=400;p.height=0;p.dodge=p.dodgeCool=0;p.hurt=0;p.cool=0;p.attack=0;
          foes=[{x:p.x+${a.gap},y:${a.y},hp:240,face:-1,runner:false,heavy:true,guard:${a.guard},blindado:true,paco:1,abre:0,golpes:0,ultimo:-999,saluda:0,cool:0,wind:0,hurt:0,stride:0,attack:0,dash:0,warn:0,rest:0,push:0}];reserve=[];route.locked=true;
          return 0;})()`)""", {"asis": "true" if asis else "false", "guard": "false" if asis else "true", "y": y, "gap": gap})

    def avanzar(pg, n):
        return pg.evaluate("n=>probe(`(()=>{for(let i=0;i<${n};i++)tick();const e=foes[0];return [e&&e.esc&&e.esc.fase,e&&e.esc&&e.esc.t,p.hp,e&&e.guard];})()`)", n)

    ctx, pg, fallos = nueva()
    blind(pg)
    a = avanzar(pg, 1)
    ok(a[0] == "aviso" and a[1] >= 40, "a menos de 130 y en el mismo carril empieza el aviso del empujon (42 pasos)", a)
    a = avanzar(pg, 38)
    ok(a[0] == "aviso" and a[2] == 100, "durante el aviso no hace daño: se puede evitar", a)
    a = avanzar(pg, 6)
    ok(a[0] == "activo" and a[2] == 88, "tras el aviso, al alcanzar, hace 12 de daño", a)
    a = avanzar(pg, 6)
    ok(a[2] == 88, "el daño ocurre UNA sola vez aunque la ventana siga abierta", a)
    a = avanzar(pg, 1)
    ok(a[0] == "expuesto" and a[3] is False, "queda expuesto, sin guardia", a)
    a = avanzar(pg, 40)
    ok(a[0] == "expuesto" and a[3] is False, "sin recuperar la guardia mientras esta expuesto (54 pasos)", a)
    a = avanzar(pg, 16)
    ok(a[0] is None, "pasados los 54 pasos termina el estado expuesto", a)
    # lejos no empuja
    blind(pg, gap=200)
    a = avanzar(pg, 1)
    ok(a[0] is None, "a mas de 130 unidades no empieza el empujon", a)
    # asistencia: aviso de 54
    blind(pg, asis=True)
    a = avanzar(pg, 1)
    ok(a[0] == "aviso" and a[1] >= 52, "con asistencia el aviso dura 54 pasos", a)
    # carril: cambiar de carril lo evita
    blind(pg); avanzar(pg, 20)
    pg.evaluate("probe('p.y=421+60;0')")
    a = avanzar(pg, 40)
    ok(a[2] == 100, "cambiar de carril durante el aviso lo evita (carril y direccion quedaron fijos)", a)
    # esquiva
    blind(pg); avanzar(pg, 41)
    pg.evaluate("probe('press(`dodge`);release(`dodge`);0')")
    a = avanzar(pg, 10)
    ok(a[2] == 100, "la esquiva en la fase activa lo evita", a)
    # golpearlo no lo interrumpe, pero duele
    blind(pg); avanzar(pg, 20)
    pg.evaluate("probe('damage(foes[0],10,1,`hit`);freeze=0;0')")
    a = avanzar(pg, 2)
    ok(a[0] == "aviso" and pg.evaluate("probe('foes[0].hp')") == 230, "golpearlo durante el aviso duele pero no lo interrumpe", a)
    # no coincide con el aviso de un corredor
    blind(pg)
    pg.evaluate("probe('foes.push({x:p.x+400,y:p.y,hp:32,face:-1,runner:true,heavy:false,guard:false,cool:0,wind:0,hurt:0,stride:0,attack:0,dash:0,warn:30,rest:0,push:0});0')")
    a = avanzar(pg, 3)
    ok(a[0] is None, "no se activa al mismo tiempo que el aviso del corredor", a)
    ok(not fallos, "empujon: sin errores", fallos[:2])
    ctx.close()

    # ---------- 4 · escudo, encadenado, media vida, baja ----------
    ctx, pg, fallos = nueva()
    P = lambda c: pg.evaluate("s=>probe(s)", "(()=>{cancelAnimationFrame(frame);" + c + "})()")
    blind(pg, gap=110)
    r = P("const e=foes[0];e.cool=9;damage(e,30,1,'kick');const k=[e.hp,e.guard];damage(e,20,1,'hit');return [k,e.hp,e.guard,e.abre]")
    ok(r == [[240, True], 220, False, 130], "con escudo la patada rebota; el puño lo abre y duele", r)
    r = P("const e=foes[0];let n=0;p.inv=1e9;p.x=100;while(!e.guard&&n<400){tick();n++}return [n,e.guard]"); ok(r[1] and 130 <= r[0] <= 175, "y al rato vuelve a levantarlo", r)
    blind(pg, gap=80)
    r = P("const e=foes[0];e.cool=9;const o=[];for(let i=0;i<6;i++){damage(e,5,1,'hit');freeze=0;o.push(e.esc?.fase||'');for(let j=0;j<8;j++)tick();}return o")
    ok(r[:5] == [""] * 5 and r[5] == "aviso", "al sexto golpe seguido contesta con un empujón avisado: no hay encadenado infinito", r)
    blind(pg, gap=100)
    r = P("const e=foes[0];route.cam=7000;route.safe.index=4;route.deco.e.P02=0;route.deco.b=[];e.hp=125;e.guard=false;damage(e,10,1,'hit');const b=route.deco.b.map(q=>[q.id,Alameda.limpiarDeco({v:1,e:{P02:2},c:[],b:[q]}).b.length]);return [e.fase2,e.guard,e.hp,b]")
    ok(r == [True, False, 115, [["P02", 1]]], "a media vida pierde el escudo y suelta el bastón, que el control acepta", r)
    r = P("const e=foes[0];e.hp=240;e.fase2=false;damage(e,125,1,'hit');return route.deco.b.length"); ok(r == 1, "un solo bastón por partida", r)
    r = P("const e=foes[0];freeze=0;e.fase2=true;e.esc=null;e.hurt=0;e.cool=0;p.x=300;e.x=520;e.y=p.y=421;p.inv=0;p.hp=100;let n=0;while(!e.warn&&n<60){tick();n++}const a=e.warn;while(e.warn||e.dash)tick();return [a>0,p.hp]")
    ok(r == [True, 88], "sin escudo carga por el carril: avisa y pega 12", r)
    r = P("const e=foes[0];e.rest=0;e.cool=0;p.x=300;p.hp=100;p.inv=0;p.hurt=0;e.x=520;e.y=p.y=421;let n=0;while(!e.warn&&n<60){tick();n++}p.y=460;while(e.warn||e.dash)tick();return [p.hp,e.rest>0]")
    ok(r == [100, True], "cambiar de carril lo esquiva y lo deja expuesto", r)
    for tipo in ("hit", "kick", "power", "item", "throw"):
        for x, lim in ((60, 7110), (900, 7560)):
            blind(pg)
            r = P("route.cam=7000;route.safe.index=4;route.papelX=undefined;route.chain=0;route.killStep=-9999;const e=foes[0];e.x=%d;e.guard=false;e.fase2=true;const k=kills,s=score;damage(e,999,1,'%s');return [kills-k,score-s,route.papelX]" % (x, tipo))
            ok(r == [1, 500, lim], "cae con «%s»: una baja, 500 puntos y el papel siempre antes de la escalera" % tipo, r)
    q = P("route.papelX=undefined;foes=[];route.safe.index=4;route.deco.e.P02=2;route.deco.b=[{id:'P02',x:7300,y:421}];route.deco.c=[];route.cam=6900;p.x=400;p.y=421;p.arma=null;p.cool=0;freeze=0;route.locked=true;foes=[{x:900,y:460,hp:60,face:-1,cool:99,wind:0,hurt:0,stride:0,attack:0,dash:0,warn:0,rest:0,push:0}];for(let i=0;i<6;i++)tick();press('equip');for(let i=0;i<3;i++)tick();release('equip');return p.arma")
    ok(q == {"id": "baston", "usos": 6}, "su bastón se toma en plena pelea, con seis usos", q)
    tabla = pg.evaluate("probe('[via.armas.baston.wind,via.armas.baston.active,via.armas.baston.recover,via.armas.baston.range,via.armas.baston.damage,via.armas.baston.usos,via.armas.baston.blancos]')")
    ok(tabla == [4, 4, 10, 153, 23, 6, 1], "bastón retráctil: 4/4/10, alcance 153, daño 23, seis usos, un blanco", tabla)
    ok(sorted(pg.evaluate("probe('Object.keys(via.armas)')")) == ["baston", "bate", "letrero", "semaforo"], "sin arma de fuego en este corte")
    pg.evaluate("probe('window.__s=0;const o=A.sirena;A.sirena=function(){window.__s++;return o.apply(this,arguments)};0')")
    pg.evaluate("probe('cancelAnimationFrame(frame);route.locked=false;route.safe.index=3;route.deco.e.P01=1;route.cam=5520-400-60;p.x=400;p.y=455;p.face=1;p.arma=null;p.cool=0;p.attack=0;foes=[];press(`hit`);for(let i=0;i<4;i++)tick();release(`hit`);for(let i=0;i<40;i++)tick();0')")
    ok(pg.evaluate("window.__s") == 1, "al caer el semáforo suena la sirena distorsionada")
    ok(not fallos, "jefe: sin errores", fallos[:2])
    ctx.close()

    # ---------- 5 · el control valida P02 ----------
    ctx, pg, fallos = nueva()
    pg.evaluate("probe('route.deco.e.P02=2;route.deco.b=[{id:`P02`,x:5300,y:420}];checkpoint(true);0')")
    g = pg.evaluate("probe('route.safe.deco')")
    ok(g and g["b"] == [{"id": "P02", "x": 5300, "y": 420}], "el baston pendiente en la plaza viaja en el control", g)
    for nombre, x, y in (("fuera de la plaza", 100, 420), ("fuera del corredor", 5300, 50)):
        r = pg.evaluate("""a=>probe(`(()=>{const s={...route.safe,deco:{v:1,e:{P02:2},c:[],b:[{id:'P02',x:${a[0]},y:${a[1]}}]}};via.save(hero.id,s);const r=via.create(hero.id,true);return [r.deco.b.length,r.safe.deco===undefined];})()`)""", [x, y])
        ok(r == [0, True], "P02 con posicion invalida (" + nombre + ") se descarta", r)
    ok(not fallos, "control: sin errores", fallos[:2])
    ctx.close()

    # ---------- 6 · se dibuja distinto de un pesado comun ----------
    ctx, pg, fallos = nueva()
    def foto(bl):
        pg.evaluate("bl=>probe(`(()=>{cancelAnimationFrame(frame);foes=[{x:700,y:421,hp:90,face:-1,runner:false,heavy:true,guard:false,blindado:${bl},cool:5,wind:0,hurt:0,stride:0,attack:0,dash:0,warn:0,rest:0,push:0}];route.locked=true;draw();})()`)", bl)
        return pg.locator("#fight").screenshot()
    h = [foto("false"), foto("true")]
    ok(h[0] != h[1] and len(h[0]) > 1000, "se dibuja distinto del pesado común (casco, visor, uniforme)")
    ok(not fallos, "dibujo: sin errores", fallos[:2])
    ctx.close()
    b.close()

ayuda.resumen("test-blindado")
