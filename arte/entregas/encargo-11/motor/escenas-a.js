  /* ===================== ENCARGO 11 · BORRADOR · primera mitad =====================
     Se inyecta dentro de game/intro.js al exportar (exporta11.py). El juego no se toca. Todo depende solo del número de cuadro; el volantín sale de una tabla calculada una vez. */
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
    const atado=f=>{const v=viento(f),t=f/60;return base.map(p=>{const q=giraP(p,-.1-.16*v+.12*Math.sin(t*9),.42*Math.sin(t*7.54+.6)+.1,.24*Math.sin(t*15.08-1.2)*(f<72?1:.6)+.06*Math.sin(t*37)*v-.05);return [q[0]+.10*Math.sin(t*3.6),q[1]+.07*Math.sin(t*5.1+1)+.1*v,q[2]];});};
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
    const p=P.volantin,q=im[p[0]],s=[[.5,0],[.5,1],[0,.503],[1,.503],[.5,.42]].map(([u,v])=>[p[1]+u*p[3],p[2]+v*p[4]]),X=D.p.map(pr),e=o.e||1;{const m=[X[0][0]*.64+X[1][0]*.36,X[0][1]*.64+X[1][1]*.36];X[4]=[m[0]+(X[4][0]-m[0])*2.3,m[1]+(X[4][1]-m[1])*2.3];}      // el papel va combado: ni de canto desaparece
   
    const area=(X[2][0]-X[0][0])*(X[3][1]-X[0][1])-(X[3][0]-X[0][0])*(X[2][1]-X[0][1]);
    const orden=CARAS.map(c=>[c,(D.p[c[0]][2]+D.p[c[1]][2]+D.p[c[2]][2])]).sort((a,b)=>a[1]-b[1]);
    g.lineJoin='round';g.lineCap='round';g.beginPath();for(const i of [0,3,1,2])g.lineTo(X[i][0],X[i][1]);g.closePath();g.lineWidth=5.2*e;g.strokeStyle='#160a08';g.stroke();
    for(const [c] of orden){const d=c.map(i=>X[i]),ar=(d[1][0]-d[0][0])*(d[2][1]-d[0][1])-(d[2][0]-d[0][0])*(d[1][1]-d[0][1]);if(Math.abs(ar)<3)continue;
      tri(g,q,c.map(i=>s[i]),d);
      const [a,b,z]=c.map(i=>D.p[i]),u=b.map((v,k)=>v-a[k]),w=z.map((v,k)=>v-a[k]);let n=[u[1]*w[2]-u[2]*w[1],u[2]*w[0]-u[0]*w[2],u[0]*w[1]-u[1]*w[0]];const l=Math.hypot(...n)||1;if(n[2]<0)n=n.map(v=>-v);const luz=(n[0]*-.35+n[1]*.55+n[2]*.72)/l,m=(D.m[c[0]]+D.m[c[1]]+D.m[c[2]])/3;
      g.beginPath();for(const v of d)g.lineTo(v[0],v[1]);g.closePath();const som=lim(.72-luz)*.62+(area>0?.08:0);g.fillStyle='rgba(44,10,66,'+lim(som,0,.46)+')';g.fill();if(luz>.82){g.fillStyle='rgba(255,170,80,'+(luz-.82)*1.4+')';g.fill();}if(m>0){g.fillStyle='rgba(6,46,20,'+.55*m+')';g.fill();}}
    g.beginPath();g.moveTo(...X[0]);g.lineTo(...X[4]);g.lineTo(...X[1]);g.moveTo(...X[2]);g.quadraticCurveTo(X[4][0]*2-(X[2][0]+X[3][0])/2,X[4][1]*2-(X[2][1]+X[3][1])/2,X[3][0],X[3][1]);g.lineWidth=2.6*e;g.strokeStyle='#160a08';g.stroke();g.lineWidth=1.3*e;g.strokeStyle='#E9B45A';g.stroke();
    return X;
  }
  function hebra(g,L,k=1){if(L.length<2)return;for(const [w,c] of [[3.8*k,'#1a1423'],[1.8*k,'#fff3a6']]){g.beginPath();g.moveTo(...L[0]);for(let i=1;i<L.length-1;i++)g.quadraticCurveTo(L[i][0],L[i][1],(L[i][0]+L[i+1][0])/2,(L[i][1]+L[i+1][1])/2);g.lineTo(...L[L.length-1]);g.lineWidth=w;g.strokeStyle=c;g.lineCap=g.lineJoin='round';g.stroke();}}

  /* ---------- 0 · Santiago, con el volantín encima ---------- */
  // Dónde pone la cámara al volantín: [cuadro, x, y, tamaño]. El balanceo lo suma la simulación.
  const CERCA=[[0,742,286,452],[11,868,214,512],[25,770,288,456],[37,892,206,520],[50,752,284,462],[63,874,204,520],[75,806,240,452],[100,800,238,330],[135,772,262,226],[165,730,318,176],[190,700,420,158],[204,690,560,154],[212,688,720,152]];
  const BAJON=900,CAM=f=>{const a=f<192?-16*suave(paso(f,176,192)):0,u=paso(f,192,240);return a+(f<192?0:-16*(1-suave(paso(f,192,204))))+BAJON*(u<=0?0:u<.5?4*u*u*u*(1+.0):1-Math.pow(-2*u+2,3)/2);};
  function ciudad2(g,f){
    const e=1.05+.03*suave(paso(f,0,75)),c=pista(M.ciudad,f),t=pista(M.tejados,f),s=golpe(f,T0,.28,1.3)*5;
    con(g,[c[0],0,c[2]+s,c[3]+s*.5],1,()=>fondo(g,'ciudad'));pone(g,'tejados',[t[0],0,t[2]+s*1.6,t[3]+s*.7]);
// el sol está bajo a la izquierda: sus rayos cruzan la ciudad, y lejos hay otros volantines, porque es dieciocho
    brillo(g,-10+c[2],236+c[3]*.6,330,'255,206,90',.55);rayosSol(g,f,-30+c[2],236,.17,6);
    for(const [i,X,Y,k,fa] of [[0,330,96,30,0],[1,486,150,19,2.1],[2,1130,86,24,4]]){const v=viento(f),x=X+c[2]*.35+9*Math.sin(f*.047+fa),y=Y+c[3]*.3+6*Math.sin(f*.061+fa*2);if(f>T0+125)continue;g.beginPath();g.moveTo(x,y+k*.4);g.quadraticCurveTo(x-30,y+90,x-70-i*20,y+240);g.lineWidth=1;g.strokeStyle='rgba(40,14,40,.55)';g.stroke();g.save();g.translate(x,y);g.rotate(.22*Math.sin(f*.09*v+fa));g.beginPath();g.moveTo(0,-k*.6);g.lineTo(k*.55,0);g.lineTo(0,k*.6);g.lineTo(-k*.55,0);g.closePath();g.fillStyle=['#C8321E','#F2A02C','#2E4AA6'][i];g.fill();g.beginPath();g.moveTo(0,-k*.6);g.lineTo(k*.55,0);g.lineTo(0,0);g.closePath();g.fillStyle='rgba(255,226,160,.6)';g.fill();g.beginPath();g.moveTo(0,-k*.6);g.lineTo(k*.55,0);g.lineTo(0,k*.6);g.lineTo(-k*.55,0);g.closePath();g.lineWidth=2;g.strokeStyle='#160a08';g.stroke();g.restore();}
  }
  function hiloAtado(g,X,f){const s=[X[4][0]*.45+X[1][0]*.55,X[4][1]*.45+X[1][1]*.55],v=viento(f),d=[560,640];const n=[(s[1]-d[1]),(d[0]-s[0])],l=Math.hypot(...n),L=[];for(let i=0;i<=18;i++){const u=i/18,o=(10*(1.2-v)+2.4*Math.sin(f*1.9+u*22)*v)*Math.sin(Math.PI*u);L.push([mez(s[0],d[0],u)+n[0]/l*o,mez(s[1],d[1],u)+n[1]/l*o]);}hebra(g,L,1.5);}
  function volantin2(g,f){
    const V=viaje(),D=V.F[f],c=V.c[f],l=V.lento[f],K=pista(CERCA,f),k=K[2],am=mez(.35,1,paso(f,T0,T0+25)),ox=(c[0]-(f<T0?0:l[0]))*k*am,oy=-(c[1]-l[1])*k*am*(f<T0?0:1),s=f<T0?0:1;
    const pr=p=>{const z=1/(1-(p[2]-c[2])*.28);return [K[0]+(s?ox:0)+(p[0]-c[0])*k*z,K[1]+(s?oy:0)-((p[1]-c[1])*.83-(p[2]-c[2])*.56)*k*z];};
    if(f>=T0)hebra(g,D.h.map(pr),mez(1.5,.8,paso(f,T0,150)));
    const X=papel(g,D,pr,{e:mez(1.7,.85,paso(f,T0,160))});if(f<T0)hiloAtado(g,X,f);
    {const q=1-paso(f,T0+60,T0+110),cx=(X[0][0]+X[1][0])/2,cy=(X[0][1]+X[1][1])/2;if(q>0){g.save();g.beginPath();for(const i of [0,3,1,2])g.lineTo(X[i][0],X[i][1]);g.closePath();g.clip();const G=g.createLinearGradient(cx-k*.45,cy-k*.1,cx+k*.4,cy+k*.2);G.addColorStop(0,'rgba(255,214,120,'+.42*q+')');G.addColorStop(.5,'rgba(255,170,70,'+.10*q+')');G.addColorStop(1,'rgba(50,10,80,0)');g.globalCompositeOperation='screen';g.fillStyle=G;g.fillRect(cx-k,cy-k,2*k,2*k);g.restore();}}
    // el cabo que queda en la mano: salta como un látigo y se va por abajo
    if(f>=T0&&f<T0+26){const h=f-T0,L=[];for(let i=0;i<=14;i++){const u=i/14;L.push([mez(690-6*h,560,u)+Math.sin(u*7-h*.9)*(30+3*h)*(1-u),mez(420+h*h*.62,660,u)-10*Math.sin(h*.5)*(1-u)]);}hebra(g,L,1.4);}
    if(f>=T0&&f<T0+14){const u=(f-T0)/14,[x,y]=[704,404];g.save();g.translate(x,y);g.rotate(.2+u*.25);const r=mez(46,120,sale(u));g.beginPath();for(let i=0;i<20;i++){const a=i*Math.PI/10,q=i%2?r*(.34+.5*u):r*(.75+.5*azar(i));g.lineTo(q*Math.cos(a),q*Math.sin(a));}g.closePath();if(u<.45){g.fillStyle='#FFF0C2';g.fill();g.lineWidth=5;g.strokeStyle='#160a08';g.stroke();}else{g.lineWidth=5*(1-u);g.strokeStyle='#160a08';g.stroke();}g.restore();}
  }
  let tira=null;
  function bajada(g,f,fondoRio){      // la cámara cae detrás del papel: los dos lugares están en la misma tira vertical, y el barrido es esa tira promediada en el tiempo que dura el cuadro
    const D=im.densidad||1.5,H=BAJON+540,c=tira||(tira=document.createElement('canvas'));if(c.width!==1280*D){c.width=1280*D;c.height=(H+40)*D;}const h=c.getContext('2d');h.setTransform(D,0,0,D,0,20*D);const cam=CAM(f);
    if(cam<620){h.save();h.beginPath();h.rect(0,-20,1280,560);h.clip();ciudad2(h,Math.min(f,214));h.restore();}if(cam>280){h.save();h.beginPath();h.rect(0,BAJON,1280,560);h.clip();h.translate(0,BAJON);fondoRio(h);h.restore();}
    // entre los dos lugares, sus propias orillas estiradas por la velocidad: los techos se vuelven estelas y las estelas, cielo
    h.save();h.setTransform(1,0,0,1,0,0);const W=c.width,y0=(20+538)*D,y1=(20+BAJON+3)*D;for(let k=0;k<4;k++)h.drawImage(c,0,y0-6*D-k*7*D,W,3,0,y0-2,W,y1-y0+4);h.globalAlpha=.5;h.drawImage(c,0,y0-60*D,W,3,0,y0-2,W,(y1-y0)*.6);h.globalAlpha=1;if(cam>280){const n=40;for(let k=0;k<n;k++){const a=k/n;h.globalAlpha=Math.min(1,a*a*3)*.5+a*.5;h.drawImage(c,0,y1+2*D,W,3,0,mez(y0,y1,a),W,(y1-y0)/n+1);}}h.restore();
    const v=CAM(f+.5)-CAM(f-.5),n=Math.max(1,Math.min(17,Math.ceil(Math.abs(v)/3)));for(let i=0;i<n;i++){g.globalAlpha=1/(i+1);g.drawImage(c,0,-20-cam-(n>1?(i/(n-1)-.5)*v*.9:0),1280,H+40);}g.globalAlpha=1;
  }

  /* ---------- 225 · El Mapocho, que corre ---------- */
  const RF=584,RH=1.3,RY=218,RZ=3.25,CORRE=.50;let capaAgua=null,campoA=null;
  /* El río es un campo vivo: la corriente baja hacia la cámara, el chorro de la cañería la empuja y la revuelve, y cada golpe de líquido que cae (uno por pulso, cada 25 cuadros)
     abre un anillo que cruza todo el cauce. De aquí salen también el vaivén del tambor y la espuma: todo responde a la misma caída. X y Z en metros sobre el agua. */
  const CANO=[2.13,4.72],CAUCE=.86,CAE_CADA=25,LLENA=k=>k%3===0?1:.62;
  function anillos(X,Z,f){const r=Math.hypot(X-CANO[0],(Z-CANO[1])),k1=Math.floor(f/CAE_CADA);let h=0;for(let k=k1;k>k1-9;k--){const q=r-.12-1.42*(f-k*CAE_CADA)/60;if(q>.62||q<-.75)continue;h+=LLENA(k)*Math.cos(q*TAU/.42)*Math.exp(-q*q*8.5);}return h*Math.exp(-r*.24)*Math.min(1,r*2.2);}
  function aguaCorre(g,f){
    const W=1280,H=215,t=f/60,A=campoA||(campoA=[new Float32Array(W*H),new Float32Array(W*H)]),[F,L]=A,U=3.4,T=1.15,p1=(t/T)%1,p2=(t/T+.5)%1,w1=1-Math.abs(2*p1-1),w2=1-w1,wn=1/Math.sqrt(w1*w1+w2*w2),S=Math.sin;
    const ruido=(u,v)=>1.15*S(TAU*(u+.35*S(TAU*v+.55*t))+.7*t)+.55*S(TAU*(2*u+2*v)+1.7-1.25*t)+.26*S(TAU*(5*u-3*v)+.6+2.1*t);
    for(let y=0;y<H;y++){const Z=RF*RH/(y+327-RY),ez=Math.exp(-Math.max(0,Z-5)*.9);for(let x=0;x<W;x++){const X=(x-640)*Z/RF,dx=X-CANO[0],dz=Z-CANO[1],r=Math.sqrt(dx*dx+dz*dz)+.05,e=1.25*Math.exp(-r/1.7),vx=e*(dx/r*.55-.80),vz=e*(dz/r*.55-.42),a1=p1*T,a2=p2*T;
      const u0=(X+.32*t)/U,v0=(Z+CAUCE*t)/U,n=(ruido(u0-vx*a1/U,v0-vz*a1/U)*w1+ruido(u0-vx*a2/U,v0-vz*a2/U)*w2)*wn,h=anillos(X,Z,f)*ez;F[y*W+x]=6.6*(v0-(vz*(a1*w1+a2*w2))/U)+n+.70*h;L[y*W+x]=h;}}
    const D=im.densidad||1.5,c=capaAgua||(capaAgua=document.createElement('canvas')),CW=Math.round(1280*D),CH=Math.round(214*D);if(c.width!==CW||c.height!==CH){c.width=CW;c.height=CH;}const k=c.getContext('2d'),I=k.createImageData(CW,CH),d=I.data,K=[[13,96,8],[52,168,14],[115,216,17],[190,248,72]],lee=(M2,x,y)=>{const i=Math.min(W-2,x|0),j=Math.min(H-2,y|0),a=x-i,b=y-j,o=j*W+i;return (M2[o]*(1-a)+M2[o+1]*a)*(1-b)+(M2[o+W]*(1-a)+M2[o+W+1]*a)*b;};
    for(let Y=0;Y<CH;Y++)for(let X=0;X<CW;X++){const x=X/D,y=Y/D,v=lee(F,x,y),an=Math.max(.012,(Math.abs(lee(F,x+1,y)-v)+Math.abs(lee(F,x,Math.min(y+1,H-1.01))-v))/D*1.1),b=v-Math.floor(v),h=lee(L,x,y),q=(m)=>lim((b-m)/an+.5);      // las orillas entre un verde y otro van suavizadas: ni dientes ni centelleo a lo lejos
      let n=q(.30)+q(.60)+q(.90)-3*q(1)+(b<an?3*lim(.5-b/an):0);const far=lim((an-.35)/.4);n=n*(1-far)+1.15*far;n=lim(n,0,3);if(h>.30)n=mez(n,3,lim((h-.30)/.10));else if(h<-.34)n=mez(n,0,lim((-h-.34)/.10)*.85);const i=Math.min(2,n|0),m=n-i,o=(Y*CW+X)*4,p=K[i],z=K[i+1];d[o]=p[0]+(z[0]-p[0])*m;d[o+1]=p[1]+(z[1]-p[1])*m;d[o+2]=p[2]+(z[2]-p[2])*m;d[o+3]=255;}
    k.setTransform(1,0,0,1,0,0);k.globalCompositeOperation='source-over';k.putImageData(I,0,0);k.setTransform(D,0,0,D,0,0);
    const G=k.createLinearGradient(0,0,0,214);G.addColorStop(0,'rgba(52,16,72,.55)');G.addColorStop(.28,'rgba(20,60,20,.16)');G.addColorStop(1,'rgba(0,0,0,0)');k.fillStyle=G;k.fillRect(0,0,1280,214);
    k.globalCompositeOperation='destination-in';k.translate(0,-327);pieza(k,'agua0');k.setTransform(1,0,0,1,0,0);g.drawImage(c,0,327,1280,214);
  }
  const enAgua=(X,Z)=>[640+X*RF/Z,RY+RF*RH/Z,Z];
  function espuma(g,f){      // burbujas que nacen donde pega el chorro y se van con la corriente: muestran hacia dónde corre el río
    const L=[];for(let j=0;j<64;j++){const per=150+60*azar(j+500),n=Math.floor((f+per*azar(j+501))/per),q=j+n*64,u=((f+per*azar(j+501))/per)%1,T=u*per/60,an=azar(q+510)*TAU,em=1-Math.exp(-T*1.5),X=CANO[0]-.10+.16*Math.cos(an)-(.55+.75*azar(q+520))*em-.34*T+.05*Math.sin(T*3+q),Z=CANO[1]-.08+.10*Math.sin(an)-(.05+.55*azar(q+530))*em-CAUCE*.82*T;if(Z<2.2||X>2.6*Z/4.7)continue;L.push([X,Z,(.020+.045*azar(q+540)*azar(q+541))*Math.min(1,T*6)*(1-Math.max(0,u-.86)/.14)]);}
    L.sort((a,b)=>b[1]-a[1]);for(const [X,Z,r] of L){const [x,y0]=enAgua(X,Z),k=RF/Z*r,y=y0-anillos(X,Z,f)*7/Z;if(k<.8)continue;ovalo(g,x,y+k*.32,k*1.35,k*.55);g.fillStyle='rgba(10,61,5,.55)';g.fill();ovalo(g,x,y,k+1.1,k*.78+1.1);g.fillStyle='#0a3d05';g.fill();ovalo(g,x,y,k,k*.78);g.fillStyle='#A6F03A';g.fill();ovalo(g,x-k*.3,y-k*.28,k*.32,k*.22);g.fillStyle='#F2FFC8';g.fill();}
  }
  function gente(g,f){const q=im['puente'+f];if(q)g.drawImage(q,200,16,880,240);}      // protesta.py: puños, gritos, lienzos con viento, carteles en alto y la olla

  const mira=p=>{const Z=RZ-(p[2]-viaje().dz);return [650+(p[0]-viaje().dx)*RF/Z,RY+(RH-p[1])*RF/Z,Z];};
  function onda(g,X,Z,e,a,c){const [x,y,z]=mira([X,0,Z]),k=RF/z;ovalo(g,x,y,e*k,e*k*RH/z*1.0);g.lineWidth=a*k/146;g.strokeStyle=c;g.stroke();}
  function rioMundo(g,f){
    const t=(f-225)/FPS;const q=im['lecho']||im.rio;g.drawImage(q,0,0,1280,540);gente(g,f);aguaCorre(g,f);
    const TX=-2.05,TZ=5.5,ha=anillos(TX,TZ,f)+.5*anillos(TX,TZ,f-7),hb=anillos(TX+.35,TZ,f)-anillos(TX-.35,TZ,f);
    g.save();g.translate(414-7*t,352+2.4*Math.sin(t*2.7)-5.5*ha);g.rotate(rad(2.2*Math.sin(t*2.1+4.2)-4*hb));g.translate(-85,-68);pieza(g,'tarro');g.restore();
    // cada golpe de líquido baja por el chorro como un bulto: engorda la silueta por detrás y pasa brillando por delante
    const X=u=>1016-108*u,Y=u=>286+16*u+75*u*u,CAIDA=27,bul=[];for(let k=Math.floor(f/CAE_CADA)-1;k<=Math.ceil(f/CAE_CADA)+1;k++){const u=1-(k*CAE_CADA-f)/CAIDA;if(u>.02&&u<1.12)bul.push([u,LLENA(k)]);}
    const bulto=(u,m,k,c)=>{const an=Math.atan2(16+150*u,-108);g.save();g.translate(X(u),Y(u));g.rotate(an);ovalo(g,0,0,(34+8*u)*k,(16.5+2.4*u+4.2*m*Math.sin(Math.PI*lim(u*1.1,0,1)))+(k>1?3.4:0));g.restore();g.fillStyle=c;g.fill();};
    g.save();g.beginPath();g.rect(840,200,440,180);g.clip();for(const [u,m] of bul)if(u>.22)bulto(u,m,1.08,'#0d2f06');g.restore();for(const n of ['piedras-i','piedras-d','tubo'])pieza(g,n);
    g.save();g.beginPath();g.moveTo(1040,258);g.lineTo(1000,254);g.lineTo(860,330);g.lineTo(860,378);g.lineTo(966,378);g.lineTo(1010,330);g.lineTo(1036,312);g.closePath();g.clip();
    for(const [u,m] of bul){g.globalAlpha=suave(lim(u*5))*.95;if(u>.16)bulto(u,m,.98,'#73D811');g.globalAlpha*=.9;const an=Math.atan2(16+150*u,-108);g.save();g.translate(X(u)+3,Y(u)-5);g.rotate(an);ovalo(g,3,2,22+8*u,4.2*m+2);g.fillStyle='#C9FF5C';g.fill();g.restore();}g.globalAlpha=1;g.lineCap='round';
    for(let j=0;j<15;j++){const u=((t/.45+azar(j)*7)%1+1)%1,e=(azar(j+40)-.5)*(22+12*u),l=.06+.07*azar(j+9);g.beginPath();g.moveTo(X(u),Y(u)+e);g.lineTo(X(Math.min(1,u+l)),Y(Math.min(1,u+l))+e);g.lineWidth=2+1.8*azar(j+3);g.strokeStyle=j%3?'#D6FF7A':'#2F9A0A';g.globalAlpha=.85*Math.sin(Math.PI*u);g.stroke();}g.globalAlpha=1;g.restore();
    // donde pega: el agua se levanta, abre corona y salpica con gravedad
    const [px,py]=[906,378];for(let k=Math.floor(f/CAE_CADA);k>=Math.floor(f/CAE_CADA)-1;k--){const d=f-k*CAE_CADA,m=LLENA(k);if(d<20){const u=d/20,al=Math.sin(Math.PI*Math.min(1,.12+u))*(13*m+5),R=22+17*sale(u);for(const [w,c] of [[2.4,'#0a3d05'],[0,'#A6F03A']]){g.beginPath();for(let i=0;i<=40;i++){const q=i/40*TAU,cs=Math.cos(q),sn=Math.sin(q),lob=.62+.38*Math.abs(Math.sin(q*2.5+k*1.7));g.lineTo(px+cs*(R+w),py+(sn>0?sn*(R*.20+w):sn*(al*lob+w)));}g.closePath();g.fillStyle=c;g.globalAlpha=1-paso(u,.7,1);g.fill();}ovalo(g,px-R*.1,py-al*.18,R*.62,al*.24+1);g.fillStyle='#E4FF9A';g.fill();g.globalAlpha=1;}
      for(let j=0;j<16;j++){const T=(d+1)/60,vx=(azar(j+k*17)-.56)*170,vy=-(70+110*azar(j+k*17+5))*(.6+.5*m),x=px+(azar(j+k*17+9)-.5)*34+vx*T,y=py-4+vy*T+470*T*T;if(y<py+6+10*azar(j)){const R=1.2+2.5*azar(j+k*17+3);ovalo(g,x,y,R+1,R*1.15+1);g.fillStyle='#0a3d05';g.fill();ovalo(g,x,y,R,R*1.15);g.fillStyle='#B6F23C';g.fill();}}}
    espuma(g,f);
  }
  let capaPapel=null;
  function volantinRio(g,f){
    const V=viaje(),D=V.F[Math.min(470,f)];if(!D)return;const pr=p=>mira(p),t=f/60;
    const c=V.c[f],alto=c[1];if(f<TOCA+30){const [x,y,z]=mira([c[0],0,c[2]]),a=lim(1-alto/2.6)*.5*(1-paso(f,TOCA,TOCA+30));if(a>0){ovalo(g,x,y,.42*RF/z,.13*RF/z);g.fillStyle='rgba(8,52,4,'+a+')';g.fill();}}
    {const [ft,,x,z]=V.toques[0],d=f-ft;if(d>=0&&d<24){const [X,Y]=mira([x+.12,0,z]);g.save();g.translate(X-640,Y-SUELO);pon2(g,'corona',.10+.17*Math.sin(Math.PI*paso(d,-3,25)),1-paso(d,18,24));g.restore();}}
    // cada punta que entra abre su onda, y la corriente se la lleva
    for(const [ft,i,x,z] of V.toques){const d=(f-ft)/60;if(d<0||d>1.7)continue;const m=i===V.toques[0][1]?1.5:.9;for(let j=0;j<3;j++){const u=(d-j*.16)/1.35;if(u>0&&u<1){g.globalAlpha=(1-u)*.95;onda(g,x-.22*d,z+CORRE*d,(.06+.62*sale(u))*m,3.4*(1-u)+.8,j%2?'#0d6e06':'#D6FF7A');}}g.globalAlpha=1;
      for(let j=0;j<(i===V.toques[0][1]?26:9);j++){const s=azar(j*3+i*17),vx=(s-.5)*1.7,vy=1.5+2.2*azar(j*5+i),y=vy*d-4.9*d*d;if(y>0&&d>0){const [X,Y,Z]=mira([x+vx*d,y,z+(azar(j+i*9)-.4)*.5*d]),R=(2.2+3.8*azar(j+31)*azar(j+3))*4/Z;ovalo(g,X,Y,R+1.2,R+1.4);g.fillStyle='#0a3d05';g.fill();ovalo(g,X,Y,R,R+.3);g.fillStyle='#9BEB2A';g.fill();}}}
    const hilo=D.h.map(p=>mira([p[0],Math.max(p[1],-.01),p[2]]));const hundido=paso(f,V.fin||430,(V.fin||430)+16);
    if(c[1]>-.42){const lam=capaPapel||(capaPapel=document.createElement('canvas'));if(lam.width!==g.canvas.width||lam.height!==g.canvas.height){lam.width=g.canvas.width;lam.height=g.canvas.height;}const hh=lam.getContext('2d');hh.setTransform(1,0,0,1,0,0);hh.globalCompositeOperation='source-over';hh.clearRect(0,0,lam.width,lam.height);hh.setTransform(g.getTransform());papel(hh,D,pr,{e:.95});hh.globalCompositeOperation='destination-out';const orillas=[];
      // lo que quedó bajo la superficie se ve cada vez menos, y el borde del agua lo dibuja una línea clara
      for(const k of CARAS){const L=k.map(i=>D.p[i]),S=[];for(let i=0;i<3;i++){const a=L[i],b=L[(i+1)%3];if(a[1]<=0)S.push(a);if((a[1]<0)!==(b[1]<0)){const u=a[1]/(a[1]-b[1]),m=a.map((v,j)=>v+(b[j]-v)*u);m.borde=1;S.push(m);}}
        if(S.length<3)continue;const h=Math.max(0,-S.reduce((s,p)=>s+p[1],0)/S.length),Q=S.map(pr);hh.beginPath();Q.forEach(p=>hh.lineTo(p[0],p[1]));hh.closePath();hh.fillStyle='rgba(0,0,0,'+lim(.12+h*7.5+paso(f,415,446),0,1)+')';hh.fill();if(h>.02){hh.lineWidth=7;hh.strokeStyle='rgba(0,0,0,'+lim((h-.02)*12+paso(f,415,446))+')';hh.stroke();}
        const E=S.map((p,i)=>p.borde?Q[i]:null).filter(Boolean);if(E.length===2&&h>.022)orillas.push(E);}
      g.save();g.setTransform(1,0,0,1,0,0);g.globalAlpha=1-suave(paso(f,416,442));g.drawImage(lam,0,0);g.restore();for(const E of orillas){g.beginPath();g.moveTo(E[0][0],E[0][1]);g.quadraticCurveTo((E[0][0]+E[1][0])/2,(E[0][1]+E[1][1])/2+3*Math.sin(t*9),E[1][0],E[1][1]);g.lineWidth=3;g.strokeStyle='#D6FF7A';g.globalAlpha=1-paso(f,420,444);g.stroke();g.globalAlpha=1;}}
    g.globalAlpha=1-.0*hundido;const n=Math.round(mez(16,3,paso(f,405,448)));hebra(g,hilo.slice(16-n),.95);g.globalAlpha=1;
  }
  // La cámara llega a la altura de la protesta, deja pasar el papel por delante y baja con él hasta el agua.
  function camRio(g,f,fn){
    const a=suave(paso(f,262,322)),z=mez(1.56,1.05,a)+.42*suave(paso(f,322,438))+(f>240?.03*Math.pow(Math.sin((f-240)*.17),2)*Math.exp(-(f-240)*.075):0),q=suave(paso(f,322,400));
    con(g,OJO(z,mez(660,500,q),mez(150,540,a),mez(640,585,q),mez(233,540,a)),1,fn);
  }
  const rio2=(g,f)=>camRio(g,f,()=>{rioMundo(g,f);volantinRio(g,f);});
  function caida(g,f){      // 0 a 449
    if(f<176){ciudad2(g,f);volantin2(g,f);return;}
    if(f<240){bajada(g,f,h=>camRio(h,f,()=>rioMundo(h,f)));if(f<212)volantin2(g,f);if(f>=218){g.save();g.translate(0,BAJON-CAM(f));camRio(g,f,()=>volantinRio(g,f));g.restore();}
      const v=Math.abs(CAM(f+.5)-CAM(f-.5));if(v>9){g.lineCap='round';for(let j=0;j<26;j++){const x=1280*azar(j+900+Math.floor(f/2)*3),y=640*azar(j+930+Math.floor(f/2)*5)-60,l=v*(1.6+3.4*azar(j+950));g.beginPath();g.moveTo(x,y);g.lineTo(x,y+l);g.lineWidth=1.5+2.6*azar(j+970);g.strokeStyle=j%3?'rgba(22,8,26,.55)':'rgba(255,224,160,.55)';g.stroke();}}return;}
    rio2(g,f);
  }

  /* ---------- 450 a 825 · La llave ---------- */
  const tiembla=(f,a)=>[a*(azar(f*3)-.5)*2,a*(azar(f*3+1)-.5)*2];
  function encuadre(g,s,x,y,X,Y,fn){g.save();g.translate(X-x*s,Y-y*s);g.scale(s,s);fn();g.restore();}
  // Los cuadros de las figuras que se mueven de verdad (rig.py): cada lámina llega con su número y cae siempre en el mismo rectángulo del plano.
  const SEC={puente:[192,450,null,100],pareja:[825,975],zombi:[825,975],banderines:[825,975],cafe:[1050,1150,null,0,1050],prensa:[1200,1300,null,0,1200],mano:[1350,1420,null,0,1350],bebe:[450,625,[-60,60,1080,520]],acto:[625,825,[300,-60,860,640]]};
  const figuraSec=(g,n,f)=>{const q=im[n+f],r=SEC[n][2];if(q)g.drawImage(q,...r);};
  const brillo=(g,x,y,r,c,a,modo='screen')=>{if(a<=0)return;g.save();g.globalCompositeOperation=modo;const G=g.createRadialGradient(x,y,0,x,y,r);G.addColorStop(0,'rgba('+c+','+a+')');G.addColorStop(.45,'rgba('+c+','+a*.32+')');G.addColorStop(1,'rgba('+c+',0)');g.fillStyle=G;g.fillRect(x-r,y-r,2*r,2*r);g.restore();};
  function rayosSol(g,f,x,y,a,n=7,c='255,178,84',lado=0){g.save();g.globalCompositeOperation='screen';for(let j=0;j<n;j++){const an=lado+(lado?-1:1)*(.10+.16*j)+.02*Math.sin(f*.013+j*2),w=.022+.03*azar(j+71),l=1500,k=a*(.55+.45*Math.sin(f*.021+j*1.9)),G=g.createLinearGradient(x,y,x+Math.cos(an)*l,y+Math.sin(an)*l);G.addColorStop(0,'rgba('+c+','+k+')');G.addColorStop(1,'rgba('+c+',0)');g.fillStyle=G;g.beginPath();g.moveTo(x,y);g.lineTo(x+Math.cos(an-w)*l,y+Math.sin(an-w)*l);g.lineTo(x+Math.cos(an+w)*l,y+Math.sin(an+w)*l);g.closePath();g.fill();}g.restore();}
  const VERDEA=552;      // cuándo sale verde el agua
  function plaza(g,f,figura){
    const c=pista(M.llave,Math.min(f,799));con(g,[c[0],0,c[2],c[3]],1,()=>fondo(g,'llave'));const v=suave(paso(f,VERDEA,VERDEA+16)),pu=.86+.10*Math.sin(f*.17)+.04*Math.sin(f*.31);
    con(g,[c[0],0,c[2],c[3]],1,()=>{brillo(g,930,400,210,'115,230,30',.62*v*pu);brillo(g,1010,262,110,'160,255,70',.34*v*pu);});rayosSol(g,f,-60,-40,.16);figura();
    const Bo=f>=525&&f<625&&im.boca&&im.boca[f];con(g,[c[0],0,c[2],c[3]],1,()=>Bo?aguaBoca(g,f,Bo.map(p=>[(p[0]-c[2])/c[0],(p[1]-c[3])/c[0]])):chorro(g,f+600-VERDEA,false));
    brillo(g,...[927,415].map((q,i)=>q*c[0]+c[2+i]),90,'170,255,90',.5*v*pu);
  }
  // El agua le cae en la boca abierta: el chorro se pierde detrás del labio de abajo, la boca se llena, y lo que sobra le corre por el mentón
  function aguaBoca(g,f,B){
    const [co,la,pu,me,ar,fo]=B,t=f/60,fuera=suave(paso(f,612,623)),v=paso(f,VERDEA+5,VERDEA+13),mezcla=(a,b)=>v<=0?a:v>=1?b:a.map((q,i)=>Math.round(mez(q,b[i],v))),C=q=>'rgb('+q+')',cuerpo=C(mezcla([127,196,228],[115,216,17])),luz=C(mezcla([234,251,255],[224,255,140])),tinta=C(mezcla([23,58,82],[12,82,4]));
    // si se echa atrás, el chorro vuelve a caer al pilón
    g.save();g.beginPath();if(fuera<.35){g.moveTo(0,0);g.lineTo(1280,0);g.lineTo(1280,la[1]-2);g.lineTo(la[0]+2,la[1]);g.lineTo(fo[0],fo[1]);g.lineTo(co[0],co[1]);g.lineTo(co[0]-2,co[1]-20);g.lineTo(0,co[1]-20);}else g.rect(0,0,1280,540);g.clip();chorro(g,f+600-VERDEA,false);g.restore();
    if(fuera>=.35)return;
    // la boca llena: una superficie que tiembla
    const b=u=>[mez(co[0]+1.5,la[0]-.5,u),mez(co[1]+3,la[1]+.5,u)],alto=4.2+1.1*Math.sin(f*.9)+.7*Math.sin(f*1.7);g.beginPath();g.moveTo(...b(0));for(let i=1;i<8;i++){const u=i/8,p=b(u);g.lineTo(p[0]+1.2*Math.sin(u*9+f*.8),p[1]-alto*Math.sin(Math.PI*u)-1.4*Math.sin(u*14+f*1.1));}g.lineTo(...b(1));g.strokeStyle=luz;g.lineWidth=1.8;g.lineTo(fo[0]+1,fo[1]-1);g.closePath();g.fillStyle=cuerpo;g.fill();g.beginPath();g.moveTo(...b(0));for(let i=1;i<=8;i++){const u=i/8,p=b(u);g.lineTo(p[0]+1.2*Math.sin(u*9+f*.8)*(i<8),p[1]-alto*Math.sin(Math.PI*u)-1.4*Math.sin(u*14+f*1.1)*(i<8));}g.stroke();
    // lo que rebalsa: una lengua por el mentón, que cuelga y se corta en gotas, y un hilo desde la punta del labio
    const hoja=(P,A,w)=>{for(const [m,c] of [[1.5,tinta],[0,cuerpo]]){g.beginPath();P.forEach((p,i)=>g.lineTo(p[0]-A(i/(P.length-1))*w-m,p[1]));for(let i=P.length-1;i>=0;i--)g.lineTo(P[i][0]+A(i/(P.length-1))*w+m,P[i][1]);g.closePath();g.fillStyle=c;g.fill();}g.beginPath();P.forEach((p,i)=>g.lineTo(p[0]-A(i/(P.length-1))*w*.3,p[1]));g.lineWidth=1.1;g.strokeStyle=luz;g.stroke();};
    const cae=[],fin=418;for(let i=0;i<=12;i++){const u=i/12;cae.push([pu[0]-6+4*u*(2-u)+1.3*u*Math.sin(u*7-f*.75),mez(pu[1]+1,fin,u*u*.55+u*.45)]);}hoja(cae,u=>(2.9-1.5*u)*(1+.22*Math.sin(u*15-f*1.1)),1);
    const mt=[];for(let i=0;i<=12;i++){const u=i/12;mt.push(u<.62?[mez(la[0]-5,me[0]-14,u/.62)-5*Math.sin(Math.PI*u/.62)+.8*Math.sin(u*12-f*.6),mez(la[1]+4,me[1]-1,u/.62)]:[me[0]-14+1.2*Math.sin(u*9-f*.5),mez(me[1]-1,me[1]+16+5*Math.sin(f*.23),(u-.62)/.38)]);}hoja(mt,u=>u<.62?2+.7*Math.sin(u*11-f*.8):2.2*(1-(u-.62)/.45)+.5,1);
    const gota=(x,y,r,k=1.25)=>{ovalo(g,x,y,r+1,r*k+1);g.fillStyle=tinta;g.fill();ovalo(g,x,y,r,r*k);g.fillStyle=cuerpo;g.fill();ovalo(g,x-r*.3,y-r*.35,r*.28,r*.4);g.fillStyle=luz;g.fill();};
    for(let j=0;j<3;j++){const u=((f+j*9)%27)/27,y=me[1]+20+4*u+(fin-me[1]-20)*u*u;if(y<fin)gota(me[0]-14+.6*j,y,2.1-.4*j,1.5);}
    // salpicaduras chicas donde el chorro pega
    const [gx,gy]=[mez(co[0],la[0],.62),mez(co[1],la[1],.62)-1];for(let j=0;j<9;j++){const per=15+11*azar(j),T=((f+j*7)%per)/60,vx=(azar(j+3)-.42)*120,vy=-55-60*azar(j+5),x=gx+vx*T,y=gy+vy*T+640*T*T;if(T<.24)gota(x,y,(1.1+1.1*azar(j+8))*(1-T*1.6),1.1);}
    for(let j=0;j<3;j++){const u=(t*2.4+j/3)%1;ovalo(g,pu[0]-2,fin+4,4+20*u,1.3+4*u);g.lineWidth=1.6*(1-u)+.3;g.strokeStyle=luz;g.globalAlpha=.8*(1-u);g.stroke();}g.globalAlpha=1;
  }
  function baba(g,x,y,f,l){      // se junta en el labio, se adelgaza al colgar y termina en una gota pesada que llega con retraso
    const b=6*Math.sin(f*.17)+2.5*Math.sin(f*.41),C=u=>[x+b*u*u,y+l*u],A=u=>u<.16?mez(6.4,3.1,u/.16):u<.7?mez(3.1,1.7,(u-.16)/.54)+.5*Math.sin(u*17+f*.13):mez(1.7,2.4,(u-.7)/.3);
    for(const [m,c] of [[2.1,'#0a3205'],[0,'#73D811']]){g.beginPath();for(let i=0;i<=16;i++){const u=i/16,p=C(u);g.lineTo(p[0]-A(u)-m,p[1]);}for(let i=16;i>=0;i--){const u=i/16,p=C(u);g.lineTo(p[0]+A(u)+m,p[1]);}g.closePath();g.fillStyle=c;g.fill();const p=C(1);g.beginPath();g.moveTo(p[0]-1.5-m,p[1]-7);g.bezierCurveTo(p[0]-6.4-m,p[1]+1,p[0]-5.6-m,p[1]+8+m,p[0],p[1]+8+m);g.bezierCurveTo(p[0]+5.6+m,p[1]+8+m,p[0]+6.4+m,p[1]+1,p[0]+1.5+m,p[1]-7);g.closePath();g.fill();ovalo(g,x,y,8.5+m,3.2+m);g.fill();}
    g.lineCap='round';g.beginPath();for(let i=2;i<=13;i++){const u=i/16,p=C(u);g.lineTo(p[0]-A(u)*.35,p[1]);}g.lineWidth=1.3;g.strokeStyle='#E4FF9A';g.stroke();const p=C(1);ovalo(g,p[0]-2,p[1]+1.5,1.7,2.4);g.fillStyle='#F2FFC8';g.fill();
  }
  function toma(g,f){
    if(f<525){const s=1.02+.17*suave(paso(f,450,525));encuadre(g,s,820,330,820-46*paso(f,450,525),330,()=>plaza(g,f,()=>figuraSec(g,'bebe',f)));return;}
    if(f<625){const s=1.72+.20*suave(paso(f,525,620));encuadre(g,s,880,352,640,272,()=>plaza(g,f,()=>figuraSec(g,'bebe',f)));return;}
    // un solo plano hasta 824: la cámara se le va encima mientras el verde sube, y en 750 salta hacia atrás cuando se le encienden los ojos
    const O=im.ojos&&im.ojos[f],h=golpe(f,625,.3,1.2),h2=golpe(f,750,.24,1.1),tr=paso(f,655,725)*(1-paso(f,745,752)),[x,y]=[2.4*tr*Math.sin(f*1.7),2*tr*Math.sin(f*2.3+1)],s=f<750?1.34+.10*Math.exp(-(f-625)*.2)+.50*suave(paso(f,640,742)):1.52+.32*Math.exp(-(f-750)*.22)+.16*suave(paso(f,760,824));
    encuadre(g,s,790,258-10*suave(paso(f,700,730))+8*suave(paso(f,752,790)),652+x+12*h,268+y+8*h+7*h2,()=>plaza(g,f,()=>{figuraSec(g,'acto',f);if(O){const [la,lb,ra,rb,m4,m3]=O;if(f<719||f>729)baba(g,mez(m4[0],m3[0],.62),mez(m4[1],m3[1],.45),f,f<720?22+6*Math.sin(f*.05)+14*paso(f,640,718):mez(38,58,paso(f,740,824)));
      const e=f<742?0:f<750?.35*paso(f,742,750):.55+.75*Math.exp(-(f-750)*.09)+.08*Math.sin(f*.31);if(e>0)for(const [a,b] of [[la,lb],[ra,rb]]){const X=(a[0]+b[0])/2,Y=(a[1]+b[1])/2;brillo(g,X,Y,mez(26,46,lim(e-.5)),'255,190,60',lim(e));}}}));
    const vi=suave(paso(f,660,742))*(1-suave(paso(f,750,775)));if(vi>0){const G=g.createRadialGradient(640,262,210,640,262,760);G.addColorStop(0,'rgba(22,6,34,0)');G.addColorStop(1,'rgba(22,6,34,'+.8*vi+')');g.fillStyle=G;g.fillRect(0,0,1280,540);}
  }

  /* ---------- 825 · La foto ---------- */
  const sec=(g,n,f,x,y,w,h)=>{const q=im[n+f];if(q)g.drawImage(q,x,y,w,h);};
  function selfie(g,f,W){      // gente.py: la pareja, él y los banderines ya vienen con su luz; el flash también los golpea a ellos
    const F=lejos(M.foto,f<967?f:967,1.03,18),q=Math.min(f,967),corre=Math.max(0,(1280-W)/2),d=f-964,lz=d>=0?[.35,1,.85,.5,.25,.1,0,0,0,0,0][d]:0;
    con(g,[F[0],0,F[2],F[3]],1,()=>fondo(g,'foto'));if(lz){g.fillStyle='rgba(30,8,48,'+.72*lz+')';g.fillRect(0,0,1280,540);}rayosSol(g,f,1300,-50,.16*(1-lz),7,'255,186,96',Math.PI);
    const a=alcance(q),p=(q-825)/25,s=Math.sin(Math.PI*p),b=Math.abs(s);con(g,[a[0],a[1],a[2],a[3]],1,()=>sec(g,'zombi',f,-60,-46,710,854));g.save();g.translate(4.5*s*a[0],(4*b+3*Math.sin(q*.19))*a[0]);mano(g,q);g.restore();
    const t=lejos(M.pareja,q,1.04,5);con(g,[t[0],0,t[2],t[3]],1,()=>sec(g,'pareja',f,276.8,89.6,677.6,478.4));
    if(f>896){const k=lejos(M.quiosco,q,1.6,24);con(g,[k[0],0,k[2]+corre*k[0],k[3]],1,()=>{pieza(g,'quiosco');g.translate(-corre,0);sec(g,'banderines',f,248,-7.2,1040,169.6);});}
    if(d>=0){const x=452,y=112;if(lz){brillo(g,x,y,mez(180,460,lz),'255,248,226',.95*lz);g.save();g.translate(x,y);g.globalCompositeOperation='screen';g.fillStyle='#FFFBEA';for(let i=0;i<8;i++){g.rotate(Math.PI/4);const l=(i%2?100:230)*lz;g.beginPath();g.moveTo(0,-6);g.lineTo(l,0);g.lineTo(0,6);g.closePath();g.fill();}g.restore();}
      if(d>=3){const u=sale(paso(f,966,971)),m=22*u;g.strokeStyle='#FFF4DC';g.lineWidth=m*2;g.strokeRect(0,0,1280,540);g.strokeStyle='#160a08';g.lineWidth=3;g.strokeRect(m,m,1280-2*m,540-2*m);}}
  }

  /* ---------- 1050 · 1200 · 1350 · Las noticias ---------- */
  let copia=null;
  function interfiere11(g,q,k){      // una señal que se pierde: la línea se corre por franjas, los colores se separan, pasa la barra y cae nieve. Sin blancos de pantalla completa
    if(k<=0)return;const c=g.canvas,W=c.width,H=c.height,t=copia||(copia=document.createElement('canvas'));if(t.width!==W||t.height!==H){t.width=W;t.height=H;}const h=t.getContext('2d');h.globalCompositeOperation='copy';h.drawImage(c,0,0);h.globalCompositeOperation='source-over';g.save();g.setTransform(1,0,0,1,0,0);
    let y=0,j=0;while(y<H){const a=H*(.008+.05*azar(q*31+j)),r=azar(q*17+j*3)-.5,d=r*W*.13*k*(azar(q+j*7)>.42?1:.12)+W*.012*k*Math.sin(y*.02+q*2);g.drawImage(t,0,y,W,a+1,d,y,W,a+1);g.drawImage(t,d>0?0:W-2,y,2,a+1,d>0?0:W+d,y,Math.abs(d)+1,a+1);y+=a;j++;}
    h.globalCompositeOperation='copy';h.drawImage(c,0,0);h.globalCompositeOperation='multiply';h.fillStyle='#ff2010';h.fillRect(0,0,W,H);g.globalCompositeOperation='lighten';g.globalAlpha=.75*k;g.drawImage(t,W*.012*k,0);h.globalCompositeOperation='copy';h.drawImage(c,0,0);h.globalCompositeOperation='multiply';h.fillStyle='#1830ff';h.fillRect(0,0,W,H);g.drawImage(t,-W*.014*k,0);g.globalCompositeOperation='source-over';h.globalCompositeOperation='source-over';
    const e=H/540;g.globalAlpha=1;for(let i=0;i<270;i++){g.fillStyle='rgba(8,4,18,'+.30*k+')';g.fillRect(0,i*2*e,W,e);}for(let i=0;i<1500;i++){const v=60+130*azar(q*13+i);g.fillStyle='rgba('+v+','+v+','+(v+12)+','+.6*k+')';g.fillRect(azar(q*5+i)*W,Math.floor(azar(q*7+i*2)*540)*e,(2+26*azar(i)*azar(i+3))*e,1.5*e);}
    const b=((q*.23+azar(3))%1)*H*1.2-H*.1,G=g.createLinearGradient(0,b,0,b+H*.2);G.addColorStop(0,'rgba(6,2,14,0)');G.addColorStop(.5,'rgba(6,2,14,'+.72*k+')');G.addColorStop(1,'rgba(6,2,14,0)');g.fillStyle=G;g.fillRect(0,b,W,H*.2);g.restore();
  }
  const resorte=(t,w=.42,z=.14)=>t<=0?0:1-Math.exp(-z*t)*Math.cos(w*t);
  // La Alameda se va haciendo de noche con el reloj: el sol se esconde tras el humo, el cielo se apaga y queda la luz del fuego. El dibujo y los carteles son los mismos.
  function noche(g,k,sx,sy){
    if(k<=0)return;const G=g.createRadialGradient(sx,sy,2,sx,sy,46);G.addColorStop(0,'rgba(214,84,18,'+Math.min(1,k*2.4)+')');G.addColorStop(.55,'rgba(214,84,18,'+Math.min(1,k*2.4)+')');G.addColorStop(1,'rgba(214,84,18,0)');g.fillStyle=G;g.fillRect(sx-50,sy-50,100,100);
    g.save();g.globalCompositeOperation='multiply';const N=g.createLinearGradient(0,0,0,sy+70),c=(a,b,d)=>'rgb('+Math.round(mez(255,a,k))+','+Math.round(mez(255,b,k))+','+Math.round(mez(255,d,k))+')';N.addColorStop(0,c(58,50,120));N.addColorStop(.6,c(120,74,120));N.addColorStop(1,c(232,190,190));g.fillStyle=N;g.fillRect(-60,-40,1400,640);g.restore();
  }
  function alameda11(g,f){alameda(g,f);const u=paso(f,1150,1475);noche(g,.92*suave(paso(f,1120,1470)),mez(676,704,u*u),mez(266,333,u));}
  function humo(g,n,L){      // la ciudad ya arde detrás, y nadie se da vuelta a mirar
    for(const [x,y,h,k] of L){const B=g.createRadialGradient(x,y,4,x,y,150*k);B.addColorStop(0,'rgba(255,120,30,.62)');B.addColorStop(1,'rgba(255,90,20,0)');g.fillStyle=B;g.fillRect(x-150*k,y-150*k,300*k,300*k);
      for(let j=0;j<13;j++){const u=((j/13)+n*.0022)%1,X=x+Math.sin(u*5+j*2.1)*16*k+90*k*u*u,Y=y-h*u,R=(12+46*u)*k;ovalo(g,X,Y,R,R*.8);g.fillStyle=j%2?'rgba(40,16,48,.60)':'rgba(66,26,56,.55)';g.globalAlpha=Math.min(1,u*6)*(1-.55*u);g.fill();}g.globalAlpha=1;}
  }
  function cafe11(g,n){
    const u=suave(n/99),K=.4;con(g,OJO(1.10,640,270,mez(610,670,u),mez(270,262,u)),1,()=>{g.drawImage(im.n0812,0,0,1280,540);g.save();g.beginPath();g.rect(500,-20,560,168);g.clip();humo(g,n,[[800,150,190,1],[930,146,150,.7]]);g.restore();});g.fillStyle='rgba(58,40,74,.30)';g.fillRect(0,0,1280,540);
    con(g,[mez(2.10,2.42,u)*K,0,mez(-900,-1100,u),mez(-134,-186,u)],1,()=>{sec(g,'cafe',1050+n,900,220,1520,860);
      const su=resorte(n-70,.38,.13),of=resorte(n-7,.30,.12)-.10*suave(paso(n,0,5))*(1-suave(paso(n,5,12))),dx=72*(1-of)+44*su,dy=34*(1-of)+26*su,t=n/60;for(let j=0;j<3;j++){const a=((t*.55+j/3)%1),x=1846+(j-1)*11+dx,al=Math.sin(Math.PI*a)*.8;g.beginPath();for(let i=0;i<=12;i++){const q=i/12;g.lineTo(x+Math.sin(q*5.2+t*3.1+j*2)*(5+12*a)*(.4+q)+16*a*q,474+dy-130*a-64*q*(.6+.4*a));}g.lineCap='round';for(const [w,c] of [[11,'rgba(120,104,120,'+.35*al+')'],[6.5,'rgba(255,246,226,'+al+')']]){g.lineWidth=w*(1-.45*a);g.strokeStyle=c;g.stroke();}}
    });rayosSol(g,n,1320,-60,.10,6,'255,214,150',Math.PI);
  }
  function prensa11(g,n){
    const u=suave(n/99);con(g,OJO(1.10,640,270,mez(620,664,u),mez(268,262,u)),1,()=>{g.drawImage(im.n2015,0,0,1280,540);humo(g,n,[[1040,120,190,1.1],[250,110,170,.9]]);});g.fillStyle='rgba(40,16,56,.30)';g.fillRect(0,0,1280,540);const s=mez(.655,.735,u);
    con(g,[s,0,mez(-598,-742,u),mez(-196,-236,u)],1,()=>{for(const [x,w] of [[1130,150],[1480,230],[2440-26*n/25,260]]){ovalo(g,x,1150,w,16);g.fillStyle='rgba(18,4,28,.45)';g.fill();}sec(g,'prensa',1200+n,900,220,1960,980);});rayosSol(g,n,1330,-40,.12,6,'255,140,70',Math.PI);
  }
  function micro11(g,n){
    const u=suave(n/99),h=Math.max(0,n-34)/34,pe=n>=68?golpe(n,68,.34,1.5):0,fl=.8+.2*Math.sin(n*.57)+.12*Math.sin(n*1.46);
    con(g,OJO(1.10+.03*u,640,300,mez(620,660,u)+6*pe,mez(296,286,u)+9*pe),1,()=>g.drawImage(im.n2103,0,0,1280,540));brillo(g,1010,250,420,'255,120,30',.30*fl);
    if(n<69){const af=suave(paso(n,26,38));g.save();g.translate(50.3+1.6*Math.sin(n*.9)*(1-af)+46*h*h,2.3+10*af+500*h*h);g.rotate(rad(-7.447));g.scale(.6074,.6074);g.translate(330,660);g.rotate(.62*Math.min(1,h)*Math.min(1,h)+.03*af);g.translate(-330,-660);sec(g,'mano',1350+n,-80,-80,1480,1400);g.restore();}
    else{      // pega en el suelo donde suena (1418), rebota dos veces y rueda
      const t=n-68,y=t<17?330-72.4*t+3.12*t*t:t<25?-22*4*((t-17)/8)*(1-(t-17)/8):0,x=640+190*sale(paso(t,0,31)),gi=mez(-.5,1.12,sale(paso(t,0,26)))+.05*Math.sin(t*.8)*Math.exp(-t*.1);if(t>8){ovalo(g,x-10,512,Math.max(40,190+y*.6),Math.max(6,19+y*.08));g.fillStyle='rgba(12,2,22,'+.72*paso(t,8,16)+')';g.fill();}
      g.save();g.translate(x,452+y);g.rotate(gi);g.scale(.45,.45);g.translate(-880,-520);const q=im.noticias;
      const M2=[[760,470],[905,545],[640,1090],[600,1112],[520,1070],[520,1030]];g.beginPath();M2.forEach(p=>g.lineTo(...p));g.closePath();g.fillStyle='#171019';g.fill();g.lineWidth=12;g.lineJoin='round';g.strokeStyle='#0c060e';g.stroke();g.beginPath();g.moveTo(790,560);g.lineTo(600,1010);g.lineWidth=14;g.strokeStyle='#6a5a78';g.stroke();g.beginPath();g.moveTo(860,600);g.lineTo(664,1050);g.lineWidth=9;g.strokeStyle='#E07A2C';g.stroke();
      g.beginPath();for(const p of [[873,190],[885,90],[960,15],[1088,-4],[1230,40],[1318,170],[1290,320],[1195,410],[1066,644],[708,492],[836,232]])g.lineTo(...p);g.closePath();g.clip();if(q)g.drawImage(q,0,0,1320,1240,0,0,1320,1240);g.restore();
      for(let j=0;j<16;j++){if(t<17)break;const T=(t-17)/60,s=j%2?1:-1,vx=s*(60+260*azar(j+5)),vy=-60-190*azar(j+15),X=x-60+vx*T,Y=500+vy*T+560*T*T;if(Y<504){ovalo(g,X,Y,1.6+2.6*azar(j+25),1.6+2*azar(j+25));g.fillStyle=j%3?'#2a1420':'#FFB45A';g.fill();}}
      for(let j=0;j<5;j++){const v=paso(t,17,31);if(v>=1||v<=0)break;ovalo(g,x-40+(j-2)*62*(.6+v),496-16*v,(16+26*v)*(1-.2*Math.abs(j-2)),(8+13*v));g.fillStyle='rgba(120,66,74,'+.42*(1-v)+')';g.fill();}}
    if(pe>.3&&n<70){g.fillStyle='rgba(255,150,60,.10)';g.fillRect(0,0,1280,540);}
  }
  // La hora. Los números corren de una noticia a la otra: en la mañana ya había uno verde en la fila, y la televisión recién lo muestra de noche.
  // El reloj de la intro: la hora del día en que pasa cada cosa. Los números corren cuando la historia salta.
  // Se va con la última toma de la Alameda: desde las tarjetas de los personajes ya no hay hora (pedido de Simón, 30 dic).
  // [desde qué cuadro, hora, cuadros que tarda en llegar, x, y, porte]
  const RELOJ=[[0,8*60,1],[196,12*60,38],[450,16*60,18],[825,18*60,18],[975,19*60,18],[1050,19*60+30,14],[1200,20*60+15,16],[1350,21*60,16],];
  function reloj(g,f){
    if(f<10||f>=DOCE)return;let k=0;while(RELOJ[k+1]&&f>=RELOJ[k+1][0])k++;const [f0,h1,dur]=RELOJ[k],h0=k?RELOJ[k-1][1]:h1,d=f-f0,u=dur<2?1:paso(d,0,dur),m=Math.floor(mez(h0,h1,1-Math.pow(1-u,2.4))+1e-6)%1440,dia=h1>=1440?18:17,tx=String(Math.floor(m/60)).padStart(2,'0')+':'+String(m%60).padStart(2,'0');
    const [X,Y,P]=f>=975&&f<1050?[1000,478,.92]:[290,478,.92],entra=f<30?resorteJS(f-10):1,sal=1-Math.pow(paso(f,1455,1471),1.8),gol=1+.07*(u>=1?golpe(d,dur,.4,.7):0);
    g.save();g.translate(X,Y+(1-entra)*110+(1-sal)*150);g.scale(P*gol,P*gol);g.transform(1,0,-.16,1,0,0);
    g.fillStyle='rgba(18,6,14,.5)';g.fillRect(-93,-25,200,62);
    // la fecha, en una lengüeta
    g.fillStyle='#160a08';g.fillRect(-100,-72,134,46);g.fillStyle=dia===18?'#FFC24A':'#D0261B';g.fillRect(-94,-66,122,40);g.fillStyle=dia===18?'#160a08':'#FFF0D2';g.font='800 37px Barlow18,sans-serif';g.textBaseline='middle';g.textAlign='center';g.fillText(dia+' SEPT',-33,-44);
    g.fillStyle='#160a08';g.fillRect(-100,-32,200,62);g.fillStyle='#FFF0D2';g.fillRect(-94,-26,188,50);g.beginPath();g.rect(-94,-26,188,50);g.clip();g.fillStyle='#160a08';g.font='800 56px Barlow18,sans-serif';
    for(let i=0;i<5;i++){const x=[-60,-31,-3,26,55][i],vue=u<1&&i!==2?((f*.37+i*.3)%1-.5)*12*(1-u):0;g.fillText(tx[i],x+4,2+vue);}g.restore();
  }
  const resorteJS=t=>t<=0?0:1-Math.exp(-t*.26)*Math.cos(t*.42);
  function noticias11(g,f){
    if(f>=1050&&f<1150)cafe11(g,f-1050);else if(f>=1200&&f<1300)prensa11(g,f-1200);else if(f>=1350&&f<1450)micro11(g,f-1350);else{alameda11(g,f);return;}
    const K=[[1050,[.55,.4,.22,.1]],[1200,[1,.9,.7,.8,.45,.25,.12]],[1350,[.8,.6,.35,.15]],[1441,[.25,.1,.4,.2,.65,.85,1,1.1,1.2]]];for(const [a,L] of K)if(f>=a&&f<a+L.length)interfiere11(g,f,L[f-a]);
  }
