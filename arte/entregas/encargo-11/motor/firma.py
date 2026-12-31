#!/usr/bin/env python3
"""El cierre con la firma de Neuralia para PRESENTAR la intro fuera del juego: `firma.py <intro.mp4> <mezcla.wav> <salida.mp4>`. No va en el juego.
Es la marea oficial, la misma con que abre el juego (#casa en inicio.html), sin cambiarle nada: después del último cuadro del título el fondo se va a la noche de la marca, la firma se llena y queda quieta."""
import sys, os, subprocess, tempfile, numpy as np
from scipy.io import wavfile
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.abspath(AQUI + "/../../../.."); sys.path.insert(0, RAIZ + "/pruebas"); sys.path.insert(0, AQUI)
import ayuda, sonido11 as S
from playwright.sync_api import sync_playwright
FUNDE, DURA = 30, 330      # cuadros del cruce y de la firma entera
def main(intro, wav, sale):
    a = tempfile.mkdtemp(prefix="firma-"); u = ayuda.servidor(casa=True)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get("Z18_CHROME"), args=["--no-sandbox"]); g = b.new_page(viewport={"width": 1280, "height": 540}, device_scale_factor=1.5); g.add_init_script("window.QUIETA=1"); g.goto(u); g.wait_for_timeout(600)
        g.evaluate("()=>{casaTxt.style.display='none';casaSon.style.display='none';window.AN=casa.getAnimations({subtree:true});AN.forEach(x=>x.pause())}")
        for i in range(DURA): g.evaluate("t=>AN.forEach(x=>{x.currentTime=t})", max(0, i - 14) / 60 * 1000); g.screenshot(path=f"{a}/{i + 1:04d}.png")
        b.close()
    r, x = wavfile.read(wav); n = DURA * 800; y = np.zeros((n, 2)); m = S.g("mar", .62, 60, 5200)[0]; k = min(n, len(m)); y[:k] = m[:k]; e = np.interp(np.arange(n) / 800, [0, 40, 150, 235, DURA], [0, .15, .17, .07, 0]); y *= e[:, None]
    w = a + "/m.wav"; wavfile.write(w, r, np.concatenate([x, y]).astype(np.float32))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", intro, "-framerate", "60", "-i", a + "/%04d.png", "-i", w, "-filter_complex", f"[0:v]tpad=stop_mode=clone:stop_duration={FUNDE / 60},settb=1/60,setpts=N,fps=60[a];[1:v]scale=1920:810:out_color_matrix=bt709:out_range=tv,format=yuv420p,settb=1/60,setpts=N,fps=60[b];[a][b]xfade=transition=fade:duration={FUNDE / 60}:offset={2325 / 60}[v]", "-map", "[v]", "-map", "2:a", "-c:v", "libx264", "-preset", "medium", "-profile:v", "high", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", "-crf", "20", "-maxrate", "11M", "-bufsize", "18M", "-g", "120", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", sale], check=True)
if __name__ == "__main__": main(*sys.argv[1:4])
