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
import io
import re
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
import ayuda
from ayuda import ok

R = Path(ayuda.RAIZ)
INY = (R / "demo.js").read_text().replace("  return {open,prepare", "window.probe=f=>eval(f);return {open,prepare")
ORDEN = ["turno", "fonderos", "congreso", "anuncio", "plaza", "estudio", "cadena", "corte"]
PORTADAS = ["mercurio", "tercera", "cuarta", "segunda", "siglo", "planb", "yahora", "zelm"]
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
    ok(notas==[[True,793,496]]*10,"diez agarres completos, cada nota con el arte de su lector",notas)
    abrir(pg)
    ok(pag(pg) == "turno" and modo(pg) == "lectura", "una campaña nueva abre con el primer noticiero, no con la pelea", [pag(pg), modo(pg)])
    s0 = run(pg, "return [steps,now,p.hp]"); pg.wait_for_timeout(700)
    ok(run(pg, "return [steps,now,p.hp]") == s0 == [0, 0, 100], "mientras se lee no corre ni un paso ni el reloj", s0)
    ok(pg.is_hidden("#pad") and pg.is_hidden("#hit"), "los controles de pelea no están debajo del dedo")
    vistas, horas, textos = [], [], []
    e0 = pg.evaluate("A.ultimaEstatica||0")
    for i in range(8):
        vistas.append(pag(pg)); textos.append(pg.inner_text("#lecHoja .h-capa:not(.antes)"))      # B155: lo de antes queda 0,19 s a la vista
        horas += re.findall(r"^\s*(\d\d:\d\d)\s*$", textos[-1], re.M)
        if i < 7: toca(pg)
    ok(vistas == ORDEN, "ocho pantallas, en el orden del guion, una por toque", vistas)
    ok(horas == ["08:12", "13:05", "18:40", "20:15", "21:03", "21:50", "22:30"], "el día avanza de la mañana a la última transmisión", horas)
    t = "\n".join(textos).upper()
    cab = pg.evaluate("[Alameda.portadas.map(p=>p.cab),Historia.kiosco(Alameda.portadas).map(p=>(p.html.match(/<h1>(.*?)<\\/h1>/)||[])[1])]")
    ok(cab[0][:5] == ["El Mercurios", "La Terceras", "La Cuartas", "La Segundas", "El Siglos"] and [str(x).upper() for x in cab[1][:5]] == [x.upper() for x in cab[0][:5]], "los diarios llevan el choque que pidió Simón: artículo en singular y nombre en plural, igual en el muro que en la portada", cab)
    ok(all(x in t for x in ("TURNO AM", "T13", "MEGA", "NOTICIAS", "24 HORAS", "SHV")), "están los medios que pidió Simón, con su nombre")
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
    lleva(5450,"route.safe.index=3;"); ok(modo(pg)=="fight" and pg.is_visible("#mirar"),"quiosco después del cerro, sin interrupción")
    pg.tap("#mirar"); v = [pag(pg)]
    for _ in range(7): toca(pg); v.append(pag(pg))
    ok(v == PORTADAS, "el kiosko muestra las siete portadas y el cómic, en orden", v)
    toca(pg); ok(modo(pg) == "fight" and sorted(pg.evaluate("JSON.parse(localStorage['18z.portadas.v1'])")) == sorted(PORTADAS), "y las anota para la cuenta de pistas")
    lleva(5450,"route.safe.index=3;"); ok(modo(pg) == "fight", "tampoco se repite")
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
    ok("LEERLA" in run(pg, "cancelAnimationFrame(frame);route.banner=0;p.x=papelX()-route.cam-200;lecturaTick();guidance();return coach.textContent"), "la guía pide acercarse a leer la carta")
    lados = run(pg, "return [-200,0,200].map(d=>{p.x=papelX()-route.cam+d;p.y=PAPEL_Y;lecturaTick();guidance();return coach.textContent.replace(/[^◂▸]/g,'')})"); ok(lados == ["▸", "", "◂"], "y dice hacia qué lado está, aunque haya quedado a la espalda", lados)
    r = run(pg, "p.x=8900-route.cam;route.cam=8340;p.x=560;for(let i=0;i<30;i++)tick();return [mode,route.stairs]"); ok(r == ["fight", 0], "sin leerlo las escaleras no se activan", r)
    # B138 · Simon: «la carta no se activa sola; el personaje debe verla en el piso primero y leerla necesita un boton como leer portadas»
    BTN = "const b=()=>{lecturaTick();return mirarBtn.hidden?'':mirarBtn.textContent.replace(/^ESPACIO  ·  /,'')},mirarBtn=$('mirar');"
    r = run(pg, BTN + "const o=[];for(const y of [385,424,465]){p.x=8900-route.cam;p.y=y;route.cam=8340;p.x=560;press('left');let n=0,vio='';while(mode==='fight'&&n<200){tick();n++;vio=vio||b();}release('left');o.push([mode,vio,b(),p.x+route.cam<papelX()-90]);}return o")
    ok(all(x == ["fight", "LEER LA CARTA", "", True] for x in r), "pasar por encima NUNCA la abre, por ningún carril: aparece el botón, y se va al alejarse", r)
    r = run(pg, BTN + "const o={};for(const [k,dx,dy] of [['encima',0,0],['al lado',70,0],['al otro lado',-70,0],['lejos',130,0],['otro carril',0,-40]]){p.x=papelX()-route.cam+dx;p.y=PAPEL_Y+dy;o[k]=b();}p.x=papelX()-route.cam;p.y=PAPEL_Y;foes=[{x:900,y:400,hp:9,cool:9,wind:0,hurt:0,attack:0}];o['con enemigos']=b();foes=[];o.fin=b();return o")
    ok(r == {"encima": "LEER LA CARTA", "al lado": "LEER LA CARTA", "al otro lado": "LEER LA CARTA", "lejos": "", "otro carril": "LEER LA CARTA", "con enemigos": "", "fin": "LEER LA CARTA"}, "el botón sale solo cerca de la carta y sin enemigos", r)
    # recien caido Paco: primero se desploma, despues la carta planea, y recien en el suelo se puede leer
    r = run(pg, BTN + """const F=A.fx,s=[];A.fx=(k,x)=>{s.push(k);};route.papelX=papelX();route.papelT=steps;route.papelDe=430;p.x=papelX()-route.cam;p.y=PAPEL_Y;const v=[];
      for(let i=0;i<=120;i++){tick();const t=mirarBtn.hidden?'':mirarBtn.textContent.replace(/^ESPACIO  ·  /,'');if(!v.length||v.at(-1)[1]!==t)v.push([steps-route.papelT,t]);}A.fx=F;route.papelT=null;return [v,s.filter(k=>k==='carta').length]""")
    ok(len(r[0]) == 2 and r[0][0][1] == "" and r[0][1] == [80, "LEER LA CARTA"] and r[1] == 1, "al caer Paco la carta planea 1,3 segundos hasta el suelo, suena al tocarlo, y recién ahí se ofrece leerla", r)
    pg.evaluate("probe('draw()')"); caja = pg.locator("#mirar").bounding_box(); ok(pg.is_visible("#mirar") and min(caja["width"], caja["height"]) >= 44, "es el mismo botón de las portadas, y se puede tocar con el pulgar", caja)
    pg.tap("#mirar"); r = run(pg, "return [mode,Historia.pagina]"); ok(r == ["lectura", "papel"], "un toque en el botón la abre", r)
    lee = pg.inner_text("#lecHoja") + pg.evaluate("document.querySelector('.h-papel').textContent")
    ok("Si alguien puede leer" in lee and "Parque O’Higgins…" in lee and "Al parecer el carabinero lo escribió con sus últimas fuerzas, antes de convertirse en zombie." in lee, "el papel y su contexto, con el texto de Simón")
    ok(pg.is_hidden("#lecSalta"), "el papel no se puede saltar"); pg.keyboard.press("Escape"); ok(pag(pg) == "papel", "ni con Escape")
    toca(pg); d = pg.inner_text("#lecHoja").upper(); ok(pag(pg) == "decision" and "BAJA AL METRO" in d and "METRO TODAVÍA TIENE LUZ" in d, "después viene la decisión, con el nuevo objetivo")
    ok(pg.evaluate("JSON.parse(localStorage['18z.run.v1.pedrito']).papel||null") is None, "a medio leer todavía no cuenta")
    toca(pg); ok(modo(pg) == "fight" and pg.evaluate("JSON.parse(localStorage['18z.run.v1.pedrito']).papel") is True, "leído, queda en el guardado")
    r = run(pg, "cancelAnimationFrame(frame);let n=0;while(n<30){tick();n++}return [mode,route.stairs]"); ok(r == ["fight", 0], "al volver hay un momento para ver las escaleras", r)
    ok("ESCALERAS DEL METRO" in run(pg, "for(let i=0;i<80;i++)tick();route.banner=0;guidance();return coach.textContent"), "la guía manda a las escaleras")
    pg.reload(); pg.wait_for_selector("#title.ready"); abrir(pg)
    r = run(pg, "cancelAnimationFrame(frame);route.cam=8340;p.x=Alameda.boca-8340;p.y=460;for(let i=0;i<5;i++)tick();const a=route.stairs;p.y=390;for(let i=0;i<3;i++)tick();return [route.safe.papel,a,route.stairs>0]"); ok(r == [True, 0, True], "tras reabrir el juego sigue leído, y se baja acercándose a la boca del Metro", r)
    # ---------- 5 · STAGE 1 CLEAR ----------
    r = run(pg, "while(mode==='fight')tick();return [mode,score,kills,Math.round(p.hp)]")
    pg.wait_for_timeout(200); t = pg.inner_text("#cierreTabla")
    ok(r[0] == "result" and r[1] == 3000 + 1000 + 5 * r[3] and str(r[1]).zfill(6) in t and "/ 12" in t, "el cierre muestra el mismo puntaje de siempre", [r, t])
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
      while(n=it.nextNode()){if(!n.textContent.trim()||n.parentElement.closest('.h-cinta,.h-papel,.h-chat,.h-live .chat div,.h-mesa,.h-micro'))continue;const r=document.createRange();r.selectNodeContents(n);
        for(const q of r.getClientRects()){if(q.width<2)continue;if(q.left<-1||q.right>W+1||q.top<-1||q.bottom>H+1||pie.some(b=>q.left<b.right-3&&q.right>b.left+3&&q.top<b.bottom-5&&q.bottom>b.top+5))malo.push(n.textContent.trim().slice(0,40));}}
      return [...new Set(malo)];}"""
    CINTA = """()=>{const c=document.querySelector('.h-cinta');if(!c)return 0;const k=getComputedStyle(c,'::after'),b=document.getElementById('lecSalta').getBoundingClientRect(),r=c.getBoundingClientRect(),e=r.height/72;
      return r.bottom<=b.top||k.backgroundColor!=='rgba(0, 0, 0, 0)'&&r.right-parseFloat(k.width)*e<=b.left?0:1;}"""
    # F01: cada portada se llena entera, nada se sale ni se encima, los ganchos no tapan letras y la letra se lee en un teléfono chico.
    HOJA = """()=>{const o=[],E=stage.getBoundingClientRect().height/540,H=document.querySelector('.h-diario').getBoundingClientRect(),P=document.querySelector('.h-pinzas').getBoundingClientRect(),V=document.querySelector('.h-ctx').getBoundingClientRect();
      const g=[[P.left,P.left+21*E],[P.right-21*E,P.right]],it=document.createNodeIterator(document.querySelector('.h-diario'),NodeFilter.SHOW_TEXT),L=[];let n;
      while(n=it.nextNode()){const t=n.textContent.trim();if(!t)continue;const px=parseFloat(getComputedStyle(n.parentElement).fontSize)*E;if(px<11.95)o.push('letra '+px.toFixed(1)+': '+t.slice(0,24));
        const c=document.createRange();c.selectNodeContents(n);// La caja de una letra trae aire arriba y abajo: se mide la tinta (sin el 20 % de cada lado).
        for(const k of c.getClientRects())if(k.width>2){const q={left:k.left,right:k.right,top:k.top+k.height*.2,bottom:k.bottom-k.height*.2,height:k.height*.6};L.push([q,t]);
          if(q.left<H.left||q.right>H.right||q.bottom>H.bottom+1||q.top<H.top-1)o.push('se sale: '+t.slice(0,24));
          const pie=document.querySelector('.h-diario footer');if(pie&&n.parentElement.closest('main')&&q.bottom>pie.getBoundingClientRect().top)o.push('pisa el pie: '+t.slice(0,24));      // B148: «Zombies» es mas larga y corrio una linea
          if(q.top<P.top+23*E&&g.some(z=>q.left<z[1]&&q.right>z[0]))o.push('gancho encima: '+t.slice(0,24));}}
      for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++){const a=L[i][0],b=L[j][0],h=Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top),w=Math.min(a.right,b.right)-Math.max(a.left,b.left);if(L[i][1]!==L[j][1]&&w>4*E&&h>2*E)o.push('encimado: '+L[i][1].slice(0,20)+' / '+L[j][1].slice(0,20));}
      if(H.bottom>V.top)o.push('la ventana tapa la hoja');if(H.height<410*E)o.push('hoja chica');return o;}"""
    VENTANA = """()=>{const c=document.querySelectorAll('.h-ctx');if(c.length!==1)return ['ventanas: '+c.length];const o=[],v=c[0].getBoundingClientRect(),p=c[0].querySelector('p'),r=document.createRange(),im=c[0].querySelector('img');r.selectNodeContents(p);
      const q=[...r.getClientRects()],b=[...document.querySelectorAll('#lecPie button:not([hidden])')].map(e=>e.getBoundingClientRect());
      if(b.some(k=>k.left<v.left||k.right>v.right-6||k.top<v.top+6||k.bottom>v.bottom-6))o.push('botones fuera');
      if(new Set(q.map(k=>Math.round(k.top))).size>2)o.push('mas de dos lineas');if(q.some(k=>k.bottom>v.bottom-2||k.right>b[0].left-4))o.push('texto fuera');
      if(!(im.src.endsWith('f-'+hero.id+'.webp')||im.src.includes('/gestos/'+hero.id+'-'))||!c[0].querySelector('h4').textContent.startsWith(hero.nom.toUpperCase()))o.push('no habla quien juega');
      const it=document.createNodeIterator(document.getElementById('lecHoja'),NodeFilter.SHOW_TEXT);let n;while(n=it.nextNode()){if(!n.textContent.trim()||n.parentElement.closest('.h-ctx,.h-mesa,.h-micro,.h-chat,.h-live .chat div'))continue;r.selectNodeContents(n);for(const k of r.getClientRects())if(k.width>2&&k.bottom>v.top+2&&k.top<v.bottom)o.push('bajo la ventana: '+n.textContent.trim().slice(0,24));}
      return o;}"""
    def vacio(pg):  # la franja lisa mas alta de la hoja, en tanto por ciento de su alto: papel en blanco de verdad, medido en la imagen
        q = pg.evaluate("(()=>{const r=document.querySelector('.h-diario').getBoundingClientRect();return {x:r.left,y:r.top,width:r.width,height:r.height}})()")
        im = Image.open(io.BytesIO(pg.screenshot(clip=q))).convert("L"); w, h = im.size; d = im.tobytes(); peor = racha = 0
        for y in range(h):
            fila = d[y * w:y * w + w]; m = sorted(fila)[w // 2]; tinta = sum(abs(v - m) > 34 for v in fila)
            racha = 0 if tinta > w * .012 else racha + 1; peor = max(peor, racha)
        return round(100 * peor / h, 1)
    for w, h in ((640, 360), (844, 390), (932, 430)):
        ctx, pg, fallos = nueva(w, h, reducido=True); abrir(pg, "lamon")
        mal, hojas, blancos, ventanas = {}, {}, {}, {}
        for lista, n in ((None, 8), ("tele(hero)", 3), ("kiosco(Alameda.portadas,hero)", 8), ("papel(hero),null,false", 2), ("final(hero)", 4)):
            if lista: pg.evaluate("Historia.cerrar()"); pg.evaluate("s=>probe(s)", ("mode='fight';" + LEER.replace("%s)", "%s") + ");0") % lista)
            pg.wait_for_timeout(150); pg.evaluate("document.fonts.ready.then(()=>0)")   # con la letra de reemplazo las medidas mienten
            for i in range(n):
                m = pg.evaluate(TAPA)
                if pg.evaluate(CINTA): m = m + ['el cintillo pasa por debajo de los botones']
                if m: mal[pag(pg)] = m
                if lista is None and pag(pg) != "corte" or lista and lista[:4] in ("tele", "kios"):
                    v = pg.evaluate("probe('('+%r+')()')" % VENTANA)
                    if v: ventanas[pag(pg)] = v
                if lista and lista[:4] == "kios":
                    v = pg.evaluate(HOJA)
                    if v: hojas[pag(pg)] = v
                    blancos[pag(pg)] = vacio(pg)
                if i < n - 1: pg.wait_for_timeout(360); pg.evaluate("Historia.avanzar()")
        ok(not mal, "%d×%d: todo el texto se lee completo, sin botones encima" % (w, h), mal)
        ok(not ventanas and len(blancos) == 8, "%d×%d: quien juega comenta cada noticiero y cada portada en la misma ventana, con los botones adentro" % (w, h), ventanas)
        ok(not hojas, "%d×%d: ninguna portada se sale, se encima ni queda bajo un gancho, y su letra mide 12 píxeles o más" % (w, h), hojas)
        ok(max(blancos.values()) <= 12, "%d×%d: ninguna portada deja papel en blanco" % (w, h), blancos)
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
