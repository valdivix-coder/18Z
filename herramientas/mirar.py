#!/usr/bin/env python3
"""La lupa: retrata el juego de verdad para MIRARLO. No comprueba nada; las pruebas miden, esto se mira.

    python3 herramientas/mirar.py objeto letrero                    # los siete, cuadro a cuadro, ampliado
    python3 herramientas/mirar.py objeto terremoto tatan,lamon
    python3 herramientas/mirar.py escenario ramadas,fonda           # cada sector
    python3 herramientas/mirar.py zombis                            # los integrados, al lado de uno de siempre: caminan, avisan, atacan
    python3 herramientas/mirar.py noticias                          # las ocho pantallas de la vispera (un minuto)

Objetos: bate letrero semaforo baston terremoto parrilla bazuca. Escenarios: alameda metro combinacion linea2 ramadas fonda.
Deja PNG en la carpeta `vistas/` (fuera de git). Necesita playwright, pillow y Chromium (o Z18_CHROME con su ruta).
"""
import base64, io, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(R/"pruebas"))
import ayuda
from PIL import Image
from playwright.sync_api import sync_playwright
SIETE = "elboris,eltono,lamami,lamon,tiaevelyn,pedrito,tatan"
LARGAS = ("bate", "letrero", "semaforo", "baston")
pulsa = lambda n: "press('hit');for(let i=0;i<%d;i++){now+=1/60;tick()}" % n
anda = lambda n: "press('right');for(let i=0;i<%d;i++)tick()" % n
MOMENTOS = [("quieto", "")]+[("paso %d" % n, pulsa(n)) for n in (2, 4, 5, 7, 11, 16, 22)]+[("anda %d" % n, anda(n)) for n in (9, 16, 24)]+[("salta", "press('jump');for(let i=0;i<14;i++)tick()"), ("patea", "press('kick');for(let i=0;i<8;i++)tick()"), ("gira", "p.face=-1")]
VIA = dict(alameda="Alameda", metro="Metro", combinacion="Combinacion", linea2="Linea2", ramadas="Ramadas", fonda="Fonda")
INY = (R/"demo.js").read_text(encoding="utf-8").replace("  return {open,prepare", "window.probe=f=>eval(f);return {open,prepare")


def main(que, cual="", quienes=SIETE):
    D = R/"vistas"; D.mkdir(exist_ok=True)
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox"]); pg = b.new_page(viewport=dict(width=1280, height=720))
        pg.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript", body=INY))
        pg.goto(ayuda.servidor(que == "noticias")); pg.wait_for_timeout(400); pg.evaluate("ended||toTitle()"); pg.wait_for_timeout(500)
        P = lambda js: pg.evaluate("s=>probe(s)", js); abre = lambda h, v="false": pg.evaluate("async h=>{if(probe('mode')!=='off')probe('exit()');await Arena.open(GRILLA.find(x=>x.id===h),%s);}" % v, h)
        if que == "objeto":
            HS = quienes.split(","); W, H = 300, 260
            for ob in cual.split(","):
                T = Image.new("RGB", (len(MOMENTOS)*W, len(HS)*H))
                for j, h in enumerate(HS):
                    abre(h); pg.wait_for_timeout(500); pon = "p.arma={id:'%s',usos:3}" % ob if ob in LARGAS else "p.eq=Equipo.nuevo('%s')" % ob
                    for i, (_, js) in enumerate(MOMENTOS):
                        x, y, k = P("(()=>{cancelAnimationFrame(frame);clearInput();reset();mode='fight';p.x=450;p.y=440;foes=[];reserve=[];next=1e9;route=null;via=Alameda;%s;%s;next=0;draw();clearInput();return [p.x,p.y-p.height,scale];})()" % (pon, js))
                        im = Image.open(io.BytesIO(base64.b64decode(pg.evaluate("()=>document.getElementById('fight').toDataURL()").split(",")[1]))).convert("RGBA")
                        f = Image.new("RGBA", im.size, "#6c6880"); f.alpha_composite(im); T.paste(f.crop((int((x-95)*k), int((y-205)*k), int((x+145)*k), int((y+3)*k))).convert("RGB").resize((W, H), 3), (i*W, j*H))
                T.save(D/f"{ob}.png"); print("vistas/%s.png" % ob, "·", " | ".join(m for m, _ in MOMENTOS))
        elif que == "escenario":
            for v in cual.split(","):
                abre("tatan", "true" if v == "alameda" else "'%s'" % v); pg.wait_for_timeout(900); n = P("via.sectors.length")
                # Cada lugar en el estado en que de verdad se ve: el tren parado en su estacion, en marcha y a oscuras; la combinacion, a lo largo de la subida.
                para = "route.cam=via.sectors[%d].start;route.safe.index=%d;route.doors=1;route.anden=1;route.speed=0;"
                viaja = "route.cam=via.sectors[%d].start-300;route.safe.index=%d;route.doors=0;route.anden=0;route.speed=1;"
                if v in ("metro", "linea2"): PUNTOS = [para % (i, i) for i in range(n)]+[viaja % (n-1, n-1)]+(["route.apagon.fase=2;route.apagon.t=40;"+viaja % (2, 2)] if v == "linea2" else [])
                elif v == "combinacion": PUNTOS = ["route.safe.index=1;route.locked=false;foes=[];reserve=[];route.cam=%d;route.nivel=Math.max(0,Math.min(216,(%d+330-960)*.375));" % (c, c) for c in (0, 420, 900, 1500, 2112)]
                else: PUNTOS = ["const s=via.sectors[%d];route.cam=Math.max(0,Math.min((s.start||0)+(s.width||900)/2-400,(via.length||1e9)-960));" % i for i in range(n)]
                T = Image.new("RGB", (1280, len(PUNTOS)*720))
                for i, js in enumerate(PUNTOS):
                    P("(()=>{cancelAnimationFrame(frame);clearInput();mode='fight';%sp.x=330;p.y=435;foes=[];next=0;coach.hidden=true;draw();coach.hidden=true;})()" % js); pg.wait_for_timeout(80)
                    T.paste(Image.open(io.BytesIO(pg.screenshot())).convert("RGB"), (0, i*720))
                T.save(D/f"{v}.png"); print("vistas/%s.png" % v)
        elif que == "zombis":
            ids = [None]+pg.evaluate("Object.keys(Zombis.DATOS)"); W, H = 300, 260; T = Image.new("RGB", (7*W, len(ids)*H))
            for j, z in enumerate(ids):
                abre("tatan", "'%s'" % pg.evaluate("z=>Zombis.LISTA[z].sitios[0]", z) if z else "false"); pg.wait_for_timeout(300)
                for i in range(7):
                    x, y, k = P("(()=>{cancelAnimationFrame(frame);clearInput();mode='fight';p.x=120;p.y=440;foes=[{traza:%s,x:600,y:440,hp:36,face:-1,cool:9,wind:0,hurt:0,stride:0,attack:0,dash:0,warn:0,rest:0,push:0}];reserve=[];next=1e9;coach.hidden=true;const e=foes[0];%s;draw();return [e.x,e.y,scale];})()" % (repr(z) if z else "null", ["", "e.stride=.25", "e.stride=.45", "e.stride=.65", "e.wind=.3", "e.attack=.1", "e.hurt=.2"][i]))
                    im = Image.open(io.BytesIO(base64.b64decode(pg.evaluate("()=>document.getElementById('fight').toDataURL()").split(",")[1]))).convert("RGBA")
                    f = Image.new("RGBA", im.size, "#6c6880"); f.alpha_composite(im); T.paste(f.crop((int((x-120)*k), int((y-205)*k), int((x+120)*k), int((y+3)*k))).convert("RGB").resize((W, H), 3), (i*W, j*H))
            T.save(D/"zombis.png"); print("vistas/zombis.png · filas:", ", ".join(z or "el de siempre" for z in ids), "· columnas: cuatro pasos, aviso, ataque, golpeado")
        elif que == "noticias":
            pg.evaluate("()=>{Arena.open(GRILLA.find(x=>x.id==='tatan'),true)}"); pg.wait_for_function("Historia.abierta"); T = Image.new("RGB", (2*1280, 4*720))
            for i in range(8):
                pg.wait_for_timeout(5200); T.paste(Image.open(io.BytesIO(pg.screenshot())).convert("RGB"), (i % 2*1280, i//2*720)); pg.evaluate("Historia.avanzar()") if i < 7 else None
            T.save(D/"noticias.png"); print("vistas/noticias.png")
        else: print(__doc__)
        b.close()


if __name__ == "__main__":
    main(*sys.argv[1:]) if len(sys.argv) > 1 else print(__doc__)
