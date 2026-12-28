"""E05 · La Vieja Lucia: al omitir el dialogo, solo ella ataca.

 · el primer paso jugable es IDENTICO al ver la escena, omitirla al inicio, a la mitad, al final o con doble toque:
   mismo estado, salud y audio, sin Emperador, sin agentes y sin eventos residuales;
 · 850 de salud; ronda sacos, seguidoras, fuego; bajo 340 la ronda siguiente invierte sacos y fuego (341 / 339);
 · tres sacos con sombra, hasta dos seguidoras, fuego con 66 pasos de aviso y 132 de recuperacion;
 · en TODO aviso queda un carril libre y da tiempo de llegar, tambien con asistencia y tras una pausa;
 · vencerla lleva a la victoria (E06; el cierre se mide en test-final). No hay telefono ni persona aqui: es un navegador de escritorio.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
import ayuda
from ayuda import ok

INY = (Path(ayuda.RAIZ) / "demo.js").read_text().replace("  return {open,prepare", "window.probe=f=>eval(f);return {open,prepare")

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox"])
    pg = b.new_context(viewport={"width": 844, "height": 390}, is_mobile=True, has_touch=True).new_page(); pg.set_default_timeout(12000)
    fallos = []; pg.on("pageerror", lambda e: fallos.append(str(e)))
    pg.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript", body=INY))
    pg.goto(ayuda.servidor(abiertas=True)); pg.tap("#casaIr"); pg.tap("#skip"); pg.wait_for_selector("#title.ready")
    run = lambda js: pg.evaluate("s=>probe(s)", "(()=>{cancelAnimationFrame(frame);" + js + "})()")

    def relevo(h="pedrito", asis=False):
        pg.evaluate("""async h=>{if(probe('mode')!=='off')probe('exit()');
          Fonda.save(h,{version:1,id:h,hp:100,lives:3,kills:14,score:1000,elapsed:1,best:0,assist:false,index:4,consumos:['corazon','arma'],mesas:{}});
          await Arena.open(GRILLA.find(x=>x.id===h),'fonda');}""", h)
        # llega al relevo con todo lo que podria quedar pegado: agentes, reserva, proyectiles y una carga a medias
        run("reset();mode='fight';$('assist').checked=%s;assisted=%s;p.hp=100;press('right');for(let i=0;i<900&&!route.duelo;i++)tick();release('right');route.duelo.t=40;"
            "foes.push({x:300,y:421,hp:36,face:1,agente:true,cool:0,wind:.1,hurt:0,stride:0,attack:0,dash:0,warn:0,rest:0,push:0});reserve=[{role:'agente',edge:1,at:steps+90,y:396}];"
            "proy=[{tipo:'bazuca',x:300,y:421,x0:300,dir:1,edad:0,alc:440,vel:9}];p.hp=72;foes[0].hp=301;golpeJefe(foes[0],99,1,'hit');freeze=0;tick();" % (str(asis).lower(), str(asis).lower()))

    # ---------- 1 · el primer paso jugable es el mismo por cualquier camino ----------
    FOTO = """cancelAnimationFrame(frame);const s0=steps;tick();const d={...route.duelo};d.grito-=steps;
      const uno=[mode,d,foes.map(e=>({...e})),reserve.length,proy.length,expl.length,cards.length,{...p,inv:Math.round(p.inv*100)},route.locked,score,kills,A.paused,A.cue,keys.size,bursts.length,$('omitir').hidden,report.hidden];
      for(let i=0;i<700;i++){p.inv=9;tick();}
      return JSON.stringify([uno,foes.filter(e=>e.jefe==='emperador').length,foes.filter(e=>e.agente&&!e.dama).length]);"""
    CAMINOS = {"verla entera": "$('retry').click();$('retry').click()", "omitir al inicio": "$('omitir').click()", "omitir a la mitad": "$('retry').click();$('omitir').click()",
               "omitir al final": "$('retry').click();$('omitir').click();cierraRelevo()", "doble toque": "$('omitir').click();$('omitir').click()", "doble toque en SIGUE": "$('retry').click();$('retry').click();$('retry').click()"}
    fotos = {}
    for n, js in CAMINOS.items():
        relevo(); fotos[n] = run(js + ";" + FOTO)
    import json
    una = json.loads(fotos["verla entera"])
    ok(una[0][0] == "fight" and una[0][2][0]["jefe"] == "lucia" and una[0][2][0]["hp"] == 850 and len(una[0][2]) == 1 and una[0][7]["hp"] == 72,
       "al volver a jugar hay UN rival: Lucia con 850; quien juega conserva su salud", [una[0][0], una[0][2], una[0][7]["hp"]])
    for n in list(CAMINOS)[1:]:
        ok(fotos[n] == fotos["verla entera"], n + ": mismo estado, salud y audio en el primer paso jugable", [fotos[n][:300], fotos["verla entera"][:300]])
    ok(una[1:] == [0, 0], "en los 700 pasos siguientes no aparece ni el Emperador ni un agente suyo", una[1:])

    relevo()
    r = run("$('omitir').click();cancelAnimationFrame(frame);p.inv=1e9;for(let i=0;i<200;i++)tick();foes[0].hp=700;const t=route.duelo.t;cierraRelevo();$('omitir').click();return [foes[0].hp,route.duelo.t===t,mode];")
    ok(r == [700, True, "fight"], "un cierre tardio no reinicia el duelo ni devuelve salud a la jefa", r)

    # ---------- 2 · la ronda ----------
    relevo(); run("$('omitir').click();cancelAnimationFrame(frame);")
    r = run("const D=route.duelo,a=[];p.inv=1e9;let u='';for(let i=0;i<90+486;i++){const m=Jefes.momento(D);if(m!==u){a.push([m,0]);u=m;}a[a.length-1][1]++;tick();}return a;")
    ok(r == [["entra", 90], ["sacos", 162], ["seguidoras", 90], ["aire", 66], ["fuego", 36], ["recupera", 132]], "entra, sacos, seguidoras y fuego: 66 pasos de aviso y 132 de recuperacion", r)
    r = pg.evaluate("[850,341,340,339,1].map(h=>Jefes.ordenDe(h).join())")
    ok(r == ["sacos,seguidoras,fuego"] * 3 + ["fuego,seguidoras,sacos"] * 2, "bajo 340 se invierten sacos y fuego; a 341 y 340 todavia no", r)
    r = run("""const D=route.duelo;p.inv=1e9;const ronda=h=>{D.i=2;D.t=Jefes.DURA.fuego-1;D.orden=['sacos','seguidoras','fuego'];foes.find(e=>e.jefe).hp=h;foes=foes.filter(e=>e.jefe);reserve=[];tick();const a=[];for(let i=0;i<3;i++){a.push(D.orden[D.i]);const k=D.i;while(D.i===k&&D.orden)tick();}return a.join();};
      const a=ronda(341),b=ronda(339);D.i=0;D.t=30;D.orden=['sacos','seguidoras','fuego'];foes.find(e=>e.jefe).hp=341;golpeJefe(foes.find(e=>e.jefe),50,1,'hit');freeze=0;tick();return [a,b,D.orden.join()];""")
    ok(r == ["sacos,seguidoras,fuego", "fuego,seguidoras,sacos", "sacos,seguidoras,fuego"], "en el juego, 341 y 339 dan los dos patrones, y nunca cambia a mitad de un ataque", r)
    r = run("const D=route.duelo,j=foes.find(e=>e.jefe);p.inv=1e9;D.i=0;D.t=30;D.orden=['sacos','seguidoras','fuego'];j.hp=341;golpeJefe(j,50,1,'hit');freeze=0;const dicho=D.dicho.txt,a=['sacos'];while(a.length<4){const k=D.i;while(D.i===k)tick();a.push(D.orden[D.i]);}return [dicho,a.join()];")
    ok(r == ["−50", "sacos,seguidoras,fuego,fuego"], "bajar de 340 a mitad de ronda la deja terminar; la siguiente ya empieza por fuego. El daño le entra entero", r)
    r = run("const D=route.duelo;p.inv=1e9;foes=foes.filter(e=>e.jefe);let m=0,t=0;for(let i=0;i<486*4;i++){tick();m=Math.max(m,foes.filter(e=>e.dama).length);t=Math.max(t,foes.length);}return [m,t,reserve.length];")
    ok(r == [2, 3, 0], "hasta dos seguidoras y nunca mas de tres rivales", r)

    # ---------- 3 · siempre hay salida ----------
    r = pg.evaluate("""(()=>{const L=Jefes.LUCIA,malos=[];for(let y=381;y<=467;y++)for(let n=0;n<4;n++)for(const x of [40,250,480,900]){
        const s=Jefes.sacos(x,y,n);const c=L.carriles[s.libre];if(s.lista.length!==3||s.libre===Jefes.carrilDe(y)||s.lista.some(q=>Math.abs(q.y-c)<L.medio))malos.push([x,y,n]);
        if(Jefes.libreDe(y,n)===Jefes.carrilDe(y))malos.push(['f',y,n]);}return malos;})()""")
    ok(r == [], "tres sacos y un carril libre de punta a punta, desde cualquier posicion; el libre nunca es el que pisas", r[:3])
    SOLO = "const D=route.duelo,j=foes.find(e=>e.jefe);foes=[j];reserve=[];Object.assign(p,{hp:100,inv:0,hurt:0,height:0,dodge:0,recover:0,cool:0,attack:0});j.x=620;j.y=424;p.x=380;D.espera=0;D.sacos=[];D.golpeo=false;"
    IR = "const ir=()=>{const c=Jefes.LUCIA.carriles[D.libre];release('up');release('down');if(Math.abs(p.y-c)>4)press(p.y>c?'up':'down');};"
    for nom, orden, pasos in (("sacos", "['sacos','seguidoras','fuego']", 162), ("fuego", "['fuego','seguidoras','sacos']", 234)):
        peor = run(SOLO + IR + "let peor=100;for(const y of [383,395,410,424,438,453,465])for(let n=0;n<2;n++){Object.assign(p,{hp:100,inv:0,hurt:0,recover:0,x:380,y});j.x=620;D.orden=%s;D.i=0;D.t=0;D.n=n;D.sacos=[];D.golpeo=false;for(let i=0;i<24;i++)tick();for(let i=24;i<%d;i++){ir();tick();}release('up');release('down');peor=Math.min(peor,p.hp);}return peor;" % (orden, pasos))
        ok(peor == 100, nom + ": reaccionando 0,4 s tarde, caminar al carril libre lo evita desde cualquier carril", peor)
        quieto = run(SOLO + "p.y=424;D.orden=%s;D.i=0;D.t=0;for(let i=0;i<%d;i++)tick();return p.hp;" % (orden, pasos + 12))
        ok(quieto in (84, 88, 76), nom + ": quedarse quieto si cuesta", quieto)
    r = run(SOLO + "p.y=424;D.orden=['fuego','seguidoras','sacos'];D.i=0;D.t=0;let a=0;for(let i=0;i<66;i++){tick();a=Math.max(a,100-p.hp);}for(let i=0;i<50;i++)tick();const h=p.hp;for(let i=0;i<110;i++)tick();return [a,h,p.hp];")
    ok(r == [0, 84, 84], "el fuego no quema durante el aviso, pega 16 una vez y nada en la recuperacion", r)
    r = run(SOLO + "D.orden=['fuego','seguidoras','sacos'];D.i=0;D.t=0;tick();p.y=Jefes.LUCIA.carriles[D.libre];while(D.t<104)tick();const h=p.hp;p.y=Jefes.LUCIA.carriles[(D.libre+1)%3];for(let i=0;i<100;i++)tick();return [h,p.hp];")
    ok(r == [100, 100], "apagado el fuego se puede pisar el carril: la recuperacion es para castigar", r)
    r = run(SOLO + "p.y=424;p.x=800;j.x=620;D.orden=['fuego','seguidoras','sacos'];D.i=0;D.t=0;for(let i=0;i<30;i++)tick();p.x=560;for(let i=0;i<80;i++)tick();return p.hp;")
    ok(r == 100, "la direccion queda fija al avisar: pasar por detras tambien sirve", r)
    r = run(SOLO + "foes.push({x:p.x-70,y:424,hp:36,face:1,agente:true,dama:true,runner:false,heavy:false,guard:false,cool:0,wind:.2,hurt:0,stride:0,attack:0,dash:0,warn:0,rest:0,push:0});p.y=424;D.orden=['fuego','seguidoras','sacos'];D.i=0;D.t=0;let m=0;for(let i=0;i<66;i++){tick();m=Math.max(m,foes[1].wind);}return [m,p.hp];")
    ok(r == [0, 100], "mientras ella avisa, ninguna seguidora prepara un golpe", r)

    # ---------- 4 · pausa, asistencia y aviso perceptible ----------
    r = run(SOLO + "p.y=424;D.orden=['fuego','seguidoras','sacos'];D.i=0;D.t=0;for(let i=0;i<30;i++)tick();pause();const t=D.t,l=D.libre;resume();cancelAnimationFrame(frame);guidance();return [t===D.t,l===D.libre,coach.textContent];")
    ok(r == [True, True, "¡FUEGO!   /   AL CARRIL LIBRE"], "tras pausar y reanudar el aviso sigue donde estaba, con su texto y el mismo carril", r)
    r = run(SOLO + "const c=f=>{f();draw();const s=ctx.canvas.toDataURL();return s.length+s.slice(9000,9300)};D.orden=['fuego','seguidoras','sacos'];D.i=0;const v=[10,60,80,150].map(t=>c(()=>{D.t=t;D.dir=-1;D.libre=0;}));D.orden=['sacos','seguidoras','fuego'];const q=Jefes.sacos(380,424,0);v.push(c(()=>{D.t=20;D.sacos=q.lista;}),c(()=>{D.t=50;}));return new Set(v).size;")
    ok(r == 6, "cada aviso se dibuja y avanza: la franja se llena, la llama, la recuperacion y la sombra del saco", r)
    # B145 · el fuego nunca tapa el carril que se puede pisar: lo midio el ilustrador (arte/entregas/AUDITORIA-B145.md). Con su hoja y sin ella.
    r = pg.evaluate('''async()=>{const h=new Image();h.src='assets/carril-01.webp';await h.decode();const C=Jefes.LUCIA.carriles,o={mide:[h.width,h.height],mancha:0,poco:1e9,igual:0,quieto:0,n:0};
      const c=document.createElement('canvas');c.width=960;c.height=540;const g=c.getContext('2d',{willReadFrequently:true}),pinta=(hoja,dir,libre,activo,t,q)=>{g.clearRect(0,0,960,540);Jefes.dibujaCarriles(g,480,dir,libre,activo,1,900+t,q,hoja,t);return g.getImageData(0,0,960,540).data;};
      const dif=(a,b,y,h=13)=>{let n=0;for(let i=(y-h)*3840;i<(y+h)*3840;i+=4)if(Math.abs(a[i]-b[i])+Math.abs(a[i+1]-b[i+1])+Math.abs(a[i+2]-b[i+2])+Math.abs(a[i+3]-b[i+3])>12)n++;return n;};
      for(const hoja of [h,undefined])for(const dir of [1,-1])for(let libre=0;libre<3;libre++){const nada=pinta(hoja,dir,libre,false,0);let ant=null;for(let t=0;t<36;t+=2){const a=pinta(hoja,dir,libre,true,t);o.n++;o.mancha=Math.max(o.mancha,dif(a,nada,C[libre]));C.forEach((y,i)=>{if(i!==libre)o.poco=Math.min(o.poco,dif(a,nada,y));});if(ant&&!dif(a,ant,424,60))o.igual++;ant=a;}
        const x=pinta(hoja,dir,libre,true,4,true),y=pinta(hoja,dir,libre,true,20,true);o.quieto+=dif(x,y,424,60);}return o;}''')
    ok(r["mide"] == [1380, 192] and r["n"] == 216 and r["mancha"] == 0 and r["poco"] > 1500, "el carril libre queda sin una sola llama, en los tres carriles, los dos lados y los 36 pasos; y los otros dos arden", r)
    ok(r["igual"] == 0 and r["quieto"] == 0, "el fuego se mueve en cada cuadro, y con movimiento reducido queda quieto", r)
    relevo(asis=True); run("$('omitir').click();cancelAnimationFrame(frame);")
    ok(run("return [assisted,foes[0].hp,route.duelo.jefe]") == [True, 850, "lucia"], "con asistencia el duelo es el mismo y los avisos no se acortan")

    # ---------- 5 · jugarlo ----------
    BOT = r"""const su=()=>{for(const k of ['left','right','up','down'])release(k);};let n=0;const D=route.duelo;
      while(mode==='fight'&&D.fase==='pelea'&&n++<14000){
        su();const j=foes.find(e=>e.jefe),m=Jefes.momento(D),a=foes.find(e=>e.agente&&Math.abs(e.x-p.x)<115&&close(e,p));
        const c=Jefes.LUCIA.carriles[D.libre];
        if(['sacos','aire','fuego'].includes(m)&&D.t>20&&!(m==='sacos'&&D.t>104)){if(Math.abs(p.y-c)>5)press(p.y>c?'up':'down');}
        else if(a&&n%6===0){p.face=Math.sign(a.x-p.x)||1;press('kick');release('kick');}
        else if(j&&(m==='recupera'||m==='seguidoras'||m==='sacos')){const ax=j.x-p.x,ay=j.y-p.y;if(Math.abs(ax)>95)press(ax>0?'right':'left');if(Math.abs(ay)>14)press(ay>0?'down':'up');if(Math.abs(ax)<=112&&Math.abs(ay)<30){if((ax>0?1:-1)!==p.face)press(ax>0?'right':'left');else if(n%4===0){press('hit');release('hit');}}}
        tick();}
      su();return [D.fase,!!D.vencida,p.hp,Math.round(n/60)];"""
    for h in ("pedrito", "lamon"):
        relevo(h); r = run("$('omitir').click();cancelAnimationFrame(frame);p.hp=100;" + BOT)
        ok(r[:2] == ["hecho", True] and r[2] > 0 and 12 < r[3] < 150, h + ": un guion que lee los avisos la vence, ni al instante ni eterno", r)
    r = run("window.__w=[];const o=Firma.cut;Firma.cut=function(x){window.__w.push(x)};const s=route.safe.bono,x=p.x;press('right');for(let i=0;i<900&&mode==='fight';i++)tick();release('right');Firma.cut=o;return [mode,Historia.pagina,s===1000+5*p.hp,p.x===x,window.__w.join(),foes.length];")
    ok(r == ["lectura", "senal", True, True, "win", 0], "vencerla jugando concede la victoria y lleva a los noticieros del cierre", r)
    ok(not fallos, "sin errores de pagina", fallos[:3])
    b.close()

ayuda.resumen("test-lucia")
