"""EL JUEGO EN WEBKIT, el motor del iPhone. Las demas suites corren en Chromium, y el fallo de B126 —1,6 GB al empezar una
pelea— no se veia ahi: Chromium gastaba 360 MB con el mismo codigo.

    sudo apt-get install webkit2gtk-driver xvfb        (Ubuntu 24.04; es WebKitGTK, no Safari: mismo motor, otro telefono)

`hay()` dice si el equipo lo tiene. No es un iPhone: no prueba sus gestos ni su limite de memoria. Prueba que el juego corre
sin errores en ese motor y cuanta memoria pide.
"""
import base64, glob, json, os, shutil, socket, subprocess, time, urllib.error, urllib.request

NAVEGADOR = next(iter(glob.glob("/usr/lib/*/webkit2gtk-4.1/MiniBrowser")), None)
hay = lambda: bool(NAVEGADOR and shutil.which("WebKitWebDriver") and shutil.which("Xvfb"))

def _libre():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0)); return s.getsockname()[1]

class WebKit:
    def __init__(self, ancho=852, alto=430):
        puerto = _libre(); self.disp = f":{puerto % 30000 + 100}"
        e = {k: v for k, v in os.environ.items() if k.lower() not in ("http_proxy", "https_proxy", "all_proxy")}
        e.update(DISPLAY=self.disp, WEBKIT_DISABLE_SANDBOX_THIS_IS_DANGEROUS="1", LIBGL_ALWAYS_SOFTWARE="1", NO_AT_BRIDGE="1")
        nada = dict(stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        self.x = subprocess.Popen(["Xvfb", self.disp, "-screen", "0", "1300x900x24"], **nada); time.sleep(.8)
        self.d = subprocess.Popen(["WebKitWebDriver", f"--port={puerto}"], env=e, **nada); time.sleep(.8)
        self.b = f"http://127.0.0.1:{puerto}"
        try:
            r = self.pide("POST", "/session", {"capabilities": {"alwaysMatch": {"webkitgtk:browserOptions": {"binary": NAVEGADOR, "args": ["--automation"]}}}})
        except Exception:
            self.d.terminate(); self.x.terminate(); raise
        self.s = "/session/" + r["sessionId"]; self.version = r["capabilities"].get("browserVersion")
        self.pide("POST", self.s + "/window/rect", {"width": ancho, "height": alto})

    def pide(self, metodo, ruta, datos=None):
        q = urllib.request.Request(self.b + ruta, method=metodo, data=None if datos is None else json.dumps(datos).encode(), headers={"Content-Type": "application/json"})
        try:
            return json.load(urllib.request.build_opener(urllib.request.ProxyHandler({})).open(q, timeout=60))["value"]
        except urllib.error.HTTPError as e:
            raise RuntimeError(e.read().decode()[:500])

    def ir(self, u): self.pide("POST", self.s + "/url", {"url": u})
    def js(self, c): return self.pide("POST", self.s + "/execute/sync", {"script": "return (" + c + ")", "args": []})
    def espera(self, c, t=20):
        fin = time.time() + t
        while time.time() < fin:
            if self.js(c): return True
            time.sleep(.1)
        return False
    def foto(self, f):
        with open(f, "wb") as q: q.write(base64.b64decode(self.pide("GET", self.s + "/screenshot")))
    def memoria(self):
        """MB del proceso de la pagina (parte proporcional: lo compartido no se cuenta dos veces)."""
        t = 0
        for d in glob.glob("/proc/[0-9]*"):
            try:
                if "WebProcess" in open(d + "/cmdline").read() and f"DISPLAY={self.disp}\0" in open(d + "/environ").read() + "\0":
                    t += sum(int(l.split()[1]) for l in open(d + "/smaps_rollup") if l.startswith("Pss:")) // 1024
            except OSError: pass
        return t
    def cierra(self):
        try: self.pide("DELETE", self.s)
        except Exception: pass
        self.d.terminate(); self.x.terminate()
