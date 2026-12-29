// 18Z · Lo que lanzan La Tía Evelyn, El Boris y Tatán (B144, B145 y B153). Solo DIBUJO: daño, alcance y tiempos viven en `powers`, en demo.js.
//
//   barrido   «Lanitas»: tres madejas ruedan por el suelo y dejan su hebra; quien cae queda enredado
//   arbol     «Arbolito» (B145): un bonsái de ciprés que revienta y crece con el zombi arriba
//   destello  «Lluvia de billetes»: dos tandas de fajos que se abren alrededor
// assets/poderes-02.webp y T los escribe `python3 arte/maquetas/encargo7/integra.py poderes`: las madejas, las hebras y los fajos son del ilustrador; el árbol de El Boris, de Claude.
// Cada recorte es [x, y, ancho, alto, x0, y0]: x0 e y0, en unidades del juego desde el centro. No editar a mano entre las marcas.
const Poderes=(()=>{
  /*objetos*/const T={madeja0:[[1116,458,94,94,-16.2,-16.2],[960,602,92,92,-15.9,-15.9],[1212,458,94,94,-16.2,-16.2],[1054,602,92,92,-15.9,-15.9],[0,602,94,94,-16.2,-16.2],[1148,602,92,92,-15.9,-15.9],[96,602,94,94,-16.2,-16.2],[0,698,92,92,-15.9,-15.9]],madeja1:[[192,602,94,94,-16.2,-16.2],[94,698,92,92,-15.9,-15.9],[288,602,94,94,-16.2,-16.2],[188,698,92,92,-15.9,-15.9],[384,602,94,94,-16.2,-16.2],[282,698,92,92,-15.9,-15.9],[480,602,94,94,-16.2,-16.2],[376,698,92,92,-15.9,-15.9]],madeja2:[[576,602,94,94,-16.2,-16.2],[470,698,92,92,-15.9,-15.9],[672,602,94,94,-16.2,-16.2],[564,698,92,92,-15.9,-15.9],[768,602,94,94,-16.2,-16.2],[658,698,92,92,-15.9,-15.9],[864,602,94,94,-16.2,-16.2],[752,698,92,92,-15.9,-15.9]],hebra0:[[624,792,302,42,1.7,-7.1]],hebra1:[[928,792,338,42,1.7,-7.1]],hebra2:[[0,872,302,42,1.7,-7.2]],enredo:[[884,0,218,142,-52.7,-32.0],[652,0,230,153,-56.4,-32.0],[0,458,235,142,-56.9,-27.7]],fajo0:[[271,792,79,64,-13.8,-11.0],[1234,698,68,80,-11.7,-13.8]],fajo1:[[177,792,92,68,-15.9,-11.7],[846,698,67,92,-11.4,-15.9]],billete0:[[77,792,98,74,-16.9,-12.8],[0,792,75,78,-13.1,-13.4]],billete1:[[405,792,98,52,-16.9,-9.0]],estrella:[[472,0,178,179,-30.2,-30.9]],bonsai:[[435,458,95,116,-17.2,-27.6],[629,458,124,97,-24.9,-19.5],[881,458,115,95,-24.9,-17.2],[237,458,97,124,-24.5,-24.9],[532,458,95,115,-25.8,-24.9],[755,458,124,97,-31.7,-24.5],[998,458,116,95,-27.6,-25.8],[336,458,97,124,-19.5,-31.7]],pedazo:[[561,792,61,50,-18.0,-12.5],[352,792,51,60,-8.5,-18.0],[505,792,54,51,-18.0,-14.8],[304,872,48,32,-10.7,-7.5]],arbol:[[0,0,470,456,-86.8,-201.0],[915,698,317,88,-67.7,-117.4]]};/*fin*/
  const DENS={bonsai:2.2,pedazo:2.2,arbol:2.2,enredo:256/120.4},VIDA={barrido:46,arbol:126,destello:56},QUIEN={tiaevelyn:'barrido',elboris:'arbol',tatan:'destello'};      // cuánto dura el DIBUJO, en pasos
  let hoja=null;
  const TINTA='#140d1c';
  function pinta(ctx,serie,i,x,y,k=1,a=0){
    const l=T[serie];if(!l||!hoja)return;const q=l[(i%l.length+l.length)%l.length],d=DENS[serie]||2.9;ctx.save();ctx.translate(x,y);if(a)ctx.rotate(a);ctx.drawImage(hoja,q[0],q[1],q[2],q[3],q[4]*k,q[5]*k,q[2]/d*k,q[3]/d*k);ctx.restore();
  }
  const sale=t=>1-(1-Math.max(0,Math.min(1,t)))**2,apaga=(c,n)=>Math.max(0,Math.min(1,(VIDA[c.type]-c.age)/n));
  const azar=n=>{const s=Math.sin(n*127.1+31.7)*43758.5453;return s-Math.floor(s);};      // siempre el mismo para el mismo número: nada tiembla entre cuadros

  /* ---------- La Tía Evelyn ----------
     El daño llega de una vez en el paso 0: las madejas cruzan en cinco pasos, antes de que el zombi termine de caer. */
  const PISTAS=[[-27,34,1],[4,16,0],[31,44,2]];      // [profundidad, cuánto antes del alcance se frena, color]
  function rueda(c,spec,[y,antes],quieto){
    const fin=spec.reach-antes-20,u=quieto?1:sale((c.age+1)/5),cola=quieto?14:14*(1-Math.exp(-Math.max(0,c.age-4)/7)),x=46+(fin-46)*u+cola;
    return {x,y,gira:Math.round((x-46)/17),salta:quieto||c.age>14?0:Math.abs(Math.sin(c.age*.62))*9*(1-c.age/15)};      // 17 unidades son 45 grados de una madeja de 21
  }
  function hebra(ctx,x0,x1,y,col){                  // la hebra entera, encogida a lo que alcanza a desenrollarse
    const q=T['hebra'+col][0];if(hoja&&x1>x0)ctx.drawImage(hoja,q[0],q[1],q[2],q[3],x0,y+q[5],x1-x0,q[3]/2.9);
  }
  function madejazo(ctx,c,spec,delante,quieto){
    ctx.globalAlpha=apaga(c,10);
    PISTAS.forEach(q=>{
      const b=rueda(c,spec,q,quieto);
      if(!delante)hebra(ctx,30,b.x-3,q[0]+2,q[2]);
      if(delante!==(q[0]>0))return;
      ctx.fillStyle='#120c1e80';ctx.beginPath();ctx.ellipse(b.x,b.y+1,21,5.5,0,0,7);ctx.fill();pinta(ctx,'madeja'+q[2],b.gira,b.x,b.y-20-b.salta,1.32);
    });
  }
  // Sobre el zombi que cayó: lana que lo amarra. Se dibuja en el lienzo del cuerpo, así que se tiende con él. `n`: pasos que le quedan en el suelo.
  function enredo(ctx,h,n){
    ctx.save();ctx.globalAlpha*=Math.min(1,n/4);ctx.translate(0,-.53*h);ctx.rotate(-Math.PI/2);pinta(ctx,'enredo',n>28?0:n>12?1:2,0,0,h/177);ctx.restore();
  }

  /* ---------- El Boris ----------
     El árbol de su campaña era un ciprés de Punta Arenas al que se subía de niño; después le pusieron un letrero de «No subir». Aquí lanza uno chico, en su
     macetero. Vuela hasta el primero, revienta y crece de golpe con el zombi arriba. `c.llega`: el paso en que toca. `c.X`, `c.Y`: dónde quedó plantado. */
  const ARRIBA=50,CRECE=11,SECA=96,ALTO=97,TROZOS=[['pedazo',0,-3.2,-6.2,.3],['pedazo',1,2.6,-7.1,-.26],['pedazo',2,4.2,-4.4,.34],['pedazo',0,-4.6,-3.8,-.3],['pedazo',3,-1.4,-4.9,.2],['pedazo',3,1.5,-5.6,-.2],['pedazo',2,.4,-7.6,.4]];
  const brota=(n,quieto)=>{if(quieto)return 1;const t=Math.max(0,Math.min(1,n/CRECE)),q=t-1;return Math.max(.02,1+2.2*q*q*q+1.2*q*q);};      // se pasa un poco y vuelve
  const seca=n=>Math.max(0,Math.min(1,(SECA+22-n)/22));
  // Cuánto sube quien quedó arriba, en unidades. `m`: pasos desde que empezó a caer; antes es negativo.
  const altura=(n,m,quieto)=>ALTO*(m<0?Math.max(0,brota(n,quieto)):quieto?0:Math.max(0,1-(m/11)**2));
  function vuelo(ctx,c,z,quieto){
    if(quieto)return;const t=(c.age+1)/(c.llega+1),X=c.d/z,Y=c.blanco?-104:-16,x=56+(X-56)*t,y=-122+(Y+122)*t-Math.sin(Math.PI*t)*Math.min(46,X*.16);
    ctx.globalAlpha=.6;ctx.lineCap='round';ctx.strokeStyle='#b9d86a';for(const [o,l] of [[-14,30],[2,48],[15,26]]){ctx.lineWidth=o===2?5:3;ctx.beginPath();ctx.moveTo(x-24,y+o);ctx.lineTo(x-24-l*t,y+o+4);ctx.stroke();}
    ctx.globalAlpha=1;pinta(ctx,'bonsai',c.age,x,y,1.22);
  }
  // Los cascos del macetero, la tierra y unas ramitas. El origen es el pie del árbol.
  function reviento(ctx,c,n,quieto){
    if(n<0)return;const m0=quieto?70:n,Y=c.victima||c.blanco?-92:-14;ctx.globalAlpha=seca(n);
    if(!quieto&&n<9){const u=sale(n/8);ctx.globalAlpha=1-n/9;for(let j=0;j<12;j++){const f=j*Math.PI/6+.2,r=(18+46*u)*(j%2?1:.7);ctx.lineWidth=j%2?8:5;ctx.lineCap='round';ctx.strokeStyle=['#b9d86a','#fff6db','#5b9be0'][j%3];ctx.beginPath();ctx.moveTo(Math.cos(f)*r*.5,Y+Math.sin(f)*r*.5);ctx.lineTo(Math.cos(f)*r,Y+Math.sin(f)*r);ctx.stroke();}ctx.globalAlpha=1;}
    TROZOS.forEach(([s,i,vx,vy,g],j)=>{const suelo=2+azar(j)*9,g0=.62;let m=m0,y=Y+vy*m+g0*m*m/2;if(y>suelo){m=(-vy+Math.sqrt(vy*vy+2*g0*(suelo-Y)))/g0;y=suelo;}pinta(ctx,s,i,vx*m,y,1.1,g*m);});
    for(let j=0;j<11;j++){                          // hojitas que caen meciéndose mientras el árbol está de pie
      const p=(m0*.013+azar(j*5))%1;if(quieto||n<6)continue;ctx.globalAlpha=seca(n)*Math.min(1,p*6)*(1-p**4);ctx.fillStyle=j%2?'#418544':'#8dbb58';ctx.save();ctx.translate((azar(j+3)-.45)*170+Math.sin(p*13+j)*9,-190+p*186);ctx.rotate(p*9+j);ctx.fillRect(-4,-1.5,8,3);ctx.restore();
    }
  }
  function letrero(ctx,n,quieto){                    // el que de verdad le pusieron
    const u=quieto?1:Math.max(0,Math.min(1,(n-15)/7));if(!u)return;ctx.save();ctx.globalAlpha*=seca(n);ctx.translate(58,6);ctx.scale(1,u);ctx.rotate(-.05);
    ctx.fillStyle=TINTA;ctx.fillRect(-5,-44,10,46);ctx.fillStyle='#8a5a2e';ctx.fillRect(-2.6,-42,5.2,42);
    ctx.lineJoin='round';ctx.beginPath();ctx.roundRect(-39,-79,78,42,5);ctx.lineWidth=6;ctx.strokeStyle=TINTA;ctx.stroke();ctx.fillStyle='#fff6db';ctx.fill();ctx.lineWidth=3;ctx.strokeStyle='#d8132e';ctx.strokeRect(-34.5,-74.5,69,33);
    ctx.fillStyle='#d8132e';ctx.textAlign='center';ctx.font='16px Bungee,Impact,sans-serif';ctx.fillText('NO',0,-61,62);ctx.fillText('SUBIR',0,-46,62);ctx.restore();
  }
  // El árbol va en la fila de los cuerpos: detrás del zombi que quedó arriba, y con una rama por delante de sus pies.
  function planta(ctx,c,x,z,delante,quieto){
    const n=c.age-c.llega;if(n<0)return;const u=brota(n,quieto),k=(c.victima?1:.62)*z,mece=quieto?0:Math.sin(n*.09)*.012*Math.min(1,n/20);
    ctx.save();ctx.translate(x,c.Y);
    if(!delante){ctx.fillStyle='#120c1e8c';ctx.globalAlpha=seca(n);ctx.beginPath();ctx.ellipse(0,1,56*k*u,9*k,0,0,7);ctx.fill();}
    ctx.save();ctx.globalAlpha=seca(n);ctx.scale(c.dir*k*(.3+.7*u),k*u);ctx.rotate(mece);if(delante?c.victima:true)pinta(ctx,'arbol',delante?1:0,0,0);ctx.restore();
    if(delante){ctx.scale(z,z);letrero(ctx,n,quieto);}
    ctx.restore();
  }

  /* ---------- Tatán ----------
     Dos tandas de siete fajos. Cada fajo llega al borde de lo que pega, revienta en una estrella y suelta tres billetes que bajan planeando.
     Se dibuja siempre al derecho: mirando a la izquierda, un 18 al revés no es plata. */
  const TANDA=7,LLEGA=7;
  function lluvia(ctx,c,spec,delante,quieto){
    if(!delante&&c.age<27){ctx.lineWidth=3;ctx.strokeStyle='#fff0b0';ctx.globalAlpha=quieto?.9:.5*(1-c.age/27);ctx.beginPath();ctx.ellipse(0,0,spec.rx,spec.ry,0,0,Math.PI*2);ctx.stroke();}      // hasta dónde pega
    for(const tanda of [0,1]){
      const t=quieto?(c.age>=tanda*spec.otra?60:-1):c.age-tanda*spec.otra;if(t<0)continue;
      for(let j=0;j<TANDA;j++){
        const f=(j+tanda*.5)*Math.PI*2/TANDA+.35,s=Math.sin(f);if(delante!==(s>0))continue;
        const X=Math.cos(f)*spec.rx*.9,Y=s*spec.ry*.9,u=sale((t+1)/LLEGA),col=(j+tanda)%2;
        if(t<LLEGA-1){ctx.globalAlpha=1;const k=(t+1)/LLEGA;pinta(ctx,'fajo'+col,(t>>1)+j,X*u,Y*u-98*(1-k)-(delante?14:tanda?74:56)*4*k*(1-k)-12,1.3,(t+j)*.42);continue;}      // los de adelante van bajos: ninguno pasa por delante de la cara
        const n=t-LLEGA+1;ctx.globalAlpha=apaga(c,12);
        if(!quieto&&n<6){ctx.save();ctx.globalAlpha=n<3?1:1-(n-2)/4;pinta(ctx,'estrella',0,X,Y-12,.72+.32*sale((n+1)/3));ctx.restore();if(n<2)continue;}      // la estrella ya trae sus tres billetes
        for(let b=0;b<3;b++){                       // los billetes: suben un poco y planean
          const r=azar(j*7+b*3+tanda*50),cae=24+r*12,q=Math.min(1,n/cae),alto=(52+40*azar(j+b*11))*Math.sin(Math.min(1,n/9)*Math.PI/2)*(1-Math.max(0,(n-9)/(cae-9)))**1.1,vuela=q<1;
          pinta(ctx,'billete'+(b%2?1-col:col),b+j,X+(r-.5)*70*sale(n/14)+(vuela?Math.sin(n*.27+b*2+j)*8:0),Y-6-Math.max(0,alto),1.16,(r-.5)*1.6+(vuela?Math.sin(n*.2+b+j*2)*.5:0));
        }
      }
    }
  }
  /* Lo que lleva en la mano mientras carga: crece en el puño, y lo sopesa. `n`: pasos cargando. El cuerpo se dibuja encima, así que asoma por detrás de los dedos. */
  function enMano(ctx,tipo,n,x,y,k,quieto){
    const u=Math.min(1,.4+n/14),b=quieto?0:Math.sin(n*.16)*3*u;
    if(tipo==='barrido'){pinta(ctx,'madeja1',quieto?0:Math.floor(n/14),x+27*k,y+(18-b)*k,.9*u*k);pinta(ctx,'madeja0',quieto?0:Math.floor(n/10),x+16*k,y+(-12+b)*k,1.2*u*k);}
    else if(tipo==='arbol')pinta(ctx,'bonsai',0,x+17*k,y+(-20+b*.7)*k,1.2*u*k);
    else{pinta(ctx,'fajo1',4,x+24*k,y+(8-b)*k,1.2*u*k);pinta(ctx,'fajo0',0,x+13*k,y+(-13+b)*k,1.34*u*k);}
  }
  function dibuja(ctx,c,spec,z,delante,quieto){
    ctx.save();ctx.translate(c.x,c.y);ctx.scale(c.type==='destello'?z:c.dir*z,z);
    if(c.type==='barrido')madejazo(ctx,c,spec,delante,quieto);else if(c.type==='arbol'){if(delante&&c.age<c.llega)vuelo(ctx,c,z,quieto);}else lluvia(ctx,c,spec,delante,quieto);
    ctx.restore();
  }
  return {VIDA,QUIEN,PISTAS,ARRIBA,altura,planta,reviento,dibuja,enMano,enredo,rueda,pinta,es:t=>!!hoja&&t in VIDA,get hoja(){return hoja;},set hoja(v){hoja=v;},get T(){return T;}};
})();
