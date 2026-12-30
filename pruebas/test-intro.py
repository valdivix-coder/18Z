"""B165 · La intro de 36,25 segundos, según el encargo de Codex (arte/entregas/intro-agua/pulso/CLAUDE-INTRO.md). Lo que se vigila:
 1. UN reloj: el cuadro sale del tiempo, y el tiempo, de lo que suena. Lo mismo a 30 que a 60, en silencio, al volver de otra aplicación o entrando a la mitad;
 2. la física que pidió: el volantín cambia de tamaño EN el corte y no después, toca el agua en el cuadro 300; el agua de la llave cae sola; la mano gira desde el codo;
 3. la cabeza del oficinista no salta al pasar a la foto (menos de 10 px de un cuadro al siguiente);
 4. la mezcla: cada sonido una vez, la música cede sin callarse, la gota y el rayo a 75 cuadros;
 5. se carga por partes; si algo no llega, la historia sigue o se pasa al título; y se vea entera o se salte, queda UNA portada y el golpe suena una sola vez.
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

if toca("fijo"):
    # ---------- los archivos ----------
    N = node("return [Intro.archivos(),Intro.primero(),Intro.N,Intro.DURA,Intro.USO]"); EN = sorted(p.name for p in (R / "assets/intro").iterdir()); PESO = {p.name: p.stat().st_size for p in (R / "assets/intro").iterdir()}
    ok(sorted(x.split("/")[-1] for x in N[0] if "/intro/" in x) == EN, "la intro usa todo lo que hay en assets/intro, y nada que no esté", sorted(set(x.split("/")[-1] for x in N[0] if "/intro/" in x) ^ set(EN)))
    ok(all((R / x).exists() for x in N[0]) and N[2] == 2175 and N[3] == 36250, "son 2.175 cuadros: 36,25 segundos", N[2:4])
    ok(sum(PESO[x.split("/")[-1]] for x in N[1]) < 500_000 and sum(PESO.values()) < 7_400_000 and (R / "assets/efectos-01.mp3").stat().st_size < 330_000, "para partir se bajan menos de 500 KB; el video maestro no se descarga nunca", [sum(PESO[x.split("/")[-1]] for x in N[1]), sum(PESO.values())])
    v = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=r_frame_rate,nb_frames,width,height", "-of", "csv=p=0", str(R / "assets/intro/alameda-02.mp4")], capture_output=True, text=True).stdout.strip()
    ok(v == "1280,540,60/1,525", "el clip de la Alameda trae sus 525 cuadros, del 975 al 1499, a 60 por segundo", v)
    ok("arte/" not in re.sub(r"//.*|/\*.*?\*/", "", JS), "el juego no le pide nada a la carpeta de arte")

    # ---------- el volantín ----------
    V = node("return [210,224,225,256,300].map(f=>Intro.mide.volantin(f))"); PIDE = [(890, 212, 105), (854, 279, 86), (848, 286, 130), (728, 315, 143), (647, 339, 146)]
    ok(all(math.dist(a[:2], p[:2]) < 1 and abs(a[2] - p[2]) < 1 for a, p in zip(V, PIDE)), "el volantín pasa por los cinco puntos del encargo, con su ancho", V)
    ok(V[1][3] == V[2][3], "y el corte lo encuentra con la misma inclinación", [V[1][3], V[2][3]])
    T = node("return Array.from({length:301},(_,f)=>Intro.mide.volantin(f))"); g = [T[f + 1][2] / T[f][2] for f in range(225, 300)]
    ok(max(g) < 1.012 and T[299][2] / T[225][2] < 1.13, "la distancia cambia en el corte: después el papel no se infla", [round(max(g), 4), round(T[299][2] / T[225][2], 3)])
    ok(all(T[f + 1][0] <= T[f][0] + .01 and T[f + 1][1] >= T[f][1] - .01 for f in range(225, 299)) and all(T[f + 1][1] >= T[f][1] for f in range(166, 223)), "cae siempre hacia abajo y a la izquierda, sin subir")
    ok(max(math.dist(T[f][:2], T[f + 1][:2]) for f in range(300) if f != 224) < 7.5, "y no pega saltos", max((math.dist(T[f][:2], T[f + 1][:2]), f) for f in range(300) if f != 224))
    b = T[300]; tip = b[1] + math.cos(math.radians(b[3])) * b[2] * .475; ok(400 < tip < 414, "en el cuadro 300 la punta está en el agua", tip)

    # ---------- el oficinista y la llave ----------
    a = node("return [0,.03,.06,.122].map(Intro.mide.agua)"); ok(a[0] == [936, 275] and abs(a[3][1] - 422) < 1 and abs((a[2][1] - a[1][1]) - (a[1][1] - a[0][1]) - 2 * 4900 * .03 ** 2) < .01, "el agua de la llave cae con aceleración constante, desde la boca de la llave hasta la taza", a)
    c = node("return Array.from({length:225},(_,k)=>Intro.mide.codo(450+k))"); ok(max(math.dist(q[0], q[1]) for q in c) < .01, "el antebrazo gira en el codo: la mano nunca se despega")
    m = [q[2] for q in c]; ok(max(math.dist(a, b) for a, b in zip(m, m[1:])) < 75 and m[665 - 450][1] - m[674 - 450][1] > 150, "entre 665 y 674 la mano se despega del borde y sube, en vez de aparecer arriba", [round(m[215][1]), round(m[224][1])])
    u = node("return Array.from({length:35},(_,k)=>Intro.mide.sube(675+k))"); ok(max(u) <= 0 and u[9] == 0, "al llegar a la camisa la mano se detiene donde está dibujada: si se pasa, asoma la costura de abajo", [max(u), u[9]])
    e = node("return Array.from({length:141},(_,k)=>[Intro.mide.ojos(792+k),Intro.mide.porte(792+k)])"); d = [math.dist(a[0], b[0]) for a, b in zip(e, e[1:])]; p = [b[1] / a[1] for a, b in zip(e, e[1:])]
    ok(max(d) < 6.5 and d[824 - 792] < 3 and all(.965 < x < 1.01 for x in p), "de la llave a la foto los ojos nunca se corren más de 6,5 px entre dos cuadros, y al cambiar de lámina, menos de 3", [round(max(d), 2), round(d[32], 2), round(min(p), 4)])

    # ---------- la mezcla ----------
    m = node("return [0,4.9,20,31.5,32.4,32.5,32.8,33.69,34.9,36].map(t=>Intro.nivel(Intro.MUSICA,t))")
    ok(m[0] == .45 and m[1] == m[2] == m[3] == .91 and m[4] == m[5] == m[6] == .18 and abs(m[7] - .42) < .001 and m[8] == m[9] == .86, "la música parte bajita, llena, cede para la gota sin callarse, y vuelve con el trueno", m)
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(R / "assets/efectos-01.mp3"), "-ac", "1", "-ar", "44100", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32); rms = lambda a, b: float(np.sqrt((x[int(a * 44100):int(b * 44100)] ** 2).mean()))
    ok(rms(17.42, 17.68) < .001 and rms(22.42, 22.68) < .001 and rms(19.96, 20.08) > .02 and rms(24.07, 24.15) > .02, "la interferencia suena dos veces: al entrar al equipo de prensa y al cortarse la señal", [round(rms(*q), 4) for q in ((17.42, 17.68), (19.96, 20.08), (22.42, 22.68), (24.07, 24.15))])
    pico = lambda a, b: a + int(np.abs(x[int(a * 44100):int(b * 44100)]).argmax()) / 44100; ok(abs(pico(32.3, 32.8) - 32.52) < .035 and abs(pico(23.4, 23.9) - 23.64) < .04, "la gota y el micrófono suenan en el cuadro en que tocan (1950 y 1418)", [pico(32.3, 32.8), pico(23.4, 23.9)])

if PARTE != "fijo":
  with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox", "--autoplay-policy=document-user-activation-required"]); fallos = []; U = ayuda.servidor(casa=True)
    ANTES = """(()=>{const S=AudioBufferSourceNode.prototype,f=S.start;window.SUENA=[];S.start=function(...a){SUENA.push([this.buffer?+this.buffer.duration.toFixed(1):0,...a]);return f.apply(this,a);};
      window.CUA=[];const m=()=>{requestAnimationFrame(m);if(typeof Intro==='undefined'||Intro.paused)return;const q=A.oye?.();CUA.push([Intro.cuadro,Intro.currentTime,q==null?null:q-Intro.currentTime,Intro.cinta?.corre&&Intro.cinta.currentTime>0?Intro.cinta.currentTime+16.25-Intro.currentTime:null]);};requestAnimationFrame(m);})()"""
    def nueva(ancho=844, alto=390, antes="", red=None, listo="Casa.abierta&&vid.lista&&!!A.trueno&&!!A.efectos"):
        ctx = b.new_context(viewport={"width": ancho, "height": alto}, is_mobile=True, has_touch=True, service_workers="block"); ctx.add_init_script(ANTES + ";" + antes); pg = ctx.new_page(); pg.set_default_timeout(15000)
        pg.pedidos = []; pg.on("request", lambda r: pg.pedidos.append(r.url.split("/")[-1])); pg.on("pageerror", lambda e: fallos.append(str(e))); red and red(pg); pg.goto(U); pg.wait_for_function(listo); return pg
    TODO = "()=>performance.getEntriesByType('resource').filter(r=>/assets\\/intro|\\/p-/.test(r.name)&&r.responseEnd).length>=23"
    IR = "t=>{A.sueltaApertura();vid.pause();vid.currentTime=t;return vid.play()}"      # entra por la mitad, como quien vuelve: suelta el sonido y lo toma de nuevo donde va
    HASTA = lambda t: f"vid.currentTime>={t}||ended"
    foto = lambda pg: np.asarray(Image.open(io.BytesIO(pg.screenshot())).convert("RGB")).astype(int)

    if toca("corre"):      # ---------- entera, una vez con sonido y otra en silencio en un teléfono angosto, a la par ----------
        pg = nueva(); p2 = nueva(640, 360, antes="localStorage.setItem('18z.sound','off')", listo="Casa.abierta&&vid.lista"); pg.wait_for_function(TODO); p2.wait_for_function(TODO); pg.tap("#casaIr"); p2.tap("#casaIr")
        pg.wait_for_function(HASTA(26.6), timeout=40000); Q = "(()=>{const e=stage.getBoundingClientRect(),c=document.querySelector('#vid canvas').getBoundingClientRect();return [Math.abs(c.width-e.width)<2,Math.abs(c.height-e.height)<2,document.querySelectorAll('#vid *').length]})()"
        ok(pg.evaluate(Q) == [True, True, 1] and p2.evaluate(Q) == [True, True, 1], "un solo lienzo, del porte exacto de la escena, en los dos teléfonos", [pg.evaluate(Q), p2.evaluate(Q)])
        for q in (pg, p2): q.wait_for_function("ended", timeout=20000)
        antes = foto(pg); pg.wait_for_selector("#title.ready"); pg.wait_for_timeout(120); luego = foto(pg)
        for n, q in (("con sonido", pg), ("en silencio", p2)):
            C = q.evaluate("CUA"); f = [c[0] for c in C if c[0] >= 0]; s = [y - x for x, y in zip(f, f[1:])]; ok(f[0] <= 3 and f[-1] >= 2168 and min(s) >= 0 and max(s) <= 14 and sum(x > 3 for x in s) <= 8, f"{n}: corre del primer cuadro al último, sin retroceder ni quedarse pegada", [f[0], f[-1], max(s), sum(x > 3 for x in s)])
            ok(all(abs(c[0] - math.floor(c[1] * 60)) <= 2 for c in C if 0 <= c[0] and c[0] < 2170 and c[1] > 1) or sum(abs(c[0] - math.floor(c[1] * 60)) > 2 for c in C if c[0] >= 0) < 12, f"{n}: el cuadro es la parte entera de 60 veces el tiempo", sum(abs(c[0] - math.floor(c[1] * 60)) > 2 for c in C if c[0] >= 0))
        C = pg.evaluate("CUA"); d = sorted(abs(c[2]) for c in C if c[2] is not None and c[1] > .6); ok(len(d) > 1500 and d[int(len(d) * .99)] < .035, "la imagen va pegada a lo que suena: menos de 35 ms", [len(d), round(d[int(len(d) * .99)], 4)])
        v = sorted(abs(c[3]) for c in C if c[3] is not None and 16.9 < c[1] < 24.9); ok(len(v) > 300 and v[int(len(v) * .97)] < .12, "y el clip de la Alameda sigue el mismo reloj", [len(v), round(v[int(len(v) * .97)], 3)])
        S = [x[0] for x in pg.evaluate("SUENA")]; ok([S.count(x) for x in (40.0, 36.3, 4.4)] == [1, 1, 1] and not p2.evaluate("SUENA.length"), "la canción, los efectos y el trueno suenan UNA vez; y al llegar al menú nadie repite el golpe", S)
        r = pg.evaluate("[title.classList.contains('relevo'),flash.classList.contains('go'),A.golpeHasta,!!A.apertura,A.song.loop,getComputedStyle(logoWrap).animationName,document.querySelectorAll('#title.ready').length]"); ok(r == [True, False, 0, False, True, "none", 1], "la portada toma el relevo quieta, y la canción sigue de largo", r)
        L = pg.evaluate("(()=>{const q=logoWrap.getBoundingClientRect();return [q.left,q.top,q.right,q.bottom].map(Math.round)})()"); z = lambda m: m[L[1] + 8:L[3] - 8, L[0] + 8:L[2] - 8]; A_, B_ = z(antes), z(luego); letra = (A_.max(2) > 150) & (A_.max(2) - A_.min(2) > 90)
        ok(letra.sum() > 4000 and np.abs(A_ - B_).max(2)[letra].mean() < 26, "y el logo está en el mismo lugar y del mismo porte que en el último cuadro", [int(letra.sum()), round(float(np.abs(A_ - B_).max(2)[letra].mean()), 1)])
        pg.wait_for_timeout(900); ok(pg.evaluate("[vid.lista,!!vid.cinta,document.querySelector('#vid canvas').width]") == [False, False, 1], "terminada, suelta todo lo que abrió")
        ok(not [x for x in pg.pedidos if "nota" in x], "las láminas de respaldo no se piden si el clip corre"); n = len(pg.pedidos); pg.tap("#replayBtn"); pg.wait_for_function("vid.currentTime>1&&vid.currentTime<3"); ok(not [x for x in pg.pedidos[n:] if x.endswith((".webp", ".mp4"))] and pg.evaluate("!!A.apertura&&Math.abs(A.oye()-vid.currentTime)<.05"), "verla otra vez no baja nada, y vuelve a sonar desde el principio", pg.pedidos[n:]); pg.context.close(); p2.context.close()

    if toca("salta"):      # ---------- saltarla en cada bloque, volver de otra aplicación, dibujar siempre lo mismo ----------
        pg = nueva(); pg.wait_for_function(TODO)
        h = pg.evaluate("""async()=>{const c=document.createElement('canvas');c.width=320;c.height=135;const g=c.getContext('2d',{willReadFrequently:true}),foto=f=>{g.setTransform(.25,0,0,.25,0,0);Intro.pinta(g,f);const d=g.getImageData(0,0,320,135).data;let h=0;for(let i=0;i<d.length;i+=4)h=(h*31+d[i]*7+d[i+1]*3+d[i+2])|0;return h};
          vid.currentTime=5;await new Promise(r=>setTimeout(r,900));const a=[230,300,340,400].map(foto);[10,440,226,311].forEach(foto);const b=[400,340,300,230].map(foto).reverse();vid.currentTime=0;return [a,b,new Set(a).size]}"""); ok(h[0] == h[1] and h[2] == 4, "un cuadro es siempre el mismo dibujo, se llegue como se llegue", h)
        pg.wait_for_timeout(300); pg.tap("#casaIr"); pg.wait_for_function("vid.currentTime>1.2")
        pg.evaluate("()=>{A.ctx.suspend();vid.pause()}"); pg.wait_for_timeout(700); t = pg.evaluate("vid.currentTime"); pg.evaluate("()=>A.ctx.resume().then(()=>vid.play())"); pg.wait_for_timeout(500); r = pg.evaluate("[vid.currentTime,A.oye()-vid.currentTime,SUENA.filter(s=>s[0]===36.3).length]"); ok(.3 < r[0] - t < .9 and abs(r[1]) < .05 and r[2] == 1, "al volver de otra aplicación sigue donde iba, con el sonido junto y sin repetirlo", [t, r])
        r = []
        for t in (3.9, 9, 14.2, 18, 26, 31, 32.6, 33.6, 34.6):
            pg.evaluate("()=>{if(ended)startVideo()}"); pg.wait_for_function("playing&&!ended"); pg.evaluate(IR, t); pg.wait_for_function(f"!!A.apertura&&vid.currentTime>{t}+.15&&vid.cuadro>={t}*60"); pg.evaluate("()=>{SUENA.length=0;flash.classList.remove('go');A.golpeHasta=0;skip.click()}"); pg.wait_for_selector("#title.ready"); pg.wait_for_timeout(950)
            q = pg.evaluate("[title.classList.contains('relevo'),SUENA.filter(s=>s[0]===4.4).length,flash.classList.contains('go'),!!A.apertura,vid.paused,!!vid.cinta,getComputedStyle(logoWrap).opacity,getComputedStyle(portada).opacity>.9,cta.disabled]"); r.append((t, q))
        ok(all(q == ([True, 0, False] if t >= 33.3 else [False, 1, True]) + [False, True, False, "1", True, False] for t, q in r), "saltarla en cualquier bloque deja una sola portada, con un solo golpe: el de la intro si ya sonó, o el del logo", r); pg.context.close()

    if toca("falla"):      # ---------- si algo no llega ----------
        pg = nueva(red=lambda p: p.route("**/alameda-02.mp4", lambda r: r.abort())); pg.wait_for_timeout(900); pg.tap("#casaIr"); pg.wait_for_function("playing"); pg.evaluate(IR, 15.9); pg.wait_for_function(HASTA(18.2)); a = foto(pg); pg.evaluate(IR, 20.6); pg.wait_for_function(HASTA(20.9)); c = foto(pg)
        ok(sorted(x for x in set(pg.pedidos) if "nota" in x) == ["nota1050-03.webp", "nota1200-03.webp", "nota1350-03.webp"] and not pg.evaluate("ended") and np.abs(a - c).mean() > 25 and a.std() > 30, "sin el clip, la calle se acerca igual y las tres noticias van en lámina", [round(float(np.abs(a - c).mean()), 1)]); pg.context.close()
        pg = nueva(red=lambda p: p.route("**/p-*.webp", lambda r: r.abort())); pg.wait_for_timeout(900); pg.tap("#casaIr"); pg.wait_for_function("playing"); pg.evaluate(IR, 28.8); pg.wait_for_function("ended", timeout=5500); pg.wait_for_selector("#title.ready"); ok(pg.evaluate("!cta.disabled"), "si no llegan los luchadores, se pasa al título en un segundo y medio, sin esperar el final con la pantalla detenida"); pg.context.close()
        cola = []; pg = nueva(red=lambda p: p.route("**/intro/llave-03.webp", lambda r: cola.append(r))); pg.tap("#casaIr"); pg.wait_for_function("playing"); pg.evaluate(IR, 7.2); pg.wait_for_function("vid.currentTime>7.7"); q = pg.evaluate("[vid.cuadro,ended]"); [r.continue_() for r in cola]; pg.wait_for_function("vid.cuadro>460"); ok(q[0] < 450 and not q[1] and pg.evaluate("Math.abs(A.oye()-vid.currentTime)<.05"), "si una lámina viene atrasada, sostiene el último cuadro y retoma donde va la música", q); pg.context.close()
        pg = nueva(antes="HTMLMediaElement.prototype.play=()=>Promise.reject(new DOMException('no','NotAllowedError'))"); pg.wait_for_function(TODO); pg.tap("#casaIr"); pg.wait_for_function("playing"); pg.evaluate(IR, 17.2); pg.wait_for_function(HASTA(18.4)); ok(pg.evaluate("!!Intro.USO&&!ended&&!vid.cinta") and "nota1050-03.webp" in pg.pedidos, "un iPhone que no deja correr videos ve la misma historia en láminas"); pg.context.close()
        pg = nueva(antes="window.__raf=requestAnimationFrame.bind(window);let k=0;window.requestAnimationFrame=f=>__raf(()=>__raf(f))"); pg.wait_for_function(TODO); pg.tap("#casaIr"); pg.wait_for_function("playing"); pg.evaluate(IR, 30.6); a = pg.evaluate("performance.now()/1000-vid.currentTime"); pg.wait_for_function("ended", timeout=9000); d = pg.evaluate("performance.now()/1000") - a - 36.25; ok(abs(d) < .2, "a 30 cuadros por segundo termina a la misma hora", round(d, 3)); pg.context.close()
    b.close(); ok(not fallos, "sin un solo error de código", fallos)
ayuda.resumen("test-intro")
