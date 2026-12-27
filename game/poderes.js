// 18Z · Lo que lanzan La Tía Evelyn, El Boris y Tatán (B144). Solo DIBUJO: daño, alcance y tiempos viven en `powers`, en demo.js, y son los de siempre.
//
//   barrido   «Madejazo»: tres madejas ruedan por el suelo y dejan su hebra; quien cae queda enredado
//   portazo   «Italiano»: un churrasco con palta, tomate y mayo que revienta en la cara del primero
//   destello  «Lluvia de billetes»: dos tandas de fajos que se abren alrededor
// PROVISIONAL: assets/poderes-01.webp y T los escribe `python3 arte/maquetas/poderes/objetos.py juego`; los reemplaza la fase 6 del encargo nº 5.
// Cada recorte es [x, y, ancho, alto, x0, y0]: x0 e y0, en unidades del juego desde el centro. No editar a mano entre las marcas.
const Poderes=(()=>{
  /*objetos*/const T={madeja0:[[0,0,78,78,-17.6,-17.6],[80,0,78,78,-17.6,-17.6],[160,0,78,78,-17.6,-17.6],[240,0,78,78,-17.6,-17.6],[320,0,78,78,-17.6,-17.6],[400,0,78,78,-17.6,-17.6],[480,0,78,78,-17.6,-17.6],[560,0,78,78,-17.6,-17.6]],madeja1:[[640,0,78,78,-17.6,-17.6],[720,0,78,78,-17.6,-17.6],[800,0,78,78,-17.6,-17.6],[880,0,78,78,-17.6,-17.6],[0,80,78,78,-17.6,-17.6],[80,80,78,78,-17.6,-17.6],[160,80,78,78,-17.6,-17.6],[240,80,78,78,-17.6,-17.6]],madeja2:[[320,80,78,78,-17.6,-17.6],[400,80,78,78,-17.6,-17.6],[480,80,78,78,-17.6,-17.6],[560,80,78,78,-17.6,-17.6],[640,80,78,78,-17.6,-17.6],[720,80,78,78,-17.6,-17.6],[800,80,78,78,-17.6,-17.6],[880,80,78,78,-17.6,-17.6]],churrasco:[[0,160,132,71,-29.6,-16.9],[134,160,104,108,-22.8,-25.1],[240,160,74,130,-16.0,-29.6],[316,160,113,109,-25.1,-23.7],[431,160,132,70,-30.5,-15.1],[565,160,101,107,-23.3,-24.2],[668,160,74,130,-17.8,-29.6],[744,160,117,106,-27.4,-24.2]],fajo0:[[863,160,89,49,-20.2,-11.1],[0,292,59,67,-13.4,-15.2],[61,292,89,67,-20.2,-15.2],[152,292,59,49,-13.4,-11.1],[213,292,83,87,-18.8,-19.7],[298,292,57,87,-12.9,-19.7]],fajo1:[[357,292,89,49,-20.2,-11.1],[448,292,59,67,-13.4,-15.2],[509,292,89,67,-20.2,-15.2],[600,292,59,49,-13.4,-11.1],[661,292,83,87,-18.8,-19.7],[746,292,57,87,-12.9,-19.7]],billete0:[[805,292,69,42,-14.5,-9.9],[876,292,68,39,-14.0,-7.6],[0,381,66,73,-15.4,-17.2],[68,381,30,55,-5.8,-12.6],[100,381,75,57,-17.2,-12.2]],billete1:[[177,381,69,42,-14.5,-9.9],[248,381,68,39,-14.0,-7.6],[318,381,66,73,-15.4,-17.2],[386,381,30,55,-5.8,-12.6],[418,381,75,57,-17.2,-12.2]],suelto:[[495,381,109,67,-24.6,-13.7],[606,381,110,55,-25.1,-14.2],[718,381,49,45,-11.0,-10.1],[769,381,52,46,-11.9,-10.1],[823,381,54,44,-12.4,-10.5]]};/*fin*/
  const DENS=2.2,VIDA={barrido:46,portazo:44,destello:56},QUIEN={tiaevelyn:'barrido',elboris:'portazo',tatan:'destello'};      // cuánto dura el DIBUJO, en pasos
  let hoja=null;
  const LANA=['#a3a0ff','#f585c4','#74d8dd'],TINTA='#140d1c';
  function pinta(ctx,serie,i,x,y,k=1,a=0){
    const l=T[serie];if(!l||!hoja)return;const q=l[(i%l.length+l.length)%l.length];ctx.save();ctx.translate(x,y);if(a)ctx.rotate(a);ctx.drawImage(hoja,q[0],q[1],q[2],q[3],q[4]*k,q[5]*k,q[2]/DENS*k,q[3]/DENS*k);ctx.restore();
  }
  const sale=t=>1-(1-Math.max(0,Math.min(1,t)))**2,apaga=(c,n)=>Math.max(0,Math.min(1,(VIDA[c.type]-c.age)/n));
  const azar=n=>{const s=Math.sin(n*127.1+31.7)*43758.5453;return s-Math.floor(s);};      // siempre el mismo para el mismo número: nada tiembla entre cuadros

  /* ---------- La Tía Evelyn ----------
     El daño llega de una vez en el paso 0: las madejas cruzan en cinco pasos, antes de que el zombi termine de caer. */
  const PISTAS=[[-27,34,1],[4,16,0],[31,44,2]];      // [profundidad, cuánto antes del alcance se frena, color]
  function rueda(c,spec,[y,antes],quieto){
    const fin=spec.reach-antes-20,u=quieto?1:sale((c.age+1)/5),cola=quieto?14:14*(1-Math.exp(-Math.max(0,c.age-4)/7)),x=46+(fin-46)*u+cola;
    return {x,y,gira:Math.round((x-46)/17),salta:quieto||c.age>14?0:Math.abs(Math.sin(c.age*.62))*9*(1-c.age/15)};      // 17 unidades son 45 grados de una madeja de 21
  }
  function hebra(ctx,x0,x1,y,col,k){
    const p=new Path2D();p.moveTo(x0,y);const n=26;
    for(let i=1;i<=n;i++){const s=i/n,x=x0+(x1-x0)*s,e=Math.sin(s*Math.PI);p.lineTo(x+Math.sin(s*21+k*2)*7*e,y+Math.sin(s*15+k)*6*e);}
    ctx.lineCap=ctx.lineJoin='round';for(const [w,c] of [[6.4,TINTA],[3.4,col]]){ctx.lineWidth=w;ctx.strokeStyle=c;ctx.stroke(p);}
  }
  function madejazo(ctx,c,spec,delante,quieto){
    ctx.globalAlpha=apaga(c,10);
    PISTAS.forEach((q,k)=>{
      const b=rueda(c,spec,q,quieto);
      if(!delante)hebra(ctx,30,b.x-4,q[0]+2,LANA[q[2]],k);
      if(delante!==(q[0]>0))return;
      ctx.fillStyle='#120c1e80';ctx.beginPath();ctx.ellipse(b.x,b.y+1,21,5.5,0,0,7);ctx.fill();pinta(ctx,'madeja'+q[2],b.gira,b.x,b.y-20-b.salta,1.32);
    });
  }
  // Sobre el zombi que cayó: vueltas de lana que lo amarran. Se dibuja en el lienzo del cuerpo, así que se tiende con él. `k`: 1 apretado, 0 suelto.
  function enredo(ctx,h,k,n){
    ctx.save();ctx.lineCap='round';ctx.globalAlpha*=Math.min(1,k*3);
    for(let i=0;i<8;i++){                          // cruzadas como en un ovillo, y del ancho del cuerpo
      const y=-h*(.30+i*.066),rx=h*(.118+.026*Math.sin(i*1.9+n))*(1+.45*(1-k)),a=(i%2?.34:-.3)+.1*Math.sin(i*2.3+n);
      for(const [w,c] of [[6,TINTA],[3.4,LANA[(i*2+n)%3]]]){ctx.lineWidth=w;ctx.strokeStyle=c;ctx.beginPath();ctx.ellipse(-h*.015,y,rx,h*.05,a,.12,Math.PI-.12);ctx.stroke();}
    }
    for(const [w,c] of [[6,TINTA],[3.4,LANA[n%3]]]){ctx.lineWidth=w;ctx.strokeStyle=c;ctx.beginPath();ctx.moveTo(h*.09,-h*.36);ctx.bezierCurveTo(h*.24,-h*.30,h*.12,-h*.16,h*.25,-h*.1);ctx.stroke();}      // la hebra que quedó colgando
    ctx.restore();
  }

  /* ---------- El Boris ----------
     Vuela a la cara del primero, que ya fue empujado, o cae al suelo donde se acaba el alcance. */
  const VUELO=5,PEDAZOS=[['suelto',0,-1.6,-6.4,.16],['suelto',1,.9,-3.6,-.2],['suelto',2,-3.1,-5.2,.3],['suelto',2,2.4,-6.6,-.24],['suelto',3,-2.3,-3.2,.1],['suelto',4,1.7,-4.9,.12],['suelto',3,3.2,-2.4,-.1],['suelto',4,-3.6,-3.9,0]];
  function italiano(ctx,c,spec,z,delante,quieto){
    if(!delante)return;
    const hay=c.toco!=null,X=hay?Math.max(64,(c.toco+spec.push)/z-16):spec.reach-14,Y=hay?-128:-14,t=quieto?1:(c.age+1)/VUELO;
    if(t<1){                                       // en el aire, girando
      const x=62+(X-62)*t,y=-122+(Y+122)*t*t-(hay?0:20*t*(1-t)*4);
      ctx.globalAlpha=.55;ctx.lineCap='round';ctx.strokeStyle='#fff3c8';for(const [o,l] of [[-13,34],[0,50],[12,30]]){ctx.lineWidth=o?3:5;ctx.beginPath();ctx.moveTo(x-24,y+o);ctx.lineTo(x-24-l*t,y+o);ctx.stroke();}
      ctx.globalAlpha=1;pinta(ctx,'churrasco',c.age*2+7,x,y,1.34);return;
    }
    const n=quieto?60:c.age-VUELO+1,a=apaga(c,10);ctx.globalAlpha=a;
    if(!quieto&&n<8){                              // el reventón: palta, mayo y tomate en abanico
      const u=sale(n/7);ctx.globalAlpha=a*(1-n/8);
      for(let j=0;j<14;j++){const f=j*Math.PI/7+.2,r=(20+44*u)*(j%2?1:.7);ctx.lineWidth=j%2?9:6;ctx.lineCap='round';ctx.strokeStyle=['#aedb52','#fffbee','#f5563a'][j%3];ctx.beginPath();ctx.moveTo(X+Math.cos(f)*r*.45,Y+Math.sin(f)*r*.45);ctx.lineTo(X+Math.cos(f)*r,Y+Math.sin(f)*r);ctx.stroke();}
      ctx.globalAlpha=a;
    }
    PEDAZOS.forEach(([s,i,vx,vy,g],j)=>{           // los pedazos caen por su peso y se quedan en el suelo
      const suelo=-6-azar(j)*9,cae=hay?1:.45,g0=.62;let y=Y+vy*cae*n+g0*n*n/2,m=n;
      if(y>suelo){m=(-vy*cae+Math.sqrt(Math.max(0,vy*vy*cae*cae+2*g0*(suelo-Y))))/g0;y=suelo;}
      pinta(ctx,s,i,X+vx*m,y,i>1?1.05:1.12,m<n&&i<2?0:g*m);
    });
  }
  // La palta en la cara. `mira`: hacia dónde da la cara en el lienzo del cuerpo.
  function untado(ctx,h,k){
    const x=-h*.1,y=-h*.86;ctx.save();ctx.globalAlpha*=Math.min(1,k*4);
    for(const [dx,dy,r,c] of [[0,0,10,'#7fb52c'],[-7,6,6.5,'#aedb52'],[6,7,5.5,'#7fb52c'],[-2,-5,5.5,'#fffbee'],[4,2,4,'#f5efdc'],[-6,-2,3.2,'#d92c20']]){ctx.beginPath();ctx.ellipse(x+dx,y+dy,r+1.8,r*.8+1.8,0,0,7);ctx.fillStyle=TINTA;ctx.fill();}
    for(const [dx,dy,r,c] of [[0,0,10,'#7fb52c'],[-7,6,6.5,'#aedb52'],[6,7,5.5,'#7fb52c'],[-2,-5,5.5,'#fffbee'],[4,2,4,'#f5efdc'],[-6,-2,3.2,'#d92c20']]){ctx.beginPath();ctx.ellipse(x+dx,y+dy,r,r*.8,0,0,7);ctx.fillStyle=c;ctx.fill();}
    ctx.lineCap='round';for(const [dx,l] of [[-5,11],[2,15],[7,8]]){for(const [w,c] of [[5.6,TINTA],[3,'#aedb52']]){ctx.lineWidth=w;ctx.strokeStyle=c;ctx.beginPath();ctx.moveTo(x+dx,y+6);ctx.lineTo(x+dx,y+6+l*Math.min(1,(1-k)*4+.35));ctx.stroke();}}
    ctx.restore();
  }

  /* ---------- Tatán ----------
     Dos tandas de siete fajos. Cada fajo llega al borde de lo que pega, revienta y suelta tres billetes que bajan planeando. */
  const TANDA=7,LLEGA=7;
  function lluvia(ctx,c,spec,delante,quieto){
    if(!delante&&c.age<27){ctx.lineWidth=3;ctx.strokeStyle='#fff0b0';ctx.globalAlpha=quieto?.9:.5*(1-c.age/27);ctx.beginPath();ctx.ellipse(0,0,spec.rx,spec.ry,0,0,Math.PI*2);ctx.stroke();}      // hasta dónde pega
    for(const tanda of [0,1]){
      const t=quieto?(c.age>=tanda*spec.otra?60:-1):c.age-tanda*spec.otra;if(t<0)continue;
      for(let j=0;j<TANDA;j++){
        const f=(j+tanda*.5)*Math.PI*2/TANDA+.35,s=Math.sin(f);if(delante!==(s>0))continue;
        const X=Math.cos(f)*spec.rx*.9,Y=s*spec.ry*.9,u=sale((t+1)/LLEGA),col=(j+tanda)%2;
        if(t<LLEGA-1){ctx.globalAlpha=1;const k=(t+1)/LLEGA;pinta(ctx,'fajo'+col,t+j,X*u,Y*u-98*(1-k)-(delante?14:tanda?74:56)*4*k*(1-k)-12,1.3);continue;}      // los de adelante van bajos: ninguno pasa por delante de la cara
        const n=t-LLEGA+1;ctx.globalAlpha=apaga(c,12);
        for(let b=0;b<3;b++){                       // los billetes: suben un poco y planean
          const r=azar(j*7+b*3+tanda*50),cae=24+r*12,q=Math.min(1,n/cae),alto=(52+40*azar(j+b*11))*Math.sin(Math.min(1,n/9)*Math.PI/2)*(1-Math.max(0,(n-9)/(cae-9)))**1.1,vuela=q<1;
          pinta(ctx,'billete'+(b%2?1-col:col),vuela?Math.floor(n/4)+b+j:(b+j)%2,X+(r-.5)*70*sale(n/14)+(vuela?Math.sin(n*.27+b*2+j)*8:0),Y-6-Math.max(0,alto),1.16);
        }
      }
    }
  }
  /* Lo que lleva en la mano mientras carga: crece en el puño, y lo sopesa. `n`: pasos cargando. El cuerpo se dibuja encima, así que asoma por detrás de los dedos. */
  function enMano(ctx,tipo,n,x,y,k,quieto){
    const u=Math.min(1,.4+n/14),b=quieto?0:Math.sin(n*.16)*3*u;
    if(tipo==='barrido'){pinta(ctx,'madeja1',quieto?0:Math.floor(n/14),x+27*k,y+(18-b)*k,.9*u*k);pinta(ctx,'madeja0',quieto?0:Math.floor(n/10),x+16*k,y+(-12+b)*k,1.2*u*k);}
    else if(tipo==='portazo')pinta(ctx,'churrasco',quieto||n%40<32?0:Math.floor(n%40-32),x+15*k,y+(-9+b*.6)*k,1.24*u*k);
    else{pinta(ctx,'fajo1',4,x+24*k,y+(8-b)*k,1.2*u*k);pinta(ctx,'fajo0',0,x+13*k,y+(-13+b)*k,1.34*u*k);}
  }
  function dibuja(ctx,c,spec,z,delante,quieto){
    ctx.save();ctx.translate(c.x,c.y);ctx.scale(c.dir*z,z);
    if(c.type==='barrido')madejazo(ctx,c,spec,delante,quieto);else if(c.type==='portazo')italiano(ctx,c,spec,z,delante,quieto);else lluvia(ctx,c,spec,delante,quieto);
    ctx.restore();
  }
  return {VIDA,QUIEN,PISTAS,dibuja,enMano,enredo,untado,rueda,pinta,es:t=>!!hoja&&t in VIDA,get hoja(){return hoja;},set hoja(v){hoja=v;},get T(){return T;}};
})();
