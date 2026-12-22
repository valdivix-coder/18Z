"""D06 · Las armas en los siete cuerpos.

La matriz de la ficha: 7 luchadores × 3 equipos × 2 orientaciones (42), cada una a las tres profundidades (381, 421 y 467), y
ademas las cuatro armas de la calle. Lo que se vigila:
 · cada cosa se cuelga de un punto MEDIDO en el dibujo (coronilla, cintura, puño de adelante): nada escrito a mano por luchador;
 · el arma se ve, va del lado que corresponde y cambia de lado al girar; el rostro queda libre;
 · los textos no se leen al reves; al caminar nada salta; en la patada la pistola y el bate no se van con la pierna;
 · lo que se lanza sale de la boca del tubo o de la mano, y el alcance y el daño son los de siempre;
 · al agotarse no queda rastro, y en pausa nada se mueve. Medir el cuerpo cuesta una vez, en la carga.
Que se vea BIEN no lo dice esta prueba: eso se mira en una captura.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
import ayuda
from ayuda import ok

INY = (Path(ayuda.RAIZ) / "demo.js").read_text(encoding="utf-8").replace("  return {open,prepare", "window.probe=f=>eval(f);return {open,prepare")
# `nace` deja la escena vacia y quieta; `huella` compara dos cuadros y dice cuanto cambio, hacia que lado y si toco la cara.
BASE = """const nace=(y,cara)=>{cancelAnimationFrame(frame);clearInput();reset();mode='fight';p.x=480;p.y=y;p.face=cara;foes=[];reserve=[];next=1e9;now=0;steps=500;draw();};
const foto=()=>{const n=next;next=0;draw();next=n;return ctx.getImageData(0,0,ctx.canvas.width,490*scale);};
const ancla=(i=0)=>{const c=anclas.get(art[1]).fijas[i],b=atlas[hero.id][i],z=hondo(p.y),e=177*z/b[3],P=q=>[p.x+p.face*(-b[2]*e/2+offsets[hero.id][i]+q[0]*e),p.y-177*z+4+q[1]*e];return {z,cima:P(c.cima),cinta:P(c.cinta),mano:P(c.mano)};};
const huella=(a,b,c)=>{let n=0,sx=0,cara=0,arriba=0;const W=a.width,x0=c.cima[0],y0=c.cima[1];for(let y=(p.y-205)*scale|0;y<a.height;y++)for(let x=(p.x-190)*scale|0;x<(p.x+190)*scale;x++){const i=(y*W+x)*4;
  if(Math.abs(a.data[i]-b.data[i])+Math.abs(a.data[i+1]-b.data[i+1])+Math.abs(a.data[i+2]-b.data[i+2])>30){n++;const X=x/scale,Y=y/scale;sx+=X;const u=(X-x0)*p.face/c.z,v=(Y-y0)/c.z;if(u>-6&&u<13&&v>9&&v<33)cara++;}}
  return {n:Math.round(n/scale/scale/c.z/c.z),lado:n?(sx/n-p.x)*p.face:0,cara};};"""

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox"])
    pg = b.new_page(viewport={"width": 960, "height": 540}); pg.set_default_timeout(15000)
    fallos = []; pg.on("pageerror", lambda e: fallos.append(str(e)))
    pg.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript", body=INY))
    pg.goto(ayuda.servidor()); pg.wait_for_timeout(300); pg.evaluate("ended||toTitle()"); pg.wait_for_selector("#title.ready")
    run = lambda js: pg.evaluate("s=>probe(s)", "(()=>{" + BASE + js + "})()")
    HS = pg.evaluate("GRILLA.filter(h=>h.power).map(h=>h.id)")
    ok(len(HS) == 7, "siete luchadores", HS)
    for h in HS:
        pg.evaluate("async h=>{if(probe('mode')!=='off')probe('exit()');await Arena.open(GRILLA.find(x=>x.id===h),false);}", h)
        # ---------- las medidas ----------
        m = run("nace(421,1);const c=anclas.get(art[1]),o=[];for(const i of [0,3]){const a=ancla(i);o.push([a.cima[0]-p.x,p.y-a.cima[1],a.cinta[0]-p.x,a.mano[0]-p.x,p.y-a.mano[1]].map(Math.round));}return [c.fijas.length,c.marcha.length,o]")
        g, q = m[2]
        ok(m[:2] == [6, 8] and abs(g[0]) < 14 and 165 < g[1] < 176 and abs(g[2]) < 14 and 28 < g[3] < 62 and 105 < g[4] < 146 and 60 < q[3] < 105 and 115 < q[4] < 148, h + ": coronilla, cintura y puño medidos sobre sus seis poses y su marcha", m)
        # ---------- 3 equipos x 2 lados x 3 profundidades ----------
        for eq, minimo, lado in (("terremoto", 1500, None), ("parrilla", 2600, -1), ("bazuca", 500, 1)):
            r = run("const o=[];for(const cara of [1,-1])for(const y of [381,421,467]){nace(y,cara);const c=ancla(),a=foto();p.eq=Equipo.nuevo('%s');const f=foto();p.eq=null;const v=huella(a,foto(),c);o.push({...huella(a,f,c),queda:v.n});}return o" % eq)
            ok(all(v["n"] > minimo and v["cara"] == 0 and (lado is None or v["lado"] * lado > 8) for v in r), f"{h} + {eq}: se ve, hacia los dos lados y a las tres profundidades, con el rostro libre", r)
            ok(max(v["n"] for v in r) < min(v["n"] for v in r) * 1.35, f"{h} + {eq}: mide lo mismo respecto del cuerpo en cualquier parte del piso", [v["n"] for v in r])
            ok(all(v["queda"] == 0 for v in r), f"{h} + {eq}: al quitarlo no queda rastro", [v["queda"] for v in r])
        # ---------- las de la calle, en el puño ----------
        r = run("""const D=Alameda.dibujaArma,o=[];via=Alameda;try{for(const id of ['bate','letrero','semaforo','baston'])for(const cara of [1,-1]){nace(421,cara);const c=ancla(),a=foto();p.arma={id,usos:2};let t=null;Alameda.dibujaArma=(g,...k)=>{const M=g.getTransform();t=[M.e/scale,M.f/scale];return D(g,...k);};
          const f=foto();p.kind='kick';p.attack=5;p.age=9;draw();const k=[...t];const cc=ancla(4);p.attack=0;p.cool=0;draw();o.push({id,d:Math.round(Math.hypot(t[0]-c.mano[0],t[1]-c.mano[1])),patada:Math.round((k[0]-cc.cima[0])*cara),...huella(a,f,c)});p.arma=null;}}finally{Alameda.dibujaArma=D;}return o""")
        ok(all(v["d"] <= 10 and v["n"] > 300 and v["cara"] == 0 and v["lado"] > 15 for v in r), h + ": bate, letrero, semáforo y bastón nacen del puño, con el rostro libre", r)
        ok(all(20 < v["patada"] < 45 for v in r), h + ": en la patada el arma se queda en la mano, no se va con la pierna", r)
        # ---------- al caminar no salta ----------
        r = run("""nace(421,1);p.eq=Equipo.nuevo('terremoto');const G=Armas.garrafa,o=[];Armas.garrafa=(g,...k)=>{const M=g.getTransform();o.push([M.e/scale-p.x,p.y-M.f/scale,Math.hypot(M.a,M.b)/scale]);return G(g,...k);};
          try{p.moving=false;draw();press('right');for(let i=0;i<30;i++){tick();draw();}}finally{Armas.garrafa=G;release('right');p.eq=null;}return o""")
        ok(len(r) == 31 and max(abs(v[0] - r[0][0]) for v in r) < 11 and max(abs(v[1] - r[0][1]) for v in r) < 7 and max(abs(v[2] - r[0][2]) for v in r) < .01, h + ": la garrafa sigue la espalda al caminar, sin saltos ni cambios de tamaño", [r[0], max(abs(v[0] - r[0][0]) for v in r), max(abs(v[1] - r[0][1]) for v in r)])
        # ---------- lo que se lanza ----------
        r = run("""const o=[];for(const [eq,f] of [['bazuca','empanada'],['parrilla','choripan']])for(const cara of [1,-1]){nace(421,cara);p.eq=Equipo.nuevo(eq);const F=Armas[f],T=Armas.tubo;let q=null,boca=null;
          Armas[f]=(g,k)=>{const M=g.getTransform();if(k!==.82)q=[M.e/scale,M.f/scale];return F(g,k);};Armas.tubo=(g,a)=>{const B=g.getTransform().transformPoint(new DOMPoint(Armas.BOCA,0));boca=[B.x/scale,B.y/scale];return T(g,a);};
          try{press('hit');tick();draw();release('hit');}finally{Armas[f]=F;Armas.tubo=T;}const a=ancla(3).mano,b=boca||a;o.push({eq,n:proy.length,d:q&&Math.round(Math.hypot(q[0]-b[0],q[1]-b[1])),hacia:q&&(q[0]-p.x)*cara>40});}return o""")
        ok(all(v["n"] == 1 and v["d"] is not None and v["d"] < 32 and v["hacia"] for v in r), h + ": la empanada sale de la boca del tubo y el choripán de la mano", r)
    # ---------- textos, agotamiento, pausa y costo ----------
    r = run("""const o=[],F=CanvasRenderingContext2D.prototype.fillText;CanvasRenderingContext2D.prototype.fillText=function(t,...k){if(['I','PARRILLERO','SANTA','LUCÍA'].includes(t)){const M=this.getTransform();o.push([t,this.canvas===ctx.canvas,M.a*M.d-M.b*M.c>0]);}return F.call(this,t,...k);};
      try{for(const cara of [1,-1]){nace(421,cara);p.eq=Equipo.nuevo('parrilla');draw();p.eq=null;via=Alameda;p.arma={id:'letrero',usos:3};draw();p.arma=null;}}finally{CanvasRenderingContext2D.prototype.fillText=F;}return o""")
    # el delantal recortado se arma en un lienzo SIN espejo y se pega espejado: ahi el texto tiene que ir al reves cuando mira a la izquierda
    pega = [v for v in r if v[1]]; recorte = [v[2] for v in r if not v[1]]
    ok(len(pega) >= 8 and all(v[2] for v in pega) and recorte == [True, True, False, False], "delantal y letrero se leen derechos mirando a los dos lados", r)
    r = run("nace(421,1);foes=[{x:700,y:421,hp:100,face:-1,cool:99,wind:0,hurt:0,stride:0,attack:0,dash:0,warn:0,rest:0,push:0}];p.eq=Equipo.nuevo('bazuca');let n=0;for(let i=0;i<600&&p.eq;i++){if(i%8===0){press('hit');release('hit');}const a=p.eq.municion;tick();if(!p.eq||p.eq.municion<a)n++;foes[0].hp=100;foes[0].x=700;}return [n,p.eq,steps-500]")
    ok(r[0] == 6 and r[1] is None and r[2] > 160, "seis empanadas y vuelve el puño, con la separación de siempre", r)
    r = run("nace(421,1);p.eq=Equipo.nuevo('parrilla');for(let i=0;i<20;i++)tick();pause();const a=foto(),s=p.eq.coccion,b=foto();let d=0;for(let i=0;i<a.data.length;i+=4)if(a.data[i]!==b.data[i])d++;const v=[d,p.eq.coccion===s];resume();cancelAnimationFrame(frame);return v")
    ok(r == [0, True], "en pausa el humo, las brasas y la cocción se detienen", r)
    r = run("const o=[];for(let i=0;i<3;i++){anclas.delete(art[1]);const t=performance.now();preparaAnclas();o.push(performance.now()-t);}nace(421,1);p.eq=Equipo.nuevo('parrilla');draw();const t=performance.now();for(let i=0;i<60;i++)draw();return [Math.min(...o),(performance.now()-t)/60]")
    ayuda.nota("medir el cuerpo: %.0f ms, una vez · un cuadro con delantal: %.1f ms" % tuple(r))
    ok(r[0] < 400 and r[1] < 16, "medir el cuerpo cuesta una vez en la carga, y vestirlo cabe en un cuadro", r)
    ok(not fallos, "sin errores de JavaScript", fallos[:3])
    b.close()
ayuda.resumen("test-equipo")
