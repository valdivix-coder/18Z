// Pone las piezas pintadas (figuras.py) sobre las escenas reales del juego. Solo para las láminas. `PIEZAS_18Z`: {nombre:{img,x0,y1,e}}.
const Fig=(()=>{
  const N='#0a0710';
  // Origen de cada pieza: los pies, el centro o el fondo del saco. `s` escala, `g` giro, `dir` -1 la da vuelta, `o` opacidad.
  function sp(x,n,a,b,{s=1,g=0,dir=1,o=1,sombra=0}={}){
    const q=PIEZAS_18Z[n];x.save();x.globalAlpha*=o;x.translate(a,b);
    if(sombra){x.fillStyle='#120c1ea8';x.beginPath();x.ellipse(0,0,sombra*s,7*s,0,0,7);x.fill();}
    x.rotate(g);x.scale(s*dir,s);x.imageSmoothingQuality='high';x.drawImage(q.img,q.x0,-q.y1,q.img.width/q.e,q.img.height/q.e);x.restore();
  }
  /* El saco va delante de la guata. La mano de adelante lo sostiene por abajo y no se suelta; la de atrás saca un lingote de la boca,
     lo lleva atrás y lo suelta por delante en el paso 7. `n`: pasos desde que se pulsó. Medidas respecto del pecho. */
  const SACO=[31,51],BOCA=[27,9];
  function manosSaco(tipo,{n}){
    const T=[[0,...BOCA],[2,18,-8],[4.5,-34,2],[7,49,-7],[10,40,14],[14,...BOCA]],mz=(u,v,k)=>u+(v-u)*k,su=k=>k*k*(3-2*k);let M=BOCA,cuerpo=-.02;
    if(n<14){let i=0;while(n>=T[i+1][0])i++;const [t,u,v]=T[i],[w,c,d]=T[i+1],k=su((n-t)/(w-t));M=[mz(u,c,k),mz(v,d,k)];cuerpo=n<4.5?-.07*n/4.5:n<7?mz(-.07,.08,(n-4.5)/2.5):.08*(1-(n-7)/7);}
    return {cerca:M,lejos:[SACO[0]+5,SACO[1]+1],eje:[null,-1.4],saco:SACO,dentro:!(n>=1&&n<13),lleva:n>=1&&n<7,cuerpo,suelta:true};
  }
  const globo=(x,a,b,t,z=22)=>{x.save();x.font=z+'px Bungee,sans-serif';x.textAlign='center';const w=x.measureText(t).width+26;x.beginPath();x.roundRect(a-w/2,b-z-6,w,z+18,12);x.moveTo(a-12,b+12);x.lineTo(a-20,b+28);x.lineTo(a+4,b+12);x.lineWidth=5;x.lineJoin='round';x.strokeStyle=N;x.stroke();x.fillStyle='#fff';x.fill();x.fillStyle='#cf2446';x.fillText(t,a,b+2);x.restore();};
  const ondas=(x,a,b,r,c='#ffdc54')=>{x.save();x.strokeStyle=c;x.lineWidth=5;x.lineCap='round';for(const [i,k] of r.entries()){x.globalAlpha=1-i*.25;x.beginPath();x.ellipse(a,b,k,k*.3,0,0,7);x.stroke();}x.restore();};
  const golpe=(x,a,b,r=30)=>{x.save();x.translate(a,b);for(const [k,c] of [[1,'#ffdc54'],[.6,'#fff6db']]){x.beginPath();for(let i=0;i<20;i++){const q=(i%2?r*.45:r*(i%4?1:.8))*k;x.lineTo(Math.cos(i*.314+.2)*q,Math.sin(i*.314+.2)*q);}x.closePath();if(k===1){x.lineWidth=5;x.lineJoin='round';x.strokeStyle=N;x.stroke();}x.fillStyle=c;x.fill();}x.restore();};
  const olor=(x,a,b,s=1)=>{x.save();x.translate(a,b);x.scale(s,s);x.lineCap='round';for(const [w,c] of [[5,'#1c2c08'],[2.6,'#a9d63b']]){x.strokeStyle=c;x.lineWidth=w;for(const [u,v] of [[-9,-14],[1,-17],[10,-13]]){x.beginPath();x.moveTo(u,v);x.bezierCurveTo(u-5,v-5,u+5,v-9,u,v-15);x.stroke();}}x.restore();};
  return {sp,manosSaco,globo,ondas,golpe,olor};
})();
