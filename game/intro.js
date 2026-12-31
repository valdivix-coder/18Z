// 18Z · B168. Versión 09 aprobada. Fuente y exportador en arte/entregas/intro-09/.
// Los 90 primeros cuadros son el amanecer que precede al bombo. Todos los tiempos
// de reproducción incluyen ese segundo y medio. La firma de Neuralia vive fuera.
// Se conserva el reproductor B166 con dos decodificadores y láminas de respaldo.
const Intro=(()=>{
  const FPS=60,N=2415,DURA=1000*N/FPS,GOLPE=36.5;      // GOLPE: el segundo en que cae el «18». Desde ahí el título ya está puesto y la portada toma el relevo quieta
  const lim=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),mez=(a,b,u)=>a+(b-a)*u,suave=u=>{u=lim(u);return u*u*(3-2*u);};
  /* ---------- los tramos ---------- */
  // [desde, hasta, archivo]. Cada uno trae ENTRA cuadros de más por delante: echa a andar antes de verse, así el cambio de uno a otro no se nota. Se cortan donde la película ya corta.
  const ENTRA=12,V='-05',TRAMOS=[[0,282,'volantin'],[282,540,'rio'],[540,915,'llave'],[915,1565,'alameda'],[1565,1890,'doce'],[1890,N,'titulo']].map(([a,b,n],i)=>({a,b,i,de:i?a-ENTRA:0,url:'assets/intro/'+n+V+'.mp4'}));
  // Si el teléfono no deja correr videos (un iPhone ahorrando batería), la misma historia va en láminas: [desde qué cuadro, archivo]. Se bajan solo en ese caso, menos la primera.
  const LAMINAS=[0,75,235,325,450,560,700,755,825,900,975,1060,1210,1360,1475,1500,1550,1600,1650,1700,1750,1800,1900,2030,2060,2100].map(f=>f===0?0:f+90).map(f=>[f,'assets/intro/l'+String(f).padStart(4,'0')+V+'.webp']);
  const primero=()=>[TRAMOS[0].url,LAMINAS[0][1]],luego=()=>TRAMOS.slice(1).map(q=>q.url),respaldo=()=>LAMINAS.slice(1).map(q=>q[1]),archivos=()=>[...primero(),...luego(),...respaldo()];
  const cual=f=>TRAMOS.find(q=>f<q.b)||TRAMOS[TRAMOS.length-1];
  /* ---------- el sonido ---------- */
  // La mezcla llega hecha (`efectos-03.mp3`: canción, ruidos y golpes, la misma del video). La canción sola corre debajo, callada y a compás, y toma el relevo al final: en el menú sigue de largo.
  const MUSICA=[[0,0],[39.1,0],[40.1,.8]],SOLA=[[0,.8],[1,.9]];
  function nivel(K,t){if(t<=K[0][0])return K[0][1];for(let i=1;i<K.length;i++)if(t<K[i][0])return mez(K[i-1][1],K[i][1],(t-K[i-1][0])/(K[i][0]-K[i-1][0]));return K[K.length-1][1];}
  // `B`: {musica, efectos}, ya descomprimidos. Parte en el segundo `desde` de la intro, en el instante `t0` de `ac`. Devuelve la fuente y la ganancia de la canción, y cómo callar la mezcla.
  function suena(ac,salida,B,desde,t0){
    const K=B.efectos?MUSICA:SOLA,extra=[];let todo=null;const s=ac.createBufferSource(),g=ac.createGain();s.buffer=B.musica;s.loop=true;g.gain.value=nivel(K,desde);g.gain.setValueAtTime(nivel(K,desde),t0);for(const [t,v] of K)if(t>desde+.001)g.gain.linearRampToValueAtTime(v,t0+t-desde);
    s.connect(g);g.connect(salida);// La canción de menú no tiene el prólogo de 1,5 s. Si faltó la mezcla, suena desde el inicio.
    const pre=B.efectos?1.5:0;
    s.start(t0+Math.max(0,pre-desde),Math.max(0,desde-pre));
    const b=B.efectos;if(b&&desde<b.duration-.05){const q=ac.createBufferSource(),v=ac.createGain(),corre=b.duration>b.largo+.012?.025:0;q.buffer=b;q.connect(v);v.connect(salida);q.start(t0,desde+corre);extra.push([q,v]);todo=v;}      // El máster ya incorpora el fundido. `corre`: Safari deja al principio el relleno del MP3
    return {fuente:s,ganancia:g,mezcla:todo,calla(tau=.03){for(const [q,v] of extra)try{const h=ac.currentTime,n=v.gain.value;v.gain.cancelScheduledValues(h);v.gain.setValueAtTime(n,h);v.gain.setTargetAtTime(0,h,tau);q.stop(ac.currentTime+tau*6);}catch{}extra.length=0;}};
  }
  /* ---------- el reproductor ---------- */
  const PACIENCIA=1300;
  let el=null,lienzo=null,g0=null,blobs={},llega=null,resto=null,im={},andando=false,termino=false,base=0,quieto=0,latido=0,ultimo=-1,avisado=0,espera=0,ancho=1280,Kpx=1,quietas=false,cintas=[null,null];
  const avisa=q=>el.dispatchEvent(new Event(q)),hay=l=>l.every(u=>blobs[u]),baja=u=>blobs[u]?Promise.resolve():fetch(u).then(r=>{if(!r.ok)throw new Error('intro '+r.status);return r.blob();}).then(b=>{blobs[u]=u.endsWith('.mp4')?new Blob([b],{type:'video/mp4'}):b;});
  // Primero lo que se ve primero, y lo demás de a uno, en su orden: con mala señal la intro parte igual y el resto viene llegando mientras corre.
  const sigue=()=>{if(!resto&&!hay(luego()))resto=luego().reduce((p,u)=>p.then(()=>baja(u)),Promise.resolve()).catch(()=>{}).finally(()=>{resto=null;});};
  function abre(u){      // una lámina
    if(im[u]||!blobs[u])return Promise.resolve();const b=blobs[u];
    return (self.createImageBitmap?createImageBitmap(b):Promise.reject()).catch(()=>new Promise((si,no)=>{const q=new Image(),d=URL.createObjectURL(b);q.onload=()=>{URL.revokeObjectURL(d);si(q);};q.onerror=no;q.src=d;})).then(q=>{im[u]=q;}).catch(()=>{});
  }
  function trae(){
    const lista=()=>{sigue();return abre(LAMINAS[0][1]).then(()=>{if(!andando&&!quieto&&el){pone(0);}});};if(hay(primero()))return lista();
    if(!llega)llega=Promise.all(primero().map(baja)).then(lista).catch(e=>{llega=null;throw e;});return llega;
  }
  /* Dos reproductores que se turnan: mientras uno se ve, el otro ya tiene abierto el tramo que viene. Nacen en el mismo toque que parte la intro: un iPhone ahorrando batería solo deja correr lo que nació de un toque. */
  function carga(q){
    const j=q.i%2,b=blobs[q.url];let c=cintas[j];if(c&&c.tramo===q)return c;if(!b)return null;
    if(!c){c=cintas[j]=document.createElement('video');c.muted=true;c.playsInline=true;c.setAttribute('playsinline','');c.setAttribute('muted','');c.preload='auto';c.disablePictureInPicture=true;}
    if(c.enlace)URL.revokeObjectURL(c.enlace);c.tramo=q;c.corre=false;c.salto=-9;c.enlace=URL.createObjectURL(b);c.src=c.enlace;c.load();return c;
  }
  function suelta(){for(const c of cintas)if(c){c.pause();c.tramo=null;c.corre=false;c.removeAttribute('src');try{c.load();}catch{}if(c.enlace)URL.revokeObjectURL(c.enlace);c.enlace=null;}cintas=[null,null];}
  function enLaminas(f=0){
    if(quietas)return;
    quietas=true;suelta();
    // A mitad de película, pedir primero la lámina de ese instante.
    const r=respaldo();let k=0;
    while(k+2<LAMINAS.length&&LAMINAS[k+2][0]<=f)k++;
    for(const u of [...r.slice(k),...r.slice(0,k)])baja(u).then(()=>abre(u)).catch(()=>{});
  }
  const echa=c=>c.play().catch(e=>{if(e?.name!=='AbortError')enLaminas();});
  function rueda(t){
    if(quietas)return;const f=t*FPS,q=cual(f),r=TRAMOS[q.i+1];
    for(const x of [q,r]){if(!x)continue;const c=carga(x);if(!c)continue;const va=t-x.de/FPS;if(va<0)continue;      // el que viene parte ENTRA cuadros antes de verse
      if(!c.corre){c.corre=true;if(va>.05)c.currentTime=va;c.salto=t;echa(c);continue;}
      if(c.paused&&!c.ended&&andando)echa(c);if(c.ended||c.seeking||c.readyState<2)continue;const e=va-c.currentTime;
      if(Math.abs(e)>.4&&t-c.salto>1.2){c.salto=t;c.currentTime=va+.05;}else c.playbackRate=Math.abs(e)<.012?1:lim(1+e*3,.7,1.5);}
  }
  function medida(){
    const W=el.offsetWidth||960,r=el.getBoundingClientRect(),alto=Math.min(r.height,r.width)||540;ancho=W;Kpx=lim(alto/540*(self.devicePixelRatio||1),1,1.5);
    const w=Math.round(W*Kpx),h=Math.round(540*Kpx);if(lienzo.width!==w||lienzo.height!==h){lienzo.width=w;lienzo.height=h;ultimo=-1;}
  }
  // La película mide 1280 x 540. Donde la pantalla es más cuadrada se ve entera, con franjas oscuras arriba y abajo; cuando el agua revienta, las franjas se abren y el título llena la pantalla.
  const VE=1180,porte=f=>mez(Math.min(1,ancho/VE),1,suave((f-2115)/20));
  function pinta(g,q,f){const s=porte(f),y=270-270*s;g.setTransform(Kpx,0,0,Kpx,(ancho-1280)/2*Kpx,0);if(s<1){g.fillStyle='#0d0414';g.fillRect(-20,-1,1320,y+2);g.fillRect(-20,540-y-1,1320,y+2);}g.drawImage(q,640-640*s,y,1280*s,540*s);}
  function pone(f){      // dibuja el cuadro si está; dice si pudo
    const q=cual(f);if(quietas){let k=0;while(LAMINAS[k+1]&&f>=LAMINAS[k+1][0])k++;
      // Al pasar del video a una lámina no retroceder al amanecer mientras llega.
      if(k>0&&ultimo>=LAMINAS[k][0]&&!im[LAMINAS[k][1]])return false;
      while(k>0&&!im[LAMINAS[k][1]])k--;
      const [a,u]=LAMINAS[k],b=LAMINAS[k+1]?.[0]??N;if(!im[u])return false;const z=f>=GOLPE*FPS||!a?1:1+.05*(f-a)/(b-a);g0.setTransform(1,0,0,1,0,0);const s=porte(f);if(!a){g0.fillStyle="#000";g0.fillRect(0,0,lienzo.width,lienzo.height);g0.globalAlpha=lim(f/80);}pinta(g0,im[u],f);g0.globalAlpha=1;
        if(z>1){g0.save();g0.beginPath();g0.rect(640-640*s,270-270*s,1280*s,540*s);g0.clip();g0.drawImage(im[u],640-640*s*z,270-270*s*z,1280*s*z,540*s*z);g0.restore();}ultimo=f;return true;}
    const c=cintas[q.i%2];if(c&&c.tramo===q&&c.corre&&c.readyState>=2&&!c.seeking&&c.currentTime>0){pinta(g0,c,f);ultimo=f;return true;}
    if(q.i===0&&f<30&&im[LAMINAS[0][1]]){g0.fillStyle="#000";g0.fillRect(0,0,lienzo.width,lienzo.height);g0.globalAlpha=lim(f/80);pinta(g0,im[LAMINAS[0][1]],f);g0.globalAlpha=1;ultimo=f;return true;}return false;
  }
  // La hora: la del sonido, si suena. El reloj del aparato lleva el paso y se corrige de a poco hacia ella; si quedó lejos (volvió de otra aplicación), se pone en hora de una vez.
  function hora(){
    if(!andando)return quieto;const n=performance.now(),s=api.reloj?.();let t=(n-base)/1000;if(s!=null&&s>=0&&s<DURA/1000){const e=s-t;if(Math.abs(e)>.12)base-=e*1000;else base-=e*45;t=(n-base)/1000;}return Math.min(Math.max(t,0),DURA/1000);
  }
  function pulso(){
    if(!andando)return;latido=requestAnimationFrame(pulso);const t=hora(),f=Math.min(N-1,Math.floor(t*FPS));if(t>=DURA/1000){fin();return;}
    rueda(t);
    if(pone(f))espera=0;
    else{
      const n=performance.now();
      if(!espera)espera=n;
      else if(n-espera>PACIENCIA+(quietas?1500:0)){
        // Sin red, mantener la salida rápida. Con el video en memoria y el
        // decodificador detenido, continuar el relato sin reiniciar el audio.
        if(!quietas&&blobs[cual(f).url]){enLaminas(f);espera=0;}
        else{fin();return;}
      }
    }
    if(Math.abs(t-avisado)>.12){avisado=t;avisa('timeupdate');}
  }
  function fin(){andando=false;termino=true;quieto=DURA/1000;cancelAnimationFrame(latido);avisa('timeupdate');avisa('ended');}
  const api={
    DURA,FPS,N,GOLPE,TRAMOS,LAMINAS,MUSICA,archivos,primero,trae,suena,nivel,porte,reloj:null,
    pone(nodo){el=nodo;lienzo=document.createElement('canvas');g0=lienzo.getContext('2d',{alpha:false});el.append(lienzo);},
    get lista(){return hay(primero())&&!!im[LAMINAS[0][1]];},get src(){return blobs[TRAMOS[0].url]||andando?'tramos':'';},get cinta(){const c=cintas[cual(Math.max(0,ultimo)).i%2];return c&&c.corre?c:null;},get laminas(){return quietas;},get cuadro(){return ultimo;},
    get duration(){return DURA/1000;},get paused(){return !andando;},get ended(){return termino;},
    get currentTime(){return hora();},
    set currentTime(s){termino=false;quieto=s;base=performance.now()-s*1000;ultimo=-1;espera=0;quietas=false;const q=cual(s*FPS);for(const c of cintas)if(c&&c.tramo!==q){c.pause();c.tramo=null;}else if(c)c.corre=false;},
    // Parte en el mismo toque: nada aquí espera permiso del navegador.
    play(){
      if(!api.lista&&quieto<.05)return Promise.reject(new Error('la intro no ha llegado'));
      medida();if(termino){termino=false;quieto=0;}if(!andando){base=performance.now()-quieto*1000;andando=true;espera=0;}
      if(!quietas){const t=quieto,q=cual(t*FPS);rueda(t);const r=TRAMOS[q.i+1],c=r&&carga(r);if(c&&!c.corre)c.play().then(()=>{if(!c.corre){c.pause();c.currentTime=0;}}).catch(()=>{});}
      cancelAnimationFrame(latido);latido=requestAnimationFrame(pulso);return new Promise(r=>requestAnimationFrame(()=>{if(andando)avisa('playing');r();}));
    },
    pause(){if(!andando)return;quieto=hora();andando=false;cancelAnimationFrame(latido);for(const c of cintas)c?.pause();},
    // Terminada, se suelta lo abierto. Lo bajado queda en la memoria del navegador para verla otra vez.
    guarda(){api.pause();suelta();for(const u in im){im[u].close?.();delete im[u];}lienzo.width=lienzo.height=1;ultimo=-1;quieto=0;},
    ajusta(){if(!lienzo||!andando&&!im[LAMINAS[0][1]])return;medida();if(ultimo<0&&!andando&&!termino)pone(Math.floor(quieto*FPS));},
    addEventListener:(...a)=>el.addEventListener(...a),get classList(){return el.classList;}
  };
  return api;
})();
