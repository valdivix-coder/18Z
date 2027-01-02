"""E06 · La victoria, el final alternativo y sus registros separados.

 · solo la salud de La Vieja Lucía en cero concede la victoria: ni el relevo del Emperador ni dejarla en 1;
 · once victorias posibles y un final alternativo; una derrota corriente no es ninguna de las dos;
 · el bono se paga UNA vez: recargar en la fiesta, en los noticieros o en el resultado, tocar dos veces, volver a mirar
   el final o tener el almacenamiento roto dejan el mismo puntaje y la misma cuenta;
 · la postal dice victoria o intento según el registro, en sus dos tamaños, con y sin soporte para compartir.

Partes: reglas · registro · postal · menus   (sin argumento, todas). No hay telefono ni persona aqui.
"""
import struct, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
import ayuda
from ayuda import ok

PARTES = sys.argv[1:] or ["reglas", "registro", "postal", "menus"]
R = Path(ayuda.RAIZ)
INY = (R / "demo.js").read_text().replace("  return {open,prepare", "window.probe=f=>eval(f);return {open,prepare")
TODOS = ["pedrito", "lamon", "tatan", "lamami", "elboris", "tiaevelyn", "falzate", "soajane", "papito", "abuela", "fiera", "eltono"]
# Un control de la Fonda junto a la grieta, con una campaña entera a cuestas.
CTRL = """h=>Fonda.save(h,{version:1,id:h,hp:78,lives:3,kills:96,score:14250,elapsed:905,best:12,assist:false,index:4,consumos:['corazon','arma'],mesas:{}})"""
LEE = "while(Historia.abierta){const r=performance.now;performance.now=()=>r.call(performance)+1e4;Historia.avanzar();performance.now=r;}cancelAnimationFrame(frame);"

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox"])

    def nueva(extra="", reducido=False, url=None, tam=(844, 390)):
        ctx = b.new_context(viewport={"width": tam[0], "height": tam[1]}, is_mobile=True, has_touch=True, accept_downloads=True, reduced_motion="reduce" if reducido else "no-preference")
        pg = ctx.new_page(); pg.set_default_timeout(9000); fallos = []
        pg.on("pageerror", lambda e: fallos.append(str(e)))
        pg.add_init_script(ayuda.SIN_AVISO + ";" + extra)
        pg.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript", body=INY))
        pg.goto(url or ayuda.servidor(abiertas=True)); portada(pg)
        return ctx, pg, fallos

    def portada(pg):
        pg.evaluate("ended||toTitle()"); pg.wait_for_selector("#title.ready")

    def run(pg, js):
        return pg.evaluate("s=>probe(s)", "(()=>{cancelAnimationFrame(frame);" + js + "})()")

    def abre(pg, h, destino="'fonda'"):
        pg.evaluate("async a=>{if(probe('mode')!=='off')probe('exit()');await Arena.open(GRILLA.find(x=>x.id===a[0]),eval(a[1]));}", [h, destino])

    def ante_lucia(pg, h, vida=5, extra=""):
        """Desde el control: aparece el Emperador, se le vence y se llega a Lucía por el camino del juego."""
        pg.evaluate(CTRL, h); abre(pg, h)
        run(pg, """reset();mode='fight';p.inv=1e9;press('right');for(let i=0;i<900&&!route.duelo;i++)tick();release('right');
          foes[0].hp=301;golpeJefe(foes[0],99,1,'hit');freeze=0;tick();$('omitir').click();cancelAnimationFrame(frame);
          p.inv=1e9;for(let i=0;i<100;i++)tick();const j=foes.find(e=>e.jefe);foes=[j];reserve=[];route.tomadas.add('corazon-relevo');j.hp=%d;p.x=400;p.y=430;p.face=1;j.x=470;j.y=430;p.inv=0;p.hp=78;score=14250;kills=96;now=905;p.best=12;%s""" % (vida, extra))

    GOLPE = "press('hit');for(let i=0;i<30&&!route.fin;i++)tick();release('hit');"      # un puño de verdad, no una llamada al daño
    REG = "h=>{const r=Finales.leer(h);return [r.victoria?.n||0,r.alterno?.n||0,r.derrota?.n||0]}"
    MODO = "Arena.state.mode"

    # ---------- 1 · las reglas de la victoria ----------
    if "reglas" in PARTES:
        ctx, pg, fallos = nueva()
        ok(pg.evaluate("[Fonda.final[0],Fonda.bono,Fonda.sigue,Fonda.premio(100),Fonda.premio(1)]") == ["¡SANTIAGO RESISTE!", False, None, 1500, 1005], "la Fonda es el cierre: 1.000 mas 5 por punto de salud, y no sigue a ninguna parte")
        # ni el relevo ni dejarla en uno
        pg.evaluate(CTRL, "pedrito"); abre(pg, "pedrito")
        r = run(pg, """reset();mode='fight';p.inv=1e9;press('right');for(let i=0;i<900&&!route.duelo;i++)tick();release('right');foes[0].hp=301;golpeJefe(foes[0],99,1,'hit');freeze=0;tick();
          return [mode,!!route.fin,score,route.safe.desenlace||null,Object.keys(Finales.leer('pedrito')).length];""")
        ok(r == ["escena", False, 14250, None, 1], "vencer al Emperador abre el relevo y no concede nada", r)
        ante_lucia(pg, "pedrito", 900)
        r = run(pg, "const j=foes[0];j.hp=30;golpeJefe(j,29,1,'hit');freeze=0;tick();return [j.hp,!!route.fin,score,route.safe.desenlace||null];")
        ok(r == [1, False, 14250, None], "con Lucía en 1 todavía no hay victoria", r)
        ante_lucia(pg, "pedrito")
        r = run(pg, "window.__c=[];const o=Firma.cut;Firma.cut=x=>window.__c.push(x);" + GOLPE + """const a=[!!route.fin,score,route.safe.bono,Fonda.load('pedrito').desenlace,Fonda.load('pedrito').score,foes.length,route.duelo.vencida];
          const x=p.x;press('hit');press('right');for(let i=0;i<60;i++)tick();a.push(p.attack,p.x===x,$('pad').hidden&&$('hit').hidden,window.__c.join());release('hit');release('right');Firma.cut=o;return a;""")
        ok(r == [True, 15640, 1390, "victoria", 15640, 0, True, 0, True, True, "win"], "el puño que la deja en cero paga 1.000 + 5 × salud en ese mismo paso, lo guarda, suena la cuarta nota una vez y suelta los mandos", r)
        # la pausa detiene la fiesta y al volver los mandos siguen fuera
        r = run(pg, "const t=route.fin.t;pause();const m=mode;$('retry').click();cancelAnimationFrame(frame);return [m,route.fin.t===t,mode,$('pad').hidden,$('hit').hidden];")
        ok(r == ["pause", True, "fight", True, True], "la fiesta se puede pausar y sigue donde iba", r)
        r = run(pg, "let n=0;while(mode==='fight'&&n++<400)tick();return [mode,Historia.pagina,report.hidden];")
        ok(r == ["lectura", "senal", True], "termina sola en los noticieros", r)
        vistas = []
        for _ in range(4):
            vistas.append(pg.evaluate("[Historia.pagina,lecSigue.textContent]")); pg.wait_for_timeout(370); pg.tap("#lecSigue")
        ok([v[0] for v in vistas] == ["senal", "acuerdo", "vacio", "amanece"] and vistas[-1][1] == "VER MI RESULTADO  ▸", "cuatro pantallas, una por toque", vistas)
        r = pg.evaluate("[Arena.state.mode,result.textContent,cierreTabla.innerText.replace(/\\s+/g,' '),cierreNota.textContent,retry.textContent,document.getElementById('share').hidden,Arena.state.score]")
        ok(r[0] == "result" and r[1] == "¡SANTIAGO RESISTE!" and "BONO POR SALUD 1390" in r[2] and "GANASTE CON 1 / 11" in r[2] and "015640" in r[2] and "El Toño" in r[3] and r[4] == "JUGAR DE NUEVO" and not r[5] and r[6] == 15640,
           "el resultado cuenta lo que se guardó", r)
        ok(pg.evaluate("Fonda.load('pedrito')") is None and pg.evaluate(REG, "pedrito") == [1, 0, 0], "la partida terminada se suelta y queda UNA victoria en el historial")
        # los dos caen en el mismo paso: manda la jefa en cero
        ante_lucia(pg, "lamon", extra="p.hp=0;")
        r = run(pg, "const v=route.safe.lives;golpeJefe(foes[0],9,1,'hit');freeze=0;tick();tick();return [mode,!!route.fin,p.hp,route.safe.lives===v,route.safe.bono];")
        ok(r == ["fight", True, 1, True, 1005], "si los dos caen en el mismo paso, la victoria vale y no cuesta una vida", r)
        r = run(pg, "const v=route.safe.lives,s=score;golpeJefe({x:0,y:0,hp:0,jefe:'lucia'},9,1,'hit');adjudica('victoria');const uno=score;p.hp=0;resolveRoute();const q=[mode,route.safe.lives===v];p.hp=1;for(let i=0;i<40;i++)tick();return [s,uno,score,route.safe.score,...q,Finales.leer('lamon').victoria.n];")
        ok(r == [15255, 15255, 15255, 15255, "fight", True, 1], "nada de lo que sobre de ese paso quita una vida ni vuelve a pagar", r)
        # el tope del guardado tambien rige aqui
        ante_lucia(pg, "tatan", extra="score=98900;")
        r = run(pg, GOLPE + "return [score,route.safe.bono,Fonda.load('tatan')?.score,Finales.leer('tatan').victoria?.ult.score];")
        ok(r == [99000, 100, 99000, 99000], "un puntaje altisimo no pierde el final: tope de 99.000 y el bono que cupo", r)
        ok(not fallos, "reglas: sin errores de pagina", fallos[:3]); ctx.close()

        # once victorias y un alternativo, cada uno con su control
        ctx, pg, fallos = nueva()
        hechos = {}
        for h in TODOS[:-1]:
            ante_lucia(pg, h)
            hechos[h] = run(pg, GOLPE + "draw();for(let i=0;i<400&&mode==='fight';i++)tick();" + LEE + "return [mode,$('result').textContent,score,route.final?.tipo,$('cierreTabla').textContent.includes('%d / 11')];" % (len(hechos) + 1))
        ok(all(v == ["result", "¡SANTIAGO RESISTE!", 15640, "victoria", True] for v in hechos.values()) and len(hechos) == 11, "once luchadores, once victorias, y la cuenta avanza de 1 / 11 a 11 / 11", hechos)
        pg.evaluate(CTRL, "eltono"); abre(pg, "eltono")
        r = run(pg, "reset();mode='fight';press('right');let n=0;while(mode==='fight'&&n++<1500)tick();release('right');const a=[mode,secuencia,!!route.duelo,!!route.fin];for(let i=0;i<3;i++)$('retry').click();a.push($('result').textContent,score,route.final.tipo);return a;")
        ok(r == ["result", 0, False, False, "FINAL ALTERNATIVO", 14250, "alterno"], "El Toño camina a la grieta y ve su final: sin pelea, sin bono", r)
        cuenta = {h: pg.evaluate(REG, h) for h in TODOS}
        ok(all(cuenta[h] == [1, 0, 0] for h in TODOS[:-1]) and cuenta["eltono"] == [0, 1, 0], "las cuentas no se mezclan: once victorias y un alternativo", cuenta)
        abre(pg, "falzate", "'final'"); run(pg, LEE)
        ok(pg.evaluate("cierreNota.textContent") == "Ganaste con todos. ¡Viva el 18!", "con todo visto, la nota deja de mandar a buscar finales", pg.evaluate("cierreNota.textContent"))
        ok(not fallos, "once recorridos sin errores", fallos[:3]); ctx.close()

        # movimiento reducido: el mismo estado, sin sacudidas; y la cuarta nota es la que faltaba
        ctx, pg, fallos = nueva(reducido=True); ante_lucia(pg, "lamami")
        r = run(pg, GOLPE + "for(let i=0;i<60;i++)tick();const c=()=>{draw();return ctx.canvas.toDataURL();},a=c(),f=p.face;for(let i=0;i<50;i++)tick();return [a===c(),p.face===f,score];")
        ok(r == [True, True, 15640], "con movimiento reducido la fiesta es una imagen quieta", r)
        html, ident = (R / "inicio.html").read_text(), (R / "identidad.js").read_text()
        ok("[293.66,440,349.23]" in html and "event==='win'?[62,69,65,64,74]" in ident, "la fonda corta en re-la-fa y la victoria repite re-la-fa y agrega la cuarta: mi")
        ok(not fallos, "movimiento reducido: sin errores", fallos[:3]); ctx.close()

    # ---------- 2 · el registro: una vez y separado ----------
    if "registro" in PARTES:
        cortes = {"en la fiesta": "for(let i=0;i<30;i++)tick();", "en los noticieros": "for(let i=0;i<400&&mode==='fight';i++)tick();", "en el resultado": "for(let i=0;i<400&&mode==='fight';i++)tick();" + LEE}
        ctx, pg, fallos = nueva()
        for n, (donde, js) in enumerate(cortes.items()):
            h = TODOS[n]; ante_lucia(pg, h); run(pg, GOLPE + js)
            pg.reload(); portada(pg)
            pend = pg.evaluate("h=>[!!Fonda.load(h),SEL.destinoDe(GRILLA.find(x=>x.id===h)),Finales.leer(h).victoria.n]", h)
            ok(pend == ([True, "final", 1] if n < 2 else [False, True, 1]), "cerrar " + donde + ": la victoria ya estaba guardada" + (" y espera su final" if n < 2 else ""), pend)
            ok(pg.evaluate("roster.hidden") == (n == 2) or n, "SEGUIR solo si queda algo que ver")
            for _ in range(2):                         # y mirarlo dos veces no la vuelve a contar
                abre(pg, h, "'fonda'" if n < 2 and _ == 0 else "'final'")
                r = run(pg, "const a=[mode,Historia.pagina,foes.length];" + LEE + "a.push(mode,score,route.final.bono,p.hp,kills);return a;")
                ok(r == ["lectura", "senal", 0, "result", 15640, 1390, 78, 96], "corte " + donde + ", vuelta %d: el mismo final, sin pelea y sin otro bono" % (_ + 1), r)
            ok(pg.evaluate(REG, h) == [1, 0, 0] and pg.evaluate("h=>Fonda.load(h)", h) is None, "corte " + donde + ": sigue siendo UNA victoria")
        # El Toño, cortado en la viñeta
        pg.evaluate(CTRL, "eltono"); abre(pg, "eltono")
        run(pg, "reset();mode='fight';press('right');let n=0;while(mode==='fight'&&n++<1500)tick();release('right');")
        pg.reload(); portada(pg); d = pg.evaluate("SEL.destinoDe(GRILLA.find(x=>x.id==='eltono'))"); abre(pg, "eltono")
        r = run(pg, "const a=[mode,secuencia];$('omitir').click();a.push($('result').textContent,score,Fonda.load('eltono'),route.alterno);return a;")
        ok(d == "final" and r == ["result", 0, "FINAL ALTERNATIVO", 14250, None, True] and pg.evaluate(REG, "eltono") == [0, 1, 0], "El Toño cortado en su viñeta la retoma, y sigue siendo UN final alternativo", [d, r])
        ok(not fallos, "cortes y vueltas: sin errores", fallos[:3]); ctx.close()

        # derrota corriente
        ctx, pg, fallos = nueva()
        ante_lucia(pg, "pedrito", 700, "route.safe.lives=1;p.hp=5;")
        r = run(pg, "window.__c=[];const o=Firma.cut;Firma.cut=x=>window.__c.push(x);p.inv=0;hurtPlayer({face:-1},16);freeze=0;tick();Firma.cut=o;return [mode,$('result').textContent,window.__c.join(),!!route.fin,Fonda.load('pedrito')];")
        g = pg.evaluate("Finales.leer('pedrito')")
        ok(r == ["result", "TE ATRAPARON", "loss", False, None] and "victoria" not in g and g["derrota"]["n"] == 1 and g["derrota"]["ult"]["lugar"] == "La grieta" and g["derrota"]["ult"]["score"] == 14250,
           "caer ante la ultima jefa es una derrota: sin victoria, sin bono, y se anota donde fue", [r, g])
        ok(pg.evaluate("Finales.visto('pedrito')") is None, "y una derrota no abre «VER FINAL»")
        ok(not fallos, "derrota: sin errores", fallos[:3]); ctx.close()

        # el historial se cuida solo
        ctx, pg, fallos = nueva()
        r = pg.evaluate("""()=>{const u={score:900,bono:0,kills:1,hp:9,best:1,etapa:4,assist:false,elapsed:3},o=[];
          o.push(Finales.anota('lamon','victoria','a',u),Finales.anota('lamon','victoria','a',u),Finales.leer('lamon').victoria.n);
          o.push(Finales.anota('lamon','victoria','b',{...u,score:400}),Finales.leer('lamon').victoria.n,Finales.leer('lamon').victoria.mejor,Finales.leer('lamon').victoria.ult.score);
          o.push(Finales.anota('lamon','otra','c',u),Finales.anota('lamon','victoria','',u),Finales.anota('lamon','victoria','d',{...u,score:-1}),Finales.anota('lamon','victoria','d',null),Finales.leer('lamon').victoria.n);
          const d=JSON.parse(localStorage['18z.finales.v1.lamon']);d.alterno={n:'x'};d.victoria.n=2;localStorage['18z.finales.v1.lamon']=JSON.stringify(d);o.push(Object.keys(Finales.leer('lamon')).join());
          for(const m of ['{','null','[]','7','{"v":9}']){localStorage['18z.finales.v1.tatan']=m;o.push(JSON.stringify(Finales.leer('tatan')));}
          return o;}""")
        ok(r == [True, True, 1, True, 2, 900, 400, False, False, False, False, 2, "v,victoria"] + ['{"v":1}'] * 5, "el mismo cierre no suma, lo imposible no entra, y una cuenta dañada no se lleva a las otras", r)
        # un desenlace que no corresponde a ese luchador se descarta sin tirar la partida
        r = pg.evaluate("""()=>{const o=[];for(const [h,d,f] of [['pedrito','alterno','x'],['eltono','victoria','x'],['pedrito','otro','x'],['pedrito','victoria',7],['eltono','alterno',undefined]]){
          localStorage['18z.fonda.v1.'+h]=JSON.stringify({version:1,id:h,sector:'grieta',hp:50,lives:2,kills:3,score:100,elapsed:9,best:1,assist:false,consumos:[],mesas:{},desenlace:d,finId:f});
          const s=Fonda.load(h);o.push([s.hp,s.desenlace||null,s.finId||null]);}return o;}""")
        ok(r == [[50, None, None], [50, None, None], [50, None, None], [50, "victoria", "previo"], [50, "alterno", "previo"]], "un desenlace ajeno o inventado no regala un final", r)
        abre(pg, "eltono"); r = run(pg, "const a=[mode,secuencia];$('omitir').click();return a.concat(Finales.leer('eltono').alterno.id);")
        ok(r == ["result", 0, "previo"], "un final del Toño guardado por una version anterior tambien se retoma", r)
        ok(not fallos, "guardados dañados: sin errores", fallos[:3]); ctx.close()

        # sin almacenamiento
        ctx, pg, fallos = nueva()
        ante_lucia(pg, "elboris")
        r = run(pg, "Storage.prototype.setItem=()=>{throw Error('lleno')};" + GOLPE + "for(let i=0;i<400&&mode==='fight';i++)tick();" + LEE + "return [mode,$('result').textContent,score,Finales.leer('elboris').victoria.n,Finales.visto('elboris')];")
        ok(r == ["result", "¡SANTIAGO RESISTE!", 15640, 1, "victoria"], "con el almacenamiento lleno igual se ve el final, y vale por la sesion", r)
        ok(not fallos, "sin almacenamiento: sin errores", fallos[:3]); ctx.close()

    # ---------- 3 · la postal ----------
    if "postal" in PARTES:
        for soporte in (True, False):
            extra = "window.__env=[];navigator.canShare=d=>!!d.files;navigator.share=async d=>{window.__env.push(d.files[0].name)};" if soporte else "try{delete Navigator.prototype.share;delete Navigator.prototype.canShare}catch{}"
            ctx, pg, fallos = nueva(extra)
            datos = {}
            for caso, h in (("victoria", "lamon"), ("asistida", "falzate"), ("alterno", "eltono"), ("derrota", "tatan")):
                if caso == "alterno":
                    pg.evaluate(CTRL, h); abre(pg, h)
                    run(pg, "reset();mode='fight';press('right');let n=0;while(mode==='fight'&&n++<1500)tick();release('right');$('omitir').click();")
                elif caso == "derrota":
                    ante_lucia(pg, h, 700, "route.safe.lives=1;p.hp=5;"); run(pg, "hurtPlayer({face:-1},16);freeze=0;tick();")
                else:
                    ante_lucia(pg, h, 5, "p.usedAssist=%s;" % str(caso == "asistida").lower()); run(pg, GOLPE + "for(let i=0;i<400&&mode==='fight';i++)tick();" + LEE)
                pg.evaluate("""()=>{const o=CanvasRenderingContext2D.prototype.fillText;window.__t=[];CanvasRenderingContext2D.prototype.fillText=function(s,...a){if(this.canvas.id==='tarjeta')window.__t.push(s);return o.call(this,s,...a);}}""")
                pg.evaluate("document.getElementById('share').click();document.getElementById('share').click()")      # dos toques: una sola postal
                pg.wait_for_selector("#bajar:not([hidden])")
                quien = pg.evaluate("h=>GRILLA.find(x=>x.id===h).nom", h); pts = 14250 if caso in ("alterno", "derrota") else 15640
                txt = pg.evaluate("window.__t.join(' | ')"); res = pg.inner_text("#resumenLogro")
                gana = caso in ("victoria", "asistida")
                ok((("Santiago resiste" in txt) and ("Volveré por más" not in txt) and res.startswith("Santiago resiste")) if gana else ("Volveré por más" in txt and "resiste" not in txt and res.startswith("Nuevo intento")),
                   caso + ": la postal dice " + ("victoria" if gana else "intento"), [txt, res])
                ok(quien + "   /   Gran Fonda Gran" in txt and str(pts).zfill(7) in txt and ("ASISTIDO" if caso == "asistida" else "NORMAL") in txt and str(pts) in res,
                   caso + ": concuerdan nombre, lugar, modo y puntaje", txt)
                for boton, alto in (("#historia", 1920), ("#post", 1350)):
                    pg.evaluate("document.getElementById('estadoLogro').textContent=''"); pg.tap(boton); pg.wait_for_function("/^(Historia|Publicación)/.test(document.getElementById('estadoLogro').textContent)")
                    with pg.expect_download() as d: pg.evaluate("document.getElementById('bajar').click()")
                    cab = Path(d.value.path()).read_bytes()[:24]
                    datos[caso, alto] = (struct.unpack(">II", cab[16:24]), d.value.suggested_filename)
                    ok(datos[caso, alto] == ((1080, alto), "18Z-%s-4-%d-%d.png" % (h, pts, alto)), caso + ": PNG de 1080 × %d" % alto, datos[caso, alto])
                    ok(pg.is_visible("#enviar") == soporte, caso + ": COMPARTIR " + ("aparece" if soporte else "no aparece sin soporte"), alto)
                    if boton == "#historia" and soporte:
                        ok(pg.evaluate("window.__env.length") == list(("victoria", "asistida", "alterno", "derrota")).index(caso), "nada se envia solo")
                        pg.tap("#enviar"); pg.wait_for_function("n=>window.__env.length===n", arg=list(("victoria", "asistida", "alterno", "derrota")).index(caso) + 1)
                pg.evaluate("document.getElementById('cerrarPostal').click()")
                ok(pg.evaluate("Arena.state.score") == pts and pg.is_visible("#retry"), caso + ": cerrar la postal vuelve al mismo resultado")
            ok(not fallos, "postales: sin errores" + ("" if soporte else ", sin soporte"), fallos[:3]); ctx.close()
        # perder en cualquier otra parte tambien da su postal de intento (el boton existia y no hacia nada)
        ctx, pg, fallos = nueva(); mal = {}
        for v, etapa in (("true", 1), ("'metro'", 2), ("'combinacion'", 2), ("'linea2'", 2), ("'ramadas'", 3)):
            abre(pg, "pedrito", v)
            run(pg, "reset();mode='fight';route.safe.lives=1;p.hp=1;p.inv=0;score=300;hurtPlayer({face:1},9);freeze=0;tick();")
            pg.evaluate("document.getElementById('share').click()"); pg.wait_for_selector("#bajar:not([hidden])")
            s = [pg.inner_text("#resumenLogro"), pg.get_attribute("#bajar", "download")]
            if not s[0].startswith("Nuevo intento") or "-%d-" % etapa not in s[1]: mal[v] = s
            pg.evaluate("document.getElementById('cerrarPostal').click()")
        ok(not mal, "perder en la calle, el Metro o las ramadas tambien abre su postal de intento", mal)
        ok(pg.evaluate("Finales.leer('pedrito').derrota.n") == 5, "y cada derrota se anota una vez")
        ok(not fallos, "postal de derrota: sin errores", fallos[:3]); ctx.close()

    # ---------- 4 · los menus: seguir, volver a mirar y empezar otra ----------
    if "menus" in PARTES:
        ctx, pg, fallos = nueva("try{localStorage.setItem('hero','pedrito')}catch{}")
        pg.evaluate(CTRL, "pedrito"); ante_lucia(pg, "pedrito"); run(pg, GOLPE + "for(let i=0;i<30;i++)tick();")
        pg.reload(); portada(pg); pg.tap("#cta"); pg.wait_for_selector("#pg-sel.on")
        pg.evaluate("document.querySelectorAll('#slots .slot')[GRILLA.findIndex(h=>h.id==='pedrito')].click()")
        r = pg.evaluate("[goBtn.textContent,alameda.hidden,verFinal.hidden,document.querySelector('[data-final]')?.getAttribute('aria-label')]")
        ok(r == ["VER MI FINAL ▸", False, True, "Pedrito, jugable, ya ganó"], "con el final sin mirar, es la accion principal; la calle queda al lado", r)
        pg.tap("#goBtn"); pg.wait_for_function(MODO + "==='lectura'")
        ok(pg.evaluate("Historia.pagina") == "senal", "y abre los noticieros, no la pelea")
        pg.wait_for_timeout(400); pg.tap("#lecSalta"); pg.wait_for_function(MODO + "==='result'")
        pg.evaluate("document.getElementById('retry').click()"); ok(pg.evaluate(MODO) == "result", "el toque que cierra los noticieros no puede empezar otra partida")
        pg.wait_for_timeout(700); pg.evaluate("document.getElementById('retry').click();document.getElementById('retry').click()")
        pg.wait_for_function(MODO + "==='fight'")
        r = pg.evaluate("probe('[route.via,route.safe.lives,score,kills,p.hp,!!route.fin,$(\"pad\").hidden]')")
        ok(r == ["alameda", 3, 0, 0, 100, False, False], "JUGAR DE NUEVO empieza una campaña limpia en la Alameda, con los mandos puestos", r)
        ok(pg.evaluate(REG, "pedrito") == [1, 0, 0], "sin borrar la victoria")
        # con dos acciones, las dos caben enteras (la segunda quedaba bajo el borde). Desde la selección nueva (B171) ALAMEDA
        # va arriba de CONTINUAR: se mide que no se crucen, en cualquier orden.
        pg.evaluate("probe('exit()')"); pg.evaluate("Metro.save('tatan',{version:1,id:'tatan',index:1,hp:50,lives:2,kills:1,score:9,elapsed:1,best:0,assist:false})")
        pg.evaluate("SEL.entrar(true);document.querySelectorAll('#slots .slot')[GRILLA.findIndex(h=>h.id==='tatan')].click()")
        r = pg.evaluate("[goBtn,alameda].map(e=>{const r=e.getBoundingClientRect();return [e.hidden,r.height>=44,r.bottom<=innerHeight]}).concat([((a,b)=>[a.bottom<=b.top||a.top>=b.bottom||a.right<=b.left||a.left>=b.right])(alameda.getBoundingClientRect(),goBtn.getBoundingClientRect())])")
        ok(r == [[False, True, True], [False, True, True], [True]], "CONTINUAR y ALAMEDA caben enteros, sin taparse", r); pg.evaluate("SEL.salir()")
        # CAMBIAR despues de un final lleva a la campaña entera, no a la Fonda
        abre(pg, "pedrito", "'final'"); run(pg, LEE); pg.tap("#change"); pg.wait_for_selector("#pg-sel.on")
        r = pg.evaluate("[document.querySelector('#pg-sel h1').textContent,verFinal.hidden,goBtn.textContent]")
        ok(r[0] == "ELIGE TU PERSONAJE" and r[1] is False and r[2] != "VER MI FINAL ▸", "CAMBIAR vuelve a la campaña entera, y el final visto queda en su propio boton", r)
        caja = pg.evaluate("(()=>{const q=e=>{const r=e.getBoundingClientRect();return [r.left,r.top,r.right,r.bottom]},v=q(verFinal),c=(a,b)=>a[0]<b[2]&&a[2]>b[0]&&a[1]<b[3]&&a[3]>b[1];return [v[3]-v[1]>=44,c(v,q(sndBtn)),c(v,q(goBtn)),[...slots.children].some(s=>c(v,q(s)))]})()")
        ok(caja == [True, False, False, False], "VER FINAL mide 44 px o mas y no tapa ni queda tapado", caja)
        pg.tap("#verFinal"); pg.wait_for_function(MODO + "==='lectura'"); pg.evaluate("Historia.saltar()")
        ok(pg.evaluate(MODO) == "result" and pg.evaluate(REG, "pedrito") == [1, 0, 0], "y mirarlo otra vez no suma otra victoria")
        pg.evaluate("document.getElementById('exit').click()"); pg.wait_for_selector("#title.ready")
        ok(pg.evaluate("Arena.state.mode") == "off", "PORTADA sale del resultado")
        # una campaña terminada no estorba a la siguiente
        ante_lucia(pg, "lamami"); run(pg, GOLPE + "for(let i=0;i<30;i++)tick();"); pg.evaluate("probe('exit()')"); abre(pg, "lamami", "'ramadas'")
        ok(pg.evaluate("probe('confirmado()')") is True, "llegar otra vez a la Fonda no pregunta si reemplazar una partida ya terminada")
        r = pg.evaluate("(()=>{probe('exit()');Metro.save('lamami',{...Metro.load('lamami'),version:1,id:'lamami',index:1,hp:50,lives:2,kills:1,score:9,elapsed:1,best:0,assist:false});return SEL.destinoDe(GRILLA.find(x=>x.id==='lamami'));})()")
        ok(r == "final", "si falta mirar un final, va primero", r)
        abre(pg, "lamami", "'final'"); run(pg, LEE); r = pg.evaluate("(()=>{probe('exit()');return SEL.destinoDe(GRILLA.find(x=>x.id==='lamami'));})()")
        ok(r == "metro", "y una vez visto, la campaña nueva se sigue sin que estorbe", r)
        abre(pg, "lamon", "'final'"); ok(pg.evaluate("probe('route.via')") == "alameda", "pedir un final que no existe abre la campaña de siempre")
        ok(not fallos, "menus: sin errores", fallos[:3]); ctx.close()
        # la zona de pruebas
        ctx, pg, fallos = nueva(url=ayuda.servidor(abiertas=True) + "?niveles=1#elegir")
        r = pg.evaluate("(()=>{const m=document.getElementById('niveles');if(!m.open)m.showModal();return [...m.querySelectorAll('button')].map(b=>b.getBoundingClientRect()).every(r=>r.bottom<=m.getBoundingClientRect().bottom&&r.height>=36);})()")
        ok(r, "los nueve destinos y sus dos salidas caben en la ventana", r)
        for h, modo in (("pedrito", "lucia"), ("eltono", None)):
            pg.evaluate("document.querySelector('[data-nivel=final]').click()"); pg.wait_for_selector("#pg-sel.on")
            pg.evaluate("h=>document.querySelectorAll('#slots .slot')[GRILLA.findIndex(x=>x.id===h)].click()", h); pg.tap("#goBtn"); pg.wait_for_function(MODO + "==='fight'")
            r = pg.evaluate("probe('[route.via,route.duelo?.jefe||null,foes[0]?.hp||0,score]')")
            ok(r == ["fonda", modo, 60 if modo else 0, 12000], "PRUEBAS lleva directo al final de " + h, r)
            if h == "pedrito":
                r = run(pg, "p.inv=1e9;for(let i=0;i<120;i++)tick();foes=foes.filter(e=>e.jefe);foes[0].hp=5;foes[0].x=p.x+70;foes[0].y=p.y;p.face=1;" + GOLPE + "for(let i=0;i<400&&mode==='fight';i++)tick();" + LEE + "return [mode,$('result').textContent];")
            else:
                r = run(pg, "press('right');let n=0;while(mode==='fight'&&n++<900)tick();release('right');$('omitir').click();return [mode,$('result').textContent];")
            ok(r == ["result", "¡SANTIAGO RESISTE!" if modo else "FINAL ALTERNATIVO"], "y termina en su final", r)
            pg.evaluate("probe('exit()')")
        ok(not fallos, "zona de pruebas: sin errores", fallos[:3]); ctx.close()
    b.close()

ayuda.resumen("test-final" + ("" if len(sys.argv) < 2 else " " + " ".join(PARTES)))
