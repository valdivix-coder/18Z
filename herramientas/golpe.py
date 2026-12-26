#!/usr/bin/env python3
"""El golpe con que cae el logo (B138). Reemplaza a la voz que decía el nombre del juego. `python3 herramientas/golpe.py` escribe assets/golpe.mp3.

Baja el aire, el letrero de fierro pega a los 0,43 s, rebota dos veces, y detrás queda un acorde grave de re menor —la tonalidad de la señal re · la · fa— con
brasas que saltan. Todo sintetizado aquí. En `inicio.html` la caída del logo está hecha para pegar en ese mismo instante: si cambias uno, cambia el otro."""
import os, subprocess, sys, tempfile
import numpy as np
from scipy import signal
from scipy.io import wavfile
SR, DUR, PEGA = 44100, 3.0, .43
N = int(SR * DUR); t = np.arange(N) / SR; r = np.random.default_rng(18)
desde = lambda s: np.maximum(0, t - s)
pas = lambda x, tipo, f, o=2: signal.sosfilt(signal.butter(o, f, tipo, fs=SR, output='sos'), x)


def aire():
    """El letrero viene bajando: el viento sube de tono y se corta con el golpe."""
    x = r.normal(size=N); y = np.zeros(N); T = np.linspace(0, PEGA, 24)
    for a, b in zip(T, T[1:]):
        f = 260 * (3600 / 260) ** ((a / PEGA) ** 1.4); w = np.clip(1 - np.abs(t - (a + b) / 2) / (b - a), 0, 1); y += pas(x, 'bandpass', (f * .7, f * 1.45)) * w
    return y * np.clip(t / PEGA, 0, 1) ** 2.4 * (t < PEGA + .02)


def fierro(s, fuerza, cola=1.):
    """Una plancha: modos que no calzan entre sí, cada uno con su gemelo apenas desafinado."""
    d = desde(s); y = np.zeros(N)
    for i, (f, a, k) in enumerate(((147, 1, 1.5), (311, .8, 1.15), (402, .62, 1.), (547, .5, .85), (737, .42, .7), (1214, .3, .5), (1893, .22, .36), (2630, .16, .25), (3480, .12, .18))):
        y += a * np.exp(-d / (k * .34 * cola)) * (np.sin(2 * np.pi * f * d + i) + .7 * np.sin(2 * np.pi * f * 1.006 * d + 2 * i))
    return y * (t >= s) * np.minimum(1, d / .0015) * fuerza


def golpe(s, fuerza):
    d = desde(s); fase = 2 * np.pi * np.cumsum(36 + 110 * np.exp(-d / .055)) / SR
    sub = np.sin(fase) * np.exp(-d / .42); seco = pas(r.normal(size=N), 'lowpass', 1500) * np.exp(-d / .05) * 1.5; chispa = pas(r.normal(size=N), 'highpass', 2600) * np.exp(-d / .028) * .8
    return (sub * 1.5 + seco + chispa) * (t >= s) * np.minimum(1, d / .001) * fuerza


def acorde():
    d = desde(PEGA + .03); y = np.zeros(N)
    for f, a in ((73.42, 1), (110, .7), (146.83, .8), (174.61, .55), (220, .32)):
        for det in (.996, 1, 1.0045): y += a * signal.sawtooth(2 * np.pi * f * det * t + f)
    return pas(y, 'lowpass', 620, 3) * np.minimum(1, d / .22) * np.exp(-d / 1.05) * .16


def brasas():
    y = np.zeros(N)
    for _ in range(70):
        k = int(SR * (PEGA + .05 + r.exponential(.55)))
        if k < N - 400: y[k:k + 400] += r.normal(size=400) * np.exp(-np.arange(400) / r.uniform(18, 90)) * r.uniform(.05, .3)
    return pas(y, 'highpass', 1800)


if __name__ == '__main__':
    seco = np.tanh((golpe(PEGA, 1.) + fierro(PEGA, .34) + golpe(PEGA + .17, .26) + fierro(PEGA + .17, .13, .5) + golpe(PEGA + .27, .11) + fierro(PEGA + .27, .06, .35)) * 1.25)
    base = aire() * .55 + seco + acorde() + brasas(); sala = [signal.fftconvolve(base, r.normal(size=int(SR * 1.3)) * np.exp(-np.arange(int(SR * 1.3)) / SR * 4.6))[:N] for _ in range(2)]
    y = np.stack([base + .021 * q for q in sala], 1); y *= np.minimum(1, (DUR - t) / .5)[:, None]; y *= .9 / np.abs(y).max()
    sal = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets/golpe.mp3')
    with tempfile.TemporaryDirectory() as d:
        wavfile.write(d + '/g.wav', SR, (y * 32767).astype(np.int16)); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', d + '/g.wav', '-b:a', '128k', sal], check=True)
    e = np.abs(y).max(1); print(sal, os.path.getsize(sal), 'pico en %.3f s' % (np.argmax(e) / SR))
