"""La víspera (N1–N6): noticieros, televisor, portadas, papel, decisión y cierre de la Alameda.

Lo que se vigila, con plan/vispera/PLAN.md delante:
 · leer DETIENE el juego: ni pasos, ni daño, ni reloj; un toque avanza UNA página; teclado, Escape y «atrás»;
 · la secuencia del día 17 va de la mañana a la última transmisión, con estática entre canales;
 · el Parque O'Higgins se nombra UNA vez antes del papel (los fonderos) y nadie nombra a personas reales;
 · sale una vez por personaje en campaña nueva; nunca en práctica ni al continuar; un corte a la mitad la repite;
 · sin leer el papel no se baja al Metro, y cerrar el juego con el papel en el suelo no lo pierde;
 · ninguna línea de texto queda tapada por los botones ni fuera de la pantalla, en tres anchos;
 · movimiento reducido: nada se mueve ni destella.
No hay evaluación humana ni teléfono aquí: es un navegador de escritorio.
"""
import re
from pathlib import Path
from playwright.sync_api import sync_playwright
import ayuda
from ayuda import ok

R = Path(ayuda.RAIZ)
INY = (R / "demo.js").read_text().replace("  return {open,prepare", "window.probe=f=>eval(f);return {open,prepare")
ORDEN = ["turno", "fonderos", "congreso", "anuncio", "plaza", "estudio", "cadena", "corte"]
PORTADAS = ["mercurio", "tercera", "cuarta", "segunda", "siglo", "planb", "yahora"]
html = (R / "inicio.html").read_text()
ok(re.search(r'<div id="prologo"[^>]*><span>17 SEP 2027</span>', html), "el prólogo conserva la fecha del relato")

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox", "--autoplay-policy=no-user-gesture-required"])
    URL = ayuda.servidor(historia=True)

    def nueva(ancho=844, alto=390, reducido=False):
        ctx = b.new_context(viewport={"width": ancho, "height": alto}, is_mobile=True, has_touch=True, reduced_motion="reduce" if reducido else "no-preference")
        pg = ctx.new_page(); pg.set_default_timeout(6000); pg.add_init_script(ayuda.SIN_AVISO)
        fallos = []; pg.on("pageerror", lambda e: fallos.append(str(e)))
        pg.on("response", lambda r: fallos.append(r.url) if r.status >= 400 and "favicon" not in r.url else None)
        pg.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript", body=INY))
        pg.goto(URL); pg.wait_for_timeout(300); pg.evaluate("ended||toTitle()"); pg.wait_for_selector("#title.ready")
        return ctx, pg, fallos

    def abrir(pg, h="pedrito", via="true"):
        pg.evaluate("a=>{Arena.open(GRILLA.find(x=>x.id===a[0]),a[1]==='true')}", [h, via])
        pg.wait_for_function("Historia.abierta||Arena.state.mode==='fight'")
    run = lambda pg, c: pg.evaluate("s=>probe(s)", "(()=>{" + c + "})()")
    pag = lambda pg: pg.evaluate("Historia.pagina")
    modo = lambda pg: pg.evaluate("Arena.state.mode")
    def toca(pg, sel="#lecHoja"):
        pg.wait_for_timeout(380); pg.tap(sel, position={"x": 200, "y": 150} if sel == "#lecHoja" else None)
    LEER = "leer(Historia.%s)"

    ctx, pg, fallos = nueva()
    pg.goto(URL+"?niveles=1"); pg.evaluate("ended||toTitle()"); pg.wait_for_selector("#title.ready")
    abrir(pg);pg.keyboard.press("Escape");pg.wait_for_function("Arena.state.mode==='fight'")
    pg.tap("#pause");antes=run(pg,"return JSON.stringify(route.safe)")
    pg.tap("#verNota")
    ok(pag(pg)=="papel" and pg.is_visible(".h-papel image"),"laboratorio muestra las manos desde pausa")
    toca(pg)
    ok(modo(pg)=="pause" and run(pg,"return JSON.stringify(route.safe)")==antes and not fallos,"la vista previa no concede la nota ni cambia el control",fallos)
    ctx.close()
    # ---------- 1 · la secuencia y el juego detenido ----------
    ctx, pg, fallos = nueva()
    notas=pg.evaluate("""async()=>Promise.all(GRILLA.map(async h=>{
      const d=document.createElement('div');d.innerHTML=Historia.papel(h)[0].html;
      const src=d.querySelector('.h-papel image').getAttribute('href');
      const im=new Image();im.src=src;await im.decode();
      return [src.endsWith('/nota-'+h.id+'.webp'),im.naturalWidth,im.naturalHeight]
    }))""")
    ok(notas==[[True,793,496]]*8,"ocho agarres completos, cada nota con el arte de su lector",notas)
    abrir(pg)
    ok(pag(pg) == "turno" and modo(pg) == "lectura", "una campaña nueva abre con el primer noticiero, no con la pelea", [pag(pg), modo(pg)])
    s0 = run(pg, "return [steps,now,p.hp]"); pg.wait_for_timeout(700)
    ok(run(pg, "return [steps,now,p.hp]") == s0 == [0, 0, 100], "mientras se lee no corre ni un paso ni el reloj", s0)
    ok(pg.is_hidden("#pad") and pg.is_hidden("#hit"), "los controles de pelea no están debajo del dedo")
    vistas, horas, textos = [], [], []
    e0 = pg.evaluate("A.ultimaEstatica||0")
    for i in range(8):
        vistas.append(pag(pg)); textos.append(pg.inner_text("#lecHoja"))
        horas += re.findall(r"^\s*(\d\d:\d\d)\s*$", textos[-1], re.M)
        if i < 7: toca(pg)
    ok(vistas == ORDEN, "ocho pantallas, en el orden del guion, una por toque", vistas)
    ok(horas == ["08:12", "13:05", "18:40", "20:15", "21:03", "21:50", "22:30"], "el día avanza de la mañana a la última transmisión", horas)
    t = "\n".join(textos).upper()
    ok(all(x in t for x in ("TURNO AM", "T13", "MEGA", "NOTICIAS", "24 HORAS", "CHV")), "están los medios que pidió Simón, con su nombre")
    ok("EL CONGRESO VOTA: ¿CATÁSTROFE O FERIADO?" in t and "PRESIDENTE SE DIRIGIRÁ AL PAÍS" in t and "TODO VA A ESTAR BIEN" not in t and "ESPERAMOS LA SEÑAL" in t and "BAJO CONTROL" not in t, "el Congreso, el anuncio queda abierto hasta BCD")
    ok(t.count("HIGGINS") == 1 and "HIGGINS" in textos[1].upper() and "FONDEROS" in textos[1].upper(), "el Parque O’Higgins se nombra una sola vez: por los fonderos", t.count("HIGGINS"))
    # Simón: «los titulares deben ser más cortos y precisos». Una idea por titular; el detalle, en la bajada; y nada bajo los botones.
    largos = pg.evaluate("""()=>{const d=document.createElement('div'),o=[],m=(s,n,k)=>{for(const e of d.querySelectorAll(s)){const x=e.textContent.trim();if(x.length>n||x.split(/\\s+/).length>k)o.push(x);}};
      d.innerHTML=[...Historia.intro(),...Historia.final(GRILLA[0]),...Historia.kiosco(Alameda.portadas)].map(p=>p.html).join('');m('.h-gc .b,h2',44,8);m('.h-gc .c',52,9);
      for(const e of d.querySelectorAll('.h-cinta span'))for(const x of e.textContent.split('•'))if(x.trim().length>50)o.push(x.trim());
      for(const p of Alameda.portadas)if(p.tit.length>44)o.push(p.tit);return o;}""")
    ok(not largos, "titulares de hasta 8 palabras y 44 letras, bajadas de hasta 9, y cintillos cortos", largos)
    f = pg.evaluate("Historia.final(GRILLA[0]).map(p=>p.html).join('')").upper()
    ok(f.count("FICTICIA DE 18Z") == 3 and all(x in f for x in ("LA SEÑAL ERA LA BANDA", "EL PODIO SIGUE VACÍO", "FUE FERIADO", "LA CIUDAD VOLVIÓ A CONTESTAR")), "el cierre contesta lo que abrió la víspera, con las emisiones rotuladas")
    ok(t.count("FICTICIA DE 18Z") >= 6, "las emisiones se rotulan como ficticias", t.count("FICTICIA DE 18Z"))
    toca(pg); pg.wait_for_function("Arena.state.mode==='fight'")
    ok(pg.is_hidden("#lectura") and pg.is_visible("#pad") and pg.evaluate("JSON.parse(localStorage['18z.visto.v1.pedrito']).intro") == 1, "al terminar se pelea y queda marcada para ese personaje")
    ok(pg.evaluate("JSON.stringify([Historia.intro(),Historia.tele(GRILLA[0]),Historia.kiosco(Alameda.portadas)])").upper().count("HIGGINS") == 1
       and pg.evaluate("JSON.stringify([Alameda.portadas,Alameda.bcd,[0,1,2,3,4].map(i=>Alameda.pista({safe:{index:i}},true)),Alameda.sectors.slice(0,4).map(s=>Alameda.aviso({safe:{index:1}},s))])").upper().count("PARQUE") == 0,
       "ni la tele, ni las portadas, ni el muro, ni el vendedor revelan el destino antes del papel")
    todo = (R / "game" / "historia.js").read_text().upper()
    ok(not re.search(r"\bKAST\b|\bBORIC\b|PIÑERA|BACHELET|MATTHEI|COPANO", todo), "ningún texto nombra a una persona real")
    ok(not fallos, "sin errores ni archivos que falten", fallos[:3]); ctx.close()

    # ---------- 2 · un dedo, una página; saltar; teclado; atrás; una vez por personaje ----------
    ctx, pg, fallos = nueva()
    abrir(pg)
    pg.wait_for_timeout(400); pg.evaluate("for(let i=0;i<6;i++)document.getElementById('lecHoja').click()")
    ok(pag(pg) == "fonderos", "seis toques en el mismo instante avanzan una sola página", pag(pg))
    pg.wait_for_timeout(400); pg.keyboard.press("Enter"); ok(pag(pg) == "congreso", "Enter pasa la página", pag(pg))
    pg.wait_for_timeout(400); pg.keyboard.press(" "); ok(pag(pg) == "anuncio" and run(pg, "return keys.size") == 0, "la barra espaciadora también, y no deja teclas de pelea apretadas")
    pg.evaluate("dispatchEvent(new PopStateEvent('popstate'))"); ok(pag(pg) == "anuncio" and modo(pg) == "lectura", "«atrás» no saca de la lectura ni deja la pantalla en blanco")
    pg.reload(); pg.wait_for_selector("#title.ready"); abrir(pg)
    ok(pag(pg) == "turno", "si el juego se corta a la mitad, la introducción vuelve a salir")
    pg.tap("#lecSalta"); pg.wait_for_function("Arena.state.mode==='fight'")
    ok(True, "SALTAR lleva directo a la calle")
    pg.evaluate("probe('exit()')"); abrir(pg); ok(modo(pg) == "fight", "ese personaje no la repite", modo(pg))
    pg.evaluate("probe('exit()')"); abrir(pg, "lamon"); ok(pag(pg) == "turno", "otro personaje sí la ve")
    pg.keyboard.press("Escape"); pg.wait_for_function("Arena.state.mode==='fight'"); pg.evaluate("probe('exit()')")
    abrir(pg, "eltono", "false"); ok(modo(pg) == "fight" and pg.evaluate("localStorage['18z.visto.v1.eltono']||null") is None, "la práctica no lleva introducción ni la marca")
    pg.evaluate("probe('exit()')"); pg.evaluate("Alameda.save('eltono',{version:1,id:'eltono',index:2,hp:80,lives:3,kills:7,score:900,elapsed:40,best:2,assist:false})")
    abrir(pg, "eltono"); ok(modo(pg) == "fight" and run(pg, "return kills") == 7, "continuar una partida guardada tampoco")
    ok(pg.locator("#verNota").count()==0,"la vista previa queda fuera de la campaña")
    # desde la pausa se puede releer, y vuelve a la pausa
    pg.evaluate("probe('pause()')"); pg.tap("#verNoticias"); ok(pag(pg) == "turno", "la pausa ofrece ver los noticieros otra vez")
    g = pg.evaluate("localStorage['18z.run.v1.eltono']"); pg.tap("#lecSalta")
    ok(modo(pg) == "pause" and pg.is_visible("#retry") and pg.evaluate("localStorage['18z.run.v1.eltono']") == g, "y al cerrar vuelve a la pausa sin tocar el guardado", modo(pg))
    pg.tap("#verPortadas"); ok(pag(pg) == "mercurio", "y las portadas"); pg.tap("#lecSalta"); pg.tap("#retry"); ok(modo(pg) == "fight", "seguir jugando funciona después de releer")
    ok(not fallos, "teclado, saltos y pausa: sin errores", fallos[:3]); ctx.close()

    # ---------- 3 · televisor y kiosko: solos, una vez, nunca con enemigos ----------
    ctx, pg, fallos = nueva()
    pg.evaluate("localStorage['18z.visto.v1.pedrito']='{\"intro\":1}'"); abrir(pg)
    FOE = "foes=[{x:900,y:421,hp:60,face:-1,cool:99,wind:0,hurt:0,stride:0,attack:0,dash:0,warn:0,rest:0,push:0}];"
    def lleva(x, extra=""): run(pg, "cancelAnimationFrame(frame);p.inv=1e9;route.locked=false;reserve=[];foes=[];route.safe.index=1;route.safe.kills=3;route.cam=%d;p.x=400;%sfor(let i=0;i<4;i++)tick();" % (x - 400, extra))
    lleva(1300, FOE); ok(modo(pg) == "fight", "con un enemigo cerca el televisor no interrumpe")
    lleva(1300); ok(modo(pg)=="fight" and pg.is_visible("#mirar"), "la vitrina espera aceptación")
    pg.tap("#mirar"); ok(pag(pg) == "repite", "al aceptar en la vitrina se abre el televisor", pag(pg))
    ok("TODO VA A ESTAR BIEN" in pg.inner_text("#lecHoja").upper(), "repite el mensaje de la cadena")
    toca(pg); ok(pag(pg) == "uno", "segunda pantalla"); toca(pg); toca(pg); ok(modo(pg) == "fight", "tres pantallas y a la calle", modo(pg))
    lleva(1300); ok(modo(pg) == "fight", "no se vuelve a abrir solo")
    lleva(1900); ok(modo(pg)=="fight" and pg.is_hidden("#mirar"),"ya no hay kiosco en el primer comercio")
    lleva(4250,"route.safe.index=3;"); ok(modo(pg)=="fight" and pg.is_visible("#mirar"),"quiosco después del cerro, sin interrupción")
    pg.tap("#mirar"); v = [pag(pg)]
    for _ in range(6): toca(pg); v.append(pag(pg))
    ok(v == PORTADAS, "el kiosko muestra las siete portadas en orden", v)
    toca(pg); ok(modo(pg) == "fight" and sorted(pg.evaluate("JSON.parse(localStorage['18z.portadas.v1'])")) == sorted(PORTADAS), "y las anota para la cuenta de pistas")
    lleva(4250,"route.safe.index=3;"); ok(modo(pg) == "fight", "tampoco se repite")
    av = pg.evaluate("Alameda.aviso({safe:{index:1}},Alameda.get('cerro'))"); ok(av[1] == 260 and len(av) == 3, "el aviso del vendedor sigue siendo de dos mitades y no inmoviliza", av)
    huella = pg.evaluate("""()=>{const m=Alameda.muro,mk=()=>{const l=document.createElement('canvas').getContext('2d',{willReadFrequently:true});l.canvas.width=960;l.canvas.height=540;return l;};
      const art=[...Array(4+Alameda.assets.length)].map(()=>{const c=document.createElement('canvas');c.width=1536;c.height=1024;return c;});
      const cuenta=cam=>{const l=mk();Alameda.back(l,{cam,stairs:0},art);const d=l.getImageData(0,160,960,180).data;let n=0;for(let i=0;i<d.length;i+=4)if(d[i]>200&&d[i+1]>200&&d[i+2]>180)n++;return n;};
      return [cuenta(m.x-300),cuenta(0)];}""")
    ok(huella[0] > 1500 and huella[0] > huella[1] * 3, "el muro del kiosko sigue dibujado con las portadas", huella)
    ok(not fallos, "televisor y kiosko: sin errores", fallos[:3]); ctx.close()

    # ---------- 4 · el papel: obligatorio, sobrevive a un cierre, y abre las escaleras ----------
    ctx, pg, fallos = nueva()
    CONTROL = "Alameda.save('pedrito',{version:1,id:'pedrito',index:5,hp:80,lives:3,kills:%d,score:3000,elapsed:90,best:4,assist:false%s})"
    pg.evaluate("localStorage['18z.visto.v1.pedrito']='{\"intro\":1,\"tele\":1,\"kiosco\":1}'")
    for bajas in (24, 23):
        pg.evaluate(CONTROL % (bajas, "")); abrir(pg)
        ok(run(pg, "return [route.safe.index,!!route.safe.papel,kills]") == [5, False, bajas], "un control con %d bajas se acepta y el papel sigue en el suelo" % bajas)
        if bajas == 24: pg.evaluate("probe('exit()')")
    ok("RECÓGELO" in run(pg, "cancelAnimationFrame(frame);route.banner=0;guidance();return coach.textContent"), "la guía pide recoger el papel")
    lados = run(pg, "return [-200,0,200].map(d=>{p.x=papelX()-route.cam+d;guidance();return coach.textContent.replace(/[^◂▸]/g,'')})"); ok(lados == ["▸", "", "◂"], "y dice hacia qué lado está, aunque haya quedado a la espalda", lados)
    r = run(pg, "p.x=7700-route.cam;route.cam=7140;p.x=560;for(let i=0;i<30;i++)tick();return [mode,route.stairs]"); ok(r == ["fight", 0], "sin leerlo las escaleras no se activan", r)
    r = run(pg, "p.y=450;press('left');let n=0;while(mode==='fight'&&n<400){tick();n++}release('left');return [mode,Historia.pagina]"); ok(r == ["lectura", "papel"], "al pasar por encima se lee, desde cualquier carril", r)
    lee = pg.inner_text("#lecHoja") + pg.evaluate("document.querySelector('.h-papel').textContent")
    ok("Si alguien puede leer" in lee and "Parque O’Higgins…" in lee and "Al parecer el carabinero lo escribió con sus últimas fuerzas, antes de convertirse en zombi." in lee, "el papel y su contexto, con el texto de Simón")
    ok(pg.is_hidden("#lecSalta"), "el papel no se puede saltar"); pg.keyboard.press("Escape"); ok(pag(pg) == "papel", "ni con Escape")
    toca(pg); d = pg.inner_text("#lecHoja").upper(); ok(pag(pg) == "decision" and "BAJA AL METRO" in d and "METRO TODAVÍA TIENE LUZ" in d, "después viene la decisión, con el nuevo objetivo")
    ok(pg.evaluate("JSON.parse(localStorage['18z.run.v1.pedrito']).papel||null") is None, "a medio leer todavía no cuenta")
    toca(pg); ok(modo(pg) == "fight" and pg.evaluate("JSON.parse(localStorage['18z.run.v1.pedrito']).papel") is True, "leído, queda en el guardado")
    r = run(pg, "cancelAnimationFrame(frame);let n=0;while(n<30){tick();n++}return [mode,route.stairs]"); ok(r == ["fight", 0], "al volver hay un momento para ver las escaleras", r)
    ok("ESCALERAS DEL METRO" in run(pg, "for(let i=0;i<80;i++)tick();route.banner=0;guidance();return coach.textContent"), "la guía manda a las escaleras")
    pg.reload(); pg.wait_for_selector("#title.ready"); abrir(pg)
    r = run(pg, "cancelAnimationFrame(frame);route.cam=7140;p.x=Alameda.boca-7140;p.y=460;for(let i=0;i<5;i++)tick();const a=route.stairs;p.y=390;for(let i=0;i<3;i++)tick();return [route.safe.papel,a,route.stairs>0]"); ok(r == [True, 0, True], "tras reabrir el juego sigue leído, y se baja acercándose a la boca del Metro", r)
    # ---------- 5 · STAGE 1 CLEAR ----------
    r = run(pg, "while(mode==='fight')tick();return [mode,score,kills,Math.round(p.hp)]")
    pg.wait_for_timeout(200); t = pg.inner_text("#cierreTabla")
    ok(r[0] == "result" and r[1] == 3000 + 1000 + 5 * r[3] and str(r[1]).zfill(6) in t and "/ 11" in t, "el cierre muestra el mismo puntaje de siempre", [r, t])
    ok(pg.is_visible("#cierreFoto") and "Parque O’Higgins" in pg.inner_text("#cierreNota") and str(r[1]) in pg.evaluate("document.getElementById('stats').textContent"), "con el retrato, la próxima parada y el texto para lector de pantalla")
    pg.evaluate("Metro.save('pedrito',{version:2,id:'pedrito',estacion:Metro.sectors[1].id,index:1,hp:50,lives:2,kills:30,score:900,elapsed:9,best:1,assist:false})")
    if pg.evaluate("!!Metro.load('pedrito')"):
        pg.tap("#retry"); ok("Toca de nuevo" in pg.inner_text("#cierreNota") and modo(pg) == "result", "si ya había una Línea 1 guardada, lo avisa donde se ve")
        pg.evaluate("Metro.save('pedrito',null)")
    pg.wait_for_timeout(750); pg.tap("#retry"); pg.wait_for_function("Arena.state.mode==='fight'")
    ok(run(pg, "return [route.via,kills]") == ["metro", 23] and not pg.evaluate("document.getElementById('report').classList.contains('cierre')"), "y la partida sigue en la Línea 1", run(pg, "return [route.via,kills]"))
    ok(not fallos, "papel y cierre: sin errores", fallos[:3]); ctx.close()

    # ---------- 6 · nada tapado ni cortado, en tres pantallas ----------
    TAPA = """()=>{const pie=[...document.querySelectorAll('#lecPie button:not([hidden]),#sndBtn')].map(e=>e.getBoundingClientRect()),W=innerWidth,H=innerHeight,malo=[];
      const it=document.createNodeIterator(document.getElementById('lecHoja'),NodeFilter.SHOW_TEXT);let n;
      while(n=it.nextNode()){if(!n.textContent.trim()||n.parentElement.closest('.h-cinta,.h-papel,.h-chat,.h-mesa,.h-micro'))continue;const r=document.createRange();r.selectNodeContents(n);
        for(const q of r.getClientRects()){if(q.width<2)continue;if(q.left<-1||q.right>W+1||q.top<-1||q.bottom>H+1||pie.some(b=>q.left<b.right-3&&q.right>b.left+3&&q.top<b.bottom-5&&q.bottom>b.top+5))malo.push(n.textContent.trim().slice(0,40));}}
      return [...new Set(malo)];}"""
    CINTA = """()=>{const c=document.querySelector('.h-cinta');if(!c)return 0;const k=getComputedStyle(c,'::after'),b=document.getElementById('lecSalta').getBoundingClientRect(),r=c.getBoundingClientRect(),e=r.height/72;
      return k.backgroundColor!=='rgba(0, 0, 0, 0)'&&r.right-parseFloat(k.width)*e<=b.left?0:1;}"""
    for w, h in ((640, 360), (844, 390), (932, 430)):
        ctx, pg, fallos = nueva(w, h, reducido=True); abrir(pg, "lamon")
        mal = {}
        for lista, n in ((None, 8), ("tele(hero)", 3), ("kiosco(Alameda.portadas)", 7), ("papel(hero),null,false", 2), ("final(hero)", 4)):
            if lista: pg.evaluate("Historia.cerrar()"); pg.evaluate("s=>probe(s)", ("mode='fight';" + LEER.replace("%s)", "%s") + ");0") % lista)
            for i in range(n):
                m = pg.evaluate(TAPA)
                if pg.evaluate(CINTA): m = m + ['el cintillo pasa por debajo de los botones']
                if m: mal[pag(pg)] = m
                if i < n - 1: pg.wait_for_timeout(360); pg.evaluate("Historia.avanzar()")
        ok(not mal, "%d×%d: todo el texto se lee completo, sin botones encima" % (w, h), mal)
        if w == 640:
            chico = pg.evaluate("(()=>{const o=[];for(const s of ['.h-ctx p'])for(const e of document.querySelectorAll(s))o.push(parseFloat(getComputedStyle(e).fontSize)*stage.getBoundingClientRect().height/540);return o;})()")
            ok(all(x >= 12 for x in chico), "en 640×360 la letra no baja de 12 píxeles reales", chico)
            viva = pg.evaluate("document.getElementById('lectura').getAnimations({subtree:true}).length"); ok(viva == 0, "con movimiento reducido nada se mueve ni destella", viva)
        ctx.close()

    # ---------- 7 · la estática suena y no deja nada pegado ----------
    ctx, pg, fallos = nueva()
    pg.tap("#sndBtn"); pg.wait_for_timeout(300)
    if not pg.evaluate("A.on"): pg.tap("#sndBtn"); pg.wait_for_timeout(300)
    abrir(pg); e = [pg.evaluate("A.ultimaEstatica||0")]
    toca(pg); toca(pg); e.append(pg.evaluate("A.ultimaEstatica||0"))
    ok(e[1] - e[0] == 2, "cada cambio de canal suena a estática, una vez", e)
    ok(not fallos, "estática: sin errores", fallos[:3]); ctx.close()
    b.close()
ayuda.resumen("test-historia")
