#!/usr/bin/env python3
"""`sonido.py` escribe assets/efectos-01.mp3 desde los efectos sueltos del ilustrador (arte/entregas/intro-agua/pulso/ambiente.ogg), con dos cambios que pidió su propio encargo:
la interferencia de televisión queda solo en la entrada al equipo de prensa (20,00 s) y en el corte final de la señal (24,08 s). Las otras dos se sacan; ninguna suena doble."""
import os, subprocess, numpy as np
from scipy.io import wavfile
RAIZ = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + "/../../.."); R = 48000
def arma(wav):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", RAIZ + "/arte/entregas/intro-agua/pulso/ambiente.ogg", "-ar", str(R), "-ac", "2", "-c:a", "pcm_f32le", wav], check=True)
    r, a = wavfile.read(wav); a = a.copy(); assert r == R
    senal = a[int(22.44 * R):int(22.66 * R)].copy(); n = int(.012 * R); f = np.linspace(0, 1, n)[:, None]
    for x, y in ((17.42, 17.68), (22.42, 22.68)):
        i, j = int(x * R), int(y * R); a[i:i + n] *= 1 - f; a[j - n:j] *= f; a[i + n:j - n] = 0
    # El corte: la misma ráfaga, más corta y seca, justo cuando se rompe la imagen (cuadros 1445 a 1449)
    k = int(24.055 * R); L = int(.135 * R); q = senal[:L].copy(); q[-n * 3:] *= np.linspace(1, 0, n * 3)[:, None]; a[k:k + L] += q; wavfile.write(wav, R, a.astype(np.float32)); return wav
if __name__ == "__main__":
    import tempfile; w = arma(tempfile.mkdtemp() + "/e.wav"); o = RAIZ + "/assets/efectos-01.mp3"; subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", w, "-c:a", "libmp3lame", "-q:a", "5", "-ar", "44100", o], check=True); print(o, os.path.getsize(o) // 1024, "KB")
