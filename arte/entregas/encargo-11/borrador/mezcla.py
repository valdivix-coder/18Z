#!/usr/bin/env python3
"""La mezcla del borrador del encargo 11: `mezcla.py <salida.wav>`. La canción y la gota son las de la B165; los efectos nuevos se sintetizan aquí. Los tiempos van en cuadros de 60 por segundo."""
import os, sys, subprocess, tempfile, importlib.util, numpy as np, pyloudnorm
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, resample_poly
from scipy.ndimage import minimum_filter1d, gaussian_filter1d
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.abspath(AQUI + "/../../../.."); R = 48000; N = 2325; L = N * 800; azar = np.random.default_rng(18)
def lee(f):
    w = tempfile.mktemp(".wav"); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f, "-ar", str(R), "-ac", "2", "-c:a", "pcm_f32le", w], check=True); a = wavfile.read(w)[1].astype(float); os.remove(w); return a
def viejos():
    e = importlib.util.spec_from_file_location("s165", RAIZ + "/arte/maquetas/intro-pulso/sonido.py"); m = importlib.util.module_from_spec(e); e.loader.exec_module(m); w = tempfile.mktemp(".wav"); m.arma(w); a = wavfile.read(w)[1].astype(float); os.remove(w); return a
def pon(P, x, cuadro, g=1, pan=0):
    i = int(cuadro * 800); x = np.atleast_2d(x.T).T; x = np.repeat(x, 2, 1) if x.shape[1] == 1 else x; j = min(L, i + len(x)); P[i:j] += x[:j - i] * g * np.array([min(1, 1 - pan), min(1, 1 + pan)])
t_ = lambda s: np.arange(int(s * R)) / R
ruido = lambda s: azar.standard_normal(int(s * R))
def banda(x, a, b): return sosfilt(butter(2, [a, b], "band", fs=R, output="sos"), x)
def barre(s, fs, q=.5):      # ruido con un filtro que se mueve: `fs` son las frecuencias por las que pasa
    x = ruido(s); n = len(x); o = np.zeros(n); b = 1024; w = np.hanning(2 * b)
    for i in range(0, n - 2 * b, b):
        f = np.interp(i / n, np.linspace(0, 1, len(fs)), fs); o[i:i + 2 * b] += banda(x[i:i + 2 * b], f * (1 - q), min(R * .45, f * (1 + q))) * w
    return o / (np.abs(o).max() + 1e-9)
def env(n, a, d): t = np.arange(n) / R; return np.minimum(1, t / a) * np.exp(-np.maximum(0, t - a) / d)
def grave(s, f0, f1, d): t = t_(s); f = f1 + (f0 - f1) * np.exp(-t / .045); return np.sin(2 * np.pi * np.cumsum(f) / R) * np.exp(-t / d)
def gotita(f0, s=.09): t = t_(s); return np.sin(2 * np.pi * np.cumsum(f0 * (1 + 1.3 * t / s)) / R) * np.exp(-t / (s * .3)) * np.minimum(1, t / .002)
def chapuzon(s, d, a, b): x = banda(ruido(s), a, b); return x / np.abs(x).max() * env(len(x), .004, d)
def tramo(P, v, de, a, donde, g=1, orilla=6):      # un pedazo de los efectos de la B165, con orillas suaves
    x = v[int(de * 800):int(a * 800)].copy(); n = int(orilla * 800); f = np.linspace(0, 1, n)[:, None]; x[:n] *= f; x[-n:] *= f[::-1]; pon(P, x, donde, g)
def arma():
    M = lee(RAIZ + "/assets/cenizas-44.mp3")[:L]; V = viejos(); T = lee(RAIZ + "/assets/trueno.mp3"); E = np.zeros((L, 2))
    # 0 · viento en el papel, dos tirones y el hilo que se corta en 75
    tramo(E, V, 0, 224, 0, 1.5); x = barre(3.6, [500, 900, 700, 1300, 600, 500], .5); pon(E, x * (.5 + .5 * np.sin(2 * np.pi * 7.3 * t_(3.6)[:len(x)])) * np.hanning(len(x)), 0, .10)
    for c in (0, 25, 50): t = t_(.35); pon(E, np.sin(2 * np.pi * (310 + 60 * t) * t) * np.sin(2 * np.pi * 23 * t) * np.exp(-t / .12), c, .05)
    t = t_(.5); pon(E, chapuzon(.12, .012, 1500, 9000) , 75, .55); pon(E, np.sin(2 * np.pi * np.cumsum(900 * np.exp(-t / .1) + 120) / R) * np.exp(-t / .09), 75, .28)
    # 192 a 240 · la cámara cae
    x = barre(1.0, [300, 700, 2600, 3000, 900, 300], .55); pon(E, x * np.interp(np.arange(len(x)) / len(x), [0, .45, .6, 1], [0, 1, .8, 0]) ** 1.6, 188, .50)
    # 225 · el río; el papel toca en 325: poca agua, porque es papel
    tramo(E, V, 390, 420, 222, 1.2); tramo(E, V, 225, 428, 246, 1.2, 8); pon(E, chapuzon(.35, .07, 700, 4200), 325, .20); pon(E, chapuzon(.3, .05, 1200, 6000), 331, .12)
    for j in range(7): pon(E, gotita(700 + 900 * azar.random()), 326 + 3 * j + 3 * azar.random(), .06, azar.random() - .5)
    for j in range(9): pon(E, gotita(260 + 160 * azar.random(), .14), 396 + 5 * j, .07)
    # 450 · la llave; 525 · la cañería; 600 · vuelve verde
    tramo(E, V, 450, 527, 450, 1); tramo(E, V, 598, 960, 598, 1); n = t_(1.25); x = barre(1.25, [180, 260, 420, 800], .6); pon(E, x * np.interp(n[:len(x)], [0, .05, 1.1, 1.25], [.2, .5, 1, 0]), 525, .42); pon(E, np.sin(2 * np.pi * 46 * n) * (.6 + .4 * np.sin(2 * np.pi * 9 * n)) * np.interp(n, [0, .1, 1.15, 1.25], [0, .6, 1, 0]), 525, .30)
    for j in range(26): pon(E, gotita(180 + 260 * azar.random(), .12), 527 + 2.7 * j, .10, .8 * (1 - 2 * j / 26))
    for c in (505, 519, 606, 623, 640): t = t_(.16); pon(E, np.sin(2 * np.pi * np.cumsum(150 + 130 * np.exp(-((t - .06) / .03) ** 2)) / R) * np.sin(np.pi * t / .16) ** 2, c, .20)
    pon(E, grave(.5, 120, 48, .16), 675, .30); x = barre(.84, [200, 500, 1400, 2600], .4); pon(E, x * np.linspace(0, 1, len(x)) ** 2.2, 700, .22); pon(E, grave(.6, 140, 42, .2), 750, .55)
    for c in (703, 713, 721, 728, 734, 739, 743, 746): pon(E, chapuzon(.05, .006, 900, 5000), c, .10)
    # 964 · el flash: el obturador se adelanta a la luz; de 975 a 1499 la Alameda suena como estaba
    tramo(E, V, 962, 980, 958, 1, 2); tramo(E, V, 980, 1494, 980, 1, 3)
    # 1500 · doce golpes, uno por pulso
    for k in range(12):
        c = 1500 + 25 * k; pon(E, grave(.32, 190 if k % 3 else 150, 62 if k % 3 else 48, .075 if k % 3 else .12), c, .34 if k % 3 else .5); x = barre(.17, [900, 3200], .5); pon(E, x * np.linspace(0, 1, len(x)) ** 2, c - 9, .14, .8 * ((k % 6) / 2.5 - 1)); pon(E, chapuzon(.1, .016, 1200, 7000), c, .12, .8 * ((k % 6) / 2.5 - 1))
    # 1800 · las pisadas
    for c, g, p in ((1806, .2, -.2), (1809, .2, .2), (1814, .2, -.3), (1817, .2, .3), (1825, .5, 0), (1831, .22, -.2), (1834, .22, .2), (1840, .25, -.5), (1843, .25, .5), (1850, .62, 0)): pon(E, grave(.3, 130, 50, .07), c, g, p); pon(E, chapuzon(.12, .022, 400, 3000), c, g * .3, p)
    # 1884 a 1994 · la gota, sin tocar
    tramo(E, V, 1884, 1994, 1884, 1, 2)
    # 1994 a 2025 · todo se junta, y un hueco antes del golpe
    tramo(E, V, 1994, 2024, 1994, 1, 2); x = barre(.62, [240, 700, 2400, 6000], .45); pon(E, x * np.linspace(0, 1, len(x)) ** 3, 1986, .26); pon(E, T, 33.32 * 60, 1.05)
    # 2028 · el estallido
    pon(E, grave(1.5, 150, 33, .42), 2028, .85); x = barre(1.1, [2600, 1500, 700, 380], .7); pon(E, x * env(len(x), .012, .34), 2028, .62); x = barre(.9, [500, 900, 1500, 800], .6); pon(E, x * np.hanning(len(x)), 2036, .40)
    for j in range(46): pon(E, gotita(300 + 1300 * azar.random(), .06 + .07 * azar.random()), 2036 + 56 * azar.random() ** .8, .05 + .06 * azar.random(), 1.6 * azar.random() - .8)
    for i in range(7): pon(E, chapuzon(.2, .035, 250 + 60 * i, 1900), 2061 + abs(i - 3), .10, (i - 3) / 4)
    pon(E, grave(.4, 120, 55, .1), 2062, .36); x = barre(.24, [700, 2600], .5); pon(E, x * np.hanning(len(x)), 2081, .20)
    # 2100 · el «18»: seco, grave y con madera
    x = barre(.16, [400, 1800], .5); pon(E, x * np.linspace(0, 1, len(x)) ** 2, 2090.5, .25); pon(E, grave(.9, 210, 38, .2), 2100, 1.0); t = t_(.3); pon(E, sum(np.sin(2 * np.pi * f * t) * np.exp(-t / d) for f, d in ((420, .05), (690, .035), (1130, .02))), 2100, .20); pon(E, chapuzon(.14, .014, 1500, 9000), 2100, .42)
    for j in range(9): pon(E, gotita(520 + 500 * azar.random(), .1), 2122 + 17 * j + 6 * azar.random(), .05, azar.random() - .5)
    K = np.array([[0, .80], [2, .91], [31.58, .91], [32.37, .18], [32.89, .18], [33.69, .42], [34.9, .46], [34.995, .52], [35.0, .98], [36.2, .88], [37.55, .88], [38.75, 0]]); M = M * np.interp(np.arange(L) / R, *K.T)[:, None]
    return M, E
if __name__ == "__main__":
    M, E = arma(); d = M + E; m = pyloudnorm.Meter(R); alto = lambda d: 20 * np.log10(np.abs(resample_poly(d, 4, 1)).max())
    for _ in range(3):
        d = d * 10 ** ((-16 - m.integrated_loudness(d)) / 20); g = np.minimum(1, 10 ** (-1.7 / 20) / np.maximum(1e-9, np.abs(d).max(1))); d = d * gaussian_filter1d(minimum_filter1d(g, 480), 90)[:, None]
    wavfile.write(sys.argv[1], R, d.astype(np.float32)); print(dict(LUFS=round(m.integrated_loudness(d), 2), dBTP=round(alto(d), 2), segundos=len(d) / R))
    if len(sys.argv) > 2: wavfile.write(sys.argv[2], R, E.astype(np.float32))
