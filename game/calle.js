// 18Z · La Alameda hecha un caos (B141): la micro destrozada, autos quemándose, barricadas, humo, vidrios y papeles.
//
// ES SOLO FONDO: nada de esto choca, estorba, se guarda ni cuenta para la pelea. Va detrás de la franja donde se pelea (381 a 467) y lo que hay en el
// suelo es plano y opaco, para que no se confunda con lo que se recoge. Se mueve por pasos: la pausa lo congela. El fuego cambia de forma, no de
// brillo —nada parpadea—, y con movimiento reducido queda quieto. La micro y los autos salen de `python3 arte/maquetas/alameda/caos.py`; es arte
// provisional: lo reemplazan las piezas `alameda/caos-…` del encargo nº 5.
const Calle=(()=>{
  const PIEZAS={micro:[0,0,416,208],auto:[420,0,232,92],quemado:[656,0,213,84]};
  const PIE=399,TINTA='#160d1b';
  // [x del mundo, pieza, espejo, fuegos [dx, dy, tamaño], humo [dx, dy, tamaño]]. Las barricadas se dibujan aquí mismo.
  const COSAS=[
    [716,'barricada',0,[[4,-26,30]],[4,-60,24]],
    [1512,'quemado',0,[[-50,-46,30]],[-50,-84,28]],
    [2010,'auto',1,[[4,-56,38],[-62,-48,20]],[6,-96,36]],
    [2580,'barricada',1,[[0,-26,38]],[0,-70,28]],
    [3560,'micro',0,[[-172,-96,52],[-112,-104,28],[-190,-30,34],[-138,-176,40]],[-160,-200,50]],
    [4770,'quemado',1,[[50,-46,34]],[48,-86,30]],
    [5340,'barricada',0,[[-6,-26,36]],[-6,-66,28]],
    [5700,'auto',0,[[-14,-56,44],[64,-40,22],[-84,-34,18]],[-8,-100,42]],
    [6330,'quemado',1,[[50,-44,40],[-20,-56,24]],[48,-88,40]],
    [6640,'barricada',1,[[2,-26,42]],[2,-70,32]],
    [7236,'auto',1,[[10,-56,40]],[8,-98,38]],
    [7930,'barricada',0,[[0,-26,40]],[0,-68,34]]
  ];
  const TECHO=PIE-196;                            // por donde se camina arriba de la micro
  const h=n=>{const s=Math.sin(n*127.1+31.7)*43758.5453;return s-Math.floor(s);};
  function lengua(ctx,w,alto,k,cuadro,n){         // una silueta de fuego: lenguas disparejas arriba y panza redonda abajo
    ctx.beginPath();ctx.moveTo(-w/2,-alto*.1);
    for(let i=0;i<n;i++){
      const a=-w/2+w*i/n,b=a+w/n,c=1-Math.abs((i+.5)/n*2-1),v=h(cuadro*.91+i*13+k*5),m=(a+b)/2+(h(cuadro*7+i*3+k)-.35)*w/n*.9,t=alto*(.34+.5*c+.34*v*(.4+c));
      ctx.bezierCurveTo(a-w*.02,-t*.5,m-w/n*.32,-t*.62,m,-t);ctx.bezierCurveTo(m+w/n*.1,-t*.6,b+w*.03,-t*.45,b,-alto*(i<n-1?.16+.12*c:.1));
    }
    ctx.bezierCurveTo(w*.56,alto*.1,w*.2,alto*.13,0,alto*.13);ctx.bezierCurveTo(-w*.2,alto*.13,-w*.56,alto*.1,-w/2,-alto*.1);ctx.closePath();
  }
  function llamas(ctx,x,y,t,cuadro){
    ctx.save();ctx.translate(x,y);ctx.lineJoin='round';
    for(const [k,ka,col] of [[1,1,'#c93a1a'],[.8,.78,'#f2701d'],[.58,.55,'#ffb13a'],[.32,.32,'#ffe68c']]){
      lengua(ctx,t*1.5*k,t*1.5*ka,k,cuadro,k>.6?6:k>.4?4:3);
      if(k===1){ctx.strokeStyle='#2a1016';ctx.lineWidth=3.5;ctx.stroke();}
      ctx.fillStyle=col;ctx.fill();
    }
    ctx.restore();
  }
  let bocanada=null;                              // una bocanada de humo, dibujada una sola vez
  function humo(ctx,x,y,t,paso,semilla){
    if(!bocanada){
      bocanada=document.createElement('canvas');bocanada.width=bocanada.height=96;const g=bocanada.getContext('2d');
      for(let i=0;i<7;i++){const a=i*.9,q=g.createRadialGradient(48+Math.cos(a)*15,48+Math.sin(a)*15,3,48+Math.cos(a)*15,48+Math.sin(a)*15,30);q.addColorStop(0,'#160c1d66');q.addColorStop(.7,'#1d102640');q.addColorStop(1,'#1d102600');g.fillStyle=q;g.fillRect(0,0,96,96);}
    }
    ctx.save();
    for(let i=0;i<13;i++){
      const u=(paso/330+i/13+semilla)%1,r=t*(.6+2.1*u),lado=Math.sin(u*7+i*1.7+semilla*9)*t*(.25+.7*u);
      ctx.globalAlpha=.85*Math.min(1,u*9)*(1-u)**.8;
      ctx.drawImage(bocanada,x-u*u*t*3+lado-r,y-u*(y+50)-r,2*r,2*r);
    }
    ctx.restore();
  }
  function rueda(ctx,x,y,r){ctx.fillStyle=TINTA;ctx.beginPath();ctx.ellipse(x,y,r+3,r*.62+3,0,0,7);ctx.fill();ctx.fillStyle='#3b3040';ctx.beginPath();ctx.ellipse(x,y,r,r*.62,0,0,7);ctx.fill();ctx.fillStyle=TINTA;ctx.beginPath();ctx.ellipse(x,y,r*.5,r*.29,0,0,7);ctx.fill();ctx.strokeStyle='#6d5a70';ctx.lineWidth=2;ctx.beginPath();ctx.ellipse(x,y-1,r*.82,r*.48,0,Math.PI*1.1,Math.PI*1.8);ctx.stroke();}
  function tabla(ctx,x,y,l,a,g,c){ctx.save();ctx.translate(x,y);ctx.rotate(g);ctx.fillStyle=TINTA;ctx.fillRect(-l/2-3,-a/2-3,l+6,a+6);ctx.fillStyle=c;ctx.fillRect(-l/2,-a/2,l,a);ctx.fillStyle='#ffffff2e';ctx.fillRect(-l/2,-a/2,l,3);ctx.restore();}
  function barricada(ctx){
    tabla(ctx,-30,-26,92,10,-.5,'#6e4a33');tabla(ctx,34,-24,96,10,.42,'#7d5638');
    tabla(ctx,2,-30,120,11,-.06,'#c9b9a5');ctx.fillStyle='#a8352c';for(let i=-2;i<3;i++){ctx.beginPath();ctx.moveTo(i*24-8,-25);ctx.lineTo(i*24,-35);ctx.lineTo(i*24+10,-36);ctx.lineTo(i*24+2,-25);ctx.fill();}      // una valla de obra
    for(const [x,y,r] of [[-40,-9,22],[42,-8,21],[0,-10,23],[-20,-26,20],[22,-25,19]])rueda(ctx,x,y,r);
  }
  // Cuánto hay de todo, según el tramo: en La Moneda recién empieza; en la plaza ya no queda nada en su lugar.
  const cuanto=x=>Math.max(.35,Math.min(1,.35+x/5600*.65));
  function fondo(ctx,r,hoja){                     // detrás del velo del atardecer: lo que hay parado en la calle
    const cam=Math.round(r.cam);
    for(const [mx,que,al] of COSAS){
      const x=mx-cam;if(x<-330||x>1290)continue;
      ctx.save();ctx.translate(x,PIE);
      ctx.fillStyle='#120c1e8c';ctx.beginPath();ctx.ellipse(que==='micro'?-10:0,0,que==='micro'?198:que==='barricada'?78:122,que==='micro'?13:9,0,0,7);ctx.fill();
      if(al)ctx.scale(-1,1);
      if(que==='barricada')barricada(ctx);
      else if(hoja){const [sx,sy,w,al2]=PIEZAS[que];ctx.drawImage(hoja,sx,sy,w,al2,-Math.round(w/2),-al2+3,w,al2);}
      ctx.restore();
    }
  }
  function suelo(ctx,r){                          // vidrios, piedras y panfletos: planos, sin contorno claro
    const cam=r.cam;
    for(let n=Math.floor((cam-40)/62);n*62<cam+1000;n++){
      if(n<2||h(n)>cuanto(n*62)*.92)continue;
      const x=Math.round(n*62+h(n+.3)*50-cam),y=Math.round(404+h(n+.6)*118),q=Math.floor(h(n+.9)*4);
      ctx.save();ctx.translate(x,y);
      if(q===0){ctx.fillStyle='#d9c9b270';for(const [a,b,g] of [[-9,0,.3],[8,3,-.5]]){ctx.save();ctx.translate(a,b);ctx.rotate(g);ctx.transform(1,0,-.5,1,0,0);ctx.fillRect(-8,-3,16,6);ctx.fillStyle='#5b434f80';ctx.fillRect(-5,-1,10,1.5);ctx.restore();ctx.fillStyle='#d9c9b270';}}
      else if(q===1){ctx.fillStyle='#9fd3e066';for(let i=0;i<6;i++){const a=(h(n+i)-.5)*44,b=(h(n+i+.5)-.5)*12;ctx.beginPath();ctx.moveTo(a-4,b);ctx.lineTo(a+1,b-3);ctx.lineTo(a+5,b+2);ctx.fill();}}
      else for(let i=0;i<4;i++){const a=(h(n+i*.7)-.5)*46,b=(h(n+i*.7+.4)-.5)*12,s=3+h(n+i)*4;ctx.fillStyle='#150d1a90';ctx.beginPath();ctx.ellipse(a,b+2,s+2,s*.6+1,0,0,7);ctx.fill();ctx.fillStyle='#6b5163b0';ctx.beginPath();ctx.ellipse(a,b,s,s*.6,0,0,7);ctx.fill();}
      ctx.restore();
    }
  }
  function fuego(ctx,r){                          // encima del velo: la luz sale de aquí
    const cam=Math.round(r.cam),quieto=!!r.reducido,paso=quieto?0:r.paso||0,k=cuanto(cam+480);
    const g=ctx.createLinearGradient(0,170,0,398);g.addColorStop(0,'#ff6a1f00');g.addColorStop(1,'#ff6a1f'+Math.round(34*k).toString(16).padStart(2,'0'));ctx.fillStyle=g;ctx.fillRect(0,170,960,228);
    COSAS.forEach(([mx,que,al,fuegos,hu],i)=>{
      const x=mx-cam,l=al?-1:1;if(x<-330||x>1290)return;
      humo(ctx,x+hu[0]*l,PIE+hu[1],hu[2],paso,h(i));
      fuegos.forEach(([dx,dy,t],j)=>{
        const fx=x+dx*l,fy=PIE+dy,q=ctx.createRadialGradient(fx,fy-t*.4,2,fx,fy-t*.4,t*2.3);q.addColorStop(0,'#ffb04a52');q.addColorStop(1,'#ff7a1f00');ctx.fillStyle=q;ctx.fillRect(fx-t*2.3,fy-t*2.7,t*4.6,t*4.6);
        llamas(ctx,fx,fy,t,Math.floor(paso/6)+i*31+j*17);
      });
    });
    if(quieto)return;
    ctx.save();                                   // pavesas y papeles que se lleva el viento, siempre por detrás de quienes pelean
    for(let i=0;i<Math.round(22*k);i++){const u=(paso/(240+h(i)*220)+h(i+.4))%1;ctx.globalAlpha=.85*Math.sin(Math.PI*u);ctx.fillStyle=i%3?'#ff9a3c':'#ffd27a';const s=1.6+h(i+.7)*1.8;ctx.fillRect(((h(i+.2)*1100-cam*.6-u*150)%1100+1100)%1100-60,392-u*(150+h(i+.9)*200),s,s);}
    for(let i=0;i<Math.round(9*k);i++){const v=1.1+h(i+5)*1.5,x=((h(i+6)*1200-cam-paso*v)%1200+1200)%1200-110,y=206+h(i+7)*150+Math.sin(paso*.031+i*2)*26,g=paso*.05*(i%2?1:-1)+i;
      ctx.globalAlpha=.8;ctx.save();ctx.translate(x,y);ctx.rotate(g);ctx.scale(1,.35+.65*Math.abs(Math.sin(paso*.07+i)));ctx.fillStyle='#1a101e90';ctx.fillRect(-8,-5.5,16,11);ctx.fillStyle='#e6d7bd';ctx.fillRect(-7,-4.5,14,9);ctx.restore();}
    ctx.restore();
  }
  return {fondo,suelo,fuego,cuanto,COSAS,PIEZAS,TECHO,PIE};
})();
