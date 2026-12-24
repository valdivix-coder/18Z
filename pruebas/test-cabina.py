"""C08 · Del MC Zombie al freno: lo que se guarda, los dedos y los avisos.

test-metro recorre los dos duelos con los ocho luchadores. Aqui va lo demas que pide la ficha:
 1 · cerrar la aplicacion en la pelea vuelve al INICIO DEL JEFE, no a Toesca; un guardado antiguo en `parque` sigue valiendo;
 2 · la llegada se acredita recien al frenar, una vez, con un solo bono;
 3 · FRENAR, PAUSA y la lectura responden con la otra mano en la palanca, en las dos manos y en los dos esquemas;
 4 · todo aviso deja una salida, con y sin asistencia, a quien reacciona 0,4 s tarde; y quedarse quieto si duele;
 5 · la pausa congela el ciclo, y cada aviso tambien se lee.
Los dedos son sinteticos: no reemplaza un telefono.
Por partes, para trabajar: `python3 test-cabina.py guardado`, `dedos` o `avisos`. Sin nada, todo."""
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
        run(pg, PARA + "tick();foes=[];entrarTren('intro');for(let i=0;i<211;i++)tick();route.tren.e.hp=0;freeze=0;tick();score=9500;kills=62;press('hit');release('hit');return 0")
        s = lee(pg, "lamon"); ok("mc" not in s and s["estacion"] == "parque" and s["kills"] == 62 and s["score"] == 9500, "al frenar la llegada queda guardada y la marca se va", s)
        pg.reload(); portada(pg); abre(pg, "lamon"); r = run(pg, PARA + "for(let i=0;i<120;i++)tick();" + DONDE)
        ok(r[0] is None and r[2:4] == [62, 9500] and r[6] == 1, "cerrar después de frenar vuelve al Parque, sin repetir jefes", r)
        r = run(pg, PARA + "p.x=800;p.hp=100;for(let i=0;i<400&&mode==='fight';i++)tick();return [mode,score,$('result').textContent,Object.keys(localStorage).filter(k=>k.startsWith('18z.recibo')).length]")
        ok(r == ["result", 11000, "STAGE 2 CLEAR", 1], "se baja una vez: un bono, un cierre y un recibo", r); pg.evaluate("probe('exit()')")
        guarda(pg, "eltono", estacion="parque"); abre(pg, "eltono"); r = run(pg, PARA + "for(let i=0;i<120;i++)tick();" + DONDE)
        ok(r[0] is None and r[6] == 1, "un guardado antiguo en el Parque sigue valiendo como llegada", r); pg.evaluate("probe('exit()')")
        for mal in (1, "true", None, {}):
            guarda(pg, "eltono", estacion="parque", mc=mal); abre(pg, "eltono"); r = run(pg, PARA + "tick();return [route.tren??null,route.safe.mc??null,route.safe.score]"); ok(r == [None, None, 9100], "una marca que no es la nuestra se ignora sin perder la partida: %r" % (mal,), r); pg.evaluate("probe('exit()')")
        guarda(pg, "eltono", estacion="toesca", mc=True); abre(pg, "eltono"); ok(run(pg, PARA + "tick();return [route.safe.index,!!route.tren]") == [1, False], "y fuera del último tramo tampoco salta nada")
        ok(not pg.fallos, "sin errores", pg.fallos[:2]); pg.context.close()

    if toca("dedos"):
        # ---------- 3 · dos pulgares ----------
        def dedo(cdp, tipo, *q): cdp.send("Input.dispatchTouchEvent", {"type": tipo, "touchPoints": [{"x": x, "y": y, "id": i} for i, x, y in q]})
        def con_palanca(pg, cdp, sel):
            c = "q=>{const r=document.querySelector(q).getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2,r.width,r.height,r.left,r.top,r.right,r.bottom]}"
            palanca = pg.evaluate(c, "#pad") if pg.is_visible("#pad") else [PAL[0], PAL[1]]
            x, y = palanca[0] + 18, palanca[1]; q = pg.evaluate(c, sel)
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
                    pg.wait_for_timeout(560); pg.tap("#retry"); pg.wait_for_function("Arena.state.mode==='fight'"); run(pg, "p.inv=9999;route.tren.e.hp=0;return 0"); pg.wait_for_selector("#frenar:not([hidden])")
                    q, suelta = con_palanca(pg, cdp, "#frenar"); r = run(pg, "return [!!route.detenido,route.tren??null]"); suelta()
                    ok(r == [True, None], quien + ": FRENAR responde con la palanca tomada", r)
                    ok(min(q[2], q[3]) >= 56 and q[4] >= 0 and q[5] >= 0 and q[6] <= ancho and q[7] <= alto, quien + ": FRENAR mide al menos 56 px y cabe entero", q)
                    ok(not pg.fallos, quien + ": sin errores", pg.fallos[:2]); pg.context.close()
        pg = nueva(); cdp = pg.context.new_cdp_session(pg); abre(pg, "lamami", True); pg.wait_for_function("Arena.state.mode==='fight'")
        run(pg, "foes=[];reserve=[];route.locked=false;route.safe.index=1;route.cam=1000;p.x=350;return 0"); pg.wait_for_selector("#mirar:not([hidden])")
        q, suelta = con_palanca(pg, cdp, "#mirar"); r = pg.evaluate("[Historia.abierta,Historia.pagina]"); suelta(); ok(r == [True, "repite"], "la transmisión se abre con la palanca tomada y no se salta la primera página", r); pg.context.close()

    if not toca("avisos"): b.close(); ayuda.resumen("test-cabina"); sys.exit(0)

    # ---------- 4 · los avisos, reaccionando tarde ----------
    pg = nueva(); guarda(pg, "pedrito", estacion="parque", mc=True, hp=100); abre(pg, "pedrito")
    ESCENA = PARA + """const suelta=()=>{for(const a of ['left','right','up','down','jump','dodge'])release(a);};assisted=%s;
      const pone=(fase,q)=>{suelta();if(route.tren)route.tren=null;entrarTren(fase==='mc'?'mc':'intro');const d=route.tren;d.fase=fase;d.t=0;if(fase==='conductor'){d.e=rivalTren('conductor');foes=[d.e];}
        Object.assign(p,{hp:100,inv:0,hurt:0,recover:0,dodge:0,dodgeCool:0,jump:0,height:0,attack:0,cool:0},q);return d;};
      const hacia=y=>{release('up');release('down');if(Math.abs(p.y-y)>3)press(p.y<y?'down':'up');};const sale={},quieto={};
      const prueba=(n,fase,q,pasos,mueve)=>{for(const actua of [true,false]){const d=pone(fase,q);let visto=-1;for(let i=0;i<pasos;i++){const a=mueve.aviso(d);if(a&&visto<0)visto=i;if(actua&&visto>=0&&i-visto>=%d)mueve.haz(d);tick();if(mueve.fin?.(d))break;}
        const o=actua?sale:quieto;(o[n]=o[n]||[]).push(p.hp);}};""" % ("%s", TARDE)
    for asiste in ("false", "true"):
        r = run(pg, ESCENA % asiste + """
          for(const y of [383,395,424,453,465])for(const x of [120,300,480,700])prueba('ondas','mc',{x,y},144,{aviso:d=>d.t>0,haz:d=>hacia(Jefes.LUCIA.carriles[d.libre])});
          for(const lado of [-1,1])for(const y of [395,424,453]){const listo=d=>{if(d.t<144){d.t=144;d.toco=false;d.e.x=480;}return true;};
            prueba('bajo, alejándose','mc',{x:480+lado*70,y},62,{aviso:listo,haz:()=>press(lado>0?'right':'left')});
            prueba('bajo, saltando','mc',{x:480+lado*70,y},62,{aviso:listo,haz:d=>{if(d.t===186)press('jump');}});}
          for(const n of [0,1])for(const y of [383,424,465])for(const x of [560,700])prueba(n?'embestida':'manotazo','conductor',{x,y},260,{aviso:d=>{if(d.t===0&&!d.fin)d.n=n;return d.e.pose===2;},haz:d=>hacia(d.e.y>=424?383:465),fin:d=>d.e.exp});
          suelta();return [sale,quieto];""")
        sale, quieto = r; como = "con asistencia" if asiste == "true" else "sin asistencia"
        for n in ("ondas", "bajo, alejándose", "bajo, saltando", "manotazo", "embestida"):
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
    for como, fin in (("por golpes", "p.hp=0;resolveRoute()"), ("por tiempo", "route.tren.reloj=1;tick()")):
        run(pg, PARA + "route.safe.lives=3;p.hp=31;score=9300;kills=61;entrarTren('intro');for(let i=0;i<212;i++)tick();p.hp=p.hp&&23;p.inv=9;" + fin + ";return 0"); m = pg.evaluate("Arena.state.mode"); pg.evaluate("$('retry').click()")
        r = run(pg, PARA + "return [p.hp,route.tren.fase,route.tren.reloj,score,kills]"); ok(m == "life" and r == [100, "intro", 3600, 9300, 61], "perder con el conductor " + como + " vuelve a la cabina con 100 de salud y los puntos de la entrada", [m, r])
    r = run(pg, PARA + """const v={},f=Jefes.tren.figura;for(const [n,y] of [['mc',356],['conductor',367]]){const c=document.createElement('canvas');c.width=c.height=384;const g=c.getContext('2d');g.drawImage(art[n==='mc'?4:7],0,0,384,384,0,0,384,384);const d=g.getImageData(0,0,384,384).data;let a=384,z=0;for(let i=3;i<d.length;i+=4)if(d[i]>40){const q=(i>>2)/384|0;a=Math.min(a,q);z=Math.max(z,q);}
      let h=0;Jefes.tren.figura=(...k)=>{h=k[5];};dibujoTren({tren:n,x:400,y:421,pose:0,face:1});v[n]=Math.round((z-a+1)*h/384);}Jefes.tren.figura=f;return v""")
    ok(165 <= r["conductor"] <= 177 < r["mc"] <= 186, "a la misma escala que los luchadores (177): el conductor no los pasa y el MC apenas", r)
    r = run(pg, PARA + """const b=via.back;let n=0;via.back=(...a)=>{n++;return b(...a)};const v={};for(const q of ['mc','conductor']){entrarTren(q==='mc'?'mc':'intro');n=0;draw();v[q]=n;}via.back=b;return v""")
    ok(r == {"mc": 1, "conductor": 0}, "en la cabina no se dibuja el vagón que queda tapado", r)
    ok(not pg.fallos, "sin errores", pg.fallos[:2]); pg.context.close(); b.close()
ayuda.resumen("test-cabina")
