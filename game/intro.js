// 18Z · B170. La intro 09, 40,25 segundos: UNA película con su sonido adentro, que toca el propio teléfono. Fuente y exportador: arte/entregas/intro-09/.
//
// POR QUÉ ASÍ. De la B166 a la B168 eran seis tramos mudos que se pintaban en un lienzo, con el sonido aparte. Para que no se separaran, en CADA cuadro se corregía la velocidad del video, y si
// se atrasaba se lo hacía saltar. Chrome lo aguanta; en un iPhone cada corrección detiene el video, que se atrasa, que pide otra corrección. Se pegaba (iPhone 13, 31 dic).
// REGLA: a la película no se le toca la velocidad ni se la hace saltar mientras corre. Es ella la que lleva la hora; todo lo demás la sigue. Lo vigila test-intro.
//
// Y LA SEGUNDA: mientras corre, el teléfono hace una sola cosa. Parte cuando la película ya está ENTERA en la memoria (nunca bajando mientras corre: un iPhone no junta de antemano y se corta con
// cualquier baja de señal), sin nada dibujado encima (`enintro` en inicio.html), con el motor de sonido del juego dormido y sin bajar actualizaciones.
//
// Los 90 primeros cuadros son el amanecer que precede al bombo. La firma de Neuralia vive fuera.
const Intro=(()=>{
  const FPS=60,N=2415,DURA=1000*N/FPS,GOLPE=36.5,PELICULA='assets/intro/pelicula-07.mp4',PESO=7e6;      // GOLPE: el segundo en que cae el «18». Desde ahí el título ya está puesto y la portada toma el relevo quieta
  const lim=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),mez=(a,b,u)=>a+(b-a)*u,suave=u=>{u=lim(u);return u*u*(3-2*u);};
  // Si el teléfono no puede con la película, la misma historia va en láminas: [desde qué cuadro, archivo]. Se bajan solo en ese caso.
  const LAMINAS=[0,75,235,325,450,560,700,755,825,900,975,1060,1210,1360,1475,1500,1550,1600,1650,1700,1750,1800,1900,2030,2060,2100].map(f=>f===0?0:f+90).map(f=>[f,'assets/intro/l'+String(f).padStart(4,'0')+'-05.webp']);
  const archivos=()=>[PELICULA,...LAMINAS.map(q=>q[1])];
  /* ---------- el sonido ---------- */
  // MUSICA: la canción sola del menú entra mientras se va la de la película. El resto es para las láminas, que no traen sonido: la mezcla suelta (`efectos-03.mp3`) y la canción debajo.
  const MUSICA=[[0,0],[39.1,0],[40.1,.8]],SOLA=[[0,.8],[1,.9]],RELEVO=39;
  function nivel(K,t){if(t<=K[0][0])return K[0][1];for(let i=1;i<K.length;i++)if(t<K[i][0])return mez(K[i-1][1],K[i][1],(t-K[i-1][0])/(K[i][0]-K[i-1][0]));return K[K.length-1][1];}
  // `B`: {musica, efectos}, ya descomprimidos. Parte en el segundo `desde` de la intro, en el instante `t0` de `ac`. Devuelve la fuente y la ganancia de la canción, y cómo callar la mezcla.
  function suena(ac,salida,B,desde,t0){
    const K=B.efectos?MUSICA:SOLA,extra=[];let todo=null;const s=ac.createBufferSource(),g=ac.createGain();s.buffer=B.musica;s.loop=true;g.gain.value=nivel(K,desde);g.gain.setValueAtTime(nivel(K,desde),t0);for(const [t,v] of K)if(t>desde+.001)g.gain.linearRampToValueAtTime(v,t0+t-desde);
    s.connect(g);g.connect(salida);// La canción de menú no tiene el prólogo de 1,5 s. Si faltó la mezcla, suena desde el inicio.
    const pre=B.efectos?1.5:0;
    s.start(t0+Math.max(0,pre-desde),Math.max(0,desde-pre));
    const b=B.efectos;if(b&&desde<b.duration-.05){const q=ac.createBufferSource(),v=ac.createGain(),corre=b.duration>b.largo+.012?.025:0;q.buffer=b;q.connect(v);v.connect(salida);q.start(t0,desde+corre);extra.push([q,v]);todo=v;}      // `corre`: Safari deja al principio el relleno del MP3
    return {fuente:s,ganancia:g,mezcla:todo,calla(tau=.03){for(const [q,v] of extra)try{const h=ac.currentTime,n=v.gain.value;v.gain.cancelScheduledValues(h);v.gain.setValueAtTime(n,h);v.gain.setTargetAtTime(0,h,tau);q.stop(ac.currentTime+tau*6);}catch{}extra.length=0;}};
  }
  /* ---------- la película ---------- */
  let el=null,cine=null,datos=null,llega=null,espera0=null,enlace='',montada='',mudo=false,andando=false,termino=false,quieto=0,latido=0,avisado=0,relevado=false,porRed=false,visto=-1,desde=0,ancho=1280;
  const avisa=q=>el.dispatchEvent(new Event(q));
  // Se baja entera mientras se mira la firma. `bajado`: de 0 a 1, para mostrarlo a quien toca antes.
  let bajado=0,avance=0;const parte={};
  function trae(){
    if(datos)return Promise.resolve();
    if(!llega){
      const t0=avance=performance.now();bajado=0;
      llega=fetch(PELICULA).then(async r=>{
        if(!r.ok)throw new Error('intro '+r.status);const total=+r.headers.get('content-length')||PESO;if(!r.body?.getReader)return r.blob();
        const l=r.body.getReader(),trozos=[];let n=0;for(;;){const {done,value}=await l.read();if(done)break;trozos.push(value);n+=value.length;avance=performance.now();bajado=Math.min(.99,n/total);if(espera0)avisa('avance');}return new Blob(trozos);
      }).then(b=>{datos=new Blob([b],{type:'video/mp4'});bajado=1;avance=performance.now();parte.bajo=Math.round(avance-t0);if(!montada&&(!andando||espera0))monta();}).catch(e=>{llega=null;throw e;});
    }
    return llega;
  }
  // Sale siempre de la memoria. Del servidor, solo si esa copia no abre.
  function monta(){
    if(montada)return;if(datos&&!porRed){enlace=URL.createObjectURL(datos);montada=enlace;}else montada=PELICULA;
    cine.preload='auto';cine.src=montada;cine.load();
  }
  function desmonta(){if(!montada)return;montada='';cine.pause();cine.removeAttribute('src');cine.load();if(enlace)URL.revokeObjectURL(enlace);enlace='';}
  // Algo no anduvo. Si salía de la memoria, se la pide una vez al servidor y sigue donde iba; si ya venía de ahí, quedan las láminas.
  function otraVia(){
    if(!andando||quietas)return;suceso(enlace?'otra vía':'láminas');if(!enlace){enLaminas();return;}
    const t=quieto=ahora();porRed=true;desmonta();monta();visto=-1;desde=performance.now();cine.muted=mudo;if(t>.05)cine.currentTime=t;cine.play().catch(e=>{if(e?.name!=='AbortError')enLaminas();});
  }
  // La película mide 1280 x 540. Donde la pantalla es más cuadrada se ve entera, con franjas oscuras arriba y abajo; cuando el agua revienta, las franjas se abren y el título llena la pantalla.
  const VE=1180,porte=f=>mez(Math.min(1,ancho/VE),1,suave((f-2115)/20));
  let puesto=0;function encuadra(f,suave=false){const s=f>=2115?1:+porte(f).toFixed(4);if(s!==puesto){puesto=s;cine.style.transition=suave?'transform .33s ease-in-out':'none';cine.style.transform=s===1?'none':'scale('+s+')';}}      // las franjas se abren de una orden, que cumple la pantalla sola
  /* ---------- las láminas ---------- */
  let lienzo=null,g0=null,quietas=false,im={},base=0,Kpx=1,ultimo=-1,espera=0;
  function abre(u){
    if(im[u])return Promise.resolve();
    return fetch(u).then(r=>{if(!r.ok)throw new Error('lamina '+r.status);return r.blob();}).then(b=>(self.createImageBitmap?createImageBitmap(b):Promise.reject()).catch(()=>new Promise((si,no)=>{const q=new Image(),d=URL.createObjectURL(b);q.onload=()=>{URL.revokeObjectURL(d);si(q);};q.onerror=no;q.src=d;}))).then(q=>{im[u]=q;});
  }
  function enLaminas(){      // sigue desde donde iba la película; si tampoco llegan, `falla`
    if(quietas||!andando)return;const t=quieto=ahora();quietas=true;desmonta();cine.hidden=true;lienzo=document.createElement('canvas');g0=lienzo.getContext('2d',{alpha:false});el.append(lienzo);medida();ultimo=-1;espera=0;
    let k=0;while(k+1<LAMINAS.length&&LAMINAS[k+1][0]<=t*FPS)k++;const L=LAMINAS.map(q=>q[1]),[u,...r]=[...L.slice(k),...L.slice(0,k)];
    abre(u).then(()=>{if(!quietas||!andando)return;base=performance.now()-quieto*1000;for(const x of r)abre(x).catch(()=>{});cancelAnimationFrame(latido);latido=requestAnimationFrame(pulso);avisa('playing');}).catch(()=>{if(quietas&&andando)rinde();});
  }
  function sinLaminas(){quietas=false;lienzo?.remove();lienzo=g0=null;cine.hidden=false;for(const u in im){im[u].close?.();delete im[u];}ultimo=-1;}
  function medida(){
    const W=el.offsetWidth||960,r=el.getBoundingClientRect(),alto=Math.min(r.height,r.width)||540;ancho=W;if(!lienzo)return;Kpx=lim(alto/540*(self.devicePixelRatio||1),1,1.5);
    const w=Math.round(W*Kpx),h=Math.round(540*Kpx);if(lienzo.width!==w||lienzo.height!==h){lienzo.width=w;lienzo.height=h;ultimo=-1;}
  }
  function pinta(f){
    let k=0;while(LAMINAS[k+1]&&f>=LAMINAS[k+1][0])k++;while(k>0&&!im[LAMINAS[k][1]]&&ultimo<LAMINAS[k][0])k--;const [a,u]=LAMINAS[k],q=im[u];if(!q)return false;
    const b=LAMINAS[k+1]?.[0]??N,z=f>=GOLPE*FPS||!a?1:1+.05*Math.min(1,(f-a)/(b-a)),s=porte(f),g=g0;g.setTransform(1,0,0,1,0,0);g.fillStyle=a?'#0d0414':'#000';g.fillRect(0,0,lienzo.width,lienzo.height);
    g.setTransform(Kpx,0,0,Kpx,(ancho-1280)/2*Kpx,0);g.globalAlpha=a?1:lim(f/80);g.save();g.beginPath();g.rect(640-640*s,270-270*s,1280*s,540*s);g.clip();g.drawImage(q,640-640*s*z,270-270*s*z,1280*s*z,540*s*z);g.restore();g.globalAlpha=1;ultimo=f;return true;
  }
  // La hora de las láminas: la del sonido, si suena. El reloj del aparato lleva el paso y se corrige de a poco hacia ella.
  function hora(){const n=performance.now(),s=api.reloj?.();let t=(n-base)/1000;if(s!=null&&s>=0&&s<DURA/1000){const e=s-t;base-=Math.abs(e)>.12?e*1000:e*45;t=(n-base)/1000;}return lim(t,0,DURA/1000);}
  /* ---------- la marcha ---------- */
  const ahora=()=>!andando||termino?quieto:quietas?(ultimo<0?quieto:hora()):montada&&cine.readyState?cine.currentTime:quieto;
  function pulso(){      // solo las láminas se dibujan cuadro a cuadro
    if(!andando||!quietas)return;latido=requestAnimationFrame(pulso);const n=performance.now(),t=hora();if(t>=DURA/1000){fin();return;}
    if(pinta(Math.min(N-1,Math.floor(t*FPS))))espera=0;else if(!espera)espera=n;else if(n-espera>2800){rinde();return;}
    if(Math.abs(t-avisado)>.12){avisado=t;avisa('timeupdate');}
  }
  // A la película se la mira cuatro veces por segundo y no se le pide nada.
  let guardia=0,abre9=0;
  function mira(){
    if(!andando||quietas){clearInterval(guardia);guardia=0;return;}const n=performance.now();
    if(espera0){if(n-avance>6000)rinde();return;}      // bajando todavía: se espera mientras avance
    const t=cine.currentTime;anota(n,t);if(t!==visto){visto=t;desde=n;}else if(n-desde>4000){if(enlace)otraVia();else rinde();return;}
    if(!abre9&&puesto<1&&t>34.4&&t<35.25)abre9=setTimeout(()=>{abre9=0;if(andando&&!quietas&&!cine.paused)encuadra(2115,true);},(35.25-t)*1000);else if(t>35.4)encuadra(2115);
    if(!relevado&&t>=RELEVO){relevado=true;avisa('relevo');}
    avisado=t;avisa('timeupdate');
  }
  function vigila(){cancelAnimationFrame(latido);clearInterval(guardia);clearTimeout(abre9);abre9=0;guardia=setInterval(mira,250);}
  /* ---------- el parte: cómo corrió de verdad en ESTE teléfono ---------- */
  // Se lee con tres toques en el número de versión (menú de pausa), o solo, al terminar, entrando por /?parte=1
  let pn=0,pt=0;
  function anota(n,t){
    if(pn&&t>0&&!cine.seeking){const falta=(n-pn)/1000-(t-pt);if(pt>0&&falta>.12&&n-pn<2000&&parte.pausas.length<40)parte.pausas.push([+pt.toFixed(1),Math.round(falta*1000)]);if(falta<-.25&&parte.saltos.length<20)parte.saltos.push([+pt.toFixed(1),Math.round(-falta*1000)]);}
    pn=n;pt=t;const q=cine.getVideoPlaybackQuality?.();if(q){parte.cuadros=q.totalVideoFrames;parte.perdidos=q.droppedVideoFrames;}
  }
  function abreParte(){Object.assign(parte,{pausas:[],saltos:[],sucesos:[],cuadros:null,perdidos:null,fuente:'',partio:null,llego:0,toque:performance.now()});pn=pt=0;}
  const suceso=q=>{if(parte.sucesos&&parte.sucesos.length<14)parte.sucesos.push(q+' '+(cine.currentTime||0).toFixed(1));};
  function informe(){
    if(!parte.pausas)return 'intro: no ha corrido';const s=q=>q.length?q.length+' ('+q.slice(0,12).map(([t,m])=>t+' s: '+m+' ms').join(', ')+')':'ninguna';
    return ['intro: '+(parte.fuente||'no partió')+' · llegó al '+(+parte.llego||0).toFixed(1)+' de 40,3 s','bajó en: '+(parte.bajo!=null?(parte.bajo/1000).toFixed(1)+' s':'—')+' · partió a los '+(parte.partio??'—')+' ms del toque','pausas: '+s(parte.pausas),'saltos: '+s(parte.saltos),'cuadros: '+(parte.cuadros??'—')+' de '+N+' · perdidos: '+(parte.perdidos??'—'),'sucesos: '+(parte.sucesos.join(', ')||'ninguno')].join('\n');
  }
  function fin(){if(termino)return;andando=false;termino=true;quieto=DURA/1000;parte.llego=quieto;cancelAnimationFrame(latido);clearInterval(guardia);guardia=0;avisa('timeupdate');avisa('ended');}
  function rinde(){if(!andando)return;suceso('se rinde');quieto=ahora();andando=false;espera0=null;cancelAnimationFrame(latido);clearInterval(guardia);guardia=0;avisa('falla');}
  function corre(){
    visto=-1;desde=performance.now();monta();cine.muted=mudo;encuadra(quieto*FPS);if(Math.abs(cine.currentTime-quieto)>.05)cine.currentTime=quieto;
    return cine.play().catch(e=>{if(e?.name==='NotAllowedError'&&andando)enLaminas();});      // lo demás lo resuelve el aviso de error de la propia película
  }
  const api={
    DURA,FPS,N,GOLPE,PELICULA,LAMINAS,MUSICA,archivos,trae,suena,nivel,porte,informe,parte,reloj:null,
    pone(nodo){
      el=nodo;const c=cine=document.createElement('video');c.playsInline=true;c.setAttribute('playsinline','');c.setAttribute('webkit-playsinline','');c.disablePictureInPicture=true;c.disableRemotePlayback=true;c.controls=false;c.tabIndex=-1;c.setAttribute('aria-hidden','true');el.append(c);
      c.addEventListener('playing',()=>{if(andando&&!quietas&&montada){desde=performance.now();pn=0;parte.fuente=enlace?'de la memoria':'del servidor';if(parte.partio==null)parte.partio=Math.round(desde-parte.toque);avisa('playing');}});
      for(const q of ['waiting','stalled','seeking'])c.addEventListener(q,()=>{if(andando&&montada&&c.currentTime>0)suceso(q);});
      c.addEventListener('ended',()=>{if(andando&&!quietas)fin();});
      c.addEventListener('error',()=>{if(!montada||quietas)return;if(andando)otraVia();else if(enlace){porRed=true;desmonta();}});      // si falla antes del toque, el toque ya parte por la otra vía
      // El teléfono la detuvo por su cuenta (una llamada, los audífonos): se la vuelve a echar a andar una vez.
      c.addEventListener('pause',()=>{if(andando&&!quietas&&!espera0&&!c.ended&&montada&&!document.hidden){suceso('pausa ajena');c.play().catch(()=>{});}});
    },
    get lista(){return !!datos;},get bajado(){return bajado;},get esperando(){return !!espera0;},get src(){return montada?'pelicula':'';},get cinta(){return montada&&!quietas?cine:null;},get laminas(){return quietas;},get cuadro(){return quietas?ultimo:Math.floor(ahora()*FPS);},
    get mudo(){return mudo;},set mudo(v){v=!!v;if(v===mudo)return;mudo=v;if(cine)cine.muted=v;},
    get duration(){return DURA/1000;},get paused(){return !andando;},get ended(){return termino;},
    get currentTime(){return ahora();},
    set currentTime(s){termino=false;relevado=s>=RELEVO;visto=-1;desde=performance.now();quieto=s;if(quietas){base=performance.now()-s*1000;ultimo=-1;espera=0;}else if(montada&&cine.readyState)cine.currentTime=s;},
    // Se llama dentro de un toque. En un iPhone, ese primer play() dentro del toque es lo que le da permiso para sonar; si la película todavía baja, parte sola apenas está entera.
    play(){
      if(termino){termino=false;quieto=0;relevado=false;}andando=true;medida();visto=-1;desde=performance.now();espera=0;if(quieto<.05)abreParte();
      if(quietas){base=performance.now()-quieto*1000;cancelAnimationFrame(latido);latido=requestAnimationFrame(pulso);avisa('playing');return Promise.resolve();}
      vigila();cine.muted=mudo;
      if(!montada&&!datos&&!porRed){
        if(espera0)return espera0;const permiso=cine.play();permiso?.catch(()=>{});cine.pause();avance=performance.now();
        const mia=espera0=trae().then(()=>{if(espera0!==mia)return;espera0=null;if(andando)return corre();},()=>{if(espera0!==mia)return;espera0=null;if(andando){porRed=true;return corre();}});avisa('avance');return mia;
      }
      return corre();
    },
    pause(){if(!andando)return;quieto=ahora();if(parte.pausas)parte.llego=quieto;andando=false;espera0=null;cancelAnimationFrame(latido);clearInterval(guardia);guardia=0;if(!quietas)cine.pause();},
    calla(){if(cine)cine.muted=true;},      // al saltarla: el trueno del logo entra solo
    // Terminada, se suelta lo abierto. Lo bajado queda en la memoria para verla otra vez.
    guarda(){api.pause();if(quietas)sinLaminas();desmonta();quieto=0;},
    ajusta(){if(!el)return;medida();if(!quietas)encuadra(ahora()*FPS);},
    addEventListener:(...a)=>el.addEventListener(...a),get classList(){return el.classList;}
  };
  return api;
})();
