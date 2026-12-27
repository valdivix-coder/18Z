"""R15 · Armas de ocasion: bate, letrero y semaforo portatiles (K01, S01, P01).

Lo que se vigila, con la tabla de plan/HISTORIA.md delante:
 · cada pieza sale tras DOS contactos y SOLO se ofrece (E, boton o barrido hacia abajo): se puede pasar de largo;
 · un unico espacio de arma: cambiar reemplaza sin duplicar; usos 5, 3 y 2;
 · el puño usa el implemento con sus pasos de preparar, su alcance, su daño y su tope de blancos;
 · un solo desgaste por ataque que contacta (aunque bloqueen); fallar al aire no gasta; al agotarse vuelve el puño
   solo tras levantar el dedo; sin carga de poder mientras se lleva;
 · el control guarda solo ID y durabilidad validados, solo en un sector despejado; restaurar devuelve el ultimo control;
 · el arma de ocasion NO se transporta a otro escenario; el baston retractil (P02) no existe todavia.
No hay evaluacion humana ni telefono aqui: es un navegador de escritorio.
"""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
import ayuda
from ayuda import ok

SRC = (Path(ayuda.RAIZ) / "demo.js").read_text()
INY = SRC.replace("  return {open,prepare", "window.probe=f=>eval(f);return {open,prepare")
FOE = "{x:p.x+%d,y:p.y,hp:%d,face:-1,runner:false,heavy:%s,guard:%s,cool:30,wind:0,hurt:0,stride:0,attack:0,dash:0,warn:0,rest:0,push:0}"

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox"])

    def nueva(heroe="pedrito"):
        ctx = b.new_context(viewport={"width": 844, "height": 390}, is_mobile=True, has_touch=True)
        pg = ctx.new_page(); pg.set_default_timeout(12000)
        fallos = []; pg.on("pageerror", lambda e: fallos.append(str(e)))
        pg.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript", body=INY))
        pg.goto(ayuda.servidor()); pg.tap("#casaIr"); pg.tap("#skip"); pg.wait_for_selector("#title.ready")
        pg.evaluate("h=>localStorage.setItem('18z.hero',h)", heroe); pg.reload(); pg.wait_for_selector("#title.ready")
        pg.evaluate("h=>{SEL.entrar(true);document.querySelectorAll('#slots .slot')[GRILLA.findIndex(x=>x.id===h)].click()}", heroe); pg.wait_for_timeout(450)
        pg.tap("#goBtn"); pg.wait_for_function("Arena.state.mode==='fight'")
        pg.evaluate("probe('cancelAnimationFrame(frame);p.inv=9999;foes=[];reserve=[];0')")
        return ctx, pg, fallos

    def ir(pg, mundo_x, y=421, index=None, detras=60):
        pg.evaluate("""a=>probe(`(()=>{cancelAnimationFrame(frame);foes=[];reserve=[];route.locked=false;route.cerco=null;""" + ayuda.HECHOS + """
          if(${a.index}!==null)route.safe.index=${a.index};route.cam=${a.x}-${a.d}-400;p.x=400;p.y=${a.y};p.face=1;p.hurt=0;p.cool=0;p.attack=0;})()`)""",
                    {"x": mundo_x, "y": y, "index": "null" if index is None else index, "d": detras})

    def puno(pg, n=1):
        return pg.evaluate("""n=>probe(`(()=>{for(let k=0;k<${n};k++){press('hit');for(let i=0;i<4;i++)tick();release('hit');for(let i=0;i<60;i++)tick();}return 0;})()`)""", n)

    USOS = {"bate": 5, "letrero": 3, "semaforo": 2}

    def tener(pg, tipo, usos=None):
        u = USOS[tipo] if usos is None else usos
        pg.evaluate("probe('p.arma={id:\"%s\",usos:%d};0')" % (tipo, u))

    def golpe(pg, foes_js, release_after=True):
        """Un ataque de puño; devuelve [usos, vidas de los rivales, p.arma]."""
        return pg.evaluate("""f=>probe(`(()=>{p.cool=0;p.attack=0;foes=[${f}];press('hit');for(let i=0;i<4;i++)tick();release('hit');for(let i=0;i<60;i++)tick();
          return [p.arma?p.arma.usos:null,foes.map(e=>e.hp),p.arma?p.arma.id:null];})()`)""", foes_js)

    ctx, pg, fallos = nueva()
    # ---------- 1 · la tabla ----------
    tabla = pg.evaluate("probe('Object.entries(via.armas).filter(([k])=>k!==`baston`).map(([k,a])=>[k,a.wind,a.active,a.recover,a.range,a.damage,a.usos,a.blancos])')")
    ok(tabla == [["bate", 5, 5, 12, 172, 27, 5, 2], ["letrero", 7, 6, 14, 190, 31, 3, 2], ["semaforo", 11, 7, 20, 210, 44, 2, 3]],
       "pasos, alcance, daño, usos y blancos de las tres piezas coinciden con la tabla", tabla)
    ok(pg.evaluate("probe('via.decorado.every(o=>o.id!==`P02`)')"), "P02 (el baston del blindado, R16) no es un objeto fijo del decorado: cae donde cae el rival")

    # ---------- 2 · K01: dos contactos y solo se OFRECE ----------
    ir(pg, 1870, 456, index=1)
    puno(pg)
    e = pg.evaluate("probe('JSON.parse(JSON.stringify(route.deco))')")
    ok(e["e"] == {"K01": 1} and e["b"] == [], "el primer contacto agrieta el cajon: aun no suelta nada", e)
    puno(pg)
    e = pg.evaluate("probe('JSON.parse(JSON.stringify(route.deco))')")
    ok(e["e"] == {"K01": 2} and len(e["b"]) == 1, "el segundo contacto desprende la pieza", e)
    q = e["b"][0]
    pg.evaluate("probe('p.hp=60;0')")
    pg.evaluate("q=>probe(`cancelAnimationFrame(frame);route.cam=${q.x}-400;p.x=400;p.y=${q.y};for(let i=0;i<10;i++)tick();0`)", q)
    st = pg.evaluate("probe('[p.arma||null,p.ofrece&&p.ofrece.tipo,route.deco.b.length]')")
    ok(st == [None, "bate", 1], "con las manos libres NO se toma sola: se ofrece", st)
    ok(pg.evaluate("probe('contextoAbajo().k')") == "toma", "el barrido hacia abajo ofrece «↓ TOMA»")
    igual = pg.evaluate("probe('(()=>{const a=p.ofrece;for(let i=0;i<8;i++)tick();return !!a&&a===p.ofrece;})()')")
    ok(igual, "la oferta es la MISMA entre pasos: el gesto «↓ TOMA» la revalida por identidad (con otra, nunca recogia)")
    pg.evaluate("probe('p.hp=60;0')")
    pg.evaluate("probe('cancelAnimationFrame(frame);route.cam=route.cam-300;for(let i=0;i<10;i++)tick();0')")
    ok(pg.evaluate("probe('[p.arma||null,p.ofrece,route.deco.b.length]')") == [None, None, 1], "se puede pasar de largo: la pieza sigue en el suelo")
    pg.evaluate("q=>probe(`cancelAnimationFrame(frame);route.cam=${q.x}-400;p.x=400;p.y=${q.y};for(let i=0;i<3;i++)tick();press('equip');for(let i=0;i<3;i++)tick();release('equip');0`)", q)
    pg.evaluate("probe('route.banner=0;guidance();0')")
    st = pg.evaluate("probe('[p.arma,route.deco.b.length,route.deco.c]')")
    ok(st[0] == {"id": "bate", "usos": 5} and st[1] == 0 and st[2] == ["K01"], "con E (o el boton) se toma el bate con 5 usos y el ID queda cobrado", st)

    # ---------- 3 · usos, blancos y desgaste ----------
    ir(pg, 2000, 421, index=1); tener(pg, "bate")
    r = golpe(pg, "")
    ok(r[0] == 5, "fallar al aire no gasta un uso", r)
    r = golpe(pg, FOE % (90, 100, "false", "false"))
    ok(r[0] == 4 and r[1] == [73], "un golpe que llega gasta UN uso y hace 27 de daño", r)
    f3 = ",".join([FOE % (120, 100, "false", "false"), FOE % (80, 100, "false", "false"), FOE % (100, 100, "false", "false")])
    r = golpe(pg, f3)
    ok(r[0] == 3 and sorted(r[1]) == [73, 73, 100], "con tres rivales el bate toca a lo sumo a DOS (los mas cercanos): un solo uso", r)
    ok(r[1] == [100, 73, 73], "los dos mas cercanos son los golpeados aunque aparezcan desordenados", r)
    # un zombi con guardia que bloquea tambien cuesta el uso
    r = golpe(pg, FOE % (90, 100, "true", "true"))
    ok(r[0] == 2, "el golpe contra un rival con guardia tambien gasta el uso", r)
    tener(pg, "semaforo")
    r = golpe(pg, f3)
    ok(r[0] == 1 and sorted(r[1]) == [56, 56, 56], "el semaforo (44) alcanza a TRES blancos y gasta un uso", r)
    # agotarse: vuelve el puño, solo tras levantar el dedo
    ago = pg.evaluate("""f=>probe(`(()=>{p.cool=0;p.attack=0;foes=[${f}];press('hit');for(let i=0;i<4;i++)tick();for(let i=0;i<60;i++)tick();const a=[p.arma,fired,keys.has('hit')];release('hit');for(let i=0;i<10;i++)tick();return a;})()`)""", FOE % (90, 100, "false", "false"))
    ok(ago[0] is None and ago[1] is True, "al agotarse el ultimo uso vuelve el puño y el dedo que seguia pulsado NO carga el poder", ago)
    ok(pg.evaluate("probe('held')") == 0, "sin carga acumulada tras agotarse")

    tener(pg, "bate", 3)
    pg.evaluate("probe('route.banner=0;route.locked=true;foes=[{x:p.x+800,y:p.y,hp:100,face:-1,warn:0,rest:0}];steps=9999;p.recover=0;p.grip=null;p.missUntil=0;guidance();0')")
    pista = pg.evaluate("document.getElementById('coach').textContent")
    ok("BATE" in pista and "USOS" in pista, "la pista dice la pieza y los usos que quedan", pista)
    tener(pg, "bate", 1); pg.evaluate("probe('route.banner=0;route.locked=true;foes=[{x:p.x+800,y:p.y,hp:100,face:-1,warn:0,rest:0}];guidance();0')")
    ok("1 USO" in pg.evaluate("document.getElementById('coach').textContent"), "con un solo uso la pista lo avisa")

    # ---------- 4 · pasos de preparar ----------
    def primer_daño(tipo):
        ir(pg, 2000, 421, index=1)
        if tipo: tener(pg, tipo)
        else: pg.evaluate("probe('p.arma=null;0')")
        return pg.evaluate("""f=>probe(`(()=>{foes=[${f}];const h0=foes[0].hp;press('hit');let t=0;let a=-1;for(;t<60;t++){tick();if(foes[0].hp<h0){a=p.age;break;}}release('hit');return a;})()`)""", FOE % (80, 400, "false", "false"))
    base = primer_daño(None)
    ok([primer_daño(t) - base for t in ("bate", "letrero", "semaforo")] == [3, 5, 9],
       "el daño llega tras los pasos de preparar de cada pieza (5, 7 y 11 frente a los 2 del puño)", [base]+[primer_daño(t) for t in ("bate","letrero","semaforo")])

    # ---------- 5 · cambiar: un unico espacio, sin duplicar ----------
    ir(pg, 4140, 390, index=2)
    puno(pg, 2)
    q = pg.evaluate("probe('route.deco.b.find(z=>z.id===`S01`)')")
    ok(q is not None, "S01: dos contactos sueltan la placa como arma")
    tener(pg, "bate", 4)
    pg.evaluate("q=>probe(`cancelAnimationFrame(frame);route.cam=${q.x}-400;p.x=400;p.y=${q.y};for(let i=0;i<3;i++)tick();0`)", q)
    ok(pg.evaluate("probe('[p.ofrece&&p.ofrece.tipo,contextoAbajo().k]')") == ["letrero", "cambia"], "con arma puesta se ofrece «↓ CAMBIA»")
    pg.evaluate("probe('press(`equip`);for(let i=0;i<3;i++)tick();release(`equip`);0')")
    st = pg.evaluate("probe('[p.arma,route.deco.c.includes(`S01`)]')")
    ok(st == [{"id": "letrero", "usos": 3}, True], "cambiar reemplaza el bate por el letrero (3 usos) sin duplicar", st)
    ir(pg, 6720, 455, index=3)
    puno(pg, 2)
    ok(pg.evaluate("probe('route.deco.b.some(z=>z.id===`P01`)')"), "P01: el semaforo averiado suelta un tramo tras dos contactos")

    # ---------- 6 · el control guarda ID y durabilidad, solo en sector despejado ----------
    pg.evaluate("probe('route.safe.index=0;route.safe.kills=0;0')")
    tener(pg, "letrero", 2)
    pg.evaluate("probe('checkpoint(false);0')")
    ok(pg.evaluate("probe('route.safe.arma===undefined')"), "perder vida o pausar no guarda el arma a medias")
    pg.evaluate("probe('checkpoint(true);0')")
    ok(pg.evaluate("probe('route.safe.arma')") == {"id": "letrero", "usos": 2}, "el control de un sector despejado guarda solo ID y usos")
    pg.evaluate("probe('p.arma={id:`bate`,usos:1};0')")
    rec = pg.evaluate("probe('(()=>{const r=via.create(hero.id,true);return r.safe.arma;})()')")
    ok(rec == {"id": "letrero", "usos": 2}, "restaurar devuelve exactamente el ultimo control, no lo gastado despues", rec)
    for nombre, mal in {"id ajeno": {"id": "mazo", "usos": 3}, "usos cero": {"id": "bate", "usos": 0},
                        "usos de mas": {"id": "semaforo", "usos": 9}, "usos texto": {"id": "bate", "usos": "5"},
                        "no es objeto": 7}.items():
        r = pg.evaluate("""m=>probe(`(()=>{const s={...route.safe,arma:${JSON.stringify(m)}};via.save(hero.id,s);const r=via.create(hero.id,true);return [r.safe.arma===undefined,r.safe.hp];})()`)""", mal)
        ok(r[0] and r[1] == 100, "arma guardada invalida (" + nombre + "): se descarta y la partida base sigue", r)
    ok(not fallos, "armas: sin errores", fallos[:2])
    ctx.close()

    # ---------- 7 · el arma no cruza a otro escenario ----------
    ctx, pg, fallos = nueva()
    tener(pg, "semaforo")
    sem = pg.evaluate("probe('JSON.stringify(semillaDeTraspaso())')")
    ok("semaforo" not in sem and "arma" not in sem, "la semilla del traspaso a otro escenario no lleva el arma de ocasion", sem)
    # sin carga de poder mientras se lleva
    ch = pg.evaluate("""probe(`(()=>{p.usedPower=false;press('hit');for(let i=0;i<150;i++)tick();release('hit');return [!!p.usedPower,p.arma&&p.arma.usos];})()`)""")
    ok(ch[0] is False, "con el arma puesta, mantener el puño no lanza el poder", ch)
    # tres golpes seguidos: nunca el golpe de combo del puño
    cb = pg.evaluate("""f=>probe(`(()=>{p.arma={id:'bate',usos:5};p.cool=0;p.attack=0;p.combo=0;foes=[${f}];const h0=foes[0].hp;const d=[];
      for(let k=0;k<3;k++){const a=foes[0].hp;press('hit');for(let i=0;i<4;i++)tick();release('hit');for(let i=0;i<20;i++)tick();d.push(a-foes[0].hp);}return d;})()`)""", FOE % (80, 900, "false", "false"))
    ok(cb == [27, 27, 27], "tres golpes seguidos pegan 27 cada uno (sin el golpe de combo del puño)", cb)
    ctx.close()
    b.close()

ayuda.resumen("test-armas")
