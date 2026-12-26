"""B137 · Cada cosa suena a lo que es.

Lo que se vigila:
 · todo sonido que el juego pide EXISTE: un nombre mal escrito no da error, simplemente no suena (le pasaba a los saltos del bailarín);
 · lo que se come, lo que se toma y lo que se rompe se oye: ni mudo, ni más fuerte que un golpe, ni recortado;
 · cada objeto que se golpea tiene su sonido, y romperlo suena distinto y más largo que golpearlo;
 · los sonidos se distinguen entre sí: masticar no es beber, y el vidrio no es la lata.
Se mide la onda que sale, sin parlantes. Que suene BIEN lo dice un oído, en un teléfono.
"""
import re
from pathlib import Path
from playwright.sync_api import sync_playwright
import ayuda
from ayuda import ok

R = Path(ayuda.RAIZ)
INI = (R / "inicio.html").read_text(encoding="utf-8")
JS = {f: (R / f).read_text(encoding="utf-8") for f in ["demo.js", *[f"game/{q.name}" for q in sorted((R / "game").glob("*.js"))]]}
hay = set(re.findall(r"case ['\"](\w+)['\"]\s*:", INI[INI.index("fx:function(kind"):INI.index("crackle:function")]))
pide = {}
for f, s in {**JS, "inicio.html": INI}.items():
    for m in re.finditer(r"\b(?:A\.fx|this\.fx|M\.fx|self\.fx)\(([^;]*?)(?:,|\))", s):
        for n in re.findall(r"(?<![=!]=)(?<![=!]==)['\"](\w+)['\"]", m.group(1)): pide.setdefault(n, set()).add(f)
    for m in re.finditer(r"\.sonido=(?:[^;]*?)['\"](\w+)['\"]", s): pide.setdefault(m.group(1), set()).add(f)
faltan = {n: sorted(v) for n, v in pide.items() if n not in hay}
ok(not faltan and len(pide) > 25, f"los {len(pide)} sonidos que el juego pide existen", faltan)

S = re.search(r"const SUENA=\{(.*?)\};", JS["demo.js"]).group(1)
SUENA = {k: re.findall(r"'(\w+)'", v) for k, v in re.findall(r"(\w+):\[(.*?)\]", S)}
tipos = set(re.findall(r"\bt:'(\w+)'", JS["game/stages.js"][JS["game/stages.js"].index("const DECO=["):JS["game/stages.js"].index("const ARMAS={")])) | {"maquina"}
ok(set(SUENA) == tipos and all(len(v) == 2 and set(v) <= hay for v in SUENA.values()), "cada objeto que se rompe tiene su sonido al golpearlo y al quebrarse", [sorted(tipos), SUENA])

COMIDA = ["mastica", "bebe", "cura"]; OTROS = ["toma", "mesaRota", "mensaje", "horda", "alarma", "tic", "choque"]
TODOS = sorted({q for v in SUENA.values() for q in v} | set(COMIDA) | set(OTROS) | {"punch", "kick"})
MIDE = """async L=>{const o={},sr=44100,az=Math.random;let s=7;Math.random=()=>(s=s*16807%2147483647)/2147483647;
  try{for(const k of L){const c=new OfflineAudioContext(1,sr*2.4,sr),F=Object.create(A);F.ctx=c;F.live=()=>true;F.on=true;F.duck=()=>{};F.lastImpactAt=undefined;F.metro=F.riel=null;
    F.noise=c.createBuffer(1,sr,sr);const d=F.noise.getChannelData(0);for(let i=0;i<sr;i++)d[i]=Math.random()*2-1;
    F.master=c.createGain();F.master.connect(c.destination);F.verb=c.createGain();F.fx(k,480);
    const b=(await c.startRendering()).getChannelData(0);let pico=0,e=0,cruces=0,fin=0,n=0;
    for(let i=0;i<b.length;i++){const v=Math.abs(b[i]);if(v>pico)pico=v;if(v>.012)fin=i;}
    for(let i=1;i<=fin;i++){e+=b[i]*b[i];if((b[i]>0)!==(b[i-1]>0))cruces++;n++;}
    // cuatro bandas de energía, con un paso bajo por tramos: basta para saber si es grave, medio o vidrio
    const B=[250,1200,3500].map(f=>{let y=0,q=0;const a=1-Math.exp(-2*Math.PI*f/sr);for(let i=0;i<=fin;i++){y+=a*(b[i]-y);q+=y*y;}return q;});
    o[k]={pico,rms:Math.sqrt(e/Math.max(1,n)),dura:fin/sr,tono:cruces/2/Math.max(.001,fin/sr),B:[B[0]/e,(B[1]-B[0])/e,(B[2]-B[1])/e,1-B[2]/e]};}
  }finally{Math.random=az;}return o;}"""
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox"]); pg = b.new_page(); fallos = []; pg.on("pageerror", lambda e: fallos.append(str(e)))
    pg.goto(ayuda.servidor()); pg.wait_for_function("typeof A==='object'&&typeof A.fx==='function'"); m = pg.evaluate(MIDE, TODOS); b.close()
if __import__("sys").argv[-1] == "tabla":
    for k, v in m.items(): print(f"{k:14} pico {v['pico']:.2f} rms {v['rms']:.3f} dura {v['dura']:.2f} tono {v['tono']:.0f}  bandas {[round(x, 2) for x in v['B']]}")
golpe = max(m["punch"]["pico"], m["kick"]["pico"])
ok(all(v["pico"] > .05 for v in m.values()), "ninguno sale mudo", {k: round(v["pico"], 3) for k, v in m.items() if v["pico"] <= .05})
ok(all(m[k]["pico"] <= golpe * 1.35 for k in TODOS if k != "choque") and m["choque"]["pico"] < 2.2 * golpe, "ninguno tapa a un golpe; el único que se impone es el choque del tren", [round(golpe, 2), {k: round(v["pico"], 2) for k, v in m.items() if v["pico"] > golpe * 1.2}])
ok(all(.45 < m[k]["dura"] < 1.6 for k in ("mastica", "bebe")) and all(m[k]["pico"] > .16 for k in COMIDA), "comer y beber se oyen completos: medio segundo o más, y con cuerpo", {k: [round(m[k]["dura"], 2), round(m[k]["pico"], 2)] for k in COMIDA})
ok(all(a == r or m[r]["dura"] > 1.15 * m[a]["dura"] for a, r in SUENA.values()), "romper dura más que golpear", {k: [round(m[a]["dura"], 2), round(m[r]["dura"], 2)] for k, (a, r) in SUENA.items()})
ok(m["teleRota"]["B"][2] + m["teleRota"]["B"][3] > .6 and m["maquina"]["B"][0] + m["maquina"]["B"][1] > .6 and m["tele"]["tono"] > 2 * m["maquina"]["tono"], "el televisor suena a vidrio y la máquina a chapa hueca", [m["teleRota"]["B"], m["maquina"]["B"], m["tele"]["tono"], m["maquina"]["tono"]])
dist = lambda a, r: sum(abs(x - y) for x, y in zip(m[a]["B"], m[r]["B"])) + abs(m[a]["dura"] - m[r]["dura"]) + abs(m[a]["tono"] - m[r]["tono"]) / 2500
pares = sorted((round(dist(a, c), 2), a, c) for i, a in enumerate(TODOS) for c in TODOS[i + 1:])
ok(pares[0][0] > .06, "no hay dos que suenen igual", pares[:4])
ok(not fallos, "sin errores", fallos[:3])
ayuda.resumen("test-sonidos")
