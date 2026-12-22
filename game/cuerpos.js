// 18Z · Cuerpos: las DOS manos de cada luchador y lo que toman con ellas.
//
// Al estar quieto, golpear, rociar o lanzar, el torso se dibuja SIN brazos (`assets/cuerpo-<id>.webp`) y los brazos se arman
// aqui: hombro, codo y puño. Se decide donde va cada mano y el codo sale solo por trigonometria (dos huesos, teorema del
// coseno). Asi un arma nunca flota: primero se mueve el arma y las manos van a sus empuñaduras. Al caminar, saltar o patear
// se usan los brazos del dibujo, y el arma pasa por la recta que une los dos puños (MANOS).
//
// Unidades de la arena: un luchador mide 177, mira a la derecha y su origen esta entre los pies. Las posturas se escriben
// respecto del PECHO (el medio entre los hombros), asi le quedan bien a cualquiera. Aqui no hay reglas de juego.
const Cuerpos=(()=>{
  // Lo escribe `herramientas/cuerpo.py`: no editar a mano.
  const DATOS=/*<datos>*/{
    elboris:{"torso":[314,214],"talle":420,"alto":[318,0,98,60],"bajo":[318,64,65,60],"cerca":[318,192,65,60],"mano":[318,128,50,60],"ox":[23,20.5,13.0],"largo":[54.5,31.5,23.0],"grueso":[18.5,11.0],"hombros":[[89,89],[190,86]],"eje":142,"une":[166,169,137.5],"pie":[167.0,167.0,174.5,177.0,175.0,175.0,177.0,177.0],"usa":[0,1,2,7,4,5,6,7],"caja":[314,348]},
    eltono:{"torso":[307,214],"talle":406,"alto":[311,0,91,60],"bajo":[311,64,64,60],"cerca":[311,64,64,60],"mano":[311,128,60,60],"ox":[22,19.5,18.0],"largo":[49.8,26.5,23.0],"grueso":[17.5,16.0],"hombros":[[86,92],[188,88]],"eje":136,"une":[166,168,132.5],"pie":[167.0,167.0,164.0,176.5,179.0,179.0,175.5,176.5],"usa":[0,1,2,7,4,5,6,7],"caja":[307,352]},
    lamami:{"torso":[290,214],"talle":388,"alto":[294,0,90,60],"bajo":[294,64,60,60],"cerca":[294,64,60,60],"mano":[294,128,54,60],"ox":[24,21.5,16.5],"largo":[45.0,22.2,23.0],"grueso":[19.5,14.5],"hombros":[[82,91],[185,89]],"eje":143,"une":[168,171,130.0],"pie":[171.5,171.5,171.0,186.0,181.0,181.0,179.5,186.0],"usa":[0,1,2,7,4,5,6,7],"caja":[290,349]},
    lamon:{"torso":[294,214],"talle":393,"alto":[298,0,91,60],"bajo":[298,64,61,60],"cerca":[298,64,61,60],"mano":[298,128,48,60],"ox":[18,17.0,11.0],"largo":[56.7,33.5,23.0],"grueso":[15.0,9.0],"hombros":[[98,80],[166,75]],"eje":132,"une":[160,164,129.5],"pie":[179.5,179.5,179.5,183.0,187.5,187.5,184.0,183.0],"usa":[0,1,2,3,4,5,6,3],"caja":[294,349]},
    tiaevelyn:{"torso":[271,214],"talle":363,"alto":[275,0,84,60],"bajo":[275,64,53,60],"cerca":[275,64,53,60],"mano":[275,128,47,60],"ox":[19,16.0,11.0],"largo":[49.7,26.5,23.0],"grueso":[14.0,9.0],"hombros":[[71,90],[158,86]],"eje":116,"une":[164,167,112.5],"pie":[170.5,170.5,171.0,181.0,183.5,183.5,183.5,185.0],"usa":[0,1,2,3,4,5,6,7],"caja":[271,350]},
    pedrito:{"torso":[331,214],"talle":437,"alto":[335,0,98,60],"bajo":[335,64,65,60],"cerca":[335,64,65,60],"mano":[335,128,53,60],"ox":[23,22.0,12.5],"largo":[53.6,30.6,23.0],"grueso":[20.0,10.5],"hombros":[[102,84],[206,80]],"eje":153,"une":[166,168,141.0],"pie":[159.5,159.5,158.5,170.0,170.0,170.0,173.5,171.0],"usa":[0,1,2,3,4,5,6,7],"caja":[331,350]},
    tatan:{"torso":[311,214],"talle":409,"alto":[315,0,90,60],"bajo":[315,64,63,60],"cerca":[315,64,63,60],"mano":[315,128,62,60],"ox":[23,20.0,19.5],"largo":[47.1,24.1,23.0],"grueso":[18.0,17.5],"hombros":[[90,94],[197,89]],"eje":148,"une":[166,168,142.0],"pie":[163.0,163.0,161.0,176.0,176.5,176.5,175.5,176.0],"usa":[0,1,2,7,4,5,6,7],"caja":[311,350]}}/*</datos>*/;
  /* Donde estan los puños en los dibujos que si traen brazos, en pixeles de su recuadro: [atras x,y, adelante x,y] y, si el
     brazo de este lado cruza el tronco, [hombro x,y, codo x,y]. `m`: los ocho cuadros de la marcha. `p`: salto, plante, patada y poder. */
  const MANOS={
    elboris:{m:[[94,176,257,113],[94,176,257,113],[111,188,237,145],[170,180,238,141,150,90,130,128],[114,171,255,115,165,95,195,140],[114,171,255,115,165,95,195,140],[116,171,245,120,160,95,193,145],[118,179,230,140,150,95,165,143]],
      p:{1:[59,164,210,97],2:[15,177,125,138],3:[122,106,292,81],4:[62,104,135,85],5:[108,111,300,65]}},
    eltono:{m:[[94,175,256,112],[94,175,256,112],[114,187,236,146],[175,180,236,147,155,85,135,130],[116,171,251,115,160,95,185,137],[116,171,251,115,160,95,185,137],[121,171,244,116,160,95,183,140],[126,178,228,139,155,95,165,148]],
      p:{1:[55,168,208,107],2:[16,166,145,125],3:[115,108,285,83],4:[48,94,130,62],5:[104,122,310,62]}},
    lamami:{m:[[90,178,252,117],[90,178,252,117],[93,178,240,145],[159,181,241,143,150,85,125,130],[112,171,249,120,165,90,185,140],[112,171,249,120,165,90,185,140],[111,171,239,125,165,90,183,142],[118,170,234,137,155,90,165,145]],
      p:{1:[37,168,202,108],2:[17,162,165,121],3:[105,108,275,83],4:[57,104,135,93],5:[92,120,280,65]}},
    lamon:{m:[[100,171,251,106],[100,171,251,106],[100,170,252,110],[120,163,246,117,175,90,185,140],[117,162,252,113,170,90,190,145],[117,162,252,113,170,90,190,145],[116,162,241,118,170,90,188,148],[121,161,188,144,160,90,140,140]],
      p:{1:[37,168,188,103],2:[22,160,86,140],3:[110,95,280,70],4:[70,92,149,70],5:[85,125,280,60]}},
    tiaevelyn:{m:[[88,174,247,111],[88,174,247,111],[87,174,248,122],[121,169,244,129,165,85,175,140],[114,172,248,116,165,90,190,140],[114,172,248,116,165,90,190,140],[114,172,240,125,165,90,187,142],[116,170,228,139,160,90,168,145]],
      p:{1:[42,165,199,100],2:[15,167,144,109],3:[93,103,263,78],4:[48,91,116,73],5:[78,131,275,65]}},
    pedrito:{m:[[79,174,244,111],[79,174,244,111],[85,174,247,123],[114,164,226,135,155,85,165,140],[103,174,233,120,155,90,175,140],[103,174,233,120,155,90,175,140],[104,174,232,127,155,90,172,140],[111,168,222,139,150,90,162,143]],
      p:{1:[112,157,217,86],2:[65,140,142,88],3:[124,105,294,80],4:[60,102,147,52],5:[118,118,312,60]}},
    tatan:{m:[[90,176,254,114],[90,176,254,114],[109,187,233,149],[172,179,235,146,150,85,125,125],[113,174,249,117,160,95,185,140],[113,174,249,117,160,95,185,140],[116,174,242,119,160,95,183,142],[121,177,227,140,155,95,163,147]],
      p:{1:[45,175,217,110],2:[16,174,160,132],3:[118,110,288,85],4:[57,98,152,87],5:[82,128,295,65]}}
  };
  const mezcla=(a,b,k)=>a+(b-a)*k,suave=k=>k<=0?0:k>=1?1:k*k*(3-2*k),tope=(x,a,b)=>Math.max(a,Math.min(b,x));

  /* ---------- EL BRAZO ----------
     Hombro, codo, muñeca y puño. `H` es el centro del puño y `eje` el angulo de lo que empuña: un puño cierra ATRAVESADO, asi que la
     mano gira en la muñeca hasta quedar perpendicular a la pieza, hasta donde gira una muñeca (GIRO). El codo cae hacia
     abajo y atras, nunca por delante de la mano. Si no alcanza, el brazo se estira hasta un 10% (el hombro acompaña) y no mas: se devuelve donde quedo la mano DE VERDAD. */
  const GIRO=.72,dif=(a,b)=>Math.atan2(Math.sin(a-b),Math.cos(a-b));
  /* Se prueban todas las direcciones de la mano, con el codo a un lado y al otro, y gana la postura mas comoda: puño atravesado,
     muñeca poco doblada, codo abajo y atras, brazo sin estirar. Una vuelta gruesa de 6° y otra fina alrededor de la mejor. */
  function dobla(D,U,S,H,eje=null){
    const [a0,b0,pal]=D.largo.map(v=>v*U),max=a0+b0;let B=null;
    const prueba=phi=>{
      const px=Math.cos(phi)*pal,py=Math.sin(phi)*pal;let x=H[0]-px-S[0],y=H[1]-py-S[1],d=Math.hypot(x,y)||1e-3;const falta=Math.max(0,d/(max*1.098)-1),f=tope(d/(max*.998),1,1.1),a=a0*f,b=b0*f;
      if(falta){const k=1/(1+falta);x*=k;y*=k;d*=k;}
      const corto=Math.max(0,Math.abs(a-b)+2-d),dd=Math.max(d,Math.abs(a-b)+1),base=Math.atan2(y,x),q=Math.acos(tope((a*a+dd*dd-b*b)/(2*a*dd),-1,1));
      const c=eje===null?0:Math.PI/2-Math.abs(Math.PI/2-Math.abs(dif(phi,eje+Math.PI/2)));
      for(const t of [base+q,base-q]){
        const E=[S[0]+Math.cos(t)*a,S[1]+Math.sin(t)*a],W=[S[0]+x,S[1]+y],al=Math.atan2(W[1]-E[1],W[0]-E[0]),m=dif(phi,al),g=Math.max(0,Math.abs(m)-GIRO);
        const J=60*g*g+.4*m*m+2.4*c*c+300*falta*falta+18*(f-1)+corto*corto+.045*(S[1]+y/2-E[1])+.02*(E[0]-S[0]-x/2)+.16*Math.max(0,S[1]+9-E[1]);      // el codo no sube al hombro: ahi taparia la cara
        if(!B||J<B.J)B={J,S,E,W,H:[W[0]+px,W[1]+py],phi,f,muneca:m,cierra:c};
      }
    };
    for(let i=0;i<60;i++)prueba(i*Math.PI/30);
    for(const paso of [.026,.0065]){const o=B.phi;for(let i=-4;i<=4;i++)if(i)prueba(o+i*paso);}
    return B;      // `cierra`: cuanto le falta al puño para quedar atravesado (0 = perfecto); `muneca`: cuanto giro
  }
  // `que`: 'todo', 'brazo' (hasta la muñeca) o 'mano', para poner algo entre los dos.
  function brazo(g,img,D,U,B,cerca,que='todo'){
    const {S,E,W,f,phi}=B,[ux,vx,mx]=D.ox,[ro,rm]=D.grueso;
    const pon=(r,P,a,o,e)=>{g.save();g.translate(P[0],P[1]);g.rotate(a);g.scale(U*e,U);g.drawImage(img,...r,-o,-r[3]/2,r[2],r[3]);g.restore();};
    const nudo=(P,r)=>{g.fillStyle='#140d1c';g.beginPath();g.arc(P[0],P[1],r*U+.8,0,7);g.fill();};
    if(que!=='mano'){nudo(E,ro);nudo(W,rm);pon(D.alto,S,Math.atan2(E[1]-S[1],E[0]-S[0]),ux,f);pon(cerca?D.cerca:D.bajo,E,Math.atan2(W[1]-E[1],W[0]-E[0]),vx,f);}
    if(que!=='brazo')pon(D.mano,W,phi,mx,1);                       // el puño, siempre encima: es lo que se tiene que ver
  }

  /* ---------- LOS GOLPES ----------
     Cada arma larga es un cuerpo rigido: un centro de agarre `g` (respecto del pecho), un angulo `a`, la separacion `s` de las
     manos y `c`, que punto del mango cae en ese centro (las manos se corren: cerca del peso al cargarlo, atras al golpear).
     Preparar frena al llegar atras; el golpe ACELERA (t²: par constante) y pasa de largo; al recuperar, el peso manda: se queda
     un instante abajo y vuelve. `peso` inclina el cuerpo. */
  const LARGAS={
    letrero:{peso:1,filo:[62,122],reposo:{g:[24,40],a:-.64,s:34,c:26},atras:{g:[-7,27],a:-2.4,s:26,c:4},golpe:{g:[36,21],a:.02,s:26,c:0},sigue:{g:[30,30],a:.42,s:26,c:4}},
    semaforo:{peso:1.5,filo:[64,152],reposo:{g:[22,40],a:-.7,s:34,c:34},atras:{g:[-9,29],a:-2.5,s:28,c:4},golpe:{g:[36,22],a:.04,s:28,c:0},sigue:{g:[27,38],a:.62,s:28,c:6}},
    bate:{peso:.7,filo:[30,80],reposo:{g:[24,27],a:-1.12,s:15,c:7},atras:{g:[-14,25],a:-2.4,s:15,c:7},golpe:{g:[39,13],a:0,s:15,c:7},sigue:{g:[31,24],a:.5,s:15,c:7}},
    baston:{peso:.4,una:true,guardia:[-2,26],filo:[24,74],reposo:{g:[42,14],a:-1.02,s:0,c:0},atras:{g:[14,16],a:-2.4,s:0,c:0},golpe:{g:[70,5],a:.02,s:0,c:0},sigue:{g:[58,26],a:.6,s:0,c:0}}
  };
  const entre=(A,B,k,comba=0)=>({g:[mezcla(A.g[0],B.g[0],k),mezcla(A.g[1],B.g[1],k)-comba*Math.sin(Math.PI*k)],a:mezcla(A.a,B.a,k),s:mezcla(A.s,B.s,k),c:mezcla(A.c,B.c,k)});
  // `t`: pasos desde que se pulso; `m`: sus tiempos (preparar, activo, recuperar). Sin `t`, el reposo.
  function golpe(id,t,m){
    const L=LARGAS[id];if(!(t>=0))return {...entre(L.reposo,L.reposo,0),cuerpo:0};
    // El daño cae en el paso `wind`: ahi el arma tiene que estar tocando. Prepara la primera mitad y baja en la segunda.
    const sube=m.wind*.52,fin=m.wind+m.active;
    if(t<sube){const k=1-(1-t/sube)**2;return {...entre(L.reposo,L.atras,k),cuerpo:-.07*L.peso*k,v:0};}
    if(t<=m.wind){const k=((t-sube)/(m.wind-sube))**2;return {...entre(L.atras,L.golpe,k,-5),cuerpo:mezcla(-.07,.07,k)*L.peso,v:1};}
    if(t<fin)return {...entre(L.golpe,L.sigue,1-(1-(t-m.wind)/m.active)**2),cuerpo:.07*L.peso,v:1-(t-m.wind)/m.active};
    const r=tope((t-m.wind-m.active)/m.recover,0,1),k=suave((r-.18)/.82);
    return {...entre(L.sigue,L.reposo,k,5),cuerpo:.07*L.peso*(1-k),v:0};
  }
  const agarre=q=>{const x=Math.cos(q.a)*q.s/2,y=Math.sin(q.a)*q.s/2;return {cerca:[q.g[0]-x,q.g[1]-y],lejos:[q.g[0]+x,q.g[1]+y]};};

  // La estela: el barrido real de la punta en los ultimos tres pasos, no un arco de adorno. Se dibuja por detras del arma.
  function estela(g,id,t,m){
    const L=LARGAS[id],q0=t>=0&&t<=m.wind+m.active?golpe(id,t,m):null;if(!q0||!q0.v)return;
    const P=(u,r)=>{const q=golpe(id,Math.max(m.wind*.52,u),m);return [q.g[0]+Math.cos(q.a)*(r-q.c),q.g[1]+Math.sin(q.a)*(r-q.c)];},N=9;
    for(let i=0;i<N;i++){
      const u0=t-3+3*i/N,u1=t-3+3*(i+1)/N;if(u1<=m.wind*.52)continue;
      const [a,b]=[P(u0,L.filo[1]),P(u1,L.filo[1])],[c,d]=[P(u1,L.filo[0]),P(u0,L.filo[0])];
      g.globalAlpha=.62*((i+1)/N)**1.7;g.fillStyle=i>N-4?'#fffbe6':'#ffdf86';g.beginPath();g.moveTo(...a);g.lineTo(...b);g.lineTo(...c);g.lineTo(...d);g.fill();
    }
    g.globalAlpha=1;
  }

  /* ---------- LOS EQUIPOS: donde va cada mano ----------
     `n`: pasos desde el ultimo tiro (o Infinity). Todo respecto del pecho. */
  const amortigua=n=>n<14?Math.exp(-n/3.4)*Math.cos(n*.62):0;                     // resorte: patea, vuelve, se pasa un poco y queda
  const MANILLA=[-45,46],LANZA=5;
  function equipo(tipo,{usa,n,t,quieto}){
    if(tipo==='terremoto'){                                                       // lanza a dos manos: la de atras en el gatillo, la de adelante sostiene el cañon
      const j=usa&&!quieto?Math.sin(t*41)*.8:0,a=usa?-.02+j*.012:.16,x=usa?3-Math.abs(j):1,y=usa?31+j*.4:35,Q=(u,v)=>[x+Math.cos(a)*u-Math.sin(a)*v,y+Math.sin(a)*u+Math.cos(a)*v];
      return {lanza:[x,y],a,cerca:Q(0,0),lejos:Q(Armas.APOYO,0),eje:[a+Armas.MANGO,a+Armas.MANGO],cuerpo:usa?-.035:0};
    }
    if(tipo==='bazuca'){                                                          // el tubo descansa en el hombro y las manos cuelgan de el
      const k=amortigua(n),a=-.04-.1*k,x=-8-13*k,y=9-3*k,Q=u=>[x+Math.cos(a)*u-Math.sin(a)*17,y+Math.sin(a)*u+Math.cos(a)*17];
      return {tubo:[x,y],a,cerca:Q(Armas.PUNOS[0]-1),lejos:Q(Armas.PUNOS[1]-1),eje:[a+1.5,a+1.5],cuerpo:-.075*k};
    }
    // La parrilla: una mano en la manilla. Al lanzar deja la manilla, toma el choripan de la reja, baja junto a la cadera y lo
    // suelta por delante, de abajo hacia arriba, que es como empieza su vuelo. Nunca pasa por la cara.
    const pasos=[[0,-46,47],[1,-58,50],[3,-14,54],[LANZA,32,9],[7,29,-3],[9,8,34],[13,...MANILLA]];
    let M=MANILLA,pan=null,cuerpo=0;
    if(n<13){let i=0;while(n>=pasos[i+1][0])i++;const [a,x,y]=pasos[i],[b,u,v]=pasos[i+1],k=i===2?((n-a)/(b-a))**1.5:suave((n-a)/(b-a));M=[mezcla(x,u,k),mezcla(y,v,k)];cuerpo=n<1?-.1:n<LANZA?mezcla(-.1,.06,(n-1)/(LANZA-1)):.06*(1-(n-LANZA)/(13-LANZA));if(n<LANZA)pan=mezcla(1.2,-.7,n/LANZA);}
    return {cerca:M,lejos:[51,5],eje:[null,null],pan,suelta:n<12,cuerpo};
  }

  /* ---------- EL MARCO: del recuadro del dibujo a las unidades de la arena ---------- */
  // `x0`,`y0`: donde empieza el recuadro. `pecho` y `hombros`, ya en unidades. `ancho`: al caminar el tronco va algo de perfil.
  function marco(D,x0,y0=-173,ancho=1){
    const U=177/D.caja[1],P=([x,y])=>[x0+(D.une[2]+(x-D.une[2])*(y<100?1:ancho))*U,y0+y*U],[c,l]=[[5,8],[-11,11]].map(([x,y],i)=>P([D.hombros[i][0]+x,D.hombros[i][1]+y]));      // la articulacion va dentro del hombro: al bajar el brazo, la manga no asoma por arriba
    return {U,P,cerca:c,lejos:l,pecho:[(c[0]+l[0])/2,(c[1]+l[1])/2],cintura:P([D.une[2],D.une[0]]),x0,y0};
  }
  // Los puños de un cuadro que trae brazos, en unidades. `e`: unidades por pixel; `x0`: donde empieza su recuadro.
  function manos(id,marcha,n,e,x0){
    const q=marcha?MANOS[id]?.m[n]:MANOS[id]?.p[n];if(!q)return null;
    const P=i=>[x0+q[i]*e,-173+q[i+1]*e];
    return {atras:P(0),adelante:P(2),cruza:q.length>4?[P(4),P(6)]:null};
  }
  return {DATOS,MANOS,LARGAS,MANILLA,LANZA,GIRO,PICO:[78,-112],dobla,brazo,golpe,agarre,estela,equipo,marco,manos,mezcla,suave,tope};
})();
