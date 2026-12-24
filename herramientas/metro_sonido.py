"""Arma assets/metro-52.mp3: frenada larga, puertas y trinquete de la palanca.

  python3 herramientas/metro_sonido.py <carpeta con metalLatch.mp3 de Kenney>

Fuentes: assets/riel.mp3 (NS-16 real, SoccerFemCHI, CC BY 4.0) y el trinquete de Kenney (CC0). El chirrido de la frenada es el
segundo 3 a 4 de la grabacion, estirado por vocoder de fase: los tonos son los del tren. Creditos en assets/metro-credito.txt.
"""
import subprocess, sys
from pathlib import Path
import numpy as np
R = Path(__file__).resolve().parents[1]; K = Path(sys.argv[1]); SR = 44100
def lee(f): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).astype(float)
def estira(x, k, n=2048, s=512):
    w = np.hanning(n); F = np.array([np.fft.rfft(w * x[i:i + n]) for i in range(0, len(x) - n, s)]); w0 = 2 * np.pi * np.arange(n // 2 + 1) * s / n
    pasos = np.arange(0, len(F) - 1.001, 1 / k); f = np.angle(F[0]); o = np.zeros(int(len(pasos) * s + n))
    for t, q in enumerate(pasos):
        i = int(q); a = q - i; m = (1 - a) * abs(F[i]) + a * abs(F[i + 1]); o[t * s:t * s + n] += w * np.fft.irfft(m * np.exp(1j * f)); d = np.angle(F[i + 1]) - np.angle(F[i]) - w0; f = f + w0 + (d - 2 * np.pi * np.round(d / (2 * np.pi)))
    return o / 1.5
def tono(x, r): i = np.cumsum(r); i = i[i < len(x) - 1]; return np.interp(i, np.arange(len(x)), x)      # r: velocidad de lectura por muestra
def filtro(x, bajo, alto):
    F = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(F * np.clip((f - bajo * .8) / (bajo * .2 + 1), 0, 1) * np.clip((alto * 1.2 - f) / (alto * .2), 0, 1), len(x))
def env(n, *p): t = np.arange(n) / SR; return np.interp(t, [a for a, _ in p], [b for _, b in p])
def norma(x, pico): return x * pico / (abs(x).max() + 1e-9)
def suma(a, b, t=0):
    i = int(t * SR); o = np.zeros(max(len(a), i + len(b))); o[:len(a)] += a; o[i:i + len(b)] += b; return o
riel = lee(R / "assets/riel.mp3"); corte = lambda a, d: riel[int(a * SR):int((a + d) * SR)]
D = 5.7; n = int(D * SR); azar = np.random.default_rng(18)
chirrido = estira(corte(3.04, .92), 7.4); r = np.linspace(.74, .50, n); chirrido = norma(filtro(tono(chirrido, r), 900, 7800), 1)
chirrido = np.pad(chirrido, (0, max(0, n - len(chirrido))))[:n] * env(n, (0, 0), (.25, .55), (1.2, .8), (3.6, .72), (5.2, 1), (5.55, .9), (5.7, 0)) * (1 + .16 * np.sin(2 * np.pi * 7.3 * np.arange(n) / SR))
marcha = norma(tono(np.tile(corte(.1, 2.8), 4), np.linspace(1.12, .30, n)), 1); marcha = np.pad(marcha, (0, max(0, n - len(marcha))))[:n] * env(n, (0, .9), (3, .7), (5.4, .2), (5.7, 0))
freno = .62 * chirrido + .7 * marcha
aire = norma(filtro(corte(4, .7), 500, 9000), 1) * env(len(corte(4, .7)), (0, 0), (.02, 1), (.2, .6), (.7, 0))
golpe = np.sin(2 * np.pi * np.cumsum(np.linspace(92, 38, int(.3 * SR))) / SR) * env(int(.3 * SR), (0, 0), (.01, 1), (.3, 0))
freno = norma(suma(suma(freno, .55 * golpe, D - .12), .6 * aire, D - .02), .82)
# Puertas: el aire y el aviso son del NS-16; la hoja que corre y el tope son sintesis.
hoja = lambda d, a, b: (lambda m: norma(filtro(azar.standard_normal(m), a, b), 1) * env(m, (0, 0), (d * .3, 1), (d * .8, .8), (d, 0)))(int(d * SR))
abre = norma(suma(suma(.8 * aire, .42 * hoja(.62, 260, 1500), .16), .8 * golpe, .74), .75)
aviso = estira(corte(4.72, .6), 1.7); aviso = norma(aviso[:int(.62 * SR)], 1) * env(int(.62 * SR), (0, 0), (.02, 1), (.5, .9), (.62, 0))
cierra = norma(suma(suma(suma(.55 * aviso, .5 * aire, .5), .42 * hoja(.55, 260, 1700), .58), golpe, 1.08), .75)
toma = norma(lee(K / "metalLatch.mp3"), .7)
PARTES = [("freno", freno), ("abre", abre), ("cierra", cierra), ("palanca", toma)]; o = np.zeros(0)
for nombre, x in PARTES:
    m = int(.012 * SR); x = x.copy(); x[:m] *= np.linspace(0, 1, m); x[-m:] *= np.linspace(1, 0, m); print("%-8s inicio %.3f  duracion %.3f" % (nombre, len(o) / SR, len(x) / SR)); o = np.concatenate([o, x, np.zeros(int(.1 * SR))])
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-b:a", "96k", str(R / "assets/metro-52.mp3")], input=o.astype(np.float32).tobytes(), check=True)
