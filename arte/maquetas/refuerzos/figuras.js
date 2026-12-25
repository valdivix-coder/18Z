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
  function miembro(x,ts,bulto){                    // `bulto`: [x,y,radio] que se funde con el primer tramo (la cadera)
    const B=()=>{if(bulto){x.moveTo(bulto[0]+bulto[2],bulto[1]);x.ellipse(bulto[0],bulto[1],bulto[2],bulto[2]*1.02,0,0,7);}};
    x.lineJoin='round';x.lineWidth=5;x.strokeStyle=N;x.beginPath();for(const [a,b,ra,rb] of ts)tramo(x,a,b,ra,rb);B();x.stroke();
    if(bulto)relleno(x,B,[C[ts[0][4]][0],C[ts[0][4]][1],C[ts[0][4]][0]]);
    for(const [a,b,ra,rb,c] of ts)relleno(x,()=>tramo(x,a,b,ra,rb),C[c]);
  }
  const mez=(a,b,k)=>[a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k];
  function zapato(x,p,dir,g=0,c='blanco'){
    x.save();x.translate(...p);x.rotate(g);x.scale(dir,1);const f=()=>{x.moveTo(-8,-9);x.lineTo(6,-9);x.quadraticCurveTo(19,-6,20,1);x.lineTo(-9,1);x.closePath();};
    x.beginPath();f();x.lineWidth=5;x.lineJoin='round';x.strokeStyle=N;x.stroke();relleno(x,f,C[c]);x.fillStyle=c==='negro'?'#000':'#d9263a';x.fillRect(-8,-1.5,27,2.6);x.restore();
  }
  function brazo(x,h,[c,m],puno='rojo'){miembro(x,[[h,c,7.5,6,'rojo'],[c,m,6,4.6,'azul'],[mez(c,m,.62),m,5.4,5,puno],[m,[m[0]+.1,m[1]+.1],6.4,6.4,puno]]);}
  function pierna(x,ca,[r,[px,py,g=0,d=1]],bulto){const p=[px,py];zapato(x,p,d,g);miembro(x,[[ca,r,12.6,8.6,'azul'],[r,p,9.2,5.8,'azul'],[mez(r,p,.56),p,7.8,6.2,'rojo']],bulto);
    if(bulto){x.beginPath();x.ellipse(ca[0],ca[1],12.6,12.6,0,0,7);x.fillStyle=C.azul[0];x.fill();}}
  // P: puntos en unidades del juego. `gl`: los dos glúteos [x,y,radio]. `mira`: hacia dónde va la cara. `frente`: se ve el pecho.
  function bailarin(x,P){
    const {cabeza:h,cuello:n,cadera:c,hN,hF,bN,bF,pN,pF,gl=[],mira=1,giro=0,cN=c,cF=c}=P;
    x.save();
    const [g1,g2]=gl,dos=!!g2;pierna(x,cF,pF,dos?g1:null);brazo(x,hF,bF);
    // tronco: hombros anchos, cintura marcada
    const t=Math.atan2(c[1]-n[1],c[0]-n[0]),u=[Math.cos(t+Math.PI/2),Math.sin(t+Math.PI/2)],q=(k,w)=>[n[0]+(c[0]-n[0])*k+u[0]*w,n[1]+(c[1]-n[1])*k+u[1]*w];
    const torso=()=>{x.moveTo(...q(-.12,7));x.quadraticCurveTo(...q(-.05,19),...q(.18,19));x.quadraticCurveTo(...q(.62,11),...q(1.06,14));x.lineTo(...q(1.06,-14));x.quadraticCurveTo(...q(.62,-11),...q(.18,-19));x.quadraticCurveTo(...q(-.05,-19),...q(-.12,-7));x.closePath();};
    x.beginPath();torso();x.lineWidth=5;x.lineJoin='round';x.strokeStyle=N;x.stroke();relleno(x,torso,C.azul);
    const pecho=()=>{x.moveTo(...q(-.12,7));x.quadraticCurveTo(...q(-.05,19),...q(.18,19));x.lineTo(...q(.4,13));x.lineTo(...q(.82,6));x.lineTo(...q(.98,12.6));x.lineTo(...q(1.06,14));x.lineTo(...q(1.06,-14));x.lineTo(...q(.98,-12.6));x.lineTo(...q(.82,-6));x.lineTo(...q(.4,-13));x.lineTo(...q(.18,-19));x.quadraticCurveTo(...q(-.05,-19),...q(-.12,-7));x.closePath();};
    x.save();x.beginPath();torso();x.clip();relleno(x,pecho,C.rojo);x.restore();
    if(P.espalda){x.strokeStyle='#8e1226';x.lineWidth=2;x.beginPath();x.moveTo(...q(.05,0));x.lineTo(...q(.8,0));x.stroke();}      // el cierre del traje casero
    pierna(x,cN,pN,dos?g2:g1);if(dos){x.beginPath();x.ellipse(g1[0],g1[1],g1[2],g1[2]*1.02,0,0,7);x.fillStyle=C.azul[0];x.fill();}
    // La cadera es una sola masa con el muslo: sin globos, sin brillos. De espaldas, dos pliegues cortos y una linea al medio.
    x.strokeStyle='#16307f';x.lineWidth=2.2;x.lineCap='round';
    for(const [a,b,r] of gl){x.beginPath();x.arc(a,b,r*.92,dos?.55:1.0,dos?2.2:2.35);x.stroke();}
    if(dos){x.beginPath();x.moveTo((g1[0]+g2[0])/2,g1[1]-g1[2]*.45);x.lineTo((g1[0]+g2[0])/2,g1[1]+g1[2]*.8);x.stroke();}
    // máscara: roja y lisa, con costura al medio y ojos blancos. Sin araña ni telaraña.
    x.save();x.translate(...h);x.rotate(giro);x.scale(mira,1);
    const cr=()=>{x.moveTo(0,-19);x.bezierCurveTo(18,-19,18,4,8,14);x.quadraticCurveTo(1,20,-6,14);x.bezierCurveTo(-18,4,-18,-19,0,-19);};
    x.beginPath();cr();x.lineWidth=5;x.strokeStyle=N;x.stroke();relleno(x,cr,C.rojo);
    x.strokeStyle='#8e1226';x.lineWidth=1.7;x.setLineDash([3,2.4]);x.beginPath();x.moveTo(5,-18);x.quadraticCurveTo(12,-2,3,17);x.stroke();x.setLineDash([]);
    for(const [ex,w] of [[9.5,3.9],[-2,5.6]]){x.beginPath();x.moveTo(ex-w,-6);x.quadraticCurveTo(ex+w*.2,-9.5,ex+w,-3);x.quadraticCurveTo(ex+w*.4,4.4,ex-w*.7,1.6);x.closePath();x.fillStyle='#fff';x.lineWidth=2.8;x.strokeStyle=N;x.stroke();x.fill();}
    x.restore();brazo(x,hN,bN);x.restore();
  }
  const POSES={
    frente:{cabeza:[2,-130],cuello:[0,-111],cadera:[4,-68],hN:[17,-106],hF:[-17,-106],bN:[[37,-88],[19,-72]],bF:[[-37,-120],[-28,-146]],cN:[12,-62],cF:[-4,-62],pN:[[18,-33],[16,0,0,1]],pF:[[-17,-34],[-22,0,0,-1]],mira:1,giro:.06},
    perfil:{cabeza:[17,-129],cuello:[8,-110],cadera:[-4,-66],hN:[4,-104],hF:[12,-105],bN:[[-16,-88],[-4,-70]],bF:[[34,-112],[45,-134]],cN:[-3,-60],cF:[2,-60],pN:[[8,-32],[-6,0,0,1]],pF:[[24,-36],[22,0,0,1]],gl:[[-10.5,-61,15.6]],mira:1,giro:.04},
    espalda:{espalda:1,cabeza:[-3,-130],cuello:[-1,-111],cadera:[1,-68],hN:[17,-106],hF:[-18,-106],bN:[[36,-124],[28,-148]],bF:[[-38,-90],[-21,-74]],cN:[10,-60],cF:[-8,-60],pN:[[17,-32],[17,0,0,1]],pF:[[-15,-32],[-17,0,0,-1]],gl:[[-8,-60,12.6],[9.5,-60,12.6]],mira:1,giro:-.05},
    caderazo:{cabeza:[-33,-127],cuello:[-24,-108],cadera:[6,-68],hN:[-20,-101],hF:[-28,-105],bN:[[-40,-116],[-26,-138]],bF:[[-52,-104],[-60,-126]],cN:[6,-61],cF:[2,-62],pN:[[-6,-33],[8,0,0,-1]],pF:[[-24,-36],[-20,0,0,-1]],gl:[[13,-62,16]],mira:-1,giro:-.1},
    poste:{cabeza:[24,-149],cuello:[33,-132],cadera:[76,-113],hN:[36,-124],hF:[36,-138],bN:[[20,-106],[1,-96]],bF:[[17,-150],[0,-158]],cN:[83,-108],cF:[82,-116],pN:[[111,-94],[142,-104,-.3,1]],pF:[[118,-126],[160,-130,-.12,1]],gl:[[80,-105,14]],mira:-1,giro:-.3},
    reja:{cabeza:[5,-86],cuello:[1,-67],cadera:[-2,-25],hN:[13,-62],hF:[-13,-62],bN:[[34,-78],[55,-91]],bF:[[-20,-34],[-6,-8]],cN:[7,-22],cF:[-10,-22],pN:[[34,-38],[17,0,0,1]],pF:[[-37,-38],[-19,0,0,-1]],mira:1},
    mortal:{cabeza:[18,-36],cuello:[4,-34],cadera:[-20,0],hN:[8,-26],hF:[2,-34],bN:[[26,-6],[14,12]],bF:[[24,-16],[18,4]],cN:[-14,2],cF:[-16,-2],pN:[[18,-8],[4,20,.5,1]],pF:[[14,-16],[12,16,.5,1]],gl:[[-23,2,14]],mira:1,giro:.8},
    manos:{cabeza:[2,-26],cuello:[0,-46],cadera:[0,-92],hN:[14,-47],hF:[-14,-47],bN:[[17,-24],[15,-3]],bF:[[-17,-24],[-15,-3]],cN:[7,-97],cF:[-7,-97],pN:[[38,-114],[70,-136,-1.1,1]],pF:[[-37,-111],[-72,-116,1.4,-1]],mira:1,giro:Math.PI},
    estatua:{cabeza:[13,-77],cuello:[8,-58],cadera:[-2,-13],hN:[16,-50],hF:[-6,-52],bN:[[33,-34],[21,-59]],bF:[[-22,-34],[-29,-6]],cN:[2,-11],cF:[0,-13],pN:[[37,-19],[35,22,0,1]],pF:[[31,-34],[25,-3,.1,1]],gl:[[-7,-11,13.5]],mira:1,giro:.08},
    hilo:{cabeza:[0,-25],cuello:[0,-46],cadera:[0,-92],hN:[14,-48],hF:[-14,-48],bN:[[37,-34],[52,-56]],bF:[[-27,-78],[-3,-114]],cN:[6,-96],cF:[-6,-96],pN:[[37,-116],[5,-146,2.6,1]],pF:[[-37,-114],[-5,-142,-2.6,-1]],mira:1,giro:Math.PI}
  };
  // CODELKO: una moneda con el signo peso. La barra del peso es un hueso que sale por abajo y otro lo cruza: de lejos recuerda
  // el simbolo del cobre, sin copiar la marca. `letra`: con el nombre debajo.
  function logo(x,s=1,letra=true){
    const OSC='#5a230a',CO='#d06a2e',CL='#f3c79a';
    x.save();x.scale(s,s);x.lineJoin=x.lineCap='round';
    const hueso=(a,b,c,d,w,col)=>{x.strokeStyle=x.fillStyle=col;x.lineWidth=w;x.beginPath();x.moveTo(a,b);x.lineTo(c,d);x.stroke();
      const t=Math.atan2(d-b,c-a)+Math.PI/2;for(const [u,v] of [[a,b],[c,d]])for(const k of [-1,1]){x.beginPath();x.arc(u+Math.cos(t)*3.3*k,v+Math.sin(t)*3.3*k,w/2+1,0,7);x.fill();}};
    const huesos=(w,col)=>{hueso(0,-34,0,36,w,col);hueso(-12,24,12,24,w,col);};
    huesos(9.6,OSC);
    x.beginPath();x.arc(0,-8,20,0,7);x.lineWidth=11;x.strokeStyle=OSC;x.stroke();x.fillStyle=CL;x.fill();x.lineWidth=6;x.strokeStyle=CO;x.stroke();
    huesos(8.2,OSC);huesos(4.8,'#fff3dc');
    const ese=(w,c)=>{x.lineWidth=w;x.strokeStyle=c;x.beginPath();x.moveTo(8.4,-15.6);x.bezierCurveTo(6,-20.6,-8.6,-20.6,-8.6,-13.6);x.bezierCurveTo(-8.6,-6.4,8.8,-9.6,8.8,-2);x.bezierCurveTo(8.8,5.4,-7,5.2,-9,-.8);x.stroke();};
    ese(9.2,OSC);ese(5.4,CO);
    if(letra){x.font='17px Bungee,sans-serif';x.textAlign='center';x.lineWidth=5;x.strokeStyle='#fbeed2';x.strokeText('CODELKO',0,59);x.fillStyle=OSC;x.fillText('CODELKO',0,59);}
    x.restore();
  }
  function lingote(x,s=1,g=0){
    x.save();x.rotate(g);x.scale(s,s);x.lineJoin='round';x.lineWidth=5;x.strokeStyle=N;
    x.beginPath();x.moveTo(-26,8);x.lineTo(-20,-6);x.lineTo(-10,-14);x.lineTo(25,-14);x.lineTo(28,2);x.lineTo(20,8);x.closePath();x.stroke();
    const p=(a,c)=>{x.beginPath();a.forEach(([u,v],i)=>i?x.lineTo(u,v):x.moveTo(u,v));x.closePath();x.fillStyle=c;x.fill();};
    p([[-20,-6],[-10,-14],[25,-14],[17,-6]],'#ffc489');p([[-26,8],[-20,-6],[17,-6],[20,8]],'#d47a3a');p([[20,8],[17,-6],[25,-14],[28,2]],'#8a4218');
    x.fillStyle='#fff2dc';x.fillRect(-6,-12,13,2);x.fillStyle='#8a4218';x.font='9px Bungee,sans-serif';x.textAlign='center';x.fillText('Cu',-2,5);x.restore();
  }
  // El saco va adelante, abrazado. Origen: el centro. Mide 84 x 78. `quedan`: lingotes a la vista. La marca no se refleja nunca (`dir`).
  function sacoAtras(x,quedan=8){
    x.save();x.lineJoin='round';x.beginPath();x.ellipse(0,-34,29,9,0,0,7);x.lineWidth=5;x.strokeStyle=N;x.stroke();x.fillStyle='#5d4425';x.fill();
    for(const [i,[a,b,g]] of [[-13,-40,-.42],[13,-42,.3],[-2,-47,-.08]].entries())if(quedan>i*2){x.save();x.translate(a,b);lingote(x,.62,g);x.restore();}x.restore();
  }
  function sacoFrente(x,dir=1,bote=0){
    x.save();x.scale(1+bote,1-bote);
    const f=()=>{x.moveTo(-30,-36);x.bezierCurveTo(-52,-18,-48,30,-32,38);x.quadraticCurveTo(0,44,32,38);x.bezierCurveTo(48,30,52,-18,30,-36);x.quadraticCurveTo(0,-22,-30,-36);};
    x.beginPath();f();x.lineWidth=5.4;x.lineJoin='round';x.strokeStyle=N;x.stroke();relleno(x,f,C.saco);
    x.strokeStyle='#8f6d42';x.lineWidth=2;for(const [a,b,c,d] of [[-24,-28,-28,-16],[-12,-25,-13,-15],[12,-25,14,-15],[24,-28,29,-16]]){x.beginPath();x.moveTo(a,b);x.lineTo(c,d);x.stroke();}
    x.scale(dir,1);x.translate(0,2);
    x.save();x.translate(0,-3);x.scale(.62,.62);logo(x,1,false);x.restore();
    x.font='17.4px Bungee,sans-serif';x.textAlign='center';x.lineWidth=5;x.lineJoin='round';x.strokeStyle='#fbeed2';x.strokeText('CODELKO',0,34,78);x.fillStyle='#5a230a';x.fillText('CODELKO',0,34,78);x.restore();
  }
  /* Las manos con el saco, respecto del pecho. La de adelante toma el borde de la boca y no se suelta nunca. La de atras vive en la boca:
     saca un lingote, lo lleva atras y lo suelta por delante en el paso 7. `n`: pasos desde que se pulso. */
  const SACO=[25,45],BOCA=[15,12];
  function manosSaco(tipo,{n}){
    const T=[[0,...BOCA],[2,8,-6],[4.5,-34,4],[7,47,-7],[10,36,24],[14,...BOCA]],mz=(u,v,k)=>u+(v-u)*k,su=k=>k*k*(3-2*k);
    let M=BOCA,cuerpo=.015;
    if(n<14){let i=0;while(n>=T[i+1][0])i++;const [t,u,v]=T[i],[w,c,d]=T[i+1],k=su((n-t)/(w-t));M=[mz(u,c,k),mz(v,d,k)];cuerpo=n<4.5?-.07*n/4.5:n<7?mz(-.07,.08,(n-4.5)/2.5):.08*(1-(n-7)/7);}
    return {cerca:M,lejos:[51,9],eje:[null,null],saco:SACO,dentro:!(n>=1&&n<13),lleva:n>=1&&n<7,cuerpo,suelta:true};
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
  const forma=(x,f,col,w=4.5)=>{x.beginPath();f();x.lineWidth=w;x.lineJoin='round';x.strokeStyle=N;x.stroke();relleno(x,f,col);};
  function panal(x){
    x.save();forma(x,()=>{x.moveTo(-32,-15);x.quadraticCurveTo(0,-23,32,-15);x.quadraticCurveTo(31,-4,20,2);x.quadraticCurveTo(12,19,0,21);x.quadraticCurveTo(-12,19,-20,2);x.quadraticCurveTo(-31,-4,-32,-15);},C.blanco);
    x.fillStyle='#8a5a22';x.beginPath();x.ellipse(1,7,11,8,.1,0,7);x.fill();x.fillStyle='#6b4216';for(const [a,b,r] of [[-5,4,4],[6,9,4.4],[1,1,3]]){x.beginPath();x.arc(a,b,r,0,7);x.fill();}
    x.fillStyle='#59c7ec';x.strokeStyle=N;x.lineWidth=2;for(const k of [-1,1]){x.beginPath();x.rect(k*25-6,-14.5,12,7);x.fill();x.stroke();}
    x.strokeStyle='#a9d63b';x.lineWidth=3.6;x.lineCap='round';for(const [a,b] of [[-19,-30],[0,-34],[19,-30]]){x.beginPath();x.moveTo(a,b+8);x.bezierCurveTo(a-7,b,a+7,b-6,a,b-15);x.stroke();}x.restore();
  }
  function gallina(x,ala=0){
    x.save();for(const k of [-7,7]){x.strokeStyle='#f0a11e';x.lineWidth=4;x.lineCap='round';x.beginPath();x.moveTo(k,20);x.lineTo(k-5,34);x.moveTo(k-5,34);x.lineTo(k-13,34);x.moveTo(k-5,34);x.lineTo(k-1,37);x.stroke();}
    forma(x,()=>{x.moveTo(-24,-4);x.lineTo(-46,-22);x.lineTo(-41,-8);x.lineTo(-50,-4);x.lineTo(-38,4);x.quadraticCurveTo(-32,25,-2,25);x.quadraticCurveTo(26,24,27,-6);x.quadraticCurveTo(28,-34,14,-37);x.quadraticCurveTo(0,-36,1,-18);x.quadraticCurveTo(-8,-10,-24,-4);},C.blanco);
    x.save();x.translate(-6,2);x.rotate(-.5-ala);forma(x,()=>{x.moveTo(0,-6);x.quadraticCurveTo(-26,-14,-36,-30);x.quadraticCurveTo(-34,8,-4,12);x.quadraticCurveTo(6,6,0,-6);},C.blanco,4);x.restore();
    const R=['#e2293b','#9c1220','#ff7a72'];forma(x,()=>{x.moveTo(5,-36);x.lineTo(4,-46);x.lineTo(10,-41);x.lineTo(14,-49);x.lineTo(18,-41);x.lineTo(24,-45);x.lineTo(22,-34);x.closePath();},R,3.6);
    forma(x,()=>{x.moveTo(26,-28);x.lineTo(41,-26);x.lineTo(27,-19);x.closePath();},['#f7b02a','#b06e0a','#ffe08a'],3.6);forma(x,()=>{x.moveTo(24,-18);x.quadraticCurveTo(31,-10,25,-5);x.quadraticCurveTo(20,-10,24,-18);},R,3);
    x.fillStyle='#fff';x.beginPath();x.arc(16,-27,5,0,7);x.fill();x.lineWidth=2;x.strokeStyle=N;x.stroke();x.fillStyle=N;x.beginPath();x.arc(17.6,-27,2.3,0,7);x.fill();x.restore();
  }
  function pluma(x){
    x.save();forma(x,()=>{x.moveTo(-34,4);x.quadraticCurveTo(-18,-20,14,-19);x.quadraticCurveTo(34,-17,42,-6);x.quadraticCurveTo(30,14,2,15);x.quadraticCurveTo(-20,14,-34,4);},['#ff6fb4','#c4327c','#ffc1e0'],4);
    x.strokeStyle='#fff0f8';x.lineWidth=2.8;x.lineCap='round';x.beginPath();x.moveTo(-46,8);x.quadraticCurveTo(-4,-2,34,-6);x.stroke();x.strokeStyle='#c4327c';x.lineWidth=2;for(const a of [-16,-2,12,25]){x.beginPath();x.moveTo(a,-1);x.lineTo(a+9,-13);x.moveTo(a,0);x.lineTo(a+9,9);x.stroke();}x.restore();
  }
  function guagua(x){
    x.save();const P='piel';miembro(x,[[[-8,8],[-26,20],6.4,5.4,P],[[-26,20],[-32,10],5.6,5.6,P]]);miembro(x,[[[10,10],[26,24],6.4,5.4,P],[[26,24],[35,16],5.6,5.6,P]]);
    miembro(x,[[[0,-12],[1,6],14,15,P]]);miembro(x,[[[-10,-14],[-28,-30],5.4,5.2,P]]);miembro(x,[[[11,-14],[31,-27],5.4,5.2,P]]);
    forma(x,()=>{x.moveTo(-15,3);x.quadraticCurveTo(1,9,17,3);x.quadraticCurveTo(17,20,1,22);x.quadraticCurveTo(-15,20,-15,3);},C.blanco,4);
    forma(x,()=>{x.moveTo(22,-36);x.ellipse(1,-36,21,19,0,0,7);},C.piel);x.strokeStyle=N;x.lineWidth=3.4;x.lineCap='round';x.beginPath();x.moveTo(2,-55);x.bezierCurveTo(-4,-66,12,-67,7,-58);x.stroke();
    x.fillStyle=N;for(const a of [-6,10]){x.beginPath();x.ellipse(a,-38,2.8,3.8,0,0,7);x.fill();}x.fillStyle='#ff9a8a';x.globalAlpha=.7;for(const a of [-13,16]){x.beginPath();x.arc(a,-31,3.6,0,7);x.fill();}x.globalAlpha=1;
    x.beginPath();x.moveTo(-5,-30);x.quadraticCurveTo(2,-19,9,-30);x.closePath();x.fillStyle='#8e1226';x.fill();x.lineWidth=2;x.stroke();x.fillStyle='#fff';x.fillRect(0,-30,3.6,3);x.restore();
  }
  const globo=(x,a,b,t,z=22)=>{x.save();x.font=z+'px Bungee,sans-serif';x.textAlign='center';const w=x.measureText(t).width+26;x.beginPath();x.roundRect(a-w/2,b-z-6,w,z+18,12);x.moveTo(a-12,b+12);x.lineTo(a-20,b+28);x.lineTo(a+4,b+12);x.lineWidth=5;x.lineJoin='round';x.strokeStyle=N;x.stroke();x.fillStyle='#fff';x.fill();x.fillStyle='#cf2446';x.fillText(t,a,b+2);x.restore();};
  const ondas=(x,a,b,r,c='#ffdc54')=>{x.save();x.strokeStyle=c;x.lineWidth=5;x.lineCap='round';for(const [i,k] of r.entries()){x.globalAlpha=1-i*.25;x.beginPath();x.ellipse(a,b,k,k*.3,0,0,7);x.stroke();}x.restore();};
  const golpe=(x,a,b,r=30)=>{x.save();x.translate(a,b);x.beginPath();for(let i=0;i<20;i++){const q=i%2?r*.45:r;x.lineTo(Math.cos(i*.314)*q,Math.sin(i*.314)*q);}x.closePath();x.lineWidth=6;x.lineJoin='round';x.strokeStyle=N;x.stroke();x.fillStyle='#ffdc54';x.fill();x.restore();};
  const pon=(x,a,b,s,f,sombra=1)=>{x.save();x.translate(a,b);if(sombra){x.fillStyle='#120c1ea8';x.beginPath();x.ellipse(0,0,44*Math.abs(s)*sombra,7*Math.abs(s),0,0,7);x.fill();}x.scale(s,Math.abs(s));f(x);x.restore();};
  return {POSES,bailarin,logo,lingote,sacoAtras,sacoFrente,manosSaco,chinchinero,panal,gallina,pluma,guagua,globo,ondas,golpe,pon};
})();
