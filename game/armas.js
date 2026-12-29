// 18Z · Armas: SOLO el dibujo de los equipos (terremoto, parrilla, bazuca y el casco de minero) y de lo que lanzan.
//
// Los numeros del juego viven en `equipo.js`; aqui no hay reglas. Cada funcion dibuja en unidades de la arena (un luchador mide
// 177), mirando a la derecha y con el origen donde se dice. Quien llama ya traslado, escalo y giro. Los puntos del cuerpo
// donde se cuelga cada cosa los mide `demo.js` sobre los dibujos (`anclas`): aqui no se nombra a ningun luchador.
const Armas=(()=>{
  const T='#170d14';
  const traza=(g,w,col,f)=>{g.beginPath();f();g.lineJoin=g.lineCap='round';g.lineWidth=w;g.strokeStyle=col;g.stroke();};
  const pinta=(g,col,f,borde=3)=>{g.beginPath();f();if(borde){g.lineJoin='round';g.lineWidth=borde*2;g.strokeStyle=T;g.stroke();}g.fillStyle=col;g.fill();};
  const grad=(g,x0,y0,x1,y1,...c)=>{const q=g.createLinearGradient(x0,y0,x1,y1);c.forEach((k,i)=>q.addColorStop(i/(c.length-1),k));return q;};

  /* ---------- TERREMOTO: la mochila de fumigar, pero es un terremoto ----------
     Un vaso transparente a la espalda: granadina, pipeño y la bola de helado de piña flotando. `nivel`, de 1 a 0: lo que queda; baja
     la superficie, el helado baja con ella y en el vidrio queda la marca rosada de hasta donde estuvo lleno. `ola`: cuanto se
     inclina el liquido (al caminar se atrasa respecto del cuerpo). Origen: el centro. Mide 46 × 64, de los hombros a la cintura. */
  function tanque(g,nivel=1,ola=0,t=0,piezas=null){
    const N=Math.max(0,Math.min(1,nivel));let vaso_=()=>{g.moveTo(-23,-28);g.lineTo(23,-28);g.lineTo(18.5,26);g.quadraticCurveTo(18,31,12,31);g.lineTo(-12,31);g.quadraticCurveTo(-18,31,-18.5,26);g.closePath();};
    if(piezas)vaso_=()=>g.rect(-18,-21,36,49);
    else{traza(g,6.6,T,()=>{g.moveTo(8,-30);g.lineTo(13,-49);g.lineTo(20,-51);});traza(g,3.6,'#ff5a7a',()=>{g.moveTo(8,-30);g.lineTo(13,-49);g.lineTo(20,-51);});        // la bombilla
    }
    pinta(g,'#e6f4ee',vaso_,3);
    g.save();g.beginPath();vaso_();g.clip();
    const lleno=-20,y=28-(28-lleno)*N,s=(x)=>y+x*ola+Math.sin(x*.28+t*7)*Math.min(1.1,Math.abs(ola)*9);
    g.fillStyle='#f58aa055';g.fillRect(-24,lleno,48,60);                                                                      // la marca de lo que ya se gasto
    g.strokeStyle='#e2506e88';g.lineWidth=1.8;for(const [x,l] of [[-15,17],[-7,9],[4,21],[12,12]]){g.beginPath();g.moveTo(x,lleno);g.lineTo(x*.96,Math.min(y,lleno+l));g.stroke();}
    if(N>.015){
      g.fillStyle=grad(g,0,y,0,31,'#ffc25e','#ff7a4a','#e2284c','#a80f33');g.beginPath();g.moveTo(-26,s(-26));for(let x=-22;x<=26;x+=4)g.lineTo(x,s(x));g.lineTo(26,36);g.lineTo(-26,36);g.fill();
      g.fillStyle='#ffd9e0aa';for(let i=0;i<6;i++){const f=(t*.35+i*.37)%1,X=-15+i*6.2,Y=29-f*(29-y);if(Y>y+3){g.beginPath();g.arc(X+Math.sin(t*3+i)*1.4,Y,1.2+i%3*.5,0,7);g.fill();}}      // burbujas
      const r=6+5.5*N;g.save();g.translate(-3,s(-3)-r*.32);g.rotate(ola*1.6);pinta(g,'#fff1c4',()=>{g.arc(0,0,r,0,7);},2);g.fillStyle='#fffdf0';g.beginPath();g.ellipse(-r*.35,-r*.4,r*.34,r*.2,-.5,0,7);g.fill();g.restore();
      g.fillStyle='#fff6db';g.beginPath();g.moveTo(-26,s(-26)-1.6);for(let x=-22;x<=26;x+=4)g.lineTo(x,s(x)-1.6);for(let x=26;x>=-26;x-=4)g.lineTo(x,s(x)+2);g.fill();                 // espuma
    }
    g.fillStyle='#7d1f2a';for(let i=1;i<4;i++)g.fillRect(14.5,lleno+(48*i)/4-1,6,1.8);                                        // medida
    g.fillStyle='#ffffff9c';g.beginPath();g.moveTo(-19,-24);g.lineTo(-13.5,-24);g.lineTo(-12,24);g.lineTo(-15.6,24);g.fill();
    g.restore();
    if(piezas){g.drawImage(piezas,580,0,202,180,-46,-54,105,92);return;}
    pinta(g,grad(g,0,-36,0,-26,'#ffe7a0','#d9992f','#8f5a14'),()=>{g.moveTo(-25,-27);g.lineTo(-22,-34);g.lineTo(22,-34);g.lineTo(25,-27);g.closePath();},2.6);                       // tapa
    pinta(g,grad(g,0,24,0,34,'#ffe7a0','#d9992f','#8f5a14'),()=>{g.moveTo(-20,25);g.lineTo(20,25);g.lineTo(18,34);g.lineTo(-18,34);g.closePath();},2.6);                              // base
    pinta(g,'#d9992f',()=>{g.rect(5,33,9,5);},2);                                                                             // por aqui sale la manguera
  }
  // El arnes de una mochila bien puesta: dos tirantes que bajan de los hombros a las axilas, el broche del pecho y el cinturon.
  // Van sobre la ropa y bajo los brazos. (ax,ay) y (bx,by): lo alto de cada hombro; `cy`: la cintura; (iz,de): sus costados.
  function arnes(g,ax,ay,bx,by,cy,iz,de){
    for(const [w,col] of [[8,T],[5,'#8a4a22'],[1.4,'#d9a05e']]){
      traza(g,w,col,()=>{g.moveTo(ax,ay);g.bezierCurveTo(ax+7,ay+12,ax+5,ay+28,iz+3,cy-10);});traza(g,w,col,()=>{g.moveTo(bx,by);g.bezierCurveTo(bx-6,by+12,bx-3,by+28,de-3,cy-10);});
      traza(g,w*.8,col,()=>{g.moveTo(ax+6,ay+18);g.quadraticCurveTo((ax+bx)/2,ay+22,bx-4,by+18);});
    }
    pinta(g,'#e6b04a',()=>{g.rect((ax+bx)/2-4,ay+17,8,7);},2);
  }
  // Las correas, que se ven POR ENCIMA de la ropa. Origen: el hombro de atras.
  function correa(g){
    for(const [w,c] of [[7.5,T],[4,'#8a4a22'],[1.2,'#d9a05e']])traza(g,w,c,()=>{g.moveTo(-6,-6);g.quadraticCurveTo(7,4,1,27);});
  }
  /* El piton del terremoto, de bombero: mango de pistola abajo, palanca arriba y la manguera entrando por atras. Origen: el centro del
     mango, donde cierra la mano de adelante. El eje pasa a ALTO; la manguera se une en UNION y el agua sale en PICO. */
  const UNION=-17,PICO=42,MANGO=1.9,ALTO=-15;
  function lanza(g){
    pinta(g,'#3a3f4d',()=>{g.moveTo(-1,ALTO+4);g.lineTo(10,ALTO+4);g.lineTo(1,14);g.quadraticCurveTo(-4,17,-9,13);g.closePath();},2.4);      // echado atras, como los de verdad (MANGO)
    g.fillStyle='#646b7e';for(const y of [-6,-1,4,9])g.fillRect(-3.4-y*.34,y,6.6,1.4);
    pinta(g,grad(g,0,ALTO-7,0,ALTO+7,'#ff8a6a','#d93622','#8c1a12'),()=>{g.moveTo(UNION,ALTO-6);g.lineTo(-9,ALTO-6);g.lineTo(-7,ALTO-7);g.lineTo(16,ALTO-6);g.lineTo(16,ALTO+6);g.lineTo(-7,ALTO+7);g.lineTo(-9,ALTO+6);g.lineTo(UNION,ALTO+6);g.closePath();},2.6);
    pinta(g,grad(g,0,ALTO-9,0,ALTO+9,'#ffe7a0','#d9992f','#8f5a14'),()=>{g.moveTo(16,ALTO-5);g.lineTo(28,ALTO-6);g.lineTo(33,ALTO-9);g.lineTo(PICO,ALTO-9);g.lineTo(PICO,ALTO+9);g.lineTo(33,ALTO+9);g.lineTo(28,ALTO+6);g.lineTo(16,ALTO+5);g.closePath();},2.6);
    g.fillStyle='#8f5a14';for(const x of [35,38.5])g.fillRect(x,ALTO-7,1.6,14);g.fillStyle='#ffd0c2';g.fillRect(-5,ALTO-4,18,1.8);
    for(const x of [UNION+1,UNION+5]){g.fillStyle='#ffe7a0';g.fillRect(x,ALTO-6,2,12);}
    traza(g,6,T,()=>{g.moveTo(3,ALTO-2);g.quadraticCurveTo(0,ALTO-17,12,ALTO-15);});traza(g,3.2,'#c9ced8',()=>{g.moveTo(3,ALTO-2);g.quadraticCurveTo(0,ALTO-17,12,ALTO-15);});     // la palanca
  }
  // La manguera: sale del fondo de la mochila, da la vuelta bajo el brazo, pasa por la mano de atras (P, con angulo th) y sigue tirante
  // hasta la union del piton (C, con angulo a). La tangente es la misma a los dos lados de la mano: ahi no se quiebra.
  function mangueraBombero(g,O,P,th,C,a){
    const f=()=>{g.moveTo(...O);g.bezierCurveTo(O[0]-2,O[1]+24,P[0]-Math.cos(th)*27,P[1]-Math.sin(th)*27,...P);g.bezierCurveTo(P[0]+Math.cos(th)*13,P[1]+Math.sin(th)*13,C[0]-Math.cos(a)*11,C[1]-Math.sin(a)*11,...C);};
    traza(g,12,T,f);traza(g,8,'#d8466c',f);g.save();g.setLineDash([2.2,4.2]);g.lineCap='butt';g.lineWidth=8;g.strokeStyle='#ff9db8';g.beginPath();f();g.stroke();g.restore();traza(g,1.8,'#ffe3ea',f);
  }
  // El chorro: espuma marfil con vetas de granadina. Sale de (x0,y0) casi recto, pierde velocidad y cae: y = y0 + g·t². Si hay
  // alguien en `tope`, revienta contra el cuerpo; si no, muere en el piso.
  function chorro(g,x0,y0,largo,tope,t,quieto=false){
    const X=k=>x0+(largo-x0)*k*(1.18-.18*k),Y=k=>y0+6*k+(-y0-14)*k**2.6,R=k=>4.5+k*15,N=22,q=[];
    for(let i=0;i<N;i++){const k=(i/N+(quieto?0:t*2.1))%1,o=Math.sin(i*2.4+(quieto?0:t*9))*R(k)*.42;if(tope&&X(k)>tope)continue;q.push([X(k),Y(k)+o,R(k),k,i]);}
    q.sort((a,b)=>b[3]-a[3]);
    g.save();
    for(const [x,y,r,k] of q){g.globalAlpha=1-k*.35;g.fillStyle='#b03a63';g.beginPath();g.arc(x,y,r+2.4,0,7);g.fill();}
    for(const [x,y,r,k,i] of q){g.globalAlpha=1-k*.35;g.fillStyle=i%4===1?'#ff8fb8':'#ffe3ea';g.beginPath();g.arc(x,y,r,0,7);g.fill();g.fillStyle='#fffaf0';g.beginPath();g.arc(x-r*.2,y-r*.28,r*.62,0,7);g.fill();}
    g.globalAlpha=1;
    const k0=tope?[0,.1,.2,.3,.4,.5,.6,.7,.8,.9,1].find(k=>X(k)>=tope)||1:1,px=tope||largo-8,py=tope?Y(k0):-10;      // donde revienta
    for(let i=0;i<9;i++){const f=quieto?.5:(t*3.2+i/9)%1,a=tope?Math.PI*(.62+i*.095):Math.PI*(1.08+i*.1),v=22+i%3*9;g.globalAlpha=1-f;pinta(g,i%3?'#fff6db':'#ff8fb8',()=>{g.arc(px+Math.cos(a)*v*f,py+Math.sin(a)*v*f+26*f*f,(1-f*.6)*(4+i%3),0,7);},1.6);}
    g.restore();
  }
  // Lo que queda en el piso mientras se rocia: charcos rosados con espuma, dentro del cono.
  function charco(g,largo,ancho,z,t){
    for(let i=0;i<6;i++){const k=.42+i*.105,x=largo*k,y=(i%2?-1:1)*ancho*k*.42,r=(9+i*2.4)*z*(1+.08*Math.sin(t*6+i));g.globalAlpha=.75;g.fillStyle='#e8648f';g.beginPath();g.ellipse(x,y,r*1.5,r*.5,0,0,7);g.fill();g.fillStyle='#fff6db';g.beginPath();g.ellipse(x-r*.2,y-r*.08,r,r*.28,0,0,7);g.fill();}
    g.globalAlpha=1;
  }

  /* ---------- PARRILLA ---------- */
  // El delantal: pechera, tirantes, cintura amarrada, faldon con pliegues, bolsillo y letrero. Origen: el centro de la cintura.
  // `lado` deshace el espejo del texto. `vuelo`: cuanto se va el ruedo hacia atras (negativo) o adelante; cerca de la cintura casi nada.
  function delantal(g,lado,ancho=26,corto=false,vuelo=0){
    const L=ancho,b=corto?22:46,v=vuelo,X=(x,y)=>x+v*Math.max(0,y/b)**1.6;
    for(const s of [-1,1])for(const [w,c] of [[5.4,T],[2.8,'#c22a1c']])traza(g,w,c,()=>{g.moveTo(s*L*.5,-32);g.quadraticCurveTo(s*L*.5,-40,s*L*.36,-47);});      // tirantes al cuello
    const forma=()=>{g.moveTo(-L*.58,-33);g.quadraticCurveTo(0,-28,L*.58,-33);g.quadraticCurveTo(L*.62,-12,L*1.02,-4);g.quadraticCurveTo(L*1.12,b*.45,X(L*1.14,b),b-7);
      for(let i=3;i>=-3;i--){const x=i*L*.33,y=b-(i%2?0:2.4);g.quadraticCurveTo(X(x+L*.17,b),b+.6,X(x,b),y);}
      g.lineTo(X(-L*1.14,b),b-7);g.quadraticCurveTo(-L*1.12,b*.45,-L*1.02,-4);g.quadraticCurveTo(-L*.62,-12,-L*.58,-33);g.closePath();};
    pinta(g,'#fffaf0',forma,2.6);
    g.save();g.beginPath();forma();g.clip();
    g.fillStyle='#ddd2e2';for(const [x,w] of [[-L*.8,L*.16],[-L*.16,L*.12],[L*.46,L*.2]]){g.beginPath();g.moveTo(x,2);g.quadraticCurveTo(X(x-1,b*.5),b*.5,X(x-w*.6,b),b+2);g.lineTo(X(x+w,b),b+2);g.quadraticCurveTo(X(x+w*.5,b*.5),b*.5,x+2.5,2);g.fill();}      // pliegues: nacen en la cintura
    g.fillStyle='#e9e0ec';g.beginPath();g.moveTo(L*.36,-34);g.lineTo(L*1.2,-34);g.lineTo(L*1.2,-4);g.lineTo(L*.5,-4);g.fill();                                        // sombra de la pechera
    g.fillStyle='#c22a1c';g.beginPath();g.moveTo(-L*1.1,-7);g.quadraticCurveTo(0,-2,L*1.1,-7);g.lineTo(L*1.1,-1);g.quadraticCurveTo(0,4,-L*1.1,-1);g.fill();
    g.lineWidth=2.4;g.strokeStyle='#c22a1c';g.beginPath();g.moveTo(X(-L*1.14,b),b-11);g.quadraticCurveTo(X(0,b),b-5,X(L*1.14,b),b-11);g.stroke();
    if(!corto){g.fillStyle='#ffb04a66';g.beginPath();g.ellipse(L*.55,30,4,2.4,.4,0,7);g.fill();g.beginPath();g.ellipse(-L*.62,23,2.6,1.7,0,0,7);g.fill();}        // manchas de grasa: trabaja
    g.restore();
    g.save();g.scale(lado,1);g.textAlign='center';g.fillStyle='#8f1d12';
    g.font='13px Bungee, sans-serif';g.fillText('I',-8,-13,8);
    g.fillStyle='#e0304a';g.beginPath();g.moveTo(5,-10);g.bezierCurveTo(-7,-17,0,-27,5,-20);g.bezierCurveTo(10,-27,17,-17,5,-10);g.fill();
    if(!corto){g.translate(v*lado*.25,0);g.fillStyle='#8f1d12';g.font='9px Bungee, sans-serif';g.fillText('PARRILLERO',0,16,L*1.8);
      g.lineWidth=1.8;g.strokeStyle='#a99db1';g.beginPath();g.moveTo(-L*.42,21);g.lineTo(-L*.38,34);g.lineTo(L*.38,34);g.lineTo(L*.42,21);g.closePath();g.stroke();}
    g.restore();
  }
  // Una longaniza sola, como esta en la parrilla. Origen: el centro.
  function longaniza(g){
    pinta(g,'#b5402a',()=>{g.moveTo(-10,-1);g.quadraticCurveTo(-10,-5,-5,-4.6);g.quadraticCurveTo(0,-3.4,5,-4.6);g.quadraticCurveTo(11,-5,10,0);g.quadraticCurveTo(9,4,4,3.6);g.quadraticCurveTo(0,2.8,-4,3.6);g.quadraticCurveTo(-9,4,-10,-1);},2);
    g.fillStyle='#ef8a68';g.fillRect(-6,-3,8,1.7);g.fillStyle='#6b1f14';for(const x of [-5,0,5])g.fillRect(x,0,1.4,3);
  }
  // Los choripanes de la parrilla: pan abajo y longaniza encima, listos para tomarlos. Origen de cada uno: la reja.
  const REJA=74;
  // El tambor parrillero: medio tambor sobre patas, con ruedas. Origen: el piso, bajo su centro. `n`: choripanes a la vista;
  // `cuece`: 0–1, el que se esta haciendo. `mano`: donde lo toma quien lo lleva (sin mano, la manilla queda en su sitio).
  function tambor(g,n=3,t=0,quieto=false,mano=null,cuece=0){
    for(const [w,c] of [[7,T],[3.6,'#6b7083']])for(const x of [-20,20])traza(g,w,c,()=>{g.moveTo(x*.8,-42);g.lineTo(x*1.05,-9);});
    for(const [w,c] of [[6,T],[2.8,'#565b6b']])traza(g,w,c,()=>{g.moveTo(-19,-22);g.lineTo(19,-22);});
    if(mano)manilla(g,...mano);
    pinta(g,grad(g,0,-66,0,-36,'#ff6a4a','#d93622','#8c1a12'),()=>{g.moveTo(-35,-65);g.lineTo(35,-65);g.quadraticCurveTo(34,-35,0,-34);g.quadraticCurveTo(-34,-35,-35,-65);});
    g.fillStyle='#ffb39c';g.fillRect(-26,-60,21,3);g.fillStyle='#5c0f0a';for(const x of [-14,0,14]){g.beginPath();g.arc(x,-46,2.4,0,7);g.fill();}
    pinta(g,'#26161c',()=>{g.rect(-37,-70,74,6);},2.4);
    g.fillStyle=quieto?'#ff8a2a':['#ff7a1c','#ffa53a','#ff8a2a'][Math.floor(t*6)%3];g.fillRect(-32,-68,64,2.8);                              // brasas
    g.fillStyle='#8d93a3';for(let x=-31;x<=31;x+=6.2)g.fillRect(x-1,-72,2,3.4);
    for(let i=0;i<n;i++){g.save();g.translate(-20+i*20,-REJA);g.scale(.62,.72);choripan(g);g.restore();}
    if(cuece>0&&n<3){g.save();g.translate(-20+n*20,-REJA);g.scale(.8,.8);g.globalAlpha=.35+.65*cuece;longaniza(g);g.restore();}      // se dora: ahi se ve cuanto falta
    for(const x of [-21,21]){pinta(g,'#2a2434',()=>{g.arc(x,-9,9,0,7);},2);g.fillStyle='#a9a2b8';g.beginPath();g.arc(x,-9,3.6,0,7);g.fill();}
    if(quieto)return;
    for(let i=0;i<4;i++){const f=(t*.45+i/4)%1;g.globalAlpha=.42*(1-f);g.fillStyle='#d9d0e2';g.beginPath();g.arc(-14+i*6+Math.sin(t*2+i*2)*5-f*8,-80-f*44,4+f*9,0,7);g.fill();}
    g.globalAlpha=1;
  }
  // El fierro con que se empuja: sale del costado del tambor y termina en el puño (x,y), con su goma.
  function manilla(g,x,y,a=-.6){
    const c=Math.cos(a),n=Math.sin(a),f=()=>{g.moveTo(31,-54);g.bezierCurveTo(31,(y-n*9-54)/2-14,x-c*24,y-n*24,x-c*9,y-n*9);};traza(g,7.6,T,f);traza(g,3.8,'#8d93a3',f);
    for(const [w,k] of [[10.5,T],[6.6,'#a9632b']])traza(g,w,k,()=>{g.moveTo(x-c*11,y-n*11);g.lineTo(x+c*13,y+n*13);});traza(g,1.4,'#d99a5e',()=>{g.moveTo(x-c*10,y-n*10-1.6);g.lineTo(x+c*12,y+n*12-1.6);});
  }

  /* ---------- BAZUCA ---------- */
  // Tubo de cobre al hombro. Origen: el punto que descansa en el hombro; la boca queda en x = 58. `asoma`: si hay empanada lista.
  const BOCA=58,PUNOS=[14,46];
  function tubo(g,asoma=true){
    if(asoma){g.save();g.translate(BOCA+3,0);g.rotate(Math.PI/2);empanada(g,.82);g.restore();}
    const c=grad(g,0,-9,0,9,'#ffd09a','#d98a45','#a85a26','#6e3414');
    pinta(g,c,()=>{g.moveTo(-40,-7);g.lineTo(-54,-12);g.lineTo(-54,12);g.lineTo(-40,7);g.closePath();});                                       // culata abierta
    pinta(g,c,()=>{g.moveTo(-42,-7);g.lineTo(44,-7);g.lineTo(BOCA,-12);g.lineTo(BOCA,12);g.lineTo(44,7);g.lineTo(-42,7);g.closePath();});
    g.fillStyle='#ffe3bf';g.fillRect(-36,-4.6,78,2);
    for(const x of [-34,-6,34]){g.fillStyle='#6e3414';g.fillRect(x,-7,6,14);g.fillStyle='#f3c07e';g.fillRect(x,-7,2,14);}
    g.fillStyle='#e9e4d4';g.fillRect(4,-3,24,7);g.fillStyle='#cf2230';g.fillRect(4,.5,24,3.5);g.fillStyle='#1d3f94';g.fillRect(4,-3,8,3.5);     // calcomania
    pinta(g,'#3a3f4d',()=>{g.rect(40,-12,3,5);},2);                                                                                          // mira: adelante de la cara, nunca encima
    for(const x of [PUNOS[0],PUNOS[1]])pinta(g,'#7a4420',()=>{g.moveTo(x-5,7);g.lineTo(x+5,7);g.lineTo(x+3,24);g.lineTo(x-6,24);g.closePath();},2.4);   // las dos empuñaduras: gatillo y apoyo
  }
  // El disparo: destello en la boca, anillo de humo que avanza y soplo por la culata. `n`: pasos desde el tiro. Origen: el del tubo.
  function fogonazo(g,n,quieto=false){
    const k=n/9;
    if(n<4){const r=quieto?20:[17,27,22,12][n];pinta(g,'#ff8a2a',()=>{for(let i=0;i<14;i++){const a=i*Math.PI/7,q=i%2?r*.5:r*(1+.35*Math.cos(a));g.lineTo(BOCA+9+Math.cos(a)*q,Math.sin(a)*q);}g.closePath();},2.2);g.fillStyle='#fff3b8';g.beginPath();g.ellipse(BOCA+7,0,r*.5,r*.34,0,0,7);g.fill();}
    if(quieto)return;
    g.globalAlpha=.8*(1-k);g.lineWidth=5*(1-k)+1;g.strokeStyle='#efe6f0';g.beginPath();g.ellipse(BOCA+12+n*4,0,4+n*.8,9+n*1.7,0,0,7);g.stroke();
    g.fillStyle='#d9d0e2';for(let i=0;i<4;i++){g.beginPath();g.arc(-58-n*(2.6+i*.9),(i-1.5)*(3+n*.7),4+n*.7,0,7);g.fill();}
    g.globalAlpha=1;
  }
  // La empanada de pino, con su repulgue. Origen: el centro. Mide 34 × 20.
  function empanada(g,k=1){
    if(Patrio.platos){Patrio.plato(g,'empanada',0,-3,.8*k);return;}      // B154: la del ilustrador. Si su hoja no llegó, la de siempre
    g.save();g.scale(k,k);
    pinta(g,grad(g,0,-13,0,8,'#ffd98a','#e8a13e','#b86a1e'),()=>{g.moveTo(-17,5);g.quadraticCurveTo(-16,-14,0,-14);g.quadraticCurveTo(16,-14,17,5);g.quadraticCurveTo(0,10,-17,5);g.closePath();},2.4);
    g.lineWidth=2;g.strokeStyle='#8a4a14';for(let i=-3;i<=3;i++){g.beginPath();g.moveTo(i*4.4,6.5-Math.abs(i)*.5);g.lineTo(i*4.4+2.6,1.6);g.stroke();}
    g.fillStyle='#8a4a14';for(const [x,y] of [[-5,-7],[3,-9],[7,-3]]){g.beginPath();g.arc(x,y,1.3,0,7);g.fill();}
    g.restore();
  }
  // El choripan: marraqueta abierta, longaniza y pebre. Origen: el centro. Mide 36 × 16.
  function choripan(g){
    if(Patrio.platos){Patrio.plato(g,'choripan',0,-2,.98);return;}
    pinta(g,grad(g,0,-2,0,10,'#f0c987','#c98a3c'),()=>{g.ellipse(0,3,17,7,0,0,7);},2.4);
    pinta(g,'#b5402a',()=>{g.ellipse(0,-1,18.5,4.6,0,0,7);},2);g.fillStyle='#e8775a';g.fillRect(-11,-3.4,15,1.8);
    g.fillStyle='#5fae3c';for(const x of [-9,-2,6,11])g.fillRect(x,-1+(x%3?1:-1),3,2.4);
    g.fillStyle='#f7dca6';g.beginPath();g.ellipse(0,6,14,2.6,0,0,7);g.fill();
  }
  // El vaso de terremoto: plastico, pipeño, granadina y la bola de helado de piña. Origen: la base. Mide 34 × 60.
  function vaso(g){
    if(Patrio.platos){Patrio.plato(g,'terremoto',0,-30);return;}
    traza(g,6.4,T,()=>{g.moveTo(4,-34);g.lineTo(13,-60);g.lineTo(20,-62);});traza(g,3.4,'#ff5a7a',()=>{g.moveTo(4,-34);g.lineTo(13,-60);g.lineTo(20,-62);});
    pinta(g,'#fff1c4',()=>{g.arc(-3,-43,11.5,Math.PI*.9,Math.PI*2.1);g.quadraticCurveTo(9,-34,2,-36);g.quadraticCurveTo(-6,-33,-14,-39);},2.6);
    g.fillStyle='#fffdf0';g.beginPath();g.ellipse(-7,-49,4,2.4,-.5,0,7);g.fill();pinta(g,'#e2203f',()=>{g.arc(-1,-55,3.8,0,7);},2);
    const f=()=>{g.moveTo(-16,-38);g.lineTo(16,-38);g.lineTo(11,-1);g.quadraticCurveTo(0,1,-11,-1);g.closePath();};
    pinta(g,grad(g,0,-38,0,0,'#ffe9a0','#f6b73c','#e8743a'),f,2.6);
    g.save();g.beginPath();f();g.clip();
    g.fillStyle='#d8294f';g.beginPath();g.moveTo(-17,-36);for(const [a,b] of [[-10,13],[-4,4],[2,20],[8,6],[16,12]])g.quadraticCurveTo(a-3,-36+b,a,-35);g.lineTo(17,-39);g.lineTo(-17,-39);g.fill();
    g.fillStyle='#fff6db';g.beginPath();g.ellipse(0,-37,17,3,0,0,7);g.fill();g.fillStyle='#ffffff99';g.beginPath();g.moveTo(-12,-32);g.lineTo(-8,-32);g.lineTo(-6,-5);g.lineTo(-9,-5);g.fill();
    g.restore();
    traza(g,1.6,'#ffffffcc',()=>{g.moveTo(-16,-38);g.quadraticCurveTo(0,-34,16,-38);});
  }
  // Lo que deja atras lo que vuela: vapor y chispas del choripan, humo de la empanada. `n`: pasos en el aire; `v`: su velocidad.
  function rastro(g,tipo,n,v){
    for(let i=1;i<=5;i++){if(n<i)break;g.globalAlpha=.5*(1-i/6);g.fillStyle=tipo==='pan'?(i%2?'#ffd79a':'#e8dfee'):'#efe6f0';g.beginPath();g.arc(-i*v*.95-8,Math.sin(n+i*1.7)*3+(tipo==='pan'?0:i*.6),(tipo==='pan'?3.6:5.4)+i*.9*(tipo==='pan'?-.35:1),0,7);g.fill();}
    g.globalAlpha=1;
  }
  // Revienta la empanada: destello, humo, y el pino por el aire —masa, carne, huevo, aceituna— cayendo por su peso. `f`: 0 a 1.
  function estallido(g,f,quieto=false){
    if(!quieto)for(let i=0;i<8;i++){const a=i*Math.PI/4+.3,r=34+f*50;g.globalAlpha=.62*(1-f);g.fillStyle=i%2?'#e6dbe8':'#c9bccb';g.beginPath();g.arc(Math.cos(a)*r,Math.sin(a)*r*.7-f*16,12+f*12,0,7);g.fill();}
    if(f<.4){const r=(quieto?52:40+f*95);g.globalAlpha=Math.min(1,1.5-f*3);pinta(g,'#ff8a2a',()=>{for(let i=0;i<22;i++){const a=i*Math.PI/11+.1,q=i%2?r*.58:r*(1+.16*Math.sin(i*5));g.lineTo(Math.cos(a)*q,Math.sin(a)*q);}g.closePath();},3);g.fillStyle='#ffe27a';g.beginPath();g.arc(0,0,r*.56,0,7);g.fill();g.fillStyle='#fffbe6';g.beginPath();g.arc(0,0,r*.3,0,7);g.fill();}
    if(quieto){g.globalAlpha=1;return;}
    const P=[['#e8a13e',7,4],['#8a4a22',4,3.4],['#fff8e2',5,3.6],['#2c2433',3.4,3.4],['#ffc93a',3,3],['#d98f33',6,4]];
    for(let i=0;i<18;i++){const a=-Math.PI*(.04+.92*((i*.618)%1)),v=60+(i*37)%58,[c,rx,ry]=P[i%6],x=Math.cos(a)*v*f*1.25,y=Math.sin(a)*v*f*1.5+96*f*f;g.globalAlpha=Math.min(1,(1-f)*2.4);g.save();g.translate(x,y);g.rotate(i+f*9);pinta(g,c,()=>{g.ellipse(0,0,rx,ry,0,0,7);},1.7);g.restore();}
    g.globalAlpha=1;
  }
  /* ---------- CODELKO: el casco de minero y sus lingotes ----------
     Vienen pintados en `assets/cobre-02.webp` (arte/maquetas/refuerzos/figuras.py juego): celdas de 156 x 90 a 2,5 puntos por
     unidad: el casco, el casco con la marca invertida y un lingote. `demo.js` deja la hoja en `Armas.cobre`. */
  const hoja={cobre:null,energia:null};
  // B133 · lo que devuelve la vida: el completo de los jefes y la sopaipilla; y la lata de la máquina. Celdas de `assets/energia-02.webp`: [x, y, ancho, alto, borde izquierdo, altura], a 3 px por unidad.
  const COMIDA={completo:[0,0,240,126,-40,30,1.05],sopaipilla:[240,24,132,102,-22,26,1.05],lata:[372,6,84,120,-14,34,1.05]};
  function comida(g,tipo){if(Patrio.platos&&tipo!=='lata'){Patrio.plato(g,tipo,0,2,tipo==='completo'?1.1:.98);return;}const [x,y,w,h,x0,y1,k]=COMIDA[tipo];g.drawImage(hoja.energia,x,y,w,h,x0*k,-y1*k+12,w/3*k,h/3*k);}
  // Origen: el centro del ala. `dir`: hacia donde mira quien lo lleva; si el dibujo esta dado vuelta usa la celda invertida.
  function casco(g,dir=1,k=1){
    if(!hoja.cobre)return;
    g.save();g.scale(k,k);g.drawImage(hoja.cobre,dir<0?156:0,0,155,90,-29,-28,62,36);g.restore();
  }
  // Origen: el centro. Mide 28 de largo.
  function lingote(g,k=1){
    if(!hoja.cobre)return;
    g.save();g.scale(k*.94,k*.94);g.drawImage(hoja.cobre,312,0,80,55,-16,-11,32,22);g.restore();
  }
  // El casco en la vereda: descansa en el suelo, con la lampara encendida y un destello que lo recorre.
  function cascoPiso(g,t=0,quieto=false){
    g.save();g.translate(0,-7);g.rotate(-.06);casco(g,1,1.12);
    const f=quieto?.35:(t*.55)%1.6,b=quieto?1:Math.sin(Math.min(1,f)*Math.PI);
    if(b>.05){g.translate(-22+42*Math.min(1,f),-24);g.fillStyle='#fff6db';for(const [a,r] of [[0,13],[Math.PI/2,13],[Math.PI/4,6],[-Math.PI/4,6]]){g.save();g.rotate(a);g.beginPath();g.moveTo(-r*b,0);g.lineTo(0,-1.7);g.lineTo(r*b,0);g.lineTo(0,1.7);g.fill();g.restore();}}
    g.restore();
  }
  // Los iconos de los equipos son la COMIDA y nada mas: en el piso, y en el tablero. Origen: la base. Miden unas 60 de alto.
  function recogida(g,tipo,t=0,quieto=false){
    if(tipo==='cobre')cascoPiso(g,t,quieto);
    else if(tipo==='terremoto')vaso(g);
    else if(tipo==='parrilla'){for(const [x,y,a] of [[-11,-10,-.18],[12,-9,.16],[0,-24,-.05]]){g.save();g.translate(x,y);g.rotate(a);g.scale(1.12,1.12);choripan(g);g.restore();}}
    else{g.save();g.translate(0,-15);g.rotate(-.12);empanada(g,1.4);g.restore();}
  }
  return {tanque,arnes,correa,mangueraBombero,lanza,UNION,MANGO,ALTO,delantal,tambor,manilla,tubo,fogonazo,chorro,charco,rastro,estallido,empanada,choripan,longaniza,vaso,casco,lingote,recogida,comida,set energia(i){hoja.energia=i;},get energia(){return hoja.energia;},set cobre(i){hoja.cobre=i;},get cobre(){return hoja.cobre;},BOCA,PUNOS,PICO,REJA};
})();
