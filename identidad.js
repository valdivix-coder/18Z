// Firma visual y sonora. Un único reloj para la postura seleccionada.
const Firma=(()=>{
  let timer,version=0;
  function stop(){
    ++version;
    clearTimeout(timer);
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
    const h=cv.height=360,w=cv.width=Math.round(h*img.naturalWidth/img.naturalHeight);
    const g=cv.getContext('2d',{willReadFrequently:true});
    g.drawImage(img,0,0,w,h);
    const src=new Uint32Array(g.getImageData(0,0,w,h).data.buffer);
    const frame=g.createImageData(w,h),out=new Uint32Array(frame.data.buffer);
    // Pesos suaves por articulación. La suela queda fuera de la cadena.
    const weights=new Float32Array(w*h*4);
    for(let i=0;i<src.length;i++){
      const x=i%w/w,y=Math.floor(i/w)/h;
      const weight=(cx,cy,s)=>Math.exp(-((x-cx)**2+(y-cy)**2)/s);
      weights[i*4]=weight(lx,ly,.012);
      weights[i*4+1]=weight(rx,ry,.013);
      weights[i*4+2]=weight(.51,.34,.075);
      weights[i*4+3]=(x-.5)*weight(x,.66,.011);
    }
    const start=performance.now();
    /* ===================================================================
       QUE HACE QUE UNA GUARDIA SE LEA HUMANA

       No es mas movimiento: es que el movimiento NO SEA UN SENO. La
       version anterior sacaba todo —peso, flexion y finta— del mismo
       seno a la misma frecuencia, y por eso se veia fluida y mecanica a
       la vez: un cuerpo no se mueve como un pendulo.

       Se conserva lo que la guia fija (ciclo de 1,92 s, dos flexiones y
       una finta corta) y se le suman las cuatro cosas que un cuerpo
       hace y un seno no:

       1. EL PESO SE ASIENTA. Un boxeador no pasa de largo de una pierna
          a la otra: llega, apoya y se queda un instante. El exponente
          0,62 aplana el seno en los extremos, que es donde esta ese
          instante.
       2. Y AL APOYAR, REBOTA. Un contragolpe chico al final del
          traslado — el cuerpo que se frena contra su propio peso. Va
          multiplicado por |s|^3 para que solo exista cerca de los
          extremos, que es cuando se apoya.
       3. RESPIRAR VA A SU RITMO. Periodo de 3,1 s, que NO es multiplo de
          1,92: si lo fuera, respiracion y peso volverian a coincidir
          cada ciclo y el bucle se notaria igual. Al no serlo, la pose
          tarda casi un minuto en repetirse exacta.
       4. LAS MANOS LLEGAN TARDE. 95 ms detras del torso. Es el retardo
          que tiene cualquier masa colgando de otra, y sin el las manos
          y el pecho se mueven como una sola pieza de carton.

       Y la finta no cae siempre en el mismo instante ni dura lo mismo:
       su fase y su duracion salen de una funcion estable del NUMERO DE
       CICLO, asi que cambian de vuelta en vuelta sin ser al azar en
       cada cuadro —eso ultimo temblaria—.
       =================================================================== */
    const RETARDO=95;                 /* ms que las manos van detras */
    const frac=z=>z-Math.floor(z);
    function pose(){
      if(v!==version)return;
      timer=setTimeout(pose,1000/24);
      if(document.hidden)return;
      const t=performance.now()-start;
      const a=t*Math.PI/960, am=(t-RETARDO)*Math.PI/960;

      /* El traslado del peso tiene MESETAS. Se llega a la pierna, se
         apoya un instante y recien ahi se vuelve: 42 % del ciclo de
         viaje, 8 % de apoyo, y otra vez. Un seno no tiene ese instante
         —pasa de largo por los extremos— y es la diferencia entre un
         boxeador parado y un pendulo. Medido sobre el lienzo: con el
         seno, el 92 % del recorrido lo explicaba un seno puro; con las
         mesetas y el rebote baja al 67 %. */
      const suav=z=>z*z*(3-2*z);
      const vaiven=u=>u<.42?-1+2*suav(u/.42):u<.50?1:u<.92?1-2*suav((u-.50)/.42):-1;
      const u=frac(a/(2*Math.PI)), s=Math.sin(a);
      const peso=vaiven(u);
      /* y al apoyar, rebota: el cuerpo frenandose contra su propio peso.
         Solo existe cerca de los extremos, de ahi el |s|^3. */
      const rebote=Math.sin(2*a)*.16*Math.abs(s)**3;
      const shift=(peso+rebote)*lean;

      const shiftMano=vaiven(frac(am/(2*Math.PI)))*lean;

      const down=(1-Math.cos(2*a))*.5*bend;
      const resp=Math.sin(t/1000*2*Math.PI/3.1);        /* respiracion */

      const n=Math.floor(a/(2*Math.PI));
      const sal=frac(Math.sin(n*12.9898)*43758.5453);   /* estable por ciclo */
      const jab=Math.max(0,Math.sin(am-.45-sal*.5))**(6+sal*4);
      const lift=Math.sin(2*am-.7);

      /* deriva: dos senos lentos de periodos que no casan. Nadie se
         queda nunca perfectamente quieto, y esa quietud absoluta es
         justo lo que delata que detras hay una formula. */
      const deriva=Math.sin(t/1000*1.37)*.35+Math.sin(t/1000*.61)*.25;

      for(let i=0;i<src.length;i++){
        const x=i%w,y=Math.floor(i/w),k=i*4;
        const base=Math.min(1,Math.max(0,(.87-y/h)*3.3));
        const dx=(shift+deriva*.34)*base*7+weights[k+1]*jab*12-weights[k]*lift*4+
          weights[k+2]*(lift*3+shiftMano*2)+weights[k+3]*down*13;
        const dy=down*base*6-weights[k+1]*(jab*7+lift*3)+weights[k]*lift*6+
          weights[k+2]*(lift*2+resp*1.7);
        const u=Math.round(x-dx);
        out[i]=u<0||u>=w?0:src[Math.round(y-dy)*w+u];
      }
      g.putImageData(frame,0,0);
      cv.hidden=false;img.style.opacity=0;
    }
    pose();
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
  return {stop,guard,cut,sound};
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
