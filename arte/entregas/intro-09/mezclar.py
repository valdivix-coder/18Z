"""Arma una mezcla a partir de las pistas de la versión 09. No altera el máster ni el juego."""
import argparse
import math
from pathlib import Path
import subprocess as sp

import numpy as np

PISTAS = ('musica', 'ambiente-y-efectos', 'relojes', 'senal', 'tarjetas')
CARPETA = Path(__file__).resolve().parent / 'pistas'
MUESTRAS = 2415 * 800

def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('salida', type=Path, help='archivo WAV nuevo, estéreo a 48 kHz')
    for k in PISTAS:
        cli.add_argument('--' + k, type=float, default=0, help='ajuste en dB')
    args = vars(cli.parse_args())
    destino = args.pop('salida')
    if destino.suffix.lower() != '.wav' or destino.exists():
        cli.error('Se necesita una ruta WAV nueva.')
    mezcla = np.zeros((MUESTRAS, 2), dtype=np.float64)
    for k in PISTAS:
        buf = sp.check_output(['ffmpeg','-v','error','-i',str(CARPETA/(k+'.flac')),
                               '-ac','2','-ar','48000','-f','f32le','-'])
        pista = np.frombuffer(buf, '<f4').reshape(-1, 2)
        if pista.shape != mezcla.shape:
            cli.error(f'Duración incorrecta en {k}. Debe durar 40,25 s.')
        # Las cinco pistas guardan la mitad de amplitud para poder sumar sin pérdida.
        mezcla += pista.astype(np.float64) * (2 * 10**(args[k.replace('-', '_')]/20))
    pico = np.abs(mezcla).max()
    if not np.isfinite(pico) or pico >= 1:
        cli.error('La salida satura. Baja las ganancias.')
    sp.run(['ffmpeg','-v','error','-n','-f','f32le','-ar','48000','-ac','2','-i','-',
            '-c:a','pcm_f32le',str(destino)],input=mezcla.astype('<f4').tobytes(),check=True)
    print(f'{destino} · pico de muestra {20*math.log10(max(pico,1e-12)):.2f} dBFS')

if __name__ == '__main__':
    main()
