"""R17 · Continuidad de la Alameda y prueba de aceptacion.

 · la ruta clasica (sin tocar nada) y la ruta explorada (todo roto, todo recogido, blindado incluido), con los
   tres luchadores y los dos esquemas de control: las bajas de cada tramo, $1.600 como tope y un solo bono;
 · los mismos cuadros a 30, 60 y 120 Hz dan la misma partida; en pausa nada avanza;
 · ida y vuelta: las recompensas no reaparecen; el arma de ocasion no sube al Metro;
 · una misma señal (re-la-fa) enlaza las cuatro etapas, tambien por escrito; en la fonda se corta en la tercera nota;
 · la postal: «Sobrevivi a la Alameda», «Hasta el vuelto sobrevivio» solo con todo el vuelto; descargar y cancelar
   devuelven el mismo resultado sin repetir el bono, tambien tras recargar.
El recorrido lo hace un guion que juega con las mismas teclas: no es una persona ni un telefono.
"""
import re
from pathlib import Path
from playwright.sync_api import sync_playwright
import ayuda
from ayuda import ok

R = Path(ayuda.RAIZ)
INY = (R / "demo.js").read_text().replace("  return {open,prepare", "window.probe=f=>eval(f);return {open,prepare")

# El guion. `explora`: rompe y recoge todo antes de cada puerta. `gestos`: ataca con el clasificador de R12.
BOT = r"""(()=>{
  cancelAnimationFrame(frame);
  const explora=EXPLORA,gestos=GESTOS,log=[],visto={blindado:0,armas:[],max:0};let id=50;
  const suelta=()=>{for(const k of ['left','right','up','down'])release(k);};
  const golpe=(k,lado=p.face||1)=>{
    if(!gestos){press(k);release(k);return;}
    id++;gesto.ctx={id,eq0:p.eq,abajo:contextoAbajo(),kickSostenida:false};
    if(!gesto.clas.apoyar(id,600,200,steps))return;
    for(let i=0;i<2;i++)tick();
    const x=k==='kick'?600+50*lado:600;
    for(const e of [...gesto.clas.mover(id,x,200,steps),...gesto.clas.soltar(id,x,200,steps)])ejecutarGesto(e);
  };
  const toma=()=>{
    if(!gestos){press('equip');return;}
    id++;gesto.ctx={id,eq0:p.eq,abajo:contextoAbajo(),kickSostenida:false};
    gesto.clas.apoyar(id,600,200,steps);for(let i=0;i<2;i++)tick();
    for(const e of [...gesto.clas.mover(id,600,260,steps),...gesto.clas.soltar(id,600,260,steps)])ejecutarGesto(e);
  };
  for(let t=0;t<60000&&active();t++){
    const old=route.safe.index;
    for(const e of foes)if(e.blindado)visto.blindado=1;
    visto.max=Math.max(visto.max,foes.length);
    // Aqui se mide que la ruta y las cuentas cuadren, no la dificultad (eso es de test-entradas.py): parte cada oleada con la vida llena.
    const ola=route.safe.index*10+wave;if(ola!==visto.ola){visto.ola=ola;p.hp=100;}
    // el unico reflejo del guion: esquivar lo AVISADO (el empujon del blindado, la carga y, desde la B141, el zarpazo)
    if(route.locked&&foes.some(e=>e.esc?.fase==='aviso'&&e.esc.t<14||(e.warn&&e.warn<10||e.lanza&&e.wind>0&&e.wind<12*dt)&&Math.abs(e.y-p.y)<36)&&!p.dodgeCool){press('dodge');release('dodge');}
    if(route.locked){suelta();const corta=foes.find(e=>(e.wind>0||e.runner&&!e.exposed)&&!e.guard&&Math.abs(e.x-p.x)<140&&Math.abs(e.y-p.y)<30);if(corta?!p.cool&&!p.attack:t%18===0)golpe(corta||t%54===0?'kick':'hit',corta?Math.sign(corta.x-p.x)||1:undefined);}      // corta con patada lo que ya viene
    else{
      let meta=null;const w=route.cam+p.x;
      if(explora&&!route.stairs){
        if(p.ofrece&&!p.arma){toma();visto.armas.push(p.arma&&p.arma.id);}
        const puerta=via.sectors[route.safe.index]?.gate??8000;
        const q=route.deco.b.find(q=>q.x<puerta&&(via.decorado.find(o=>o.id===q.id)?.k==='peso'||(p.hp<100&&['M02','B01'].includes(q.id))||(!p.arma&&!['M02','B01'].includes(q.id)&&via.decorado.find(o=>o.id===q.id)?.k!=='peso')));
        const o=via.decorado.find(o=>o.x<puerta-30&&(route.deco.e[o.id]||0)<2);
        if(q)meta={x:q.x,y:q.y};else if(o)meta={x:o.x-70,y:o.y,o};
      }
      if(route.safe.index===5&&!route.safe.papel)meta={x:papelX(),y:424};      // el papel es obligatorio
      if(!meta){release('left');release('up');release('down');press('right');}
      else{
        const ax=meta.x-w,ay=Math.max(383,Math.min(465,meta.y))-p.y;
        ax>6?(release('left'),press('right')):ax<-6?(release('right'),press('left')):(release('left'),release('right'));
        ay>3?(release('up'),press('down')):ay<-3?(release('down'),press('up')):(release('up'),release('down'));
        if(meta.o&&Math.abs(ax)<=12&&Math.abs(ay)<=6){suelta();if(p.face<0){press('right');tick();release('right');}if(!p.cool)golpe('hit');}
      }
    }
    TOMA;tick();
    if(mode==='lectura')LEE;
    if(old!==route.safe.index){if(foes.length||reserve.length)throw Error('puerta prematura');log.push(kills);}
  }
  suelta();draw();
  return {mode,hp:p.hp,score,kills,log,visto,vuelto:via.vuelto(route),rotos:Object.keys(route.deco.e).sort(),cobrados:[...route.deco.c].sort(),texto:$('stats').textContent};
})()"""

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox"])
    ctx = b.new_context(viewport={"width": 844, "height": 390}, is_mobile=True, has_touch=True, accept_downloads=True)
    pg = ctx.new_page(); pg.set_default_timeout(15000)
    fallos = []; pg.on("pageerror", lambda e: fallos.append(str(e)))
    pg.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript", body=INY))
    pg.goto(ayuda.servidor()); pg.tap("#casaIr"); pg.tap("#skip"); pg.wait_for_selector("#title.ready")

    def abrir(h):
        pg.evaluate("""async h=>{if(probe('mode')!=='off')probe('exit()');Alameda.save(h,null);Metro.save(h,null);
          Object.keys(localStorage).filter(k=>k.includes('cierre')||k.includes('recibo')).forEach(k=>localStorage.removeItem(k));
          await Arena.open(GRILLA.find(x=>x.id===h),'alameda');}""", h)
        pg.evaluate("probe('cancelAnimationFrame(frame)')")

    def jugar(h, explora, gestos):
        abrir(h)
        pg.evaluate("g=>probe('elegirEsquema(\"'+(g?'gestos':'botones')+'\")')", gestos)
        return pg.evaluate("s=>probe(s)", BOT.replace("(()=>{", "(()=>{Armas.cobre=Aliados.hojas.bailarin=null;", 1).replace("TOMA;", ayuda.TOMA).replace("LEE", ayuda.LEE).replace("EXPLORA", str(explora).lower()).replace("GESTOS", str(gestos).lower()))

    # ---------- 1 · clasica y explorada, tres luchadores, dos esquemas ----------
    # B141 y B145: las bajas y el puntaje salen del mapa, con las pantallas cerradas entre puerta y puerta (la Alameda trae más y llegan de a más). Cada baja vale lo suyo, y a lo más el doble por la racha.
    BAJAS, TOPE, BASE = pg.evaluate("""()=>{const v={paco:500,heavy:200,runner:150,walk:100};let n=0,s=0;const l=Alameda.sectors.map((x,i)=>{for(const q of [...x.waves.flat(),...Alameda.cercos.filter(c=>c.i===i).flatMap(c=>c.olas.flat())]){n++;s+=v[q.role||q];}return n;});return [l,Math.max(...Alameda.sectors.map((_,i)=>Alameda.tope({safe:{index:i}}))),s];}""")
    ok(BAJAS[-1] >= 40 and TOPE == 6, "la Alameda trae al menos cuarenta zombis y a lo más seis a la vez", [BAJAS, TOPE])
    for h in ("tatan", "tiaevelyn", "elboris", "lamami", "pedrito", "lamon", "eltono"):
        for gestos in (False, True):
            r = jugar(h, False, gestos)
            n = h + (" con gestos" if gestos else " con botones")
            ok(r["mode"] == "result" and r["hp"] > 0 and r["log"] == BAJAS and r["visto"]["max"] <= TOPE, n + ": ruta clasica completa, con las bajas justas de cada tramo y nunca mas rivales que el tope", r)
            ok(r["vuelto"] == 0 and set(r["rotos"]) <= {"M05", "P02"} and r["visto"]["blindado"] == 1 and "VUELTO" not in r["texto"], n + ": sin explorar no hay vuelto, ni premio", r)
            if not gestos:
                ok(BASE < r["score"] - 1000 - 5 * r["hp"] <= 2 * BASE, n + ": puntaje de las bajas + 1000 + 5 x salud", [r["score"], r["hp"], BASE])
            r = jugar(h, True, gestos)
            ok(r["mode"] == "result" and r["hp"] > 0 and r["log"] == BAJAS and r["visto"]["max"] <= TOPE, n + ": ruta explorada, las MISMAS bajas con Paco Zombie", r)
            ok(r["vuelto"] == 1600 and "VUELTO RESCATADO   ·   $1.600" in r["texto"], n + ": explorando todo se cobran $1.600 exactos", r)
            ok(r["visto"]["blindado"] == 1 and r["visto"]["armas"][:1] == ["bate"] and all(k in r["rotos"] for k in ("B01", "K01", "M01", "M02", "M03", "M04", "M05", "P01", "P02", "S01")),
               n + ": todo se rompe, hay arma y está Paco Zombie", r)
    arma = pg.evaluate("probe('JSON.stringify(semillaDeTraspaso())')")
    ok("arma" not in arma and "deco" not in arma, "al Metro no suben ni el arma de ocasion ni el decorado", arma)

    # ---------- 2 · la postal: preliminar, descarga, cancelar, sin repetir el bono ----------
    antes = pg.evaluate("probe('[score,kills,$(\"stats\").textContent]')")
    pg.tap("#share"); pg.wait_for_selector("#bajar:not([hidden])")
    res = pg.inner_text("#resumenLogro")
    ok("Sobreviví a la Alameda" in res and "Hasta el vuelto sobrevivió" in res, "la postal reconoce «Sobreviví a la Alameda» y «Hasta el vuelto sobrevivió»", res)
    with pg.expect_download() as d:
        pg.tap("#bajar")
    ruta = d.value.path()
    ok(Path(ruta).stat().st_size > 100000 and d.value.suggested_filename.startswith("18Z-eltono-1-"), "la postal se descarga como PNG", d.value.suggested_filename)
    pg.tap("#cerrarPostal")
    ok(pg.evaluate("probe('[score,kills,$(\"stats\").textContent]')") == antes and pg.is_visible("#retry"), "cancelar vuelve al mismo resultado, sin repetir el bono, y se puede continuar")
    pg.evaluate("Promise.resolve(probe('exit()'))"); pg.reload(); pg.wait_for_selector("#title.ready")
    pg.evaluate("async()=>{await Arena.open(GRILLA.find(x=>x.id==='eltono'),'recibo');}")
    igual = pg.evaluate("probe('[mode,score,!!route.vueltoOk]')")
    ok(igual == ["result", antes[0], True], "tras recargar, el resultado se retoma con el mismo puntaje y el mismo reconocimiento", igual)
    r = jugar("pedrito", False, False)
    pg.tap("#share"); pg.wait_for_selector("#bajar:not([hidden])")
    res = pg.inner_text("#resumenLogro")
    ok("Sobreviví a la Alameda" in res and "vuelto" not in res, "sin el vuelto completo la postal no lo presume", res)
    pg.tap("#cerrarPostal")

    # ---------- 3 · 30, 60 y 120 Hz; pausa ----------
    hz = {}
    for f in (30, 60, 120):
        abrir("pedrito")
        hz[f] = pg.evaluate("""f=>probe(`(()=>{cancelAnimationFrame(frame);const raf=window.requestAnimationFrame;window.requestAnimationFrame=()=>0;
          reset();mode='fight';let t=1000;last=t;debt=0;press('right');
          const n=${f}*8;for(let i=0;i<n;i++){t+=1000/${f};loop(t);if(steps>=600)release('right');}
          release('right');window.requestAnimationFrame=raf;
          return [Math.round((route.cam+p.x)),p.hp,kills,foes.length,route.locked,steps];})()`)""", f)
    ok(hz[30][:5] == hz[60][:5] == hz[120][:5] and hz[60][5] > 400 and max(v[5] for v in hz.values()) - min(v[5] for v in hz.values()) <= 1, "a 30, 60 y 120 Hz la misma entrada da la misma partida", hz)
    abrir("pedrito")
    ps = pg.evaluate("""probe(`(()=>{cancelAnimationFrame(frame);resume();for(let i=0;i<20;i++)tick();route.cam=900;p.x=400;const foto=()=>{draw();return $('fight').toDataURL?$('fight').toDataURL():ctx.canvas.toDataURL();};
      pause();const s=steps,a=foto();return [s,a];})()`)""")
    pg.wait_for_timeout(500)
    ps2 = pg.evaluate("probe('(()=>{draw();return [steps,ctx.canvas.toDataURL()];})()')")
    ok(ps == ps2, "en pausa se detienen la fisica y la estatica de los televisores", [ps[0], ps2[0], ps[1] == ps2[1]])

    # ---------- 4 · una misma señal en las cuatro etapas ----------
    s = pg.evaluate("Object.fromEntries(Object.entries(VIAS).map(([k,v])=>[k,v.senal||null]))") if pg.evaluate("typeof VIAS!=='undefined'") else \
        pg.evaluate("probe('Object.fromEntries(Object.entries(VIAS).map(([k,v])=>[k,v.senal||null]))')")
    ok(s["alameda"]["plaza"]["tipo"] == "motivo" and s["metro"]["moneda"]["tipo"] == "motivo" and s["linea2"]["parque"]["tipo"] == "motivo"
       and s["ramadas"]["feria"] == {"tipo": "motivo", "claridad": 1, "texto": s["ramadas"]["feria"]["texto"]} and s["fonda"]["grieta"]["tipo"] == "corte",
       "calle, Linea 1, Linea 2, feria y fonda llevan la misma señal; en la feria ya es nitida", s)
    cl = [s["alameda"]["plaza"]["claridad"], s["metro"]["moneda"]["claridad"], s["linea2"]["parque"]["claridad"], s["ramadas"]["feria"]["claridad"]]
    ok(cl == sorted(cl) and len(set(cl)) == 4, "y se aclara etapa por etapa", cl)
    ids = pg.evaluate("probe('Object.fromEntries(Object.entries(VIAS).map(([k,v])=>[k,v.sectors.map(s=>s.id)]))')")
    ok(all(x in ids[k] for k, v in s.items() if v for x in v), "cada señal nombra un sector que existe", ids)
    for v, nxt in (("metro", "moneda"), ("linea2", "parque"), ("ramadas", "feria"), ("fonda", "grieta")):
        x = pg.evaluate("""async a=>{probe('exit()');await Arena.open(GRILLA.find(x=>x.id==='pedrito'),a[0]);return probe(`(()=>{cancelAnimationFrame(frame);const oidas=[];
          const m=A.motivo3,c=A.corte;A.motivo3=x=>oidas.push(['motivo',x]);A.corte=()=>oidas.push(['corte']);
          route.safe.index=via.sectors.findIndex(s=>s.id==='${a[1]}')-1;route.locked=true;foes=[];reserve=[];wave=via.sectors[route.safe.index].waves.length;route.wait=99;
          resolveRoute();A.motivo3=m;A.corte=c;const d=route.banner;route.banner=route.noticeMitad;const t=route.noticeSegunda;return [oidas,t,d];})()`)}""", [v, nxt])
        ok(len(x[0]) == 1 and x[1] == s[v][nxt]["texto"] and x[2] >= 240, v + ": al llegar a " + nxt + " la señal suena una vez y tambien se lee", x)
    ok("TERCERA NOTA" in s["fonda"]["grieta"]["texto"], "en la fonda, medianoche: la banda se corta en la tercera nota (la cuarta es de E06)")
    html = (R / "inicio.html").read_text()
    ok(re.search(r"corte:function\(\)\{[^}]*this\.motivo3\(1\)", html) and "this.mudo?.02" in html, "el corte toca las tres notas y calla la musica")
    # ---------- 5 · llegar a la fonda no es ganarla ----------
    ok(pg.evaluate("probe('[via.id,via.bono||false,via.sigue,Object.keys(Finales.leer(hero.id)).join()]')") == ["fonda", False, None, "v"], "la fonda es la ultima parada, y llegar a ella no concede la victoria")
    ok(not fallos, "todo el recorrido sin errores de pagina", fallos[:3])
    b.close()

ayuda.resumen("test-continuidad")
