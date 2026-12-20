"""Tema original de 18Z, «La última micro». Genera el bucle de 30 s (numpy, ffmpeg)."""
import numpy as np
import subprocess
from pathlib import Path

SR = 44100
beat = 5/24  # corchea, 96 negras con punto por minuto
mix = np.zeros(SR*30)
rng = np.random.default_rng(18)

def add(pos, wave):
    start = round(pos*SR)
    np.add.at(mix, (start + np.arange(len(wave))) % len(mix), wave)

def string(pos, midi, dur, level, kind='guitar'):
    t = np.arange(round(dur*SR))/SR
    hz = 440*2**((midi-69)/12)
    w = 2*np.pi*hz*t
    env = np.minimum(t/.004, 1)*np.minimum((dur-t)/.04,1)
    if kind=='reed':
        p = w + .13*np.sin(t*34)
        wave = np.sin(p)+.44*np.sin(2*p)+.19*np.sin(3*p)+.28*np.sin(1.006*w)
        env *= np.minimum(t/.04,1)*np.exp(-2*t)
    elif kind=='bass':
        wave = np.sin(w)+.5*np.sin(2*w)+.12*np.sin(3*w)
        env *= np.exp(-4*t)
    else:
        wave = sum(a*np.sin(i*w)*np.exp(-(3+i*2)*t)
                   for i,a in enumerate([0,1,.6,.25,.18,.09,.07],1))
        wave += np.sin(w)*np.exp(-4*t)
    add(pos,level*wave*env)

def drum(pos,kind,level):
    t = np.arange(round(.34*SR))/SR
    noise = rng.standard_normal(t.size)
    if kind=='kick':
        w = np.sin(2*np.pi*(58*t+2*(1-np.exp(-t*50))))*np.exp(-t*14)
    elif kind=='clap':
        w = (.38*noise + .45*np.sin(1160*t))*np.exp(-t*24)
    else:
        w = np.diff(noise,prepend=0)*np.exp(-t*38)
    add(pos,level*w*np.minimum(1,(.34-t)*150))

# La guitarra acentúa tres tiempos contra los dos del bombo.
chords = [(38,57,62,65),(34,58,62,65),(41,57,60,65),(36,55,60,64),
          (34,53,58,62),(43,55,58,62),(33,57,61,64),(33,55,61,64)]
melody = [[69,0,72,74,0,77],[76,74,0,72,0,70],[69,0,65,69,72,0],
          [67,0,0,64,65,67],[70,0,74,77,0,76],[74,0,70,67,0,65],
          [64,0,69,73,0,76],[73,69,0,0,67,64]]
for bar in range(24):
    root,*notes = chords[bar%8]
    for step in range(6):
        pos = (bar*6+step)*beat
        if step%3==0:
            drum(pos,'kick',.58)
            string(pos,root if not step else root+7,.54,.28,'bass')
        if step%2==0 or step==5:
            for n,note in enumerate(notes if step!=5 else reversed(notes)):
                string(pos+n*.012,note,.27,.078 if step!=5 else .038)
        if step==3 or (bar%4==3 and step==5):
            drum(pos,'clap',.34)
        drum(pos,'hat',.048 if step%2 else .024)
        pitch=melody[bar%8][step]
        if pitch and (bar<16 or step%3==0):
            string(pos,pitch if bar<16 else pitch-12,
                   .33 if step<5 and not melody[bar%8][step+1] else .17,
                   .115 if bar<8 else .145,'guitar' if bar<8 else 'reed')

mix += .13*np.roll(mix,round(beat*1.5*SR))
pcm = (np.tanh(mix*1.45)*28000).astype('<i2')
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','s16le','-ar',str(SR),'-ac','1',
                '-i','-','-b:a','96k',str(Path(__file__).resolve().parents[1]/'assets/micro-01.mp3')],
               input=pcm.tobytes(),check=True)
