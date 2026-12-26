"""B138 · El primer minuto: la firma de Neuralia, un toque, la intro a 60 cuadros y el golpe del logo.

Pedido de Simón: «Al abrir debe aparecer el logo de Neuralia, y para avanzar a la intro hay que hacer tap, lo que debe activar el sonido automáticamente.
Optimiza la animación de intro a 60 fps y elimina la voz que dice el nombre del juego por un sonido acorde a la aparición del logo.» Lo que se vigila:
 1. la firma es lo PRIMERO en toda apertura, con los trazos exactos del repositorio de la marca y sin esperar a la red;
 2. UN toque enciende el sonido y echa a andar la intro, en menos de medio segundo; nadie más pide encender nada; quien silenció sigue en silencio;
 3. el video va a 60 cuadros parejos, ninguno repetido, entero en la memoria, y nada más se anima encima;
 4. la locución no existe; el golpe suena en el mismo instante en que el logo toca fondo; y si algo no llega, se entra igual.
"""
import hashlib, json, re, subprocess
from pathlib import Path
from playwright.sync_api import sync_playwright
import ayuda
from ayuda import ok

R = Path(ayuda.RAIZ); HTML = (R / "inicio.html").read_text(encoding="utf-8"); CSS = (R / "demo.css").read_text(encoding="utf-8")

# ---------- los archivos ----------
svg = re.search(r'<div id="casa">\n(<svg .*?</svg>)', HTML, re.S).group(1)
ok('viewBox="0 0 1138.83 244"' in svg and hashlib.sha256(re.sub(r"^<svg [^>]*>", "", svg).encode()).hexdigest() == "c8dd3fff6feae150356211a3eef4b55038afee43664ede7a46d56f6b3effe406",
   "los trazos y colores son los del archivo oficial (neuralia-marca · kit/1_logos/svg/neuralia_horizontal_con_bajada_color_sobre_oscuro.svg)")
TODO = HTML + CSS + (R / "demo.js").read_text(encoding="utf-8")
ok(not re.search(r"narrator|titleUntil|pendingTitle|announce|voces-51|TOCA PARA O", TODO), "de la voz que decía el nombre no queda nada en el código")
ok(not [p.name for p in list((R / "assets").iterdir()) + list((R / "herramientas").iterdir()) if p.name in ("voces.mp3", "voces-51.mp3", "titulo-51.wav", "locucion.py", "apertura.mp4", "intro.mp4", "intro.webm", "intro-anim.webp")], "ni en los archivos, ni los videos antiguos")
V = R / "assets/apertura-60.mp4"
d = json.loads(subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v", "-show_entries", "stream=codec_name,r_frame_rate,avg_frame_rate,nb_read_frames,duration,pix_fmt", "-of", "json", str(V)], capture_output=True, text=True, check=True).stdout)["streams"][0]
ok(d["codec_name"] == "h264" and d["pix_fmt"] == "yuv420p" and d["r_frame_rate"] == d["avg_frame_rate"] == "60/1" and abs(int(d["nb_read_frames"]) / 60 - 7.467) < .02, "la intro son 60 cuadros por segundo constantes, en 7,5 segundos", d)
h = [l.split(",")[-1].strip() for l in subprocess.run(["ffmpeg", "-v", "error", "-i", str(V), "-vf", "scale=240:-2,format=gray", "-f", "framemd5", "-"], capture_output=True, text=True, check=True).stdout.splitlines() if l and l[0] != "#"]
ok(sum(a == c for a, c in zip(h, h[1:])) == 0 and V.stat().st_size < 3_122_702, "ningún cuadro repetido, y pesa menos que la anterior", [len(h), V.stat().st_size])
ok((R / "assets/golpe.mp3").stat().st_size < 80_000 and (R / "assets/voces-58.mp3").stat().st_size < 230_000, "el golpe y el banco de esfuerzos son livianos")

SONIDO = """(()=>{const S=AudioBufferSourceNode.prototype,f=S.start;window.SUENA=[];S.start=function(...a){SUENA.push([performance.now(),this.buffer?+this.buffer.duration.toFixed(2):0,...a]);return f.apply(this,a);};
  window.VISTOS=[];const g=HTMLVideoElement.prototype.requestVideoFrameCallback;if(g)addEventListener('DOMContentLoaded',()=>{const m=(t,q)=>{VISTOS.push([q.presentedFrames,q.mediaTime]);g.call(document.getElementById('vid'),m);};g.call(document.getElementById('vid'),m);});})()"""

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox", "--autoplay-policy=document-user-activation-required"]); fallos = []; U = ayuda.servidor(casa=True)

    def nueva(ancho=844, alto=390, antes="", red=None, ir=U, **o):
        ctx = b.new_context(viewport={"width": ancho, "height": alto}, is_mobile=True, has_touch=True, service_workers="block", **o); ctx.add_init_script(SONIDO + ";" + antes)
        pg = ctx.new_page(); pg.set_default_timeout(12000); pg.pedidos = []; pg.on("request", lambda r: pg.pedidos.append(r.url.split("/")[-1])); pg.on("pageerror", lambda e: fallos.append(str(e)))
        if red: red(pg)
        pg.goto(ir); return pg
    CARGADO = "Casa.abierta && vid.readyState>=3 && !!A.hierro"

    # ---------- 1 · lo primero ----------
    pg = nueva(red=lambda p: p.route("**/assets/**", lambda r: r.abort())); pg.wait_for_timeout(900)
    r = pg.evaluate("""()=>{const c=$('casa').getBoundingClientRect(),s=$('casa').querySelector('svg'),q=s.getBoundingClientRect(),e=getComputedStyle($('casa')),g=getComputedStyle(s);
      return {tapa:[[5,5],[innerWidth-5,5],[innerWidth/2,innerHeight/2],[innerWidth-5,innerHeight-5]].every(([x,y])=>document.elementFromPoint(x,y).closest('#casa')),ancho:q.width/innerWidth,px:q.width,alto:q.height,cabe:q.left>=16&&q.right<=innerWidth-16&&q.top>16&&q.bottom<$('casaTxt').getBoundingClientRect().top,centro:Math.abs((q.left+q.right)/2-innerWidth/2),
        fondo:e.backgroundColor,plano:[e.boxShadow,e.backgroundImage,e.filter,g.filter,g.boxShadow].join(),ve:g.opacity,texto:$('casaTxt').innerText.trim(),trazos:s.querySelectorAll('path').length}}""")
    ok(r["tapa"] and r["fondo"] == "rgb(11, 18, 32)" and r["ve"] == "1" and r["trazos"] >= 9, "al abrir, la firma de Neuralia ocupa toda la pantalla, aunque de la red no llegue ni un dibujo", r)
    ok(.65 <= r["ancho"] <= .86 and r["px"] >= 260 and abs(r["px"] / r["alto"] - 1138.83 / 244) < .02 and r["cabe"] and r["centro"] < 1 and r["plano"] == "none,none,none,none,none", "mide lo que pide la guía, sin deformarse, con aire y sin efectos", r)
    ok(r["texto"] == "Toca para comenzar", "y dice qué hacer", r["texto"]); pg.context.close()
    an = re.findall(r"@keyframes casa\w+\{(.*?)\}\}", HTML); ok(len(an) == 2 and all(set(re.findall(r"([\w-]+):", x)) <= {"opacity", "transform"} for x in an), "solo se animan la opacidad y la posición, como pide la marca", an)
    pg = nueva(390, 844); pg.wait_for_timeout(800); r = pg.evaluate("[$('casa').querySelector('svg').getBoundingClientRect().width,$('casaTxt').innerText.trim(),!!document.elementFromPoint(195,420).closest('#casa')]")
    ok(r[0] >= 260 and "Gira el teléfono" in r[1] and r[2], "con el teléfono parado también se ve, y pide girarlo", r); pg.context.close()

    # ---------- 2 · un toque ----------
    pg = nueva(); pg.wait_for_function(CARGADO); pg.wait_for_timeout(600)
    r = pg.evaluate("[SUENA.length,A.started,A.live(),ended,playing,vid.src.slice(0,5),vid.buffered.length&&vid.buffered.end(0)>=vid.duration-.05]")
    ok(r == [0, False, False, False, False, "blob:", True], "mientras se mira la firma no suena nada, y la intro ya está entera en la memoria", r)
    pg.evaluate("""()=>{window.H={};const t0=()=>{const a=performance.now();const m=()=>{const t=performance.now()-a;if(H.corre==null&&playing&&vid.currentTime>0)H.corre=t;if(H.suena==null&&A.live()&&A.song&&A.master.gain.value>.05)H.suena=t;if(!enableAudio.hidden&&A.on&&t>60)H.aviso=t;if(!ended)requestAnimationFrame(m);};m();};$('casaIr').addEventListener('click',t0,{capture:true,once:true});}""")
    pg.evaluate("()=>{const f=HTMLMediaElement.prototype.play;let dentro=false;casaIr.addEventListener('click',()=>{dentro=true;},{capture:true});casaIr.addEventListener('click',()=>{H.mismo=!!H.pidio;dentro=false;});HTMLMediaElement.prototype.play=function(){if(dentro)H.pidio=true;return f.call(this);};}")
    pg.tap("#casaIr"); pg.wait_for_timeout(60); pg.touchscreen.tap(400, 200)      # el segundo de un doble toque nervioso
    pg.wait_for_timeout(900); r = pg.evaluate("[H,ended,casa.hidden,A.on]")
    ok(r[0].get("corre", 9e9) < 500 and r[0].get("suena", 9e9) < 500, "un solo toque: en menos de medio segundo corre la intro y suena la música", r[0])
    ok(r[0].get("mismo") is True, "el video se pide dentro del mismo toque: un iPhone en ahorro de batería no lo deja después", r[0])
    ok(r[1:] == [False, True, True] and "aviso" not in r[0], "sin un segundo aviso para el sonido, y un doble toque no se salta la intro", r)
    r = pg.evaluate("document.getAnimations().filter(a=>a.playState==='running').map(a=>(a.effect.target.id||a.effect.target.className?.baseVal||a.effect.target.className||a.effect.target.tagName)+a.animationName+(a.effect.pseudoElement||''))")
    ok(set(r) <= {"prologolocate"}, "mientras corre, encima del video no se anima nada más que el rótulo del lugar", r)

    # ---------- 3 y 4 · la reproduccion y el golpe ----------
    pg.evaluate("vid.addEventListener('ended',()=>{const q=vid.getVideoPlaybackQuality();H.cuadros=[q.totalVideoFrames,q.droppedVideoFrames,VISTOS.length,VISTOS.at(-1)?.[0]];},{once:true,capture:true})")
    pg.wait_for_function("title.classList.contains('ready')", timeout=12000); pg.wait_for_function("logoWrap.getAnimations()[0]?.startTime!=null"); pg.wait_for_timeout(300)
    r = pg.evaluate("""()=>{const a=logoWrap.getAnimations()[0],g=SUENA.filter(s=>s[1]>2.9&&s[1]<3.2);return {n:g.length,llama:g[0]?.[0],desde:g[0]?.[3],lat:(A.ctx.baseLatency||0)+(A.ctx.outputLatency||0),parte:a?.startTime,dura:a?.effect.getTiming().duration,nombre:a?.animationName}}""")
    q = pg.evaluate("H.cuadros"); ok(q and q[0] >= 430 and q[1] <= q[0] * .05, "al reproducirla se pierde menos del 5 % de los cuadros", q)
    TOPE = float(re.search(r"([\d.]+)%\{transform:scale\(\.96\)", CSS).group(1)) / 100
    toca = r["parte"] + r["dura"] * TOPE; suena = r["llama"] + (430 - r["desde"] * 1000) + min(.12, r["lat"]) * 1000
    ok(r["n"] == 1 and r["nombre"] == "stamp" and abs(toca - suena) < 60, "el golpe suena una vez, a menos de 60 ms de que el logo toque fondo", [round(toca - suena, 1), r])
    r = pg.evaluate("""async()=>{const b=A.hierro,d=b.getChannelData(0),sr=b.sampleRate,rms=(a,c)=>{let s=0;for(let i=a*sr|0;i<c*sr;i++)s+=d[i]*d[i];return Math.sqrt(s/((c-a)*sr))};let k=0;for(let i=0;i<d.length;i++)if(Math.abs(d[i])>.4){k=i/sr;break;}const v=await A.buffer('voces');return [k,rms(.36,.42),rms(.43,.49),A.PEGA,b.duration,v.duration]}""")
    ok(abs(r[0] - .43) < .02 and r[2] > r[1] * 5 and r[3] == .43 and 2.5 < r[4] < 3.3, "en el archivo, el fierro pega a los 0,43 s, donde la animación lo espera", r)
    ok(9.9 < r[5] < 10.3, "el banco de voces parte en los esfuerzos: ya no trae la frase", r[5])
    r = pg.evaluate("()=>{const S=AudioBufferSourceNode.prototype,f=S.start,o=[];S.start=function(...a){if(a.length>2)o.push(a[1]);return f.apply(this,a)};return (async()=>{for(const i of [5,9,11,14])A.voice(i,480,1,.3,true);await new Promise(r=>setTimeout(r,80));S.start=f;return o})()}")
    ok(r == [0, 4, 6, 9], "y cada luchador conserva su esfuerzo de siempre", r)
    ok([x for x in pg.pedidos if "apertura" in x or "intro" in x and x.endswith("mp4")] == ["apertura-60.mp4"], "el video se bajó una sola vez", pg.pedidos)
    # segunda apertura: otra vez la firma, y saltar la intro sigue siendo un toque
    pg.reload(); pg.wait_for_function(CARGADO); ok(pg.evaluate("!casa.hidden && !ended"), "en la segunda apertura aparece igual: es lo primero SIEMPRE")
    pg.keyboard.press("Enter"); pg.wait_for_function("playing"); pg.wait_for_timeout(750); pg.tap("#skip"); pg.wait_for_selector("#title.ready"); ok(pg.evaluate("ended&&A.live()"), "con el teclado también se entra, y SALTAR INTRO lleva a la portada"); pg.context.close()

    # quien es rapido no queda esperando: tocar, saltar y JUGAR de corrido abre el selector
    pg = nueva(); pg.wait_for_function(CARGADO); pg.evaluate("()=>{casaIr.click();toTitle();}"); pg.wait_for_selector("#title.ready"); pg.tap("#cta"); pg.wait_for_function("SEL.abierta", timeout=1500)
    ok(pg.evaluate("performance.now()-Casa.desde<2500"), "tocar, saltar y JUGAR de corrido funciona: la espera del doble toque es solo de la intro"); pg.context.close()

    # ---------- 5 · silencio elegido, senal mala y movimiento reducido ----------
    MUDO = "if(!localStorage.getItem('18z.sound'))localStorage.setItem('18z.sound','off')"
    pg = nueva(antes=MUDO); pg.wait_for_function("vid.readyState>=3"); r = pg.evaluate("[!casaSon.hidden,casaSon.innerText,Math.round(casaSon.getBoundingClientRect().height)]"); ok(r[0] and "Sonido apagado" in r[1] and r[2] >= 44, "a quien silenció el juego se le dice, y puede encenderlo ahí mismo", r)
    pg.tap("#casaIr"); pg.wait_for_function("playing"); pg.wait_for_timeout(300); ok(pg.evaluate("!A.on && !A.started && !SUENA.length"), "si no lo toca, la intro corre en silencio"); pg.context.close()
    pg = nueva(antes=MUDO); pg.wait_for_function("vid.readyState>=3"); pg.tap("#casaSon"); pg.wait_for_function("playing && A.live() && !!A.song"); ok(pg.evaluate("A.on && localStorage.getItem('18z.sound')==='on'"), "y si lo toca, entra con sonido"); pg.context.close()
    pg = nueva(red=lambda p: p.route("**/apertura-60.mp4", lambda r: r.fulfill(status=503, body=""))); pg.wait_for_function("!!A.hierro"); pg.tap("#casaIr"); pg.wait_for_selector("#title.ready", timeout=1500); pg.wait_for_timeout(150)
    ok(pg.evaluate("casa.hidden||casa.classList.contains('sale')") and pg.evaluate("SUENA.some(s=>s[1]>2.9&&s[1]<3.2)"), "si el video falla se entra derecho a la portada, con su golpe"); pg.context.close()
    colgada = []; pg = nueva(red=lambda p: p.route("**/apertura-60.mp4", colgada.append)); pg.wait_for_function("!!A.hierro"); pg.tap("#casaIr"); pg.wait_for_timeout(700); t = pg.inner_text("#casaTxt"); pg.wait_for_selector("#title.ready", timeout=4600)
    ok("Cargando" in t, "con mala señal avisa que carga, y a los cuatro segundos entra igual", t); colgada[0].abort(); pg.context.close()
    pg = nueva(antes="Object.defineProperty(navigator,'connection',{value:{saveData:true}})"); pg.wait_for_function("!!A.hierro"); pg.tap("#casaIr"); pg.wait_for_selector("#title.ready", timeout=1500)
    ok(not [x for x in pg.pedidos if "apertura" in x], "con ahorro de datos el video ni se pide"); pg.context.close()
    pg = nueva(reduced_motion="reduce"); pg.wait_for_function("!!A.hierro"); ok(not [x for x in pg.pedidos if "apertura" in x] and pg.evaluate("getComputedStyle(casa.querySelector('svg')).opacity") == "1", "con movimiento reducido la firma está completa y quieta")
    pg.tap("#casaIr"); pg.wait_for_selector("#title.ready", timeout=1500); r = pg.evaluate("SUENA.filter(s=>s[1]>2.9&&s[1]<3.2).map(s=>s[3])"); ok(len(r) == 1 and .4 <= r[0] < .54, "y al entrar el golpe suena de inmediato, sin intro", r); pg.context.close()

    # ---------- 6 · cuando NO va ----------
    pg = nueva(antes="localStorage.setItem('18z.viva.v1',JSON.stringify({v:1,hero:'lamon',via:'metro',lugar:'Metro',t:Date.now(),fin:null}))"); pg.wait_for_selector("#retomo:not([hidden])"); ok(pg.evaluate("getComputedStyle(casa).display==='none'"), "quien vuelve de un corte sigue derecho a su partida"); pg.context.close()
    pg = nueva(ir=U + "?niveles=1#elegir"); pg.wait_for_selector("#title.ready"); ok(pg.evaluate("getComputedStyle(casa).display==='none'"), "el selector de pruebas tampoco pasa por ella"); pg.context.close()
    ok(not fallos, "sin errores", fallos[:3]); b.close()
ayuda.resumen("test-casa")
