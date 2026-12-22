// 18Z · Armas: SOLO el dibujo de los tres equipos de las ramadas (terremoto, parrilla, bazuca) y de lo que lanzan.
//
// Los numeros del juego viven en `equipo.js`; aqui no hay reglas. Cada funcion dibuja en unidades de la arena (un luchador mide
// 177), mirando a la derecha y con el origen donde se dice. Quien llama ya traslado, escalo y giro. Los puntos del cuerpo
// donde se cuelga cada cosa los mide `demo.js` sobre los dibujos (`anclas`): aqui no se nombra a ningun luchador.
const Armas=(()=>{
  const T='#170d14';
  const traza=(g,w,col,f)=>{g.beginPath();f();g.lineJoin=g.lineCap='round';g.lineWidth=w;g.strokeStyle=col;g.stroke();};
  const pinta=(g,col,f,borde=3)=>{g.beginPath();f();if(borde){g.lineJoin='round';g.lineWidth=borde*2;g.strokeStyle=T;g.stroke();}g.fillStyle=col;g.fill();};
  const grad=(g,x0,y0,x1,y1,...c)=>{const q=g.createLinearGradient(x0,y0,x1,y1);c.forEach((k,i)=>q.addColorStop(i/(c.length-1),k));return q;};

  /* ---------- TERREMOTO: una garrafa de pipeño a la espalda, con su bola de helado de piña y la granadina corriendo ----------
     Origen: el centro de la garrafa. Mide 46 × 92. */
  function garrafa(g,llena=1){
    pinta(g,'#f5d9a0',()=>{g.moveTo(-9,-30);g.lineTo(-9,-38);g.lineTo(9,-38);g.lineTo(9,-30);});                                           // cuello
    pinta(g,'#fff1c4',()=>{g.arc(-1,-46,12,Math.PI*.95,Math.PI*2.05);g.quadraticCurveTo(12,-37,6,-38);g.quadraticCurveTo(1,-34,-4,-38);g.quadraticCurveTo(-12,-36,-13,-44);});      // helado
    g.fillStyle='#fffdf0';g.beginPath();g.ellipse(-5,-52,4,2.6,-.5,0,7);g.fill();
    traza(g,7,T,()=>{g.moveTo(5,-52);g.lineTo(13,-70);});traza(g,3.6,'#ff5a7a',()=>{g.moveTo(5,-52);g.lineTo(13,-70);});                     // bombilla
    pinta(g,'#e2203f',()=>{g.arc(-3,-59,4.4,0,7);},2);                                                                                      // guinda
    pinta(g,'#dff0e2',()=>{g.moveTo(-9,-31);g.quadraticCurveTo(-24,-24,-23,-4);g.lineTo(-22,18);g.quadraticCurveTo(-20,32,0,32);g.quadraticCurveTo(20,32,22,18);g.lineTo(23,-4);g.quadraticCurveTo(24,-24,9,-31);g.closePath();});
    g.save();g.beginPath();g.moveTo(-9,-31);g.quadraticCurveTo(-24,-24,-23,-4);g.lineTo(-22,18);g.quadraticCurveTo(-20,32,0,32);g.quadraticCurveTo(20,32,22,18);g.lineTo(23,-4);g.quadraticCurveTo(24,-24,9,-31);g.clip();
    const y=30-50*llena;g.fillStyle=grad(g,0,y,0,32,'#ffe9a0','#f6b73c','#e8743a');g.fillRect(-26,y,52,70);                                   // lo que queda
    g.fillStyle='#fff6db';g.beginPath();g.ellipse(0,y,24,4,0,0,7);g.fill();
    g.fillStyle='#d8294f';g.beginPath();g.moveTo(-24,y+3);for(const [a,b] of [[-16,20],[-8,8],[0,26],[9,10],[16,18],[24,5]])g.quadraticCurveTo(a-4,y+b,a,y+4);g.lineTo(24,y-2);g.lineTo(-24,y-2);g.fill();   // granadina
    g.fillStyle='#ffffff90';g.fillRect(-17,-20,5,34);
    g.restore();
    pinta(g,grad(g,-22,0,22,0,'#c98a3c','#a3672a','#7c4a1c'),()=>{g.moveTo(-23,9);g.lineTo(23,9);g.lineTo(20,27);g.quadraticCurveTo(16,35,0,35);g.quadraticCurveTo(-16,35,-20,27);g.closePath();});       // canasto
    g.lineWidth=1.8;g.strokeStyle='#5b3412';for(let i=-18;i<=18;i+=6){g.beginPath();g.moveTo(i,10);g.lineTo(i*.86,33);g.stroke();}
    g.strokeStyle='#e3b26a';for(const q of [15,21,27]){g.beginPath();g.moveTo(-21,q);g.lineTo(21,q);g.stroke();}
  }
  // Las correas, que se ven POR ENCIMA de la ropa. Origen: el hombro de atras.
  function correa(g){
    for(const [w,c] of [[7.5,T],[4,'#8a4a22'],[1.2,'#d9a05e']])traza(g,w,c,()=>{g.moveTo(-6,-6);g.quadraticCurveTo(7,4,1,27);});
  }
  // La manguera, de la garrafa a la mano. `largo` cuelga; la pistola queda en (x1,y1).
  function manguera(g,x0,y0,x1,y1,cuelga){
    const f=()=>{g.moveTo(x0,y0);g.bezierCurveTo(x0+16,y0+cuelga,x1-26,y1+cuelga,x1-9,y1+5);};
    traza(g,9,T,f);traza(g,5.4,'#ff8fb8',f);traza(g,1.6,'#ffd3e4',f);
  }
  function pistola(g){                                              // la mano la toma en (0,0)
    pinta(g,'#3a3f4d',()=>{g.moveTo(-6,-2);g.lineTo(5,-2);g.lineTo(3,13);g.lineTo(-6,13);g.closePath();},2.4);
    pinta(g,grad(g,0,-9,0,2,'#ffe7a0','#d9992f','#8f5a14'),()=>{g.moveTo(-9,-8);g.lineTo(14,-8);g.lineTo(17,-11);g.lineTo(24,-11);g.lineTo(24,4);g.lineTo(17,4);g.lineTo(14,1);g.lineTo(-9,1);g.closePath();},2.4);
  }

  /* ---------- PARRILLA ---------- */
  // El delantal: pechera, faldon, bolsillo y letrero. Origen: el centro de la cintura. `lado` deshace el espejo del texto.
  function delantal(g,lado,ancho=26,corto=false){
    const L=ancho,b=corto?22:46;
    for(const s of [-1,1])traza(g,3.4,'#8f1d12',()=>{g.moveTo(s*L*.52,-31);g.lineTo(s*L*.36,-54);});                                          // tiras al cuello
    pinta(g,'#fffaf0',()=>{g.moveTo(-L*.6,-32);g.quadraticCurveTo(0,-27,L*.6,-32);g.quadraticCurveTo(L*.66,-10,L,-3);g.lineTo(L*1.12,b-8);g.quadraticCurveTo(L*.9,b,0,b);g.quadraticCurveTo(-L*.9,b,-L*1.12,b-8);g.lineTo(-L,-3);g.quadraticCurveTo(-L*.66,-10,-L*.6,-32);g.closePath();},2.4);
    g.fillStyle='#e3dbe9';g.beginPath();g.moveTo(L*.5,0);g.lineTo(L*1.1,0);g.lineTo(L*1.1,b);g.lineTo(L*.62,b);g.fill();
    g.fillStyle='#c22a1c';g.fillRect(-L*1.05,-5,L*2.1,5);
    g.save();g.scale(lado,1);g.textAlign='center';g.fillStyle='#8f1d12';
    g.font='12px Bungee, sans-serif';g.fillText('I',-9,-13,8);
    g.fillStyle='#e0304a';g.beginPath();g.moveTo(5,-10);g.bezierCurveTo(-7,-17,0,-27,5,-20);g.bezierCurveTo(10,-27,17,-17,5,-10);g.fill();
    if(!corto){g.fillStyle='#8f1d12';g.font='8px Bungee, sans-serif';g.fillText('PARRILLERO',0,14,L*1.85);
      g.lineWidth=1.8;g.strokeStyle='#b9aebf';g.strokeRect(-L*.45,20,L*.9,15);}
    g.restore();
  }
  // El tambor parrillero, con ruedas y manilla. Origen: el piso, bajo su centro. `n` choripanes a la vista. Mide 76 × 64.
  function tambor(g,n=3,t=0,quieto=false){
    for(const x of [-19,19])traza(g,7,T,()=>{g.moveTo(x*.8,-24);g.lineTo(x,-10);});for(const x of [-19,19])traza(g,3.4,'#6b7083',()=>{g.moveTo(x*.8,-24);g.lineTo(x,-10);});
    traza(g,7,T,()=>{g.moveTo(30,-40);g.quadraticCurveTo(44,-44,47,-56);});traza(g,3.6,'#a9632b',()=>{g.moveTo(30,-40);g.quadraticCurveTo(44,-44,47,-56);});      // manilla
    pinta(g,grad(g,0,-46,0,-18,'#ff6a4a','#d93622','#8c1a12'),()=>{g.moveTo(-34,-46);g.lineTo(34,-46);g.quadraticCurveTo(33,-18,0,-17);g.quadraticCurveTo(-33,-18,-34,-46);});
    g.fillStyle='#ffb39c';g.fillRect(-25,-41,20,3);g.fillStyle='#5c0f0a';for(const x of [-14,0,14]){g.beginPath();g.arc(x,-27,2.4,0,7);g.fill();}
    pinta(g,'#26161c',()=>{g.rect(-36,-51,72,6);},2.4);
    g.fillStyle=quieto?'#ff8a2a':['#ff7a1c','#ffa53a','#ff8a2a'][Math.floor(t*6)%3];g.fillRect(-31,-49,62,2.6);                              // brasas
    g.fillStyle='#8d93a3';for(let x=-30;x<=30;x+=6)g.fillRect(x-1,-53,2,3);
    for(let i=0;i<n;i++){const x=-20+i*20;pinta(g,'#b5402a',()=>{g.ellipse(x,-55,9,4.2,0,0,7);},2);g.fillStyle='#e8775a';g.fillRect(x-5,-57.4,7,1.8);}
    for(const x of [-19,19]){pinta(g,'#2a2434',()=>{g.arc(x,-9,9,0,7);},2);g.fillStyle='#a9a2b8';g.beginPath();g.arc(x,-9,3.4,0,7);g.fill();}
    if(quieto)return;
    for(let i=0;i<4;i++){const f=(t*.45+i/4)%1;g.globalAlpha=.42*(1-f);g.fillStyle='#d9d0e2';g.beginPath();g.arc(-8+i*6+Math.sin(t*2+i*2)*5,-60-f*46,4+f*9,0,7);g.fill();}
    g.globalAlpha=1;
  }

  /* ---------- BAZUCA ---------- */
  // Tubo de cobre al hombro. Origen: el punto que descansa en el hombro; la boca queda en x = 58. `asoma`: si hay empanada lista.
  const BOCA=58;
  function tubo(g,asoma=true){
    if(asoma){g.save();g.translate(BOCA+3,0);g.rotate(Math.PI/2);empanada(g,.82);g.restore();}
    const c=grad(g,0,-9,0,9,'#ffd09a','#d98a45','#a85a26','#6e3414');
    pinta(g,c,()=>{g.moveTo(-40,-7);g.lineTo(-54,-12);g.lineTo(-54,12);g.lineTo(-40,7);g.closePath();});                                       // culata abierta
    pinta(g,c,()=>{g.moveTo(-42,-7);g.lineTo(44,-7);g.lineTo(BOCA,-12);g.lineTo(BOCA,12);g.lineTo(44,7);g.lineTo(-42,7);g.closePath();});
    g.fillStyle='#ffe3bf';g.fillRect(-36,-4.6,78,2);
    for(const x of [-34,-6,34]){g.fillStyle='#6e3414';g.fillRect(x,-7,6,14);g.fillStyle='#f3c07e';g.fillRect(x,-7,2,14);}
    g.fillStyle='#e9e4d4';g.fillRect(4,-3,24,7);g.fillStyle='#cf2230';g.fillRect(4,.5,24,3.5);g.fillStyle='#1d3f94';g.fillRect(4,-3,8,3.5);     // calcomania
    pinta(g,'#3a3f4d',()=>{g.rect(15,-15,4,8);g.rect(12,-19,10,5);},2);                                                                       // mira
    pinta(g,'#7a4420',()=>{g.moveTo(24,7);g.lineTo(33,7);g.lineTo(30,20);g.lineTo(23,20);g.closePath();},2.4);                                 // empuñadura
  }
  // La empanada de pino, con su repulgue. Origen: el centro. Mide 34 × 20.
  function empanada(g,k=1){
    g.save();g.scale(k,k);
    pinta(g,grad(g,0,-13,0,8,'#ffd98a','#e8a13e','#b86a1e'),()=>{g.moveTo(-17,5);g.quadraticCurveTo(-16,-14,0,-14);g.quadraticCurveTo(16,-14,17,5);g.quadraticCurveTo(0,10,-17,5);},2.4);
    g.lineWidth=2;g.strokeStyle='#8a4a14';for(let i=-3;i<=3;i++){g.beginPath();g.moveTo(i*4.4,6.5-Math.abs(i)*.5);g.lineTo(i*4.4+2.6,1.6);g.stroke();}
    g.fillStyle='#8a4a14';for(const [x,y] of [[-5,-7],[3,-9],[7,-3]]){g.beginPath();g.arc(x,y,1.3,0,7);g.fill();}
    g.restore();
  }
  // El choripan: marraqueta abierta, longaniza y pebre. Origen: el centro. Mide 36 × 16.
  function choripan(g){
    pinta(g,grad(g,0,-2,0,10,'#f0c987','#c98a3c'),()=>{g.ellipse(0,3,17,7,0,0,7);},2.4);
    pinta(g,'#b5402a',()=>{g.ellipse(0,-1,18.5,4.6,0,0,7);},2);g.fillStyle='#e8775a';g.fillRect(-11,-3.4,15,1.8);
    g.fillStyle='#5fae3c';for(const x of [-9,-2,6,11])g.fillRect(x,-1+(x%3?1:-1),3,2.4);
    g.fillStyle='#f7dca6';g.beginPath();g.ellipse(0,6,14,2.6,0,0,7);g.fill();
  }
  // Lo mismo, en el piso, para recogerlo. Origen: el piso.
  function recogida(g,tipo){
    if(tipo==='terremoto'){g.translate(0,-28);g.scale(.72,.72);garrafa(g);}
    else if(tipo==='parrilla'){g.scale(.78,.78);tambor(g,3,0,true);}
    else{g.translate(-3,-20);g.rotate(-.2);g.scale(.78,.78);tubo(g);}
  }
  return {garrafa,correa,manguera,pistola,delantal,tambor,tubo,empanada,choripan,recogida,BOCA};
})();
