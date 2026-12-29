// 18Z · Lo chileno, uno solo para todo el juego (B154): la bandera como es, las guirnaldas, los volantines, los adornos y la comida.
//
// ES SOLO FONDO: nada choca, estorba ni se guarda. Lo del suelo y las paredes va con la calle (`x del mundo - cam`). La bandera flamea con sus tres
// cuadros y NUNCA se dibuja al revés: el azul va siempre junto al asta. Se mueve por pasos: la pausa lo congela, y con movimiento reducido queda quieto.
// Las hojas `patrio-01` y `comida-01` y sus tablas las escribe `python3 arte/maquetas/encargo7/integra.py patrio`. No editar a mano entre las marcas.
const Patrio=(()=>{
  /*piezas*/const PIEZAS={"vol0":[514,326,106,109,-31.5,32.1,1.7],"vol1":[622,326,106,109,-31.5,32.1,1.7],"vol2":[730,326,106,109,-31.5,32.1,1.7],"vol3":[838,326,106,109,-31.5,32.1,1.7],"volperfil":[1460,326,66,106,-21.5,30.3,1.7],"volcable":[132,439,116,99,-34.4,34.4,1.7],"carrete":[250,439,104,96,-32.1,29.7,1.7],"volcortado":[917,439,86,73,-24.4,22.6,1.7],"extendida":[345,0,213,144,-62.6,42.4,1.7],"flamea0":[1528,326,130,106,-1.9,62.0,1.7],"flamea1":[1660,326,130,106,-1.9,62.0,1.7],"flamea2":[1792,326,130,106,-1.9,62.0,1.7],"colgada":[0,0,136,201,-40.0,0.4,1.7],"interior0":[138,0,99,181,-30.6,106.6,1.7],"interior1":[239,0,104,181,-30.6,106.6,1.7],"gastada":[0,439,130,106,-1.9,62.0,1.7],"escarapela":[1329,439,44,56,-12.9,16.5,1.7],"copihue":[1082,439,52,67,-15.3,-2.0,1.7],"remolino":[1136,439,50,67,-14.7,19.4,1.7],"farol":[870,439,45,76,-13.2,-2.5,1.7],"chupalla":[1188,439,77,67,-22.6,19.7,1.7],"espuela":[1375,439,66,36,-19.4,10.6,1.7],"cacho":[1005,439,75,73,-22.1,21.5,1.7],"herradura":[1267,439,60,60,-17.6,17.6,1.7],"banderines":[356,439,512,86,0,0,1.6],"triangulos":[0,326,512,111,0,0,1.6],"ampolletas":[946,326,512,107,0,0,1.6],"laurel":[0,203,2048,121,0,0,1.6]},COMIDA={"empanada":[124,324,142,87,-23.7,14.3,3],"terremoto":[0,0,121,181,-20.2,29.8,3],"choripan":[0,324,122,97,-20.3,16.0,3],"completo":[123,0,226,159,-37.5,26.5,3],"sopaipilla":[253,183,146,108,-24.3,18.0,3],"anticucho":[351,0,146,146,-24.5,24.2,3],"mote":[148,183,103,128,-17.2,21.2,3],"chicha":[0,183,146,139,-24.3,23.0,3]};/*fin*/
  let hoja=null,platos=null;
  function dibuja(ctx,h,q,x,y,k){if(!h||!q)return;const [sx,sy,w,al,x0,y1,e]=q;ctx.drawImage(h,sx,sy,w,al,x+x0*k,y-y1*k,w/e*k,al/e*k);}
  const pinta=(ctx,n,x,y,k=1)=>dibuja(ctx,hoja,PIEZAS[n],x,y,k),plato=(ctx,n,x,y,k=1)=>dibuja(ctx,platos,COMIDA[n],x,y,k);
  const cada=n=>n==='laurel'?1280:320;
  // Una tira que se repite. Con `a` y `b` (del mundo) va solo entre esos dos puntos, y ahí se corta derecho en el poste.
  function tira(ctx,n,cam,y,a=-1e9,b=1e9){
    const q=PIEZAS[n];if(!hoja||!q)return;
    const [sx,sy,w,al,,,e]=q,L=cada(n),o=Math.round(cam*2)/2,x0=Math.max(0,a-o),x1=Math.min(960,b-o);if(x1<=x0)return;
    const base=a>-1e8?a:0;
    for(let k=Math.floor((x0+o-base)/L);base+k*L-o<x1;k++){
      const x=base+k*L-o,i=Math.max(x,x0),f=Math.min(x+L,x1);if(f>i)ctx.drawImage(hoja,sx+(i-x)*e,sy,Math.min(w-(i-x)*e,(f-i)*e),al,i,y,f-i,al/e);
    }
  }
  // La bandera en su asta. Origen: el pie. `gastada`: la del final del recorrido, después de la batalla.
  const cuadro=(paso,x)=>Math.floor((paso+Math.abs(x)*.7)/11)%3;
  function mastil(ctx,x,pie,alto,paso,gastada=false,semilla=0){
    ctx.fillStyle='#120c1e8c';ctx.beginPath();ctx.ellipse(x,pie,13,4,0,0,7);ctx.fill();
    ctx.fillStyle='#1b1424';ctx.fillRect(x-3.5,pie-alto+50,7,alto-50);ctx.fillStyle='#8d7f95';ctx.fillRect(x-1.5,pie-alto+50,2,alto-50);
    pinta(ctx,gastada?'gastada':'flamea'+cuadro(paso,semilla),x,pie-alto+62);
  }
  /* La Alameda del 17: entre mástil y mástil, una guirnalda. [desde, hasta, tira]. Más allá de la Plaza ya no quedan enteras. */
  const TRAMOS=[[1694,1886,'banderines'],[2470,3110,'triangulos'],[3830,4470,'banderines'],[5290,5930,'triangulos'],[7780,8100,'banderines']],GASTADAS=6900,ALTO=268;
  function alameda(ctx,r,pie=397){
    if(!hoja)return;const cam=Math.round(r.cam),paso=r.reducido?0:r.paso||0;
    for(const [a,b,n] of TRAMOS){
      if(b-cam<-130||a-cam>1090)continue;tira(ctx,n,cam,pie-ALTO+66,a,b);
      for(const x of [a,b])mastil(ctx,x-cam,pie,ALTO,paso,x>GASTADAS,x);
    }
  }
  /* Las Ramadas: banderines de poste a poste sobre el camino, faroles de papel en los cables, dos mástiles por sector y la carta de cada cocina a la vista. */
  const MASTILES=[690,1235,2250,2840,3262,3685,4385],ALTO_R=274;      // altos: la bandera pasa por encima del nombre de los puestos
  // Lo que hay servido en los mesones: [x, plato, tamaño]
  const MESONES=[[904,'chicha',.62],[950,'mote',.6],[2060,'empanada',.62],[2176,'anticucho',.66],[2490,'chicha',.62],[2576,'terremoto',.5],[3334,'anticucho',.66],[3444,'mote',.6],[4200,'chicha',.62],[4286,'terremoto',.5],[4584,'choripan',.66],[4694,'sopaipilla',.6]];
  function ramadas(ctx,cam,paso,pie,postes,cable){
    for(const [x,n,k] of MESONES)if(x-cam>-60&&x-cam<1020&&platos){const q=COMIDA[n];plato(ctx,n,x-cam,pie-70-(q[3]/q[6]-q[5])*k,k);}
    if(!hoja)return;
    tira(ctx,'banderines',cam*1.05,2);
    for(let i=1;i<postes.length;i++)for(const f of [.27,.73]){const x=postes[i-1]+(postes[i]-postes[i-1])*f;if(x-cam>-30&&x-cam<990)pinta(ctx,'farol',x-cam,cable(postes[i-1],postes[i],x));}
    for(const [x,,k] of MESONES)if(x-cam>-60&&x-cam<1020)pinta(ctx,k>.61?'remolino':'escarapela',x-cam+(k>.61?26:0),k>.61?pie-86:pie-34,k>.61?.7:.8);
    for(const x of MASTILES)if(x-cam>-130&&x-cam<990)mastil(ctx,x-cam,pie+2,ALTO_R,paso,false,x);
  }
  /* La Gran Fonda por dentro: la bandera extendida en la pared, y lo que se cuelga en una casa de campo. Se repite con el muro, cada 960. */
  const PARED=[['extendida',601,181,1.22],['copihue',482,196,1],['copihue',962,196,1],['cacho',640,282,.95],['espuela',705,276,.9],['escarapela',1062,286,1.05]];
  function fonda(ctx,cam){
    if(!hoja)return;
    for(const [n,x0,y,k] of PARED)for(let x=((x0-cam)%960+960+130)%960-130;x<1090;x+=960)pinta(ctx,n,x,y,k);
  }
  return {pinta,plato,ramadas,fonda,tira,mastil,cuadro,alameda,TRAMOS,GASTADAS,MASTILES,ALTO_R,MESONES,PARED,cada,get PIEZAS(){return PIEZAS;},get COMIDA(){return COMIDA;},get hoja(){return hoja;},set hoja(v){hoja=v;},get platos(){return platos;},set platos(v){platos=v;}};
})();
