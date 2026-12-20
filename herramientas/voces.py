"""Voces de fantasía y esfuerzos originales. Python con espeakng-loader, scipy y ffmpeg."""
import ctypes as ct
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
import espeakng_loader as engine
import numpy as np
from scipy.io import wavfile
from scipy import signal

lib=engine.load_library()
sr=lib.espeak_Initialize(2,0,engine.get_data_path().encode(),0)
assert sr>0 and lib.espeak_SetVoiceByName(b'es-419')==0
parts=[]
@ct.CFUNCTYPE(ct.c_int,ct.c_void_p,ct.c_int,ct.c_void_p)
def receive(data,n,_):
    if data: parts.append(ct.string_at(data,n*2))
    return 0
lib.espeak_SetSynthCallback(receive)
lib.espeak_SetParameter(1,128,0)
lib.espeak_SetParameter(3,32,0)
lib.espeak_SetParameter(4,30,0)
msg="Zombis en el dieciocho.".encode()
lib.espeak_Synth(msg,len(msg)+1,0,1,0,1,None,None)
v=np.frombuffer(b''.join(parts),np.int16).astype(float)
v=v[:np.flatnonzero(abs(v)>80)[-1]+600]
v/=np.max(abs(v))
rate=44100
rng=np.random.default_rng(183)
def pitch(x,r):
    return signal.resample(x,int(rate*len(x)/(sr*r)))
voice=pitch(v,.84)
t=np.arange(len(voice))/rate
rattle=np.sin(2*np.pi*34*t+.9*np.sin(16*t))
voice=np.tanh(voice*3.2)*(1+.27*rattle)
deep=pitch(v,.64)
deep=signal.sosfilt(signal.butter(3,630,fs=rate,output='sos'),deep)
out=np.pad(voice,(0,len(deep)-len(voice)))+deep*.64
tail=rng.normal(size=rate)*np.exp(-np.arange(rate)/rate*6)
out=np.pad(out,(0,rate-1))+.003*signal.fftconvolve(out,tail)
out=out[:4*rate]
print("voz",len(voice)/rate)
bank=np.zeros(rate*15)
def put(start,x):
    bank[rate*start:rate*start+len(x)]=x/max(abs(x))*.86
put(0,out)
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
        put(5+idx*2+k,env*np.tanh(vowels*3)*(1+.21*np.sin(176*t)))
with TemporaryDirectory() as tmp:
    path=Path(tmp)/'voces.wav'
    wavfile.write(path,rate,bank.astype('float32'))
    run(['ffmpeg','-loglevel','error','-y','-i',path,'-b:a','128k',Path(__file__).resolve().parents[1]/'assets/voces.mp3'],check=True)
