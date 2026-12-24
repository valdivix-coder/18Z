// Maqueta de la cabina en PERFIL. Se inyecta en el juego para retratarla; todavía no es parte de él.
// Escala: 177 unidades = 1,72 m de luchador → 103 unidades por metro. La cabina mide 1,8 m de fondo (estimado).
const CAB={x0:742,fondo:184,techo:72,piso:381,frente:540};
const fuga=(x,y)=>x+(x-480)*.21*(y-381)/159;            // la misma fuga con que el vagón dibuja las líneas del piso
function cabinaPerfil(c,o){
  const T=tallerMetro(c),{b,grad,line,pane,glow,label,ciudad}=T,x0=CAB.x0,xf=x0+CAB.fondo;
  const poli=(pts,col,borde='#12121f',w=3)=>{c.beginPath();pts.forEach(([x,y],i)=>i?c.lineTo(x,y):c.moveTo(x,y));c.closePath();if(col){c.fillStyle=col;c.fill();}if(borde){c.strokeStyle=borde;c.lineWidth=w;c.lineJoin='round';c.stroke();}};
  const gr=(x,y,u,v,cs)=>{const g=c.createLinearGradient(x,y,u,v);cs.forEach((q,i)=>g.addColorStop(i/(cs.length-1),q));return g;};
  // ---------- afuera, delante del tren: la ciudad, la zanja y los rieles ----------
  c.save();c.beginPath();c.rect(x0,0,1500,540);c.clip();
  b(x0,0,1500,540,'#15132a');c.save();c.translate(x0,0);ciudad(o.cam+x0);c.restore();c.save();c.translate(x0+960,0);ciudad(o.cam+x0+960);c.restore();
  grad(x0,0,1500,70,['#17142c','#343567']);
  grad(x0,300,1500,82,['#4a4666','#2a273f']);for(let k=0;k<14;k++)b(x0+((k*132-o.cam*2)%1500+1500)%1500,300,3,82,'#1f1c31');
  for(let k=0;k<9;k++){const u=x0+((k*220-o.cam*2)%1500+1500)%1500;b(u,326,26,6,'#ffd58a');glow(u+13,329,34,'#ffb84e66');}
  grad(x0,381,1500,159,['#2b2636','#1b1826','#100e19']);
  for(let k=0;k<60;k++){const u=x0+((k*38-o.cam*4)%1500+1500)%1500;line(u,404,u+16,520,'#39313d',9);}
  for(const y of [416,498]){b(x0,y,1500,7,'#0e0d18');b(x0,y,1500,3,'#b9bdd0');}
  // ---------- la trompa del tren ----------
  const g=c.createLinearGradient(xf+40,0,xf+420,0);g.addColorStop(0,'#fff0b0aa');g.addColorStop(1,'#fff0b000');poli([[xf+38,330],[xf+470,262],[xf+470,520],[xf+38,356]],g,null);
  poli([[x0-6,46],[xf-46,46],[xf-4,78],[xf+30,250],[xf+42,300],[xf+42,392],[xf+30,470],[x0-6,470]],gr(0,46,0,470,['#8d8fa3','#dcd9d2','#b9b5bd','#6d6a80','#343248']));
  b(x0,398,CAB.fondo+34,10,'#ffd025');b(x0+10,52,CAB.fondo-62,5,'#f4f1e6');pane(xf+30,324,14,24,6,'#fff6c8');glow(xf+40,336,46,'#ffeaa0cc');
  c.restore();
  // ---------- por dentro: corte a lo largo ----------
  c.save();c.beginPath();c.moveTo(x0,CAB.techo);c.lineTo(xf-14,CAB.techo);c.lineTo(xf+20,252);c.lineTo(xf+28,304);c.lineTo(xf+28,540);c.lineTo(x0,540);c.closePath();c.clip();
  grad(x0,CAB.techo,260,310,['#2c3350','#3a4468','#2a3150','#1c2138']);
  for(let y=96;y<381;y+=57)b(x0,y,260,2,'#1a1e33');for(let y=104;y<381;y+=57)for(let x=x0+14;x<xf+20;x+=42)b(x,y,3,3,'#6f7ba6');
  pane(x0+22,84,96,12,5,'#fff0c0');glow(x0+70,92,120,'#ffd98a55');
  // ventana lateral de la cabina: por ahí también corre la ciudad
  c.save();c.beginPath();c.roundRect(x0+26,132,86,104,10);c.clip();c.translate(x0,0);ciudad(o.cam+x0);c.restore();
  c.strokeStyle='#12121f';c.lineWidth=9;c.beginPath();c.roundRect(x0+26,132,86,104,10);c.stroke();c.strokeStyle='#6f7ba6';c.lineWidth=2;c.beginPath();c.roundRect(x0+31,137,76,94,7);c.stroke();line(x0+44,142,x0+78,226,'#d7ecff22',12);
  pane(x0+124,150,22,46,4,'#12121f');b(x0+128,155,14,8,'#64ff9a');b(x0+128,168,14,8,'#ffc64d');b(x0+128,181,14,8,o.alarma?'#ff4438':'#5b2a33');
  c.strokeStyle='#12121f';c.lineWidth=4;c.beginPath();c.moveTo(x0+134,206);c.bezierCurveTo(x0+120,236,x0+150,240,x0+138,262);c.stroke();pane(x0+128,200,14,22,4,'#1a1a2a');
  // piso de plancha, con la fuga del vagón
  grad(x0,381,260,159,['#4a5684','#36406a','#1d2340']);for(let y=388;y<540;y+=9)for(let x=x0-40+(y%2)*7;x<xf+40;x+=15)line(fuga(x,y),y,fuga(x,y)+6,y+3,'#8391c42e',2);
  c.restore();
  // parabrisas inclinado, visto de canto
  poli([[xf-14,CAB.techo],[xf-2,CAB.techo],[xf+34,252],[xf+20,252]],'#bfe9ffb0','#12121f',3);line(xf-2,96,xf+18,206,'#ffffffb0',3);
}
// butaca: va detrás de quien maneja
function butaca(c,dy=0){const {b,pane,line}=tallerMetro(c),x=CAB.x0+30;b(x+22,392+dy,12,34,'#12121f');pane(x+2,424+dy,54,8,4,'#12121f');pane(x-4,300+dy,20,74,8,'#12121f');pane(x-1,303+dy,14,68,6,'#8d2138');pane(x-2,370+dy,62,24,9,'#12121f');pane(x+1,373+dy,56,18,7,'#b42c45');b(x+8,376+dy,42,3,'#e8687a');}
// tablero: tapa las piernas de quien está sentado o echado encima
function tablero(c,o){
  const {b,pane,glow,line}=tallerMetro(c),x=CAB.x0+112,poli=(pts,col)=>{c.beginPath();pts.forEach(([u,v],i)=>i?c.lineTo(u,v):c.moveTo(u,v));c.closePath();c.fillStyle=col;c.fill();c.strokeStyle='#12121f';c.lineWidth=3;c.lineJoin='round';c.stroke();};
  poli([[x+6,318],[x+86,296],[x+104,300],[x+118,446],[x+22,446]],'#27304e');          // cara que mira a quien juega
  poli([[x-6,306],[x+74,276],[x+100,276],[x+104,300],[x+86,298],[x+4,324]],'#48558a');      // la mesa inclinada de los mandos
  b(x+30,350,62,3,'#6f7ba6');for(let y=372;y<424;y+=9)b(x+40,y,50,4,'#161b30');
  for(let k=0;k<6;k++)b(x+14+k*11,336-k*2,7,6,['#ffc64d','#64ff9a','#ff5a4d','#ffc64d','#7fd8ff','#64ff9a'][k]);
  // reloj de velocidad, parado sobre el tablero
  pane(x+70,238,38,42,6,'#12121f');c.fillStyle='#f6efd8';c.beginPath();c.arc(x+89,258,14,0,7);c.fill();c.strokeStyle='#e33b32';c.lineWidth=4;c.beginPath();c.arc(x+89,258,12,-.6,.7);c.stroke();const a=o.rapido?.45:-2.4;line(x+89,258,x+89+11*Math.cos(a),258+11*Math.sin(a),'#12121f',3);
  // palanca de freno: roja, gira en el plano que se está mirando
  c.save();c.translate(x+34,304);c.rotate(o.freno?-1.05:.35);b(-3,-44,7,44,'#12121f');b(-1,-42,3,40,'#aab4d8');pane(-10,-60,21,20,7,'#12121f');pane(-7,-57,15,14,5,'#ff3b3b');b(-4,-55,8,3,'#ffb1a8');c.restore();pane(x+22,300,26,10,4,'#12121f');
  if(o.brilla){glow(x+42,262,48,'#ffe06a88');}
}
// El tabique con su puerta. `cerca` es la mitad que queda delante de las personas.
function tabique(c,cerca,abierta){
  const {b,pane}=tallerMetro(c),x=CAB.x0,poli=(pts,col)=>{c.beginPath();pts.forEach(([u,v],i)=>i?c.lineTo(u,v):c.moveTo(u,v));c.closePath();c.fillStyle=col;c.fill();c.strokeStyle='#12121f';c.lineWidth=3;c.lineJoin='round';c.stroke();};
  if(!cerca){
    poli([[x-9,72],[x+7,72],[x+7,381],[fuga(x+7,398),398],[fuga(x-9,398),398],[x-9,381]],'#8f8d9d');b(x-5,120,4,255,'#d8d5cf');
    poli([[x-9,72],[x+7,72],[fuga(x+7,470),118],[fuga(x-9,470),118]],'#6b687c');
    if(!abierta)poli([[x-4,124],[x+3,124],[fuga(x+3,452)+2,136],[fuga(x+3,452)+2,452],[fuga(x-4,398),398]],'#3a4468');
  }else{for(const [d,col] of [[-7,'#12121f'],[-5,'#c9a24a'],[3,'#12121f']])poli2(c,x,d,col);}      // el umbral, tendido en el piso
}
const poli2=(c,x,d,col)=>{c.fillStyle=col;c.beginPath();c.moveTo(x+d,383);c.lineTo(x+d+(d===-5?8:3),383);c.lineTo(fuga(x+d+(d===-5?8:3),540),540);c.lineTo(fuga(x+d,540),540);c.fill();};
