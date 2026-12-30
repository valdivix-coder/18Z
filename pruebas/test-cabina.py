"""C08 · Del MC Zombie al freno: lo que se guarda, los dedos y los avisos.

test-metro recorre los dos duelos con todos los luchadores. Aqui va lo demas que pide la ficha:
 1 · cerrar la aplicacion en la pelea vuelve al INICIO DEL JEFE, no a Toesca; un guardado antiguo en `parque` sigue valiendo;
 2 · la llegada se acredita recien al frenar, una vez, con un solo bono;
 3 · el freno: caminar a la palanca, apretar muchas veces, mas rapido es mas fuerza, y el anden queda justo en su sitio;
 3 · FRENAR, PAUSA y la lectura responden con la otra mano en la palanca, en las dos manos y en los dos esquemas;
 4 · todo aviso deja una salida, con y sin asistencia, a quien reacciona 0,4 s tarde; y quedarse quieto si duele;
 5 · la pausa congela el ciclo, y cada aviso tambien se lee;
 6 · los tres jefes quedan tendidos en el piso, y la via se dibuja acostada: una sola perspectiva con el piso del vagon.
Los dedos son sinteticos: no reemplaza un telefono.
Por partes, para trabajar: `python3 test-cabina.py guardado`, `dedos`, `freno` o `avisos`. Sin nada, todo."""
import json, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
import ayuda
from ayuda import ok

R = Path(ayuda.RAIZ)
INY = (R / "demo.js").read_text().replace("  return {open,prepare", "window.probe=f=>eval(f);return {open,prepare")
CLAVE = "18z.l2.v1."
BASE = {"version": 2, "hp": 64, "lives": 2, "kills": 60, "score": 9100, "elapsed": 210.5, "best": 14, "assist": False}
TARDE = 24          # pasos: 0,4 s antes de mover un dedo

JALA = "for(let i=0;i<900&&route.tren.fase==='freno';i++){if(i%8===0){press('hit');release('hit');}tick();}"      # apretar 7,5 veces por segundo
PARTE = sys.argv[1] if len(sys.argv) > 1 else ""
toca = lambda n: PARTE in ("", n)

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox"]); URL = ayuda.servidor()

    def nueva(ancho=844, alto=390, consulta=""):
        ctx = b.new_context(viewport={"width": ancho, "height": alto}, is_mobile=True, has_touch=True, service_workers="block")
        pg = ctx.new_page(); pg.set_default_timeout(12000); pg.fallos = []; pg.on("pageerror", lambda e: pg.fallos.append(str(e)))
        pg.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript", body=INY))
        pg.goto(URL + consulta); portada(pg); return pg
    def portada(pg): pg.evaluate("ended||toTitle()"); pg.wait_for_selector("#title.ready")
    run = lambda pg, js: pg.evaluate("s=>probe(s)", "(()=>{" + js + "})()")
    abre = lambda pg, h, v="linea2": pg.evaluate("async a=>{await Arena.open(GRILLA.find(x=>x.id===a[0]),a[1])}", [h, v])
    guarda = lambda pg, h, **k: pg.evaluate("a=>localStorage.setItem(a[0],a[1])", [CLAVE + h, json.dumps({**BASE, "id": h, **k})])
    lee = lambda pg, h: json.loads(pg.evaluate("k=>localStorage.getItem(k)", CLAVE + h) or "null")
    PARA = "cancelAnimationFrame(frame);"
    DONDE = "return [route.tren?.fase??null,route.tren?.e?.hp??null,kills,score,route.safe.lives,p.hp,route.doors,route.safe.index]"

    if toca("guardado"):
        # ---------- 1 y 2 · cerrar, volver y llegar ----------
        pg = nueva(); guarda(pg, "tatan", estacion="toesca", kills=58, score=8000); abre(pg, "tatan")
        ok(run(pg, PARA + "tick();return [route.safe.index,!!route.tren]") == [1, False], "un guardado en Toesca sigue empezando en Toesca")
        run(pg, PARA + "p.inv=9999;for(let i=0;i<9000&&route.safe.index===1;i++){foes=[];reserve=[];tick();}return 0")
        s = lee(pg, "tatan"); ok(s["estacion"] == "parque" and s.get("mc") is True, "al despejar Toesca queda anotado que faltan los jefes", s)
        antes = run(pg, "return [kills,score,route.safe.lives]")
        # una vida perdida en el apagon, antes de que entre el MC
        run(pg, PARA + "for(let i=0;i<200;i++)tick();p.hp=0;resolveRoute();return 0"); pg.click("#retry")
        r = run(pg, PARA + "tick();" + DONDE); ok(r[0] == "entrada" and r[1] == 420 and r[4] == antes[2] - 1 and r[5] == 100, "perder una vida antes del MC lleva a su entrada, con una vida menos", r)
        pg.reload(); portada(pg); pg.wait_for_selector("#retomo:not([hidden])"); pg.tap("#retomoSi")      # la portada ofrece seguir por su cuenta
        pg.wait_for_function("Arena.state.mode==='fight'"); r = run(pg, PARA + "tick();" + DONDE)
        ok(r[0] == "entrada" and r[1] == 420 and r[2:5] == [antes[0], antes[1], antes[2] - 1] and r[6] == 0, "cerrar en la pelea y volver: el MC entero, con los puntos del control y las puertas cerradas", [r, antes])
        pg.evaluate("probe('exit()')")
        for h in pg.evaluate("GRILLA.map(h=>h.id)"):
            guarda(pg, h, estacion="parque", mc=True); abre(pg, h); r = run(pg, PARA + "tick();" + DONDE + ".concat(hero.id,route.speed)")
            ok(r == ["entrada", 420, 60, 9100, 2, 64, 0, 2, h, 1], h + ": retoma al empezar el jefe, con el tren andando", r)
            # cerrar en plena cabina: tampoco se pierde el tramo ni se regala el jefe
            run(pg, PARA + "route.tren.e.hp=0;route.tren.fase='mc';tick();entrarTren('intro');for(let i=0;i<260;i++)tick();return 0")
            s = lee(pg, h); ok(s.get("mc") is True and s["score"] == 9100, h + ": desde la cabina, el guardado sigue siendo el del jefe", s); pg.evaluate("probe('exit()')")
        pg.reload(); portada(pg); guarda(pg, "lamon", estacion="parque", mc=True); abre(pg, "lamon")
        run(pg, PARA + "tick();foes=[];entrarTren('intro');for(let i=0;i<211;i++)tick();route.tren.e.hp=0;freeze=0;tick();score=9500;kills=62;p.x=Cabina.MANDO;" + JALA + "return 0")
        s = lee(pg, "lamon"); ok("mc" not in s and s["estacion"] == "parque" and s["kills"] == 62 and s["score"] == 9500, "al frenar la llegada queda guardada y la marca se va", s)
        pg.reload(); portada(pg); abre(pg, "lamon"); r = run(pg, PARA + "for(let i=0;i<120;i++)tick();" + DONDE)
        ok(r[0] is None and r[2:4] == [62, 9500] and r[6] == 1, "cerrar después de frenar vuelve al Parque, sin repetir jefes", r)
        r = run(pg, PARA + "p.x=800;p.hp=100;for(let i=0;i<400&&mode==='fight';i++)tick();return [mode,score,$('result').textContent,Object.keys(localStorage).filter(k=>k.startsWith('18z.recibo')).length]")
        ok(r == ["result", 11000, "STAGE 2 CLEAR", 1], "se baja una vez: un bono, un cierre y un recibo", r); pg.evaluate("probe('exit()')")
        guarda(pg, "eltono", estacion="parque"); abre(pg, "eltono"); r = run(pg, PARA + "for(let i=0;i<120;i++)tick();" + DONDE)
        ok(r[0] is None and r[6] == 1, "un guardado antiguo en el Parque sigue valiendo como llegada", r); pg.evaluate("probe('exit()')")
        for mal in (1, "true", None, {}):
            guarda(pg, "eltono", estacion="parque", mc=mal); abre(pg, "eltono"); r = run(pg, PARA + "tick();return [route.tren??null,route.safe.mc??null,route.safe.score]"); ok(r == [None, None, 9100], "una marca que no es la nuestra se ignora sin perder la partida: %r" % (mal,), r); pg.evaluate("probe('exit()')")
        # B138 · Simon: «al reiniciar directamente en la pelea con el conductor, el MC Zombie ya debe estar derrotado y el completo listo para ser comido»
        DOS = "return [route.tren?.fase,foes.length,(route.caidos||[]).map(q=>q.tipo),(route.sueltas||[]).map(q=>[q.tipo,q.x-piso(),q.y]),route.speed,score,kills,p.hp]"
        guarda(pg, "lamon", estacion="parque", mc=True); abre(pg, "lamon"); run(pg, PARA + "for(let i=0;i<400&&route.tren?.fase!=='mc';i++)tick();route.tren.e.x=420;route.tren.e.hp=0;score=9700;kills=61;p.hp=33;freeze=0;tick();return 0")
        s = lee(pg, "lamon"); ok(s.get("mc") is True and s.get("sinMc") is True and s["score"] == 9700 and s["kills"] == 61, "vencer a MC Zombie queda guardado en el acto", s)
        pg.reload(); portada(pg)
        if pg.evaluate("!retomo.hidden"): pg.tap("#retomoNo")
        abre(pg, "lamon"); r = run(pg, PARA + "tick();" + DOS)
        ok(r[0] in ("intro", "conductor") and r[2] == ["mc"] and r[5:7] == [9700, 61], "cerrar en la cabina y volver: directo al conductor, con MC Zombie ya en el suelo y sus puntos", r)
        ok([q[0] for q in r[3]] == ["completo"] and 60 < r[3][0][1] < 900 and 400 <= r[3][0][2] <= 452, "y su completo a la vista, al alcance", r[3])
        r = run(pg, "const o=[];p.hp=40;let mc=0;for(let i=0;i<400&&route.tren.fase!=='conductor';i++){tick();if(route.tren.fase==='mc'||route.tren.fase==='entrada')mc++;}o.push(mc,route.tren.fase,route.tren.reloj>3500);const q=route.sueltas[0];route.tren.e.x=900;p.inv=99;p.x=q.x-piso();p.y=q.y;p.hp=40;for(let i=0;i<30;i++)tick();o.push(p.hp,route.sueltas.length);return o")
        ok(r == [0, "conductor", True, 100, 0], "MC Zombie no se repite; el completo se come al pasar y llena la vida", r)
        s = lee(pg, "lamon"); ok(s.get("mc") is True and s.get("sinMc") is True, "la marca sigue hasta frenar el tren", s); pg.evaluate("probe('exit()')")
        guarda(pg, "lamon", estacion="parque", mc=True); abre(pg, "lamon"); r = run(pg, PARA + "tick();return [route.tren?.fase,route.safe.sinMc??null]"); ok(r == ["entrada", None], "quien no lo venció sigue empezando por él", r); pg.evaluate("probe('exit()')")
        for mc, sin in ((True, "si"), (True, 1), (False, True)):
            guarda(pg, "eltono", estacion="parque", mc=mc, sinMc=sin); abre(pg, "eltono"); r = run(pg, PARA + "tick();return [route.tren?.fase??null,route.safe.sinMc??null]"); ok(r == (["entrada", None] if mc else [None, None]), "una marca rara no se salta a MC Zombie: %r" % ((mc, sin),), r); pg.evaluate("probe('exit()')")
        guarda(pg, "eltono", estacion="toesca", mc=True); abre(pg, "eltono"); ok(run(pg, PARA + "tick();return [route.safe.index,!!route.tren]") == [1, False], "y fuera del último tramo tampoco salta nada")
        ok(not pg.fallos, "sin errores", pg.fallos[:2]); pg.context.close()

    if toca("dedos"):
        # ---------- 3 · dos pulgares ----------
        def dedo(cdp, tipo, *q): cdp.send("Input.dispatchTouchEvent", {"type": tipo, "touchPoints": [{"x": x, "y": y, "id": i} for i, x, y in q]})
        def con_palanca(pg, cdp, sel):
            c = "q=>{const r=document.querySelector(q).getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2,r.width,r.height,r.left,r.top,r.right,r.bottom]}"
            palanca = pg.evaluate(c, "#pad") if pg.is_visible("#pad") else [PAL[0], PAL[1]]
            x, y = palanca[0] + 18, palanca[1]; q = pg.evaluate(c, sel)
            if sel == "#fight": q[0] = pg.viewport_size["width"] - PAL[0]      # con gestos: el lado de la accion, no el borde entre zonas
            dedo(cdp, "touchStart", (1, x, y)); pg.wait_for_timeout(70); dedo(cdp, "touchStart", (1, x, y), (2, q[0], q[1])); pg.wait_for_timeout(50)
            dedo(cdp, "touchEnd", (2, q[0], q[1])); pg.wait_for_timeout(120); return q, lambda: (dedo(cdp, "touchEnd"), pg.wait_for_timeout(80))
        for ancho, alto in ((844, 390), (640, 360)):
            for zurda in (False, True):
                for gestos in (False, True):
                    pg = nueva(ancho, alto); cdp = pg.context.new_cdp_session(pg); quien = "%d×%d%s%s" % (ancho, alto, ", mano izquierda" if zurda else "", ", gestos" if gestos else "")
                    PAL = [ancho * (.8 if zurda else .2), alto * .72]
                    if gestos: pg.evaluate("localStorage.setItem('18z.esquema','gestos')"); pg.reload(); portada(pg)
                    pg.evaluate("z=>{$('leftHand').checked=z}", zurda); guarda(pg, "pedrito", estacion="parque", mc=True); abre(pg, "pedrito")
                    run(pg, "p.inv=9999;foes=[];entrarTren('intro');route.tren.t=209;return 0"); pg.wait_for_function("probe('route.tren.fase')==='conductor'")
                    run(pg, "p.inv=9999;return 0"); q, suelta = con_palanca(pg, cdp, "#pause"); m = pg.evaluate("Arena.state.mode"); suelta(); ok(m == "pause", quien + ": PAUSA responde con la palanca tomada", m)
                    pg.wait_for_timeout(560); pg.tap("#retry"); pg.wait_for_function("Arena.state.mode==='fight'"); run(pg, "p.inv=9999;route.tren.e.hp=0;return 0"); pg.wait_for_function("probe('route.tren.fase')==='freno'")
                    run(pg, "p.x=Cabina.MANDO;p.y=426;return 0"); pg.wait_for_selector("#arena.frena"); pg.wait_for_timeout(120)
                    q, suelta = con_palanca(pg, cdp, "#fight" if gestos else "#hit"); r = run(pg, "return [!!route.tren.tira,route.tren.freno?.golpes]"); suelta()
                    ok(r == [True, 1], quien + ": FRENAR responde con la palanca tomada, un golpe por toque", r)
                    if not gestos: ok(min(q[2], q[3]) >= 56 and q[4] >= 0 and q[5] >= 0 and q[6] <= ancho and q[7] <= alto, quien + ": FRENAR mide al menos 56 px y cabe entero", q)
                    ok(not pg.fallos, quien + ": sin errores", pg.fallos[:2]); pg.context.close()
        pg = nueva(); cdp = pg.context.new_cdp_session(pg); abre(pg, "lamami", True); pg.wait_for_function("Arena.state.mode==='fight'")
        run(pg, "foes=[];reserve=[];route.locked=false;route.safe.index=1;route.cam=1000;p.x=350;return 0"); pg.wait_for_selector("#mirar:not([hidden])")
        q, suelta = con_palanca(pg, cdp, "#mirar"); r = pg.evaluate("[Historia.abierta,Historia.pagina]"); suelta(); ok(r == [True, "repite"], "la transmisión se abre con la palanca tomada y no se salta la primera página", r); pg.context.close()

    # ---------- 3 y 6 · el freno, la llegada y los caidos ----------
    if toca("freno"):
        pg = nueva()
        r = pg.evaluate("""()=>{const v={};for(const cada of [0,60,20,10,6]){const d=Cabina.freno.nuevo();let n=0,pierde=0,tope=0;for(;n<3600&&d.q<1;n++){if(cada&&n%cada===0)Cabina.freno.aprieta(d);Cabina.freno.paso(d);if(d.tope<tope||d.q<d.tope/4-1e-9)pierde++;tope=d.tope;}v[cada]=[d.q>=1?n/60:null,pierde];}return v}""")
        ok(r["0"][0] is None and r["20"][0] > r["10"][0] > r["6"][0] and 2 < r["6"][0] < 4 and r["20"][0] < 14, "mientras más seguido se aprieta, antes baja la palanca; sin apretar no baja", r)
        ok(all(x[1] == 0 for x in r.values()), "lo ganado en cada tope no se pierde al descansar", r)
        for h in ("pedrito", "lamon", "falzate"):
            guarda(pg, h, estacion="parque", mc=True, hp=100); abre(pg, h)
            r = run(pg, PARA + """tick();route.tren.e.x=420;route.tren.e.hp=0;const fuera=[],avisos=[],fx=A.fx;A.fx=(k,...a)=>{avisos.push(k);return fx.call(A,k,...a)};
              const mira=()=>{const V=route.vista;if(!V)return;const x=(p.x-V.enc)*V.z;if(x<30||x>930)fuera.push([route.tren?.fase,Math.round(p.x),Math.round(x)]);},paso=()=>{tick();mira();};
              route.tren.fase='mc';paso();const cae=route.caidos.length;for(let i=0;i<70;i++)paso();
              press('right');for(let i=0;i<500&&!enMando();i++)paso();release('right');const aqui=[p.x>=Cabina.MANDO-34,p.y];press('hit');release('hit');
              let alto=0,atras=p.x;while(route.tren.fase==='intro'){paso();alto=Math.max(alto,p.height);}atras-=p.x;
              route.tren.e.x=430;p.inv=99;route.tren.e.hp=0;freeze=0;paso();for(let i=0;i<60;i++)paso();
              const pinta=()=>{const s=[],f=ctx.drawImage;ctx.drawImage=function(im,...a){if(im===art[8])s.push('tendido');if(im===art[7])s.push('de pie');return f.call(this,im,...a)};draw();ctx.drawImage=f;return s;};const muertos=pinta();
              const zoom=route.vista.z,golpeA=score;press('right');for(let i=0;i<600&&!enMando();i++)paso();release('right');const s0=route.suelo;
              """ + JALA.replace("tick()", "paso()") + """const jalado=route.suelo-s0,v=[route.tren.v],puertas=[],s1=route.suelo;let ult=route.tren.v,sube=0,resbala=0;const l0=route.llega;
              while(route.tren){paso();if(route.tren){if(route.tren.v>ult+1e-9)sube++;ult=route.tren.v;resbala=Math.max(resbala,Math.abs((l0-route.llega)-(route.suelo-s1)));}puertas.push(route.doors);}
              const recorre=route.suelo-s1,fin=[route.cam===Linea2.sectors[2].start,route.speed,route.doors,route.detenido];
              for(let i=0;i<60;i++)paso();const abierta=route.doors,baja0=route.stairs;for(let i=0;i<120;i++)paso();const espera=route.stairs;press('left');for(let i=0;i<400&&!route.stairs;i++)paso();release('left');
              A.fx=fx;return {cae,aqui,alto,atras,muertos,zoom,jalado,sube,ult,recorre,resbala,tramo:Cabina.TRAMO,puertas:Math.max(...puertas),fin,abierta,espera,x:p.x,sale:route.stairs>0,cuerpos:route.caidos.map(q=>[q.tipo,q.x]),fuera:fuera.slice(0,4),n:avisos.filter(k=>k==='frenazo').length,topes:avisos.filter(k=>k==='palanca').length};""")
            ok(r["cae"] == 1 and r["aqui"][0] and 406 <= r["aqui"][1] <= 446 and r["alto"] > 40 and r["atras"] > 380, h + ": camina a la cabina, toca la palanca y el conductor lo devuelve volando al vagón", r)
            ok(r["muertos"] == ["tendido", "tendido"] and [q[0] for q in r["cuerpos"]] == ["mc", "conductor"] and abs(r["cuerpos"][0][1] - r["cuerpos"][1][1]) >= 190, h + ": MC Zombie y el conductor quedan muertos en el piso, sin encimarse, hasta bajar", [r["muertos"], r["cuerpos"]])
            ok(r["zoom"] < .7 and not r["fuera"], h + ": la pantalla se abre y quien juega nunca sale de ella", [r["zoom"], r["fuera"]])
            ok(r["jalado"] > 2000 and r["sube"] == 0 and r["ult"] < .01 and abs(r["recorre"] - r["tramo"]) < 12 and r["resbala"] < 12, h + ": la vía avanza mientras se jala, el andén se mueve con los rieles y la frenada termina justo en su sitio", [r["jalado"], r["sube"], r["ult"], r["recorre"], r["tramo"], r["resbala"]])
            ok(r["puertas"] == 0 and r["fin"] == [True, 0, 0, True] and r["abierta"] == 1 and r["espera"] == 0 and r["sale"], h + ": puertas cerradas hasta parar, se abren solas y se baja caminando a la puerta", r)
            ok(r["n"] == 1 and r["topes"] == 4, h + ": un solo frenazo y los cuatro topes de la palanca", [r["n"], r["topes"]]); pg.evaluate("probe('exit()')")
        r = pg.evaluate("""()=>{const l=()=>{const c=document.createElement('canvas');c.width=960;c.height=540;return c.getContext('2d',{willReadFrequently:true})},g=l(),h=l(),b=Linea2.create('tatan',false);Object.assign(b,{safe:{...b.safe,index:2},cam:1620,speed:0,doors:0,anden:1});b.apagon.fase=4;
          Linea2.back(g,{...b,llega:0});Linea2.back(h,{...b});const A=g.getImageData(0,0,960,540).data,B=h.getImageData(0,0,960,540).data;let m=0;for(let i=0;i<A.length;i++)m=Math.max(m,Math.abs(A[i]-B[i]));return m}""")
        ok(r == 0, "el andén que llega y el andén detenido son el mismo dibujo: no salta al parar", r)
        r = pg.evaluate("""()=>{const [u,v]=[480,-376],corte=(a,b,ref)=>{const y1=ref,y2=ref+120,x1=a,x2=Cabina.hacia(a,y2,ref),X1=b,X2=Cabina.hacia(b,y2,ref);const m1=(x2-x1)/(y2-y1),m2=(X2-X1)/(y2-y1),y=y1+(X1-x1)/(m1-m2);return [Math.round(x1+m1*(y-y1)),Math.round(y)]};
          return [corte(0,900,381),corte(1300,1700,494),Math.abs(Cabina.hacia(900,540,381)-(900+(900-480)*.21))<.6]}""")
        ok(r == [[480, -376], [480, -376], True], "piso del vagón y durmientes van al mismo punto de fuga", r)
        guarda(pg, "tatan", estacion="parque", mc=True, hp=100); abre(pg, "tatan"); LISTO = PARA + "tick();entrarTren('intro');while(route.tren.fase==='intro')tick();route.tren.e.hp=0;freeze=0;tick();p.x=Cabina.MANDO;"
        r = run(pg, LISTO + "press('hit','p9');controls.set('hit',9);for(let i=0;i<300;i++)tick();const sin=route.tren.freno.q;assisted=true;for(let i=0;i<500&&route.tren.fase==='freno';i++)tick();controls.delete('hit');return [sin,route.tren.fase]")
        ok(r[0] < .1 and r[1] == "llega", "con asistencia basta mantener apretado; sin ella hay que apretar", r)
        r = run(pg, "cancelAnimationFrame(frame);for(let i=0;i<50;i++)tick();const a=[route.tren.t,route.suelo,route.llega];pause();for(let i=0;i<4;i++)loop(performance.now()+i*200);const b=[route.tren.t,route.suelo,route.llega];resume();cancelAnimationFrame(frame);tick();return [a,b,route.tren.t]")
        ok(r[0] == r[1] and r[2] == r[0][0] + 1, "la pausa congela la frenada", r)
        r = pg.evaluate("""async()=>{A.on=true;A.init();await A.ctx.resume();A.rodar(0,true);for(let i=0;i<80&&!A.metro;i++)await new Promise(r=>setTimeout(r,50));const d=A.metro?.getChannelData(0),sr=A.metro?.sampleRate,rms=(a,b)=>{let s=0;for(let i=a*sr|0;i<b*sr;i++)s+=d[i]*d[i];return Math.sqrt(s/((b-a)*sr))};return [A.metro?.duration,rms(1,5),rms(6.5,7.4),rms(7.7,8.9),rms(9.1,9.2)]}""")
        ok(r[0] and r[0] > 9.3 and min(r[1:]) > .01, "la frenada, las dos puertas y el trinquete traen sonido de verdad", r)
        ok(not pg.fallos, "sin errores", pg.fallos[:2]); pg.context.close()

    if not toca("avisos"): b.close(); ayuda.resumen("test-cabina"); sys.exit(0)

    # ---------- 4 · los avisos, reaccionando tarde ----------
    pg = nueva(); guarda(pg, "pedrito", estacion="parque", mc=True, hp=100); abre(pg, "pedrito")
    ESCENA = PARA + """const suelta=()=>{for(const a of ['left','right','up','down','dodge'])release(a);};assisted=%s;
      const pone=(fase,q)=>{suelta();if(route.tren)route.tren=null;entrarTren(fase==='mc'?'mc':'intro');const d=route.tren;d.fase=fase;d.t=0;if(fase==='conductor'){d.e=rivalTren('conductor');foes=[d.e];}
        Object.assign(p,{hp:100,inv:0,hurt:0,recover:0,dodge:0,dodgeCool:0,height:0,attack:0,cool:0},q);return d;};
      const hacia=y=>{release('up');release('down');if(Math.abs(p.y-y)>3)press(p.y<y?'down':'up');};const sale={},quieto={};
      const prueba=(n,fase,q,pasos,mueve)=>{for(const actua of [true,false]){const d=pone(fase,q);let visto=-1;for(let i=0;i<pasos;i++){const a=mueve.aviso(d);if(a&&visto<0)visto=i;if(actua&&visto>=0&&i-visto>=%d)mueve.haz(d);tick();if(mueve.fin?.(d))break;}
        const o=actua?sale:quieto;(o[n]=o[n]||[]).push(p.hp);}};""" % ("%s", TARDE)
    for asiste in ("false", "true"):
        r = run(pg, ESCENA % asiste + """
          for(const y of [383,395,424,453,465])for(const x of [120,300,480,700])prueba('ondas','mc',{x,y},144,{aviso:d=>d.t>0,haz:d=>hacia(Jefes.LUCIA.carriles[d.libre])});
          for(const lado of [-1,1])for(const y of [395,424,453]){const listo=d=>{if(d.t<144){d.t=144;d.toco=false;d.e.x=480;}return true;};
            prueba('bajo, alejándose','mc',{x:480+lado*70,y},62,{aviso:listo,haz:()=>press(lado>0?'right':'left')});
            for(const cuando of [183,187,191])prueba('bajo, esquivando','mc',{x:480+lado*70,y},62,{aviso:listo,haz:d=>{if(d.t===cuando)press('dodge');}});}
          for(const n of [0,1])for(const y of [383,424,465])for(const x of [560,700])prueba(n?'embestida':'manotazo','conductor',{x,y},260,{aviso:d=>{if(d.t===0&&!d.fin)d.n=n;return d.e.pose===2;},haz:d=>hacia(d.e.y>=424?383:465),fin:d=>d.e.exp});
          suelta();return [sale,quieto];""")
        sale, quieto = r; como = "con asistencia" if asiste == "true" else "sin asistencia"
        for n in ("ondas", "bajo, alejándose", "bajo, esquivando", "manotazo", "embestida"):
            ok(set(sale[n]) == {100}, como + ", " + n + ": quien reacciona 0,4 s tarde sale ileso desde todas partes", sale[n])
            ok(min(quieto[n]) < 100, como + ", " + n + ": y quedarse quieto duele", quieto[n])

    # ---------- 5 · pausa y lectura ----------
    r = run(pg, ESCENA % "false" + """const d=pone('mc',{x:200,y:395});for(let i=0;i<70;i++)tick();const a=[d.t,d.e.hp,p.hp,steps];pause();for(let i=0;i<5;i++)loop(performance.now()+i*200);const b=[d.t,d.e.hp,p.hp,steps];resume();cancelAnimationFrame(frame);tick();return [a,b,d.t]""")
    ok(r[0] == r[1] and r[2] == r[0][0] + 1, "la pausa congela el ciclo del MC y sigue donde iba", r)
    r = run(pg, "const t=d=>pistaTren(d),v={};for(const q of [0,60,150,195,210,340])v[q]=t({fase:'mc',t:q});return [v,t({fase:'conductor',e:{pose:2}}),t({fase:'conductor',e:{pose:4,exp:true}}),t({fase:'freno'}),t({fase:'entrada'})]")
    ok(len(set(r[0].values())) == 6 and all(r[0].values()) and all(r[1:]), "cada aviso también se lee, así que se juega sin sonido", r)
    r = run(pg, ESCENA % "false" + """const f=Jefes.tren.figura,v=[];Jefes.tren.figura=(...a)=>{if(a[1]===art[6])v.push(a[2]);return f(...a);};const d=pone('mc',{x:200,y:395,inv:99});
      while(d.t<144){tick();draw();}Jefes.tren.figura=f;return [v.length,v.every((q,i)=>!i||q>=v[i-1]),new Set(v).size]""")
    ok(r[0] == 180 and r[1] and r[2] == 6, "la onda crece y nunca vuelve atrás: se lee en cada cuadro, sin parpadeo", r)
    for como, fin in (("por golpes", "p.hp=0;resolveRoute()"), ("por tiempo", "route.tren.reloj=1;for(let i=0;i<90&&mode==='fight';i++)tick()")):
        run(pg, PARA + "route.safe.lives=3;p.hp=31;score=9300;kills=61;entrarTren('intro');for(let i=0;i<212;i++)tick();p.hp=p.hp&&23;p.inv=9;" + fin + ";return 0"); m = pg.evaluate("Arena.state.mode"); pg.evaluate("$('retry').click()")
        r = run(pg, PARA + "return [p.hp,route.tren.fase,route.tren.reloj,score,kills]"); ok(m == "life" and r == [100, "intro", 3600, 9300, 61], "perder con el conductor " + como + " vuelve a la cabina con 100 de salud y los puntos de la entrada", [m, r])
    r = run(pg, PARA + """const v={},f=Jefes.tren.figura;for(const [n,y] of [['mc',356],['conductor',367]]){const c=document.createElement('canvas');c.width=c.height=384;const g=c.getContext('2d');g.drawImage(art[n==='mc'?4:7],0,0,384,384,0,0,384,384);const d=g.getImageData(0,0,384,384).data;let a=384,z=0;for(let i=3;i<d.length;i+=4)if(d[i]>40){const q=(i>>2)/384|0;a=Math.min(a,q);z=Math.max(z,q);}
      let h=0;Jefes.tren.figura=(...k)=>{h=k[5];};dibujoTren({tren:n,x:400,y:421,pose:0,face:1});v[n]=Math.round((z-a+1)*h/384);}Jefes.tren.figura=f;return v""")
    ok(165 <= r["conductor"] <= 177 < r["mc"] <= 186, "a la misma escala que los luchadores (177): el conductor no los pasa y el MC apenas", r)
    ok(not pg.fallos, "sin errores", pg.fallos[:2]); pg.context.close(); b.close()
ayuda.resumen("test-cabina")
