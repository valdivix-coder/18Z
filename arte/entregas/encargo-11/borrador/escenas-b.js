  /* ===================== ENCARGO 11 · BORRADOR · segunda mitad ===================== */
  /* ---------- 1500 · Doce golpes, uno por pulso (25 cuadros) ---------- */
  // Cada franja entra, se abre, hace su gesto y se angosta cuando entra la siguiente. Los doce tienen el mismo tiempo y el mismo tamaño. El gesto mueve la figura entera: la cara no se deforma.
  const llegaR=t=>t<=0?0:1-Math.exp(-t*.42)*Math.cos(t*.5),GESTO=[
    t=>{const k=golpe(t,3,.16,.55);return [1.02+.13*llegaR(t-2)-.06*suave(paso(t,14,40)),6*k,2,2.2*k+(t<22?1.1*Math.sin(t*2.2):0)];},      // El Boris avisa: se echa adelante y sacude
    t=>[1.13-.12*llegaR(t-3),-9*llegaR(t-3),-5*llegaR(t-3),-2.2*llegaR(t-3)],                                                              // El Papito queda atónito: se va para atrás
    t=>[1+.10*suave(paso(t,0,34)),.8*Math.sin(t*2.7)*(1-paso(t,20,40)),3*suave(paso(t,3,16)),0],                                            // El Toño aprieta: avanza lento y firme
    t=>[1.05,-4+4*llegaR(t-3),18-26*llegaR(t-4),3-7*llegaR(t-4)],                                                                          // Falsate levanta la cabeza
    t=>[1.03+.09*llegaR(t-2),1.6*Math.sin(t*2.9)*(1-paso(t,18,50)),1.2*Math.sin(t*3.7)*(1-paso(t,18,50)),1.4*Math.sin(t*1.2)*(1-paso(t,10,50))],      // La Abuela tiembla de rabia
    t=>[1.02+.06*llegaR(t-4),-12+18*llegaR(t-4),0,-2+4.4*llegaR(t-4)],                                                                     // La Fiera va a interrumpir
    t=>[1.04,9*Math.sin(t*.42)*Math.exp(-t*.07),-3*llegaR(t-2),2.4*Math.sin(t*.42+.4)*Math.exp(-t*.07)],                                    // La Mami niega
    t=>[1.03+.05*suave(paso(t,0,30)),10-12*suave(paso(t,2,18)),0,6-9*suave(paso(t,2,20))],                                                 // La Mon ladea la cabeza y desafía
    t=>[1.0+.08*Math.max(0,golpe(t,3,.16,.5))+.08*Math.max(0,golpe(t,13,.16,.5)),4*golpe(t,3,.2,.5),-3,-1.5+3*golpe(t,13,.15,.5)],          // La Soa Jané llama dos veces
    t=>[1.02+.05*suave(paso(t,2,26)),0,14-16*suave(paso(t,1,14)),1.6-1.6*suave(paso(t,1,14))],                                             // La Tía Evelyn se yergue
    t=>[1.05,0,-6+17*suave(paso(t,3,30)),-1.5+5*suave(paso(t,3,30))],                                                                      // Pedrito baja la cabeza
    t=>[1.08-.05*llegaR(t-2),-5*golpe(t,3,.13,1),-20*Math.max(0,golpe(t,2,.12,.36)),2.2*golpe(t,3,.14,1.3)]];                               // Tatán da un salto
  function doce(g,f){
    hazReflejo();const s0=golpe(f,1500+25*Math.floor((f-1500)/25),.42,1.4)*3.2;if(im.calle)g.drawImage(im.calle,0,0,1280,540);g.fillStyle='rgba(30,8,52,.6)';g.fillRect(0,0,1280,540);
    const act=(f-1500)/25,peso=c=>{let w=1;for(const n of [c,c+6]){const t=f-1500-25*n;if(t>=0){const sube=t<25?llegaR(t+1):0,baja=t>=25?Math.max(0,1-llegaR(t-24)):0;w+=1.75*(t<25?sube:baja);}}return w;},w=[0,1,2,3,4,5].map(peso),T=w.reduce((a,b)=>a+b),L=[];let x=-20;for(const v of w){L.push([x,v/T*1330]);x+=v/T*1330;}
    g.save();g.translate(0,s0);
    for(let c=0;c<6;c++)for(const fila of [0,1]){const n=c+6*fila,t=f-1500-25*n;if(t<0||(fila===0&&f-1500-25*(c+6)>=9))continue;
      const e=lim(1-Math.pow(1-(t+1)/7,3)),abajo=c%2,y0=abajo?545*(1-e):-5,y1=abajo?545:545*e,[X,A]=L[c],lx=y=>X+(270-y)*PENDE;
      g.save();g.beginPath();g.moveTo(lx(y0),y0);g.lineTo(lx(y0)+A+.6,y0);g.lineTo(lx(y1)+A+.6,y1);g.lineTo(lx(y1),y1);g.closePath();g.clip();
      const [s,dx,dy,r]=GESTO[n](t),z=mez(1.0,1.36,lim((A-180)/210)),resp=1+.006*Math.sin(f*(.075+.012*azar(n))+n),cx=X+A/2+(c===0?20*lim((330-A)/150):0);
      if(im.rostros){for(const q of [3,334])g.drawImage(im.rostros,340*c+q,540*fila,3,540,q<9?X-60:cx,-20,A/2+110,580);g.save();g.translate(cx+dx,250+dy);g.rotate(rad(r));g.scale(z*s*resp,z*s*resp);g.drawImage(im.rostros,340*c,540*fila,340,540,-170,-245,340,540);g.restore();}
      if(reflejo){g.globalAlpha=.75;g.drawImage(reflejo,0,50,1280,540);g.globalAlpha=1;}
      if(t<7){g.globalAlpha=[.95,.8,.5,.3,.18,.1,.05][Math.floor(t)];g.fillStyle=t<2?'#FFD48A':'#E08024';g.fillRect(X-60,0,A+130,540);g.globalAlpha=1;}
      if(t>=1&&t<11){const u=t/11;g.globalAlpha=1-u;g.strokeStyle='#160a08';for(let j=0;j<22;j++){const a=j/22*TAU+.1*azar(j),R=A*.36+40*azar(j+3)+60*u;g.beginPath();g.moveTo(cx+Math.cos(a)*R,235+Math.sin(a)*R);g.lineTo(cx+Math.cos(a)*(R+420),235+Math.sin(a)*(R+420));g.lineWidth=2+4*azar(j+9);g.stroke();}g.globalAlpha=1;}
      g.restore();const viva=t<25;for(const [wd,co] of [[viva?9:6,'#160a08'],[viva?4.4:2.2,viva?'#FFE09A':'#D2A256']]){g.strokeStyle=co;g.lineWidth=wd;g.beginPath();g.moveTo(lx(y0)+A,y0);g.lineTo(lx(y1)+A,y1);g.moveTo(lx(y0),y0);g.lineTo(lx(y1),y1);g.stroke();}
    }g.restore();brasas(g,f);
  }

  /* ---------- 1800 a 2050 · Doce frente al agua, y siguen ahí cuando revienta ---------- */
  let elenco=null,piso=null;
  // [entra en, desde qué lado, zancada]. Los de atrás llegan primero; los de adelante plantan el pie en 1825 y 1850.
  const LLEGA={abuela:[1806,-1],lamami:[1809,1],eltono:[1814,-1],soajane:[1817,1],elboris:[1822,-1],pedrito:[1825,1],fiera:[1831,-1],lamon:[1834,1],falzate:[1840,-1],tiaevelyn:[1843,1],papito:[1850,-1],tatan:[1850,1]};
  function hazElenco(){
    if(elenco)return;const D=im.densidad||1.5;piso=document.createElement('canvas');piso.width=1280*D;piso.height=540*D;const b=piso.getContext('2d');b.scale(D,D);fondo(b,'junta');pone(b,'muro',[1,0,0,0]);b.fillStyle='rgba(38,8,46,.36)';b.fillRect(0,0,1280,540);elenco=[];
    for(const [id,fila,X] of FILAS){const q=im['p-'+id];if(!q)continue;const H=fila?q.height*.4935:q.height*.4695,w=H*q.width/q.height,o=6,nuevo=()=>{const c=document.createElement('canvas');c.width=(w+2*o)*D;c.height=(H+2*o)*D;const h=c.getContext('2d');h.setTransform(D,0,0,D,o*D,o*D);return [c,h];};
      const [m,mh]=nuevo();mh.drawImage(q,0,0,w,H);mh.globalCompositeOperation='source-in';mh.fillStyle=fila?'#F2A33A':'#E8862E';mh.fillRect(-o,-o,w+2*o,H+2*o);
      const [t,th]=nuevo();th.drawImage(q,0,0,w,H);th.globalCompositeOperation='source-atop';th.fillStyle=fila?'rgba(38,12,56,.36)':'rgba(46,14,56,.48)';th.fillRect(-o,id==='tatan'?H*.105:-o,w+2*o,H+2*o);if(id==='tiaevelyn'){th.fillStyle='rgba(150,60,60,.42)';th.fillRect(-o,H*.2,w+2*o,H*.62);}      // su vestido es casi del verde del agua: aquí la luz del incendio lo entibia
      const G=th.createLinearGradient(0,H*.5,0,H);G.addColorStop(0,'rgba(60,190,20,0)');G.addColorStop(1,'rgba(70,200,20,.16)');th.fillStyle=G;th.fillRect(-o,-o,w+2*o,H+2*o);
      const [c,h]=nuevo();h.setTransform(1,0,0,1,0,0);for(const [dx,dy] of [[-1.6,-1.2],[1.6,-1.2],[0,-2]])h.drawImage(m,dx*D,dy*D);h.drawImage(t,0,0);
      const [s,sh]=nuevo();sh.drawImage(q,0,0,w,H);sh.globalCompositeOperation='source-in';sh.fillStyle='#13051c';sh.fillRect(-o,-o,w+2*o,H+2*o);
      // el agua ilumina solo el borde que la mira: un filo verde, no un baño
      const [v,vh]=nuevo();vh.drawImage(q,0,0,w,H);vh.globalCompositeOperation='source-in';vh.fillStyle='#C8FF66';vh.fillRect(-o,-o,w+2*o,H+2*o);vh.globalCompositeOperation='destination-out';const ld=X<640?1:-1;for(const [dx,dy] of [[-3.4,-2.2],[-2,-3],[-3.4,0]])vh.drawImage(q,dx*ld,dy,w,H);
      vh.globalCompositeOperation='destination-in';const Z=vh.createLinearGradient(0,H*.1,0,H);Z.addColorStop(0,'rgba(0,0,0,.35)');Z.addColorStop(1,'rgba(0,0,0,1)');vh.fillStyle=Z;vh.fillRect(-o,-o,w+2*o,H+2*o);
      elenco.push({id,fila,x:X-w*CABEZA[id],y:(fila?514:394)-H,w,h:H,o,c,s,v,X});m.width=t.width=1;}
  }
  function figura(g,p,f,q,a=1){      // de pie sobre sus zapatos: llega con zancadas, planta, se aplasta un poco y después respira a su ritmo
    const [t0,lado]=LLEGA[p.id],d=f-t0,u=paso(f,t0-24,t0),n=azar(p.X),falta=1-sale(u),x=lado*falta*(p.fila?560:430),z=Math.abs(Math.sin(u*Math.PI*2.5))*15*(1-u*.35)*(u<1?1:0),pla=d>=0?golpe(f,t0,.26,.62)*.055:0,r=.0075*Math.sin(f*(.062+.03*n)+n*9)*paso(f,t0,t0+26),tenso=suave(paso(f,1955,2022)),k=1-pla+r*(1-.6*tenso),empuja=f>=2028?sale(paso(f,2028,2046)):0,dir=p.X<640?-1:1;
    g.save();g.globalAlpha=a;g.translate(p.x+p.w/2+x+dir*empuja*46,p.y+p.h-z+tenso*2.5);g.rotate(rad((u<1?-lado*7*(1-u):0)+.35*Math.sin(f*(.04+.02*n)+n*5)+dir*(3.2*tenso*.4+7*empuja)));g.scale(1+pla*.8-r*.3,k);g.drawImage(q,-p.w/2-p.o,-p.h-p.o,p.w+2*p.o,p.h+2*p.o);g.restore();
  }
  function centella(g,f,hasta,o={}){      // el rayo se vuelve a dibujar cada dos cuadros: nunca es la misma línea
    const s=Math.floor(f/2),quiebra=(A,B,n,am,k)=>{let L=[A,B];for(let r=0;r<n;r++){const M2=[L[0]];for(let i=1;i<L.length;i++){const a=L[i-1],b=L[i],l=Math.hypot(b[0]-a[0],b[1]-a[1]),o2=(azar(s*7.3+k*3.1+r*11+i*1.7)-.5)*l*am;M2.push([(a[0]+b[0])/2+(b[1]-a[1])/l*-o2,(a[1]+b[1])/2+(b[0]-a[0])/l*o2],b);}L=M2;}return L;};
    const A=[575+70*(azar(s)-.5),-12],T=quiebra(A,[640,SUELO],5,.62,1),R=[];for(let j=0;j<4;j++){const i=5+Math.floor(azar(s*3+j)*16),p=T[i],l=130+170*azar(s*5+j),a=(j%2?1:-1)*(.45+.6*azar(s+j*9));R.push([i,quiebra(p,[p[0]+Math.sin(a)*l,p[1]+Math.cos(a)*l],3,.6,j+4)]);}
    const dib=(L,w,c)=>{g.beginPath();let k=0;for(const p of L){if(p[1]>hasta)break;g.lineTo(p[0],p[1]);k++;}if(k<2)return;g.lineWidth=w;g.strokeStyle=c;g.lineJoin='miter';g.lineCap='round';g.stroke();},e=o.e||1;
    for(const [w,c] of [[24,'#160a08'],[14,'#A8F04A'],[7,'#FFFDEB']]){for(const [i,L] of R)if(T[i][1]<hasta)dib(L,w*.42*e,c);dib(T,w*e,c);}
  }
  function charcoVivo(g,f){      // la gota de 1950 se conserva: aquí van sus ondas, que después se devuelven
    const d=f-1950;if(d<0)return;const jala=suave(paso(f,1996,2024));
    const cg=suave(paso(f,1952,2010));g.save();g.translate(640,SUELO);g.scale(1,.19);const G=g.createRadialGradient(0,0,6,0,0,470);G.addColorStop(0,'rgba(170,255,60,'+.66*cg+')');G.addColorStop(.5,'rgba(110,230,20,'+.26*cg+')');G.addColorStop(1,'rgba(110,230,20,0)');g.fillStyle=G;g.fillRect(-480,-480,960,960);g.restore();
    if(f<2002)for(let j=0;j<4;j++){const u=paso(d,j*9,j*9+62);if(u<=0)continue;ovalo(g,640,SUELO,14+(300-j*46)*sale(u),3+(47-j*7)*sale(u));g.lineWidth=2.8-.3*j;g.strokeStyle=j%2?'#B6F23C':VERDE;g.globalAlpha=(1-.45*u)*(1-paso(f,1988,2002));g.stroke();}g.globalAlpha=1;
    for(let j=0;j<7;j++){const u=paso(f,1990+j*3.4,2008+j*3);if(u<=0||u>=1)continue;const R=420*(1-u*u)+8;ovalo(g,640,SUELO,R,R*.155);g.lineWidth=1.4+3.6*u;g.strokeStyle=j%2?'#D8FF7A':VERDE;g.globalAlpha=.25+.7*u;g.stroke();}g.globalAlpha=1;      // vuelven al centro
    const r=20+112*suave(paso(d,8,60)),n=[r*(1-.52*jala),(4+17*suave(paso(d,8,60)))*(1-.1*jala)];g.beginPath();for(let i=0;i<=48;i++){const a=i/48*TAU,q=1+.05*Math.sin(a*9+f*.9)*paso(f,1985,2020);g.lineTo(640+Math.cos(a)*n[0]*q,SUELO+Math.sin(a)*n[1]*q-(Math.sin(a)<0?26*jala*Math.pow(1-Math.abs(Math.cos(a)),1.2):0));}g.closePath();g.globalAlpha=suave(paso(d,4,30));g.fillStyle=VERDE;g.fill();g.lineWidth=3.4;g.strokeStyle='#0a3d05';g.stroke();g.beginPath();g.ellipse(640-n[0]*.2,SUELO-n[1]*.3-14*jala,n[0]*.42,n[1]*.22,0,0,TAU);g.fillStyle='#D8FF7A';g.fill();g.globalAlpha=1;
    if(d<4)pon2(g,'toca',mez(.14,.24,d/4));else if(d<25)pon2(g,'corona',.13+.075*Math.sin(Math.PI*paso(d,2,26)),1-paso(d,20,25));
    if(d>8&&d<30){const u=Math.sin(Math.PI*paso(d,8,30)),H=54*u;g.beginPath();g.moveTo(626,SUELO);g.quadraticCurveTo(637,SUELO-H*.3,637,SUELO-H);g.arc(640,SUELO-H,3.4,Math.PI,0);g.quadraticCurveTo(643,SUELO-H*.3,654,SUELO);g.closePath();g.fillStyle=VERDE;g.fill();g.lineWidth=1.8;g.strokeStyle='#0c5204';g.stroke();}
    for(let j=0;j<34;j++){const t0=1984+30*azar(j+400),u=paso(f,t0,2026);if(u<=0||f>=2026)continue;const x0=640+(azar(j+410)-.5)*620,y0=SUELO+(azar(j+420)-.5)*60,h=(40+190*azar(j+430))*u*u,x=mez(x0,640+(x0-640)*.35,u*u),R=1.6+3.6*azar(j+440);ovalo(g,x,y0-h,R*.8+1.3,R*(1+u*.8)+1.3);g.fillStyle='#0a3d05';g.fill();ovalo(g,x,y0-h,R*.8,R*(1+u*.8));g.fillStyle='#A6F03A';g.fill();}
  }
  function reunion(g,f){
    hazElenco();const osc=suave(paso(f,1952,2000)),lz=f>=2016&&f<2028?(f<2025?.35+.3*(Math.floor(f/2)%2):1):f>=2028?Math.max(0,1-(f-2028)/16)*(.6+.4*(Math.floor(f/2)%2)):0;
    const z=1.0+.055*suave(paso(f,1905,2012))-.05*suave(paso(f,2013,2024))+(f>=2028?.09*sale(paso(f,2028,2050)):0),tm=f>=2002&&f<2025?tiembla(f,2.6*paso(f,2002,2024)):f>=2028?tiembla(f,10*Math.exp(-(f-2028)*.12)):[0,0],s=golpe(f,1850,.3,1.2)*5+golpe(f,1825,.4,1.2)*2.5;
    g.fillStyle='#13051c';g.fillRect(-20,-20,1320,580);encuadre(g,z,640,430,640+tm[0],430+tm[1]+s,()=>{
      g.drawImage(piso,0,0,1280,540);if(osc){g.fillStyle='rgba(14,4,30,'+.60*osc*(1-.75*lz)+')';g.fillRect(-60,-60,1400,660);}
      const sombra=p=>{const u=paso(f,LLEGA[p.id][0]-24,LLEGA[p.id][0]);if(u<=0)return;ovalo(g,p.x+p.w/2+LLEGA[p.id][1]*(1-sale(u))*(p.fila?560:430),p.y+p.h-3,p.w*.42,7);g.fillStyle='rgba(14,4,24,.5)';g.fill();};
      const pone1=p=>{if(f<LLEGA[p.id][0]-24)return;sombra(p);figura(g,p,f,p.c);if(osc)figura(g,p,f,p.s,.62*osc*(1-.8*lz));if(osc||lz)figura(g,p,f,p.v,lim(.75*osc+.6*lz));};
      elenco.filter(p=>!p.fila).forEach(pone1);const pu=.5+.5*Math.sin(f*.07);g.save();g.translate(640,452);g.scale(1,.2);const G=g.createRadialGradient(0,0,4,0,0,190);G.addColorStop(0,'rgba(190,255,80,'+(.22+.12*pu)+')');G.addColorStop(1,'rgba(150,255,60,0)');g.fillStyle=G;g.fillRect(-200,-200,400,400);g.restore();
      charcoVivo(g,f);elenco.filter(p=>p.fila).forEach(pone1);
      for(const p of elenco)if(p.fila){const d=f-LLEGA[p.id][0];if(d>0&&d<22)for(let j=0;j<7;j++){const T=d/60,vx=(azar(j+p.X)-.5)*260,vy=-60-120*azar(j+p.X+7),y=512+vy*T+520*T*T;if(y<516){ovalo(g,p.x+p.w/2+(azar(j+p.X+3)-.5)*p.w*.8+vx*T,y,2.6,2.6);g.fillStyle='#9BEB2A';g.fill();}}}
    });brasas(g,f,.8*(1-.4*osc));
    // la gota: la misma forma, el mismo camino y el mismo cuadro de la B165
    if(f>=1852&&f<1932){const u=suave(paso(f,1852,1912)),b=mez(-4,88,u),k=mez(.05,.27,u),q=paso(f,1912,1930),w=(20+74*u)*(1-q),h=(6+30*u)*(1-.8*q);if(f<1912)gota(g,b,k,1);if(w>1){for(const [m,c] of [[0,'#0c5204'],[4,VERDE]]){g.beginPath();g.moveTo(640-w+m,-3);g.bezierCurveTo(640-w*.45,h*.2-m*.5,640-w*.13,h*.35-m*.5,640,h-m*.7);g.bezierCurveTo(640+w*.13,h*.35-m*.5,640+w*.45,h*.2-m*.5,640+w-m,-3);g.closePath();g.fillStyle=c;g.fill();}g.beginPath();g.moveTo(640-w*.55,0);g.quadraticCurveTo(640-w*.2,h*.12,638,h*.5);g.lineWidth=2;g.strokeStyle='#D8FF7A';g.stroke();}}
    if(f>=1912&&f<1950){const u=(f-1913)/37;gota(g,f<1913?88:88+376*u*u,.27,1+.16*paso(f,1920,1946));}
    if(f>=2016&&f<2025)centella(g,f,mez(30,SUELO+4,Math.pow(paso(f,2015,2024),1.5)),{e:.8});
    if(f>=2028&&f<2040&&(f-2028)%6<4)centella(g,f,999,{e:1-.06*(f-2028)});
  }
  let muroN=null;
  function vineta(g,f){      // 2025 a 2027: el golpe, detenido, a tres tintas. Es la viñeta del cómic
    hazElenco();const d=f-2025,z=1.03+.02*d;g.fillStyle='#E2461B';g.fillRect(0,0,1280,540);encuadre(g,z,640,430,640,430,()=>{
      const cx=640,cy=452;for(let j=0;j<34;j++){const a=j/34*TAU+.07*azar(j),b=.035+.05*azar(j+3);g.beginPath();g.moveTo(cx,cy);g.lineTo(cx+Math.cos(a-b)*1100,cy+Math.sin(a-b)*1100);g.lineTo(cx+Math.cos(a+b)*1100,cy+Math.sin(a+b)*1100);g.closePath();g.fillStyle=j%2?'#13051c':'#FF9A2E';g.fill();}
      const R=[250,330,360][d];g.beginPath();for(let i=0;i<44;i++){const a=i/44*TAU,r=i%2?R*(.62+.1*azar(i)):R*(1+.45*azar(i+5));g.lineTo(cx+Math.cos(a)*r*1.35,cy-40+Math.sin(a)*r*.92);}g.closePath();g.fillStyle='#FFF1CC';g.fill();g.lineWidth=9;g.lineJoin='miter';g.strokeStyle='#13051c';g.stroke();
      if(!muroN){muroN=document.createElement('canvas');muroN.width=1920;muroN.height=810;const h=muroN.getContext('2d');h.scale(1.5,1.5);pone(h,'muro',[1,0,0,0]);h.globalCompositeOperation='source-in';h.fillStyle='#13051c';h.fillRect(0,0,1280,540);}g.drawImage(muroN,0,0,1280,540);
      for(const p of elenco.filter(p=>!p.fila)){figura(g,p,2024,p.s);figura(g,p,2024,p.v,.9);}
      ovalo(g,cx,SUELO+4,330,40);g.fillStyle=VERDE;g.fill();g.lineWidth=7;g.strokeStyle='#13051c';g.stroke();pon2(g,'corona',[.34,.46,.52][d],1,SUELO+10);
      for(const p of elenco.filter(p=>p.fila)){figura(g,p,2024,p.s);figura(g,p,2024,p.v,1);}
    });centella(g,2024+d*2,SUELO-20,{e:1.7});
  }

  /* ---------- 2028 · El agua revienta y es el título ----------
     Un campo: cada gota suma su cerro, y donde la suma pasa el umbral hay líquido. Los chorros son hileras de gotas lanzadas con distinta rapidez: solas se estiran, se adelgazan, se
     cortan y caen. Las letras entran en el mismo campo, así que nacen pegadas al agua y se separan de ella. */
  let LOGOK=null;const CORTES=[[6,212,200],[196,348,347],[345,514,512],[512,628,628],[619,692,692],[688,773,773],[772,899,899]];
  function hazLogoK(){
    if(LOGOK)return LOGOK;const q=im.logo,w=900,h=535,c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d',{willReadFrequently:true});g.drawImage(q,0,0,w,h);const d=g.getImageData(0,0,w,h).data,M2=new Float32Array(w*h);
    const letra=x=>{for(let i=0;i<7;i++)if(x<CORTES[i][2])return i;return 6;},tope=x=>x<205?345:x<330?262:x<520?250:x<640?262:x<760?300:338;
    for(let y=0;y<h;y++)for(let x=0;x<w;x++){const o=(y*w+x)*4,r=d[o],v=d[o+1],b=d[o+2];M2[y*w+x]=d[o+3]>120&&v>88&&v>r*1.12&&v>b*1.5&&y<tope(x)?1:0;}
    // la mano de la O es un hueco: en el líquido va llena
    for(let y=85;y<232;y++)for(let x=236;x<312;x++)M2[y*w+x]=1;
    const M3=M2;const dist=s=>{const D=new Float32Array(w*h);for(let i=0;i<w*h;i++)D[i]=M2[i]===s?0:1e4;for(let y=1;y<h;y++)for(let x=1;x<w-1;x++){const i=y*w+x;D[i]=Math.min(D[i],D[i-1]+1,D[i-w]+1,D[i-w-1]+1.41,D[i-w+1]+1.41);}for(let y=h-2;y>=0;y--)for(let x=w-2;x>0;x--){const i=y*w+x;D[i]=Math.min(D[i],D[i+1]+1,D[i+w]+1,D[i+w+1]+1.41,D[i+w-1]+1.41);}return D;};
    {const B0=dist(1);for(let i=0;i<w*h;i++)M2[i]=B0[i]<=5?1:0;const A0=dist(0);for(let i=0;i<w*h;i++)M2[i]=A0[i]>5?1:0;}const A=dist(0),B=dist(1);let S=new Float32Array(w*h);for(let i=0;i<w*h;i++)S[i]=A[i]-B[i];for(let k=0;k<3;k++){const Q=new Float32Array(S);for(let y=2;y<h-2;y++)for(let x=2;x<w-2;x++){const i=y*w+x;Q[i]=(S[i]*2+S[i-1]+S[i+1]+S[i-w]+S[i+w]+S[i-2]+S[i+2]+S[i-2*w]+S[i+2*w])/10;}S=Q;}return LOGOK={w,h,S,letra};
  }
  const CHORROS=(()=>{const L=[];for(let j=0;j<30;j++){const a=-Math.PI/2+(j/29-.5)*2.5+(azar(j+40)-.5)*.14,v=1050+700*azar(j+60)-300*Math.abs(j/29-.5),n=15,r=11+15*azar(j+80);for(let i=0;i<n;i++){const u=i/n;L.push({i,t0:2028+u*7,a:a+.03*Math.sin(i*.9+j),v:v*(1.06-.62*u),r:r*(.5+.85*u)*(i===0?1.35:1),x:640+(j/29-.5)*170,j});}}
    for(let j=0;j<70;j++)L.push({t0:2028+7*azar(j+300),a:-Math.PI/2+(azar(j+310)-.5)*2.9,v:480+1050*azar(j+320),r:4+9*azar(j+330),x:640+(azar(j+340)-.5)*260,j:99,i:0});return L;})();
  const VUELOL=[0,1,2,3,4,5,6].map(i=>[2041+2.0*Math.abs(i-3)+(i%2),(i-3)]);
  let campo=null,tela=null,telaI=null;
  function liquido(g,f,L){
    const D=im.liquido||1,W=Math.round(1280*D),H=Math.round(540*D),n=W*H;if(!campo||campo.length!==n){campo=new Float32Array(n);tela=document.createElement('canvas');tela.width=W;tela.height=H;telaI=tela.getContext('2d').createImageData(W,H);}
    campo.fill(0);const F=campo,mancha=(x,y,rx,ry,a=1,rot=0)=>{x*=D;y*=D;rx*=D*2;ry*=D*2;const co=Math.cos(rot),si=Math.sin(rot),R=Math.max(rx,ry),x0=Math.max(0,Math.floor(x-R)),x1=Math.min(W-1,Math.ceil(x+R)),y0=Math.max(0,Math.floor(y-R)),y1=Math.min(H-1,Math.ceil(y+R));for(let Y=y0;Y<=y1;Y++)for(let X=x0;X<=x1;X++){const dx=X-x,dy=Y-y,u=(dx*co+dy*si)/rx,v=(-dx*si+dy*co)/ry,q=1-u*u-v*v;if(q>0)F[Y*W+X]+=a*q*q;}};
    const TT=(f-2028)/60;let algo=false;
    for(const p of CHORROS){const T=(f-p.t0)/60;if(T<0)continue;const ar=1.25,k=(1-Math.exp(-ar*T))/ar,vx=Math.cos(p.a)*p.v,vy=Math.sin(p.a)*p.v,x=p.x+vx*k,y=SUELO+vy*k+820*T*T,VY=vy*Math.exp(-ar*T)+1640*T,VX=vx*Math.exp(-ar*T);if(y>SUELO+70||x<-80||x>1360)continue;const e=lim(1.05-.62*T,.25)*(p.i%4?1-suave(paso(T,.26+.02*(p.i%3),.46)):1);if(e<.05)continue;const s=Math.hypot(VX,VY),es=1+Math.min(1.1,s/1000);mancha(x,y,p.r*e*es,p.r*e/Math.sqrt(es),1,Math.atan2(VY,VX));algo=true;}
    // la cúpula y la cortina: el agua sube hasta tapar el cuadro y se abre
    if(f<2052){const k=sale(paso(f,2027,2040));mancha(640,SUELO+22,mez(40,250,k),mez(18,44,k),1.2);mancha(640,SUELO-10,mez(30,120,k),mez(20,62,k),1);algo=true;}
    const cae=Math.pow(paso(f,2047,2073),1.5);
    if(f>=2037&&f<2080){for(let i=0;i<19;i++){const u=i/18-.5,at=.7*Math.abs(Math.abs(u)-.2)+.35*azar(i+4),k=Math.pow(paso(f,2037+at*7,2047+at*3),.8),alto=mez(0,610+80*Math.sin(i*2.3),k)*(1-cae*(1+.3*Math.sin(i*4.1)))*(1-Math.pow(paso(f,2062,2080),1.4)),an=mez(14,80,k)*(1-.45*cae);if(alto<6)continue;const x=640+u*mez(760,1420,k);for(let j=0;j<9;j++){const h=j/8;mancha(x+Math.sin(j*1.2+i+f*.11)*13*k,SUELO+60-alto*h,an*(1-.42*h*(1-k*.4)),Math.max(alto/9*.8,an*(1-.25*h)),1.15);}}algo=true;}
    // el charco que queda al pie
if(f>2056&&f<2086){const e=1-paso(f,2074,2086);mancha(640,SUELO+30,330*e+10,26*e,1.1);algo=true;}
    // las letras, disparadas desde el centro del charco
    const K=hazLogoK(),wl=L[2],esc=wl/K.w,lx=L[0]-wl/2,ly=L[1]-K.h*esc;
    if(f>=2038&&f<2096)for(let i=0;i<7;i++){const [t0]=VUELOL[i],u=paso(f,t0,2060+Math.abs(i-3)*1.2),t=f-t0;if(t<0)continue;const [a,b]=CORTES[i],mx=(a+b)/2,my=170,llega=u<1?1-Math.pow(1-u,2.4):1,reb=f>2062?golpe(f,2061+Math.abs(i-3),.19,.42)*.085:0,s=(mez(.42,1.0,llega)+reb*1)*1,fx=mez(640,lx+mx*esc,llega),fy=mez(SUELO-30,ly+my*esc,llega)-84*Math.sin(Math.PI*llega)*(1-llega)-reb*120,rot=(1-llega)*(i-3)*.22,co=Math.cos(rot),si=Math.sin(rot),R=[(b-a)/2+34,205],e=esc*s,X0=Math.max(0,Math.floor((fx-R[1]*e)*D)),X1=Math.min(W-1,Math.ceil((fx+R[1]*e)*D)),Y0=Math.max(0,Math.floor((fy-R[1]*e)*D)),Y1=Math.min(H-1,Math.ceil((fy+R[1]*e)*D)),grueso=mez(16,3,paso(f,2050,2078));
        for(let Y=Y0;Y<=Y1;Y++)for(let X=X0;X<=X1;X++){const dx=(X/D-fx)/e,dy=(Y/D-fy)/e,sx=Math.round(mx+dx*co+dy*si),sy=Math.round(my-dx*si+dy*co);if(sx<0||sy<0||sx>=K.w||sy>=K.h||sx<a-26||sx>b+26||K.letra(sx)!==i&&K.S[sy*K.w+sx]>0)continue;const px=mx+dx*co+dy*si,py=my-dx*si+dy*co,ix=lim(Math.floor(px),0,K.w-2),iy=lim(Math.floor(py),0,K.h-2),ax=px-ix,ay=py-iy,q0=iy*K.w+ix,v=(K.S[q0]*(1-ax)+K.S[q0+1]*ax)*(1-ay)+(K.S[q0+K.w]*(1-ax)+K.S[q0+K.w+1]*ax)*ay+grueso;if(v>-14){const q=.34+v*.05;if(q>0)F[Y*W+X]+=Math.min(1.25,q);}}algo=true;}
    if(!algo)return;
    // del campo a la tinta: contorno negro de grosor variable, sombra con trama, verde plano y brillo
    const I=telaI.data,U=.34;I.fill(0);const vuela=f*.8;
    for(let Y=1;Y<H-1;Y++)for(let X=1;X<W-1;X++){const i=Y*W+X,v=F[i];if(v<U*.45)continue;const gx=F[i+1]-F[i-1],gy=F[i+W]-F[i-W],m=Math.sqrt(gx*gx+gy*gy)*.5*D+1e-5,dist=(v-U)/m,o=i*4;if(dist<-1)continue;
      const luz=-(gx*.55+gy*.83)/(m*2)*D,gor=2.6+(luz<0?2.2*-luz:0),al=lim(dist+1)*255;let r,q,b;
      if(dist<gor*(.8+.4*Math.min(1,.02/m))&&dist<11){r=10;q=22;b=6;}
      else{const x=X/D,y=Y/D,lejos2=Math.min(1,.022/m),ang=Math.atan2(y-SUELO-210,x-640),rad2=Math.hypot(x-640,y-SUELO-210),ve=Math.sin(ang*41+2.2*Math.sin(rad2*.012-vuela*.07)+rad2*.004)+.55*Math.sin(ang*97+rad2*.021-vuela*.12),sh=luz*(1-lejos2*.75)+ve*.42*lejos2+(dist<20?luz*.3:0);
        if(sh>.52){r=214;q=255;b=112;}else if(sh>-.36){r=115;q=216;b=17;}else if(sh>-.62){const h=((x*1.0+y*1.35)%7+7)%7<2.4;r=h?16:52;q=h?74:160;b=h?8:14;}else{r=26;q=104;b=10;}}
      I[o]=r;I[o+1]=q;I[o+2]=b;I[o+3]=al;}
    tela.getContext('2d').putImageData(telaI,0,0);g.drawImage(tela,-2,-2,1284,544);
  }
  // El arte del logo aparece a medida que el agua escurre; «EN EL» y la franja entran como un brochazo y «18» cae con todo su peso.
  let papelL=null;
  function logo11(g,f,L){
    const q=im.logo;if(!q||f<2062)return;const D=im.densidad||1.5,w=L[2],h=w*535/900,x=L[0]-w/2,y=L[1]-h;
    const tir=f>=2100?golpe(f,2100,.2,.8):0,capa=(fn,pre)=>{const c=papelL||(papelL=document.createElement('canvas'));if(c.width!==Math.round(w*D)){c.width=Math.round(w*D);c.height=Math.round(h*D);}const k=c.getContext('2d');k.setTransform(D*w/900,0,0,D*w/900,0,0);k.globalCompositeOperation='source-over';k.clearRect(-5,-5,920,560);k.fillStyle='#000';fn(k);k.globalCompositeOperation='source-in';k.drawImage(q,0,0,900,535);return c;};
    const ZL=[[-5,389],[79,386],[151,363],[180,335],[192,274],[243,262],[516,246],[534,284],[552,243],[639,233],[795,238],[818,335],[905,335]];
    if(f>=2120){g.drawImage(q,x,y,w,h);return;}
    // ZOMBIES
    {const s=1+(f<2085?golpe(f,2063,.19,.42)*.04:0)+tir*.02,c=capa(k=>{k.save();k.beginPath();for(const p of ZL)k.lineTo(...p);k.lineTo(905,-5);k.lineTo(-5,-5);k.closePath();k.clip();if(f>=2094)k.fillRect(-5,-5,920,560);else for(let j=0;j<46;j++){const X=j*20,u=paso(f,2064+7*azar(j)+3*Math.abs(X-450)/450,2084+9*azar(j+9)),Y=mez(-60,420,u*u*(1.6-.6*u));if(u<=0)continue;k.fillRect(X-1,-10,21.5,Y+10);k.beginPath();k.arc(X+10,Y,10.5,0,TAU);k.fill();}k.restore();});
      g.save();g.translate(L[0],y+h*.33-tir*9);g.scale(s,s);g.drawImage(c,-w/2,-h*.33,w,h);g.restore();}
    // la franja y EN EL
    if(f>=2082){const u=sale(paso(f,2082,2093)),c=capa(k=>{k.save();k.beginPath();for(const p of ZL)k.lineTo(...p);k.lineTo(905,540);k.lineTo(-5,540);k.closePath();k.clip();if(f<2100){k.beginPath();k.rect(-5,0,556,540);k.rect(815,0,100,540);k.clip();k.beginPath();const X=mez(-40,960,u);k.moveTo(-5,200);k.lineTo(X+60,200);for(let i=0;i<12;i++)k.lineTo(X+(i%2?-46:30)*(1-u*.4),215+i*30);k.lineTo(-5,545);k.closePath();k.fill();}else k.fillRect(-5,-5,920,560);k.restore();});if(f<2101&&u>.55){const Lx=X=>x+X/900*w,Ly=Y=>y+Y/535*h,fr=lim((u-.55)/.35);for(const [a,b,c1,d1,co] of [[364,393,354,397,'#0B45D9'],[391,421,395,426,'#F6F6F8'],[419,457,424,468,'#E8140E']]){g.beginPath();g.moveTo(Lx(545),Ly(a));g.lineTo(Lx(545+280*fr),Ly(mez(a,c1,fr)));g.lineTo(Lx(545+280*fr),Ly(mez(b,d1,fr)));g.lineTo(Lx(545),Ly(b));g.closePath();g.fillStyle=co;g.fill();}}const s=1+.10*golpe(f,2088,.3,.7)*(f>=2088?1:0);g.save();g.translate(L[0],y+h*.75);g.scale(1,f<2100?s:1+tir*.03);g.drawImage(c,-w/2,-h*.75,w,h);g.restore();}
    // 18
    if(f>=2093){const u=paso(f,2092,2100),s=f<2100?mez(4.6,1,Math.pow(u,1.15)):1+tir*.13,c=capa(k=>{k.beginPath();for(const p of [[552,243],[639,233],[795,238],[818,300],[822,470],[770,540],[560,540],[551,420]])k.lineTo(...p);k.closePath();k.fill();}),cx=x+686/900*w,cy=y+390/535*h;
      if(f>=2100||u>0){g.save();g.translate(cx,f<2100?mez(210,cy,u):cy);g.rotate(f<2100?rad(-14*(1-u)):0);g.scale(s,s);g.globalAlpha=f<2100?lim(u*2.2):1;g.drawImage(c,-686/900*w,-390/535*h,w,h);g.restore();}}
  }
  function volantinVuelve(g,f){      // PROPUESTA: el volantín que se hundió al principio sale con el estallido y se escapa hacia nosotros
    if(f<2034||f>=2080)return;const u=paso(f,2032,2078),t=u*46/60,k=mez(46,560,Math.pow(u,1.7)),X=mez(640,1190,Math.pow(u,1.05)),Y=mez(SUELO,60,sale(lim(u*1.35)))-mez(0,330,Math.pow(paso(f,2058,2078),1.6)),a=[t*5.2+.4,Math.sin(t*6)*.8,-.5+t*3.4],R=p=>{let [x,y,z]=p;[y,z]=[y*Math.cos(a[0])-z*Math.sin(a[0]),y*Math.sin(a[0])+z*Math.cos(a[0])];[x,z]=[x*Math.cos(a[1])+z*Math.sin(a[1]),-x*Math.sin(a[1])+z*Math.cos(a[1])];return [x*Math.cos(a[2])-y*Math.sin(a[2]),x*Math.sin(a[2])+y*Math.cos(a[2]),z];};
    const D={p:[[0,.5,0],[0,-.5,0],[-.5,0,0],[.5,0,0],[0,.08,.075]].map(R),m:[.1,.1,.1,.1,.1]},pr=p=>{const z=1/(1-p[2]*.45);return [X+p[0]*k*z,Y-p[1]*k*z];},L=[];for(let i=0;i<16;i++){const v=lim(u-i*.016);L.push([mez(640,1190,Math.pow(v,1.05))+14*Math.sin(i*.8+f*.3)*i/16,mez(SUELO,60,sale(lim(v*1.35)))-mez(0,330,Math.pow(paso(2032+v*46,2058,2078),1.6))+i*k*.03]);}L[0]=pr(D.p[1]);hebra(g,L,1+u);papel(g,D,pr,{e:1+1.2*u});
  }
  function cierre11(g,f,L){
    const s=f>=2100?tiembla(f,9*Math.exp(-(f-2100)*.2)):f<2062?tiembla(f,7*Math.exp(-(f-2040)*.12)):[0,0];
    if(f<2047)reunion(g,f);else{g.save();g.translate(...s);calma(g);
      const e=paso(f,2047,2060)*(1-paso(f,2100,2150));if(e>0){const G=g.createRadialGradient(640,SUELO,20,640,SUELO,620);G.addColorStop(0,'rgba(140,240,40,'+.34*e+')');G.addColorStop(1,'rgba(110,230,20,0)');g.fillStyle=G;g.fillRect(-20,-20,1320,580);}
      if(f>=2100&&f<2118){const u=(f-2100)/18;for(let j=0;j<30;j++){const a=j/30*TAU+.12*azar(j),b=.02+.045*azar(j+3),r0=230+420*u;g.beginPath();g.moveTo(700+Math.cos(a)*r0*1.3,330+Math.sin(a)*r0*.72);g.lineTo(700+Math.cos(a-b)*1300,330+Math.sin(a-b)*1300);g.lineTo(700+Math.cos(a+b)*1300,330+Math.sin(a+b)*1300);g.closePath();g.fillStyle=j%3?'#13051c':'#F2701E';g.globalAlpha=.9*(1-u);g.fill();}g.globalAlpha=1;
        ovalo(g,640,SUELO+16,120+760*sale(u),14+70*sale(u));g.lineWidth=10*(1-u)+1;g.strokeStyle='#D8FF7A';g.globalAlpha=1-u;g.stroke();g.globalAlpha=1;}
      g.restore();}
    {const ch=paso(f,2066,2076)*(1-suave(paso(f,2118,2160)));if(ch>0){const z=1+.10*golpe(f,2100,.2,.7);g.save();g.translate(640,SUELO+22);g.scale(z,1/z);g.translate(-640,-SUELO-22);pon2(g,'charco',mez(1.12,.8,suave(paso(f,2070,2150))),ch,SUELO+22);g.restore();}}
    if(f>=2028&&f<2142){g.save();g.translate(...s);liquido(g,f,L);g.restore();}
    volantinVuelve(g,f);
    if(f>=2047){g.save();if(f<2116)g.translate(s[0]*.7,s[1]*.7);logo11(g,f,L);g.restore();
      // las gotas que siguen cayendo de las letras, las brasas y el brillo que cruza; todo termina antes del último cuadro
      for(let j=0;j<16;j++){const t0=2086+j*11+7*azar(j+11),T=(f-t0)/60;if(T<0)continue;const X=[-306,-262,-188,-118,-64,-12,52,96,150,214,262,300,-228,126,-90,238][j]*L[2]/704,Y=L[1]-L[2]/704*[118,150,140,215,220,212,212,205,190,190,175,172,150,196,214,186][j],cu=paso(T,0,.35),y=Y+4*cu+(T>.35?700*(T-.35)*(T-.35):0);if(y>SUELO+40)continue;const R=(2.2+2.6*azar(j+21))*suave(cu),es=T>.35?1.35:1.1;ovalo(g,L[0]+X,y,R+1.4,R*es+1.4);g.fillStyle='#0a3d05';g.fill();ovalo(g,L[0]+X,y,R,R*es);g.fillStyle=VERDE;g.fill();}
      const br=paso(f,2062,2100)*(1-paso(f,2270,2316));if(br>0)brasas(g,f,.8*br);
      if(f>=2168&&f<2204){const u=paso(f,2168,2204),q=im.logo,D=im.densidad||1.5,w=L[2],h=w*535/900,c=papelL;const k=c.getContext('2d');k.setTransform(D*w/900,0,0,D*w/900,0,0);k.globalCompositeOperation='source-over';k.clearRect(-5,-5,920,560);k.drawImage(q,0,0,900,535);k.globalCompositeOperation='source-in';const X=mez(-160,1060,suave(u)),G=k.createLinearGradient(X-70,0,X+70,50);G.addColorStop(0,'rgba(255,255,230,0)');G.addColorStop(.5,'rgba(255,255,230,.62)');G.addColorStop(1,'rgba(255,255,230,0)');k.fillStyle=G;k.fillRect(-5,-5,920,560);g.save();g.globalCompositeOperation='lighter';g.globalAlpha=.8;g.drawImage(c,L[0]-w/2,L[1]-h,w,h);g.restore();}
    }
  }
  // La otra manera de pasar de la ciudad al río, solo para comparar: lanzarse contra el río verde hasta que el verde llene la pantalla, y abrir desde ahí.
  function otraBajada(g,f){
    const px=[773,405];if(f<214){const u=paso(f,176,213),z=Math.exp(Math.log(22)*Math.pow(u,1.9));encuadre(g,z,...px,mez(px[0],640,suave(u)),mez(px[1],270,suave(u)),()=>{ciudad2(g,Math.min(f,200));volantin2(g,Math.min(f,212));});g.fillStyle=VERDE;g.globalAlpha=suave(paso(f,206,213));g.fillRect(0,0,1280,540);g.globalAlpha=1;return;}
    const u=paso(f,214,246),z=1+7*Math.pow(1-u,2.6);encuadre(g,z,700,480,mez(640,700,u),Math.max(mez(270,480,u),540-60*z),()=>{rioMundo(g,f);volantinRio(g,f);});
  }
  const pintaB=(g,f,W,L)=>{if(f>=176&&f<246)otraBajada(g,Math.floor(f));else pinta11(g,f,W,L);};
  /* ---------- un cuadro cualquiera, versión del encargo 11 ---------- */
  function pinta11(g,f,W=1280,L=[640,473,704]){
    f=lim(Math.floor(f),0,N-1);g.globalAlpha=1;
    if(f<450)caida(g,f);else if(f<825)toma(g,f);else if(f<CLIP[0])selfie(g,f,W);else if(f<CLIP[1]){alameda(g,f);horaTV(g,f);}
    else if(f<1800)doce(g,f);else if(f<2025)reunion(g,f);else if(f<2028)vineta(g,f);else cierre11(g,f,L);
  }
