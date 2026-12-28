"""LA VERSIÓN NUEVA LLEGA, EN EL MOTOR DEL IPHONE (B147).

`test-sw` prueba la actualización a fondo, en Chromium. Pero quien se quedó en una versión de hace once números jugaba en un
iPhone, y ahí manda otro motor: aquí se repite su caso en WebKit. Una pestaña olvidada con un trabajador viejo —de los que
esperaban a que se cerraran todas— y otra que se abre con el enlace de hoy.

WebKitGTK no es un iPhone: mismo motor, otro aparato. Si el equipo no lo tiene, se dice y no se da por probado.
"""
import http.server, socketserver, threading, time
import ayuda, re, webkit
from pathlib import Path
from ayuda import ok

BUILD = re.search(r'var BUILD = "(\d+)";', (Path(ayuda.RAIZ) / "sw.js").read_text(encoding="utf-8")).group(1)
VIEJO = """var C="z18-90";self.addEventListener("install",e=>e.waitUntil(caches.open(C).then(c=>c.put("assets/_marca.txt",new Response("de la 90")))));
self.addEventListener("activate",e=>e.waitUntil(self.clients.claim()));
self.addEventListener("fetch",e=>{if(e.request.mode==="navigate")e.respondWith(new Response("<!doctype html><title>la 90</title>",{headers:{"Content-Type":"text/html"}}));
else e.respondWith(caches.open(C).then(c=>c.match(e.request)).then(h=>h||fetch(e.request)));});"""
SW = [VIEJO]


class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k): super().__init__(*a, directory=ayuda.RAIZ, **k)
    def log_message(self, *a): pass
    def end_headers(self): self.send_header("Cache-Control", "no-cache"); super().end_headers()
    def do_GET(self):
        q = self.path.split("?")[0]; c = SW[0] if q == "/sw.js" and SW[0] else "<!doctype html><title>primera</title>" if q == "/solo.html" else None
        if c is None: return super().do_GET()
        d = c.encode("utf-8"); self.send_response(200); self.send_header("Content-Type", "application/javascript" if q == "/sw.js" else "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(d))); self.end_headers(); self.wfile.write(d)


if not webkit.hay():
    print("SIN PROBAR: este equipo no tiene WebKitGTK (ver `webkit.py`)"); ok(True, "sin WebKitGTK no se mide, y se dice"); ayuda.resumen("test-actualiza"); raise SystemExit
srv = socketserver.ThreadingTCPServer(("127.0.0.1", 0), H); srv.daemon_threads = True; threading.Thread(target=srv.serve_forever, daemon=True).start()
U = f"http://127.0.0.1:{srv.server_address[1]}/"; w = webkit.WebKit()
VER = "[...document.scripts].map(s=>s.src).filter(u=>u.includes('demo.js')).map(u=>new URL(u).searchParams.get('v'))[0]||document.title"


def asi(c): return w.pide("POST", w.s + "/execute/async", {"script": "const f=arguments[arguments.length-1];(" + c + ").then(f,e=>f('ERROR '+e))", "args": []})
def va(h): w.pide("POST", w.s + "/window", {"handle": h})
def hasta(c, cumple, t=15):
    fin = time.time() + t; r = asi(c)
    while time.time() < fin and not cumple(r): time.sleep(.25); r = asi(c)
    return r


MARCA = "fetch('assets/_marca.txt').then(r=>r.text())"
try:
    vieja = w.pide("GET", w.s + "/window"); w.ir(U + "solo.html")
    asi("navigator.serviceWorker.register('sw.js').then(()=>navigator.serviceWorker.ready).then(()=>1)")
    ok(hasta("Promise.resolve(!!navigator.serviceWorker.controller)", bool), "una pestaña queda abierta con la version vieja"); w.js("(window.VIVA=1)")
    SW[0] = None                                             # el servidor publica la version de hoy
    otra = w.pide("POST", w.s + "/window/new", {"type": "tab"})["handle"]; va(otra); w.ir(U + "inicio.html?sw=1")
    ok(w.js(VER) == "la 90", "el caso existe: la primera vez todavia abre la vieja", w.js(VER))
    asi("navigator.serviceWorker.getRegistration().then(r=>r.update()).then(()=>1)"); c = hasta("caches.keys()", lambda c: "18z-paginas" in c)
    ok(f"z18-{BUILD}" in c and "z18-90" in c, "la nueva se baja entera y la vieja se conserva", c)
    w.ir(U + "inicio.html?sw=1&otra=1"); listo = w.espera("typeof Arena!=='undefined'", 25)
    ok(listo and w.js(VER) == BUILD, "con solo volver a abrir, llega la version de hoy", w.js(VER))
    va(vieja); r = [w.js("window.VIVA===1"), asi(MARCA)]
    ok(r == [True, "de la 90"], "la pestaña olvidada no se recarga y sigue con lo suyo", r)
    w.ir("about:blank"); va(otra); w.ir(U + "inicio.html?sw=1&otra=2"); c = hasta("caches.keys()", lambda c: "z18-90" not in c)
    ok("z18-90" not in c and f"z18-{BUILD}" in c, "y al cerrarla se suelta su paquete", c)
finally: w.cierra()
ayuda.resumen("test-actualiza")
