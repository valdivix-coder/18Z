// 18Z · La estatua viviente de la Universidad de Chile (B142): alguien pintado de verde, disfrazado de la Estatua de la Libertad, arriba de un cajón.
//
//   · No se mueve hasta que le dejan UN billete en el tarro. Los billetes son los que se rescatan por la calle ($100 de la caja, $500 de cada tele).
//   · Con el billete saluda: mira, hace una venia y mueve la mano. Mientras saluda, todos los zombis dejan de atacar y la miran; cuando termina, vuelven.
//   · Es invisible para ellos: no está entre los rivales ni entre los blancos, así que nadie la ataca, y quien juega tampoco puede pegarle.
//   · Se puede repetir mientras queden billetes. Cuántos se dejaron viaja en el control (`safe.propina`), igual que el vuelto.
// B143: las diez poses son del ilustrador (arte/entregas/alameda/estatua.png); el cajón y el tarro siguen siendo provisionales. La hoja y CUADROS los
// escribe `python3 arte/maquetas/encargo5/integra.py`. No editar a mano entre las marcas.
const Estatua=(()=>{
  /*estatua*/const CUADROS={"quieta0":[0,0,148,445,-25.2,-177.6,2.5],"quieta1":[150,0,148,445,-25.2,-177.6,2.5],"mira0":[300,0,148,445,-25.2,-177.6,2.5],"venia0":[165,447,167,423,-26.4,-168.8,2.5],"venia1":[334,447,177,396,-28.0,-158.0,2.5],"saluda0":[450,0,202,445,-46.8,-177.6,2.5],"saluda1":[654,0,152,445,-26.8,-177.6,2.5],"saluda2":[808,0,173,445,-35.2,-177.6,2.5],"saluda3":[983,0,192,445,-42.8,-177.6,2.5],"arregla":[0,447,163,445,-31.2,-177.6,2.5],"cajon":[0,894,132,59,-33,-27.5,2],"tarro0":[134,894,48,48,-12,-22,2],"tarro1":[184,894,53,72,-13,-34,2]};/*fin*/
  const LUGAR={x:2440,y:394},CERCA={x:80,y:52},DURA=372,MIRAN=[16,348],CAJON=24,TARRO={x:50,y:10},TALLA=1.16;      // un poco más grande que quien pelea: tiene que verse por encima de la gresca
  // El saludo, por pasos: [hasta, cuadro]. La mano va y viene a tirones, como un robot.
  const GUION=[[26,'quieta1'],[64,'mira0'],[82,'venia0'],[128,'venia1'],[146,'venia0'],[318,'saluda'],[346,'arregla'],[DURA,'quieta0']],MANO=[0,1,2,3];
  const nueva=()=>({k:null,desde:0});
  const saluda=q=>q?.k!=null;
  const hechiza=q=>saluda(q)&&q.k>=MIRAN[0]&&q.k<MIRAN[1];      // los zombis la están mirando
  const cerca=(mundoX,y)=>Math.abs(mundoX-LUGAR.x)<=CERCA.x&&y<=LUGAR.y+CERCA.y;
  function paso(q){if(!saluda(q))return null;const k=++q.k;if(k>=DURA){q.k=null;return 'termina';}return {2:'toma',28:'mensaje',70:'cura',150:'chinchin',222:'chinchin',294:'chinchin'}[k]||null;}
  const deja=q=>{q.k=0;};
  function cuadro(q,pasos,quieto){
    if(!saluda(q))return !quieto&&pasos%310<9?'quieta1':'quieta0';      // cada cinco segundos se le escapa un pestañeo
    const c=GUION.find(g=>q.k<g[0])[1];return c==='saluda'?'saluda'+(quieto?0:MANO[Math.floor((q.k-146)/8)%4]):c;
  }
  function pinta(ctx,hoja,n,x,y,k){const q=CUADROS[n];if(!q||!hoja)return;const [sx,sy,w,h,x0,y0,d]=q;ctx.drawImage(hoja,sx,sy,w,h,x+x0*k,y+y0*k,w/d*k,h/d*k);}
  // `x`, `y`: los pies del cajón en pantalla. `billetes`: cuántos lleva ya el tarro.
  function dibuja(ctx,hoja,q,x,y,z,pasos,quieto,billetes){
    ctx.save();ctx.translate(x,y);ctx.scale(z*TALLA,z*TALLA);
    ctx.fillStyle='#120c1eb0';ctx.beginPath();ctx.ellipse(4,1,52,9,0,0,7);ctx.fill();
    if(hechiza(q)){                                  // un resplandor quieto: no late ni parpadea
      const u=Math.min(1,(q.k-MIRAN[0])/30,(MIRAN[1]-q.k)/30),g=ctx.createRadialGradient(0,-125,10,0,-125,150);g.addColorStop(0,'#ffe9a066');g.addColorStop(1,'#ffe9a000');ctx.globalAlpha=u;ctx.fillStyle=g;ctx.fillRect(-150,-275,300,300);ctx.globalAlpha=1;
    }
    pinta(ctx,hoja,'cajon',0,0,1);pinta(ctx,hoja,cuadro(q,pasos,quieto),0,-CAJON,1);
    ctx.fillStyle='#120c1eb0';ctx.beginPath();ctx.ellipse(TARRO.x,TARRO.y,13,3.5,0,0,7);ctx.fill();pinta(ctx,hoja,billetes?'tarro1':'tarro0',TARRO.x,TARRO.y,1);
    ctx.restore();
  }
  // El billete que vuela de la mano al tarro, en los primeros pasos.
  function billete(ctx,q,desde,x,y,z){
    if(!saluda(q)||q.k>22)return;const u=q.k/22,X=desde.x+(x+TARRO.x*TALLA*z-desde.x)*u,Y=desde.y+(y-22*TALLA*z-desde.y)*u-70*u*(1-u);
    ctx.save();ctx.translate(X,Y);ctx.rotate(Math.sin(u*9)*.5);ctx.fillStyle='#120c1e';ctx.fillRect(-17,-10,34,20);ctx.fillStyle='#4bab6f';ctx.fillRect(-14,-7,28,14);ctx.fillStyle='#d8ffe4';ctx.beginPath();ctx.arc(0,0,4.5,0,7);ctx.fill();ctx.restore();
  }
  return {LUGAR,CERCA,DURA,MIRAN,nueva,saluda,hechiza,cerca,paso,deja,cuadro,dibuja,billete,get CUADROS(){return CUADROS;}};
})();
