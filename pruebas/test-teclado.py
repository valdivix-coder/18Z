"""B139 · El teclado: una mano en las flechas, la otra en A, S y D, y la espaciadora para leer, tomar y agarrar.

Pedido de Simón: «para computador la dirección se controlará con la cruz del teclado, y los botones para jugar se podrán usar el A, S y D (el recoger items
o leer cosas se puede hacer con la espaciadora)». Se aprietan teclas de verdad en una pantalla de computador. Lo que se vigila:
 · cada tecla hace lo suyo, en mayúscula también, y se suelta; A sostenida carga el especial; dos flechas a la vez caminan en diagonal;
 · la espaciadora elige sola: tomar, leer o agarrar, en ese orden, y no mueve la página ni deja teclas pegadas;
 · la pantalla muestra las teclas donde están en el teclado, y ninguna indicación nombra las de antes.
"""
import re
from pathlib import Path
from playwright.sync_api import sync_playwright
import ayuda
from ayuda import ok

R = Path(ayuda.RAIZ); SRC = (R / "demo.js").read_text(encoding="utf-8")
INY = SRC.replace("  return {open,prepare", "window.probe=f=>eval(f);return {open,prepare")

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox"]); fallos = []
    pg = b.new_page(viewport={"width": 1280, "height": 720}); pg.set_default_timeout(12000); pg.on("pageerror", lambda e: fallos.append(str(e)))
    pg.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript", body=INY)); pg.goto(ayuda.servidor()); pg.evaluate("ended||toTitle()"); pg.wait_for_selector("#title.ready")
    P = lambda js: pg.evaluate("s=>probe(s)", "(()=>{" + js + "})()")
    K = pg.keyboard

    def abre(via="true"):
        pg.evaluate("(async v=>{if(probe('mode')!=='off')probe('exit()');await Arena.open(GRILLA.find(x=>x.id==='tatan'),v);probe('cancelAnimationFrame(frame)')})(%s)" % via); pg.wait_for_function("Arena.state.mode==='fight'"); P("cancelAnimationFrame(frame);clearInput();route.banner=0;return 0")
    LIMPIO = "clearInput();foes=[];reserve=[];route.locked=false;p.attack=p.cool=p.hurt=p.dodge=p.dodgeCool=p.recover=p.magic=0;p.grip=null;p.ofrece=null;fired=false;queued=null;p.inv=1e9;"

    # ---------- 1 · cada tecla ----------
    abre()
    for tecla, eje, signo in (("ArrowRight", "x", 1), ("ArrowLeft", "x", -1), ("ArrowDown", "y", 1), ("ArrowUp", "y", -1)):
        P(LIMPIO + "p.x=480;p.y=424;return 0"); K.down(tecla); r = P("const a=route.cam+p.x,c=p.y;for(let i=0;i<12;i++)tick();return [route.cam+p.x-a,p.y-c]"); K.up(tecla); q = P("const a=route.cam+p.x,c=p.y;for(let i=0;i<4;i++)tick();return [route.cam+p.x-a,p.y-c,keys.size]")
        v, w = (r[0], r[1]) if eje == "x" else (r[1], r[0]); ok(v * signo > 8 and abs(w) < .01 and q == [0, 0, 0], tecla + " mueve en su dirección y al soltarla se detiene", [r, q])
    P(LIMPIO + "p.x=480;p.y=424;return 0"); K.down("ArrowRight"); K.down("ArrowUp"); r = P("const a=route.cam+p.x,c=p.y;for(let i=0;i<8;i++)tick();return [route.cam+p.x-a,p.y-c]"); K.up("ArrowRight"); K.up("ArrowUp"); ok(r[0] > 5 and r[1] < -5, "dos flechas caminan en diagonal", r)
    for tecla, espera in (("a", "hit"), ("A", "hit"), ("s", "kick"), ("S", "kick")):
        P(LIMPIO + "return 0"); K.down(tecla); r = P("tick();tick();return [p.kind,p.attack>0]"); K.up(tecla); ok(r == [espera, True] and P("return keys.size") == 0, "%s: %s" % (tecla, "puño" if espera == "hit" else "patada"), r)
    P(LIMPIO + "p.y=424;return 0"); K.press("d"); r = P("return [p.dodge>0,p.dodgeTo!==p.dodgeFrom]"); ok(r == [True, True], "D esquiva", r)
    P(LIMPIO + "p.y=424;return 0"); K.down("ArrowUp"); K.press("d"); r = P("return p.dodgeTo<p.dodgeFrom"); K.up("ArrowUp"); ok(r, "D con ↑ esquiva hacia arriba")
    P(LIMPIO + "p.hurt=.3;p.recover=20;return 0"); K.press("d"); r = P("return [p.recover,p.hurt,p.dodge>0]"); ok(r == [0, 0, True], "D también levanta del suelo", r)
    P(LIMPIO + "return 0"); K.down("a"); r = P("for(let i=0;i<chargeTime+4;i++)tick();return [p.usedPower,p.magic>0]"); K.up("a"); ok(r == [True, True], "A sostenida 1,2 segundos lanza el especial", r)
    P(LIMPIO + "return 0"); K.down("ArrowRight"); K.down("a"); r = P("tick();return [...keys].sort()"); K.up("a"); q = P("return [...keys]"); K.up("ArrowRight"); ok(r == ["hit", "right"] and q == ["right"], "se pega caminando: cada tecla se suelta por su cuenta", [r, q])
    P(LIMPIO + "return 0"); K.down("w"); r = P("tick();return keys.size"); K.up("w"); ok(r == 0, "W ya no mueve: A, S y D son para pegar", r)
    for tecla, espera in (("j", "hit"), ("k", "kick")):
        P(LIMPIO + "return 0"); K.down(tecla); r = P("tick();tick();return p.kind"); K.up(tecla); ok(r == espera, "quien estaba acostumbrado a %s puede seguir" % tecla.upper(), r)

    # ---------- 2 · la espaciadora ----------
    P(LIMPIO + "p.x=480;p.y=424;p.face=1;foes=[{x:540,y:424,hp:90,cool:9,wind:0,hurt:0,attack:0,stride:0,face:-1,push:0,rest:0,dash:0,warn:0}];return 0"); K.down(" "); r = P("return [!!p.grip,[...keys]]"); K.up(" "); ok(r == [True, ["grab"]] and P("return keys.size") == 0, "junto a un zombi, agarra y lanza", r)
    P(LIMPIO + "const o=via.armas;p.ofrece={id:'zz',urbano:true,tipo:Object.keys(o)[0],x:0,y:0};window.T=[];window.tomarA=via.tomarArma;via.tomarArma=(r,id)=>{T.push(id);return Object.keys(o)[0];};foes=[{x:p.x+50,y:p.y,hp:90,cool:9,wind:0,hurt:0,attack:0,stride:0,face:-1,push:0,rest:0,dash:0,warn:0}];return 0")
    K.press(" "); r = P("via.tomarArma=tomarA;return [T,p.arma?.usos>0,!!p.grip,keys.size]"); ok(r == [["zz"], True, False, 0], "con algo que tomar a mano, lo toma (y no agarra)", r)
    P(LIMPIO + "p.arma=null;route.safe.index=1;route.cam=1000;p.x=350;for(let i=0;i<3;i++)tick();route.banner=0;draw();return 0"); t = pg.inner_text("#mirar"); K.press(" "); r = P("return [mode,Historia.abierta,keys.size]"); ok(t.startswith("ESPACIO") and r == ["lectura", True, 0], "donde se puede leer, lee, y el botón lo dice", [t, r])
    n = pg.evaluate("Historia.pagina"); pg.wait_for_timeout(420); K.press(" "); q = pg.evaluate("[Historia.pagina,Arena.state.mode,scrollY]"); ok(q[0] != n or q[1] == "fight", "y también pasa las páginas", [n, q]); pg.evaluate("probe(%r)" % ayuda.LEE)
    P("cancelAnimationFrame(frame);" + LIMPIO + "p.x=700;return 0"); r = pg.evaluate("""()=>{const v=[];for(const t of ['keydown','keyup']){const e=new KeyboardEvent(t,{key:' ',bubbles:true,cancelable:true});document.dispatchEvent(e);v.push(e.defaultPrevented);}return v}"""); ok(r == [True, True], "no baja la página ni aprieta un botón que haya quedado elegido con el ratón", r)
    r = pg.evaluate("""()=>{const o=[];for(const m of [{ctrlKey:true},{metaKey:true},{altKey:true}])for(const k of ['a','s','d']){const e=new KeyboardEvent('keydown',{key:k,...m,bubbles:true,cancelable:true});document.dispatchEvent(e);o.push(e.defaultPrevented);}return o}"""); ok(not any(r), "Ctrl+S, Cmd+A y Alt+D quedan para el navegador", r)

    # ---------- 3 · lo que se ve ----------
    P("draw();return 0"); C = pg.evaluate("Object.fromEntries(['hit','kick','dodge','grab','pad'].map(i=>{const r=$(i).getBoundingClientRect(),b=$(i).querySelector('b'),s=$(i).querySelector('.ic:not(.otro)');return [i,{x:r.left,y:r.top,w:r.width,h:r.height,b:b&&getComputedStyle(b).display!=='none'?b.textContent:null,s:!!s&&s.getBoundingClientRect().width>20}]}))")
    ok([C[i]["b"] for i in ("hit", "kick", "dodge", "grab")] == ["A", "S", "D", "ESPACIO"] and all(C[i]["s"] for i in ("hit", "kick", "dodge", "grab")), "cada símbolo lleva su tecla", C)
    ok(C["hit"]["x"] < C["kick"]["x"] < C["dodge"]["x"] and abs(C["hit"]["y"] - C["dodge"]["y"]) < 1 and C["grab"]["y"] > C["hit"]["y"] + C["hit"]["h"] and C["grab"]["w"] > 2.5 * C["hit"]["w"], "y están como en el teclado: A, S, D en fila y la espaciadora abajo, larga", C)
    ok(C["hit"]["w"] < 102 * 720 / 540 * .75, "son más chicos que en el teléfono: aquí no se tocan", C["hit"])
    cajas = [C[i] for i in ("hit", "kick", "dodge", "grab")]; ok(all(a["x"] + a["w"] <= q["x"] or q["x"] + q["w"] <= a["x"] or a["y"] + a["h"] <= q["y"] or q["y"] + q["h"] <= a["y"] for k, a in enumerate(cajas) for q in cajas[k + 1:]), "sin encimarse")
    pg.evaluate("arena.classList.add('lefty')"); r = pg.evaluate("['hit','kick','dodge'].map(i=>$(i).getBoundingClientRect().left)"); pg.evaluate("arena.classList.remove('lefty')"); ok(r[0] < r[1] < r[2] < 400, "con los ataques a la izquierda conservan el orden", r)
    malas = []
    for v in ("alameda", "metro", "combinacion", "linea2"):
        abre("true" if v == "alameda" else repr(v))
        malas += [[v, x] for x in P("""const q=new Set();for(const f of [()=>{p.recover=9},()=>{p.recover=0;p.dodgeCool=9},()=>{p.dodgeCool=0;if(route.via==='alameda')p.arma={id:'bate',usos:2}},()=>{p.arma=null;p.eq=Equipo.nuevo('terremoto')},()=>{p.eq=Equipo.nuevo('parrilla')},()=>{delete p.eq;held=9},()=>{held=0;p.usedHit=1},()=>{p.usedKick=1},()=>{route.banner=0}]){f();draw();q.add(coach.textContent)}return [...q]""")
                  if re.search(r"(^|[^A-ZÁÉÍÓÚÑ])[JKLIE](?=\s*(/|\s{2}))|WASD|TOCA|PALANCA(?! D)|CON D ", x)]
    ok(not malas, "ninguna indicación nombra las teclas de antes ni pide tocar", malas[:4])
    abre(); K.press("Escape"); t = pg.inner_text("#stats"); ok(all(x in t for x in ("Flechas", "A puño", "S patada", "D esquiva", "Espacio")) and "Mantén A" in t, "la pausa las explica todas", t)
    ok(not re.search(r"'WASD|WASD O|MANTÉN J|PULSA J|:'J'|ESPACIO ESQUIVA", SRC + "".join((R / f).read_text(encoding="utf-8") for f in ("game/metro.js", "game/stages.js", "game/ramadas.js", "game/fonda.js"))), "y en el código no queda ninguna de las antiguas")
    ok(not fallos, "sin errores", fallos[:3]); b.close()
ayuda.resumen("test-teclado")
