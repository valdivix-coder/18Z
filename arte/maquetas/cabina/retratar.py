"""Retrata la maqueta de la cabina con el juego de verdad: python3 arte/maquetas/cabina/retratar.py <carpeta de salida>"""
import io, sys
from pathlib import Path
A = Path(__file__).resolve(); R = A.parents[3]; sys.path.insert(0, str(R / "pruebas"))
from playwright.sync_api import sync_playwright
import ayuda
SAL = Path(sys.argv[1]); SAL.mkdir(exist_ok=True)
INY = (R / "demo.js").read_text().replace("  return {open,prepare", "window.probe=f=>eval(f);return {open,prepare")
MONTA = (A.parent / "perfil.js").read_text() + """
;window.monta=q=>probe('('+pinta.toString()+')('+JSON.stringify(q)+')');
function pinta(q){
  cancelAnimationFrame(frame);foes=[];cards=[];bursts=[];route.tren=null;route.detenido=false;route.speed=1;route.rodado=q.cam||900;route.banner=0;
  const E=q.enc||0,h=q.alto||172,K=h*220/190,pon=(x,y,pose,dir,giro=0,k=1)=>{ctx.save();ctx.translate(x,y);ctx.rotate(giro);const z=hondo(y);ctx.fillStyle='#0e0a20aa';if(!giro){ctx.beginPath();ctx.ellipse(0,-3,52*k,9,0,0,7);ctx.fill();}Jefes.tren.figura(ctx,art[7],pose,0,0,K*z*k,dir);ctx.restore();};
  const espalda=via.back,sp=sprite,o={cam:q.cam||900,...q};
  via.back=(c,r)=>{if(q.plano){const [x,y,w]=q.plano;c.drawImage(art[8],x,y,w,w*.5625,0,0,960,540);const T=tallerMetro(c);T.glow(q.luz[0],q.luz[1],150,'#ffe06a77');return;}c.save();c.translate(-E,0);espalda(c,r);cabinaPerfil(c,o);tabique(c,true);tabique(c,false,q.abierta!==false);if(q.butaca!==false)butaca(c);
    if(q.franja){const [a,z,y]=q.franja;c.fillStyle='#ff33298c';c.fillRect(a,y-27,z-a,54);c.strokeStyle='#ffdf7d';c.lineWidth=3;c.strokeRect(a,y-27,z-a,54);}
    if(q.chofer&&!q.chofer.delante){const f=q.chofer;pon(f.x,f.y,f.pose,f.dir,f.giro||0);}
    if(!q.heroeEnCabina)tablero(c,o);
    if(q.chofer?.echado){const f=q.chofer;c.save();c.beginPath();c.moveTo(CAB.x0,60);c.lineTo(CAB.x0+240,60);c.lineTo(CAB.x0+240,270);c.lineTo(CAB.x0+190,276);c.lineTo(CAB.x0+112,310);c.lineTo(CAB.x0,330);c.clip();pon(f.x,f.y,f.pose,f.dir,f.giro||0);c.restore();}
    c.restore();};
  Object.assign(p,{x:q.heroe.x-E,y:q.heroe.y,face:q.heroe.cara,moving:!!q.heroe.anda,stride:q.heroe.paso||0,attack:0,cool:0,hurt:q.heroe.golpe?.2:0,inv:0,jump:0,height:q.heroe.alto||0});
  if(q.heroe.pega){p.attack=1;p.kind='hit';p.age=12;p.mv=null;}
  const v=via.front;via.front=(c)=>{if(q.plano)return;c.save();c.translate(-E,0);if(q.heroeEnCabina)tablero(c,o);if(q.chofer?.delante){const f=q.chofer;pon(f.x,f.y,f.pose,f.dir,f.giro||0);}
    if(q.arco){c.strokeStyle='#fff3b0';c.lineWidth=5;c.setLineDash([12,11]);c.beginPath();c.moveTo(...q.arco[0]);c.quadraticCurveTo(...q.arco[1],...q.arco[2]);c.stroke();c.setLineDash([]);}c.restore();
    if(q.cartel){c.fillStyle='#120e24f5';c.fillRect(196,111,568,79);c.strokeStyle='#caff41';c.lineWidth=3;c.strokeRect(196,111,568,79);text(q.cartel[0],480,143,21,'#caff41','center');text(q.cartel[1],480,170,17,'#fff','center');}};
  const g=guidance;guidance=()=>{coach.textContent=q.pista||'';coach.hidden=!q.pista;};
  try{const ap=route.apagon;draw();$('frenar').hidden=true;if(q.reloj){ctx.fillStyle='#110e21';ctx.fillRect(294,12,381,61);text('CONDUCTOR    ·    '+q.reloj+' S',484,36,19,'#ffedbc','center');ctx.fillStyle='#522235';ctx.fillRect(311,47,346,13);ctx.fillStyle='#ec354c';ctx.fillRect(311,47,346*(q.vida??1),13);}
    $('hit').innerHTML=q.boton?'<b>!</b>FRENAR':'<b>J</b>PUÑO';$('hit').style.cssText=q.boton?'background:#e01d3a;border-color:#fff3a9;box-shadow:0 0 0 5px #fff3a955,0 0 26px #ffda57;font-size:'+17+'px;transform:scale(1.18)':'';for(const n of ['kick','jump','dodge','grab'])$(n).style.opacity=q.boton?.22:'';}finally{via.back=espalda;via.front=v;guidance=g;}
  return 1;
}"""
ESCENAS = [
 ("1-entrada", dict(enc=230, cam=900, heroe=dict(x=610, y=430, cara=1, anda=True, paso=.2), rapido=True, alarma=True, chofer=dict(x=834, y=424, pose=4, dir=1, giro=.1, echado=True), pista="CENTRAL A CONDUCTOR… / VE A LA CABINA ▸")),
 ("2-tablero", dict(enc=330, cam=1010, heroe=dict(x=772, y=440, cara=1, anda=True, paso=.55), rapido=True, alarma=True, brilla=True, butaca=False, chofer=dict(x=834, y=424, pose=4, dir=1, giro=.1, echado=True), pista="EL TREN ACELERA / ALCANZA EL FRENO", boton="FRENAR")),
 ("3-despierta", dict(enc=200, cam=1200, heroe=dict(x=560, y=430, cara=1, golpe=True, alto=34), rapido=True, alarma=True, chofer=dict(x=742, y=426, pose=3, dir=-1), arco=[[700, 330], [640, 250], [575, 300]], cartel=["¡EL CONDUCTOR SE CONVIRTIÓ!", "60 S PARA VENCERLO Y FRENAR EL TREN"])),
 ("4-pelea", dict(enc=60, cam=1500, heroe=dict(x=430, y=430, cara=1), rapido=True, alarma=True, franja=[452, 590, 430], chofer=dict(x=590, y=430, pose=2, dir=-1), reloj=47, vida=.62, pista="¡SAL DE LA FRANJA!")),
 ("5-freno", dict(enc=330, cam=1900, heroe=dict(x=800, y=432, cara=1, pega=True), rapido=True, alarma=True, brilla=True, butaca=False, chofer=dict(x=590, y=446, pose=5, dir=1, delante=True), pista="¡AHORA! / TOCA FRENAR", boton="FRENAR")),
 ("6-primer-plano", dict(plano=[790, 235, 830], luz=[770, 235], heroe=dict(x=-900, y=430, cara=1), pista="¡AHORA! / BAJA LA PALANCA", boton="FRENAR")),
]
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox"])
    pg = b.new_context(viewport={"width": 844, "height": 390}, device_scale_factor=2, is_mobile=True, has_touch=True, service_workers="block").new_page()
    pg.on("pageerror", lambda e: print("ERROR", e)); pg.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript", body=INY))
    pg.goto(ayuda.servidor() + "?niveles=1"); pg.evaluate("ended||toTitle()"); pg.wait_for_selector("#title.ready"); pg.add_script_tag(content=MONTA)
    pg.evaluate("async()=>{laboratorio18.punto='mc';await Arena.open(GRILLA.find(h=>h.id==='pedrito'),'linea2');probe(\"scale=2;$('fight').width=1920;$('fight').height=1080\")}")
    for n, q in ESCENAS:
        if len(sys.argv) > 2 and sys.argv[2] not in n: continue
        pg.evaluate("q=>monta(q)", q); pg.wait_for_timeout(120); pg.screenshot(path=str(SAL / (n + ".png")))
    b.close()
