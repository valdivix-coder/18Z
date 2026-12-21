"""E04 · El Emperador y su relevo al 50 %.

 · 600 de salud; ciclo de 480 pasos: 54 aviso, 36 carga, 144 exposicion, 246 reagrupacion; dos agentes maximo;
 · fuera de la exposicion entra un cuarto del daño redondeado, minimo uno;
 · al cruzar 300 (301-1, 301-46, dos daños a la vez) se fija en 300, se limpia TODO, hay UN relevo, UN corazon de 30
   y ninguna victoria; en el dialogo nadie puede dañar;
 · verlo, omitirlo o tocar dos veces deja el mismo estado; perder una vida o recargar vuelve al control previo entero;
 · la carga se lee y se evita (carril o salto), y no se junta con el golpe de un agente; se puede ganar jugando.
Frases inventadas, rotuladas como satira de ficcion. No hay telefono ni persona aqui: es un navegador de escritorio.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
import ayuda
from ayuda import ok

R = Path(ayuda.RAIZ)
INY = (R / "demo.js").read_text().replace("  return {open,prepare", "window.probe=f=>eval(f);return {open,prepare")

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox"])
    ctx = b.new_context(viewport={"width": 844, "height": 390}, is_mobile=True, has_touch=True)
    pg = ctx.new_page(); pg.set_default_timeout(12000)
    fallos = []; pg.on("pageerror", lambda e: fallos.append(str(e)))
    pg.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript", body=INY))
    pg.goto(ayuda.servidor()); pg.tap("#skip"); pg.wait_for_selector("#title.ready")
    run = lambda js: pg.evaluate("s=>probe(s)", "(()=>{cancelAnimationFrame(frame);" + js + "})()")

    def abrir(h="pedrito", asis=False, pelea=True):
        pg.evaluate("""async h=>{if(probe('mode')!=='off')probe('exit()');
          Fonda.save(h,{version:1,id:h,hp:100,lives:3,kills:14,score:1000,elapsed:1,best:0,assist:false,index:4,consumos:['corazon','arma'],mesas:{}});
          await Arena.open(GRILLA.find(x=>x.id===h),'fonda');window.__w=[];if(!window.__cut){window.__cut=Firma.cut;Firma.cut=function(...a){window.__w.push(a[0]);return window.__cut.apply(this,a)}}}""", h)
        run("assisted=%s;" % str(asis).lower())
        if pelea:
            run("p.hp=100;press('right');for(let i=0;i<900&&!route.duelo;i++)tick();release('right');")

    # ---------- 1 · reglas puras ----------
    f = pg.evaluate("(()=>{const c={},s=[];for(let t=0;t<480;t++){const f=Jefes.fase(t);c[f]=(c[f]||0)+1;if(s[s.length-1]!==f)s.push(f);}return [c,s,Jefes.fase(480)];})()")
    ok(f == [{"aviso": 54, "carga": 36, "expuesto": 144, "regrupo": 246}, ["aviso", "carga", "expuesto", "regrupo"], "aviso"],
       "el ciclo son 480 pasos: 54 de aviso, 36 de carga, 144 expuesto y 246 de reagrupacion, en ese orden", f)
    g = pg.evaluate("[[600,18,true],[600,18,false],[600,1,false],[600,2,false],[600,46,false],[301,1,true],[301,46,true],[302,1,true],[301,1,false],[300,50,true]].map(a=>{const r=Jefes.golpe(...a);return [r.real,r.hp,r.relevo]})")
    ok(g == [[18, 582, False], [5, 595, False], [1, 599, False], [1, 599, False], [12, 588, False], [1, 300, True], [46, 300, True], [1, 301, False], [1, 300, True], [50, 300, False]],
       "expuesto entra todo; fuera, un cuarto redondeado con minimo uno; nunca baja de 300 y el relevo se dispara una vez", g)

    # ---------- 2 · la entrada ----------
    abrir()
    e = run("const j=foes[0];return [route.locked,foes.length,j.jefe,j.hp,route.duelo.fase,Math.round(route.cam),Jefes.fase(route.duelo.t)];")
    ok(e == [True, 1, "emperador", 600, "pelea", 6040, "regrupo"], "al acercarse a la grieta entra UN jefe con 600, sin golpear de inmediato y con la camara quieta", e)
    pg.evaluate("probe('guidance()')")
    ok("HASTA AQUÍ LLEGÓ LA FIESTA" in pg.inner_text("#coach"), "entra gritando «¡Hasta aquí llegó la fiesta!»", pg.inner_text("#coach"))
    ok(run("p.x=foes[0].x-60;p.y=foes[0].y;return canGrab()") is None, "no se le puede agarrar ni lanzar")

    # ---------- 3 · la carga ----------
    AL = "const j=foes[0];foes=[j];reserve=[];Object.assign(p,{hp:100,inv:0,hurt:0,jump:0,height:0,dodge:0,recover:0,cool:0,attack:0});j.x=600;j.y=421;p.x=400;p.y=421;route.duelo.t=0;"
    r = run(AL + "const a=[];for(let i=0;i<54;i++)tick();a.push(p.hp,j.x);for(let i=0;i<42;i++)tick();a.push(p.hp,Jefes.fase(route.duelo.t),j.x<600);return a;")
    ok(r == [100, 600, 84, "expuesto", True], "54 pasos quieto avisando; en los 36 de carga pega 16 una sola vez", r)
    r = run(AL + "for(let i=0;i<30;i++)tick();p.y=460;for(let i=0;i<70;i++)tick();return [p.hp,Math.round(j.y)];")
    ok(r == [100, 421], "cambiar de carril la evita: carril y direccion quedaron fijos al avisar", r)
    r = run(AL + "p.y=451;for(let i=0;i<96;i++)tick();return p.hp;")
    ok(r == 100, "la franja es la del jefe, no te persigue: en el carril de al lado no pega", r)
    r = run(AL + "for(let i=0;i<60;i++)tick();press('jump');release('jump');for(let i=0;i<30;i++)tick();return p.hp;")
    ok(r == 100, "saltarla tambien la evita", r)
    r = run(AL + "foes.push({x:p.x-70,y:421,hp:36,face:1,agente:true,runner:false,heavy:false,guard:false,cool:0,wind:.2,hurt:0,stride:0,attack:0,dash:0,warn:0,rest:0,push:0});p.y=421;let m=0;for(let i=0;i<54;i++){tick();m=Math.max(m,foes[1].wind);}return [m,p.hp];")
    ok(r[1] == 100 and r[0] < .2, "mientras avisa, ningun agente prepara un golpe: un solo peligro a la vez", r)
    r = run(AL + "route.duelo.t=90;const x=j.x;let m=100;for(let i=0;i<144;i++){tick();m=Math.min(m,p.hp);}return [m,j.x===x,Jefes.fase(route.duelo.t)];")
    ok(r == [100, True, "regrupo"], "expuesto esta quieto y no pega durante 144 pasos", r)
    r = run(AL + "route.duelo.t=100;const s=route.duelo.t;pause();const u=route.duelo.t;resume();cancelAnimationFrame(frame);return [s===u];")
    ok(r == [True], "la pausa no gasta su ciclo")

    # ---------- 4 · agentes: dos como maximo, sin puntos que cosechar ----------
    r = run(AL + "p.inv=1e9;route.duelo.t=234;let m=0,t=0;for(let i=0;i<480*3;i++){tick();m=Math.max(m,foes.filter(e=>e.agente).length);t=Math.max(t,foes.length);}return [m,t,reserve.length];")
    ok(r == [2, 3, 0], "en tres ciclos nunca hay mas de dos agentes ni de tres rivales, ni cola escondida", r)
    r = run("const k=kills,s=score,a=foes.find(e=>e.agente);damage(a,99,1,'hit');return [a.hp<=0,kills-k,score-s];")
    ok(r == [True, 0, 0], "los agentes caen, pero no suman bajas ni puntos: no se cosechan", r)

    # ---------- 5 · todo daño pasa por la misma regla ----------
    for nom, js in (("puño y patada", "damage(j,20,1,'hit')"), ("terremoto", "p.eq=Equipo.nuevo('terremoto');p.x=j.x-80;p.face=1;pulsoEquipo();p.eq=null"),
                    ("bazuca", "estallar({x:j.x,y:j.y,dir:1})"), ("especial", "damage(j,48,1,'power')")):
        a = run(AL + "freeze=0;route.duelo.t=100;j.hp=600;%s;const x=600-j.hp;route.duelo.t=300;j.hp=600;p.x=400;%s;return [x,600-j.hp];" % (js, js))
        ok(a[0] > 0 and a[1] == max(1, int(a[0] / 4 + .5)), nom + ": entero expuesto, un cuarto fuera", a)

    # ---------- 6 · el relevo ----------
    SUCIO = AL + "freeze=0;route.duelo.t=100;j.hp=301;foes.push({x:300,y:421,hp:36,face:1,agente:true,cool:0,wind:.1,hurt:0,stride:0,attack:0,dash:0,warn:0,rest:0,push:0});reserve=[{role:'agente',edge:1,at:steps+5,y:396}];proy=[{tipo:'bazuca',x:300,y:421,x0:300,dir:1,edad:0,alc:440,vel:9}];"
    for nom, golpes in (("301 menos 1", "damage(j,1,1,'hit')"), ("301 menos 46", "damage(j,46,1,'item')"), ("dos daños simultaneos", "damage(j,30,1,'hit');damage(j,48,1,'power')")):
        abrir()
        r = run("let n=0;const o=A.fx;A.fx=function(k,x){if(k==='thunder')n++;return o.call(A,k,x)};" + SUCIO + golpes + ";const hp=j.hp;freeze=0;tick();A.fx=o;return [hp,mode,route.duelo.fase,foes.length,reserve.length,proy.length,expl.length,p.hp,n];")
        ok(r == [300, "escena", "relevo", 0, 0, 0, 0, 100, 1], nom + ": queda en 300, UN relevo, sin agentes, ataques, reservas ni proyectiles", r)
        r = pg.evaluate("[$('result').textContent,$('stats').textContent,$('omitir').hidden,$('share').hidden,window.__w.length]")
        ok(r == ["LA VIEJA LUCÍA", "«¡Milico penca! ¡Pa’ la casa, al tiro!»", False, True, 0], nom + ": habla Lucia, se puede omitir y no hay victoria ni postal", r)
    r = run("const h=p.hp;for(let i=0;i<200;i++)if(active())tick();hurtPlayer;return [p.hp===h,mode];")
    ok(r == [True, "escena"], "en el dialogo el juego esta detenido: nadie puede dañar", r)
    ok("SÁTIRA DE FICCIÓN" in pg.evaluate("getComputedStyle(document.querySelector('#report small'),'::before').content"), "la escena se rotula como satira de ficcion")

    EST = "return [mode,route.duelo.fase,route.locked,foes.length,reserve.length,proy.length,p.hp,Math.round(p.x),p.y,p.attack,score,kills,via.recogidas(route).map(i=>i.id).join(),$('omitir').hidden,report.classList.contains('escena')];"
    pg.tap("#retry")
    ok(pg.inner_text("#stats") == "«Sí, mi amorcito».", "responde el Emperador", pg.inner_text("#stats"))
    pg.tap("#retry"); entera = run(EST)
    ok(entera == ["fight", "hecho", False, 0, 0, 0, 100, 250, 421, 0, 1000, 14, "corazon-relevo", True, False], "al terminar se vuelve a jugar, sin jefe y con UN corazon", entera)
    for nom, cierre in (("omitir al inicio", "$('omitir').click()"), ("omitir a mitad", "$('retry').click();$('omitir').click()"), ("doble toque", "$('omitir').click();$('omitir').click();cierraRelevo()"), ("tecla Escape", "document.dispatchEvent(new KeyboardEvent('keydown',{key:'Escape',bubbles:true}))")):
        abrir(); run(SUCIO + "damage(j,46,1,'hit');freeze=0;tick();")
        run(cierre + ";cancelAnimationFrame(frame);")
        r = run(EST)
        ok(r == entera, nom + ": exactamente el mismo estado que verla entera", r)
    r = run("p.hp=50;p.inv=0;press('right');let n=0;for(let i=0;i<900&&!route.tomadas.has('corazon-relevo');i++)tick();release('right');const h=p.hp;for(let i=0;i<30;i++)tick();return [h,p.hp,via.recogidas(route).length];")
    ok(r == [80, 80, 0], "el corazon suma 30 una sola vez", r)
    r = run("press('right');for(let i=0;i<900&&mode==='fight';i++)tick();return [mode,$('result').textContent,$('share').hidden,score,window.__w.filter(x=>x==='win').length];")
    ok(r == ["result", "FIN DE LA PRUEBA", True, 1000, 0], "y la grieta detiene la prueba: ninguna victoria, ni bono, ni postal", r)

    # ---------- 7 · recargar o perder una vida: el control previo, entero ----------
    pg.reload(); pg.wait_for_selector("#title.ready")
    pg.evaluate("Arena.open(GRILLA.find(x=>x.id==='pedrito'),'fonda')"); pg.wait_for_function("Arena.state.mode==='fight'")
    r = run("const s=[route.safe.index,p.hp,!!route.duelo];press('right');for(let i=0;i<900&&!route.duelo;i++)tick();release('right');return [...s,foes[0].hp,route.duelo.fase];")
    ok(r == [4, 100, False, 600, "pelea"], "tras recargar se vuelve al control de la grieta y el jefe esta entero", r)
    r = run("foes[0].hp=420;p.hp=5;p.inv=0;hurtPlayer({face:1},16);freeze=0;tick();return [mode,route.safe.lives];")
    ok(r == ["life", 2], "caer cuesta una vida", r)
    pg.tap("#retry")
    r = run("const s=[!!route.duelo,p.hp];press('right');for(let i=0;i<900&&!route.duelo;i++)tick();release('right');return [...s,foes[0].hp];")
    ok(r == [False, 100, 600], "y el duelo empieza de nuevo, con el jefe en 600", r)

    # ---------- 8 · se puede ganar jugando, con los dos jugables que lo enfrentan ----------
    BOT = r"""const su=()=>{for(const k of ['left','right','up','down'])release(k);};let n=0;
      while(mode==='fight'&&n++<9000){
        su();const j=foes.find(e=>e.jefe),f=Jefes.fase(route.duelo.t),a=foes.find(e=>e.agente&&Math.abs(e.x-p.x)<110&&close(e,p));
        if((f==='aviso'||f==='carga')&&Math.abs(p.y-route.duelo.y)<34)press(route.duelo.y>424?'up':'down');
        else if(f==='expuesto'&&j){const ax=j.x-p.x,ay=j.y-p.y;if(Math.abs(ax)>95)press(ax>0?'right':'left');if(Math.abs(ay)>14)press(ay>0?'down':'up');if(Math.abs(ax)<=110&&Math.abs(ay)<30){if((ax>0?1:-1)!==p.face)press(ax>0?'right':'left');else if(n%4===0){press('hit');release('hit');}}}
        else if(a&&n%6===0){p.face=Math.sign(a.x-p.x)||1;press('kick');release('kick');}
        tick();}
      su();return [mode,p.hp>0,Math.round(n/60)];"""
    for h in ("pedrito", "lamon"):
        abrir(h); r = run(BOT)
        ok(r[0] == "escena" and r[1] and 8 < r[2] < 90, h + ": un guion que esquiva y castiga llega al relevo, ni al instante ni eterno", r)
    abrir("pedrito", asis=True); r = run(BOT)
    ok(r[0] == "escena", "con asistencia tambien", r)
    abrir("eltono", pelea=False)
    r = run("p.inv=1e9;route.cam=6040;p.x=700;let j=0;for(let i=0;i<400&&mode==='fight';i++){tick();j+=foes.length;}return [mode,j,!!route.duelo];")
    ok(r == ["result", 0, False], "El Toño sigue sin jefe: su final alternativo no cambia", r)

    # ---------- 9 · se ve ----------
    abrir()
    h = run("const c=(f)=>{f();draw();const d=ctx.canvas.toDataURL();return d.length+d.slice(5000,5200);};const j=foes[0];const a=new Set([5,60,100,300].map(t=>c(()=>{route.duelo.t=t})));return a.size;")
    ok(h == 4, "aviso, carga, exposicion y reagrupacion se dibujan distintos", h)
    ok(not fallos, "sin errores de pagina", fallos[:3])
    b.close()

ayuda.resumen("test-jefe")
