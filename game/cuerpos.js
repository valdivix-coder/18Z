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
    falzate:{"torso":[302,214],"talle":404,"alto":[306,0,94,60],"bajo":[306,64,62,60],"cerca":[306,64,62,60],"mano":[306,128,53,60],"ox":[23,20.5,14.0],"largo":[51.5,28.0,23.0],"grueso":[18.5,12.0],"hombros":[[85,92],[184,90]],"eje":142,"une":[168,168,128.5],"pie":[169.5,169.5,169.5,181.5,172.0,172.0,177.5,181.5],"usa":[0,1,2,7,4,5,6,7],"caja":[302,350]},
    elboris:{"torso":[314,214],"talle":420,"alto":[318,0,98,60],"bajo":[318,64,65,60],"cerca":[318,192,65,60],"mano":[318,128,50,60],"ox":[23,20.5,13.0],"largo":[54.5,31.5,23.0],"grueso":[18.5,11.0],"hombros":[[89,89],[190,86]],"eje":142,"une":[166,169,137.5],"pie":[167.0,167.0,174.5,177.0,175.0,175.0,177.0,177.0],"usa":[0,1,2,7,4,5,6,7],"caja":[314,348]},
    eltono:{"torso":[307,214],"talle":406,"alto":[311,0,91,60],"bajo":[311,64,64,60],"cerca":[311,64,64,60],"mano":[311,128,60,60],"ox":[22,19.5,18.0],"largo":[49.8,26.5,23.0],"grueso":[17.5,16.0],"hombros":[[86,92],[188,88]],"eje":136,"une":[166,168,132.5],"pie":[167.0,167.0,164.0,176.5,179.0,179.0,175.5,176.5],"usa":[0,1,2,7,4,5,6,7],"caja":[307,352]},
    lamami:{"torso":[290,214],"talle":388,"alto":[294,0,90,60],"bajo":[294,64,60,60],"cerca":[294,64,60,60],"mano":[294,128,54,60],"ox":[24,21.5,16.5],"largo":[45.0,22.2,23.0],"grueso":[19.5,14.5],"hombros":[[82,91],[185,89]],"eje":143,"une":[168,171,130.0],"pie":[171.5,171.5,171.0,186.0,181.0,181.0,179.5,186.0],"usa":[0,1,2,7,4,5,6,7],"caja":[290,349]},
    lamon:{"torso":[294,214],"talle":393,"alto":[298,0,91,60],"bajo":[298,64,61,60],"cerca":[298,64,61,60],"mano":[298,128,48,60],"ox":[18,17.0,11.0],"largo":[56.7,33.5,23.0],"grueso":[15.0,9.0],"hombros":[[98,80],[166,75]],"eje":132,"une":[160,164,129.5],"pie":[179.5,179.5,179.5,183.0,187.5,187.5,184.0,183.0],"usa":[0,1,2,3,4,5,6,3],"caja":[294,349]},
    tiaevelyn:{"torso":[271,214],"talle":363,"alto":[275,0,84,60],"bajo":[275,64,53,60],"cerca":[275,64,53,60],"mano":[275,128,47,60],"ox":[19,16.0,11.0],"largo":[49.7,26.5,23.0],"grueso":[14.0,9.0],"hombros":[[71,90],[158,86]],"eje":116,"une":[164,167,112.5],"pie":[170.5,170.5,171.0,181.0,183.5,183.5,183.5,185.0],"usa":[0,1,2,3,4,5,6,7],"caja":[271,350]},
    pedrito:{"torso":[331,214],"talle":437,"alto":[335,0,98,60],"bajo":[335,64,65,60],"cerca":[335,64,65,60],"mano":[335,128,53,60],"ox":[23,22.0,12.5],"largo":[53.6,30.6,23.0],"grueso":[20.0,10.5],"hombros":[[102,84],[206,80]],"eje":153,"une":[166,168,141.0],"pie":[159.5,159.5,158.5,170.0,170.0,170.0,173.5,171.0],"usa":[0,1,2,3,4,5,6,7],"caja":[331,350]},
    tatan:{"torso":[311,214],"talle":409,"alto":[315,0,90,60],"bajo":[315,64,63,60],"cerca":[315,64,63,60],"mano":[315,128,62,60],"ox":[23,20.0,19.5],"largo":[47.1,24.1,23.0],"grueso":[18.0,17.5],"hombros":[[90,94],[197,89]],"eje":148,"une":[166,168,142.0],"pie":[163.0,163.0,161.0,176.0,176.5,176.5,175.5,176.0],"usa":[0,1,2,7,4,5,6,7],"caja":[311,350]},
    soajane:{"torso":[312,214],"talle":417,"alto":[316,0,97,60],"bajo":[316,64,61,60],"cerca":[316,64,61,60],"mano":[316,128,48,60],"ox":[23,21.0,11.0],"largo":[53.0,29.8,23.0],"grueso":[19.0,9.0],"hombros":[[98,88],[192,84]],"eje":148,"une":[168,171,133.0],"pie":[176,176,178,179,181,181,183,183],"usa":[0,1,2,7,4,5,6,7],"caja":[312,350]},
    papito:{"torso":[284,214],"talle":379,"alto":[288,0,87,60],"bajo":[288,64,54,60],"cerca":[288,64,54,60],"mano":[288,128,51,60],"ox":[22,18.0,12.5],"largo":[47.6,24.1,23.0],"grueso":[16.0,10.5],"hombros":[[78,88],[174,82]],"eje":135,"une":[164,168,121.0],"pie":[194.0,194.0,196.5,197.5,191.0,191.0,195.5,197.5],"usa":[0,1,2,7,4,5,6,7],"caja":[284,347]},
    abuela:{"torso":[294,214],"talle":393,"alto":[298,0,91,60],"bajo":[298,64,55,60],"cerca":[298,64,55,60],"mano":[298,128,50,60],"ox":[23,20.5,10.5],"largo":[47.6,24.8,23.0],"grueso":[18.5,8.5],"hombros":[[81,92],[182,85]],"eje":138,"une":[166,170,128.0],"pie":[200.5,200.5,194.5,190.0,187.5,187.5,194.5,190.0],"usa":[0,1,2,7,4,5,6,7],"caja":[294,349]},
    fiera:{"torso":[299,214],"talle":395,"alto":[303,0,88,60],"bajo":[303,64,54,60],"cerca":[303,64,54,60],"mano":[303,128,49,60],"ox":[22,19.0,10.5],"largo":[47.8,24.5,23.0],"grueso":[17.0,8.5],"hombros":[[95,92],[188,86]],"eje":142,"une":[162,167,134.0],"pie":[194.5,194.5,191.5,198.0,195.0,195.0,200.5,198.0],"usa":[0,1,2,7,4,5,6,7],"caja":[299,349]}}/*</datos>*/;
  /* Donde estan los puños en los dibujos que si traen brazos, en pixeles de su recuadro: [atras x,y, adelante x,y] y, si el
     brazo de este lado cruza el tronco, [hombro x,y, codo x,y]. `m`: los ocho cuadros de la marcha. `p`: salto, plante, patada y poder. */
  const MANOS={
    falzate:{m:[[94,176,257,113],[94,176,257,113],[111,188,237,145],[170,180,238,141,150,90,130,128],[114,171,255,115,165,95,195,140],[114,171,255,115,165,95,195,140],[116,171,245,120,160,95,193,145],[118,179,230,140,155,95,165,143]],p:{1:[55,174,210,90],2:[15,169,133,88],3:[110,110,286,83],4:[62,99,133,72],5:[103,111,287,70]}},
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
      p:{1:[45,175,217,110],2:[16,174,160,132],3:[118,110,288,85],4:[57,98,152,87],5:[82,128,295,65]}},
    soajane:{m:[[109,193,251,84],[109,193,251,84],[142,197,249,93],[177,188,251,84,157,89,142,148],[109,178,259,90,174,87,213,139],[109,178,259,90,174,87,213,139],[125,184,258,94,179,89,213,143],[133,184,253,90,183,87,211,139]],
      p:{1:[95,169,223,97],2:[16,158,169,67],3:[118,144,302,72],4:[48,87,134,95],5:[77,141,295,60]}},
    papito:{m:[[116,196,258,94],[116,196,258,94],[149,200,254,98],[179,190,253,90,164,92,144,150],[115,183,258,95,181,84,204,132],[115,183,258,95,181,84,204,132],[125,190,255,102,184,89,209,134],[133,189,255,96,181,82,206,127]],
      p:{1:[75,176,213,96],2:[15,175,160,75],3:[98,145,268,72],4:[48,92,128,95],5:[67,138,280,62]}},
    abuela:{m:[[117,200,264,92],[117,200,264,92],[131,196,258,98],[122,190,262,95,180,105,222,140],[108,195,271,90,185,105,228,138],[108,195,271,90,185,105,228,138],[129,190,262,94,180,105,222,140],[122,190,262,95,180,105,222,140]],
      p:{1:[86,170,228,98],2:[16,172,163,73],3:[116,148,283,77],4:[42,80,126,98],5:[54,144,274,72]}},
    fiera:{m:[[125,192,258,90],[125,192,258,90],[142,194,250,94],[135,183,256,90,183,100,222,132],[119,181,261,88,183,100,222,132],[119,181,261,88,183,100,222,132],[133,185,261,92,183,100,222,135],[135,183,256,90,183,100,222,132]],
      p:{1:[85,172,215,98],2:[18,162,166,72],3:[122,145,283,78],4:[62,85,132,94],5:[70,142,287,68]}}
  };
  const mezcla=(a,b,k)=>a+(b-a)*k,suave=k=>k<=0?0:k>=1?1:k*k*(3-2*k),tope=(x,a,b)=>Math.max(a,Math.min(b,x));

  /* ---------- EL BRAZO ----------
     Hombro, codo, muñeca y puño. `H` es el centro del puño y `eje` el angulo de lo que empuña: un puño cierra ATRAVESADO, asi que la
     mano gira en la muñeca hasta quedar perpendicular a la pieza, hasta donde gira una muñeca (GIRO). El codo cae hacia
     abajo y atras, nunca por delante de la mano. Si no alcanza, el brazo se estira hasta un 10% (el hombro acompaña) y no mas: se devuelve donde quedo la mano DE VERDAD. */
  const GIRO=.72,dif=(a,b)=>Math.atan2(Math.sin(a-b),Math.cos(a-b));
  /* Se prueban todas las direcciones de la mano, con el codo a un lado y al otro, y gana la postura mas comoda: puño atravesado,
     muñeca poco doblada, codo abajo y atras, brazo sin estirar. `corto`: el brazo que apunta hacia quien mira se ve mas corto (1 = de lado).
     `lado`: hacia donde prefiere abrirse el codo (positivo, atras; negativo, adelante): asi los antebrazos no se cruzan. Una vuelta gruesa de 6° y otra fina alrededor de la mejor. */
  function dobla(D,U,S,H,eje=null,fuerza=1,corto=1,lado=.055,carga=false){
    const pal=D.largo[2]*U,[a0,b0]=D.largo.map(v=>v*U*corto),max=a0+b0;let B=null;
    const prueba=phi=>{
      const px=Math.cos(phi)*pal,py=Math.sin(phi)*pal;let x=H[0]-px-S[0],y=H[1]-py-S[1],d=Math.hypot(x,y)||1e-3;const falta=Math.max(0,d/(max*1.098)-1),f=tope(d/(max*.998),1,1.1),a=a0*f,b=b0*f;
      if(falta){const k=1/(1+falta);x*=k;y*=k;d*=k;}
      const junto=Math.max(0,Math.abs(a-b)+2-d),dd=Math.max(d,Math.abs(a-b)+1),base=Math.atan2(y,x),q=Math.acos(tope((a*a+dd*dd-b*b)/(2*a*dd),-1,1));
      const c=eje===null?0:Math.PI/2-Math.abs(Math.PI/2-Math.abs(dif(phi,eje+Math.PI/2)));
      for(const t of [base+q,base-q]){
        const E=[S[0]+Math.cos(t)*a,S[1]+Math.sin(t)*a],W=[S[0]+x,S[1]+y],al=Math.atan2(W[1]-E[1],W[0]-E[0]),m=dif(phi,al),g=Math.max(0,Math.abs(m)-GIRO);
        // Mientras se planta el pie, recoge el codo por debajo del hombro.
        const recoge=carga?Math.max(0,S[1]+14-E[1]):0;
        const J=.035*recoge*recoge+160*g*g+.4*m*m+2.4*fuerza*c*c+300*falta*falta+18*(f-1)+junto*junto+.045*(S[1]+y/2-E[1])+lado*(E[0]-S[0]-x/2)+.16*Math.max(0,S[1]+9-E[1]);      // el codo no sube al hombro: ahi taparia la cara
        if(!B||J<B.J)B={J,S,E,W,H:[W[0]+px,W[1]+py],phi,f:f*corto,estira:f,muneca:m,cierra:c};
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
    if(B.piezas){
      // Cada manga va de articulación a articulación. La mano pivota en el centro del mango.
      const tela=(n,A,Z,ini,fin)=>{
        g.save();g.translate(...A);g.rotate(Math.atan2(Z[1]-A[1],Z[0]-A[0]));
        const k=Math.hypot(Z[0]-A[0],Z[1]-A[1])/(fin-ini);
        g.drawImage(B.piezas,n*112,416,112,56,-ini*k,-25*U,112*k,50*U);g.restore();
      };
      if(que!=='mano'){
        nudo(E,ro);tela(cerca?2:0,S,E,24,88);tela(cerca?3:1,E,W,20,88);
      }
      if(que!=='brazo'){
        g.save();g.translate(...B.H);g.rotate(phi);g.scale(U,U);
        g.drawImage(B.piezas,448+64*B.agarre,416,64,64,-39,-31,64,64);g.restore();
      }
      return;
    }
    if(que!=='mano'){nudo(E,ro);nudo(W,rm);pon(D.alto,S,Math.atan2(E[1]-S[1],E[0]-S[0]),ux,f);pon(cerca?D.cerca:D.bajo,E,Math.atan2(W[1]-E[1],W[0]-E[0]),vx,f);}
    if(que!=='brazo')pon(D.mano,W,phi,mx,1);                       // el puño, siempre encima: es lo que se tiene que ver
  }

  /* ---------- LOS GOLPES: un bateador diestro ----------
     Quien pelea muestra el pecho y mira a la derecha: su brazo IZQUIERDO es el de adelante (`lejos`) y el DERECHO el de atras (`cerca`).
     Como en el beisbol, la mano de adelante va en la BASE del mango y la de atras ENCIMA, juntas y sin cambiarse nunca. Todo se
     escribe respecto del pecho, en cinco posturas: guardia (el arma sobre el hombro de atras), carga (las manos van atras),
     bajada, contacto (los dos brazos estirados en V) y salida (la punta sube por delante).
     El arma gira en un PLANO inclinado, en tres dimensiones: pasa por delante del cuerpo y ahi se ve mas corta, porque apunta a
     quien mira. `d` es su direccion [x, y hacia abajo, z hacia quien mira].
     El orden es el de un golpe de verdad: primero la cadera (`px`), despues el tronco (`gira`), las manos y al final la punta. */
  const TAU=.5,plano=f=>[Math.cos(f),Math.sin(f)*Math.sin(TAU),Math.sin(f)*Math.cos(TAU)],uni=v=>{const n=Math.hypot(...v)||1;return v.map(x=>x/n);},junta=(a,b,k)=>uni(a.map((x,i)=>mezcla(x,b[i],k)));
  const hacia=(a,z)=>uni([Math.cos(a)*Math.sqrt(1-z*z),Math.sin(a)*Math.sqrt(1-z*z),z]);
  const BAJA=3.62,TOCA=.2;      // el angulo dentro del plano al empezar la bajada (la punta atras) y al tocar (la punta adelante)
  const LARGAS={
    bate:{peso:.7,filo:[30,80],c:7,s:13,guardia:{g:[-17,9],d:hacia(-2,-.3)},carga:{g:[-24,5],d:hacia(-2.3,-.35)},toca:{g:[43,16]},sale:{g:[31,3],f:-1.1}},
    letrero:{peso:1,filo:[62,122],c:-19,s:19,guardia:{g:[-16,13],d:hacia(-2.08,-.25)},carga:{g:[-23,9],d:hacia(-2.55,-.3)},toca:{g:[42,18]},sale:{g:[31,8],f:-.95}},
    semaforo:{peso:1.5,filo:[64,152],c:-18,s:21,guardia:{g:[-15,15],d:hacia(-2.12,-.25)},carga:{g:[-22,12],d:hacia(-2.65,-.3)},toca:{g:[41,20]},sale:{g:[31,14],f:-.7}},
    baston:{peso:.4,una:true,libre:[33,15],filo:[24,74],c:0,s:0,guardia:{g:[-22,8],d:hacia(-1.95,-.3)},carga:{g:[-29,5],d:hacia(-2.35,-.35)},toca:{g:[42,14]},sale:{g:[33,10],f:-.9}}
  };
  // `t`: pasos desde que se pulso; `m`: sus tiempos (preparar, activo, recuperar). Sin `t`, la guardia.
  // El daño cae en el paso `wind`: ahi la punta esta tocando.
  // Adaptación del bate al traje con paso y pivote. Se conserva el punto exacto de contacto.
  const bateConPaso={...LARGAS.bate,guardia:{g:[-12,12],d:hacia(-2.16,-.3)},carga:{g:[-14,6],d:hacia(-2.36,-.35)},sale:{g:[40,7],f:-1.1}};
  function golpe(id,t,m,paso=false){
    const L=paso&&id==="bate"?bateConPaso:LARGAS[id],q=(g,d,gira=0,px=0,cuerpo=0,v=0)=>({g,d,gira,px,cuerpo,v,s:L.s,c:L.c,a:Math.atan2(d[1],d[0]),k:Math.max(.12,Math.hypot(d[0],d[1])),ancho:1+.16*d[2]}),P=L.peso;
    const G=(a,b,k,cae=0)=>[mezcla(a[0],b[0],k),mezcla(a[1],b[1],k)+cae*Math.sin(Math.PI*k)];
    if(!(t>=0))return q(L.guardia.g,L.guardia.d);
    const ini=m.wind*.42,fin=m.wind+m.active;
    if(t<ini){const k=suave(t/ini);return q(G(L.guardia.g,L.carga.g,k),junta(L.guardia.d,L.carga.d,k),-.12*k,-3*k,-.05*P*k);}
    if(t<=m.wind){                                  // la cadera parte primero, la punta al final: el latigazo
      const x=(t-ini)/(m.wind-ini),f=mezcla(BAJA,TOCA,x**2.3);
      return q(G(L.carga.g,L.toca.g,x**(L===bateConPaso?1.08:1.2),L===bateConPaso?11:7),junta(L.carga.d,plano(f),suave(x/.34)),mezcla(-.12,1,suave(x*1.3)),mezcla(-3,5,suave(x*1.5)),mezcla(-.05,.05,suave(x*1.2))*P,1);
    }
    if(t<fin){const x=(t-m.wind)/m.active,k=(1-Math.exp(-2.6*x))/(1-Math.exp(-2.6));return q(G(L.toca.g,L.sale.g,k,3),plano(mezcla(TOCA,L.sale.f,k)),1,5,mezcla(.05,.01,k)*P,1-x);}
    const r=tope((t-fin)/m.recover,0,1),k=suave((r-.16)/.84);
    return q(G(L.sale.g,L.guardia.g,k,3),junta(plano(L.sale.f),L.guardia.d,k),1-suave(k/.3),5*(1-k),.01*P*(1-k));
  }
  // La mano de atras (`cerca`) arriba; la de adelante (`lejos`), en la base.
  const agarre=q=>{const x=q.d[0]*q.s/2,y=q.d[1]*q.s/2;return {cerca:[q.g[0]+x,q.g[1]+y],lejos:[q.g[0]-x,q.g[1]-y]};};

  // La estela: el barrido real de la punta en los ultimos tres pasos, con su perspectiva. Se dibuja por detras del arma.
  function estela(g,id,t,m,paso=false){
    const L=LARGAS[id],q0=t>=0&&t<=m.wind+m.active?golpe(id,t,m,paso):null;if(!q0||!q0.v)return;
    const P=(u,r)=>{const q=golpe(id,Math.max(m.wind*.42,u),m,paso);return [q.g[0]+q.px+q.d[0]*(r-q.c),q.g[1]+q.d[1]*(r-q.c)];},N=14;
    for(let i=0;i<N;i++){
      const u0=t-2.6+2.6*i/N,u1=t-2.6+2.6*(i+1)/N;if(u1<=m.wind*.42)continue;
      const [a,b]=[P(u0,L.filo[1]),P(u1,L.filo[1])],[c,d]=[P(u1,L.filo[0]),P(u0,L.filo[0])];
      g.globalAlpha=.62*((i+1)/N)**1.7;g.fillStyle=i>N-5?'#fffbe6':'#ffdf86';g.beginPath();g.moveTo(...a);g.lineTo(...b);g.lineTo(...c);g.lineTo(...d);g.fill();
    }
    g.globalAlpha=1;
  }

  /* ---------- LOS EQUIPOS: donde va cada mano ----------
     `n`: pasos desde el ultimo tiro (o Infinity). Todo respecto del pecho. */
  const amortigua=n=>n<14?Math.exp(-n/3.4)*Math.cos(n*.62):0;                     // resorte: patea, vuelve, se pasa un poco y queda
  const MANILLA=[-45,46],LANZA=5;
  function equipo(tipo,{usa,n,t,quieto}){
    /* Como un bombero con su manguera: la mano de adelante a un brazo de distancia, en el mango del piton; la de atras toma la manguera
       junto a la cadera, y la manguera sube tirante de una a otra. Al abrir, el cuerpo se va ADELANTE para aguantar el empuje. */
    if(tipo==='terremoto'){
      const j=usa&&!quieto?Math.sin(t*41)*.7:0,a=usa?-.03+j*.01:.2,f=usa?[45-Math.abs(j),26+j*.6]:[39,33],r=usa?[-1,41+j*.3]:[-3,46],M=Armas.UNION,C=[f[0]+Math.cos(a)*M-Math.sin(a)*Armas.ALTO,f[1]+Math.sin(a)*M+Math.cos(a)*Armas.ALTO];
      return {lanza:f,a,cerca:r,lejos:[...f],th:Math.atan2(C[1]-r[1],C[0]-r[0])*.86,eje:[Math.atan2(C[1]-r[1],C[0]-r[0])*.86,a+Armas.MANGO],cuerpo:usa?.055:0,px:usa?3:0};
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
  const APOYO={falzate:[160,150,165],elboris:[160,138,168],eltono:[160,155,168],lamami:[160,161,168],lamon:[160,152,168],tiaevelyn:[160,150,130],pedrito:[160,161,168],tatan:[160,165,147],soajane:[150,170,186],papito:[146,170,186],abuela:[150,165,186],fiera:[150,170,186]};
  const HUNDE={soajane:[[42,42,80],14],papito:[[42,42,87],19],abuela:[[42,42,80],14],fiera:[[42,42,89],19]};
  return {DATOS,MANOS,APOYO,HUNDE,LARGAS,plano,MANILLA,LANZA,GIRO,PICO:[89,-119],dobla,brazo,golpe,agarre,estela,equipo,marco,manos,mezcla,suave,tope};
})();
