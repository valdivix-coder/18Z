// 18Z · Fuego (B145). Una sola llama para todo el juego: la calle, las parrillas de las Ramadas y los carriles de La Vieja Lucía cuando falta la hoja del ilustrador.
//
// Antes cada fuego era una silueta nueva cada seis pasos: saltaba. Ahora las lenguas crecen y se inclinan sin cortes, las puntas
// se sueltan y suben hasta apagarse, y por dentro el amarillo sigue al rojo. Es solo dibujo: no toca el combate.
// Con movimiento reducido quien llama pasa siempre el mismo `paso`, y la llama queda quieta.
const Fuego=(()=>{
  const CAPAS=[[1,1,'#c4351a'],[.8,.79,'#f06a1c'],[.57,.56,'#ffac35'],[.31,.33,'#ffe98f']];
  const h=n=>{const s=Math.sin(n*127.1+31.7)*43758.5453;return s-Math.floor(s);};
  // La luz se pinta una vez y después se estira: un degradado por fuego y por cuadro costaba más que la llama.
  let resplandor=null;
  function luz(ctx,x,y,r,a=1){
    if(!resplandor){
      resplandor=document.createElement('canvas');resplandor.width=resplandor.height=128;
      const c=resplandor.getContext('2d'),g=c.createRadialGradient(64,64,2,64,64,64);g.addColorStop(0,'#ffb04a60');g.addColorStop(.45,'#ff8a2a2c');g.addColorStop(1,'#ff7a1f00');c.fillStyle=g;c.fillRect(0,0,128,128);
    }
    const antes=ctx.globalAlpha;ctx.globalAlpha=antes*a;ctx.drawImage(resplandor,x-r,y-r,2*r,2*r);ctx.globalAlpha=antes;
  }
  // Las lenguas de una llama en el instante T: [punta x, punta y, valle x, valle y]. Todas las capas usan las mismas, más chicas.
  function lenguas(t,T,s){
    const n=t<22?3:t<34?4:5,w=t*1.5,L=[];
    for(let i=0;i<n;i++){
      const u=(i+.5)/n*2-1,c=1-u*u*.82,f=h(s+i*3.1),
        sube=.72+.17*Math.sin(T*(5.1+f*2.6)+i*2.3+s)+.11*Math.sin(T*(9.7+f*3)+i*4.1+s*2),
        lado=Math.sin(T*(3.3+f*1.4)-i*.9+s)*.13+Math.sin(T*1.3+s)*.07;
      L.push([u*w*.4+lado*w*c,-t*1.62*(.3+.7*c)*sube,(i+1)/n*w-w/2,-t*(.3+.26*(1-Math.abs((i+1)/n*2-1)))*(.86+.14*Math.sin(T*6.3+i*1.7+s))]);
    }
    return L;
  }
  function traza(ctx,t,L,kx,ky,abierta){
    const w=t*1.5*kx,n=L.length;let px=-w/2,py=-t*.12*ky;
    ctx.beginPath();ctx.moveTo(px,py);
    L.forEach(([x,y,vx,vy],i)=>{
      const ux=x*kx,uy=y*ky,qx=i<n-1?vx*kx:w/2,qy=i<n-1?vy*ky:-t*.12*ky;
      ctx.bezierCurveTo(px-w*.05,py+(uy-py)*.42,ux-w*.09,uy*.7,ux,uy);           // sube curvada y cae más derecha: por eso parece que se la lleva el aire
      ctx.bezierCurveTo(ux+w*.015,uy*.72,qx+w*.035,qy+(uy-qy)*.35,qx,qy);px=qx;py=qy;
    });
    if(abierta)return;
    ctx.bezierCurveTo(w*.54,t*.03*ky,w*.3,t*.07*ky,0,t*.07*ky);ctx.bezierCurveTo(-w*.3,t*.07*ky,-w*.54,t*.03*ky,-w/2,-t*.12*ky);ctx.closePath();
  }
  function gota(ctx,x,y,r,g){                         // una punta suelta: panza abajo y cola arriba
    ctx.save();ctx.translate(x,y);ctx.rotate(g);ctx.beginPath();ctx.moveTo(0,-r*2.1);ctx.bezierCurveTo(r*.25,-r,r,-r*.5,r*.8,r*.25);ctx.bezierCurveTo(r*.6,r*.95,-r*.6,r*.95,-r*.8,r*.25);ctx.bezierCurveTo(-r*.95,-r*.4,-r*.2,-r*.9,0,-r*2.1);ctx.closePath();ctx.restore();
  }
  // `t`: el tamaño (la llama mide 1,5 t de ancho y cerca de 1,6 t de alto). `paso`: el reloj del combate. `s`: su semilla.
  function llama(ctx,x,y,t,paso,s=0,borde=true){
    const T=Math.floor(paso/2)/30,L=lenguas(t,T,s*1.7);
    ctx.save();ctx.translate(x,y);ctx.lineJoin='round';
    if(t>=20)for(let i=0;i<3;i++){                    // las puntas que se sueltan
      const u=(T*(.62+.2*h(s+i))+i/3+h(s*3+i))%1,r=t*.17*Math.sin(Math.PI*u**.62),q=(h(s+i*5+.3)-.5)*t*.7;
      if(r<1)continue;
      gota(ctx,q+Math.sin(T*3+i*2+s)*t*.16*u,-t*(1.02+u*1.05),r,Math.sin(T*2.4+i+s)*.35);
      if(borde){ctx.strokeStyle='#2a1016';ctx.lineWidth=3;ctx.stroke();}
      ctx.fillStyle='#c4351a';ctx.fill();ctx.globalAlpha=Math.max(0,1-u*1.5);ctx.fillStyle='#f06a1c';ctx.fill();ctx.globalAlpha=1;      // nace chica, crece y se enfría de a poco: antes aparecía ya grande y cambiaba de color de golpe
      gota(ctx,q+Math.sin(T*3+i*2+s)*t*.16*u,-t*(1.02+u*1.05)+r*.15,r*.5,Math.sin(T*2.4+i+s)*.35);ctx.fillStyle='#ffac35';ctx.fill();
    }
    if(borde){                                        // el tizne la apoya en lo que quema; la línea de tinta va solo por arriba, que abajo la haría parecer calcomanía
      ctx.fillStyle='#170a1299';ctx.beginPath();ctx.ellipse(0,t*.03,t*.92,t*.17,0,0,7);ctx.fill();
      traza(ctx,t,L,1,1,true);ctx.strokeStyle='#2a1016';ctx.lineWidth=Math.min(3.5,1.2+t*.075);ctx.stroke();
    }
    CAPAS.forEach(([kx,ky,c])=>{
      traza(ctx,t,L,kx,ky);
      ctx.fillStyle=c;ctx.fill();
    });
    ctx.restore();
  }
  function chispas(ctx,x,y,t,paso,s=0,n=5){           // las que saltan de cada fuego: suben haciendo eses y se apagan
    const T=paso/60;ctx.save();
    for(let i=0;i<n;i++){
      const u=(T*(.32+.3*h(s+i))+h(s*2+i*.7))%1,r=1.1+h(s+i*2)*1.5;
      ctx.globalAlpha=Math.min(1,u*8)*(1-u);ctx.fillStyle=i%3?'#ff9a3c':'#ffe08a';
      ctx.fillRect(x+(h(s+i*3)-.5)*t*1.1+Math.sin(u*9+i*2+s)*t*.22,y-t*(.8+u*(2.2+h(s+i*4)*1.6)),r,r);
    }
    ctx.restore();
  }
  return {llama,luz,chispas};
})();
