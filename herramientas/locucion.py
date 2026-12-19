"""Procesa la toma de Piper y conserva los tiempos de los esfuerzos de combate.
Requiere NumPy, SciPy y ffmpeg con rubberband. Ejecutar con python herramientas/locucion.py.
"""
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import numpy as np
from scipy import signal
from scipy.io import wavfile

root = Path(__file__).resolve().parents[1]
assets = root / 'assets'
sr = 44100

def render(path, filters):
    raw = run(['ffmpeg','-loglevel','error','-i',path,'-af',filters,
               '-ar',str(sr),'-ac','1','-f','f32le','pipe:1'],
              check=True,capture_output=True).stdout
    return np.frombuffer(raw,dtype='<f4')

def depth(voice):
    # La sombra grave comparte tiempo y consonantes con el original.
    low = signal.sosfilt(signal.butter(2,380,fs=sr,output='sos'),voice)
    t = np.arange(len(voice))/sr
    dry = np.tanh(1.85*voice)+.16*low*np.sin(2*np.pi*39*t)
    # Primeras reflexiones de un recinto con cola oscura y sin eco de palabras.
    rng = np.random.default_rng(1851)
    u = np.arange(sr)/sr
    room = rng.normal(size=len(u))*np.exp(-u*5.5)
    room = signal.sosfilt(signal.butter(2,[150,3900],btype='bandpass',fs=sr,output='sos'),room)
    room /= np.linalg.norm(room)
    wet = signal.fftconvolve(dry,room)
    y = np.zeros(sr*4)
    delay = int(.038*sr)
    y[:len(dry)] = dry
    y[delay:delay+len(wet)] += .17*wet
    y[-2205:] *= np.linspace(1,0,2205)
    return .84*y/np.max(np.abs(y))

if __name__ == '__main__':
    voice = render(Path(__file__).with_name('titulo-51.wav'),
        'highpass=f=72,asetrate=19000,aresample=44100,rubberband=pitch=0.88:formant=preserved,'
        'equalizer=f=2850:t=q:w=1.2:g=2.5,acompressor=threshold=0.14:ratio=2:attack=12:release=90')
    bank = render(assets/'voces.mp3','anull').copy()
    bank[:4*sr] = depth(voice)
    with TemporaryDirectory() as tmp:
        wav = Path(tmp)/'banco.wav'
        wavfile.write(wav,sr,bank)
        run(['ffmpeg','-loglevel','error','-y','-i',wav,'-b:a','192k',assets/'voces-51.mp3'],check=True)
