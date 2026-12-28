"""LO QUE ESTÁ EN EL SUELO SE QUEDA EN EL SUELO (B147).

En las Ramadas y en la Gran Fonda había papelitos dibujados «en los bordes» de la PANTALLA: al caminar daban vueltas
dentro de una franja de 70 px y no se quedaban nunca atrás. Se veían como manchas pegadas al vidrio (lo grabó Simón
en su teléfono, 27 dic). Ninguna suite lo veía: cada una mira sus piezas, y nadie comparaba el piso con la cámara.

Aquí se mide la propiedad, no los papelitos, y en TODAS las etapas de `VIAS`: una etapa nueva entra sola. Con el reloj
detenido y la calle vacía, el piso es UNA sola cosa: si la cámara avanza D, o se corre entero D, o —en el vagón, que viaja
con uno— no se mueve nada. Un punto que no haga lo mismo que el resto está pegado al vidrio. Y lo que va delante de todos
(`front`: los postes de la Alameda) está más cerca, así que corre algo más que el suelo: nunca menos, y todo parejo.
"""
import re
from pathlib import Path
from playwright.sync_api import sync_playwright
import ayuda
from ayuda import ok

SRC = (Path(ayuda.RAIZ) / "demo.js").read_text(encoding="utf-8")
VIAS = [q.split(":")[0].strip() for q in re.search(r"const VIAS=\{([^}]+)\}", SRC).group(1).split(",")]
VAGON = {"metro", "linea2"}      # ahí la cámara es el túnel: el piso va con uno
D, Y0 = 48, 392

ABRE = """async v=>{Historia.abierta&&Historia.cerrar(true);if(probe('mode')!=='off')probe('exit()');const V=probe('VIAS')[v];V.save('lamon',null);
  await Arena.open(GRILLA.find(q=>q.id==='lamon'),v);probe('cancelAnimationFrame(frame)');Historia.abierta&&Historia.saltar();probe('cancelAnimationFrame(frame)');
  probe(`foes=[];reserve=[];restos=[];cards=[];p.x=-900;route.banner=0;mode='fight'`);return probe('via.length');}"""
# el motor entero dibuja la escena dos veces; se compara el piso corrido D y el piso sin correr. En el vagón la luz del túnel barre el piso y lo
# cambia hasta en 125 (de 765); un papel sobre el piso, en unos 500: por eso ahí se mira desde 150.
PISO = """([cam,D,Y0,U])=>probe(`(()=>{const W=ctx.canvas.width,k=W/960,A=Math.floor((508-${Y0})*k),d=Math.round(${D}*k),f0=via.front;
  const F=c=>{route.cam=c;next=0;draw();return ctx.getImageData(0,Math.ceil(${Y0}*k),W,A).data;};
  via.front=()=>{};let a,b;try{a=F(${cam});b=F(${cam}+${D});}finally{via.front=f0;}
  const r=[];for(const s of [d,0]){let mal=0,x0=1e9,x1=-1;for(let y=0;y<A;y++)for(let x=0;x<W-d;x++){const i=(y*W+x)*4,j=i+s*4;
    if(Math.abs(b[i]-a[j])+Math.abs(b[i+1]-a[j+1])+Math.abs(b[i+2]-a[j+2])>${U}){mal++;x0=Math.min(x0,x);x1=Math.max(x1,x);}}r.push([mal,x1<0?null:[Math.round(x0/k),Math.round(x1/k)]]);}
  return r;})()`)"""
# solo lo de delante, sobre un lienzo vacío: ¿con qué corrida calza entero?
DELANTE = """([cam,D])=>probe(`(()=>{const F=c=>{const l=document.createElement('canvas');l.width=960;l.height=540;const g=l.getContext('2d',{willReadFrequently:true});route.cam=c;via.front(g,route);return g.getImageData(0,0,960,540).data;};
  const a=F(${cam}),b=F(${cam}+${D});let hay=0;for(let i=3;i<a.length;i+=4)if(a[i]||b[i])hay++;if(!hay)return [0];
  const calza=s=>{let m=0;for(let y=380;y<540;y+=3)for(let x=0;x<960-s;x++)if((a[(y*960+x+s)*4+3]>0)!==(b[(y*960+x)*4+3]>0))m++;return m;};
  let mejor=[1e9,0];for(let s=0;s<=90;s++){const m=calza(s);if(m<mejor[0])mejor=[m,s];}return [hay,...mejor];})()`)"""


def pagina(b, src=SRC):
    ctx = b.new_context(viewport=dict(width=960, height=540)); pg = ctx.new_page(); pg.set_default_timeout(25000)
    fallos = []; pg.on("pageerror", lambda e: fallos.append(str(e)))
    pg.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript", body=src.replace("  return {open,prepare", "window.probe=f=>eval(f); return {open,prepare")))
    pg.goto(ayuda.servidor(abiertas=True)); pg.evaluate("ended||toTitle(true)"); pg.wait_for_selector("#title.ready")
    return pg, fallos


with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox"])
    pg, fallos = pagina(b)
    ok(len(VIAS) >= 6 and VAGON < set(VIAS), "se recorren todas las etapas del motor", VIAS)
    for via in VIAS:
        largo = pg.evaluate(ABRE, via); pg.wait_for_timeout(400)
        cams = [c + 7 * i for i, c in enumerate(range(0, largo - 960 - D, 640))] or [0]
        r = [(c, pg.evaluate(PISO, [c, D, Y0, 150 if via in VAGON else 90])) for c in cams]; cual = 1 if via in VAGON else 0
        malos = [(c, q[cual]) for c, q in r if q[cual][0] > 24]      # 24 puntos de 111.000: el roce de dos bordes suavizados
        ok(not malos, f"{via}: en {len(cams)} lugares el piso " + ("va entero con el vagón" if cual else "se corre entero con la cámara") + " y nada queda pegado a la pantalla", malos[:3])
        ok(any(q[1 - cual][0] > 400 for _, q in r), f"{via}: y la medida sabe distinguirlo, el otro caso no calza", [q[1 - cual][0] for _, q in r][:4])
        f = [pg.evaluate(DELANTE, [c, D]) for c in cams[:6]]
        if via in VAGON: ok(all(q[0] == 0 or q[1:] == [0, 0] for q in f), f"{via}: los pasamanos de delante son del vagón, quietos", f)
        else: ok(all(q[0] == 0 or (q[1] <= 6 and D <= q[2] <= D * 1.35) for q in f), f"{via}: lo que va delante pasa a la velocidad del suelo o algo más, todo parejo", f)

    # la challa: está, se queda en su lugar del mundo, y la pisan los personajes (va en el fondo, no delante)
    for via, V in (("ramadas", "Ramadas"), ("fonda", "Fonda")):
        pg.evaluate(ABRE, via)
        r = pg.evaluate("""V=>{const l=document.createElement('canvas');l.width=960;l.height=540;const g=l.getContext('2d'),de=c=>{const m=[],f=g.fillRect;let z=0;g.fillRect=function(...a){const t=g.getTransform();m.push([Math.round((t.e+c)*10)/10,Math.round(t.f)]);};Ramadas.challa(g,c,probe('VIAS')[V].length);g.fillRect=f;return m;};
          const a=de(1000),b=de(1137),junta=b.filter(q=>q[0]>1140&&q[0]<1950),de_a=new Set(a.map(String));
          let n=0;const u=[];for(let c=0;c<probe('VIAS')[V].length-960;c+=480)u.push(de(c).filter(q=>q[0]>=c&&q[0]<=c+960).length);
          return [junta.length,junta.every(q=>de_a.has(String(q))),Math.max(...u),Math.min(...u),a.every(q=>q[1]>=396&&q[1]<=532)];}""", via)
        ok(r[0] > 8 and r[1], f"{via}: cada papel tiene su lugar en el mundo, el mismo se mire desde donde se mire", r)
        ok(r[2] <= 40 and r[4], f"{via}: son pocos y todos sobre el piso", r)
        r = pg.evaluate("V=>{const l=document.createElement('canvas').getContext('2d');let n=0;for(const k of ['fillRect','drawImage','fill','stroke'])l[k]=()=>n++;probe('via').front(l,probe('route'));return n;}", via)
        ok(r == 0, f"{via}: nada se dibuja por delante de quienes pelean", r)
    ok(not fallos, "sin errores", fallos[:2])
    b.close()
ayuda.resumen("test-suelo")
