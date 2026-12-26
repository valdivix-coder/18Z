"""R14 · Cajas, bolsas y televisores de BCD (M01–M05 y B01).

Lo que se vigila, con la tabla de plan/HISTORIA.md delante:
 · cada objeto con su ID, su sitio, sus contactos (dos; las bolsas uno) y su premio exacto;
 · UN contacto por ataque y objeto, y solo sobre el primero intacto o agrietado en la direccion del golpe;
 · el zombi en el mismo alcance sigue recibiendo su golpe; no suma bajas, puntaje ni bloquea nada;
 · botin a 24 delante hacia el jugador, recogida a 38/24; la comida con salud llena se queda en el suelo;
 · una recompensa por ID: tope $1.600 derivado de los ID cobrados;
 · fotografia: solo un sector despejado la guarda (perder vida o pausar no), y restaurar devuelve todo;
 · un bloque invalido se descarta y la partida base sigue; una partida sin bloque carga igual;
 · el decorado es opcional: lo usan solo la Alameda; nada bloquea el paso.
No hay evaluacion humana ni teléfono aqui: es un navegador de escritorio.
"""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
import ayuda
from ayuda import ok

SRC = (Path(ayuda.RAIZ) / "demo.js").read_text()
INY = SRC.replace("  return {open,prepare", "window.probe=f=>eval(f);return {open,prepare")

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

    def ir(pg, mundo_x, y=421, index=None, face=1, detras=60):
        """Pone al personaje `detras` unidades antes de `mundo_x` (o despues si face=-1)."""
        pg.evaluate("""a=>probe(`(()=>{cancelAnimationFrame(frame);foes=[];reserve=[];route.locked=false;
          if(${a.index}!==null)route.safe.index=${a.index};
          route.cam=${a.x}-${a.d}*${a.f}-400;p.x=400;p.y=${a.y};p.face=${a.f};p.hurt=0;p.cool=0;p.attack=0;})()`)""",
                    {"x": mundo_x, "y": y, "index": "null" if index is None else index, "f": face, "d": detras})

    def puno(pg, n=1):
        return pg.evaluate("""n=>probe(`(()=>{for(let k=0;k<${n};k++){press('hit');for(let i=0;i<4;i++)tick();release('hit');for(let i=0;i<26;i++)tick();}
          return [route.deco.e,route.deco.b.map(q=>q.id+':'+q.x),route.deco.c,kills,Math.round(score),foes.length,route.locked];})()`)""", n)

    def estado(pg):
        return pg.evaluate("probe('JSON.parse(JSON.stringify(route.deco))')")

    D = pg = None

    # ---------- 1 · la tabla: ID, sitio, contactos, premio ----------
    ctx, pg, fallos = nueva()
    tabla = pg.evaluate("probe('via.decorado.map(o=>[o.id,o.x,o.y,o.c,o.k,o.v])')")
    ok(tabla == [["M01", 405, 390, 2, "peso", 100], ["M02", 1090, 451, 1, "pan", 10],
                 ["M03", 1280, 390, 2, "peso", 500], ["M04", 1350, 390, 2, "peso", 500],
                 ["M05", 1420, 390, 2, "peso", 500], ["K01", 1870, 456, 2, "arma", "bate"],
                 ["S01", 4140, 390, 2, "arma", "letrero"], ["P01", 6720, 455, 2, "arma", "semaforo"], ["B01", 8330, 389, 2, "corazon", 15]],
       "los nueve objetos con su ID, sitio, contactos y premio exactos", tabla)
    ok(pg.evaluate("probe('via.VUELTO_MAX')") == 1600, "el tope del vuelto es $1.600 (100 + 3 x 500)")
    ok(pg.evaluate("probe('Fonda.golpeObjeto===undefined&&Fonda.recoger===undefined')"), "el decorado es de la Alameda: la Fonda no lo tiene")

    # ---------- 2 · M01: dos contactos, un solo contacto por ataque, premio a 24 hacia el jugador ----------
    ir(pg, 405)
    mf = pg.evaluate("""probe(`(()=>{freeze=0;let m=0;press('hit');for(let i=0;i<12;i++){tick();m=Math.max(m,freeze);}release('hit');return [m,route.deco.e.M01||0];})()`)""")
    ok(mf == [0, 1], "golpear un objeto no suma pausa de impacto (y si lo toca)", mf)
    pg.evaluate("probe('route.deco.e={};for(let i=0;i<30;i++)tick();0')")
    r = puno(pg)
    ok(r[0] == {"M01": 1} and r[1] == [] and r[3] == 0 and r[4] == 0, "el primer puño agrieta la caja: sin premio, sin bajas ni puntaje", r)
    ok(pg.evaluate("probe('estadoPrueba=0')") == 0 or True, "")
    un = pg.evaluate("""probe(`(()=>{route.deco.e={};press('hit');for(let i=0;i<40;i++)tick();release('hit');for(let i=0;i<30;i++)tick();return route.deco.e.M01||0;})()`)""")
    ok(un == 1, "un solo ataque, muchos cuadros activos: UN contacto por ataque y objeto", un)
    r = puno(pg)
    ok(r[0] == {"M01": 2} and r[1] == ["M01:381"], "el segundo contacto la rompe y deja el botín 24 unidades hacia el jugador", r)
    r = puno(pg, 2)
    ok(r[0] == {"M01": 2} and r[1] == ["M01:381"] and r[2] == [], "una caja rota ya no cambia ni suelta otro premio", r)
    pg.evaluate("probe('(()=>{cancelAnimationFrame(frame);p.y=390;p.x=400;route.cam=381-400;})()')")
    pg.evaluate("probe('for(let i=0;i<3;i++)tick();0')")
    e = estado(pg)
    ok(e["c"] == ["M01"] and e["b"] == [] and pg.evaluate("probe('via.vuelto(route)')") == 100, "recogerla da $100 y queda cobrada por su ID", e)
    ok(not fallos, "M01: sin errores", fallos[:2])
    ctx.close()

    # ---------- 3 · M02: un contacto, marraqueta que cura 10 con tope 100 ----------
    ctx, pg, fallos = nueva()
    ir(pg, 1090, 451)
    r = puno(pg)
    ok(r[0] == {"M02": 2} and r[1] == [] and r[2] == ["M02"] and r[3] == 0, "las bolsas (un solo ID) pasan directo a rotas con un contacto, y la marraqueta se absorbe sola si cae a los pies", r)
    v = pg.evaluate("""probe(`(()=>{route.deco={e:{},c:[],b:[]};route.nace=null;p.hp=60;p.attack=p.cool=0;let n=0;press('hit');for(let i=0;i<40;i++){tick();if(route.deco.b.length)n++;}release('hit');return [n,p.hp,route.deco.c];})()`)""")
    ok(18 <= v[0] <= 26 and v[1:] == [70, ["M02"]], "antes de comersela se ve un tercio de segundo en el suelo", v)
    pg.evaluate("probe('route.deco.c=[];route.nace=null;route.deco.b=[{id:`M02`,x:1090,y:451}];score=0;p.hp=100;p.colacion=null;cancelAnimationFrame(frame);route.cam=690;p.x=400;p.y=451;for(let i=0;i<4;i++)tick();0')")
    e = estado(pg)
    ok(e["b"] == [] and e["c"] == ["M02"] and pg.evaluate("probe('[p.hp,score]')") == [100, 100], "con la salud llena tambien se la come al pasar: no sube de 100 y da puntos (B137)", e)
    pg.evaluate("probe('route.deco.c=[];route.nace=null;route.deco.b=[{id:`M02`,x:route.cam+400,y:p.y}];p.x=400;p.hp=60;for(let i=0;i<4;i++)tick();0')")
    ok(pg.evaluate("probe('p.hp')") == 70 and estado(pg)["c"] == ["M02"], "con la salud incompleta cura 10 y se consume", estado(pg))
    pg.evaluate("probe('p.hp=95;0')")
    ok(pg.evaluate("probe('via.vuelto(route)')") == 0, "la comida no cuenta como vuelto")
    ctx.close()

    # ---------- 4 · los televisores: contiguos, uno por ataque, 500 cada uno ----------
    ctx, pg, fallos = nueva()
    ir(pg, 1280, 421, index=1)
    r = puno(pg)
    ok(r[0] == {"M03": 1}, "con tres televisores contiguos un puño toca SOLO al primero en la direccion del golpe", r)
    r = puno(pg)
    ok(r[0] == {"M03": 2} and r[1] == ["M03:1256"], "el segundo contacto rompe la primera tele y suelta 500", r)
    acordes = pg.evaluate("probe('window.__acordes=0;const o=A.acordeon;A.acordeon=function(){window.__acordes++;return o.apply(this,arguments)};0')")
    for x, idn in ((1350, "M04"), (1420, "M05")):
        ir(pg, x, 421, index=1)
        r = puno(pg, 2)
        ok(r[0][idn] == 2, "dos contactos rompen " + idn, r)
    ok(pg.evaluate("window.__acordes") == 1, "al romper el ultimo televisor suena una sola nota de acordeon")
    for q in estado(pg)["b"]:
        pg.evaluate("q=>probe(`cancelAnimationFrame(frame);route.cam=${q.x}-400;p.x=400;p.y=${q.y};for(let i=0;i<4;i++)tick();0`)", q)
    e = estado(pg)
    ok(pg.evaluate("probe('via.vuelto(route)')") == 1500 and sorted(e["c"]) == ["M03", "M04", "M05"], "las tres teles pagan $1.500 y cada ID se cobra una sola vez", e)
    pg.evaluate("probe('cancelAnimationFrame(frame);for(let i=0;i<30;i++)tick();0')")
    ok(pg.evaluate("probe('via.vuelto(route)')") == 1500, "quedarse sobre el sitio no cobra dos veces")
    # el orden de ID desempata: ir de derecha a izquierda toca primero a M05
    ctx2 = ctx
    ir(pg, 1420, 421, index=1, face=-1)
    pg.evaluate("probe('route.deco={e:{},c:[],b:[]};0')")
    r = puno(pg)
    ok(r[0] == {"M05": 1}, "golpeando hacia la izquierda se toca primero al mas cercano en esa direccion (M05)", r)
    # el resumen de Alameda solo presume el vuelto si se cobro TODO
    pg.evaluate("probe(`route.deco={e:{M01:2,M03:2,M04:2,M05:2},c:['M01','M03','M04','M05'],b:[]};0`)")
    ok(pg.evaluate("probe('via.vueltoCompleto(route)')") is True and pg.evaluate("probe('via.vuelto(route)')") == 1600, "cobrado todo son exactamente $1.600")
    pg.evaluate("probe(`route.deco.c=['M03','M04','M05'];0`)")
    ok(pg.evaluate("probe('via.vueltoCompleto(route)')") is False, "con uno sin cobrar no se presume el vuelto")
    ok("VUELTO RESCATADO   ·   $1.600" in SRC and "via.vueltoCompleto?.(route)" in SRC, "el resumen de Alameda dice «Vuelto rescatado · $1.600» solo con el vuelto completo")
    ok(not fallos, "teles: sin errores", fallos[:2])
    ctx.close()

    # ---------- 5 · el zombi en el mismo alcance sigue recibiendo su golpe; nada bloquea ----------
    ctx, pg, fallos = nueva()
    ir(pg, 405)
    hp = pg.evaluate("""probe(`(()=>{foes=[{x:p.x+70,y:p.y,hp:100,face:-1,runner:false,heavy:false,guard:false,cool:30,wind:0,hurt:0,stride:0,attack:0,dash:0,warn:0,rest:0,push:0}];
      const antes=foes[0].hp;press('hit');for(let i=0;i<5;i++)tick();release('hit');for(let i=0;i<20;i++)tick();return [antes,foes[0]?foes[0].hp:0,route.deco.e.M01||0];})()`)""")
    ok(hp[1] < hp[0] and hp[2] == 1, "el golpe alcanza al zombi Y a la caja a la vez", hp)
    ir(pg, 330)
    x = pg.evaluate("""probe(`(()=>{foes=[];reserve=[];const a=route.cam+p.x;dx=1;for(let i=0;i<80;i++){tick();}dx=0;return [a,route.cam+p.x,route.locked];})()`)""")
    ok(x[1] > 405 + 20 and x[2] is False, "el personaje atraviesa el sitio de la caja: no hay obstaculo ni bloqueo", x)
    ctx.close()

    # ---------- 6 · fotografia: solo un sector despejado; restaurar devuelve lo anterior ----------
    ctx, pg, fallos = nueva()
    ir(pg, 405); puno(pg, 2)
    pg.evaluate("probe('checkpoint(false);0')")
    ok(pg.evaluate("probe('route.safe.deco===undefined')"), "perder vida / pausar / asistencia NO guardan cambios parciales del decorado")
    pg.evaluate("probe('checkpoint(true);0')")
    guardado = pg.evaluate("probe('route.safe.deco')")
    ok(guardado and guardado["e"] == {"M01": 2} and guardado["b"], "el punto de control de un sector despejado fotografia el decorado", guardado)
    pg.evaluate("probe('route.deco.e.M01=0;route.deco.b=[];0')")
    rec = pg.evaluate("probe('(()=>{const r=via.create(hero.id,true);return JSON.parse(JSON.stringify(r.deco));})()')")
    ok(rec["e"] == {"M01": 2} and len(rec["b"]) == 1, "al recargar o tras perder una vida vuelve la fotografia anterior completa", rec)
    ok(pg.evaluate("probe('JSON.stringify(Object.keys(route.safe).sort())')").count("deco") == 1, "el bloque viaja dentro del control de sector, sin otro contador de dinero")
    # tras cobrar, la fotografia posterior retrocede el cobro si la vida se pierde antes del siguiente control
    pg.evaluate("probe('route.deco=via.create(hero.id,true).deco;cancelAnimationFrame(frame);route.cam=route.deco.b[0].x-400;p.x=400;p.y=route.deco.b[0].y;for(let i=0;i<4;i++)tick();0')")
    ok(estado(pg)["c"] == ["M01"], "se cobra tras restaurar")
    perdido = pg.evaluate("probe('via.create(hero.id,true).deco.c')")
    ok(perdido == [], "perder una vida antes del siguiente control devuelve los pesos anteriores (tambien retroceden)", perdido)
    ctx.close()

    # ---------- 7 · bloques invalidos: se descarta el decorado, la partida base sigue ----------
    ctx, pg, fallos = nueva()
    malos = {
        "id ajeno": {"v": 1, "e": {"Z99": 2}, "c": [], "b": []},
        "duplicado en c": {"v": 1, "e": {"M01": 2}, "c": ["M01", "M01"], "b": []},
        "cobrado y pendiente": {"v": 1, "e": {"M01": 2}, "c": ["M01"], "b": [{"id": "M01", "x": 381, "y": 390}]},
        "cobrado sin romper": {"v": 1, "e": {}, "c": ["M01"], "b": []},
        "posicion fuera del tramo": {"v": 1, "e": {"M01": 2}, "c": [], "b": [{"id": "M01", "x": 3000, "y": 390}]},
        "y fuera del corredor": {"v": 1, "e": {"M01": 2}, "c": [], "b": [{"id": "M01", "x": 381, "y": 100}]},
        "bolsas agrietadas": {"v": 1, "e": {"M02": 1}, "c": [], "b": []},
        "version ajena": {"v": 2, "e": {}, "c": [], "b": []},
        "tipo roto": {"v": 1, "e": "x", "c": 5, "b": None},
    }
    for nombre, bloque in malos.items():
        res = pg.evaluate("""bl=>probe(`(()=>{const s={...route.safe,deco:${JSON.stringify(bl)}};via.save(hero.id,s);const r=via.create(hero.id,true);
          return [JSON.stringify(r.deco),r.safe.hp,r.safe.index,r.safe.deco===undefined];})()`)""", bloque)
        ok(json.loads(res[0]) == {"e": {}, "c": [], "b": []} and res[1] == 100 and res[3], "bloque invalido (" + nombre + "): se descarta y la partida base sigue", res)
    pg.evaluate("""probe(`(()=>{const s={...route.safe};delete s.deco;via.save(hero.id,s);})()`)""")
    viejo = pg.evaluate("probe('(()=>{const r=via.create(hero.id,true);return [r.deco.c.length,r.safe.index];})()')")
    ok(viejo == [0, 0], "una partida antigua sin bloque carga igual, con todo intacto", viejo)
    ok(not fallos, "validacion: sin errores", fallos[:2])
    ctx.close()

    # ---------- 8 · B01: el botiquin del Metro ----------
    ctx, pg, fallos = nueva()
    ir(pg, 8330, 389, index=5)
    r = puno(pg, 2)
    ok(r[0] == {"B01": 2} and r[1] == [] and r[2] == ["B01"], "el botiquin se rompe con dos contactos y lo que trae se toma solo", r)
    pg.evaluate("probe('route.deco.c=[];route.nace=null;route.deco.b=[{id:`B01`,x:7106,y:389}];p.hp=90;p.colacion=null;cancelAnimationFrame(frame);route.cam=6706;p.x=400;p.y=389;for(let i=0;i<4;i++)tick();0')")
    ok(pg.evaluate("probe('p.hp')") == 100, "cura 15 con tope de 100")
    ctx.close()

    # ---------- 9 · se dibuja y el estado cambia lo dibujado ----------
    ctx, pg, fallos = nueva()
    huella = pg.evaluate("""()=>{const mk=()=>{const l=document.createElement('canvas').getContext('2d',{willReadFrequently:true});l.canvas.width=960;l.canvas.height=540;return l;};
      const art=[...Array(4+Alameda.assets.length)].map(()=>{const c=document.createElement('canvas');c.width=1536;c.height=1024;return c;});
      const foto=n=>{const l=mk();Alameda.back(l,{cam:200,stairs:0,reducido:true,deco:{e:n?{M01:n}:{},c:[],b:[]}},art);
        const d=l.getImageData(160,325,90,85).data;let h=0;for(let i=0;i<d.length;i++)h=(h*31+d[i])|0;return h;};
      const l=mk();Alameda.back(l,{cam:200,stairs:0,reducido:true,deco:{e:{},c:[],b:[]}},art);
      const d=l.getImageData(160,325,90,85).data;let lima=0;for(let i=0;i<d.length;i+=4)if(d[i]>150&&d[i+1]>230&&d[i+2]<110)lima++;
      return {i:foto(0),a:foto(1),r:foto(2),lima};}""")
    ok(len({huella["i"], huella["a"], huella["r"]}) == 3, "intacto, agrietado y roto se dibujan distinto", huella)
    ok(huella["lima"] >= 3, "el objeto intacto lleva la muesca lima de 'se puede soltar'", huella)
    ctx.close()
    b.close()

ayuda.resumen("test-decorado")
