"""Arma las dos láminas a partir de los retratos: python3 arte/maquetas/cabina/laminas.py <carpeta de retratos>"""
import base64, sys
from pathlib import Path
A = Path(__file__).resolve(); R = A.parents[3]; sys.path.insert(0, str(R / "pruebas")); D = Path(sys.argv[1])
from playwright.sync_api import sync_playwright
import ayuda
u = lambda p: "data:image/%s;base64,%s" % (Path(p).suffix[1:], base64.b64encode(Path(p).read_bytes()).decode())
CSS = "@font-face{font-family:B;src:url(%s)}*{box-sizing:border-box;margin:0}body{width:1720px;background:#120f25;color:#fff6db;font:22px/1.35 Arial,sans-serif;padding:34px 40px}h1{font:36px B;color:#caff41;margin-bottom:6px}h1+p{color:#cfc6e4;margin-bottom:24px}b{color:#ffcf61}" % u(R / "assets/bungee.ttf").replace("image/ttf", "font/ttf")
P = [("1-entrada", "1 · EL TREN ACELERA", "Cae MC Zombie y la cámara avanza hacia la punta. El chofer está echado sobre el tablero."),
     ("2-tablero", "2 · CASI ALCANZAS EL FRENO", "Entras por la puerta. El botón de puño se convierte en FRENAR."),
     ("3-despierta", "3 · DESPIERTA", "Al tocar la palanca te empuja de vuelta al vagón. Ahí parten los 60 segundos."),
     ("4-pelea", "4 · LA PELEA, EN EL VAGÓN", "Mismo combate de hoy. La cabina queda a la vista, con el tren desbocado."),
     ("5-freno", "5 A · FRENAS, DE PERFIL", "Lo vences, entras y bajas la palanca. Toda la escena sigue de costado."),
     ("6-primer-plano", "5 B · FRENAS, EN PRIMER PLANO", "Lo mismo, pero ves la palanca con los ojos de quien conduce. Usa el arte actual.")]
SEC = "<style>" + CSS + ".g{display:grid;grid-template-columns:1fr 1fr;gap:26px 30px}img{width:100%;display:block;border:3px solid #77639d;border-radius:10px}h2{font:23px B;color:#ffcf61;margin:12px 0 2px}</style><h1>LA CABINA, DE COSTADO COMO EL RESTO DEL METRO</h1><p>Maqueta hecha dentro del juego, con los personajes y controles verdaderos. Todavía no se puede jugar.</p><div class=g>" + "".join(f"<div><img src='{u(D/(n+'.png'))}'><h2>{t}</h2>{x}</div>" for n, t, x in P) + "</div>"
MED = "<style>" + CSS + ".g{display:grid;grid-template-columns:1fr 1fr;gap:34px}h2{font:24px B;color:#ffcf61;margin-bottom:10px}canvas{display:block;width:100%}.c{background:#1c1838;border-radius:14px;padding:22px 24px}.n{color:#cfc6e4;font-size:20px;margin-top:10px}</style><h1>POR QUÉ SE VEÍA RARO: LAS MEDIDAS</h1><p>Regla: un luchador de pie mide 177 unidades. Si eso es 1,72 m, un metro son 103 unidades.</p><div class=g><div class=c><h2>EL ESPACIO, VISTO DESDE ARRIBA</h2><canvas id=a width=1560 height=1010></canvas><div class=n>El ancho del coche y el fondo de la cabina son estimados: no tengo planos del tren.</div></div><div class=c><h2>LOS CUERPOS, A LA MISMA ALTURA</h2><canvas id=b width=1560 height=1010></canvas><div class=n>Ya está aplicado en B124. Solo cambia el dibujo: alcances, daño y tiempos quedan igual.</div></div></div>"
JS = """async I=>{const im=await Promise.all(I.map(s=>new Promise(r=>{const i=new Image();i.onload=()=>r(i);i.src=s;})));await document.fonts.ready;await document.fonts.load('30px B');
 const T=(c,s,x,y,z=26,col='#fff6db',al='left',f='Arial')=>{c.font=z+'px '+f;c.fillStyle=col;c.textAlign=al;c.fillText(s,x,y);},cota=(c,x,y,w,s,col)=>{c.strokeStyle=col;c.lineWidth=4;c.beginPath();c.moveTo(x,y-12);c.lineTo(x,y+12);c.moveTo(x,y);c.lineTo(x+w,y);c.moveTo(x+w,y-12);c.lineTo(x+w,y+12);c.stroke();T(c,s,x+w/2,y+40,27,col,'center','B');};
 {const c=a.getContext('2d'),m=150,x=40;                       // 150 px por metro
  T(c,'HOY: la cabina se mira de frente y mide 9,3 m de ancho',x,34,29,'#ff8f7a','left','B');
  c.fillStyle='#4a3448';c.fillRect(x,62,9.3*m,150);c.strokeStyle='#ff8f7a';c.lineWidth=5;c.strokeRect(x,62,9.3*m,150);c.setLineDash([14,10]);c.strokeStyle='#fff6db';c.strokeRect(x+3.4*m,62,2.5*m,150);c.setLineDash([]);T(c,'un coche: 2,5 m',x+4.65*m,148,29,'#fff6db','center');cota(c,x,236,9.3*m,'9,3 m',"#ff8f7a");
  T(c,'PROPUESTA: el tren siempre de costado',x,352,29,'#caff41','left','B');const y=390,h=2.5*m;
  c.fillStyle='#3a3554';c.fillRect(x,y,6.9*m,h);c.fillStyle='#4a5684';c.beginPath();c.moveTo(x+6.9*m,y);c.lineTo(x+8.5*m,y);c.quadraticCurveTo(x+9.0*m,y+h/2,x+8.5*m,y+h);c.lineTo(x+6.9*m,y+h);c.fill();
  c.strokeStyle='#caff41';c.lineWidth=5;c.beginPath();c.moveTo(x,y);c.lineTo(x+8.5*m,y);c.quadraticCurveTo(x+9.0*m,y+h/2,x+8.5*m,y+h);c.lineTo(x,y+h);c.stroke();c.beginPath();c.moveTo(x+6.9*m,y);c.lineTo(x+6.9*m,y+h*.32);c.moveTo(x+6.9*m,y+h*.68);c.lineTo(x+6.9*m,y+h);c.stroke();
  c.fillStyle='#ff33294d';c.fillRect(x+10,y+h*.35,6.9*m-20,h*.5);T(c,'AQUÍ SE PELEA',x+3.4*m,y+h*.64,40,'#fff6db','center','B');T(c,'CABINA',x+7.7*m,y+h*.45,28,'#fff6db','center','B');T(c,'palanca',x+7.75*m,y+h*.62,32,'#ff8f7a','center');T(c,'puerta',x+6.9*m-14,y+h*.3,32,'#fff6db','right');
  cota(c,x,y+h+32,6.9*m,'6,9 m de vagón','#caff41');cota(c,x+6.9*m,y+h+32,1.8*m,'1,8 m','#ffcf61');
  T(c,'▲  la cámara mira desde este lado, igual que en la Línea 2',x+3.6*m,y+h+140,34,'#cfc6e4','center');T(c,'el tren va hacia allá  ▶',x+9.35*m,y+h+196,34,'#cfc6e4','right');}
 {const c=b.getContext('2d'),e=3.0,s=800,q=(img,r,x,alto,fl,al=1)=>{const w=r[2]*alto/r[3];c.save();c.globalAlpha=al;c.translate(x,s);c.scale(fl,1);c.drawImage(img,...r,-w/2,-alto*e,w*e*1/1,alto*e);c.restore();};
  const pinta=(img,r,x,alto,fl,al=1)=>{const k=alto*e/r[3];c.save();c.globalAlpha=al;c.translate(x,s);c.scale(fl,1);c.drawImage(img,...r,-r[2]*k/2,-alto*e,r[2]*k,alto*e);c.restore();};
  const C=[84,36,237,332],M=[20,8,327,349];
  pinta(im[1],C,330,190,1,.3);pinta(im[1],C,330,172,1);pinta(im[0],[51,11,278,350],780,177,1);pinta(im[2],M,1230,202,1,.3);pinta(im[2],M,1230,184,1);
  c.setLineDash([16,12]);c.strokeStyle='#caff41';c.lineWidth=4;c.beginPath();c.moveTo(30,s-177*e);c.lineTo(1530,s-177*e);c.stroke();c.setLineDash([]);T(c,'177',1530,s-177*e-12,30,'#caff41','right','B');c.fillStyle='#77639d';c.fillRect(30,s,1500,5);
  for(const [x,n,d] of [[330,'CONDUCTOR','190 → 172'],[780,'LUCHADORES','177'],[1230,'MC ZOMBIE','202 → 184']]){T(c,n,x,s+58,32,'#fff6db','center','B');T(c,d,x,s+108,36,'#ffcf61','center','B');}T(c,'La sombra clara es el tamaño anterior.',780,s+172,34,'#cfc6e4','center');}}"""
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox"]); pg = b.new_page(viewport={"width": 1720, "height": 500})
    pg.set_content(SEC, wait_until="load"); pg.wait_for_timeout(300); pg.screenshot(path=str(A.parent / "secuencia.png"), full_page=True)
    pg.set_content(MED); pg.evaluate(JS, [u(R / "assets" / n) for n in ("combate-pedrito.webp", "conductor-01.webp", "rapero-01.webp")]); pg.screenshot(path=str(A.parent / "medidas.png"), full_page=True); b.close()
