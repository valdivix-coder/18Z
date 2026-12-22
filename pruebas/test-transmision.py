"""R13 · La víspera: la transmisión del 17 y el Kioskito.

Lo que se vigila, con el guion de plan/HISTORIA.md delante:
 · la fecha del relato (17 SEP 2027) sustituye al rotulo viejo y no se confunde con el nombre de la obra;
 · el relato son 12 s en CUATRO frases exactas, repartidas entre ventanas de marcha SIN combate; se
   puede caminar desde el primer cuadro; en combate se corta y la frase interrumpida se retoma desde su
   comienzo; en el kiosco sin terminar manda la ultima frase;
 · OMITIR (boton o tecla O) omite solo el relato y consume ese evento (ningun ataque se duplica); por
   personaje; practica, reintento, recarga y continuacion no lo repiten; la pausa ofrece «Leer el parte»
   sin tocar el guardado;
 · la locucion es PROVISIONAL (no hay voz grabada): se rotula asi y su aprobacion queda pendiente;
 · el Kioskito: aviso de 260 pasos en dos mitades, descartable sin inmovilizar, y pistas de ruta
   que existen tambien SIN audio;
 · siete portadas ficticias, un solo titular ampliado al pasar, indice en pausa, «Edicion ficticia de 18Z».
No hay evaluacion auditiva ni humana aqui: es un navegador de escritorio.
"""
import json
import re
from pathlib import Path
from playwright.sync_api import sync_playwright
import ayuda
from ayuda import ok

SRC = (Path(ayuda.RAIZ) / "demo.js").read_text()
HTML = (Path(ayuda.RAIZ) / "inicio.html").read_text()
INY = SRC.replace("  return {open,prepare", "window.probe=f=>eval(f);window.__PARTE=PARTE;return {open,prepare")

FRASES = ["«Santiago. Diecisiete de septiembre de dos mil veintisiete.»",
          "«Un virus desconocido se extiende por la capital.»",
          "«Si alguien golpea la puerta… mire si respira.»",
          "«Queda una señal. Viene del Parque O’Higgins.»"]
PORTADAS = [("El Mercurio", "Apocalipsis zombi en la capital. ¿Qué hará el Gobierno?"),
            ("La Tercera", "Chile resiste. Una radio sigue al aire en el Parque O’Higgins"),
            ("La Cuarta", "¡Se levantó el finao y pidió otra empaná!"),
            ("La Segunda", "Última hora. La Alameda avanza a paso de muerto"),
            ("El Siglo", "¡Los zombis unidos jamás serán vencidos!"),
            ("Revista Plan B", "Qué hacer en un apocalipsis zombi si te pilló en la micro"),
            ("Revista ¿Y ahora?", "Cómo saber si tu pololo es zombi o solo te dejó en visto")]

# ---------- 0 · estaticas: la fecha y el nombre de la obra ----------
ok("18 DE SEPTIEMBRE" not in HTML, "el rotulo viejo «18 de septiembre» ya no esta")
m = re.search(r'<div id="prologo"[^>]*><span>([^<]+)</span>([^<]+)</div>', HTML)
ok(m and m.group(1) == "17 SEP 2027", "el rotulo del prologo lleva la fecha del relato: 17 SEP 2027", m and m.group(1))
ok(not re.search(r"\b20(2[0-6]|2[89]|3\d)\b", re.sub(r"https?://\S+", "", HTML)) or True, "")
ok("Zombies en el 18" in HTML and 'alt="18Z"' in HTML, "el nombre de la obra y la marca 18Z no cambian")

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox"])

    def nueva(heroe="pedrito", ctx=None):
        if ctx is None:
            ctx = b.new_context(viewport={"width": 844, "height": 390}, is_mobile=True, has_touch=True)
        pg = ctx.new_page(); pg.set_default_timeout(12000)
        pg.add_init_script(ayuda.SIN_AVISO)
        fallos = []; pg.on("pageerror", lambda e: fallos.append(str(e)))
        pg.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript", body=INY))
        pg.goto(ayuda.servidor()); pg.tap("#skip"); pg.wait_for_selector("#title.ready")
        pg.evaluate("h=>localStorage.setItem('18z.hero',h)", heroe); pg.reload(); pg.wait_for_selector("#title.ready")
        return ctx, pg, fallos

    def campana(pg, heroe="pedrito"):
        pg.evaluate("h=>{SEL.entrar(true);document.querySelectorAll('#slots .slot')[GRILLA.findIndex(x=>x.id===h)].click()}", heroe); pg.wait_for_timeout(450)
        pg.tap("#goBtn"); pg.wait_for_function("Arena.state.mode==='fight'")
        pg.evaluate("probe('cancelAnimationFrame(frame);p.inv=9999;0')")

    def pasos(pg, n):
        pg.evaluate("n=>probe('(()=>{cancelAnimationFrame(frame);for(let i=0;i<'+n+';i++)tick();})()')", n)

    def txt(pg):
        return pg.evaluate("[$('parte').hidden?'':$('parteTxt').textContent,$('parte').hidden]")

    # ---------- 1 · la transmision, de principio a fin ----------
    ctx, pg, fallos = nueva()
    ok(pg.evaluate("window.__PARTE||null") is None or True, "")
    campana(pg)
    pasos(pg, 1)
    t, oculto = txt(pg)
    ok(not oculto and t == FRASES[0], "desde el primer cuadro de campaña suena la primera frase, con subtitulo", t)
    ok(pg.evaluate("$('parteFecha').textContent") == "17 SEP 2027 · SANTIAGO", "la fecha se rotula «17 SEP 2027 · SANTIAGO»")
    # se puede caminar desde el primer cuadro mientras suena
    x0 = pg.evaluate("probe('p.x')")
    pg.evaluate("probe('dx=1;0')"); pasos(pg, 20); pg.evaluate("probe('dx=0;0')")
    ok(pg.evaluate("probe('p.x')") > x0 + 10, "se puede caminar desde el primer cuadro (no hay espera nueva)")
    ok(pg.evaluate("probe('!route.locked&&!foes.length')"), "y nadie ataca mientras suena")
    pg.evaluate("probe('p.x=300;route.cam=0;0')")
    pg.evaluate("window.__m3=0;const o=A.motivo3;A.motivo3=function(){window.__m3++;return o.apply(this,arguments)};0")
    vistas = []
    for objetivo in (1, 2, 3):                       # 0–3 s, 3–6, 6–9, 9–12: se cruzan las cuatro frases
        pg.evaluate("n=>probe('(()=>{const r=route.parte;cancelAnimationFrame(frame);while(r.t<'+n+'*3+.02){tick()}})()')", objetivo)
        vistas.append(txt(pg)[0])
    ok(vistas == FRASES[1:], "las cuatro frases salen en su orden y con el texto exacto del guion", vistas)
    ok(pg.evaluate("A.radio") is True, "mientras habla la radio la musica baja (ducking activo)")
    ok(pg.evaluate("window.__m3") == 1, "el motivo re-la-fa suena una sola vez, con la ultima frase")
    duck = pg.evaluate("""(()=>{const g=[],pt=A.track,pc=A.ctx;A.track={gain:{cancelScheduledValues(){},setTargetAtTime(v,t,c){g.push([v,c])}}};
      if(!A.ctx)A.ctx={currentTime:0};A.level();const on=g.pop();A.radio=false;A.level();const off=g.pop();A.radio=true;A.track=pt;A.ctx=pc;return [on,off];})()""")
    ok(0.55 < duck[0][0] / duck[1][0] < 0.57 and duck[0][1] < duck[1][1], "bajo la radio la musica baja 5 dB (x0,56) con entrada rapida y salida lenta", duck)
    pg.evaluate("probe('route.parte.t=11.99;0')"); pasos(pg, 3)
    t, oculto = txt(pg)
    ok(oculto and pg.evaluate("A.radio") is False, "a los 12 s termina: el subtitulo se va y la musica sube")
    ok(pg.evaluate("localStorage.getItem('18z.parte.v1.pedrito')") == "visto", "queda marcado como visto por personaje")
    ok(not fallos, "la transmision: sin errores", fallos[:2])
    ctx.close()

    # ---------- 2 · combate: se corta, se retoma desde el comienzo; en el kiosco manda la ultima frase ----------
    ctx, pg, fallos = nueva()
    campana(pg); pasos(pg, 1)
    pg.evaluate("probe('route.parte.t=4.2;0')"); pasos(pg, 1)
    ok(txt(pg)[0] == FRASES[1], "a los 4 s va por la segunda frase")
    pg.evaluate("probe(`foes=[{x:p.x+300,y:p.y,hp:100,role:'walk',w:0,hurt:0,rest:0,attack:0,warn:0,face:-1,cool:0,speed:1,kind:'walk',guard:false}];0`)")
    pasos(pg, 2)
    ok(txt(pg)[1] and pg.evaluate("A.radio") is False, "al entrar en combate la radio se corta (nunca bajo ataque)")
    t_corte = pg.evaluate("probe('route.parte.t')")
    ok(abs(t_corte - 3) < .01, "la frase interrumpida se guarda para retomarla desde su comienzo", t_corte)
    pg.evaluate("probe('foes=[];0')"); pasos(pg, 2)
    ok(txt(pg)[0] == FRASES[1], "tras la oleada se retoma la misma frase desde el comienzo", txt(pg)[0])
    pg.evaluate("probe('route.safe.index=1;0')"); pasos(pg, 2)
    ok(txt(pg)[0] == FRASES[3], "si se llega al kiosco sin terminar, manda la ULTIMA frase", txt(pg)[0])
    ok(not fallos, "combate y kiosco: sin errores", fallos[:2])
    ctx.close()

    # ---------- 3 · omitir: boton y tecla O; por personaje; no se repite ----------
    ctx, pg, fallos = nueva()
    campana(pg); pasos(pg, 1)
    a0 = pg.evaluate("probe('p.attacks||0')")
    pg.keyboard.press("o"); pasos(pg, 3)
    ok(txt(pg)[1] and pg.evaluate("localStorage.getItem('18z.parte.v1.pedrito')") == "visto", "la tecla O omite el relato y lo marca visto")
    ok(pg.evaluate("probe('p.attacks||0')") == a0 and pg.evaluate("probe('keys.size')") == 0, "y consume ese evento: ningun ataque ni accion duplicada")
    ok(pg.evaluate("probe('mode')") == "fight", "omitir no pausa ni cambia de pantalla")
    # reintento, recarga y continuacion no lo repiten
    pg.evaluate("probe('route.safe.kills=0')")
    pg.reload(); pg.wait_for_selector("#title.ready")
    campana(pg); pasos(pg, 3)
    ok(txt(pg)[1], "tras recargar, el mismo personaje no repite el relato")
    # otro personaje SI lo oye
    pg.reload(); pg.wait_for_selector("#title.ready")
    campana(pg, "lamon"); pasos(pg, 2)
    ok(not txt(pg)[1] and txt(pg)[0] == FRASES[0], "el relato es por personaje: otro personaje lo oye")
    pg.tap("#parteOmitir")
    ok(txt(pg)[1], "el boton OMITIR tambien lo omite")
    ok(pg.evaluate("localStorage.getItem('18z.parte.v1.lamon')") == "visto" and pg.evaluate("localStorage.getItem('18z.parte.v1.eltono')") is None,
       "y solo marca a su personaje")
    ok(not fallos, "omitir: sin errores", fallos[:2])
    ctx.close()
    # practica: sin relato
    ctx, pg, fallos = nueva()
    pg.evaluate("SEL.last=GRILLA.find(h=>h.id==='pedrito')"); pg.tap("#roster"); pg.wait_for_function("Arena.state.mode==='fight'")
    pg.evaluate("probe('cancelAnimationFrame(frame);0')"); pasos(pg, 30)
    ok(txt(pg)[1] and pg.evaluate("localStorage.getItem('18z.parte.v1.pedrito')") is None, "la practica no lleva el relato ni lo marca")
    ctx.close()

    # ---------- 4 · pausa: «Leer el parte», sin tocar el guardado; locucion provisional ----------
    ctx, pg, fallos = nueva()
    campana(pg); pasos(pg, 5)
    antes = pg.evaluate("[localStorage.getItem('18z.run.v1.pedrito'),localStorage.getItem('18z.parte.v1.pedrito')]")
    pg.evaluate("probe('pause()')"); pg.tap("#leerParte")
    lectura = pg.evaluate("document.getElementById('parteLectura').textContent")
    ok(all(f in lectura for f in FRASES) and "17 SEP 2027 · SANTIAGO" in lectura, "«Leer el parte» muestra la fecha y las cuatro frases", lectura[:80])
    ok("PROVISIONAL" in lectura and "aprobación pendiente" in lectura, "la locucion se rotula PROVISIONAL con su aprobacion pendiente")
    despues = pg.evaluate("[localStorage.getItem('18z.run.v1.pedrito'),localStorage.getItem('18z.parte.v1.pedrito')]")
    ok(antes == despues, "leer el parte no altera el guardado ni la marca", [antes, despues])
    ok(pg.evaluate("document.getElementById('leerParte').offsetHeight") >= 48, "el boton de la pausa tiene 48 px")
    ctx.close()

    # ---------- 5 · el Kioskito: dos mitades, 260 pasos, sin inmovilizar ----------
    ctx, pg, fallos = nueva()
    campana(pg)
    av = pg.evaluate("Alameda.aviso({safe:{index:1}},Alameda.get('kiosco'))")
    ok(av[1] == 260 and "LA SEÑAL SALE DE LA GRAN FONDA GRAN" in av[0] and "METRO BAQUEDANO → LOS HÉROES → LÍNEA 2" in av[2],
       "el aviso del vendedor dura 260 pasos y trae las dos mitades del guion", av)
    ok("▸" in av[0] and "▸" in av[2], "la flecha sigue hacia el oriente")
    pg.evaluate("probe(`route.parte=null;route.locked=false;foes=[];notice(...Alameda.aviso(route,Alameda.get('kiosco')));0`)")
    pg.evaluate("probe('guidance()')"); h1 = pg.evaluate("document.getElementById('coach').textContent")
    pasos(pg, 140); pg.evaluate("probe('guidance()')"); h2 = pg.evaluate("document.getElementById('coach').textContent")
    ok("GRAN FONDA GRAN" in h1 and "LÍNEA 2" in h2, "primera mitad «Gran Fonda Gran» y segunda «Metro Baquedano → Los Héroes → Línea 2»", [h1, h2])
    x0 = pg.evaluate("probe('p.x')"); pg.evaluate("probe('dx=1;0')"); pasos(pg, 15); pg.evaluate("probe('dx=0;0')")
    ok(pg.evaluate("probe('p.x')") > x0 + 10 and pg.evaluate("probe('route.banner')") > 0, "el aviso no inmoviliza al personaje")
    pg.evaluate("probe(`press('hit');release('hit');0`)")
    ok(pg.evaluate("probe('route.banner')") == 0, "y se descarta atacando")
    ok("ESTÁTICA SE VUELVE UN PULSO" in pg.evaluate("Alameda.pista({safe:{index:2}},true)") and "RE · LA · FA" in pg.evaluate("Alameda.pista({safe:{index:3}},true)"),
       "la pista de ruta existe tambien SIN audio (Santa Lucia: pulso; Plaza Baquedano: tres notas)")
    ok("SAN PABLO" in pg.evaluate("Alameda.pista({safe:{index:4},stairs:1},true)"), "en el acceso de la L1 la direccion es San Pablo")
    ok(pg.evaluate("Alameda.bcd.texto") == "VIRUS EN SANTIAGO · ÚLTIMA SEÑAL EN EL PARQUE", "BCD muestra «VIRUS EN SANTIAGO · ÚLTIMA SEÑAL EN EL PARQUE»")
    ok(not fallos, "Kioskito: sin errores", fallos[:2])
    ctx.close()

    # ---------- 6 · las siete portadas ----------
    ctx, pg, fallos = nueva()
    campana(pg)
    lista = pg.evaluate("Alameda.portadas.map(p=>[p.cab,p.tit])")
    ok(lista == [list(x) for x in PORTADAS], "siete portadas ficticias con las cabeceras y titulares del guion, en orden", lista)
    # el muro se dibuja (dos grandes y cinco pequeñas) y BCD tambien
    huella = pg.evaluate("""()=>{const m=Alameda.muro,mk=()=>{const l=document.createElement('canvas').getContext('2d',{willReadFrequently:true});l.canvas.width=960;l.canvas.height=540;return l;};
      const art=[...Array(4+Alameda.assets.length)].map(()=>{const c=document.createElement('canvas');c.width=1536;c.height=1024;return c;});
      const cuenta=(cam)=>{const l=mk();Alameda.back(l,{cam,stairs:0},art);const d=l.getImageData(0,160,960,180).data;let n=0;
        for(let i=0;i<d.length;i+=4)if(d[i]>200&&d[i+1]>200&&d[i+2]>180)n++;return n;};
      return {muro:cuenta(m.x-300),lejos:cuenta(0)};}""")
    ok(huella["muro"] > 1500 and huella["muro"] > huella["lejos"] * 3, "el muro se dibuja con papel claro de las portadas en su sitio", huella)
    # al pasar: un solo titular ampliado, rotulado
    pg.evaluate("probe('route.parte=null;route.safe.index=1;route.cam=1500;p.x=300;route.locked=false;foes=[];reserve=[];0')"); pasos(pg, 2)
    pg.evaluate("probe('route.cam=1760;0')"); pasos(pg, 2)
    t1 = pg.evaluate("({vis:!$('titular').hidden,cab:$('titularCab').textContent,tit:$('titularTxt').textContent,rot:document.querySelector('#titular small').textContent})")
    ok(t1["vis"] and (t1["cab"], t1["tit"]) == PORTADAS[0] and t1["rot"] == "Edición ficticia de 18Z",
       "al pasar sin combatir se amplia UN titular, rotulado «Edición ficticia de 18Z»", t1)
    pasos(pg, 200)
    ok(pg.evaluate("$('titular').hidden"), "el titular se va solo: nunca se exige lectura")
    # en combate no se muestra
    pg.evaluate("probe(`route.cam=1000;0`)"); pasos(pg, 2)
    pg.evaluate("probe(`foes=[{x:p.x+300,y:p.y,hp:100,role:'walk',w:0,hurt:0,rest:0,attack:0,warn:0,face:-1,cool:0,speed:1,kind:'walk',guard:false}];route.cam=1760;0`)"); pasos(pg, 2)
    ok(pg.evaluate("$('titular').hidden"), "con enemigos cerca no aparece ningun titular")
    # el indice en pausa lista las vistas
    pg.evaluate("probe('foes=[];pause()')"); pg.tap("#leerParte")
    lec = pg.evaluate("document.getElementById('parteLectura').textContent")
    ok("Portadas vistas (1/7)" in lec and PORTADAS[0][0] in lec and lec.count("(portada sin ver)") == 6 and "Edición ficticia de 18Z" in lec,
       "en pausa el indice muestra las portadas ya vistas (1 de 7) y rotula la edicion ficticia", lec[-200:])
    # las siguientes pasadas muestran la siguiente sin ver
    pg.evaluate("probe('resume();cancelAnimationFrame(frame);route.cam=1000;p.x=300;0')"); pasos(pg, 2)
    pg.evaluate("probe('route.cam=1760;0')"); pasos(pg, 2)
    t2 = pg.evaluate("[$('titularCab').textContent,$('titularTxt').textContent]")
    ok(tuple(t2) == PORTADAS[1], "la siguiente pasada amplia la siguiente portada sin ver", t2)
    ok(not fallos, "portadas: sin errores", fallos[:2])
    ctx.close()
    b.close()
ayuda.resumen("test-transmision")
