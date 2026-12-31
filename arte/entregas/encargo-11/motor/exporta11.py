#!/usr/bin/env python3
"""El borrador del encargo 11. Toma intro-165.js (el dibujo de la B165, que el juego usaba hasta la B166), le inyecta escenas-a.js y escenas-b.js, y dibuja con el mismo exportador. No escribe en game/ ni en assets/.
    exporta11.py cuadros <carpeta> <ancho> <cuadros...>
    exporta11.py video <salida.mp4> <mezcla.wav> [ancho]
    exporta11.py dibuja <carpeta> <ancho> [desde hasta]      los cuadros de la película, para armar o repasar un trozo
    exporta11.py juego <carpeta de cuadros> <efectos.wav> <musica.wav>   lo que lleva el juego: assets/intro (seis tramos y sus láminas), assets/efectos-02.mp3 y assets/logo.webp. El último tramo se dibuja
                                                          con el logo donde lo pone la portada (PORTADA)"""
import os, sys, json, base64, subprocess, tempfile, shutil
from concurrent.futures import ThreadPoolExecutor
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.abspath(AQUI + "/../../../.."); sys.path.insert(0, RAIZ + "/arte/maquetas/intro-pulso")
import exporta
N = 2325; PORTADA = [640, 370, 541.7]      # centro, abajo y ancho del logo en la portada del juego, en el plano de 1280. Lo vigila pruebas/test-intro.py
def motor(tmp):
    s = open(AQUI + "/intro-165.js").read(); a = "  /* ---------- un cuadro cualquiera ---------- */"; assert s.count(a) == 1 and s.count("N=2175") == 1
    s = s.replace("N=2175", f"N={N}").replace(a, open(AQUI + "/escenas-a.js").read() + open(AQUI + "/escenas-b.js").read() + a)
    s = s.replace("DURA,FPS,N,P,M,USO", "SEC,SECF,pinta11,viaje,DURA,FPS,N,P,M,USO"); open(tmp + "/motor.js", "w").write(s)
def capas(tmp):
    from PIL import Image
    Z = RAIZ + "/arte/entregas/intro-agua/"
    for n, f in (("lecho", "rio-fondo"), ("gente", "rio-gente")): Image.open(Z + f + ".png").save(f"{tmp}/{n}.png", compress_level=1)
    shutil.copy(RAIZ + "/assets/vispera/barlow-condensed-latin-800-normal.woff2", tmp + "/barlow.woff2")
exporta.PAGINA = b'<!doctype html><meta charset="utf-8"><style>@font-face{font-family:Barlow18;src:url(/t/barlow.woff2)}@font-face{font-family:Bungee18;src:url(/assets/bungee.ttf)}</style><script src="/t/motor.js"></script><script src="/arte/maquetas/intro-pulso/noticias.js"></script><p style="font-family:Barlow18">0</p><canvas id="c"></canvas>'
PREP = exporta.PREPARA.replace("await trae(f);", "await trae(f);await secuencias(f);").replace("window.calle=", "im.ojos=await(await fetch('/t/acto/ojos.json')).json();im.boca=await(await fetch('/t/bebe/boca.json')).json();let puesta=[];window.secuencias=async f=>{const o={},nuevas=[];for(const n in Intro.SECF)for(const i of Intro.SECF[n](f)){nuevas.push(n+i);if(puesta.includes(n+i))continue;const q=new Image();q.src=\'/t/\'+n+\'/\'+String(i).padStart(4,\'0\')+\'.png\';await q.decode();o[n+i]=q;}for(const n in Intro.SEC){const [a,b]=Intro.SEC[n];if(f<a||f>=b)continue;nuevas.push(n+f);if(puesta.includes(n+f))continue;const q=new Image();q.src=\'/t/\'+n+\'/\'+String(Intro.SEC[n][3]?f%Intro.SEC[n][3]:f-(Intro.SEC[n][4]||0)).padStart(4,\'0\')+\'.png\';await q.decode();o[n+f]=q;}for(const k of puesta)if(!nuevas.includes(k))o[k]=null;puesta=nuevas;Intro.usa({im:o});};window.calle=").replace("'n2103']", "'n2103','lecho','gente']").replace("Intro.pinta(g,f)", "Intro.pinta11(g,f)").replace("pone('logo','/assets/logo.webp')", "pone('logo','/arte/entregas/encargo-11/logo-limpio.webp'),pone('logo18','/arte/entregas/encargo-11/logo-18.webp'),pone('logoF','/arte/entregas/encargo-11/logo-franja.webp')").replace("const im={", "await document.fonts.load('800 50px Barlow18');await document.fonts.load('400 50px Bungee18','ÑÁÉ');const im={liquido:Math.min(D,1.5),")
def dibuja(url, F, ancho, a, k=3, logo=None):
    from playwright.sync_api import sync_playwright
    def parte(i):
        with sync_playwright() as p:
            b = p.chromium.launch(executable_path=os.environ.get("Z18_CHROME")); q = b.new_page(); mal = []; q.on("pageerror", lambda e: mal.append(str(e))); q.goto(url); assert not mal, mal; q.evaluate(PREP.replace('Intro.pinta11(g,f)', 'Intro.pinta11(g,f,1280,%s)' % json.dumps(logo)) if logo else PREP, [ancho / 1280, exporta.QUIENES, ancho])
            for j in range(i, len(F), k): open(f"{a}/{j + 1:06d}.jpg", "wb").write(base64.b64decode(q.evaluate("f=>cua(f)", F[j])))
            b.close(); assert not mal, mal
    with ThreadPoolExecutor(k) as t: list(t.map(parte, range(min(k, len(F)))))
def prepara():
    tmp = os.environ.get("B11") or tempfile.mkdtemp(prefix="b11-")
    if not os.path.exists(tmp + "/lecho.png"): os.makedirs(tmp, exist_ok=True); os.path.exists(tmp + "/ala") or exporta.prepara(tmp); capas(tmp)
    motor(tmp); return tmp, exporta.sirve(tmp)
def une(a, wav, salida): subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "60", "-i", a + "/%06d.jpg", "-i", wav, "-vf", exporta.COLOR, *exporta.X264, "-crf", "21", "-maxrate", "10M", "-bufsize", "18M", "-g", "120", "-c:a", "aac", "-b:a", "256k", "-t", str(N / 60), salida], check=True)
def juego(url, C, efe, mus):
    """Los tramos del juego: 1280 x 540, 60 cuadros, H.264, en dos vueltas. Tope: 9 MB todo y 500 KB lo que se baja para partir."""
    import re, numpy as np
    from PIL import Image
    from scipy.io import wavfile
    O = RAIZ + "/assets/intro/"; J = open(RAIZ + "/game/intro.js").read(); V = re.search(r"V='(-\d+)'", J)[1]; T = json.loads(subprocess.run(["node", "-e", J + ";console.log(JSON.stringify([Intro.TRAMOS,Intro.LAMINAS]))"], capture_output=True, text=True, check=True).stdout); fin = tempfile.mkdtemp(prefix="fin-"); dibuja(url, list(range(2025, N)), 1280, fin, logo=PORTADA)
    de = lambda f: f"{fin}/{f - 2024:06d}.jpg" if f >= 2025 else f"{C}/{f + 1:06d}.jpg"; os.makedirs(O, exist_ok=True); [os.remove(O + x) for x in os.listdir(O)]
    for q in T[0]:
        l = tempfile.mktemp(".txt"); open(l, "w").write("".join(f"file '{de(f)}'\nduration 0.0166666667\n" for f in range(q["de"], q["b"]))); p = tempfile.mktemp(); k = KBPS[q["i"]]
        b = ["ffmpeg", "-v", "error", "-y", "-r", "60", "-f", "concat", "-safe", "0", "-i", l, "-vf", "scale=1280:540:flags=lanczos:out_color_matrix=bt709:out_range=tv", *exporta.X264, "-preset", "veryslow", "-level", "4.0", "-tune", "animation", "-b:v", f"{k}k", "-maxrate", f"{k * 2.4:.0f}k", "-bufsize", f"{k * 3}k", "-g", "300", "-r", "60", "-an", "-passlogfile", p]
        subprocess.run(b + ["-pass", "1", "-f", "null", "/dev/null"], check=True); subprocess.run(b + ["-pass", "2", RAIZ + "/" + q["url"]], check=True); print(q["url"], os.path.getsize(RAIZ + "/" + q["url"]) // 1024, "KB", flush=True)
    for f, u in T[1]: Image.open(de(min(N - 1, f + (18 if f in range(1475, 1800) else 0) if f != 2100 else 2300))).convert("RGB").resize((800, 338), Image.LANCZOS).save(RAIZ + "/" + u, quality=38, method=6)
    r, E = wavfile.read(efe); r, M = wavfile.read(mus); t = np.arange(len(M)) / r; d = E + M * np.interp(t, [0, 36.2, 37.2], [1, 1, 0])[:, None]; w = tempfile.mktemp(".wav"); wavfile.write(w, r, d.astype(np.float32)); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", w, "-c:a", "libmp3lame", "-b:a", "160k", RAIZ + "/assets/efectos-02.mp3"], check=True)
    Image.open(AQUI + "/../logo-limpio.webp").save(RAIZ + "/assets/logo.webp", quality=92, method=6); shutil.rmtree(fin); print("assets/intro", sum(os.path.getsize(O + x) for x in os.listdir(O)) // 1024, "KB; mezcla", os.path.getsize(RAIZ + "/assets/efectos-02.mp3") // 1024, "KB")
KBPS = [1130, 2400, 1380, 1760, 1700, 1420]
if __name__ == "__main__":
    tmp, url = prepara(); a = tempfile.mkdtemp(prefix="cuadros-")
    if sys.argv[1] == "cuadros":
        F = [int(v) for v in sys.argv[4:]]; dibuja(url, F, int(sys.argv[3]), a, min(3, len(F))); os.makedirs(sys.argv[2], exist_ok=True)
        for i, f in enumerate(F): shutil.move(f"{a}/{i + 1:06d}.jpg", f"{sys.argv[2]}/{f:04d}.jpg")
    elif sys.argv[1] == "dibuja":
        d, h = map(int, sys.argv[4:6]) if len(sys.argv) > 5 else (0, N); dibuja(url, list(range(d, h)), int(sys.argv[3]), a, 2); os.makedirs(sys.argv[2], exist_ok=True)
        for f in range(d, h): shutil.move(f"{a}/{f - d + 1:06d}.jpg", f"{sys.argv[2]}/{f + 1:06d}.jpg")
    elif sys.argv[1] == "juego": juego(url, *sys.argv[2:5])
    else:
        W = int(sys.argv[4]) if len(sys.argv) > 4 else 1280; dibuja(url, list(range(N)), W, a)
        une(a, sys.argv[3], sys.argv[2])
    os.environ.get("GUARDA") and shutil.copytree(a, os.environ["GUARDA"]); shutil.rmtree(a)
