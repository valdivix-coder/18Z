"""Del máster de la intro 09 saca la película del juego, sus láminas de respaldo y la mezcla suelta que las acompaña.
Ejecutar desde cualquier carpeta. El destino es temporal hasta verificar el presupuesto."""
from pathlib import Path
import argparse, json, subprocess as sp, tempfile, shutil, os
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
MASTER = HERE/'18Z-Juego.mp4'
N = 2415
def ff(*args):
    sp.run(['ffmpeg','-v','error','-nostdin','-y','-threads','2',*map(str,args)],check=True)

def pelicula(src,dest):
    """B169 · Un solo archivo con su sonido adentro: el teléfono lo toca como cualquier video y nadie corrige su velocidad."""
    vf='scale=1280:540:flags=lanczos:out_color_matrix=bt709:out_range=tv,setsar=1'
    # Últimos 75 cuadros, el logo aterriza en el sitio exacto del menú. El sonido baja al mismo nivel (0,85) con que el juego toca lo demás, y se va
    # entre 39,1 y 40,1 mientras entra la canción del menú (Intro.MUSICA).
    fc=(f'[0:v]trim=end_frame={N-75},setpts=PTS-STARTPTS,{vf}[a];[1:v]{vf},format=yuv420p[b];[a][b]concat=n=2:v=1:a=0[v];'
        '[0:a]atrim=end_sample=1932000,volume=.85,afade=t=out:st=39.1:d=1[s]')
    ent=['-i',src,'-framerate','60','-i',dest/'final/%04d.jpg','-filter_complex_threads','2','-filter_complex',fc]
    vid=['-map','[v]','-frames:v',N,'-c:v','libx264','-threads','3','-preset','veryslow','-tune','animation','-profile:v','high','-level','4.0','-bf','2','-refs','3','-pix_fmt','yuv420p',
         '-g','120','-r','60','-b:v','1250k','-maxrate','3000k','-bufsize','4000k','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-passlogfile',dest/'pasada']
    ff(*ent,*vid,'-map','[s]','-c:a','aac','-pass','1','-f','null','/dev/null')
    ff(*ent,*vid,'-map','[s]','-c:a','aac','-b:a','128k','-ar','48000','-pass','2','-movflags','+faststart',dest/PELICULA)

def relevo(raiz,arte,destino):
    import base64
    from playwright.sync_api import sync_playwright
    m=arte/'motor'
    js=(m/'intro-165.js').read_text().split('  /* ---------- un cuadro cualquiera ---------- */')[0].replace('N=2175','N=2325')
    js+='\n'+(m/'escenas-a.js').read_text()+'\n'+(m/'escenas-b.js').read_text()+'\nreturn {pinta11,im};})();'
    destino.mkdir(exist_ok=True)
    with sync_playwright() as p:
        br=p.chromium.launch(executable_path=os.getenv('Z18_CHROME') or shutil.which('chromium'),args=['--disable-dev-shm-usage'])
        page=br.new_page()
        page.set_content('<canvas id="out" width="1920" height="810"></canvas>')
        page.add_script_tag(content=js)
        for k,f in [('portada',raiz/'assets/portada-03.webp'),('logo',arte/'logo-limpio.webp')]:
            page.evaluate("""async ([k,data])=>{const im=Intro.im;im.densidad=im.liquido=1.5;im[k]=new Image();im[k].src='data:image/webp;base64,'+data;await im[k].decode()}""",[k,base64.b64encode(f.read_bytes()).decode()])
        for i in range(75):
            s=page.evaluate("""i=>{let p=Math.min(1,i/58);p=p*p*(3-2*p);
            const g=out.getContext('2d');g.setTransform(1.5,0,0,1.5,0,0);g.clearRect(0,0,1280,540);g.imageSmoothingQuality='high';
            Intro.pinta11(g,2250+i,1280,[640,473-103*p,704-162.3*p]);return out.toDataURL('image/jpeg',.985).split(',')[1]}""",i)
            (destino/f'{i:04d}.jpg').write_bytes(base64.b64decode(s))
        br.close()

def respaldos(src,dest,L):
    for f,u in L:
        frame=80 if not f else f+18 if 1565<=f<1890 else f
        if f!=2190:
            ff('-ss',f'{frame/60:.9f}','-i',src,'-filter_threads','2','-vf','scale=800:338:flags=lanczos','-frames:v','1','-c:v','libwebp','-quality',16 if not f else 23,'-compression_level',6,dest/Path(u).name)
        if f==2190:
            ff('-i',dest/'final/0074.jpg','-vf','scale=800:338:flags=lanczos','-frames:v','1','-c:v','libwebp','-quality',35,dest/Path(u).name)

def audio(src,dest):
    # El fundido al menú es complementario a Intro.MUSICA.
    ff('-i',src,'-vn','-af','atrim=end_sample=1932000,afade=t=out:st=39.1:d=1','-c:a','libmp3lame','-abr','1','-b:a','148k',dest/'efectos-03.mp3')

def plan(root):
    js=(root/'game/intro.js').read_text()
    return json.loads(sp.check_output(['node','-e',js+';console.log(JSON.stringify([Intro.PELICULA,Intro.LAMINAS]))']))

def instalar(root,dest,L):
    fotos=[Path(url).name for _,url in L]
    peso=lambda n:(dest/n).stat().st_size
    print('Película, láminas y mezcla suelta',peso(PELICULA),sum(map(peso,fotos)),peso('efectos-03.mp3'))
    if peso(PELICULA)>=7_200_000 or sum(map(peso,fotos))>=800_000 or peso('efectos-03.mp3')>=800000:
        raise ValueError('Revisar los presupuestos antes de instalar')
    for f in [PELICULA]+fotos:
        shutil.copyfile(dest/f,root/'assets/intro'/f)
    shutil.copyfile(dest/'efectos-03.mp3',root/'assets/efectos-03.mp3')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--audio',type=Path,help='Mezcla alternativa (WAV de 40,25 s). Rehace la película con ese sonido, sin recomprimir la imagen, y el MP3 de respaldo.')
    args=parser.parse_args()
    url,L=plan(ROOT);PELICULA=Path(url).name
    with tempfile.TemporaryDirectory() as carpeta:
        dest=Path(carpeta)
        if args.audio:
            duration=float(sp.check_output(['ffprobe','-v','error','-show_entries','format=duration',
                                            '-of','csv=p=0',str(args.audio)]))
            if abs(duration-40.25)>.001:
                parser.error('El WAV del juego debe medir 40,25 s.')
            audio(args.audio,dest)
            mp3=dest/'efectos-03.mp3'
            if mp3.stat().st_size>=800000:
                parser.error('Audio de 800 KB o más.')
            shutil.copyfile(mp3,ROOT/'assets'/mp3.name)
            cine=ROOT/'assets/intro'/PELICULA
            ff('-i',cine,'-i',args.audio,'-map','0:v','-map','1:a','-c:v','copy','-af','atrim=end_sample=1932000,volume=.85,afade=t=out:st=39.1:d=1','-c:a','aac','-b:a','128k','-ar','48000','-movflags','+faststart',dest/PELICULA)
            shutil.copyfile(dest/PELICULA,cine)
            raise SystemExit(0)
        relevo(ROOT,HERE.parent/'encargo-11',dest/'final')
        pelicula(MASTER,dest)
        respaldos(MASTER,dest,L)
        audio(MASTER,dest)
        instalar(ROOT,dest,L)
