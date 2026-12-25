#!/usr/bin/env python3
"""Láminas de los refuerzos (plan/REFUERZOS.md) sobre los fondos reales del juego. No cambia el juego.
Uso: python3 retratar.py casco|aliados|poderes|reparto [salida.webp]"""
import base64, io, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); RAIZ = os.path.abspath(os.path.join(AQUI, "../../..")); sys.path.insert(0, RAIZ + "/pruebas")
from playwright.sync_api import sync_playwright
import ayuda
SRC = open(RAIZ + "/demo.js", encoding="utf-8").read()
def cambia(a, b):
    global SRC
    assert SRC.count(a) == 1, a; SRC = SRC.replace(a, b)
cambia("  return {open,prepare", "window.probe=f=>eval(f);return {open,prepare")
def z(x, y, face, heavy=False, extra=""): return "{x:%d,y:%d,hp:60,face:%d,runner:false,heavy:%s,guard:false,cool:9,wind:0,hurt:0,stride:.1,attack:0,dash:0,warn:0,rest:0,push:0%s}" % (x, y, face, str(heavy).lower(), extra)
CAE = lambda d: ",botado:20,haciaDonde:%d" % d
AL = "true"
def P(titulo, bajada, encuadre, encima="", cam=2000, via=AL, foes=(), px=-400, py=402, cara=1, heroe="pedrito", saco=None, ancho=1, antes=""): return locals()
sp = lambda n, x, y, **k: "F.sp(x,'%s',%s,%s,{%s});" % (n, x, y, ",".join(f"{a}:{b}" for a, b in k.items()))
def ali(fase, k, x, y, alt=0, eje=None, quien="bailarin"): return "route.aliado={quien:'%s',fase:'%s',k:%d,t:%d,b:%d,n:0,x:%d,y:%d,face:1,alt:%d,aviso:0%s};route.tomadas?.add('C01');" % (quien, fase, k, k, k, x, y, alt, ",eje:{x:%d,y:398,soga:false}" % eje if eje else "")
def vuela(x, edad, dir, fase="vuela", en=None, alt=None): return "(()=>{const [r,a]=Equipo.arco(%d);proy=[{tipo:'cobre',fase:'%s',x0:%d,x:%s,y:428,dir:%d,edad:%d,alt:%s,k:4}];})();" % (edad, fase, x, en or "%d+%d*r" % (x, dir), dir, edad, alt or "a")
L = {
 "casco": ("CASCO DE MINERO · YA EN EL JUEGO", 3, [
  P("1 · ESTÁ EN LA VEREDA", "Brilla entre la Biblioteca y el Santa Lucía", (195, 235, 1.85), px=300, py=428, cam=2370, heroe="elboris"),
  P("2 · SE LO PONE", "Queda con las manos libres", (330, 215, 2.05), px=430, py=428, cam=2450, heroe="elboris", saco=99),
  P("3 · TIRA LINGOTES", "Con su propio golpe de puño", (330, 215, 1.85), px=410, py=428, cam=2450, heroe="elboris", saco=8, antes=vuela(410, 11, 1)),
  P("AL OTRO LADO SE LEE IGUAL", "La marca nunca queda al revés", (330, 150, 1.45), cam=2450, px=600, py=428, cara=-1, heroe="lamon", saco=9, antes=vuela(600, 15, -1), foes=[z(400, 440, 1)]),
  P("BOTA Y REBOTA", "Bota al primero y salta a uno más", (285, 90, 1), cam=2450, px=380, py=428, heroe="tatan", saco=99, antes=vuela(380, 24, 1, "rebota", 655, 120) + "bursts=[{x:612,y:322,color:'#ffb323',life:.12}];", foes=[z(620, 446, -1, extra=CAE(1)), z(715, 430, -1)]),
  P("EL CASCO", "La marca naranja va en una placa blanca", None),
 ]),
 "aliados": ("QUIENES BAJAN A AYUDAR · YA EN EL JUEGO", 3, [
  P("BAJA POR LA SOGA", "Llega solo, una vez por partida", (360, 60, 1.12), cam=2450, px=450, py=430, heroe="elboris", antes=ali("soga", 66, 610, 424, alt=150), foes=[z(740, 440, -1)]),
  P("BAILA Y LOS CONTAGIA", "Los zombis lo imitan y se caen", (230, 70, 1.12), cam=5600, px=300, py=440, heroe="lamon", antes=ali("invita", 33, 440, 430), foes=[z(540, 410, -1, extra=",baila:62"), z(625, 446, -1, extra=",baila:70")]),
  P("SE TOMA DEL POSTE", "Da la vuelta y barre a los de al lado", (360, 60, 1.12), cam=3410, px=420, py=436, heroe="pedrito", antes=ali("poste", 2, 590, 398, eje=590), foes=[z(690, 446, -1, extra=CAE(1))]),
  P("DESPUÉS, AL MONUMENTO", "Queda bailando arriba, en la plaza", (330, 80, 1.4), cam=5580, px=-300, py=440, heroe="elboris", antes="route.safe.visita=1;route.safe.index=4;route.aliado=null;route.tema=.3;"),
  P("LOS CHINCHINEROS", "En las ramadas: los zombis retroceden", (80, 60, 1), via="'ramadas'", cam=1900, px=505, py=440, heroe="lamami", antes=ali("toca", 40, 330, 404, quien="chinchineros"), foes=[z(165, 430, 1, extra=",huye:2,deQuien:330")]),
  P("DAN LA VUELTA", "Y botan a los que quedaron cerca", (80, 60, 1), via="'ramadas'", cam=3300, px=505, py=440, heroe="lamami", antes=ali("gira", 14, 330, 404, quien="chinchineros"), foes=[z(200, 446, 1, extra=CAE(-1))]),
 ]),
 "poderes": ("LOS PODERES, A ESCALA · EN PAUSA", 2, [
  P("EL PAPITO", "Pañales sucios: chicos y hediondos", (262, 160, 1.22), sp("papito", 345, 440, sombra=42) + sp("panal", 440, 318, g=-.3, o=.55) + sp("panal", 500, 300, g=.2) + "F.olor(x,500,300);F.golpe(x,572,318,26);" + sp("panal", 560, 316, g=.5) + "F.olor(x,560,312);", cam=2050, foes=[z(630, 446, -1)]),
  P("LA FIERA", "La gallina cacarea cada vez", (262, 160, 1.22), sp("fiera", 345, 440, sombra=42) + sp("gallina2", 438, 322, g=-.1, o=.5) + sp("gallina", 520, 300, g=-.08) + "F.globo(x,505,222,'¡COCOROCÓ!',22);", cam=2050, foes=[z(635, 446, -1, True)]),
  P("LA ABUELA", "Plumas de su boa, en abanico", (262, 160, 1.22), sp("abuela", 340, 440, sombra=42) + sp("pluma", 446, 290, g=-.35) + sp("pluma", 462, 322, g=-.05) + sp("pluma", 446, 356, g=.3) + sp("pluma", 520, 268, g=-.25) + sp("pluma", 552, 322, g=.05) + sp("pluma", 520, 372, g=.22), cam=2050, foes=[z(632, 446, -1)]),
  P("LA CAMILITA", "Guaguas chiquititas y bien envueltas", (262, 160, 1.22), sp("camilita", 342, 440, sombra=42) + sp("guagua", 388, 316, g=.15) + sp("guagua", 462, 292, g=.9, o=.55) + sp("guagua", 545, 300, g=1.7), cam=2050, foes=[z(632, 446, -1)]),
 ]),
 "chinchineros": ("LOS CHINCHINEROS", 2, [
  P("CHINCHINEROS", "En Paseo Ahumada: los zombis se alejan", (205, 90, 1), "F.ondas(x,545,428,[215,172,130]);" + sp("padre", 520, 426, s=.98, sombra=42) + sp("hijo", 640, 440, s=.62, sombra=46) + "x.font='30px sans-serif';x.fillStyle='#ffdc54';for(const [a,b,t] of [[442,214,'♪'],[590,206,'♫'],[690,290,'♪']])x.fillText(t,a,b);", cam=900, px=320, foes=[z(238, 446, -1), z(745, 446, 1, True)]),
  P("DE CERCA", "Padre e hijo, con bombo y platillos", (415, 215, 1.75), sp("padre", 520, 424, s=.98, sombra=42) + sp("hijo", 645, 438, s=.62, sombra=46), cam=900),
 ]),
}
def piezas(nombres):
    """Pinta solo lo que la lámina usa, en paralelo."""
    from multiprocessing import Pool
    import figuras
    with Pool(4) as po: ims = po.map(figuras.pieza, nombres)
    o = {}
    for n, i in zip(nombres, ims):
        f = io.BytesIO(); i.save(f, "PNG"); x0, _, _, y1 = figuras.donde(n); o[n] = ["data:image/png;base64," + base64.b64encode(f.getvalue()).decode(), x0, y1, 2.5]
    return o
def reparto():
    """Los cuatro de cerca, con la muestra de su poder."""
    from multiprocessing import Pool
    from PIL import Image, ImageFilter
    import figuras
    q = [("papito", "EL PAPITO", "Traje de campaña y camisa abierta. Encantador, hasta que hay que cambiar un pañal.", "panal"), ("fiera", "LA FIERA", "Pelo negro, animal print y argollas. No le aguanta nada a nadie.", "gallina"), ("abuela", "LA ABUELA", "Plumas rosadas y lentes. Corre con los brazos hacia atrás.", "pluma"), ("camilita", "LA CAMILITA", "Blazer, jeans y aro en la nariz. Tranquila hasta que tira una.", "guagua")]
    with Pool(4) as po: A = po.starmap(figuras.pieza, [(a, 4.6, 2) for a, *_ in q]); B = po.starmap(figuras.pieza, [(d, 4.6, 2) for *_, d in q])
    o = []
    for (n, t, b, p), i, j in zip(q, A, B):
        c = Image.new("RGB", (520, 880), (60, 44, 92)); d = Image.new("L", (520, 880), 0); from PIL import ImageDraw; ImageDraw.Draw(d).ellipse([30, 90, 490, 780], fill=150); c.paste((150, 92, 142), (0, 0), d.filter(ImageFilter.GaussianBlur(70)))
        ImageDraw.Draw(c).ellipse([110, 804, 410, 850], fill=(34, 24, 54)); x0, y0, x1, y1 = figuras.donde(n); c.paste(i, (int(248 + x0 * 4.6), int(826 - y1 * 4.6)), i); c.paste(j, (505 - j.width, 850 - j.height), j)
        f = io.BytesIO(); c.save(f, "PNG"); o.append((t, b, "data:image/png;base64," + base64.b64encode(f.getvalue()).decode()))
    return o
def marca():
    """El casco a tamaño grande."""
    from PIL import Image
    import figuras
    c = Image.new("RGB", (1040, 880), (235, 223, 194)); s = figuras.pieza("casco", 14, 2); c.paste(s, ((1040 - s.width) // 2, (880 - s.height) // 2), s)
    f = io.BytesIO(); c.save(f, "PNG"); return "data:image/png;base64," + base64.b64encode(f.getvalue()).decode()
def main():
    cual = sys.argv[1]; sal = sys.argv[2] if len(sys.argv) > 2 else os.path.join(AQUI, cual + ".webp"); titulo, cols, paneles = L.get(cual) or ("LOS CUATRO · EN PAUSA", 4, []); fotos = reparto() if cual == "reparto" else []
    import re; usa = sorted(set(re.findall(r"F\.sp\(x,'(\w+)'", ''.join(q['encima'] for q in paneles))) ); D = piezas(usa)
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=ayuda.chromium_path()); pg = b.new_context(viewport={"width": 1280, "height": 720}).new_page(); fallos = []
        pg.on("pageerror", lambda e: fallos.append(str(e)))
        pg.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript", body=SRC))
        pg.goto(ayuda.servidor()); pg.evaluate("ended||toTitle()"); pg.wait_for_selector("#title.ready"); pg.evaluate("async d=>{window.PIEZAS_18Z={};await Promise.all(Object.entries(d).map(([n,[s,x0,y1,e]])=>new Promise(k=>{const i=new Image();i.onload=k;i.src=s;PIEZAS_18Z[n]={img:i,x0,y1,e};})));}", D); pg.add_script_tag(path=AQUI + "/escena.js")
        pg.evaluate("window.F=window.Fig=Fig;0")
        abierto = None
        for q in paneles:
            if q["encuadre"] is None:
                foto = marca()
            else:
                if abierto != (q["heroe"], q["via"]):
                    if abierto: pg.evaluate("probe('exit()')")
                    pg.evaluate("a=>Arena.open(GRILLA.find(h=>h.id===a[0]),eval(a[1]))", [q["heroe"], q["via"]]); pg.wait_for_function("Arena.state.mode==='fight'"); pg.wait_for_function("probe('(via!==Alameda||!!Armas.cobre)&&(!via.visita||Aliados.lista(via.visita.quien))')"); pg.wait_for_timeout(250); abierto = (q["heroe"], q["via"])
                    pg.evaluate("probe(\"cancelAnimationFrame(frame);scale=2;$('fight').width=1920;$('fight').height=1080;0\")")
                cx, cy, k = q["encuadre"]; n = q["saco"]
                eq = "delete p.eq;p.tiro=-99;route.tomadas?.clear();" if n is None else "p.eq=Equipo.nuevo('cobre');route.tomadas?.add('C01');p.tiro=%s;" % ("-99" if n > 40 else "steps+10-%d" % n)
                foto = pg.evaluate("s=>probe(s)", """(()=>{cancelAnimationFrame(frame);steps=500;now=0;mode='ready';route.cam=%d;route.banner=0;p.x=%d;p.y=%d;p.face=%d;p.attack=0;p.moving=false;proy=[];bursts=[];%sfoes=[%s];%sfor(const e of foes)if(e.botado)e.botado=steps+20;draw();
                  const x=ctx;x.setTransform(2,0,0,2,0,0);%s;const c=document.createElement('canvas');c.width=1040;c.height=880;const g=c.getContext('2d');g.imageSmoothingQuality='high';g.drawImage(ctx.canvas,%d*2,%d*2,%d,%d,0,0,1040,880);return c.toDataURL('image/webp',.94);})()""" % (q["cam"], q["px"], q["py"], q["cara"], eq, ",".join(q["foes"]), q["antes"], q["encima"], cx, cy, 1040 / k, 880 / k))
            fotos.append((q["titulo"], q["bajada"], foto))
        letra = base64.b64encode(open(RAIZ + "/assets/bungee.ttf", "rb").read()).decode()
        cel = "".join(f'<figure><img src="{d}"><figcaption><b>{t}</b><span>{s}</span></figcaption></figure>' for t, s, d in fotos)
        h = f"""<!doctype html><meta charset=utf-8><style>@font-face{{font-family:Bungee;src:url(data:font/ttf;base64,{letra})}}*{{margin:0;box-sizing:border-box}}body{{width:1500px;background:#120e23;color:#fff6db;padding:26px;font:600 21px/1.25 Inter,"DejaVu Sans",sans-serif}}
        main{{display:grid;grid-template-columns:repeat({cols},1fr);gap:20px}}figure{{background:#1d1735;border:3px solid #3c3658;border-radius:10px;overflow:hidden}}img{{display:block;width:100%}}figcaption{{padding:11px 15px 14px}}b{{display:block;font:400 24px/1.2 Bungee;color:#c5ff41;margin-bottom:3px}}
        header{{display:flex;justify-content:space-between;align-items:baseline;margin:0 4px 18px}}h1{{font:400 34px Bungee}}</style><header><h1>{titulo}</h1><span>{'Capturas del juego, versión de pruebas.' if cual in ('casco', 'aliados') else 'Dibujo provisional. Todavía no está en el juego.'}</span></header><main>{cel}</main>"""
        w = b.new_page(viewport={"width": 1500, "height": 400}, device_scale_factor=1.4); w.set_content(h, wait_until="load"); w.evaluate("document.fonts.ready"); w.wait_for_timeout(300); foto = w.screenshot(full_page=True); b.close()
        from PIL import Image
        Image.open(io.BytesIO(foto)).convert("RGB").save(sal, quality=90, method=6); print(sal, fallos or "sin errores")
if __name__ == "__main__": main()
