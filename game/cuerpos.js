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
    elboris:{"torso":[314,214],"alto":[318,0,98,60],"bajo":[318,64,90,60],"cerca":[318,128,90,60],"ox":[23,20.5],"largo":[54.5,54.5],"codo":18.5,"hombros":[[89,89],[190,86]],"eje":142,"caja":[314,348]},
    eltono:{"torso":[307,214],"alto":[311,0,91,60],"bajo":[311,64,89,60],"cerca":[311,64,89,60],"ox":[22,19.5],"largo":[49.8,49.5],"codo":17.5,"hombros":[[86,92],[188,88]],"eje":136,"caja":[307,352]},
    lamami:{"torso":[290,214],"alto":[294,0,90,60],"bajo":[294,64,81,60],"cerca":[294,64,81,60],"ox":[24,21.5],"largo":[45.0,45.2],"codo":19.5,"hombros":[[82,91],[185,89]],"eje":143,"caja":[290,349]},
    lamon:{"torso":[294,214],"alto":[298,0,91,60],"bajo":[298,64,88,60],"cerca":[298,64,88,60],"ox":[18,17.0],"largo":[56.7,56.5],"codo":15.0,"hombros":[[98,80],[166,75]],"eje":132,"caja":[294,349]},
    tiaevelyn:{"torso":[271,214],"alto":[275,0,84,60],"bajo":[275,64,79,60],"cerca":[275,64,79,60],"ox":[19,16.0],"largo":[49.7,49.5],"codo":14.0,"hombros":[[71,90],[158,86]],"eje":116,"caja":[271,350]},
    pedrito:{"torso":[331,214],"alto":[335,0,98,60],"bajo":[335,64,93,60],"cerca":[335,64,93,60],"ox":[23,22.0],"largo":[53.6,53.6],"codo":20.0,"hombros":[[102,84],[206,80]],"eje":153,"caja":[331,350]},
    tatan:{"torso":[311,214],"alto":[315,0,90,60],"bajo":[315,64,87,60],"cerca":[315,64,87,60],"ox":[23,20.0],"largo":[47.1,47.1],"codo":18.0,"hombros":[[90,94],[197,89]],"eje":148,"caja":[311,350]}}/*</datos>*/;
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
     De un hombro S a una mano H con dos huesos. Si no alcanza, el brazo se estira hasta un 10% (el hombro acompaña) y no mas:
     la funcion devuelve donde quedo la mano DE VERDAD. El codo cae siempre hacia abajo. */
  function dobla(D,U,S,H){
    let [a,b]=D.largo.map(v=>v*U),x=H[0]-S[0],y=H[1]-S[1],d=Math.hypot(x,y)||1e-3;
    const max=a+b,f=tope(d/(max*.998),1,1.1);a*=f;b*=f;
    if(d>max*1.098){const k=max*1.098/d;x*=k;y*=k;d=max*1.098;}
    d=Math.max(d,Math.abs(a-b)+1);
    const base=Math.atan2(y,x),q=Math.acos(tope((a*a+d*d-b*b)/(2*a*d),-1,1));
    const uno=[base+q,base-q].map(t=>[S[0]+Math.cos(t)*a,S[1]+Math.sin(t)*a]),E=uno[0][1]>=uno[1][1]?uno[0]:uno[1];
    return {S,E,H:[S[0]+x,S[1]+y],f};
  }
  function brazo(g,img,D,U,B,cerca){
    const {S,E,H,f}=B,[ux,vx]=D.ox;
    g.fillStyle='#140d1c';g.beginPath();g.arc(E[0],E[1],D.codo*U+.9,0,7);g.fill();
    for(const [r,P,Q,o] of [[D.alto,S,E,ux],[cerca?D.cerca:D.bajo,E,H,vx]]){
      g.save();g.translate(P[0],P[1]);g.rotate(Math.atan2(Q[1]-P[1],Q[0]-P[0]));g.scale(U*f,U);g.drawImage(img,...r,-o,-r[3]/2,r[2],r[3]);g.restore();
    }
  }

  /* ---------- LOS GOLPES ----------
     Cada arma larga es un cuerpo rigido: un centro de agarre `g` (respecto del pecho), un angulo `a`, la separacion `s` de las
     manos y `c`, que punto del mango cae en ese centro (las manos se corren: cerca del peso al cargarlo, atras al golpear).
     Preparar frena al llegar atras; el golpe ACELERA (t²: par constante) y pasa de largo; al recuperar, el peso manda: se queda
     un instante abajo y vuelve. `peso` inclina el cuerpo. */
  const LARGAS={
    letrero:{peso:1,filo:[62,122],reposo:{g:[21,33],a:-.86,s:40,c:26},atras:{g:[-7,27],a:-2.4,s:26,c:4},golpe:{g:[36,15],a:.02,s:26,c:0},sigue:{g:[30,30],a:.42,s:26,c:4}},
    semaforo:{peso:1.5,filo:[64,152],reposo:{g:[16,34],a:-.92,s:38,c:34},atras:{g:[-9,29],a:-2.5,s:28,c:4},golpe:{g:[36,16],a:.04,s:28,c:0},sigue:{g:[27,38],a:.62,s:28,c:6}},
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
    if(tipo==='terremoto'){                                                       // una apunta, la otra guia la manguera
      const j=usa&&!quieto?Math.sin(t*41)*.9:0;
      return usa?{lejos:[55-Math.abs(j),15+j],cerca:[15,33+j*.6],a:.02+j*.012,cuerpo:-.035}:{lejos:[44,27],cerca:[2,45],a:-.14,cuerpo:0};
    }
    if(tipo==='bazuca'){                                                          // el tubo descansa en el hombro y las manos cuelgan de el
      const k=amortigua(n),a=-.04-.1*k,x=-8-13*k,y=9-3*k,Q=u=>[x+Math.cos(a)*u-Math.sin(a)*16,y+Math.sin(a)*u+Math.cos(a)*16];
      return {tubo:[x,y],a,cerca:Q(Armas.PUNOS[0]-1),lejos:Q(Armas.PUNOS[1]-1),cuerpo:-.075*k};
    }
    // La parrilla: una mano en la manilla. Al lanzar deja la manilla, toma el choripan de la reja, baja junto a la cadera y lo
    // suelta por delante, de abajo hacia arriba, que es como empieza su vuelo. Nunca pasa por la cara.
    const pasos=[[0,-46,47],[1,-58,50],[3,-14,54],[LANZA,32,9],[7,29,-3],[9,8,34],[13,...MANILLA]];
    let M=MANILLA,pan=null,cuerpo=0;
    if(n<13){let i=0;while(n>=pasos[i+1][0])i++;const [a,x,y]=pasos[i],[b,u,v]=pasos[i+1],k=i===2?((n-a)/(b-a))**1.5:suave((n-a)/(b-a));M=[mezcla(x,u,k),mezcla(y,v,k)];cuerpo=n<1?-.1:n<LANZA?mezcla(-.1,.06,(n-1)/(LANZA-1)):.06*(1-(n-LANZA)/(13-LANZA));if(n<LANZA)pan=mezcla(1.2,-.7,n/LANZA);}
    return {cerca:M,lejos:[51,5],pan,suelta:n<12,cuerpo};
  }

  /* ---------- EL MARCO: del recuadro del dibujo a las unidades de la arena ---------- */
  // `x0`: donde empieza el recuadro. `pecho` y `hombros`, ya en unidades.
  function marco(D,x0){
    const U=177/D.caja[1],P=([x,y])=>[x0+x*U,-173+y*U],[c,l]=[[4,10],[-12,14]].map(([x,y],i)=>P([D.hombros[i][0]+x,D.hombros[i][1]+y]));      // la articulacion va dentro del hombro: al bajar el brazo, la manga no asoma por arriba
    return {U,P,cerca:c,lejos:l,pecho:[(c[0]+l[0])/2,(c[1]+l[1])/2],cintura:P([D.eje,D.caja[1]*.53]),x0};
  }
  // Los puños de un cuadro que trae brazos, en unidades. `e`: unidades por pixel; `x0`: donde empieza su recuadro.
  function manos(id,marcha,n,e,x0){
    const q=marcha?MANOS[id]?.m[n]:MANOS[id]?.p[n];if(!q)return null;
    const P=i=>[x0+q[i]*e,-173+q[i+1]*e];
    return {atras:P(0),adelante:P(2),cruza:q.length>4?[P(4),P(6)]:null};
  }
  return {DATOS,MANOS,LARGAS,MANILLA,LANZA,dobla,brazo,golpe,agarre,estela,equipo,marco,manos,mezcla,suave,tope};
})();
