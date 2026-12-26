"""Esfuerzos originales de los luchadores, por síntesis. Python con scipy y ffmpeg.

B138: el banco ya no parte con la voz que decía el nombre del juego; ahí suena `trueno.py`. Quedan diez segundos, un esfuerzo por segundo, y el juego los
sigue llamando 5 a 14 (`A.voice` les resta cinco). El `assets/voces-58.mp3` publicado se recortó del banco anterior para conservar las mismas tomas."""
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
import numpy as np
from scipy.io import wavfile
from scipy import signal

rate=44100
rng=np.random.default_rng(183)
bank=np.zeros(rate*10)
def put(start,x):
    bank[rate*start:rate*start+len(x)]=x/max(abs(x))*.86
# Síntesis de formantes. Dos vocalizaciones distintas por luchador.
for idx,(base,F1,F2) in enumerate([(106,510,1050),(225,820,1640),(143,630,1200),(74,390,840),(87,495,1050)]):
    for k in range(2):
        dur=(.26+.18*k) if idx<3 else (.77-.38*k)
        t=np.arange(int(rate*dur))/rate
        u=t/dur
        f=base*(1.26-.54*u+.27*np.sin(5*u))*(1+.05*np.sin(84*t))
        ph=2*np.pi*np.cumsum(f)/rate
        x=signal.sawtooth(ph,.17)+.18*rng.normal(size=len(t))
        if idx>=3: x+=signal.sawtooth(ph*.55)+.44*rng.normal(size=len(t))
        vowels=np.zeros_like(t)
        for freq,vol in [(F1 if k else F1*.79,1),(F2,.68),(2510,.24)]:
            vowels+=vol*signal.lfilter(*signal.iirpeak(freq,5,fs=rate),x)
        env=np.minimum(1,u*14)*np.power(1-u,1.25)
        put(idx*2+k,env*np.tanh(vowels*3)*(1+.21*np.sin(176*t)))
with TemporaryDirectory() as tmp:
    path=Path(tmp)/'voces.wav'
    wavfile.write(path,rate,bank.astype('float32'))
    run(['ffmpeg','-loglevel','error','-y','-i',path,'-b:a','160k',Path(__file__).resolve().parents[1]/'assets/voces-58.mp3'],check=True)
