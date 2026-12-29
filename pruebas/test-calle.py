"""B157 · La Alameda del ilustrador: fachadas, lo que quedó botado, los puestos, los vecinos, los golpes y quien se levanta.

 · la Casa Central de la Católica entra entre el GAM y la plaza SIN alargar la calle: mide lo mismo, y las peleas y los controles están donde estaban;
 · nada tapa lo que se lee ni lo que se usa: los diarios, los televisores, la bajada del Metro, la estatua ni el letrero del agua;
 · la Torre Entel, la Virgen del San Cristóbal y la torre del oriente asoman DETRÁS de los edificios, que no cambiaron;
 · el tendido y quien sale por la vitrina usan su dibujo, en orden, con los pies donde pisa. Es uno de los tres que ya venían: no llega nadie más;
 · el golpe del ilustrador reemplaza a la estrella, cuadro por cuadro, y no cambia daño, pausa ni sonido. Sin su hoja se ve la estrella;
 · los dos vecinos corren al poniente, de a uno, por detrás de la pelea; el humo va siempre hacia adelante;
 · sin las hojas nuevas se juega igual, y con movimiento reducido todo queda quieto.
"""
import json, re
from pathlib import Path
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
import ayuda
from ayuda import ok

R = Path(ayuda.RAIZ); lee = lambda r: (R / r).read_text(encoding="utf-8")
P = json.loads(re.search(r"/\*piezas\*/const PIEZAS=(\{.*?\}),DENS=", lee("game/calle.js")).group(1)); V = json.loads(re.sub(r"(\w+):\[\[", r'"\1":[[', re.search(r"/\*levanta\*/const V=(\{.*?\});/\*fin\*/", lee("game/laminas.js")).group(1)))
PESO = {"calle-01": 620, "alameda-chile-02": 200, "alameda-uc-01": 110, "levanta-01": 380, "golpes-01": 140}; ABIERTA = {"calle-01": 10, "levanta-01": 6.5, "golpes-01": 1.5}
H = {n: np.asarray(Image.open(R / f"assets/{n}.webp").convert("RGBA")) for n in PESO}
ok(all((R / f"assets/{n}.webp").stat().st_size < k * 1024 for n, k in PESO.items()) and all(H[n].size < m * 1e6 for n, m in ABIERTA.items()), "las hojas nuevas pesan poco, cerradas y abiertas", {n: [(R / f"assets/{n}.webp").stat().st_size // 1024, H[n].size // 1000] for n in H})
tinta = lambda h, q: (H[h][q[1]:q[1] + q[3], q[0]:q[0] + q[2], 3] > 128).mean()
ok(set(P) == {"micro", "sillas", "volantines", "choque", "verde", "rojo", "tambores", "fonda", "patrulla", "vallas", "mote", "flores", "lustrabotas", "paradero", "farol", "escano", "quiosco", "sopaipillas", "tele", "carro", "humo", "volantin", "papel"} and [len(P[k]) for k in ("tele", "carro", "humo", "volantin", "papel")] == [4, 4, 6, 6, 6] and all(tinta("calle-01", q) > .03 for l in P.values() for q in l), "están todas las piezas de la calle, con dibujo", {k: len(v) for k, v in P.items()})
ok({k: len(v) for k, v in V.items()} == {"suelo": 8, "ventana": 8, "puno": 6, "patada": 6, "roto": 6} and all(tinta("levanta-01", q) > .25 for k in ("suelo", "ventana") for q in V[k]), "oficinista y obrero, cuatro cuadros cada uno para el suelo y la vitrina; seis por golpe", {k: len(v) for k, v in V.items()})

# ---------- lo que asoma a lo lejos ----------
for n, cajas, y0 in (("centro", [(305, 0, 357, 128)], 128), ("oriente", [(675, 540, 850, 700), (985, 480, 1110, 690)], 700)):
    a, b = (np.asarray(Image.open(R / p).convert("RGB")).astype(int) for p in (f"arte/maquetas/alameda/alameda-{n}.webp", f"assets/alameda-{n}-02.webp")); d = np.abs(a - b).sum(-1); f = np.ones(d.shape, bool)
    for x0, y, x1, y1 in cajas: f[y:y1, x0:x1] = False
    ok(all((d[y:y1, x0:x1] > 90).mean() > .06 for x0, y, x1, y1 in cajas) and (d[f] > 120).mean() < .002, f"{n}: aparece lo de lejos y el resto del dibujo es el de siempre", [[round(float((d[y:y1, x0:x1] > 90).mean()), 3) for x0, y, x1, y1 in cajas], float((d[f] > 120).mean())])
a, b = (np.asarray(Image.open(R / p).convert("RGB")).astype(int) for p in ("arte/maquetas/alameda/alameda-oriente.webp", "assets/alameda-oriente-02.webp"))
delante = {"el edificio de adelante": (740, 670, 774, 695), "el pedestal": (600, 640, 660, 700)}
hoja = (a[..., 1] > a[..., 2] + 14) & (a[..., 0] < 200); hoja[:, :775] = hoja[:, 1150:] = hoja[:615] = hoja[700:] = False
ok(np.abs(a - b)[hoja].mean() < 9 and hoja.sum() > 1500 and all(np.abs(a[y:y1, x:x1] - b[y:y1, x:x1]).mean() < 9 for x, y, x1, y1 in delante.values()), "el cerro va detrás de los edificios, del pedestal y de las palmas", {"palmas": [round(float(np.abs(a - b)[hoja].mean()), 1), int(hoja.sum())]} | {k: round(float(np.abs(a[y:y1, x:x1] - b[y:y1, x:x1]).mean()), 1) for k, (x, y, x1, y1) in delante.items()})

SRC = lee("demo.js").replace("  return {open,prepare", "window.probe=f=>eval(f); return {open,prepare"); T = lee("pruebas/test-entradas.py"); BASE = T[T.index('BASE = """') + 10:]; BASE = BASE[:BASE.index('"""')]
OJO = """const ve=f=>{const l=[],o=CanvasRenderingContext2D.prototype.drawImage;CanvasRenderingContext2D.prototype.drawImage=function(i,...a){const q=i===Zombis.levanta?['suelo','ventana']:i===Laminas.golpes?['puno','patada','roto']:0;
  if(q&&this===ctx){const m=this.getTransform();for(const s of q){const n=Laminas.V[s].findIndex(b=>b[0]===a[0]&&b[1]===a[1]);if(n>=0)l.push([s,n,Math.sign(m.a),Math.round((m.d*(a[5]+a[7])+m.f)/scale),Math.round((m.a*(a[4]+a[6]/2)+m.e)/scale)]);}}return o.call(this,i,...a);};
  try{f();}finally{CanvasRenderingContext2D.prototype.drawImage=o;}return l;};const pinta=()=>{next=0;draw();};"""

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox"]); fallos = []

    def nueva(sin=(), **o):
        pg = b.new_page(viewport={"width": 960, "height": 540}, **o); pg.set_default_timeout(15000); pg.on("pageerror", lambda e: fallos.append(str(e))); pg.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript", body=SRC))
        for n in sin: pg.route(f"**/assets/{n}*", lambda r: r.abort())
        pg.goto(ayuda.servidor(abiertas=True)); pg.wait_for_timeout(300); pg.evaluate("ended||toTitle(true)"); pg.wait_for_selector("#title.ready")
        pg.evaluate("async()=>{Alameda.save('lamon',null);await Arena.open(GRILLA.find(x=>x.id==='lamon'),'alameda');probe('cancelAnimationFrame(frame)');Historia.abierta&&Historia.saltar();probe('cancelAnimationFrame(frame)');}"); pg.wait_for_timeout(500); return pg

    run = lambda pg, js: pg.evaluate("s=>probe(s)", "(()=>{" + BASE + OJO + js + "})()")
    pg = nueva()

    # ---------- la calle mide lo mismo ----------
    r = pg.evaluate("()=>[Alameda.length,Alameda.sectors.map(s=>[s.start,s.width,s.gate]),Alameda.cercos.map(c=>[c.id,c.x??c.puerta??0]),Alameda.create('lamon',false).safe.mapa]")
    ok(r[0] == 9300 and r[1] == [[0, 1600, 570], [1600, 2600, 2250], [4200, 1800, 4700], [6000, 2200, 7170], [8200, 1100, 8610]] and len(r[2]) == 6 and r[3] == 2, "la calle mide lo de siempre: ni una cuadra más, ni una pelea corrida, ni un control que migrar", r)
    r = pg.evaluate("()=>{const l=[];for(let x=0;x<9300;x+=10){const n=Alameda.lugar(x);if(l.at(-1)?.[0]!==n)l.push([n,x]);}return l}")
    ok([q[0] for q in r] == ["La Moneda", "Galería BCD", "Universidad de Chile", "Biblioteca Nacional", "Santa Lucía", "El Kioskito", "GAM", "Universidad Católica", "Plaza Baquedano", "Metro Baquedano"] and 6500 <= r[7][1] <= 6600 and 500 < r[8][1] - r[7][1] < 600, "la Católica está entre el GAM y la plaza, y ninguno de los dos se fue", r)

    # ---------- nada tapa lo que se lee ni lo que se usa ----------
    C = pg.evaluate("()=>[...Calle.COSAS,...Calle.PUESTOS].map(c=>{const b=Calle.caja(c[1]);return [c[1],c[0]+(c[2]===1?-b[0]-b[2]:b[0]),b[2],b[1]+b[3]]})"); Z = pg.evaluate("()=>[Alameda.muro.x,Alameda.muro.x+Alameda.muro.w,Alameda.bcd.x,Alameda.bcd.x+Alameda.bcd.w,Laminas.LETRERO.x]")
    libre = lambda a, z: [c[0] for c in C if c[1] + c[2] > a and c[1] < z]
    ok(not libre(Z[0], Z[1]) and not libre(Z[2], Z[3]) and not libre(8570, 8900) and not libre(2330, 2550) and not libre(Z[4] - 62, Z[4] + 62), "ni los diarios, ni los televisores, ni la bajada del Metro, ni la estatua, ni el letrero del agua quedan tapados", [libre(Z[0], Z[1]), libre(Z[2], Z[3]), libre(8570, 8900), libre(2330, 2550), libre(Z[4] - 62, Z[4] + 62)])
    ok(all(c[3] <= 4 for c in C), "y todo se apoya en la vereda: nada baja a donde se pelea", [c for c in C if c[3] > 4])
    ok(len(C) >= 20 and all(any(x < c[1] + c[2] / 2 < x + 960 for c in C) for x in range(0, 8400, 120)), "en cada pantalla de la calle hay algo", len(C))

    # ---------- quien se levanta ----------
    r = run(pg, "const o=[];pelea('alameda',0,1);foes=[];reserve=[];o.push(ve(pinta).filter(q=>q[0]==='suelo'));for(const heavy of [false,true])for(const face of [-1,1]){const e=uno(520,440,{heavy,face,dir:1,nace:{de:'suelo',t:0}});foes=[e];route.salio={'0.840':1};o.push([0,12,26,27,45,46,63].map(t=>{e.nace.t=t;return ve(pinta).filter(q=>q[0]==='suelo')[0];}));}return o;")
    ok(len(r[0]) == 1 and r[0][0][1] == 0, "el que está tirado se ve tendido, con los ojos cerrados", r[0])
    ok([[q[1] for q in l] for l in r[1:]] == [[1, 1, 1, 2, 2, 3, 3]] * 2 + [[5, 5, 5, 6, 6, 7, 7]] * 2, "abre los ojos, se sienta y se para: cada uno con su dibujo, y sin volver atrás", r[1:])
    ok(all(abs(q[3] - 440) <= 5 for l in r[1:] for q in l) and all(q[2] == 1 for q in r[1]) and [q[2] for q in r[2]][-1] == -1, "pisa donde corresponde, y ya de pie mira a quien juega", r[1:3])

    # ---------- por la vitrina de los volantines ----------
    r = run(pg, """const s=Alameda.sectors,sale=[...Alameda.cercos.flatMap(c=>c.olas.flat()),...s.flatMap(q=>q.waves.flat())].filter(q=>q.de==='ventana'),c=Alameda.cercos.find(c=>c.olas.flat().some(q=>q.de==='ventana')),v=Calle.COSAS.find(q=>q[1]==='volantines'),b=Calle.caja('volantines');
      const e=uno(505,428,{face:-1,nace:{de:'ventana',t:0}});pelea('alameda',1,1);route.cam=1080;foes=[e];reserve=[];const o=[0,17,18,33,34,45,46,57,58,69].map(t=>{e.nace.t=t;return ve(pinta).filter(q=>q[0]==='ventana')[0];});
      const pega=t=>{const f=uno(505,428,{nace:{de:'ventana',t}});damage(f,18,1,'hit');return f.hp;};
      return [sale.length,c.olas.flat().map(q=>q.role||q),sale[0].x>v[0]+b[0]+30&&sale[0].x<v[0]+b[0]+b[2]-30,o,[pega(10),pega(40),pega(46)],Entradas.DURA.ventana,Entradas.VITRINA-Calle.PIE];""")
    ok(r[0] == 1 and r[1] == ["walk", "walk", "runner"] and r[2], "uno solo sale por la vitrina, y es uno de los tres que ya venían: ni uno más, y con el mismo papel", r[:3])
    ok([q[1] for q in r[3]] == [0, 0, 1, 1, 2, 2, 2, 2, 3, 3] and r[3][3][3] <= 372 and all(abs(q[3] - 428) <= 6 for q in r[3][6:]) and r[4] == [36, 36, 18] and r[5] <= 72 and -45 < r[6] < -15, "asoma detrás del vidrio, se apoya, cae de rodillas y se para; se le puede pegar desde que cae", r[3:])
    r = run(pg, "pelea('alameda',1,1);foes=[];reserve=[{role:'walk',edge:1,at:0,y:428,de:'ventana',mx:route.cam+500,clave:'x'}];reinforce();const e=foes[0];let ataca=0,n=0;while(e.nace&&n<200){salvo();tick();n++;if(e.nace&&(e.wind||e.attack||e.warn))ataca++;}return [e.traza,n,ataca,e.y,Math.abs(e.x-500)<90]")
    ok(r[0] is None and 66 <= r[1] <= 74 and r[2] == 0 and r[3] == 428 and r[4], "mientras sale no ataca, y siempre es el oficinista, que es a quien se dibujó", r)

    # ---------- los golpes ----------
    r = run(pg, """const o=[],n=o=>JSON.stringify(o);pelea('alameda',0,1);reserve=[];
      for(const [k,dir] of [['hit',1],['hit',-1],['kick',1],['kick',-1]]){bursts=[];freeze=0;const e=uno(520,430,{hp:300,face:-dir});foes=[e];p.x=520-60*dir;p.face=dir;p.combo=0;const hp=e.hp;damage(e,18,dir,k);const c=freeze;o.push([[0,.03,.06,.085,.11,.14].map(q=>{bursts[0].life=.16-q;return ve(pinta).filter(q=>['puno','patada','roto'].includes(q[0])).map(q=>q.slice(0,3));}),bursts.length,hp-e.hp,c]);}return o;""")
    ok(all([q[0][1] for q in x[0]] == [0, 1, 2, 3, 4, 5] and all(len(q) == 1 for q in x[0]) for x in r) and [x[0][0][0][0] for x in r] == ["puno", "puno", "patada", "patada"] and [x[0][0][0][2] for x in r] == [1, -1, 1, -1], "puño y patada: seis cuadros, uno a la vez, hacia donde va el golpe", r)
    ok([x[1:] for x in r] == [[1, 18, 2]] * 2 + [[1, 18, 3]] * 2, "la misma chispa, el mismo daño y la misma pausa de siempre", [x[1:] for x in r])
    r = run(pg, "pelea('alameda',0,1);foes=[];reserve=[];bursts=[{x:400,y:300,color:'#fff',life:.15,que:'roto',dir:1},{x:400,y:300,color:'#a8683a',life:.15,astilla:true}];const con=ve(pinta).filter(q=>q[0]==='roto').length,h=Laminas.golpes;let estrellas=0;const f=ctx.fill;ctx.fill=function(...a){if(this.fillStyle==='#fffde2')estrellas++;return f.apply(this,a);};pinta();const a=estrellas;Laminas.golpes=null;try{pinta();}finally{Laminas.golpes=h;delete ctx.fill;}return [con,a,estrellas];")
    ok(r == [1, 0, 2], "lo que se rompe salta en astillas dibujadas, sin otra estrella encima; y sin esa hoja vuelven las estrellas", r)

    # ---------- los vecinos y el humo ----------
    r = run(pg, """pelea('alameda',3,1);foes=[];reserve=[];route.publico=null;const v={},m=[];let juntos=0;for(let i=0;i<9000;i++){route.paso=i;if(route.publico)route.publico.espera=0;Publico.paso(route,via,[],p);const l=route.publico.l.filter(q=>q.vecino);juntos=Math.max(juntos,l.length);for(const q of l){v[q.vecino]=(v[q.vecino]||0)+(q.t<2?1:0);if(q.dir!==-1||q.y>381||q.modo!=='corre')m.push([q.vecino,q.dir,q.y]);}}return [v,juntos,m.length,kills];""")
    ok(set(r[0]) == {"tele", "carro"} and r[1] == 1 and r[2] == 0 and r[3] == 0, "la señora que salvó la tele y el del carro pasan de a uno, siempre al poniente y por detrás de la pelea", r)
    r = run(pg, """pelea('alameda',3,1);foes=[];reserve=[];const o=ctx.drawImage,h=art[4+via.assets.indexOf('calle-01')],s=[];let l=[];ctx.drawImage=function(i,...a){if(i===h){const n=Calle.PIEZAS.humo.findIndex(b=>b[0]===a[0]&&b[1]===a[1]);if(n>=0)l.push([n,a[5]+a[7]]);}return o.call(this,i,...a);};
      try{route.cam=1700;for(let t=0;t<420;t+=5){route.paso=t;l=[];Calle.fuego(ctx,{...route,paso:t},h);s.push(l.map(q=>q[0]));}}finally{delete ctx.drawImage;}return s;""")
    vuelve = sum(1 for a, c in zip(r, r[1:]) for x, y in zip(a, c) if y < x and not (x >= 4 and y == 0))
    ok(all(len(x) == 3 for x in r) and vuelve == 0 and {n for x in r for n in x} == set(range(6)), "el humo nace, crece y se deshace: nunca vuelve atrás", [vuelve, r[:3]])
    pg.close()

    # ---------- sin las hojas nuevas, y con movimiento reducido ----------
    q = nueva(sin=("levanta-01", "golpes-01", "zombi-oficinista", "zombi-obrero"))
    r = run(q, "const c=[];pelea('alameda',0,1);const e=uno(560,430);foes=[e,uno(700,440,{nace:{de:'suelo',t:20},dir:1}),uno(300,428,{nace:{de:'ventana',t:20}})];reserve=[];pinta();const hp=e.hp;p.x=500;p.face=1;damage(e,18,1,'hit');pinta();paso(90,salvo);return [hp-e.hp,!!Zombis.levanta,!!Laminas.golpes,Object.keys(Zombis.base).length,foes.every(f=>!f.nace)];")
    ok(r == [18, False, False, 0, True] and not fallos, "si las hojas nuevas no llegan se pelea igual, con los dibujos de siempre", [r, fallos[:2]]); q.close()
    q = nueva(reduced_motion="reduce"); r = run(q, "const f=()=>{pinta();return ctx.getImageData(0,0,ctx.canvas.width,ctx.canvas.height).data;};const o=[];for(const cam of [0,1100,3100,7000]){pelea('alameda',3,1);foes=[];reserve=[];route.cam=cam;const a=f();let peor=0;for(const d of [11,11,60]){steps+=d;route.paso+=d;const c=f();let n=0;for(let i=0;i<a.length;i+=4)if(Math.abs(a[i]-c[i])+Math.abs(a[i+1]-c[i+1])>30)n++;peor=Math.max(peor,n);}o.push(peor/(a.length/4));}return o;")
    ok(max(r) < .0005, "con movimiento reducido no se mueve ni el humo, ni los papeles, ni las banderas", r); q.close()
    ok(not fallos, "sin errores", fallos[:3]); b.close()
ayuda.resumen("test-calle")
