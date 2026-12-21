"""R16 · El blindado zombi y el baston recuperable (P02).

Lo que se vigila, con plaza de HISTORIA · R16 delante:
 · SOLO si el semaforo (P01) cayo antes de cerrarse la puerta de la plaza, el pesado de la SEGUNDA oleada es el
   blindado; el total de rivales y de bajas no cambia y la decision se congela al cerrar la puerta;
 · hp 90, rol pesado a efectos de puntos y de limite de tres; con asistencia empieza sin guardia;
 · empujon con escudo: aviso de 42 pasos (54 con asistencia) con carril y direccion fijos, 6 pasos activos con
   alcance 138 y |dy|<27, UN dano de 12, expuesto 54 pasos sin guardia; se evita (carril, salto) o se interrumpe;
   nunca coincide con el aviso de otro rival;
 · al caer, una baja por la via comun y UN solo baston P02 aunque el golpe final sea un lanzamiento o un especial;
 · el baston: 4/4/10, alcance 153, daño 23, seis usos, un blanco; el control lo valida;
 · sin arma de fuego en este corte.
No hay evaluacion humana ni telefono aqui: es un navegador de escritorio.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
import ayuda
from ayuda import ok

SRC = (Path(ayuda.RAIZ) / "demo.js").read_text()
INY = SRC.replace("  return {open,prepare", "window.probe=f=>eval(f);return {open,prepare")
FOE = "{x:p.x+%d,y:%s,hp:%d,face:-1,runner:false,heavy:false,guard:false,cool:30,wind:0,hurt:0,stride:0,attack:0,dash:0,warn:0,rest:0,push:0}"

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox"])

    def nueva():
        ctx = b.new_context(viewport={"width": 844, "height": 390}, is_mobile=True, has_touch=True)
        pg = ctx.new_page(); pg.set_default_timeout(12000)
        fallos = []; pg.on("pageerror", lambda e: fallos.append(str(e)))
        pg.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript", body=INY))
        pg.goto(ayuda.servidor()); pg.tap("#skip"); pg.wait_for_selector("#title.ready")
        pg.evaluate("h=>localStorage.setItem('18z.hero',h)", "pedrito"); pg.reload(); pg.wait_for_selector("#title.ready")
        pg.evaluate("h=>{SEL.entrar(true);document.querySelectorAll('#slots .slot')[GRILLA.findIndex(x=>x.id===h)].click()}", "pedrito"); pg.wait_for_timeout(450)
        pg.tap("#goBtn"); pg.wait_for_function("Arena.state.mode==='fight'")
        pg.evaluate("probe('cancelAnimationFrame(frame);foes=[];reserve=[];route.parte=null;route.safe.index=3;route.safe.kills=13;kills=13;route.locked=false;route.cam=5000;p.x=400;p.y=421;p.face=1;p.inv=0;p.hp=100;0')")
        return ctx, pg, fallos

    def roles(pg, evento):
        return pg.evaluate("""e=>probe(`(()=>{route.blindado=undefined;route.deco.e.P01=${e?2:0};const a=via.wave(route,1,1,0).map(x=>x.role),c=via.wave(route,2,1,0).map(x=>x.role);
          return [a,c,route.blindado];})()`)""", evento)

    # ---------- 1 · la decision depende del semaforo y se congela ----------
    ctx, pg, fallos = nueva()
    sin = roles(pg, False)
    ok(sin[1] == ["heavy", "walk", "runner", "walk"] and sin[2] is False, "sin haber soltado el semaforo la oleada historica no cambia", sin)
    con = roles(pg, True)
    ok(con[1] == ["blindado", "walk", "runner", "walk"] and con[2] is True and len(con[1]) == len(sin[1]) and con[0] == sin[0],
       "con el semaforo caido, el pesado de la segunda oleada es el blindado: mismo total, primera oleada intacta", con)
    cong = pg.evaluate("""probe(`(()=>{route.blindado=undefined;route.deco.e.P01=0;via.wave(route,1,1,0);route.deco.e.P01=2;return via.wave(route,2,1,0).map(x=>x.role);})()`)""")
    ok("blindado" not in cong, "la decision se congela al cerrar la puerta: caer el semaforo despues no la cambia", cong)
    cong = pg.evaluate("""probe(`(()=>{route.blindado=undefined;route.deco.e.P01=2;via.wave(route,1,1,0);route.deco.e.P01=0;return via.wave(route,2,1,0).map(x=>x.role);})()`)""")
    ok("blindado" in cong, "y a la inversa: lo decidido al cerrar se mantiene aunque el estado cambie", cong)
    otro = pg.evaluate("""probe(`(()=>{route.safe.index=2;route.blindado=undefined;route.deco.e.P01=2;const r=via.wave(route,2,1,0).map(x=>x.role);route.safe.index=3;return r;})()`)""")
    ok("blindado" not in otro, "solo la plaza lo recibe: otros sectores conservan sus pesados", otro)
    ctx.close()

    # ---------- 2 · el rival: hp 90, rol pesado, limite de tres, asistencia ----------
    ctx, pg, fallos = nueva()
    r = pg.evaluate("""probe(`(()=>{route.deco.e.P01=2;route.blindado=true;assisted=false;wave=1;spawn();wave=1;
      reserve=via.wave(route,2,1,0).map((q,i)=>({role:q.role,edge:q.edge,at:0,y:q.y}));foes=[];reinforce();
      const bl=foes.find(e=>e.blindado);return [foes.length,reserve.length,bl.hp,bl.heavy,bl.guard,bl.runner];})()`)""")
    ok(r == [3, 1, 90, True, True, False], "nace con 90 de vida, rol pesado y guardia; el limite de tres rivales se respeta", r)
    r = pg.evaluate("""probe(`(()=>{assisted=true;foes=[];reserve=[{role:'blindado',edge:1,at:0,y:421}];reinforce();const g=foes[0].guard;assisted=false;return g;})()`)""")
    ok(r is False, "con asistencia empieza sin guardia", r)
    ctx.close()

    # ---------- 3 · el empujon con escudo ----------
    def blind(pg, asis=False, y="p.y", gap=100):
        return pg.evaluate("""a=>probe(`(()=>{cancelAnimationFrame(frame);assisted=${a.asis};p.inv=0;p.hp=100;p.y=421;p.x=400;p.jump=0;p.height=0;p.hurt=0;p.cool=0;p.attack=0;
          foes=[{x:p.x+${a.gap},y:${a.y},hp:90,face:-1,runner:false,heavy:true,guard:${a.guard},blindado:true,cool:0,wind:0,hurt:0,stride:0,attack:0,dash:0,warn:0,rest:0,push:0}];reserve=[];route.locked=true;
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
    # salto
    blind(pg); avanzar(pg, 41)
    pg.evaluate("probe('p.jump=30;p.height=60;0')")
    a = avanzar(pg, 3)
    ok(a[2] == 100, "un salto valido durante la fase activa lo evita", a)
    # interrumpir
    blind(pg); avanzar(pg, 20)
    pg.evaluate("probe('damage(foes[0],10,1,`hit`);0')")
    a = avanzar(pg, 2)
    ok(a[0] is None and a[2] == 100, "golpearlo durante el aviso lo interrumpe", a)
    # no coincide con el aviso de un corredor
    blind(pg)
    pg.evaluate("probe('foes.push({x:p.x+400,y:p.y,hp:32,face:-1,runner:true,heavy:false,guard:false,cool:0,wind:0,hurt:0,stride:0,attack:0,dash:0,warn:30,rest:0,push:0});0')")
    a = avanzar(pg, 3)
    ok(a[0] is None, "no se activa al mismo tiempo que el aviso del corredor", a)
    ok(not fallos, "empujon: sin errores", fallos[:2])
    ctx.close()

    # ---------- 4 · la baja y el baston P02 ----------
    def baja(pg, tipo, evento=True):
        return pg.evaluate("""a=>probe(`(()=>{cancelAnimationFrame(frame);route.deco.e.P01=${a.ev?2:0};route.deco.e.P02=0;route.deco.b=route.deco.b.filter(q=>q.id!=='P02');route.deco.c=route.deco.c.filter(q=>q!=='P02');
          p.x=400;p.y=421;const k0=kills,s0=score;foes=[{x:p.x+120,y:421,hp:90,face:-1,runner:false,heavy:true,guard:false,blindado:${a.ev},cool:0,wind:0,hurt:0,stride:0,attack:0,dash:0,warn:0,rest:0,push:0}];
          damage(foes[0],200,1,'${a.t}');const q=route.deco.b.find(z=>z.id==='P02');return [kills-k0,Math.round(score-s0),q?[q.x,q.y]:null];})()`)""", {"t": tipo, "ev": "true" if evento else "false"})

    ctx, pg, fallos = nueva()
    for tipo in ("hit", "kick", "power", "item", "throw"):
        r = baja(pg, tipo)
        ok(r[0] == 1 and r[2] == [5496, 421],
           "al caer (golpe «%s») cuenta UNA baja y suelta el baston a 24 hacia el jugador, en el corredor" % tipo, r)
    r = baja(pg, "hit", evento=False)
    ok(r[0] == 1 and r[2] is None, "un pesado comun no suelta ningun baston (ruta clasica sin blindado)", r)
    r = baja(pg, "hit")
    pg.evaluate("probe('foes=[{x:p.x+100,y:421,hp:90,face:-1,runner:false,heavy:true,guard:false,blindado:true,cool:0,wind:0,hurt:0,stride:0,attack:0,dash:0,warn:0,rest:0,push:0}];damage(foes[0],200,1,`hit`);0')")
    n = pg.evaluate("probe('route.deco.b.filter(q=>q.id===`P02`).length')")
    ok(n == 1, "una sola caida de P02: nunca un segundo premio", n)
    pts = pg.evaluate("""probe(`(()=>{route.chain=0;route.killStep=-9999;const s=score;foes=[{x:p.x+100,y:421,hp:1,face:-1,runner:false,heavy:true,guard:false,blindado:true,cool:0,wind:0,hurt:0,stride:0,attack:0,dash:0,warn:0,rest:0,push:0}];damage(foes[0],9,1,'hit');return Math.round(score-s);})()`)""")
    ok(pts == 200, "puntua como un pesado (200 base) por la via comun", pts)
    # recogerlo: se ofrece, 6 usos
    pg.evaluate("probe('route.deco.e.P02=0;route.deco.b=[];route.deco.c=[];foes=[{x:p.x+120,y:421,hp:90,face:-1,runner:false,heavy:true,guard:false,blindado:true,cool:0,wind:0,hurt:0,stride:0,attack:0,dash:0,warn:0,rest:0,push:0}];damage(foes[0],200,1,`hit`);0')")
    q = pg.evaluate("probe('route.deco.b.find(z=>z.id===`P02`)')")
    pg.evaluate("q=>probe(`cancelAnimationFrame(frame);foes=[];route.cam=${q.x}-400;p.x=400;p.y=${q.y};p.hp=60;0`)", q)
    pg.evaluate("probe('freeze=0;for(let i=0;i<6;i++)tick();press(`equip`);for(let i=0;i<3;i++)tick();release(`equip`);0')")
    st = pg.evaluate("probe('[p.arma,route.deco.c]')")
    ok(st[0] == {"id": "baston", "usos": 6} and st[1] == ["P02"], "el baston se ofrece y se toma con seis usos", st)
    tabla = pg.evaluate("probe('[via.armas.baston.wind,via.armas.baston.active,via.armas.baston.recover,via.armas.baston.range,via.armas.baston.damage,via.armas.baston.usos,via.armas.baston.blancos]')")
    ok(tabla == [4, 4, 10, 153, 23, 6, 1], "baston retractil: 4/4/10, alcance 153, daño 23, seis usos, un blanco", tabla)
    ok(sorted(pg.evaluate("probe('Object.keys(via.armas)')")) == ["baston", "bate", "letrero", "semaforo"], "sin arma de fuego en este corte")
    # sirena al caer el semaforo
    pg.evaluate("probe('window.__s=0;const o=A.sirena;A.sirena=function(){window.__s++;return o.apply(this,arguments)};0')")
    pg.evaluate("probe('cancelAnimationFrame(frame);route.deco.e.P01=1;route.cam=5520-400-60;p.x=400;p.y=455;p.face=1;p.arma=null;p.cool=0;p.attack=0;foes=[];press(`hit`);for(let i=0;i<4;i++)tick();release(`hit`);for(let i=0;i<40;i++)tick();0')")
    ok(pg.evaluate("window.__s") == 1, "al caer el semaforo suena la sirena distorsionada")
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
        return pg.locator("canvas").first.screenshot()
    h = [foto("false"), foto("true")]
    ok(h[0] != h[1] and len(h[0]) > 1000, "el blindado se dibuja distinto del pesado comun (casco, visor, uniforme)")
    ok(not fallos, "dibujo: sin errores", fallos[:2])
    ctx.close()
    b.close()

ayuda.resumen("test-blindado")
