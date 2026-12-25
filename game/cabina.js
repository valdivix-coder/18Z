// 18Z · C08 · La punta del tren: cabina, vía y frenada, mirados de costado como el resto del Metro.
// Escala: un luchador de pie mide 177 unidades (1,72 m), o sea 103 por metro. La cabina tiene 184 (1,8 m, estimado).
// Una sola perspectiva para todo: las líneas que se alejan van al mismo punto de fuga que las del piso del vagón. El riel queda
// 113 unidades bajo el piso, y su plano se ve en el mismo escorzo: por eso los durmientes se abren y los rieles corren a lo largo.
const Cabina=(()=>{
  const X0=966,FONDO=184,XF=X0+FONDO,PISO=381,FRENTE=540,VIA=494,CERCA=653,MANDO=X0+58,PALANCA=X0+146;
  const FUGA=[480,-376],hacia=(x,y,ref)=>FUGA[0]+(x-FUGA[0])*(y-FUGA[1])/(ref-FUGA[1]);
  const PASO=12;                                   // unidades de suelo por paso a velocidad 1
  const mod=(a,n)=>((a%n)+n)%n;
  function poli(c,pts,col,borde='#12121f',w=3){c.beginPath();pts.forEach(([x,y],i)=>i?c.lineTo(x,y):c.moveTo(x,y));c.closePath();if(col){c.fillStyle=col;c.fill();}if(borde){c.strokeStyle=borde;c.lineWidth=w;c.lineJoin='round';c.stroke();}}

  /* ---------- las reglas del freno: puras, por pasos ---------- */
  // Cada golpe suma fuerza y la fuerza se va sola. La palanca avanza con la fuerza que haya: apretar más seguido la baja antes.
  // Cuatro topes de trinquete: lo ganado no se pierde aunque se descanse. No hay derrota: solo tarda.
  const freno={
    nuevo:()=>({q:0,f:0,golpes:0,tope:0}),
    aprieta(d){d.golpes++;d.f=Math.min(3.2,d.f+1);},
    paso(d){                                       // devuelve true cuando pasa un tope del trinquete
      d.f*=.9;const antes=Math.floor(d.q*4);
      d.q=Math.min(1,Math.max(d.tope/4,d.q+.0056*d.f*(1-.25*d.q)-.0007));
      d.tope=Math.max(d.tope,Math.floor(d.q*4));return d.tope>antes;
    }
  };
  // La frenada es un frenado parejo: la distancia que falta es la parábola que termina en cero JUSTO con el andén en su sitio.
  const V={crucero:1,loca:1.55,frena:1.17},LLEGADA=340,TRAMO=V.frena*PASO*LLEGADA/2;
  const falta=t=>TRAMO*(1-Math.min(1,t/LLEGADA))**2;
  const ANDEN=[-660,1330];                        // de dónde a dónde llega el andén con el tren detenido

  /* ---------- lo que pasa afuera ---------- */
  function exterior(c,o){
    const T=tallerMetro(c),{b,grad,line,glow}=T,{izq,der,arr,aba}=o,W=der-izq;
    grad(izq,arr,W,72-arr,['#191633','#343567']);
    if(der>960){
      c.save();c.beginPath();c.rect(960,60,der-960,PISO-60);c.clip();c.translate(960,0);T.ciudad(o.cam+960);c.restore();
      if(o.anden!=null){c.save();c.beginPath();c.rect(960,0,der-960,VIA);c.clip();if(!Andenes.pinta(c,o.hoja,'parque',o.anden,960,der,o.nombre,2,...ANDEN))T.anden2(o.anden,960,der,o.nombre,...ANDEN);c.restore();}
      // El borde del terraplén: un muro bajo que corre con el suelo. Con andén, el muro es el del andén.
      const a=o.anden==null?null:[o.anden+ANDEN[0],o.anden+ANDEN[1]];
      for(const [u,v,and] of a?[[960,Math.min(der,a[0]),0],[Math.max(960,a[0]),Math.min(der,a[1]),1],[Math.max(960,a[1]),der,0]]:[[960,der,0]]){
        if(v<=u)continue;
        c.save();c.beginPath();c.rect(u,PISO-3,v-u,VIA-PISO+6);c.clip();
        if(and){grad(u,PISO,v-u,VIA-PISO,['#a79f9c','#6d6878','#39364c']);b(u,PISO,v-u,9,'#e9e2cf');b(u,PISO+9,v-u,4,'#ffd100');b(u,PISO+42,v-u,3,'#4b475c');}
        else{grad(u,PISO,v-u,VIA-PISO,['#6b667c','#4a4660','#2c293f']);b(u,PISO,v-u,8,'#8d889b');for(let k=0;k<12;k++){const x=u-(mod(o.px+u,240))+k*240;b(x+118,398,30,6,'#ffd58a');glow(x+133,402,38,'#ffb84e55');}}
        for(let x=u-mod(o.px+u,120);x<v;x+=120)b(x,PISO+13,3,VIA,'#24213660');
        c.restore();
      }
    }
    if(aba>VIA)via(c,o);
  }
  // La vía, acostada en el suelo. Línea 2 rueda sobre neumáticos: pista de rodado y riel a cada lado, y las barras guía por fuera.
  function via(c,o){
    const {b,grad,line}=tallerMetro(c),{izq,der,aba}=o,W=der-izq,f=mod(o.px,72);
    grad(izq,VIA,W,CERCA-VIA+34,['#29242f','#3b3440','#4a4149']);
    c.fillStyle='#6a5f61';for(let j=0;j<7;j++){const y=VIA+8+j*24;for(let x=izq-mod(o.px*1+j*31+izq,46);x<der;x+=46)c.fillRect(hacia(x,y,VIA)-hacia(izq,y,VIA)+izq,y,5+j*.5,3);}     // ripio
    const desde=FUGA[0]+(izq-FUGA[0])*(VIA-FUGA[1])/(CERCA-FUGA[1])-160,hasta=der+80;
    for(let x=desde-mod(desde+o.px,72);x<hasta;x+=72){                       // durmientes: se alejan hacia el punto de fuga
      const p=(u,y)=>[hacia(u,y,VIA),y];
      poli(c,[p(x,VIA+7),p(x+25,VIA+7),p(x+25,CERCA+8),p(x,CERCA+8)],'#7d7475',null);
      poli(c,[p(x,CERCA+8),p(x+25,CERCA+8),[hacia(x+25,CERCA+8,VIA),CERCA+17],[hacia(x,CERCA+8,VIA),CERCA+17]],'#3f3840',null);
    }
    const larga=(y,h,cs)=>{b(izq,y+h,W,4,'#15121c99');cs.forEach((q,i)=>b(izq,y+i*h/cs.length,W,h/cs.length+.5,q));};
    larga(VIA+34,9,['#b9b6bd','#8f8b97']);larga(VIA+51,6,['#eef1fa','#7c8092']);       // pista y riel del fondo
    larga(VIA+112,8,['#f4f6fd','#858a9d']);larga(VIA+130,14,['#c4c1c7','#97939f']);     // riel y pista de acá, más gruesos
    for(const [y,h] of [[VIA+16,5],[CERCA+2,9]]){                             // barras guía, levantadas sobre aisladores
      for(let x=izq-mod(o.px+izq,144);x<der;x+=144)b(x,y,7,h+9,'#2a2431');
      b(izq,y-4,W,h,'#d8b04a');b(izq,y-4,W,2,'#ffe08a');b(izq,y-4+h,W,3,'#4d3a22');
    }
    grad(izq,CERCA+30,W,Math.max(0,aba-CERCA-30),['#2d2834','#15121c']);b(izq,CERCA+30,W,4,'#58505c');
  }
  // Bajo el piso: el bastidor, los equipos y las ruedas, que giran con lo que avanza el suelo.
  function bajos(c,o){
    const {b,grad,pane}=tallerMetro(c),{izq}=o,fin=XF+30;
    if(o.arr<0){b(izq,-14,fin-90-izq,16,'#c9c5c8');b(izq,-14,fin-90-izq,4,'#efece6');b(izq,-1,fin-90-izq,3,'#3a374d');}
    if(o.aba<=FRENTE)return;
    grad(izq,FRENTE,fin-izq,20,['#8d8a99','#3c394e']);b(izq,FRENTE,fin-izq,4,'#ffd100');
    for(let x=140-Math.ceil((140-izq)/330)*330;x<XF-60;x+=330){
      if(x+190<izq)continue;pane(x,562,186,44,5,'#1a1826');pane(x+4,565,178,36,4,'#3b3850');for(let k=0;k<9;k++)b(x+16+k*18,572,8,22,'#24213a');
    }
    for(const x of [250,350,960,1060]){                                       // dos bogies a la vista, de dos ejes
      if(x+60<izq)continue;
      c.save();c.translate(x,CERCA-54);
      c.fillStyle='#0f0d17';c.beginPath();c.arc(0,0,52,0,7);c.fill();c.strokeStyle='#4b465a';c.lineWidth=3;c.beginPath();c.arc(0,0,44,0,7);c.stroke();
      c.fillStyle='#8f8b9c';c.beginPath();c.arc(0,0,27,0,7);c.fill();c.rotate(o.px/52);c.fillStyle='#4f4a60';for(let k=0;k<5;k++){c.rotate(Math.PI*2/5);c.beginPath();c.arc(0,-17,5,0,7);c.fill();}c.fillStyle='#d9d5df';c.beginPath();c.arc(0,0,8,0,7);c.fill();
      c.restore();
    }
    for(const x of [250,960])if(x+110>izq){pane(x-14,CERCA-74,128,20,6,'#12101c');pane(x-10,CERCA-71,120,13,5,'#5d5870');}
  }

  /* ---------- la cabina, en corte ---------- */
  function perfil(c,o){
    const T=tallerMetro(c),{b,grad,line,pane,glow}=T,x0=X0,xf=XF;
    if(o.anden==null||o.brilla){const g=c.createLinearGradient(xf+40,0,xf+430,0);g.addColorStop(0,'#fff0b0a0');g.addColorStop(1,'#fff0b000');poli(c,[[xf+38,336],[xf+480,300],[xf+480,640],[xf+38,372]],g,null);}      // el foco alumbra la vía
    // la trompa, con el agujero de la ventana lateral: por ahí se ve la ciudad que ya está pintada
    const g=c.createLinearGradient(0,-14,0,600);['#d9d5d0','#c2bec4','#8a8799','#5b576d','#2f2c42'].forEach((q,i)=>g.addColorStop(i/4,q));
    const piel=()=>{c.moveTo(x0-6,-14);c.lineTo(xf-74,-14);c.quadraticCurveTo(xf-22,-8,xf-4,44);c.lineTo(xf+32,250);c.lineTo(xf+44,306);c.lineTo(xf+44,520);c.lineTo(xf+26,606);c.lineTo(x0-6,606);c.closePath();},hoyo=()=>c.roundRect(x0+26,128,88,108,10);
    c.beginPath();piel();hoyo();c.fillStyle=g;c.fill('evenodd');c.strokeStyle='#12121f';c.lineWidth=4;c.beginPath();piel();c.stroke();
    b(x0,440,FONDO+42,12,'#ffd100');b(x0,452,FONDO+42,3,'#7a5f14');pane(xf+32,330,14,28,6,'#fff6c8');glow(xf+42,344,46,'#ffeaa0cc');pane(xf+30,560,26,16,4,'#1a1826');
    // por dentro
    c.save();c.beginPath();c.moveTo(x0,34);c.lineTo(xf-50,34);c.quadraticCurveTo(xf-18,40,xf-12,62);c.lineTo(xf+20,252);c.lineTo(xf+28,304);c.lineTo(xf+28,FRENTE);c.lineTo(x0,FRENTE);c.closePath();hoyo();c.clip('evenodd');
    grad(x0,34,260,348,['#232a44','#3a4468','#2c3452','#1c2138']);
    for(let y=62;y<PISO;y+=57)b(x0,y,260,2,'#1a1e33');for(let y=70;y<PISO;y+=57)for(let x=x0+14;x<xf+20;x+=42)b(x,y,3,3,'#6f7ba6');
    pane(x0+20,46,98,13,5,'#fff0c0');glow(x0+70,54,120,'#ffd98a55');
    pane(x0+126,146,22,46,4,'#12121f');b(x0+130,151,14,8,'#64ff9a');b(x0+130,164,14,8,'#ffc64d');b(x0+130,177,14,8,o.alarma?'#ff4438':'#5b2a33');
    c.strokeStyle='#12121f';c.lineWidth=4;c.beginPath();c.moveTo(x0+136,206);c.bezierCurveTo(x0+122,236,x0+152,240,x0+140,262);c.stroke();pane(x0+130,200,14,22,4,'#1a1a2a');
    grad(x0,PISO,260,159,['#4a5684','#36406a','#1d2340']);for(let y=PISO+7;y<FRENTE;y+=9)for(let x=x0-40+(y%2)*7;x<xf+40;x+=15)line(hacia(x,y,PISO),y,hacia(x,y,PISO)+6,y+3,'#8391c42e',2);
    c.restore();
    c.strokeStyle='#12121f';c.lineWidth=8;c.beginPath();hoyo();c.stroke();c.strokeStyle='#8a95be';c.lineWidth=2;c.beginPath();c.roundRect(x0+31,133,78,98,7);c.stroke();line(x0+46,140,x0+80,224,'#d7ecff30',12);
    poli(c,[[xf-14,58],[xf-2,50],[xf+34,250],[xf+20,252]],'#bfe9ffb0');line(xf-3,84,xf+17,204,'#ffffffb0',3);          // parabrisas, de canto
    // tabique y puerta abierta; el umbral va tendido en el piso
    for(const [d,w,col] of [[-7,13,'#12121f'],[-5,8,'#c9a24a']]){c.fillStyle=col;c.beginPath();c.moveTo(x0+d,383);c.lineTo(x0+d+w,383);c.lineTo(hacia(x0+d+w,FRENTE,PISO),FRENTE);c.lineTo(hacia(x0+d,FRENTE,PISO),FRENTE);c.fill();}
    poli(c,[[x0-9,20],[x0+7,20],[x0+7,PISO],[hacia(x0+7,398,PISO),398],[hacia(x0-9,398,PISO),398],[x0-9,PISO]],'#8f8d9d');b(x0-5,110,4,268,'#d8d5cf');
    poli(c,[[x0-9,20],[x0+7,20],[hacia(x0+7,470,PISO),104],[hacia(x0-9,470,PISO),104]],'#6b687c');
  }
  function butaca(c){
    const {b,pane}=tallerMetro(c),x=X0+22;
    b(x+22,392,12,34,'#12121f');pane(x+2,424,54,8,4,'#12121f');pane(x-4,300,20,74,8,'#12121f');pane(x-1,303,14,68,6,'#8d2138');pane(x-2,370,62,24,9,'#12121f');pane(x+1,373,56,18,7,'#b42c45');b(x+8,376,42,3,'#e8687a');
  }
  // `q`: 0 la palanca arriba, 1 abajo. `v`: la velocidad que marca el reloj.
  function tablero(c,{q=0,v=0,brilla=false,tiembla=0}){
    const {b,pane,glow,line}=tallerMetro(c),x=X0+112;
    poli(c,[[x+6,318],[x+86,296],[x+104,300],[x+118,446],[x+22,446]],'#27304e');
    poli(c,[[x-6,306],[x+74,276],[x+100,276],[x+104,300],[x+86,298],[x+4,324]],'#48558a');
    b(x+30,350,62,3,'#6f7ba6');for(let y=372;y<424;y+=9)b(x+40,y,50,4,'#161b30');
    for(let k=0;k<6;k++)b(x+14+k*11,336-k*2,7,6,['#ffc64d','#64ff9a','#ff5a4d','#ffc64d','#7fd8ff','#64ff9a'][k]);
    pane(x+70,238,38,42,6,'#12121f');c.fillStyle='#f6efd8';c.beginPath();c.arc(x+89,258,14,0,7);c.fill();c.strokeStyle='#e33b32';c.lineWidth=4;c.beginPath();c.arc(x+89,258,12,-.6,.7);c.stroke();
    const a=-3.6+4.1*Math.min(1,v/1.55);line(x+89,258,x+89+11*Math.cos(a),258+11*Math.sin(a),'#12121f',3);
    if(brilla)glow(x+48-52*q,272+18*q,60,'#ffe06a99');
    // el arco de la palanca, con sus cuatro topes
    c.strokeStyle='#12121f';c.lineWidth=9;c.beginPath();c.arc(x+34,314,24,-Math.PI/2-1.12,-Math.PI/2+.42);c.stroke();c.strokeStyle='#c5ff48';c.lineWidth=4;if(q>0){c.beginPath();c.arc(x+34,314,24,-Math.PI/2+.35-1.4*q,-Math.PI/2+.35);c.stroke();}
    c.save();c.translate(x+34,314);c.rotate(.35-1.4*q+tiembla);b(-5,-36,10,36,'#12121f');b(-3,-34,5,32,'#aab4d8');pane(-14,-56,28,25,8,'#12121f');pane(-11,-53,22,19,6,'#ff3b3b');b(-6,-51,12,4,'#ffb1a8');c.restore();pane(x+18,308,34,12,4,'#12121f');
  }
  // Jefes vencidos: quedan tendidos. `n` son los pasos desde el golpe: se doblan, caen y no se levantan.
  const TENDIDO={conductor:0,mc:1};
  function cuerpo(c,hojas,q,n,z,quieto){
    const mc=q.tipo==='mc',img=hojas[mc?'mc':'conductor'];
    if(n<26&&!quieto){Jefes.tren.figura(c,img,n<12?4:5,q.x,q.y,199*z,q.dir);return;}
    const k=199/384*z,cae=quieto?1:Math.min(1,(n-26)/7);
    c.save();c.translate(q.x,q.y);c.fillStyle='#0b0716a0';c.beginPath();c.ellipse(0,-8,104*z,19*z,0,0,7);c.fill();
    c.scale(q.dir<0?1:-1,1);c.drawImage(hojas.tendidos,400*TENDIDO[q.tipo],0,400,220,-200*k,-200*k+8*z-(1-cae)*34,400*k,220*k);c.restore();
  }
  return {X0,XF,MANDO,PALANCA,PASO,V,LLEGADA,TRAMO,ANDEN,freno,falta,hacia,exterior,bajos,perfil,butaca,tablero,cuerpo};
})();
