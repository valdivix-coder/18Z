"""R12 · el esquema de GESTOS: un contacto, una intencion.

Dos mitades. La primera prueba el CLASIFICADOR puro (sin navegador de juego) contra las fronteras de
la tabla de plan/GESTOS.md: 12 y 13 px de excursion, 27 y 28 px de barrido, pendientes en el limite 1,35,
pasos 15 y 16, la posicion final antes del toque, la excursion maxima que se conserva, la pista tras dos
fallos. La segunda juega con toques reales (CDP) en el juego: toque, barrido en las cuatro direcciones,
carga y poder, los contextos de «abajo», asistencia, las tres armas, volver a Botones sin perder la
partida y la preferencia local.

Los umbrales son de PARTIDA para la prueba, no mediciones del publico. Esto corre en un navegador de
escritorio: no certifica ningun telefono ni sustituye a la prueba con personas ni a A11.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
import ayuda
from ayuda import ok

SRC = (Path(ayuda.RAIZ) / "demo.js").read_text()
INY = SRC.replace("  return {open,prepare",
                  "window.probe=f=>eval(f);window.crearClasificador=crearClasificador;window.G_=()=>esquema;return {open,prepare")


def abrir(b, ancho=844, alto=390):
    ctx = b.new_context(viewport={"width": ancho, "height": alto}, is_mobile=True, has_touch=True)
    pg = ctx.new_page(); pg.set_default_timeout(12000)
    fallos = []; pg.on("pageerror", lambda e: fallos.append(str(e)))
    pg.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript", body=INY))
    pg.goto(ayuda.servidor()); pg.tap("#casaIr"); pg.tap("#skip"); pg.wait_for_selector("#title.ready")
    pg.evaluate("localStorage.setItem('18z.hero','pedrito')"); pg.reload(); pg.wait_for_selector("#title.ready")
    return ctx, pg, fallos


with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox"])

    # ---------- 1 · el clasificador puro ----------
    ctx, pg, fallos = abrir(b)
    def secuencia(pasos):
        """pasos: lista de (op, ...). Devuelve los eventos de tipo en orden."""
        return pg.evaluate("""pasos=>{const c=crearClasificador(),out=[];
          for(const s of pasos){
            const [op,a,b,t]=s;
            let r=[];
            if(op==='ap')c.apoyar(1,a,b,t);
            else if(op==='mv')r=c.mover(1,a,b,t);
            else if(op==='tk')r=c.tick(a);
            else if(op==='up')r=c.soltar(1,a,b,t);
            else if(op==='cx')r=c.cancelar(1);
            for(const e of r)out.push(e.tipo+(e.dir?':'+e.dir:'')+(e.pista?':pista':''));
          }
          return out;}""", pasos)
    # excursion 12 y 13 px (toque a los 5 pasos)
    ok(secuencia([["ap", 100, 100, 0], ["mv", 112, 100, 3], ["up", 112, 100, 5]]) == ["toque"], "12 px de excursion siguen siendo un toque")
    ok(secuencia([["ap", 100, 100, 0], ["mv", 113, 100, 3], ["up", 113, 100, 5]]) == ["indeterminado"], "13 px de excursion sin barrido valido: indeterminado, sin puño")
    # barrido 27 y 28 px
    ok(secuencia([["ap", 100, 100, 0], ["mv", 127, 100, 4], ["up", 127, 100, 6]]) == ["indeterminado"], "27 px no es barrido")
    ok(secuencia([["ap", 100, 100, 0], ["mv", 128, 100, 4]]) == ["barrido:derecha"], "28 px es barrido y se ejecuta EN CUANTO se cumple")
    ok(secuencia([["ap", 100, 100, 0], ["mv", 72, 100, 4]]) == ["barrido:izquierda"], "28 px a la izquierda: barrido izquierda")
    # pendiente 1,35 (27 contra 20 es exactamente 1,35) y 1,34
    ok(secuencia([["ap", 100, 100, 0], ["mv", 127, 120, 4]]) == ["barrido:derecha"], "pendiente exacta 1,35: el eje horizontal domina")
    ok(secuencia([["ap", 100, 100, 0], ["mv", 127, 120.1, 4], ["up", 127, 120.1, 6]]) == ["indeterminado"], "pendiente 1,34: diagonal sin predominio, no hay ataque")
    ok(secuencia([["ap", 100, 100, 0], ["mv", 100, 70, 4]]) == ["barrido:arriba"], "barrido vertical hacia arriba")
    ok(secuencia([["ap", 100, 100, 0], ["mv", 100, 130, 4]]) == ["barrido:abajo"], "barrido vertical hacia abajo")
    # pasos 15 y 16
    ok(secuencia([["ap", 100, 100, 0], ["mv", 140, 100, 15]]) == ["barrido:derecha"], "paso 15: un barrido valido se acepta")
    ok(secuencia([["ap", 100, 100, 0], ["mv", 140, 100, 16]]) == [], "paso 16: ya no hay barrido (un gesto lento no es un barrido)")
    ok(secuencia([["ap", 100, 100, 0], ["up", 100, 100, 15]]) == ["toque"], "soltar en el paso 15 es un toque")
    ok(secuencia([["ap", 100, 100, 0], ["tk", 15], ["tk", 16]]) == ["mantener"], "desde el paso 16 con poca excursion se mantiene")
    ok(secuencia([["ap", 100, 100, 0], ["tk", 15]]) == [], "en el paso 15 aun no se mantiene")
    ok(secuencia([["ap", 100, 100, 0], ["up", 100, 100, 0]]) == ["toque"], "un toque de menos de un paso cuenta como 1")
    ok(secuencia([["ap", 100, 100, 0], ["up", 140, 100, 15]]) == ["barrido:derecha"], "en el paso 15 el barrido valido gana a la suelta")
    # la posicion FINAL se procesa antes de decidir; la excursion MAXIMA se conserva
    ok(secuencia([["ap", 100, 100, 0], ["up", 140, 100, 3]]) == ["barrido:derecha"], "la posicion final se procesa antes de decidir el toque")
    ok(secuencia([["ap", 100, 100, 0], ["mv", 120, 100, 3], ["mv", 100, 100, 5], ["up", 100, 100, 6]]) == ["indeterminado"],
       "volver al origen no borra la excursion maxima")
    # mantenido: nunca se reconvierte en barrido tardio; soltar antes de completar la carga cancela
    ok(secuencia([["ap", 100, 100, 0], ["tk", 16], ["mv", 160, 100, 20], ["up", 160, 100, 22]]) == ["mantener", "fin-mantener"],
       "mantenido despues del 15, un movimiento posterior no se vuelve un barrido tardio")
    ok(secuencia([["ap", 100, 100, 0], ["up", 100, 100, 17]]) == ["mantener", "fin-mantener"], "soltar tras el 16 aunque no haya pasado el tick: mantiene y termina (carga cancelada)")
    ok(secuencia([["ap", 100, 100, 0], ["mv", 105, 100, 2], ["tk", 16], ["tk", 17]]) == ["mantener"], "mantener ocurre una sola vez")
    ok(secuencia([["ap", 100, 100, 0], ["mv", 121, 100, 3], ["tk", 16]]) == ["indeterminado"], "excursion >12 sin barrido valido al paso 15: indeterminado")
    # una intencion por contacto
    ok(secuencia([["ap", 100, 100, 0], ["mv", 140, 100, 3], ["mv", 100, 160, 5], ["up", 100, 160, 7]]) == ["barrido:derecha", "fin"],
       "tras el barrido no hay mas intenciones: solo el fin")
    ok(secuencia([["ap", 100, 100, 0], ["cx"], ["up", 100, 100, 3]]) == [], "cancelar (pausa, panel, sistema) no convierte el final en golpe")
    # pista tras DOS fallos consecutivos, una vez
    ok(secuencia([["ap", 100, 100, 0], ["up", 120, 100, 3], ["ap", 100, 100, 5], ["up", 120, 100, 8],
                  ["ap", 100, 100, 9], ["up", 120, 100, 11]]) == ["indeterminado", "indeterminado:pista", "indeterminado"],
       "la pista sale tras dos fallos seguidos y una sola vez")
    ok(secuencia([["ap", 100, 100, 0], ["up", 120, 100, 3], ["ap", 100, 100, 5], ["up", 100, 100, 6],
                  ["ap", 100, 100, 9], ["up", 120, 100, 11]]) == ["indeterminado", "toque", "indeterminado"],
       "un acierto entre medias reinicia la cuenta de fallos")
    ok(pg.evaluate("""()=>{const c=crearClasificador();c.apoyar(1,0,0,0);return [c.apoyar(2,5,5,0),c.contacto.id]}""") == [False, 1],
       "un solo contacto de accion a la vez")
    ok(not fallos, "el clasificador no produce errores", fallos[:2])
    ctx.close()

    # ---------- 2 · en el juego, con toques reales ----------
    def jugar(ancho, alto, lefty, esquema="gestos"):
        ctx, pg, fallos = abrir(b, ancho, alto)
        pg.evaluate("SEL.last=GRILLA.find(h=>h.id==='pedrito')")
        pg.evaluate('void Arena.open(SEL.last,false)'); pg.wait_for_function("Arena.state.mode==='fight'")
        pg.evaluate("l=>{leftHand.checked=l;arena.classList.toggle('lefty',l)}", lefty)
        pg.evaluate("probe('p.inv=9999;cancelAnimationFrame(frame)')")
        if esquema == "gestos":
            pg.evaluate("probe('pause()')"); pg.tap("#esqGestos"); pg.evaluate("probe('resume();cancelAnimationFrame(frame)')")
        return ctx, pg, fallos
    def zona(pg, lefty, accion, fx=.5, fy=.5):
        r = pg.evaluate("(()=>{const b=document.getElementById('fight').getBoundingClientRect();return [b.left,b.top,b.width,b.height]})()")
        mitad = (0 if lefty == accion else 1)     # accion a la derecha (diestra) o a la izquierda (zurda)
        # accion: derecha si no es zurda
        izq = (accion and lefty) or ((not accion) and (not lefty))
        x0 = r[0] + (r[2] * .25 if izq else r[2] * .75)
        return x0 + (fx - .5) * r[2] * .3, r[1] + r[3] * fy
    def paso(pg, n):
        pg.evaluate("n=>probe('(()=>{cancelAnimationFrame(frame);for(let i=0;i<'+n+';i++)tick();})()')", n)
    def est(pg):
        return pg.evaluate("""probe(`({kind:p.kind,attack:p.attack,y:p.y,hacia:p.dodgeTo,dodge:p.dodge,grip:!!p.grip,held:held,magic:p.magic,
          x:Math.round(p.x),face:p.face,steps:steps,keys:[...keys],attacks:p.attacks||0,eq:p.eq&&p.eq.tipo,mode:mode,
          proy:proy.length,dx:dx,dy:dy,esq:G_()})`)""")
    def tocar(ses, tipo, *pts):
        try:
            ses.send("Input.dispatchTouchEvent", dict(type=tipo, touchPoints=[dict(x=x, y=y, id=i) for i, x, y in pts]))
        except Exception as e:
            if "Must send a TouchStart" not in str(e): raise
        if tipo == "touchMove":
            import time; time.sleep(0.05)       # los pointermove se entregan alineados con un cuadro del navegador

    for lefty in (False, True):
        mano = "zurda" if lefty else "diestra"
        ctx, pg, fallos = jugar(844, 390, lefty, esquema="botones")
        # Botones por defecto
        ok(est(pg)["esq"] == "botones" and pg.evaluate("localStorage.getItem('18z.esquema')") is None, f"Botones es el predeterminado y no hay preferencia escrita ({mano})")
        ok(pg.evaluate("getComputedStyle(hit).display!=='none' && getComputedStyle(pad).display!=='none'"), f"con Botones se ven los controles clasicos ({mano})")
        ctx.close()
        ctx, pg, fallos = jugar(844, 390, lefty)
        ses = ctx.new_cdp_session(pg)
        ok(est(pg)["esq"] == "gestos", f"la pausa permite elegir Gestos ({mano})")
        ok(pg.evaluate("localStorage.getItem('18z.esquema')") == "gestos", f"la preferencia se guarda tras una eleccion EXPLICITA ({mano})")
        ok(pg.evaluate("['hit','kick','dodge','grab','pad'].every(i=>getComputedStyle(document.getElementById(i)).display==='none')"), f"con Gestos se esconden los controles clasicos ({mano})")
        ax, ay = zona(pg, lefty, True); mx, my = zona(pg, lefty, False)

        def reponer():
            pg.evaluate("probe('p.attack=p.cool=p.hurt=p.recover=p.height=p.dodge=p.dodgeCool=0;p.grip=null;p.magic=0;p.eq=null;p.ofrece=null;held=0;fired=false;queued=null;p.x=420;p.y=420;route&&(route.cam=0)')")
            pg.evaluate("probe('clearInput()')")

        # toque -> puño
        reponer(); tocar(ses, "touchStart", (1, ax, ay)); tocar(ses, "touchEnd"); paso(pg, 2); e = est(pg)
        ok(e["kind"] == "hit" and e["attacks"] >= 0 and e["attack"] > 0, f"un toque es UN puño ({mano})", e)
        # barrido derecha / izquierda -> patada hacia el barrido, aunque se camine al otro lado
        for lado, signo in (("derecha", 1), ("izquierda", -1)):
            reponer(); tocar(ses, "touchStart", (1, ax, ay)); tocar(ses, "touchMove", (1, ax + signo * 40, ay)); paso(pg, 2); e = est(pg)
            ok(e["kind"] == "kick" and e["face"] == signo, f"barrido a la {lado}: patada hacia ese lado ({mano})", e)
            tocar(ses, "touchEnd")
        reponer()
        tocar(ses, "touchStart", (2, mx, my)); tocar(ses, "touchMove", (2, mx + 40, my))     # caminando a la derecha
        tocar(ses, "touchStart", (2, mx + 40, my), (1, ax, ay)); tocar(ses, "touchMove", (2, mx + 40, my), (1, ax - 40, ay)); paso(pg, 1); e = est(pg)
        ok(e["kind"] == "kick" and e["face"] == -1, f"la patada va hacia el barrido aunque se camine al otro lado ({mano})", e)
        tocar(ses, "touchEnd")
        # barrido arriba -> esquiva al carril de ARRIBA, aunque la palanca vaya hacia abajo; no encadena
        reponer(); tocar(ses, "touchStart", (1, ax, ay)); tocar(ses, "touchMove", (1, ax, ay - 40)); paso(pg, 1); e = est(pg)
        ok(e["dodge"] > 0 and e["hacia"] < 419, f"barrido arriba: esquiva al carril de arriba ({mano})", e)
        tocar(ses, "touchEnd")
        j0 = est(pg)["dodge"]; tocar(ses, "touchStart", (1, ax, ay)); tocar(ses, "touchMove", (1, ax, ay - 40)); paso(pg, 1); tocar(ses, "touchEnd")
        ok(est(pg)["dodge"] == j0 - 1, f"a mitad de la esquiva un segundo barrido no la reinicia ({mano})")
        # con la palanca hacia abajo, el barrido arriba igual va arriba
        reponer(); tocar(ses, "touchStart", (2, mx, my)); tocar(ses, "touchMove", (2, mx, my + 40)); tocar(ses, "touchStart", (2, mx, my + 40), (1, ax, ay)); tocar(ses, "touchMove", (2, mx, my + 40), (1, ax, ay - 40)); paso(pg, 1); e = est(pg)
        ok(e["dodge"] > 0 and e["dy"] > 0 and e["hacia"] < e["y"], f"el barrido manda sobre la palanca: arriba es arriba ({mano})", e)
        tocar(ses, "touchEnd")
        # abajo: esquiva por defecto, con etiqueta antes del barrido
        reponer(); tocar(ses, "touchStart", (1, ax, ay))
        et = pg.evaluate("document.getElementById('gestoEtiqueta').textContent")
        ok(et == "↓ ESQUIVA", f"antes del barrido se muestra la etiqueta vigente ({mano})", et)
        tocar(ses, "touchMove", (1, ax, ay + 40)); paso(pg, 1); e = est(pg)
        ok(e["dodge"] > 0, f"barrido abajo sin nada que hacer: esquiva ({mano})", e); tocar(ses, "touchEnd")
        ok(pg.evaluate("document.getElementById('gestoEtiqueta').hidden"), f"la etiqueta desaparece al resolverse ({mano})")
        # abajo: levantarse tiene prioridad
        reponer(); pg.evaluate("probe('p.recover=20;p.hurt=0.2')"); tocar(ses, "touchStart", (1, ax, ay))
        et = pg.evaluate("document.getElementById('gestoEtiqueta').textContent")
        tocar(ses, "touchMove", (1, ax, ay + 40)); paso(pg, 1); e = pg.evaluate("probe('p.recover')")
        ok(et == "↓ LEVÁNTATE" and e == 0, f"abajo con recuperacion: primero levantarse ({mano})", [et, e]); tocar(ses, "touchEnd")
        # abajo: tomar o cambiar equipo (oferta señalada)
        reponer(); pg.evaluate("probe('p.ofrece={tipo:\"terremoto\",id:\"x\",x:300,y:420,elige:true,consume:\"arma\"};')")
        tocar(ses, "touchStart", (1, ax, ay)); et = pg.evaluate("document.getElementById('gestoEtiqueta').textContent")
        pg.evaluate("probe('window.__eq=0;cambiarEquipo=function(){window.__eq++};0')")
        tocar(ses, "touchMove", (1, ax, ay + 40)); paso(pg, 1); tocar(ses, "touchEnd")
        ok(et == "↓ TOMA" and pg.evaluate("window.__eq") == 1, f"con una oferta y manos vacias la etiqueta dice TOMA y el barrido abajo la toma ({mano})", [et, pg.evaluate("window.__eq")])
        reponer(); pg.evaluate("probe('p.eq=Equipo.nuevo(\"terremoto\");p.ofrece={tipo:\"parrilla\",id:\"y\",x:300,y:420,elige:true,consume:\"arma\"};')")
        pg.evaluate("window.__eq=0")
        tocar(ses, "touchStart", (1, ax, ay)); et = pg.evaluate("document.getElementById('gestoEtiqueta').textContent")
        tocar(ses, "touchMove", (1, ax, ay + 40)); paso(pg, 1); tocar(ses, "touchEnd")
        ok(et == "↓ CAMBIA" and pg.evaluate("window.__eq") == 1, f"con equipo y una oferta la etiqueta dice CAMBIA y cambia ({mano})", [et, pg.evaluate("window.__eq")])
        # abajo: agarrar un blanco valido; y si el blanco se aparta, no se agarra a otro
        reponer(); pg.evaluate("probe(`foes=[{x:p.x+60,y:p.y,hp:100,role:'walk',w:0,hurt:0,rest:0,attack:0,warn:0,face:-1,cool:0,speed:1,kind:'walk',guard:false}];reserve=[]`)")
        puede = pg.evaluate("probe('!!canGrab()')")
        ok(puede, f"hay un blanco valido para agarrar ({mano})")
        tocar(ses, "touchStart", (1, ax, ay)); et = pg.evaluate("document.getElementById('gestoEtiqueta').textContent")
        tocar(ses, "touchMove", (1, ax, ay + 40)); paso(pg, 1); e = est(pg)
        ok(et == "↓ AGARRA" and e["grip"], f"barrido abajo con un blanco valido: agarra ({mano})", [et, e])
        tocar(ses, "touchEnd")
        reponer(); pg.evaluate("probe(`foes=[{x:p.x+60,y:p.y,hp:100,role:'walk',w:0,hurt:0,rest:0,attack:0,warn:0,face:-1,cool:0,speed:1,kind:'walk',guard:false}];reserve=[]`)")
        tocar(ses, "touchStart", (1, ax, ay))
        pg.evaluate("probe('foes[0].x=p.x+400')")           # el blanco se aparta
        tocar(ses, "touchMove", (1, ax, ay + 40)); paso(pg, 1); e = est(pg)
        ok(not e["grip"] and e["dodge"] == 0, f"si el blanco deja de ser valido no se agarra a otro ni se esquiva ({mano})", e)
        tocar(ses, "touchEnd")
        # esquiva EXPLICITA con el eje vertical del pulgar de movimiento >= 0,5
        reponer(); pg.evaluate("probe(`foes=[{x:p.x+60,y:p.y,hp:100,role:'walk',w:0,hurt:0,rest:0,attack:0,warn:0,face:-1,cool:0,speed:1,kind:'walk',guard:false}];reserve=[]`)")
        tocar(ses, "touchStart", (2, mx, my)); tocar(ses, "touchMove", (2, mx, my + 30))
        tocar(ses, "touchStart", (2, mx, my + 30), (1, ax, ay)); et = pg.evaluate("document.getElementById('gestoEtiqueta').textContent")
        ok(et == "↓ ESQUIVA", f"con el eje vertical >= 0,5 la esquiva explicita precede al agarre ({mano})", et)
        tocar(ses, "touchEnd")
        # mantener -> carga; soltar antes del 72 cancela; a los 72 un solo especial
        reponer(); tocar(ses, "touchStart", (1, ax, ay)); paso(pg, 20); e = est(pg)
        ok(e["held"] >= 16 and e["attack"] == 0, f"mantener carga sin puño inicial y contando desde el apoyo ({mano})", e)
        paso(pg, 30); tocar(ses, "touchEnd"); paso(pg, 3); e = est(pg)
        ok(e["held"] == 0 and e["magic"] == 0 and e["attack"] == 0, f"soltar antes del 72 cancela la carga, sin ataque ({mano})", e)
        reponer(); tocar(ses, "touchStart", (1, ax, ay)); paso(pg, 71); e71 = est(pg); paso(pg, 3); e73 = est(pg)
        ok(e71["magic"] == 0 and e73["magic"] > 0, f"cero especiales antes del 72 y un especial confirmado a partir de ahi ({mano})", [e71["magic"], e73["magic"]])
        paso(pg, 200); e = est(pg); tocar(ses, "touchEnd")
        ok("hit" not in e["keys"], f"tras el especial se consume el contacto (no se repite al acabar la recarga) ({mano})", e)
        # el dano interrumpe la carga sin ataque residual
        reponer(); tocar(ses, "touchStart", (1, ax, ay)); paso(pg, 30)
        pg.evaluate("probe('p.inv=0;hurtPlayer({x:p.x,y:p.y,face:1},10)')"); paso(pg, 3); tocar(ses, "touchEnd"); paso(pg, 3); e = est(pg)
        ok(e["held"] == 0 and e["magic"] == 0 and e["attack"] == 0, f"el danio que interrumpe la carga la cancela sin ataque al soltar ({mano})", e)
        # indeterminado: sin ataque y pista tras dos intentos fallidos
        reponer(); a0 = est(pg)["attacks"]
        for _ in range(2):
            tocar(ses, "touchStart", (1, ax, ay)); tocar(ses, "touchMove", (1, ax + 18, ay)); paso(pg, 3); tocar(ses, "touchEnd")
        e = est(pg)
        ok(e["attack"] == 0 and e["kind"] != "hit", f"un gesto ambiguo no da puño ({mano})", e)
        pg.evaluate("probe('guidance()')")
        ok("TOCA PARA PEGAR" in pg.evaluate("document.getElementById('coach').textContent"), f"tras dos intentos fallidos sale la pista discreta ({mano})")
        # asistencia: mantener el barrido repite la patada hasta soltar
        reponer(); pg.evaluate("probe('assisted=true')")
        tocar(ses, "touchStart", (1, ax, ay)); tocar(ses, "touchMove", (1, ax + 40, ay)); paso(pg, 1)
        k1 = est(pg)["keys"]; paso(pg, 60); k2 = est(pg)["keys"]
        ok("kick" in k1 and "kick" in k2, f"con asistencia el barrido confirmado repite patada hasta soltar ({mano})", [k1, k2])
        tocar(ses, "touchEnd"); ok("kick" not in est(pg)["keys"], f"y soltar la termina ({mano})")
        pg.evaluate("probe('assisted=false')")
        # tres armas
        for arma, esperado in (("terremoto", "pulso"), ("parrilla", "choripan"), ("bazuca", "empanada")):
            reponer(); pg.evaluate("a=>probe('p.eq=Object.assign(Equipo.nuevo(\"'+a+'\"),{pasos:900,municion:'+(a==='bazuca'?6:2)+',coccion:0,espera:0});foes=[];proy.length=0')", arma)
            tocar(ses, "touchStart", (1, ax, ay)); tocar(ses, "touchEnd"); paso(pg, 12); e = est(pg)
            gasto = pg.evaluate("probe('[p.eq.municion,proy.length,p.attacks||0]')")
            ok(e["eq"] == arma and ((arma == "terremoto" and gasto[2] >= 0) or (arma != "terremoto" and (gasto[0] < (6 if arma == "bazuca" else 2) or gasto[1] > 0))),
               f"un toque con {arma} lo USA (sin puño) ({mano})", [e, gasto])
        # terremoto: toques rapidos respetan la separacion minima de 12 pasos, sin acumular pulsos
        reponer(); pg.evaluate("probe('p.eq=Object.assign(Equipo.nuevo(\"terremoto\"),{pasos:900});foes=[];window.__pul=0;pulsoEquipo=(function(o){return function(){window.__pul++;return o.apply(this,arguments)}})(pulsoEquipo);0')")
        for gap in (4, 14, 3):
            tocar(ses, "touchStart", (1, ax, ay)); tocar(ses, "touchEnd"); paso(pg, gap)
        rapido = pg.evaluate("window.__pul")
        ok(rapido == 2, f"terremoto: toques en los pasos 0, 4 y 18 dan 2 pulsos (los de menos de 12 pasos no se acumulan) ({mano})", rapido)
        # terremoto: sostener mas de 15 pasos da chorro continuo y soltar lo detiene
        reponer(); pg.evaluate("probe('p.eq=Object.assign(Equipo.nuevo(\"terremoto\"),{pasos:900});foes=[];window.__pul=0;0')")
        tocar(ses, "touchStart", (1, ax, ay)); paso(pg, 60); a1 = pg.evaluate("window.__pul"); tocar(ses, "touchEnd"); paso(pg, 2); paso(pg, 40); a2 = pg.evaluate("window.__pul")
        ok(a1 >= 3 and a2 == a1, f"terremoto: sostener da chorro continuo y soltar lo detiene ({mano})", [a1, a2])
        # mantener con bazuca (sin cocina que reponga municion): UN lanzamiento, no repite
        reponer(); pg.evaluate("probe('p.eq=Object.assign(Equipo.nuevo(\"bazuca\"),{pasos:900,municion:6,coccion:0,espera:0});foes=[];proy.length=0')")
        tocar(ses, "touchStart", (1, ax, ay)); paso(pg, 150); tocar(ses, "touchEnd"); paso(pg, 2)
        resto = pg.evaluate("probe('p.eq.municion')")
        ok(resto == 5, f"mantener con bazuca lanza UNA vez y no repite tiros ({mano})", resto)
        # si el equipo cambia despues del apoyo se exige una intencion nueva
        reponer(); pg.evaluate("probe('window.__pul=0;0')")
        tocar(ses, "touchStart", (1, ax, ay)); pg.evaluate("probe('p.eq=Object.assign(Equipo.nuevo(\"terremoto\"),{pasos:900})')"); tocar(ses, "touchEnd"); paso(pg, 5)
        ok(est(pg)["attack"] == 0 and pg.evaluate("window.__pul") == 0, f"un equipo que cambia tras el apoyo no usa otro objeto con el mismo gesto ({mano})", pg.evaluate("window.__pul"))
        # la oferta que cambia entre el apoyo y el barrido no se toma
        reponer(); pg.evaluate("probe('p.ofrece={tipo:\"terremoto\",id:\"a\",x:300,y:420,elige:true,consume:\"arma\"};window.__eq=0;cambiarEquipo=function(){window.__eq++};0')")
        tocar(ses, "touchStart", (1, ax, ay)); pg.evaluate("probe('p.ofrece={tipo:\"parrilla\",id:\"b\",x:320,y:420,elige:true,consume:\"arma\"};0')")
        tocar(ses, "touchMove", (1, ax, ay + 40)); paso(pg, 1); tocar(ses, "touchEnd")
        ok(pg.evaluate("window.__eq") == 0, f"si la oferta señalada cambia tras el apoyo no se toma otra ({mano})", pg.evaluate("window.__eq"))
        # recuperacion que termina entre el apoyo y el barrido: no se esquiva por error
        reponer(); pg.evaluate("probe('p.recover=20;p.hurt=0.2')"); tocar(ses, "touchStart", (1, ax, ay))
        pg.evaluate("probe('p.recover=0;p.hurt=0;p.cool=0')"); tocar(ses, "touchMove", (1, ax, ay + 40)); paso(pg, 1)
        ok(est(pg)["dodge"] == 0, f"si la recuperacion ya termino no se convierte el gesto en otra accion ({mano})", est(pg))
        tocar(ses, "touchEnd")
        # un contacto iniciado en recarga no lanza el especial al vencer esta
        reponer(); pg.evaluate("probe('p.magic=40;0')"); a_0 = est(pg)["attacks"]; tocar(ses, "touchStart", (1, ax, ay)); paso(pg, 130); em = est(pg)
        ok(em["magic"] == 0 and em["attacks"] == a_0, f"un contacto iniciado en recarga no lanza poder al vencer esta ({mano})", em)
        tocar(ses, "touchEnd")
        # movimiento libre: sin deriva, e inversion
        reponer(); x0 = est(pg)["x"]; tocar(ses, "touchStart", (2, mx, my)); tocar(ses, "touchMove", (2, mx + 36, my)); paso(pg, 20)
        x1 = est(pg)["x"]; tocar(ses, "touchEnd"); xs = est(pg)["x"]; paso(pg, 10)
        ok(x1 > x0 + 20 and est(pg)["x"] == xs and est(pg)["dx"] == 0, f"el pulgar de movimiento avanza y al soltar no hay deriva ({mano})", [x0, x1, xs, est(pg)["x"]])
        ok(not fallos, f"gestos {mano}: sin errores", fallos[:2])
        ctx.close()

    # ---------- 3 · volver a Botones, teclado y preferencia ----------
    for lefty in (False, True):
        mano = "zurda" if lefty else "diestra"
        ctx, pg, fallos = jugar(844, 390, lefty)
        pg.evaluate("probe('score=1234;kills=9;p.hp=55')")
        pg.evaluate("probe('pause()')"); pg.tap("#esqBotones")
        e = pg.evaluate("probe('[G_(),score,kills,p.hp,mode]')")
        ok(e == ["botones", 1234, 9, 55, "pause"], f"volver a Botones no toca la partida ({mano})", e)
        ok(pg.evaluate("localStorage.getItem('18z.esquema')") == "botones", f"la vuelta a Botones tambien es una eleccion explicita ({mano})")
        pg.evaluate("probe('resume();cancelAnimationFrame(frame)')")
        ok(pg.evaluate("['hit','kick','dodge','grab','pad'].every(i=>getComputedStyle(document.getElementById(i)).display!=='none')"), f"los botones clasicos vuelven ({mano})")
        pg.keyboard.down("j"); paso(pg, 3); ok(est(pg)["attack"] > 0 or "hit" in est(pg)["keys"], f"el teclado sigue funcionando ({mano})"); pg.keyboard.up("j")
        # la preferencia sobrevive a recargar
        pg.evaluate("probe('pause()')"); pg.tap("#esqGestos"); pg.reload(); pg.wait_for_selector("#title.ready")
        pg.evaluate("SEL.last=GRILLA.find(h=>h.id==='pedrito')"); pg.evaluate('void Arena.open(SEL.last,false)'); pg.wait_for_function("Arena.state.mode==='fight'")
        ok(pg.evaluate("probe('G_()')") == "gestos", f"la preferencia elegida se conserva al recargar ({mano})")
        # escritura imposible: vale la sesion
        pg.evaluate("probe('pause()')"); pg.evaluate("()=>{Storage.prototype.setItem=()=>{throw new Error('lleno')}}")
        pg.tap("#esqBotones"); ok(pg.evaluate("probe('G_()')") == "botones", f"si falla la escritura la eleccion vale durante la sesion ({mano})")
        ok(not fallos, f"volver a Botones {mano}: sin errores", fallos[:2])
        ctx.close()

    # ---------- 4 · la misma secuencia de intenciones al mismo paso, en cada pantalla y mano ----------
    trazas = {}
    for (w, h) in ((568, 320), (640, 360), (844, 390)):
        for lefty in (False, True):
            ctx, pg, fallos = jugar(w, h, lefty)
            ses = ctx.new_cdp_session(pg)
            ax, ay = zona(pg, lefty, True); mx, my = zona(pg, lefty, False)
            pg.evaluate("probe('p.x=420;p.y=420;route&&(route.cam=0)')")
            log = []
            s0 = est(pg)["steps"]
            def marca(nombre):
                e = est(pg); log.append((nombre, e["kind"], e["dodge"] > 0, e["attack"] > 0, e["steps"] - s0))
            tocar(ses, "touchStart", (1, ax, ay)); tocar(ses, "touchEnd"); paso(pg, 1); marca("toque"); paso(pg, 30)
            tocar(ses, "touchStart", (1, ax, ay)); tocar(ses, "touchMove", (1, ax + 40, ay)); paso(pg, 1); marca("patada"); paso(pg, 40)
            tocar(ses, "touchEnd")
            tocar(ses, "touchStart", (1, ax, ay)); tocar(ses, "touchMove", (1, ax, ay - 40)); paso(pg, 1); marca("esquiva"); paso(pg, 80)
            tocar(ses, "touchEnd")
            tocar(ses, "touchStart", (1, ax, ay)); paso(pg, 20); marca("carga"); tocar(ses, "touchEnd")
            trazas[(w, h, lefty)] = log
            ok(pg.evaluate("document.getElementById('gestoEtiqueta').hidden"), f"sin etiqueta residual en {w}x{h} ({'zurda' if lefty else 'diestra'})")
            ok(not fallos, f"{w}x{h} {lefty}: sin errores", fallos[:2])
            ctx.close()
    base = list(trazas.values())[0]
    ok(all(t == base for t in trazas.values()), "las mismas intenciones al mismo paso en 568x320, 640x360 y 844x390, ambas manos", {str(k): v for k, v in trazas.items() if v != base})
    b.close()
ayuda.resumen("test-clasificador")
