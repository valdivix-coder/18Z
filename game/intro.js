// 18Z · La apertura (B161). Se maneja como un video: play, pause, currentTime. Va sobre el pulso de la música: nueve compases, y los cortes caen en el uno.
//
//   1  la última tarde tranquila: al volantín se le corta el hilo                              1 compás
//   2  en la Alameda, alguien verde sale por detrás de la foto                                 1
//   3  EL PANEO: la cámara avanza por la Alameda en llamas (`alameda-01.mp4`, a 60 cuadros)    4
//   4  la presentación: TODOS los que se pueden elegir, con su nombre, en dos tandas           2
//   5  todos juntos frente al fuego, y cae el logo                                             1
// Los planos 4 y 5 salen de la lista de la selección: quien entra al juego entra a la intro, sin tocar nada aquí.
// Todo se mueve con transform y opacity: lo hace la tarjeta gráfica y no se traba aunque el juego esté cargando. T y las imágenes las escribe
// `python3 arte/maquetas/encargo7/integra.py intro`: [x, y, ancho, alto] en unidades, sobre un dibujo de 1280 x 540. No editar a mano entre las marcas.
const Intro=(()=>{
  /*piezas*/const T={"tejados":[0.0,278.4,1280.0,261.6],"bandera":[27.880000000000003,37.04,348.0,264.0],"asta":[50.0,295.2,10.4,244.8],"cometa":[1041.6,36.4,151.2,172.0],"hilo":[947.2,212.4,91.6,327.6],"estrella":[1009.2,187.2,52.4,44.4],"nudo":[1020.0,200.4,31.2,46.8],"oficinista":[825.6,240.4,236.4,299.6],"pareja":[304.8,117.6,621.6,422.4],"quiosco":[0.0,0.0,1280.0,540.0],"muro":[0.0,125.6,1280.0,102.8]};/*fin*/
  const COMPAS=7467/4,LARGO=[1,1,4,2,1],INI=LARGO.map((_,i)=>LARGO.slice(0,i).reduce((a,b)=>a+b,0)*COMPAS),FIN=i=>INI[i]+LARGO[i]*COMPAS,N=LARGO.length,DURA=FIN(N-1),FUNDE=150,SEGURO=34;      // SEGURO: lo que se corre hacia adentro lo que va pegado a un borde, para que se vea también en un teléfono angosto
  const suave='cubic-bezier(.25,.6,.35,1)',cae='cubic-bezier(.5,0,.9,.6)';
  /* Cada pieza: [nombre, borde al que se pega ('' = centro), movimiento, curva, origen]. El movimiento son cuadros de WAAPI; `offset` va de 0 a 1 dentro del plano. */
  const CORTE=.42;
  const PLANOS=[
    [['1-fondo','',[{transform:'scale(1.02)'},{transform:'scale(1.09)'}],'linear','50% 60%'],
     ['tejados','',[{transform:'translateY(6px) scale(1.02)'},{transform:'translateY(2px) scale(1.12)'}],'linear','50% 100%'],
     ['asta','i'],['bandera','i'],
     ['hilo','d',[{transform:'none',opacity:1},{transform:'none',opacity:1,offset:CORTE,easing:cae},{transform:'translate(-26px,150px) rotate(-9deg)',opacity:1,offset:.95},{transform:'translate(-26px,150px) rotate(-9deg)',opacity:0}],'linear','60% 100%'],
     ['nudo','d',[{opacity:1},{opacity:1,offset:CORTE},{opacity:0,offset:CORTE+.001},{opacity:0}],'linear'],
     ['cometa','d',[{transform:'rotate(-3deg)'},{transform:'rotate(2deg)',offset:CORTE*.5},{transform:'rotate(-1deg)',offset:CORTE,easing:'cubic-bezier(.2,.7,.5,1)'},{transform:'translate(34px,-46px) rotate(24deg)',offset:.72},{transform:'translate(96px,-70px) rotate(-10deg)'}],'ease-in-out','30% 100%'],
     ['estrella','d',[{opacity:0,transform:'scale(.2)'},{opacity:0,transform:'scale(.2)',offset:CORTE-.001},{opacity:1,transform:'scale(1.5) rotate(-12deg)',offset:CORTE+.06},{opacity:1,transform:'scale(1.15) rotate(6deg)',offset:CORTE+.16},{opacity:0,transform:'scale(.6) rotate(20deg)',offset:CORTE+.26},{opacity:0,transform:'none'}],'linear']],
    [['2-fondo','',[{transform:'scale(1.03) translateX(8px)'},{transform:'scale(1.1) translateX(-6px)'}],'linear','60% 40%'],
     ['oficinista','',[{transform:'translate(-74px,40px) scale(.9)'},{transform:'translate(-60px,30px) scale(.92)',offset:.2},{transform:'translate(-8px,2px) scale(1)',offset:.8},{transform:'translate(0,-2px) scale(1.04)'}],suave,'40% 100%'],
     ['pareja','',[{transform:'translateY(4px) scale(1.01) rotate(.4deg)'},{transform:'translateY(0) scale(1.06) rotate(-.8deg)'}],'ease-in-out','45% 100%'],
     ['quiosco','i',[{transform:'translateX(-64px)'},{transform:'translateX(-4px)',offset:.55},{transform:'translateX(4px)'}],suave,'0 50%']],
    [['alameda','']],
    [['elenco','']],
    [['4-fondo','',[{transform:'scale(1.12)'},{transform:'scale(1.03)'}],suave,'50% 42%'],
     ['muro','',[{transform:'scale(1.02)'},{transform:'translateY(3px) scale(1.07)'}],'linear','50% 80%'],
     ['junta','',[{transform:'translateY(60px) scale(1.2)',opacity:0},{transform:'translateY(34px) scale(1.12)',opacity:1,offset:.1},{transform:'none',opacity:1,offset:.62},{transform:'scale(.994)',opacity:1}],suave,'50% 100%']]
  ];
  const CINTA='assets/intro/alameda-01.mp4',CUADRO='assets/portada-02.webp',ruta=n=>'assets/intro/'+n+'-01.webp',gente=()=>GRILLA,cara=h=>'assets/p-'+h.id+'.webp';
  // Lo que hace falta para partir, y lo que puede seguir llegando mientras corren los dos primeros planos.
  const sueltas=k=>[...new Set(k.flatMap(i=>PLANOS[i].map(p=>p[0])).filter(n=>!['alameda','elenco','junta'].includes(n)))].map(ruta);
  const primero=()=>sueltas([0,1]),despues=()=>[CINTA,...sueltas([4]),...gente().map(cara)],archivos=()=>[...primero(),...despues()];
  let el=null,blobs={},llega=null,resto=null,vivos=[],reloj=null,andando=false,latido=0,montado=[],termino=false,cinta=null;
  const avisa=q=>el.dispatchEvent(new Event(q)),baja=l=>Promise.all(l.filter(u=>!blobs[u]).map(u=>fetch(u).then(r=>{if(!r.ok)throw new Error('intro '+r.status);return r.blob();}).then(b=>{const q=/\/p-(\w+)\.webp$/.exec(u);if(q)mide(q[1],b);blobs[u]=URL.createObjectURL(u===CINTA?new Blob([b],{type:'video/mp4'}):b);})));
  const hay=l=>l.every(u=>blobs[u]);
  // Las imágenes llegan ANTES de usarse, sin abrir: abiertas serían 90 MB. Cada plano se abre poco antes de verse y se suelta al pasar.
  function trae(){
    if(hay(primero())){sigue();return monta(0);}      // otra vez: ya está bajada, solo hay que abrir el primer plano
    if(!llega)llega=baja(primero()).then(()=>{sigue();return monta(0);}).catch(e=>{llega=null;throw e;});
    return llega;
  }
  const sigue=()=>{if(!resto&&!hay(despues()))resto=baja(despues()).catch(()=>{}).finally(()=>{resto=null;});};
  function pone(img,[n,borde]){
    const W=el.offsetWidth||960,q=T[n];
    if(n==='junta'){forma(img,W);return;}
    if(!q){img.style.cssText='left:'+(W-1280)/2+'px;top:0;width:1280px;height:540px';return;}
    let [x,y,w,h]=q;
    if(borde==='i')x=n==='quiosco'?x-Math.max(0,(1168-W)*.12):x-SEGURO;
    else if(borde==='d')x=W-1280+x;
    else x+=(W-1280)/2;
    img.style.cssText='left:'+x+'px;top:'+y+'px;width:'+w+'px;height:'+h+'px';
  }
  const nodo=(tipo,clase,padre)=>{const q=document.createElement(tipo);q.className=clase;padre?.append(q);return q;};
  const foto=(u,padre)=>{const m=nodo('img','',padre);m.alt='';m.decoding='async';m.src=u;return m;};
  // Dónde está la cabeza en un retrato, de 0 a 1: el centro de lo pintado en su franja de arriba. Así todos quedan mirando desde el medio de su franja.
  // Se mide al llegar cada retrato y fuera del hilo que dibuja: las diez juntas, en plena intro, eran un tirón de 83 ms.
  const cabezas={},cabeza=h=>cabezas[h.id]||.5;
  async function mide(id,b){
    try{const m=await createImageBitmap(b,{resizeWidth:48,resizeHeight:74,resizeQuality:'low'}),c=document.createElement('canvas'),g=c.getContext('2d',{willReadFrequently:true});c.width=48;c.height=10;g.drawImage(m,0,0);m.close();
      const d=g.getImageData(0,0,48,10).data;let s=0,n=0;for(let i=0;i<480;i++)if(d[i*4+3]>120){s+=i%48;n++;}if(n)cabezas[id]=(s/n+.5)/48;c.width=c.height=0;}catch{}
  }
  /* El último plano: dos filas, la de atrás más arriba. Cada quien pisa donde le toca y nadie queda fuera, sean diez o doce. */
  function forma(caja,W){
    caja.style.cssText='left:0;top:0;width:'+W+'px;height:540px';
    const l=[...caja.children],n=l.length,atras=n>>1,k=Math.min(1,W/1120);
    l.forEach((m,i)=>{const fondo=i<atras,j=fondo?i:i-atras,de=fondo?atras:n-atras,h=gente()[+m.dataset.i],a=(fondo?352:372)*k*Math.sqrt(h.h/510),w=a*h.w/h.h,cx=W*(j+.5)/de+(fondo&&de===n-atras?W/de*(j<de/2?.24:-.24):0);
      m.style.cssText='left:'+(cx-w*(.5+cabeza(h))/2)+'px;top:'+((fondo?452:530)-a)+'px;width:'+w+'px;height:'+a+'px';});
  }
  /* La presentación: franjas inclinadas que entran de a una, de arriba y de abajo. La segunda tanda tapa a la primera. */
  function reparte(div){
    const W=el.offsetWidth||960,G=gente(),mitad=Math.ceil(G.length/2),o=[],imgs=[];
    // (la primera y la última franja salen un poco de la pantalla; su nombre, no: `ve` es lo que se corre)
    for(const [t,l] of [G.slice(0,mitad),G.slice(mitad)].entries())l.forEach((h,k)=>{
      const P=(W+90)/l.length,f=nodo('div','franja',div),fondo=nodo('div','fondo',f),i=foto(blobs[cara(h)],f),n=nodo('b','',f),A=620,w=A*h.w/h.h,desde=t*.5+k*.034,sube=(k+t)%2?1:-1;
      f.style.cssText='left:'+(-45+k*P)+'px;width:'+(P+1.5)+'px;--c:'+h.color;n.textContent=h.nom;const ve=[k?0:72,k===l.length-1?26:0];n.style.padding='7px '+ve[1]+'px 7px '+ve[0]+'px';n.style.fontSize=Math.min(26,(P-34-ve[0]-ve[1])/h.nom.length*1.34)+'px';
      imgs.push(i);i.dataset.h=h.id;const centra=()=>{const c=cabeza(h);i.style.cssText='width:'+w+'px;height:'+A+'px;top:58px;left:'+(P/2-w*c+(k?k===l.length-1?-22:0:30))+'px';};
      const fuera='translateY('+sube*640+'px) skewX(-9deg)',en='skewX(-9deg)';
      o.push([f,[{transform:fuera},{transform:fuera,offset:desde+.0001,easing:'cubic-bezier(.15,.9,.25,1)'},{transform:en,offset:Math.min(.999,desde+.13)},{transform:en}],'linear']);
      o.push([i,[{transform:'skewX(9deg) scale(1.1)'},{transform:'skewX(9deg) scale(1.1)',offset:desde+.0001,easing:'cubic-bezier(.2,.8,.3,1)'},{transform:'skewX(9deg) scale(1)',offset:Math.min(.998,desde+.17)},{transform:'skewX(9deg) scale(1.035)'}],'linear','50% 30%']);
      i.pone=centra;});
    return {mov:o,imgs,luego:()=>imgs.forEach(i=>i.pone())};
  }
  /* El paneo. La cinta se crea en el mismo toque que parte la intro: un iPhone ahorrando batería solo deja correr lo que nació de un toque. Debajo va su primer
     cuadro, que es la misma lámina de la portada; si la cinta no llegó o no la dejan correr, la cámara avanza sobre esa lámina. */
  function traeCinta(toque){
    if(!cinta&&blobs[CINTA]){cinta=document.createElement('video');cinta.muted=true;cinta.playsInline=true;cinta.setAttribute('playsinline','');cinta.setAttribute('muted','');cinta.preload='auto';cinta.disablePictureInPicture=true;cinta.src=blobs[CINTA];
      if(toque){const c=cinta;c.play().then(()=>{if(!c.corre){c.pause();c.currentTime=0;}}).catch(()=>{});}}
    return cinta;
  }
  function sueltaCinta(){if(!cinta)return;const c=cinta;cinta=null;c.corre=false;c.pause();c.removeAttribute('src');try{c.load();}catch{}c.remove();}
  function rueda(m,t){
    if(m.fija)return;const c=traeCinta(false),falta=()=>{if(m.fija||montado[2]!==m)return;m.fija=true;c?.remove();const a=m.cuadro.animate([{transform:'none'},{transform:'scale(1.62)'}],{duration:FIN(2)-INI[2],delay:INI[2],fill:'both',easing:'cubic-bezier(.4,0,.7,1)'});m.anim.push(a);a.currentTime=reloj?.currentTime||0;if(!andando)a.pause();};
    if(!c){if(t>INI[2]+60)falta();return;}
    if(!c.isConnected){c.className='cinta';m.div.append(c);}
    if(!c.corre){c.corre=true;const d=Math.max(0,(t-INI[2])/1000);if(d>.05||c.currentTime>.05)c.currentTime=d;c.play().then(()=>c.classList.add('ve')).catch(e=>{if(e?.name!=='AbortError')falta();});}
    else if(!c.paused&&!c.ended&&Math.abs(c.currentTime*1000-(t-INI[2]))>220&&t-(m.calza||-9e9)>900){m.calza=t;c.currentTime=(t-INI[2])/1000;}
  }
  function monta(i){
    if(montado[i])return montado[i].listo;
    if(i===3&&!hay(gente().map(cara))||i===4&&!hay([...sueltas([4]),...gente().map(cara)]))return Promise.resolve();
    const div=document.createElement('div');div.className='plano';div.style.zIndex=i;let piezas=[],extra=null,m;
    if(i===2){const c=foto(CUADRO,div);c.className='cinta ve';piezas=[[c,['alameda','']  ,c]];}
    else if(i===3){extra=reparte(div);piezas=extra.imgs.map(q=>[q,['elenco',''],q]);}
    else piezas=PLANOS[i].map(p=>{
      if(p[0]==='junta'){const caja=nodo('div','junta',div),G=gente(),orden=[...G.keys()].sort((a,b)=>a%2-b%2||a-b);const l=orden.map(k=>{const q=foto(blobs[cara(G[k])],caja);q.dataset.i=k;return q;});pone(caja,p);return [caja,p,...l];}
      let q;if(p[0]==='bandera')q=nodo('div','flamea',div);
      const img=foto(blobs[ruta(p[0])],q||div);q??=img;pone(q,p);return [q,p,img];});
    m=montado[i]={div,piezas,extra,cuadro:i===2?piezas[0][0]:null,puesto:false,listo:Promise.all(piezas.flatMap(q=>q.slice(2)).map(q=>q.decode().catch(()=>{})))};
    m.listo=m.listo.then(()=>{if(montado[i]!==m)return;extra?.luego();div.style.opacity=0;el.append(div);m.puesto=true;if(reloj)anima(i);});
    return m.listo;
  }
  function anima(i){
    const m=montado[i];if(!m?.puesto||m.anim)return;const t0=INI[i],largo=FIN(i)-t0,o={duration:largo+(i<2?FUNDE*2:0),delay:t0,fill:'both'};m.div.style.opacity='';
    m.anim=[m.div.animate([{opacity:i?0:1},{opacity:1}],{duration:i===3?1:FUNDE,delay:t0,fill:'both'})];      // la presentación entra a corte: sus franjas ya traen el paso
    for(const [q,[n,,cuadros,curva,origen],img] of m.extra?[]:m.piezas){
      if(origen)q.style.transformOrigin=origen;if(cuadros)m.anim.push(q.animate(cuadros,{...o,easing:curva}));
      if(n==='bandera')m.anim.push(img.animate([{transform:'translateX(0)'},{transform:'translateX(-100%)'}],{duration:540,iterations:Infinity,easing:'steps(3,end)'}));
    }
    for(const [q,cuadros,curva,origen] of m.extra?.mov||[]){if(origen)q.style.transformOrigin=origen;m.anim.push(q.animate(cuadros,{duration:largo,delay:t0,fill:'both',easing:curva}));}
    for(const a of m.anim){a.currentTime=reloj.currentTime;if(!andando)a.pause();}
  }
  function suelta(i){const m=montado[i];if(!m)return;montado[i]=null;(m.anim||[]).forEach(a=>a.cancel());m.piezas.flatMap(q=>q.slice(2)).forEach(q=>q.removeAttribute('src'));if(i===2)sueltaCinta();m.div.remove();}
  function pulso(){
    if(!andando)return;latido=requestAnimationFrame(pulso);const t=reloj.currentTime||0;
    // Cada plano se abre un segundo y medio antes, y se suelta al pasar; la Alameda sigue debajo hasta que las franjas la tapan.
    for(let i=0;i<N;i++){if(t>=INI[i]-1500&&t<FIN(i))monta(i);else if(t>FIN(i)+(i===2?900:FUNDE+60))suelta(i);}
    if(t>=INI[2]-40&&t<FIN(2)&&montado[2]?.anim)rueda(montado[2],t);
    // Con mala señal los retratos no alcanzaron a llegar: se pasa al título, no se deja la pantalla detenida.
    if(t>=INI[3]&&t<INI[3]+400&&!montado[3]){reloj.finish();return;}
    if(t-(pulso.t||0)>120||t<pulso.t){pulso.t=t;avisa('timeupdate');}
  }
  const todas=()=>[reloj,...montado.flatMap(m=>m?.anim||[])].filter(Boolean);
  const api={
    DURA,COMPAS,INI,T,PLANOS,archivos,trae,
    pone(nodo){el=nodo;},
    get lista(){return !!(reloj||montado[0]?.puesto);},
    get src(){return montado[0]||reloj?'capas':'';},
    get duration(){return DURA/1000;},get paused(){return !andando;},get ended(){return termino;},
    get currentTime(){return Math.min(DURA,reloj?.currentTime||0)/1000;},
    set currentTime(s){reloj?.cancel();reloj=null;termino=false;for(let i=1;i<N;i++)suelta(i);sueltaCinta();if(montado[0]?.anim){montado[0].anim.forEach(a=>a.cancel());montado[0].anim=null;}if(hay(primero()))monta(0);},
    // Parte en el mismo toque: nada aquí espera permiso del navegador, a diferencia de un video.
    play(){
      if(!api.lista)return Promise.reject(new Error('la intro no ha llegado'));
      if(!reloj){termino=false;reloj=el.animate([{opacity:1},{opacity:1}],{duration:DURA,fill:'forwards'});reloj.onfinish=()=>{andando=false;termino=true;cancelAnimationFrame(latido);avisa('timeupdate');avisa('ended');};anima(0);traeCinta(true);}
      // `play` sobre una animación terminada la rebobina: esas se dejan.
      andando=true;todas().forEach(a=>{if(a.playState!=='finished')a.play();});if(cinta?.corre)cinta.play().catch(()=>{});cancelAnimationFrame(latido);latido=requestAnimationFrame(pulso);
      return reloj.ready.then(()=>{if(andando)avisa('playing');});
    },
    pause(){if(!andando)return;andando=false;cancelAnimationFrame(latido);todas().forEach(a=>{if(a.playState!=='finished')a.pause();});cinta?.pause();},
    // Terminada, se suelta lo abierto. Lo bajado queda en la memoria del navegador para verla otra vez.
    guarda(){api.pause();for(let i=0;i<N;i++)suelta(i);sueltaCinta();reloj?.cancel();reloj=null;},
    ajusta(){if(montado[3])suelta(3);montado.forEach(m=>m&&!m.extra&&!m.cuadro&&m.piezas.forEach(([q,p])=>{const o=q.style.transformOrigin;pone(q,p);q.style.transformOrigin=o;}));},
    addEventListener:(...a)=>el.addEventListener(...a),get classList(){return el.classList;}
  };
  return api;
})();
