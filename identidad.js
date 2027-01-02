// Firma visual y sonora. Un único reloj para la postura seleccionada.
const Firma=(()=>{
  let timer,version=0;
  function stop(){
    ++version;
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
      for(let y=0;y<lock;y++){
        const [leg,upper,knee]=rows[y];
        const dx=(hips*leg+(shoulders-hips)*upper)*entry;
        const dy=((dip+1.05)*leg+upper*(1.15+.95*breath))*entry;
        const flex=knee*load*1.65*bend*entry;
        for(let x=0,k=y*w*4;x<w;x++,k+=4){
          const l=masks[k/2],r=masks[k/2+1];
          const side=x<w/2?-1:1;
          const kneeX=flex*(side+.65*weight);
          sample(k,x-dx-kneeX-entry*(l*backX+r*frontX),y-dy-entry*(l*backY+r*frontY));
        }
      }
      g.putImageData(frame,0,0,0,0,w,lock);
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
