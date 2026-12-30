"""B138 y B140 · El primer minuto: la marea de Neuralia, un toque, la intro a 60 cuadros y el trueno del logo.

Pedido de Simón: «Al abrir debe aparecer el logo de Neuralia, y para avanzar a la intro hay que hacer tap, lo que debe activar el sonido automáticamente.
Optimiza la animación de intro a 60 fps y elimina la voz que dice el nombre del juego por un sonido acorde a la aparición del logo.» Lo que se vigila:
 1. la firma es lo PRIMERO en toda apertura, con los trazos exactos del repositorio de la marca y sin esperar a la red;
 2. UN toque enciende el sonido y echa a andar la intro, en menos de medio segundo; nadie más pide encender nada; quien silenció sigue en silencio;
 3. la intro son dibujos por capas y dos clips, enteros en la memoria antes de partir, con dos planos abiertos como mucho, y nada más se anima encima;
 4. la locución no existe; el trueno suena en el mismo instante en que el logo toca fondo; y si algo no llega, se entra igual.
Y desde la B140: «utilizar la animación que muestra como el logotipo e isotipo se van llenando con los colores en efecto marea […] la animación no se reinicia al
completarse el llenado […] Las palabras Inteligencia y Artificial deben tener su primera inicial en mayúscula […] la transición debe ser suave y fluida […]
Elimina la mención a Neuralia y al demo en la pantalla del título/animacion […] no me agrada mucho [el fierro], quizás un trueno».
 5. la marea sube una sola vez, llena la firma entera y queda fija, sin nada moviéndose; 6. la firma se desvanece de a poco sobre la intro que ya corre;
 7. ni en la intro ni en la portada se nombra a Neuralia ni a una demo; el número de versión se lee en la pausa.
"""
import hashlib, io, json, re, subprocess
import numpy as np
from PIL import Image
from pathlib import Path
from playwright.sync_api import sync_playwright
import ayuda
from ayuda import ok

R = Path(ayuda.RAIZ); HTML = (R / "inicio.html").read_text(encoding="utf-8"); CSS = (R / "demo.css").read_text(encoding="utf-8")

# ---------- los archivos ----------
svg = re.search(r'<div id="casa">\n<div>(<svg .*?</svg>)', HTML, re.S).group(1)
def firma(trozo):      # los diez trazos del isotipo y las letras, cada uno con su color
    por = {c: sorted(re.findall(r'<path d="([^"]+)"', t)) for c, t in re.findall(r'<g fill="(#\w+)">(.*?)</g>', trozo, re.S)}
    return [len(por.get(c, [])) for c in ("#3EE08F", "#2BD4F0")], hashlib.sha256("|".join(sorted(sum(por.values(), []))).encode()).hexdigest()
OFICIAL = ([7, 3], "a38a3720f9b17eea6d588c85d6bcbff27047fb2242e759ca4ab04912fc21f6b9")      # guía 2.7 de la marca (28 de diciembre)
ok('viewBox="0 0 1140 244"' in svg and all(firma(re.search(rf'<g class="{c}">(.*?)</g></g>', svg, re.S).group(1) + "</g>") == OFICIAL for c in ("tenue", "llena")),
   "los trazos y colores del isotipo y de NEURALIA son los del archivo oficial (neuralia-marca · kit/1_logos/svg/neuralia_horizontal_con_bajada_color_sobre_oscuro.svg)")
baj = re.search(r'<g class="bajada" fill="(#\w+)">(.*?)</g>', svg, re.S); palabras = re.findall(r' d="([^"]+)"', baj.group(2))
ok(baj.group(1) == "#C6D0DF" and len(palabras) == 4 and hashlib.sha256("|".join(sorted(palabras)).encode()).hexdigest() == "1dc457b2011fdc8cc586b68241097170efed39708b0f4311f3c45d68c55ab812",
   "y la bajada también es la oficial, palabra por palabra y en su color", [baj.group(1), len(palabras)])
ok(set(re.findall(r'class="ola o\d"[^>]*fill="(#\w+)"', svg)) == {"#1D7F58", "#27B873", "#3EE08F", "#16708F", "#1AA3C9", "#2BD4F0"}, "las olas usan los seis tonos de la marea oficial")
RECORTE = dict(re.findall(r'<clipPath id="(\w+)">(.*?)</clipPath>', svg, re.S))
ok(sorted(RECORTE) == ["casaCian", "casaVerde"] and all(t.count("<path") == 1 and t.count("<") == 1 and "transform" not in t for t in RECORTE.values()) and [RECORTE[c].count("Z") for c in ("casaVerde", "casaCian")] == [9, 4],
   "cada color recorta sus olas con UN solo trazo: con varios, el motor del iPhone se quedaba con más de 200 MB", {k: [t.count("<path"), t.count("Z")] for k, t in RECORTE.items()})
TODO = HTML + CSS + (R / "demo.js").read_text(encoding="utf-8")
ok(not re.search(r"narrator|titleUntil|pendingTitle|announce|voces-51|TOCA PARA O|golpe\.mp3|id=.studio", TODO), "de la voz que decía el nombre no queda nada en el código")
ok(not [p.name for p in list((R / "assets").iterdir()) + list((R / "herramientas").iterdir()) if p.name in ("voces.mp3", "voces-51.mp3", "titulo-51.wav", "locucion.py", "golpe.mp3", "golpe.py", "apertura.mp4", "intro.mp4", "intro.webm", "intro-anim.webp")], "ni en los archivos, ni los videos antiguos, ni el golpe de fierro")
# B161 · los planos dibujados, el paneo por la Alameda y el elenco, que sale de la lista de la selección
JS = (R / "game/intro.js").read_text(encoding="utf-8"); NOMBRA = json.loads(subprocess.run(["node", "-e", JS + ";GRILLA=[];console.log(JSON.stringify([Intro.archivos(),Intro.primero()]))"], capture_output=True, text=True, check=True).stdout)
PIEZAS = sorted(x.split("/")[-1] for x in NOMBRA[0] if "/intro/" in x); EN_DISCO = sorted(x.name for x in (R / "assets/intro").iterdir()); ok(PIEZAS == EN_DISCO and len(EN_DISCO) == 23, "la intro son 21 dibujos y dos clips: los que nombra el código y ni uno de más", sorted(set(PIEZAS) ^ set(EN_DISCO)))
PESO = {x.name: x.stat().st_size for x in (R / "assets/intro").iterdir()}; AL_TIRO = [x.split("/")[-1] for x in NOMBRA[1]]
ok(sum(PESO[n] for n in AL_TIRO) < 700_000 and PESO["agua-01.mp4"] < 1_800_000 and PESO["alameda-01.mp4"] < 2_900_000, "para partir se bajan menos de 700 KB: lo demás llega mientras corre, en el orden en que se ve", [sum(PESO[n] for n in AL_TIRO), PESO["agua-01.mp4"], PESO["alameda-01.mp4"]])
v = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=r_frame_rate,nb_frames,width,height", "-of", "csv=p=0", str(R / "assets/intro/agua-01.mp4")], capture_output=True, text=True).stdout.strip()
ok(v == "1280,540,60/1,336", "el río y la llave van a 60 cuadros por segundo y duran tres compases justos", v)
v = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=r_frame_rate,nb_frames,width,height", "-of", "csv=p=0", str(R / "assets/intro/alameda-01.mp4")], capture_output=True, text=True).stdout.strip()
ok(v == "1280,720,60/1,448", "el paneo va a 60 cuadros por segundo y dura cuatro compases justos", v)
ok((R / "assets/trueno.mp3").stat().st_size < 80_000 and (R / "assets/voces-58.mp3").stat().st_size < 230_000, "el trueno y el banco de esfuerzos son livianos")
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(R / "assets/trueno.mp3"), "-ac", "1", "-ar", "44100", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32); n = 8192
q = np.mean([abs(np.fft.rfft(x[i:i + n] * np.hanning(n))) ** 2 for i in range(int(.45 * 44100), int(2.6 * 44100) - n, n // 2)], 0); f = np.fft.rfftfreq(n, 1 / 44100); L = 10 * np.log10(q[(f > 250) & (f < 4000)])
tono = max(L[i] - np.median(L[max(0, i - 20):i + 21]) for i in range(len(L))); ok(tono < 12, "en el trueno no canta ningún fierro: ninguna nota sobresale (el golpe anterior tenía una de 20 dB)", round(float(tono), 1))
v = lambda a, b: float(np.sqrt((x[int(a * 44100):int(b * 44100)] ** 2).mean())); ok(v(.43, .7) > 1.8 * v(1.7, 2.6) > 4 * v(3.6, 4.2) and v(1.7, 2.6) > .03, "revienta, queda rodando dos segundos y se va", [round(v(*p), 3) for p in ((.43, .7), (1.7, 2.6), (3.6, 4.2))])

SONIDO = """(()=>{const S=AudioBufferSourceNode.prototype,f=S.start;window.SUENA=[];S.start=function(...a){SUENA.push([performance.now(),this.buffer?+this.buffer.duration.toFixed(2):0,...a]);return f.apply(this,a);};})()"""

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox", "--autoplay-policy=document-user-activation-required"]); fallos = []; U = ayuda.servidor(casa=True)

    def nueva(ancho=844, alto=390, antes="", red=None, ir=U, **o):
        ctx = b.new_context(viewport={"width": ancho, "height": alto}, is_mobile=True, has_touch=True, service_workers="block", **o); ctx.add_init_script(SONIDO + ";" + antes)
        pg = ctx.new_page(); pg.set_default_timeout(12000); pg.pedidos = []; pg.on("request", lambda r: pg.pedidos.append(r.url.split("/")[-1])); pg.on("pageerror", lambda e: fallos.append(str(e)))
        if red: red(pg)
        pg.goto(ir); return pg
    CARGADO = "Casa.abierta && vid.lista && !!A.trueno"

    # ---------- 1 · lo primero ----------
    pg = nueva(red=lambda p: p.route("**/assets/**", lambda r: r.abort())); pg.wait_for_timeout(1100)
    r = pg.evaluate("""()=>{const c=$('casa').getBoundingClientRect(),s=$('casa').querySelector('svg'),q=s.getBoundingClientRect(),e=getComputedStyle($('casa')),g=getComputedStyle(s);
      return {tapa:[[5,5],[innerWidth-5,5],[innerWidth/2,innerHeight/2],[innerWidth-5,innerHeight-5]].every(([x,y])=>document.elementFromPoint(x,y).closest('#casa')),ancho:q.width/innerWidth,px:q.width,alto:q.height,cabe:q.left>=16&&q.right<=innerWidth-16&&q.top>16&&q.bottom<$('casaTxt').getBoundingClientRect().top,centro:Math.abs((q.left+q.right)/2-innerWidth/2),
        fondo:e.backgroundColor,plano:[e.boxShadow,e.backgroundImage,e.filter,g.filter,g.boxShadow].join(),ve:g.opacity,texto:$('casaTxt').innerText.trim(),trazos:s.querySelectorAll('path').length}}""")
    ok(r["tapa"] and r["fondo"] == "rgb(11, 18, 32)" and r["ve"] == "1" and r["trazos"] >= 9, "al abrir, la firma de Neuralia ocupa toda la pantalla, aunque de la red no llegue ni un dibujo", r)
    ok(.65 <= r["ancho"] <= .86 and r["px"] >= 260 and abs(r["px"] / r["alto"] - 1140 / 244) < .02 and r["cabe"] and r["centro"] < 1 and r["plano"] == "none,none,none,none,none", "mide lo que pide la guía, sin deformarse, con aire y sin efectos", r)
    ok(r["texto"] == "Toca para comenzar", "y dice qué hacer", r["texto"]); pg.context.close()
    an = re.findall(r"@keyframes casa\w+\{(.*?)\}\}", HTML); ok(len(an) == 7 and all(set(re.findall(r"([\w-]+):", x)) <= {"opacity", "transform"} for x in an), "solo se animan la opacidad y la posición, como pide la marca", an)
    pg = nueva(390, 844); pg.wait_for_timeout(800); r = pg.evaluate("[$('casa').querySelector('svg').getBoundingClientRect().width,$('casaTxt').innerText.trim(),!!document.elementFromPoint(195,420).closest('#casa')]")
    ok(r[0] >= 260 and "Gira el teléfono" in r[1] and r[2], "con el teléfono parado también se ve, y pide girarlo", r); pg.context.close()

    # ---------- 5 · la marea ----------
    pg = nueva(red=lambda p: p.route("**/assets/intro/**", lambda r: r.abort())); PARA = "t=>casa.getAnimations({subtree:true}).forEach(a=>{a.pause();a.currentTime=t})"
    foto = lambda: np.asarray(Image.open(io.BytesIO(pg.screenshot())).convert("RGB")).astype(int)
    lleno = lambda m: int(((m[:240].max(2) > 200) & (m[:240].max(2) - m[:240].min(2) > 90)).sum())
    serie = []
    for t in (400, 1500, 2300, 3100, 3900, 4700, 6380): pg.evaluate(PARA, t); serie.append(foto())
    n = [lleno(m) for m in serie]; ok(n[0] == 0 and all(a <= b for a, b in zip(n, n[1:])) and n[2] > .05 * n[-1] and n[3] < .9 * n[-1], "el color sube como una marea: parte apagada y se llena de a poco, sin retroceder", n)
    m = serie[3]; filas = lambda x0, x1: [int((m[y, x0:x1].max(1) > 200).sum()) for y in range(125, 210)]; bordes = [next((i for i, f in enumerate(filas(a, a + 45)) if f > 3), 99) for a in (250, 320, 505, 560)]
    ok(len(set(bordes)) >= 3, "y el borde es una ola, no una línea", bordes)
    pg.evaluate("casa.getAnimations({subtree:true}).forEach(a=>{if(a.effect.getTiming().iterations===Infinity)a.play();else a.finish();})"); pg.wait_for_function("casa.classList.contains('quieta')"); a = foto(); pg.wait_for_timeout(1500); c = foto()
    ok(lleno(a) > .99 * n[-1] and (abs(a - serie[-1]).max(2) > 40).mean() < .002, "al cubrirse, la firma llena toma el relevo sin parpadeo", [lleno(a), float((abs(a - serie[-1]).max(2) > 40).mean())])
    ok((a == c).all() and pg.evaluate("[casa.getAnimations({subtree:true}).filter(a=>a.playState==='running').length,!!casa.querySelector('.mar'),!casa.hidden&&Casa.abierta]") == [0, False, True], "y se queda fija, sin reiniciarse ni gastar nada, hasta que se toque")
    # la bajada, contra la misma frase escrita con la letra de la marca: DM Sans SemiBold con su kerning. El juego no usa ese grosor, así que la fuente vive en pruebas/
    r = pg.evaluate("""async()=>{document.fonts.add(await new FontFace('Bajada','url(pruebas/dmsans-600.ttf)').load());const W=1140,H=60,cv=()=>{const c=document.createElement('canvas');c.width=W;c.height=H;return c.getContext('2d',{willReadFrequently:true})};
      const tinta=g=>{const d=g.getImageData(0,0,W,H).data,o=[];for(let i=3;i<d.length;i+=4)o.push(d[i]>127);return o},g=cv();g.translate(0,-190);for(const p of casa.querySelectorAll('.bajada path'))g.fill(new Path2D(p.getAttribute('d')));const A=tinta(g);
      const igual=txt=>{const h=cv();h.font='100px Bajada';h.fontKerning='normal';h.letterSpacing='0.01px';const m=h.measureText(txt),k=(W-252)/(m.actualBoundingBoxRight+m.actualBoundingBoxLeft);h.setTransform(k,0,0,k,246+m.actualBoundingBoxLeft*k,229.35-190);h.fillText(txt,0,0);const B=tinta(h);let y=0,o=0;A.forEach((a,i)=>{if(a&&B[i])y++;if(a||B[i])o++;});return +(y/o).toFixed(3)};
      return [igual('Laboratorio de Inteligencia Artificial'),igual('Laboratorio de inteligencia artificial'),casa.querySelector('svg').getAttribute('aria-label')]}""")
    ok(r[0] > .9 > .6 > r[1] and r[2] == "Neuralia, Laboratorio de Inteligencia Artificial", "la bajada dice «Laboratorio de Inteligencia Artificial», con sus dos mayúsculas", r); pg.context.close()
    # los bordes, medidos en los puntos de la pantalla y no en el dibujo: L bajo N, y la l final bajo la A (pedido de Simón, 28 de diciembre).
    # La bajada entra 6 unidades por lado: con los bordes exactos, y también con 2, el trazo fino se ve salido (ajuste óptico de la marca)
    corre = []
    for an, al, d in ((844, 390, 3), (667, 375, 2), (932, 430, 3), (390, 844, 3), (1366, 768, 1), (1920, 1080, 1)):
        pg = nueva(an, al, device_scale_factor=d, reduced_motion="reduce"); pg.wait_for_timeout(250); q = pg.evaluate("(()=>{const r=casa.querySelector('svg').getBoundingClientRect();return [r.left,r.top,r.width]})()"); u = q[2] / 1140
        m = np.asarray(Image.open(io.BytesIO(pg.screenshot())).convert("RGB")).astype(int); tinta = abs(m - (11, 18, 32)).max(2) > 90; x0 = int((q[0] + 225 * u) * d)
        lados = []
        for a, z in ((40, 150), (185, 238)): t = tinta[int((q[1] + a * u) * d):int((q[1] + z * u) * d), x0:]; c = np.flatnonzero(t.any(0)); lados.append((int(c[0]), int(c[-1]), t))
        # la A es la de Montserrat, sin retoques: termina en punta. Hasta la guía 2.6 llevaba un corte recto de 6 unidades, que en la pantalla se veía redondeado
        corre.append([lados[0][0] - lados[1][0], lados[0][1] - lados[1][1], round(int(lados[0][2][:, lados[0][1] - 1].sum()) / (u * d), 1), 6 * u * d]); pg.context.close()
    ok(all(abs(-c[0] - c[3]) <= 1 and abs(c[1] - c[3]) <= 1 and c[0] <= 0 <= c[1] for c in corre), "la bajada entra lo justo por los dos lados y nunca sale de NEURALIA, en seis pantallas", corre)
    ok(all(0 < c[2] < 6 for c in corre), "y la última A termina en punta, como la letra original: sin el corte recto de antes", [c[2] for c in corre])

    # ---------- 6 · se va de a poco ----------
    pg = nueva(); pg.wait_for_function(CARGADO); pg.wait_for_timeout(1300)
    r = pg.evaluate("""()=>new Promise(s=>{const o=[],a=performance.now(),q=x=>+getComputedStyle(x).opacity;casaIr.click();const m=()=>{o.push([performance.now()-a,q(casa),q(casaIr),vid.currentTime,A.track?A.track.gain.value:0,casa.hidden]);casa.hidden&&o.length>5&&performance.now()-a>1700?s(o):requestAnimationFrame(m)};m()})""")
    ve = [x[1] for x in r if not x[5]]; medio = next(x for x in r if x[1] < .5); dura = next(x[0] for x in r if x[5]); salto = max((a[1] - b[1]) / max(1, (b[0] - a[0]) / 16.7) for a, b in zip(r, r[1:]) if not b[5])
    ok(all(a >= b for a, b in zip(ve, ve[1:])) and 1100 < dura < 2000 and salto < .08 and ve[-1] < .03, "la firma se desvanece de a poco, sin saltos, en poco más de un segundo", [round(dura), round(salto, 3), ve[-1]])
    ok(medio[2] < .08 and medio[3] > .2 and 350 < medio[0] < 1000, "y la intro aparece debajo, ya corriendo: cuando asoma, la firma se apagó", [round(x, 2) for x in medio[:4]])
    g = [x[4] for x in r]; ok(g[0] < .05 and max(b - a for a, b in zip(g, g[1:])) < .2 and g[-1] > .5, "la música entra con el mismo fundido", [round(max(b - a for a, b in zip(g, g[1:])), 2), round(g[-1], 2)])
    LIMPIA = "(()=>{const t=stage.innerText;return [/neuralia|laboratorio|demo\\b|\\bB1\\d\\d/i.test(t.replace(/PRUEBAS[^\\n]*/,'')),t.trim().split(/\\s*\\n\\s*/)]})()"
    r = pg.evaluate(LIMPIA); ok(not r[0] and "SALTAR INTRO ▸" in r[1], "sobre la intro no se nombra ni a Neuralia ni a una demo", r)
    pg.evaluate("toTitle()"); pg.wait_for_selector("#title.ready"); pg.wait_for_timeout(1500); r = pg.evaluate(LIMPIA); ok(not r[0] and "▶ JUGAR" in r[1], "y en la portada tampoco", r)
    r = pg.evaluate("()=>{credits.hidden=true;portada.style.display='none';prologo.hidden=getComputedStyle(prologo).opacity==='0';return [stage.innerText.trim().split(/\\s*\\n\\s*/),getComputedStyle(cta).opacity,getComputedStyle(listen).opacity,version.textContent]}")
    ok(r[0] == ["▶ JUGAR", "♫ BANDA SONORA"] and r[1:3] == ["1", "1"] and re.fullmatch(r"18Z · NEURALIA · B\d+", r[3]), "en la versión pública solo quedan JUGAR y BANDA SONORA; el número de versión pasó a la pausa", r); pg.context.close()
    f = re.search(r"@keyframes flashGo\{(.*?)\}\}", HTML).group(1); o = [float(v) for v in re.findall(r"opacity:([\d.]+)", f)]; ok(sum(b > a for a, b in zip(o, o[1:])) <= 2, "el relámpago titila dos veces: lejos del límite de tres por segundo", o)

    # ---------- 2 · un toque ----------
    pg = nueva(); pg.wait_for_function(CARGADO); pg.wait_for_timeout(600)
    r = pg.evaluate("[SUENA.length,A.started,A.live(),ended,playing,vid.src,vid.paused]")
    ok(r == [0, False, False, False, False, "capas", True] and sorted(x for x in pg.pedidos if x in EN_DISCO) == EN_DISCO, "mientras se mira la firma no suena nada, y la intro ya está entera en la memoria", r)
    pg.evaluate("""()=>{window.H={};const t0=()=>{const a=performance.now();const m=()=>{const t=performance.now()-a;if(H.corre==null&&playing&&vid.currentTime>0)H.corre=t;if(H.suena==null&&A.live()&&A.song&&A.master.gain.value>.05)H.suena=t;if(!enableAudio.hidden&&A.on&&t>60)H.aviso=t;if(!ended)requestAnimationFrame(m);};m();};$('casaIr').addEventListener('click',t0,{capture:true,once:true});}""")
    pg.evaluate("()=>{casaIr.addEventListener('click',()=>{H.mismo=!vid.paused;});}")      # corre después del manejador de la casa
    pg.tap("#casaIr"); pg.wait_for_timeout(60); pg.touchscreen.tap(400, 200)      # el segundo de un doble toque nervioso
    pg.wait_for_timeout(1500); r = pg.evaluate("[H,ended,casa.hidden,A.on]")
    ok(r[0].get("corre", 9e9) < 500 and r[0].get("suena", 9e9) < 500, "un solo toque: en menos de medio segundo corre la intro y suena la música", r[0])
    ok(r[0].get("mismo") is True, "la intro parte dentro del mismo toque, sin esperar nada", r[0])
    ok(r[1:] == [False, True, True] and "aviso" not in r[0], "sin un segundo aviso para el sonido, y un doble toque no se salta la intro", r)
    r = pg.evaluate("document.getAnimations().filter(a=>a.playState==='running'&&!a.effect.target.closest('#vid')).map(a=>(a.effect.target.id||a.effect.target.className?.baseVal||a.effect.target.className||a.effect.target.tagName)+a.animationName+(a.effect.pseudoElement||''))")
    ok(set(r) <= {"prologolocate"}, "mientras corre, encima de la intro no se anima nada más que el rótulo del lugar", r)

    # ---------- 3 y 4 · la reproduccion y el golpe ----------
    r = pg.evaluate("[vid.duration,...new Set(vid.PLANOS.flat().flatMap(p=>(p[2]||[]).flatMap(q=>Object.keys(q))))]")
    ok(abs(r[0] - 12 * 7.467 / 4) < .02 and set(r[1:]) <= {"transform", "opacity", "offset", "easing"}, "dura doce compases de su música, y todo se mueve con posición y opacidad: lo que la tarjeta gráfica hace sola", r)
    pg.evaluate("()=>{H.p=[];const m=()=>{if(ended)return;const l=[...document.querySelectorAll('#vid .plano')];H.p.push([vid.currentTime,l.map(d=>[+d.style.zIndex,d.style.opacity===''&&+getComputedStyle(d).opacity>.9])]);requestAnimationFrame(m)};m()}")
    pg.wait_for_function("title.classList.contains('ready')", timeout=32000); pg.wait_for_function("logoWrap.getAnimations()[0]?.startTime!=null"); pg.wait_for_timeout(300)
    r = pg.evaluate("""()=>{const a=logoWrap.getAnimations()[0],g=SUENA.filter(s=>s[1]>4.2&&s[1]<4.6);return {n:g.length,llama:g[0]?.[0],desde:g[0]?.[3],lat:(A.ctx.baseLatency||0)+(A.ctx.outputLatency||0),parte:a?.startTime,dura:a?.effect.getTiming().duration,nombre:a?.animationName}}""")
    q = pg.evaluate("H.p"); PL = 7.467 / 4; llena = [min((s for s, l in q if [i, True] in l), default=99) for i in (1, 2, 3, 4, 5)]
    ok(all(PL * k < s < PL * k + .32 for k, s in zip((1, 4, 5, 9, 11), llena)), "los seis planos entran en el uno del compás, uno tras otro", [round(s, 2) for s in llena])
    ok(max(len(l) for _, l in q) == 2 and all(l for _, l in q), "nunca hay más de dos planos abiertos a la vez, ni un instante vacío", max(len(l) for _, l in q))
    TOPE = float(re.search(r"([\d.]+)%\{transform:scale\(\.96\)", CSS).group(1)) / 100
    toca = r["parte"] + r["dura"] * TOPE; suena = r["llama"] + (430 - r["desde"] * 1000) + min(.12, r["lat"]) * 1000
    ok(r["n"] == 1 and r["nombre"] == "stamp" and abs(toca - suena) < 60, "el trueno suena una vez, a menos de 60 ms de que el logo toque fondo", [round(toca - suena, 1), r])
    r = pg.evaluate("""async()=>{const b=A.trueno,d=b.getChannelData(0),sr=b.sampleRate,rms=(a,c)=>{let s=0;for(let i=a*sr|0;i<c*sr;i++)s+=d[i]*d[i];return Math.sqrt(s/((c-a)*sr))};let k=0;for(let i=0;i<d.length;i++)if(Math.abs(d[i])>.4){k=i/sr;break;}const v=await A.buffer('voces');return [k,rms(.36,.42),rms(.43,.49),A.PEGA,b.duration,v.duration]}""")
    ok(abs(r[0] - .43) < .02 and r[2] > r[1] * 5 and r[3] == .43 and 4.2 < r[4] < 4.6, "en el archivo, el rayo revienta a los 0,43 s, donde la animación lo espera", r)
    ok(9.9 < r[5] < 10.3, "el banco de voces parte en los esfuerzos: ya no trae la frase", r[5])
    r = pg.evaluate("()=>{const S=AudioBufferSourceNode.prototype,f=S.start,o=[];S.start=function(...a){if(a.length>2)o.push(a[1]);return f.apply(this,a)};return (async()=>{for(const i of [5,9,11,14])A.voice(i,480,1,.3,true);await new Promise(r=>setTimeout(r,80));S.start=f;return o})()}")
    ok(r == [0, 4, 6, 9], "y cada luchador conserva su esfuerzo de siempre", r)
    ok(sorted(x for x in pg.pedidos if x in EN_DISCO) == EN_DISCO, "cada dibujo y el paneo se bajaron una sola vez", pg.pedidos)
    # ---------- B161 · el elenco completo, el paneo, y qué pasa si algo no llega ----------
    ENTRA = "(async()=>{casaIr.click()})()"; HASTA = lambda t: f"vid.currentTime>={t}"
    p3 = nueva(); p3.wait_for_function(CARGADO); p3.evaluate(ENTRA); p3.wait_for_function(HASTA(11.4), timeout=24000)
    r = p3.evaluate("(()=>{const c=document.querySelector('video.clip3');return c&&[c.paused,c.classList.contains('ve'),Math.abs(c.currentTime-(vid.currentTime-vid.INI[3]/1000)),c.muted]})()"); ok(r and r[0] is False and r[1] and r[2] < .25 and r[3], "el paneo por la Alameda corre, a la par con la música", r)
    p3.evaluate("vid.pause()"); a = p3.evaluate("document.querySelector('video.clip3').paused"); p3.evaluate("vid.play()"); p3.wait_for_timeout(300); ok(a and p3.evaluate("!document.querySelector('video.clip3').paused"), "si se corta, el paneo se detiene, y sigue con lo demás")
    p3.wait_for_function(HASTA(18.3), timeout=20000); CORTA = """()=>{const e=stage.getBoundingClientRect(),s=skip.getBoundingClientRect(),n=[...document.querySelectorAll('#vid .franja b')].map(b=>{const R=document.createRange();R.selectNodeContents(b);const q=R.getBoundingClientRect();return [b.textContent,q.left>=e.left-1&&q.right<=e.right+1,!(q.left<s.right&&s.left<q.right&&q.top<s.bottom&&s.top<q.bottom)]});return n}"""
    r = p3.evaluate(CORTA); G = p3.evaluate("GRILLA.map(h=>h.nom)"); ok([q[0] for q in r] == G and all(q[1] and q[2] for q in r), "la presentación trae a TODOS los de la selección, y ningún nombre queda cortado ni bajo «Saltar intro»", r)
    p3.wait_for_function(HASTA(21.6), timeout=20000); r = p3.evaluate("(()=>{const e=stage.getBoundingClientRect();return [...document.querySelectorAll('#vid .junta img')].map(i=>{const q=i.getBoundingClientRect(),m=(q.left+q.right)/2;return [i.src.length>0&&i.naturalWidth>0,m>e.left&&m<e.right,q.top>e.top,Math.round((q.bottom-e.top)/e.height*540)]})})()")
    ok(len(r) == len(G) and all(q[0] and q[1] and q[2] and q[3] <= 541 for q in r), "y al final están todos juntos, de pie y dentro de la pantalla", r); p3.context.close()
    p3 = nueva(red=lambda p: p.route("**/alameda-01.mp4", lambda r: r.abort())); p3.wait_for_function(CARGADO); p3.evaluate(ENTRA); p3.wait_for_function(HASTA(12.6), timeout=24000)
    r = p3.evaluate("(()=>{const c=document.querySelector('#vid img.clip3');return [!!c&&c.naturalWidth===1920&&c.naturalHeight===1080,new DOMMatrix(getComputedStyle(c).transform).a,document.querySelectorAll('video').length]})()"); ok(r[0] and r[1] > 1.05 and r[2] == 0, "si el paneo no llega, la cámara avanza igual sobre la misma lámina", r); p3.context.close()
    p3 = nueva(red=lambda p: p.route("**/p-*.webp", lambda r: r.abort())); p3.wait_for_function(CARGADO); p3.evaluate(ENTRA); p3.wait_for_function("ended", timeout=26000); ok(p3.evaluate("playing===false") and 15.6 < p3.evaluate("A.ctx.currentTime-A.origin") < 18.8, "si no llegan los retratos, después del paneo viene la portada: nunca una pantalla detenida"); p3.context.close()

    # ---------- B164 · el agua: qué se ve, qué se oye, y qué pasa si el clip no llega ----------
    p3 = nueva(); p3.wait_for_function(CARGADO)
    p3.evaluate("()=>{window.O=[];const f=A.agua,g=A.gota,p=A.plop;A.agua=function(va){O.push(['agua',va==null?null:+va.toFixed(2),vid.currentTime]);return f.call(this,va)};A.plop=function(){O.push(['plop',performance.now()]);return p.call(this)};const s=vid.salpica;vid.salpica=c=>{const q=s(c);O.push(['salpica',performance.now(),c.children.length]);return q}}")
    p3.evaluate(ENTRA); p3.wait_for_function(HASTA(4), timeout=20000)
    r = p3.evaluate("(()=>{const c=document.querySelector('video.clip1');return c&&[c.paused,c.classList.contains('ve'),Math.abs(c.currentTime-(vid.currentTime-vid.INI[1]/1000)),c.muted,document.querySelectorAll('#vid img.clip1').length]})()"); ok(r and r[0] is False and r[1] and r[2] < .25 and r[3] and r[4] == 4, "el río corre a la par con la música, con su lámina debajo", r)
    p3.wait_for_function(HASTA(21.55), timeout=30000)
    r = p3.evaluate("""()=>new Promise(s=>{const o=[],e=stage.getBoundingClientRect(),z=e.height/540;const m=()=>{if(ended){s([o,O]);return;}const q=c=>{const n=document.querySelector(c);if(!n)return null;const r=n.getBoundingClientRect();return [+getComputedStyle(n).opacity,((r.left+r.right)/2-e.left)/z,(r.bottom-e.top)/z]};o.push([22.404-vid.currentTime,q('#vid .bola'),q('#vid img[src][style*="transform-origin: 101px"]'),q('#vid .penumbra')]);requestAnimationFrame(m)};m()})""")
    o, O = r; W = p3.evaluate("STAGE_W"); aire = [x for x in o if x[0] < .6]; alto = min(min(x[1][2] if x[1][0] > .5 else 999, x[2][2] if x[2][0] > .5 else 999) for x in aire)
    ok(all((x[1][0] > .5) + (x[2][0] > .5) == 1 for x in aire if x[0] > .03) and 165 < alto < 200 and all(abs(x[k][1] - W / 2) < 4 for x in aire for k in (1, 2)), "la última gota: salta del charco como burbuja y cae como gota, una sola a la vez, por el centro", [round(alto), aire[:1], aire[-1:]])
    ok(aire[-1][2][2] > 440 and .35 < aire[-1][3][0] <= .5, "y toca el suelo cuando termina la intro, con la calle ya oscurecida", aire[-1])
    p3.wait_for_function("title.classList.contains('ready')"); p3.wait_for_timeout(250); O = p3.evaluate("O"); q = [x[0] for x in O]
    ok(q.count("salpica") == q.count("plop") == 1 and next(x for x in O if x[0] == "salpica")[2] == 3 and O[0][0] == "agua" and 0 <= O[0][1] < .3, "revienta una sola vez, con su sonido; y el río empezó a oírse cuando empezó a verse", O)
    p3.wait_for_timeout(1200); ok(p3.evaluate("[salpica.children.length,still.src.split('/').pop()]") == [0, "portada-03.webp"], "el charco se escurre y queda la portada, con el mismo líquido entre los escombros"); p3.context.close()
    p3 = nueva(red=lambda p: p.route("**/agua-01.mp4", lambda r: r.abort())); p3.wait_for_function(CARGADO); p3.evaluate(ENTRA); r = []
    for t in (3, 5.9, 6.75, 7.3): p3.wait_for_function(HASTA(t), timeout=20000); r.append(p3.evaluate("[...document.querySelectorAll('#vid img.clip1')].map(c=>+(+getComputedStyle(c).opacity>.9)).join('')"))
    ok([max(i for i, c in enumerate(x) if c == "1") for x in r] == [0, 1, 2, 3], "si el clip no llega, la historia se cuenta con sus láminas: el río, se acerca, bebe y se convierte", r); p3.context.close()
    tarde = []; p3 = nueva(red=lambda p: p.route("**/agua-01.mp4", lambda r: tarde.append(r))); p3.wait_for_function("vid.lista"); p3.evaluate(ENTRA); p3.wait_for_function(HASTA(3), timeout=20000); a = p3.evaluate("document.querySelectorAll('video').length"); [r.continue_() for r in tarde]; JUNTO = "(()=>{const c=document.querySelector('video.clip1.ve');return !!c&&!c.paused&&Math.abs(c.currentTime-(vid.currentTime-vid.INI[1]/1000))<.25})()"
    try: p3.wait_for_function(JUNTO, timeout=2500); r = p3.evaluate("vid.currentTime")      # entra y se empareja: el arreglo de la hora corre cada 0,9 s
    except Exception: r = 99
    ok(a == 0 and r < 6.2, "y si llega tarde, entra y se empareja con la música", [a, r]); p3.context.close()

    # segunda apertura: otra vez la firma, y saltar la intro sigue siendo un toque
    pg.reload(); pg.wait_for_function(CARGADO); ok(pg.evaluate("!casa.hidden && !ended"), "en la segunda apertura aparece igual: es lo primero SIEMPRE")
    pg.keyboard.press("Enter"); pg.wait_for_function("playing"); pg.wait_for_timeout(750); pg.tap("#skip"); pg.wait_for_selector("#title.ready"); ok(pg.evaluate("ended&&A.live()"), "con el teclado también se entra, y SALTAR INTRO lleva a la portada"); pg.context.close()

    # quien es rapido no queda esperando: tocar, saltar y JUGAR de corrido abre el selector
    pg = nueva(); pg.wait_for_function(CARGADO); pg.evaluate("()=>{casaIr.click();toTitle();}"); pg.wait_for_selector("#title.ready"); pg.tap("#cta"); pg.wait_for_function("SEL.abierta", timeout=1500)
    ok(pg.evaluate("performance.now()-Casa.desde<2500"), "tocar, saltar y JUGAR de corrido funciona: la espera del doble toque es solo de la intro"); pg.context.close()

    # ---------- 5 · silencio elegido, senal mala y movimiento reducido ----------
    MUDO = "if(!localStorage.getItem('18z.sound'))localStorage.setItem('18z.sound','off')"
    pg = nueva(antes=MUDO); pg.wait_for_function("vid.lista"); r = pg.evaluate("[!casaSon.hidden,casaSon.innerText,Math.round(casaSon.getBoundingClientRect().height)]"); ok(r[0] and "Sonido apagado" in r[1] and r[2] >= 44, "a quien silenció el juego se le dice, y puede encenderlo ahí mismo", r)
    pg.tap("#casaIr"); pg.wait_for_function("playing"); pg.wait_for_timeout(300); ok(pg.evaluate("!A.on && !A.started && !SUENA.length"), "si no lo toca, la intro corre en silencio"); pg.context.close()
    pg = nueva(antes=MUDO); pg.wait_for_function("vid.lista"); pg.tap("#casaSon"); pg.wait_for_function("playing && A.live() && !!A.song"); ok(pg.evaluate("A.on && localStorage.getItem('18z.sound')==='on'"), "y si lo toca, entra con sonido"); pg.context.close()
    pg = nueva(red=lambda p: p.route("**/assets/intro/**", lambda r: r.fulfill(status=503, body=""))); pg.wait_for_function("!!A.trueno"); pg.tap("#casaIr"); pg.wait_for_selector("#title.ready", timeout=1500)
    r = pg.evaluate("()=>new Promise(s=>{const m=()=>{const a=logoWrap.getAnimations()[0];if(a?.currentTime>=430)s([casa.hidden?0:+getComputedStyle(casa).opacity,a.currentTime]);else requestAnimationFrame(m)};m()})")
    ok(r[0] < .1, "sin intro, el logo espera a que la firma se vaya: cuando pega, ya no hay nada delante", r)
    ok(pg.evaluate("casa.hidden||casa.classList.contains('sale')") and pg.evaluate("SUENA.some(s=>s[1]>4.2&&s[1]<4.6)"), "si la intro no llega se entra derecho a la portada, con su trueno"); pg.context.close()
    colgada = []; pg = nueva(red=lambda p: p.route("**/assets/intro/**", lambda r: colgada.append(r))); pg.wait_for_function("!!A.trueno"); pg.tap("#casaIr"); pg.wait_for_timeout(700); t = pg.inner_text("#casaTxt"); pg.wait_for_selector("#title.ready", timeout=4600)
    ok("Cargando" in t, "con mala señal avisa que carga, y a los cuatro segundos entra igual", t); [r.abort() for r in colgada]; pg.context.close()
    pg = nueva(antes="Object.defineProperty(navigator,'connection',{value:{saveData:true}})"); pg.wait_for_function("!!A.trueno"); pg.tap("#casaIr"); pg.wait_for_selector("#title.ready", timeout=1500)
    ok(not [x for x in pg.pedidos if x in EN_DISCO], "con ahorro de datos la intro ni se pide"); pg.context.close()
    pg = nueva(reduced_motion="reduce"); pg.wait_for_function("!!A.trueno"); ok(not [x for x in pg.pedidos if x in EN_DISCO] and pg.evaluate("[getComputedStyle(casa.querySelector('.llena')).opacity,getComputedStyle(casa.querySelector('.mar')).display,casa.getAnimations({subtree:true}).length]") == ["1", "none", 0], "con movimiento reducido la firma está completa y quieta")
    pg.tap("#casaIr"); pg.wait_for_selector("#title.ready", timeout=1500); r = pg.evaluate("SUENA.filter(s=>s[1]>4.2&&s[1]<4.6).map(s=>s[3])"); ok(len(r) == 1 and .4 <= r[0] < .54, "y al entrar el trueno suena de inmediato, sin intro", r); pg.context.close()

    # ---------- 6 · cuando NO va ----------
    pg = nueva(antes="localStorage.setItem('18z.viva.v1',JSON.stringify({v:1,hero:'lamon',via:'metro',lugar:'Metro',t:Date.now(),fin:null}))"); pg.wait_for_selector("#retomo:not([hidden])"); ok(pg.evaluate("getComputedStyle(casa).display==='none'"), "quien vuelve de un corte sigue derecho a su partida"); pg.context.close()
    pg = nueva(ir=U + "?niveles=1#elegir"); pg.wait_for_selector("#title.ready"); ok(pg.evaluate("getComputedStyle(casa).display==='none'"), "el selector de pruebas tampoco pasa por ella"); pg.context.close()
    ok(not fallos, "sin errores", fallos[:3]); b.close()
ayuda.resumen("test-casa")
