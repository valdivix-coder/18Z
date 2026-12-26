#!/usr/bin/env python3
"""El trueno con que cae el logo (B140). Reemplaza al golpe de fierro de la B138. `python3 herramientas/trueno.py` escribe assets/trueno.mp3.

No es ruido filtrado: es un rayo. Se dibuja un canal quebrado de kilómetro y medio que cae cerca, con sus ramas, y se suma la onda de choque de cada medio metro
según lo que demora en llegar. Lo cercano llega junto y seco (el chasquido); lo de arriba llega después, más grave y a pedazos (el retumbo). Detrás, el eco de la
ciudad y la cordillera, y un golpe hondo para que el logo pese. Antes, una bocanada de aire que se corta.
Pega a los 0,43 s: la caída del logo (`stamp`, en demo.css) toca fondo en ese mismo instante. Si cambias uno, cambia el otro."""
import os, subprocess, tempfile
import numpy as np
from scipy import signal
from scipy.io import wavfile
SR, DUR, PEGA, C = 44100, 4.4, .43, 343.
N = int(SR * DUR); t = np.arange(N) / SR; r = np.random.default_rng(1879)
pas = lambda x, tipo, f, o=2: signal.sosfilt(signal.butter(o, f, tipo, fs=SR, output='sos'), x)


def canal(desde, rumbo, largo, quiebre):
    """Un rayo camina en tramos de 3 a 14 m que se tuercen al azar, y cada tanto cambia de rumbo: un trozo que queda de costado llega todo junto, y eso es lo que
    hace rodar al trueno. Devuelve dos puntos por metro —a distancias al azar: parejos, silban— y la fuerza de su tramo."""
    p = np.array(desde, float); base = np.array(rumbo, float); base /= np.linalg.norm(base); va = base.copy(); pts, fza = [], []; hecho = 0; dobla = 90
    while hecho < largo:
        if hecho > dobla: va = base + r.normal(size=3) * (.95, .95, .55); va /= np.linalg.norm(va); dobla = hecho + r.uniform(50, 150)
        paso = r.uniform(3, 14); u = va + r.normal(size=3) * quiebre; u /= np.linalg.norm(u); k = max(1, int(paso * 2))
        pts.append(p + u * paso * r.uniform(size=k)[:, None]); fza.append(np.full(k, r.lognormal(0, .55))); p = p + u * paso; hecho += paso
    return np.concatenate(pts), np.concatenate(fza)


def rayo():
    """Llega primero lo más cercano: se corre todo para que ese instante sea PEGA."""
    tronco, f = canal((62, 0, 0), (.1, .06, 1), 1700, .42); trozos = [(tronco, f)]
    for _ in range(7):                                                  # las ramas salen del tronco y mueren pronto
        k = r.integers(120, len(tronco) - 200); p, g = canal(tronco[k], r.normal(size=3) + (0, 0, -.6), r.uniform(60, 260), .6); trozos.append((p, g * np.linspace(.6, .1, len(g))))
    P = np.concatenate([a for a, _ in trozos]); F = np.concatenate([b for _, b in trozos]); d = np.linalg.norm(P - (0, 0, 1.6), axis=1); llega = (d - d.min()) / C + PEGA; sal = np.zeros((N, 2)); lado = .5 + .42 * np.tanh((P[:, 1] - P[0, 1]) / 90)
    cortes = np.geomspace(d.min() * .999, d.max() * 1.001, 15)
    for a, b in zip(cortes, cortes[1:]):                                # cada capa de distancia, con su onda: más lejos, más larga y más opaca
        q = (d >= a) & (d < b) & (llega < DUR - .05); m = (a * b) ** .5
        if not q.any(): continue
        n = int(SR * .0015 * (m / 62) ** .5); onda = np.linspace(1, -1, n); onda = np.concatenate([onda, np.zeros(200)]); f = min(15000, 13500 * (62 / m) ** .62)
        for c, g in ((0, 1 - lado), (1, lado)):
            tren = np.bincount((llega[q] * SR).astype(int), F[q] * g[q] * (62 / d[q]) ** .62, N)[:N]; sal[:, c] += pas(signal.fftconvolve(tren, onda)[:N], 'lowpass', f, 1)
    return sal


def eco(x, seg, cae, tono):
    k = int(SR * seg); return pas(signal.fftconvolve(x, r.normal(size=k) * np.exp(-np.arange(k) / SR * cae))[:N], 'lowpass', tono)


def aire():
    """Una bocanada que sube de tono y se corta justo antes: el silencio le hace sitio al trueno."""
    y = np.zeros(N); T = np.linspace(0, PEGA, 24)
    for a, b in zip(T, T[1:]):
        f = 180 * 9 ** ((a / PEGA) ** 1.3); y += pas(r.normal(size=N), 'bandpass', (f * .6, f * 1.6)) * np.clip(1 - np.abs(t - (a + b) / 2) / (b - a), 0, 1)
    return y * np.clip(t / PEGA, 0, 1) ** 2 * np.clip((PEGA - .012 - t) / .05, 0, 1)


def desgarro():
    """El aire que se rasga justo al pegar: chispas cortísimas, muy juntas al principio. Es lo que un parlante de teléfono sí alcanza a decir."""
    y = np.zeros((N, 2))
    for _ in range(420):
        k = int(SR * (PEGA + r.exponential(.055))); n = r.integers(20, 130); y[k:k + n] += (r.normal(size=n) * np.exp(-np.arange(n) / n * 4))[:, None] * r.lognormal(-.4, .7) * (r.uniform(.4, 1), r.uniform(.4, 1))
    return np.stack([pas(y[:, c], 'bandpass', (1100, 7500)) for c in (0, 1)], 1)


def rueda():
    """Lejos, el trueno crece y se apaga a olas."""
    x = pas(r.normal(size=N), 'lowpass', 2.2); return np.exp(.62 * x / x.std() * np.clip((t - PEGA - .3) / .5, 0, 1))


def hondo():
    d = np.maximum(0, t - PEGA); return np.sin(2 * np.pi * np.cumsum(33 + 62 * np.exp(-d / .07)) / SR) * np.exp(-d / .5) * np.minimum(1, d / .002) * (t >= PEGA)


if __name__ == '__main__':
    y = rayo(); y /= np.abs(y).max(); seco = y.copy()
    for c in (0, 1):
        x = seco[:, c]; q = eco(x, 1.9, 2.3, 1500); y[:, c] += .4 * q / np.abs(q).max()
        for dt, g in ((.61 + .03 * c, .34), (1.34 - .05 * c, .26), (2.12, .17)): k = int(SR * dt); y[k:, c] += g * pas(x, 'lowpass', 900)[:N - k]      # la cordillera contesta
    y *= rueda()[:, None]; q = desgarro(); y += .5 * q / np.abs(q).max()
    y = np.tanh(y * 3.1) / np.tanh(3.1)                                 # se aprieta: que en un parlante chico el retumbo tambien se oiga
    y = y + .5 * np.stack([pas(y[:, c], 'bandpass', (260, 1100), 1) for c in (0, 1)], 1)
    y += .42 * hondo()[:, None] + .055 * aire()[:, None]
    y = np.stack([pas(y[:, c], 'highpass', 28) for c in (0, 1)], 1) * (np.minimum(1, (DUR - t) / 1.5) ** 1.3 * np.exp(-np.maximum(0, t - PEGA) / 3.2))[:, None]; y *= .8 / np.abs(y).max()
    sal = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets/trueno.mp3')
    with tempfile.TemporaryDirectory() as d:
        wavfile.write(d + '/g.wav', SR, (y * 32767).astype(np.int16)); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', d + '/g.wav', '-b:a', '128k', sal], check=True)
    e = np.abs(y).max(1); print(sal, os.path.getsize(sal), 'pico en %.3f s' % (np.argmax(e) / SR), 'primer golpe %.3f s' % (np.argmax(e > .4) / SR))
