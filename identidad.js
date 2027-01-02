// Hojas de paso del selector (B179). La tabla la escribe herramientas/saludos/hornear.py.
const PASOS={"alto":440,"cols":8,"t":[0,20,40,60,80,100,120,140,160,180,200,220,240,260,280,300,320,340,360,380,400,420,440,460,480,500,520,540,560,580,600,630,660,685,710,770,830,890,950,1010],"figura":{"abuela":[70,296],"pedrito":[42,356],"soajane":[68,303],"eltono":[65,310],"falzate":[73,294],"elboris":[65,310],"lamami":[63,314],"fiera":[73,295],"lamon":[40,360],"papito":[75,291],"tatan":[29,382],"tiaevelyn":[89,262]}};
// Firma visual y sonora. Un único reloj para la postura seleccionada.
const Firma=(()=>{
  let timer,version=0,desfase=null,campo=null;
  function stop(){
    ++version;desfase=campo=null;
    cancelAnimationFrame(timer);
    $('guardia').hidden=true;
    $('p1Sprite').style.opacity='';
  }
  async function guard(id){
    stop();
    const rig={
      falzate:[.34,.285,.77,.26,.85,.92],
      pedrito:[.38,.26,.66,.21,1,1],
      lamon:[.42,.29,.69,.25,1.2,1.4],
      eltono:[.37,.30,.74,.28,.8,1.1],
      lamami:[.33,.30,.76,.27,.7,1],
      elboris:[.38,.28,.71,.22,.9,1.1],
      tatan:[.41,.35,.74,.30,.8,1],
      tiaevelyn:[.23,.29,.67,.22,.7,1],
      soajane:[.43,.33,.64,.18,.9,1.1],
      papito:[.27,.19,.80,.22,.8,1],
      abuela:[.28,.26,.70,.31,.8,1],
      fiera:[.43,.32,.64,.19,1,1.2]
    }[id];
    if(!rig||REDUCE)return;
    const img=$('p1Sprite'), cv=$('guardia'),v=version;
    try{await img.decode();}catch{return;}
    if(v!==version)return;
    const [lx,ly,rx,ry,lean,bend]=rig;
    // Medidas en un lienzo de 360 px. Las manos tienen poco recorrido propio:
    // la mayor parte de su desplazamiento procede del hombro y la cadera.
    const h=cv.height=360,w=cv.width=Math.round(h*img.naturalWidth/img.naturalHeight);
    const g=cv.getContext('2d',{willReadFrequently:true});
    g.drawImage(img,0,0,w,h);
    const frame=g.getImageData(0,0,w,h), dst=frame.data;
    const src=new Uint8ClampedArray(dst), stride=w*4;
    const lock=Math.floor(h*.85), masks=new Float32Array(lock*w*2);
    const smooth=z=>z<=0?0:z>=1?1:z*z*(3-2*z);
    const rows=[];
    for(let y=0;y<lock;y++){
      const v=y/h;
      // El pie queda fijo. La rodilla acompaña a la pierna que recibe el peso.
      rows.push([1-smooth((v-.50)/.35),1-smooth((v-.26)/.27),
        smooth((v-.53)/.16)*(1-smooth((v-.69)/.16))]);
      for(let x=0;x<w;x++){
        const k=(y*w+x)*2;
        const hand=(cx,cy)=>Math.exp(-((x/w-cx)**2/.008+(v-cy)**2/.006))*
          smooth((v-.09)/.07)*(1-smooth((v-.38)/.12));
        masks[k]=hand(lx,ly);masks[k+1]=hand(rx,ry);
      }
    }
    // Interpolar con alfa premultiplicada evita el escalón de un píxel
    // y los bordes oscuros entre tinta y fondo transparente.
    function sample(k,x,y){
      if(x<0||x>=w-1||y<0){dst[k+3]=0;return;}
      const i=x|0,j=y|0,u=x-i,q=y-j;
      const a=(j*w+i)*4,b=a+stride;
      const aa=(1-u)*(1-q)*src[a+3],ab=u*(1-q)*src[a+7];
      const ba=(1-u)*q*src[b+3],bb=u*q*src[b+7];
      const alpha=aa+ab+ba+bb;
      dst[k+3]=alpha;
      if(alpha<.5)return;
      for(let n=0;n<3;n++)dst[k+n]=(src[a+n]*aa+src[a+4+n]*ab+src[b+n]*ba+src[b+4+n]*bb)/alpha;
    }
    const cycle=1920/(.88+.12*bend);
    const turn=2*Math.PI/cycle;
    // Apoyos redondeados, con una breve permanencia en cada extremo.
    function support(ms){
      const s=Math.sin(ms*turn);
      return s*(1.34-.34*s*s);
    }
    let last=null,t=0;
    function pose(now){
      if(v!==version)return;
      timer=requestAnimationFrame(pose);
      if(document.hidden){last=null;return;}
      if(last!==null){
        const dt=now-last;
        if(dt<12)return;
        // Ni volver de otra aplicación ni un cuadro lento adelantan una finta.
        if(dt<200)t+=Math.min(dt,42);
      }
      last=now;
      const entry=smooth(t/240);
      const breath=Math.sin(t*2*Math.PI/3100);
      const weight=support(t),chest=support(t-65),gloves=support(t-125);
      const hips=weight*4.3*lean;
      const shoulders=chest*5.1*lean+1.1*Math.sin(t*.0023);
      // El centro baja al cargar una pierna, no en medio del paso.
      const load=weight*weight;
      const dip=2.4*bend*load;
      const beat=Math.sin((t-105)*turn*2);
      const feint=Math.pow(Math.max(0,Math.sin(t*turn-.35+.23*breath)),8);
      const backX=(gloves-chest)*2-.8*beat, frontX=(gloves-chest)*2+feint*4;
      const backY=beat*1.4, frontY=-feint*1.9-.9*beat;
      // Cuanto se corre cada punto en este cuadro. El saludo lo vuelve a pedir
      // para partir exactamente desde la postura que se esta viendo.
      const corre=fn=>{
        for(let y=0;y<lock;y++){
          const [leg,upper,knee]=rows[y];
          const dx=(hips*leg+(shoulders-hips)*upper)*entry;
          const dy=((dip+1.05)*leg+upper*(1.15+.95*breath))*entry;
          const flex=knee*load*1.65*bend*entry;
          for(let x=0,k=y*w;x<w;x++,k++){
            const l=masks[2*k],r=masks[2*k+1];
            const side=x<w/2?-1:1;
            const kneeX=flex*(side+.65*weight);
            fn(k,x,y,dx+kneeX+entry*(l*backX+r*frontX),dy+entry*(l*backY+r*frontY));
          }
        }
      };
      corre((k,x,y,u,v)=>sample(4*k,x-u,y-v));
      campo=()=>{
        const d=new Float32Array(w*lock*2);
        corre((k,x,y,u,v)=>{d[2*k]=u;d[2*k+1]=v;});
        return {w,h,lock,d};
      };
      g.putImageData(frame,0,0,0,0,w,lock);
      // El saludo debe recoger el desplazamiento de este cuadro, no el
      // de la ilustración en reposo. Pasar del alto 360 al espacio de 160.
      desfase=[shoulders*entry*160/h,(dip+2.2+.95*breath)*entry*160/h];
      cv.hidden=false;img.style.opacity=0;
    }
    timer=requestAnimationFrame(pose);
  }
  function sound(event){
    if(!A.on||!A.live())return;
    const ctx=A.ctx, end=event==='win'||event==='loss';
    const notes=event==='win'?[62,69,65,64,74]:event==='loss'?[65,64,57,50]:
      event==='wave'?[50,57]:event==='last'?[50,57,65,64]:[74,81,77,76];
    notes.forEach((n,i)=>{
      const t=ctx.currentTime+i*(end?.135:.067), osc=ctx.createOscillator(),g=ctx.createGain();
      osc.type='triangle';osc.frequency.value=440*2**((n-69)/12);
      g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(end?.15:.075,t+.008);
      g.gain.exponentialRampToValueAtTime(.0001,t+(end?.85:.32));
      osc.connect(g).connect(A.master);osc.start(t);osc.stop(t+1);
    });
  }
  function cut(event){
    sound(event);
    if(REDUCE)return;
    const band=$('cinta');
    band.getAnimations().forEach(a=>a.cancel());
    band.animate([{transform:'translateX(-110%) skew(-23deg)'},{transform:'translateX(520%) skew(-23deg)'}],{duration:380,easing:'ease-in-out'});
  }
  // Coordenadas en cuadro de 160, origen superior izquierdo. Cada articulación
  // marca x,y iniciales y finales. Orden visual, independiente de la lateralidad.
  // Cabeza, dos manos, dos codos. La segunda pareja de botas solo cambia en Abuela.
  const gestos={
    abuela:[[83,16,72,17],[56,43,93,51],[100,48,102,76],[51,57,69,63],[110,59,114,57],[38,151,24,151],[121,152,128,152]],
    elboris:[[81,18,79,18],[66,47,66,47],[105,37,83,31],[47,63,47,63],[115,59,106,58]],
    eltono:[[77,17,75,16],[65,48,63,47],[107,45,94,77],[45,64,49,65],[117,65,112,59]],
    falzate:[[79,19,78,20],[62,46,70,48],[111,43,117,70],[45,65,46,62],[120,62,101,69]],
    fiera:[[78,18,74,18],[71,51,72,51],[96,33,102,30],[55,58,55,58],[105,52,103,53]],
    lamami:[[79,18,78,18],[61,48,61,48],[110,46,103,23],[43,60,43,60],[116,60,110,51]],
    lamon:[[81,17,81,17],[67,46,67,46],[102,37,105,30],[52,60,52,60],[108,55,105,56]],
    papito:[[67,16,67,16],[53,37,53,37],[115,39,117,39],[39,53,39,53],[89,50,90,50]],
    pedrito:[[79,18,79,19],[60,42,77,39],[100,35,83,39],[43,52,55,50],[110,52,101,50]],
    soajane:[[75,17,76,17],[72,54,51,92],[94,33,99,6],[48,61,52,63],[104,51,102,30]],
    tatan:[[81,30,81,30],[66,55,66,55],[112,50,110,46],[47,71,47,71],[119,69,119,69]],
    tiaevelyn:[[70,16,70,16],[54,47,82,48],[95,39,94,36],[44,59,57,53],[102,58,100,59]]
  };
  // Duración hasta el asentamiento, anticipación, mano que lidera,
  // arco horizontal del codo, inclinación del torso y acento de muñeca.
  const actuaciones={
    abuela:    [710, 90,1,-6, 2,3], // abrir paso al abanico
    elboris:   [620, 70,2, 2,-1,1], // acomodar los lentes
    eltono:    [675,125,1,-5, 3,4], // recoger el puño y cuadrar los hombros
    falzate:   [690,105,2, 4,-3,2], // escuchar antes de ofrecer la palma
    fiera:     [510, 75,2, 4, 2,3], // desafío corto
    lamami:    [630, 75,2, 5, 1,2], // saludo abierto
    lamon:     [525, 85,2, 4, 3,2], // marcar el compás
    papito:    [565, 90,2, 3, 3,3], // presentar la oferta
    pedrito:   [685, 75,0, 2, 0,0], // palmas simétricas y reverencia
    soajane:   [710,115,2, 4,-2,3], // cargar y levantar
    tatan:     [500, 65,2, 3, 2,2], // marcar el pulgar
    tiaevelyn: [705, 95,1,-4, 2,2]  // ajustar la manga
  };
  function enlace(id,fin){
    const cv=$('pasoSaludo'),g=cv.getContext('2d',{willReadFrequently:true});
    const n=cv.width=cv.height=320, live=$('guardia');
    const inicio=live.hidden?$('p1Sprite'):live;
    if(!g||!gestos[id]||!inicio.width||(live.hidden&&!inicio.naturalWidth))return null;
    function toma(img){
      const w=Math.round(n*(img.naturalWidth||img.width)/(img.naturalHeight||img.height));
      g.clearRect(0,0,n,n);g.drawImage(img,(n-w)/2,0,w,n);
      return g.getImageData(0,0,n,n);
    }
    const destino=toma(fin),origen=toma(inicio),frame=g.createImageData(n,n);
    const partes=gestos[id].map(([x,y,u,v])=>desfase&&y<75?
      [x+desfase[0],y+desfase[1],u,v]:[x,y,u,v]);
    // El centro del antebrazo sigue el arco de la muñeca con menos amplitud.
    const brazos=[1,2].map(i=>partes[i].map((v,k)=>.53*v+.47*partes[i+2][k]));
    // Acompañar el borde del abanico y el extremo de la bufanda.
    const detalle=id==='abuela'?[[52,23,92,32],[41,31,78,44],[39,100,30,102]]:
      id==='pedrito'?[[58,81,65,83],[98,82,92,82]]:[];
    const anclas=[...partes,...brazos,...detalle,[80,82,80,82],[80,120,80,120],[78,60,78,60]];
    const ease=v=>v<=0?0:v>=1?1:v*v*(3-2*v);
    const [ms,prev,mano,arco,giro,acento]=actuaciones[id];
    // El pulgar y la oferta son microgestos. No desplazar el hombro
    // como si hicieran un saludo de brazo completo.
    const escala={papito:.17,tatan:.22,fiera:.43,lamon:.47,elboris:.55}[id]||.75;
    const paso=5,m=1+n/paso,grid=new Float32Array(m*m*4);
    // Velocidad estable entre el impulso y el frenado. Evita concentrar
    // el giro y todo el recorrido de la mano en el mismo par de cuadros.
    function viaje(v){
      const u=Math.min(1,Math.max(0,v)),r=.18;
      if(u<r)return u*u/(2*r*(1-r));
      if(u>1-r)return 1-(1-u)**2/(2*r*(1-r));
      return (u-r/2)/(1-r);
    }
    function malla(t){
      const fase=ease(t/ms), carga=Math.sin(Math.PI*ease(t/(prev*2)));
      const remate=Math.sin(Math.PI*ease((t-ms*.67)/(ms*.33)));
      const puntos=anclas.map(([x,y,u,v],i)=>{
        const brazo=i>=1&&i<=4, lider=!mano||(i-1)%2===mano-1;
        const espera=brazo?prev+(lider?0:52)-(i>2?35:0):0;
        const p=viaje((t-espera)/(ms*.98-espera));
        const vuelo=Math.sin(Math.PI*p);
        let X=x+(u-x)*p,Y=y+(v-y)*p;
        if(i===0){
          X+=escala*giro*Math.sin(Math.PI*fase);
          Y+=escala*(2*carga+(id==="pedrito"?4:1)*remate);
        }else if(brazo){
          X+=escala*vuelo*(lider?arco:-arco)*(i>2?1:.52);
          Y+=escala*(carga*(lider?3:1)-vuelo*2);
          if(i<3&&lider)Y-=escala*remate*acento*(id==='soajane'?.22:1);
        }
        return [2*X,2*Y,2*(x-X),2*(y-Y),2*(u-X),2*(v-Y)];
      });
      // La muñeca gira respecto al codo. Mantener la longitud proyectada
      // del antebrazo durante el arco y repartir el giro en dos apoyos.
      for(let i=1;i<=2;i++){
        const h=puntos[i],c=puntos[i+2],a=partes[i],b=partes[i+2];
        const p=viaje((t-prev)/(ms*.98-prev));
        const radio=k=>Math.hypot(a[k]-b[k],a[k+1]-b[k+1]);
        const d=Math.hypot(h[0]-c[0],h[1]-c[1])||1;
        const ratio=(2*(radio(0)*(1-p)+radio(2)*p)/d-1)*.65*Math.sin(p*Math.PI);
        for(let k=0;k<2;k++){
          const delta=(h[k]-c[k])*ratio;
          h[k]+=delta;h[k+2]-=delta;h[k+4]-=delta;
        }
        puntos[partes.length+i-1]=h.map((v,k)=>.53*v+.47*c[k]);
      }
      for(let y=0,j=0;y<=n;y+=paso)for(let x=0;x<=n;x+=paso,j+=4){
        let a=0,b=0,c=0,d=0,s=.00000004;
        for(const p of puntos){
          const r=(x-p[0])**2+(y-p[1])**2+165,w=1/(r*r);
          s+=w;a+=w*p[2];b+=w*p[3];c+=w*p[4];d+=w*p[5];
        }
        // El cráneo se mueve como una pieza rígida aunque la mano, los
        // lentes o el abanico crucen la cara. Soltar solo fuera del contorno.
        const cabeza=puntos[0];
        const radio=Math.hypot((x-cabeza[0])/29,(y-cabeza[1])/32);
        const libre=ease((radio-.80)/.55);
        grid[j]=a/s*libre+cabeza[2]*(1-libre);
        grid[j+1]=b/s*libre+cabeza[3]*(1-libre);
        grid[j+2]=c/s*libre+cabeza[4]*(1-libre);
        grid[j+3]=d/s*libre+cabeza[5]*(1-libre);
      }
    }
    // Cuatro muestras por texel, con alfa premultiplicada. No redondear
    // las coordenadas de las manos a píxeles enteros durante el recorrido.
    function leer(src,x,y,v){
      if(x<0||x>=n-1||y<0||y>=n-1){v.fill(0);return;}
      const a=4*((y|0)*n+(x|0)),b=a+n*4,u=x-(x|0),r=y-(y|0);
      const p=src[a+3]*(1-u)*(1-r),q=src[a+7]*u*(1-r);
      const l=src[b+3]*(1-u)*r,h=src[b+7]*u*r;
      v[3]=p+q+l+h;
      for(let i=0;i<3;i++)v[i]=src[a+i]*p+src[a+4+i]*q+src[b+i]*l+src[b+4+i]*h;
    }
    // Un único dibujo por muestra. Nunca sumar tintas de dos poses.
    // Cambios de cel separados en el tiempo para cabeza, manos y ropa.
    const tinta=new Float32Array(4),cambio=new Float32Array(n*n);
    for(let y=0;y<n;y++)for(let x=0;x<n;x++){
      const X=x/2,Y=y/2;
      // El giro sale de la mirada, el gesto se propaga del codo a la
      // muñeca y la ropa se asienta al final. Cada muestra conserva su tinta.
      const centro=partes[0][0],altura=partes[0][1];
      const frente=Math.hypot((X-centro)*1.08,Y-altura);
      const lado=X<78?1:2;
      const codo=partes[lado+2];
      const recorrido=Math.hypot(X-codo[0],Y-codo[1]);
      const giroCara=.22+.008*(centro+16-X)+.002*(Y-altura);
      const gesto=.305+(mano&&mano!==lado?.08:0)+.006*recorrido+.001*Y;
      const apoyo=.57+(Y-82)*.003+.0009*Math.abs(X-80);
      const torso=gesto+(apoyo-gesto)*ease((Y-69)/28);
      const turno=giroCara+(torso-giroCara)*ease((frente-12)/11);
      cambio[y*n+x]=ms*Math.min(.96,Math.max(.10,.48+(turno-.50)*1.41));
    }
    function pintar(t){
      if(t>=ms){g.putImageData(destino,0,0);return;}
      malla(t);
      const a=origen.data,b=destino.data,out=frame.data;
      const fila=new Float32Array(m*4);
      for(let y=0,k=0;y<n;y++){
        const row=Math.floor(y/paso)*m*4,f=y%paso/paso;
        for(let i=0;i<fila.length;i++)fila[i]=grid[row+i]*(1-f)+grid[row+i+4*m]*f;
        for(let x=0;x<n;x++,k+=4){
          const l=Math.floor(x/paso)*4,h=x%paso/paso;
          const ax=x+fila[l]*(1-h)+fila[l+4]*h,ay=y+fila[l+1]*(1-h)+fila[l+5]*h;
          const bx=x+fila[l+2]*(1-h)+fila[l+6]*h,by=y+fila[l+3]*(1-h)+fila[l+7]*h;
          const final=t>=cambio[k/4];
          leer(final?b:a,final?bx:ax,final?by:ay,tinta);
          out[k+3]=tinta[3];
          if(tinta[3]<.5)continue;
          for(let c=0;c<3;c++)out[k+c]=tinta[c]/tinta[3];
        }
      }
      g.putImageData(frame,0,0);
    }
    let raf,last=performance.now(),t=0,activo=true;
    // Contar tiempo visible, no fotogramas. Si el navegador entrega 8 fps,
    // el gesto debe acabar igualmente antes de que el selector salga.
    function reanudar(){last=performance.now();}
    document.addEventListener('visibilitychange',reanudar);
    function tick(now){
      if(!activo)return;
      if(!document.hidden){
        t+=Math.max(0,now-last);
        pintar(t);
      }
      last=now;
      if(t<ms)raf=requestAnimationFrame(tick);
    }
    cv.hidden=false;fin.style.opacity='0';
    raf=requestAnimationFrame(tick);
    return ()=>{activo=false;cancelAnimationFrame(raf);
      document.removeEventListener('visibilitychange',reanudar);cv.hidden=true;fin.style.opacity='';};
  }
  // B179 · Saludo dibujado cuadro a cuadro. Cada cuadro de la hoja es una figura
  // entera: no se funden ni se mezclan dos. Devuelve null si la hoja no llego.
  function pasos(id,fin,hoja){
    const f=PASOS.figura?.[id];
    if(!f||!hoja?.width)return null;
    const cv=$('pasoSaludo'),figura=$('p1Sprite'),n=PASOS.alto,[x0,w]=f,tt=PASOS.t,cols=PASOS.cols;
    const g=cv.getContext('2d',{willReadFrequently:true});
    if(!g)return null;
    cv.width=cv.height=n;
    // La guardia visible no esta en reposo: respira y se balancea. Ese resto
    // se suelta en los primeros 200 ms en vez de desaparecer de un cuadro a otro.
    const SUELTA=200,resto=campo&&campo();
    let tmp,tg;
    if(resto){tmp=document.createElement('canvas');tmp.width=tmp.height=resto.h;tg=tmp.getContext('2d',{willReadFrequently:true});}
    const pon=(c,k,lado)=>{
      const e=lado/n;
      c.clearRect(0,0,lado,lado);
      // El primer cuadro sale del mismo retrato que pinta la guardia, no de su copia en la hoja.
      if(!k&&figura.naturalWidth){
        const a=Math.round(lado*figura.naturalWidth/figura.naturalHeight);
        c.drawImage(figura,(lado-a)/2|0,0,a,lado);return;
      }
      c.drawImage(hoja,k%cols*w,Math.floor(k/cols)*n,w,n,x0*e,0,w*e,lado);
    };
    function balanceo(k,fuerza){
      const {w:a,h,lock,d}=resto,x1=(h-a)/2|0;
      pon(tg,k,h);
      const de=tg.getImageData(0,0,h,lock+2),src=de.data,out=tg.createImageData(h,lock),dst=out.data;
      for(let y=0;y<lock;y++)for(let x=0;x<h;x++){
        // fuera del ancho de la guardia manda el borde mas cercano
        const q=(y*a+Math.min(a-1,Math.max(0,x-x1)))*2;
        const X=x-d[q]*fuerza,Y=y-d[q+1]*fuerza,i=Math.floor(X),j=Math.floor(Y);
        if(i<0||i>=h-1||j<0)continue;
        const u=X-i,v=Y-j,m=(j*h+i)*4,b=m+h*4;
        const p=(1-u)*(1-v)*src[m+3],r=u*(1-v)*src[m+7],s=(1-u)*v*src[b+3],t=u*v*src[b+7];
        const al=p+r+s+t;
        if(al<.5)continue;
        const o=(y*h+x)*4;dst[o+3]=al;
        for(let c=0;c<3;c++)dst[o+c]=(src[m+c]*p+src[m+4+c]*r+src[b+c]*s+src[b+4+c]*t)/al;
      }
      tg.putImageData(out,0,0);
      g.clearRect(0,0,n,n);g.drawImage(tmp,0,0,n,n);
    }
    // El reloj parte con el primer cuadro: preparar la hoja no se come el comienzo del gesto.
    let raf,last,t=0,activo=true,puesto=-1;
    function pintar(){
      let k=0;
      // Medio milisegundo de holgura: sumar decimales dejaba 459,9999 y el dibujo siguiente saltaba de a dos.
      while(k<tt.length-1&&tt[k+1]<=t+.5)k++;
      const queda=resto?Math.max(0,1-t/SUELTA):0;
      if(queda>.02)balanceo(k,queda*queda*(3-2*queda));
      else if(k!==puesto||queda>0){pon(g,k,n);puesto=queda>0?-1:k;}
    }
    const reanudar=()=>{last=null;};
    document.addEventListener('visibilitychange',reanudar);
    function tick(now){
      if(!activo)return;
      if(!document.hidden){
        if(last!==null)t+=Math.max(0,now-last);
        pintar();
      }
      last=now;
      if(t<tt[tt.length-1])raf=requestAnimationFrame(tick);
    }
    pintar();
    last=performance.now();
    cv.hidden=false;fin.style.opacity='0';
    raf=requestAnimationFrame(tick);
    return ()=>{activo=false;cancelAnimationFrame(raf);
      document.removeEventListener('visibilitychange',reanudar);cv.hidden=true;fin.style.opacity='';};
  }
  return {stop,guard,cut,sound,enlace,pasos};
})();

// El reto local es 0. Solo los cierres reales de campaña pueden enviar 1–4.
const Postal=(()=>{
  const stages=['Santiago','Alameda','Metro','Parque O’Higgins','Gran Fonda Gran'];
  const badges=['Santiago resiste','Rumbo al Metro','Última parada','La ramada resiste','Santiago resiste'];
  // El reconocimiento de la Alameda va en primera persona: es lo que se comparte.
  const logro=d=>!d.win?'Volveré por más':d.stage===1?'Sobreviví a la Alameda':badges[d.stage];
  let data,version=0,url,file,busy=false;
  function clear(){
    ++version;
    $('tarjeta').height=1;              // 1080 x 1920 son 8 MB: solo mientras se mira
    if(url)URL.revokeObjectURL(url);
    url=file=null;
    $('bajar').removeAttribute('href');
    $('bajar').hidden=$('enviar').hidden=true;
  }
  async function asset(name){
    const img=new Image();img.src='assets/'+name+'.webp';await img.decode();return img;
  }
  async function paint(story){
    clear();
    const v=version,{stage,hero,score,kills,combo,seconds,assist,win,vuelto}=data;
    const cv=$('tarjeta'),h=cv.height=story?1920:1350,g=cv.getContext('2d');
    for(const id of ['historia','post'])$(id).setAttribute('aria-pressed',String((id==='historia')===story));
    $('estadoLogro').textContent='Preparando imagen…';
    try{
      const [logo,heroArt,bg]=await Promise.all([asset('logo'),asset('p-'+hero.id),asset(stage===1?'alameda-oriente-02':'sel-bg'),document.fonts.load('52px Bungee')]);
      if(v!==version)return;
      const w=h*bg.width/bg.height;
      if(stage===1)g.drawImage(bg,420,837,414,414,(1080-w)/2,0,w,h);
      else g.drawImage(bg,(1080-w)/2,0,w,h);
      const shade=g.createLinearGradient(0,0,0,h);
      for(const [y,c] of [[0,'#100c23'],[.4,'#100c2325'],[.68,'#100c23eb'],[1,'#100c23']])shade.addColorStop(y,c);
      g.fillStyle=shade;g.fillRect(0,0,1080,h);
      const lime='#bdff41',gold='#ffcf61',ink='#110e21',bone='#fff6db';
      const label=(msg,y,size,color=bone)=>{
        g.font=size+'px Bungee, sans-serif';g.textAlign='center';g.fillStyle=color;
        g.lineWidth=11;g.lineJoin='round';g.strokeStyle=ink;
        g.strokeText(msg,540,y,920);g.fillText(msg,540,y,920);
      };
      const top=story?188:44,base=story?1100:766;
      const sw=story?450:340;
      g.drawImage(logo,540-sw/2,top,sw,sw*logo.height/logo.width);
      const sh=base-top-sw*.58-10,hw=sh*heroArt.width/heroArt.height;
      g.save();g.shadowColor=hero.color;g.shadowBlur=40;
      g.drawImage(heroArt,540-hw/2,base-sh,hw,sh);g.restore();
      g.save();g.translate(540,base);g.rotate(-.045);
      g.fillStyle=hero.color;g.fillRect(-600,-47,1200,94);
      g.fillStyle=ink;g.fillRect(-600,-39,1200,78);g.restore();
      label(hero.nom+'   /   '+stages[stage],base+14,43);
      label(logro(data),base+133,74,win?lime:gold);
      label(String(score).padStart(7,'0'),base+285,149);
      label('PUNTOS   /   '+(assist?'ASISTIDO':'NORMAL'),base+346,41,gold);
      label(kills+' Z   •   RACHA '+combo+'   •   '+seconds+' S',base+420,46);
      if(win&&vuelto)label('Hasta el vuelto sobrevivió',base+468,38,gold);
      label('¿ME SUPERAS?    /    18Z    ×    NEURALIA',base+518,34,lime);
      label('18-z.vercel.app',base+560,28);
      const blob=await new Promise(resolve=>cv.toBlob(resolve,'image/png'));
      if(v!==version)return;
      if(!blob)throw Error();
      const name='18Z-'+hero.id+'-'+stage+'-'+score+'-'+h+'.png';
      url=URL.createObjectURL(blob);$('bajar').href=url;$('bajar').download=name;$('bajar').hidden=false;
      if(window.File&&navigator.share&&navigator.canShare){
        file=new File([blob],name,{type:'image/png'});
        $('enviar').hidden=!navigator.canShare({files:[file]});
      }
      $('estadoLogro').textContent=story?'Historia · Instagram, WhatsApp o TikTok':'Publicación · Instagram o Facebook';
    }catch{
      if(v===version)$('estadoLogro').textContent=url?'Usa la descarga PNG.':'No se pudo crear la postal. Vuelve a elegir el formato.';
    }
  }
  function open(result){
    const box=$('postal');
    if(box.open)return;      // C07: un segundo toque no vuelve a abrir (showModal lanzaria)
    data=result;
    $('resumenLogro').textContent=(data.win?(data.stage===1?logro(data)+' · ':'')+badges[data.stage]+(data.vuelto?' · Hasta el vuelto sobrevivió':''):'Nuevo intento')+' · '+data.hero.nom+' · '+data.score+' pts';
    box.onclose=clear;
    $('cerrarPostal').onclick=()=>box.close();
    $('historia').onclick=()=>paint(true);
    $('post').onclick=()=>paint(false);
    box.onclick=e=>{if(e.target.closest('button,a'))A.pick();};
    $('enviar').onclick=async()=>{
      if(busy||!file)return;
      busy=true;
      const v=version;
      try{await navigator.share({files:[file]});}
      catch(e){if(v===version&&e.name!=='AbortError')$('estadoLogro').textContent='Descarga el PNG y súbelo desde tu galería.';}
      finally{busy=false;}
    };
    box.showModal();paint(true);
  }
  return {open};
})();
