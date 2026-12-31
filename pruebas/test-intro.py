"""B168 · La intro 09 de 40,25 segundos. Desde esta versión llega ya dibujada, en seis tramos de video; aquí se vigila cómo la toca el juego:
 1. los tramos calzan entre sí, traen los cuadros que dicen, pesan lo acordado (9 MB todo, 500 KB para partir) y no se corta una toma donde no corresponde;
 2. la mezcla: el trueno y la explosión llegan juntos tras la espera; la gota y el micrófono suenan en su cuadro; la canción vuelve a compás;
 3. UN reloj: el cuadro sale del tiempo, y el tiempo, de lo que suena. Lo mismo a 30 que a 60, en silencio, al volver de otra aplicación o entrando a la mitad;
 4. desde las tarjetas de los personajes no hay hora en pantalla; el título termina donde está el de la portada;
 5. si algo no llega, la historia sigue en láminas o se pasa al título; y se vea entera o se salte, queda UNA portada y el golpe suena una sola vez.
Las pruebas de la B165 medían el dibujo en vivo (el volantín por cinco puntos, el codo de la marioneta, los ojos del oficinista). Ese dibujo ya no lo hace el teléfono: la física del volantín vive en
arte/entregas/encargo-11/motor/escenas-a.js. Lo que el jugador ve (saltos entre tramos, reloj, respaldo, relevo del título) se sigue midiendo aquí.
Correr: `test-intro.py` entero, o por partes: `fijo`, `corre`, `salta`, `falla`."""
import io, json, math, re, subprocess, sys
import numpy as np
from PIL import Image
from pathlib import Path
from playwright.sync_api import sync_playwright
import ayuda
from ayuda import ok
R = Path(ayuda.RAIZ); PARTE = sys.argv[1] if len(sys.argv) > 1 else ""; toca = lambda p: PARTE in ("", p)
JS = (R / "game/intro.js").read_text(encoding="utf-8"); node = lambda q: json.loads(subprocess.run(["node", "-e", JS + ";console.log(JSON.stringify((()=>{" + q + "})()))"], capture_output=True, text=True, check=True).stdout)
ARCH, PRIM, N, DURA, TRAMOS, LAMINAS, GOLPE = node("return [Intro.archivos(),Intro.primero(),Intro.N,Intro.DURA,Intro.TRAMOS,Intro.LAMINAS,Intro.GOLPE]")
def cuadro(f, tramo=None):      # un cuadro del tramo que lo muestra, abierto de verdad
    q = tramo or next(q for q in TRAMOS if f < q["b"]); r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{(f - q['de']) / 60 - .004:.4f}", "-i", str(R / q["url"]), "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(r, np.uint8).reshape(540, 1280, 3).astype(int)

if toca("fijo"):
    # ---------- los archivos ----------
    EN = sorted(p.name for p in (R / "assets/intro").iterdir()); PESO = {p.name: p.stat().st_size for p in (R / "assets/intro").iterdir()}; solo = lambda x: x.split("/")[-1]
    ok(sorted(map(solo, ARCH)) == EN, "la intro usa todo lo que hay en assets/intro, y nada que no esté", sorted(set(map(solo, ARCH)) ^ set(EN)))
    ok(N == 2415 and DURA == 40250 and GOLPE == 36.5, "son 2.415 cuadros: 40,25 segundos, y el «18» cae en el 36,5", [N, DURA, GOLPE])
    ok(sum(PESO[solo(x)] for x in PRIM) < 500_000 and sum(PESO.values()) < 9_000_000 and (R / "assets/efectos-03.mp3").stat().st_size < 800_000, "para partir se bajan menos de 500 KB y todo junto pesa menos de 9 MB", [sum(PESO[solo(x)] for x in PRIM), sum(PESO.values())])
    ok(TRAMOS[0]["a"] == 0 and TRAMOS[-1]["b"] == N and all(a["b"] == b["a"] and b["de"] == b["a"] - 12 for a, b in zip(TRAMOS, TRAMOS[1:])), "los seis tramos cubren la película entera, y cada uno trae doce cuadros de ventaja", [(q["a"], q["b"]) for q in TRAMOS])
    v = [subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=codec_name,width,height,r_frame_rate,nb_frames", "-of", "csv=p=0", str(R / q["url"])], capture_output=True, text=True).stdout.strip() for q in TRAMOS]
    ok(v == [f"h264,1280,540,60/1,{q['b'] - q['de']}" for q in TRAMOS], "cada tramo es H.264 de 1280 x 540 a 60 por segundo, con sus cuadros justos", v)
    ok(all(b"moov" in (R / q["url"]).read_bytes()[:4000] for q in TRAMOS), "y el índice va al principio del archivo")
    e = []
    for a, b in zip(TRAMOS, TRAMOS[1:]): z = cuadro(b["a"] - 5, a); e.append([round(float(np.abs(z - cuadro(b["a"] - 5 + d, b)).mean()), 1) for d in (-2, -1, 0, 1, 2)])
    ok(all(min(q) == q[2] and q[2] < 12 for q in e), "donde se encuentran van en el mismo cuadro exacto: el cambio de un tramo a otro no se nota", e)
    ok("arte/" not in re.sub(r"//.*|/\*.*?\*/", "", JS), "el juego no le pide nada a la carpeta de arte")
    # ---------- la hora ----------
    crema = lambda m: float((np.abs(m[448:505, 180:400] - [255, 240, 210]).max(2) < 34).mean()); s = [round(crema(cuadro(f)), 2) for f in (85, 99, 105, 190, 490, 790, 990, 1190, 1390, 1490)]; n = [round(crema(cuadro(f)), 2) for f in (1570, 1620, 1790, 1880, 1940, 2010, 2070, 2200, 2290, 2410)]
    ok(min(s) > .28 and max(n) < .2, "el reloj está hasta las noticias, y desde las tarjetas de los personajes no vuelve", [s, n])

    # ---------- la mezcla ----------
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(R / "assets/efectos-03.mp3"), "-ac", "1", "-ar", "44100", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32); db = lambda a, b: 20 * math.log10(float(np.sqrt((x[int(a / 60 * 44100):int(b / 60 * 44100)] ** 2).mean())) + 1e-9)
    # La versión 09 tiene 90 cuadros de amanecer antes del primer compás.
    # El nuevo golpe conjunto sustituye la separación deliberada de la B166.
    t = [round(db(*q), 1) for q in ((2060, 2074), (2078, 2090), (2108, 2114), (2115, 2130))]
    ok(t[3] > max(t[:3]) + 9 and db(2115, 2116) > db(2113, 2115) + 9, "el trueno entra en el 2115, con la explosión, sin dispararse antes", t)
    reloj = [cuadro(f)[455:498,212:366] for f in (85, 100, 104, 115, 130)]
    ok(max(np.abs(a-reloj[0]).mean() for a in reloj[1:]) < 12, "08:00 estable desde Santiago, sin rebote al entrar la música")
    pico = lambda a, b: a + int(np.abs(x[int(a * 44100):int(b * 44100)]).argmax()) / 44100; ok(abs(pico(33.8, 34.3) - 34.02) < .035 and abs(pico(24.9, 25.4) - 25.14) < .05, "la gota y el micrófono suenan en el cuadro en que tocan (2040 y 1508)", [pico(33.8, 34.3), pico(24.9, 25.4)])
    c = [round(db(f, f + 10), 1) for f in range(2120, 2220, 10)]; ok(min(c) > -20 and db(2190, 2200) > db(2175, 2185) + 3, "de la explosión al «18» no hay un hueco: la música vuelve a compás y el «18» pega más fuerte", c)
    ok(max(abs(a) for a in x[int(40.12 * 44100):int(40.23 * 44100)]) < .12, "al final la mezcla ya le dejó la canción al menú")
    m = node("return [0,20,39,39.6,40.2].map(t=>Intro.nivel(Intro.MUSICA,t))"); ok(m[:3] == [0, 0, 0] and .35 < m[3] < .45 and m[4] == .8, "la canción corre callada debajo de la mezcla, y toma el relevo al final", m)

if PARTE != "fijo":
  with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox", "--autoplay-policy=document-user-activation-required"]); fallos = []; U = ayuda.servidor(casa=True)
    ANTES = """(()=>{const S=AudioBufferSourceNode.prototype,f=S.start;window.SUENA=[];S.start=function(...a){SUENA.push([this.buffer?+this.buffer.duration.toFixed(1):0,...a]);return f.apply(this,a);};
      window.CUA=[];const m=()=>{requestAnimationFrame(m);if(typeof Intro==='undefined'||Intro.paused)return;const q=A.oye?.(),c=Intro.cinta,n=Math.min(2414,Math.floor(Intro.currentTime*60)),T=Intro.TRAMOS.find(q=>n<q.b);CUA.push([Intro.cuadro,Intro.currentTime,q==null?null:q-Intro.currentTime,c&&c.tramo===T&&c.currentTime>0&&!c.seeking?c.currentTime+T.de/60-Intro.currentTime:null]);};requestAnimationFrame(m);})()"""
    def nueva(ancho=844, alto=390, antes="", red=None, listo="Casa.abierta&&vid.lista&&!!A.trueno&&!!A.efectos"):
        ctx = b.new_context(viewport={"width": ancho, "height": alto}, is_mobile=True, has_touch=True, service_workers="block"); ctx.add_init_script(ANTES + ";" + antes); pg = ctx.new_page(); pg.set_default_timeout(15000)
        pg.pedidos = []; pg.on("request", lambda r: pg.pedidos.append(r.url.split("/")[-1])); pg.on("pageerror", lambda e: fallos.append(str(e))); red and red(pg); pg.goto(U); pg.wait_for_function(listo); return pg
    TODO = "()=>performance.getEntriesByType('resource').filter(r=>/assets\\/intro/.test(r.name)&&r.responseEnd).length>=7"
    IR = "t=>{A.sueltaApertura();vid.pause();vid.currentTime=t;return vid.play()}"      # entra por la mitad, como quien vuelve: suelta el sonido y lo toma de nuevo donde va
    HASTA = lambda t: f"vid.currentTime>={t}||ended"; EFE = "s=>s[0]>40.15&&s[0]<40.45"
    foto = lambda pg: np.asarray(Image.open(io.BytesIO(pg.screenshot())).convert("RGB")).astype(int)

    if toca("corre"):      # ---------- entera, una vez con sonido y otra en silencio en una pantalla más cuadrada ----------
        for n, args in (("con sonido", {}), ("en silencio", dict(ancho=640, alto=360, antes="localStorage.setItem('18z.sound','off')", listo="Casa.abierta&&vid.lista"))):
            q = nueva(**args); q.wait_for_function(TODO); q.tap("#casaIr"); q.wait_for_function(HASTA(28.1), timeout=60000)
            r = q.evaluate("(()=>{const e=stage.getBoundingClientRect(),c=document.querySelector('#vid canvas').getBoundingClientRect();return [Math.abs(c.width-e.width)<2,Math.abs(c.height-e.height)<2,document.querySelectorAll('#vid *').length]})()"); ok(r == [True, True, 1], f"{n}: un solo lienzo, del porte exacto de la escena", r)
            if n == "en silencio": m = foto(q); ok(m[4:18, 40:400].max() < 40 and m[-18:-4, 40:400].max() < 40, "en una pantalla más cuadrada la película se ve completa, con franjas oscuras arriba y abajo: ningún nombre queda cortado", [int(m[4:18, 40:400].max()), int(m[-18:-4, 40:400].max())])
            q.wait_for_function("ended", timeout=30000); antes = foto(q); q.wait_for_selector("#title.ready"); q.wait_for_timeout(120); luego = foto(q); C = q.evaluate("CUA")
            f = [c[0] for c in C if c[0] >= 0]; s = [y - x for x, y in zip(f, f[1:])]; ok(f[0] <= 3 and f[-1] >= 2406 and min(s) >= 0 and max(s) <= 16 and sum(x > 4 for x in s) <= 12, f"{n}: corre del primer cuadro al último, sin retroceder ni quedarse pegada", [f[0], f[-1], max(s), sum(x > 4 for x in s)])
            v = sorted(abs(c[3]) for c in C if c[3] is not None and c[1] > 1); ok(len(v) > 1000 and v[int(len(v) * .95)] < .06, f"{n}: los tramos siguen al reloj, también al cambiar de uno a otro", [len(v), round(v[int(len(v) * .5)], 3), round(v[int(len(v) * .95)], 3)])
            L = q.evaluate("(()=>{const q=logoWrap.getBoundingClientRect();return [q.left,q.top,q.right,q.bottom].map(Math.round)})()"); z = lambda m: m[L[1] + 8:L[3] - 8, L[0] + 8:L[2] - 8]; A_, B_ = z(antes), z(luego); letra = (A_.max(2) > 150) & (A_.max(2) - A_.min(2) > 90)
            ok(letra.sum() > 4000 and np.abs(A_ - B_).max(2)[letra].mean() < 26, f"{n}: el logo queda en el mismo lugar y del mismo porte que en el último cuadro", [int(letra.sum()), round(float(np.abs(A_ - B_).max(2)[letra].mean()), 1)])
            if n == "en silencio": ok(not q.evaluate("SUENA.length"), "en silencio no suena nada"); q.context.close(); continue
            d = sorted(abs(c[2]) for c in C if c[2] is not None and c[1] > .6); ok(len(d) > 1000 and d[int(len(d) * .99)] < .035, "la imagen va pegada a lo que suena: menos de 35 ms", [len(d), round(d[int(len(d) * .99)], 4)])
            S = [x[0] for x in q.evaluate("SUENA")]; ok(S.count(40.0) == 1 and sum(40.15 < x < 40.45 for x in S) == 1 and S.count(4.4) == 0, "la canción y la mezcla parten UNA vez; y al llegar al menú nadie repite el trueno", S)
            r = q.evaluate("[title.classList.contains('relevo'),flash.classList.contains('go'),A.golpeHasta,!!A.apertura,A.song.loop,getComputedStyle(logoWrap).animationName,document.querySelectorAll('#title.ready').length]"); ok(r == [True, False, 0, False, True, "none", 1], "la portada toma el relevo quieta, y la canción sigue de largo", r)
            q.wait_for_timeout(900); ok(q.evaluate("[vid.lista,!!vid.cinta,document.querySelector('#vid canvas').width]") == [False, False, 1], "terminada, suelta todo lo que abrió")
            ok(not [x for x in q.pedidos if re.match(r"l(?!0000)\d{4}", x)], "las láminas de respaldo no se piden si los tramos corren"); k = len(q.pedidos); q.tap("#replayBtn"); q.wait_for_function("vid.currentTime>1&&vid.currentTime<4"); ok(not [x for x in q.pedidos[k:] if x.endswith((".webp", ".mp4"))] and q.evaluate("!!A.apertura&&Math.abs(A.oye()-vid.currentTime)<.05"), "verla otra vez no baja nada, y vuelve a sonar desde el principio", q.pedidos[k:]); q.context.close()

    if toca("salta"):      # ---------- saltarla en cada tramo, volver de otra aplicación ----------
        pg = nueva(); pg.wait_for_function(TODO); pg.tap("#casaIr"); pg.wait_for_function("vid.currentTime>1.2")
        pg.evaluate("()=>{A.ctx.suspend();vid.pause()}"); pg.wait_for_timeout(700); t = pg.evaluate("vid.currentTime"); pg.evaluate("()=>A.ctx.resume().then(()=>vid.play())"); pg.wait_for_timeout(500); r = pg.evaluate("[vid.currentTime,A.oye()-vid.currentTime,SUENA.filter(%s).length,!vid.cinta.paused]" % EFE); ok(.3 < r[0] - t < .9 and abs(r[1]) < .05 and r[2:] == [1, True], "al volver de otra aplicación sigue donde iba, con el sonido junto y sin repetirlo", [t, r])
        pg.evaluate(IR, 9.2); pg.wait_for_function("vid.cuadro>=556"); ok(pg.evaluate("getComputedStyle(prologo).opacity") == "0", "y el rótulo del comienzo no vuelve a salir a la mitad")
        r = []
        for t in (5.4, 10.5, 15.7, 19.5, 27.5, 32.5, 34.9, 35.6, 36.9, 38.5):
            pg.evaluate("()=>{if(ended)startVideo()}"); pg.wait_for_function("playing&&!ended"); pg.evaluate(IR, t); pg.wait_for_function(f"!!A.apertura&&vid.currentTime>{t}+.15&&vid.cuadro>={t}*60"); pg.evaluate("()=>{SUENA.length=0;flash.classList.remove('go');A.golpeHasta=0;skip.click()}"); pg.wait_for_selector("#title.ready"); pg.wait_for_timeout(950)
            q = pg.evaluate("[title.classList.contains('relevo'),SUENA.filter(s=>s[0]===4.4).length,flash.classList.contains('go'),!!A.apertura,vid.paused,!!vid.cinta,getComputedStyle(logoWrap).opacity,getComputedStyle(portada).opacity>.9,cta.disabled]"); r.append((t, q))
        ok(all(q == ([True, 0, False] if t >= GOLPE else [False, 1, True]) + [False, True, False, "1", True, False] for t, q in r), "saltarla en cualquier tramo deja una sola portada, con un solo golpe: el de la intro si ya sonó, o el del logo", r); pg.context.close()

    if toca("falla"):      # ---------- si algo no llega ----------
        # El archivo llegó, pero el teléfono no entrega ningún cuadro. El audio sigue.
        pg = nueva(antes="Object.defineProperty(HTMLVideoElement.prototype,'readyState',{get(){return 0}})")
        pg.wait_for_function(TODO); pg.tap("#casaIr"); pg.wait_for_function("playing")
        pg.wait_for_function("vid.laminas&&vid.cuadro>165||ended", timeout=8000)
        r=pg.evaluate("[vid.laminas,ended,!!vid.cinta,!!A.apertura,Math.abs(A.oye()-vid.currentTime)<.05]")
        ok(r == [True,False,False,True,True], "si el decodificador se atasca con el archivo descargado, sigue en láminas con el mismo audio", r)
        pg.context.close()
        pg = nueva(antes="HTMLMediaElement.prototype.play=()=>Promise.reject(new DOMException('no','NotAllowedError'))"); pg.wait_for_function(TODO); pg.tap("#casaIr"); pg.wait_for_function("vid.laminas"); pg.wait_for_function("performance.getEntriesByType('resource').filter(r=>/\\/l\\d{4}/.test(r.name)&&r.responseEnd).length>=26"); r = []
        for t in (7.8, 12.1, 19.7, 28.7, 37.1): pg.evaluate("t=>{vid.pause();vid.currentTime=t;return vid.play()}", t); pg.wait_for_function(f"vid.laminas&&vid.cuadro>{t}*60"); r.append(foto(pg))
        ok(all(a.std() > 25 for a in r) and all(np.abs(a - b_).mean() > 20 for a, b_ in zip(r, r[1:])) and not pg.evaluate("ended") and not pg.evaluate("!!vid.cinta"), "un iPhone que no deja correr videos ve la misma historia en láminas", [round(float(a.std())) for a in r]); pg.context.close()
        cola = []; pg = nueva(red=lambda p: p.route("**/intro/llave-05.mp4", lambda r: cola.append(r))); pg.tap("#casaIr"); pg.wait_for_function("playing"); pg.evaluate(IR, 8.7); pg.wait_for_function("vid.currentTime>9.4"); q = pg.evaluate("[vid.cuadro,ended]"); [r.continue_() for r in cola]; pg.wait_for_function("vid.cuadro>560"); ok(q[0] < 540 and not q[1] and pg.evaluate("Math.abs(A.oye()-vid.currentTime)<.05"), "si un tramo viene atrasado, sostiene el último cuadro y retoma donde va la música", q); pg.context.close()
        pg = nueva(red=lambda p: p.route("**/intro/doce-05.mp4", lambda r: r.abort())); pg.wait_for_timeout(900); pg.tap("#casaIr"); pg.wait_for_function("playing"); pg.evaluate(IR, 25.7); pg.wait_for_function("ended", timeout=6500); pg.wait_for_selector("#title.ready"); ok(pg.evaluate("!cta.disabled"), "si un tramo no llega nunca, se pasa al título en un segundo y medio, sin esperar el final con la pantalla detenida"); pg.context.close()
        pg = nueva(red=lambda p: p.route("**/efectos-03.mp3", lambda r: r.abort()), listo="Casa.abierta&&vid.lista&&!!A.trueno"); pg.tap("#casaIr"); pg.wait_for_function("vid.currentTime>2.2"); r = pg.evaluate("[SUENA.filter(s=>s[0]===40).length,A.track.gain.value>.6,Math.abs(A.oye()-vid.currentTime)<.05]"); ok(r == [1, True, True], "si la mezcla no llega, la intro corre igual con la canción sola", r); pg.context.close()
        pg = nueva(antes="window.__raf=requestAnimationFrame.bind(window);window.requestAnimationFrame=f=>__raf(()=>__raf(f))"); pg.wait_for_function(TODO); pg.tap("#casaIr"); pg.wait_for_function("playing"); pg.evaluate(IR, 32.1); a = pg.evaluate("performance.now()/1000-vid.currentTime"); pg.wait_for_function("ended", timeout=12000); d = pg.evaluate("performance.now()/1000") - a - 40.25; ok(abs(d) < .2, "a 30 cuadros por segundo termina a la misma hora", round(d, 3)); pg.context.close()
    b.close(); ok(not fallos, "sin un solo error de código", fallos)
ayuda.resumen("test-intro")
