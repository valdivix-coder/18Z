"""LA MEMORIA (B126). El telefono cerraba el juego a los pocos segundos de empezar una pelea.

La causa: la hoja de la caminata se armaba con unas 2.000 copias de lienzo a lienzo. Chromium las absorbe (360 MB); WebKit, el
motor del iPhone, guarda una copia del lienzo por cada una y llegaba a 1.600 MB. Aqui se cuenta la causa —cuantas copias de
lienzo a lienzo pide cada carga y cada cuadro, con los ocho luchadores y en los seis escenarios— y, si el equipo tiene WebKit,
se mide tambien el efecto: la memoria del proceso jugando la campaña entera sin cerrar.
"""
import re, sys, time
from pathlib import Path
from playwright.sync_api import sync_playwright
import ayuda, webkit
from ayuda import ok

PARTE = sys.argv[1] if len(sys.argv) > 1 else ""
toca = lambda n: PARTE in ("", n)
SRC = (Path(ayuda.RAIZ) / "demo.js").read_text(encoding="utf-8")
CUENTA = """(()=>{const P=CanvasRenderingContext2D.prototype,o=P.drawImage;window.K={n:0,mb:0};window.medidas=0;
P.drawImage=function(i,...r){if(i.getContext){K.n++;K.mb+=i.width*i.height*4/1048576}return o.call(this,i,...r)};
for(const k of ['width','height']){const d=Object.getOwnPropertyDescriptor(HTMLCanvasElement.prototype,k);Object.defineProperty(HTMLCanvasElement.prototype,k,{get:d.get,set(v){medidas++;d.set.call(this,v)},configurable:true})}})()"""
LUGARES = ["alameda", "metro", "combinacion", "linea2", "ramadas", "fonda"]

if toca("copias") or toca("orden"):
  with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path())
    ctx = b.new_context(viewport={"width": 844, "height": 390}, is_mobile=True, has_touch=True)
    pg = ctx.new_page(); pg.set_default_timeout(15000); fallos = []; pg.on("pageerror", lambda e: fallos.append(str(e)))
    pg.add_init_script(CUENTA)
    pg.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript", body=SRC.replace("  return {open,prepare", "window.probe=f=>eval(f); return {open,prepare")))
    pg.goto(ayuda.servidor(abiertas=True)); pg.evaluate("ended||toTitle()"); pg.wait_for_selector("#title.ready")
    toma = lambda: pg.evaluate("(()=>{const r=K;window.K={n:0,mb:0};return [r.n,Math.round(r.mb)]})()")
    def carga(h, v):
        toma(); pg.evaluate("a=>Arena.open(GRILLA.find(x=>x.id===a[0]),a[1]==='alameda'?true:a[1])", [h, v]); pg.wait_for_function("Arena.state.mode==='fight'"); return toma()
    sale = lambda: pg.evaluate("dispatchEvent(new Event('blur'));$('exit').click()")
    if toca("copias"):
        for h in pg.evaluate("GRILLA.map(h=>h.id)"):
            n, mb = carga(h, "metro"); ok(n <= 40 and mb <= 120, f"cargar a {h}: pocas copias de lienzo a lienzo (eran unas 2.000)", [n, mb]); sale()
        for v in LUGARES:
            n, mb = carga("pedrito", v); ok(n <= 40 and mb <= 120, f"cargar {v}: pocas copias", [n, mb])
            toma(); s0 = pg.evaluate("Arena.state.steps"); pg.wait_for_function("s=>Arena.state.steps>s+60", arg=s0); d = pg.evaluate("Arena.state.steps") - s0; n, mb = toma()
            ok(n / d <= 5, f"y peleando en {v}: no pasan de cinco por cuadro", [n, d]); sale()
        # dar tamano a un lienzo es pedir memoria nueva, y Safari tarda en devolver la vieja: en plena pelea, solo al estrenar una lamina
        for f in ("mc", "intro"):
            carga("pedrito", "linea2"); pg.evaluate("f=>probe('entrarTren(\"'+f+'\")')", f); toma(); s0 = pg.evaluate("Arena.state.steps"); pg.wait_for_function("s=>Arena.state.steps>s+60", arg=s0)
            d = pg.evaluate("Arena.state.steps") - s0; n, mb = toma(); ok(n / d <= 6, f"en el tren ({f}) tampoco", [n, d]); sale()
        # la ropa del equipo pasa por dos lienzos de trabajo, y solo al patear o usar el poder: se dibujan 30 cuadros de cada uno
        for t in ("terremoto", "parrilla", "bazuca"):
            carga("pedrito", "metro"); pg.wait_for_timeout(150)
            r = pg.evaluate("""t=>probe(`(()=>{cancelAnimationFrame(frame);p.eq=Equipo.nuevo('${t}');const o=[];for(const k of ['kick','power']){Object.assign(p,{attack:8,kind:k,age:k==='kick'?8:4});draw();K.n=0;medidas=0;for(let i=0;i<30;i++)draw();o.push([K.n/30,medidas])}return o})()`)""", t)
            ok(all(n <= 12 for n, _ in r), f"ni pateando o con el poder con {t}: pocas copias por cuadro", r); ok(all(m == 0 for _, m in r), f"con {t}, ningun lienzo cambia de tamano al patear (eran cuatro medidas por cuadro)", r); sale()
        # la hoja nueva se arma en los pixeles y tiene que seguir siendo una caminata: ocho cuadros llenos y las piernas de verdad se cierran
        carga("pedrito", "metro")
        r = pg.evaluate("""probe(`(()=>{const m=marchaDe(art[1],atlas[hero.id][1]),W=m.W,g=m.hoja.getContext('2d'),q=[];for(let n=0;n<8;n++){const d=g.getImageData(W*n,0,W,m.H).data;let lleno=0,x0=W,x1=0;
          for(let i=3;i<d.length;i+=4)if(d[i]>120){lleno++;const y=(i>>2)/W|0,x=(i>>2)%W;if(y>m.H*.93){x0=Math.min(x0,x);x1=Math.max(x1,x)}}q.push([lleno,x1-x0])}return q})()`)""")
        ok(len(r) == 8 and all(18000 < q[0] < 60000 for q in r) and r[1][1] < r[0][1] - 20 and r[5][1] < r[4][1] - 20, "la caminata: ocho cuadros con cuerpo y, en los intermedios, las piernas mas juntas", r); sale()
    if toca("orden"):
        # lo que no se ve no ocupa: capas, postal, temas y filtros
        r = pg.evaluate("[tarjeta.width*tarjeta.height,getComputedStyle(document.getElementById('pg-sel')).display]"); ok(r[0] <= 1080 and r[1] == "none", "la postal nace vacia y el selector cerrado no se dibuja", r)
        carga("pedrito", "metro")
        vivas = pg.evaluate("[...stage.children].filter(e=>getComputedStyle(e).display!=='none'&&e.id!=='arena').map(e=>e.id||e.className)")
        ok(vivas == ["tools"], "peleando solo quedan la arena y el boton de sonido", vivas)
        r = pg.evaluate("""[...document.querySelectorAll('body *')].flatMap(e=>[null,'::before','::after'].map(q=>{const c=getComputedStyle(e,q);return [e.id||e.className,q,c.filter,c.mixBlendMode,c.display]}))
          .filter(x=>x[4]&&x[4]!=='none'&&(/blur/.test(x[2])||(x[3]&&x[3]!=='normal')))"""); ok(not r, "sin desenfoques ni mezclas de pantalla en la pelea", r[:4])
        r = pg.evaluate("getComputedStyle(arena,'::before').backgroundImage"); ok(r.startswith('url("data:') and len(r) < 6000, "el fondo de los costados pesa menos de 6 KB", len(r)); sale()
        # B132: las laminas de un escenario se sueltan al entrar a otro; volver las trae de nuevo, enteras
        for v in ("alameda", "ramadas", "fonda", "alameda"):
            carga("pedrito", v); r = pg.evaluate("""v=>{const o=probe('Object.values(VIAS).flatMap(x=>x.assets.map(f=>[x.id,f,listas.has(f)]))');return {ajenas:o.filter(q=>q[0]!==v&&q[2]&&!probe('via.assets').includes(q[1])).map(q=>q[1]),propias:o.filter(q=>q[0]===v&&!q[2]).map(q=>q[1]),
              vacias:probe('art.slice(4)').filter(i=>!i.complete||i.naturalWidth<500).length,art:probe('art.length')-4,pide:probe('via.assets.length')}}""", v)
            ok(r["ajenas"] == [] and r["propias"] == [] and r["vacias"] == 0 and r["art"] == r["pide"] > 0, f"en {v} solo quedan abiertas sus laminas, y enteras", r); sale()
        r = pg.evaluate("""async()=>{const h=GRILLA.find(x=>x.id==='pedrito');await Arena.open(h,'ramadas');cancelAnimationFrame(0);return probe(`(async()=>{cancelAnimationFrame(frame);route.safe.index=4;route.cleared=true;via=Ramadas;mode='result';await traspaso();
          return {via:via.id,quedan:[...listas].filter(f=>/^(ramadas|alameda|fonda|carril)-/.test(f)).sort(),llenas:art.slice(4).every(i=>i.naturalWidth>500)};})()`)}""")
        ok(r["via"] == "fonda" and r["quedan"] == ["carril-01", "fonda-01", "fonda-gente"] and r["llenas"], "al pasar de las Ramadas a la Fonda se sueltan las del parque", r); sale()
        t = open(ayuda.JUEGO, encoding="utf-8").read() + open(ayuda.RAIZ + "/demo.css", encoding="utf-8").read()
        ok("mix-blend-mode:" not in t.replace("`mix-blend-mode`", ""), "ninguna hoja vuelve a mezclar la pantalla entera"); ok("cerro-01" not in SRC + t, "la lamina de Santa Lucia no se pide en ninguna parte")
    ok(not fallos, "sin errores", fallos[:3]); b.close()

if toca("webkit"):
    if not webkit.hay():
        ayuda.nota("SIN WEBKIT EN ESTE EQUIPO: la memoria del iPhone no se midio (apt-get install webkit2gtk-driver xvfb)")
    else:
        w = webkit.WebKit()
        try:
            w.ir(ayuda.servidor(abiertas=True)); w.js("(window.E=[],addEventListener('error',e=>E.push(e.message)),addEventListener('unhandledrejection',e=>E.push('P '+e.reason)),1)")
            time.sleep(2.5)      # quien abre el juego mira la firma: hasta la B141, la marea dejaba tomados de 200 a 450 MB por el resto de la partida
            w.js("(ended||toTitle(),1)"); ok(w.espera("$('title').classList.contains('ready')"), "WebKit: portada"); m = {"portada": w.memoria()}
            ok(m["portada"] < 600, "WebKit: mirar la firma de Neuralia no deja memoria tomada", m["portada"])
            for v in LUGARES + ["metro"]:
                w.js("(Arena.open(GRILLA[0]," + ("true" if v == "alameda" else repr(v)) + "),1)"); ok(w.espera("Arena.state.mode==='fight'", 25), f"WebKit: {v} abre", w.js("Arena.state.mode+' '+stats.textContent"))
                s0 = w.js("Arena.state.steps"); pico = 0; fin = time.time() + 4
                while time.time() < fin: pico = max(pico, w.memoria()); time.sleep(.3)
                m[v] = pico; ok(w.js("Arena.state.steps") > s0 + 40 and w.js("Arena.state.mode") == "fight", f"WebKit: {v} se juega", w.js("Arena.state.mode")); ok(pico < 1000, f"WebKit: {v} no pasa de 1.000 MB (llegaba a 1.600)", pico)
                w.js("(dispatchEvent(new Event('blur')),$('exit').click(),1)"); time.sleep(.3)
            ok(w.js("E") == [], "WebKit: sin errores", w.js("E")); ayuda.nota(f"WebKit {w.version}, MB por escenario en una sola sesion: {m}")
        finally: w.cierra()
ayuda.resumen("test-memoria")
