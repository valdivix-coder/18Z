  /* ===================== ENCARGO 11 · BORRADOR · primera mitad =====================
     Se inyecta dentro de game/intro.js al exportar (borrador.py). El juego no se toca. Todo depende solo del número de cuadro; el volantín sale de una tabla calculada una vez. */
  const T0=75,TOCA=325;      // se corta el hilo; toca el agua. Los dos caen en el pulso de la canción
  const viento=f=>.62+.22*Math.sin(f*.043)+.16*Math.sin(f*.097+1.3)+.5*Math.exp(-Math.pow((f-66)/13,2));      // un solo viento: volantín, hilo, bandera, banderines
  const golpe=(f,a,k=.3,w=1.1)=>f<a?0:Math.exp(-(f-a)*k*.5)*Math.cos((f-a)*w);      // lo que deja un golpe: 1 y se amortigua
  const tri=(g,q,s,d)=>{      // un triángulo de lámina llevado a tres puntos de la pantalla
    const [a,b,c]=s,[A,B,C]=d,k=(b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1]),m=[(A[0]+B[0]+C[0])/3,(A[1]+B[1]+C[1])/3];
    g.save();g.beginPath();for(const p of d){const l=Math.hypot(p[0]-m[0],p[1]-m[1])||1;g.lineTo(p[0]+(p[0]-m[0])/l*.7,p[1]+(p[1]-m[1])/l*.7);}g.closePath();g.clip();
    const r=(i)=>[((B[i]-A[i])*(c[1]-a[1])-(C[i]-A[i])*(b[1]-a[1]))/k,((C[i]-A[i])*(b[0]-a[0])-(B[i]-A[i])*(c[0]-a[0]))/k],[xx,xy]=r(0),[yx,yy]=r(1);
    g.transform(xx,yx,xy,yy,A[0]-xx*a[0]-xy*a[1],A[1]-yx*a[0]-yy*a[1]);g.drawImage(q,0,0);g.restore();
  };

  /* ---------- la única simulación del volantín ----------
     Cinco puntos con masa (cuatro puntas y la cruceta) unidos rígidos; cada triángulo de papel frena según cómo enfrenta el aire. El agua empuja hacia arriba a la punta que
     entra, la frena y la arrastra; el papel se moja y deja de flotar. El hilo son 16 puntos que lo siguen. x a la derecha, y hacia arriba (el agua es 0), z hacia la cámara. */
  let VIAJE=null;
  const CARAS=[[0,2,4],[0,3,4],[1,2,4],[1,3,4]];      // arriba, abajo, izquierda, derecha, cruceta
  function viaje(){
    if(VIAJE)return VIAJE;
    const base=[[0,.5,0],[0,-.5,0],[-.5,0,0],[.5,0,0],[0,.14,.075]],M5=[1,1.35,1,1,1.2],giraP=(p,a,b,c)=>{let [x,y,z]=p;[y,z]=[y*Math.cos(a)-z*Math.sin(a),y*Math.sin(a)+z*Math.cos(a)];[x,z]=[x*Math.cos(b)+z*Math.sin(b),-x*Math.sin(b)+z*Math.cos(b)];return [x*Math.cos(c)-y*Math.sin(c),x*Math.sin(c)+y*Math.cos(c),z];};
    const atado=f=>{const v=viento(f),t=f/60;return base.map(p=>{const q=giraP(p,-.1-.16*v+.05*Math.sin(t*9),.24*Math.sin(t*3.1)+.1,.13*Math.sin(t*4.4+.5)+.05*Math.sin(t*17)*v-.05);return [q[0]+.10*Math.sin(t*3.6),q[1]+.07*Math.sin(t*5.1+1)+.1*v,q[2]];});};
    const corre=(alto,hasta)=>{
      const S=8,dt=1/60/S,F=[],H=16,L=.115;let P=atado(T0),Q=atado(T0-1/S).map((q,i)=>q.map((v,j)=>P[i][j]-(P[i][j]-v)*1)),hilo=[],hp;
      P=P.map(p=>[p[0],p[1]+alto,p[2]]);Q=Q.map(p=>[p[0]+.004,p[1]+alto-.004,p[2]]);
      for(let i=0;i<H;i++)hilo.push([P[4][0]+.1*i*L,P[4][1]-i*L*.95,P[4][2]+i*L*.3]);hp=hilo.map(h=>[h[0]+.02,h[1]+.035,h[2]]);
      const D=[];for(let i=0;i<5;i++)for(let j=i+1;j<5;j++)D.push([i,j,Math.hypot(...base[i].map((v,k)=>v-base[j][k]))]);
      const moja=[0,0,0,0,0],toques=[];
      for(let f=T0;f<=hasta;f++){
        F[f]={p:P.map(p=>[...p]),h:hilo.map(p=>[...p]),m:[...moja]};
        for(let s=0;s<S;s++){
          const t=(f+s/S)/60,w=[-.55*viento(f)+.25*Math.sin(t*2.3),.05*Math.sin(t*3.7),.16*Math.sin(t*1.9)],V=P.map((p,i)=>p.map((v,k)=>(v-Q[i][k])/dt)),A=P.map(()=>[0,-13.5,0]);
          for(const c of CARAS){const [a,b,d]=c.map(i=>P[i]),u=b.map((v,k)=>v-a[k]),z=d.map((v,k)=>v-a[k]),n=[u[1]*z[2]-u[2]*z[1],u[2]*z[0]-u[0]*z[2],u[0]*z[1]-u[1]*z[0]],l=Math.hypot(...n)||1;for(let k=0;k<3;k++)n[k]/=l;
            const vm=[0,1,2].map(k=>(V[c[0]][k]+V[c[1]][k]+V[c[2]][k])/3-w[k]),vn=vm[0]*n[0]+vm[1]*n[1]+vm[2]*n[2],q=-(9.5*vn*Math.abs(vn)+2.2*vn)*.78;
            for(const i of c)for(let k=0;k<3;k++)A[i][k]+=(q*n[k]-.16*vm[k])/M5[i];}
          for(let i=0;i<5;i++)if(P[i][1]<0){      // en el agua
            const h=-P[i][1];if(!moja[i])toques.push([f+s/S,i,P[i][0],P[i][2]]);moja[i]=Math.min(1,moja[i]+dt/(i===2?.95:i===1?1.2:1.6));
            const hum=suave(lim(moja[i]*1.6-.6)),e=(1-hum)*900*Math.min(h,.06)+hum*6.4,r=(9+8*Math.min(1,h*9))*(1+.05*hum);A[i][1]+=e-r*V[i][1];A[i][0]+=-r*.55*(V[i][0]+.22);A[i][2]+=-r*.55*(V[i][2]-CORRE);}
          for(let i=0;i<5;i++)for(let k=0;k<3;k++){const v=P[i][k];P[i][k]=v+(v-Q[i][k])*.9996+A[i][k]*dt*dt;Q[i][k]=v;}
          for(let r=0;r<5;r++)for(const [i,j,l] of D){const d=P[j].map((v,k)=>v-P[i][k]),n=Math.hypot(...d)||1,e=(n-l)/n/(1/M5[i]+1/M5[j]);for(let k=0;k<3;k++){P[i][k]+=d[k]*e/M5[i];P[j][k]-=d[k]*e/M5[j];}}
          for(let i=0;i<H;i++){const m=hilo[i][1]<0;for(let k=0;k<3;k++){const v=hilo[i][k],vel=(v-hp[i][k])/dt,b=m?[-.22,0,CORRE]:w,r=m?16:7;let a=-r*(vel-b[k])*(m||k!==1?1:.75);if(k===1)a+=m?46*Math.min(.12,-hilo[i][1]):-9;hilo[i][k]=v+(v-hp[i][k])+a*dt*dt;hp[i][k]=v;}}
          const cabo=P[4].map((v,k)=>v*.45+P[1][k]*.55);for(let r=0;r<10;r++){hilo[0]=[...cabo];for(let i=1;i<H;i++){const d=hilo[i].map((v,k)=>v-hilo[i-1][k]),n=Math.hypot(...d)||1,e=(n-L)/n;for(let k=0;k<3;k++){if(i>1)hilo[i-1][k]+=d[k]*e*.5;hilo[i][k]-=d[k]*e*(i>1?.5:1);}}}
        }
      }
      return {F,toques};
    };
    // Se busca desde qué alto hay que soltarlo para que la primera punta toque justo en 325: antes del agua la caída es la misma desde cualquier altura.
    const libre=corre(900,TOCA),baja=Math.min(...libre.F[TOCA].p.map(p=>p[1]))-900,r=corre(-baja+.012,470),c=r.toques[0];
    for(let f=0;f<T0;f++)r.F[f]={p:atado(f).map(p=>[p[0],p[1]-baja,p[2]]),h:null,m:[0,0,0,0,0]};
    r.dx=c[2];r.dz=c[3];const centro=f=>{const p=r.F[Math.max(0,Math.min(470,f))].p;return [0,1,2].map(k=>(p[0][k]+p[1][k]+p[2][k]+p[3][k])/4);};
    r.c=[];for(let f=0;f<=470;f++)r.c[f]=centro(f);r.lento=[];for(let f=0;f<=470;f++){const o=[0,0,0];let n=0;for(let j=-34;j<=34;j++){const w=1+Math.cos(j/35*Math.PI),q=r.c[lim(f+j,0,470)];for(let k=0;k<3;k++)o[k]+=q[k]*w;n+=w;}r.lento[f]=o.map(v=>v/n);}
    return VIAJE=r;
  }
  function papel(g,D,pr,o={}){      // `pr` lleva un punto de la simulación a la pantalla
    const p=P.volantin,q=im[p[0]],s=[[.5,0],[.5,1],[0,.503],[1,.503],[.5,.42]].map(([u,v])=>[p[1]+u*p[3],p[2]+v*p[4]]),X=D.p.map(pr),e=o.e||1;
    const area=(X[2][0]-X[0][0])*(X[3][1]-X[0][1])-(X[3][0]-X[0][0])*(X[2][1]-X[0][1]);
    const orden=CARAS.map(c=>[c,(D.p[c[0]][2]+D.p[c[1]][2]+D.p[c[2]][2])]).sort((a,b)=>a[1]-b[1]);
    g.lineJoin='round';g.lineCap='round';g.beginPath();for(const i of [0,3,1,2])g.lineTo(X[i][0],X[i][1]);g.closePath();g.lineWidth=5.2*e;g.strokeStyle='#160a08';g.stroke();
    for(const [c] of orden){const d=c.map(i=>X[i]),ar=(d[1][0]-d[0][0])*(d[2][1]-d[0][1])-(d[2][0]-d[0][0])*(d[1][1]-d[0][1]);if(Math.abs(ar)<3)continue;
      tri(g,q,c.map(i=>s[i]),d);
      const [a,b,z]=c.map(i=>D.p[i]),u=b.map((v,k)=>v-a[k]),w=z.map((v,k)=>v-a[k]);let n=[u[1]*w[2]-u[2]*w[1],u[2]*w[0]-u[0]*w[2],u[0]*w[1]-u[1]*w[0]];const l=Math.hypot(...n)||1;if(n[2]<0)n=n.map(v=>-v);const luz=(n[0]*-.35+n[1]*.55+n[2]*.72)/l,m=(D.m[c[0]]+D.m[c[1]]+D.m[c[2]])/3;
      g.beginPath();for(const v of d)g.lineTo(v[0],v[1]);g.closePath();const som=lim(.72-luz)*.85+(area>0?.18:0);g.fillStyle='rgba(44,10,66,'+lim(som,0,.7)+')';g.fill();if(luz>.82){g.fillStyle='rgba(255,170,80,'+(luz-.82)*1.4+')';g.fill();}if(m>0){g.fillStyle='rgba(6,46,20,'+.55*m+')';g.fill();}}
    g.beginPath();g.moveTo(...X[0]);g.lineTo(...X[4]);g.lineTo(...X[1]);g.moveTo(...X[2]);g.quadraticCurveTo(X[4][0]*2-(X[2][0]+X[3][0])/2,X[4][1]*2-(X[2][1]+X[3][1])/2,X[3][0],X[3][1]);g.lineWidth=2.6*e;g.strokeStyle='#160a08';g.stroke();g.lineWidth=1.3*e;g.strokeStyle='#E9B45A';g.stroke();
    return X;
  }
  function hebra(g,L,k=1){if(L.length<2)return;for(const [w,c] of [[3.8*k,'#1a1423'],[1.8*k,'#fff3a6']]){g.beginPath();g.moveTo(...L[0]);for(let i=1;i<L.length-1;i++)g.quadraticCurveTo(L[i][0],L[i][1],(L[i][0]+L[i+1][0])/2,(L[i][1]+L[i+1][1])/2);g.lineTo(...L[L.length-1]);g.lineWidth=w;g.strokeStyle=c;g.lineCap=g.lineJoin='round';g.stroke();}}

  /* ---------- la bandera: tela ---------- */
  let pano=null;
  function hazPano(){      // proporción 3:2, cantón cuadrado, estrella de cinco puntas al centro del cantón con radio de un cuarto del lado
    if(pano)return pano;const c=pano=document.createElement('canvas');c.width=900;c.height=600;const g=c.getContext('2d');g.fillStyle='#FFE3BD';g.fillRect(0,0,900,300);g.fillStyle='#D0261B';g.fillRect(0,300,900,300);g.fillStyle='#1E3F9E';g.fillRect(0,0,300,300);
    g.beginPath();for(let i=0;i<10;i++){const a=-Math.PI/2+i*Math.PI/5,r=i%2?75*.382:75;g.lineTo(150+r*Math.cos(a),150+r*Math.sin(a));}g.closePath();g.fillStyle='#FFF0D2';g.fill();
    const G=g.createLinearGradient(0,0,0,600);G.addColorStop(0,'rgba(255,150,50,.16)');G.addColorStop(1,'rgba(70,12,80,.22)');g.fillStyle=G;g.fillRect(0,0,900,600);return c;
  }
  function bandera(g,x,y,w,h,f){
    const q=hazPano(),n=90,t=f/60,E=[],v=viento(f);let X=x;
    for(let i=0;i<=n;i++){const u=i/n,a=u*(.25+.75*u),fa=u*8.4-t*8.2,z=Math.sin(fa)*a+.42*Math.sin(u*15-t*12.5+.8)*a*.6,dz=Math.cos(fa)*a*8.4+.42*Math.cos(u*15-t*12.5+.8)*a*9;E.push([X,y+z*h*.13*(.7+.5*v)+h*.05*u*u,dz]);X+=w/n*(1-.035*Math.min(1,Math.abs(dz)/5));}
    for(let i=0;i<n;i++){const [ax,ay,s]=E[i],[bx]=E[i+1],k=1+.02*Math.sin(i*.09+t*4)*i/n;g.drawImage(q,900*i/n,0,900/n+1,600,ax,ay,bx-ax+.8,h*k);
      if(s>0){g.fillStyle='rgba(58,10,78,'+Math.min(.5,s*.085)+')';}else g.fillStyle='rgba(255,166,70,'+Math.min(.26,-s*.04)+')';g.fillRect(ax,ay,bx-ax+.8,h*k);}
    // pliegues de tinta: en cada valle, dos trazos largos que se afinan
    for(let i=8;i<n;i++)if(E[i-1][2]>0&&E[i][2]<=0)for(const [a,b,o,m] of [[.0,.46,0,1],[.58,1,4,.8]]){const X0=E[i][0]+o,Y0=E[i][1];g.beginPath();g.moveTo(X0,Y0+h*a);g.quadraticCurveTo(X0-9*m,Y0+h*(a+b)/2,X0-2,Y0+h*b);g.quadraticCurveTo(X0-4*m,Y0+h*(a+b)/2,X0,Y0+h*a);g.closePath();g.fillStyle='rgba(30,8,34,'+.75*Math.min(1,i/40)+')';g.fill();}
    g.beginPath();E.forEach((e,i)=>g.lineTo(e[0],e[1]));for(let i=n;i>=0;i--)g.lineTo(E[i][0],E[i][1]+h*(1+.02*Math.sin(i*.09+t*4)*i/n));g.closePath();g.lineWidth=4;g.lineJoin='round';g.strokeStyle='#160a08';g.stroke();
  }

  /* ---------- 0 · Santiago, con el volantín encima ---------- */
  // Dónde pone la cámara al volantín: [cuadro, x, y, tamaño]. El balanceo lo suma la simulación.
  const CERCA=[[0,800,262,470],[25,812,250,455],[50,790,256,470],[75,806,236,440],[100,800,238,330],[135,772,262,226],[165,730,318,176],[190,700,420,158],[204,690,560,154],[212,688,720,152]];
  const BAJON=900,CAM=f=>{const a=f<192?-16*suave(paso(f,176,192)):0,u=paso(f,192,240);return a+(f<192?0:-16*(1-suave(paso(f,192,204))))+BAJON*(u<=0?0:u<.5?4*u*u*u*(1+.0):1-Math.pow(-2*u+2,3)/2);};
  function ciudad2(g,f){
    const e=1.05+.03*suave(paso(f,0,75)),c=pista(M.ciudad,f),t=pista(M.tejados,f),s=golpe(f,T0,.28,1.3)*5;
    con(g,[c[0],0,c[2]+s,c[3]+s*.5],1,()=>fondo(g,'ciudad'));pone(g,'tejados',[t[0],0,t[2]+s*1.6,t[3]+s*.7]);
    const b=pista([[0,18,6,1],[75,10,2,1.02],[130,-6,-6,1.05],[200,-30,-16,1.1]],f);con(g,[b[2],0,b[0]+s*2.4,b[1]+s],1,()=>{bandera(g,52,60,306,204,f);for(const [w,c] of [[11,'#160a08'],[6,'#C9803A'],[2,'#FFD48A']]){g.beginPath();g.moveTo(w===2?47:49,44);g.lineTo(w===2?47:49,560);g.lineWidth=w;g.strokeStyle=c;g.stroke();}ovalo(g,49,40,8,8);g.fillStyle='#F2B04A';g.fill();g.lineWidth=3;g.strokeStyle='#160a08';g.stroke();});
  }
  function hiloAtado(g,X,f){const s=[X[4][0]*.45+X[1][0]*.55,X[4][1]*.45+X[1][1]*.55],v=viento(f),d=[560,640];const n=[(s[1]-d[1]),(d[0]-s[0])],l=Math.hypot(...n),L=[];for(let i=0;i<=18;i++){const u=i/18,o=(10*(1.2-v)+2.4*Math.sin(f*1.9+u*22)*v)*Math.sin(Math.PI*u);L.push([mez(s[0],d[0],u)+n[0]/l*o,mez(s[1],d[1],u)+n[1]/l*o]);}hebra(g,L,1.5);}
  function volantin2(g,f){
    const V=viaje(),D=V.F[f],c=V.c[f],l=V.lento[f],K=pista(CERCA,f),k=K[2],am=mez(.35,1,paso(f,T0,T0+25)),ox=(c[0]-(f<T0?0:l[0]))*k*am,oy=-(c[1]-l[1])*k*am*(f<T0?0:1),s=f<T0?0:1;
    const pr=p=>{const z=1/(1-(p[2]-c[2])*.28);return [K[0]+(s?ox:0)+(p[0]-c[0])*k*z,K[1]+(s?oy:0)-((p[1]-c[1])*.94-(p[2]-c[2])*.34)*k*z];};
    if(f>=T0)hebra(g,D.h.map(pr),mez(1.5,.8,paso(f,T0,150)));
    const X=papel(g,D,pr,{e:mez(1.7,.85,paso(f,T0,160))});if(f<T0)hiloAtado(g,X,f);
    // el cabo que queda en la mano: salta como un látigo y se va por abajo
    if(f>=T0&&f<T0+26){const h=f-T0,L=[];for(let i=0;i<=14;i++){const u=i/14;L.push([mez(690-6*h,560,u)+Math.sin(u*7-h*.9)*(30+3*h)*(1-u),mez(420+h*h*.62,660,u)-10*Math.sin(h*.5)*(1-u)]);}hebra(g,L,1.4);}
    if(f>=T0&&f<T0+14){const u=(f-T0)/14,[x,y]=[704,404];g.save();g.translate(x,y);g.rotate(.2+u*.25);const r=mez(46,120,sale(u));g.beginPath();for(let i=0;i<20;i++){const a=i*Math.PI/10,q=i%2?r*(.34+.5*u):r*(.75+.5*azar(i));g.lineTo(q*Math.cos(a),q*Math.sin(a));}g.closePath();if(u<.45){g.fillStyle='#FFF0C2';g.fill();g.lineWidth=5;g.strokeStyle='#160a08';g.stroke();}else{g.lineWidth=5*(1-u);g.strokeStyle='#160a08';g.stroke();}g.restore();}
  }
  function entrePlanos(g){      // lo que hay entre los techos y el cielo del río: muralla en sombra. Solo se ve con el barrido
    const G=g.createLinearGradient(0,530,0,BAJON+40);G.addColorStop(0,'#2a1030');G.addColorStop(.35,'#4b1f55');G.addColorStop(.62,'#8a2f3c');G.addColorStop(1,'#F0721C');g.fillStyle=G;g.fillRect(-100,520,1480,BAJON-480);
    for(let i=0;i<46;i++){g.fillStyle=i%3?'rgba(20,6,26,.5)':'rgba(255,170,60,.35)';g.fillRect(-60+1400*azar(i+800),540+300*azar(i+830),5+26*azar(i+860),70+190*azar(i+890));}
  }
  let tira=null;
  function bajada(g,f,fondoRio){      // la cámara cae detrás del papel: los dos lugares están en la misma tira vertical, y el barrido es esa tira promediada en el tiempo que dura el cuadro
    const D=im.densidad||1.5,H=BAJON+540,c=tira||(tira=document.createElement('canvas'));if(c.width!==1280*D){c.width=1280*D;c.height=(H+40)*D;}const h=c.getContext('2d');h.setTransform(D,0,0,D,0,20*D);const cam=CAM(f);
    if(cam<620)ciudad2(h,Math.min(f,214));entrePlanos(h);if(cam<620){h.save();h.beginPath();h.rect(0,-20,1280,560);h.clip();ciudad2(h,Math.min(f,214));h.restore();}if(cam>280){h.save();h.translate(0,BAJON);fondoRio(h);h.restore();}
    const v=CAM(f+.5)-CAM(f-.5),n=Math.max(1,Math.min(17,Math.ceil(Math.abs(v)/3)));for(let i=0;i<n;i++){g.globalAlpha=1/(i+1);g.drawImage(c,0,-20-cam-(n>1?(i/(n-1)-.5)*v*.9:0),1280,H+40);}g.globalAlpha=1;
  }

  /* ---------- 225 · El Mapocho, que corre ---------- */
  const RF=584,RH=1.3,RY=218,RZ=3.25,CORRE=.42;let loza=null,capaAgua=null;
  function hazLoza(){      // el dibujo del agua visto desde arriba, que se repite en los dos sentidos; cada fila de la pantalla toma la suya según su distancia
    if(loza)return loza;const n=640,c=loza=document.createElement('canvas');c.width=c.height=n;const g=c.getContext('2d'),I=g.createImageData(n,n),d=I.data,T=TAU;
    for(let j=0;j<n;j++)for(let i=0;i<n;i++){const u=i/n,v=j/n,a=9*v+1.15*Math.sin(T*(u+.35*Math.sin(T*v)))+.55*Math.sin(T*(2*u+2*v)+1.7)+.26*Math.sin(T*(5*u-3*v)+.6),b=a-Math.floor(a),r=.09*Math.sin(T*(3*u+4*v)),o=(j*n+i)*4;
      const k=b<.30+r?[13,96,8]:b<.62+r?[52,168,14]:b<.90-r?[115,216,17]:[190,248,72];d[o]=k[0];d[o+1]=k[1];d[o+2]=k[2];d[o+3]=255;}
    g.putImageData(I,0,0);return c;
  }
  function aguaCorre(g,f){
    const q=hazLoza(),n=640,D=1.5,c=capaAgua||(capaAgua=document.createElement('canvas'));if(c.width!==1280*D){c.width=1280*D;c.height=214*D;}const h=c.getContext('2d'),t=f/60,U=3.4;h.globalCompositeOperation='source-over';
    h.setTransform(D,0,0,D,0,0);for(let y=0;y<214;y+=1/D){const Y=y+327,Z=RF*RH/(Y-RY),v=(((Z+CORRE*t)/U)%1+1)%1*n,w=U*RF/Z,x0=640+(.22*t-.0*Z+.05*Math.sin(Z*3+t*1.4))*-RF/Z;let x=x0-Math.ceil(x0/w)*w;for(;x<1280;x+=w)h.drawImage(q,0,Math.floor(v),n,1,x,y,w+.5,1/D+.4);}
    const G=h.createLinearGradient(0,0,0,214);G.addColorStop(0,'rgba(52,16,72,.55)');G.addColorStop(.28,'rgba(20,60,20,.16)');G.addColorStop(1,'rgba(0,0,0,0)');h.fillStyle=G;h.fillRect(0,0,1280,214);
    h.globalCompositeOperation='destination-in';h.translate(0,-327);pieza(h,'agua0');h.setTransform(1,0,0,1,0,0);g.drawImage(c,0,327,1280,214);
  }
  function gente(g,f){      // la gente del puente salta y levanta los puños; el puente y los carteles quedan firmes
    const q=im['gente'];if(!q)return;const k=q.width/1280,y0=88,y1=168,a=7;g.drawImage(q,0,y1*k,q.width,q.height-y1*k,0,y1,1280,540-y1);
    for(let x=190;x<1090;x+=a){const s=Math.max(0,Math.sin(f*TAU/50+x*.021))*.10+Math.max(0,Math.sin(f*TAU/25+x*.047+1))*.035;g.drawImage(q,x*k,y0*k,a*k+1,(y1-y0)*k,x,y1-(y1-y0)*(1+s),a+.4,(y1-y0)*(1+s)+.4);}
  }
  const mira=p=>{const Z=RZ-(p[2]-viaje().dz);return [650+(p[0]-viaje().dx)*RF/Z,RY+(RH-p[1])*RF/Z,Z];};
  function onda(g,X,Z,e,a,c){const [x,y,z]=mira([X,0,Z]),k=RF/z;ovalo(g,x,y,e*k,e*k*RH/z*1.0);g.lineWidth=a*k/146;g.strokeStyle=c;g.stroke();}
  function rioMundo(g,f){
    const t=(f-225)/FPS;const q=im['lecho']||im.rio;g.drawImage(q,0,0,1280,540);gente(g,f);aguaCorre(g,f);
    g.save();g.translate(414-7*t,352+2.4*Math.sin(t*2.7));g.rotate(rad(2.2*Math.sin(t*2.1+4.2)));g.translate(-85,-68);pieza(g,'tarro');g.restore();for(const n of ['piedras-i','piedras-d','tubo'])pieza(g,n);
    const X=u=>1016-108*u,Y=u=>286+16*u+75*u*u;g.lineCap='round';
    for(let j=0;j<11;j++){const u=((t/.44+azar(j)*7)%1+1)%1,e=(azar(j+40)-.5)*(13+9*u),l=.05+.05*azar(j+9);g.beginPath();g.moveTo(X(u),Y(u)+e);g.lineTo(X(Math.min(1,u+l)),Y(Math.min(1,u+l))+e);g.lineWidth=2+1.6*azar(j+3);g.strokeStyle=j%3?'#C9FF5C':'#2F9A0A';g.globalAlpha=.75*Math.sin(Math.PI*u);g.stroke();}
    for(let j=0;j<3;j++){const u=((t*.9+j/3)%1+1)%1;ovalo(g,908-34*u,377+7*u,14+46*u,3+7*u);g.lineWidth=2.4*(1-u)+.5;g.strokeStyle='#C9FF5C';g.globalAlpha=.7*(1-u);g.stroke();}g.globalAlpha=1;
  }
  function volantinRio(g,f){
    const V=viaje(),D=V.F[Math.min(470,f)];if(!D)return;const pr=p=>mira(p),t=f/60;
    const c=V.c[f],alto=c[1];if(f<TOCA+30){const [x,y,z]=mira([c[0],0,c[2]]),a=lim(1-alto/2.6)*.5*(1-paso(f,TOCA,TOCA+30));if(a>0){ovalo(g,x,y,.42*RF/z,.13*RF/z);g.fillStyle='rgba(8,52,4,'+a+')';g.fill();}}
    // cada punta que entra abre su onda, y la corriente se la lleva
    for(const [ft,i,x,z] of V.toques){const d=(f-ft)/60;if(d<0||d>1.7)continue;const m=i===V.toques[0][1]?1:.7;for(let j=0;j<3;j++){const u=(d-j*.16)/1.35;if(u>0&&u<1){g.globalAlpha=(1-u)*.95;onda(g,x-.22*d,z+CORRE*d,(.06+.62*sale(u))*m,3.4*(1-u)+.8,j%2?'#0d6e06':'#D6FF7A');}}g.globalAlpha=1;
      for(let j=0;j<(i===V.toques[0][1]?9:4);j++){const s=azar(j*3+i*17),vx=(s-.5)*.9,vy=.55+.75*azar(j*5+i),y=vy*d-2.6*d*d;if(y>0&&d>0){const [X,Y,Z]=mira([x+vx*d,y,z+(azar(j+i*9)-.4)*.5*d]),R=(2+2.6*azar(j+31))*4/Z;ovalo(g,X,Y,R+1.2,R+1.4);g.fillStyle='#0a3d05';g.fill();ovalo(g,X,Y,R,R+.3);g.fillStyle='#9BEB2A';g.fill();}}}
    const hilo=D.h.map(p=>mira([p[0],Math.max(p[1],-.01),p[2]]));const hundido=paso(f,V.fin||430,(V.fin||430)+16);
    if(c[1]>-.42){papel(g,D,pr,{e:.95});
      // lo que quedó bajo la superficie se ve cada vez menos, y el borde del agua lo dibuja una línea clara
      for(const k of CARAS){const L=k.map(i=>D.p[i]),S=[];for(let i=0;i<3;i++){const a=L[i],b=L[(i+1)%3];if(a[1]<=0)S.push(a);if((a[1]<0)!==(b[1]<0)){const u=a[1]/(a[1]-b[1]),m=a.map((v,j)=>v+(b[j]-v)*u);m.borde=1;S.push(m);}}
        if(S.length<3)continue;const h=Math.max(0,-S.reduce((s,p)=>s+p[1],0)/S.length),Q=S.map(pr);g.beginPath();Q.forEach(p=>g.lineTo(p[0],p[1]));g.closePath();g.fillStyle='rgba(62,178,16,'+lim(.10+h*7.5,0,1)+')';g.fill();if(h>.04){g.lineWidth=6;g.strokeStyle='rgba(62,178,16,'+lim((h-.04)*12)+')';g.stroke();}
        const E=S.map((p,i)=>p.borde?Q[i]:null).filter(Boolean);if(E.length===2&&h>.022){g.beginPath();g.moveTo(E[0][0],E[0][1]);g.quadraticCurveTo((E[0][0]+E[1][0])/2,(E[0][1]+E[1][1])/2+3*Math.sin(t*9),E[1][0],E[1][1]);g.lineWidth=3;g.strokeStyle='#D6FF7A';g.stroke();}}}
    g.globalAlpha=1-.0*hundido;const n=Math.round(mez(16,3,paso(f,405,448)));hebra(g,hilo.slice(16-n),.95);g.globalAlpha=1;
  }
  function rio2(g,f){
const z=1+.04*suave(paso(f,240,318))+.44*suave(paso(f,318,436))+(f>240?.034*Math.pow(Math.sin((f-240)*.17),2)*Math.exp(-(f-240)*.075):0),px=mez(640,500,suave(paso(f,300,400)));con(g,OJO(z,px,540,mez(640,585,suave(paso(f,300,400))),540),1,()=>{rioMundo(g,f);volantinRio(g,f);});
  }
  function caida(g,f){      // 0 a 449
    if(f<176){ciudad2(g,f);volantin2(g,f);return;}
    if(f<240){bajada(g,f,h=>rioMundo(h,f));if(f<212)volantin2(g,f);if(f>=218){g.save();g.translate(0,BAJON-CAM(f));volantinRio(g,f);g.restore();}
      const v=Math.abs(CAM(f+.5)-CAM(f-.5));if(v>9){g.lineCap='round';for(let j=0;j<26;j++){const x=1280*azar(j+900+Math.floor(f/2)*3),y=640*azar(j+930+Math.floor(f/2)*5)-60,l=v*(1.6+3.4*azar(j+950));g.beginPath();g.moveTo(x,y);g.lineTo(x,y+l);g.lineWidth=1.5+2.6*azar(j+970);g.strokeStyle=j%3?'rgba(22,8,26,.55)':'rgba(255,224,160,.55)';g.stroke();}}return;}
    rio2(g,f);
  }

  /* ---------- 525 · Bajo la plaza: lo que él no sabe ---------- */
  function subsuelo(g,f){
    const d=f-525,cam=d*17+.055*d*d,X=x=>x+cam,G=g.createLinearGradient(0,0,0,540);G.addColorStop(0,'#5a2340');G.addColorStop(.4,'#38164a');G.addColorStop(1,'#170824');g.fillStyle=G;g.fillRect(0,0,1280,540);
    const rep=(p,k,n,fn)=>{const o=cam*k,i0=Math.floor((-o-200)/p);for(let i=i0;i<i0+n;i++)fn(i*p+o,i);};
    // capas de tierra, piedras y raíces
    for(const [y,c,k] of [[128,'#4a1c46',.55],[402,'#260e36',.8],[470,'#1c0a2a',1]]){g.beginPath();g.moveTo(-10,y>300?560:y);for(let x=-10;x<=1290;x+=20)g.lineTo(x,y+9*Math.sin((x-cam*k)*.012)+5*Math.sin((x-cam*k)*.031));g.lineTo(1290,y>300?560:-10);if(y<300)g.lineTo(-10,-10);g.closePath();g.fillStyle=c;g.fill();g.lineWidth=3;g.strokeStyle='#120518';g.stroke();}
    rep(97,.8,20,(x,i)=>{const a=azar(i+40),y=a<.5?84+60*azar(i+60):418+100*azar(i+61),r=9+24*azar(i+80);g.save();g.translate(x,y);g.rotate(azar(i+3)*2);ovalo(g,0,0,r*1.3,r*.8);g.fillStyle='#6d3357';g.fill();g.lineWidth=3;g.strokeStyle='#120518';g.stroke();g.beginPath();g.arc(-r*.2,-r*.1,r*.62,3.4,4.9);g.lineWidth=2.4;g.strokeStyle='#E58A3C';g.stroke();for(let j=0;j<3;j++){g.beginPath();g.moveTo(r*(.2+.2*j),r*.5);g.lineTo(r*(.5+.2*j),r*(.05+.05*j));g.lineWidth=1.5;g.strokeStyle='#120518';g.stroke();}g.restore();});
    // la vereda, con su franja de luz
    g.fillStyle='#F08A2E';g.fillRect(0,0,1280,30);g.fillStyle='#B9502E';g.fillRect(0,22,1280,26);rep(118,1,14,x=>{g.fillStyle='#160a08';g.fillRect(x,0,3,48);});g.fillStyle='#160a08';g.fillRect(0,46,1280,5);g.fillRect(0,20,1280,2.5);
    rep(330,1,7,(x,i)=>{for(let j=0;j<4;j++){g.beginPath();g.moveTo(x+j*12,50);g.bezierCurveTo(x+j*20-20,90,x+j*30-46,100,x+j*34-60+20*azar(i+j),130+50*azar(i*3+j));g.lineWidth=6-j;g.strokeStyle='#160a08';g.stroke();g.lineWidth=2.6-.4*j;g.strokeStyle='#8a4a3a';g.stroke();}});
    // la cañería, abierta para ver el agua. El codo que sube a la llave llega por la izquierda
    const codo=-1330+cam+30,y0=196,y1=366,a=228,b=334,tubo=(m,c)=>{g.beginPath();g.moveTo(1400,y0+m);g.lineTo(codo+160+(-m)*-1,y0+m);g.quadraticCurveTo(codo+160+m-0,y0+m,codo+150+m*0-m,y0-10);g.lineTo(codo+150-m,-20);g.lineTo(codo-20+m,-20);g.lineTo(codo-20+m,y1-120);g.quadraticCurveTo(codo-20+m,y1-m,codo+110,y1-m);g.lineTo(1400,y1-m);g.closePath();g.fillStyle=c;g.fill();};
    tubo(-5,'#160a08');tubo(0,'#A2542A');g.save();g.beginPath();g.rect(0,y1-22,1280,22);g.clip();tubo(0,'#5a2420');g.restore();g.fillStyle='#F2A24A';g.fillRect(Math.max(0,codo+170),y0+6,1280,6);tubo(27,'#160a08');tubo(32,'#241030');
    const frente=Math.max(codo+26,mez(1230,150,Math.pow(paso(f,527,590),.92))),t=f/60,borde=y=>frente+16*Math.sin(y*.09+t*21)+10*Math.sin(y*.21-t*31)+34*Math.pow((y-281)/53,2);
    g.save();g.beginPath();g.rect(Math.max(0,codo+12),a,1400,b-a);g.rect(codo+12,-10,106,a+10);g.clip();tubo(32,'#6FBADB');
    for(let j=0;j<20;j++){const v=.75,x=((azar(j)*1500+cam*1-t*420*v)%1500+1500)%1500-100,y=a+10+86*azar(j+20);g.beginPath();g.moveTo(x,y);g.lineTo(x+40+50*azar(j+4),y);g.lineWidth=2.4;g.strokeStyle='rgba(234,251,255,.8)';g.lineCap='round';g.stroke();}
    g.beginPath();for(let y=a-4;y<=b+4;y+=4)g.lineTo(borde(y),y);g.lineTo(1300,b+4);g.lineTo(1300,a-4);g.closePath();g.fillStyle=VERDE;g.fill();g.lineWidth=5;g.strokeStyle='#0a3d05';g.stroke();g.clip();
    for(let j=0;j<34;j++){const x=frente+((azar(j+50)*1250-t*300*(.4+azar(j)))%1250+1250)%1250,y=a+8+90*azar(j+70),l=40+120*azar(j+90);g.beginPath();g.moveTo(x,y);g.quadraticCurveTo(x+l*.5,y+12*Math.sin(j+t*8),x+l,y);g.lineWidth=3+5*azar(j+9);g.strokeStyle=j%3?'#2F9A0A':'#D8FF7A';g.stroke();}
    g.restore();if(f<586)for(let j=0;j<15;j++){const u=((t*3.4+azar(j+7))%1),y=a+10+86*azar(j+27),R=2+6*azar(j+33);ovalo(g,borde(y)-46*u,y+8*Math.sin(j*2+t*20),R*(1-u*.5),R*(1-u*.5));g.fillStyle=VERDE;g.fill();g.lineWidth=2;g.strokeStyle='#0a3d05';g.stroke();}
    if(f>588){const u=paso(f,588,599);g.save();g.beginPath();g.rect(codo+12,-10,106,a+60);g.clip();g.fillStyle=VERDE;g.fillRect(codo,mez(a+60,-20,u),130,600);g.fillStyle='#D8FF7A';g.fillRect(codo+28,mez(a+70,0,u),9,600);g.fillRect(codo+80,mez(a+90,30,u),5,600);g.fillStyle='#0a3d05';g.fillRect(codo,mez(a+60,-20,u)-4,130,5);g.restore();}
    // uniones con pernos, y el rayado de tinta
    rep(300,1,8,(x,i)=>{if(x<codo+230)return;g.fillStyle='#160a08';g.fillRect(x-5,y0-17,56,y1-y0+34);g.fillStyle='#C26A30';g.fillRect(x,y0-12,46,y1-y0+24);g.fillStyle='#F2A24A';g.fillRect(x+4,y0-12,7,y1-y0+24);g.fillStyle='#6d2c22';g.fillRect(x+34,y0-12,12,y1-y0+24);for(const y of [y0+4,y0+58,y1-58,y1-4]){ovalo(g,x+22,y,6.5,6.5);g.fillStyle='#160a08';g.fill();ovalo(g,x+21,y-1,3.6,3.6);g.fillStyle='#F2A24A';g.fill();}});
    rep(26,1,54,(x,i)=>{if(x<codo+170)return;g.beginPath();g.moveTo(x,y1-3);g.lineTo(x+9,y1-18-6*azar(i));g.moveTo(x+6,y0+26);g.lineTo(x+12,y0+17);g.lineWidth=2;g.strokeStyle='#160a08';g.stroke();});
  }

  /* ---------- 450 a 825 · La llave ---------- */
  let palido=null;
  function hazPalido(){      // la misma lámina con la piel ya verde: el contagio avanza por encima, no reemplaza el dibujo
    if(palido)return palido;const p=P.giro0,q=im[p[0]],c=palido=document.createElement('canvas');c.width=p[3];c.height=p[4];const g=c.getContext('2d',{willReadFrequently:true});g.drawImage(q,p[1],p[2],p[3],p[4],0,0,p[3],p[4]);const I=g.getImageData(0,0,p[3],p[4]),d=I.data;
    for(let i=0;i<d.length;i+=4){const r=d[i],v=d[i+1],b=d[i+2],m=Math.max(r,v,b),s=m?(m-Math.min(r,v,b))/m:0;if(d[i+3]<8)continue;if(r>v&&v>b&&s>.5&&v>r*.42&&r>46){const l=.36*r+.58*v+.06*b;d[i]=l*.92;d[i+1]=l*.92;d[i+2]=l*.36;}}
    g.putImageData(I,0,0);return c;
  }
  let velo=null;
  function contagio(g,f){      // 700 a 749: nace en el cuello y sube por la mandíbula, con las venas por delante
    const T=pista(M.giro0,f),p=P.giro0,q=hazPalido(),c=velo||(velo=document.createElement('canvas'));if(c.width!==q.width){c.width=q.width;c.height=q.height;}const h=c.getContext('2d'),u=Math.pow(paso(f,703,746),1.25),R=q.width/p[7],cx=(p[7]*.56)*R,cy=(p[8]*.44)*R;pone(g,'giro0',T);
    h.globalCompositeOperation='source-over';h.clearRect(0,0,c.width,c.height);h.fillStyle='#000';h.beginPath();for(let i=0;i<72;i++){const a=i/72*TAU,sube=.62+.95*Math.max(0,-Math.sin(a))+.25*Math.abs(Math.cos(a)),r=(430*u*sube*(1+.13*Math.sin(a*9+1)+.09*Math.sin(a*17+f*.05)+.05*Math.sin(a*31)))*R;h.lineTo(cx+Math.cos(a)*r,cy+Math.sin(a)*r);}h.fill();
    h.globalCompositeOperation='source-in';h.drawImage(q,0,0);con(g,T,1,()=>g.drawImage(c,p[5],p[6],p[7],p[8]));
    con(g,T,1,()=>{g.translate(p[5]+cx/R,p[6]+cy/R);g.lineCap='round';for(let j=0;j<9;j++){const a=-Math.PI/2+(j-4)*.24+.1*azar(j),l=60+390*u*(.8+.3*azar(j+5)),n=11;g.beginPath();let x=0,y=0;for(let i=0;i<n;i++){const k=i/n*l,b=a+.42*(azar(j*13+i)-.5);x=Math.cos(b)*k;y=Math.sin(b)*k;if(k>430*u*.75-30&&y>-240&&x>-46&&x<96)g.lineTo(x,y);}g.lineWidth=2.6;g.strokeStyle='#3d7a0c';g.globalAlpha=.8*Math.sin(Math.PI*lim(u*1.05));g.stroke();}g.globalAlpha=1;});
  }
  const tiembla=(f,a)=>[a*(azar(f*3)-.5)*2,a*(azar(f*3+1)-.5)*2];
  function encuadre(g,s,x,y,X,Y,fn){g.save();g.translate(X-x*s,Y-y*s);g.scale(s,s);fn();g.restore();}
  function toma(g,f){
    if(f<525){const s=1.02+.16*suave(paso(f,450,525));encuadre(g,s,820,330,820-40*paso(f,450,525),330,()=>llave(g,f));return;}
    if(f<600){subsuelo(g,f);return;}
    if(f<675){const tr=[600,617,634].reduce((s,a)=>s+Math.pow(Math.sin(Math.PI*paso(f,a+4,a+18)),2),0),u=suave(paso(f,646,674)),s=1.72+.10*paso(f,600,648)+.02*tr-.24*u;encuadre(g,s,870-175*u,335-3*tr-55*u,640,290,()=>llave(g,f));return;}
    if(f<700){const h=golpe(f,675,.3,1.2),s=1.32-.10*sale(paso(f,675,690)),x=0;encuadre(g,s,760,290,690+12*h,282+9*h,()=>llave(g,f));return;}
    if(f<750){const [x,y]=tiembla(Math.floor(f/2),1+3.2*paso(f,700,748)),s=1.72+.34*suave(paso(f,700,749));encuadre(g,s,790,220,660+x,262+y,()=>{const c=pista(M.llave,f);con(g,[c[0],0,c[2],c[3]],1,()=>{fondo(g,'llave');chorro(g,f,false);});contagio(g,f);});return;}
    const h=golpe(f,750,.26,1.25),s=1.16+.10*Math.exp(-(f-750)*.16)+.05*paso(f,760,825),F=748+(f-750)*.68;encuadre(g,s,780,270,690+12*h,280+7*h,()=>{const c=pista(M.llave,F);con(g,[c[0],0,c[2],c[3]],1,()=>fondo(g,'llave'));con(g,[c[0],0,c[2],c[3]],1,()=>chorro(g,f,false));g.save();g.translate(700,540);g.rotate(rad(1.5*Math.sin((f-750)*.13)*Math.exp(-(f-750)*.012)));g.translate(-700,-540);persona(g,F);g.restore();});
  }

  /* ---------- 825 · La foto ---------- */
  function guirnaldaViva(g,f){const p=P.guirnalda,q=im[p[0]],n=128,t=f/60;if(q)for(let i=0;i<n;i++){const u=i/n,k=(i/12.8)%1,dy=(4+3*viento(f))*Math.sin(u*9-t*4.2),e=1+.10*Math.sin(u*70-t*9)*k;g.drawImage(q,p[1]+p[3]*u,p[2],p[3]/n+1.5,p[4],p[5]+p[7]*u,p[6]+dy+6*Math.sin(Math.PI*u),p[7]/n+.7,p[8]*e);}}
  function selfie(g,f0,W){
    const f=Math.min(f0,967),F=lejos(M.foto,f,1.03,18),corre=Math.max(0,(1280-W)/2),paso1=Math.abs(Math.sin((f-825)*Math.PI/25)),lad=Math.sin((f-825)*Math.PI/25);
    con(g,[F[0],0,F[2],F[3]],1,()=>fondo(g,'foto'));
    g.save();const a=alcance(f);g.translate(a[2],560);g.rotate(rad(1.7*lad));g.translate(-a[2]+4*lad,-560-7*paso1);pone(g,'alcance',a);mano(g,f);g.restore();
    const p=lejos(M.pareja,f,1.04,5),r=Math.abs(Math.sin((f-850)*Math.PI/12.5))*(f<955?1:1-paso(f,955,966)),j=Math.sin((f-850)*Math.PI/50);g.save();g.translate(420,560);g.rotate(rad(.9*j+.35*r));g.scale(1+.004*r,1-.007*r);g.translate(-420,-560+3.5*r);pone(g,'pareja',[p[0],0,p[2],p[3]]);g.restore();
    if(f>896){const q=lejos(M.quiosco,f,1.6,24);con(g,[q[0],0,q[2]+corre*q[0],q[3]],1,()=>{pieza(g,'quiosco');g.translate(-corre,0);guirnaldaViva(g,f);});}
    // el flash sale del teléfono: un golpe de luz corta con sombra dura, y la imagen queda congelada como foto
    if(f0>=964){const x=432,y=142,d=f0-964;if(d<6){g.save();g.globalCompositeOperation='multiply';g.fillStyle='rgba(84,40,120,'+[.2,.62,.62,.5,.3,.15][d]+')';g.fillRect(0,0,1280,540);g.restore();const R=[200,620,560,440,340,240][d],G=g.createRadialGradient(x,y,4,x,y,R);G.addColorStop(0,'rgba(255,250,232,'+[.9,1,.95,.7,.45,.2][d]+')');G.addColorStop(.3,'rgba(255,236,196,'+[.2,.34,.28,.18,.1,.05][d]+')');G.addColorStop(1,'rgba(255,220,160,0)');g.fillStyle=G;g.fillRect(0,0,1280,540);
        g.save();g.translate(x,y);g.fillStyle='#FFFBEA';for(let i=0;i<8;i++){g.rotate(Math.PI/4);const l=(i%2?90:190)*[.6,1,1,.8,.5,.3][d];g.beginPath();g.moveTo(0,-7);g.lineTo(l,0);g.lineTo(0,7);g.closePath();g.fill();}g.restore();}
      if(d>=3){const u=sale(paso(f0,966,971)),m=22*u;g.strokeStyle='#FFF4DC';g.lineWidth=m*2;g.strokeRect(0,0,1280,540);g.strokeStyle='#160a08';g.lineWidth=3;g.strokeRect(m,m,1280-2*m,540-2*m);}}
  }
  // La hora de cada noticia: sin sonido se entiende que la televisión mostró en la mañana y en la tarde lo que ya era tarde para parar.
  const HORAS=[[1050,'08:12'],[1200,'20:15'],[1350,'21:03']];
  function horaTV(g,f){const h=HORAS.find(q=>f>=q[0]&&f<q[0]+100);if(!h)return;const d=f-h[0],e=d<9?1+.35*Math.exp(-d*.5)*Math.cos(d*.9):1;if(d<3)return;g.save();g.translate(640,474);g.scale(e,e);g.transform(1,0,-.18,1,0,0);g.fillStyle='#160a08';g.fillRect(-92,-33,184,60);g.fillStyle='#FFF0D2';g.fillRect(-86,-27,172,48);g.fillStyle='#160a08';g.font='800 50px Barlow18,sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText(h[1],14,0);if(d%50<34){ovalo(g,-66,-3,8,8);g.fillStyle='#D0261B';g.fill();}g.restore();}
