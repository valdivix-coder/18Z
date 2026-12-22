"""UNA VERSION ENTERA O NINGUNA.

Lo que esta suite impide que vuelva, con nombre y apellido: el juego
arrancando hecho de DOS versiones —el `inicio.html` nuevo con el
`demo.js` viejo—. Pasaba porque el service worker iba a la red primero
ARCHIVO POR ARCHIVO y cada uno caia a la cache por su cuenta cuando la
senal fallaba. Con buena senal no se ve nunca; con la senal a medias de
una micro, si. Es el fallo que se reporto como «vuelve la version
anterior» y «se corta un poco», y es imposible de reproducir a mano.

Lo que se comprueba:
 · que el service worker se registre y se active de verdad;
 · que al instalar se descargue el ARMAZON COMPLETO —documento, estilos
   y los tres scripts— en la cache de ESTA version;
 · que las caches de versiones anteriores se borren al activar;
 · que sin red el juego siga arrancando desde esa cache;
 · que una version que no se pueda descargar ENTERA no deje nada suyo
   —ni siquiera la cache a medias: lo encontro esta prueba, no la
   lectura del codigo—;
 · y la propiedad que lo resume: en la cache de una version no hay ni un
   archivo pedido con el numero de otra.

Una mutacion que NO cae, y es correcto: llamar a `skipWaiting()` antes
de la descarga en vez de despues. Da lo mismo, porque un service worker
cuya instalacion falla no se activa igual. Queda escrito para que nadie
pierda la tarde buscandole una prueba.
"""
import asyncio, re, socket, socketserver, threading
from pathlib import Path
from playwright.async_api import async_playwright
import ayuda
from ayuda import ok


# Lo que el servidor sirve EN LUGAR del archivo de disco, por ruta. Es
# como se finge una publicacion nueva sin tocar el repositorio.
SUPLANTA = {}


# R09: lo que el servidor contesta EN LUGAR del archivo, con estado, tipo y demora a voluntad.
# ruta -> dict(status, tipo, cuerpo, demora). Es como se finge un servidor que falla, cuelga o
# publica otra compilacion sin tocar el repositorio.
FALLA = {}
# R09: reemplazos de TEXTO sobre un archivo real: ruta -> (viejo, nuevo). Sirve para decir que el
# documento publicado ya es de la compilacion siguiente.
REEMPLAZA = {}


class _Suplantador(ayuda._H):
    def do_GET(self):
        ruta = self.path.split("?")[0]
        if ruta == "/" and "/inicio.html" in FALLA:
            ruta = "/inicio.html"
        if ruta in FALLA:
            f = FALLA[ruta]
            if f.get("demora"):
                import time; time.sleep(f["demora"])
            cuerpo = f.get("cuerpo", "").encode("utf-8")
            self.send_response(f.get("status", 200))
            self.send_header("Content-Type", f.get("tipo", "text/html; charset=utf-8"))
            self.send_header("Content-Length", str(len(cuerpo)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(cuerpo)
            return
        if ruta in REEMPLAZA:
            viejo, nuevo = REEMPLAZA[ruta]
            archivo = Path(ayuda.RAIZ) / ruta.lstrip("/")
            cuerpo = archivo.read_text(encoding="utf-8").replace(viejo, nuevo).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(cuerpo)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(cuerpo)
            return
        if ruta in SUPLANTA:
            cuerpo = SUPLANTA[ruta].encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/javascript")
            self.send_header("Content-Length", str(len(cuerpo)))
            self.send_header("Cache-Control", "no-cache")
            self.end_headers()
            self.wfile.write(cuerpo)
            return
        return super().do_GET()


def servidor_apagable():
    """Un servidor propio, con el mando para APAGARLO.

    `ayuda.servidor()` no lo devuelve, y aqui hace falta: la unica forma
    honesta de comprobar que el juego abre sin red es que no haya red.
    Con `set_offline` de Playwright las peticiones que hace el propio
    service worker pueden seguir saliendo, asi que la prueba pasaba
    igual con el paracaidas quitado — comprobado."""
    s = socket.socket(); s.bind(("127.0.0.1", 0))
    puerto = s.getsockname()[1]; s.close()
    srv = socketserver.ThreadingTCPServer(("127.0.0.1", puerto), _Suplantador)
    srv.daemon_threads = True
    srv.allow_reuse_address = True
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f"http://127.0.0.1:{puerto}/"

SW = (Path(ayuda.RAIZ) / "sw.js").read_text(encoding="utf-8")
BUILD = re.search(r'var BUILD = "(\d+)";', SW).group(1)
CACHE = "z18-" + BUILD
# La version que se finge: la siguiente, calculada. Escrita a mano se
# volvia la de verdad en cuanto alguien sellaba, y entonces la prueba
# fallaba por el motivo equivocado — paso.
SIGUIENTE = str(int(BUILD) + 1)
CACHE_SIG = "z18-" + SIGUIENTE


async def main():
    async with async_playwright() as pw:
        b = await ayuda.navegador(pw)
        ctx = await b.new_context(viewport={"width": 844, "height": 390})
        pg = await ctx.new_page()
        errores = []
        pg.on("pageerror", lambda e: errores.append(str(e)))
        srv, raiz = servidor_apagable()
        juego = raiz + "inicio.html"

        # LA PAGINA QUE REGISTRA NO CARGA EL JUEGO, y eso es la mitad de
        # la prueba. Si el armazon se midiera desde el juego ya cargado,
        # cada script estaria en la cache por haberse PEDIDO, no por
        # haberse instalado: quitar un archivo de la descarga atomica no
        # haria caer nada. Comprobado — la primera version de esta suite
        # pasaba con `demo.js` fuera del armazon.
        await pg.route("**/solo-sw.html", lambda r: r.fulfill(
            content_type="text/html; charset=utf-8",
            body="<!doctype html><title>sw</title>"))
        await pg.goto(raiz + "solo-sw.html?sw=1")
        await pg.evaluate("""caches.open('z18-00').then(c=>c.put('viejo.txt',
                             new Response('de otra version')))""")
        await pg.evaluate("navigator.serviceWorker.register('sw.js')")
        listo = await pg.evaluate("""(async()=>{
          if(!('serviceWorker' in navigator)) return 'sin soporte';
          const r = await navigator.serviceWorker.ready;
          if(r.active && r.active.state !== 'activated'){
            await new Promise(ok=>{
              const mira=()=>{ if(r.active.state==='activated'){
                r.active.removeEventListener('statechange',mira); ok(); } };
              r.active.addEventListener('statechange',mira); mira();
            });
          }
          return r.active ? r.active.state : 'sin activo';
        })()""")
        ok(listo == "activated", "el service worker queda activo", listo)

        claves = await pg.evaluate("caches.keys()")
        ok(CACHE in claves, f"existe la cache de esta version ({CACHE})", claves)
        ok("z18-00" not in claves,
           "y la cache de la version anterior se borro al activar", claves)

        guardado = await pg.evaluate("""async(nombre)=>{
          const c = await caches.open(nombre);
          return (await c.keys()).map(r=>new URL(r.url).pathname +
                                         new URL(r.url).search);
        }""", CACHE)
        for pieza in ["/inicio.html",
                      f"/demo.css?v={BUILD}",
                      f"/identidad.js?v={BUILD}",
                      f"/game/stages.js?v={BUILD}",
                      f"/demo.js?v={BUILD}",
                      "/assets/logo.webp", "/assets/intro-frame0.webp",
                      "/assets/sel-bg.webp", "/assets/bungee.ttf",
                      "/assets/pixel.ttf", "/manifest.json"]:
            ok(pieza in guardado, f"el armazon trae {pieza}", guardado)

        # LA PROPIEDAD QUE LO RESUME. No se cuentan archivos: se exige que
        # NINGUNO lleve el numero de otra version. Asi la prueba sigue
        # valiendo cuando el armazon crezca.
        intrusos = [u for u in guardado
                    if re.search(r"\?v=(\d+)", u or "")
                    and re.search(r"\?v=(\d+)", u).group(1) != BUILD]
        ok(not intrusos,
           "en la cache de esta version no hay nada de otra", intrusos)

        # UNA INSTALACION QUE FALLA NO PUEDE DEJAR EL TELEFONO A MEDIAS.
        # Es el corazon de todo esto: se finge una version 53 cuyo
        # armazon pide un archivo que no existe —una publicacion a
        # medias, una senal que se corta a mitad—. Tiene que NO
        # instalarse y dejar la 52 entera, no media 53.
        falso = SW.replace('var BUILD = "%s";' % BUILD,
                           'var BUILD = "%s";' % SIGUIENTE)
        falso = falso.replace('  "manifest.json"',
                              '  "manifest.json",\n  "no-existe.js?v=" + BUILD')
        SUPLANTA["/sw.js"] = falso
        try:
            await pg.evaluate("""(async()=>{
              const r = await navigator.serviceWorker.getRegistration();
              try{ await r.update(); }catch(e){}
              await new Promise(ok=>setTimeout(ok, 1800));
            })()""")
        except Exception:
            pass
        SUPLANTA.pop("/sw.js", None)
        tras = await pg.evaluate("caches.keys()")
        ok(CACHE_SIG not in tras,
           "una version que no se pudo descargar entera NO deja cache suya", tras)
        ok(CACHE in tras,
           "y la version anterior sigue completa", tras)

        # El juego de verdad, para saber que el armazon instalado sirve.
        pgj = await ctx.new_page()
        await pgj.goto(juego)
        await pgj.wait_for_function("typeof Arena !== 'undefined'", timeout=15000)
        ok(True, "con el armazon instalado el juego carga")

        # Un dibujo repintado con el MISMO nombre: el navegador guarda el arte siete dias por su cuenta, asi que lo que
        # falta en una version nueva se pide revalidando. Se mira el codigo, no el efecto (exigiria esperar esos dias).
        trabajador = Path(ayuda.RAIZ, "sw.js").read_text(encoding="utf-8")
        ok(trabajador.count('fetch(req, {cache:"no-cache"})') == 1, "el arte que falta en esta version se revalida con el servidor")
        await pgj.close()

        # ---------- R09 · S1 a S4: el paquete instalado manda, con una aplicacion anterior en uso ----------
        async def abre(sufijo, espera=15000):
            pgx = await ctx.new_page(); fx = []
            pgx.on("pageerror", lambda e: fx.append(str(e)))
            t0 = asyncio.get_event_loop().time()
            await pgx.goto(juego + sufijo, wait_until="commit")
            try:
                await pgx.wait_for_function("typeof Arena !== 'undefined'", timeout=espera)
                cargo = True
            except Exception:
                cargo = False
            return pgx, fx, cargo, asyncio.get_event_loop().time() - t0
        async def construccion(pgx):
            return await pgx.evaluate("""[...document.scripts].map(s=>s.src).filter(u=>u.includes('demo.js')).map(u=>new URL(u).searchParams.get('v'))[0]||null""")
        # S1 · el documento falla, pero hay copia buena de ESTE paquete
        REAL = (Path(ayuda.RAIZ) / "inicio.html").read_text(encoding="utf-8")
        casos = {
            "500": dict(status=500, tipo="text/html; charset=utf-8", cuerpo="<h1>error del servidor</h1>"),
            "404": dict(status=404, tipo="text/html; charset=utf-8", cuerpo="<h1>no existe</h1>"),
            "contenido incorrecto": dict(status=200, tipo="text/plain", cuerpo="hola"),
            "500 con cuerpo valido": dict(status=500, tipo="text/html; charset=utf-8", cuerpo=REAL + "<script>window.__ERR=1</script>"),
            "texto plano con cuerpo valido": dict(status=200, tipo="text/plain; charset=utf-8", cuerpo=REAL + "<script>window.__ERR=1</script>"),
            "html vacio de otra cosa": dict(status=200, tipo="text/html; charset=utf-8", cuerpo="<!doctype html><title>x</title>"),
        }
        for nombre, falla in casos.items():
            FALLA["/inicio.html"] = falla
            pgx, fx, cargo, _ = await abre("?s1=" + nombre.replace(" ", "-"))
            FALLA.pop("/inicio.html", None)
            limpio = cargo and await pgx.evaluate("window.__ERR!==1")
            ok(cargo and limpio and await construccion(pgx) == BUILD, f"S1 documento {nombre}: se sirve la copia validada de ESTA compilacion", [cargo])
            ok(not fx, f"S1 documento {nombre}: sin errores", fx[:2])
            await pgx.close()
        # S1 · red colgada: a los 3 s manda la copia
        FALLA["/inicio.html"] = dict(status=200, tipo="text/html; charset=utf-8", cuerpo="x", demora=7)
        pgx, fx, cargo, seg = await abre("?s1=colgada", espera=9000)
        FALLA.pop("/inicio.html", None)
        ok(cargo and seg < 6.5, "S1 red colgada: abre desde la copia en unos 3 s, sin esperar al servidor", round(seg, 1))
        await pgx.close()
        # S2 · el servidor ya publica la compilacion SIGUIENTE: la activa NO la mezcla con su paquete
        REEMPLAZA["/inicio.html"] = ("?v=" + BUILD, "?v=" + SIGUIENTE)
        pgx, fx, cargo, _ = await abre("?s2=1")
        REEMPLAZA.pop("/inicio.html", None)
        ok(cargo and await construccion(pgx) == BUILD, "S2 un HTML de una compilacion mas nueva no se sirve sobre scripts de la activa", await construccion(pgx))
        intrusos = await pg.evaluate("""async(n)=>{const out=[];for(const k of await caches.keys()){
          const c=await caches.open(k);for(const r of await c.keys()){const u=new URL(r.url);
          if(u.searchParams.has('v')&&u.searchParams.get('v')!==n)out.push(k+' '+u.pathname+u.search);}}return out;}""", BUILD)
        ok(not intrusos, "S2 y ninguna cache se contamina con archivos de otra compilacion", intrusos)
        await pgx.close()

        # S3 · una instalacion siguiente con una pieza de contenido incorrecto (200 pero no es un script) se descarta
        sig_sw = SW.replace('var BUILD = "%s";' % BUILD, 'var BUILD = "%s";' % SIGUIENTE)
        SUPLANTA["/sw.js"] = sig_sw
        REEMPLAZA["/inicio.html"] = ("?v=" + BUILD, "?v=" + SIGUIENTE)
        FALLA["/game/fonda.js"] = dict(status=200, tipo="text/html; charset=utf-8", cuerpo="<h1>no es un script</h1>")
        await pg.evaluate("""(async()=>{const r=await navigator.serviceWorker.getRegistration();try{await r.update();}catch(e){}
          await new Promise(ok=>setTimeout(ok,1800));})()""")
        FALLA.pop("/game/fonda.js", None); SUPLANTA.pop("/sw.js", None); REEMPLAZA.pop("/inicio.html", None)
        tras = await pg.evaluate("caches.keys()")
        ok(CACHE_SIG not in tras and CACHE in tras, "S3 una pieza con contenido incorrecto descarta la instalacion y queda la anterior entera", tras)
        # S3 · el documento nuevo debe ser de la compilacion que se instala
        SUPLANTA["/sw.js"] = sig_sw          # pero el documento sigue siendo el de la compilacion actual
        await pg.evaluate("""(async()=>{const r=await navigator.serviceWorker.getRegistration();try{await r.update();}catch(e){}
          await new Promise(ok=>setTimeout(ok,1800));})()""")
        SUPLANTA.pop("/sw.js", None)
        tras = await pg.evaluate("caches.keys()")
        ok(CACHE_SIG not in tras, "S3 un trabajador nuevo cuyo documento no es de su compilacion no se instala", tras)

        # S4 · una actualizacion COMPLETA llega con una partida viva en otra pestaña
        sig_sw = SW.replace('var BUILD = "%s";' % BUILD, 'var BUILD = "%s";' % SIGUIENTE)
        await pg.evaluate("localStorage.setItem('18z.hero','lamon')")
        pa, fa, cargo, _ = await abre("?s4=a")
        ok(cargo, "S4 pestaña A con la aplicacion anterior en uso")
        await pa.evaluate("localStorage.setItem('18z.hero','lamon')")
        SUPLANTA["/sw.js"] = sig_sw
        REEMPLAZA["/inicio.html"] = ("?v=" + BUILD, "?v=" + SIGUIENTE)
        await pa.evaluate("""(async()=>{const r=await navigator.serviceWorker.getRegistration();await r.update();
          await new Promise(ok=>setTimeout(ok,2200));})()""")
        est = await pa.evaluate("""(async()=>{const r=await navigator.serviceWorker.getRegistration();
          return {esperando:!!r.waiting,activo:!!r.active,claves:await caches.keys()}})()""")
        ok(est["esperando"] and est["activo"], "S4 la version nueva queda ESPERANDO mientras haya clientes de la anterior", est)
        ok(CACHE_SIG in est["claves"] and CACHE in est["claves"], "S4 se conservan los dos paquetes completos mientras tanto", est["claves"])
        ok(await pa.evaluate("typeof Arena!=='undefined' && !document.hidden") and await construccion(pa) == BUILD,
           "S4 la pestaña viva sigue con su paquete, sin recarga forzada ni partida reclamada")
        # una URL versionada de OTRA compilacion no se sirve del paquete en espera ni se guarda en el activo
        SUPLANTA["/demo.js"] = "/*DE-LA-RED*/"
        busco = await pa.evaluate("fetch('demo.js?v=%s',{cache:'no-store'}).then(r=>r.text())" % SIGUIENTE)
        SUPLANTA.pop("/demo.js", None)
        ok(busco.startswith("/*DE-LA-RED*/"), "S4 la lectura activa se acota a SU paquete: no toma archivos del paquete en espera", busco[:40])
        guardado_ajeno = await pa.evaluate("""async(n)=>{const c=await caches.open('z18-'+n);
          return (await c.keys()).map(r=>r.url).filter(u=>u.includes('demo.js?v=%s'))}""" % SIGUIENTE, BUILD)
        ok(guardado_ajeno == [], "S4 y lo pedido de otra compilacion no se guarda en el paquete activo", guardado_ajeno)
        pbb, fb, cargo, _ = await abre("?s4=b")
        ok(cargo and await construccion(pbb) == BUILD, "S4 una segunda pestaña, con la nueva ya publicada, abre el paquete ACTIVO (sin mezcla)", await construccion(pbb))
        await pbb.close(); await pa.close()
        await pg.close()
        SUPLANTA["/sw.js"] = sig_sw
        # al cerrarse todos los clientes la nueva toma el mando; se vuelve con y sin red
        pg = await ctx.new_page(); await pg.goto(raiz + "solo-sw.html?sw=1")
        await pg.wait_for_timeout(2500)
        await pg.evaluate("navigator.serviceWorker.register('sw.js')")
        claves = []
        for _ in range(20):
            claves = await pg.evaluate("caches.keys()")
            if CACHE not in claves: break
            await pg.wait_for_timeout(400)
        ok(CACHE_SIG in claves and CACHE not in claves, "S4 cerradas las pestañas, la nueva activa y retira SOLO su paquete anterior", claves)
        await pg.evaluate("caches.open('ajena-del-usuario').then(c=>c.put('x',new Response('y')))")
        pc, fc, cargo, _ = await abre("?s4=c")
        ok(cargo and await construccion(pc) == SIGUIENTE, "S4 al volver abre el paquete nuevo completo", await construccion(pc))
        ok(await pc.evaluate("localStorage.getItem('18z.hero')") == "lamon" and "ajena-del-usuario" in await pc.evaluate("caches.keys()"),
           "S4 el heroe y las caches ajenas siguen intactos (no se limpia el almacenamiento del usuario)")
        await pc.close()
        SUPLANTA.pop("/sw.js", None); REEMPLAZA.pop("/inicio.html", None)

        # SIN RED DE VERDAD: se apaga el servidor.
        srv.shutdown()
        pg2 = await ctx.new_page()
        fallos = []
        pg2.on("pageerror", lambda e: fallos.append(str(e)))
        await pg2.goto(juego)
        await pg2.wait_for_function("typeof Arena !== 'undefined'", timeout=15000)
        vivo = await pg2.evaluate("""({
          arena: typeof Arena !== 'undefined',
          reparto: typeof PERSONAJES !== 'undefined' && PERSONAJES.length,
          etapas: typeof Alameda !== 'undefined',
          marca: typeof Firma !== 'undefined'
        })""")
        ok(vivo["arena"] and vivo["etapas"] and vivo["marca"],
           "sin red el juego arranca entero desde la cache", vivo)
        ok(vivo["reparto"] == 8, "y con su reparto", vivo["reparto"])
        ok(await pg2.evaluate("""async()=> {
          const logo = new Image();
          logo.src="assets/logo.webp";
          await logo.decode();
          return logo.naturalWidth>0;
        }"""), "el logotipo se puede dibujar sin red")
        ok(not fallos, "sin errores de JavaScript estando sin red", fallos[:2])

        # Y EL PARACAIDAS, AISLADO. Lo de arriba no bastaba: con el
        # servidor apagado, la propia cache HTTP del navegador puede
        # contestar el documento, asi que la prueba pasaba igual con el
        # paracaidas del service worker quitado —comprobado—. Se pide una
        # direccion que la cache del navegador NO puede tener; si el
        # juego aparece, lo sirvio el service worker desde su copia.
        pg3 = await ctx.new_page()
        rotos = []
        pg3.on("pageerror", lambda e: rotos.append(str(e)))
        try:
            await pg3.goto(juego + "?sin-red=1")
            await pg3.wait_for_function("typeof Arena !== 'undefined'", timeout=15000)
            paracaidas = True
        except Exception as e:
            paracaidas = False
        ok(paracaidas,
           "una direccion nueva, sin red, la sirve el service worker de su copia")

        ok(not errores, "sin errores de JavaScript", errores[:2])
        await b.close()
    ayuda.resumen("test-sw")


asyncio.run(main())
