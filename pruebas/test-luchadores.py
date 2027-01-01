"""B159 · Los luchadores que vienen del encargo 7, de punta a punta. La Soa Jané, El Papito, La Abuela y La Fiera pasan por lo mismo.

 · trae todo lo suyo (trece archivos convertidos), pisa donde pisan los demás y sus golpes salen hacia adelante;
 · el poder tiene su pose en cada paso, el objeto se ve una sola vez y las reglas son las que se probaron con cuerpo prestado;
 · toma las seis armas con sus dos manos, quieto, golpeando y caminando, y no se corta por la cintura;
 · comenta las veinte páginas con su cara y su voz;
 · la selección los recibe sin que nadie quede fuera, encima de otro o imposible de tocar, y las flechas llegan a todos;
 · se guarda y se sigue una partida suya;
 · y la gallina de La Fiera es una sola: o acompaña, o va en el brazo, o vuela. Nunca dos, nunca ninguna, y a la pelea no le cambia nada.
"""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image
import ayuda
from ayuda import ok

R = Path(ayuda.RAIZ)
INY = (R / "demo.js").read_text(encoding="utf-8").replace("  return {open,prepare", "window.probe=f=>eval(f);return {open,prepare")
NUEVOS = {"soajane": dict(ability="guagua", objeto="objeto-soajane-01", tabla="GUAGUA", series={"burbuja": 6, "sentada": 1, "gatea": 1, "estela": 8}, tres=[20, 20, 20], dos=[20, 20]),
          "papito": dict(ability="panal", objeto="objeto-papito-01", tabla="PANAL", series={"vuelo": 4, "abre": 1, "nube": 3, "estela": 4, "gotas": 3}, tres=[36, 18, 18], dos=[18, 18]),
          "abuela": dict(ability="plumas", objeto="objeto-abuela-01", tabla="PLUMAS", series={"vuelo": 4, "dobla": 1, "cae": 3, "estela": 4, "chispa": 6}, tres=[14, 14, 0], dos=[14, 0]),
          "fiera": dict(ability="gallina", objeto="objeto-fiera-01", tabla="GALLINA", series={"vuelo": 4, "patas": 1, "pico": 1, "vuelta": 2, "espera": 4, "estela": 2, "regreso": 2, "golpe": 3}, tres=[36, 0, 0], dos=[36, 0])}      # el pañal: 18 al caer y 18 a los dos segundos, a quien esté en la nube; los de atrás entran caminando y el primero alcanza a salir. Quietos se mide en test-nuevos
ESPIA = """window.V=[];{const o=CanvasRenderingContext2D.prototype.drawImage;CanvasRenderingContext2D.prototype.drawImage=function(i,...r){const n=(i.src||'').match(/assets\\/([\\w\\/-]+)\\.webp/)?.[1];if(n)V.push([n,r.slice(0,4).join()]);return o.call(this,i,...r)};}"""

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox"])

    def nueva(w=844, h=390, sin=None, quieto=False):
        pg = b.new_context(viewport={"width": w, "height": h}, is_mobile=True, has_touch=True, reduced_motion="reduce" if quieto else "no-preference").new_page(); pg.set_default_timeout(15000); pg.fallos = []
        pg.on("pageerror", lambda e: pg.fallos.append(str(e))); pg.add_init_script(ESPIA); pg.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript", body=INY))
        if sin: pg.route(f"**/{sin}*", lambda r: r.abort())
        pg.goto(ayuda.servidor(abiertas=True)); pg.evaluate("ended||toTitle(true)"); pg.wait_for_selector("#title.ready"); return pg
    def abre(pg, q):
        pg.evaluate("async id=>{if(probe('mode')!=='off')probe('exit()');const s=Alameda.create(id,false).safe;Alameda.save(id,{...s,index:3,kills:13});await Arena.open(GRILLA.find(x=>x.id===id),true)}", q)
        pg.wait_for_function("probe('!!lamina&&!!piezas')")
    MESA = "const nace=(...l)=>{foes=l.map(x=>({x,y:430,hp:200,face:-1,runner:false,heavy:false,guard:false,cool:99,wind:0,hurt:0,stride:0,attack:0,dash:0,warn:0,rest:0,push:0}));reserve=[];};route.locked=true;Object.assign(p,{x:300,y:430,face:1,inv:0,hp:100,eq:null,arma:null,attack:0,cool:0,hurt:0,moving:false,magic:0});clearInput();cards=[];bursts=[];"
    run = lambda pg, js: pg.evaluate("s=>probe(s)", "(()=>{cancelAnimationFrame(frame);" + js + "})()")

    pg = nueva()
    for q, N in NUEVOS.items():
        nom = pg.evaluate("q=>GRILLA.find(h=>h.id===q)?.nom", q)
        # ---------- 1 · todo lo suyo ----------
        falta = [f for f in [f"{p}-{q}" for p in ("p", "f", "combate", "camina", "cuerpo")] + [f"piezas-{q}-01", f"pose-{q}-01", N["objeto"], f"vispera/nota-{q}"] + [f"gestos/{q}-{i}-01" for i in range(1, 5)] if not (R / f"assets/{f}.webp").exists()]
        ok(nom and not falta, f"{q}: están sus trece archivos en el juego", falta)
        ficha = pg.evaluate("q=>{const h=GRILLA.find(h=>h.id===q);return [h.ability,!!h.nuevo,PROXIMOS.includes(h.nom),!!h.p?.startsWith?.('nuevo'),ICONOS.includes(q)]}", q)
        ok(ficha == [N["ability"], False, False, False, True], f"{nom}: se elige con su poder y su icono, y ya no figura entre los que faltan", ficha)
        abre(pg, q); A = Image.open(R / f"assets/combate-{q}.webp").convert("RGBA").getchannel("A").point(lambda v: 255 if v > 120 else 0)
        c = run(pg, "return [atlas[hero.id],offsets[hero.id],Laminas.T[hero.id],Nuevos.%s,Cuerpos.DATOS[hero.id].caja]" % N["tabla"]); cajas, corre, P, O, caja = c
        cel = [A.crop((x, y, x + w, y + h)) for x, y, w, h in cajas]
        ok(all(340 <= k.getbbox()[3] - k.getbbox()[1] <= 352 for k in cel), f"{nom}: las seis poses miden lo mismo que las de los demás", [k.getbbox() for k in cel])
        # dónde queda el pie de apoyo, en unidades desde el origen
        def pie(i, lado):
            k = cel[i]; w, h = k.size; f = k.crop((0, h - 14, w, h)).getbbox(); u = 177 / h; t = [x for x in range(w) if k.crop((x, h - 14, x + 1, h)).getbbox()]; corte = next((j for j in range(1, len(t)) if t[j] - t[j - 1] > 6), len(t)); g = t[:corte]
            return round(-w * u / 2 + corre[i] + (g[0] if lado == "atras" else (g[0] + g[-1]) / 2) * u)
        ok(all(abs(pie(i, "atras") - pie(0, "atras")) <= 5 for i in (3, 5)) and all(abs(pie(i, "medio")) <= 7 for i in (2, 4)), f"{nom}: al pegar no patina: el pie de atrás se queda, y al patear el de apoyo está bajo el cuerpo", [pie(0, "atras"), pie(3, "atras"), pie(5, "atras"), pie(2, "medio"), pie(4, "medio")])
        ok(len(P) == 8 and {k: len(v) for k, v in O.items()} == N["series"] and caja == cajas[3][2:], f"{nom}: ocho poses de poder, su objeto completo y el cuerpo armado sobre la misma pose del puño", [len(P), {k: len(v) for k, v in O.items()}, caja])

        # ---------- 2 · el poder ----------
        VE = "const ve=()=>{V=[];draw();const f=(n,T)=>V.filter(v=>v[0]===n).map(v=>T.findIndex(q=>q.slice(0,4).join()===v[1]));return [f('pose-'+hero.id+'-01',Laminas.T[hero.id]),V.filter(v=>v[0]==='%s').length,V.filter(v=>v[0]==='combate-'+hero.id).length];};" % N["objeto"]
        r = run(pg, MESA + VE + """nace(470,600,720);press('hit');const o=[];for(let i=0;i<15;i++)tick();o.push(ve());for(let i=0;i<40;i++)tick();o.push(ve());let n=0;while(!cards.length&&n++<90)tick();const e=[];for(let i=0;i<30;i++){freeze=0;e.push(ve());tick();}release('hit');for(let i=0;i<190;i++){freeze=0;e.push(ve());tick();}return [o,e,foes.map(f=>200-f.hp),cards.length,ve()]""")
        ok(r[0][0] == [[0], 0, 0] and r[0][1] == [[1], 0, 0], f"{nom}: mientras carga tiene el objeto en las manos, dibujado una sola vez", r[0])
        poses = [e[0][0] for e in r[1] if e[0]]
        sin = [x for i, x in enumerate(poses) if not i or x != poses[i - 1]]
        ok((sin == [2, 3, 4, 5, 6, 7] or set(sin) >= {3, 4, 5, 6}) and sin == sorted(set(sin)) and all(e[1] >= 1 for e in r[1][1:20]), f"{nom}: suelta, sigue el vuelo y vuelve a la guardia, en orden, y el objeto va por su cuenta", poses)
        ok(r[2] == N["tres"] and r[3] == 0 and r[4][0] == [] and r[4][1] == (q == "fiera") and r[4][2] == 1, f"{nom}: pega lo que manda su regla, y al terminar no queda nada en el aire" + (": la gallina ya está a su lado" if q == "fiera" else ""), [r[2], r[3], r[4]])
        r = run(pg, MESA + VE + "nace(700);press('hit');for(let i=0;i<30;i++)tick();hurtPlayer({face:-1},5);return [ve(),(()=>{for(let i=0;i<60;i++)tick();press('right');tick();const v=ve();clearInput();return v})()]")
        ok(r[0][0] == [] and r[1][0] == [], f"{nom}: si le pegan o camina, vuelve en ese mismo paso a su dibujo normal", r)

        r = run(pg, MESA + "const o=A.fx,l=[];A.fx=function(...a){l.push(a[0]);return o.apply(this,a);};nace(900);p.dodge=p.dodgeCool=0;press('dodge');release('dodge');A.fx=o;const v=p.dodge>0;for(let i=0;i<80;i++)tick();return [v,l.includes('swish'),l.includes('silba')]")
        ok(r == [True, True, q == "papito"], f"{nom}: esquiva" + (" silbando" if q == "papito" else ", y el silbido es solo de El Papito"), r)

        # B162 · La Abuela esquiva corriendo con los brazos hacia atrás: es su tercer dibujo de marcha, y caminando no aparece nunca. A los demás ese dibujo se les ve al caminar
        r = run(pg, MESA + "const T=()=>{V=[];draw();const W=marchaDe(art[1],atlas[hero.id][1]).W,v=[],o=ctx.drawImage;ctx.drawImage=function(i,...a){if(i===marchaDe(art[1],atlas[hero.id][1]).hoja)v.push(a[0]/W);return o.call(this,i,...a)};draw();delete ctx.drawImage;return v[0]??-1};nace(900);p.dodge=p.dodgeCool=0;press('dodge');release('dodge');const e=[];while(p.dodge>0){e.push(T());tick();}const armada=(()=>{for(let i=0;i<80;i++)tick();p.arma={id:'bate',usos:9};p.dodge=p.dodgeCool=0;press('dodge');release('dodge');const giro=()=>{const f=ctx.drawImage,g=[];ctx.drawImage=function(i,...a){if((i.src||'').includes('piezas-'+hero.id)){const m=ctx.getTransform();g.push(Math.round(Math.atan2(m.b,Math.abs(m.a))*100));}return f.call(this,i,...a)};draw();delete ctx.drawImage;return g.length?g[0]:null};const v=[T()];tick();tick();v.push(p.dodge>0,giro());for(let i=0;i<60;i++)tick();v.push(giro());p.arma=null;return v})();for(let i=0;i<80;i++)tick();const c=new Set();p.x=200;press('right');for(let i=0;i<90;i++){tick();c.add(T());}clearInput();return [[...new Set(e)],armada,[...c].sort()]")
        ok((r[0] == [3] if q == "abuela" else 3 not in r[0]) and r[1][:2] == [-1, True] and r[1][2] is not None and abs(r[1][2] - r[1][3]) <= 8 and (3 in r[2]) == (q != "abuela") and len(r[2]) >= 6, f"{nom}: " + ("esquiva con su corrida, y ese dibujo no se cuela al caminar ni cuando lleva un arma" if q == "abuela" else "camina con todos sus dibujos, y la corrida es solo de La Abuela"), r)

        # ---------- 3 · las armas ----------
        r = run(pg, MESA + """const o={};for(const [n,f] of [['bate',()=>p.arma={id:'bate',usos:9}],['letrero',()=>p.arma={id:'letrero',usos:9}],['semaforo',()=>p.arma={id:'semaforo',usos:9}],['terremoto',()=>p.eq=Equipo.nuevo('terremoto')],['parrilla',()=>p.eq=Equipo.nuevo('parrilla')],['bazuca',()=>p.eq=Equipo.nuevo('bazuca')],['cobre',()=>p.eq=Equipo.nuevo('cobre')]]){
          const c=[];for(const m of ['quieto','pega','camina']){Object.assign(p,{x:300,eq:null,arma:null,attack:0,cool:0,moving:false,tiro:-99});clearInput();nace(800);f();for(let i=0;i<14;i++)tick();if(m==='pega')press('hit');if(m==='camina')press('right');for(let i=0;i<5;i++)tick();V=[];draw();c.push(V.some(v=>v[0].includes(hero.id)));clearInput();for(let i=0;i<40;i++)tick();}o[n]=c;}return o""")
        ok(all(v == [True] * 3 for v in r.values()) and len(r) == 7, f"{nom}: se dibuja con las seis armas y el casco: quieto, usándolas y caminando", r)
        # la cintura: en la estocada con bate no se ve el fondo entre el tronco y las piernas
        r = run(pg, MESA + """const T=[];for(const id of ['bate','semaforo']){Object.assign(p,{x:300,arma:{id,usos:9},attack:0,cool:0});nace(800);for(let i=0;i<14;i++)tick();press('hit');tick();release('hit');let peor=0;for(let k=0;k<26;k++){tick();const c=document.createElement('canvas');c.width=960;c.height=540;const q=ctx,g=c.getContext('2d',{willReadFrequently:true});ctx=g;try{sprite(p);}finally{ctx=q;}
          const d=g.getImageData(0,0,960,540).data,lleno=(x,y)=>d[(y*960+x)*4+3]>150;let hueco=0,corre=0;for(let y=330;y<400;y++){let n=0;for(let x=250;x<350;x++)if(lleno(x,y))n++;if(n<14){corre++;hueco=Math.max(hueco,corre);}else corre=0;}peor=Math.max(peor,hueco);}T.push(peor);clearInput();for(let i=0;i<60;i++)tick();}return T""")
        ok(max(r) <= 1, f"{nom}: ni con el bate ni con el semáforo se corta por la cintura", r)

        # ---------- 4 · su voz ----------
        r = pg.evaluate("""q=>{const h=GRILLA.find(x=>x.id===q),t=[...Historia.intro(h),...Historia.tele(h),...Historia.kiosco(Alameda.portadas,h)].map(p=>p.html||p.cuerpo||JSON.stringify(p)).join('');const c=[...t.matchAll(/data-cara=\\\\?"([\\w]+)-(\\d)/g)].map(m=>[m[1],+m[2]]);return [c.length,c.every(x=>x[0]===q),new Set(c.map(x=>x[1])).size,Historia.imagenNota(h)]}""", q)
        V = json.load(open(R / f"arte/maquetas/encargo7/voces/{q}.json", encoding="utf-8")); juego = (R / "game/historia.js").read_text(encoding="utf-8")
        ok(r[0] >= 17 and r[1] and r[2] == 4 and r[3].endswith(f"nota-{q}.webp"), f"{nom}: comenta los noticieros, el televisor y los diarios con sus cuatro caras, y lee la carta con sus manos", r)
        ok(len(V) == 20 and all(1 <= c <= 4 and len(t) <= 86 and json.dumps(t, ensure_ascii=False) in juego for c, t in V.values()) and len({t for _, t in V.values()}) == 20, f"{nom}: veinte frases suyas, distintas, que caben en dos líneas")

        # ---------- 5 · su partida ----------
        r = pg.evaluate("async q=>{probe('exit()');const s=Alameda.load(q);await Arena.open(GRILLA.find(x=>x.id===q),true);const a=[s&&s.index,probe('mode'),probe('route.safe.index'),probe('hero.id')];probe('exit()');Alameda.save(q,null);return a}", q)
        ok(r == [3, "fight", 3, q], f"{nom}: su partida se guarda y se sigue donde quedó", r)
        # ---------- 6 · sin su objeto y con movimiento reducido ----------
        s = nueva(sin=N["objeto"]); abre(s, q); r = run(s, MESA + "nace(470,600);castPower();for(let i=0;i<170;i++){freeze=0;tick();draw();}return [foes.map(f=>200-f.hp),cards.length]")
        ok(r == [N["dos"], 0] and not s.fallos, f"{nom}: si su objeto no llega, el poder pega igual y nada se cae", [r, s.fallos[:2]]); s.close()
        s = nueva(quieto=True); abre(s, q); r = run(s, MESA + "nace(900);castPower();const v=new Set();for(let i=0;i<9;i++){tick();V=[];draw();v.add(V.filter(x=>x[0]==='%s').map(x=>x[1]).join('|'));}return v.size" % N["objeto"])
        ok(r == 1, f"{nom}: con movimiento reducido el objeto no gira ni salpica", r); s.close()

    # ---------- B163 · la gallina de La Fiera ----------
    abre(pg, "fiera")
    # Cuántas gallinas hay en el cuadro: las sueltas (de su hoja) y las que vienen dibujadas en su brazo (poses 0, 1, 2, 6 y 7).
    CUENTA = "const G=Nuevos.GALLINA,CUERPO=['vuelo','patas','pico','vuelta','espera'].flatMap(k=>G[k]).map(q=>q.slice(0,4).join()),EN=[0,1,2,6,7].map(i=>Laminas.T.fiera[i].slice(0,4).join());const gallinas=()=>{V=[];draw();return [V.filter(v=>v[0]==='objeto-fiera-01'&&CUERPO.includes(v[1])).length,V.filter(v=>v[0]==='pose-fiera-01'&&EN.includes(v[1])).length];};"
    for quieto in (False, True):
        s = nueva(quieto=True) if quieto else pg; quieto and abre(s, "fiera")
        r = run(s, MESA + CUENTA + """let z=7;const az=()=>(z=(z*16807)%2147483647)/2147483647,mal=[],de={suelta:0,brazo:0,pica:0,herida:0};nace(620,760);p.x=400;
          for(let i=0,libre=0;i<1500;i++){freeze=0;p.hp=100;foes.forEach(f=>{f.hp=200;f.cool=99;f.x=Math.max(120,Math.min(880,f.x));});p.x=Math.max(120,Math.min(840,p.x));
            if(i>=libre){clearInput();const q=az();libre=i+(q<.4?170:45);if(q<.4)press('hit');else if(q<.5)press('left');else if(q<.6)press('right');else if(q<.7)press('kick');else if(q<.8)press('up');else if(q<.9){p.inv=0;hurtPlayer({face:-1},4);}else press('dodge');}
            tick();const n=gallinas(),c=cards.find(c=>c.type==='gallina');if(n[0]+n[1]!==1)mal.push([i,...n,c?.estado,p.kind,p.cool]);de[n[1]?'brazo':'suelta']++;if(c?.estado==='pica')de.pica++;if(p.hurt)de.herida++;}
          return [mal.length,mal.slice(0,5),de]""")
        ok(r[0] == 0 and all(v >= 10 for v in r[2].values()), "La Fiera: en 1.500 pasos de pelea hay siempre una gallina, y una sola" + (", también con movimiento reducido" if quieto else ""), r)
        if quieto: ok(not s.fallos, "sin errores", s.fallos[:2]); s.close()
    # es compañía: con ella y sin ella, los rivales y La Fiera hacen exactamente lo mismo
    PELEA = "nace(520,640);foes.forEach(f=>{f.cool=1;});p.inv=0;let z=3;const R=Math.random;Math.random=()=>(z=(z*16807)%2147483647)/2147483647;const l=[];press('right');for(let i=0;i<240;i++){freeze=0;tick();if(i===80)clearInput();l.push([p.x,p.hp,...foes.flatMap(f=>[f.x,f.y,f.hp])].map(v=>Math.round(v*10)).join());}Math.random=R;clearInput();"
    r = run(pg, MESA + PELEA + "return l"); q = run(pg, MESA + "const S=Nuevos.sigue;Nuevos.sigue=()=>{};try{" + PELEA + "return l}finally{Nuevos.sigue=S}")
    ok(r == q and len(set(r)) > 60, "La Fiera: la gallina que acompaña no pega, no recibe y no distrae a nadie", [i for i, (a, c) in enumerate(zip(r, q)) if a != c][:3])
    r = run(pg, MESA + """const o=[];for(const cara of [1,-1]){nace(cara>0?900:60);foes[0].hp=200;Object.assign(p,{x:480,face:cara});for(let i=0;i<90;i++)tick();const W=()=>Math.round((Nuevos.compa.W-piso()-p.x)*cara);const a=W();press(cara>0?'right':'left');const d=[];for(let i=0;i<60;i++){tick();d.push(W());}clearInput();for(let i=0;i<90;i++)tick();const b=W();p.inv=0;p.hp=100;hurtPlayer({face:-cara},4);p.hurt=9;for(let i=0;i<40;i++){p.hurt=9;Nuevos.sigue(mundoPoder);}const h=W();p.hurt=0;o.push([a,Math.min(...d),Math.max(...d),b,h]);}return o""")
    ok(all(-105 <= a <= -55 and -190 <= lo and hi <= -40 and abs(b - a) <= 20 and -40 <= h <= -8 for a, lo, hi, b, h in r), "La Fiera: espera detrás, la sigue de cerca al caminar y si le pegan se esconde entre sus piernas, a los dos lados", r)
    r = run(pg, MESA + """nace(800);for(let i=0;i<40;i++)tick();const X=()=>{const o=ctx.drawImage;let x=null;ctx.drawImage=function(i,...a){if(i===Nuevos.hoja)x=ctx.getTransform().e/scale;return o.call(this,i,...a)};draw();delete ctx.drawImage;return x;};
      const a=X(),W=Nuevos.compa.W;route.cam+=60;const c=X();route.cam-=60;return [Math.abs(a-(W-piso()))<2,Math.round(a-c),a<p.x&&a>p.x-140]""")
    ok(r == [True, 60, True], "La Fiera: la gallina está parada en el suelo, no pegada a la pantalla", r)
    # lanzar otra vez apenas se puede, con el rival lejos para que la vuelta sea larga. Una lata deja el poder listo al tiro (p.magic=0)
    r = run(pg, MESA + CUENTA + """nace(585);const mal=[];let lanza=0,toma=1;const viva=()=>cards.filter(c=>c.type==='gallina'&&!c.fin).length;let peor=0;press('hit');for(let i=0;i<900;i++){freeze=0;p.hp=100;p.x=300;Object.assign(foes[0],{hp:200,x:585,y:430,cool:99});tick();const n=cards.filter(c=>c.type==='gallina'&&c.age<=1&&!c.visto).length;if(n){cards.at(-1).visto=1;lanza++;release('hit');toma=0;}else if(!toma&&!p.cool&&!p.attack){p.magic=0;press('hit');toma=1;}peor=Math.max(peor,viva());const g=gallinas();if(g[0]+g[1]!==1)mal.push([i,...g]);}clearInput();
      cards=[];castPower();let k=0;while(cards[0].estado!=='vuelve'&&k++<300){foes[0].x=585;advanceEffects();}castPower();return [lanza,peor,mal.length,mal.slice(0,4),viva()]""")
    ok(r[0] >= 4 and r[1] == 1 and r[2] == 0 and r[4] == 1, "La Fiera: si la lanza de nuevo apenas puede, sigue habiendo una sola", r)

    # ---------- 7 · la selección ----------
    for w, h in ((844, 390), (640, 360), (1024, 768)):
        s = nueva(w, h); s.evaluate("SEL.entrar(true)"); s.wait_for_timeout(600)
        r = s.evaluate("""()=>{const c=[...document.querySelectorAll('#slots .slot')].map(e=>{const q=e.getBoundingClientRect();return [q.left,q.top,q.right,q.bottom]}),t=[...document.querySelectorAll('#p1Box,#back,#p1Hint')].map(e=>{const q=e.getBoundingClientRect();return [q.left,q.top,q.right,q.bottom]});
          const pisa=(a,b)=>a[0]<b[2]-1&&b[0]<a[2]-1&&a[1]<b[3]-1&&b[1]<a[3]-1,filas=c.map(q=>q[1]).sort((a,b)=>a-b).filter((y,i,l)=>!i||y-l[i-1]>30).length;      // el elegido va 4 px más arriba
          let mal=0;c.forEach((a,i)=>{c.forEach((b,j)=>{if(i<j&&pisa(a,b))mal++;});if(t.some(b=>pisa(a,b)))mal++;if(a[0]<0||a[2]>innerWidth||a[3]>innerHeight)mal++;});
          const n=4,medio=l=>(l[0][0]+l[l.length-1][2])/2;return {n:c.length,filas,mal,ancho:Math.min(...c.map(q=>q[2]-q[0])),alto:Math.min(...c.map(q=>q[3]-q[1])),centro:Math.max(...[1,2].map(j=>Math.abs(medio(c.slice(0,n))-medio(c.slice(n*j,n*(j+1))))))}}""")
        ok(r["filas"] == 3 and r["n"] == 12 and r["mal"] == 0 and r["ancho"] >= 60 and r["alto"] >= 74 and r["centro"] < 3, f"{w}×{h}: todos caben en tres filas centradas, sin taparse, y se tocan con el pulgar", r)
        if w == 844:
            r = s.evaluate("""()=>{const k=t=>document.dispatchEvent(new KeyboardEvent('keydown',{key:t,bubbles:true,cancelable:true})),cual=()=>[...document.querySelectorAll('#slots .slot')].findIndex(e=>e.getAttribute('aria-pressed')==='true'),n=GRILLA.length,C=4,o=[];document.querySelectorAll('#slots .slot')[0].click();
              const v=new Set();for(let i=0;i<n;i++){v.add(cual());k('ArrowRight');}o.push(v.size===n,cual()===0);k('ArrowLeft');o.push(cual()===n-1);k('ArrowUp');o.push(cual()===n-1-C);k('ArrowDown');o.push(cual()===n-1);
              for(let i=0;i<n;i++){slots.children[i].click();k('ArrowDown');o.push(cual()===(i+C<n?i+C:i));slots.children[i].click();k('ArrowUp');o.push(cual()===(i>=C?i-C:i));}return o}""")
            ok(all(r), "con las flechas se llega a todos y se vuelve: a los lados da la vuelta, y arriba y abajo cambia de fila", r)
        ok(not s.fallos, f"{w}×{h}: sin errores", s.fallos[:2]); s.close()
    ok(not pg.fallos, "sin errores de página", pg.fallos[:3]); b.close()

ayuda.resumen("test-luchadores")
