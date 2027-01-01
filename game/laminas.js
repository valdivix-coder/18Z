// 18Z · Las láminas del ilustrador que reemplazan dibujos hechos por código (B143). Solo DIBUJO: ninguna regla vive aquí.
//
//   tapa      el oficinista que sale de la alcantarilla, con su tapa: cuatro cuadros (los pasos son los de game/entradas.js)
//   hierro    la tapa y la boca solas, para antes y después
//   guitarra  las ocho poses del Guitarrazo de La Mon, y su acorde
//   pedrito, tatan, tiaevelyn, eltono, falzate   las ocho poses del poder de cada uno (B153)
//   carta     los cuatro arcanos, el dorso, la chispa y dos estelas del Tarot
//   derrame   el rastro verde de la calle; cartel, los dos papeles
// Las hojas, T y P las escriben `arte/maquetas/encargo5/integra.py` y `arte/maquetas/encargo7/integra.py` desde arte/entregas/. No editar a mano entre las marcas.
// Cada recorte es [x, y, ancho, alto, x0, y0]: x0 e y0, en unidades del juego desde el ancla. Sin su hoja, el juego usa el dibujo de antes.
const Laminas=(()=>{
  /*laminas*/const T={tapa:[[1100,0,287,114,-80.0,-53.2],[736,0,362,150,-80.0,-69.8],[368,0,366,202,-80.0,-93.7],[0,0,366,351,-80.0,-161.5]],hierro:[[237,353,235,70,-54.1,-16.2],[474,353,235,65,-54.1,-15.3],[0,353,235,98,-54.1,-22.7]],guitarra:[[0,0,282,385,-68.3,-176.8],[284,0,283,385,-60.0,-176.8],[0,387,391,362,-126.8,-166.2],[393,387,541,360,-101.9,-165.3],[1229,0,433,382,-130.0,-175.5],[936,387,515,324,-119.0,-148.7],[569,0,207,385,-45.7,-176.8],[778,0,449,385,-102.4,-176.8]],acorde:[[0,772,200,67,-57.4,-22.9],[1122,537,351,117,-100.2,-48.0],[669,537,451,153,-128.8,-61.7],[0,0,672,277,-192.2,-107.4],[0,279,661,256,-188.8,-98.3],[674,0,643,273,-183.7,-106.9],[663,279,671,252,-191.7,-110.9],[0,537,667,233,-190.5,-117.7]],derrame:[[510,0,269,22,-62.0,-5.2],[0,0,237,43,-54.6,-9.8],[239,0,269,31,-62.0,-7.5]],cartel:[[249,45,345,313,-66.4,-60.2],[0,45,247,349,-47.5,-67.2]]};/*fin*/
  /*poses*/const P={pedrito:[[0,0,314,386,-72.4,-177.3],[316,0,313,386,-72.9,-177.3],[631,0,315,386,-72.4,-177.3],[948,0,364,386,-80.3,-177.3],[1314,0,360,386,-78.0,-177.3],[0,388,316,386,-72.4,-177.3],[318,388,315,385,-72.9,-177.3],[635,388,315,385,-72.9,-177.3]],tatan:[[321,0,316,386,-72.9,-177.3],[639,0,317,386,-73.4,-177.3],[958,0,316,386,-72.9,-177.3],[1276,0,370,386,-85.3,-177.3],[632,404,312,372,-72.0,-170.9],[0,0,319,402,-73.4,-184.7],[0,404,314,386,-72.4,-177.3],[316,404,314,386,-72.4,-177.3]],tiaevelyn:[[796,0,244,368,-56.3,-169.0],[580,0,214,384,-49.4,-176.4],[1355,0,319,299,-73.4,-137.2],[0,388,366,299,-74.7,-137.2],[368,388,422,299,-83.0,-137.2],[1042,0,311,336,-72.0,-154.3],[0,0,275,386,-63.7,-177.3],[277,0,301,386,-69.7,-177.3]],eltono:[[0,0,311,386,-71.5,-177.3],[313,0,312,386,-72.0,-177.3],[627,0,309,386,-71.1,-177.3],[938,0,356,386,-71.1,-177.3],[0,388,345,385,-72.4,-177.3],[347,388,314,385,-72.4,-177.3],[1296,0,314,386,-72.4,-177.3],[663,388,314,385,-72.4,-177.3]],falzate:[[0,0,297,386,-69.2,-177.3],[299,0,293,386,-67.4,-177.3],[594,0,295,386,-67.8,-177.3],[891,0,328,386,-69.2,-177.3],[1221,0,321,386,-70.6,-177.3],[0,388,311,386,-69.2,-177.3],[313,388,303,386,-69.7,-177.3],[618,388,302,386,-69.7,-177.3]],carta:[[0,0,96,130,-15.8,-21.4],[98,0,96,130,-15.8,-21.4],[196,0,96,130,-15.8,-21.4],[294,0,96,130,-15.8,-21.4],[392,0,96,130,-15.8,-21.4],[490,0,124,124,-20.4,-20.4],[132,132,126,46,-22.0,-7.9],[0,132,130,55,-22.0,-10.5]],soajane:[[322,0,294,386,-67.8,-177.3],[0,391,301,382,-69.7,-175.5],[720,391,338,375,-78.0,-172.2],[303,391,415,379,-95.9,-174.1],[939,0,373,383,-86.3,-175.9],[1314,0,334,383,-77.1,-175.9],[0,0,320,389,-73.8,-178.7],[618,0,319,386,-73.8,-177.3]],papito:[[0,0,332,383,-76.6,-175.9],[334,0,337,383,-78.0,-175.9],[1012,0,378,382,-87.2,-175.9],[965,385,442,381,-101.9,-175.5],[0,385,309,382,-71.5,-175.5],[311,385,325,382,-75.2,-175.5],[638,385,325,382,-75.2,-175.5],[673,0,337,383,-78.0,-175.9]],abuela:[[326,0,327,386,-75.2,-177.3],[1275,0,295,382,-67.8,-175.5],[784,391,351,371,-80.7,-170.4],[326,391,456,373,-105.2,-171.3],[0,391,324,378,-74.7,-174.1],[0,0,324,389,-74.7,-179.2],[972,0,301,384,-69.7,-176.8],[655,0,315,385,-72.9,-177.3]],fiera:[[727,0,321,386,-74.3,-177.3],[331,408,322,382,-74.3,-175.5],[0,0,394,406,-90.9,-186.5],[998,408,405,370,-93.6,-170.4],[655,408,341,379,-78.4,-174.1],[396,0,329,390,-75.7,-179.2],[0,408,329,385,-75.7,-176.8],[1050,0,337,386,-77.5,-177.3]]};/*fin*/
  Object.assign(T,P);
  /*levanta*/const V={suelo:[[379,1090,379,116,-87.3,-53.5],[0,924,343,164,-79.0,-75.1],[704,692,374,209,-86.4,-96.3],[641,0,254,339,-58.3,-155.8],[0,1090,377,120,-86.9,-54.9],[345,924,339,164,-78.1,-75.1],[334,692,368,210,-85.0,-96.3],[897,0,259,339,-59.7,-155.8]],ventana:[[686,924,269,158,-62.0,-72.8],[0,692,332,230,-76.7,-106.0],[367,388,365,291,-84.1,-134.1],[323,0,316,385,-73.0,-177.4],[957,924,270,152,-62.4,-70.1],[734,388,331,246,-76.7,-113.4],[0,388,365,302,-84.6,-138.7],[0,0,321,386,-74.0,-177.9]],puno:[[334,0,164,153,-51.2,-48.1],[0,0,166,162,-51.9,-50.6],[168,0,164,156,-51.2,-48.8],[500,0,147,143,-46.2,-45.0],[0,308,116,118,-36.2,-36.9],[385,308,94,84,-29.4,-26.2]],patada:[[649,0,165,142,-76.3,-39.7],[337,164,162,137,-75.0,-37.9],[501,164,156,134,-73.2,-37.2],[659,164,150,124,-71.3,-34.1],[267,308,116,99,-60.7,-26.6],[614,308,72,60,-46.9,-14.1]],roto:[[168,164,167,138,-52.5,-43.1],[0,164,166,142,-51.9,-44.4],[118,308,147,116,-46.2,-36.2],[481,308,131,81,-41.2,-25.6],[688,308,96,56,-30.0,-17.5],[786,308,70,30,-21.9,-9.4]]};/*fin*/
  let golpes=null;
  // Quien estaba tirado, y quien sale por la vitrina: oficinista arriba, obrero abajo. El lienzo ya está en sus pies y mira a la izquierda.
  function levanta(ctx,hoja,serie,heavy,n,z){const q=V[serie]?.[(heavy?4:0)+n];if(q&&hoja)ctx.drawImage(hoja,q[0],q[1],q[2],q[3],q[4]*z,q[5]*z,q[2]/2.17*z,q[3]/2.17*z);}
  // El golpe que llega: seis cuadros en lo que dura la chispa (0,16 s). `u` va de 0 a 1 y `dir` dice hacia dónde iba.
  function golpe(ctx,que,u,dir){const q=V[que]?.[Math.max(0,Math.min(5,Math.floor(u*6)))];if(!q||!golpes)return false;ctx.save();if(dir<0)ctx.scale(-1,1);ctx.drawImage(golpes,q[0],q[1],q[2],q[3],q[4],q[5],q[2]/1.6,q[3]/1.6);ctx.restore();return true;}
  const DENS={pedrito:2.17,tatan:2.17,tiaevelyn:2.17,eltono:2.17,falzate:2.17,soajane:2.17,papito:2.17,abuela:2.17,fiera:2.17,carta:140/46,tapa:2.17,hierro:2.17,guitarra:2.17,acorde:1.75,derrame:2.17,cartel:2.6};
  function pinta(ctx,hoja,serie,i,x=0,y=0,k=1){const q=T[serie]?.[i];if(!q||!hoja)return;const d=DENS[serie];ctx.drawImage(hoja,q[0],q[1],q[2],q[3],x+q[4]*k,y+q[5]*k,q[2]/d*k,q[3]/d*k);}

  /* ---------- la alcantarilla ----------
     El ancla de los cuadros es el suelo bajo los zapatos, tres unidades más arriba de donde aparece. La boca y la tapa apoyada caen ahí mismo cuando se dibujan solas. */
  const BOCA=[-3.3,-21],APOYADA=[32,-36.5],HASTA=[24,34,53,66],CIERRA=[72,106];
  const cuadroTapa=t=>HASTA.findIndex(h=>t<h);
  function sale(ctx,hoja,t,z){const i=cuadroTapa(t);pinta(ctx,hoja,'tapa',i<0?3:i,0,-3*z,z);}      // el lienzo ya está en sus pies y mira a la izquierda
  // `t`: pasos desde que se abrió, o null. `dibujado`: el cuerpo que sale ya trae su propio hierro, y aquí no se repite.
  function hierro(ctx,hoja,x,y,z,t,lado,dibujado){
    if(dibujado)return;ctx.save();ctx.translate(x,y);ctx.scale(-lado*z,z);
    if(t==null||t>=CIERRA[1])pinta(ctx,hoja,'hierro',0,...BOCA);
    else{const u=Math.max(0,Math.min(1,(t-CIERRA[0])/(CIERRA[1]-CIERRA[0]-6))),s=u*u*(3-2*u);pinta(ctx,hoja,'hierro',1,...BOCA);pinta(ctx,hoja,'hierro',u<1?2:0,APOYADA[0]+(BOCA[0]-APOYADA[0])*s,APOYADA[1]+(BOCA[1]-APOYADA[1])*s);}
    ctx.restore();
  }

  /* ---------- el Guitarrazo ----------
     `n`: pasos desde que se soltó. El golpe cae en el 3 y ahí el juego se congela un instante: por eso el cuadro 4 parte en el 3 y no en el 4. Los otros cinco poderes siguen la misma cuenta. */
  const POSE={lamon:[3,7,11,16,20],pedrito:[3,7,11,16,20],tiaevelyn:[3,7,11,16,20],tatan:[3,8,11,19,22],eltono:[3,9,15,18,21],falzate:[3,9,15,18,21],soajane:[3,8,12,17,22],papito:[3,8,12,17,22],abuela:[3,8,12,17,22],fiera:[3,8,12,17,22]};      // Tatán espera la segunda tanda con los brazos arriba; el rayo no suelta la mano mientras se ve
  const pose=(n,id='lamon')=>{const i=POSE[id].findIndex(h=>n<h);return i<0?7:i+2;};
  const carga=(k,quieto,id='lamon')=>quieto?0:id==='lamon'?Math.floor(k/18)%2:k<26?0:1;      // La Mon rasguea, y otra vez; los demás preparan y después apuntan
  // Marca de tela sucia. Centros en la hoja original, independientes de la escala y del sentido.
  function mancha(ctx,x,y,r,angulo){
    ctx.save();ctx.translate(x,y);ctx.rotate(angulo);ctx.scale(r,r);
    ctx.fillStyle='#93631d';ctx.beginPath();
    ctx.moveTo(-1,0);ctx.quadraticCurveTo(-1,-.62,-.46,-.55);
    ctx.bezierCurveTo(-.1,-1.25,.28,-.55,.57,-.61);
    ctx.bezierCurveTo(1.19,-.58,1,.38,.52,.44);
    ctx.bezierCurveTo(.17,.94,-.23,.34,-.52,.42);
    ctx.quadraticCurveTo(-1,.52,-1,0);ctx.fill();
    ctx.fillStyle='#bd912c';ctx.beginPath();ctx.ellipse(-.22,-.15,.54,.28,-.28,0,Math.PI*2);ctx.fill();
    ctx.beginPath();ctx.arc(.88,-.81,.14,0,Math.PI*2);ctx.fill();
    ctx.restore();
  }
  const tela=[[293,170,17,-.38],[633,175,17,-.45],[1049,128,17,.23]];

  /* ---------- las poses de los otros cinco (B153) ----------
     Puntos medidos por el ilustrador en su celda de 768 x 640, con los pies en (384, 600) y 440 px de alto. Aquí, en unidades del juego. */
  const punto=([x,y])=>[(x-384)*177/440,(y-600)*177/440+4];
  const CORONILLA=[[382,160],[380,160],[381,160],[379,160],[392,176],[369,170],[388,160],[373,160]].map(punto);      // de Tatán: ahí va la aureola, que la dibuja el juego
  const MANO={eltono:[[588,252],[577,238]].map(punto),falzate:[[586,245],[574,240]].map(punto)};
  const origen=(id,edad)=>MANO[id][edad<6?0:1];      // de dónde sale el rayo

  function cuerpo(ctx,hoja,id,i,z){
    pinta(ctx,hoja,id==='lamon'?'guitarra':id,i,0,4,z);
    if(id!=='papito'||!hoja||!tela[i])return;
    const [x,y,r,a]=tela[i],q=P[id][i],d=DENS[id];
    mancha(ctx,(q[4]+(x-q[0])/d)*z,4+(q[5]+(y-q[1])/d)*z,r*z/d,a);
  }
  /* ---------- el Tarot de Pedrito ----------
     Un solo proyectil, que mide el motor; aquí se ven tres cartas. Salen de la palma y en 22 pasos alcanzan al proyectil de verdad. `d`: cuánto lleva recorrido;
     `tope`: a qué distancia estaba el primero de la fila: antes de tocarlo, ninguna carta lo pasa. `mano`: qué cara va primero en este lanzamiento. */
  const PALMA=[94,-136],LLEGAN=22;
  function tarot(ctx,hoja,{edad,d,tope,mano,dir},quieto){
    const u=quieto?1:Math.min(1,edad/LLEGAN),s=u*(2-u),x=quieto?Math.max(d,PALMA[0]):Math.max(d,Math.min(Math.max(PALMA[0]+(163-PALMA[0])*u,d),Math.max(30,tope-14))),y=PALMA[1]+(-99-PALMA[1])*s,k=.78+.22*s;
    for(const j of [-1,1,0]){const X=x-Math.abs(j)*22*s,Y=y+j*31*s;
      ctx.save();ctx.translate(X,Y);if(quieto||edad>=3)pinta(ctx,hoja,'carta',quieto?6:6+Math.floor(edad/3)%2,-25,0,k);
      ctx.scale(dir,1);ctx.rotate(dir*(j*.2+(quieto?0:.09*Math.sin(edad*.5+j*2))));pinta(ctx,hoja,'carta',(mano+j+1)%4,0,0,k);ctx.restore();}      // los arcanos nunca se ven al revés
  }
  function acorde(ctx,hoja,i,x,y,dir,z){ctx.save();ctx.translate(x,y);ctx.scale(dir*z,z);pinta(ctx,hoja,'acorde',i);ctx.restore();}

  /* ---------- la pista del V-17 ----------
     Un rastro que nadie explica. Es solo fondo: a ras de suelo, sin brillo ni movimiento, para que nadie lo confunda con algo que se recoge. */
  const RASTRO=[[1988,484,0,1],[6010,483,1,.78],[7038,484,2,1]],LETRERO={x:7024,y:297};      // hilo en la cuneta, charco frente al GAM, gotas en la plaza
  function rastro(ctx,hoja,cam){ctx.save();ctx.globalAlpha=.83;for(const [x,y,i,k] of RASTRO)if(x>cam-90&&x<cam+1050)pinta(ctx,hoja,'derrame',i,x-cam,y,k);ctx.restore();}
  function letra(ctx,txt,x,y,cuerpo,ancho,color){ctx.font=cuerpo+'px Bungee,Impact,sans-serif';ctx.fillStyle=color;ctx.textAlign='center';ctx.fillText(txt,x,y,ancho);}
  function letrero(ctx,hoja,cam){                      // el cartón detrás de la valla de la plaza
    const x=LETRERO.x-cam;if(!hoja||x<-90||x>1050)return;ctx.save();ctx.translate(x,LETRERO.y);ctx.rotate(-3*Math.PI/180);pinta(ctx,hoja,'cartel',0);
    letra(ctx,'AGUA LIMPIA',0,-26,15,112,'#3a1430');letra(ctx,'¡AHORA!',0,-3,20,112,'#8a1420');ctx.restore();
  }
  // El papel de la llave. `lineas`: lo que alguien escribió abajo. Vive en Los Héroes y en Toesca.
  function papel(ctx,hoja,x,y,k,giro,lineas){
    if(!hoja)return;ctx.save();ctx.translate(x,y);ctx.rotate(giro);ctx.scale(k,k);pinta(ctx,hoja,'cartel',1);letra(ctx,'V-17',0,-44,16,80,'#fff1d2');lineas.forEach((t,i)=>letra(ctx,t,0,33+i*15,13,80,'#3a1430'));ctx.restore();
  }
  return {mancha,pinta,sale,hierro,cuadroTapa,pose,carga,cuerpo,acorde,CORONILLA,origen,tarot,rastro,letrero,papel,RASTRO,LETRERO,CIERRA,levanta,golpe,get golpes(){return golpes;},set golpes(h){golpes=h;},get T(){return T;},get V(){return V;}};
})();
