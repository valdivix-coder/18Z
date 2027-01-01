"""B169 · La intro 09 de 40,25 segundos: UNA película con su sonido adentro, que toca el propio teléfono. Aquí se vigila cómo la usa el juego:
 1. la película trae los cuadros que dice, su sonido, el índice adelante, y pesa lo acordado;
 2. la mezcla: el trueno y la explosión llegan juntos tras la espera; la gota y el micrófono suenan en su cuadro; la canción vuelve a compás;
 3. NADIE LE TOCA LA VELOCIDAD NI LA HACE SALTAR mientras corre. Es lo que la pegaba en el iPhone (B166 a B168): en el motor de Safari para Linux esa intro se detuvo 28 veces en 16 segundos;
 4. desde las tarjetas de los personajes no hay hora en pantalla; el título termina donde está el de la portada, y la canción del menú entra una vez y a compás;
 5. si algo no llega, se prueba otra vía, o la historia sigue en láminas, o se pasa al título; y se vea entera o se salte, queda UNA portada y el golpe suena una sola vez.
Esto corre en Chrome, que perdona cosas que un iPhone no: por eso el punto 3 se mide contando órdenes y no mirando si se ve bien.
Correr: `test-intro.py` entero, o por partes: `fijo`, `corre`, `salta`, `falla`."""
import io, json, math, re, subprocess, sys
import numpy as np
from PIL import Image
from pathlib import Path
from playwright.sync_api import sync_playwright
import ayuda
from ayuda import ok
R = Path(ayuda.RAIZ); PARTE = sys.argv[1] if len(sys.argv) > 1 else ""; toca = lambda p: PARTE in ("", p); solo = lambda x: x.split("/")[-1]
JS = (R / "game/intro.js").read_text(encoding="utf-8"); node = lambda q: json.loads(subprocess.run(["node", "-e", JS + ";console.log(JSON.stringify((()=>{" + q + "})()))"], capture_output=True, text=True, check=True).stdout)
ARCH, CINE, N, DURA, LAMINAS, GOLPE = node("return [Intro.archivos(),Intro.PELICULA,Intro.N,Intro.DURA,Intro.LAMINAS,Intro.GOLPE]")
def cuadro(f):      # un cuadro de la película, abierto de verdad
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{max(0, f / 60 - .004):.4f}", "-i", str(R / CINE), "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(r, np.uint8).reshape(540, 1280, 3).astype(int)

if toca("fijo"):
    # ---------- los archivos ----------
    EN = sorted(p.name for p in (R / "assets/intro").iterdir()); PESO = {p.name: p.stat().st_size for p in (R / "assets/intro").iterdir()}
    ok(sorted(map(solo, ARCH)) == EN, "la intro usa todo lo que hay en assets/intro, y nada que no esté", sorted(set(map(solo, ARCH)) ^ set(EN)))
    ok(N == 2415 and DURA == 40250 and GOLPE == 36.5, "son 2.415 cuadros: 40,25 segundos, y el «18» cae en el 36,5", [N, DURA, GOLPE])
    ok(PESO[solo(CINE)] < 7_200_000 and sum(PESO.values()) - PESO[solo(CINE)] < 800_000 and (R / "assets/efectos-03.mp3").stat().st_size < 800_000, "la película pesa menos de 7,2 MB, y el respaldo menos de 800 KB", [PESO[solo(CINE)], sum(PESO.values())])
    v = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_name,profile,width,height,r_frame_rate,nb_frames,level,sample_rate", "-of", "json", str(R / CINE)], capture_output=True, text=True, check=True).stdout; V, S_ = json.loads(v)["streams"]
    ok([V["codec_name"], V["profile"], V["width"], V["height"], V["r_frame_rate"], int(V["nb_frames"])] == ["h264", "High", 1280, 540, "60/1", N] and V["level"] <= 40, "es H.264 de 1280 x 540 a 60 por segundo, de un nivel que cualquier iPhone abre, con sus cuadros justos", V)
    ok([S_["codec_name"], S_["sample_rate"]] == ["aac", "48000"] and b"moov" in (R / CINE).read_bytes()[:64], "trae su sonido adentro, y el índice al principio del archivo", S_)
    limpio = re.sub(r"//.*", "", JS); ok("playbackRate" not in limpio, "a la película no se le toca la velocidad: eso era lo que la pegaba en el iPhone")
    ok("arte/" not in re.sub(r"//.*|/\*.*?\*/", "", JS), "el juego no le pide nada a la carpeta de arte")
    # ---------- la hora ----------
    crema = lambda m: float((np.abs(m[448:505, 180:400] - [255, 240, 210]).max(2) < 34).mean()); s = [round(crema(cuadro(f)), 2) for f in (85, 99, 105, 190, 490, 790, 990, 1190, 1390, 1490)]; n = [round(crema(cuadro(f)), 2) for f in (1570, 1620, 1790, 1880, 1940, 2010, 2070, 2200, 2290, 2410)]
    ok(min(s) > .28 and max(n) < .2, "el reloj está hasta las noticias, y desde las tarjetas de los personajes no vuelve", [s, n])

    # ---------- la mezcla ----------
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(R / CINE), "-ac", "1", "-ar", "44100", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32); db = lambda a, b: 20 * math.log10(float(np.sqrt((x[int(a / 60 * 44100):int(b / 60 * 44100)] ** 2).mean())) + 1e-9)
    # La versión 09 tiene 90 cuadros de amanecer antes del primer compás.
    # El nuevo golpe conjunto sustituye la separación deliberada de la B166.
    t = [round(db(*q), 1) for q in ((2060, 2074), (2078, 2090), (2108, 2114), (2115, 2130))]
    ok(t[3] > max(t[:3]) + 9 and db(2115, 2116) > db(2113, 2115) + 9, "el trueno entra en el 2115, con la explosión, sin dispararse antes", t)
    reloj = [cuadro(f)[455:498,212:366] for f in (85, 100, 104, 115, 130)]
    ok(max(np.abs(a-reloj[0]).mean() for a in reloj[1:]) < 12, "08:00 estable desde Santiago, sin rebote al entrar la música")
    pico = lambda a, b: a + int(np.abs(x[int(a * 44100):int(b * 44100)]).argmax()) / 44100; ok(abs(pico(33.8, 34.3) - 34.02) < .035 and abs(pico(24.9, 25.4) - 25.14) < .05, "la gota y el micrófono suenan en el cuadro en que tocan (2040 y 1508)", [pico(33.8, 34.3), pico(24.9, 25.4)])
    c = [round(db(f, f + 10), 1) for f in range(2120, 2220, 10)]; ok(min(c) > -21.5 and db(2190, 2200) > db(2175, 2185) + 3, "de la explosión al «18» no hay un hueco: la música vuelve a compás y el «18» pega más fuerte", c)
    ok(max(abs(a) for a in x[int(40.12 * 44100):int(40.23 * 44100)]) < .12, "al final la mezcla ya le dejó la canción al menú")
    m = node("return [0,20,39,39.6,40.2].map(t=>Intro.nivel(Intro.MUSICA,t))"); ok(m[:3] == [0, 0, 0] and .35 < m[3] < .45 and m[4] == .8, "la canción corre callada debajo de la mezcla, y toma el relevo al final", m)

if PARTE != "fijo":
  with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox", "--autoplay-policy=document-user-activation-required"]); fallos = []; U = ayuda.servidor(casa=True)
    ANTES = """(()=>{const S=AudioBufferSourceNode.prototype,f=S.start;window.SUENA=[];S.start=function(...a){SUENA.push([this.buffer?+this.buffer.duration.toFixed(1):0,...a]);return f.apply(this,a);};
      const P=HTMLMediaElement.prototype;window.TOCADA={playbackRate:0,currentTime:0};for(const k in TOCADA){const d=Object.getOwnPropertyDescriptor(P,k);Object.defineProperty(P,k,{configurable:true,get:d.get,set(v){TOCADA[k]++;d.set.call(this,v);}});}
      window.CUA=[];const m=()=>{requestAnimationFrame(m);if(typeof Intro==='undefined'||Intro.paused)return;CUA.push([Intro.cuadro,Intro.currentTime,performance.now()]);};requestAnimationFrame(m);})()"""
    def nueva(ancho=844, alto=390, antes="", red=None, listo="Casa.abierta&&vid.lista&&!!A.trueno"):
        ctx = b.new_context(viewport={"width": ancho, "height": alto}, is_mobile=True, has_touch=True, service_workers="block"); ctx.add_init_script(ANTES + ";" + antes); pg = ctx.new_page(); pg.set_default_timeout(15000)
        pg.pedidos = []; pg.on("request", lambda r: pg.pedidos.append(r.url.split("/")[-1])); pg.on("pageerror", lambda e: fallos.append(str(e))); red and red(pg); pg.goto(U); pg.wait_for_function(listo); return pg
    IR = "t=>{A.sueltaApertura();vid.pause();vid.currentTime=t;return vid.play()}"      # entra por la mitad, como quien vuelve
    HASTA = lambda t: f"vid.currentTime>={t}||ended"
    foto = lambda pg: np.asarray(Image.open(io.BytesIO(pg.screenshot())).convert("RGB")).astype(int)

    if toca("corre"):      # ---------- entera, una vez con sonido y otra en silencio en una pantalla más cuadrada ----------
        for n, args in (("con sonido", {}), ("en silencio", dict(ancho=640, alto=360, antes="localStorage.setItem('18z.sound','off')", listo="Casa.abierta&&vid.lista"))):
            q = nueva(**args); q.tap("#casaIr"); q.wait_for_function(HASTA(28.1), timeout=60000)
            r = q.evaluate("(()=>{const e=stage.getBoundingClientRect(),c=document.querySelector('#vid video').getBoundingClientRect(),k=e.height/540,s=Math.min(1,stage.offsetWidth/1180);return [Math.abs(c.width-1280*k*s)<2,Math.abs(c.height-540*k*s)<2,Math.abs((c.left+c.right-e.left-e.right)/2)<1,document.querySelectorAll('#vid *').length,document.querySelector('#vid video').muted]})()"); ok(r == [True, True, True, 1, n == "en silencio"], f"{n}: una sola película, centrada y del porte de la escena", r)
            r = q.evaluate("[...document.querySelectorAll('#crt,#portada,#fx,.atmos,#logoWrap,#flash,#ring')].filter(e=>getComputedStyle(e).visibility!=='hidden').map(e=>e.id||e.className).concat(A.ctx?A.ctx.state:'sin audio')"); ok(r == (["suspended"] if n == "con sonido" else ["sin audio"]) or n == "en silencio" and r[:-1] == [], f"{n}: mientras corre no hay nada dibujado encima, y el motor de sonido del juego duerme", r)
            if n == "en silencio": m = foto(q); ok(m[4:18, 40:400].max() < 40 and m[-18:-4, 40:400].max() < 40, "en una pantalla más cuadrada la película se ve completa, con franjas oscuras arriba y abajo: ningún nombre queda cortado", [int(m[4:18, 40:400].max()), int(m[-18:-4, 40:400].max())])
            q.wait_for_function("ended", timeout=30000); antes = foto(q); q.wait_for_selector("#title.ready"); q.wait_for_timeout(120); luego = foto(q); C = q.evaluate("CUA")
            f = [c[0] for c in C if c[0] >= 0]; s = [y - x for x, y in zip(f, f[1:])]; ok(f[0] <= 3 and f[-1] >= 2400 and min(s) >= 0 and max(s) <= 20 and sum(x > 6 for x in s) <= 12, f"{n}: corre del primer cuadro al último, sin retroceder ni quedarse pegada", [f[0], f[-1], max(s), sum(x > 6 for x in s)])
            r = q.evaluate("[vid.parte.pausas,vid.parte.saltos,vid.parte.sucesos,vid.parte.fuente]"); print("   parte:", r)
            r = q.evaluate("TOCADA"); ok(r == {"playbackRate": 0, "currentTime": 0}, f"{n}: en toda la película nadie le corrigió la velocidad ni la hizo saltar", r)
            L = q.evaluate("(()=>{const q=logoWrap.getBoundingClientRect();return [q.left,q.top,q.right,q.bottom].map(Math.round)})()"); z = lambda m: m[L[1] + 8:L[3] - 8, L[0] + 8:L[2] - 8]; A_, B_ = z(antes), z(luego); letra = (A_.max(2) > 150) & (A_.max(2) - A_.min(2) > 90)
            ok(letra.sum() > 4000 and np.abs(A_ - B_).max(2)[letra].mean() < 26, f"{n}: el logo queda en el mismo lugar y del mismo porte que en el último cuadro", [int(letra.sum()), round(float(np.abs(A_ - B_).max(2)[letra].mean()), 1)])
            if n == "en silencio": ok(not q.evaluate("SUENA.length"), "en silencio no suena nada"); q.context.close(); continue
            S = q.evaluate("SUENA"); K = [x[0] for x in S]; ok(K.count(40.0) == 1 and not any(40.15 < x < 40.45 for x in K) and K.count(4.4) == 0, "la canción del menú parte UNA vez; la mezcla suelta no se usa, y nadie repite el trueno", K)
            z_ = next(x for x in S if x[0] == 40.0); ok(37.4 < z_[2] < 37.9, "y entra en el compás en que va la película (un segundo y medio antes que su reloj)", z_)
            r = q.evaluate("[title.classList.contains('relevo'),flash.classList.contains('go'),A.golpeHasta,!!A.apertura,A.song.loop,getComputedStyle(logoWrap).animationName,document.querySelectorAll('#title.ready').length]"); ok(r == [True, False, 0, False, True, "none", 1], "la portada toma el relevo quieta, y la canción sigue de largo", r)
            q.wait_for_timeout(900); ok(q.evaluate("[!!vid.cinta,vid.src,vid.paused,document.querySelector('#vid video').hasAttribute('src')]") == [False, "", True, False], "terminada, suelta todo lo que abrió")
            ok(not [x for x in q.pedidos if re.match(r"l\d{4}|efectos", x)] and q.pedidos.count(solo(CINE)) == 1, "la película se baja una vez, y del respaldo no se pide nada", q.pedidos); k = len(q.pedidos); q.tap("#replayBtn"); q.wait_for_function("vid.currentTime>1&&vid.currentTime<4"); ok(not [x for x in q.pedidos[k:] if x.endswith((".webp", ".mp4"))] and q.evaluate("A.on&&!!A.apertura?.pelicula&&!document.querySelector('#vid video').muted&&!A.song"), "verla otra vez no baja nada, y vuelve a sonar desde el principio", q.pedidos[k:]); q.context.close()

    if toca("salta"):      # ---------- saltarla en cada tramo, volver de otra aplicación ----------
        pg = nueva(); pg.tap("#casaIr"); pg.wait_for_function("vid.currentTime>1.2")
        pg.evaluate("()=>{A.ctx.suspend();vid.pause()}"); pg.wait_for_timeout(700); t = pg.evaluate("vid.currentTime"); pg.evaluate("()=>A.ctx.resume().then(()=>vid.play())"); pg.wait_for_timeout(500); r = pg.evaluate("[vid.currentTime,TOCADA.currentTime,!vid.cinta.paused,vid.cinta.muted]"); ok(.3 < r[0] - t < .9 and r[1:] == [0, True, False], "al volver de otra aplicación sigue donde iba, con su sonido y sin saltar", [t, r])
        pg.evaluate("vid.cinta.pause()"); pg.wait_for_timeout(400); ok(pg.evaluate("!vid.cinta.paused&&!vid.paused"), "si el teléfono la detiene por su cuenta, vuelve a andar")
        pg.tap("#sndBtn"); r = [pg.evaluate("vid.cinta.muted")]; pg.wait_for_timeout(250); pg.tap("#sndBtn"); r.append(pg.evaluate("vid.cinta.muted")); ok(r == [True, False] and not pg.evaluate("ended"), "el botón de sonido la calla y la devuelve, sin detenerla", r)
        pg.evaluate(IR, 9.2); pg.wait_for_function("vid.cuadro>=558"); ok(pg.evaluate("getComputedStyle(prologo).opacity") == "0", "y el rótulo del comienzo no vuelve a salir a la mitad")
        r = []
        for t in (5.4, 10.5, 15.7, 19.5, 27.5, 32.5, 34.9, 35.6, 36.9, 38.5):
            pg.evaluate("()=>{if(ended)startVideo()}"); pg.wait_for_function("playing&&!ended"); pg.evaluate(IR, t); pg.wait_for_function(f"!!A.apertura&&vid.currentTime>{t}+.15&&vid.cuadro>={t}*60"); pg.evaluate("()=>{SUENA.length=0;flash.classList.remove('go');A.golpeHasta=0;skip.click()}"); pg.wait_for_selector("#title.ready"); pg.wait_for_timeout(950)
            q = pg.evaluate("[title.classList.contains('relevo'),SUENA.filter(s=>s[0]===4.4).length,flash.classList.contains('go'),!!A.apertura,vid.paused,!!vid.cinta,getComputedStyle(logoWrap).opacity,getComputedStyle(portada).opacity>.9,cta.disabled]"); r.append((t, q))
        ok(all(q == ([True, 0, False] if t >= GOLPE else [False, 1, True]) + [False, True, False, "1", True, False] for t, q in r), "saltarla en cualquier tramo deja una sola portada, con un solo golpe: el de la intro si ya sonó, o el del logo", r); pg.context.close()

    if toca("falla"):      # ---------- si algo no llega ----------
        LAM = "performance.getEntriesByType('resource').filter(r=>/\\/l\\d{4}/.test(r.name)&&r.responseEnd).length>=26"
        # Ni desde la memoria ni desde el servidor entrega un cuadro: láminas, con su propio sonido, desde donde iba.
        pg = nueva(antes="HTMLMediaElement.prototype.play=function(){return Promise.reject(new DOMException('no','NotAllowedError'))}"); pg.tap("#casaIr"); pg.wait_for_function("vid.laminas&&playing"); pg.wait_for_function(LAM); pg.wait_for_function("!!A.apertura?.mezcla"); pg.wait_for_timeout(400)
        r = pg.evaluate("[ended,!!vid.cinta,Math.abs(A.oye()-vid.currentTime)<.05,SUENA.filter(s=>s[0]>40.15&&s[0]<40.45).length]"); ok(r == [False, False, True, 1], "si el teléfono no deja correr la película, la historia sigue en láminas con la mezcla a compás", r); r = []
        for t in (7.8, 12.1, 19.7, 28.7, 37.1): pg.evaluate("t=>{vid.pause();vid.currentTime=t;return vid.play()}", t); pg.wait_for_function(f"vid.laminas&&vid.cuadro>{t}*60"); r.append(foto(pg))
        ok(all(a.std() > 25 for a in r) and all(np.abs(a - b_).mean() > 20 for a, b_ in zip(r, r[1:])) and not pg.evaluate("ended"), "y se ve entera, cada lámina en su momento", [round(float(a.std())) for a in r])
        pg.wait_for_function("ended", timeout=8000); pg.wait_for_timeout(900); ok(pg.evaluate("[title.classList.contains('relevo'),vid.laminas,document.querySelectorAll('#vid canvas').length,A.song?.loop]") == [True, False, 0, True], "al terminar pasa al título igual, y suelta las láminas"); pg.context.close()
        pg = nueva(antes="const c0=URL.createObjectURL;URL.createObjectURL=b=>b.type==='video/mp4'?c0.call(URL,new Blob(['no es un video'],{type:'video/mp4'})):c0.call(URL,b)"); pg.wait_for_timeout(500); pg.tap("#casaIr"); pg.wait_for_function("playing&&vid.currentTime>1"); r = pg.evaluate("[vid.laminas,vid.cinta.currentSrc.endsWith(Intro.PELICULA),ended]"); ok(r == [False, True, False], "si la copia de la memoria no abre, la pide al servidor y corre igual", r); pg.context.close()
        # La señal es lenta: se toca a mitad de la bajada. Muestra cuánto falta y parte sola recién cuando está ENTERA.
        LENTA = """const f0=window.fetch;window.fetch=(u,o)=>String(u).includes('pelicula-')?f0(u,o).then(async r=>{const b=new Uint8Array(await r.arrayBuffer()),k=Math.ceil(b.length/14);let i=0;return new Response(new ReadableStream({async pull(c){await new Promise(s=>setTimeout(s,200));if(i>=b.length||window.CORTA)return window.CORTA?new Promise(()=>{}):c.close();c.enqueue(b.slice(i,i+k));i+=k;}}),{headers:{'content-length':b.length}});}):f0(u,o)"""
        pg = nueva(antes=LENTA, listo="Casa.abierta&&!!A.trueno"); pg.tap("#casaIr"); pg.wait_for_timeout(900); r = pg.evaluate("[vid.lista,playing,ended,casaTxt.textContent]"); ok(r[:3] == [False, False, False] and re.search(r"Cargando la intro +\d+ %", r[3]), "quien toca antes de que termine de bajar ve cuánto falta; la película no parte a medias", r)
        pg.wait_for_function("playing&&vid.currentTime>.5"); r = pg.evaluate("[vid.lista,vid.laminas,vid.cinta.currentSrc.startsWith('blob:'),vid.cinta.muted]"); ok(r == [True, False, True, False], "y apenas está entera parte sola, de la memoria y con sonido", r); pg.context.close()
        pg = nueva(antes=LENTA, listo="Casa.abierta&&!!A.trueno"); pg.tap("#casaIr"); pg.wait_for_timeout(1100); pg.touchscreen.tap(400, 200); pg.wait_for_selector("#title.ready", timeout=2500); pg.wait_for_timeout(2800); ok(pg.evaluate("ended&&vid.paused&&!vid.cinta?.currentTime"), "si no quiere esperar, otro toque la salta, y después no aparece sola"); pg.context.close()
        pg = nueva(antes=LENTA, listo="Casa.abierta&&!!A.trueno"); pg.evaluate("window.CORTA=1"); pg.tap("#casaIr"); pg.wait_for_selector("#title.ready", timeout=8500); ok(pg.evaluate("!cta.disabled"), "si deja de bajar, a los seis segundos entra a la portada"); pg.context.close()
        pg = nueva(red=lambda p: p.route("**/assets/cenizas-44.mp3", lambda r: r.abort()), listo="Casa.abierta&&vid.lista&&!!A.trueno"); pg.tap("#casaIr"); pg.wait_for_function("vid.currentTime>1.2"); pg.evaluate(IR, 38.6); pg.wait_for_function("ended", timeout=5000); pg.wait_for_selector("#title.ready"); ok(pg.evaluate("!cta.disabled"), "si la canción del menú no llega, la película corre igual y se llega a la portada"); pg.context.close()
    b.close(); ok(not fallos, "sin un solo error de código", fallos)
ayuda.resumen("test-intro")
