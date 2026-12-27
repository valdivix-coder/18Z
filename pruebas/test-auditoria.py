"""AUDITORÍA GENERAL · 24 de diciembre. Cada fallo encontrado queda aquí, con la situación que lo mostraba.

 1 · «Reintentar» tras un corte repite LO PEDIDO: un resultado por retomar no se cambia por una campaña desde cero.
 2 · Si el teléfono no da memoria al preparar la pelea, hay un aviso con salida y no una carga eterna.
 3 · Una racha o un puntaje enormes no vuelven ilegible la partida guardada.
 4 · Ctrl+L o Cmd+D son del navegador, y soltar Cmd no deja a nadie caminando solo.
 5 · El sonido del tren se vuelve a pedir si la primera vez no llegó.
 6 · El fondo del Metro en marcha se compone con láminas: menos trazos y el mismo dibujo.
 7 · Los fondos se adelantan mientras se elige luchador, salvo con ahorro de datos.
 8 · El juego entero corre bajo las cabeceras de seguridad de vercel.json, y .vercelignore no esconde nada que pida.
 9 · Un robot juega al azar los seis escenarios y la práctica: nada se sale, se acumula, se atasca ni lanza un error.
Es un navegador de escritorio. No mide un teléfono ni dice si se siente bien.
"""
import fnmatch, json, re, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
import ayuda
from ayuda import ok

R = Path(ayuda.RAIZ)
INY = (R / "demo.js").read_text().replace("  return {open,prepare", "window.probe=f=>eval(f);return {open,prepare")
VIAS = ["alameda", "metro", "combinacion", "linea2", "ramadas", "fonda"]

ROBOT = r"""(()=>{cancelAnimationFrame(frame);let sem=SEM;const az=()=>{sem=(sem*1664525+1013904223)>>>0;return sem/4294967296},mal={},dice=(m,x)=>{(mal[m]=mal[m]||[0,x])[0]++;};
  const nom=['hit','kick','dodge','dodge','grab','equip'];let quieto=0,ult='',s=0,carga=0,poderes=0,antes=0;
  for(;s<PASOS;s++){
    if(mode==='lectura'){Historia.cerrar();stage.classList.remove('leyendo');if(route.safe.index===5)route.safe.papel=true;for(const k of ['tele','kiosco','intro'])marcaVisto(k);deVuelta='fight';resume();cancelAnimationFrame(frame);continue;}
    if(mode==='escena'){cierraRelevo();cancelAnimationFrame(frame);continue;}
    if(mode==='life'){$('retry').click();cancelAnimationFrame(frame);continue;}
    if(mode==='pause'){resume();cancelAnimationFrame(frame);continue;}
    if(mode==='fight'&&lugarLectura()==='papel'){mirar();continue;}
    if(mode==='result')break;
    if(mode!=='fight'){dice('modo '+mode,s);break;}
    if(az()<.001){pause();continue;}
    if(carga>0){if(--carga===0)release('hit','r');}else if(!p.magic&&!p.eq&&!p.arma&&az()<.02){release('hit','r');press('hit','r');carga=95;}
    if(s%6===0){const e=foes.reduce((m,q)=>!m||Math.abs(q.x-p.x)<Math.abs(m.x-p.x)?q:m,null);
      if(az()<.35){dx=az()*2-1;dy=az()*2-1;}
      else if(e){const g=e.x-p.x;dx=Math.abs(g)>85?Math.sign(g):Math.abs(g)<45?-Math.sign(g)*.6:0;dy=Math.abs(e.y-p.y)>12?Math.sign(e.y-p.y):0;}
      else{const A5=route?.via==='alameda'&&route.safe.index===5,m=!A5?null:route.safe.papel?Alameda.boca:papelX();dx=m?Math.sign(m-route.cam-p.x):1;dy=!m?az()-.5:route.safe.papel?-1:Math.sign(PAPEL_Y-p.y);}}
    const n=nom[Math.floor(az()*6)];if(!carga&&az()<.16)press(n,'r');if(az()<.25&&!(carga&&n==='hit'))release(n,'r');if(az()<.004)clearInput();
    const s0=score;if(p.magic>antes)poderes++;antes=p.magic;
    try{tick();if(s%45===0&&mode==='fight')draw();}catch(e){dice('error: '+e.message,s);break;}
    if(['x','y','hp','cool','hurt','inv','stride','height'].some(k=>!Number.isFinite(p[k])))dice('número roto',s);
    if(!Number.isInteger(p.hp)||p.hp<0||p.hp>100)dice('salud',p.hp);
    if(mode==='fight'&&!route?.stairs&&(p.x<0||p.x>(route?.vista?Cabina.MANDO+17:960)||p.y<379||p.y>469))dice('jugador fuera',[p.x,p.y]);
    if(!Number.isInteger(score)||score<s0)dice('puntaje',[s0,score]);
    if(cards.some(c=>c.age>Math.max(90,(Poderes.VIDA[c.type]||0)+2)))dice('un poder que no termina',cards.length);
    // la horda de la combinación (B137) es la excepción declarada: 64 como máximo (B138), y llegan caminando desde fuera de la vista
    const horda=foes.filter(e=>e.horda).length;if(horda>64||tragos.length>4||(route?.sueltas||[]).length>8)dice('horda o comida de más',[horda,tragos.length]);
    if(horda&&route.horda.fase==='furia'&&route.horda.t>900&&foes.some(e=>e.horda&&(e.x<0||e.x>960)))dice('horda que no llega',[route.horda.t]);
    if(foes.length-horda>(route&&via.tope?Math.max(4,via.tope(route)):4)||cards.length>8||proy.length>8||expl.length>8||bursts.length>120)dice('se acumula',[foes.length,cards.length,proy.length,expl.length,bursts.length]);
    for(const e of foes)if(!Number.isFinite(e.x+e.y+e.hp+e.cool)||(e.horda?e.x<-140||e.x>2240:e.x<(Entradas.llega(e)?-90:0)||e.x>(Entradas.llega(e)?1050:960))||e.y<360||e.y>475)dice('rival fuera',[e.x,e.y]);
    const f=[route?.safe.index,wave,kills,Math.round((route?.cam||0)/40),foes.map(e=>e.hp).join()].join('|');if(f===ult){if(++quieto===5400)dice('atasco de 90 s',f);}else{ult=f;quieto=0;}
    if(az()<.001)p.hp=Math.min(100,p.hp+60);
  }
  return {mal,s,kills,poderes,via:route?.via??'practica'};})()"""

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox", "--autoplay-policy=no-user-gesture-required"]); URL = ayuda.servidor(abiertas=True)

    def nueva(iny=INY, init=None, url=URL, sw="block"):
        ctx = b.new_context(viewport={"width": 844, "height": 390}, is_mobile=True, has_touch=True, service_workers=sw)
        pg = ctx.new_page(); pg.set_default_timeout(12000); pg.fallos = []; pg.on("pageerror", lambda e: pg.fallos.append(str(e)))
        if iny: pg.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript", body=iny))
        if init: pg.add_init_script(init)
        pg.goto(url); pg.evaluate("ended||toTitle()"); pg.wait_for_selector("#title.ready"); return pg
    abre = lambda pg, h, v: pg.evaluate("async a=>{await Arena.open(GRILLA.find(x=>x.id===a[0]),a[1])}", [h, v])
    run = lambda pg, js: pg.evaluate("s=>probe(s)", "(()=>{" + js + "})()")
    def hasta(pg, js):          # wait_for_function necesita eval y la politica lo prohibe
        for _ in range(120):
            if pg.evaluate("()=>!!(%s)" % js): return
            pg.wait_for_timeout(100)
        ok(False, "no llegó: " + js)
    ve = lambda pg: pg.evaluate("[Arena.state.mode,$('result').textContent]")

    # ---------- 1 ----------
    pg = nueva()
    REC = {"v": 1, "id": "abc123", "hero": "tatan", "origen": "alameda", "destino": "metro", "semilla": {"hp": 70, "lives": 2, "kills": 24, "score": 5200, "elapsed": 200, "best": 9, "assist": False, "eq": None},
           "resultado": {"titulo": "STAGE 1 CLEAR", "cuerpo": "RUMBO AL METRO", "share": True}}
    pg.evaluate("r=>localStorage.setItem('18z.recibo.v1.tatan',JSON.stringify(r))", REC)
    pg.route("**/assets/combate-tatan.webp*", lambda r: r.abort()); pg.evaluate("probe('images.clear()')")
    abre(pg, "tatan", "recibo"); ok(ve(pg) == ["error", "SIN CONEXIÓN"], "sin red, el resultado por retomar avisa que no pudo cargar", ve(pg))
    pg.unroute("**/assets/combate-tatan.webp*"); pg.tap("#retry"); pg.wait_for_function("!['loading','error','off'].includes(Arena.state.mode)")
    e = pg.evaluate("[Arena.state.mode,$('result').textContent,Arena.state.kills,Arena.state.score]")
    ok(e == ["result", "STAGE 1 CLEAR", 24, 5200], "al reintentar vuelve el MISMO resultado, no una campaña desde cero", e)
    pg.evaluate("probe('exit()')"); pg.route("**/assets/combate-lamon.webp*", lambda r: r.abort()); pg.evaluate("probe('images.clear()')")
    abre(pg, "lamon", True); pg.unroute("**/assets/combate-lamon.webp*"); pg.tap("#retry"); pg.wait_for_function("Arena.state.mode==='fight'")
    ok(run(pg, "return route.via") == "alameda", "y una campaña que falló al cargar se reintenta como campaña"); ok(not pg.fallos, "sin errores", pg.fallos[:2]); pg.context.close()

    # ---------- 2 ----------
    pg = nueva(INY.replace("  function preparaAtlas(){", "  function preparaAtlas(){if(window.sinMemoria)throw new TypeError('getContext es null');"))
    pg.evaluate("window.sinMemoria=true"); abre(pg, "lamon", False)
    ok(ve(pg) == ["error", "SE DETUVO EL ARRANQUE"] and pg.is_visible("#retry") and pg.is_visible("#exit"), "sin memoria al preparar: aviso, reintentar y portada", ve(pg))
    pg.evaluate("window.sinMemoria=false"); pg.tap("#retry"); pg.wait_for_function("Arena.state.mode==='fight'"); ok(True, "y al reintentar se pelea")
    pg.evaluate("probe('exit()')"); abre(pg, "lamon", "metro"); run(pg, "cancelAnimationFrame(frame);window.sinMemoria=true;route.stairs=95;descend();return 0")
    pg.wait_for_timeout(800); pg.tap("#retry"); pg.wait_for_function("Arena.state.mode==='error'")
    pg.evaluate("window.sinMemoria=false"); pg.tap("#retry"); pg.wait_for_function("Arena.state.mode==='fight'")
    ok(run(pg, "return route.via") == "combinacion", "si pasa al cambiar de escenario, reintentar sigue en el nuevo", run(pg, "return route.via")); ok(not pg.fallos, "sin errores sueltos", pg.fallos[:2]); pg.context.close()

    # ---------- 3 ----------
    pg = nueva(); r = {}
    for v in VIAS:
        abre(pg, "elboris", v if v != "alameda" else True)
        r[v] = run(pg, "cancelAnimationFrame(frame);route.safe.best=p.best=4321;if(via!==Alameda)route.safe.score=score=123456;checkpoint();const s=via.load(hero.id),m=semillaDeTraspaso();return [!!s,s?.best,m.best<=200&&m.score<=99000]"); pg.evaluate("probe('exit()')")
    ok(all(x == [True, 200, True] for x in r.values()), "racha de 4321 y 123456 puntos: la partida guardada se puede volver a abrir en los seis escenarios", r); pg.context.close()

    # ---------- 4 ----------
    pg = nueva(); abre(pg, "tatan", False)
    TECLA = "a=>{const e=new KeyboardEvent(a[0],{key:a[1],...a[2],bubbles:true,cancelable:true});document.dispatchEvent(e);return [e.defaultPrevented,probe('[...keys].join()')];}"
    tecla = lambda t, k, **m: pg.evaluate(TECLA, [t, k, m])
    r = [tecla("keydown", "l", ctrlKey=True), tecla("keydown", "d", metaKey=True), tecla("keydown", "a", altKey=True)]
    ok(r == [[False, ""]] * 3, "Ctrl+L, Cmd+D y Alt+A quedan para el navegador", r)
    r = [tecla("keydown", "ArrowRight"), tecla("keydown", "Meta", metaKey=True), tecla("keyup", "Meta")]
    ok(r[0] == [True, "right"] and r[2][1] == "", "si se suelta la flecha con Cmd apretado, nadie sigue caminando", r); pg.context.close()

    # ---------- 5 ----------
    pg = nueva(); n = []; pg.route("**/assets/riel.mp3*", lambda q: (n.append(1), q.abort() if len(n) == 1 else q.continue_())[1])
    r = pg.evaluate("""async()=>{A.on=true;A.init();await A.ctx.resume();A.start();const st=window.setTimeout;let pend=null;window.setTimeout=(f,t,...k)=>t===15000?(pend=f,0):st(f,t,...k);
      A.rodar(0,true);for(let i=0;i<40&&!pend;i++)await new Promise(r=>st(r,50));const a=[!!pend,!!A.riel];A.rodar(1);pend&&pend();A.rodar(1);for(let i=0;i<60&&!A.riel;i++)await new Promise(r=>st(r,50));A.rodar(0);return [...a,!!A.riel]}""")
    ok(r == [True, False, True] and len(n) == 2, "el sonido del tren falla una vez, no insiste a cada paso y vuelve a pedirse", [r, len(n)]); pg.context.close()

    # ---------- 6 ----------
    pg = nueva()
    # B134: los andenes se dibujan con sus hojas pintadas; se cargan aquí para medir lo que se ve de verdad.
    pg.evaluate("""async()=>{window.LAMINAS={};for(const f of ['andenes-l1','andenes-l2','publico-01']){const i=new Image();i.src='assets/'+f+'.webp';await i.decode();LAMINAS[f]=i;}window.HOJAS=v=>{const a=[];v.assets.forEach((f,k)=>a[4+k]=LAMINAS[f]);return a;};}""")
    r = pg.evaluate("""()=>{const o={},T=['fillRect','drawImage','fill','stroke','fillText','createLinearGradient','createRadialGradient'];
      for(const [k,v] of [['metro',Metro],['linea2',Linea2]])for(const S of [1,4/3]){const lienzo=()=>{const c=document.createElement('canvas');c.width=960*S;c.height=540*S;const g=c.getContext('2d',{willReadFrequently:true});g.setTransform(S,0,0,S,0,0);return g;},g=lienzo(),h=lienzo(),r=v.create('tatan',false);
        let n=0;const P=CanvasRenderingContext2D.prototype;if(!P.contado){P.contado=1;window.trazos=0;for(const f of T){const q=P[f];P[f]=function(...a){trazos++;return q.apply(this,a)};}}
        const pasos=[[150,0,0,1,0],[151,0,0,1,0],[152,0,0,1,3],[300,0,.4,.5,8],[0,.5,1,0,-3],[0,.2,1,0,0],[0,.6,1,0,0],[0,1,1,0,0],[40,0,.8,1,0]],dif=[];let marcha=0;
        for(const [d,doors,anden,speed,lean] of pasos){Object.assign(r,{cam:v.sectors[1].start+d,doors,anden,speed,lean});if(r.apagon)r.apagon.fase=4;n=trazos;v.back(g,r,HOJAS(v));if(d===151)marcha=trazos-n;
          const fresca={...r};v.back(h,fresca,HOJAS(v));const A=g.getImageData(0,0,960*S,540*S).data,B=h.getImageData(0,0,960*S,540*S).data;let m=0;for(let i=0;i<A.length;i++)m=Math.max(m,Math.abs(A[i]-B[i]));dif.push(m);}
        o[k+' '+S.toFixed(2)]=[marcha,Math.max(...dif)];}return o;}""")
    ok(all(x[1] == 0 for x in r.values()), "la lámina guardada y el dibujo recién hecho son iguales, píxel a píxel", r)
    ok(all(r[k][0] < 170 for k in r if "metro" in k) and all(r[k][0] < 520 for k in r if "linea2" in k), "en marcha se rehace solo lo que pasa por la ventana (antes, 642 y 971 trazos por cuadro)", r); pg.context.close()

    # ---------- 7 ----------
    def pedidos(init=None, campaña="true"):
        pg = nueva(init=init); L = []; pg.on("request", lambda q: L.append(q.url.split("/")[-1])); pg.wait_for_timeout(500); L.clear()
        pg.evaluate("SEL.entrar(%s)" % campaña); pg.wait_for_timeout(1800); m = pg.evaluate("Arena.state.mode"); pg.context.close(); return m, [x for x in L if x.startswith("alameda-")]
    m, L = pedidos(); ok(m == "off" and len(set(L)) == len(L) == 4, "eligiendo luchador ya bajan los cuatro fondos de la Alameda, una vez cada uno", [m, L])
    m, L = pedidos("Object.defineProperty(navigator,'connection',{value:{saveData:true}})"); ok(not L, "con ahorro de datos no se adelanta nada", L)
    m, L = pedidos(campaña="'fonda'"); ok(not L, "y para otro tramo se adelantan los suyos, no los de la Alameda", L)

    # ---------- 8 ----------
    SEGURA = ayuda.servidor(historia=True, politica=True, abiertas=True)
    VIO = "window.vio=[];document.addEventListener('securitypolicyviolation',e=>vio.push(e.violatedDirective+' '+e.blockedURI+' '+(e.sourceFile||'')))"
    pg = nueva(None, VIO, SEGURA, sw="allow"); cab = pg.evaluate("fetch('inicio.html').then(r=>['content-security-policy','x-content-type-options','referrer-policy','permissions-policy'].map(k=>r.headers.get(k)))")
    ok(all(cab) and "frame-ancestors 'self'" in cab[0] and "object-src 'none'" in cab[0] and "connect-src 'self'" in cab[0], "el juego se sirve con su política: solo habla consigo mismo y nadie lo enmarca", cab)
    pg.tap("#sndBtn"); pg.evaluate("SEL.entrar(true)"); pg.wait_for_timeout(300); pg.tap("#goBtn"); hasta(pg, "Historia.abierta")
    for _ in range(7): pg.wait_for_timeout(370); pg.evaluate("Historia.avanzar()")
    pg.wait_for_timeout(400); pg.evaluate("Historia.avanzar()"); hasta(pg, "Arena.state.mode==='fight'"); pg.evaluate("$('pause').click()"); pg.tap("#verPortadas"); pg.wait_for_timeout(400); pg.tap("#lecSalta"); pg.evaluate("$('exit').click()")
    for v in VIAS[1:]: abre(pg, "tatan", v); pg.wait_for_timeout(250); pg.evaluate("$('pause').click();$('exit').click()")
    pg.evaluate("Postal.open({stage:0,hero:GRILLA[0],score:10,kills:1,combo:1,seconds:9,assist:false,win:true})"); pg.wait_for_selector("#bajar:not([hidden])")
    ok(pg.evaluate("$('bajar').href.startsWith('blob:')"), "la postal se crea y se puede descargar")
    ok(pg.evaluate("navigator.serviceWorker.register('sw.js').then(()=>Promise.race([navigator.serviceWorker.ready.then(r=>!!r.active),new Promise(s=>setTimeout(s,9000,false))]))"), "el service worker se instala bajo la política")
    ok(pg.evaluate("vio") == [] and not pg.fallos, "noticias, portadas, seis escenarios, sonido y postal: la política no bloquea nada", [pg.evaluate("vio"), pg.fallos[:2]]); pg.context.close()
    reglas = [l.strip().lstrip("/") for l in (R / ".vercelignore").read_text().splitlines() if l.strip() and not l.startswith("#")]
    usa = set(re.findall(r'"((?:game/|assets/)?[\w.-]+\.(?:js|css|webp|ttf|json|html))', (R / "sw.js").read_text())) | {"sw.js", "vercel.json", "assets", "game"}
    cae = [u for u in usa for g in reglas if fnmatch.fnmatch(u.split("/")[0], g)]
    ok(not cae and {"plan", "pruebas", "arte", "herramientas"} <= set(reglas), "el despliegue deja fuera los documentos y nada de lo que el juego pide", cae)

    ctx = b.new_context(viewport={"width": 667, "height": 375}, is_mobile=True, has_touch=True, service_workers="block"); pg = ctx.new_page(); pg.goto(URL); pg.evaluate("ended||toTitle()"); pg.wait_for_selector("#title.ready"); pg.wait_for_function("logoWrap.getAnimations().every(a=>a.playState==='finished')")      # el logo cae: se mide ya quieto
    r = pg.evaluate("(()=>{$('sndBtn').classList.add('locked');const a=$('enableAudio');a.hidden=false;const q=a.getBoundingClientRect(),l=$('logoWrap').querySelector('img').getBoundingClientRect(),k=$('logoWrap').querySelector('img');const c=document.createElement('canvas');c.width=l.width;c.height=l.height;const g=c.getContext('2d');g.drawImage(k,0,0,l.width,l.height);const x=Math.max(0,q.left-l.left),y=Math.max(0,q.top-l.top),w=l.right-q.left,h=q.height;if(w<=0)return [q.width>60,0];const d=g.getImageData(x,y,w,h).data;let n=0;for(let i=3;i<d.length;i+=4)if(d[i]>90)n++;return [q.width>60,n];})()")
    ok(r == [True, 0], "en un teléfono 16:9 la invitación al sonido no se monta sobre el logo", r); ctx.close()

    # ---------- 9 ----------
    pg = nueva(); total = poderes = 0; mal = {}
    for n, (h, v) in enumerate([("tatan", True), ("lamami", "metro"), ("pedrito", "combinacion"), ("lamon", "linea2"), ("elboris", "ramadas"), ("tiaevelyn", "fonda"), ("eltono", "fonda"), ("falzate", "ramadas"), ("eltono", False)]):
        pg.evaluate("localStorage.clear()"); abre(pg, h, v); r = pg.evaluate("s=>probe(s)", ROBOT.replace("SEM", str(700 + n)).replace("PASOS", "5000")); total += r["s"]; poderes += r["poderes"]
        if r["mal"]: mal[h + " " + r["via"]] = r["mal"]
        pg.evaluate("probe('exit()')")
    ok(not mal and total > 20000 and poderes >= 10, "el robot jugó %d pasos al azar, con %d poderes, sin romper nada" % (total, poderes), [mal, total, poderes]); ok(not pg.fallos, "ni un error en la página", pg.fallos[:3]); pg.context.close()
    b.close()
ayuda.resumen("test-auditoria")
