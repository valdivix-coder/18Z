// Maqueta de los refuerzos: el bailarín, los chinchineros y el saco de CODELKO. No forma parte del juego.
// Medidas del juego: los luchadores miden 177 y el origen está entre los pies. El bailarín mide 148: es bajito.
const Fig=(()=>{
  const N='#120a18';
  const C={rojo:['#d9263a','#8e1226','#ff6a62'],azul:['#2a55cf','#162f86','#6f9bff'],blanco:['#f6f1e4','#b9b0a0','#ffffff'],
    negro:['#2a2634','#15121c','#55506a'],piel:['#d99a6c','#a4633f','#f6c79c'],cobre:['#d47a3a','#8a4218','#ffbf7e'],saco:['#c9a878','#8f6d42','#ecd3a4']};
  // Un tramo de cuerpo: dos círculos y la tangente que los une.
  function tramo(x,a,b,ra,rb){
    const t=Math.atan2(b[1]-a[1],b[0]-a[0]),d=Math.hypot(b[0]-a[0],b[1]-a[1])||1,k=Math.acos(Math.max(-1,Math.min(1,(ra-rb)/d)));
    x.moveTo(a[0]+Math.cos(t+k)*ra,a[1]+Math.sin(t+k)*ra);x.arc(...a,ra,t+k,t-k+Math.PI*2);x.arc(...b,rb,t-k,t+k);x.closePath();
  }
  function relleno(x,camino,col){
    x.save();x.beginPath();camino();x.fillStyle=col[0];x.fill();x.clip();
    x.save();x.translate(5,4.5);x.beginPath();x.rect(-400,-400,800,800);camino();x.fillStyle=col[1];x.globalAlpha=.8;x.fill('evenodd');x.restore();
    x.save();x.globalAlpha=.8;x.translate(-3.6,-3.6);x.beginPath();camino();x.lineWidth=2;x.strokeStyle=col[2];x.stroke();x.restore();x.restore();
  }
  // Un miembro completo: primero todo el contorno y después el color, para que las uniones no se vean.
  function miembro(x,ts){
    x.lineJoin='round';x.lineWidth=5;x.strokeStyle=N;x.beginPath();for(const [a,b,ra,rb] of ts)tramo(x,a,b,ra,rb);x.stroke();
    for(const [a,b,ra,rb,c] of ts)relleno(x,()=>tramo(x,a,b,ra,rb),C[c]);
  }
  const mez=(a,b,k)=>[a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k];
  function zapato(x,p,dir,g=0,c='blanco'){
    x.save();x.translate(...p);x.rotate(g);x.scale(dir,1);const f=()=>{x.moveTo(-8,-9);x.lineTo(6,-9);x.quadraticCurveTo(19,-6,20,1);x.lineTo(-9,1);x.closePath();};
    x.beginPath();f();x.lineWidth=5;x.lineJoin='round';x.strokeStyle=N;x.stroke();relleno(x,f,C[c]);x.fillStyle=c==='negro'?'#000':'#d9263a';x.fillRect(-8,-1.5,27,2.6);x.restore();
  }
  function brazo(x,h,[c,m],puno='rojo'){miembro(x,[[h,c,7.5,6,'rojo'],[c,m,6,4.6,'azul'],[mez(c,m,.62),m,5.4,5,puno],[m,[m[0]+.1,m[1]+.1],6.4,6.4,puno]]);}
  function pierna(x,ca,[r,[px,py,g=0,d=1]],gorda=1){const p=[px,py];zapato(x,p,d,g);miembro(x,[[ca,r,15.5*gorda,9.5,'azul'],[r,p,10,6,'azul'],[mez(r,p,.56),p,8.4,6.4,'rojo']]);}
  // P: puntos en unidades del juego. `gl`: los dos glúteos [x,y,radio]. `mira`: hacia dónde va la cara. `frente`: se ve el pecho.
  function bailarin(x,P){
    const {cabeza:h,cuello:n,cadera:c,hN,hF,bN,bF,pN,pF,gl=[],mira=1,giro=0,cN=c,cF=c}=P;
    x.save();
    pierna(x,cF,pF);brazo(x,hF,bF);
    // tronco: hombros anchos, cintura marcada
    const t=Math.atan2(c[1]-n[1],c[0]-n[0]),u=[Math.cos(t+Math.PI/2),Math.sin(t+Math.PI/2)],q=(k,w)=>[n[0]+(c[0]-n[0])*k+u[0]*w,n[1]+(c[1]-n[1])*k+u[1]*w];
    const torso=()=>{x.moveTo(...q(-.12,7));x.quadraticCurveTo(...q(-.05,19),...q(.18,19));x.quadraticCurveTo(...q(.62,11),...q(1.06,14));x.lineTo(...q(1.06,-14));x.quadraticCurveTo(...q(.62,-11),...q(.18,-19));x.quadraticCurveTo(...q(-.05,-19),...q(-.12,-7));x.closePath();};
    x.beginPath();torso();x.lineWidth=5;x.lineJoin='round';x.strokeStyle=N;x.stroke();relleno(x,torso,C.azul);
    const pecho=()=>{x.moveTo(...q(-.12,7));x.quadraticCurveTo(...q(-.05,19),...q(.18,19));x.lineTo(...q(.4,13));x.lineTo(...q(.82,6));x.lineTo(...q(.98,12.6));x.lineTo(...q(1.06,14));x.lineTo(...q(1.06,-14));x.lineTo(...q(.98,-12.6));x.lineTo(...q(.82,-6));x.lineTo(...q(.4,-13));x.lineTo(...q(.18,-19));x.quadraticCurveTo(...q(-.05,-19),...q(-.12,-7));x.closePath();};
    x.save();x.beginPath();torso();x.clip();relleno(x,pecho,C.rojo);x.restore();
    if(P.espalda){x.strokeStyle='#8e1226';x.lineWidth=2;x.beginPath();x.moveTo(...q(.05,0));x.lineTo(...q(.8,0));x.stroke();}      // el cierre del traje casero
    pierna(x,cN,pN);
    for(const [a,b,r] of gl){const f=()=>{x.moveTo(a+r,b);x.ellipse(a,b,r,r*.97,0,0,7);};x.beginPath();f();x.lineWidth=4.5;x.strokeStyle=N;x.stroke();}
    for(const [a,b,r] of gl){const f=()=>{x.moveTo(a+r,b);x.ellipse(a,b,r,r*.97,0,0,7);};relleno(x,f,C.azul);
      x.save();x.beginPath();x.ellipse(a-r*.3,b-r*.42,r*.36,r*.16,-.6,0,7);x.fillStyle='#b9d0ff';x.globalAlpha=.85;x.fill();x.restore();}
    if(gl.length>1){const [[a,b,r],[d,e,s]]=gl;x.strokeStyle=N;x.lineWidth=2.6;x.beginPath();x.moveTo((a+d)/2-1,(b+e)/2-Math.min(r,s)*.72);x.quadraticCurveTo((a+d)/2+3,(b+e)/2,(a+d)/2-1,(b+e)/2+Math.min(r,s)*.8);x.stroke();}
    // máscara: roja y lisa, con costura al medio y ojos blancos. Sin araña ni telaraña.
    x.save();x.translate(...h);x.rotate(giro);x.scale(mira,1);
    const cr=()=>{x.moveTo(0,-19);x.bezierCurveTo(18,-19,18,4,8,14);x.quadraticCurveTo(1,20,-6,14);x.bezierCurveTo(-18,4,-18,-19,0,-19);};
    x.beginPath();cr();x.lineWidth=5;x.strokeStyle=N;x.stroke();relleno(x,cr,C.rojo);
    x.strokeStyle='#8e1226';x.lineWidth=1.7;x.setLineDash([3,2.4]);x.beginPath();x.moveTo(5,-18);x.quadraticCurveTo(12,-2,3,17);x.stroke();x.setLineDash([]);
    for(const [ex,w] of [[9.5,3.9],[-2,5.6]]){x.beginPath();x.moveTo(ex-w,-6);x.quadraticCurveTo(ex+w*.2,-9.5,ex+w,-3);x.quadraticCurveTo(ex+w*.4,4.4,ex-w*.7,1.6);x.closePath();x.fillStyle='#fff';x.lineWidth=2.8;x.strokeStyle=N;x.stroke();x.fill();}
    x.restore();brazo(x,hN,bN);x.restore();
  }
  const POSES={
    caderazo:{espalda:1,cabeza:[-17,-130],cuello:[-19,-110],cadera:[9,-66],cN:[16,-58],cF:[-3,-58],hN:[-8,-104],hF:[-33,-108],bN:[[10,-124],[-2,-143]],bF:[[-54,-122],[-46,-146]],pN:[[14,-31],[6,0,0,1]],pF:[[-26,-32],[-32,0,0,-1]],gl:[[1,-58,17],[21,-60,20]],mira:1,giro:.12},
    poste:{espalda:1,cabeza:[31,-150],cuello:[34,-132],cadera:[78,-112],hN:[34,-124],hF:[37,-140],bN:[[20,-104],[1,-94]],bF:[[17,-152],[0,-158]],cN:[84,-104],cF:[84,-118],pN:[[112,-86],[142,-100,-.3,1]],pF:[[122,-128],[164,-134,-.12,1]],gl:[[80,-122,16],[86,-105,19]],mira:-1,giro:-.35},
    reja:{cabeza:[5,-86],cuello:[1,-67],cadera:[-2,-25],hN:[13,-62],hF:[-13,-62],bN:[[34,-78],[55,-91]],bF:[[-20,-34],[-6,-8]],cN:[7,-22],cF:[-10,-22],pN:[[34,-38],[17,0,0,1]],pF:[[-37,-38],[-19,0,0,-1]],gl:[],mira:1},
    mortal:{espalda:1,cabeza:[18,-36],cuello:[4,-34],cadera:[-20,0],hN:[8,-26],hF:[2,-34],bN:[[26,-6],[14,12]],bF:[[24,-16],[18,4]],cN:[-14,4],cF:[-16,-2],pN:[[18,-8],[4,20,.5,1]],pF:[[14,-16],[12,16,.5,1]],gl:[[-27,-9,15],[-24,8,18]],mira:1,giro:.8},
    manos:{espalda:1,cabeza:[2,-26],cuello:[0,-46],cadera:[0,-92],hN:[14,-47],hF:[-14,-47],bN:[[17,-24],[15,-3]],bF:[[-17,-24],[-15,-3]],cN:[8,-98],cF:[-8,-98],pN:[[40,-116],[70,-138,-1.1,1]],pF:[[-38,-112],[-72,-116,1.4,-1]],gl:[[-10,-93,16],[11,-94,17]],mira:1,giro:Math.PI},
    estatua:{cabeza:[13,-77],cuello:[8,-58],cadera:[-2,-13],hN:[16,-50],hF:[-6,-52],bN:[[33,-34],[21,-59]],bF:[[-22,-34],[-29,-6]],cN:[2,-11],cF:[0,-13],pN:[[37,-19],[35,22,0,1]],pF:[[31,-34],[25,-3,.1,1]],gl:[[-10,-12,17]],mira:1,giro:.08},
    hilo:{cabeza:[0,-25],cuello:[0,-46],cadera:[0,-92],hN:[14,-48],hF:[-14,-48],bN:[[37,-34],[52,-56]],bF:[[-27,-78],[-3,-114]],cN:[6,-96],cF:[-6,-96],pN:[[37,-116],[5,-146,2.6,1]],pF:[[-37,-114],[-5,-142,-2.6,-1]],gl:[],mira:1,giro:Math.PI},
    paso:{espalda:1,cabeza:[12,-130],cuello:[10,-110],cadera:[-8,-68],hN:[24,-104],hF:[-2,-107],bN:[[44,-116],[52,-140]],bF:[[-26,-122],[-18,-146]],cN:[-3,-60],cF:[-15,-60],pN:[[16,-32],[8,0,0,1]],pF:[[-30,-34],[-30,0,0,-1]],gl:[[-20,-60,19],[1,-59,18]],mira:-1,giro:-.1}
  };
  // CODELKO: una calavera sobre un hueso en cruz, en cobre. Recuerda la silueta del símbolo del cobre sin copiar la marca.
  function logo(x,s=1,letra=true){
    x.save();x.scale(s,s);x.lineJoin=x.lineCap='round';
    const pinta=(w,c)=>{x.strokeStyle=c;x.fillStyle=c;x.lineWidth=w;x.beginPath();x.moveTo(0,-2);x.lineTo(0,30);x.moveTo(-13,18);x.lineTo(13,18);x.stroke();
      for(const [a,b] of [[-14,14.6],[-14,21.4],[14,14.6],[14,21.4]]){x.beginPath();x.arc(a,b,w/2+.6,0,7);x.fill();}
      x.beginPath();x.arc(0,-13,14+(w-6)/2,0,7);x.fill();};
    pinta(11,'#4a1d08');pinta(6,'#c8602a');
    x.fillStyle='#4a1d08';for(const e of [-5.4,5.4]){x.beginPath();x.ellipse(e,-15,3.9,4.7,0,0,7);x.fill();}x.beginPath();x.moveTo(0,-10);x.lineTo(-2.2,-6);x.lineTo(2.2,-6);x.fill();
    for(const e of [-4,0,4])x.fillRect(e-.9,-4.4,1.8,4.6);
    if(letra){x.font='15px Bungee,sans-serif';x.textAlign='center';x.lineWidth=4;x.strokeStyle='#f1ddb4';x.strokeText('CODELKO',0,48);x.fillStyle='#7a3512';x.fillText('CODELKO',0,48);}
    x.restore();
  }
  function lingote(x,s=1,g=0){
    x.save();x.rotate(g);x.scale(s,s);x.lineJoin='round';x.lineWidth=5;x.strokeStyle=N;
    x.beginPath();x.moveTo(-26,8);x.lineTo(-20,-6);x.lineTo(-10,-14);x.lineTo(25,-14);x.lineTo(28,2);x.lineTo(20,8);x.closePath();x.stroke();
    const p=(a,c)=>{x.beginPath();a.forEach(([u,v],i)=>i?x.lineTo(u,v):x.moveTo(u,v));x.closePath();x.fillStyle=c;x.fill();};
    p([[-20,-6],[-10,-14],[25,-14],[17,-6]],'#ffc489');p([[-26,8],[-20,-6],[17,-6],[20,8]],'#d47a3a');p([[20,8],[17,-6],[25,-14],[28,2]],'#8a4218');
    x.fillStyle='#fff2dc';x.fillRect(-6,-12,13,2);x.fillStyle='#8a4218';x.font='9px Bungee,sans-serif';x.textAlign='center';x.fillText('Cu',-2,5);x.restore();
  }
  function saco(x,s=1){
    x.save();x.scale(s,s);for(const [a,b,g] of [[-16,-86,-.5],[14,-90,.35],[0,-98,-.05]]){x.save();x.translate(a,b);lingote(x,.8,g);x.restore();}
    const f=()=>{x.moveTo(-32,-78);x.bezierCurveTo(-56,-52,-58,-8,-38,0);x.lineTo(38,0);x.bezierCurveTo(58,-8,56,-52,32,-78);x.quadraticCurveTo(0,-68,-32,-78);};
    x.beginPath();f();x.lineWidth=6;x.lineJoin='round';x.strokeStyle=N;x.stroke();relleno(x,f,C.saco);
    x.save();x.translate(0,-44);logo(x,.86);x.restore();x.restore();
  }
  // Chinchinero: sombrero, chaleco, bombo a la espalda con platillos, baqueta larga y el cordel al zapato.
  function chinchinero(x,s=1,t=0){
    x.save();x.scale(s,s);const M=m=>miembro(x,m);
    zapato(x,[-20,0],-1,0,'negro');M([[[-6,-78],[-21,-42],12,9,'negro'],[[-21,-42],[-20,-4],9,7,'negro']]);
    x.save();x.translate(-30,-112);x.rotate(-.12);                                              // el bombo
    const b=()=>{x.moveTo(-26,-27);x.lineTo(16,-27);x.ellipse(16,0,11,27,0,-Math.PI/2,Math.PI/2);x.lineTo(-26,27);x.ellipse(-26,0,11,27,0,Math.PI/2,Math.PI*1.5);};
    x.beginPath();b();x.lineWidth=5;x.strokeStyle=N;x.stroke();relleno(x,b,C.rojo);
    x.strokeStyle='#f6f1e4';x.lineWidth=2.4;x.beginPath();for(let i=0;i<4;i++){x.moveTo(-22+i*10,-26);x.lineTo(-17+i*10,26);x.moveTo(-17+i*10,-26);x.lineTo(-22+i*10,26);}x.stroke();
    x.beginPath();x.ellipse(-26,0,11,27,0,0,7);x.fillStyle='#f3e6c8';x.fill();x.lineWidth=4;x.strokeStyle='#ffcf61';x.stroke();x.lineWidth=2;x.strokeStyle=N;x.stroke();
    for(const k of [0,1]){x.beginPath();x.ellipse(-4,-37-k*(7+t*4),21,4.6,0,0,7);x.lineWidth=4;x.strokeStyle=N;x.stroke();x.fillStyle=k?'#ffe28a':'#d9a02c';x.fill();}x.restore();
    M([[[-6,-122],[-32,-132],7,6,'blanco'],[[-32,-132],[-54,-150],6,5,'blanco'],[[-54,-150],[-54.1,-150],6,6,'piel']]);   // brazo de atras, con la baqueta
    x.strokeStyle=N;x.lineWidth=6;x.beginPath();x.moveTo(-54,-152);x.lineTo(-68,-108);x.stroke();x.strokeStyle='#e8c98a';x.lineWidth=3;x.stroke();x.beginPath();x.arc(-68,-107,6.5,0,7);x.fillStyle='#fff6db';x.fill();x.lineWidth=2.6;x.strokeStyle=N;x.stroke();
    const to=()=>{x.moveTo(-15,-130);x.quadraticCurveTo(4,-136,16,-128);x.lineTo(14,-74);x.lineTo(-14,-74);x.closePath();};
    x.beginPath();to();x.lineWidth=5;x.strokeStyle=N;x.stroke();relleno(x,to,C.negro);x.beginPath();x.moveTo(-2,-131);x.lineTo(12,-129);x.lineTo(6,-96);x.closePath();x.fillStyle='#f6f1e4';x.fill();x.fillStyle='#cf2446';x.fillRect(-14,-80,28,7);
    zapato(x,[34,-16],1,-.5,'negro');M([[[6,-78],[26,-50],12.5,9,'negro'],[[26,-50],[32,-20],9,7,'negro']]);
    x.strokeStyle='#e8d3a0';x.lineWidth=1.8;x.beginPath();x.moveTo(-28,-150);x.quadraticCurveTo(-34,-60,30,-14);x.stroke();                             // el cordel de los platillos
    const h=()=>{x.moveTo(14,-150);x.ellipse(3,-150,13,15,0,0,7);};x.beginPath();h();x.lineWidth=5;x.strokeStyle=N;x.stroke();relleno(x,h,C.piel);
    x.fillStyle=N;x.fillRect(8,-153,3,4.4);x.beginPath();x.moveTo(6,-143);x.quadraticCurveTo(12,-137,15,-145);x.closePath();x.fillStyle='#fff';x.fill();x.lineWidth=1.6;x.stroke();
    if(s>.8){x.strokeStyle=N;x.lineWidth=3.4;x.beginPath();x.moveTo(6,-146.5);x.lineTo(15,-147);x.stroke();}
    const so=()=>{x.moveTo(-20,-160);x.quadraticCurveTo(3,-167,27,-159);x.lineTo(26,-155);x.quadraticCurveTo(3,-161,-20,-156);x.closePath();x.moveTo(-10,-161);x.lineTo(-8,-179);x.quadraticCurveTo(4,-174,15,-179);x.lineTo(16,-161);x.closePath();};
    x.beginPath();so();x.lineWidth=5;x.strokeStyle=N;x.stroke();relleno(x,so,C.negro);x.fillStyle='#cf2446';x.fillRect(-9.6,-166,25,4);
    M([[[10,-120],[32,-108],7.4,6,'blanco'],[[32,-108],[50,-126],6,5,'blanco'],[[50,-126],[50.1,-126],6,6,'piel']]);
    x.strokeStyle=N;x.lineWidth=5;x.beginPath();x.moveTo(50,-127);x.lineTo(76,-150);x.stroke();x.strokeStyle='#e8c98a';x.lineWidth=2.4;x.stroke();x.restore();
  }
  const ondas=(x,a,b,r,c='#ffdc54')=>{x.save();x.strokeStyle=c;x.lineWidth=5;x.lineCap='round';for(const [i,k] of r.entries()){x.globalAlpha=1-i*.25;x.beginPath();x.ellipse(a,b,k,k*.3,0,0,7);x.stroke();}x.restore();};
  const golpe=(x,a,b,r=30)=>{x.save();x.translate(a,b);x.beginPath();for(let i=0;i<20;i++){const q=i%2?r*.45:r;x.lineTo(Math.cos(i*.314)*q,Math.sin(i*.314)*q);}x.closePath();x.lineWidth=6;x.lineJoin='round';x.strokeStyle=N;x.stroke();x.fillStyle='#ffdc54';x.fill();x.restore();};
  const pon=(x,a,b,s,f,sombra=1)=>{x.save();x.translate(a,b);if(sombra){x.fillStyle='#120c1ea8';x.beginPath();x.ellipse(0,0,44*Math.abs(s)*sombra,7*Math.abs(s),0,0,7);x.fill();}x.scale(s,Math.abs(s));f(x);x.restore();};
  return {POSES,bailarin,logo,lingote,saco,chinchinero,ondas,golpe,pon};
})();
