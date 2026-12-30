// La Alameda con sus tres noticias, cuadros 975 a 1499 de la intro. No va en el juego: allá llega ya hecha, en assets/intro/alameda-02.mp4. `Noticias.pinta(g, n, calle, im, T)`:
// `n` va de 0 a 524; `calle(k)` devuelve el cuadro k del paneo original (0 a 447), que se conserva tal cual, con sus letreros; `im` y `T`, las piezas que escribe noticias.py.
const Noticias=(()=>{
  const lim=(v,a=0,b=1)=>v<a?a:v>b?b:v,paso=(f,a,b)=>lim((f-a)/(b-a)),suave=t=>t*t*(3-2*t),mez=(a,b,t)=>a+(b-a)*t,rad=g=>g*Math.PI/180;
  // El oscilador que frena: llega, se pasa un poco y vuelve. Así se mueve un brazo que ofrece algo.
  const resorte=(t,w=9,z=.62)=>t<=0?0:1-Math.exp(-z*w*t)*(Math.cos(w*Math.sqrt(1-z*z)*t)+z/Math.sqrt(1-z*z)*Math.sin(w*Math.sqrt(1-z*z)*t));
  let im,T;
  const p=(g,n)=>{const q=T[n];g.drawImage(im.noticias,...q);};
  const con=(g,s,x,y,fn)=>{g.save();g.translate(x,y);g.scale(s,s);fn();g.restore();};
  const alrededor=(g,x,y,r,k,fn,dx=0,dy=0)=>{g.save();g.translate(x+dx,y+dy);g.rotate(rad(r));g.scale(k,k);g.translate(-x,-y);fn();g.restore();};
  const K=.4;      // las piezas vienen a 2,5 píxeles por unidad
  function cafe(g,f){
    const u=f/99;con(g,1.1016,mez(-90,-31,u),mez(-23.9,-41.9,u),()=>g.drawImage(im.n0812,0,0,1280,540));g.fillStyle='rgba(58,40,74,.36)';g.fillRect(0,0,1280,540);
    con(g,mez(2.1746,2.373,u)*K,mez(-942.9,-1061,u),mez(-142.9,-180.7,u),()=>{
      const t=f/60;alrededor(g,1300,1000,0,1,()=>p(g,'fila'),0,1.6*Math.sin(t*1.7));
      alrededor(g,1760,1000,.55*Math.sin(t*1.25+.4),1,()=>p(g,'zombie'));
      // Ofrece (se estira y se pasa un poco), espera con el pulso apenas vivo, y al final baja un poco el vaso: nadie contestó.
      const o=resorte(t-.06,8.2,.55),baja=suave(paso(f,74,99)),dx=mez(64,0,o)+9*baja,dy=mez(30,0,o)+13*baja+.9*Math.sin(t*5.1),C=[2062,640],W=[1948,592],th=Math.atan2(W[1]+dy-C[1],W[0]+dx-C[0])-Math.atan2(W[1]-C[1],W[0]-C[0]),l=Math.hypot(W[0]+dx-C[0],W[1]+dy-C[1])/Math.hypot(W[0]-C[0],W[1]-C[1]);
      alrededor(g,2180,1000,.35*o-.5*baja,1,()=>{
        g.save();g.translate(...C);g.rotate(th);g.scale(l,1);g.translate(-C[0],-C[1]);p(g,'manga');g.restore();p(g,'ella');
        g.save();g.translate(dx,dy);p(g,'vaso');
        // el vapor sube solo, sin seguir a la mano de inmediato
        for(let j=0;j<3;j++){const a=((t*.42+j/3)%1),x=1846+(j-1)*11,al=Math.sin(Math.PI*a)*.85;g.beginPath();for(let i=0;i<=12;i++){const q=i/12,y=470-120*a-62*q*(.6+.4*a);g.lineTo(x+Math.sin(q*5.2+t*3.1+j*2)*(5+10*a)*(.4+q)-dx*.25*a,y);}g.lineCap='round';g.lineWidth=11*(1-.45*a);g.strokeStyle='rgba(120,104,120,'+.35*al+')';g.stroke();g.lineWidth=6.5*(1-.45*a);g.strokeStyle='rgba(255,246,226,'+al+')';g.stroke();}
        g.restore();
      });
    });
    g.fillStyle='rgba(70,40,60,.10)';g.fillRect(0,0,1280,540);
  }
  function equipo(g,f){
    const u=f/99,t=f/60;con(g,1.1016,mez(-90,-31.5,u),mez(-23.9,-41.6,u),()=>g.drawImage(im.n2015,0,0,1280,540));g.fillStyle='rgba(40,16,56,.34)';g.fillRect(0,0,1280,540);
    con(g,mez(1.7999,1.965,u)*K,mez(-785.4,-949,u),mez(-147.4,-185.6,u),()=>{
      alrededor(g,1110,1120,.3*Math.sin(t*1.4),1,()=>p(g,'periodista'));
      // el sonidista no ha visto nada: sigue ajustando el trípode mientras el de la cámara se le viene encima
      alrededor(g,1500,1120,0,1,()=>p(g,'tripode'));
      alrededor(g,2010,1050,1.6*Math.sin(t*2.1),1,()=>p(g,'chico'),mez(0,-26,u),0);
      const s=Math.sin(t*3.6);alrededor(g,2480,1130,mez(.6,-2.2,suave(u))+.55*s,1+.006*s,()=>p(g,'camara'),mez(10,-20,suave(u)),0);
    });
    g.fillStyle='rgba(60,20,40,.12)';g.fillRect(0,0,1280,540);
  }
  function microfono(g,f){
    const u=f/99,t=f/60,c=paso(f,34,99);con(g,1.1016,mez(-90,-31.5,u),mez(-23.9,-41.6,u),()=>g.drawImage(im.n2103,0,0,1280,540));
    // lo sostiene 34 cuadros; la mano cede, y desde ahí manda la gravedad: en 1418 pega en el suelo, que es donde suena
    const h=Math.max(0,f-34)/34,afloja=suave(paso(f,28,40)),y=9*afloja+430*h*h,r=.55*(h<1?h*h*(1.7-.7*h):1),x=2.2*Math.sin(t*4.3)*(1-afloja)+34*h*h;
    if(h<1.25){g.save();const [X,Y]=[610,470];g.translate(X+x,Y+y+1.2*Math.sin(t*6.1)*(1-afloja));g.rotate(rad(-7.447)+r);g.translate(-X,-Y);g.translate(50.3,2.3);
      // la referencia da la esquina de la pieza girada sobre su origen: se deshace ese giro alrededor del punto de agarre
      const a=rad(-7.447);g.translate((X-50.3)-((X-50.3)*Math.cos(-a)-(Y-2.3)*Math.sin(-a)),(Y-2.3)-((X-50.3)*Math.sin(-a)+(Y-2.3)*Math.cos(-a)));g.scale(1.5185*K,1.5185*K);p(g,'mano');g.restore();}
  }
  /* La interferencia: franjas corridas, líneas de barrido y grano gris frío. Tres a cinco cuadros, y nunca un destello blanco. */
  const azar=n=>{const s=Math.sin(n*127.1+311.7)*43758.5453;return s-Math.floor(s);};
  function interfiere(g,q,fuerza){
    const c=g.canvas,W=c.width,H=c.height,t=document.createElement('canvas');t.width=W;t.height=H;t.getContext('2d').drawImage(c,0,0);g.save();g.setTransform(1,0,0,1,0,0);
    let y=0,j=0;while(y<H){const h=H*(.012+.07*azar(q*31+j)),d=(azar(q*17+j*3)-.5)*W*.11*fuerza*(azar(q+j*7)>.35?1:.15);g.drawImage(t,0,y,W,h,d,y,W,h);if(d>0)g.drawImage(t,W-d,y,d,h,0,y,d,h);else if(d<0)g.drawImage(t,0,y,-d,h,W+d,y,-d,h);y+=h;j++;}
    const k=H/540;for(let i=0;i<270;i++){g.fillStyle='rgba(10,8,24,'+.34*fuerza+')';g.fillRect(0,i*2*k,W,k);}
    for(let i=0;i<900;i++){const v=70+110*azar(q*13+i);g.fillStyle='rgba('+v*.8+','+v*.95+','+v+','+.55*fuerza+')';g.fillRect(azar(q*5+i)*W,Math.floor(azar(q*7+i*2)*540)*k,(4+34*azar(i))*k,1.6*k);}
    const b=azar(q*3+1)*H;g.fillStyle='rgba(28,40,52,'+.5*fuerza+')';g.fillRect(0,b,W,H*.085);g.restore();
  }
  function pinta(g,n,calle,I,tabla){
    im=I;T=tabla;const f=n+975,k=f<1050?f-975:f<1200?f-1150+148:f<1350?f-1300+273:f-1450+398;
    if(f>=1050&&f<1150)cafe(g,f-1050);else if(f>=1200&&f<1300)equipo(g,f-1200);else if(f>=1350&&f<1450)microfono(g,f-1350);
    else g.drawImage(calle(k),0,-22,1280,720);
    if(f>=1200&&f<1204)interfiere(g,f,[1,.8,.55,.3][f-1200]);if(f>=1445&&f<1450)interfiere(g,f,[.35,.6,.85,1,1.1][f-1445]);
  }
  return {pinta};
})();
