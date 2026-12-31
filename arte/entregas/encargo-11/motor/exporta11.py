#!/usr/bin/env python3
"""El borrador del encargo 11. Toma game/intro.js tal como está, le inyecta escenas-a.js y escenas-b.js, y dibuja con el mismo exportador. No escribe en game/ ni en assets/.
    exporta11.py cuadros <carpeta> <ancho> <cuadros...>
    exporta11.py video <salida.mp4> <mezcla.wav> [ancho]"""
import os, sys, json, base64, subprocess, tempfile, shutil
from concurrent.futures import ThreadPoolExecutor
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.abspath(AQUI + "/../../../.."); sys.path.insert(0, RAIZ + "/arte/maquetas/intro-pulso")
import exporta
N = 2325
def motor(tmp):
    s = open(RAIZ + "/game/intro.js").read(); a = "  /* ---------- un cuadro cualquiera ---------- */"; assert s.count(a) == 1 and s.count("N=2175") == 1
    s = s.replace("N=2175", f"N={N}").replace(a, open(AQUI + "/escenas-a.js").read() + open(AQUI + "/escenas-b.js").read() + a)
    s = s.replace("DURA,FPS,N,P,M,USO", "SEC,SECF,pinta11,viaje,DURA,FPS,N,P,M,USO"); open(tmp + "/motor.js", "w").write(s)
def capas(tmp):
    from PIL import Image
    Z = RAIZ + "/arte/entregas/intro-agua/"
    for n, f in (("lecho", "rio-fondo"), ("gente", "rio-gente")): Image.open(Z + f + ".png").save(f"{tmp}/{n}.png", compress_level=1)
    shutil.copy(RAIZ + "/assets/vispera/barlow-condensed-latin-800-normal.woff2", tmp + "/barlow.woff2")
exporta.PAGINA = b'<!doctype html><meta charset="utf-8"><style>@font-face{font-family:Barlow18;src:url(/t/barlow.woff2)}@font-face{font-family:Bungee18;src:url(/assets/bungee.ttf)}</style><script src="/t/motor.js"></script><script src="/arte/maquetas/intro-pulso/noticias.js"></script><p style="font-family:Barlow18">0</p><canvas id="c"></canvas>'
PREP = exporta.PREPARA.replace("await trae(f);", "await trae(f);await secuencias(f);").replace("window.calle=", "im.ojos=await(await fetch('/t/acto/ojos.json')).json();im.boca=await(await fetch('/t/bebe/boca.json')).json();let puesta=[];window.secuencias=async f=>{const o={},nuevas=[];for(const n in Intro.SECF)for(const i of Intro.SECF[n](f)){nuevas.push(n+i);if(puesta.includes(n+i))continue;const q=new Image();q.src=\'/t/\'+n+\'/\'+String(i).padStart(4,\'0\')+\'.png\';await q.decode();o[n+i]=q;}for(const n in Intro.SEC){const [a,b]=Intro.SEC[n];if(f<a||f>=b)continue;nuevas.push(n+f);if(puesta.includes(n+f))continue;const q=new Image();q.src=\'/t/\'+n+\'/\'+String(Intro.SEC[n][3]?f%Intro.SEC[n][3]:f-(Intro.SEC[n][4]||0)).padStart(4,\'0\')+\'.png\';await q.decode();o[n+f]=q;}for(const k of puesta)if(!nuevas.includes(k))o[k]=null;puesta=nuevas;Intro.usa({im:o});};window.calle=").replace("'n2103']", "'n2103','lecho','gente']").replace("Intro.pinta(g,f)", "Intro.pinta11(g,f)").replace("pone('logo','/assets/logo.webp')", "pone('logo','/arte/entregas/encargo-11/logo-limpio.webp'),pone('logo18','/arte/entregas/encargo-11/logo-18.webp'),pone('logoF','/arte/entregas/encargo-11/logo-franja.webp')").replace("const im={", "await document.fonts.load('800 50px Barlow18');await document.fonts.load('400 50px Bungee18','ÑÁÉ');const im={liquido:Math.min(D,1.5),")
def dibuja(url, F, ancho, a, k=3):
    from playwright.sync_api import sync_playwright
    def parte(i):
        with sync_playwright() as p:
            b = p.chromium.launch(executable_path=os.environ.get("Z18_CHROME")); q = b.new_page(); mal = []; q.on("pageerror", lambda e: mal.append(str(e))); q.goto(url); assert not mal, mal; q.evaluate(PREP, [ancho / 1280, exporta.QUIENES, ancho])
            for j in range(i, len(F), k): open(f"{a}/{j + 1:06d}.jpg", "wb").write(base64.b64decode(q.evaluate("f=>cua(f)", F[j])))
            b.close(); assert not mal, mal
    with ThreadPoolExecutor(k) as t: list(t.map(parte, range(min(k, len(F)))))
def prepara():
    tmp = os.environ.get("B11") or tempfile.mkdtemp(prefix="b11-")
    if not os.path.exists(tmp + "/lecho.png"): os.makedirs(tmp, exist_ok=True); os.path.exists(tmp + "/ala") or exporta.prepara(tmp); capas(tmp)
    motor(tmp); return tmp, exporta.sirve(tmp)
if __name__ == "__main__":
    tmp, url = prepara(); a = tempfile.mkdtemp(prefix="cuadros-")
    if sys.argv[1] == "cuadros":
        F = [int(v) for v in sys.argv[4:]]; dibuja(url, F, int(sys.argv[3]), a, min(3, len(F))); os.makedirs(sys.argv[2], exist_ok=True)
        for i, f in enumerate(F): shutil.move(f"{a}/{i + 1:06d}.jpg", f"{sys.argv[2]}/{f:04d}.jpg")
    else:
        W = int(sys.argv[4]) if len(sys.argv) > 4 else 1280; dibuja(url, list(range(N)), W, a)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "60", "-i", a + "/%06d.jpg", "-i", sys.argv[3], "-vf", exporta.COLOR, *exporta.X264, "-crf", "23", "-maxrate", "7M", "-bufsize", "12M", "-g", "120", "-c:a", "aac", "-b:a", "256k", "-t", str(N / 60), sys.argv[2]], check=True)
    os.environ.get("GUARDA") and shutil.copytree(a, os.environ["GUARDA"]); shutil.rmtree(a)
