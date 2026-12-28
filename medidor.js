// 18Z · Medir este teléfono (B146). Se carga SOLO en el sitio de PRUEBAS, desde «ELEGIR NIVEL»: quien juega nunca lo baja.
//
// Un botón y el teléfono hace solo lo que antes había que anotar a mano en `plan/mediciones.csv` (fichas A06 a A10):
//   1 · arranques   diez, de a pares y sin sonido (el navegador solo lo permite con un toque, y aquí no toca nadie): uno sin nada guardado y otro con todo guardado. En cada uno, cuánto tarda la portada y cuánto una pelea.
//   2 · pelea       un minuto peleando solo, con especial incluido: cuántos cuadros por segundo da el bucle.
//   3 · quieto      lo mismo con movimiento reducido.
// Después pide lo único que necesita una persona (ficha A11): salir del juego treinta segundos y volver, desde tres partes.
// Al final muestra qué cumple y qué no, y lo manda por donde la persona quiera. Nada sale del teléfono solo.
//
// Se recarga a sí mismo, así que el avance vive en `sessionStorage`. No toca la partida guardada ni `localStorage`.
window.Medidor=(()=>{
  const K='18z.medidor.v1',Q=new URLSearchParams(location.search),numero=(k,d)=>{const n=Number(Q.get(k));return n>0?n:d;};
  const PARES=numero('pares',5),SEG=numero('seg',60),FUERA=numero('fuera',30);      // los mide la prueba con números chicos; quien mide de verdad no los toca
  const META={portada:1500,pelea:3000,fps:58,quieto:30};      // 58 y no 60: una pantalla de 60 Hz da 59,9 y la mediana se redondea
  const lee=()=>{try{return JSON.parse(sessionStorage.getItem(K));}catch{return null;}},guarda=e=>{try{sessionStorage.setItem(K,JSON.stringify(e));}catch{}},olvida=()=>{try{sessionStorage.removeItem(K);}catch{}};
  const espera=ms=>new Promise(r=>setTimeout(r,ms)),cuadro=()=>new Promise(r=>requestAnimationFrame(r));
  const cuando=async(f,ms)=>{const t=performance.now();while(!f()){if(performance.now()-t>ms)return false;await espera(16);}return true;};
  const med=(v,q=.5)=>{const o=v.filter(Number.isFinite).sort((a,b)=>a-b);return o.length?o[Math.min(o.length-1,Math.floor(o.length*q))]:null;};
  const tecla=(k,abajo)=>document.dispatchEvent(new KeyboardEvent(abajo?'keydown':'keyup',{key:k,bubbles:true,cancelable:true}));
  const va=extra=>location.replace('/?'+new URLSearchParams({niveles:1,medir:1,...(PARES!==5&&{pares:PARES}),...(SEG!==60&&{seg:SEG}),...(FUERA!==30&&{fuera:FUERA}),...extra}));

  /* ---------- lo que se ve ---------- */
  let caja=null;
  function pinta(html,chica=false){
    if(!caja){caja=document.createElement('div');caja.id='medidor';caja.setAttribute('role','status');for(const t of ['pointerdown','pointerup','touchend','click'])caja.addEventListener(t,e=>e.stopPropagation());document.body.append(caja);}
    caja.className=chica?'chica':'';caja.innerHTML=html;return caja;
  }
  const avance=(e,que)=>{const n=e.filas.length,k=Math.min(1,(n+(e.pelea?PARES:0)+(e.quieto?PARES:0))/(PARES*4));pinta(`<b>MIDIENDO</b><span>${que}</span><i style="--k:${k.toFixed(3)}"></i><em>No toques la pantalla. Tarda unos tres minutos.</em>`,true);};

  /* ---------- 1 · arranques ---------- */
  // «Frío» se comprueba, no se supone: vale si el guion del juego de verdad vino de la red.
  const vinoDeLaRed=()=>performance.getEntriesByType('resource').some(r=>/demo\.js/.test(r.name)&&r.transferSize>0);
  async function limpia(){
    try{for(const r of await navigator.serviceWorker?.getRegistrations?.()||[])await r.unregister();for(const c of await caches.keys())await caches.delete(c);}catch{}
    try{await fetch('/limpia.txt',{cache:'no-store'});}catch{}      // el servidor pide vaciar la caché de archivos (Clear-Site-Data: "cache"). Nunca la de partidas
  }
  // La portada no puede verse antes del primer cuadro que el navegador dice haber mostrado: manda el mayor de los dos.
  async function arranque(e){
    const frio=e.filas.length%2===0;avance(e,`Arranque ${e.filas.length+1} de ${PARES*2}`);
    await cuando(()=>MEDIDA.datos.portada!=null&&!$('cta').disabled,20000);const control=Math.round(performance.now());
    const hz=[];let t=await cuadro();for(let i=0;i<24;i++){const n=await cuadro();hz.push(n-t);t=n;}
    laboratorio18.punto='medir';const t0=performance.now();Arena.open(GRILLA.find(h=>h.id==='tatan'),'alameda');
    const entro=await cuando(()=>Arena.state.mode==='fight'&&Arena.state.steps>0,20000);
    e.filas.push({frio,red:vinoDeLaRed(),fcp:MEDIDA.datos.fcp,portada:Math.max(MEDIDA.datos.portada,MEDIDA.datos.fcp||0),control,pelea:entro?Math.round(performance.now()-t0):null,hz:Math.round(1000/med(hz)),err:MEDIDA.datos.errores.length});guarda(e);
    if(e.filas.length<PARES*2){if(e.filas.length%2===0)await limpia();va({n:e.filas.length});}
    else va({n:'pelea'});
  }

  /* ---------- 2 y 3 · un minuto de pelea ---------- */
  async function minuto(e,cual){
    avance(e,cual==='pelea'?'Un minuto de pelea':'Un minuto con movimiento reducido');await cuando(()=>MEDIDA.datos.portada!=null&&!$('cta').disabled,20000);
    laboratorio18.punto='medir';await Arena.open(GRILLA.find(h=>h.id==='tatan'),'alameda');if(!await cuando(()=>Arena.state.mode==='fight',20000)){e[cual]={error:'no abrió la pelea'};guarda(e);return;}
    await espera(500);MEDIDA.datos.cuadros.length=0;const fin=performance.now()+SEG*1000;let k=0,poderes=0,antes=Arena.state.kills;
    while(performance.now()<fin){
      const s=Arena.state,c=k++%30;
      if(s.mode==='lectura'){tecla('Enter',true);tecla('Enter',false);}
      else if(s.mode!=='fight'){laboratorio18.punto='medir';if(s.mode!=='loading'&&s.mode!=='ready'){$('exit').click();await espera(60);await Arena.open(GRILLA.find(h=>h.id==='tatan'),'alameda');}}
      else if(c<11){if(!c){tecla('ArrowRight',false);tecla('a',true);poderes++;}if(c===10)tecla('a',false);}      // mantiene el puño hasta que sale el especial
      else{tecla('ArrowRight',true);const b=c%3?'a':'s';tecla(b,true);setTimeout(()=>tecla(b,false),40);}
      await espera(130);
    }
    for(const q of ['ArrowRight','a','s'])tecla(q,false);
    const v=MEDIDA.datos.cuadros.slice();e[cual]={fps:v.length?Math.round(1000/med(v)):null,p95:+(med(v,.95)||0).toFixed(1),peor:+Math.max(0,...v).toFixed(1),lentos:v.filter(q=>q>50).length,cuadros:v.length,poderes,bajas:Arena.state.kills-antes,mb:Arena.peso?.()??null,err:MEDIDA.datos.errores.slice(0,3)};guarda(e);
  }

  /* ---------- 4 · salir y volver ---------- */
  const ESCENAS=[['portada','desde la portada'],['carga','cargando el puño'],['frenada','frenando el tren']];
  async function escena(id){
    if(Arena.state.mode!=='off'){$('exit').click();await espera(80);}
    if(id==='portada')return true;
    laboratorio18.punto=id==='carga'?'medir':'cabina';await Arena.open(GRILLA.find(h=>h.id==='tatan'),id==='carga'?'alameda':'linea2');const ok=await cuando(()=>Arena.state.mode==='fight',20000);if(ok&&id==='carga'){await espera(300);tecla('a',true);}return ok;
  }
  async function salida(e,i){
    const [id,donde]=ESCENAS[i];pinta(`<b>SALIDA ${i+1} DE 3</b><span>Preparando…</span>`,true);if(!await escena(id)){e.salidas[i]={id,seg:0,mal:['no abrió']};guarda(e);return;}
    pinta(`<b>SALIDA ${i+1} DE 3 · ${donde}</b><span>Sal a la pantalla de inicio, espera ${FUERA} segundos y vuelve.</span>`,true);
    const foto=()=>{const s=Arena.state;return {mode:s.mode,steps:s.steps,sector:s.sector,camara:s.camera};},errores=MEDIDA.datos.errores.length;let f0=null,t0=0;
    await new Promise(r=>{const f=()=>{if(document.hidden){f0=foto();t0=Date.now();}else if(t0){document.removeEventListener('visibilitychange',f);r();}};document.addEventListener('visibilitychange',f);});
    const seg=Math.round((Date.now()-t0)/1000);await espera(900);const s=Arena.state,mal=[];tecla('a',false);
    if(id!=='portada'){if(s.mode!=='pause')mal.push('no volvió en pausa');if(s.steps>f0.steps+2)mal.push('la pelea siguió sola');if(s.charge>0)mal.push('quedó cargando');if(s.sector!==f0.sector||Math.abs((s.camera||0)-(f0.camara||0))>1)mal.push('cambió de lugar');}
    else if(!$('title').classList.contains('ready'))mal.push('no volvió a la portada');
    if(MEDIDA.datos.errores.length>errores)mal.push('hubo un error');
    if(seg<FUERA)return `Fueron ${seg} segundos. Hacen falta ${FUERA}.`;
    e.salidas[i]={id,seg,mal};guarda(e);
  }

  /* ---------- el resultado ---------- */
  function equipo(){const u=navigator.userAgent,v=/OS (\d+[_.]\d+)/.exec(u)||/Android (\d+(?:\.\d+)?)/.exec(u);return {aparato:/iPhone|iPad/.exec(u)?.[0]||(/Android/.test(u)?(/;\s*([^;)]+?)\s*(?:Build|\))/.exec(u)?.[1]||'Android'):'Computador'),sistema:(/iPhone|iPad/.test(u)?'iOS ':/Android/.test(u)?'Android ':'')+(v?v[1].replace('_','.'):''),
    navegador:/CriOS|Chrome/.test(u)?'Chrome '+(/(?:CriOS|Chrome)\/(\d+)/.exec(u)?.[1]||''):/Safari/.test(u)?'Safari '+(/Version\/([\d.]+)/.exec(u)?.[1]||''):'otro',modo:matchMedia('(display-mode: standalone),(display-mode: fullscreen)').matches||navigator.standalone?'app instalada':'navegador',red:navigator.connection?.downlink||'',lat:navigator.connection?.rtt||''};}
  // Cada línea: ficha, qué se midió, si cumple (true, false o null: no se pudo saber) y el dato.
  function juicio(e){
    const F=e.filas,frios=F.filter(f=>f.frio&&f.red),cal=F.filter(f=>!f.frio),peor=(l,k)=>l.length?Math.max(...l.map(f=>f[k]??1e9)):null,s=n=>n==null?'—':n>=1e9?'falló':(n/1000).toFixed(1).replace('.',',')+' s',S=e.salidas||[];
    const hayQuieto=e.quieto?.fps!=null,hayPelea=e.pelea?.fps!=null,L=[];
    L.push(['A06 y A07','Arranques, sin sonido',F.length>=PARES*2?frios.length===PARES?true:null:false,`${frios.length} sin nada guardado y ${cal.length} con todo guardado`]);
    L.push(['A08','Portada en menos de 1,5 s',frios.length?peor(F.filter(f=>!f.frio||f.red),'portada')<META.portada:cal.length?peor(cal,'portada')<META.portada&&null:null,`peor: ${s(peor(frios,'portada'))} la primera vez, ${s(peor(cal,'portada'))} después`]);
    L.push(['A09','Pelea en menos de 3 s',cal.length?peor(cal,'pelea')<META.pelea:null,`peor: ${s(peor(cal,'pelea'))}`]);
    L.push(['A10','60 cuadros, y 30 con movimiento reducido',hayPelea&&hayQuieto?e.pelea.fps>=META.fps&&e.quieto.fps>=META.quieto:null,`${e.pelea?.fps??'—'} y ${e.quieto?.fps??'—'} · ${e.pelea?.lentos??'—'} tirones`]);
    L.push(['A11','Salir y volver',S.filter(Boolean).length===3?S.every(q=>!q.mal.length)&&e.raro!=='sí':null,S.filter(Boolean).length?S.map((q,i)=>q?ESCENAS[i][0]+': '+(q.mal.join(', ')||'bien'):'').filter(Boolean).join(' · ')+(e.raro?` · sonido raro: ${e.raro}`:''):'falta hacerlo']);
    return L;
  }
  function texto(e){
    const q=equipo(),d=new Date(e.t),f=d.toISOString().slice(0,10),b=/v=(\d+)/.exec(document.querySelector('script[src*="demo.js"]')?.src||'')?.[1]||'?',L=[`18Z · MEDICIÓN · B${b} · ${f}`,`${q.aparato} · ${q.sistema} · ${q.navegador} · ${q.modo} · ${innerWidth}x${innerHeight} · ${med(e.filas.map(f=>f.hz))||'?'} Hz`];
    for(const [a,n,ok,dato] of juicio(e))L.push(`${ok===true?'SÍ':ok===false?'NO':'??'} · ${a} · ${n}: ${dato}`);
    for(const k of ['pelea','quieto'])if(e[k])L.push(`${k}: ${JSON.stringify(e[k])}`);
    L.push('--- plan/mediciones.csv');const c=v=>v==null?'':String(v).replace(/,/g,';');
    e.filas.forEach((r,i)=>L.push([f,b,q.aparato,q.sistema,q.navegador,q.modo,r.hz,q.red,q.lat,'sin sonido','no',r.frio?(r.red?'frío':'frío sin confirmar'):'caliente',i+1,'tatan',r.fcp,r.portada,'',r.pelea,r.control,'','','','','','',r.err,'medidor',''].map(c).join(',')));
    for(const [k,rm] of [['pelea','no'],['quieto','sí']])if(e[k])L.push([f,b,q.aparato,q.sistema,q.navegador,q.modo,'',q.red,q.lat,'sin sonido',rm,'','','tatan','','','','','',e[k].fps,'',e[k].p95,e[k].peor,'','',e[k].err?.length||0,`minuto de pelea; ${e[k].lentos} cuadros sobre 50 ms; ${e[k].bajas} bajas`,''].map(c).join(','));
    (e.salidas||[]).forEach(r=>r&&L.push([f,b,q.aparato,q.sistema,q.navegador,q.modo,'','','','','no','','','tatan','','','','','','','','','',r.id,1,r.mal.length,`${r.seg} s fuera; ${r.mal.join('; ')||'bien'}`,''].map(c).join(',')));
    return L.join('\n');
  }
  function resultado(e,aviso=''){
    const L=juicio(e),faltan=[0,1,2].filter(i=>!e.salidas?.[i]),t=texto(e);
    const c=pinta(`<h2>${L.every(l=>l[2])?'TODO CUMPLE':faltan.length?'YA CASI':'LISTO'}</h2><ul>${L.map(l=>`<li class="${l[2]===true?'si':l[2]===false?'no':'nose'}"><b>${l[1]}</b><span>${l[3]}</span></li>`).join('')}</ul>${aviso?`<p>${aviso}</p>`:''}
      <div>${faltan.length?`<button id="medSalir">SALIDA ${faltan[0]+1} DE 3</button>`:e.raro?'':'<p>¿La música sonó doble o rara al volver?</p><button data-raro="no">NO</button><button data-raro="sí">SÍ</button>'}<button id="medEnviar">ENVIAR</button><button id="medFuera">TERMINAR</button></div>`);
    c.querySelector('#medSalir')?.addEventListener('click',async()=>{resultado(e,await salida(e,faltan[0])||'');});
    for(const b of c.querySelectorAll('[data-raro]'))b.onclick=()=>{e.raro=b.dataset.raro;guarda(e);resultado(e);};
    c.querySelector('#medEnviar').onclick=async ev=>{const b=ev.currentTarget;try{if(navigator.share)await navigator.share({title:'Medición de 18Z',text:t});else{await navigator.clipboard.writeText(t);b.textContent='COPIADO';}}catch(x){if(x?.name!=='AbortError'){try{await navigator.clipboard.writeText(t);b.textContent='COPIADO';}catch{b.textContent='SACA UNA CAPTURA';}}}};
    c.querySelector('#medFuera').onclick=()=>{olvida();location.assign('/');};
  }

  async function parte(){guarda({v:1,t:Date.now(),filas:[],pelea:null,quieto:null,salidas:[]});await limpia();va({n:0});}
  async function sigue(){
    const e=lee();if(!e||e.v!==1){va({medir:''});return;}
    if(e.filas.length<PARES*2)return arranque(e);
    if(!e.pelea){await minuto(e,'pelea');return va({n:'quieto',quieto:1});}
    if(!e.quieto){await minuto(e,'quieto');return va({n:'fin'});}
    resultado(e);
  }
  return {parte,sigue,juicio,texto,lee};
})();
if(new URLSearchParams(location.search).get('medir')==='1')Medidor.sigue();
