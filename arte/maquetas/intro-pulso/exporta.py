#!/usr/bin/env python3
"""El video de la intro, dibujado por el mismo motor del juego (game/intro.js) con el arte al tamaño del ilustrador.
    exporta.py maestro <salida.mp4> [ancho]     36,25 s a 60 cuadros, H.264 y AAC, con su mezcla (1920 de ancho si no se dice otra cosa)
    exporta.py alameda                          el clip del juego: assets/intro/alameda-02.mp4, su último cuadro y las tres láminas de respaldo
    exporta.py mezcla <salida.wav> [original]   solo el sonido; con `original`, la curva de música que traía el montaje de Codex, para comparar
    exporta.py cuadros <carpeta> <ancho> <cuadros...>
Cuatro navegadores se reparten los cuadros. Z18_CHROME: la ruta de Chromium."""
import os, sys, json, base64, subprocess, tempfile, threading, http.server, shutil
from concurrent.futures import ThreadPoolExecutor
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.abspath(AQUI + "/../../.."); sys.path.insert(0, AQUI)
QUIENES = ["elboris", "eltono", "abuela", "lamami", "soajane", "pedrito", "papito", "falzate", "fiera", "lamon", "tiaevelyn", "tatan"]
PAGINA = b'<!doctype html><meta charset="utf-8"><script src="/arte/entregas/encargo-11/motor/intro-165.js"></script><script src="/arte/maquetas/intro-pulso/noticias.js"></script><canvas id="c"></canvas>'
def sirve(tmp):
    class H(http.server.BaseHTTPRequestHandler):
        def log_message(s, *a): pass
        def do_GET(s):
            p = s.path.split("?")[0]; f = None if p == "/" else tmp + p[2:] if p.startswith("/t/") else RAIZ + p; b = PAGINA if f is None else open(f, "rb").read() if os.path.isfile(f) else None
            s.send_response(200 if b is not None else 404); s.send_header("Content-Type", "text/html" if f is None else "text/javascript" if f.endswith(".js") else "application/octet-stream"); s.end_headers(); b and s.wfile.write(b)
    v = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H); threading.Thread(target=v.serve_forever, daemon=True).start(); return f"http://127.0.0.1:{v.server_port}/"
PREPARA = '''async([D,Q,ancho])=>{const im={densidad:Math.max(1.5,D)},pone=async(n,u)=>{const q=new Image();q.src=u;await q.decode();im[n]=q;};
 const TN=await(await fetch('/t/noticias.json')).json(),P=await(await fetch('/t/tabla.json')).json(),cal={};
 await Promise.all([...['ciudad','rio','llave','foto','junta','santiago','agua','oficinista','pareja','gota','noticias','n0812','n2015','n2103'].map(n=>pone(n,'/t/'+n+'.png')),...Q.map(n=>pone('p-'+n,'/assets/p-'+n+'.webp')),pone('rostros','/arte/entregas/intro-agua/pulso/franjas.webp'),pone('logo','/assets/logo.webp'),pone('portada','/assets/portada-03.webp'),pone('calle','/t/calle.png')]);
 window.calle=k=>k<1050?k-975:k>=1150&&k<1200?k-1002:k>=1300&&k<1350?k-1027:k>=1450&&k<1500?k-1052:-1;
 window.trae=async f=>{const k=calle(f);if(k<0||f<975||cal[k])return;const q=new Image();q.src='/t/ala/'+String(k+1).padStart(3,'0')+'.png';await q.decode();for(const j in cal)delete cal[j];cal[k]=q;};
 Intro.usa({im,P,calle:(g,n)=>{Noticias.pinta(g,n,k=>cal[k],im,TN);return true;}});
 const c=document.getElementById('c');c.width=Math.round(1280*D);c.height=Math.round(540*D);const g=c.getContext('2d');g.imageSmoothingQuality='high';
 window.cua=async f=>{await trae(f);g.setTransform(D,0,0,D,0,0);g.clearRect(0,0,1280,540);Intro.pinta(g,f);const b=await new Promise(r=>c.toBlob(r,'image/jpeg',.985)),a=new Uint8Array(await b.arrayBuffer());let s='';for(let i=0;i<a.length;i+=32768)s+=String.fromCharCode.apply(null,a.subarray(i,i+32768));return btoa(s);};}'''
def prepara(tmp):
    import piezas, noticias
    L, T = piezas.arma(True); [im.save(f"{tmp}/{n}.png", compress_level=1) for n, im in L.items()]; json.dump(T, open(tmp + "/tabla.json", "w")); noticias.arma(tmp)
    os.makedirs(tmp + "/ala"); subprocess.run(["ffmpeg", "-v", "error", "-i", AQUI + "/../intro/alameda-60.mp4", "-fps_mode", "passthrough", "-compression_level", "1", tmp + "/ala/%03d.png"], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-i", tmp + "/ala/448.png", "-vf", "crop=1280:540:0:22", tmp + "/calle.png"], check=True)
def dibuja(url, F, ancho, a):      # escribe a/000001.jpg… en el orden de F
    from playwright.sync_api import sync_playwright
    def parte(k):
        with sync_playwright() as p:
            b = p.chromium.launch(executable_path=os.environ.get("Z18_CHROME")); q = b.new_page(); mal = []; q.on("pageerror", lambda e: mal.append(str(e))); q.goto(url); q.evaluate(PREPARA, [ancho / 1280, QUIENES, ancho])
            for i in range(k, len(F), 4): open(f"{a}/{i + 1:06d}.jpg", "wb").write(base64.b64decode(q.evaluate("f=>cua(f)", F[i])))
            b.close(); assert not mal, mal
    with ThreadPoolExecutor(4) as t: list(t.map(parte, range(min(4, len(F)))))
MEZCLA = '''async(original)=>{const ac=new OfflineAudioContext(2,Math.round(36.25*48000),48000),trae=async(u,l)=>{const b=await ac.decodeAudioData(await(await fetch(u)).arrayBuffer());b.largo=l;return b;};
 const B={musica:await trae('/assets/cenizas-44.mp3',40.1),efectos:await trae(original?'/t/ambiente.ogg':'/t/efectos.wav',36.25),trueno:await trae('/assets/trueno.mp3',4.5)};
 Intro.suena(ac,ac.destination,B,0,0,true,original?[[0,.45],[4.9,.91],[31.58,.91],[32.37,.1],[32.89,.1],[33.69,.42],[34.06,.42],[34.85,.86],[35.22,.86],[36.25,0]]:null);
 const r=await ac.startRendering(),a=r.getChannelData(0),b=r.getChannelData(1),o=new Float32Array(a.length*2);for(let i=0;i<a.length;i++){o[2*i]=a[i];o[2*i+1]=b[i];}const u=new Uint8Array(o.buffer);let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode.apply(null,u.subarray(i,i+32768));return btoa(s);}'''
def mezcla(url, tmp, wav, original=False):
    import sonido, numpy as np, pyloudnorm
    from scipy.io import wavfile
    from scipy.signal import resample_poly
    from playwright.sync_api import sync_playwright
    sonido.arma(tmp + "/efectos.wav"); shutil.copy(RAIZ + "/arte/entregas/intro-agua/pulso/ambiente.ogg", tmp + "/ambiente.ogg")
    with sync_playwright() as p: b = p.chromium.launch(executable_path=os.environ.get("Z18_CHROME")); q = b.new_page(); q.goto(url); d = np.frombuffer(base64.b64decode(q.evaluate(MEZCLA, original)), np.float32).reshape(-1, 2).astype(float); b.close()
    m = pyloudnorm.Meter(48000); d = d * 10 ** ((-16 - m.integrated_loudness(d)) / 20); alto = lambda d: 20 * np.log10(np.abs(resample_poly(d, 4, 1)).max())
    # El tope: lo que pasa de -1,5 dB se dobla con suavidad en unos milisegundos alrededor del golpe, sin cortar la onda
    if alto(d) > -1.3:
        from scipy.ndimage import minimum_filter1d, gaussian_filter1d
        g = np.minimum(1, 10 ** (-1.6 / 20) / np.maximum(1e-9, np.abs(d).max(1))); g = gaussian_filter1d(minimum_filter1d(g, 480), 90); d = d * g[:, None]
    wavfile.write(wav, 48000, d.astype(np.float32)); return dict(LUFS=round(m.integrated_loudness(d), 2), dBTP=round(alto(d), 2))
X264 = ["-c:v", "libx264", "-preset", "medium", "-profile:v", "high", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", "-movflags", "+faststart"]; COLOR = "scale=out_color_matrix=bt709:out_range=tv"
if __name__ == "__main__":
    q = sys.argv[1]; tmp = tempfile.mkdtemp(prefix="intro-", dir=os.environ.get("S")); url = sirve(tmp)
    if q == "mezcla": print(mezcla(url, tmp, sys.argv[2], len(sys.argv) > 3))
    else:
        prepara(tmp); a = tmp + "/c"; os.makedirs(a)
        if q == "cuadros":
            F = [int(v) for v in sys.argv[4:]]; dibuja(url, F, int(sys.argv[3]), a); os.makedirs(sys.argv[2], exist_ok=True)
            for i, f in enumerate(F): shutil.move(f"{a}/{i + 1:06d}.jpg", f"{sys.argv[2]}/{f + 1:04d}.jpg")
        elif q == "maestro":
            W = int(sys.argv[3]) if len(sys.argv) > 3 else 1920; dibuja(url, list(range(2175)), W, a); print(mezcla(url, tmp, tmp + "/m.wav"))
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "60", "-i", a + "/%06d.jpg", "-i", tmp + "/m.wav", "-vf", COLOR, *X264, "-crf", "18", "-maxrate", "12M", "-bufsize", "18M", "-g", "120", "-c:a", "aac", "-b:a", "256k", "-t", "36.25", sys.argv[2]], check=True)
            # y una copia liviana, para mandarla por mensaje
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", sys.argv[2], "-vf", "scale=1280:-2:flags=lanczos", *X264, "-crf", "23", "-maxrate", "5M", "-bufsize", "8M", "-g", "120", "-c:a", "copy", sys.argv[2].replace(".mp4", "-liviana.mp4")], check=True)
        elif q == "alameda":
            dibuja(url, list(range(975, 1500)), 1280, a); o = RAIZ + "/assets/intro/alameda-02.mp4"; b = ["ffmpeg", "-v", "error", "-y", "-framerate", "60", "-i", a + "/%06d.jpg", "-vf", COLOR, *X264, "-level", "3.2", "-tune", "animation", "-b:v", "2900k", "-maxrate", "6000k", "-bufsize", "7000k", "-g", "150", "-force_key_frames", "expr:" + "+".join(f"eq(n,{k})" for k in (0, 75, 175, 225, 325, 375, 475)), "-an", "-passlogfile", tmp + "/p"]
            subprocess.run(b + ["-pass", "1", "-f", "null", "/dev/null"], check=True); subprocess.run(b + ["-pass", "2", o], check=True)
            from PIL import Image
            for n, k in (("calle", 524), ("nota1050", 130), ("nota1200", 275), ("nota1350", 400)): Image.open(f"{a}/{k + 1:06d}.jpg").save(RAIZ + f"/assets/intro/{n}-03.webp", quality=78, method=6)
            for n in ("alameda-02.mp4", "calle-03.webp", "nota1050-03.webp", "nota1200-03.webp", "nota1350-03.webp"): print(n, os.path.getsize(RAIZ + "/assets/intro/" + n) // 1024, "KB")
    shutil.rmtree(tmp)
