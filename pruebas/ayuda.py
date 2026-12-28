"""
Piezas compartidas por todas las suites.

REGLA QUE SOSTIENE TODO ESTO: una prueba que no puede FALLAR no es una
prueba. `resumen()` termina el proceso con codigo distinto de cero cuando
hay fallas, y `correr-todo.py` decide por ese codigo y por nada mas. En
otro proyecto esto ya costo caro: una suite imprimia "HAY FALLAS" y salia
con codigo 0, asi que la regresion la contaba en verde. `chk-arnes.py`
vigila justamente eso.
"""
import json, re, shutil, glob, http.server, os, socket, socketserver, sys, threading

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JUEGO = os.path.join(RAIZ, "inicio.html")

# ---------------------------------------------------------------- contador
_ok, _fallas, _notas = 0, [], []

def ok(cond, etiqueta, detalle=""):
    """Registra una comprobacion. `detalle` se imprime solo si falla."""
    global _ok
    if cond:
        _ok += 1
    else:
        _fallas.append((etiqueta, str(detalle)))
    return bool(cond)

def casi(a, b, tol, etiqueta):
    return ok(abs(a - b) <= tol, etiqueta, f"{a} vs {b} (tolerancia {tol})")

# Recargar en plena pelea ofrece seguir (B104, `#retomo`) y eso tapa la portada. Las suites que recargan para medir
# OTRA cosa —guardados, migraciones— piden arrancar sin esa marca; el aviso en si lo mide `test-cortes`.
SIN_AVISO = "try{localStorage.removeItem('18z.viva.v1')}catch{}"

# Las lecturas de «La Víspera» (noticieros, televisor, kiosko) salen SOLAS una vez por personaje y detienen el juego.
# Las suites que miden otra cosa parten con todas vistas: el SERVIDOR DE PRUEBAS agrega estas marcas al documento
# (el juego publicado no tiene ningun atajo). Quien mide las lecturas pide `servidor(historia=True)`: test-historia.
# El papel de Paco Zombie NO se puede dar por leido asi: quien recorra la etapa entera tiene que apretar su botón (`TOMA`) y leerlo (`LEE`).
VISTO = ("<script>try{for(const h of ['pedrito','lamon','eltono','tatan','lamami','elboris','tiaevelyn','falzate'])"
         "if(!localStorage.getItem('18z.visto.v1.'+h))localStorage.setItem('18z.visto.v1.'+h,'{\"intro\":1,\"tele\":1,\"kiosco\":1}')}catch{}</script>")
# B138 · En toda apertura el juego muestra primero la firma de Neuralia y espera UN toque. La PRIMERA vez de cada sesion de prueba eso pasa tal cual
# —las suites tocan `#casaIr` y despues `#skip`, como una persona—; al RECARGAR, el servidor de pruebas pasa derecho a la portada, para que quien mide
# guardados no vuelva a ver la intro. El juego publicado no tiene ningun atajo. Quien mide la pantalla de la casa pide `servidor(casa=True)`: test-casa.
CASA = ("<script>try{if(localStorage.getItem('18z.prueba.casa')){ended||toTitle(true);}else localStorage.setItem('18z.prueba.casa','1');}catch{}</script>")
# Para los recorridos automaticos: pasa todas las paginas abiertas y deja el juego en marcha.
LEE = "(()=>{while(Historia.abierta){const r=performance.now;performance.now=()=>r.call(performance)+1e4;Historia.avanzar();performance.now=r;}cancelAnimationFrame(frame);})()"

# B138 · La carta de Paco Zombie ya no se abre sola: los recorridos automaticos llegan a ella y aprietan LEER LA CARTA, como cualquiera.
# B145 · Los recorridos que solo miran la ruta despejan las pantallas cerradas entre puertas sin sumar bajas ni puntos.
# Para probar un punto de la calle: las pantallas de antes ya se dieron por peleadas.
HECHOS = "route.hechos=new Set((via.cercos||[]).map(q=>q.id));"
DESPEJA = "if(route?.cerco){foes=[];reserve=[];}"
TOMA = "if(route&&!route.locked&&lugarLectura()==='papel')mirar();"

# B141 · El guion de pelea de los recorridos de continuidad. En la Alameda ya no basta con apretar puño: esquiva lo avisado, corta con patada lo que
# ya viene y parte cada oleada con la vida llena, porque esas suites miden que la ruta y las cuentas cuadren. La dificultad se mide en test-entradas.
PELEA = ("(t=>{if(!route.locked)return;let c=null;if(via===Alameda||via===Ramadas){const o=route.safe.index*10+wave;if(route.olaGuion!==o){route.olaGuion=o;p.hp=100;}}if(via===Alameda){"
         "if(foes.some(e=>e.esc?.fase==='aviso'&&e.esc.t<14||(e.warn&&e.warn<10||e.lanza&&e.wind>0&&e.wind<12*dt)&&Math.abs(e.y-p.y)<36)&&!p.dodgeCool){press('dodge');release('dodge');}"
         "c=foes.find(e=>(e.wind>0||e.runner&&!e.exposed)&&!e.guard&&Math.abs(e.x-p.x)<140&&Math.abs(e.y-p.y)<30);}"
         "if(c?!p.cool&&!p.attack:t%18===0){const k=c||t%54===0?'kick':'hit';press(k);release(k);}})(t);")
# Las bajas acumuladas al despejar cada tramo de la Alameda (test-continuidad las cuenta aparte, desde el mapa).
BAJAS = "Alameda.BAJAS[1].slice(1)"

def nota(txt):
    _notas.append(txt)

def resumen(nombre):
    for n in _notas:
        print(f"   · {n}")
    if _fallas:
        print(f"\n[FALLA] {nombre}: {_ok} OK, {len(_fallas)} FALLAS")
        for e, d in _fallas:
            print(f"   ✗ {e}" + (f"  → {d}" if d else ""))
        sys.exit(1)
    print(f"[OK] {nombre}: {_ok} comprobaciones")
    sys.exit(0)

# ---------------------------------------------------------------- servidor
class _H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=RAIZ, **k)
    def guess_type(self, path):
        t = super().guess_type(path)
        # el anfitrion real manda charset; sin esto salen acentos rotos y
        # una prueba de texto falla por el motivo equivocado
        return "text/html; charset=utf-8" if t == "text/html" else t
    historia = casa = abiertas = False; cambia = None
    reglas = ()                       # las cabeceras de vercel.json, cuando se piden: el juego se prueba BAJO su politica real
    def end_headers(self):
        ruta = self.path.split("?")[0]
        for fuente, pares in self.reglas:
            if re.fullmatch(fuente, ruta):
                for k, v in pares:
                    if k.lower() != "content-type": self.send_header(k, v)
        super().end_headers()
    def do_GET(self):
        if (not (self.historia and self.casa) or self.abiertas or self.cambia) and self.path.split("?")[0] in ("/", "/inicio.html"):
            with open(JUEGO, "rb") as f:
                d = f.read()
            if not self.historia: d = d.replace(b'<script src="identidad.js', VISTO.encode() + b'<script src="identidad.js', 1)
            if self.abiertas: d = d.replace(b'<script>\n/* Solo para vistas', b'<script>window.TODO_ABIERTO=true</script><script>\n/* Solo para vistas', 1)
            if self.cambia: d = d.replace(self.cambia[0].encode(), self.cambia[1].encode())
            if not self.casa: d = d.replace(b'<script src="game/historia.js', CASA.encode() + b'<script src="game/historia.js', 1)
            self.send_response(200); self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(d))); self.end_headers(); self.wfile.write(d)
            return
        super().do_GET()
    def log_message(self, *a):
        pass
    def handle_one_request(self):
        # Cerrar el navegador a mitad de una descarga rompe la tuberia y
        # el hilo del servidor escupe un rastro que no es un fallo de
        # nada. Se traga aqui para que la salida de las suites sea legible.
        try:
            super().handle_one_request()
        except (BrokenPipeError, ConnectionResetError):
            self.close_connection = True

def _reglas():
    with open(os.path.join(RAIZ, "vercel.json"), encoding="utf-8") as f:
        return [(h["source"], [(c["key"], c["value"]) for c in h["headers"]]) for h in json.load(f)["headers"]]

def servidor(historia=False, politica=False, casa=False, abiertas=False, cambia=None):
    """Levanta el juego en un puerto libre. Uno por proceso, asi que las
    suites no se estorban entre si al correr en serie o en paralelo. `abiertas`: con las etapas 3 y 4 abiertas (B138: hoy el juego las tiene cerradas
    mientras se desarrollan), para las suites que las miden. `cambia`: (texto, reemplazo) en el
    documento, para probar lo que pasará el día que se toque un número."""
    s = socket.socket(); s.bind(("127.0.0.1", 0)); puerto = s.getsockname()[1]; s.close()
    srv = socketserver.TCPServer(("127.0.0.1", puerto), type("_Hs", (_H,), {"historia": historia, "casa": casa, "abiertas": abiertas, "cambia": cambia, "reglas": _reglas() if politica else ()}))
    srv.allow_reuse_address = True
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return f"http://127.0.0.1:{puerto}/inicio.html"

# ---------------------------------------------------------------- navegador
def chromium_path():
    """Donde esta el Chromium de este entorno.

    Se buscan VARIOS nombres de carpeta a proposito. Playwright renombro
    `chrome-linux` a `chrome-linux64` entre versiones, y con un solo patron
    la regresion entera se cayo de golpe sin que la app tuviera nada: al no
    encontrar ruta se lanzaba el Chromium POR DEFECTO, que apunta a una
    compilacion que este entorno no trae. `Z18_CHROME` manda sobre todo,
    para el dia que corra en otra maquina —un runner de CI, por ejemplo—.
    """
    fijo = os.environ.get("Z18_CHROME")
    if fijo and os.path.exists(fijo):
        return fijo
    patrones = ["/opt/pw-browsers/chromium-*/chrome-linux*/chrome",
                "/opt/pw-browsers/chromium-*/*/chrome-linux*/chrome",
                "/root/.cache/ms-playwright/chromium-*/chrome-linux*/chrome"]
    for patron in patrones:
        for p in sorted(glob.glob(patron), reverse=True):
            if os.access(p, os.X_OK):
                return p
    return None

async def navegador(pw, **kw):
    ruta = chromium_path()
    args = ["--no-sandbox", "--disable-dev-shm-usage"] + kw.pop("args", [])
    if ruta:
        return await pw.chromium.launch(executable_path=ruta, args=args, **kw)
    return await pw.chromium.launch(args=args, **kw)

# ---------------------------------------------------------------- escenario
async def abrir(pw, ancho=844, alto=390, con_audio=False, **kw):
    """Devuelve (navegador, pagina, errores, respuestas_malas) con el juego
    cargado y la intro ya saltada, que es donde empiezan casi todas las
    comprobaciones."""
    args = ["--autoplay-policy=no-user-gesture-required"] if con_audio else []
    b = await navegador(pw, args=args, **kw)
    pg = await b.new_page(viewport={"width": ancho, "height": alto})
    errores, malas = [], []
    pg.on("pageerror", lambda e: errores.append(str(e)))
    # El eco de consola de un recurso que falta NO trae la URL, asi que no
    # se puede filtrar el favicon por ahi. Los recursos que faltan los
    # vigila `malas`, que si ve la direccion; aqui solo interesan los
    # errores de JavaScript de verdad.
    pg.on("console", lambda m: errores.append("console.error: " + m.text)
          if m.type == "error" and "Failed to load resource" not in m.text
          and "CERT" not in m.text else None)
    pg.on("response", lambda r: malas.append((r.status, r.url.rsplit("/", 1)[-1]))
          if r.status >= 400 and "favicon" not in r.url else None)
    await pg.goto(servidor())
    await pg.click("#casaIr")
    await pg.wait_for_timeout(900)
    return b, pg, errores, malas

async def al_titulo(pg, espera=2400):
    """Salta la intro y espera a que termine la coreografia de entrada."""
    await pg.evaluate("toTitle()")
    await pg.wait_for_timeout(espera)

async def a_seleccion(pg, espera=1900):
    """Entra a la pantalla de seleccion y espera a que la cortina termine."""
    await pg.evaluate("SEL.entrar()")
    await pg.wait_for_timeout(espera)

async def tocar(pg, sel):
    """Toque sintetico: la app atiende pointerdown, no click."""
    await pg.evaluate(
        f"document.querySelector({sel!r}).dispatchEvent("
        "new PointerEvent('pointerdown',{bubbles:true}))")

async def tocar_casilla(pg, i):
    await pg.evaluate(
        f"document.querySelectorAll('#slots .slot')[{i}]"
        ".dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))")

async def indice(pg, ident):
    """La casilla de un personaje por su ID.

    Indexar por posicion dejo de valer cuando la grilla paso a orden
    alfabetico, y volvera a romperse con el proximo cambio de orden. Lo
    que las suites quieren decir es «la ficha de Pedrito», no «la
    tercera»: escrito asi, el orden puede cambiar y las pruebas siguen
    diciendo lo mismo."""
    return await pg.evaluate("i=>GRILLA.findIndex(h=>h.id===i)", ident)


async def jugables(pg):
    """Los ids que hoy se pueden pelear, en el orden de la grilla."""
    return await pg.evaluate("GRILLA.filter(h=>h.power).map(h=>h.id)")


async def reparto(pg):
    """El reparto completo, tal como lo ve el juego."""
    return await pg.evaluate("PERSONAJES.map(p=>({id:p.id,nom:p.nom,w:p.w,h:p.h,sexo:p.sexo}))")

async def grilla(pg):
    """El orden de la GRILLA, que es alfabetico y no el de la lista."""
    return await pg.evaluate(
        "GRILLA.map(p=>({id:p.id,nom:p.nom,w:p.w,h:p.h,sexo:p.sexo,power:!!p.power}))")

async def portada(pg):
    """Los cinco que salieron sorteados en la pantalla de inicio."""
    return await pg.evaluate("CAST.map(p=>({id:p.id,nom:p.nom,sexo:p.sexo}))")
