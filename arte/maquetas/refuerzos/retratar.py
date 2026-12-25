#!/usr/bin/env python3
"""Láminas de los refuerzos (plan/REFUERZOS.md) sobre los fondos reales del juego. No cambia el juego.
Uso: python3 retratar.py saco|bailarin|poderes [salida.webp]"""
import base64, io, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.abspath(os.path.join(AQUI, "../../..")); sys.path.insert(0, RAIZ + "/pruebas")
from playwright.sync_api import sync_playwright
import ayuda
SRC = open(RAIZ + "/demo.js", encoding="utf-8").read()
def cambia(a, b):
    global SRC
    assert SRC.count(a) == 1, a; SRC = SRC.replace(a, b)
cambia("  return {open,prepare", "window.probe=f=>eval(f);return {open,prepare")
# El saco se prueba con los brazos de verdad del motor: un equipo mas en `armado`.
cambia("q=Cuerpos.equipo(p.eq.tipo,{", "q=(p.eq.tipo==='cobre'?Fig.manosSaco:Cuerpos.equipo)(p.eq.tipo,{")
cambia("    }else if(p.eq.tipo==='bazuca'){\n      tronco();", """    }else if(p.eq.tipo==='cobre'){
      const pon=f=>{g.save();g.translate(...R(q.saco));g.scale(.94,.94);f();g.restore();};
      tronco();mano(lejos,false,'brazo');pon(()=>Fig.sacoAtras(g,8));if(q.dentro)mano(cerca,true);
      pon(()=>Fig.sacoFrente(g,p.face));mano(lejos,false,'mano');
      if(!q.dentro){if(q.lleva){g.save();g.translate(...cerca.H);g.rotate(cerca.phi+1.2);Fig.lingote(g,.7);g.restore();}mano(cerca,true);}
    }else if(p.eq.tipo==='bazuca'){
      tronco();""")
def z(x, y, face, heavy=False, extra=""): return "{x:%d,y:%d,hp:60,face:%d,runner:false,heavy:%s,guard:false,cool:9,wind:0,hurt:0,stride:.1,attack:0,dash:0,warn:0,rest:0,push:0%s}" % (x, y, face, str(heavy).lower(), extra)
CAE = lambda d: ",botado:20,haciaDonde:%d" % d
AL = "true"
def P(titulo, bajada, encuadre, encima="", cam=2000, via=AL, foes=(), px=-400, py=402, cara=1, heroe="pedrito", saco=None, ancho=1): return locals()
L = {
 "saco": ("SACO DE CODELKO · PARA VALIDAR", 3, [
  P("1 · LO SUJETA", "Una mano en el borde, la otra adentro", (300, 195, 2.05), px=430, py=428, saco=99),
  P("2 · SACA UNO", "Sale con un lingote y toma impulso", (300, 195, 2.05), px=430, py=428, saco=4),
  P("3 · LO TIRA", "Lo suelta y vuelve a buscar otro", (300, 195, 2.05), "x.save();x.translate(527,286);F.lingote(x,.7,.5);x.restore();", px=430, py=428, saco=7),
  P("AL OTRO LADO SE LEE IGUAL", "El nombre nunca queda al revés", (330, 150, 1.45), "for(const [a,b,g,o] of [[445,300,.3,.4],[395,290,-.2,.7]]){x.save();x.globalAlpha=o;x.translate(a,b);F.lingote(x,.7,g);x.restore();}F.golpe(x,352,318,26);", cam=2450, px=560, py=428, cara=-1, heroe="lamon", saco=8, foes=[z(300, 440, 1, extra=CAE(-1))]),
  P("EN LA CALLE", "Dura 30 segundos y trae 8 lingotes", (285, 90, 1), "for(const [a,b,g,o] of [[505,292,-.5,.35],[560,278,.1,.65]]){x.save();x.globalAlpha=o;x.translate(a,b);F.lingote(x,.7,g);x.restore();}F.golpe(x,652,318,36);x.save();x.translate(622,300);F.lingote(x,.8,.7);x.restore();", cam=2450, px=400, py=428, heroe="tatan", saco=8, foes=[z(700, 442, -1, extra=CAE(1))]),
  P("EL LOGO", "Un signo peso con barra de hueso", None),
 ]),
 "bailarin": ("EL BAILARÍN · PARA VALIDAR", 3, [
  P("DE FRENTE", "Bajito, traje casero apretado, sin logo", (270, 210, 1.9), "F.pon(x,407,428,1,x=>F.bailarin(x,F.POSES.frente));", cam=2050),
  P("DE PERFIL", "Aquí es donde más se nota", (270, 210, 1.9), "F.pon(x,407,428,1,x=>F.bailarin(x,F.POSES.perfil));", cam=2050),
  P("DE ESPALDA", "Nivelado: sin brillos ni volumen exagerado", (270, 210, 1.9), "F.pon(x,407,428,1,x=>F.bailarin(x,F.POSES.espalda));", cam=2050),
  P("CADERAZO", "Su golpe de siempre, ahora de perfil", (270, 90, 1), "F.golpe(x,600,360,34);F.pon(x,560,428,1,x=>F.bailarin(x,F.POSES.caderazo));", cam=2050, px=330, foes=[z(712, 444, -1, extra=CAE(1))]),
  P("VUELTA EN EL POSTE", "Gira y barre a los que lo rodean", (215, 90, 1), "x.save();x.strokeStyle='#ffdc54';x.lineWidth=7;x.lineCap='round';for(const [r,a] of [[150,.9],[128,.5]]){x.globalAlpha=a;x.beginPath();x.ellipse(480,276,r,r*.26,0,.35,2.9);x.stroke();}x.restore();F.pon(x,480,392,1,x=>F.bailarin(x,F.POSES.poste),0);", cam=2880, px=190, foes=[z(330, 444, 1, extra=CAE(-1)), z(690, 446, -1, True)]),
  P("PARADO DE MANOS", "Los zombis se quedan mirando arriba", (190, 0, 1), "F.pon(x,478,146,.86,x=>F.bailarin(x,F.POSES.manos),0);x.font='34px Bungee';x.textAlign='center';x.lineWidth=7;x.strokeStyle='#120a18';x.fillStyle='#ffdc54';for(const [a,b] of [[330,256],[620,250]]){x.strokeText('?',a,b);x.fillText('?',a,b);}", cam=4000, px=-300, foes=[z(330, 446, 1), z(620, 450, -1, True)]),
 ]),
 "poderes": ("PODERES NUEVOS Y CHINCHINEROS", 3, [
  P("EL PAPITO", "Tira pañales sucios que dejan una nube", (300, 130, 1.25), "for(const [a,b,g,o] of [[380,330,-.3,.35],[455,286,.2,.65]]){x.save();x.globalAlpha=o;x.translate(a,b);x.rotate(g);F.panal(x);x.restore();}F.golpe(x,566,318,34);x.save();x.translate(556,312);x.rotate(.5);x.scale(1.15,1.15);F.panal(x);x.restore();", cam=2050, foes=[z(625, 446, -1)]),
  P("LA FIERA", "Tira una gallina blanca que cacarea", (300, 130, 1.25), "x.save();x.globalAlpha=.4;x.translate(385,330);x.rotate(-.3);F.gallina(x,.3);x.restore();x.save();x.translate(505,300);x.rotate(-.12);x.scale(1.25,1.25);F.gallina(x,.6);x.restore();F.globo(x,455,196,'¡COCOROCÓ!',24);", cam=2050, foes=[z(620, 446, -1, True)]),
  P("LA ABUELA", "Tira plumas rosadas en abanico", (300, 130, 1.25), "for(const [a,b,g] of [[385,250,-.34],[430,300,-.05],[395,352,.26],[500,232,-.2],[540,330,.16]]){x.save();x.translate(a,b);x.rotate(g);F.pluma(x);x.restore();}", cam=2050, foes=[z(630, 446, -1)]),
  P("LA CAMILITA", "Tira guaguas: abrazan al zombi y vuelven", (300, 130, 1.25), "x.save();x.globalAlpha=.45;x.translate(390,312);x.rotate(-.5);F.guagua(x);x.restore();x.save();x.translate(480,280);x.rotate(.25);F.guagua(x);x.restore();x.save();x.translate(594,306);x.rotate(-.1);x.scale(-1,1);F.guagua(x);x.restore();", cam=2050, foes=[z(625, 446, -1)]),
  P("CHINCHINEROS", "En Paseo Ahumada: los zombis se alejan", (205, 90, 1), "F.ondas(x,545,428,[215,172,130]);x.font='30px sans-serif';x.fillStyle='#ffdc54';for(const [a,b,t] of [[442,250,'♪'],[476,212,'♫'],[668,300,'♪']])x.fillText(t,a,b);F.pon(x,535,422,.96,x=>F.chinchinero(x,1,1));F.pon(x,645,440,.58,x=>F.chinchinero(x,1,0));", cam=900, px=320, foes=[z(238, 446, -1), z(745, 446, 1, True)]),
  P("DE CERCA", "Bombo, platillos y cordel al zapato", (430, 225, 1.75), "F.pon(x,535,422,.96,x=>F.chinchinero(x,1,1));F.pon(x,645,440,.58,x=>F.chinchinero(x,1,0));", cam=900),
 ]),
}
def main():
    cual = sys.argv[1]; sal = sys.argv[2] if len(sys.argv) > 2 else os.path.join(AQUI, cual + ".webp"); titulo, cols, paneles = L[cual]; fotos = []
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=ayuda.chromium_path()); pg = b.new_context(viewport={"width": 1280, "height": 720}).new_page(); fallos = []
        pg.on("pageerror", lambda e: fallos.append(str(e)))
        pg.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript", body=SRC))
        pg.goto(ayuda.servidor()); pg.evaluate("ended||toTitle()"); pg.wait_for_selector("#title.ready"); pg.add_script_tag(path=AQUI + "/figuras.js")
        pg.evaluate("window.F=window.Fig=Fig;Equipo.TIPOS.cobre={nombre:'COBRE',pasos:1800,uso:'pulsar',inicial:8,max:8,coccion:0,espera:30,colores:{centro:'#d06a2e',borde:'#5a230a',mochila:'#c9a878',letra:'#ffbf7e'}};0")
        abierto = None
        for q in paneles:
            if q["encuadre"] is None:
                js = {"EL LOGO": "x.fillStyle='#f3e2bd';x.fillRect(0,0,1040,880);x.translate(520,350);x.scale(7.6,7.6);F.logo(x,1);"}.get(q["titulo"], "x.fillStyle='#241c40';x.fillRect(0,0,1040,880);x.font='46px Bungee,sans-serif';x.textAlign='center';x.fillStyle='#8f86b8';x.fillText('DESPUÉS',520,455);")
                foto = pg.evaluate("(()=>{const c=document.createElement('canvas');c.width=1040;c.height=880;const x=c.getContext('2d');%sreturn c.toDataURL('image/png');})()" % js)
            else:
                if abierto != (q["heroe"], q["via"]):
                    if abierto: pg.evaluate("probe('exit()')")
                    pg.evaluate("a=>Arena.open(GRILLA.find(h=>h.id===a[0]),eval(a[1]))", [q["heroe"], q["via"]]); pg.wait_for_function("Arena.state.mode==='fight'"); pg.wait_for_timeout(250); abierto = (q["heroe"], q["via"])
                    pg.evaluate("probe(\"cancelAnimationFrame(frame);scale=2;$('fight').width=1920;$('fight').height=1080;0\")")
                cx, cy, k = q["encuadre"]; n = q["saco"]
                eq = "delete p.eq;p.tiro=-99;" if n is None else "p.eq=Equipo.nuevo('cobre');p.tiro=%s;" % ("-99" if n > 40 else "steps+10-%d" % n)
                foto = pg.evaluate("s=>probe(s)", """(()=>{cancelAnimationFrame(frame);steps=500;now=0;mode='ready';route.cam=%d;route.banner=0;p.x=%d;p.y=%d;p.face=%d;p.attack=0;p.moving=false;%sfoes=[%s];for(const e of foes)if(e.botado)e.botado=steps+20;draw();
                  const x=ctx;x.setTransform(2,0,0,2,0,0);%s;const c=document.createElement('canvas');c.width=1040;c.height=880;const g=c.getContext('2d');g.imageSmoothingQuality='high';g.drawImage(ctx.canvas,%d*2,%d*2,%d,%d,0,0,1040,880);return c.toDataURL('image/webp',.94);})()""" % (q["cam"], q["px"], q["py"], q["cara"], eq, ",".join(q["foes"]), q["encima"], cx, cy, 1040 / k, 880 / k))
            fotos.append((q["titulo"], q["bajada"], foto))
        letra = base64.b64encode(open(RAIZ + "/assets/bungee.ttf", "rb").read()).decode()
        cel = "".join(f'<figure><img src="{d}"><figcaption><b>{t}</b><span>{s}</span></figcaption></figure>' for t, s, d in fotos)
        h = f"""<!doctype html><meta charset=utf-8><style>@font-face{{font-family:Bungee;src:url(data:font/ttf;base64,{letra})}}*{{margin:0;box-sizing:border-box}}body{{width:1500px;background:#120e23;color:#fff6db;padding:26px;font:600 21px/1.25 Inter,"DejaVu Sans",sans-serif}}
        main{{display:grid;grid-template-columns:repeat({cols},1fr);gap:20px}}figure{{background:#1d1735;border:3px solid #3c3658;border-radius:10px;overflow:hidden}}img{{display:block;width:100%}}figcaption{{padding:11px 15px 14px}}b{{display:block;font:400 24px/1.2 Bungee;color:#c5ff41;margin-bottom:3px}}
        header{{display:flex;justify-content:space-between;align-items:baseline;margin:0 4px 18px}}h1{{font:400 34px Bungee}}</style><header><h1>{titulo}</h1><span>Dibujo provisional. Todavía no está en el juego.</span></header><main>{cel}</main>"""
        w = b.new_page(viewport={"width": 1500, "height": 900}, device_scale_factor=1.4); w.set_content(h, wait_until="load"); w.evaluate("document.fonts.ready"); w.wait_for_timeout(300); foto = w.screenshot(full_page=True); b.close()
        from PIL import Image
        Image.open(io.BytesIO(foto)).convert("RGB").save(sal, quality=90, method=6); print(sal, fallos or "sin errores")
if __name__ == "__main__": main()
