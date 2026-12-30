// 18Z · Jefes de la Gran Fonda Gran. MODULO de datos, reglas puras y dibujo; `demo.js` solo lo integra.
//
// E04 · El Emperador (guia 13). SATIRA DE FICCION: las frases son inventadas y nadie las dijo.
// 600 de salud. Ciclo de 480 pasos: 54 de aviso, 36 de carga, 144 con las medallas expuestas y 246 de
// reagrupacion, cuando llama hasta dos agentes. Fuera de la exposicion recibe un cuarto del daño (minimo 1).
// Al cruzar 300 se fija en 300 y hay UN relevo: no es una victoria, el mando cambia de manos.
const Jefes=(()=>{
  const EMPERADOR={id:'emperador',nombre:'EL EMPERADOR',hp:600,relevo:300,ciclo:480,aviso:54,carga:36,expuesto:144,regrupo:246,
    agentes:2,avance:12,dano:16,alcance:62,carril:27,entrada:360,      // entrada: la primera vez llega reagrupado, sin llamar a nadie
    grito:'¡HASTA AQUÍ LLEGÓ LA FIESTA!'};
  function fase(t){
    const E=EMPERADOR,k=((t%E.ciclo)+E.ciclo)%E.ciclo;
    return k<E.aviso?'aviso':k<E.aviso+E.carga?'carga':k<E.aviso+E.carga+E.expuesto?'expuesto':'regrupo';
  }
  // Un golpe: cuanto entra de verdad, en cuanto queda y si dispara el relevo. Nunca baja de 300.
  function golpe(hp,n,expuesto){
    const E=EMPERADOR,real=expuesto?n:Math.max(1,Math.round(n/4)),queda=Math.max(E.relevo,hp-real);
    return {real,hp:queda,relevo:hp>E.relevo&&queda===E.relevo};
  }
  const RELEVO=[
    {quien:'LA VIEJA LUCÍA',dice:'«¡Milico penca! ¡Pa’ la casa, al tiro!»'},
    {quien:'EL EMPERADOR',dice:'«Sí, mi amorcito».'}
  ];
  /* E05 · La Vieja Lucia: 850. Ronda de tres ataques: sacos, seguidoras y fuego. Bajo 340 la ronda SIGUIENTE
     invierte sacos y fuego. Todo aviso deja libre un carril de los tres. */
  const LUCIA={id:'lucia',nombre:'LA VIEJA LUCÍA',hp:850,furia:340,entrada:90,seguidoras:2,llamada:90,
    saco:{n:3,aviso:54,cada:24,pausa:60,radio:58,dano:12},
    fuego:{aviso:66,activo:36,recupera:132,largo:460,dano:16},
    carriles:[395,424,453],medio:17};
  const carrilDe=y=>LUCIA.carriles.reduce((m,c,i)=>Math.abs(y-c)<Math.abs(y-LUCIA.carriles[m])?i:m,0);
  const ordenDe=hp=>hp<LUCIA.furia?['fuego','seguidoras','sacos']:['sacos','seguidoras','fuego'];
  const DURA={sacos:LUCIA.saco.aviso+LUCIA.saco.cada*(LUCIA.saco.n-1)+LUCIA.saco.pausa,seguidoras:LUCIA.llamada,
    fuego:LUCIA.fuego.aviso+LUCIA.fuego.activo+LUCIA.fuego.recupera};
  function momento(d){
    if(d.espera>0)return 'entra';
    const q=d.orden[d.i];
    if(q!=='fuego')return q;
    return d.t<LUCIA.fuego.aviso?'aire':d.t<LUCIA.fuego.aviso+LUCIA.fuego.activo?'fuego':'recupera';
  }
  // El carril libre nunca es el que ocupa quien juega (hay que moverse) y va alternando: no se memoriza.
  const libreDe=(y,n)=>(carrilDe(y)+1+n%2)%3;
  // Tres sacos fijados al empezar: dos carriles amenazados y uno libre de punta a punta.
  function sacos(x,y,n){
    const libre=libreDe(y,n),c=carrilDe(y),otro=3-libre-c,S=LUCIA.saco,cap=v=>Math.max(60,Math.min(900,v));
    return {libre,lista:[[x,c],[x+(n%2?-105:105),otro],[x+(n%2?70:-70),c]].map(([sx,k],i)=>({x:cap(sx),y:LUCIA.carriles[k],cae:S.aviso+S.cada*i,hecho:false}))};
  }
  /* ---------- dibujo ----------
     El Emperador y los agentes salen del zombi de traje que ya existe: se cambia el material pixel a pixel
     y se les pone lo suyo encima. Una vez por imagen, en la carga. */
  const ALTO=570,DY=60,NEGRO='#0b090d',ORO='#f0bf45',ORO2='#a8741c';
  /*cuerpos*/const CUERPOS={paco:[[477,0,380,461,-87.6,-212.3],[859,0,292,456,-67.3,-210.0],[959,467,354,360,-81.6,-165.3],[460,467,497,404,-114.7,-186.0],[0,467,458,439,-105.5,-202.2],[0,0,475,465,-109.7,-214.1],[1153,0,316,447,-72.8,-205.8],[0,908,383,334,-88.5,-153.8],[385,908,383,334,-88.5,-153.8]],emperador:[[866,0,427,480,-105.2,-236.0],[0,553,334,480,-82.1,-236.0],[0,0,470,551,-115.5,-270.9],[0,1035,582,376,-143.1,-184.9],[472,0,392,487,-96.4,-239.4],[584,1035,505,336,-123.9,-165.2],[677,553,416,391,-102.3,-192.2],[336,553,339,456,-83.6,-224.2]],lucia:[[983,0,281,480,-68.8,-236.0],[0,560,247,480,-61.0,-236.0],[0,0,316,558,-77.7,-274.3],[249,560,372,475,-91.4,-233.5],[652,0,329,485,-80.6,-238.4],[623,560,283,433,-69.8,-212.9],[318,0,332,503,-81.6,-247.3],[908,560,334,361,-82.1,-177.5]],agente:[[251,569,333,392,-77.0,-180.2],[0,569,249,396,-57.1,-182.5],[951,569,448,377,-103.2,-173.3]],seguidora:[[586,569,363,388,-83.9,-178.4],[1047,0,245,397,-56.2,-182.5],[0,967,528,375,-121.7,-172.8]],relevo:[[0,0,338,567,-83.1,-278.8],[340,0,705,428,-173.1,-210.4]]};/*fin*/
  const rects=[[45,0,403,531],[556,0,328,531],[971,0,560,534]];
  let base=null,hechos={};

  /* ---------- los cuerpos propios (B158) ----------
     Hasta la B157 Paco, los dos jefes y su gente eran el zombie de traje y el obrero repintados aquí mismo, pixel a pixel, al cargar. Ahora cada cual trae sus poses
     dibujadas (arte/entregas/jefes/). Solo cambia el DIBUJO: la pose se lee del estado del combate y ninguna regla la mira. Miden lo mismo que antes. Si una hoja no llega,
     vuelve el cuerpo repintado de siempre: por eso ese código sigue más abajo. */
  const HOJA={paco:'paco-01',emperador:'emperador-01',lucia:'lucia-01',agente:'gente-01',seguidora:'gente-01',relevo:'gente-01'};
  const ALTOS={paco:212,emperador:236,lucia:236,agente:182,seguidora:182},DENS={paco:2.17,emperador:2.034,lucia:2.034,agente:2.17,seguidora:2.17,relevo:2.034};
  const USA={alameda:['paco-01'],fonda:['emperador-01','lucia-01','gente-01']},hojas={};
  const usa=id=>USA[id]||[],tiene=id=>!!hojas[HOJA[id]];
  // En la carga. Una hoja que falla o tarda se omite: la pelea no espera por un dibujo.
  async function trae(id,load){
    for(const f in hojas)if(!usa(id).includes(f))delete hojas[f];
    await Promise.all(usa(id).map(f=>Promise.race([load(f).then(img=>{hojas[f]=img;},()=>{}),new Promise(s=>setTimeout(s,4000))])));
  }
  // Recorte, tamaño y sitio de una pose, con los pies en el origen y mirando a la izquierda. `h` es el alto de pie: los letreros no saltan cuando se agacha.
  function cuerpo(id,n,z){
    const q=CUERPOS[id]?.[n],img=hojas[HOJA[id]];if(!q||!img)return null;
    const d=DENS[id];return {img,box:q.slice(0,4),w:q[2]/d*z,alto:q[3]/d*z,x:q[4]*z,y:q[5]*z+4,h:(ALTOS[id]||236)*z,adjust:0};
  }
  function pinta(ctx,id,n,z){const q=cuerpo(id,n,z);if(q)ctx.drawImage(q.img,...q.box,q.x,q.y,q.w,q.alto);return !!q;}
  /* Qué pose toca. `w`: cuenta de pasos de quien camina; `paso`: el reloj del combate; `lejos`: si todavía está caminando hacia quien juega.
     Paco     0-1 camina con el escudo · 2 lo planta · 3 empuja · 4 corre · 5 se le abre · 6 las manos vacías · 7 sentado con la carta · 8 sentado sin ella
     Emperador 0-1 desfila · 2 bastón en alto · 3 carga · 4 chasquea y llama · 5 sin aire, medallas colgando · 6 humillado · 7 de espaldas
     Lucía    0-1 camina · 2 mira al cielo · 3 ordena que caiga · 4 cachetes llenos · 5 se repone · 6 llama con el pañuelo · 7 de rodillas */
  const POSE_DE={
    paco(e,w,paso,lejos){
      const f=e.esc?.fase;
      if(!e.fase2)return f==='aviso'?2:f==='activo'?3:f==='expuesto'||e.abre>0?5:lejos?w&1:1;
      if(paso<e.pierde-150)return 5;                                    // el escudo se le acaba de ir
      return e.dash||f==='activo'?4:e.warn||e.rest||f||!lejos?6:w&1?6:4;
    },
    emperador(e,w,paso,lejos,d){const f=fase(d.t);return f==='aviso'?2:f==='carga'?3:f==='expuesto'?5:paso<d.llama+46?4:w&1;},
    lucia(e,w,paso,lejos,d){
      const m=momento(d),S=LUCIA.saco;
      return m==='sacos'?d.t<S.aviso-8?2:d.t<S.aviso+S.cada*(S.n-1)+12?3:w&1:m==='seguidoras'?d.t<54?6:w&1:m==='aire'||m==='fuego'?4:m==='recupera'?5:w&1;
    },
    agente:(e,w)=>e.cuerpo?1:e.attack?2:e.wind?0:w&1
  };
  POSE_DE.seguidora=POSE_DE.agente;
  const pose=(id,...q)=>POSE_DE[id](...q);
  function pol(g,pts,color,borde=6,tinta=NEGRO){
    g.beginPath();pts.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y));g.closePath();
    if(borde){g.lineJoin='round';g.lineWidth=borde*2;g.strokeStyle=tinta;g.stroke();}
    g.fillStyle=color;g.fill();
  }
  function material(img,como){
    const c=document.createElement('canvas');c.width=img.width;c.height=ALTO;
    const g=c.getContext('2d',{willReadFrequently:true});g.drawImage(img,0,0,img.width,ALTO-DY,0,DY,img.width,ALTO-DY);
    const D=g.getImageData(0,0,c.width,ALTO),d=D.data;
    for(let i=0;i<d.length;i+=4){
      if(d[i+3]<8)continue;
      const r=d[i],v=d[i+1],b=d[i+2],mx=Math.max(r,v,b),mn=Math.min(r,v,b),sat=mx?(mx-mn)/mx:0;
      if(mx<30)continue;
      const l=(r*.3+v*.59+b*.11)/255,y=Math.floor(i/4/c.width)-DY;
      const q=como({r,v,b,mx,sat,l,y,x:(i/4)%c.width});
      if(q){d[i]=q[0];d[i+1]=q[1];d[i+2]=q[2];}
    }
    g.putImageData(D,0,0);
    return [c,g];
  }
  // Donde cae la cabeza en cada pose, medido sobre el atlas: [corrimiento x, y]
  const POSE=[[0,0],[470,0],[1027,17]];
  function emperador(img){
    const [c,g]=material(img,({r,v,b,mx,sat,l,y})=>{
      if(r>120&&v<75&&b<80&&y>140&&y<300)return [150+90*l,24,38];                       // corbata: banda
      if(sat<.2&&mx>150&&y>90&&y<290)return [150+70*l,110+72*l,40+30*l];                 // camisa: pechera dorada
      if(r>v&&v>b&&sat>.45&&y>330)return [18+70*l,16+66*l,22+72*l];                      // botas negras
      if(sat<.26&&y<95&&mx>40)return [120*l+60,120*l+58,126*l+62];                       // pelo cano
      if(sat<.3)return [8+84*l,8+80*l,14+104*l];                                         // uniforme negro
      return null;
    });
    POSE.forEach(([dx,dy],k)=>{
      g.save();g.translate(dx,dy+DY);
      // capa, por detras del cuerpo
      g.globalCompositeOperation='destination-over';
      const s=k===2?[[232,82],[300,92],[392,150],[470,226],[486,330],[430,352],[404,300],[352,330],[300,230]]:[[214,86],[286,92],[340,170],[370,290],[392,404],[352,380],[330,418],[296,384],[270,250]];
      pol(g,s.map(([x,y])=>[k===1?Math.min(x,400):x,y]),'#7a1626');
      g.globalCompositeOperation='source-over';
      // charreteras, cordon y medallas
      const [hx,hy]=k===2?[258,98]:[280,98];
      pol(g,[[hx-34,hy-12],[hx+28,hy-6],[hx+36,hy+10],[hx-30,hy+8]],ORO,4);
      g.fillStyle=ORO2;for(let i=0;i<8;i++)g.fillRect(hx-28+i*8,hy+8,4,14);
      g.strokeStyle=ORO;g.lineWidth=5;g.beginPath();g.moveTo(hx-26,hy+10);g.quadraticCurveTo(hx-50,hy+66,hx-14,hy+88);g.stroke();
      const mx=k===2?300:252,my=k===2?152:150;
      for(let i=0;i<4;i++){
        const x=mx+(i%2)*24,y=my+(i>>1)*34;
        g.fillStyle=NEGRO;g.fillRect(x-9,y-9,18,14);g.fillStyle=['#2a5bb0','#cf2446','#e8e2d0','#3f8a4c'][i];g.fillRect(x-7,y-7,14,10);
        g.fillStyle=NEGRO;g.beginPath();g.arc(x,y+12,10,0,7);g.fill();g.fillStyle=ORO;g.beginPath();g.arc(x,y+12,7.5,0,7);g.fill();g.fillStyle='#fff0b8';g.fillRect(x-4,y+8,4,4);
      }
      // gorra alta con visera
      g.save();g.translate(168,42);g.rotate(-.1);
      pol(g,[[-66,-18],[-58,-54],[-8,-78],[62,-64],[78,-30],[66,0],[-54,2]],'#15151d');
      g.fillStyle='#2c2d3c';g.beginPath();g.moveTo(-50,-50);g.lineTo(-8,-70);g.lineTo(52,-60);g.lineTo(44,-50);g.lineTo(-8,-58);g.fill();
      pol(g,[[-58,-16],[68,-20],[66,2],[-54,6]],'#8e1a2b',4);
      g.fillStyle=ORO;g.fillRect(-56,-2,122,5);
      pol(g,[[-22,-44],[-10,-54],[2,-44],[0,-24],[-10,-18],[-20,-24]],ORO,4);g.fillStyle='#fff0b8';g.fillRect(-15,-44,6,8);
      pol(g,[[-58,4],[-88,22],[-70,30],[0,22],[40,8]],'#0d0d14');g.fillStyle='#5c6074';g.fillRect(-72,19,52,4);
      g.restore();
      // gafas oscuras y bigote cano
      pol(g,[[134,84],[182,80],[184,98],[174,110],[156,110],[150,98],[146,110],[134,106]],'#07070b',4);
      g.fillStyle='#7f8aa6';g.fillRect(158,87,16,4);g.fillRect(138,89,6,4);g.fillStyle=NEGRO;g.fillRect(182,84,26,5);
      pol(g,[[136,122],[160,116],[180,122],[176,130],[160,126],[140,131]],'#d9d6d0',3);
      g.restore();
    });
    return c;
  }
  function agente(img){
    const [c,g]=material(img,({r,v,b,mx,sat,l,y})=>{
      if(r>120&&v<75&&b<80&&y>140&&y<300)return [22,22,28];
      if(sat<.3&&mx>40&&y>86&&!(sat<.2&&mx>150))return [14+70*l,18+84*l,30+122*l];       // terno azul noche
      return null;
    });
    for(const [dx,dy] of POSE){
      g.save();g.translate(dx,dy+DY);
      pol(g,[[134,84],[182,80],[184,98],[174,110],[156,110],[150,98],[146,110],[134,106]],'#07070b',4);
      g.fillStyle='#c8d6ff';g.fillRect(158,87,16,4);g.fillRect(138,89,6,4);
      g.fillStyle=NEGRO;g.fillRect(182,84,20,5);
      g.strokeStyle='#e8e2d0';g.lineWidth=4;g.beginPath();for(let i=0;i<9;i++)g.lineTo(206+(i%2?6:-2),110+i*7);g.stroke();   // el cable del audifono
      g.restore();
    }
    return c;
  }
  function sarten(g){                                   // la mano queda en (0,0) y el sarten hacia arriba
    pol(g,[[-7,14],[7,14],[6,-62],[-6,-62]],'#6b4128',5);g.fillStyle='#a86d43';g.fillRect(-4,-56,3,62);
    g.fillStyle=NEGRO;g.beginPath();g.ellipse(0,-112,62,56,0,0,7);g.fill();
    g.fillStyle='#4a4f5e';g.beginPath();g.ellipse(0,-112,55,49,0,0,7);g.fill();
    g.fillStyle='#20232d';g.beginPath();g.ellipse(3,-109,44,38,0,0,7);g.fill();
    g.strokeStyle='#a4acc0';g.lineWidth=6;g.beginPath();g.arc(0,-112,48,3.5,4.8);g.stroke();
    g.fillStyle='#3a3e4b';g.beginPath();g.ellipse(14,-98,18,12,.4,0,7);g.fill();
  }
  // La Vieja Lucia: burdeo, perlas y pelo alto. Sus seguidoras: el mismo molde, en turquesa, con el pelo corto y claro.
  const TELA={lucia:{ch:[96,170,14,42,44,74],fa:[62,118,10,24,32,46],bajo:'#54102c',pelo:['#4b2a22','#74463a','#2f1812'],k:1},
    seguidora:{ch:[18,60,96,150,104,140],fa:[12,40,62,104,74,104],bajo:'#0f4a52',pelo:['#b98a3e','#e2bb6c','#7f5a22'],k:.62}};
  function dama(img,quien){
    const Q=TELA[quien],tono=(q,l)=>[q[0]+q[1]*l,q[2]+q[3]*l,q[4]+q[5]*l];
    const [c,g]=material(img,({r,v,b,mx,sat,l,y})=>{
      if(r>120&&v<75&&b<80&&y>140&&y<300)return [150+150*l,140+140*l,128+130*l];            // la corbata se vuelve blusa
      if(sat<.2&&mx>150&&y>90&&y<290)return null;                                        // blusa
      if(sat<.3&&y>372)return [70+92*l,84+100*l,52+66*l];                                // medias
      if(sat<.3&&y>250)return tono(Q.fa,l);                                // falda
      if(sat<.3&&y>86)return tono(Q.ch,l);                                 // chaqueta
      if(r>v&&v>b&&sat>.45&&y>330)return [26+70*l,18+50*l,28+62*l];                      // tacos
      return null;
    });
    POSE.forEach(([dx,dy],k)=>{
      g.save();g.translate(dx,dy+DY);
      g.globalCompositeOperation='destination-over';
      pol(g,k===2?[[196,250],[330,236],[372,330],[356,366],[150,356],[160,300]]:[[196,240],[318,236],[352,352],[330,374],[150,368],[166,300]],Q.bajo);
      g.globalCompositeOperation='source-atop';                                            // dobladillo
      g.strokeStyle=NEGRO;g.lineWidth=7;g.beginPath();for(let x=130,i=0;x<=500;x+=22,i++)g.lineTo(x,372+(i%2?7:-3));g.stroke();
      g.globalCompositeOperation='source-over';
      // pelo alto, de peluqueria, con su mecha cana
      g.save();if(Q.k<1){g.translate(188,92);g.scale(1.02,Q.k);g.translate(-188,-92);}
      g.beginPath();g.moveTo(126,74);g.bezierCurveTo(98,20,112,-46,176,-54);g.bezierCurveTo(244,-58,268,-4,250,54);g.bezierCurveTo(248,86,236,104,214,104);g.bezierCurveTo(212,84,204,72,190,70);g.bezierCurveTo(168,60,146,62,126,74);g.closePath();
      g.lineWidth=12;g.lineJoin='round';g.strokeStyle=NEGRO;g.stroke();g.fillStyle=Q.pelo[0];g.fill();
      g.lineCap='round';g.lineWidth=7;
      for(const [col,a] of [[Q.pelo[1],[132,54,126,0,166,-36]],[Q.pelo[2],[156,56,150,8,190,-34]],[Q.pelo[1],[182,58,186,12,214,-28]],[Q.pelo[2],[208,72,222,26,234,-6]],[Q.pelo[1],[222,92,242,56,246,20]]]){g.strokeStyle=col;g.beginPath();g.moveTo(a[0],a[1]);g.quadraticCurveTo(a[2],a[3],a[4],a[5]);g.stroke();}
      if(Q.k===1){g.strokeStyle='#cfc8c2';g.lineWidth=9;g.beginPath();g.moveTo(144,58);g.quadraticCurveTo(136,4,178,-40);g.stroke();}
      g.lineCap='butt';g.restore();
      // ceja de enojo, sombra de ojos, rouge, aro y collar de perlas
      g.fillStyle='#7a3f8e';g.fillRect(148,86,28,6);g.fillStyle=NEGRO;g.save();g.translate(160,80);g.rotate(.22);g.fillRect(-18,-3,36,6);g.restore();
      g.strokeStyle='#d01f45';g.lineWidth=5;g.beginPath();g.moveTo(138,124);g.quadraticCurveTo(154,116,176,124);g.stroke();
      const perla=(x,y,r)=>{g.fillStyle=NEGRO;g.beginPath();g.arc(x,y,r+3,0,7);g.fill();g.fillStyle='#fbf3e4';g.beginPath();g.arc(x,y,r,0,7);g.fill();g.fillStyle='#fff';g.fillRect(x-3,y-3,3,3);};
      perla(208,122,6);for(let i=0;i<7;i++)perla(188+i*8.5,(k===2?150:158)+Math.sin(i/6*Math.PI)*22,6);
      pol(g,[[258,150],[274,146],[278,160],[262,164]],ORO,4);                          // prendedor
      g.restore();
    });
    return c;
  }
  function preparar(img){if(base!==img){base=img;hechos={emperador:emperador(img),agente:agente(img),lucia:dama(img,'lucia'),seguidora:dama(img,'seguidora')};}return hechos;}
  const atlas=(id,img)=>preparar(img)[id];

  /* La escena del relevo, sobre el salon: Lucia sale de la grieta con la sarten. */
  function escena(ctx,pag,img){
    const golpea=pag>0,propio=tiene('emperador')&&tiene('relevo');
    ctx.save();
    const luz=ctx.createRadialGradient(660,330,20,660,330,520);
    luz.addColorStop(0,'#ff8a3a66');luz.addColorStop(.45,'#3a0f2acc');luz.addColorStop(1,'#07040cf2');
    ctx.fillStyle=luz;ctx.fillRect(0,0,960,540);
    ctx.fillStyle='#ff8a3a22';for(let i=0;i<7;i++){ctx.save();ctx.translate(680,380);ctx.rotate(-1.57+(i-3)*.3);ctx.fillRect(0,-9-i%2*6,620,18+i%2*12);ctx.restore();}
    if(propio)relevo(ctx,golpea);else viejos(ctx,golpea,img);
    if(golpea){
      ctx.save();ctx.translate(...(propio?CLONC:[452,132]));
      ctx.beginPath();for(let i=0;i<22;i++){const a=i*Math.PI/11,r=i%2?34:72;ctx.lineTo(Math.cos(a)*r,Math.sin(a)*r);}ctx.closePath();
      ctx.lineWidth=8;ctx.lineJoin='round';ctx.strokeStyle=NEGRO;ctx.stroke();ctx.fillStyle='#ffdc54';ctx.fill();
      ctx.rotate(-.12);ctx.font='21px Bungee, sans-serif';ctx.textAlign='center';ctx.fillStyle='#8c1b3f';ctx.fillText('¡CLONC!',0,9);
      ctx.restore();
    }
    ctx.restore();
  }
  // Con sus dibujos: él se encoge y la sartén le cae en la gorra. Ella va un paso más atrás, para que el golpe llegue arriba.
  const CLONC=[452,150];
  function relevo(ctx,golpea){
    const pon=(id,n,x,y,k,espejo)=>{ctx.save();ctx.translate(x,y);ctx.fillStyle='#120c1eb0';ctx.beginPath();ctx.ellipse(0,0,86*k,10*k,0,0,7);ctx.fill();if(espejo)ctx.scale(-1,1);pinta(ctx,id,n,k);ctx.restore();};
    pon('emperador',golpea?6:0,golpea?372:330,golpea?398:392,golpea?1.1:1.2,true);
    pon('relevo',golpea?1:0,golpea?594:690,golpea?376:392,1.22);
  }
  // Y mientras ella entra, él se va para la casa. Es solo dibujo: el rival ya no existe. `u`: de 0 a 1 en lo que dura la entrada.
  function seVa(ctx,u,paso,quieto){
    if(!tiene('emperador'))return;const m=quieto?0:Math.sin(paso*.3);
    ctx.save();ctx.globalAlpha=Math.min(1,(1-u)*4);ctx.translate(quieto?880:836+170*u,392-2*Math.abs(m));ctx.fillStyle='#120c1eb0';ctx.beginPath();ctx.ellipse(0,0,56,7,0,0,7);ctx.fill();ctx.rotate(.02*m);pinta(ctx,'emperador',7,.94);ctx.restore();
  }
  // Sin ellos, los cuerpos repintados.
  function viejos(ctx,golpea,img){
    const A=atlas('emperador',img),R=rects[golpea?1:0];
    // el Emperador, mirando a la derecha: al recibir el sartenazo se encoge y pierde la gorra de mando
    const h=golpea?222:286,w=R[2]*h/R[3];
    ctx.save();ctx.translate(golpea?380:330,392);
    ctx.fillStyle='#120c1eb0';ctx.beginPath();ctx.ellipse(0,0,76,10,0,0,7);ctx.fill();
    ctx.scale(-1,1);if(golpea)ctx.rotate(-.2);
    ctx.drawImage(A,...R,-w/2,-h,w,h);ctx.restore();
    // Lucia, de brazos adelante: la sarten en alto al amenazar y encima de la gorra al golpear
    const L=atlas('lucia',img),Q=rects[2],hl=292,wl=Q[2]*hl/Q[3],px=hl/Q[3],lx=golpea?650:690;
    ctx.save();ctx.translate(lx,392);
    ctx.fillStyle='#120c1eb0';ctx.beginPath();ctx.ellipse(0,0,96,11,0,0,7);ctx.fill();
    ctx.save();ctx.translate((1024-Q[0])*px-wl/2,(150+DY)*px-hl);ctx.rotate(golpea?-1.15:.12);ctx.scale(px,px);sarten(ctx);ctx.restore();
    ctx.drawImage(L,...Q,-wl/2,-hl,wl,hl);ctx.restore();
  }
  // El saco de papas: la sombra crece y al final cae. `k` va de 0 a 1 hasta el golpe.
  function dibujaSaco(ctx,q,k,z){
    ctx.save();ctx.translate(q.x,q.y);
    ctx.fillStyle='#ed231e'+(k>.6?'77':'44');ctx.beginPath();ctx.ellipse(0,0,58*z,15*z,0,0,7);ctx.fill();
    ctx.lineWidth=3;ctx.strokeStyle='#ffda65';ctx.setLineDash([12,8]);ctx.stroke();ctx.setLineDash([]);
    ctx.fillStyle='#07040ccc';ctx.beginPath();ctx.ellipse(0,0,(10+38*k)*z,(3+9*k)*z,0,0,7);ctx.fill();
    if(k>.62){
      const alto=430*(1-(k-.62)/.38);ctx.translate(0,-alto);ctx.scale(z,z);
      pol(ctx,[[-34,0],[-42,-30],[-34,-66],[-14,-78],[-18,-90],[18,-90],[14,-78],[36,-64],[42,-28],[32,0]],'#b98d55',4);
      ctx.fillStyle='#dcb47a';ctx.fillRect(-30,-62,10,48);ctx.fillStyle='#8a6335';ctx.fillRect(22,-58,10,50);
      ctx.fillStyle='#6b2430';ctx.fillRect(-15,-82,30,6);ctx.font='13px Bungee, sans-serif';ctx.textAlign='center';ctx.fillText('PAPAS',0,-30);
    }
    ctx.restore();
  }
  // Los carriles del fuego: dos en rojo y UNO libre, marcado en lima con su palabra.
  // B145 · La franja la dibujó el ilustrador (arte/entregas/fuego/carril-18.png: 18 cuadros de 460 x 32). Mis llamas grandes medían hasta 76 y el carril de
  // arriba está a 29: tapaban el que se podía pisar. Lo midió él. Ahora nada sale de su franja, y lo libre se dibuja al final. `t`: pasos desde que arde.
  function dibujaCarriles(ctx,x,dir,libre,activo,k,paso,quieto,hoja,t=0){
    const L=LUCIA.fuego.largo,h=27;
    ctx.save();ctx.translate(x,0);ctx.scale(dir,1);
    LUCIA.carriles.forEach((y,i)=>{
      if(i===libre)return;
      ctx.fillStyle='#ed231e44';ctx.fillRect(34,y-h/2,L-34,h);ctx.fillStyle='#ed231e88';ctx.fillRect(34,y-h/2,(L-34)*k,h);
      ctx.lineWidth=3;ctx.strokeStyle='#ffda65';ctx.strokeRect(34,y-h/2,L-34,h);
    });
    if(activo)LUCIA.carriles.forEach((y,i)=>{
      if(i===libre)return;
      if(hoja){const c=quieto?0:(Math.floor(Math.max(0,t)/2)+i*5)%18;ctx.drawImage(hoja,c%3*460,Math.floor(c/3)*32,460,32,0,y-16,460,32);return;}
      ctx.save();ctx.beginPath();ctx.rect(34,y-h/2,L-34,h);ctx.clip();for(let j=0;j<11;j++)Fuego.llama(ctx,60+j*38,y+11,14+j%3*2,quieto?0:paso,j*1.9+i*7);ctx.restore();      // sin la hoja: la llama de la calle, chica y recortada a su franja
    });
    const y=LUCIA.carriles[libre];ctx.lineWidth=3;ctx.strokeStyle='#b5f644';ctx.setLineDash([16,10]);ctx.strokeRect(34,y-h/2,L-34,h);ctx.setLineDash([]);
    ctx.restore();
    ctx.font='13px Bungee, sans-serif';ctx.textAlign='center';ctx.lineWidth=4;ctx.strokeStyle='#120e23';ctx.fillStyle='#d9ff7a';
    ctx.strokeText('LIBRE',x+dir*L*.55,y+5);ctx.fillText('LIBRE',x+dir*L*.55,y+5);
  }
  // C08 · El reloj del duelo corre en pasos de combate, nunca en tiempo de pared.
  const tren={
    mc:420, conductor:1240, limite:3600,
    fase(t){return t<54?'aire':t<144?'rima':t<192?'carga':t<204?'bajo':t<330?'acople':'respiro';},
    onda(d){return d.origen+d.dir*(d.t-54)*11;},
    golpe(e,n){return e.exp?n:Math.max(1,Math.round(n/(e.tren==='mc'?2:3)));},
    figura(c,img,i,x,y,h,dir=-1){
      c.save();c.translate(x,y);c.scale(-dir,1);
      c.drawImage(img,i%3*384,Math.floor(i/3)*384,384,384,-h/2,-h*489/512,h,h);c.restore();
    }
  };
  return {tren,LUCIA,carrilDe,ordenDe,DURA,momento,libreDe,sacos,sarten,dibujaSaco,dibujaCarriles,EMPERADOR,RELEVO,fase,golpe,preparar,atlas,rects,escena,HOJA,usa,trae,tiene,cuerpo,pinta,pose,seVa,get CUERPOS(){return CUERPOS;}};
})();
