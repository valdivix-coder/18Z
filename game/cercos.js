// 18Z · Pantalla por pantalla (B145). Como en los clásicos: la cámara se detiene, hay que vencer a TODOS y recién ahí la flecha deja seguir.
//
// Las puertas de siempre (`gate`) quedan donde estaban, con su punto de control. Entre una y otra había hasta once segundos de calle vacía: ahí van los
// CERCOS. Un cerco cierra la pantalla donde alcanza a quien juega, suelta su gente y se abre cuando cae el último. No es un punto de control: al perder
// una vida se vuelve a la puerta anterior y los cercos de ese tramo se pelean de nuevo. Aquí no hay reglas de daño; `demo.js` las integra.
const Cercos=(()=>{
  // `i`: cuántas puertas van pasadas. `x`: dónde se cierra, en el mundo. `olas`: igual que las de una puerta (game/entradas.js).
  const lista=l=>l.map(([i,x,...olas])=>({id:'c'+x,i,x,olas}));
  // ¿Llegó a uno? Lo deja puesto en la ruta. Se llama desde `travel`, antes de mirar la puerta.
  function llega(l,r,mundo){const q=l.find(q=>q.i===r.safe.index&&!r.hechos?.has(q.id)&&mundo>=q.x);if(!q)return false;r.cerco=q;r.locked=true;return true;}
  const falta=(l,r)=>l.some(q=>q.i===r.safe.index&&!r.hechos?.has(q.id));
  const abre=r=>{(r.hechos??=new Set()).add(r.cerco.id);r.cerco=null;r.locked=false;r.wait=0;};
  // Las oleadas que se están peleando: las del cerco o las de la puerta.
  const olas=(r,sector)=>r.cerco?r.cerco.olas:sector?.waves||[];
  const gente=(l,i)=>l.filter(q=>q.i===i).reduce((n,q)=>n+q.olas.flat().length,0);
  /* La flecha. Aparece al abrirse la pantalla y vuelve si alguien se queda parado: grande, a la derecha, donde hay que ir.
     `n`: pasos desde que se abrió. Late sin parpadear; con movimiento reducido queda quieta. */
  const DURA=150,OCIO=170;
  function flecha(ctx,n,quieto){
    const u=Math.min(1,n/9),sale=n>DURA?Math.max(0,1-(n-DURA)/14):1;if(sale<=0)return;
    const m=quieto?0:Math.sin(n*.16)*7,k=quieto?1:.6+.4*(1-(1-u)**3)+(n<20?.09*Math.sin(n*.5):0);
    ctx.save();ctx.globalAlpha=sale*u;ctx.translate(846+m,238);ctx.scale(k,k);ctx.lineJoin='round';
    ctx.beginPath();for(const [x,y] of [[-78,-20],[10,-20],[10,-46],[72,0],[10,46],[10,20],[-78,20]])ctx.lineTo(x,y);ctx.closePath();
    ctx.lineWidth=16;ctx.strokeStyle='#120c1e';ctx.stroke();ctx.lineWidth=7;ctx.strokeStyle='#fff6db';ctx.stroke();ctx.fillStyle='#c5ff48';ctx.fill();
    ctx.fillStyle='#8ed116';ctx.beginPath();for(const [x,y] of [[-78,4],[10,4],[10,20],[-78,20]])ctx.lineTo(x,y);ctx.closePath();ctx.fill();ctx.beginPath();ctx.moveTo(10,4);ctx.lineTo(67,4);ctx.lineTo(10,46);ctx.closePath();ctx.fill();
    ctx.font='25px Bungee,Impact,sans-serif';ctx.textAlign='center';ctx.fillStyle='#120c1e';ctx.fillText('SIGUE',-24,10);ctx.restore();
  }
  return {lista,llega,falta,abre,olas,gente,flecha,DURA,OCIO};
})();
