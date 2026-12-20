"""Cue original «Alameda en cenizas». Requiere libfluidsynth3, TimGM6mb, scipy y ffmpeg."""
from ctypes import CDLL, c_void_p as Ptr, c_int, c_char_p
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
import numpy as np
from scipy import signal
from scipy.io import wavfile

import sys
# duración del compás, transporte, solista, acompañamiento y giro armónico
cues={
    "cenizas": (2.5,0,42,46,0),
    "elenco": (1.92,0,21,25,4),
    "cerro": (1.8,0,60,46,8),
    "tunel": (1.6,-2,43,12,12),
    "ramadas": (1.7,3,21,46,6),
    "fonda": (1.5,0,61,52,10)
}
if len(sys.argv)==1:
    for cue in cues: run([sys.executable,__file__,cue],check=True)
    sys.exit()
cue=sys.argv[1]
bar,shift,lead,answer,offset=cues[cue]
lib = CDLL('libfluidsynth.so.3')
def bind(name, result, *args):
    f = getattr(lib, name)
    f.argtypes, f.restype = args, result
    return f

settings = bind('new_fluid_settings', Ptr)()
s = bind('new_fluid_synth', Ptr, Ptr)(settings)
assert bind('fluid_synth_sfload', c_int, Ptr, c_char_p, c_int)(s,b'/usr/share/sounds/sf2/TimGM6mb.sf2',1)>=0
program = bind('fluid_synth_program_change', c_int, Ptr, c_int, c_int)
on = bind('fluid_synth_noteon',c_int,Ptr,c_int,c_int,c_int)
off = bind('fluid_synth_noteoff',c_int,Ptr,c_int,c_int)
render = bind('fluid_synth_write_float',c_int,Ptr,c_int,Ptr,c_int,c_int,Ptr,c_int,c_int)
for ch, instrument in enumerate([48,49,60,24,25,47,52,lead,answer,40,47,25,lead,42]):
    program(s,ch,instrument)
rate = 44100
unit = bar/6   # 6/8 con hemiolas. El segundo compás termina con el título.
length = 16*6
events = []
rng = np.random.default_rng(18)
def note(ch, t, n, dur, v):
    if ch!=9: n+=shift
    for time,vel in ((t,v),(t+dur,0)):
        events.append((round(time*rate*unit),ch,n,vel))

# Re menor. Doble cuerda, cornos, guitarra traspuesta y arpegios de arpa.
chords = [(38,45,52,53),(38,45,50,53),(34,41,50,53),(33,40,46,52),
          (38,45,53,57),(36,43,52,55),(34,41,50,57),(33,40,49,52),
          (38,45,53,57),(41,48,57,60),(36,43,52,55),(34,41,50,53),
          (31,38,46,53),(34,41,50,57),(33,40,50,52),(33,40,49,55)]
tune = [0,0,57,58,57,53,50,49,62,65,64,62,58,57,52,0]
chords=chords[offset:]+chords[:offset]
tune=tune[offset:]+tune[:offset]
patterns={
 "cenizas":[0,3,5], "elenco":[0,1.5,3,4.5], "cerro":[0,1,2,3,5],
 "tunel":[0,.5,2,2.5,3,4,4.5], "ramadas":[0,1,2,3,4,5], "fonda":[0,.5,1,2,3,3.5,4,5,5.5]}
for i,(a,b,c,d) in enumerate(chords):
    t=i*6
    # Llamado común en re menor. El título cae en el primer pulso del compás 4.
    # Una misma firma, en otra tesitura y con otra articulación en cada espacio.
    if i in (0,4,8,12):
        for j,n in enumerate((62,69,65,64) if i%8==0 else (65,64,62,57)):
            beat=t+[0,1,3,5][j]
            note(8,beat,n,.72 if cue=="tunel" else 1.22,65+i*2)
            if i>=8:
                note(13,beat,n+(12 if cue in ("ramadas","elenco") else -12),.86,56+i*2)
    if 11<=i<=14:
        for j in (0,3):
            note(14,t+j,a+12,2.6,55+(i-11)*9)
            note(9,t+j,36,.45,60+(i-11)*8)
        if cue=="fonda": note(6,t+3,a+24,2.8,83)
    if cue in ("cenizas","elenco","cerro"):
        if cue=="cenizas" and i<3:
            for j,n in enumerate(((62,69,65),(62,65,69),(70,69,64))[i]):
                note(3,t+2*j,n,2.25,94-j*6)
            note(6,t+1,c+12,4.9,49)
        if i>=3 or cue!="cenizas":
            # Cruce 3 contra 2 de la cueca, con apagados y respuesta de pandero.
            for beat in (0,2,4):
                for k,n in enumerate((b,c,d)):
                    note(3,t+beat+.04*k,n+12,.46 if beat else .88,51+k*4)
                note(9,t+beat+.05,54,.2,46 if beat else 57)
            for beat in (0,3):
                note(9,t+beat,41,.6,76)
                note(9,t+beat+2.5,37,.3,48)
            if i in (3,8,12):
                note(9,t,49,2.7,63)
                note(6,t,d+12,5.8,61)
    if cue!="cenizas" or i>=3:
        # Frase de respuesta en ocho compases y contracanto agudo.
        pat=patterns[cue]
        notes=[a,b,c,b,d,c,b,a,b]
        for k,j in enumerate(pat):
            pitch=notes[k] if cue!="tunel" else [a,b][k%2]
            note(12,t+j,pitch+12,.42,93 if j in (0,3) else 61)
            if cue in ("cerro","tunel","fonda"):
                note(11,t+j,a+12,.34,80 if j in (0,3) else 48)
            if cue in ("elenco","ramadas"):
                note(9,t+j,54 if j%2 else 37,.2,65)
        if i%8 in (1,2,4,5,6):
            for j,n in enumerate([d,c,b,c] if i%2 else [b,c,d,c]):
                note(10,t+j*1.5,n+12,1.44,63 if i<8 else 78)
        if cue=="fonda":
            for n in (b,c,d): note(6,t,n,5.9,68)
    for n in [a,b,c,d]:
        note(1,t,n,5.98,67 if i<4 else 77)
    if i in (0,2,4,8,9,11,12,14):
        for n in (a,b,a+12): note(2,t,n,3.8,89 if i in (2,8) else 68)
    if tune[i]:
        note(7,t,tune[i],5.75,84)
        if i>=8: note(6,t,tune[i]+12,5.8,66)
    if 4<=i<15:
        for step in [0,2,3,4,5]:
            note(0,t+step,a+(12 if step in (3,5) else 0),.6,94 if step in (0,3) else 67)
    if 2<=i<=14:
        for j,n in enumerate([a+12,d+12,c+12,b+12,c+12,d+12]):
            note(3,t+j+.02,n,1.65,86 if j%2==0 else 67)
        for j in ([0,3] if i<8 else [0,2,4]):
            for k,n in enumerate([b,c,d,d+12]):
                note(4,t+j+k*.035,n,.58,52+k*4)
            note(9,t+j,54,.35,52)
        for j in [0,3,5.5] if i>=8 else [0,3]:
            note(5,t+j,a+12,.45,92 if not j else 66)
    if i in (1,7,13,14):
        for k in range(6): note(5,t+3+k*.5,45, .44,42+k*9)
    if i in (3,7,11,15):
        for j,n in enumerate([69,70,69,64,61]): note(8,t+j, n,.92,62)

N = round(length*rate*unit)
mix = np.zeros((N,2),np.float32)
pos=0
for end,ch,n,v in sorted(events)+[(N,0,0,0)]:
    end=min(end,N)
    if end>pos:
        ptr=mix[pos:].ctypes.data
        render(s,end-pos,ptr,0,2,ptr,1,2)
    if v: on(s,ch,n,v)
    else: off(s,ch,n)
    pos=end
mix/=np.std(mix)
# Golpes de subgrave, tambores y aire invertido en los cambios de sección.
for i in range(16):
    for step in ([0,3,5] if 4<=i<15 else [0]):
        pos=round((i*6+step)*unit*rate)
        t=np.arange(min(N-pos,rate*2))/rate
        body=np.sin(2*np.pi*(46*t-6*np.exp(-t*23)))*np.exp(-t*3.2)
        air=signal.sosfilt(signal.butter(2,780,fs=rate,output='sos'),rng.normal(size=t.size))
        mix[pos:pos+t.size]+=(body+air*4*np.exp(-t*11))[:,None]*((2.2 if cue=='elenco' else 4) if not step else 1.5)
    if i in (3,4,8,12,15):
        pos=round(i*6*unit*rate)
        t=np.linspace(0,1,rate*2)
        noise=signal.sosfilt(signal.butter(2,[230,3200],fs=rate,output='sos',btype='bandpass'),rng.normal(size=(t.size,2)),axis=0)
        mix[pos-t.size:pos]+=noise*(t**4)[:,None]*1.8
for ch in (0,1):
    t=np.arange(3*rate)/rate
    impulse=rng.normal(size=t.size)*np.exp(-t*2.4)
    mix[:,ch]+=signal.fftconvolve(mix[:,ch],impulse)[:N]*.0035
mix[:2048]*=np.linspace(0,1,2048)[:,None]
mix[-rate:]*=np.linspace(1,0,rate)[:,None]
with TemporaryDirectory() as tmp:
    path=Path(tmp)/'mix.wav'
    wavfile.write(path,rate,np.tanh(mix/5).astype(np.float32))
    run(['ffmpeg','-loglevel','error','-y','-i',path,'-af','highpass=f=32,loudnorm=I=-16:TP=-2:LRA=8','-ar','44100','-b:a','192k',Path(__file__).resolve().parents[1]/'assets'/(cue+'-44'+'.mp3')],check=True)
