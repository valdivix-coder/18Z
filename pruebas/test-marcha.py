"""LA MARCHA · caminar no pasa por la guardia ni a tirones.

Simon: «cuando los personajes caminan se ve medio extraño». Se alternaban paso, rodilla y GUARDIA, asi que a mitad de
zancada el cuerpo giraba al frente y subia los puños; y los zombis cambiaban de dibujo nueve veces por segundo.
Se mira lo que de verdad se pinta (`drawImage`), no la funcion que lo decide. No mide si «se ve bien»: eso es del ojo.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
import ayuda
from ayuda import ok

INY = (Path(ayuda.RAIZ) / "demo.js").read_text(encoding="utf-8").replace("  return {open,prepare", "window.probe=f=>eval(f);return {open,prepare")
# pinta N pasos caminando y anota que se dibujo como cuerpo del luchador
MIRA = """const visto=[],o=ctx.drawImage;ctx.drawImage=function(i,...a){if(a.length===8)visto.push([i===art[1]?'atlas':i===art[2]?'zombi':i===marchaDe(art[1],atlas[hero.id][1])?.hoja?'marcha':[0,3].some(k=>marchaDe(art[2],enemyRects[k])?.hoja===i)?'zmarcha':Object.values(Zombis.base).includes(i)?'zhoja':'otro',...a]);return o.call(this,i,...a)};
  const pinta=n=>{visto.length=0;for(let i=0;i<n;i++){tick();draw();}return visto.slice();};try{"""
FIN = "}finally{ctx.drawImage=o}"

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox"])
    pg = b.new_context(viewport={"width": 844, "height": 390}, is_mobile=True, has_touch=True).new_page(); pg.set_default_timeout(15000)
    fallos = []; pg.on("pageerror", lambda e: fallos.append(str(e)))
    pg.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript", body=INY))
    pg.goto(ayuda.servidor()); pg.tap("#casaIr"); pg.tap("#skip"); pg.wait_for_selector("#title.ready")
    run = lambda js: pg.evaluate("s=>probe(s)", "(()=>{cancelAnimationFrame(frame);" + js + "})()")
    for h in pg.evaluate("PERSONAJES.filter(x=>x.power).map(x=>x.id)"):
        pg.evaluate("async h=>{if(probe('mode')!=='off')probe('exit()');await Arena.open(GRILLA.find(x=>x.id===h),false);}", h)
        run("reset();mode='fight';foes=[];reserve=[];next=1e9;p.inv=0;p.x=200;0")
        r=run("""const orig=ctx.drawImage,huellas=[];
          ctx.drawImage=function(img,...args){
            if(img===marchaDe(art[1],atlas[hero.id][1]).hoja){
              const m=ctx.getTransform();huellas.push([(m.d*4+m.f)/scale,(m.c*(-173)+m.e)/scale]);
            }
            return orig.call(this,img,...args);
          };
          try{p.moving=true;for(let i=0;i<50;i++){p.stride=i/60;sprite(p);}}
          finally{ctx.drawImage=orig;p.stride=0;p.moving=false;}
          const rango=i=>Math.max(...huellas.map(v=>v[i]))-Math.min(...huellas.map(v=>v[i]));
          return [huellas.length,rango(0),rango(1)]""")
        ok(r[0]==50 and r[1]<.01 and 1<r[2]<6,f"{h}: balance de hombros con la base de apoyo fija",r)
        r = run(MIRA + "foes=[{x:900,y:381,hp:36,face:-1,cool:9,wind:0,hurt:0,stride:0,attack:0,dash:0,warn:0,rest:0,push:0}];const q=pinta(2).filter(v=>v[0]==='marcha'||v[0]==='atlas');press('right');const m=pinta(60).filter(v=>v[0]==='marcha'||v[0]==='atlas');release('right');const f=pinta(2).filter(v=>v[0]==='marcha'||v[0]==='atlas');press('hit');const g=pinta(9).filter(v=>v[0]==='marcha'||v[0]==='atlas');release('hit');return {q,m,f,g,W:marchaDe(art[1],atlas[hero.id][1]).W,g0:atlas[hero.id][0]};" + FIN)
        ok(all(v[0] == "atlas" and v[1:5] == r["g0"] for v in r["q"] + r["f"]), f"{h}: quieto, y al detenerse, esta en guardia", [r["q"], r["f"]])
        ok(len(r["m"]) == 60 and all(v[0] == "marcha" for v in r["m"]), f"{h}: caminando nunca pasa por la guardia", {v[0] for v in r["m"]})
        cu = [round(v[1] / r["W"]) for v in r["m"]]
        orden = [c for i, c in enumerate(cu) if not i or c != cu[i - 1]]
        # B162: el tercer dibujo de La Abuela es su corrida, la de esquivar; al caminar cruza las piernas con el último
        ciclo = [0, 1, 2, 7 if h == "abuela" else 3, 5, 4, 5, 6, 7, 1]; k = [i for i in range(10) if all(orden[j] == ciclo[(i + j) % 10] for j in range(len(orden)))]
        ok(set(cu) == set(ciclo) and k, f"{h}: un paso con cada pierna, en orden: contacto, apoyo, cruce", orden)
        ok(11 <= len(orden) <= 13, f"{h}: doce cuadros en un segundo", len(orden))
        ok(len({(v[3], v[4], v[5], v[7], v[8]) for v in r["m"]}) == 1, f"{h}: todos los cuadros comparten caja: el equipo que lleva no tiembla", {(v[5], v[7]) for v in r["m"]})
        ok(any(v[0] == "atlas" and v[1:5] != r["g0"] for v in r["g"]), f"{h}: el golpe usa su dibujo de siempre")
        # la cara no se mueve de lugar, ni entre cuadros ni al arrancar; el zapato conserva su ancho
        r = run("""const M=marchaDe(art[1],atlas[hero.id][1]),c=document.createElement('canvas');c.width=M.W*8;c.height=M.H;const g=c.getContext('2d');g.drawImage(M.hoja,0,0);const A=atlas[hero.id][0];
          const CW=c.width,D=g.getImageData(0,0,CW,c.height).data,op=(x,y)=>D[(y*CW+x)*4+3]>120;
          const cara=k=>{let v=0,y0=0;while(![...Array(M.W).keys()].some(x=>op(k*M.W+x,y0)))y0++;for(let y=y0;y<y0+M.H*.14;y++)for(let x=0;x<M.W;x++)if(op(k*M.W+x,y))v=Math.max(v,x);return (v-M.W/2+M.dx)*177/M.H;};
          const pies=k=>{const y0=Math.floor(M.H*.95),q=[];for(let x=0;x<M.W;x++){let s=0;for(let y=y0;y<M.H-2;y++)s+=op(k*M.W+x,y);q.push(s>0);}const t=[];let n=0;for(const s of q.concat(false)){if(s)n++;else{if(n>12)t.push(n);n=0;}}return t;};
          const ancho=k=>{let a=1e9,b=0;for(let y=Math.floor(M.H*.8);y<M.H;y++)for(let x=0;x<M.W;x++)if(op(k*M.W+x,y)){a=Math.min(a,x);b=Math.max(b,x);}return b-a;};
          const borde=[0,1,2,3,4,5,6,7].some(k=>{for(let y=0;y<M.H;y++)if(op(k*M.W,y)||op(k*M.W+M.W-1,y))return true;});
          c.width=A[2];c.height=A[3];g.drawImage(art[1],...A,0,0,A[2],A[3]);const E=g.getImageData(0,0,A[2],A[3]).data;let v=0;for(let y=0;y<A[3]*.14;y++)for(let x=0;x<A[2];x++)if(E[(y*A[2]+x)*4+3]>120)v=Math.max(v,x);
          return {caras:[0,1,2,3,4,5,6,7].map(cara),quieto:(v-A[2]/2)*177/A[3],pies:[0,1,4,5].map(pies),ancho:[0,1,3,4,5,7].map(ancho),borde};""")
        ok(max(r["caras"] + [r["quieto"]]) - min(r["caras"] + [r["quieto"]]) < 2.5, f"{h}: la cara no salta al andar ni al arrancar", r)
        a = r["ancho"]
        ok(a[0] > a[1] * 1.1 and a[1] > a[2] * 1.1 and a[3] > a[4] * 1.1 and a[4] > a[5] * 1.1, f"{h}: con las dos piernas, la zancada se va cerrando", a)
        ok(all(len(p) == len(q) and all(abs(x - y) <= 5 for x, y in zip(p, q)) for p, q in (r["pies"][:2], r["pies"][2:])), f"{h}: el zapato no se angosta", r["pies"])
        ok(not r["borde"], f"{h}: ningun cuadro se corta contra el vecino")

    # B157: el oficinista y el obrero traen sus cuatro pasos dibujados. El mismo arrastre de siempre, sin saltarse ninguno
    ZOMBI = "p.x=80;p.y=421;p.inv=1e9;foes=[{%sx:900,y:421,hp:900,face:-1,cool:99,wind:0,hurt:0,stride:0,attack:0,dash:0,warn:0,rest:0,push:0}];const v=pinta(60).filter(v=>['zmarcha','zombi','zhoja'].includes(v[0]));return v;"
    for tipo, tope in (("", 5), ("runner:true,", 8), ("heavy:true,", 5)):
        r = run(MIRA + ZOMBI % tipo + FIN); cajas = [(v[1], v[2]) for v in r]; c = sum(a != b for a, b in zip(cajas, cajas[1:]))
        ok(len(r) == 60 and all(v[0] == "zhoja" for v in r) and 3 <= c <= tope and len(set(cajas)) == 4, f"zombi {tipo or 'comun'}: camina con sus cuatro dibujos, al paso de siempre ({c} cambios por segundo)", [len(r), c, len(set(cajas)), {v[0] for v in r}])
    run("for(const k in Zombis.base)delete Zombis.base[k];preparaAtlas();")      # de aqui en adelante, el respaldo: si esas dos hojas no llegan, se arma el paso con el dibujo de siempre
    # suela mas baja y frente de la cara, cuadro a cuadro, en quien pelea y en los dos zombis
    r = run("""const mide=(M,n,dir)=>{const c=document.createElement('canvas');c.width=M.W*n;c.height=M.H;const g=c.getContext('2d');g.drawImage(M.hoja,0,0);const D=g.getImageData(0,0,c.width,M.H).data;
        return [...Array(n).keys()].map(k=>{const L=(x,y)=>D[(y*c.width+k*M.W+x)*4+3]>120;let b=M.H-1,t=0;const hay=y=>{for(let x=0;x<M.W;x++)if(L(x,y))return true;};while(!hay(b))b--;while(!hay(t))t++;
          let v=dir>0?0:M.W;for(let y=t;y<t+M.H*.14;y++)for(let x=0;x<M.W;x++)if(L(x,y))v=dir>0?Math.max(v,x):Math.min(v,x);return [b,v];});};
      return [mide(marchaDe(art[1],atlas[hero.id][1]),8,1),...[0,3].map(k=>mide(marchaDe(art[2],enemyRects[k]),4,-1))];""")
    for q, v in zip(("quien pelea", "zombi", "zombi pesado"), r):
        ok(max(x[0] for x in v) - min(x[0] for x in v) <= 8, f"{q}: los dos pies pisan a la misma altura en todos los cuadros", v)
        if q == "quien pelea":
            alto = run("const M=marchaDe(art[1],atlas[hero.id][1]),c=document.createElement('canvas');c.width=M.W*8;c.height=M.H;const g=c.getContext('2d');g.drawImage(M.hoja,0,0);const D=g.getImageData(0,M.H-1,c.width,1).data;return [...Array(8).keys()].map(k=>{let n=0;for(let x=0;x<M.W;x++)n+=D[(k*M.W+x)*4+3]>120;return n;})")
            ok(max(alto) < 45, "ningun zapato queda cortado por el borde de abajo", alto)
        ok(max(x[1] for x in v) - min(x[1] for x in v) <= 8, f"{q}: la cara queda en su lugar en todos los cuadros", v)
    pies = run("return [marchaDe(art[1],atlas[hero.id][1]),...[0,3].map(k=>marchaDe(art[2],enemyRects[k]))].map(m=>m.pie*177/m.H)")
    ok(all(abs(v) < 22 for v in pies) and min(pies) < -2, "la sombra sigue al pie y no al centro de la caja", pies)
    r = run("p.x=200;p.attack=p.cool=0;const s=p.stride,x=p.x;press('right');tick();const a=[p.stride-s,p.x-x];release('right');dx=.5;const s2=p.stride,x2=p.x;tick();const b=[p.stride-s2,p.x-x2];dx=0;return [a,b];")
    ok(abs(r[1][0] / r[0][0] - .5) < .02 and abs(r[1][1] / r[0][1] - .5) < .02, "con la palanca a medias avanza la mitad y mueve las piernas a la mitad", r)
    for tipo, tope in (("", 5), ("runner:true,", 8), ("heavy:true,", 5)):
        r = run(MIRA + ZOMBI % tipo + FIN)
        c = sum(1 for i in range(1, len(r)) if r[i][1] != r[i - 1][1])
        ok(len(r) == 60 and all(v[0] == "zmarcha" for v in r) and 3 <= c <= tope, f"zombi {tipo or 'comun'}: arrastra los pies ({c} cambios por segundo; antes 9)", [len(r), c, {v[0] for v in r}])
    ok(not fallos, "sin errores de JavaScript", fallos[:2])
    b.close()
ayuda.resumen("test-marcha")
