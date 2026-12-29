// 18Z · La apertura (B154): cuatro planos del ilustrador, en piezas que se mueven solas. Reemplaza al video, y se maneja igual: play, pause, currentTime.
//
//   1  la última tarde tranquila: la bandera flamea y al volantín se le corta el hilo
//   2  en la Alameda, alguien verde sale por detrás de la foto
//   3  la horda, con La Moneda en llamas
//   4  los que quedan
// Todo se mueve con transform y opacity: lo hace la tarjeta gráfica y no se traba aunque el juego esté cargando. T y las imágenes las escribe
// `python3 arte/maquetas/encargo7/integra.py intro`: [x, y, ancho, alto] en unidades, sobre un dibujo de 1280 x 540. No editar a mano entre las marcas.
const Intro=(()=>{
  /*piezas*/const T={"tejados":[0.0,278.4,1280.0,261.6],"bandera":[27.880000000000003,37.04,348.0,264.0],"asta":[50.0,295.2,10.4,244.8],"cometa":[1041.6,36.4,151.2,172.0],"hilo":[947.2,212.4,91.6,327.6],"estrella":[1009.2,187.2,52.4,44.4],"nudo":[1020.0,200.4,31.2,46.8],"oficinista":[825.6,240.4,236.4,299.6],"pareja":[304.8,117.6,621.6,422.4],"quiosco":[0.0,0.0,1280.0,540.0],"horda":[0.0,152.8,1280.0,387.2],"manoizq":[0.0,380.0,120.4,160.0],"manoder":[1033.6,288.0,246.4,252.0],"muro":[0.0,125.6,1280.0,102.8],"grupo":[58.8,168.4,1162.4,350.8]};/*fin*/
  const DURA=7467,PLANO=DURA/4,FUNDE=150,SEGURO=34;      // SEGURO: lo que se corre hacia adentro lo que va pegado a un borde, para que se vea también en un teléfono angosto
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
    [['3-fondo','',[{transform:'scale(1.02)'},{transform:'scale(1.12)'}],'linear','50% 45%'],
     ['horda','',[{transform:'translateY(64px) scale(.95)'},{transform:'translateY(20px) scale(1.02) rotate(-.6deg)',offset:.3},{transform:'translateY(14px) scale(1.07) rotate(.5deg)',offset:.62},{transform:'translateY(6px) scale(1.16) rotate(-.4deg)'}],'ease-in-out','50% 90%'],
     ['manoizq','i',[{transform:'translate(-90px,150px)'},{transform:'translate(-6px,20px) rotate(4deg)',offset:.5},{transform:'translate(6px,4px) rotate(-3deg) scale(1.12)'}],suave,'0 100%'],
     ['manoder','d',[{transform:'translate(120px,170px)'},{transform:'translate(20px,30px) rotate(-5deg)',offset:.55},{transform:'translate(0,6px) rotate(2deg) scale(1.1)'}],suave,'100% 100%']],
    [['4-fondo','',[{transform:'scale(1.1)'},{transform:'scale(1.03)'}],suave,'50% 42%'],
     ['muro','',[{transform:'scale(1.02)'},{transform:'translateY(3px) scale(1.09)'}],'linear','50% 80%'],
     ['grupo','g',[{transform:'translateY(70px) scale(1.22)',opacity:0},{transform:'translateY(44px) scale(1.15)',opacity:1,offset:.12},{transform:'none',opacity:1,offset:.62},{transform:'scale(.992)',opacity:1}],suave,'50% 100%']]
  ];
  const archivos=()=>[...new Set(PLANOS.flat().map(p=>p[0]))].map(n=>'assets/intro/'+n+'-01.webp');
  let el=null,blobs=null,llega=null,vivos=[],reloj=null,andando=false,latido=0,montado=[],termino=false;
  const avisa=q=>el.dispatchEvent(new Event(q));
  // Las imágenes llegan TODAS antes de usarse, sin abrir: abiertas serían 90 MB. Cada plano se abre poco antes de verse y se suelta al pasar.
  function trae(){
    if(blobs)return monta(0);                       // otra vez: ya está bajada, solo hay que abrir el primer plano
    if(!llega)llega=Promise.all(archivos().map(u=>fetch(u).then(r=>{if(!r.ok)throw new Error('intro '+r.status);return r.blob();}).then(b=>[u.slice(13,-8),URL.createObjectURL(b)])))
      .then(l=>{blobs=Object.fromEntries(l);return monta(0);}).catch(e=>{llega=null;throw e;});
    return llega;
  }
  function pone(img,[n,borde]){
    const W=el.offsetWidth||960,q=T[n];
    if(!q){img.style.cssText='left:'+(W-1280)/2+'px;top:0;width:1280px;height:540px';return;}
    let [x,y,w,h]=q;
    if(borde==='i')x=n==='quiosco'||n==='manoizq'?x-Math.max(0,(1168-W)*.12):x-SEGURO;
    else if(borde==='d')x=W-1280+x;
    else if(borde==='g'){const k=Math.min(1,(W-28)/w);y+=h*(1-k)*.92;w*=k;h*=k;x=(W-w)/2;}
    else x+=(W-1280)/2;
    img.style.cssText='left:'+x+'px;top:'+y+'px;width:'+w+'px;height:'+h+'px';
  }
  function monta(i){
    if(montado[i])return montado[i].listo;
    const div=document.createElement('div');div.className='plano';div.style.zIndex=i;const piezas=PLANOS[i].map(p=>{
      let nodo;if(p[0]==='bandera'){nodo=document.createElement('div');nodo.className='flamea';}else nodo=document.createElement('img');
      const img=nodo.tagName==='IMG'?nodo:nodo.appendChild(document.createElement('img'));img.alt='';img.decoding='async';img.src=blobs[p[0]];pone(nodo,p);div.append(nodo);return [nodo,p,img];});
    const m=montado[i]={div,piezas,puesto:false,listo:Promise.all(piezas.map(q=>q[2].decode().catch(()=>{})))};
    m.listo=m.listo.then(()=>{if(montado[i]!==m)return;div.style.opacity=0;el.append(div);m.puesto=true;if(reloj)anima(i);});
    return m.listo;
  }
  function anima(i){
    const m=montado[i];if(!m?.puesto||m.anim)return;const t0=i*PLANO,o={duration:PLANO+FUNDE*2,delay:t0,fill:'both'};m.div.style.opacity='';
    m.anim=[m.div.animate([{opacity:i?0:1},{opacity:1}],{duration:FUNDE,delay:t0,fill:'both'})];
    for(const [nodo,[n,,cuadros,curva,origen],img] of m.piezas){
      if(origen)nodo.style.transformOrigin=origen;if(cuadros)m.anim.push(nodo.animate(cuadros,{...o,easing:curva}));
      if(n==='bandera')m.anim.push(img.animate([{transform:'translateX(0)'},{transform:'translateX(-100%)'}],{duration:540,iterations:Infinity,easing:'steps(3,end)'}));
    }
    for(const a of m.anim){a.currentTime=reloj.currentTime;if(!andando)a.pause();}
  }
  function suelta(i){const m=montado[i];if(!m)return;montado[i]=null;(m.anim||[]).forEach(a=>a.cancel());m.piezas.forEach(q=>q[2].removeAttribute('src'));m.div.remove();}
  function pulso(){
    if(!andando)return;latido=requestAnimationFrame(pulso);const t=reloj.currentTime||0;
    for(let i=0;i<4;i++){if(t>=(i-1)*PLANO+200&&t<(i+1)*PLANO)monta(i);else if(t>(i+1)*PLANO+FUNDE+60)suelta(i);}
    if(t-(pulso.t||0)>120||t<pulso.t){pulso.t=t;avisa('timeupdate');}
  }
  const todas=()=>[reloj,...montado.flatMap(m=>m?.anim||[])].filter(Boolean);
  const api={
    DURA,T,PLANOS,archivos,trae,
    pone(nodo){el=nodo;},
    get lista(){return !!(reloj||montado[0]?.puesto);},
    get src(){return blobs?'capas':'';},
    get duration(){return DURA/1000;},get paused(){return !andando;},get ended(){return termino;},
    get currentTime(){return Math.min(DURA,reloj?.currentTime||0)/1000;},
    set currentTime(s){reloj?.cancel();reloj=null;termino=false;for(let i=1;i<4;i++)suelta(i);if(montado[0]?.anim){montado[0].anim.forEach(a=>a.cancel());montado[0].anim=null;}if(blobs)monta(0);},
    // Parte en el mismo toque: nada aquí espera permiso del navegador, a diferencia de un video.
    play(){
      if(!api.lista)return Promise.reject(new Error('la intro no ha llegado'));
      if(!reloj){termino=false;reloj=el.animate([{opacity:1},{opacity:1}],{duration:DURA,fill:'forwards'});reloj.onfinish=()=>{andando=false;termino=true;cancelAnimationFrame(latido);avisa('timeupdate');avisa('ended');};anima(0);}
      // `play` sobre una animación terminada la rebobina: esas se dejan.
      andando=true;todas().forEach(a=>{if(a.playState!=='finished')a.play();});cancelAnimationFrame(latido);latido=requestAnimationFrame(pulso);
      return reloj.ready.then(()=>{if(andando)avisa('playing');});
    },
    pause(){if(!andando)return;andando=false;cancelAnimationFrame(latido);todas().forEach(a=>{if(a.playState!=='finished')a.pause();});},
    // Terminada, se suelta lo abierto. Lo bajado queda en la memoria del navegador para verla otra vez.
    guarda(){api.pause();for(let i=0;i<4;i++)suelta(i);reloj?.cancel();reloj=null;},
    ajusta(){montado.forEach(m=>m?.piezas.forEach(([nodo,p])=>{const o=nodo.style.transformOrigin;pone(nodo,p);nodo.style.transformOrigin=o;}));},
    addEventListener:(...a)=>el.addEventListener(...a),get classList(){return el.classList;}
  };
  return api;
})();
