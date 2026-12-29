// 18Z · La Alameda hecha un caos (B141): la micro destrozada, autos quemándose, barricadas, humo, vidrios y papeles.
//
// ES SOLO FONDO: nada de esto choca, estorba, se guarda ni cuenta para la pelea. Va detrás de la franja donde se pelea (381 a 467) y lo que hay en el
// suelo es plano y opaco, para que no se confunda con lo que se recoge. Se mueve por pasos: la pausa lo congela. El fuego cambia de forma, no de
// brillo —nada parpadea—, y con movimiento reducido queda quieto.
// B157: todo lo botado, los puestos de la vereda, el humo y los papeles son del ilustrador (encargo nº 7). `calle-01` y PIEZAS los escribe
// `python3 arte/maquetas/encargo7/integra.py calle`: [x, y, ancho, alto, dx, dy], medido desde donde la pieza pisa. No editar a mano entre las marcas.
const Calle=(()=>{
  /*piezas*/const PIEZAS={"micro":[[0,0,734,320,-266.3,-212.7]],"sillas":[[441,1433,358,153,-120.0,-104.9]],"volantines":[[0,1433,331,160,-109.4,-106.2]],"choque":[[0,856,1028,202,-346.1,-134.4]],"verde":[[0,1060,413,196,-138.0,-134.4]],"rojo":[[415,1060,371,195,-123.5,-133.7]],"tambores":[[1079,322,203,275,-65.9,-186.6]],"fonda":[[0,322,1077,280,-359.2,-186.6]],"patrulla":[[294,604,392,211,-129.1,-140.5]],"vallas":[[0,1595,377,145,-124.7,-96.5]],"mote":[[1031,1433,159,151,-52.5,-99.8]],"flores":[[898,1258,186,165,-61.8,-109.3]],"lustrabotas":[[333,1433,106,154,-35.5,-102.6]],"paradero":[[0,604,292,250,-97.2,-166.0]],"farol":[[688,604,115,209,-38.3,-138.9]],"escano":[[801,1433,228,152,-76.3,-100.7]],"quiosco":[[788,1060,190,192,-63.2,-127.4]],"sopaipillas":[[1192,1433,133,146,-44.3,-96.9]],"tele":[[733,1258,163,172,-54.3,-114.3],[980,1060,121,181,-40.3,-120.3],[1222,1060,139,175,-46.3,-116.3],[1103,1060,117,181,-38.9,-120.3]],"carro":[[0,1258,189,173,-62.9,-114.9],[191,1258,175,173,-58.3,-114.9],[368,1258,182,173,-60.9,-114.9],[552,1258,179,173,-59.6,-114.9]],"humo":[[1063,1595,32,35,-10.7,-20.7],[697,1595,48,62,-16.1,-38.7],[621,1595,74,89,-24.7,-56.7],[379,1595,88,124,-29.4,-80.1],[469,1595,78,121,-26.1,-81.4],[549,1595,70,115,-23.4,-83.4]],"volantin":[[747,1595,52,51,-17.3,-16.6],[801,1595,54,51,-18.0,-16.6],[857,1595,51,51,-16.0,-16.6],[910,1595,47,51,-16.0,-16.6],[959,1595,48,51,-16.0,-16.6],[1009,1595,52,51,-17.3,-16.6]],"papel":[[1097,1595,49,26,-16.9,-11.5],[1148,1595,32,26,-12.9,-11.5],[1182,1595,51,26,-18.2,-11.5],[1235,1595,41,26,-14.2,-11.5],[1278,1595,44,26,-15.6,-11.5],[1324,1595,39,26,-8.2,-11.5]]},DENS=1.5;/*fin*/
  const PIE=399,TINTA='#160d1b';
  // [x del mundo, pieza, espejo, fuegos [dx, dy, tamaño], humo [dx, dy, tamaño]]. Todo es dibujo: nada choca. La micro se queda en el Santa Lucía,
  // porque desde su techo saltan dos; el choque va antes, frente a la Biblioteca. Entre 2330 y 2550 no va nada: es el lugar de la estatua viviente.
  const COSAS=[
    [716,'tambores',0,[[-20,-101,22],[38,-101,15]],null],
    [1118,'sillas',0,[[-58,-34,26]],[-56,-62,24]],
    [1586,'volantines',0,[],null],
    [2068,'verde',0,[[92,-52,36],[60,-62,18]],[92,-84,30]],
    [3526,'choque',0,[[1,-66,24]],[0,-86,34]],
    [4760,'micro',0,[[-195,-104,42],[-154,-99,24],[-219,-35,26],[-175,-181,34]],[-96,-206,40]],
    [5970,'rojo',1,[[-92,-52,38],[-62,-60,20]],[-92,-86,34]],
    [6476,'sillas',1,[[54,-34,30]],[52,-64,26]],
    [7452,'fonda',0,[[-314,-101,24],[-256,-101,16],[214,-101,20]],null],
    [7976,'verde',0,[[92,-52,40],[58,-62,22]],[96,-86,24]],
    [8363,'patrulla',0,[],null],
    [9113,'vallas',0,[[56,-30,34]],[60,-66,28]]
  ];
  // Los puestos de la vereda, sin nadie que los atienda. Van detrás de todo lo demás.
  const PUESTOS=[[1732,'mote'],[2604,'farol'],[2721,'flores'],[2925,'lustrabotas'],[3078,'escano'],[3975,'quiosco'],[4300,'farol'],[5105,'paradero'],[5768,'sopaipillas'],[6850,'farol']];
  const TECHO=PIE-196;                            // por donde se camina arriba de la micro
  const h=n=>{const s=Math.sin(n*127.1+31.7)*43758.5453;return s-Math.floor(s);};
  // Un recorte de la hoja: (x, y) es donde pisa. `n` puede ser el cuadro de una serie.
  function pieza(ctx,hoja,que,x,y,k=1,n=0){const q=PIEZAS[que]?.[n];if(!hoja||!q)return;ctx.drawImage(hoja,q[0],q[1],q[2],q[3],x+q[4]*k,y+q[5]*k,q[2]/DENS*k,q[3]/DENS*k);}
  const caja=que=>{const q=PIEZAS[que][0];return [q[4],q[5],q[2]/DENS,q[3]/DENS];};
  // El humo nace chico, crece y se deshace: seis cuadros que van siempre hacia adelante. Tres bocanadas a la vez, así nunca se corta.
  function humo(ctx,hoja,x,y,t,paso,semilla){
    if(!hoja)return;ctx.save();
    for(let i=0;i<3;i++){const u=(paso/210+i/3+semilla)%1,n=Math.min(5,Math.floor(u*6));ctx.globalAlpha=.8*Math.min(1,u*8)*Math.min(1,(1-u)*3.2);pieza(ctx,hoja,'humo',x+Math.sin(i*2.1+semilla*9)*t*.2-u*t*.5,y+12-u*t*1.5,t/26*(1+u*.35),n);}
    ctx.restore();
  }
  // Cuánto hay de todo, según el tramo: en La Moneda recién empieza; en la plaza ya no queda nada en su lugar.
  const cuanto=x=>Math.max(.35,Math.min(1,.35+x/6800*.65));
  function fondo(ctx,r,hoja){                     // detrás del velo del atardecer: lo que hay parado en la calle
    const cam=Math.round(r.cam);Patrio.alameda(ctx,r,PIE-2);
    for(const [mx,que] of PUESTOS){const x=mx-cam;if(x<-130||x>1090)continue;ctx.fillStyle='#120c1e7a';ctx.beginPath();ctx.ellipse(x,PIE-4,caja(que)[2]*.44,6,0,0,7);ctx.fill();pieza(ctx,hoja,que,x,PIE-4);}
    for(const [mx,que,al] of COSAS){
      const x=mx-cam;if(x<-430||x>1390)continue;
      const [x0,,w]=caja(que);ctx.save();ctx.translate(x,PIE);if(al)ctx.scale(-1,1);
      ctx.fillStyle='#120c1e8c';ctx.beginPath();ctx.ellipse(x0+w/2,-2,w*.47,que==='micro'?13:8,0,0,7);ctx.fill();
      if(que==='fonda')Patrio.pinta(ctx,'flamea'+Patrio.cuadro(r.reducido?0:r.paso||0,mx),62,-186);      // la bandera de la fonda sigue en pie: es la misma de toda la calle
      pieza(ctx,hoja,que,0,0);ctx.restore();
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
  function fuego(ctx,r,hoja){                          // encima del velo: la luz sale de aquí
    const cam=Math.round(r.cam),quieto=!!r.reducido,paso=quieto?0:r.paso||0,k=cuanto(cam+480);
    const g=ctx.createLinearGradient(0,170,0,398);g.addColorStop(0,'#ff6a1f00');g.addColorStop(1,'#ff6a1f'+Math.round(34*k).toString(16).padStart(2,'0'));ctx.fillStyle=g;ctx.fillRect(0,170,960,228);
    COSAS.forEach(([mx,que,al,fuegos,hu],i)=>{
      const x=mx-cam,l=al?-1:1;if(x<-430||x>1390)return;
      if(hu)humo(ctx,hoja,x+hu[0]*l,PIE+hu[1],hu[2],paso,h(i));
      fuegos.forEach(([dx,dy,t],j)=>{
        const fx=x+dx*l,fy=PIE+dy,s=i*3.1+j*1.7;
        Fuego.luz(ctx,fx,fy-t*.5,t*2.5);if(!j)Fuego.luz(ctx,x,PIE+6,t*3.1,.5);      // también se ilumina la calle
        Fuego.llama(ctx,fx,fy,t,paso,s);if(!quieto)Fuego.chispas(ctx,fx,fy,t,paso,s,t>30?6:3);
      });
    });
    if(quieto)return;
    ctx.save();                                   // pavesas y papeles que se lleva el viento, siempre por detrás de quienes pelean
    for(let i=0;i<Math.round(22*k);i++){const u=(paso/(240+h(i)*220)+h(i+.4))%1;ctx.globalAlpha=.85*Math.sin(Math.PI*u);ctx.fillStyle=i%3?'#ff9a3c':'#ffd27a';const s=1.6+h(i+.7)*1.8;ctx.fillRect(((h(i+.2)*1100-cam*.6-u*150)%1100+1100)%1100-60,392-u*(150+h(i+.9)*200),s,s);}
    for(let i=0;i<Math.round(9*k);i++){const v=1.1+h(i+5)*1.5,x=((h(i+6)*1200-cam-paso*v)%1200+1200)%1200-110,y=206+h(i+7)*150+Math.sin(paso*.031+i*2)*26;ctx.globalAlpha=.9;pieza(ctx,hoja,i%4?'papel':'volantin',x,y,1,(Math.floor(paso/9)+i)%6);}
    ctx.restore();
  }
  // Cuánto se oye el fuego desde aquí: manda la fogata más cercana, y las grandes se oyen de más lejos.
  const lumbre=(r,p)=>Math.max(0,...COSAS.filter(c=>c[3].length).map(([x,,,f])=>f[0][2]/42*(1-Math.abs(x-r.cam-p.x)/620)));
  return {fondo,suelo,fuego,lumbre,cuanto,pieza,caja,COSAS,PUESTOS,PIEZAS,TECHO,PIE};
})();
