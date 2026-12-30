// 18Z · Los cuatro poderes que vienen (B146): La Soa Jané, El Papito, La Abuela y La Fiera. Reglas y dibujo juntos.
//
//   guagua   «Guaguazo»                 una burbuja con una guagua muerta de la risa rebota en hasta tres zombis
//   panal    «Pañal sucio»              un pañal en arco: pega al caer, deja una nube y a los dos segundos vuelve a pegar
//   plumas   «Plumita»                  cinco plumas en abanico; las cosquillas cortan el ataque
//   gallina  «Lanzamiento de gallina»   picotea tres veces al primero, y vuelve muy digna
//
// B159 a B162 · La Soa Jané, El Papito y La Abuela ya pelean con lo suyo: su línea está en PERSONAJES y su objeto en `objeto-<id>-01` (GUAGUA, PANAL, PLUMAS). La Fiera todavía no se elige: en el
// sitio de PRUEBAS se prueba con un cuerpo prestado y el arte de sus láminas (`python3 arte/maquetas/nuevos/recorta.py juego`). La receta: plan/LUCHADORES.md.
//
// Aquí no se toca a nadie: `demo.js` pasa un MUNDO con los rivales alcanzables, dónde está quien lanza y `pega(e,daño,dir)`. Todo va en coordenadas del
// mundo (pantalla + `piso`), así que nada camina con la cámara. Un paso son 1/60 de segundo.
const Nuevos=(()=>{
  const PODERES={
    guagua:{damage:20,reach:300,width:40,rebota:190,hasta:3,vel:15,push:0},
    panal:{damage:18,reach:220,width:40,rx:90,ry:34,dura:120,push:0},
    plumas:{damage:14,reach:260,width:20,abre:.24,vel:16,calma:1.2,push:0},
    gallina:{damage:12,reach:300,width:40,pica:3,cada:12,vel:13,push:0}
  };
  // `cuerpo`: quien lo presta mientras se prueba.
  const GENTE={
    fiera:{nom:'La Fiera',power:'Lanzamiento de gallina',ability:'gallina',tip:'Tres picotazos al de enfrente',color:'#ffb24a',cuerpo:'lamon'}
  };
  const prestado=(id,grilla)=>{const g=GENTE[id],c=grilla.find(q=>q.id===g.cuerpo);return {...c,...g,nuevo:id};};
  const es=t=>t in PODERES;

  /* ---------- reglas ---------- */
  const vivo=e=>e.hp>0,mx=(M,e)=>e.x+M.piso;
  // El más cercano de los que cumplen. Desempata por orden de llegada: siempre el mismo con la misma escena.
  const cerca=(l,f)=>l.filter(f).reduce((m,e)=>!m||e.d<m.d?e:m,null)?.e||null;
  const medidos=(M,x,y)=>M.rivales().filter(vivo).map(e=>({e,dx:mx(M,e)-x,dy:e.y-y,d:Math.hypot(mx(M,e)-x,e.y-y)}));
  const deFrente=(c,M,S)=>cerca(medidos(M,c.W0,c.Y0),q=>q.dx*c.dir>=0&&q.dx*c.dir<=S.reach*c.zz&&Math.abs(q.dy)<=S.width);
  function lanza(c,M){
    const S=PODERES[c.type];Object.assign(c,{W0:M.x+M.piso,Y0:M.y,zz:M.hondo(M.y),W:M.x+M.piso+c.dir*30,Y:M.y,estado:'va',desde:0,toco:[],pico:0});
    c.blanco=c.type==='plumas'?null:deFrente(c,M,S);
    if(c.type==='panal'){c.cx=c.blanco?mx(M,c.blanco):c.W0+c.dir*S.reach*c.zz;c.cy=c.blanco?c.blanco.y:c.Y0;c.llega=Math.max(9,Math.round(Math.abs(c.cx-c.W0)/15));}
  }
  // (el centro de la nube se llama cx, cy: `X` es del árbol de El Boris, y `demo.js` planta un ciprés donde lo vea)
  const cambia=(c,e)=>{c.estado=e;c.desde=c.age;};
  // Avanza hacia un punto a `v` por paso. true: llegó.
  function ve(c,x,y,v){const dx=x-c.W,dy=y-c.Y,d=Math.hypot(dx,dy);if(dx)c.mira=Math.sign(dx);if(d<=v){c.W=x;c.Y=y;return true;}c.W+=dx/d*v;c.Y+=dy/d*v;return false;}
  const PASO={
    guagua(c,M,S){
      if(c.estado!=='va')return c.age-c.desde>=LUEGO.guagua;
      if(!c.blanco||!vivo(c.blanco)||!M.rivales().includes(c.blanco)){                       // se quedó sin blanco: busca otro, o sigue de largo
        c.blanco=c.toco.length?siguiente(c,M,S):deFrente(c,M,S);
        if(!c.blanco){if(c.toco.length||Math.abs(c.W-c.W0)>=S.reach*c.zz)cambia(c,'revienta');else c.W+=c.dir*S.vel;return false;}
      }
      const b=c.blanco;if(!ve(c,mx(M,b),b.y,S.vel)){if(c.age>180)cambia(c,'revienta');return false;}
      c.golpe=c.age;c.toco.push(b);M.pega(b,S.damage,c.mira||c.dir);M.suena('burbuja',b.x);
      c.blanco=c.toco.length<S.hasta?siguiente(c,M,S):null;if(!c.blanco)cambia(c,'revienta');
      return false;
    },
    panal(c,M,S){
      const nube=()=>{for(const q of medidos(M,c.cx,c.cy))if((q.dx/(S.rx*c.zz))**2+(q.dy/(S.ry*c.zz))**2<=1){M.pega(q.e,S.damage,Math.sign(q.dx)||c.dir);c.toco.push(q.e);}};
      if(c.age===c.llega){cambia(c,'nube');nube();M.suena('plaf',c.cx-M.piso);}
      if(c.age===c.llega+S.dura){cambia(c,'aclara');nube();M.suena('plaf2',c.cx-M.piso);}
      return c.estado==='aclara'&&c.age-c.desde>=LUEGO.panal;
    },
    plumas(c,M,S){
      const f=Math.min(S.reach,c.age*S.vel)*c.zz;
      if(c.estado==='va')for(const q of medidos(M,c.W0,c.Y0)){
        const d=q.dx*c.dir;if(d<0||d>f||Math.abs(q.dy)>S.width+S.abre*d||c.toco.includes(q.e))continue;
        c.toco.push(q.e);(c.roces??=[]).push([q.e,c.age]);M.pega(q.e,S.damage,c.dir);if(!q.e.jefe&&!q.e.tren){q.e.cool=Math.max(q.e.cool||0,S.calma);q.e.cosquillas=M.paso+Math.round(S.calma*60);}
      }
      if(c.estado==='va'&&f>=S.reach*c.zz)cambia(c,'cae');
      return c.estado==='cae'&&c.age-c.desde>=LUEGO.plumas;
    },
    gallina(c,M,S){
      const b=c.blanco,sigue=b&&vivo(b)&&M.rivales().includes(b);
      if(c.estado==='va'){
        if(b&&!sigue)cambia(c,'vuelve');
        else if(b?ve(c,mx(M,b)-c.dir*16,b.y,S.vel):(c.W+=c.dir*S.vel,c.mira=c.dir,Math.abs(c.W-c.W0)>=S.reach*c.zz))cambia(c,b?'pica':'vuelve');
      }
      if(c.estado==='pica'){
        if(sigue){c.W=mx(M,b)-c.dir*16;c.Y=b.y;}
        if((c.age-c.desde)%S.cada===0&&sigue){c.pico++;c.golpe=c.age;c.toco.push(b);M.pega(b,S.damage,c.dir);M.suena('pico',b.x);}
        if(!sigue&&c.age>c.desde||c.pico>=S.pica)cambia(c,'vuelve');
      }else if(c.estado==='vuelve'&&(ve(c,M.x+M.piso-c.dir*34,M.y,S.vel*.9)||c.age-c.desde>90))cambia(c,'posada');
      return c.estado==='posada'&&c.age-c.desde>=LUEGO.gallina;
    }
  };
  const LUEGO={guagua:96,panal:24,plumas:34,gallina:30};      // cuánto dura el DIBUJO después del último golpe, en pasos
  const siguiente=(c,M,S)=>cerca(medidos(M,c.W,c.Y),q=>!c.toco.includes(q.e)&&Math.abs(q.dx)<=S.rebota*c.zz&&Math.abs(q.dy)<=60);
  // Un paso de lo que ya se lanzó. Queda en c.fin cuando no hay nada más que hacer ni que dibujar.
  const paso=(c,M)=>{if(PASO[c.type](c,M,PODERES[c.type]))c.fin=true;};

  /* ---------- dibujo ---------- */
  const HOJAS={soajane:'objeto-soajane-01',papito:'objeto-papito-01',abuela:'objeto-abuela-01'},hojaDe=h=>HOJAS[h.id]||'nuevos-01';let hoja=null;const DENS=2.2,TINTA='#140d1c';
  /*guagua*/const GUAGUA={burbuja:[[587,267,162,164,-35.9,-37.7],[751,267,164,164,-37.3,-37.7],[917,267,164,164,-37.3,-37.7],[0,510,163,164,-37.3,-38.2],[0,676,174,117,-40.0,-26.8],[165,510,162,159,-37.7,-37.3]],sentada:[[675,510,110,137,-25.9,-61.9]],gatea:[[787,510,145,126,-33.6,-59.1]],estela:[[949,676,118,82,-38.6,-15.7],[715,676,232,100,-82.9,-24.4],[329,510,344,144,-124.2,-32.8],[555,0,483,246,-162.9,-50.8],[0,0,553,265,-193.2,-62.3],[0,267,585,241,-211.7,-52.5],[176,676,537,115,-220.2,-23.6],[0,795,455,82,-194.7,-18.6]]};/*fin*/
  /*panal*/const PANAL={vuelo:[[862,430,143,98,-39.8,-24.9],[596,430,131,106,-34.6,-24.5],[0,553,144,97,-41.6,-22.5],[729,430,131,102,-37.7,-23.1]],abre:[[731,248,186,125,-42.3,-51.8]],nube:[[0,430,222,121,-56.9,-55.1],[0,0,331,246,-76.0,-111.7],[543,248,186,151,-40.1,-68.2]],estela:[[146,553,91,75,-39.6,-2.1],[239,553,141,72,-62.4,-2.1],[382,553,152,68,-67.5,-29.3],[397,248,144,160,-63.8,-71.1]],gotas:[[224,430,370,118,-80.7,-72.4],[0,248,395,180,-86.2,-100.6],[333,0,373,226,-88.0,-121.9]]};/*fin*/
  /*plumas*/const PLUMAS={vuelo:[[224,151,132,58,-30.0,-13.2],[552,0,106,106,-24.1,-24.1],[377,0,62,124,-14.1,-28.2],[660,0,106,106,-24.1,-24.1]],dobla:[[441,0,109,114,-24.8,-26.1]],cae:[[0,0,117,149,-26.6,-33.9],[119,0,129,149,-29.3,-33.9],[250,0,125,149,-28.4,-33.9]],estela:[[358,151,167,58,-65.3,-13.2],[527,151,172,55,-67.2,-12.5],[768,0,178,72,-69.6,-16.4],[50,151,172,69,-67.2,-15.7]],chispa:[[701,151,48,51,-10.9,-11.6],[948,0,55,72,-12.5,-16.4],[751,151,52,30,-11.8,-6.8],[1005,0,70,72,-15.9,-16.4],[805,151,52,19,-11.8,-4.3],[0,151,48,72,-10.9,-16.4]]};/*fin*/
  /*piezas*/const T={burbuja:[0,0,163,163,-37.0,-37.0],guagua:[165,0,101,138,-23.0,-31.4],panal:[268,0,114,98,-25.9,-22.3],pluma:[384,0,132,95,-30.0,-21.6],gallina:[518,0,128,152,-29.1,-34.5],volando:[648,0,185,158,-42.0,-35.9]};/*fin*/
  const suave=u=>{u=Math.max(0,Math.min(1,u));return u*u*(3-2*u);},azar=n=>{const s=Math.sin(n*127.1+31.7)*43758.5453;return s-Math.floor(s);};
  function pinta(ctx,n,x,y,k=1,a=0,kx=1){const q=T[n];if(!q||!hoja)return;ctx.save();ctx.translate(x,y);if(a)ctx.rotate(a);ctx.scale(k*kx,k);ctx.drawImage(hoja,q[0],q[1],q[2],q[3],q[4],q[5],q[2]/DENS,q[3]/DENS);ctx.restore();}
  // Un recorte de la hoja propia. `lado`: hacia dónde va, con el dibujo hecho hacia la derecha.
  function corta(ctx,q,x,y,k=1,lado=1,a=0){if(!q||!hoja)return;ctx.save();ctx.translate(x,y);ctx.scale(lado*k,k);if(a)ctx.rotate(a);ctx.drawImage(hoja,q[0],q[1],q[2],q[3],q[4],q[5],q[2]/DENS,q[3]/DENS);ctx.restore();}
  const sombra=(ctx,x,y,rx,a=.5)=>{const g=ctx.globalAlpha;ctx.globalAlpha=g*a;ctx.fillStyle='#120c1e';ctx.beginPath();ctx.ellipse(x,y+1,rx,rx*.24,0,0,7);ctx.fill();ctx.globalAlpha=g;};
  const estrellas=(ctx,x,y,n,col,quieto)=>{if(quieto||n>9)return;const u=1-(1-n/9)**2;ctx.globalAlpha=1-n/10;ctx.lineCap='round';for(let j=0;j<10;j++){const f=j*Math.PI/5+.2,r=(16+44*u)*(j%2?1:.7);ctx.lineWidth=j%2?7:4;ctx.strokeStyle=col[j%col.length];ctx.beginPath();ctx.moveTo(x+Math.cos(f)*r*.5,y+Math.sin(f)*r*.5);ctx.lineTo(x+Math.cos(f)*r,y+Math.sin(f)*r);ctx.stroke();}ctx.globalAlpha=1;};
  const DIBUJA={
    guagua(c,ctx,M,z,quieto){
      const t=c.age,g=c.golpe==null?99:t-c.golpe,x=c.W-M.piso,y=c.Y,alto=84+(quieto?0:36*Math.max(0,1-t/7)),m=c.mira||c.dir,Y=y-alto*z;      // sale de las manos y baja a la altura del golpe
      // La estela y el aro van por fuera de la burbuja: crecen al salir y con cada rebote, salpican al pegar y se deshacen al final.
      if(c.estado==='va'){
        const tramo=g===99?t:g-6,b=quieto?0:Math.sin(t*.45)*5,pega=g<6&&!quieto;sombra(ctx,x,y,24*z);
        if(!quieto)corta(ctx,GUAGUA.estela[pega?4:Math.min(3,Math.floor(tramo/3))],x,Y-(pega?0:b*z),z,m);
        corta(ctx,GUAGUA.burbuja[pega?4:quieto?0:Math.floor(t/5)%4],x,Y-(pega?0:b*z),z,m,quieto||pega?0:Math.sin(t*.3)*.12);return;
      }
      // Revienta en gotas; la guagua cae sentada, aplaude y se va gateando. Nunca le pasa nada.
      const n=t-c.desde,cae=Math.min(1,Math.max(0,n-5)/10),va=quieto?0:Math.max(0,n-52),hacia=Math.sign(c.W0-c.W)||-c.dir,xx=x+hacia*va*1.5,sale=Math.max(0,Math.min(1,(LUEGO.guagua-n)/12));
      if(!quieto&&n<15)corta(ctx,GUAGUA.estela[n<5?4:n<10?6:7],x,Y,z,m);
      ctx.globalAlpha=sale;sombra(ctx,xx,y,17*z);
      if(n<9&&!quieto){corta(ctx,GUAGUA.burbuja[n<4?4:5],x,Y+(n<4?0:(n-4)*4*z),z,m);ctx.globalAlpha=1;return;}
      const salta=quieto||n<15||va?0:Math.abs(Math.sin((n-15)*.3))*6,abajo=y-(quieto?0:(1-cae*cae)*(alto-34)+salta)*z;
      if(va)corta(ctx,GUAGUA.gatea[0],xx,y-Math.abs(Math.sin(va*.25))*3*z,z,hacia,Math.sin(va*.25)*.05);
      else corta(ctx,GUAGUA.sentada[0],xx,abajo,z,hacia,quieto?0:Math.sin(n*.3)*.05);
      if(!va&&n>15&&!quieto)for(const l of [-1,1]){const q=(n*.12+l*.25)%1;ctx.globalAlpha=1-q;ctx.fillStyle='#ffcf61';ctx.font=`${Math.round(17*z)}px Bungee,Impact,sans-serif`;ctx.textAlign='center';ctx.fillText('♪',xx+l*30*z,y-(66+q*26)*z);}
      ctx.globalAlpha=1;
    },
    panal(c,ctx,M,z,quieto,delante){
      const S=PODERES.panal,x=c.cx-M.piso,zz=c.zz,x0=c.W0-M.piso;
      if(c.estado==='va'){                           // gira en el aire, con su olor detrás; la estela sigue la curva
        if(!delante)return;const u=quieto?.6:c.age/c.llega,X=x0+(x-x0)*u+c.dir*62*(1-u)*z,suelo=c.Y0+(c.cy-c.Y0)*u,Y=suelo-(108*(1-u)+74*4*u*(1-u)+10)*z;sombra(ctx,X,suelo,20*z);
        if(!quieto&&u>.12)corta(ctx,PANAL.estela[Math.min(3,Math.floor(u*4))],X,Y,z,c.dir);
        corta(ctx,PANAL.vuelo[quieto?0:Math.floor(c.age/3)%4],X,Y,z,c.dir);return;
      }
      const n=c.age-c.llega,fin=c.estado==='aclara'?c.age-c.desde:-1,a=fin<0?Math.min(1,.35+n/14):Math.max(0,1-fin/LUEGO.panal),g=fin<0?n:fin;
      if(!delante){                                  // el borde es exactamente lo que pega
        ctx.globalAlpha=a*.8;ctx.fillStyle='#7fae1c40';ctx.strokeStyle='#c8f04a';ctx.lineWidth=2.5;ctx.setLineDash([9,8]);ctx.beginPath();ctx.ellipse(x,c.cy,S.rx*zz,S.ry*zz,0,0,7);ctx.fill();ctx.stroke();ctx.setLineDash([]);
        // La nube se levanta detrás de los cuerpos: crece, llena, respira y se deshace. Así nunca tapa la pelea.
        const k=quieto?1:fin<0?.7+.3*suave(n/16)+.03*Math.sin(n*.09):1+fin*.012,cual=fin>=8?2:n<10&&!quieto?0:1;
        ctx.globalAlpha=a*.92;corta(ctx,PANAL.nube[cual],x,c.cy-20*zz,zz*k,c.dir);
        ctx.globalAlpha=1;sombra(ctx,x,c.cy+4*zz,30*zz,.45*a);ctx.globalAlpha=a;corta(ctx,PANAL.abre[0],x,c.cy+8*zz,zz*(quieto||g>8?1:1.16-.02*g),c.dir);ctx.globalAlpha=1;return;
      }
      estrellas(ctx,x,c.cy-24*zz,g,['#d7ff5a','#fff6db','#8a6a1c'],quieto);
      if(quieto)return;                              // por delante solo suben burbujas
      const v=n%30/30;ctx.globalAlpha=a*.75*Math.sin(v*Math.PI);corta(ctx,PANAL.gotas[Math.floor(n/30)%2],x,c.cy-v*16*zz,zz,c.dir);
      if(fin>=0){ctx.globalAlpha=a*.6;corta(ctx,PANAL.gotas[2],x,c.cy-fin*.8*zz,zz,c.dir);}
      ctx.globalAlpha=1;
    },
    plumas(c,ctx,M,z,quieto,delante){                // salen del abanico girando, cada una con su estela; la que toca se dobla en la cara y al final caen planeando
      const S=PODERES.plumas,t=c.age,cae=c.estado==='cae'?t-c.desde:0,d=quieto?S.reach*.8:Math.min(S.reach,t*S.vel),sale=1-Math.min(1,d/S.reach),u=quieto?0:suave(cae/LUEGO.plumas);
      for(let j=0;j<5;j++){
        const l=(j-2)/2;if(delante!==(l>0))continue;const lejos=d*(1-.07*Math.abs(l)),x=c.W0-M.piso+c.dir*(lejos+58*sale)*z,ancho=l*(S.width*.8+S.abre*.86*lejos),va=quieto?0:Math.sin(cae*.2+j)*18*(cae?1:0);
        const y=c.Y0+ancho*z,alto=(66+80*sale*sale)*(1-u)+9*u;sombra(ctx,x+va,y,15*z,.35);
        if(cae&&!quieto){ctx.globalAlpha=Math.min(1,(LUEGO.plumas-cae)/9);corta(ctx,PLUMAS.cae[(j+Math.floor(cae/12))%3],x+va,y-alto*z,z*.8,c.dir,Math.sin(cae*.2+j)*.3);if(cae<9)corta(ctx,PLUMAS.chispa[Math.floor(cae/3)*2+j%2],x+c.dir*22*z,y-alto*z,z,c.dir);ctx.globalAlpha=1;continue;}
        if(!quieto&&t>2){ctx.globalAlpha=.9;corta(ctx,PLUMAS.estela[Math.min(3,j)],x-c.dir*8*z,y-alto*z,z*Math.min(1,.45+t*.06),c.dir);ctx.globalAlpha=1;}
        const n=quieto?0:Math.floor(t/2)+j;corta(ctx,PLUMAS.vuelo[3-n%4],x,y-alto*z,z*(delante?1.02:.92),c.dir,quieto?0:Math.floor(n/4)*2.7);      // el giro son cuatro dibujos y media vuelta
      }
      if(delante&&!quieto)for(const [e,n] of c.roces||[]){const k=t-n;if(k>15)continue;const h=M.hondo(e.y);ctx.globalAlpha=Math.min(1,(16-k)/5);corta(ctx,PLUMAS.dobla[0],e.x-c.dir*(16+Math.sin(k*1.1)*6)*h,e.y-(116+Math.sin(k*.9)*5)*h,h*(k<3?.8+.12*k:1.1),c.dir,Math.sin(k*1.1)*.22);ctx.globalAlpha=1;}
    },
    gallina(c,ctx,M,z,quieto){
      const t=c.age,x=c.W-M.piso,y=c.Y,m=c.estado==='pica'?c.dir:c.mira||c.dir,g=c.golpe==null?99:t-c.golpe,ala=quieto?0:Math.sin(t*.9);
      if(c.estado==='posada'){const n=t-c.desde;ctx.globalAlpha=Math.min(1,(LUEGO.gallina-n)/8);sombra(ctx,x,y,19*z);ctx.save();ctx.translate(x,y-28*z);ctx.scale(c.dir,1);pinta(ctx,'gallina',0,0,z,quieto?0:Math.sin(n*1.4)*.07*Math.max(0,1-n/16));ctx.restore();ctx.globalAlpha=1;return;}      // se sacude, muy digna
      const pica=c.estado==='pica'&&g<8&&!quieto?Math.sin(g/8*Math.PI):0,alto=c.estado==='pica'?128:104;sombra(ctx,x,y,22*z);
      ctx.save();ctx.translate(x+m*pica*17*z,y-(alto-pica*14+ala*4)*z);ctx.scale(m,1);pinta(ctx,'volando',0,0,z,pica*.3-.06+ala*.05,1);ctx.restore();
      if(!quieto)for(let j=0;j<5;j++){const q=(t*.03+azar(j))%1;ctx.globalAlpha=.9*(1-q);ctx.fillStyle='#fffdf4';ctx.save();ctx.translate(x-m*(14+azar(j+2)*46*q)*z,y-(alto-10-q*62-azar(j+5)*18)*z);ctx.rotate(q*6+j);ctx.fillRect(-4,-1.6,8,3.2);ctx.restore();}
      ctx.globalAlpha=1;if(c.estado==='pica')estrellas(ctx,x+m*26*z,y-112*z,g,['#ffe14a','#fff6db','#ff7a3a'],quieto);
    }
  };
  // `delante` false: antes que los cuerpos (el charco del pañal, las plumas del fondo). Lo demás va por encima.
  const PARTE={panal:1,plumas:1};
  function dibuja(ctx,c,M,delante,quieto){if(!hoja||(!delante&&!PARTE[c.type]))return;ctx.save();DIBUJA[c.type](c,ctx,M,M.hondo(c.Y??c.Y0),quieto,delante);ctx.restore();}
  // Lo que lleva en la mano mientras carga; crece y se mece. Igual que `Poderes.enMano`.
  function enMano(ctx,tipo,n,x,y,k,quieto){
    const u=Math.min(1,.4+n/14),b=quieto?0:Math.sin(n*.16)*3*u,[q,e,dx,dy,a]={gallina:['gallina',.9,30,-26,0]}[tipo]||[];if(!q)return;      // la burbuja, el pañal y las plumas ya vienen en sus poses
    pinta(ctx,q,x+dx*k,y+(dy+b)*k,e*u*k,a+(quieto?0:Math.sin(n*.11)*.08));
  }
  return {PODERES,GENTE,prestado,es,hojaDe,lanza,paso,vive:c=>!c.fin,LUEGO,dibuja,enMano,pinta,listo:t=>!!hoja&&es(t),get hoja(){return hoja;},set hoja(v){hoja=v;},get T(){return T;},get GUAGUA(){return GUAGUA;},get PANAL(){return PANAL;},get PLUMAS(){return PLUMAS;}};
})();
