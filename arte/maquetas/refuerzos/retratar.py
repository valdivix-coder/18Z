#!/usr/bin/env python3
"""Lámina de los refuerzos (plan/REFUERZOS.md) sobre los fondos reales del juego. Uso: python3 retratar.py [salida.webp]"""
import base64, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.abspath(os.path.join(AQUI, "../../..")); sys.path.insert(0, RAIZ + "/pruebas")
from playwright.sync_api import sync_playwright
import ayuda
SRC = open(RAIZ + "/demo.js", encoding="utf-8").read().replace("  return {open,prepare", "window.probe=f=>eval(f);return {open,prepare")
Z = "{x:%d,y:%d,hp:60,face:%d,runner:false,heavy:%s,guard:false,cool:9,wind:0,hurt:0,stride:%s,attack:0,dash:0,warn:0,rest:0,push:0%s}"
def z(x, y, face, heavy=False, stride=.1, extra=""): return Z % (x, y, face, str(heavy).lower(), stride, extra)
CAE = ",botado:20,haciaDonde:%d"
# (título, bajada, escenario, cámara, [zombis], x de quien juega, encuadre x y, dibujo encima)
P = [
 ("1 · CAE DEL CIELO", "Baja de cabeza por un hilo y saluda", "true", 2000, [z(760, 446, -1)], 380, (330, 60), "x.strokeStyle='#fff6db';x.lineWidth=3;x.beginPath();x.moveTo(575,0);x.lineTo(575,240);x.stroke();F.pon(x,575,372,1,x=>F.bailarin(x,F.POSES.hilo),0);"),
 ("2 · CADERAZO", "Su golpe de siempre. Los manda lejos", "true", 2050, [z(705, 446, -1, False, .1, CAE % 1)], 330, (270, 90), "F.golpe(x,602,352,40);F.pon(x,560,424,1,x=>F.bailarin(x,F.POSES.caderazo));"),
 ("3 · VUELTA EN EL POSTE", "Gira y barre a los que lo rodean", "true", 2880, [z(330, 446, 1, False, .1, CAE % -1), z(690, 454, -1, True)], 190, (215, 90), "x.save();x.strokeStyle='#ffdc54';x.lineWidth=7;x.lineCap='round';for(const [r,a] of [[150,.9],[128,.5]]){x.globalAlpha=a;x.beginPath();x.ellipse(480,276,r,r*.26,0,.35,2.9);x.stroke();}x.restore();F.pon(x,480,392,1,x=>F.bailarin(x,F.POSES.poste),0);"),
 ("4 · SALTO DESDE LA REJA", "Se encarama y cae dando una voltereta", "true", 1950, [z(560, 446, -1), z(640, 446, -1, True)], 760, (180, 90), "x.save();x.strokeStyle='#fff6db';x.lineWidth=4;x.setLineDash([3,12]);x.lineCap='round';x.beginPath();x.moveTo(318,262);x.quadraticCurveTo(420,130,528,300);x.stroke();x.restore();F.pon(x,290,334,.9,x=>F.bailarin(x,F.POSES.reja),0);F.pon(x,436,212,.86,x=>{x.rotate(.7);F.bailarin(x,F.POSES.mortal)},0);"),
 ("5 · PARADO DE MANOS", "Los zombis se quedan mirando arriba", "true", 4000, [z(330, 446, 1), z(620, 450, -1, True)], 200, (190, 0), "F.pon(x,478,146,.86,x=>F.bailarin(x,F.POSES.manos),0);x.font='34px Bungee';x.textAlign='center';x.lineWidth=7;x.strokeStyle='#120a18';x.fillStyle='#ffdc54';for(const [a,b] of [[330,246],[620,240]]){x.strokeText('?',a,b);x.fillText('?',a,b);}"),
 ("6 · EN LA ESTATUA", "Llega a la plaza y se queda mirando", "true", 5650, [], 900, (338, 64, 1.75), "F.pon(x,452,160,.44,x=>F.bailarin(x,F.POSES.estatua),0);"),
 ("LINGOTES DE COBRE", "El ladrillo se vuelve un saco, y se tira", "true", 2450, [z(700, 446, -1, False, .1, CAE % 1)], 380, (280, 90), "F.pon(x,338,372,.78,x=>{x.rotate(-.12);F.saco(x)},0);sprite(p);for(const [a,b,g,o] of [[505,296,-.5,.35],[566,284,.1,.6]]){x.save();x.globalAlpha=o;x.translate(a,b);F.lingote(x,.8,g);x.restore();}F.golpe(x,652,318,36);x.save();x.translate(620,300);F.lingote(x,1,.7);x.restore();"),
 ("CHINCHINEROS", "Papá e hijo tocan y los zombis se alejan", "'ramadas'", 900, [z(255, 446, -1), z(760, 446, 1, True)], 320, (225, 90), "F.ondas(x,555,424,[205,165,125]);x.font='30px sans-serif';x.fillStyle='#ffdc54';for(const [a,b,t] of [[452,250,'♪'],[486,212,'♫'],[668,300,'♪']])x.fillText(t,a,b);F.pon(x,545,418,.96,x=>F.chinchinero(x,1,1));F.pon(x,655,436,.58,x=>F.chinchinero(x,1,0));"),
]
def main():
    sal = sys.argv[1] if len(sys.argv) > 1 else os.path.join(AQUI, "lamina.webp"); fotos = []
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=ayuda.chromium_path()); pg = b.new_context(viewport={"width": 1280, "height": 720}).new_page(); fallos = []
        pg.on("pageerror", lambda e: fallos.append(str(e)))
        pg.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript", body=SRC))
        pg.goto(ayuda.servidor()); pg.evaluate("ended||toTitle()"); pg.wait_for_selector("#title.ready"); pg.add_script_tag(path=AQUI + "/figuras.js"); pg.evaluate("window.F=Fig")
        via = None
        for t, s, v, cam, foes, px, (cx, cy, *zoom), encima in P:
            k = zoom[0] if zoom else 1
            if v != via:
                if via: pg.evaluate("probe('exit()')")
                pg.evaluate("v=>Arena.open(GRILLA.find(h=>h.id==='pedrito'),eval(v))", v); pg.wait_for_function("Arena.state.mode==='fight'"); via = v
                pg.evaluate("probe(\"cancelAnimationFrame(frame);scale=2;$('fight').width=1920;$('fight').height=1080;0\")")
            js = """(()=>{cancelAnimationFrame(frame);steps=0;mode='ready';route.cam=%d;p.x=%d;p.y=402;p.face=1;p.attack=0;p.tiro=%d;foes=[%s];for(const e of foes)if(e.botado)e.botado=steps+20;draw();
              const x=ctx;x.setTransform(2,0,0,2,0,0);%s;const c=document.createElement('canvas');c.width=1040;c.height=880;c.getContext('2d').drawImage(ctx.canvas,%d*2,%d*2,%d,%d,0,0,1040,880);return c.toDataURL('image/webp',.93);})()""" % (cam, px, 5 if "sprite(p)" in encima else -99, ",".join(foes), encima, cx, cy, 1040 / k, 880 / k)
            fotos.append((t, s, pg.evaluate("s=>probe(s)", js)))
        logo = pg.evaluate("(()=>{const c=document.createElement('canvas');c.width=1040;c.height=880;const x=c.getContext('2d');x.fillStyle='#f1ddb4';x.fillRect(0,0,1040,880);x.translate(350,470);x.save();Fig.pon(x,-60,190,4.6,x=>Fig.saco(x));x.restore();x.translate(420,-70);x.save();x.scale(5.4,5.4);Fig.logo(x,1);x.restore();return c.toDataURL('image/png');})()")
        fotos.insert(7, ("SACO CODELKO", "Calavera y hueso: recuerda, no copia", logo))
        cel = "".join(f'<figure><img src="{d}"><figcaption><b>{t}</b><span>{s}</span></figcaption></figure>' for t, s, d in fotos)
        letra = base64.b64encode(open(RAIZ + "/assets/bungee.ttf", "rb").read()).decode()
        h = f"""<!doctype html><meta charset=utf-8><style>@font-face{{font-family:Bungee;src:url(data:font/ttf;base64,{letra})}}*{{margin:0;box-sizing:border-box}}body{{width:1500px;background:#120e23;color:#fff6db;padding:26px;font:600 21px/1.25 Inter,"DejaVu Sans",sans-serif}}
        main{{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}}figure{{background:#1d1735;border:3px solid #3c3658;border-radius:10px;overflow:hidden}}img{{display:block;width:100%}}figcaption{{padding:11px 15px 14px}}b{{display:block;font:400 24px/1.2 Bungee;color:#c5ff41;margin-bottom:3px}}
        header{{display:flex;justify-content:space-between;align-items:baseline;margin:0 4px 18px}}h1{{font:400 34px Bungee}}</style><header><h1>REFUERZOS · MAQUETA PARA APROBAR</h1><span>Dibujo provisional. Nada de esto está en el juego.</span></header><main>{cel}</main>"""
        q = b.new_page(viewport={"width": 1500, "height": 900}, device_scale_factor=1.4); q.goto(ayuda.servidor() + "manifest.json"); q.set_content(h, wait_until="load"); q.evaluate("document.fonts.ready"); q.wait_for_timeout(300); foto = q.screenshot(full_page=True); b.close()
        import io; from PIL import Image
        Image.open(io.BytesIO(foto)).convert("RGB").save(sal, quality=90, method=6)
        print(sal, fallos or "sin errores")
if __name__ == "__main__": main()
