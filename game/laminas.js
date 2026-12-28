// 18Z · Las láminas del ilustrador que reemplazan dibujos hechos por código (B143). Solo DIBUJO: ninguna regla vive aquí.
//
//   tapa      el oficinista que sale de la alcantarilla, con su tapa: cuatro cuadros (los pasos son los de game/entradas.js)
//   hierro    la tapa y la boca solas, para antes y después
//   guitarra  las ocho poses del Guitarrazo de La Mon, y su acorde
//   derrame   el rastro verde de la calle; cartel, los dos papeles
// Las hojas y T las escribe `python3 arte/maquetas/encargo5/integra.py` desde arte/entregas/. No editar a mano entre las marcas.
// Cada recorte es [x, y, ancho, alto, x0, y0]: x0 e y0, en unidades del juego desde el ancla. Sin su hoja, el juego usa el dibujo de antes.
const Laminas=(()=>{
  /*laminas*/const T={tapa:[[1100,0,287,114,-80.0,-53.2],[736,0,362,150,-80.0,-69.8],[368,0,366,202,-80.0,-93.7],[0,0,366,351,-80.0,-161.5]],hierro:[[237,353,235,70,-54.1,-16.2],[474,353,235,65,-54.1,-15.3],[0,353,235,98,-54.1,-22.7]],guitarra:[[0,0,282,385,-68.3,-176.8],[284,0,283,385,-60.0,-176.8],[0,387,391,362,-126.8,-166.2],[393,387,541,360,-101.9,-165.3],[1229,0,433,382,-130.0,-175.5],[936,387,515,324,-119.0,-148.7],[569,0,207,385,-45.7,-176.8],[778,0,449,385,-102.4,-176.8]],acorde:[[0,772,200,67,-57.4,-22.9],[1122,537,351,117,-100.2,-48.0],[669,537,451,153,-128.8,-61.7],[0,0,672,277,-192.2,-107.4],[0,279,661,256,-188.8,-98.3],[674,0,643,273,-183.7,-106.9],[663,279,671,252,-191.7,-110.9],[0,537,667,233,-190.5,-117.7]],derrame:[[510,0,269,22,-62.0,-5.2],[0,0,237,43,-54.6,-9.8],[239,0,269,31,-62.0,-7.5]],cartel:[[249,45,345,313,-66.4,-60.2],[0,45,247,349,-47.5,-67.2]]};/*fin*/
  const DENS={tapa:2.17,hierro:2.17,guitarra:2.17,acorde:1.75,derrame:2.17,cartel:2.6};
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
     `n`: pasos desde que se soltó. El golpe cae en el 3 y ahí el juego se congela un instante: por eso el cuadro 4 parte en el 3 y no en el 4. */
  const POSE=[3,7,11,16,20,24];
  const pose=n=>n<POSE[0]?2:n<POSE[1]?3:n<POSE[2]?4:n<POSE[3]?5:n<POSE[4]?6:7;
  const carga=(k,quieto)=>quieto?0:Math.floor(k/18)%2;      // guitarra al hombro, rasgueo, y otra vez
  const guitarra=(ctx,hoja,i,z)=>pinta(ctx,hoja,'guitarra',i,0,4,z);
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
  return {pinta,sale,hierro,cuadroTapa,pose,carga,guitarra,acorde,rastro,letrero,papel,RASTRO,LETRERO,CIERRA,get T(){return T;}};
})();
