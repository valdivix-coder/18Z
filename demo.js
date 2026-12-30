/* 18Z · primera arena. Las posiciones están en unidades de un escenario de 960 × 540. */
window.Arena = (() => {
  const panel = $('arena');let ctx = $('fight').getContext('2d');
  const pad = $('pad'), report = $('report');
  const keys = new Set();
  let gesto = null;       // R12: se crea mas abajo; clearInput lo consulta antes si hace falta
  // R11. Coordenadas CSS y dueños estables. R12 la conecta a la superficie del
  // juego junto con el clasificador de ataques; el esquema «Gestos» es OPCIONAL
  // (se elige en la pausa) y «Botones» sigue siendo el predeterminado.
  function crearPulgar(){
    let movimiento=null,accion=null;
    const vector={x:0,y:0};
    const dentro=(r,x,y)=>Number.isFinite(x)&&Number.isFinite(y)&&
      x>=r.left+12&&x<=r.right-12&&y>=r.top+12&&y<=r.bottom-12;
    function end(id){
      if(movimiento?.id===id){movimiento=null;vector.x=vector.y=0;}
      if(accion?.id===id)accion=null;
    }
    function begin(id,x,y,rect,lefty=false,excluido=false){
      if(excluido||movimiento?.id===id||accion?.id===id)return false;
      const r={left:rect.left,top:rect.top,right:rect.right,bottom:rect.bottom};
      if(!Object.values(r).every(Number.isFinite)||r.right-r.left<=24||r.bottom-r.top<=24||!dentro(r,x,y))return false;
      const esMovimiento=(x<(r.left+r.right)/2)!==lefty;
      if(esMovimiento?movimiento:accion)return false;
      const contacto={id,x,y,r,activo:false};
      if(esMovimiento)movimiento=contacto;else accion=contacto;
      return true;
    }
    function move(id,x,y){
      const c=movimiento?.id===id?movimiento:accion?.id===id?accion:null;
      if(!c)return false;
      if(!dentro(c.r,x,y)){end(id);return false;}
      if(c!==movimiento)return true;
      let vx=x-c.x,vy=y-c.y,d=Math.hypot(vx,vy);
      if(d>44){c.x=x-vx/d*44;c.y=y-vy/d*44;vx=x-c.x;vy=y-c.y;d=44;}
      if(d<=5)c.activo=false;else if(d>=8)c.activo=true;
      const intensidad=c.activo?Math.min(1,(d-5)/31):0;
      vector.x=d?vx/d*intensidad:0;vector.y=d?vy/d*intensidad:0;
      return true;
    }
    const copia=c=>c?{id:c.id,x:c.x,y:c.y}:null;
    return {begin,move,end,reset(){movimiento=accion=null;vector.x=vector.y=0;},
      get vector(){return {...vector};},get snapshot(){return {move:copia(movimiento),action:copia(accion)};}};
  }
  /* ---------- R12 · clasificador de la zona de accion ----------
     Un contacto produce COMO MAXIMO UNA intencion. Reloj: los pasos fijos de la simulacion, nunca los
     cuadros dibujados. Umbrales de partida para la prueba (GESTOS · R12), no mediciones del publico:
       barrido  ≤15 pasos, ≥28 px, eje dominante ≥1,35 veces el otro   (se ejecuta EN CUANTO se cumple)
       toque    soltar en 1–15 pasos (menos de un paso cuenta 1), excursion maxima ≤12 px
       mantener desde el paso 16 con excursion ≤12 px (se cuenta desde el apoyo original)
       indeterminado: diagonal sin predominio, excursion >12 sin barrido valido al paso 15, o soltar
                      antes de completar una carga → se cancela sin ataque (pista tras 2 fallos seguidos)
     La posicion final se procesa ANTES de decidir un toque y la excursion maxima se conserva aunque se
     vuelva al origen. En el paso 15 un barrido valido se acepta antes de evaluar la suelta. Mantenido
     despues del 15, nunca se reconvierte en un barrido tardio. */
  const UMBRAL_GESTO={toque:15,barrido:28,razon:1.35,excursion:12,mantener:16};
  function crearClasificador(){
    let c=null,fallos=0,pistaDada=false;
    function barrido(k,paso){
      const t=paso-k.paso0;
      if(t>UMBRAL_GESTO.toque)return null;
      if(Math.hypot(k.dx,k.dy)<UMBRAL_GESTO.barrido)return null;
      const ax=Math.abs(k.dx),ay=Math.abs(k.dy);
      if(ax>=UMBRAL_GESTO.razon*ay)return k.dx<0?'izquierda':'derecha';
      if(ay>=UMBRAL_GESTO.razon*ax)return k.dy<0?'arriba':'abajo';
      return null;                                       // diagonal sin predominio
    }
    function mide(k,x,y){
      k.dx=x-k.x0;k.dy=y-k.y0;
      k.exc=Math.max(k.exc,Math.hypot(k.dx,k.dy));
    }
    function malogro(k){
      k.estado='indeterminado';fallos++;
      const pista=fallos>=2&&!pistaDada;if(pista)pistaDada=true;
      return {tipo:'indeterminado',id:k.id,pista};
    }
    function apoyar(id,x,y,paso){
      if(c)return false;                                  // un contacto de accion a la vez
      c={id,x0:x,y0:y,paso0:paso,dx:0,dy:0,exc:0,estado:'abierto'};
      return true;
    }
    function mover(id,x,y,paso){
      if(!c||c.id!==id||c.estado!=='abierto')return [];
      mide(c,x,y);
      const d=barrido(c,paso);
      if(d){c.estado='resuelto';fallos=0;return [{tipo:'barrido',id,dir:d}];}
      return [];
    }
    function tick(paso){
      if(!c||c.estado!=='abierto')return [];
      const t=paso-c.paso0;
      if(t>=UMBRAL_GESTO.mantener){
        if(c.exc<=UMBRAL_GESTO.excursion){c.estado='mantenido';fallos=0;return [{tipo:'mantener',id:c.id,desde:t}];}
        return [malogro(c)];                              // paso 15 sin barrido valido y con excursion
      }
      return [];
    }
    function soltar(id,x,y,paso){
      if(!c||c.id!==id)return [];
      const k=c;
      if(k.estado==='abierto')mide(k,x,y);                // la posicion final, antes de decidir
      const out=[];
      if(k.estado==='abierto'){
        const d=barrido(k,paso);                           // en el 15 el barrido valido va antes que la suelta
        const t=Math.max(1,paso-k.paso0);
        if(d){fallos=0;out.push({tipo:'barrido',id,dir:d});}
        else if(k.exc<=UMBRAL_GESTO.excursion&&t<=UMBRAL_GESTO.toque){fallos=0;out.push({tipo:'toque',id});}
        else if(k.exc<=UMBRAL_GESTO.excursion){out.push({tipo:'mantener',id,desde:t},{tipo:'fin-mantener',id});fallos=0;}
        else out.push(malogro(k));
      }else if(k.estado==='mantenido')out.push({tipo:'fin-mantener',id});
      else if(k.estado==='resuelto')out.push({tipo:'fin',id});
      c=null;
      return out;
    }
    // Pausa, panel, cambio de escena, salida del marco o cancelacion del sistema: se borra el gesto
    // SIN convertir el final en golpe. `silencioso` = no cuenta como intento fallido.
    function cancelar(id){
      if(!c||(id!==undefined&&c.id!==id))return [];
      const k=c;c=null;
      return k.estado==='mantenido'?[{tipo:'fin-mantener',id:k.id,cancelado:true}]:[];
    }
    // El danio que interrumpe una carga la cancela, pero el contacto sigue hasta soltar sin producir ataque.
    function interrumpir(){
      if(!c||c.estado!=='mantenido')return [];
      c.estado='cancelado';return [{tipo:'fin-mantener',id:c.id,cancelado:true}];
    }
    // Un especial ya lanzado consume el contacto: soltar despues no produce nada.
    function consumir(){if(c&&c.estado==='mantenido')c.estado='resuelto';}
    return {apoyar,mover,tick,soltar,cancelar,interrumpir,consumir,
      get contacto(){return c?{id:c.id,estado:c.estado,paso0:c.paso0,exc:c.exc}:null;},
      get fallos(){return fallos;}};
  }
  const coach=$('coach'), touch=matchMedia('(pointer:coarse)');
  for(const id of ['assist','leftHand']){
    $(id).checked=prefs.get(id)==='1';
    $(id).onchange=()=>{prefs.set(id,$(id).checked?'1':'0');A.pick();};
  }
  const buttons=['hit','kick','dodge','grab'];
  const MANDOS_X={dedo:[['hit',74],['kick',191],['dodge',302],['grab',243]],teclado:[['hit',215],['kick',133],['dodge',51],['grab',133]]};      // centro de cada mando, medido desde su borde: para aclararlo cuando alguien pasa por detras
  const throwTime=20;
  let route=null;
  // La pata de campaña que se está jugando. Las dos —la Alameda y la Línea 1—
  // cumplen el mismo contrato (`create/travel/back/front/sectors/...`), así que
  // este archivo no sabe en cuál está: pregunta a `via` y ya. Es lo que hace
  // que la etapa C no tenga que volver a tocar el motor.
  let via=Alameda;
  // C04: registro de escenarios, resuelto SIEMPRE por ID. `true` es la Campaña
  // desde la portada (la Alameda). Un valor desconocido NO cae en la Alameda:
  // antes `campaign==='metro'?Metro:Alameda` mandaba cualquier otra cosa a
  // reiniciarla, y con un escenario mas eso habria borrado el avance de otro.
  const VIAS={alameda:Alameda,metro:Metro,combinacion:Combinacion,linea2:Linea2,ramadas:Ramadas,fonda:Fonda};
  const viaDe=c=>c===true?Alameda:Object.hasOwn(VIAS,c)?VIAS[c]:null;
  let pasando=false;
  let repite=null;      // lo que se pidio abrir y todavia no abre: REINTENTAR lo repite tal cual (un recibo no es una campaña nueva)
  /* ---------- R08 · V5 · recibo de traspaso ----------
     Alameda, Linea 2 y Ramadas liberan su guardado al mostrar el resultado, y el destino solo se escribe
     al pulsar continuar: cerrar en medio dejaba a la persona sin puente. Antes de liberar se persiste por
     heroe un RECIBO versionado (origen, destino, semilla posterior al bono, resultado e identificador de
     cierre). No vuelve jugable la fase terminada: solo permite RETOMAR EL RESULTADO, sin recalcular ni pagar
     otro bono. El destino guarda el identificador en la MISMA escritura; solo entonces se retira el recibo. */
  const Recibo=(()=>{
    const key='18z.recibo.v1.';
    const ent=(x,a,b)=>Number.isInteger(x)&&x>=a&&x<=b;
    const txt=(x,n)=>typeof x==='string'&&x.length>0&&x.length<=n;
    function valido(r,h){
      if(!r||r.v!==1||r.hero!==h||!txt(r.id,40))return false;
      if(!Object.hasOwn(VIAS,r.origen)||!VIAS[r.origen].sigue||VIAS[r.origen].conserva||VIAS[r.origen].sigue!==r.destino||!VIAS[r.destino])return false;
      const s=r.semilla,z=r.resultado;
      return !!s&&ent(s.hp,1,100)&&ent(s.lives,1,3)&&ent(s.kills,0,999)&&ent(s.score,0,999999)&&ent(s.best,0,200)
        &&typeof s.assist==='boolean'&&Number.isFinite(s.elapsed)&&s.elapsed>=0&&s.elapsed<86400
        &&!!z&&txt(z.titulo,80)&&txt(z.cuerpo,500)&&typeof z.share==='boolean';
    }
    function leer(h){
      let crudo=null;
      try{crudo=localStorage.getItem(key+h);}catch{return null;}
      if(crudo==null)return null;
      try{
        const r=JSON.parse(crudo);
        if(valido(r,h)){r.semilla.eq=Equipo.sanear(r.semilla.eq);return r;}
      }catch{}
      try{localStorage.removeItem(key+h);}catch{}     // corrupto: no se puede usar y no debe estorbar
      return null;
    }
    function escribir(r){
      try{localStorage.setItem(key+r.hero,JSON.stringify(r));return leer(r.hero)?.id===r.id;}catch{return false;}
    }
    function borrar(h,id){
      try{const r=leer(h);if(r&&(id===undefined||r.id===id))localStorage.removeItem(key+h);}catch{}
    }
    // El recibo vigente de ese heroe. Si el destino ya lo tiene vinculado (se cerro entre las dos
    // escrituras), se retira sin tocar el progreso del destino.
    function pendiente(h){
      const r=leer(h);
      if(!r)return null;
      if(VIAS[r.destino].load(h)?.cierre===r.id){borrar(h,r.id);return null;}
      return r;
    }
    const nuevoId=()=>Date.now().toString(36)+Math.random().toString(36).slice(2,8);
    return {escribir,borrar,pendiente,nuevoId};
  })();
  /* ---------- LA VÍSPERA · leer con el juego detenido ----------
     Los textos y su dibujo viven en `game/historia.js`; aqui se decide CUANDO se abren. Mientras se lee el modo es
     `lectura`: el bucle no corre, asi que no hay pasos, daño ni reloj. Un toque avanza una pagina.
     Se abren solas una vez por personaje: los noticieros al empezar una campaña nueva, el televisor y el kiosko al
     pasar sin enemigos. El papel de Paco Zombie es obligatorio y su estado (`safe.papel`) viaja en el guardado:
     cae al suelo, se ve, y se lee con su boton (B138; antes se abria solo al pisarlo). */
  const memoVisto=new Map(),PAPEL_Y=424,papelX=()=>route.papelX??Alameda.boca-38;
  const visto=h=>{try{const v=JSON.parse(localStorage.getItem('18z.visto.v1.'+h));if(v&&typeof v==='object')return v;}catch{}return memoVisto.get(h)||{};};
  function marcaVisto(k){const v={...visto(hero.id),[k]:1};memoVisto.set(hero.id,v);try{localStorage.setItem('18z.visto.v1.'+hero.id,JSON.stringify(v));}catch{}}
  const leidas=k=>{try{const v=JSON.parse(localStorage.getItem('18z.'+k+'.v1'));return Array.isArray(v)?v.filter(x=>typeof x==='string'):[];}catch{return [];}};
  const anota=(k,id)=>{try{localStorage.setItem('18z.'+k+'.v1',JSON.stringify([...new Set([...leidas(k),id])]));}catch{}};
  let deVuelta='fight';
  function leer(paginas,alFin,saltable=true,destino=null){
    if(mode==='off'||Historia.abierta)return false;
    deVuelta=destino||(mode==='pause'?'pause':'fight');
    cancelAnimationFrame(frame);frame=0;clearInput();mode='lectura';
    $('mirar').hidden=true;stage.classList.add('leyendo');
    coach.hidden=true;$('equip').hidden=true;$('pause').disabled=true;
    for(const id of ['pad',...buttons])$(id).hidden=true;
    if(deVuelta!=='pause')report.hidden=true;
    A.paused=true;A.level();
    Historia.abrir($('lectura'),paginas,{saltable,alVer:p=>{
      if(p.tele)A.estatica(p.id==='corte'?1.1:.42);else A.fx(p.tipo==='diario'?'swish':'sweep');
      if(p.tipo==='diario'&&!p.extra)anota('portadas',p.id);else if(p.tipo==='tele')anota('tele',p.id);
      if(p.id==='ajuste')A.motivo3(0);
      const ruge={plaza:[2700,.8],estudio:[900,.7],cadena:[1300,.86],papel:[500,.6]}[p.id];
      if(ruge)setTimeout(()=>{if(Historia.pagina===p.id)A.voice(11,620,ruge[1],.5,true);},ruge[0]);
    },alFin:()=>{alFin?.();cierraLectura();}});
    return true;
  }
  function cierraLectura(){
    stage.classList.remove('leyendo');
    if(deVuelta==='pause'){mode='pause';$('retry').focus({preventScroll:true});return;}
    if(deVuelta==='final'){muestraFinal();return;}
    debt=0;resume();
    if(document.hidden||innerHeight>innerWidth*1.02)pause();
  }
  // La introduccion sale solo en una campaña NUEVA de la Alameda. Se marca al terminar o saltar: un corte la repite.
  function abreVispera(){
    if(!route||route.via!=='alameda'||route.safe.index!==0||route.safe.kills!==0||route.safe.score!==0||visto(hero.id).intro)return false;
    return leer(Historia.intro(hero),()=>marcaVisto('intro'));
  }
  // La carta sale del bolsillo cuando Paco termina de desplomarse y planea hasta el suelo: recien ahi se puede leer.
  const CARTA={sale:26,cae:54},cartaEnSuelo=()=>route?.safe.index===5&&!route.safe.papel&&(route.papelT==null||steps-route.papelT>=CARTA.sale+CARTA.cae);
  // B142 · la estatua viviente: se le deja un billete con el mismo botón de leer y de ver, también en plena pelea. `Estatua` (game/estatua.js) lleva el saludo.
  const frenteEstatua=()=>active()&&route?.via==='alameda'&&!route.stairs&&!Estatua.saluda(route.estatua)&&Estatua.cerca(route.cam+p.x,p.y);
  function dejaBillete(){route.propina++;Estatua.deja(route.estatua);route.estatua.de={x:p.x+p.face*30,y:p.y-96*hondo(p.y)};p.missUntil=0;}
  function estatuaTick(){
    if(route?.via!=='alameda')return;
    const s=Estatua.paso(route.estatua);if(s&&s!=='termina')A.fx(s,Estatua.LUGAR.x-route.cam);
  }
  function lugarLectura(){
    if(frenteEstatua()&&Alameda.billetes(route).length)return 'estatua';
    if(!active()||!route||route.via!=='alameda'||route.locked||route.stairs||foes.length||reserve.length)return '';
    const w=route.cam+p.x,m=Alameda.muro;
    if(cartaEnSuelo()&&Math.abs(w-papelX())<82&&Math.abs(p.y-PAPEL_Y)<62)return 'papel';
    if(w>=1235&&w<=1500)return 'tele';
    if(w>=m.x-120&&w<=m.x+m.w+60)return 'kiosco';
    return '';
  }
  function mirar(){
    const id=lugarLectura();
    if(!id)return;
    if(id==='estatua'){dejaBillete();return;}
    if(id==='papel'){leer(Historia.papel(hero),()=>{route.safe.papel=true;route.respiro=75;checkpoint();notice('NUEVO OBJETIVO   /   BAJA AL METRO',90);},false);return;}
    leer(id==='tele'?Historia.tele(hero):Historia.kiosco(Alameda.portadas,hero),()=>marcaVisto(id));
  }
  alConfirmar($('mirar'),mirar);
  function lecturaTick(){
    const id=lugarLectura(),boton=$('mirar');
    boton.hidden=!id;
    const clave=id==='estatua'?id+Alameda.billetes(route)[0]:id;boton.classList.toggle('pelea',!!id&&!!route?.locked);
    if(id&&boton.dataset.lugar!==clave){
      boton.dataset.lugar=clave;
      boton.textContent=(dedo()?'':'ESPACIO  ·  ')+({tele:'VER TRANSMISIÓN',kiosco:'LEER PORTADAS',papel:'LEER LA CARTA',estatua:'DEJAR $'+Alameda.billetes(route)[0]})[id];
    }
    if(route?.papelT!=null&&!route.safe.papel&&steps-route.papelT===CARTA.sale+CARTA.cae)A.fx('carta',papelX()-route.cam);
  }
  $('lectura').onclick=e=>{e.stopPropagation();wakeAudio();if(e.target.id==='lecSalta')Historia.saltar();else if(e.target.id==='lecExtra')Historia.verExtra();else Historia.avanzar();};
  // Solo en el selector temporal. Previsualizar la nota nunca concede la pista.
  if(laboratorio18){
    const boton=document.createElement('button');
    boton.id='verNota';boton.type='button';boton.textContent='VER NOTA';
    boton.onclick=()=>{if(mode==='pause')leer(Historia.papel(hero).slice(0,1),null,false);};
    $('relee').append(boton);
  }
  $('verNoticias').onclick=()=>{if(mode==='pause')leer(Historia.intro(hero));};
  $('verPortadas').onclick=()=>{if(mode==='pause')leer(Historia.kiosco(Alameda.portadas,hero));};
  // Adonde sigue la campaña desde aqui, si esa etapa esta abierta.
  const siguiente=()=>via.sigue&&etapaAbierta(via.sigue)?via.sigue:null;
  // STAGE 1 CLEAR: la misma cuenta de siempre, con presentacion propia. `#stats` sigue ahi para lectores de pantalla.
  // B158: detrás, el lugar al que se llegó, pintado por el ilustrador. La Gran Fonda no está en la lista: su final sigue como estaba.
  const FONDOS={alameda:'alameda',linea2:'metro',ramadas:'ramadas'},fondoCierre=()=>FONDOS[Object.keys(VIAS).find(k=>VIAS[k]===via)];
  function pintaCierre(){
    const donde=fondoCierre();if(donde)report.dataset.fondo=donde;
    if(via!==Alameda&&via!==Linea2&&!route.final)return;
    const f=(a,b,c='')=>'<p class="'+c+'"><span>'+a+'</span><span>'+b+'</span></p>';
    report.classList.add('cierre');
    $('cierreFoto').src='assets/p-'+hero.id+'.webp';
    if(route.final){
      const con=GRILLA.filter(h=>h.power&&h.id!=='eltono'),van=con.filter(h=>Finales.leer(h.id).victoria).length;
      $('cierreTabla').innerHTML=f('ZOMBIES',kills)+f('TIEMPO',Math.floor(now/60)+':'+String(Math.floor(now%60)).padStart(2,'0'))
        +f('BONO POR SALUD',route.final.bono)+f('GANASTE CON',van+' / '+con.length)
        +f('PUNTAJE',String(score).padStart(6,'0'),'t');
      $('cierreNota').textContent=!Finales.leer('eltono').alterno?'Dicen que El Toño tiene otro final…':van<con.length?'Falta ganar con '+(con.length-van)+' más':'Ganaste con todos. ¡Viva el 18!';
      return;
    }
    if(via===Linea2){
      $('cierreTabla').innerHTML=f('¡DETUVISTE EL TREN!','✓')+f('ESTACIÓN','PARQUE O’HIGGINS')
        +f('ZOMBIES',kills)+f('TIEMPO',Math.floor(now/60)+':'+String(Math.floor(now%60)).padStart(2,'0'))
        +f('PUNTAJE',String(score).padStart(6,'0'),'t');
      $('cierreNota').textContent=siguiente()?'Sigue las luces de las ramadas…':'CONTINUARÁ… Pronto, las ramadas.';
      return;
    }
    const plata=route.vueltoOk?Alameda.VUELTO_MAX:Alameda.vuelto(route);
    $('cierreNota').textContent='Próxima parada: Parque O’Higgins';
    $('cierreTabla').innerHTML=f('ZOMBIES',kills)+f('TIEMPO',Math.floor(now/60)+':'+String(Math.floor(now%60)).padStart(2,'0'))
      +f('VUELTO RESCATADO','$'+String(plata).replace(/\B(?=(\d{3})+$)/g,'.'))+f('PISTAS LEÍDAS',Math.min(12,leidas('portadas').length+leidas('tele').length+1)+' / 12')
      +f('PUNTAJE',String(score).padStart(6,'0'),'t');
  }
  // R14: el botin del decorado se recoge al pasar (38 en x, 24 en y). B137: la comida, siempre, y desde un poco mas lejos.
  function recogeBotin(){
    if(!route||mode!=='fight'||route.stairs)return;
    for(const g of via.recoger?.(route,route.cam+p.x,p.y)||[]){
      if(g.k!=='peso'){come(g.k==='pan'?'pan':'botiquin',g.v,g.x-route.cam,g.y);continue;}
      A.coin();
      bursts.push({x:g.x-route.cam,y:g.y-40,color:'#ffcf61',life:.2});
      if(!(route.banner>0))notice('VUELTO RESCATADO   /   +$'+g.v,70);
    }
  }
  // B139 · Los mandos no llevan palabras: solo su simbolo. Quien no ve la pantalla recibe el nombre por `aria-label`.
  const rotulo=(id,t)=>{const e=$(id);if(e.getAttribute('aria-label')!==t)e.setAttribute('aria-label',t);};
  const dedo=()=>!panel.classList.contains('teclado');      // se esta jugando con el dedo (y no solo «es un telefono»)
  // Las indicaciones para el dedo muestran, junto a la palabra, el MISMO simbolo del boton: asi se aprende cual es cual sin ponerle letras encima.
  const SIMBOLO=/(PUÑO|PATADA|ESQUIVA|AGARRE|FRENAR)/;
  const simbolo=t=>{const [id,otro]={PUÑO:['hit'],PATADA:['kick'],ESQUIVA:['dodge',p.recover],AGARRE:['grab'],FRENAR:['hit',true]}[t],s=$(id).querySelector(otro?'.ic.otro':'.ic:not(.otro)').cloneNode(true);s.setAttribute('class','ic mini');return s;};
  function dicta(t){
    const clave=t+'|'+(dedo()&&!G()?1:0)+(p.recover?1:0);
    if(coach.dataset.clave===clave)return;
    coach.dataset.clave=clave;
    if(clave.endsWith('|00')||clave.endsWith('|01')||!SIMBOLO.test(t)){coach.textContent=t;return;}
    coach.replaceChildren(...t.split(SIMBOLO).filter(Boolean).flatMap(x=>SIMBOLO.test(x)&&x.length<8?[simbolo(x),' '+x]:[x]));
  }
  function guidance(){
    let hint='';
    if(!active() || next)hint='';
    else if(p.recover)hint=dedo()?'¡TOCA ESQUIVA PARA LEVANTARTE!':'¡D PARA LEVANTARTE!';
    else if(p.grip)hint='¡LANZAMIENTO!';
    else if(steps<p.missUntil)hint='ACÉRCATE A UN ZOMBIE SIN ESCUDO';
    else if(route&&!route.locked){
      // En la Alameda la pista es «avanza»; en el vagón no hay a dónde
      // avanzar, así que cada pata dice la suya y aquí solo se pregunta.
      if(route.banner>0)hint=route.noticeSegunda&&route.banner<=route.noticeMitad?route.noticeSegunda:route.notice;
      else if(p.ofrece?.urbano)hint=(dedo()?'TOCA SU DIBUJO':'ESPACIO')+'   /   '+(p.arma||p.eq?'CAMBIA POR ':'TOMA ')+nombreOferta(p.ofrece);   // R15: se ofrece al acercarse
      else{
        hint=Horda.pista(route.horda,foes,p.x)||(frenteEstatua()&&!Alameda.billetes(route).length?'NO TE QUEDA NI UN BILLETE   /   ROMPE LAS TELES':'')||via.pista(route,dedo());
        if(hint.endsWith('LEERLA')){const d=papelX()-route.cam-p.x;hint=d<-40?'◂   '+hint:d>40?hint+'   ▸':hint;}      // el papel puede quedar a la espalda
      }
    }
    else if(route?.duelo?.fase==='pelea'){
      const f=faseJefe();
      if(esLucia())hint=f==='entra'?'LA VIEJA LUCÍA   /   AHORA MANDA ELLA':f==='sacos'?'¡SACOS!   /   SAL DE LA SOMBRA':f==='aire'||f==='fuego'?'¡FUEGO!   /   AL CARRIL LIBRE':f==='recupera'?'¡AHORA!   /   QUEDÓ SIN AIRE':'LLEGAN SUS SEGUIDORAS';
      else hint=steps<route.duelo.grito?'«'+Jefes.EMPERADOR.grito+'»':f==='expuesto'?'¡AHORA!   /   PÉGALE A LAS MEDALLAS':f==='regrupo'?'SU UNIFORME RESISTE   /   ESPERA LAS MEDALLAS':'¡CARGA!   /   CAMBIA DE CARRIL';
    }
    else if(route?.via==='alameda'&&Estatua.hechiza(route.estatua)&&foes.length)hint='LA ESTÁN MIRANDO   /   ¡APROVECHA!';
    else if(foes.some(e=>e.paco&&steps<e.saluda))hint='PACO ZOMBIE   /   CUIDADO CON EL ESCUDO';
    else if(foes.some(e=>e.paco&&steps<e.pierde&&!e.warn&&!e.dash&&!e.esc))hint='¡PERDIÓ EL ESCUDO!   /   TOMA SU BASTÓN';
    else if(foes.some(e=>e.esc?.fase==='aviso'))hint='¡EMPUJÓN!   /   CAMBIA DE CARRIL';
    else if(foes.some(e=>steps<e.firme&&e.wind>0))hint=dedo()?'¡PATADA!   /   EL PUÑO NO LO CORTA':'S   /   LA PATADA LO CORTA, EL PUÑO NO';
    else if(foes.some(e=>e.warn||(e.lanza&&e.wind>0)))hint=p.dodgeCool?'¡SAL DE LA FRANJA ROJA!   ↕':dedo()?'TOCA ESQUIVA   ↕':'D   /   ESQUIVA';
    else if(foes.some(e=>(e.runner||e.paco)&&(e.rest||e.esc?.fase==='expuesto')))hint='¡AHORA!   /   CONTRAATACA';
    else if(route?.aliado?.aviso>0)hint=route.aliado.texto;
    else if(steps<p.evadeUntil)hint=dedo()?'FRENA AL CORREDOR CON PATADA':'S   /   FRENA AL CORREDOR';
    else if(steps<p.breakUntil)hint='¡GUARDIA ROTA!   /   ATACA';
    else if(!assisted && foes.some(e=>e.guard && Math.abs(e.x-p.x)<310))
      hint=dedo()?'ROMPE LA GUARDIA CON PUÑO O ESPECIAL':'ROMPE LA GUARDIA CON A O ESPECIAL';
    else if(p.ofrece&&!p.eq&&!p.arma)hint=(dedo()?'TOCA SU DIBUJO':'ESPACIO')+'   /   ELIGE '+nombreOferta(p.ofrece);
    else if(p.arma&&!p.eq)hint=(dedo()?'TOCA PUÑO':'A')+'   /   '+armaDe(p.arma.id).nombre+' · '+p.arma.usos+(p.arma.usos===1?' USO':' USOS')+(p.ofrece?'   /   '+(dedo()?'TOCA EL OTRO':'ESPACIO')+' CAMBIA':'');
    else if(p.eq)hint=(Equipo.TIPOS[p.eq.tipo].uso==='pulsar'?(p.eq.municion?(dedo()?'TOCA PUÑO':'A')+'   /   LANZA '+({bazuca:'EMPANADA',cobre:'LINGOTE'}[p.eq.tipo]||'CHORIPÁN'):p.eq.tipo==='cobre'?'¡EL ÚLTIMO!':'COCINANDO   /   ESPERA EL SIGUIENTE'):(dedo()?'MANTÉN PUÑO':'MANTÉN A')+'   /   '+Equipo.TIPOS[p.eq.tipo].nombre)+(p.ofrece?'   /   '+(dedo()?'TOCA EL OTRO':'ESPACIO CAMBIA'):'');
    else if(!p.usedGrab && canGrab())hint=dedo()?'TOCA AGARRE PARA LANZAR':'ESPACIO   /   AGARRA Y LANZA';
    else if(!route && steps<105 && !p.attacks)hint='RESISTE 3 OLEADAS';
    else if(wave===1 && steps<600){
      if(!p.stride && !p.attacks && steps<180)hint=dedo()?'MUEVE LA PALANCA':'MUÉVETE CON LAS FLECHAS   ← ↑ ↓ →';
      else if(held>6)hint='SIGUE PULSANDO PARA CARGAR';
      else if(!p.usedHit)hint=dedo()?'TOCA PUÑO PARA GOLPEAR':'A   /   PUÑO';
      else if(!p.usedKick)hint=dedo()?'TOCA PATADA PARA ALEJARLOS':'S   /   PATADA';
      else if(!p.usedPower)hint=(dedo()?'MANTÉN PUÑO':'MANTÉN A')+' 1,2 S   /   '+hero.power.toUpperCase();
    }
    if(route?.tren)hint=pistaTren(route.tren);
    if(!$('mirar').hidden)hint='';
    if(route?.detenido&&route.doors===1&&route.banner>65)hint='¡ESA SEÑAL VIENE DE LA GRAN FONDA!';
    if(G()&&!route?.tren&&!hint&&steps<gesto.pistaHasta)hint='TOCA PARA PEGAR   ·   ↔ PATADA   ·   ↑ ESQUIVA   ·   MANTÉN PARA CARGAR';   // un peligro siempre manda sobre la pista
    if(G()&&hint)hint=hint.replace('PALANCA','DESLIZA').replace('MUEVE LA DESLIZA','DESLIZA PARA MOVERTE').replace('TOCA ESQUIVA','↓ ESQUIVA').replace('TOCA PUÑO PARA GOLPEAR','TOCA PARA PEGAR').replace('TOCA PATADA PARA ALEJARLOS','↔ PATADA PARA ALEJARLOS').replace('MANTÉN PUÑO','MANTÉN PARA CARGAR').replace('TOCA AGARRE PARA LANZAR','↓ AGARRA').replace('TOCA CAMBIAR','↓ TOMA');
    coach.classList.toggle('bajo',route?.tren?.fase==='conductor');      // arriba manda el reloj
    coach.classList.toggle('paseo',route?.via==='alameda'&&!route.locked&&!route.banner&&!p.ofrece);
    dicta(hint);
    if(coach.hidden===Boolean(hint))coach.hidden=!hint;
  }
  const art = [], images=new Map(), nacidas=new Map();
  const chargeTime=72, recharge=144;
  const controls=new Map();
  let assisted=false, reserve=[], steps=0;
  const powers={
    tarot:{damage:48,speed:445,length:620,width:32},
    voz:{damage:36,rx:192,ry:68,push:74,vida:21},
    // C01 · La Mami: pega poco y manda a todos a tomar aire. A quien alcanza le corta el ataque que preparaba y no
    // vuelve a empezar otro hasta `calma` segundos despues. No cura ni cambia la recarga.
    respiro:{damage:18,rx:155,ry:55,push:0,calma:1.5},
    // C02 · El Boris (B145, «Arbolito»): le planta un cipres al PRIMERO que tenga delante. El mas fuerte de todos, a uno solo, y deja 12 pasos mas de
    // recuperacion: si no hay nadie, se nota. Vuela `vuelo` unidades por paso y pega al llegar; a quien vence lo deja arriba del arbol un momento.
    arbol:{damage:60,reach:300,width:33,push:0,primero:true,recupera:12,vuelo:46},
    // D01 · Tatán (B144, «Lluvia de billetes»): dos tandas de fajos alrededor, la segunda 15 pasos despues. Cada una pega una vez.
    destello:{damage:18,rx:135,ry:50,push:0,otra:15,vida:27},
    // D02 · La Tía Evelyn (B144, «Lanitas»): hace rodar tres madejas de lana. A quien alcanza de frente lo bota y lo deja `bota` segundos en el
    // piso (no a jefes): pega menos que el rayo, pero compra tiempo contra un grupo.
    rayo:{damage:36,reach:335,width:34,push:12,vida:12},
    barrido:{damage:30,reach:205,width:45,push:26,bota:.7},
    ...Nuevos.PODERES      // B146 · los cuatro que vienen: reglas y dibujo en game/nuevos.js. Nadie los tiene todavía; se prueban en PRUEBAS
  };
  let hero, queued, held=0, fired=false, scale, lastImpact=-1, proy=[], expl=[];
  const moves={
    hit:{wind:2,active:6,recover:7,range:121,damage:18},
    kick:{wind:6,active:9,recover:13,range:155,damage:29},
    power:{wind:3,active:12,recover:8}
  };
  let mode='off', p, foes, cards, bursts, score, kills, wave, next,
      now, last, debt, freeze, stick, dx=0, dy=0, frame, serial=0;
  const dt = 1/60;
  const capped = (x,a,b)=>Math.max(a,Math.min(b,x));
  const close = (a,b)=>Math.abs(a.y-b.y)<33;
  const active = ()=>mode==='fight';
  const clamp = actor=>{
    // Solo quien juega cruza a la cabina, y solo cuando el paso está libre. En la puerta se pasa por el medio.
    const punta=actor===p&&(route?.detenido||['paso','freno'].includes(route?.tren?.fase));
    actor.x=capped(actor.x,50,punta?Cabina.MANDO:910);
    actor.y=punta&&actor.x>930?capped(actor.y,406,446):capped(actor.y,381,467);
  };
  /* =====================================================================
     PERSPECTIVA POR PROFUNDIDAD

     La franja pisable va de 381 (fondo) a 467 (frente) y hasta ahora un
     cuerpo medía lo mismo en los dos bordes: `const h=player?177:...`,
     una constante. Con eso el suelo no se lee como suelo —se lee como
     una pared pintada— y moverse hacia el fondo no se siente como
     alejarse, solo como subir.

     `hondo(y)` vale 1 EXACTAMENTE en 421, que es donde nace el jugador y
     donde el combate esta calibrado. Esa eleccion no es decorativa: los
     alcances del plan (121 el puno, 155 la patada) y el retroceso en
     serie geometrica estan medidos a esa profundidad, y anclando el 1
     ahi la calibracion sigue valiendo tal cual. Lo que la profundidad
     hace es variar alrededor de ese punto: 0,93 al fondo y 1,09 al
     frente, 16 puntos de recorrido.

     Y escala el ALCANCE junto con el dibujo, no solo el dibujo. En este
     motor una unidad horizontal es un pixel de pantalla a cualquier
     profundidad, asi que si el cuerpo encogiera y el alcance no, al
     fondo el brazo se veria mas largo que el cuerpo. Un brazo mide lo
     mismo en todas partes; lo que cambia es cuantos pixeles ocupa.
     ===================================================================== */
  const PISO_REF=421, HONDURA=0.00186;
  const hondo = y => 1 + (capped(y,381,467)-PISO_REF)*HONDURA;
  // R08: lo que ya llego (para poder retirar del mapa SOLO las promesas vencidas)
  const listas=new Set();
  // Espera los recursos con plazo: a los 3 s VISIBLES avisa, a los 12 s invalida la espera. El tiempo
  // con la pagina oculta no cuenta. `run` es la generacion del intento dueño: si cambia, deja de contar.
  function esperar(files,run,alLento){
    return new Promise((resolve,reject)=>{
      let visto=0,lento=false;
      const reloj=setInterval(()=>{
        if(run!==serial){clearInterval(reloj);return;}
        if(!document.hidden)visto+=250;
        if(!lento&&visto>=3000){lento=true;alLento();}
        if(visto>=12000){clearInterval(reloj);reject(new Error('plazo'));}
      },250);
      Promise.all(files.map(load)).then(r=>{clearInterval(reloj);resolve(r);},e=>{clearInterval(reloj);reject(e);});
    });
  }
  const retirarVencidas=files=>{for(const f of files)if(!listas.has(f))images.delete(f);};
  function load(name){
    if(!images.has(name)){
      const img=new Image();
      images.set(name,new Promise((resolve,reject)=>{
        img.onload=()=>{listas.add(name);nacidas.set(name,new WeakRef(img));resolve(img);};
        img.onerror=()=>{images.delete(name);reject();};
        img.src='assets/'+name+'.webp';
      }));
    }
    return images.get(name);
  }
  // R06: una accion puede tener varias FUENTES vivas (tecla y dedo). Soltar una no apaga a la otra;
  // sin fuente (limpieza global: pausa, foco, ocultacion, cambio de modo) se suelta de todas.
  const origen=new Map();
  function release(name,src){
    if(src!==undefined){
      const s=origen.get(name);
      if(s){s.delete(src);if(s.size)return;}
    }
    origen.delete(name);
    keys.delete(name);
    if(name==='hit'){held=0;fired=false;}
    if(name==='hit'||name==='kick') $(name).classList.remove('pressed');
  }
  function press(name,src='tecla'){
    if(!name||!active()||route?.stairs)return;
    if(route?.tren){
      const d=route.tren;
      if(d.fase==='intro'||d.fase==='llega')return;
      if(d.tira||enMando()){                       // con la mano en la palanca, el botón principal es FRENAR
        if(name!=='hit'){if(d.tira)return;}
        else{if(d.fase==='paso')entrarTren('intro');else jala(d);if(src!=='clic')d.dedo=src;return;}
      }
    }
    if(name==='equip'){cambiarEquipo();return;}
    let fuentes=origen.get(name);if(!fuentes)origen.set(name,fuentes=new Set());
    fuentes.add(src);
    if(keys.has(name))return;
    if(p.grip&&(name==='hit'||name==='kick'))return;
    keys.add(name);
    if(p.grip)return;
    if(name==='grab'){
      if(p.hurt||p.attack||p.cool||p.dodge)return;
      cancelCharge();queued=null;p.connected=false;p.missUntil=p.recover=0;
      beginThrow();
      return;
    }
    if(name==='dodge'){
      if(p.recover){
        p.recover=0;p.hurt=p.cool=0;
        A.fx('boot',p.x);
      }
      else if(p.dodgeCool || p.hurt || p.attack || p.cool)return;
      const axis=haciaArriba?-1:dy+Number(keys.has('down'))-Number(keys.has('up'));      // el barrido ↑ siempre va al carril de arriba
      let dir=Math.abs(axis)>.2?Math.sign(axis):p.y<=424?1:-1;
      // Si la pared impide salir del carril, usar el lado con espacio.
      if(Math.abs(capped(p.y+dir*52,381,467)-p.y)<26)dir=-dir;
      p.dodgeFrom=p.y;p.dodgeTo=capped(p.y+dir*52,381,467);
      p.dodge=12;p.dodgeCool=66;
      cancelCharge();queued=null;p.connected=false;
      A.fx('swish',p.x);if(hero.id==='papito')A.fx('silba',p.x);return;
    }
    if(p.dodge&&(name==='hit'||name==='kick')){keys.delete(name);return;}
    if(route?.banner>0&&!route.locked&&(name==='hit'||name==='kick'))route.banner=0;
    if(name==='hit'&&p.eq){
      $('hit').classList.add('pressed');
      if(Equipo.TIPOS[p.eq.tipo].uso==='pulsar')p.eq.pedido=8;   // una pulsacion = un tiro (se guarda 8 pasos)
      return;
    }   // con equipo, J lo USA: ni puño ni carga
    if(name==='hit'||name==='kick'){
      $(name).classList.add('pressed');
      if(name==='kick')cancelCharge();
      if(name==='hit' && p.magic)fired=true;
      queued={name,ttl:10};
    }
  }
  function cancelCharge(){
    held=0;
    if(keys.has('hit'))fired=true;
  }
  function clearInput(){
    controls.clear();
    if(gesto)gestoReset();
    release("hit"); release("kick"); queued=null; keys.clear(); origen.clear(); dx=dy=0; stick=null; pad.firstElementChild.style.transform='';
    // el pedido de equipo pendiente (hasta 8 pasos) tampoco puede sobrevivir a una pausa o a un cambio de modo
    if(p?.eq)p.eq.pedido=0;
  }
  function message(name,body,action,canShare=false){
    report.classList.toggle('settings',mode==='pause');report.classList.remove('cierre');delete report.dataset.fondo;
    $('relee').hidden=route?.via!=='alameda';
    $('mirar').hidden=true;coach.hidden=true;
    A.paused=mode!=='ready';A.level();
    clearInput(); report.hidden=false;
    for(const id of ['pad',...buttons]) $(id).hidden=true;
    $('equip').hidden=true;
    $('result').textContent=name; $('stats').textContent=body;
    $('pause').disabled=true;
    $('retry').textContent=action||''; $('retry').hidden=!action;
    $('share').hidden=!canShare;
    $('share').textContent='MI POSTAL';
    if(action)$('retry').focus({preventScroll:true});
  }
  // los cuatro primeros tienen puesto fijo en `art`; la marcha viaja al final y se guarda aparte (via.assets empieza en 4)
  const assetsFor=h=>['emblema','combate-'+h.id,'zombi-01','f-'+h.id];      // el primero solo guarda el puesto
  /* BANCO DE PRUEBAS. La practica de Santa Lucia se retiro (B126). Las suites siguen midiendo golpes, poderes y equipo en una
     arena sin escenario, tres oleadas y sin guardado: `open(heroe,false)`. Solo existe en la maquina de desarrollo. */
  const BANCO=/^(localhost|127\.0\.0\.1)$/.test(location.hostname);
  let pasos=null,torso=null,piezas=null;      // la hoja de la marcha y el cuerpo sin brazos (cuerpos.js)
  /* Los dibujos descargados se QUEDAN, a proposito. Se probo soltarlos al cambiar de luchador y el navegador los volvia a
     descomprimir guardando las dos copias: 650 MB tras diez vueltas contra 285 estables. Medido con un navegador suelto. */
  const suyos=h=>[...assetsFor(h),'camina-'+h.id,'cuerpo-'+h.id];
  /* Las láminas de ESCENARIO sí se sueltan al entrar a otro: la campaña no vuelve atrás y, desde que las Ramadas y la Fonda están pintadas, guardarlas todas
     sumaba 93 MB en el motor del iPhone al llegar a la Fonda (B132). Se vacía la imagen misma, sin esperar a que el navegador la recoja. */
  function soloDe(v){
    for(const [id,x] of Object.entries(VIAS))for(const f of [...x.assets,...Jefes.usa(id)])if(!v?.assets.includes(f)&&!(v===x&&Jefes.usa(id).includes(f))&&listas.has(f)){
      const i=nacidas.get(f)?.deref();images.delete(f);listas.delete(f);
      if(i&&!art.includes(i)){i.onload=i.onerror=null;i.src='data:,';}
    }
  }
  function peso(){let t=0;for(const n of listas){const i=nacidas.get(n)?.deref();if(i)t+=i.naturalWidth*i.naturalHeight*4;}return Math.round(t/1048576);}
  let latido=0;
  function deja(){latido=performance.now();Rastro.late({hero:hero.id,via:route?route.via:null,lugar:route?via.sectors[Math.min(via.visible(route),via.sectors.length-1)].name:'',mb:peso()});}
  function prepare(h){Promise.all(suyos(h).map(load)).catch(()=>{});}
  /* Mientras se elige luchador se adelanta el escenario al que va a entrar. Antes se pedia recien al tocar «iniciar»: con señal
     de celular eran 10 s de espera. Primero el luchador; despues los fondos. Con ahorro de datos no se adelanta nada. */
  function adelanta(h,campaign){
    const r=campaign==='recibo'?Recibo.pendiente(h.id):null,v=r?VIAS[r.origen]:campaign?viaDe(campaign):null;
    if(!v||navigator.connection?.saveData)return;
    Promise.all(suyos(h).map(load)).then(()=>Promise.all([...v.assets.map(load),...Jefes.usa(r?'':Object.keys(VIAS).find(k=>VIAS[k]===v)).map(f=>load(f).catch(()=>{}))]))
      .then(()=>{if(v===Alameda&&campaign===true&&!visto(h.id).intro)Historia.precarga();}).catch(()=>{});
  }
  async function open(choice=SEL.last,campaign=true){
    if(mode!=='off'||!choice.power) return;
    if(!campaign&&!BANCO)campaign=true;
    const pedido=performance.now();
    pideDesde=0;
    // R08 · V5: «RETOMAR RESULTADO». Sin recibo valido se cae a la campaña de siempre.
    const recibo=campaign==='recibo'?Recibo.pendiente(choice.id):null;
    if(campaign==='recibo'&&!recibo)campaign=true;
    // E06: una campaña terminada no vuelve a la pelea, venga de donde venga el pedido: abre su final.
    if(campaign==='fonda'&&!laboratorio18&&Fonda.load(choice.id)?.desenlace)campaign='final';
    const final=campaign==='final'?finalDe(choice.id):null;
    if(campaign==='final'&&!final)campaign=true;
    if(typeof campaign==='string'&&viaDe(campaign)&&!etapaAbierta(campaign)&&!BANCO)campaign=true;      // B138: una etapa cerrada no se abre, venga de donde venga el pedido
    if(campaign&&!recibo&&!final&&!viaDe(campaign))return;   // destino desconocido: no se toca nada
    repite=recibo?'recibo':final?'final':null;
    via=recibo?VIAS[recibo.origen]:final?Fonda:campaign?viaDe(campaign):Alameda;
    route=recibo||final?via.create(choice.id,false):campaign?via.create(choice.id,!laboratorio18):null;
    panel.classList.toggle('campaign',!!route);
    panel.setAttribute('aria-label',route?via.aria:'Banco de pruebas');
    $('fight').setAttribute('aria-label',route?via.goal:'Combate contra tres oleadas');
    if(via===Metro||via===Linea2)A.rodar(0,true);
    Firma.cut(); hero=choice; A.wave=1; A.paused=true; A.scene(via.music);
    const run=++serial;
    mode='loading'; clearClock(); titleOn(false); FX.off(); vid.pause();
    stage.classList.add('fighting'); fit();
    panel.hidden=false; A.coin();
    message(route?via.title:'BANCO DE PRUEBAS','Preparando la pelea…');
    if(route?.via==='alameda'){
      if(!visto(hero.id).intro)Historia.precarga();
      if(!route.safe.papel)new Image().src=Historia.imagenNota(hero);
    }
    const files=assetsFor(hero);
    if(route)files.push(...via.assets);
    files.push('camina-'+hero.id,'cuerpo-'+hero.id);
    // La lámina adicional nunca retrasa la entrada ni sobrevive a un cambio de héroe.
    piezas=null;
    if(!Patrio.hoja)load('patrio-01').then(img=>{Patrio.hoja=img;}).catch(()=>{});      // B154: banderas, guirnaldas, volantines y adornos. Sin ellas la calle queda sin adornar, y se juega igual
    if(!Patrio.platos)load('comida-01').then(img=>{Patrio.platos=img;}).catch(()=>{});
    if(!Laminas.golpes)load('golpes-01').then(img=>{Laminas.golpes=img;}).catch(()=>{});      // B157: sin ella se ve la estrella de siempre
    if(!Armas.energia)load('energia-02').then(img=>{Armas.energia=img;}).catch(()=>{});      // B133: sin su dibujo se ve el corazon de siempre
    if(via===Alameda&&!Armas.cobre)load('cobre-02').then(img=>{Armas.cobre=img;}).catch(()=>{});      // F02: sin su dibujo no hay casco en la vereda, pero la pelea parte igual
    for(const q in Aliados.REGLA){                            // F03 y F04: quien viene a ayudar en este escenario. Si su dibujo no llega, no viene
      const f=Aliados.REGLA[q].archivo;
      if(route&&via.visita?.quien===q){if(!Aliados.lista(q))load(f).then(img=>{Aliados.hojas[q]=img;}).catch(()=>{});}
      else if(Aliados.lista(q)){Aliados.hojas[q]=null;images.delete(f);listas.delete(f);}      // y al irse a otro lado, se suelta
    }
    lamina=null;                                              // B143 y B153: las poses de su poder. Sin sus hojas, cada uno pelea con el dibujo de antes
    {const q=LAMINA[hero.id];if(q&&q[0]===hero.ability)Promise.all(q[1].map(f=>load(f))).then(([cuerpo,extra])=>{if(run===serial)lamina={cuerpo,extra};}).catch(()=>{});}
    Poderes.hoja=null;if(Poderes.QUIEN[hero.id]===hero.ability)load('poderes-02').then(img=>{if(run===serial)Poderes.hoja=img;}).catch(()=>{});      // B144: sin ella se ve la franja o el óvalo de siempre
    Nuevos.hoja=null;if(Nuevos.es(hero.ability))load(Nuevos.hojaDe(hero)).then(img=>{if(run===serial)Nuevos.hoja=img;}).catch(()=>{});
    if(hero.id!=='falzate')load('piezas-'+hero.id+'-01').then(img=>{if(run===serial)piezas=img;}).catch(()=>{});
    try{
      const loaded=await esperar(files,run,()=>{if(mode==='loading')$('stats').textContent='Seguimos cargando…';});
      if(run!==serial)return;
      torso=loaded.pop();pasos=loaded.pop();art.splice(0,art.length,...loaded);soloDe(route?via:null);
    }
    catch(e){
      if(run===serial){
        mode='error';
        if(e&&e.message==='plazo'){
          ++serial; retirarVencidas(files);     // la espera vencida ya no puede comprometer nada
          message('LA CARGA SE ATASCÓ','No llegaron los recursos de la arena.\nPuedes reintentar o volver a la portada.','REINTENTAR');
        }else{retirarVencidas(files);message('SIN CONEXIÓN','Faltan recursos de la arena.','REINTENTAR');}
      }
      return;
    }
    if(run!==serial) return;
    await Promise.all([Zombis.trae(recibo?'':route?route.via:'banco',load),Jefes.trae(recibo||final||!route?'':route.via,load)]);      // R18: los zombis propios del lugar; si no hay o fallan, los de siempre
    if(run!==serial) return;
    try{
    scale=window.innerWidth<1000?1:4/3;
    $('fight').width=960*scale; $('fight').height=540*scale;
    ambiente();
    if(recibo){retomarResultado(recibo);repite=null;return;}
    if(final){Historia.precarga();retomaFinal(final);repite=null;return;}
    preparaAtlas();      // R16: se prepara en la CARGA (una vez): en plena pelea seria un tiron
    reset();
    if(laboratorio18&&via===Linea2&&['mc','cabina'].includes(laboratorio18.punto)){
      route=via.create(choice.id,false,{index:2,mc:true});
      if(laboratorio18.punto==='mc')entrarTren('mc');else route.safe.sinMc=true;
    }
    if(via===Linea2&&route.safe.mc&&route.safe.sinMc){route.antes=p.colacion;alConductor();}
    // «Casco minero» de PRUEBAS: pasada la Biblioteca, con el casco a la vista.
    if(laboratorio18&&via===Alameda&&laboratorio18.punto==='casco'){route=via.create(choice.id,false,{index:2,kills:7});route.cam=Alameda.cobre.x-870;route.x=400;reset();}
    // «El que baila» y «Chinchineros» de PRUEBAS: llegan en la primera pelea.
    if(laboratorio18&&via===Alameda&&laboratorio18.punto==='baile'){route=via.create(choice.id,false,{index:2,kills:7,visita:2});route.pronto=true;reset();}
    if(laboratorio18&&via===Ramadas&&laboratorio18.punto==='chinchin'){route=via.create(choice.id,false,{index:1,visita:1});route.pronto=true;reset();}
    // «Medir este teléfono»: gente de sobra y nadie que caiga, para que el minuto sea un minuto (medidor.js).
    if(laboratorio18&&via===Alameda&&laboratorio18.punto==='medir'){route=via.create(choice.id,false,{index:2,kills:7});reset();p.inv=1e9;}
    // «Final» de PRUEBAS: la ultima jefa, a punto de caer. El Toño aparece junto a la grieta, que es el suyo.
    if(laboratorio18&&via===Fonda&&laboratorio18.punto==='final'){
      route=via.create(choice.id,false,{index:4,score:12000,kills:96,elapsed:900,consumos:['corazon','arma']});reset();
      route.cam=Fonda.length-960;p.x=choice.id==='eltono'?420:330;route.banner=0;
      if(choice.id!=='eltono'){entraLucia();foes[0].hp=60;route.duelo.espera=Jefes.LUCIA.entrada;}
      draw();
    }
    if(!abreVispera())resume();
    }catch(err){falloDeBucle('arranque',err);return;}      // sin memoria para un lienzo, el telefono lanza AQUI: que haya salida y no una carga eterna
    if(window.MEDIDA) MEDIDA.pelea(performance.now()-pedido);
    if(document.hidden || innerHeight>innerWidth*1.02)pause();
  }
  /* LO QUE SE VE A LOS COSTADOS en pantallas anchas. Era la lamina de Santa Lucia a pantalla completa con `filter:blur`, la
     capa mas cara de todas. Ahora es el propio escenario reducido a 24 x 14 puntos y agrandado: sale borroso solo, pesa
     medio kilobyte y no necesita filtro. */
  function ambiente(){
    const c=document.createElement('canvas');c.width=24;c.height=14;const g=c.getContext('2d');
    g.fillStyle='#17102a';g.fillRect(0,0,24,14);
    const img=route&&art[4];if(img){const h=Math.min(img.naturalHeight,img.naturalWidth*14/24);g.drawImage(img,0,0,h*24/14,h,0,0,24,14);g.fillStyle='#0d0914a6';g.fillRect(0,0,24,14);}
    panel.style.setProperty('--scene','url('+c.toDataURL('image/png')+')');c.width=0;
  }
  // La flecha es de la calle: en el tren no se avanza caminando, y al final de la Alameda hay que volver a leer la carta.
  const conFlecha=()=>route?.libre!=null&&mode==='fight'&&!route.locked&&!route.stairs&&!route.tren&&!route.duelo&&!route.fin&&!foes.length&&via!==Metro&&via!==Linea2&&!(via===Alameda&&route.safe.index>4);
  // Restaura el resumen de un cierre ya pagado: ni se recalcula ni se concede otro bono.
  function retomarResultado(r){
    reset();cancelAnimationFrame(frame);
    const s=r.semilla;
    Object.assign(p,{hp:s.hp,best:s.best,usedAssist:s.assist});
    p.eq=Equipo.restaurar(s.eq)||undefined;if(!p.eq)delete p.eq;
    score=s.score;kills=s.kills;now=s.elapsed;
    route.cleared=true;route.cierre=r.id;route.vueltoOk=r.resultado.cuerpo.includes('VUELTO RESCATADO');mode='result';
    try{draw();}catch{}
    message(r.resultado.titulo,r.resultado.cuerpo,'CONTINUAR  ▸',r.resultado.share);pintaCierre();
  }
  function reset(){
    $('mirar').hidden=true;cierraSecuencia();report.classList.remove('cierre');delete report.dataset.fondo;
    cancelAnimationFrame(frame); clearInput();
    lastImpact=-1; steps=0; avisoEn=-99;
    p={x:306,y:421,face:1,hp:100,cool:0,magic:0,hurt:0,attack:0,combo:0,inv:0,stride:0,dodge:0,dodgeCool:0,height:0,grip:null,recover:0};
    reserve=[];      // B141: los que faltaban por llegar al perder la vida aparecían después, de la nada
    foes=[]; restos=[]; tragos=[]; cards=[]; bursts=[]; proy=[]; expl=[]; score=kills=wave=now=next=freeze=debt=0;
    mode='ready';
    if(route){
      const safe=route.safe;
      Object.assign(p,{x:route.x,hp:safe.hp,best:safe.best,usedAssist:safe.assist});
      // D07: el control previo al perder una vida (o al recargar): el equipo del ultimo punto de control
      const eq=Equipo.restaurar(safe.eq);
      if(eq)p.eq=eq;
      if(ENERGIA[safe.colacion]>1&&safe.colacion!=='poca')p.colacion=safe.colacion;
      if(safe.arma&&armaDe(safe.arma.id))p.arma={id:safe.arma.id,usos:safe.arma.usos};
      score=safe.score;kills=safe.kills;now=safe.elapsed;guardaCompleto();
      if(safe.index)notice('PUNTO DE CONTROL   /   AVANZA  ▸',100);
    }else spawn();
    draw();
  }
  function resume(){
    for(const id of ['pad',...buttons]) $(id).hidden=!!route?.fin;      // en la fiesta no hay nada que apretar
    document.activeElement?.blur();
    A.paused=false;A.level();
    assisted=$('assist').checked;
    if(assisted)p.usedAssist=true;
    if(route&&p.usedAssist&&!route.safe.assist){route.safe.assist=true;checkpoint();}
    panel.classList.toggle('lefty',$('leftHand').checked);
    if(!route&&mode==='ready')A.voice(11,860,.95,.44);
    $('pause').disabled=false; report.hidden=true; clearInput(); mode='fight'; last=performance.now();
    deja();guardaAtras();
    draw();cancelAnimationFrame(frame); frame=requestAnimationFrame(loop);
  }
  function exit(change=false){
    cierraSecuencia();
    A.scene(change?"elenco":"cenizas");
    ++serial; cancelAnimationFrame(frame); clearInput(); Historia.cerrar(); stage.classList.remove('leyendo'); mode='off';
    Rastro.borra();

    panel.hidden=true; stage.classList.remove('fighting'); fit();
    const campaign=route?(route.via==='alameda'||route.final?true:route.via):false;route=null;      // tras un final, la campaña empieza en la Alameda
    if(change){SEL.entrar(campaign);return;}
    Firma.cut(); titleOn(true); FX.on(); $('replayBtn').style.display='';
    document.activeElement?.blur();
  }
  function pause(){
    if(!active()) return;
    cancelAnimationFrame(frame); mode='pause';
    const how=G()?'Desliza a un lado para moverte · Toca para pegar · ↔ patada · ↑ esquiva · ↓ esquiva, toma o agarra · Mantén para cargar':dedo()?'Puño, puño, puño: remate · Agarre de cerca · Esquiva para cambiar de carril o levantarte':'Flechas para moverte · A puño · S patada · D esquiva · Espacio toma, lee o agarra';
    message('PAUSA',hero.nom+'  /  '+(route?via.sectors[via.visible(route)].name+' · '+route.safe.lives+' vidas':'Oleada '+wave+' de 3')+'  /  '+score+' pts\n'+how+'\nMantén '+(dedo()?'puño':'A')+' 1,2 s para '+hero.power+' · '+hero.tip,'SEGUIR');
  }
  function spawn(){
    wave++; if(wave>1)Firma.sound(wave===3?"last":"wave"); next=0; A.wave=wave;A.level();
    if(active())A.voice(11,820,.86+wave*.07,.39);
    const side=p.x>480?-1:1;
    if(route){
      if(wave===1)route.salio={};
      reserve=via.wave(route,wave,side,steps,assisted);
      reinforce();return;
    }
    reserve=[
      [['walk',side,0],['walk',side,90]],
      [['walk',side,0],['heavy',-side,0],['runner',side,50]],
      [['walk',side,0],['walk',-side,0],['runner',side,45],['heavy',-side,45]]
    ][wave-1].map(([role,edge,delay],i)=>({role,edge,at:steps+delay,y:[396,453,429,388][i]}));
    reinforce();
  }
  function reinforce(){
    const caben=route&&!assisted&&via.tope?.(route)||3;
    while(foes.length<caben && reserve.length && reserve[0].at<=steps){
      const {role,edge,y,entrada,de,mx,clave,traza}=reserve.shift();
      // `entrada` es la puerta por la que sube: sin ella se llega caminando desde fuera del cuadro, que en un vagón seria atravesar el
      // testero. `de` es de donde sale en la calle (game/entradas.js). El primerísimo ya está ahí cuando se abre la pelea.
      const sale=de?{x:mx-route.cam,face:Math.sign(p.x-mx+route.cam)||1,nace:{de,t:0,x0:mx-route.cam+(de==='techo'?-70:0),y0:via.techo?.()??Calle.TECHO,clave}}
        :entrada!=null?{x:entrada,face:Math.sign(p.x-entrada)||1,nace:{de:'puerta',t:0}}
        :wave===1&&steps===0?{x:656,face:-edge}:Entradas.borde(edge,p.x);
      if(clave){(route.salio??={})[clave]=steps;(route.salioCara??={})[clave]=sale.face;}
      foes.push({...sale,y,dir:de==='suelo'?1:undefined,runner:role==='runner',heavy:role==='heavy'||role==='paco',guard:role==='heavy'||(role==='paco'&&!assisted),blindado:role==='paco',
        ...(role==='paco'?{paco:1,abre:0,golpes:0,ultimo:-999,saluda:steps+150}:null),agente:role==='agente'||role==='seguidora',dama:role==='seguidora',traza:traza||['suelo','tapa','ventana'].includes(de)?traza||null:['walk','runner','heavy'].includes(role)?Zombis.elige(role):null,
        hp:{walk:36,heavy:60,runner:32,paco:PACO.hp,agente:36,seguidora:36}[role],cool:.5,wind:0,hurt:0,push:0,stride:0,attack:0,dash:0,warn:0,rest:0});
      if(role==='paco'){A.sirena();Firma.sound('last');}
    }
  }
  // `que`: 'puno', 'patada' o 'roto', el golpe del ilustrador; sin él, la estrella de siempre. Solo cambia el dibujo.
  function impact(x,y,color,pause=2,que,dir=p.face){
    bursts.push({x,y,color,life:.16,que,dir});
    freeze=Math.max(freeze,pause);
  }
  // El agarre elige al más próximo en la misma calle. El enemigo sigue en
  // la lista de la oleada y recibe daño por la vía común, solo al aterrizar.
  function canGrab(){
    if(p.hurt||p.cool||p.dodge||p.grip)return null;
    let distance=94*hondo(p.y),target=null;
    for(const e of foes){
      const gap=Math.abs(e.x-p.x);
      if(e.hp>0&&!e.jefe&&!e.paco&&!e.tren&&!Entradas.llega(e)&&close(e,p)&&gap<=distance&&!e.dash&&!e.warn&&(!e.guard||assisted)){
        target=e;distance=gap;
      }
    }
    return target;
  }
  function beginThrow(){
    const e=canGrab();
    if(!e){p.missUntil=steps+38;p.cool=8;return;}
    p.usedGrab=true;p.attacks=(p.attacks||0)+1;
    p.face=Math.sign(e.x-p.x)||p.face;
    p.grip={e,start:e.x,age:0};
    e.wind=e.attack=e.hurt=e.rest=0;e.cool=.55;
    A.fx('block',p.x);
  }
  function advanceThrow(){
    const g=p.grip,e=g.e;
    if(e.hp<=0){p.grip=null;return;}
    const t=++g.age/throwTime;
    const end=capped(p.x-p.face*119*hondo(p.y),36,924);
    e.x=g.start+(end-g.start)*t*t*(3-2*t);
    e.y+=(p.y-e.y)*.25;
    if(g.age<throwTime)return;
    p.grip=null;p.face*=-1;p.cool=15;
    damage(e,36,p.face,'throw');
    for(const other of foes){
      if(e!==other&&close(e,other)&&Math.abs(e.x-other.x)<65*hondo(e.y))
        damage(other,18,p.face,'throw');
    }
    impact(e.x,e.y-10,'#ffcc60',4);
  }
  const escolar=id=>id==='escolar'||id==='escolara';
  const enCelular=e=>escolar(e.traza)&&!e.alerta;
  function recibe(e,n){
    if(e.tren){
      if(route.tren.fase==='entrada')return;
      n=Jefes.tren.golpe(e,n);e.flash=steps+5;
    }
    delete e.nace;e.hp-=n;
    if(n>0&&enCelular(e)){
      e.alerta=true;
      e.face=Math.sign(p.x-e.x)||e.face;
      if(e.horda&&route?.horda){Horda.despierta(route.horda,foes,p.x);A.voice(12,e.x,.8,.6);A.fx('horda',e.x);}
    }
  }
  // Quien todavía está bajo la tapa o en el aire no se puede tocar con nada: ni puño, ni poder, ni lo que se tira (B141).
  const alcanzables=()=>foes.filter(Entradas.blanco);
  function damage(e,n,dir,kind){
    if(e.hp<=0 || e===p.grip?.e || !Entradas.blanco(e)) return;
    delete e.nace;                       // el golpe lo termina de levantar
    if(e.jefe){golpeJefe(e,n,dir,kind);return;}
    // El corredor esquiva puños altos hasta perder impulso por patada, especial o carga fallida.
    if(e.runner && !assisted && kind==='hit' && !enCelular(e) && !e.exposed && !e.rest){
      e.slipUntil=steps+12;p.evadeUntil=steps+48;
      A.fx('swish',e.x);
      return;
    }
    if(e.runner){e.exposed=true;e.slipUntil=0;p.evadeUntil=0;}
    // Un bloqueo no interrumpe la preparación del pesado ni suma puntos.
    if(e.guard && !assisted && kind==='kick'){
      e.blockUntil=steps+16;
      impact(e.x-dir*37,e.y-85,'#68ddff',2);
      A.fx('block',e.x);
      return;
    }
    if(e.guard){
      e.guard=false;e.blockUntil=0;
      if(e.paco)e.abre=PACO.abre;else e.guard0=false;       // a Paco Zombie el escudo se le abre un rato, no se le rompe
      if(!assisted){p.breakUntil=steps+40;A.fx('break',e.x);}
    }
    recibe(e,n);
    if(e.tren){
      if(route.tren.fase==='entrada')return;
      p.chain=steps-p.lastContact<=72?p.chain+1:1;p.lastContact=steps;p.best=Math.max(p.best||0,p.chain);
      p.connected=true;impact(e.x,e.y-110,e.exp?'#c5ff51':'#ff9e6a',2);A.fx(kind==='kick'?'kick':'punch',e.x);
      if(e.hp<=0)bajaDe(e);
      return;
    }
    if(e.paco&&pacoRecibe(e,n,dir))return;
    // B141: desde Santa Lucía el que ya está por pegar no se suelta con un puño suelto. Lo cortan la patada, el remate, el especial o el
    // agarre; o se esquiva. El puño igual duele: así apretar A sin mirar ya no alcanza.
    if(e.wind>0&&e.hp>0&&kind==='hit'&&p.combo!==2&&!p.mv&&!assisted&&route&&via.firmes?.(route)){
      e.firme=steps+14;impact(e.x-dir*24,e.y-119*hondo(e.y),'#ffb323',2,'puno',dir);
      p.chain=steps-p.lastContact<=72?p.chain+1:1;p.lastContact=steps;p.best=Math.max(p.best||0,p.chain);p.connected=true;
      if(now-lastImpact>.06){A.fx('punch',e.x);lastImpact=now;}
      return;
    }
    e.lanza=false;e.hurt=kind==='kick'?.39:.25; e.wind=e.attack=e.warn=e.dash=0; e.cool=.55;
    if(e.esc){e.esc=null;e.guard0=false;}      // R16: golpearlo interrumpe el empujon; romper la guardia ya no se recupera
    const finisher=kind==='hit' && p.combo===2;
    // Serie geométrica de retroceso. Los dos primeros puños mantienen el objetivo en alcance.
    const room=Math.max(0,moves.hit.range*hondo(p.y)-Math.abs(e.x-p.x));
    const speed=kind==='kick'?630:finisher?720:kind==='hit'?Math.min(65,room*(1-.86)/dt):240;
    e.push=dir*speed*(e.heavy?.65:1);
    const color=kind==='power'?tonoPoder():kind==='kick'?'#75cfff':'#ffb323';
    impact(e.x-dir*24,e.y-(kind==='kick'?104:119)*hondo(e.y),color,finisher?4:kind==='hit'?2:3,{hit:'puno',kick:'patada'}[kind],dir);
    if(finisher)p.finishUntil=steps+32;
    // Contar contactos reales (también un golpe a varios objetivos).
    p.chain=steps-p.lastContact<=72?p.chain+1:1;
    p.lastContact=steps;
    p.best=Math.max(p.best||0,p.chain);
    if(!route)score+=25;
    if(e.hp<=0)bajaDe(e);
    if(kind==='hit')p.connected=true;
    if(now-lastImpact>.06){
      A.fx(e.hp<=0&&!e.arbol?'remate':kind==='hit'&&!finisher?'punch':'kick',e.x);
      lastImpact=now;
    }
  }
  /* ---------- E04 · el Emperador (reglas puras y dibujo en game/jefes.js) ----------
     El jefe vive en `foes`, asi lo alcanza TODO lo que ya alcanza a un rival; pero cada daño pasa por aqui. */
  const esLucia=()=>route?.duelo?.jefe==='lucia';
  const faseJefe=()=>esLucia()?Jefes.momento(route.duelo):Jefes.fase(route.duelo.t);
  const enExposicion=()=>route?.duelo?.fase==='pelea'&&['expuesto','recupera'].includes(faseJefe());
  // Lo que pega en este instante o esta por pegar: mientras dure, ningun otro rival prepara un golpe.
  const jefeAmenaza=()=>route?.duelo?.fase==='pelea'&&['aviso','carga','sacos','aire','fuego'].includes(faseJefe());
  function golpeJefe(e,n,dir,kind){
    const d=route?.duelo;
    if(d?.fase!=='pelea')return;                             // dos daños en el mismo paso: el segundo ya no encuentra pelea
    const reina=esLucia(),abierto=reina||enExposicion(),r=reina?{real:n,hp:Math.max(0,e.hp-n)}:Jefes.golpe(e.hp,n,abierto);
    e.hp=r.hp;d.destello=steps+7;
    impact(e.x-dir*22,e.y-120*hondo(e.y),abierto?'#ffdc54':'#7d86a0',abierto?3:1);
    A.fx(abierto?'kick':'block',e.x);
    p.chain=steps-p.lastContact<=72?p.chain+1:1;p.lastContact=steps;p.best=Math.max(p.best||0,p.chain);
    if(kind==='hit')p.connected=true;
    d.dicho={txt:abierto?'−'+r.real:'RESISTE  −'+r.real,hasta:steps+34,x:e.x,y:e.y,abierto};
    if(r.relevo)iniciaRelevo();
    else if(reina&&!e.hp)caeLucia();
  }
  // Limpia TODO lo que pudiera seguir pegando. La escena se abre al final del paso, desde resolveRoute.
  function iniciaRelevo(){
    route.duelo.fase='relevo';
    foes=[];reserve=[];proy=[];expl=[];cards=[];
    Object.assign(p,{grip:null,attack:0,cool:0,height:0,dodge:0,hurt:0,recover:0});
    cancelCharge();queued=null;
  }
  // E05 · entra la segunda jefa. El primero ya no existe: ni el, ni sus agentes, ni sus eventos.
  function entraLucia(){
    const L=Jefes.LUCIA;
    route.duelo={fase:'pelea',jefe:L.id,espera:L.entrada,orden:Jefes.ordenDe(L.hp),i:0,t:0,n:0,dir:-1,libre:0,sacos:[],golpeo:false,grito:steps+130};
    route.locked=true;route.banner=0;wave=0;
    foes=[{jefe:L.id,x:700,y:424,hp:L.hp,face:-1,runner:false,heavy:true,guard:false,cool:0,wind:0,hurt:0,stride:0,attack:0,dash:0,warn:0,rest:0,push:0}];
  }
  /* ---------- E06 · la victoria y los dos finales ----------
     Lucia en cero es el UNICO hecho que concede la victoria, y se concede en ese mismo paso: si el telefono se apaga
     durante la fiesta o los noticieros, la partida ya esta ganada y al volver se retoma el final, no la pelea.
     El guardado con `desenlace` es el puente; el historial (game/finales.js) es lo que queda. Los une `finId`. */
  function caeLucia(){
    const j=foes.find(e=>e.jefe);
    route.duelo.fase='hecho';route.duelo.vencida=true;route.locked=false;
    for(const o of foes)if(o!==j)bursts.push({x:o.x,y:o.y-70,color:'#fff6db',life:.2});
    foes=[];reserve=[];proy=[];expl=[];cards=[];
    cancelCharge();clearInput();
    if(!p.hp)p.hp=1;                                         // los dos cayeron en el mismo paso: manda la jefa en cero
    Object.assign(p,{grip:null,attack:0,cool:0,dodge:0,recover:0,hurt:0,inv:1,moving:false});      // `inv`: nada de lo que falte de este paso puede herir
    adjudica('victoria');
    route.jefa={x:capped(j.x,190,790),y:capped(j.y,404,452),dir:j.face};
    route.fin={t:0};
    for(const id of ['pad',...buttons])$(id).hidden=true;
    A.fx('thunder',660);
  }
  // Una sola vez por partida. Puntaje, bono, desenlace e identificador van en la MISMA escritura.
  function adjudica(tipo){
    const s=route.safe;
    if(!s.desenlace){
      const antes=tope(score,99000);
      score=tipo==='victoria'?tope(antes+Fonda.premio(p.hp),99000):antes;
      Object.assign(s,{score,kills,hp:p.hp,elapsed:now,best:p.best||0,assist:!!p.usedAssist,desenlace:tipo,finId:Recibo.nuevoId()});
      s.bono=score-antes;
      checkpoint();
    }
    Finales.anota(hero.id,tipo,s.finId,fotoFinal(s));
  }
  const fotoFinal=s=>({score:tope(s.score,99000),bono:Number.isInteger(s.bono)?s.bono:0,kills:s.kills,hp:s.hp,best:tope(s.best,200),etapa:via?.etapa||4,assist:!!s.assist,elapsed:s.elapsed});
  // Lo que hay que mostrar: la campaña terminada que falta mirar o, si no hay, el ultimo final de ese luchador.
  function finalDe(h){
    const s=Fonda.load(h);
    if(s?.desenlace)Finales.anota(h,s.desenlace,s.finId,{...fotoFinal(s),etapa:4});      // cerro entre las dos escrituras: el mismo id no suma
    const r=Finales.leer(h),tipo=s?.desenlace||Finales.visto(h);
    return tipo?{tipo,...(r[tipo]?.ult||{...fotoFinal(s),etapa:4})}:null;
  }
  /* La fiesta: la jefa queda en el piso, suena la cuarta nota, la grieta se cierra y se baila. En pasos, para que la pausa la detenga. */
  const FIESTA=190;
  function celebra(){
    const f=route.fin;f.t++;steps++;p.inv=0;p.arma=null;delete p.eq;p.rota=null;      // las manos libres, para el pañuelo
    for(const b of bursts)b.life-=dt;bursts=bursts.filter(b=>b.life>0);
    if(f.t===24){Firma.cut('win');A.coin();}
    if(f.t>40&&!REDUCE&&f.t%48===0)p.face*=-1;                // la vuelta de la cueca
    if(f.t>=FIESTA)leer(Historia.final(hero),null,true,'final');
  }
  // El resultado. Desde aqui el guardado de la Fonda ya no hace falta: si el final quedo anotado, se suelta.
  function sueltaFinal(){const s=Fonda.load(hero.id);if(s?.desenlace&&Finales.leer(hero.id)[s.desenlace]?.id===s.finId)Fonda.save(hero.id,null);}
  function muestraFinal(){
    cancelAnimationFrame(frame);frame=0;mode='result';route.cleared=true;route.vistoEn=performance.now();
    route.final??=finalDe(hero.id);sueltaFinal();
    message(via.final[0],via.final[1]+'\n'+kills+' ZOMBIES   ·   '+Math.ceil(now)+' S   ·   '+(p.usedAssist?'ASISTIDO':'NORMAL')+'\n'
      +(score-route.final.bono)+' + '+route.final.bono+' BONO   =   '+score+' PTS',via.final[2],true);pintaCierre();
  }
  // «VER MI FINAL»: los mismos noticieros (o la vineta del Toño) y el mismo resultado, sin pelea y sin otro bono.
  function retomaFinal(d){
    reset();cancelAnimationFrame(frame);
    Object.assign(p,{hp:d.hp||1,best:d.best,usedAssist:d.assist,x:480});
    score=d.score;kills=d.kills;now=d.elapsed;route.fin={t:FIESTA};route.final=d;route.cleared=true;
    mode='result';try{draw();}catch{}
    if(d.tipo==='victoria'){leer(Historia.final(hero),null,true,'final');return;}
    route.alterno=true;resumenAlterno=resumenDe(0);secuencia=0;paginaAlterna();
  }
  function luciaTick(e){
    const L=Jefes.LUCIA,d=route.duelo;
    if(d.fase!=='pelea')return;
    const callar=()=>{for(const o of foes)if(o!==e){o.wind=0;o.attack=0;}};
    const pasea=()=>{
      e.face=Math.sign(p.x-e.x)||e.face;
      const ax=capped(p.x-e.face*240,110,770)-e.x;
      if(Math.abs(ax)>6)e.x+=Math.sign(ax)*64*dt;
      e.y=capped(e.y+capped(p.y-e.y,-46*dt,46*dt),381,467);e.stride+=dt;
    };
    if(d.espera>0){d.espera--;pasea();return;}
    const q=d.orden[d.i],t=d.t;
    if(q==='sacos'){
      if(t===0){const s=Jefes.sacos(p.x,p.y,d.n++);d.sacos=s.lista;d.libre=s.libre;callar();A.fx('charge',p.x);}
      for(const s of d.sacos)if(!s.hecho&&t>=s.cae){
        s.hecho=true;A.fx('kick',s.x);
        for(let k=0;k<7;k++)bursts.push({x:s.x+(k-3)*17,y:s.y-8-(k%3)*12,color:'#dcb47a',life:.18+.02*(k%3)});
        if(!p.inv&&Math.abs(p.x-s.x)<L.saco.radio&&Math.abs(p.y-s.y)<L.medio)hurtPlayer({face:Math.sign(p.x-s.x)||1},L.saco.dano);
      }
      pasea();
    }else if(q==='seguidoras'){
      if(t===0){
        const faltan=L.seguidoras-foes.filter(o=>o.agente).length;
        for(let i=0;i<faltan;i++)reserve.push({role:'seguidora',edge:i%2?-1:1,at:steps+20+i*30,y:i%2?450:396});
        if(faltan>0)A.voice(11,e.x,1.3,.5);
      }
      pasea();
    }else{
      const F=L.fuego;
      if(t===0){d.dir=Math.sign(p.x-e.x)||e.face;d.libre=Jefes.libreDe(p.y,d.n++);d.golpeo=false;callar();A.fx('charge',e.x);A.voice(12,e.x,1.25,.5);}
      e.face=d.dir;
      if(t===F.aviso)A.fx('power',e.x);
      if(t>=F.aviso&&t<F.aviso+F.activo){
        const rel=(p.x-e.x)*d.dir;
        if(!d.golpeo&&!p.inv&&rel>=0&&rel<=F.largo&&Math.abs(p.y-L.carriles[d.libre])>=L.medio-3){d.golpeo=true;hurtPlayer({face:d.dir},F.dano);}
      }
      if(t===F.aviso+F.activo)A.fx('break',e.x);
    }
    if(++d.t>=Jefes.DURA[q]){
      d.t=0;d.sacos=[];
      if(++d.i>=3){d.i=0;d.orden=Jefes.ordenDe(e.hp);}        // el patron cambia al empezar la ronda, nunca a mitad de un aviso
    }
  }
  function iniciaDuelo(){
    const E=Jefes.EMPERADOR;
    route.duelo={fase:'pelea',jefe:E.id,t:E.entrada,dir:-1,y:421,golpeo:false,grito:steps+150};
    route.locked=true;route.banner=0;wave=0;foes=[];reserve=[];cards=[];
    foes.push({jefe:E.id,x:700,y:421,hp:E.hp,face:-1,runner:false,heavy:true,guard:false,cool:0,wind:0,hurt:0,stride:0,attack:0,dash:0,warn:0,rest:0,push:0});
    A.fx('thunder',800);Firma.sound('last');
  }
  // Un paso del jefe. El reloj es de JUEGO: la pausa no lo gasta.
  function jefeTick(e){
    const E=Jefes.EMPERADOR,d=route.duelo,t=d.t%E.ciclo,f=Jefes.fase(t);
    if(d.fase!=='pelea')return;
    if(f==='aviso'){
      if(t===0){                                            // carril y direccion FIJOS; nadie mas prepara un golpe a la vez
        d.dir=Math.sign(p.x-e.x)||e.face;d.y=e.y;d.golpeo=false;
        for(const o of foes)if(o!==e){o.wind=0;o.attack=0;}
        A.fx('charge',e.x);A.voice(12,e.x,.7,.5);
      }
      e.face=d.dir;
    }else if(f==='carga'){
      if(t===E.aviso)A.fx('sweep',e.x);
      e.x=capped(e.x+d.dir*E.avance,70,800);e.stride+=dt*1.6;
      if(!d.golpeo&&!p.inv&&!p.dodge&&Math.abs(p.y-d.y)<E.carril&&Math.abs(p.x-e.x)<E.alcance){d.golpeo=true;hurtPlayer({face:d.dir},E.dano);}
    }else if(f==='expuesto'){
      if(t===E.aviso+E.carga)A.fx('break',e.x);
    }else{
      if(t===E.ciclo-E.regrupo){                             // llama agentes hasta completar dos
        const faltan=E.agentes-foes.filter(o=>o.agente).length;
        for(let i=0;i<faltan;i++)reserve.push({role:'agente',edge:i%2?-1:1,at:steps+30+i*40,y:i%2?450:396});
        if(faltan>0){d.llama=steps;A.voice(11,e.x,.72,.5);}      // `llama`: solo para el dibujo, el chasquido
      }
      e.face=Math.sign(p.x-e.x)||e.face;                     // se rearma: toma distancia y busca tu carril, sin pegar
      const meta=capped(p.x-e.face*250,100,770),ax=meta-e.x;
      if(Math.abs(ax)>6)e.x+=Math.sign(ax)*78*dt;
      e.y=capped(e.y+capped(p.y-e.y,-60*dt,60*dt),381,467);
      e.stride+=dt;
    }
    d.t=(d.t+1)%E.ciclo;
  }
  let relevoPag=null;
  function paginaRelevo(){
    const q=Jefes.RELEVO[relevoPag];
    report.classList.add('escena');draw();
    message(q.quien,q.dice,relevoPag<Jefes.RELEVO.length-1?'SIGUE  ▸':'A PELEAR  ▸');
    $('omitir').hidden=false;
    if(relevoPag===1)A.clang?.(.6);
  }
  function abreRelevo(){
    cancelAnimationFrame(frame);mode='escena';relevoPag=0;
    A.fx('thunder',660);paginaRelevo();
  }
  // UNICO cierre: verla entera, omitirla o tocar dos veces llegan al mismo estado, una sola vez.
  function cierraRelevo(){
    if(mode!=='escena'||route?.duelo?.fase!=='relevo')return;
    limpiaRelevo();
    reserve=[];proy=[];expl=[];cards=[];
    entraLucia();
    bursts=[];freeze=0;
    Object.assign(p,{x:250,y:421,face:1,inv:1,moving:false});
    resume();
  }
  function limpiaRelevo(){relevoPag=null;report.classList.remove('escena');$('omitir').hidden=true;}
  /* ---------- B133 · LOS CAIDOS ----------
     Un rival vencido ya no se borra de golpe: cae hacia donde iba el golpe, queda tendido un momento y se desvanece. Es solo dibujo: sale de `foes`
     en el mismo paso de siempre, asi que ni las oleadas, ni las puertas, ni los puntos se enteran. Paco, los del tren y la Fonda ya tienen su caida.
     Dentro de un vagon el suelo viaja con quien juega: ahi la posicion es de pantalla; afuera, del mundo. */
  const CAIDO={baja:11,queda:60,va:24,tope:6};
  let restos=[];
  const piso=()=>route&&via!==Metro&&via!==Linea2?route.cam:0;
  const arriba=q=>q.arbol!=null&&steps<q.desde+CAIDO.baja;      // B145: quien quedó arriba del árbol va en la fila de los cuerpos, entre el tronco y la rama
  const arboles=()=>cards.filter(c=>c.X!=null).flatMap(c=>[-.5,.5].map(d=>({y:c.Y+d,estatua:()=>Poderes.planta(ctx,c,c.X-piso(),hondo(c.Y),d>0,REDUCE)})));
  const rayos=()=>cards.filter(c=>c.type==='rayo').map(c=>({y:c.y+.4,estatua:()=>dibujaRayo(enSuelo(c),powers.rayo)}));      // B153: pasa por delante de quien lo lanza y de lo que está más atrás, como la estatua viviente
  const enSuelo=c=>({...c,x:c.x+c.piso-piso()});      // B144: lo que queda en el suelo no camina con la cámara
  function yace(e){
    if(e.paco||e.jefe||e.tren)return;
    restos.push({cuerpo:true,x:piso()+e.x,y:e.y,face:e.face,dir:Math.sign(e.push)||-e.face||1,push:e.push||0,heavy:e.heavy,blindado:e.blindado,agente:e.agente,dama:e.dama,traza:e.traza,lana:e.lana,arbol:e.arbol,stride:0,attack:0,desde:steps+(e.arbol!=null?Poderes.ARRIBA:0)});
    if(restos.length>CAIDO.tope)restos.shift();
  }
  // Los que están tirados en la Alameda desde antes de llegar: el mismo dibujo, quieto, hasta que les toca levantarse.
  const estatuaEnCalle=()=>{
    if(route?.via!=='alameda'||route.stairs)return [];const x=Estatua.LUGAR.x-route.cam;if(x<-120||x>1080)return [];
    return [{y:Estatua.LUGAR.y,estatua:()=>Estatua.dibuja(ctx,art[4+via.assets.indexOf('estatua-03')],route.estatua,Math.round(x),Estatua.LUGAR.y,hondo(Estatua.LUGAR.y),steps,REDUCE,route.propina)}];
  };
  const tirados=()=>(route&&via.tendidos?.(route)||[]).filter(q=>Math.abs(q.x-route.cam-480)<640).map(q=>({cuerpo:true,tirado:true,x:q.x,y:q.y,face:1,dir:1,heavy:q.role==='heavy',traza:null,stride:0,attack:0,desde:steps-30}));
  // B145 · la música y el fuego siguen a la pelea (game/ritmo.js). Solo se avisa cuando algo cambió.
  let lumbre=-1;
  function sonidoTick(){
    Ritmo.tension(!foes.length&&!reserve.length?0:route?.duelo||route?.tren||foes.some(e=>e.jefe||e.paco)?3:route?.cerco||foes.some(e=>e.horda)?2:1);
    const v=route?Math.round((via.lumbre?.(route,p)??0)*10)/10:0;if(v!==lumbre){lumbre=v;A.lugar(v);}
  }
  function caidosTick(){
    if(!restos.length)return;
    const c=piso();
    if(restos.some(q=>steps-q.desde===CAIDO.baja))A.fx('desploma',restos.find(q=>steps-q.desde===CAIDO.baja).x-c);      // varios a la vez suenan una sola vez
    for(const q of restos)if(steps>=q.desde&&steps-q.desde<CAIDO.baja+6){q.x=capped(q.x+q.push*dt,c+36,c+924);q.push*=.86;}
    restos=restos.filter(q=>steps-q.desde<CAIDO.baja+CAIDO.queda+CAIDO.va&&q.x-c>-160&&q.x-c<1120);
  }
  /* ---------- B133 · LA ENERGIA ----------
     Los jefes sueltan un COMPLETO, que llena la vida. Con 60 o menos, el ultimo de una pelea suelta una SOPAIPILLA (+30), una por tramo; y el conductor,
     que aguanta mucho, deja dos por el camino. La maquina de la combinacion, si se rompe, una LATA.
     B137: se come sola al pasar por encima, SIEMPRE, y suena a lo que es. Con la vida llena se le da un mordisco y el resto queda de COLACION: una sola,
     al lado de la barra, que se come sola cuando la vida baja a 30. Si ya hay una igual o mejor, da puntos. */
  const ENERGIA={completo:100,lata:100,sopaipilla:30,poca:60},HAMBRE=30;
  const NOMBRE={completo:'¡COMPLETO!   /   VIDA LLENA',lata:'¡BIEN HELADA!   /   ENERGÍA AL MÁXIMO',sopaipilla:'UNA SOPAIPILLA',pan:'UNA MARRAQUETA',botiquin:'BOTIQUÍN',corazon:'REMEDIO'};
  const SABE=t=>t==='lata'?'bebe':t==='botiquin'||t==='corazon'?'cura':'mastica';
  let tragos=[];                                               // lo que va del suelo a la boca: solo dibujo
  function come(tipo,vida,x,y){
    const llena=p.hp>=100,di=(t,n)=>{if(route&&!(route.banner>0&&route.notice?.startsWith('¡FALLA')))notice(t,n);};
    A.fx(SABE(tipo),p.x);tragos.push({tipo,x,y,k:0});bursts.push({x:p.x,y:p.y-120*hondo(p.y),color:'#b5f644',life:.24});
    if(!llena){p.hp=Math.min(100,p.hp+vida);if(tipo==='lata')p.magic=0;di(NOMBRE[tipo]+(vida<100?'   /   +'+vida+' DE VIDA':''),90);return;}
    if(ENERGIA[tipo]>(ENERGIA[p.colacion]||0)){p.colacion=tipo;di('A LA COLACIÓN   /   SE USA SOLA CUANDO HAGA FALTA',130);return;}
    const n=vida>=100?300:100;score+=n;di('¡QUÉ RICO!   /   +'+n+' PTS',80);
  }
  // Con la vida en 30 o menos y algo guardado, se lo come ahi mismo.
  function colacion(){
    const t=p.colacion;if(!t||p.hp<=0||p.hp>HAMBRE)return;
    p.colacion=null;p.comio=steps+80;come(t,ENERGIA[t],p.x+30,p.y-60);
  }
  function suelta(tipo,x,y){
    if(!route)return;
    const l=route.sueltas??=[],c=piso();let u=Math.round(c+capped(x,70,890));
    for(let i=0;i<8&&l.some(q=>Math.abs(q.x-u)<72);i++)u=u-c>817?Math.round(c+120+i*20):u+72;      // nunca una encima de otra
    l.push({id:tipo+'-'+steps+'-'+l.length,tipo,vida:ENERGIA[tipo],x:u,y:capped(y,400,452),desde:steps});      // salta y cae: se ve antes de poder tomarlo
  }
  const CAE=22,enAire=it=>it.desde!=null&&steps>=it.desde&&steps-it.desde<CAE;
  const enPiso=()=>{
    const a=via.recogidas?.(route)||[],b=route.sueltas;
    if(!b?.length)return a;
    const c=route.cam-piso();return [...b.map(q=>({...q,x:q.x+c})),...a];
  };
  function alivio(e){
    if(!route||p.hp>ENERGIA.poca||p.hp<=0||e.paco||e.tren||e.agente)return;
    const tramo=e.refuerzoMC?'mc':via.id+route.safe.index;
    if(route.alivio===tramo||reserve.length||foes.some(o=>o!==e&&o.hp>0&&!o.tren))return;
    route.alivio=tramo;suelta('sopaipilla',e.x,e.y);
  }
  function bajaDe(e){
    alivio(e);
    if(e.refuerzoMC)return;
    if(e.agente)return;                                       // refuerzos que el jefe vuelve a llamar: no suman puntos ni bajas
    kills++;
    if(e.horda&&route?.horda&&(route.horda.cayo=(route.horda.cayo||0)+1)%Horda.REGLA.colacion===0)suelta('sopaipilla',e.x,e.y);      // iban a clases: llevaban colación
    if(e.paco&&route){
      route.papelX=Math.round(Math.min(Alameda.boca+22,Math.max(Alameda.boca-428,route.cam+e.x)));route.papelT=steps;route.papelDe=e.y;      // cae y deja el papel ahi mismo
      suelta('completo',papelX()-route.cam-150,436);
    }
    if(route){
      route.chain=steps-route.killStep<=180?Math.min(10,route.chain+1):0;
      route.killStep=steps;
      score+=Math.round((e.paco?500:e.heavy?200:e.runner?150:100)*(1+route.chain/10));
    }else score+=e.heavy?200:100;
  }
  /* ---------- EQUIPO (modulo compartido: game/equipo.js) ----------
     Recogidas que cambian lo que hace J. El tiempo es de JUEGO (un paso por
     `tick`), asi la pausa no lo gasta. Lo puro (numeros, cono, objetivos) vive en
     `Equipo`; aqui solo lo que toca al mundo. */
  function equipar(tipo){
    p.eq=Equipo.nuevo(tipo);p.arma=null;                 // el puño hace una sola cosa: o tira lingotes o usa el arma de la calle
    cancelCharge();queued=null;fired=keys.has('hit');   // el dedo que ya estaba en J no carga el especial
    A.fx('power',p.x);
    notice('¡'+Equipo.TIPOS[tipo].nombre+'!   /   '+(dedo()?(Equipo.TIPOS[tipo].uso==='mantener'?'MANTÉN ':'TOCA ')+'PUÑO':(Equipo.TIPOS[tipo].uso==='mantener'?'MANTÉN ':'PULSA ')+'A'),120);
  }
  function tomarArma(it){
    const tipo=via.tomarArma?.(route,it.id);
    if(!tipo)return;
    const T=armaDe(tipo);
    p.eq=null;p.arma={id:tipo,usos:T.usos};            // reemplaza la anterior sin duplicarla
    cancelCharge();queued=null;fired=keys.has('hit');
    A.fx('toma',p.x);notice('¡'+T.nombre+'!   /   '+T.usos+' USOS   /   '+(dedo()?'TOCA PUÑO':'PULSA A'),120);
  }
  const armaDe=id=>via.armas?.[id];
  const nombreOferta=it=>it.urbano?armaDe(it.tipo).nombre:Equipo.TIPOS[it.tipo].nombre;
  function tomar(it){
    if(it.urbano){tomarArma(it);return;}
    if(it.vida){
      route.sueltas=route.sueltas.filter(q=>q.id!==it.id);if(it.tipo==='lata')route.lata=false;come(it.tipo,it.vida,it.x-route.cam,it.y);
      if(via===Alameda&&route.safe.index===5&&it.tipo==='completo'){route.safe.comio=true;route.safe.hp=p.hp;checkpoint(true);}      // no se cobra dos veces al recargar
      return;
    }
    route.tomadas.add(it.id);
    if(it.tipo==='corazon'){                 // el corazon: +30, sin pasar de 100
      come('corazon',30,it.x-route.cam,it.y);
    }else equipar(it.tipo);
    if(it.consume){                           // lo consumido queda MARCADO en el control: no se cobra dos veces
      via.consumir?.(route,it);
      route.safe.hp=p.hp;
      checkpoint(true);
    }
  }
  // La primera recogida se toma SOLA al tocarla; con equipo puesto solo se OFRECE
  // (E o el boton contextual): nunca se pisa un equipo sin que la persona lo pida.
  function recogerTick(){
    const previa=p.ofrece;p.ofrece=null;
    if(!route)return;
    const mundoX=route.cam+p.x;
    for(const it of enPiso()){
      if(enAire(it))continue;
      const cura=it.vida||it.tipo==='corazon';
      if(Math.abs(it.x-mundoX)<(cura?46:34)&&Math.abs(it.y-p.y)<(cura?34:30)){
        // El corazon se toma siempre; un arma sin equipo tambien, salvo que sea una ELECCION (`elige`),
        // que solo se ofrece: tomar la primera que se roza dejaria sin elegir.
        if(cura||(!p.eq&&!p.arma&&!it.elige))tomar(it);else p.ofrece=it;
        return;
      }
    }
    // R15: las armas de ocasion SIEMPRE se ofrecen (se puede pasar de largo con las manos libres)
    const of=via.ofertas?.(route,mundoX,p.y)||[];if(of.length)p.ofrece=previa?.urbano&&previa.id===of[0].id?previa:of[0];   // la MISMA oferta entre pasos: el gesto la revalida por identidad
  }
  function cambiarEquipo(){
    if(!p.ofrece)return;
    const it=p.ofrece;p.ofrece=null;tomar(it);
  }
  function lanzarChoripan(){
    const T=Equipo.TIPOS.parrilla;
    p.eq.municion--;
    p.tiro=steps+10;
    proy.push({x0:p.x,x:p.x,y:p.y,dir:p.face,edad:0,alt:0,alc:T.alcance,vuelo:T.vuelo,dano:T.dano});
    p.attacks=(p.attacks||0)+1;
    A.fx('swish',p.x);
  }
  function lanzarEmpanada(){
    const T=Equipo.TIPOS.bazuca;
    p.eq.municion--;p.eq.espera=T.espera;
    p.tiro=steps+10;
    proy.push({tipo:'bazuca',x0:p.x,x:p.x,y:p.y,dir:p.face,edad:0,alt:48,vel:T.vel/60,alc:T.alcance});
    p.attacks=(p.attacks||0)+1;
    A.fx('power',p.x);
    if(p.eq.municion<=0)retirarEquipo();     // la sexta: el proyectil sigue, el puño vuelve (sin septimo tiro)
  }
  // F02: el lingote sale de la mano a los siete pasos de pulsar. Hasta entonces viaja con quien lo tira y no toca a nadie.
  const tirando=()=>p.eq?.tipo==='cobre'&&desdeTiro()<TIRO.fin;      // al tirar se planta, igual que al pegar un puño
  function lanzarLingote(){
    const T=Equipo.TIPOS.cobre;
    p.eq.municion--;p.eq.espera=T.espera;
    p.tiro=steps+10;
    proy.push({tipo:'cobre',fase:'vuela',x0:p.x,x:p.x+p.face*T.mano,y:p.y,dir:p.face,edad:-1,alt:Equipo.arco(0)[1]});      // -1: este mismo paso ya cuenta uno, y tiene que ir a la par de la mano
    p.attacks=(p.attacks||0)+1;
    A.fx('swish',p.x);
  }
  function cobreTick(q){
    const T=Equipo.TIPOS.cobre;
    if(q.fase==='vuela'){
      if(q.edad<=T.suelta){q.x0=p.x;q.y=p.y;q.dir=p.face;}
      const [rec,alt]=Equipo.arco(q.edad);q.x=q.x0+q.dir*rec;q.alt=alt;
      if(q.edad<T.suelta)return;
      const e=alcanzables().find(e=>e.hp>0&&Math.abs(e.x-q.x)<30&&close(e,q));
      if(e){
        damage(e,T.dano,q.dir,'item');A.fx('metal',e.x);
        if(e.hp>0&&!e.jefe&&!e.paco){e.hurt=T.bota;e.botado=steps+Math.round(T.bota*60);e.haciaDonde=q.dir;}
        q.otro=Equipo.rebota(q,alcanzables(),e);q.fase=q.otro?'rebota':'cae';q.k=0;q.x1=q.x;q.y1=q.y;q.alt1=Math.max(q.alt,60);
        q.dir=q.otro?Math.sign(q.otro.x-q.x)||q.dir:-q.dir;
      }else if(q.edad>=T.vuelo){q.fase='cae';q.k=0;q.x1=q.x;q.alt1=q.alt;A.fx('metal',q.x);}
    }else if(q.fase==='rebota'){                 // salta de uno a otro y no sigue
      const t=Math.min(1,++q.k/T.salto),e=q.otro;
      q.x=q.x1+(e.x-q.x1)*t;q.y=q.y1+(e.y-q.y1)*t;q.alt=q.alt1+(96-q.alt1)*t+120*t*(1-t);
      if(t<1)return;
      if(e.hp>0){damage(e,T.rebote,q.dir,'item');A.fx('metal',e.x);}
      q.fase='cae';q.k=0;q.x1=q.x;q.alt1=q.alt;q.dir=-q.dir;
    }else{                                       // en el suelo ya no pega: rebota una vez, queda y se apaga
      const t=++q.k,a=q.alt1-.55*t*t,cae=Math.sqrt(q.alt1/.55),u=t-cae;
      q.x=q.x1+q.dir*26*Math.min(1,t/(cae+10));
      q.alt=a>0?a:Math.max(0,3.2*u-.45*u*u);
      if(t>=46)q.listo=true;
    }
  }
  /* ---------- ALIADOS (F03 y F04: game/aliados.js) ----------
     El modulo decide; aqui esta lo que toca al juego. Sus golpes no pasan por `damage`: ni racha, ni puntaje, ni bajas. */
  function golpeAliado(e,n,dir,bota=.7){
    const q=Math.min(n,e.hp-Aliados.MINIMO);if(q>0)recibe(e,q);
    e.wind=e.attack=e.warn=e.dash=0;e.cool=Math.max(e.cool,.55);e.baila=0;
    e.hurt=bota;e.botado=steps+Math.round(bota*60);e.haciaDonde=dir;e.push=dir*240*(e.heavy?.65:1);
    bursts.push({x:e.x-dir*20,y:e.y-96*hondo(e.y),color:'#ff8fb8',life:.16});
  }
  const mundoAliado={get foes(){return foes.filter(e=>!Entradas.llega(e));},get p(){return p;},get steps(){return steps;},get agarrado(){return p.grip?.e;},
    get quedan(){return route.locked&&(foes.length>0||reserve.length>0||wave<Cercos.olas(route,via.sectors[route.safe.index]).length);},
    golpea:golpeAliado,fx:(k,x)=>A.fx(k,x)};
  function aliadoTick(){
    if(!route)return;
    if(via.visita?.quien&&!route.visitado&&route.locked&&(!route.cerco||route.pronto)&&route.safe.visita>0&&route.safe.visita===route.safe.index&&wave===(route.pronto?1:via.sectors[route.safe.index].waves.length)&&foes.length&&Aliados.lista(via.visita?.quien)){
      if((route.llama=(route.llama||0)+1)>=via.visita?.espera){route.visitado=true;route.aliado=Aliados.nuevo(via.visita?.quien,mundoAliado);}
    }
    if(route.aliado&&!Aliados.paso(route.aliado,mundoAliado))route.aliado=null;
  }
  // Estallido: daño a TODO lo que este a <= 88 del centro, una sola vez por victima. El dueño
  // no esta en `foes`, asi que queda excluido (sin fuego amigo).
  function estallar(q){
    expl.push({x:q.x,y:q.y,t:0});
    A.fx('thunder',q.x);
    for(const e of alcanzables()){
      if(e.hp<=0)continue;
      const n=Equipo.danoBazuca(Math.hypot(e.x-q.x,e.y-q.y));
      if(n>0)damage(e,n,q.dir,'item');
    }
  }
  // Un paso de vuelo. Pega 24 UNA vez al primero de su carril que encuentre; si no, cae a los 30.
  function proyTick(){
    for(const q of proy){
      q.edad++;
      if(q.tipo==='cobre'){cobreTick(q);continue;}
      if(q.tipo==='bazuca'){                    // recto, a 9 por paso; estalla ante el primero o al alcance
        const rec=Math.min(q.alc,q.vel*q.edad);
        q.x=q.x0+q.dir*rec;
        const topa=alcanzables().find(e=>e.hp>0&&Math.abs(e.x-q.x)<30&&close(e,q));
        if(topa||rec>=q.alc){q.listo=true;estallar(q);}
        continue;
      }
      q.x=q.x0+q.dir*q.alc*q.edad/q.vuelo;
      q.alt=Equipo.altura('parrilla',q.edad);
      for(const e of alcanzables()){
        if(e.hp>0&&Math.abs(e.x-q.x)<30&&close(e,q)){q.listo=true;damage(e,q.dano,q.dir,'item');break;}
      }
    }
    proy=proy.filter(q=>!q.listo&&(q.tipo||q.edad<q.vuelo));
    for(const x of expl)x.t++;
    expl=expl.filter(x=>x.t<16);
  }
  function pulsoEquipo(){
    const T=Equipo.TIPOS[p.eq.tipo];
    const lista=Equipo.objetivos(p.eq,p,alcanzables(),hondo(p.y));
    for(const e of lista){
      if(e.tren){damage(e,T.dano,p.face,'item');continue;}
      if(e.jefe){golpeJefe(e,T.dano,p.face,'item');continue;}
      recibe(e,T.dano);
      e.x=capped(e.x+p.face*T.empuje,...Entradas.topes(e));
      p.chain=steps-p.lastContact<=72?p.chain+1:1;p.lastContact=steps;p.best=Math.max(p.best||0,p.chain);
      if(!route)score+=25;
      bursts.push({x:e.x,y:e.y-90*hondo(e.y),color:T.colores.borde,life:.16});
      if(e.hp<=0)bajaDe(e);
    }
    if(lista.length){p.attacks=(p.attacks||0)+1;if(now-lastImpact>.06){A.fx('swish',p.x);lastImpact=now;}}
  }
  function equipoTick(){
    recogerTick();
    const eq=p.eq;
    if(!eq)return;
    const T=Equipo.TIPOS[eq.tipo];
    const libre=!p.hurt&&!p.dodge&&!p.grip&&!p.attack;
    if(T.uso==='mantener'){
      const usa=keys.has('hit')&&libre;
      eq.activo=usa;
      if(usa){
        if(eq.pulso===0)pulsoEquipo();
        eq.pulso=(eq.pulso+1)%T.pulso;
      }else eq.pulso=0;
    }else{
      // pulsar: la cocción corre sola; sin choripanes se espera la siguiente (el equipo no se retira)
      eq.activo=false;
      Equipo.cocina(eq);
      if(eq.espera>0)eq.espera--;                // separacion minima entre tiros (bazuca)
      if(eq.pedido>0){
        eq.pedido--;
        if(eq.municion>0&&!(eq.espera>0)&&libre){
          eq.pedido=0;
          ({bazuca:lanzarEmpanada,cobre:lanzarLingote}[eq.tipo]||lanzarChoripan)();
        }
      }
      if(!p.eq)return;
      if(eq.tipo==='cobre'&&!eq.municion&&steps-(p.tiro-10)>=14){retirarEquipo();return;}      // con el octavo ya en el aire, se le cae el casco
    }
    if(--eq.pasos<=0){
      // Agotado: vuelve el puño. Si J sigue abajo no carga el especial: hay que
      // soltar y volver a pulsar (`fired` se limpia al soltar).
      retirarEquipo();
    }
  }
  // Agotado el equipo (o gastada la ultima empanada): vuelve el puño. Si J sigue abajo no
  // carga el especial: hay que soltar y volver a pulsar (`fired` se limpia al soltar).
  function retirarEquipo(){
    if(p.eq?.tipo==='cobre')proy.push({tipo:'cobre',casco:true,fase:'cae',x0:p.x,x:p.x,x1:p.x,y:p.y,dir:-p.face,mira:p.face,edad:60,k:0,alt:158,alt1:158});      // se le cae el casco
    p.eq=null;p.ofrece=null;held=0;fired=keys.has('hit');
    A.fx('click',p.x);
  }
  let haciaArriba=false,caraGesto=0,caraGestoHasta=-1;     // R12: la direccion del barrido prevalece SOLO durante ese ataque
  function attack(kind){
    p.recover=0;
    let nearest=moves[kind].range*hondo(p.y)||960;
    const axis=dx+Number(keys.has('right'))-Number(keys.has('left'));
    if(caraGesto&&steps<=caraGestoHasta){p.face=caraGesto;caraGesto=0;}
    else if(Math.abs(axis)>=.15)p.face=Math.sign(axis);
    else{
      for(const e of foes){
        const gap=e.x-p.x;
        if(close(p,e)&&Math.abs(gap)<=nearest){
          nearest=Math.abs(gap);p.face=Math.sign(gap)||p.face;
        }
      }
    }
    const [voz,tono]={falzate:[9,.82],pedrito:[5,1],lamon:[7,1],eltono:[9,1],lamami:[7,.8],elboris:[9,1.14],tatan:[5,1.17],tiaevelyn:[7,.9],soajane:[7,1.08],papito:[5,.93],abuela:[7,.74],fiera:[7,1.14]}[hero.id];      // el banco trae tres voces: el tono hace las demas
    A.voice(voz+(kind!=='hit'?1:0),p.x,((kind==='power'?.86:1)+Math.random()*.08)*tono,.34);
    const arma=kind==='hit'&&p.arma?armaDe(p.arma.id):null;      // R15: el puño usa el implemento
    const m=arma||moves[kind];
    p.mv=arma||null;p.armaHits=0;p.usoGastado=false;
    if(kind==='hit')p.usedHit=true;
    if(kind==='kick')p.usedKick=true;
    p.attacks=(p.attacks||0)+1;
    p.struck=new Set();
    p.kind=kind;p.age=0;p.attack=m.wind+m.active;p.cool=p.attack+m.recover+(kind==='power'?powers[hero.ability].recupera||0:0);
    if(kind==='hit'){
      p.combo=arma?0:p.connected && steps-p.previous<42?(p.combo+1)%3:0;
      p.previous=steps; A.fx('swish',p.x);
    }else if(kind==='kick') A.fx('sweep',p.x);
    else{fired=true; held=0;}
    p.connected=false;
  }
  // R15: restar un uso; al agotarlo vuelve el puño, pero solo tras levantar el dedo (no carga el especial sin querer)
  function gastarUso(){
    if(!p.arma)return;
    p.arma.usos--;
    if(p.arma.usos<=0){
      p.rota={id:p.arma.id,desde:steps};p.arma=null;held=0;fired=keys.has('hit');      // el golpe termina con lo que queda en la mano (solo dibujo)
      A.clang?.(.3);notice('SE ROMPIÓ   /   VUELVE EL PUÑO',80);
    }else if(p.arma.usos===1)A.clang?.(.12);
  }
  function combat(){
    if(p.cool) p.cool--;
    if(keys.has('hit')&&!fired&&!p.magic&&!p.eq&&!p.arma){
      held=Math.min(chargeTime,held+1);
      if(held===30)A.fx('charge',p.x);
    }
    if(!p.cool&&!p.hurt){
      if(held>=chargeTime) attack('power');
      else if(queued) attack(queued.name);
      else if(assisted && keys.has('kick')) attack('kick');
      queued=null;
    }
    if(queued && --queued.ttl<=0)queued=null;
    if(!p.attack)return;
    p.attack--;p.age++;
    const m=p.mv||moves[p.kind];
    if(p.age<m.wind || p.age>=m.wind+m.active)return;
    if(p.kind==='power'){
      if(p.age!==m.wind)return;
      p.magic=recharge;
      p.usedPower=true;castPower();
      A.fx({voz:'guitarra',barrido:'lana',arbol:'arbolito',destello:'billetes',guagua:'guagua',panal:'panal',plumas:'plumas',gallina:'cocoroco'}[hero.ability]||'power',p.x); return;
    }
    const alcance=m.range*hondo(p.y);
    const dano=p.mv?m.damage:p.kind==='hit'&&p.combo===2?32:m.damage;
    if(p.mv){
      // R15: un solo dano por blanco por ataque; prioriza cercania y luego orden de aparicion; tope de blancos
      const cand=foes.map((e,i)=>({e,i,d:(e.x-p.x)*p.face})).filter(c=>!p.struck.has(c.e)&&c.d>=-15&&c.d<=alcance&&close(p,c.e))
        .sort((a,b)=>Math.abs(a.d)-Math.abs(b.d)||a.i-b.i).slice(0,Math.max(0,m.blancos-p.armaHits));
      for(const c of cand){
        p.struck.add(c.e);p.armaHits++;
        damage(c.e,dano,p.face,p.kind);
        if(!p.usoGastado){p.usoGastado=true;gastarUso();}      // un solo desgaste por ataque que contacta (aunque bloqueen)
      }
    }else for(const e of foes){
      const d=(e.x-p.x)*p.face;
      if(!p.struck.has(e) && d>=-15 && d<=alcance && close(p,e)){
        p.struck.add(e);
        damage(e,dano,p.face,p.kind);
      }
    }
    // R14: cajas, bolsas y televisores de BCD: el MISMO ataque, un contacto por objeto (opcionales).
    if(route)for(const g of via.golpeObjeto?.(route,{x:route.cam+p.x,y:p.y,face:p.face,alcance,dano,struck:p.struck})||[]){
      const sx=g.x-route.cam,roto=g.despues===2;
      if(g.t==='maquina')impact(sx,300,roto?'#ffe27a':'#ff9a78',roto?6:2);else impact(sx,roto?362:383,roto?'#a8683a':'#b5f644',0,roto?'roto':'puno');   // sin pausa de impacto extra por el objeto
      A.fx(SUENA[g.t][roto?1:0],sx);
      if(g.ultimaTele)A.acordeon();
      if(g.suelta){suelta(g.suelta,sx+(p.x>sx?70:-70),424);route.lata=true;}
      if(g.id==='P01'&&roto)A.sirena();      // R16: la sirena distorsionada contesta al semaforo
      for(let k=0;k<(roto?7:3);k++)bursts.push({astilla:true,x:sx+(k-3)*9,y:372-(k%3)*7,color:roto?'#a8683a':'#b5f644',life:.16+.02*(k%3)});
    }
    // E02: las mesas de la Fonda reciben el MISMO impacto (opcional: solo ese escenario las tiene).
    if(route)for(const g of via.golpeMesa?.(route,{x:route.cam+p.x,y:p.y,face:p.face,alcance,dano,struck:p.struck})||[]){
      const sx=g.x-route.cam;
      impact(sx,383,g.despues>g.antes&&g.despues===2?'#a8683a':'#ffcc60',g.despues===2&&g.antes<2?4:2,g.despues===2&&g.antes<2?'roto':'puno');
      A.fx(g.despues===2&&g.antes<2?'mesaRota':'madera',sx);
      if(g.despues>g.antes)for(let k=0;k<(g.despues===2?7:3);k++)bursts.push({astilla:true,x:sx+(k-3)*9,y:372-(k%3)*7,color:'#a8683a',life:.16+.02*(k%3)});
    }
  }
  // Lo que se golpea en la calle suena a lo que es: [al golpearlo, al romperse].
  const SUENA={caja:['carton','cartonRoto'],bolsas:['bolsa','bolsa'],tele:['tele','teleRota'],cajon:['madera','maderaRota'],poste:['metal','fierro'],semaforo:['metal','fierro'],botiquin:['botiquin','botiquinRoto'],maquina:['maquina','maquinaRota']};
  /* B143 y B153 · Las poses que el ilustrador hizo para cada poder. Las reglas son las de siempre (`powers`): esto solo elige el dibujo. -1: la hoja normal.
     Quien recibe un golpe, esquiva, camina o toma algo vuelve al dibujo normal en ese mismo paso: no queda ninguna guitarra en el aire. */
  const LAMINA={lamon:['voz',['guitarrazo-01','acorde-01']],pedrito:['tarot',['pose-pedrito-01','cartas-01']],tatan:['destello',['pose-tatan-01']],tiaevelyn:['barrido',['pose-tiaevelyn-01']],eltono:['rayo',['pose-eltono-01']],falzate:['rayo',['pose-falzate-01']],soajane:['guagua',['pose-soajane-01']],papito:['panal',['pose-papito-01']],abuela:['plumas',['pose-abuela-01']],fiera:['gallina',['pose-fiera-01']]};
  let lamina=null;
  const pasosPoder=()=>p.kind==='power'&&p.cool>0?moves.power.wind+moves.power.active+moves.power.recover+(powers[hero.ability].recupera||0)-p.cool+1:-1;
  function posePoder(){
    if(!lamina||LAMINA[hero.id][0]!==hero.ability||ocupado())return -1;
    const n=pasosPoder(),g=gallina(),lejos=g&&g.estado!=='posada';if(n>0&&(p.attack||!p.moving)){const i=Laminas.pose(n,hero.id);return lejos?Math.max(3,Math.min(i,5)):i;}      // B163 · mientras la gallina anda suelta, La Fiera le grita ánimo
    if(g&&!cargando())return g.estado==='posada'&&!p.moving&&!p.attack&&!p.cool?g.age-g.desde<16?6:7:-1;      // y al volver le aterriza en el brazo
    return cargando()?lejos?4:Laminas.carga(held-11,REDUCE,hero.id):-1;
  }
  const ocupado=()=>!!(p.hurt||p.recover||p.grip||p.dodge||p.eq||p.arma||route?.tren?.tira||route?.fin),cargando=()=>held>10&&!fired&&!p.magic&&!p.attack&&!p.moving;
  // B144 · Lo que La Tía Evelyn, El Boris y Tatán sostienen mientras cargan, hasta el paso en que lo sueltan. -1: nada en la mano.
  function manoPoder(){
    if(!Poderes.es(hero.ability)&&!Nuevos.listo(hero.ability)||ocupado())return -1;
    return p.kind==='power'&&p.attack&&p.age<moves.power.wind?chargeTime-11:cargando()?held-11:-1;
  }
  // La gallina de La Fiera, si anda fuera de su lado. Hay una sola: o acompaña, o va en el brazo, o vuela.
  const gallina=()=>cards.find(c=>c.type==='gallina'&&!c.fin)||null;
  function castPower(){
    const type=hero.ability, spec=powers[type];
    const antes=gallina();if(antes&&antes.estado!=='va'&&antes.estado!=='pica')antes.fin=true;      // se había quedado atrás volviendo: sus golpes ya los dio
    cards.push({type,base:p.x,x:p.x,y:p.y,dir:p.face,seen:new Set(),age:0,piso:piso(),mano:posePoder()>=0});      // `mano`: lo soltó la pose del ilustrador, así que sale de esa mano
    if(type==='tarot'){const e=primeroDe({reach:spec.length,width:spec.width},1);Object.assign(cards.at(-1),{cara:tiradas++%4,tope:e?Math.abs(e.x-p.x):1e9});return;}
    if(Nuevos.es(type)){Nuevos.lanza(cards.at(-1),mundoPoder);return;}
    if(spec.vuelo){lanzaArbol(spec,cards.at(-1));return;}
    pegaPoder(spec);
  }
  let tiradas=0;      // el Tarot parte cada vez por otro arcano: solo cambia el dibujo
  // Lo que ve un poder nuevo: dónde está quien lanza, a quién se puede tocar y cómo se le pega (sin empujón, como los demás).
  const mundoPoder={get x(){return p.x;},get y(){return p.y;},get piso(){return piso();},get paso(){return steps;},hondo,get cara(){return p.face;},get herida(){return !!(p.hurt||p.recover);},get lejos(){return p.eq?.tipo==='parrilla'?146:86;},get brazo(){return posePoder()>=0;},get fuera(){return !!gallina();},rivales:alcanzables,suena:(q,x)=>A.fx(q,x),pega(e,n,dir){damage(e,n,dir,'power');e.push=0;}};
  // El primero de frente, dentro del alcance y del carril.
  const primeroDe=(spec,zz)=>alcanzables().filter(e=>e.hp>0&&(e.x-p.x)*p.face>=0&&(e.x-p.x)*p.face<=spec.reach*zz&&Math.abs(e.y-p.y)<=spec.width).sort((a,b)=>(a.x-b.x)*p.face)[0];
  function lanzaArbol(spec,c){
    const zz=hondo(p.y),e=c.blanco=primeroDe(spec,zz)||null;
    c.d=e?(e.x-p.x)*p.face:spec.reach*zz;c.llega=Math.max(3,Math.round(c.d/spec.vuelo));
  }
  function plantaArbol(spec,c){
    let e=c.blanco,x=c.x+c.piso-piso()+c.dir*c.d;c.Y=c.y;
    if(e&&foes.includes(e)&&alcanzables().includes(e)){
      x=e.x;c.Y=e.y;damage(e,spec.damage,c.dir,'power');e.push=0;
      if(e.hp<=0&&!e.jefe&&!e.paco&&!e.tren){e.arbol=steps;c.victima=true;}
    }
    c.X=x+piso();A.fx('brota',x);
  }
  function pegaPoder(spec){
    const zz=hondo(p.y);
    for(const e of alcanzables()){
      const x=e.x-p.x,y=e.y-p.y;
      const inside=spec.rx ? (x/(spec.rx*zz))**2+(y/(spec.ry*zz))**2<=1
        : x*p.face>=0 && x*p.face<=spec.reach*zz && Math.abs(y)<=spec.width;
      if(!inside)continue;
      const dir=Math.sign(x)||p.face;

      damage(e,spec.damage,dir,'power');
      if(spec.calma&&!e.jefe)e.cool=Math.max(e.cool,spec.calma);
      if(spec.bota&&!e.jefe&&!e.paco&&e.hp>0){e.hurt=spec.bota;e.botado=steps+Math.round(spec.bota*60);e.haciaDonde=dir;}
      if(spec===powers.barrido&&!e.jefe&&!e.paco)e.lana=steps+Math.round(spec.bota*60);      // B144: solo dibujo
      e.push=0;
      e.x=capped(e.x+dir*spec.push,...Entradas.topes(e));
    }
  }
  function advanceEffects(){
    const spec=powers.tarot;
    for(const card of cards){
      card.age++;
      if(Nuevos.es(card.type)){Nuevos.paso(card,mundoPoder);continue;}
      if(card.age===card.llega)plantaArbol(powers[card.type],card);
      if(card.age===powers[card.type].otra)pegaPoder(powers[card.type]);      // el segundo anillo sale de donde este quien lo lanzo
      if(card.type!=='tarot')continue;
      const start=card.x;
      const end=Math.min(spec.length,card.age*spec.speed*dt);
      card.x=card.base+end*card.dir;
      for(const e of alcanzables()){
        if(!card.seen.has(e) && (e.x-start)*card.dir>=0 && (e.x-card.x)*card.dir<=0 && Math.abs(e.y-card.y)<=spec.width){
          const n=bursts.length;damage(e,spec.damage,card.dir,'power');card.seen.add(e);for(const b of bursts.slice(n))b.tarot=true;
        }
      }
    }
    cards=cards.filter(c=>Nuevos.es(c.type)?Nuevos.vive(c):c.type==='tarot'?c.age*spec.speed*dt<spec.length:c.age<(Poderes.es(c.type)||c.type==='arbol'?Poderes.VIDA[c.type]:powers[c.type].vida||16));
  }
  function hurtPlayer(e,amount){
    if(p.inv)return;
    p.hp=Math.max(0,p.hp-amount);p.inv=.86;p.hurt=.23;p.attack=0;p.dodge=0;
    // Un impacto fuerte abre una ventana de recuperación. Nunca repone
    // salud ni extiende la invulnerabilidad otorgada por el impacto.
    p.height=0;p.grip=null;p.missUntil=0;
    p.recover=amount>=12&&p.hp>0?27:0;
    // El aturdimiento conserva los 0,23 s originales. Hasta el paso 27
    // se puede cambiar de carril incluso si la esquiva estaba recargando.
    cancelCharge();p.connected=false;queued=null;p.chain=0;
    if(gesto)for(const ev of gesto.clas.interrumpir())ejecutarGesto(ev);     // R12: el daño cancela la carga, sin ataque al soltar
    if(route)route.chain=0;
    p.x+=e.face*18;clamp(p);A.fx('hurt',p.x);impact(p.x,p.y-95,'#ff294f');
    colacion();
  }
  // B141: en la Alameda pueden atacar dos o tres a la vez (`manos` del escenario), pero nunca avisan juntos: entre un aviso y el otro pasan SEPARA pasos.
  // El zarpazo (desde el Centro): el que camina se planta fuera del alcance del puño, avisa ABALANZA.aviso pasos con su franja en el suelo y
  // cruza de un salto. Pega lo mismo de siempre; se evita cambiando de carril o con la esquiva, y lo corta una patada.
  // La franja que se ve ES lo que pega: `desde` de largo, contado de donde avisó, y `ancho` a cada lado (como la carga del corredor).
  const ABALANZA={desde:172,hasta:96,aviso:36,vuela:7,paso:98,ancho:24};
  const enZarpazo=e=>(p.x-e.lx)*e.face<=ABALANZA.desde*hondo(e.y)&&Math.abs(p.y-e.y)<ABALANZA.ancho;
  const SEPARA=24;let avisoEn=-99;const avisa=()=>{avisoEn=steps;};
  function occupied(){
    let n=0;for(const o of foes)if(o.wind>0||o.warn||o.dash||o.esc?.fase==='aviso'||o.esc?.fase==='activo')n++;
    const caben=route&&!assisted&&via.manos?.(route)||1;return jefeAmenaza()||n>=caben||caben>1&&steps-avisoEn<SEPARA;
  }
  // R16 · empujon con escudo del blindado: aviso en el suelo 42 pasos (54 con asistencia), carril y direccion FIJOS al
  // empezar; luego 6 pasos activos (alcance 138, |dy|<27, maximo 12 de dano UNA vez) y 54 pasos expuesto sin guardia.
  function escudoTick(e){
    const q=e.esc;
    if(!q)return false;
    if(q.fase==='aviso'){
      if(--q.t<=0){q.fase='activo';q.t=6;A.fx('sweep',e.x);}
      return true;
    }
    if(q.fase==='activo'){
      const rel=(p.x-e.x)*q.dir;
      if(!q.golpeo&&!p.inv&&!p.dodge&&rel>=-10&&rel<=138&&Math.abs(p.y-q.y)<27){q.golpeo=true;hurtPlayer({face:q.dir},12);}
      if(--q.t<=0){q.fase='expuesto';q.t=54;e.guard=false;e.cool=1.3;}
      return true;
    }
    if(--q.t<=0){e.esc=null;e.guard=e.guard0!==false&&!assisted;}   // sin recuperar guardia mientras esta expuesto
    return true;
  }
  function empujonDe(e,gap){
    if(e.hurt||e.attack||e.cool>0||occupied())return false;
    if(Math.abs(gap)>=130||!close(p,e))return false;
    e.guard0=e.guard!==false&&e.guard0!==false;
    e.esc={fase:'aviso',t:assisted?54:42,dir:Math.sign(gap)||e.face,y:e.y};avisa();
    e.face=e.esc.dir;
    A.voice(12,e.x,.74,.4);
    return true;
  }
  /* PACO ZOMBIE, el jefe de la Alameda. Dos mitades con UNA idea cada una:
     1) con escudo: la patada rebota; el puño, el arma o el especial lo ABREN por PACO.abre pasos y recien ahi duele. Ataca con el
        empujon del blindado (aviso en el suelo, carril fijo). No se le puede encadenar: a los PACO.aguante golpes seguidos contesta.
     2) a media vida pierde el escudo, suelta el baston (P02, seis golpes) y corre: carga por el carril como el corredor. */
  const PACO={hp:240,mitad:120,abre:130,aguante:6};
  function pacoRecibe(e,n,dir){          // true: aguanto el golpe sin interrumpirse (duele igual)
    const entero=!!(e.esc&&e.esc.fase!=='expuesto')||e.warn||e.dash;
    e.golpes=steps-e.ultimo<70?e.golpes+1:1;e.ultimo=steps;
    if(e.hp<=0)return false;
    if(!e.fase2&&e.hp<=PACO.mitad){
      e.fase2=true;e.guard=e.guard0=false;e.abre=0;e.esc=null;e.golpes=0;e.pierde=steps+170;
      via.soltarBaston?.(route,route.cam+e.x,e.y,route.cam+p.x);
      A.fx('break',e.x);A.voice(12,e.x,.7,.6);impact(e.x,e.y-110,'#9dffca',9);
      return false;
    }
    if(!entero&&e.golpes>=PACO.aguante){  // contesta: corta el encadenado con un empujon avisado
      e.golpes=0;e.hurt=0;e.guard=false;e.guard0=!e.fase2&&!assisted;
      e.esc={fase:'aviso',t:assisted?54:42,dir:Math.sign(p.x-e.x)||e.face,y:e.y};avisa();e.face=e.esc.dir;A.voice(12,e.x,.74,.5);
      p.chain=steps-p.lastContact<=72?p.chain+1:1;p.lastContact=steps;p.best=Math.max(p.best||0,p.chain);
      impact(e.x-dir*24,e.y-119*hondo(e.y),'#ffb323',3);A.fx('punch',e.x);
      return true;
    }
    if(!entero)return false;
    p.chain=steps-p.lastContact<=72?p.chain+1:1;p.lastContact=steps;p.best=Math.max(p.best||0,p.chain);p.connected=true;
    impact(e.x-dir*24,e.y-119*hondo(e.y),'#9dffca',2);A.fx('punch',e.x);
    return true;
  }
  function pacoTick(e,gap){
    if(e.esc)return escudoTick(e);
    if(e.abre>0&&--e.abre===0&&!e.fase2&&!assisted){e.guard=true;A.fx('block',e.x);}
    // Al perder el escudo busca el carril del jugador antes de cargar. El aviso sigue fijando el rumbo.
    if(e.fase2&&!assisted&&!e.warn&&!e.dash&&!e.rest&&e.cool<=0&&Math.abs(gap)>140&&Math.abs(p.y-e.y)>=24){
      e.y+=capped(p.y-e.y,-1.65,1.65);e.face=Math.sign(gap);e.stride+=dt;return true;
    }
    if(e.fase2&&runCharge(e,gap))return true;
    return empujonDe(e,gap);
  }
  // Lo que queda en el suelo: el cuerpo y el papel. Se dibuja con los actores para respetar quien pasa por delante.
  // B133: al recargar con Paco vencido, su completo sigue ahi mientras no se haya comido.
  const guardaCompleto=()=>{if(route?.via==='alameda'&&route.safe.index===5&&!route.safe.comio&&!route.sueltas)suelta('completo',papelX()-route.cam-150,436);};
  const caido=()=>route?.via==='alameda'&&(route.papelX!=null||route.safe.index===5)&&!route.stairs?[{x:papelX()-route.cam+62,y:PAPEL_Y-22,suelo:true}]:[];
  function dibujaCaido(a){
    // B133: antes aparecia ya tendido. Ahora se desploma en 26 pasos desde donde estaba peleando; al recargar, ya esta en el suelo.
    const t=route.papelT!=null&&!REDUCE?capped((steps-route.papelT)/26,0,1):1,k=t*t,de=route.papelDe??a.y;
    ctx.save();ctx.translate(Math.round(a.x),Math.round(a.y+(de-a.y)*(1-k)));
    ctx.fillStyle='#120c1eb0';ctx.beginPath();if(Jefes.tiene('paco'))ctx.ellipse(0,-2,60+28*k,9+3*k,0,0,Math.PI*2);else ctx.ellipse(-6,-9,60+52*k,10+5*k,0,0,Math.PI*2);ctx.fill();
    const suya=Jefes.tiene('paco');
    if(suya){                                  // B158: se queda con las manos vacias, se sienta de golpe y la carta se le va de la mano
      const sienta=t>=.4,r=REDUCE||!sienta||t>=1?0:Math.sin((t-.4)/.6*Math.PI)*7;
      ctx.save();if(!sienta)ctx.rotate(.2*t/.4);ctx.translate(0,-r);Jefes.pinta(ctx,'paco',!sienta?6:route.papelT!=null&&!REDUCE&&steps-route.papelT<CARTA.sale?7:8,1);ctx.restore();
    }
    const c=enemyRects[3],h=190+22*(1-k),w=c[2]*h/c[3];
    if(!suya){ctx.save();ctx.translate(98*k,6*k);ctx.scale(1,1-.54*k);ctx.rotate((-Math.PI/2+.12)*k);ctx.drawImage(atlasBlindado(),...c,0,-h,w,h);ctx.restore();}
    ctx.restore();
    if(route.safe.papel)return;
    const vuela=cartaEnSuelo()||REDUCE?1:(steps-route.papelT-CARTA.sale)/CARTA.cae;if(vuela<0)return;      // planea hasta el suelo
    const x=papelX()-route.cam,b=REDUCE?0:Math.sin(now*5),alto=(1-vuela)*(suya?92:132);
    ctx.save();ctx.translate(Math.round(x+(suya?34*(1-vuela):0)+Math.sin(vuela*9.4)*34*(1-vuela)),PAPEL_Y+6);
    if(vuela<1){ctx.fillStyle='#120c1e88';ctx.beginPath();ctx.ellipse(0,0,14+20*vuela,4+5*vuela,0,0,Math.PI*2);ctx.fill();ctx.translate(0,-alto);ctx.rotate(Math.cos(vuela*9.4)*.55*(1-vuela));}
    ctx.fillStyle='#ffe07a';ctx.globalAlpha=vuela<1?0:.34+.14*b;ctx.beginPath();ctx.ellipse(0,0,58,20,0,0,Math.PI*2);ctx.fill();ctx.globalAlpha=1;
    ctx.lineJoin='round';ctx.lineWidth=4;ctx.strokeStyle='#1a1016';ctx.fillStyle='#f6ecd2';
    ctx.beginPath();ctx.moveTo(-30,0);ctx.lineTo(2,-17);ctx.lineTo(30,2);ctx.lineTo(-4,18);ctx.closePath();ctx.stroke();ctx.fill();
    ctx.strokeStyle='#a3121c';ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(-17,0);ctx.lineTo(1,-9);ctx.moveTo(-11,5);ctx.lineTo(9,-5);ctx.moveTo(-5,10);ctx.lineTo(9,3);ctx.stroke();
    ctx.fillStyle='#a3121c';ctx.beginPath();ctx.arc(17,3,4,0,Math.PI*2);ctx.fill();
    if(vuela>=1)flecha(0,-46+5*b);
    ctx.restore();
  }
  function flecha(x,y){
    ctx.lineJoin='round';ctx.lineWidth=7;ctx.strokeStyle='#14210a';ctx.fillStyle='#caff41';
    ctx.beginPath();ctx.moveTo(x-20,y-13);ctx.lineTo(x+20,y-13);ctx.lineTo(x,y+13);ctx.closePath();ctx.stroke();ctx.fill();
  }
  // Con el papel leido, la boca del Metro se ilumina y llama.
  function dibujaBajada(){
    if(route?.via!=='alameda'||route.safe.index!==5||!route.safe.papel||route.stairs)return;
    const x=Math.round(Alameda.boca-route.cam);if(x>1150)return;
    ctx.save();
    const g=ctx.createLinearGradient(0,262,0,396);g.addColorStop(0,'#caff4100');g.addColorStop(1,'#caff4180');
    ctx.globalAlpha=REDUCE?.7:.62+.3*Math.sin(now*6);ctx.fillStyle=g;ctx.beginPath();ctx.moveTo(x-136,262);ctx.lineTo(x+136,262);ctx.lineTo(x+176,396);ctx.lineTo(x-176,396);ctx.closePath();ctx.fill();
    ctx.globalAlpha=1;for(let i=0;i<3;i++)flecha(x,266+i*38+(REDUCE?0:7*Math.sin(now*6-i*.7)));
    ctx.restore();
  }
  function runCharge(e,gap){
    if(e.rest){e.rest--;return true;}
    if(e.warn){
      if(--e.warn===0){e.dash=18;A.fx('sweep',e.x);}
      return true;
    }
    if(e.dash){
      e.x=capped(e.x+e.face*240/18,36,924);
      if(!e.landed && !p.dodge && Math.abs(p.x-e.x)<24 && Math.abs(p.y-e.y)<24){
        e.landed=true;hurtPlayer(e,12);
      }
      if(--e.dash===0){e.cool=72*dt;e.rest=e.landed?0:42;}
      return true;
    }
    if(e.cool>0 || occupied() || Math.abs(gap)<180 || Math.abs(gap)>250 || Math.abs(p.y-e.y)>=24)return false;
    e.face=Math.sign(gap);e.warn=assisted?47:36;e.landed=false;avisa();
    A.voice(12,e.x,1.16,.48);
    return true;
  }
  function notice(str,duration,segunda){
    route.notice=str;route.banner=duration;
    route.noticeSegunda=segunda||null;route.noticeMitad=segunda?Math.floor(duration/2):0;
  }
  // `conEquipo`: solo el punto de control de un sector DESPEJADO fotografia el equipo. Perder una
  // vida (o fijar la asistencia) escribe el guardado SIN tocar `eq`: si no, morir guardaria lo que
  // se gasto y el reintento ya no restituiria el control previo.
  function checkpoint(conEquipo=false){
    if(conEquipo&&route.tomadas){const e=Equipo.restaurar(Equipo.guardable(p.eq))?Equipo.guardable(p.eq):null;if(e||via!==Alameda)route.safe.eq=e;else delete route.safe.eq;}
    if(conEquipo&&armaDe('bate')){if(p.arma)route.safe.arma={id:p.arma.id,usos:p.arma.usos};else delete route.safe.arma;}   // R15: ID y durabilidad, solo en un sector despejado
    if(conEquipo){if(p.colacion)route.safe.colacion=p.colacion;else delete route.safe.colacion;}
    via.fotografiar?.(route,conEquipo);
    // `load` rechaza una partida con racha sobre 200 o puntaje sobre 99000: sin este tope, jugar demasiado bien la borraba.
    route.safe.best=tope(route.safe.best,200);route.safe.score=tope(route.safe.score,99000);
    route.volatile=!via.save(hero.id,route.safe);
  }
  // Lo que viaja con la partida al pasar de un escenario a otro. La carga va validada y solo
  // con enteros; los proyectiles en vuelo NO viajan (se desechan al dejar el nivel).
  const tope=(v,n)=>Math.min(n,v||0);
  function semillaDeTraspaso(){
    return {hp:p.hp,lives:route.safe.lives,kills,score:tope(score,99000),elapsed:now,best:tope(p.best,200),assist:!!p.usedAssist,
      ...(p.colacion?{colacion:p.colacion}:null),eq:via===Alameda?null:Equipo.guardable(p.eq)};      // el casco se queda en la Alameda
  }
  // R01: si ese heroe ya tiene una partida de la Linea 1, el traspaso no la pisa
  // en silencio. El primer toque pide confirmar; solo uno posterior (pasados
  // 700 ms, para que un doble toque no confirme por accidente) reemplaza.
  // PORTADA o cerrar la app cancela y deja ambas partidas como estaban.
  let pideDesde=0;
  function confirmado(){
    const otro=VIAS[via.sigue]?.load(hero.id);
    if(!otro||otro.desenlace)return true;      // una campaña terminada no es una partida que se pierda: su final ya esta en el historial
    const t=performance.now();
    if(pideDesde&&t-pideDesde>700){pideDesde=0;return true;}
    if(!pideDesde){
      pideDesde=t;
      const nom=VIAS[via.sigue].title;
      $('retry').textContent='REEMPLAZAR TU '+nom+' GUARDADA ▸';
      $('stats').textContent+='\nYA TIENES UNA PARTIDA DE '+nom+'. TOCA DE NUEVO PARA REEMPLAZARLA, O VUELVE A LA PORTADA PARA CONSERVARLAS.';
      $('cierreNota').textContent='Ya tienes una partida guardada ahí. Toca de nuevo para reemplazarla.';
    }
    return false;
  }
  // R03: el rival nace DENTRO del vagon, en su asiento, y no por una puerta. Se
  // anuncia con aviso, sonido y un destello en el asiento, y tarda un segundo
  // en ponerse de pie (cool) antes de poder pegar.
  // Los dos eventos obligatorios necesitan un adulto, al margen del turno de las oleadas.
  const pasajeraDeEvento=()=>Zombis.gente.some(z=>z.id==='senora')?'senora':null;
  function levantarPasajero(q){
    foes.push({x:q.x,y:q.y,face:Math.sign(p.x-q.x)||1,pasajero:true,traza:q.otro?Zombis.elige('walk'):pasajeraDeEvento(),runner:false,heavy:false,guard:false,
      hp:36,cool:1,wind:0,hurt:0,stride:0,attack:0,dash:0,warn:0,rest:0,push:0});
    notice('¡UN PASAJERO SE LEVANTA!',120);
    Firma.sound('wave');A.voice(11,q.x,.8,.5);
    bursts.push({x:q.x,y:q.y-70,color:'#ffcf61',life:.16});
  }
  // C07: en la penumbra sale una embestida del corredor que ya existe (misma franja
  // roja, mismo golpe de 12) apuntada AL CARRIL DEL JUGADOR. Siempre hay salida: el
  // aviso dura 52 pasos (64 con asistencia, mas que los 36/47 normales) y sirve
  // salir del carril caminando o esquivar; con la esquiva en recarga alcanza de sobra para salir a pie.
  function embestidaDeApagon(){
    // El apagón exige una carga inmediata. Una escolar distraída no puede iniciarla.
    const lado=p.x<480?1:-1;
    const traza=pasajeraDeEvento();
    foes.push({x:capped(p.x+lado*225,60,900),y:p.y,face:-lado,runner:true,heavy:false,guard:false,apagon:true,traza,
      hp:32,cool:0,wind:0,hurt:0,stride:0,attack:0,dash:0,warn:assisted?64:52,rest:0,push:0,landed:false});
  }
  // En el tramo extendido las luces avanzan sin invadir la zona de frenado.
  // Nunca uno encima del otro: el segundo cae al lado libre mas cercano.
  const caeJefe=e=>{
    const L=route.caidos??=[],o=L[0];let x=capped(e.x,150,820);
    if(o&&Math.abs(x-o.x)<200)x=o.x+(x>=o.x&&o.x<=620||o.x<350?200:-200);
    L.push({tipo:e.tren,x,y:capped(e.y,404,452),dir:e.face,t:steps});
  };
  function entrarTren(fase){
    clearInput();foes=[];restos=[];reserve=[];proy=[];cards=[];next=freeze=0;
    Object.assign(p,{attack:0,height:0,hurt:0,grip:null,dodge:0,cool:0,inv:0});
    route.banner=0;
    const v=route.tren?.v??1,d=route.tren={fase,t:0,n:0,reloj:Jefes.tren.limite,v};
    if(fase==='intro'){
      Object.assign(p,{x:Cabina.MANDO,y:426,face:1});route.caidos=(route.caidos||[]).filter(q=>q.tipo==='mc');
      route.reintento={score,kills,best:p.best,now};A.fx('charge',p.x);
    }else{
      d.fase='entrada';d.e=rivalTren('mc');foes.push(d.e);route.caidos=[];
      Firma.sound('last');
    }
  }
  function rivalTren(tipo){
    const x=tipo==='conductor'?860:p.x>510?202:755;
    return {tren:tipo,hp:Jefes.tren[tipo],x,y:424,face:p.x<x?-1:1,heavy:true,
      pose:0,stride:0,wind:0,warn:0,dash:0,rest:0,hurt:0,attack:0,cool:0,push:0};
  }
  // La mano en la palanca: quieto frente al tablero, con el paso despejado.
  const enMando=()=>!!route?.tren&&['paso','freno'].includes(route.tren.fase)&&!foes.length&&p.x>=Cabina.MANDO-34&&(route.tren.fase==='freno'||route.tren.t>=60);
  function jala(d){
    if(!d.tira){d.tira=true;d.freno=Cabina.freno.nuevo();clearInput();Object.assign(p,{x:Cabina.MANDO,y:426,face:1,attack:0,cool:0,moving:false});}
    Cabina.freno.aprieta(d.freno);d.golpe=steps;haptico();
  }
  const haptico=()=>{try{if(touch.matches&&!REDUCE)navigator.vibrate?.(12);}catch{}};
  // Directo a la pelea con el conductor: MC Zombie ya esta en el suelo y su completo, servido a un segundo de camino.
  const COMPLETO_MC=[Cabina.MANDO-560,432];
  function alConductor(){
    route.speed=1;route.caidos=[{tipo:'mc',x:236,y:446,dir:1,t:-999}];
    entrarTren('intro');suelta('completo',...COMPLETO_MC);
  }
  const CHOQUE=78;
  function mcTick(d,e){
    const t=d.t,f=Jefes.tren.fase(t);
    if(t===0){d.libre=Jefes.libreDe(p.y,d.n++);d.origen=e.x;d.dir=e.face=Math.sign(p.x-e.x)||-1;d.toco=false;A.fx('charge',e.x);}
    e.exp=f==='acople';
    e.pose={aire:2,rima:3,carga:1,bajo:3,acople:4,respiro:Math.floor(t/15)%2}[f];
    if(t===54)A.voice(12,e.x,1.12,.48);
    if(f==='rima'&&!d.toco&&Jefes.carrilDe(p.y)!==d.libre&&Math.abs(p.x-Jefes.tren.onda(d))<42&&!p.dodge){
      hurtPlayer(e,12);d.toco=true;
    }
    if(t===144){A.fx('charge',e.x);d.toco=false;}
    if(t===192)A.fx('kick',e.x);
    if(f==='bajo'&&!d.toco&&Math.abs(p.x-e.x)<=150){if(!p.dodge)hurtPlayer(e,16);d.toco=true;}      // el bajo es UN golpe: quien lo esquiva cuando le llega, ya lo pasó
    if(t===204)A.fx('break',e.x);
    if(f==='respiro'){
      e.face=Math.sign(p.x-e.x)||e.face;
      e.x+=capped(p.x-e.face*220-e.x,-2,2);e.y+=capped(p.y-e.y,-1,1);clamp(e);
      if(t===330&&e.hp<210&&foes.length===1){
        const x=p.x<480?876:84;
        foes.push({x,y:398,face:x>480?-1:1,refuerzoMC:true,hp:36,cool:.65,
          traza:'senora',stride:0,hurt:0,wind:0,attack:0,warn:0,dash:0,rest:0,push:0});
      }
    }
    d.t=(t+1)%420;
  }
  function conductorTick(d,e){
    const t=d.t;
    if(e.hp<=Jefes.tren.conductor*(2-(d.dio||0))/3&&(d.dio||0)<2){d.dio=(d.dio||0)+1;suelta('sopaipilla',p.x+(p.x>480?-150:150),p.y);}      // a dos tercios y a un tercio
    if(t<55){
      e.exp=false;e.face=Math.sign(p.x-e.x)||e.face;
      e.pose=Math.floor(t/13)%2;
      e.x+=capped(p.x-e.face*78-e.x,-4,4);e.y+=capped(p.y-e.y,-1.4,1.4);clamp(e);
    }
    if(t===55){
      d.carga=!!(d.n++%2)||Math.abs(e.x-p.x)>140;
      d.aviso=55+(d.carga?60:48)+(assisted?12:0);
      d.fin=d.aviso+(d.carga?24:10);d.toco=false;e.pose=2;
      e.face=Math.sign(p.x-e.x)||e.face;A.fx('charge',e.x);
    }
    if(t>=d.aviso&&t<d.fin){
      e.pose=3;if(t===d.aviso)A.fx('sweep',e.x);
      if(d.carga){e.x+=e.face*12;clamp(e);}
      const dist=(p.x-e.x)*e.face;
      if(!d.toco&&dist>=-10&&dist<=(d.carga?54:138)&&Math.abs(p.y-e.y)<27&&!p.dodge){
        hurtPlayer(e,d.carga?16:12);d.toco=true;
      }
    }
    if(t===d.fin){e.pose=4;e.exp=true;}
    if(++d.t>=d.fin+84){d.t=0;d.fin=d.aviso=undefined;}
  }
  // La palanca llegó abajo: desde aquí el tren frena solo y la llegada es un hecho.
  function frenar(d){
    clearInput();d.fase='llega';d.t=0;route.llega=Cabina.falta(0);
    delete route.safe.mc;delete route.safe.sinMc;                 // recien ahora la llegada es de verdad: cerrar aqui ya no devuelve a la pelea
    Object.assign(route.safe,{score,kills,hp:p.hp,elapsed:now,best:p.best||0,assist:!!p.usedAssist});checkpoint();
    A.fx('frenazo',p.x);
  }
  // La cámara de la punta: sigue a quien juega hacia la cabina, muestra la pelea y se abre para frenar. En pasos, no en cuadros.
  function moverVista(){
    const d=route.tren,V=route.vista??={enc:0,z:1};let enc=0,z=1;
    if(d?.fase==='paso')enc=capped(p.x-470,0,420);
    else if(d?.fase==='intro')enc=d.t<46?420:210;
    else if(d?.fase==='conductor'){const a=Math.min(p.x,d.e.x);enc=capped((p.x+d.e.x)/2-430,0,Math.min(210,Math.max(0,a-90)));}
    else if(d?.fase==='freno'||d?.fase==='llega'){z=.62;enc=capped(p.x-130,0,330);}
    else if(route.detenido)enc=capped(p.x-640,0,420);                          // de vuelta al vagon sin perder a quien juega
    const k=REDUCE?.35:d?.fase==='intro'&&d.t<46?.2:.055;
    V.enc+=(enc-V.enc)*k;V.z+=(z-V.z)*k;
    if(Math.abs(enc-V.enc)<.4)V.enc=enc;if(Math.abs(z-V.z)<.002)V.z=z;
  }
  function pasoTren(){
    if(via!==Linea2||route.safe.index!==2||route.detenido||!route.ultimoTramo||route.apagon.fase!==4)return false;
    if(!route.tren){
      route.rodado=(route.rodado||0)+route.speed;A.rodar(route.speed*.45);
      if(!foes.length&&!reserve.length)entrarTren('mc');
      return true;
    }
    const d=route.tren,e=d.e,V=Cabina.V;
    // Sin nadie en los mandos el tren se dispara; la palanca lo va sujetando y la frenada lo lleva a cero.
    const meta=d.fase==='freno'?V.loca-(V.loca-V.frena)*(d.freno?.q||0):['paso','intro','conductor'].includes(d.fase)?V.loca:V.crucero;
    if(d.fase!=='llega'&&d.fase!=='choque')d.v+=(meta-d.v)*.02;
    if(d.fase!=='llega'||d.t<Cabina.LLEGADA){route.rodado=(route.rodado||0)+d.v;route.suelo=(route.suelo||0)+d.v*Cabina.PASO;}
    A.rodar(Math.min(1,d.fase==='mc'||d.fase==='entrada'?.45:d.v*.6));
    if(d.fase==='entrada'){
      e.pose=Math.floor(d.t/15)%2;
      if(++d.t===100){d.fase='mc';d.t=0;}
    }else if(d.fase==='mc'){
      if(e.hp<=0){
        d.fase='paso';d.t=0;caeJefe(e);route.antes=p.colacion;
        // B138: MC Zombie queda vencido en el guardado. Cerrar desde aqui y volver cae directo en el conductor.
        route.safe.sinMc=true;Object.assign(route.safe,{score,kills,hp:p.hp,elapsed:now,best:p.best||0,assist:!!p.usedAssist});checkpoint(true);
        p.magic=0;A.fx('power',p.x);suelta('completo',capped(p.x+150,300,640),p.y);      // queda camino a la cabina
      }else mcTick(d,e);
    }else if(d.fase==='paso')d.t++;
    else if(d.fase==='intro'){
      const t=++d.t,u=capped((t-14)/34,0,1);
      if(t===12){A.fx('kick',p.x);A.voice(12,Cabina.X0+90,.92,.5);impact(p.x+30,p.y-100,'#ffde82',2);}
      p.x=Cabina.MANDO+(610-Cabina.MANDO)*(1-(1-u)**1.7);p.height=u>0&&u<1?58*4*u*(1-u):0;p.face=1;      // vuela de espaldas: una parábola, y cae de pie
      if(t===48)A.fx('boot',p.x);
      if(t>=210){
        p.height=0;freeze=0;clearInput();d.fase='conductor';d.t=0;d.e=rivalTren('conductor');foes.push(d.e);Firma.sound('last');
      }
    }else if(d.fase==='conductor'){
      if(e.hp<=0){d.fase='freno';d.t=0;d.freno=null;caeJefe(e);suelta('completo',Cabina.MANDO-170,430);clearInput();bursts=[];A.fx('break',e.x);}
      else if(--d.reloj<=0){
        d.fase='choque';d.t=0;clearInput();foes=[];proy=[];cards=[];A.fx('choque',760);if(!REDUCE)Firma.cut('loss');
      }else{
        const s=Math.ceil(d.reloj/60);
        if(s!==d.seg){d.seg=s;if(s<=15)A.fx(s<=10?'alarma':'tic',480);}      // los ultimos quince segundos se oyen
        conductorTick(d,e);
      }
    }else if(d.fase==='choque'){                                  // no se alcanzo a frenar: el tren se estrella
      d.v=Math.max(0,d.v-.06);
      if(++d.t>=CHOQUE){mode='life';clearInput();message('¡EL TREN CHOCÓ!','Se estrelló contra el que estaba detenido adelante.\nVuelve a la cabina: '+Jefes.tren.limite/60+' segundos para frenarlo.','REINTENTAR');}
    }else if(d.fase==='freno'){
      d.t++;
      if(d.tira){
        if(assisted&&d.dedo&&controls.has('hit')&&d.t%9===0)jala(d);      // con asistencia basta mantener apretado
        if(Cabina.freno.paso(d.freno))A.fx('palanca',p.x);
        p.x=Cabina.MANDO+16-44*d.freno.q;
        if(d.freno.q>=1)frenar(d);
      }
    }else if(d.fase==='llega'){
      const t=++d.t,N=Cabina.LLEGADA;
      d.v=V.frena*Math.max(0,1-t/N);route.llega=Cabina.falta(t);
      if(t===N)A.fx('drag',p.x);
      if(t>=N+34){                               // detenido en su lugar: se abre la puerta con el contrato de siempre
        const lejos=Linea2.sectors[2].start-route.cam;
        route.tren=null;route.detenido=true;route.abordo=false;route.speed=0;route.anden=1;route.llega=null;route.frenaOn=true;
        route.cam+=lejos;route.rodado-=lejos;A.rodar(0);
      }
    }
    return true;
  }
  /* EL RELOJ DEL CHOQUE (B137): lo mas grande de la pantalla despues de los que pelean. Los segundos, y debajo el tren acercandose al que esta
     detenido. Bajo quince segundos se pone rojo y late; con movimiento reducido cambia el color y no late. */
  function dibujaReloj(reloj){
    const T=Jefes.tren.limite,s=Math.ceil(reloj/60),u=1-reloj/T,mal=reloj<=900,muy=reloj<=600,f=(reloj%60)/60;
    if(mal){ctx.save();const g=ctx.createRadialGradient(480,270,250,480,270,590);g.addColorStop(0,'#ff102000');g.addColorStop(1,muy?'#ff1020b8':'#ff10207a');ctx.globalAlpha=REDUCE?.6:.35+.65*f;ctx.fillStyle=g;ctx.fillRect(0,0,960,540);ctx.restore();}
    ctx.save();ctx.translate(484,122);
    ctx.fillStyle='#0c0a18f2';ctx.beginPath();ctx.roundRect(-190,-41,380,88,10);ctx.fill();ctx.lineWidth=4;ctx.strokeStyle=mal?'#ff3b30':'#ffd84a';ctx.stroke();
    ctx.save();ctx.translate(-116,-1);if(mal&&!REDUCE){const k=1+.14*f*f;ctx.scale(k,k);}
    ctx.textAlign='center';ctx.font='62px Bungee,Impact,sans-serif';ctx.lineWidth=9;ctx.lineJoin='round';ctx.strokeStyle='#120c1e';const n=String(s);ctx.strokeText(n,0,21);ctx.fillStyle=mal?'#ff5a45':'#fff6db';ctx.fillText(n,0,21);ctx.restore();
    text('SEGUNDOS',-116,38,11,'#ffe597','center');
    text(muy?'¡VA A CHOCAR!':'PARA EL CHOQUE',58,-15,19,mal?'#ff8062':'#ffedbc','center');
    // la via: el tren propio avanza hasta el que esta detenido
    ctx.fillStyle='#3b3354';ctx.fillRect(-42,24,204,5);for(let x=-38;x<160;x+=14)ctx.fillRect(x,22,4,9);ctx.fillStyle=mal?'#ff3b30':'#ffd100';ctx.fillRect(-42,24,150*u,5);
    const tren=(x,c,luz,d)=>{ctx.fillStyle='#120c1e';ctx.beginPath();ctx.roundRect(x-19,5,38,21,5);ctx.fill();ctx.fillStyle=c;ctx.beginPath();ctx.roundRect(x-17,7,34,17,[4,8,3,3]);ctx.fill();ctx.fillStyle='#19142b';for(let k=0;k<3;k++)ctx.fillRect(x-13+k*9,10,6,6);ctx.fillStyle=luz;ctx.fillRect(x+d*14-2,18,5,4);};
    tren(144,'#8d889b',mal&&(REDUCE||f>.5)?'#ff2a2a':'#a32020',-1);tren(-26+136*u,'#fff6db','#fff27a',1);
    ctx.restore();
  }
  // El choque: el golpe, el fogonazo y todo a negro. El mensaje llega despues.
  function dibujaChoque(d){
    const t=d.t/CHOQUE;ctx.save();
    if(!REDUCE&&d.t<9){ctx.globalAlpha=1-d.t/9;ctx.fillStyle='#fff6db';ctx.fillRect(0,0,960,540);}
    ctx.globalAlpha=Math.min(1,Math.max(0,(t-.3)/.5));ctx.fillStyle='#0b0716';ctx.fillRect(0,0,960,540);
    const k=REDUCE?1:Math.min(1,.4+d.t/12),a=Math.min(1,d.t/6);ctx.globalAlpha=a;ctx.translate(480,262);ctx.scale(k,k);ctx.rotate(REDUCE?0:-.05);
    ctx.fillStyle='#ff8a2a';ctx.strokeStyle='#120c1e';ctx.lineWidth=10;ctx.lineJoin='round';ctx.beginPath();for(let i=0;i<26;i++){const r=i%2?150:226+(i*37)%34,b=i*Math.PI/13;ctx.lineTo(Math.cos(b)*r*1.35,Math.sin(b)*r*.72);}ctx.closePath();ctx.stroke();ctx.fill();
    ctx.fillStyle='#ffe27a';ctx.beginPath();for(let i=0;i<26;i++){const r=i%2?112:172+(i*23)%22,b=i*Math.PI/13;ctx.lineTo(Math.cos(b)*r*1.35,Math.sin(b)*r*.72);}ctx.closePath();ctx.fill();
    ctx.textAlign='center';ctx.font='84px Bungee,Impact,sans-serif';ctx.lineWidth=16;ctx.strokeText('¡CRASH!',0,30);ctx.fillStyle='#d8132e';ctx.fillText('¡CRASH!',0,30);ctx.restore();
  }
  function pistaTren(d){
    const boton=G()?'TOCA LA PANTALLA':dedo()?'TOCA FRENAR':'PULSA A';
    if(d.fase==='entrada')return 'MC ZOMBIE   /   «¡ÚLTIMA RIMA ANTES DEL PARQUE!»';
    if(d.fase==='paso')return foes.length?'DESPEJA EL PASILLO':enMando()?'EL TREN VA DESBOCADO   /   '+boton:route.sueltas?.some(q=>q.tipo==='completo')&&p.hp<100?'TOMA EL COMPLETO   /   TE LLENA LA VIDA':d.t<105?'¡SEGUNDO AIRE!   ·   ESPECIAL LISTO':d.t<330?'CENTRAL: «¡FRENE! ¡HAY UN TREN DETENIDO ADELANTE!»':'SI NADIE LO FRENA, CHOCA   /   VE A LA CABINA  ▸';
    if(d.fase==='intro'||d.fase==='choque')return '';
    if(d.fase==='freno')return d.tira?(assisted?'¡MANTÉN FRENAR!':d.freno.q<.06&&d.t>0?'¡'+boton+' MUCHAS VECES!':steps-d.golpe>40?'¡NO AFLOJES!   /   MÁS RÁPIDO, MÁS FUERZA':'¡DALE, DALE!   /   LA PALANCA CEDE'):enMando()?'¡LA PALANCA!   /   '+boton:'NADIE CONDUCE   /   ENTRA A LA CABINA  ▸';
    if(d.fase==='llega')return d.t<Cabina.LLEGADA?'¡ESTÁ FRENANDO!':'PARQUE O’HIGGINS';
    if(d.fase==='conductor')return d.e.exp?'¡AHORA!   /   ESTÁ EXPUESTO':d.e.pose===2?'¡SAL DE LA FRANJA!':d.reloj<=900?'¡VAMOS A CHOCAR!   /   ACÁBALO YA':'VENCE AL CONDUCTOR   /   O EL TREN SE ESTRELLA';
    return {aire:'¡BUSCA EL CARRIL VERDE!',rima:'¡ONDAS!   /   AL CARRIL LIBRE',carga:'¡VIENE EL BAJO!   /   ALÉJATE DE ÉL',bajo:'¡ESQUIVA!',acople:'¡ACOPLE!   /   ATACA AHORA',respiro:'PREPARA EL SIGUIENTE ATAQUE'}[Jefes.tren.fase(d.t)];
  }
  // La horda, paso a paso: suenan los celulares al pasar, se turnan si despertaron, y se acaba cuando pasó el último o cayó el último.
  function hordaTick(h){
    h.t++;
    if(h.fase==='furia'){
      Horda.turnos(foes,p.x);
      if(h.t<150&&h.t%30===1)A.fx('horda',h.t%60>30?200:760);
      if(!foes.some(e=>e.horda)){h.fase='fin';notice(...Horda.TEXTO.cayo);Firma.sound('wave');}
      return;
    }
    const cerca=foes.filter(e=>e.horda&&Math.abs(e.x-p.x)<90);
    if(cerca.length&&!h.toco){h.toco=true;p.susto=0;p.alivio=steps+90;}
    if(cerca.length&&h.t-h.avisa>38){h.avisa=h.t;A.fx('mensaje',cerca[0].x);}
    if(h.t%36===1&&foes.some(e=>e.horda&&e.x>-20&&e.x<1240))A.fx('horda',h.toco?480:820);      // no para hasta que pasó el último
    foes=foes.filter(e=>!e.horda||e.x>-130);
    if(!h.premio&&!foes.some(e=>e.horda&&e.x>p.x-110)){h.premio=true;score+=Horda.REGLA.premio;notice(...Horda.TEXTO.paso);}      // quedaron todos atras, aunque aun se vean
    if(!foes.some(e=>e.horda))h.fase='fin';
  }
  function resolveRoute(){
    if(route.fin)return;                                    // E06: ya gano; lo que falte del paso no quita vidas
    const safe=route.safe;
    if(!p.hp){
      safe.lives--;safe.hp=100;safe.assist=!!p.usedAssist;
      if(safe.lives){
        checkpoint();
        mode='life';Firma.sound('loss');
        message('¡ARRIBA!','Vidas restantes · '+safe.lives+'   /   '+safe.score+' pts en el control','CONTINUAR');
      }else{
        via.save(hero.id,null);
        Finales.anota(hero.id,'derrota',Recibo.nuevoId(),{...fotoFinal({score,kills,hp:0,best:p.best||0,elapsed:now,assist:p.usedAssist}),lugar:via.sectors[Math.min(via.visible(route),via.sectors.length-1)].name});
        mode='result';Firma.cut('loss');
        message('TE ATRAPARON',score+' PTS   /   '+kills+' ZOMBIES   /   '+Math.ceil(now)+' S','OTRA VEZ',true);
      }
      return;
    }
    if(route.duelo?.fase==='relevo'){if(mode==='fight')abreRelevo();return;}
    if(route.duelo?.fase==='pelea')return;                     // el jefe manda: ni oleadas ni puertas
    if(pasoTren())return;
    if(!route.locked){
      if(route.banner>0)route.banner--;
      route.ocio=p.moving||foes.length?0:(route.ocio||0)+1;if(route.ocio===Cercos.OCIO)route.libre=steps;      // B145: quien se queda parado vuelve a ver la flecha
      // R03: el tren y el combate son independientes. Mientras haya un rival
      // vivo (o por entrar), el escenario no abre; y puede levantar un pasajero.
      route.abordo=foes.length>0||reserve.length>0;
      const asiento=via.pasajero?.(route,foes.length);
      if(asiento)levantarPasajero(asiento);
      if(via.reta?.(route,hero.id,p)){iniciaDuelo();return;}
      const cam0=route.cam,llego=via.travel(route,p);
      if(via.asoma?.(route,p)){const h=Horda.nueva(route.cam);route.horda=h.est;foes.push(...h.l);p.susto=steps+80;A.fx('horda',800);A.voice(13,820,.8,.4);}
      if(route.horda)for(const e of foes)if(e.horda)e.x-=route.cam-cam0;      // la horda camina por el pasillo, no por la pantalla
      if(route.aliado){const a=route.aliado,d=route.cam-cam0;for(const k of ['x','x0','x1','mx'])if(a[k]!==undefined)a[k]-=d;for(const e of [a.eje,a.ido])if(e)e.x-=d;}      // y quien ayuda tambien es de la calle
      for(const q of proy)if(q.tipo==='cobre')for(const k of ['x','x0','x1'])q[k]-=route.cam-cam0;      // tira caminando: el lingote es de la calle, no de la pantalla
      // C05: el aviso de freno y el timbre de apertura los dispara el tren, una vez cada uno.
      if(via===Metro||via===Linea2)A.rodar(route.speed);
      if(route.sonido){A.fx(route.sonido);route.sonido=null;}
      const ap=route.apagon;
      if(ap){
        // C07: el aviso se ve (texto) ademas de oirse; sin sonido igual se anticipa.
        if(ap.aviso){ap.aviso=false;notice('¡FALLA ELÉCTRICA!   /   SAL DEL CARRIL',170);A.fx('apagon',480);}
        if(ap.golpe&&foes.length<3){ap.golpe=false;embestidaDeApagon();}
      }
      if(llego){
        if(route.detenido){A.motivo3(.75);notice('¡DETUVISTE EL TREN!',150);}
        cards=[];wave=0;spawn();Firma.sound('wave');
      }else if(route.stairs){
        clearInput();p.attack=p.cool=p.height=p.dodge=0;p.moving=true;cards=[];route.entryY=p.y;
        if(via===Metro||via===Combinacion||via===Linea2){
          route.entryX=p.x;
          route.doorX=via===Metro?150+330*Math.round((p.x-150)/330):via.salida.x;
          p.face=route.doorX>=p.x?1:-1;
        }
        A.fx('sweep');
      }
      return;
    }
    if(foes.length||reserve.length)return;
    const sector=via.sectors[safe.index],cerco=route.cerco;
    if(wave<Cercos.olas(route,sector).length){
      if(!next){next=now+1.3;p.hp=Math.min(100,p.hp+14);}
      if(now>=next)spawn();
      return;
    }
    if(++route.wait<(cerco?20:36))return;
    cards=[];route.libre=steps;
    if(cerco){Cercos.abre(route);p.hp=Math.min(100,p.hp+14);notice('PANTALLA DESPEJADA   /   SIGUE  ▸',80);A.fx('sigue',860);return;}      // B145: se abre sola, sin punto de control; el mismo respiro que entre dos oleadas
    route.locked=false;route.wait=0;
    // C08: un guardado en `parque` a secas es de quien ya llego. Con `mc` falta vencer a los dos jefes y frenar: se retoma ahi.
    if(via===Linea2&&safe.index===1)route.ultimoTramo=safe.mc=true;
    Object.assign(safe,{index:safe.index+1,score,kills,hp:p.hp,elapsed:now,best:p.best||0,assist:!!p.usedAssist});
    checkpoint(true);Firma.sound('wave');
    // R17: una misma señal (re-la-fa) enlaza las cuatro etapas, siempre tambien por escrito
    const senal=via.senal?.[via.sectors[safe.index]?.id],[txt,dur,segunda]=via.aviso(route,sector);
    if(senal?.texto)notice(txt,Math.max(dur,240),senal.texto);else notice(txt,dur,segunda);
    if(senal)({pulso:()=>A.pulso(),motivo:()=>A.motivo3(senal.claridad),corte:()=>A.corte()})[senal.tipo]();
  }
  const resumenDe=bonus=>kills+' ZOMBIES   ·   '+Math.ceil(now)+' S   ·   '+(p.usedAssist?'ASISTIDO':'NORMAL')+'\n'+
    (bonus?(score-bonus)+' + '+bonus+' BONO   =   '+score+' PTS':score+' PTS');
  function descend(){
    const t=++route.stairs/96;
    if(route.stairs===1&&fondoCierre())new Image().src='assets/cierre-'+fondoCierre()+'-01.webp';      // para que ya esté al abrirse el resultado
    const meta=via.salida;
    p.stride+=dt;
    if(route.doorX!=null){
      p.x=route.entryX+(route.doorX-route.entryX)*Math.min(1,t*2);
      p.y=route.entryY+(356-route.entryY)*Math.max(0,(t-.4)/.6);
    }else{p.x+=(meta.x-p.x)*.085;p.y=route.entryY+(meta.y-route.entryY)*Math.min(1,t*2);}
    if(t<1)return;
    mode='result';route.cleared=true;
    route.carga=via===Alameda?null:Equipo.guardable(p.eq);      // D07: la carga que cruza el arco
    proy=[];expl=[];                         // y los proyectiles en vuelo se desechan al dejar el nivel
    // C04: solo un escenario que CIERRA una etapa (`bono`) concede el bono y la
    // victoria. Bajar en Los Heroes es una combinacion, no un final: la etapa 2
    // se completa al bajar en Parque O'Higgins. Y si hay un destino que continua,
    // el guardado propio se conserva hasta cruzar: cerrar la app en este parte no
    // debe costar la partida.
    const alterno=via.duelo?.(hero.id)==='alterno';
    const bonus=via.bono?1000+5*p.hp:0;
    score+=bonus;
    if(via.bono)Firma.cut('win');else Firma.sound('wave');
    const resumen=resumenDe(bonus)+
      ((route.vueltoOk=!!via.vueltoCompleto?.(route))?'\nVUELTO RESCATADO   ·   $1.600':'');
    // R08 · V5: antes de liberar el control se persiste el recibo (solo en campaña con destino y sin final alternativo).
    // Si la escritura falla se CONSERVA el control previo: es el puente que queda.
    let liberar=!via.conserva;
    if(via.sigue&&!via.conserva&&route&&!alterno){
      const rec={v:1,id:Recibo.nuevoId(),hero:hero.id,origen:route.via,destino:via.sigue,
        semilla:semillaDeTraspaso(),
        resultado:{titulo:via.final[0],cuerpo:via.final[1]+'\n'+resumen,share:!!via.bono}};
      if(Recibo.escribir(rec))route.cierre=rec.id;else liberar=false;
    }
    if(liberar)via.save(hero.id,null);   // un escenario que CONSERVA su control (Metro, combinacion, Fonda) no lo borra al terminar
    if(alterno){
      // E03: la secuencia se puede ver o omitir; en los dos casos hay UN desenlace y ningun jefe.
      route.alterno=true;adjudica('alterno');route.final=finalDe(hero.id);resumenAlterno=resumen;
      secuencia=0;paginaAlterna();return;
    }
    message(via.final[0],via.final[1]+'\n'+resumen,via.sigue&&!siguiente()?'OTRA VEZ':via.final[2]||'OTRA VEZ',!!via.bono);pintaCierre();
  }
  let secuencia=null,resumenAlterno='';
  // `alterno` es opcional en el contrato de un escenario: solo la Fonda lo trae.
  const datosAlterno=()=>via.alterno?.paginas?{paginas:via.alterno?.paginas,titulo:via.alterno?.titulo,cuerpo:via.alterno?.cuerpo}:null;
  function paginaAlterna(){
    const A_=datosAlterno();
    $('vineta').removeAttribute('hidden');$('omitir').hidden=false;
    message(A_.titulo,A_.paginas[secuencia],secuencia<A_.paginas.length-1?'SIGUE  ▸':'VER EL FINAL  ▸');
    $('omitir').hidden=false;$('vineta').removeAttribute('hidden');     // message() no los toca, pero se dejan a la vista
  }
  function finAlterno(){
    const A_=datosAlterno();
    secuencia=null;$('omitir').hidden=true;$('vineta').setAttribute('hidden','');
    Firma.sound('wave');route.vistoEn=performance.now();sueltaFinal();
    message(A_.titulo,A_.cuerpo+'\n'+resumenAlterno,'JUGAR DE NUEVO',true);   // postal de intento: no es victoria
  }
  function cierraSecuencia(){limpiaRelevo();secuencia=null;$('omitir').hidden=true;$('vineta').setAttribute('hidden','');}
  function tick(){
    if(route?.stairs){descend();return;}
    if(route?.fin){celebra();return;}
    if(route?.tren||route?.vista)moverVista();
    if(route?.vista&&!route.tren&&route.vista.enc===0&&route.vista.z===1)route.vista=null;
    if(['intro','llega','choque'].includes(route?.tren?.fase)||route?.tren?.tira){steps++;advanceEffects();for(const b of bursts)b.life-=dt;bursts=bursts.filter(b=>b.life>0);pasoTren();return;}
    if(freeze>0){freeze--;return;}
    now+=dt;steps++;reinforce();
    gestoTick();recogeBotin();lecturaTick();if(!active())return;
    if(p.magic)p.magic--;
    for(const key of ['hurt','inv']) p[key]=Math.max(0,p[key]-dt);
    if(p.dodgeCool)p.dodgeCool--;
    if(p.recover)p.recover--;
    const throwing=!!p.grip;
    const dodging=p.dodge>0;
    if(dodging){
      const u=1-(--p.dodge)/12;
      p.y=p.dodgeFrom+(p.dodgeTo-p.dodgeFrom)*u*(2-u);
      p.stride+=dt*1.7;
    }else if(throwing)advanceThrow();
    else combat();
    let x=dx+Number(keys.has('right'))-Number(keys.has('left'));
    let y=dy+Number(keys.has('down'))-Number(keys.has('up'));
    const norm=Math.max(1,Math.hypot(x,y));
    p.moving=dodging||(!throwing && !p.hurt && !p.attack && !tirando() && Math.hypot(x,y)>0);
    if(p.moving&&!dodging){
      p.x+=x/norm*218*dt; p.y+=y/norm*133*dt;
      if(Math.abs(x)>.15&&!p.attack) p.face=Math.sign(x);
      p.stride+=dt*Math.max(.5,Math.min(1,Math.hypot(x,y))); clamp(p);          // palanca a medias, paso mas lento
      if(Math.floor(p.stride*2.4)!==Math.floor((p.stride-dt)*2.4))A.fx(route?.via==="combinacion"?"pasoMetro":"boot",p.x);
    }

    equipoTick();
    proyTick();
    aliadoTick();
    advanceEffects();if(hero.ability==='gallina')Nuevos.sigue(mundoPoder);
    for(const q of tragos)q.k++;tragos=tragos.filter(q=>q.k<16);
    foes=foes.filter(e=>e.hp>0||(yace(e),false));caidosTick();if(steps%12===0)sonidoTick();if(route)Publico.paso(route,via,foes,p);
    estatuaTick();const embobados=route?.via==='alameda'&&Estatua.hechiza(route.estatua);
    const ritmo=route&&!assisted&&via.ritmo?.(route)||1;
    for(const e of foes){
      if(e===p.grip?.e||e.tren)continue;
      if(e.jefe){esLucia()?luciaTick(e):jefeTick(e);continue;}
      e.hurt=Math.max(0,e.hurt-dt);e.cool-=dt;e.attack=Math.max(0,e.attack-dt);
      if(e.hurt&&(e.push||!e.horda)){e.x=capped(e.x+e.push*dt,...Entradas.topes(e));e.push*=.86;}
      if(e.hurt){e.baila=0;continue;}
      if(Entradas.llega(e)){const s=Entradas.suena(e);if(s)A.fx(s,e.x);if(Entradas.anda(e,dt))continue;}
      if(embobados&&!e.jefe){                               // B142: la estatua se movió. Nadie ataca ni camina hasta que termine; se les puede pegar igual
        e.wind=e.attack=e.warn=e.dash=0;e.lanza=false;e.cool=Math.max(e.cool,.5);e.face=Math.sign(Estatua.LUGAR.x-route.cam-e.x)||e.face;
        if(e.esc){e.esc=null;e.guard=e.guard0!==false&&!assisted;}
        continue;
      }
      if(e.baila>0||e.huye>0){                              // lo hicieron bailar, o retrocede ante el bombo: en los dos casos no ataca
        e.wind=e.attack=e.warn=e.dash=0;e.cool=Math.max(e.cool,.4);e.stride+=dt*.9;
        if(e.baila>0)e.baila--;
        else{e.huye--;const l=Math.sign(e.x-e.deQuien)||1;e.face=-l;e.x=capped(e.x+l*Aliados.REGLA.chinchineros.paso,60,900);}
        continue;
      }
      if(e.attack) continue;
      if(e.horda&&enCelular(e)){Horda.anda(e,dt);continue;}
      if(enCelular(e)){
        // Cruza sin seguir al jugador. Al llegar al extremo vuelve al área alcanzable.
        // Al doblar cambia de carril sin buscar al jugador. Los dos recorridos
        // pasan al alcance de toda la franja jugable, incluso en la última oleada.
        if(e.x<=80&&e.face<0){e.face=1;e.carril=408;}
        if(e.x>=880&&e.face>0){e.face=-1;e.carril=440;}
        if(e.carril)e.y+=capped(e.carril-e.y,-39*dt,39*dt);
        e.x+=e.face*(e.runner?86:60)*dt;
        e.stride+=dt;
        continue;
      }
      const gap=p.x-e.x;
      if(e.runner && runCharge(e,gap))continue;
      if(e.paco&&pacoTick(e,gap))continue;
      if(e.wind>0){
        e.wind=Math.max(0,e.wind-dt);
        if(e.lanza&&e.wind<ABALANZA.vuela*dt)e.x=capped(e.x+e.face*Math.min(ABALANZA.paso/ABALANZA.vuela,Math.max(0,gap*e.face-58)),...Entradas.topes(e));
        if(!e.wind){
          const zarpa=e.lanza;e.lanza=false;
          e.attack=.18; e.cool=(e.heavy?1.3:1.1)/ritmo;
          if(!p.inv && gap*e.face>=-10 && Math.abs(gap)<106*hondo(e.y) && (zarpa?enZarpazo(e):close(e,p))){
            hurtPlayer(e,e.heavy?16:10);
          }
        }
      }else{
        e.face=Math.sign(gap)||e.face;
        if(!e.runner&&!e.heavy&&!e.horda&&!assisted&&e.cool<=0&&Math.abs(gap)<ABALANZA.desde&&Math.abs(gap)>ABALANZA.hasta&&Math.abs(p.y-e.y)<20&&route&&via.abalanza?.(route)&&!occupied()){
          e.wind=ABALANZA.aviso*dt;e.lanza=true;e.lx=e.x;avisa();A.voice(14,e.x,1.12,.42);
        }else if(e.espera>0)Horda.ronda(e,p.x,dt);                         // la horda rodea y se turna: este espera el suyo
        else if(Math.abs(gap)>78 || !close(p,e)){
          if(Math.abs(gap)>78) e.x+=e.face*(e.paco?(e.fase2?78:56)/ritmo:e.heavy?44:e.runner?86:e.horda?Math.abs(gap)>430?170:120:60)*ritmo*dt;
          e.y+=capped(p.y-e.y,-39*dt,39*dt);e.stride+=dt;
          if(Math.floor(e.stride*1.85)!==Math.floor((e.stride-dt)*1.85))A.fx("drag",e.x);
        }else if(e.cool<=0 && (e.horda?foes.filter(o=>o.wind>0).length<Horda.REGLA.manos:!occupied()) && !e.blindado){
          e.wind=(e.heavy?42:30)*(assisted?1.3:1)*dt;e.lanza=false;avisa();
          A.voice(e.heavy?12:14,e.x,e.heavy?.82:1.06,.38);
        }
        if(!(e.espera>0))for(const o of foes){                       // los que rodean guardan su carril; solo se abren paso los que pelean
          if(o!==e && !(o.espera>0) && o!==p.grip?.e && Math.abs(o.x-e.x)<51 && Math.abs(o.y-e.y)<32){
            e.y=capped(e.y+(e.y>o.y?1:-1)*dt*45,370,468);
          }
        }
      }
    }
    if(route?.horda&&route.horda.fase!=='fin')hordaTick(route.horda);
    bursts=bursts.filter(b=>(b.life-=dt)>0);
    if(route){resolveRoute();return;}
    if(!p.hp || (!foes.length && !reserve.length && wave===3)){
      mode='result';
      const win=!!p.hp;
      if(win)score+=p.hp*5;
      Firma.cut(win?'win':'loss');
      message(win?'¡RESISTISTE!':'TE ATRAPARON',(p.usedAssist?'CON ASISTENCIA':'NORMAL')+'   ·   '+kills+' ZOMBIES   ·   '+score+' PTS   ·   '+Math.ceil(now)+' S'+(p.best>1?'\nMEJOR RACHA · '+p.best+' IMPACTOS':''),'OTRA VEZ',true);
    }else if(!foes.length && !reserve.length){
      if(!next){next=now+1.3;p.hp=Math.min(100,p.hp+14);}
      if(now>=next)spawn();
    }
  }
  // Regiones de los dos atlas. Anclar los pies y respetar la altura de cada pose.
  const atlas={
    falzate:[[59,18,265,347],[430,16,293,349],[875,16,170,349],[41,400,302,350],[421,399,309,351],[804,400,312,350]],
    pedrito:[[51,11,278,350],[419,12,297,348],[861,11,161,351],[25,396,331,350],[416,393,327,355],[777,396,338,352]],
    lamon:[[58,16,268,350],[432,16,288,350],[880,16,160,350],[45,400,294,349],[408,401,336,349],[809,400,303,350]],
    eltono:[[56,19,272,347],[425,17,291,349],[864,19,164,346],[38,397,307,352],[424,397,304,353],[793,398,334,352]],
    lamami:[[57,16,270,350],[437,16,279,349],[868,16,184,350],[48,400,290,349],[423,400,306,349],[809,400,304,350]],
    elboris:[[54,16,275,349],[431,17,291,348],[887,15,145,350],[35,402,314,348],[417,400,318,350],[798,400,324,350]],
    tatan:[[51,16,283,349],[427,16,298,350],[873,16,176,350],[37,400,311,350],[423,400,306,349],[800,400,321,350]],
    tiaevelyn:[[64,16,256,350],[436,16,281,349],[880,16,161,349],[57,400,271,350],[427,400,298,350],[811,400,299,350]],
    soajane:[[74,16,237,349],[418,16,315,349],[860,16,199,349],[36,400,312,350],[415,399,321,350],[798,399,323,351]],
    papito:[[79,15,225,351],[420,19,312,346],[860,19,199,346],[49,402,284,347],[421,403,311,346],[806,403,308,346]],
    abuela:[[78,17,228,349],[420,17,312,349],[861,17,198,348],[45,401,294,349],[429,401,295,348],[811,401,299,348]],
    fiera:[[67,17,249,349],[421,17,310,348],[864,17,192,349],[43,401,299,349],[423,402,306,348],[804,401,313,349]]
  };
  /* R16 · el blindado sale del MISMO dibujo del pesado: se cambia el material pixel a pixel (casco, chaleco,
     pantalon, botas y ojos) conservando su luz y su contorno, y se le pone un visor. Se hace una vez. */
  let blindadoDe=null,blindadoAtlas=null;
  function atlasBlindado(){
    if(blindadoDe===art[2]&&blindadoAtlas)return blindadoAtlas;
    const img=art[2],c=document.createElement('canvas');c.width=img.width;c.height=img.height;
    const g=c.getContext('2d',{willReadFrequently:true});g.drawImage(img,0,0);
    const y0=510,H=img.height-y0,D=g.getImageData(0,y0,img.width,H),d=D.data;
    for(let i=0;i<d.length;i+=4){
      if(d[i+3]<8)continue;
      const r=d[i],v=d[i+1],b=d[i+2],mx=Math.max(r,v,b),mn=Math.min(r,v,b),sat=mx?(mx-mn)/mx:0,l=(r*.3+v*.59+b*.11)/255;
      if(mx<46)continue;                                    // contorno
      const x=(i/4)%img.width,y=Math.floor(i/4/img.width),tono=sat?(mx===r?((v-b)/(mx-mn)+6)%6:mx===v?(b-r)/(mx-mn)+2:(r-v)/(mx-mn)+4)*60:0;
      let q=null;
      if(sat>.6&&(tono<14||tono>345)&&r>150&&v<90&&y<130)q=[200,70,255];                         // ojos fuera de color
      else if(sat>.55&&tono>=38&&tono<=56&&y<112)q=[20+58*l,44+92*l,30+62*l];                       // casco
      else if(sat>.6&&tono>=8&&tono<=38&&r>120&&y<305)q=[14+62*l,34+100*l,24+66*l];                 // chaleco
      else if(tono>=195&&tono<=235&&sat>.35)q=[10+60*l,28+118*l,20+82*l];                           // pantalon
      else if(sat<.22&&mx>70&&y<290)q=[14+66*l,18+70*l,24+78*l];                                    // reflectante y polera: placas negras
      else if(tono>=8&&tono<=34&&sat>.25&&y>330)q=[16+100*l,16+98*l,22+108*l];                      // botas
      if(q){d[i]=q[0];d[i+1]=q[1];d[i+2]=q[2];}
    }
    g.putImageData(D,0,y0);
    for(const [dx,dy] of [[0,0],[483,0],[1024,13]]){       // visor opaco, sujeto al casco, con su grieta en diagonal
      g.save();g.translate(dx,dy+y0);g.lineJoin='round';
      g.beginPath();g.moveTo(106,96);g.lineTo(196,84);g.lineTo(198,128);g.lineTo(170,150);g.lineTo(116,146);g.closePath();
      g.lineWidth=7;g.strokeStyle='#0b0f12';g.stroke();
      const s=g.createLinearGradient(106,90,190,150);s.addColorStop(0,'#5a7f86f0');s.addColorStop(.35,'#1c2f36f5');s.addColorStop(1,'#0c1519f5');
      g.fillStyle=s;g.fill();
      g.fillStyle='#c846ff';g.fillRect(138,102,18,8);g.fillStyle='#f3c9ff';g.fillRect(142,104,7,4);
      g.strokeStyle='#d7f4ff';g.lineWidth=3;g.beginPath();g.moveTo(112,142);g.lineTo(134,122);g.lineTo(144,128);g.lineTo(172,100);g.lineTo(194,90);g.moveTo(144,128);g.lineTo(152,146);g.stroke();
      g.restore();
    }
    blindadoDe=img;return blindadoAtlas=c;
  }
  // El escudo va en la mano de adelante. Con guardia, arriba; roto o expuesto, caido. Embiste con el en la fase activa.
  function dibujaEscudo(a,box,w,h,adjust){
    const px=w/box[2],q=a.esc?.fase,alto=a.guard||q==='aviso'||q==='activo';
    const mx=a.attack?1010:box===enemyRects[4]?606:118,my=a.attack?760:812;
    ctx.save();ctx.translate((mx-box[0])*px-w/2+adjust-(q==='activo'?46*px:0)+(q==='aviso'?24*px:0),(my-box[1])*px-h+4+(alto?0:70*px));
    ctx.scale(px,px);ctx.rotate(alto?(q==='aviso'?.1:-.04):-.62);
    ctx.lineJoin='round';ctx.beginPath();ctx.moveTo(-46,-150);ctx.lineTo(34,-160);ctx.lineTo(46,-140);ctx.lineTo(46,120);ctx.lineTo(30,146);ctx.lineTo(-40,136);ctx.lineTo(-52,112);ctx.lineTo(-54,-130);ctx.closePath();
    ctx.lineWidth=12;ctx.strokeStyle='#0b0f12';ctx.stroke();
    const s=ctx.createLinearGradient(-54,0,46,0);s.addColorStop(0,'#5f8a72');s.addColorStop(.25,'#2f5140');s.addColorStop(1,'#16291f');ctx.fillStyle=s;ctx.fill();
    ctx.fillStyle='#0b0f12';ctx.fillRect(-40,-118,72,44);ctx.fillStyle='#6fa3ac';ctx.fillRect(-35,-113,62,34);ctx.fillStyle='#b9e2e8';ctx.fillRect(-35,-113,20,8);
    ctx.fillStyle='#0f1c16';ctx.fillRect(-44,-50,80,10);ctx.fillRect(-44,86,80,10);
    ctx.fillStyle='#7d1f2a';ctx.fillRect(-18,-14,10,60);ctx.fillRect(-6,4,8,56);        // manos de otros
    ctx.strokeStyle='#d7f4ff';ctx.lineWidth=4;ctx.beginPath();ctx.moveTo(24,-110);ctx.lineTo(2,-88);ctx.lineTo(10,-70);
    if(!alto){ctx.moveTo(40,-20);ctx.lineTo(4,10);ctx.lineTo(18,40);ctx.lineTo(-14,90);}
    ctx.stroke();ctx.restore();
  }
  /* LA MARCHA. Una zancada cierra y abre las piernas y nunca pasa por la guardia. Quien pelea trae sus seis dibujos
     (`camina-<id>`: contacto, apoyo y cruce de cada pierna); al zombi se le arma con su paso y su rodilla. En ambos
     casos el cuadro intermedio sale del contacto, acercando cada pierna al eje por cizalla: el zapato no cambia de
     ancho. Todos los cuadros comparten caja y la cara no se mueve de lugar. Se hace una vez por dibujo, en la carga. */
  const marchas=new WeakMap(),ARRASTRE=[0,1,2,3,2,1],SUBE=[0,0,1,3,1,0];
  const marchaDe=(img,caja)=>marchas.get(img)?.[caja.join()]||null;
  const lee=(img,c,H=c[3])=>{
    const t=document.createElement('canvas');t.width=c[2];t.height=H;const q=t.getContext('2d',{willReadFrequently:true});
    q.drawImage(img,...c,0,0,c[2],H);const d=q.getImageData(0,0,c[2],H).data;
    t.width=t.height=0;return {w:c[2],H,d};                          // el lienzo de trabajo se devuelve ya: Safari tarda en hacerlo solo
  };
  const lleno=(m,x,y)=>m.d[(y*m.w+x)*4+3]>120;
  const caraDe=(m,dir)=>{                                           // hasta donde llega la cara, hacia donde mira
    let y0=0;while(y0<m.H-1&&!m.d.subarray(y0*m.w*4,(y0+1)*m.w*4).some((v,i)=>i%4===3&&v>120))y0++;
    let v=dir>0?0:m.w;for(let y=y0;y<y0+m.H*.14;y++)for(let x=0;x<m.w;x++)if(lleno(m,x,y))v=dir>0?Math.max(v,x):Math.min(v,x);return v;
  };
  const suelas=(m,a=0,b=m.w)=>{let x0=b,x1=a;for(let y=Math.floor(m.H*.95);y<m.H;y++)for(let x=a;x<b;x++)if(lleno(m,x,y)){x0=Math.min(x0,x);x1=Math.max(x1,x);}return (x0+x1)/2;};
  // El medio del hueco entre las piernas, a media canilla.
  function ejeDe(m){
    const h=[];
    for(let y=Math.floor(m.H*.78);y<m.H*.9;y++){
      let ant=-1,mejor=15,eje=0;
      for(let x=0;x<m.w;x++)if(lleno(m,x,y)){if(ant>=0&&x-ant>mejor){mejor=x-ant;eje=(x+ant)/2;}ant=x;}
      if(eje)h.push(eje);
    }
    return h.length?Math.round(h.sort((x,y)=>x-y)[h.length>>1]):0;
  }
  /* SE ESCRIBE EN LOS PIXELES, y no con `drawImage`. Antes cada fila de cada pierna era un `drawImage` de lienzo a lienzo:
     unas 2.000 por carga. Chromium lo absorbe, pero WebKit —el motor del iPhone— guarda una copia del lienzo por cada uno
     hasta que termina: el juego saltaba de 440 MB a 1,6 GB al empezar la pelea y el telefono cerraba la pagina a los pocos
     segundos. Ahora la hoja se arma en memoria y se entrega UNA vez. */
  function calca(D,m,sx,sy,w,h,x,y){                                 // copia un trozo de `m` a la hoja D, con su transparencia
    const O=D.data,I=m.d;
    if(x<0){w+=x;sx-=x;x=0;}
    w=Math.min(w,m.w-sx,D.width-x);
    for(let f=0;f<h;f++){
      let i=((sy+f)*m.w+sx)*4,o=((y+f)*D.width+x)*4;
      for(let n=0;n<w;n++,i+=4,o+=4){
        const a=I[i+3],b=O[o+3];
        if(!a)continue;
        if(a===255||!b){O[o]=I[i];O[o+1]=I[i+1];O[o+2]=I[i+2];O[o+3]=a;continue;}
        const r=b*(255-a)/255,t=a+r;
        for(let q=0;q<3;q++)O[o+q]=(I[i+q]*a+O[o+q]*r)/t;
        O[o+3]=t;
      }
    }
  }
  function cierra(D,m,x0,k,cadera){                                  // k: cuanto se acercan las piernas al eje
    const eje=ejeDe(m),corte=k&&eje?Math.floor(m.H*cadera):m.H;
    calca(D,m,0,0,m.w,corte,x0,0);
    if(corte===m.H)return;
    const izq=eje-suelas(m,0,eje),der=suelas(m,eje,m.w)-eje;
    for(const lado of [0,1])for(let y=corte;y<m.H;y++){
      const s=Math.round((lado?-der:izq)*k*Math.min(1,(y-corte)/(m.H*.93-corte)));
      if(lado)calca(D,m,eje,y,m.w-eje,1,x0+eje+s,y);else calca(D,m,0,y,eje+1,1,x0+s,y);
    }
  }
  function entrega(D){const hoja=document.createElement('canvas');hoja.width=D.width;hoja.height=D.height;hoja.getContext('2d').putImageData(D,0,0);return hoja;}
  function guardaMarcha(img,caja,m){const t=marchas.get(img)||{};marchas.set(img,t);t[caja.join()]=m;}
  // El zombi: paso, cerrado, mas cerrado y rodilla.
  function armaMarcha(img,paso,rodilla,dir,cadera){
    const a=lee(img,paso),b=lee(img,rodilla,a.H),W=a.w+60,H=a.H,xb=30+caraDe(a,dir)-caraDe(b,dir);
    if(!ejeDe(a))return;
    const D=new ImageData(W*4,H);
    [0,.3,.6].forEach((k,i)=>cierra(D,a,W*i+30,k,cadera));
    calca(D,b,0,0,b.w,H,W*3+xb,0);
    guardaMarcha(img,paso,{hoja:entrega(D),W,H,dx:0,ref:paso,orden:ARRASTRE,sube:SUBE,pie:((ejeDe(a)+30)*2+xb+suelas(b))/3-W/2});
  }
  // Quien pelea: contacto, contacto que se cierra, apoyo y cruce de una pierna, y lo mismo con la otra.
  const LADO=384,SUELO=[366,750],ZANCADA=[0,1,2,3,5,4,5,6,7,1];
  const CORRE={abuela:3};      // su tercer dibujo es la corrida con los brazos hacia atras: es su esquiva, y al caminar lo reemplaza el otro cuadro de paso
  function dibujaMarcha(img,caja,quieta){
    const W=LADO,H=354,D=new ImageData(W*8,H),celda=i=>lee(img,[LADO*(i%3),SUELO[i/3|0]-H,LADO,H]),c=[0,1,2,3,4,5].map(celda);
    [[0,0],[0,.3],[1,0],[2,0],[3,0],[3,.3],[4,0],[5,0]].forEach(([i,k],n)=>cierra(D,c[i],W*n,k,.55));
    const q=lee(art[1],quieta),dx=(caraDe(q,1)-q.w/2)*H/q.H-(caraDe(c[0],1)-W/2);     // la cara, donde la tiene al estar quieto
    guardaMarcha(art[1],caja,{hoja:entrega(D),W,H,dx,ref:quieta,orden:CORRE[hero.id]?ZANCADA.map(n=>n===CORRE[hero.id]?7:n):ZANCADA,sube:null,pie:c.reduce((s,m)=>s+suelas(m),0)/6-W/2+dx});
  }
  // Los rivales que nacen de otro dibujo se arman en la CARGA: dentro de la pelea serian un tiron.
  function preparaAtlas(){
    const c=atlas[hero.id];
    if(!marchaDe(art[1],c[1]))dibujaMarcha(pasos,c[1],c[0]);
    preparaAnclas();
    for(const i of [0,3])if(!Zombis.siempre(i)&&!marchaDe(art[2],enemyRects[i]))armaMarcha(art[2],enemyRects[i],enemyRects[i+1],-1,.64);
    if(route?.via==='alameda'&&!Jefes.tiene('paco'))atlasBlindado();if(route?.via==='fonda'&&!['emperador','lucia','relevo'].every(Jefes.tiene))Jefes.preparar(art[2]);}
  const enemyRects=[[45,17,403,454],[556,22,328,450],[971,14,560,457],
    [38,526,414,475],[549,528,322,472],[970,525,563,476]];
  function text(str,x,y,size,color='#fff',align='left'){
    ctx.textAlign=align;ctx.font=size+'px Bungee, sans-serif';
    ctx.lineJoin='round';ctx.lineWidth=4;ctx.strokeStyle='#120e23';
    ctx.strokeText(str,x,y);ctx.fillStyle=color;ctx.fillText(str,x,y);
  }
  // Desplazamientos del atlas en unidades de la arena. Ancla trasera para el puño
  // y apoyo central para el paso corto, la patada y el retorno.
  const offsets={
    falzate:[0,0,1,15,50,16],
    pedrito:[0,0,1,17,49,15],
    lamon:[0,0,-4,7,43,10],
    eltono:[0,0,-15,8,53,15],
    lamami:[0,0,-9,5,52,9],
    elboris:[0,0,-7,11,52,13],
    tatan:[0,0,-11,7,43,15],
    tiaevelyn:[0,0,-12,4,45,10],
    soajane:[0,0,9,16,38,22],
    papito:[0,0,7,16,38,22],
    abuela:[0,0,6,17,41,18],
    fiera:[0,0,10,12,36,16]
  };
  // E04 · lo que se lee en el piso: la franja de la carga (chevrones hacia donde va) y el aro dorado de la exposicion.
  function dibujaDueloPiso(){
    const d=route.duelo,E=Jefes.EMPERADOR,e=foes.find(o=>o.jefe),f=faseJefe();
    if(!e)return;
    if(esLucia()){
      const L=Jefes.LUCIA;
      if(f==='entra')Jefes.seVa(ctx,1-d.espera/L.entrada,steps,REDUCE);
      if(f==='aire'||f==='fuego')Jefes.dibujaCarriles(ctx,e.x,d.dir,d.libre,f==='fuego',f==='aire'?(d.t+1)/L.fuego.aviso:1,steps,REDUCE,art[4+via.assets.indexOf('carril-01')],d.t-L.fuego.aviso);
      if(f==='recupera')aroJefe(e,1-(d.t-L.fuego.aviso-L.fuego.activo)/L.fuego.recupera);
      return;
    }
    if(f==='aviso'||f==='carga'){
      const t=d.t%E.ciclo,x0=e.x,x1=f==='aviso'?capped(e.x+d.dir*E.avance*E.carga,70,800):capped(e.x+d.dir*E.avance*(E.aviso+E.carga-t),70,800);
      const z=hondo(d.y),largo=Math.abs(x1-x0)+E.alcance,lleno=f==='aviso'?(t+1)/E.aviso:1;
      ctx.save();ctx.translate(x0,d.y);ctx.scale(d.dir,1);
      ctx.fillStyle='#ed231e4d';ctx.fillRect(0,-27*z,largo,54*z);ctx.fillStyle='#ed231e88';ctx.fillRect(0,-27*z,largo*lleno,54*z);      // se llena: cuando llega al final, carga
      ctx.lineWidth=3;ctx.strokeStyle='#ffda65';ctx.strokeRect(0,-27*z,largo,54*z);
      for(let x=18;x<largo-20;x+=44){ctx.beginPath();ctx.moveTo(x,-14*z);ctx.lineTo(x+16,0);ctx.lineTo(x,14*z);ctx.stroke();}
      ctx.restore();
    }else if(f==='expuesto'){
      aroJefe(e,1-(d.t%E.ciclo-E.aviso-E.carga)/E.expuesto);
    }
  }
  /* LAS ANCLAS. Donde va cada cosa que se lleva puesta, medido en la CARGA sobre cada dibujo del luchador elegido (seis poses y
     ocho cuadros de marcha), en pixeles de su recuadro: `cima`, el centro de la coronilla; `cinta`, el centro de la cintura y
     su medio ancho; `mano`, la punta del puño de adelante. Nada se escribe a mano: un luchador nuevo se mide solo. */
  const anclas=new WeakMap();
  function mide(img,c){
    const m=lee(img,c),q=[];let y0=0,a=m.w,b=0,sx=0,n=0;
    const fila=y=>{let s=0;for(let x=0;x<m.w;x++)if(lleno(m,x,y))s++;return s;};
    while(y0<m.H-1&&fila(y0)<6)y0++;
    const cara=hero.id==='abuela'?26:46;      // su abanico llega a la altura de los ojos: la cabeza se mide por encima de él
    for(let y=y0;y<y0+cara&&y<m.H;y++)for(let x=0;x<m.w;x++)if(lleno(m,x,y)){a=Math.min(a,x);b=Math.max(b,x);}
    const cx=(a+b)/2;
    for(let y=Math.floor(m.H*.5);y<m.H*.56;y+=2){                    // el tramo lleno mas cercano al eje: asi un brazo suelto no cuenta
      let x0=-1,mejor=null;
      for(let x=0;x<=m.w;x++){const l=x<m.w&&lleno(m,x,y);if(l&&x0<0)x0=x;if(!l&&x0>=0){const t=[x0,x-1],d=cx<t[0]?t[0]-cx:cx>t[1]?cx-t[1]:0;if(x-x0>40&&(!mejor||d<mejor.d))mejor={t,d};x0=-1;}}
      if(mejor){q.push(mejor.t);sx+=(mejor.t[0]+mejor.t[1])/2;n++;}
    }
    const uy=m.H/177;let mf=0;for(let y=Math.round(y0+6*uy);y<y0+13*uy;y++)for(let x=m.w-1;x>mf;x--)if(lleno(m,x,y)){mf=x;break;}      // la frente
    let mx=0,my=m.H*.3;
    for(let y=Math.floor(m.H*.17);y<m.H*.42;y++)for(let x=m.w-1;x>mx;x--)if(lleno(m,x,y)){mx=x;my=y;break;}
    return {cima:[cx,y0],frente:[mf,y0],cinta:[n?sx/n:cx,m.H*.53,n?q.map(t=>(t[1]-t[0])/2).sort((u,v)=>u-v)[n>>1]:40],mano:[mx,my]};
  }
  function preparaAnclas(){
    if(anclas.has(art[1]))return;
    const c=atlas[hero.id],ma=marchaDe(art[1],c[1]);
    anclas.set(art[1],{fijas:c.map(k=>mide(art[1],k)),marcha:ma?[0,1,2,3,4,5,6,7].map(i=>mide(ma.hoja,[ma.W*i,0,ma.W,ma.H])):[]});
  }
  // Las mismas anclas en unidades de quien dibuja: origen en los pies, u = un pixel de la arena a esa profundidad.
  function anclaDe(q,idx,cuadro,w,h,box,adjust){
    const c=anclas.get(art[1]),m=c&&(q?c.marcha[cuadro]:c.fijas[idx]);if(!m)return null;
    const e=h/box[3],P=([x,y])=>[-w/2+adjust+x*e,-h+4+y*e];
    return {u:h/177,cima:P(m.cima),cinta:P(m.cinta),ancho:m.cinta[2]*e,mano:P(m.mano)};
  }
  function ponDelantal(g,{u,cima:[hx],cinta:[cx,cy],ancho},corto,vuelo=0){
    g.translate(cx,cy);g.rotate(Math.max(-.22,Math.min(.22,(hx-cx)/(95*u))));g.scale(u,u);Armas.delantal(g,p.face,Math.max(15,Math.min(27,ancho/u*.95)),corto,vuelo);
  }
  // La ropa se dibuja aparte, recortada a la silueta: nada puede quedar flotando fuera del cuerpo.
  // Los dos lienzos de trabajo solo CRECEN. Antes se les daba tamano en cada cuadro de una patada, un poder o un agarre con
  // equipo, y eso es pedir memoria nueva cada vez: el iPhone tarda en devolver la vieja. Se limpian y se usa el trozo que hace falta.
  let sastre=null,forro=null;
  function viste(img,box,w,h,adjust,f){
    const K=2,W=Math.ceil(w*K),H=Math.ceil(h*K);
    sastre??=document.createElement('canvas');forro??=document.createElement('canvas');
    if(sastre.width<W||sastre.height<H||forro.width<W){
      sastre.width=forro.width=Math.max(sastre.width,W,360);sastre.height=forro.height=Math.max(sastre.height,H,420);
    }
    const g=sastre.getContext('2d'),r=forro.getContext('2d');
    g.clearRect(0,0,sastre.width,sastre.height);g.drawImage(img,...box,0,0,w*K,h*K);
    r.save();r.clearRect(0,0,forro.width,forro.height);r.setTransform(K,0,0,K,(w/2-adjust)*K,(h-4)*K);f(r);r.restore();
    g.globalCompositeOperation='source-in';g.drawImage(forro,0,0);g.globalCompositeOperation='source-over';
    ctx.drawImage(sastre,0,0,W,H,-w/2+adjust,-h+4,w,h);
  }
  // Lo que se lleva en la cabeza: la aureola de Tatan y el casco de minero (F02). Decorativo: no cuenta para el cuerpo.
  function dibujaTocado(q,idx,cuadro,w,h,box,adjust){
    const c=anclas.get(art[1]),at=c&&(q?c.marcha[cuadro]:c.fijas[idx]),e=h/box[3];
    if(at)tocado(at,([x,y])=>[-w/2+adjust+x*e,-h+4+y*e],h/177);
  }
  function tocado(at,P,k=1){
    const con=p.eq?.tipo==='cobre'&&!!Armas.cobre,f0=anclas.get(art[1]).fijas[0],c=[P(at.frente)[0]-(f0.frente[0]-f0.cima[0])*177/atlas[hero.id][0][3]*k,P(at.cima)[1]];      // desde la frente: en el poder, la palma abierta corria la coronilla
    if(con){
      const [x]=P(at.frente),[dx,dy,s,a]=CASCO[hero.id];
      ctx.save();ctx.translate(x+dx*k,c[1]+dy*k);ctx.rotate(a);Armas.casco(ctx,p.face,s*k);ctx.restore();
    }
    corona(con?[c[0],c[1]-8*k]:c,k);
  }
  // Donde cae el centro del ala: desde la frente (la punta de adelante de la cabeza, a media frente) y la coronilla; tamaño y ladeo.
  const CASCO={elboris:[-18,13,.82,-.06],eltono:[-17,10,.8,-.06],falzate:[-19,13,.86,-.06],lamami:[-18,10,.84,-.06],lamon:[-18,12,.84,-.06],tiaevelyn:[-18,10,.82,-.06],pedrito:[-17,10,.8,-.06],tatan:[-18,13,.82,-.06],soajane:[-18,11,.86,-.06],papito:[-18,11,.82,-.06],abuela:[-18,11,.86,-.06],fiera:[-18,12,.86,-.06]};
  function corona([x,y],k=1){
    if(hero.id!=='tatan')return;
    const luz=cards.some(c=>c.type==='destello'&&c.age<27),rx=(luz?27:23)*k,ry=6.5*k;
    ctx.save();ctx.translate(x,y-9*k);ctx.rotate(-.06);
    if(!REDUCE){ctx.globalAlpha=luz?.55:.28;ctx.fillStyle='#ffd84a';ctx.beginPath();ctx.ellipse(0,0,rx*1.35,ry*2.3,0,0,Math.PI*2);ctx.fill();ctx.globalAlpha=1;}
    for(const [g,col] of [[7,'#5a3208'],[4.4,luz?'#fff6c0':'#ffc93a'],[1.6,'#fffbe0']]){ctx.lineWidth=g*k;ctx.strokeStyle=col;ctx.beginPath();ctx.ellipse(0,0,rx,ry,0,0,Math.PI*2);ctx.stroke();}
    ctx.restore();
  }
  // Los colores los aprobó Simón (arte/entregas/PLAN-PODERES-ELENCO.md): verde para Falsate, morado para El Toño. El trazo y las reglas son los mismos.
  const RAYO={morado:['#832aff55','#6923ef','#d279ff','#fffbff'],verde:['#16ff8855','#006540','#48ff83','#f4fff6']},rayoDe=()=>RAYO[hero.id==='falzate'?'verde':'morado'];
  const tonoPoder=()=>hero.id==='falzate'?RAYO.verde[2]:hero.color;      // el anillo de carga, el destello y el golpe: si no, un rayo verde salía de una carga violeta
  function dibujaRayo(c,spec){
    const z=hondo(c.y),fase=REDUCE?0:Math.floor(c.age/3);
    ctx.save();ctx.translate(c.x,c.y);ctx.scale(c.dir*z,z);
    ctx.globalAlpha=Math.min(1,(spec.vida-c.age)/5);
    ctx.lineJoin='round';ctx.lineCap='round';
    const arco=new Path2D();
    const [sx,sy]=c.mano?Laminas.origen(hero.id,c.age):[84,-127];arco.moveTo(sx,sy);      // B153: de la palma de El Toño o del índice de Falsate
    for(let i=1;i<=16;i++){
      const t=i/16,x=sx+(spec.reach-sx)*t,y=-127+(sy+127)*(1-t)+2*i+Math.sin(4*i+fase)*12;
      arco.lineTo(x,y);
      if(i%4===1){
        const lado=i%8===1?-1:1;
        arco.lineTo(x+20,y+lado*25);arco.lineTo(x+32,y+lado*19);
        arco.lineTo(x+44,y+lado*35);arco.moveTo(x,y);
      }
    }
    rayoDe().forEach((color,i)=>{ctx.lineWidth=[22,11,6,2][i];ctx.strokeStyle=color;ctx.stroke(arco);});
    ctx.restore();
  }
  // El respiro: una bocanada que sale del pecho y se abre a ras de suelo, sin puas ni destello.
  function dibujaRespiro(c,spec){
    const z=hondo(c.y),u=REDUCE?1:1-(1-c.age/16)**3,a=1-c.age/16;
    ctx.save();ctx.translate(c.x,c.y);
    ctx.globalAlpha=a*.5;ctx.fillStyle=hero.color;ctx.beginPath();ctx.ellipse(0,0,spec.rx*z,spec.ry*z,0,0,Math.PI*2);ctx.fill();
    ctx.globalAlpha=a;ctx.lineWidth=4;ctx.strokeStyle='#eafffb';ctx.beginPath();ctx.ellipse(0,0,spec.rx*z*u,spec.ry*z*u,0,0,Math.PI*2);ctx.stroke();
    ctx.lineWidth=5;ctx.lineCap='round';
    for(let j=0;j<8;j++){                                         // volutas: rizos que se alejan y suben
      const t=j*Math.PI/4+.2,x=Math.cos(t)*spec.rx*z*u*.86,y=Math.sin(t)*spec.ry*z*u*.8-26*z-34*z*u,s=x<0?-1:1,r=(9+7*u)*z;
      ctx.strokeStyle='#0d3b38';ctx.lineWidth=8;for(const capa of [0,1]){
        if(capa){ctx.strokeStyle=j%2?'#eafffb':hero.color;ctx.lineWidth=4;}
        ctx.beginPath();ctx.moveTo(x-s*30*z,y+4*z);ctx.quadraticCurveTo(x-s*6*z,y+6*z,x,y);ctx.arc(x-s*r*.2,y-r*.7,r*.7,s>0?.9:Math.PI-.9,s>0?-2.6:Math.PI+2.6,s>0);ctx.stroke();
      }
    }
    ctx.restore();
  }
  function aroJefe(e,k){
    {
      const z=hondo(e.y);
      ctx.lineWidth=5;ctx.strokeStyle='#4a3512';ctx.beginPath();ctx.ellipse(e.x,e.y-3,86*z,15*z,0,0,Math.PI*2);ctx.stroke();
      ctx.strokeStyle='#ffdc54';ctx.beginPath();ctx.ellipse(e.x,e.y-3,86*z,15*z,0,-Math.PI/2,-Math.PI/2+Math.PI*2*k);ctx.stroke();          // cuanto queda
    }
  }
  function dibujaDueloEncima(){
    const d=route.duelo,e=foes.find(o=>o.jefe),f=faseJefe();
    if(esLucia()&&f==='sacos')for(const s of d.sacos){
      const k=1-(s.cae-d.t)/Jefes.LUCIA.saco.aviso;
      if(!s.hecho&&k>=0)Jefes.dibujaSaco(ctx,s,Math.min(1,k),hondo(s.y));
    }
    if(e&&f==='expuesto'){
      const z=hondo(e.y),[ox,oy]=Jefes.tiene('emperador')?[31,84]:[-4,128],mx=e.x+e.face*ox*z,my=e.y-oy*z;      // B158: donde le cuelgan ahora
      ctx.save();ctx.translate(mx,my);ctx.strokeStyle='#fff0b8';ctx.lineWidth=4;
      for(let i=0;i<8;i++){const a=i*Math.PI/4+(REDUCE?0:now*1.4);ctx.beginPath();ctx.moveTo(Math.cos(a)*30,Math.sin(a)*30);ctx.lineTo(Math.cos(a)*44,Math.sin(a)*44);ctx.stroke();}
      ctx.restore();
    }
    if(e&&(f==='aviso'||f==='aire'))text('!',e.x,e.y-250*hondo(e.y),40,'#ffda44','center');
    if(d.dicho&&steps<d.dicho.hasta){const k=(d.dicho.hasta-steps)/34;text(d.dicho.txt,d.dicho.x,d.dicho.y-(232+26*(1-k))*hondo(d.dicho.y),d.dicho.abierto?28:16,d.dicho.abierto?'#ffdc54':'#c3cbe0','center');}
  }
  // Al parpadear, quien lleva algo esta hecho de varias piezas: se junta entero en un lienzo y se aclara de una vez, sin transparentarse.
  let capa=null,enCapa=false;
  const parpadea=()=>p.inv>0&&p.inv<1e6&&Math.floor(now*14)%2;
  function dibujoTren(e){
    const h=199*hondo(e.y),mc=e.tren==='mc';      // de pie miden 184 y 172: los luchadores, 177. Es solo el dibujo; alcances y franjas no dependen de esto
    ctx.save();ctx.fillStyle='#0e0a20aa';ctx.beginPath();ctx.ellipse(e.x,e.y-3,65,10,0,0,Math.PI*2);ctx.fill();
    if(steps<e.flash)ctx.filter='brightness(1.9)';
    Jefes.tren.figura(ctx,art[mc?4:7],e.pose,e.x,e.y,h,e.face);ctx.restore();
  }
  const vence=()=>({conductor:art[7],mc:art[4],tendidos:art[8]});
  // La cámara de la punta del tren. Sin ella, el lienzo de siempre. `arr` sube al abrirse, para mostrar techo, ruedas y vía.
  function marcoTren(){
    const V=route?.vista;if(!V||via!==Linea2)return null;
    const arr=-150*(1-V.z)/.38;
    return {izq:V.enc,der:V.enc+960/V.z,arr,aba:arr+540/V.z,z:V.z,cam:route.cam+(route.rodado||0),px:route.suelo||0,
      anden:route.detenido?0:route.llega??null,nombre:'Parque O’Higgins',hoja:art[4+via.assets.indexOf('andenes-l2')],alarma:!!route.tren,brilla:enMando()||!!route.tren?.tira};
  }
  const punta=M=>!!M&&M.der>940;
  function mandos(d){
    const f=d?.freno;
    Cabina.tablero(ctx,{q:route.detenido?1:f?.q||0,v:d?.v||0,brilla:enMando()||(!!d?.tira&&d.fase==='freno'),tiembla:d?.tira&&d.fase==='freno'&&!REDUCE&&steps-d.golpe<7?Math.sin(steps*2.1)*.05:0});
  }
  function conductorEn(x,y,pose,dir,giro=0){
    ctx.save();ctx.translate(x,y);if(!giro){ctx.fillStyle='#0e0a20aa';ctx.beginPath();ctx.ellipse(0,-3,58,9,0,0,Math.PI*2);ctx.fill();}
    ctx.rotate(giro);Jefes.tren.figura(ctx,art[7],pose,0,0,199*hondo(y),dir);ctx.restore();
  }
  function echado(d){
    const x=Cabina.X0+92+(REDUCE?0:Math.sin(steps*.21)*.8),y=424;
    conductorEn(x,y,4,1,.1);mandos(d);
    // la cabeza y los hombros, sobre la mesa de los mandos
    ctx.save();ctx.beginPath();[[0,60],[240,60],[240,270],[190,276],[112,310],[0,330]].forEach(([u,v],i)=>i?ctx.lineTo(Cabina.X0+u,v):ctx.moveTo(Cabina.X0+u,v));ctx.clip();conductorEn(x,y,4,1,.1);ctx.restore();
  }
  // La jefa cae de espaldas: gira sobre los pies en 22 pasos y el piso, en escorzo, la aplasta. La sarten queda a su lado.
  function dibujaJefa(){
    if(Jefes.tiene('lucia')){                   // B158: en los mismos 22 pasos se dobla y queda de rodillas
      const q=route.jefa,k=REDUCE?1:capped(route.fin.t/22,0,1),z=hondo(q.y),r=k<.5||k===1?0:Math.sin((k-.5)*2*Math.PI)*5;
      ctx.save();ctx.translate(Math.round(q.x),Math.round(q.y));ctx.fillStyle='#120c1e99';ctx.beginPath();ctx.ellipse(0,2,(60+20*k)*z,9*z,0,0,7);ctx.fill();
      ctx.scale(-q.dir,1);ctx.translate(0,-r);Jefes.pinta(ctx,'lucia',k<.5?5:7,z);ctx.restore();return;
    }
    const q=route.jefa,k=REDUCE?1:capped(route.fin.t/22,0,1),e=k*k,z=hondo(q.y),R=Jefes.rects[1],h=236*z,w=R[2]*h/R[3];
    ctx.save();ctx.translate(Math.round(q.x),Math.round(q.y));
    ctx.fillStyle='#120c1e99';ctx.beginPath();ctx.ellipse(q.dir*-h*.45*e,2,60*z+h*.3*e,9*z+5*e,0,0,7);ctx.fill();
    ctx.scale(-q.dir,1-.42*e);ctx.translate(0,-w*.2*e);ctx.rotate(e*Math.PI/2);
    ctx.drawImage(Jefes.atlas('lucia',art[2]),...R,-w/2,-h+4,w,h);ctx.restore();
    if(k===1){ctx.save();ctx.translate(q.x+q.dir*70*z,q.y+16*z);ctx.scale(.5*z,.3*z);ctx.rotate(.5);Jefes.sarten(ctx);ctx.restore();}
  }
  // Papel picado con los colores del 18. Es una funcion de los pasos: dos cuadros del mismo paso son iguales.
  function dibujaFiesta(){
    const t=route.fin.t-24;if(t<0)return;
    const C=['#fff6db','#cf2446','#3a66d8','#ffcf61','#caff41'];
    ctx.save();
    for(let i=0;i<(REDUCE?26:70);i++){
      const s=n=>{const v=Math.sin((i+1)*n)*43758.5453;return v-Math.floor(v);},cae=REDUCE?s(7.7)*500:-60-s(7.7)*420+t*(2.6+s(3.1)*2.2);
      if(cae<-20||cae>520)continue;
      ctx.save();ctx.translate(s(12.9)*960+(REDUCE?0:Math.sin(t*.06+i)*14),cae);ctx.rotate(i+(REDUCE?0:t*.05*(i%2?1:-1)));
      ctx.fillStyle=C[i%5];ctx.fillRect(-6,-4,12,8);ctx.restore();
    }
    ctx.restore();
    const u=REDUCE?1:capped((t-8)/14,0,1);
    if(u>0){ctx.save();ctx.translate(480,222);ctx.rotate(-.03);ctx.scale(2-u,2-u);ctx.globalAlpha=u;text('¡SANTIAGO RESISTE!',0,0,50,'#caff41','center');ctx.restore();}
  }
  function dibujaCuerpos(){
    if(route.jefa)dibujaJefa();
    if(via!==Linea2||!route.caidos)return;
    for(const q of route.caidos)Cabina.cuerpo(ctx,vence(),q,steps-q.t,hondo(q.y),REDUCE);
  }
  function fondoTren(d){
    const e=d.e;
    ctx.save();
    if(d.fase==='paso'){
      if(punta(marcoTren()))echado(d);
      if(!enMando())text('CABINA  ▸',Math.min(880,(route.vista?.enc||0)+760),188,24,'#ccff58','center');
    }else if(d.fase==='intro'){
      const t=d.t;
      if(t<12)echado(d);
      else if(t<46)conductorEn(Cabina.X0+74,426,3,-1);
      else{const u=capped((t-46)/100,0,1);conductorEn(Cabina.X0+74+(860-Cabina.X0-74)*u,426-2*u,u<1?Math.floor(t/13)%2:t<190?2:0,-1);}
    }else if(d.fase==='freno'||d.fase==='llega'){
      if(d.fase==='freno'&&!d.tira&&!enMando()&&(REDUCE||steps%40<26))text('▼',Cabina.PALANCA,222,38,'#ffda57','center');
    }else if(d.fase==='conductor'){
      if(e.pose===2||e.pose===3){
        const w=(d.carga?342:138)*e.face;
        ctx.fillStyle='#ff33298c';ctx.fillRect(e.x,e.y-27,w,54);
        ctx.strokeStyle='#ffdf7d';ctx.lineWidth=3;ctx.strokeRect(e.x,e.y-27,w,54);
      }
    }else{
      const f=d.fase==='mc'?Jefes.tren.fase(d.t):'entrada';
      if(f==='aire'||f==='rima'){
        Jefes.LUCIA.carriles.forEach((y,i)=>{
          const libre=i===d.libre;
          ctx.fillStyle=libre?'#adff412b':'#fa264352';ctx.fillRect(0,y-14,960,28);
          ctx.strokeStyle=libre?'#ccff52':'#ff9261';ctx.lineWidth=2;ctx.strokeRect(0,y-14,960,28);
          if(libre)text('LIBRE',480,y+6,15,'#d3ff71','center');
          else if(f==='rima')Jefes.tren.figura(ctx,art[6],Math.min(5,Math.floor((d.t-54)/15)),Jefes.tren.onda(d),y+12,94,d.dir);
        });
      }
      if(f==='bajo'||f==='carga'){
        ctx.fillStyle='#fd503883';ctx.fillRect(e.x-150,376,300,96);ctx.strokeStyle='#ffdc60';ctx.strokeRect(e.x-150,376,300,96);
      }
      Jefes.tren.figura(ctx,art[5],({aire:1,rima:1,carga:2,bajo:3,acople:4})[f]||0,capped(e.x-e.face*110,65,895),e.y-12,140);
    }
    ctx.restore();
  }
  // Apoyo modifica la duración relativa de cada dibujo. La carga flexiona
  // las rodillas y el adelanto desplaza los hombros respecto al pie plantado.
  // Los tres últimos valores son píxeles a la profundidad de referencia.
  const PASOS={
    pedrito:   {apoyo:.29,carga:1.4,adelanto:3.2,balance:1.1},
    lamami:    {apoyo:.22,carga:1.8,adelanto:1.4,balance:1.6},
    tatan:     {apoyo:.15,carga:1.5,adelanto:2.8,balance:1.2},
    falzate:   {apoyo:.10,carga:2.9,adelanto:3.6,balance:2.1},
    elboris:   {apoyo:.06,carga:2.5,adelanto:2.4,balance:1.8},
    eltono:    {apoyo:-.08,carga:1.6,adelanto:1.2,balance:1.3},
    tiaevelyn: {apoyo:-.15,carga:1.3,adelanto:2.1,balance:1.4},
    lamon:     {apoyo:-.24,carga:2.1,adelanto:1.1,balance:2.2},
    soajane:   {apoyo:.18,carga:1.6,adelanto:2.2,balance:1.7},
    papito:    {apoyo:-.04,carga:1.9,adelanto:1.8,balance:1.5},
    abuela:    {apoyo:.12,carga:1.3,adelanto:2.6,balance:1.3},
    fiera:     {apoyo:-.18,carga:2.2,adelanto:1.6,balance:2}
  };
  function sprite(a){
    if(a.tren){dibujoTren(a);return;}
    if(a===p&&!enCapa&&(p.eq||p.arma)&&parpadea()){
      const c=ctx;capa??=document.createElement('canvas');if(capa.width!==c.canvas.width||capa.height!==c.canvas.height){capa.width=c.canvas.width;capa.height=c.canvas.height;}
      const g=capa.getContext('2d');g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,capa.width,capa.height);g.setTransform(c.getTransform());
      ctx=g;enCapa=true;try{sprite(a);}finally{ctx=c;enCapa=false;}
      c.save();c.setTransform(1,0,0,1,0,0);c.globalAlpha=.64*c.globalAlpha;c.drawImage(capa,0,0);c.restore();return;
    }
    if(a.suelo){dibujaCaido(a);return;}
    const player=a===p,poseJefe=a.jefe?faseJefe():'';
    // doce cuadros por segundo y cinco por paso: el pie avanza casi lo que avanza el cuerpo. El zombi arrastra.
    // Cambia el tiempo sobre cada apoyo, sin alterar el ciclo, la velocidad ni el alcance.
    const fasePaso=a.stride*(player?12:a.runner?8:5);
    const perfil=player?PASOS[hero.id]:null;
    const avance=fasePaso+(perfil?perfil.apoyo*Math.sin(fasePaso*Math.PI/2.5):0);
    const walk=Math.floor(avance+1e-6);
    const fase=avance*Math.PI/5;
    const strike=p.attack && p.age>=moves[p.kind].wind;
    const plant=p.kind==='kick' && !p.hurt && !p.moving && !strike &&
      (p.attack || p.cool>moves.kick.recover-5);
    // F02 · Tirar un lingote usa los dibujos de siempre: la guardia con el lingote en el puño y, al soltarlo, el brazo estirado.
    const tira=player&&p.eq?.tipo==='cobre'&&!p.hurt&&!p.attack&&!p.grip&&!p.moving?desdeTiro():Infinity,estira=tira>=TIRO.estira&&tira<TIRO.fin;
    const usa=player&&!p.moving&&!p.hurt&&(p.eq?.activo||(p.eq?.tipo==='cobre'?estira:steps<p.tiro));      // rociar o disparar: el brazo se estira
    const larga=player&&!p.eq?p.arma?.id||(p.rota&&p.kind==='hit'&&p.mv&&steps-p.rota.desde<14?p.rota.id:null):null;
    const lleva=player&&!!((p.eq&&p.eq.tipo!=='cobre')||(larga&&armaDe(larga)));      // con el casco las manos van libres: nada que armar
    let idx=player?(route?.tren?.tira||p.grip||(usa&&!p.attack)?3:strike?({power:5,kick:4,hit:3})[p.kind]:plant?2:p.moving?[1,2][walk%2]:0)
      :(a.heavy&&!a.jefe?3:0)+(a.attack||Entradas.ataca(a)||(a.jefe&&['carga','aire','fuego'].includes(poseJefe))?2:walk%2);
    // con algo en las manos, quieto o golpeando, los brazos se arman aparte (cuerpos.js): las dos poses comparten las piernas
    const anda=player&&!p.attack&&!p.grip&&p.moving,arma2=lleva&&!!torso&&!p.grip&&(idx===0||idx===3||anda);if(arma2)idx=3;
    const propio=a.jefe||(a.agente&&(a.dama?'seguidora':'agente'));
    const z=hondo(a.y),pose=a.attack||a.dash||Entradas.ataca(a)?5:a.wind||a.warn||(a.alerta&&a.hurt)?4:a.cuerpo?1:walk%4,      // quien cae junta las piernas: tendido se ve delgado, no parado de lado
      suyo=a.paco?'paco':propio||null,cuerpo=suyo?Jefes.cuerpo(suyo,Jefes.pose(suyo,a,walk,steps,Math.abs(p.x-a.x)>78,route?.duelo),z):null,      // B158: Paco, los jefes y su gente, con sus poses
      traje=cuerpo||(player||propio||a.blindado)?cuerpo:(a.traza&&Zombis.pinta(a.traza,pose,z,a.face))||Zombis.pinta(Zombis.siempre(a.heavy),pose,z,a.face);     // R18
    const andando=player?p.moving&&!p.grip&&!strike&&!plant:!propio&&!a.blindado&&!a.attack&&!traje&&!a.cuerpo&&(!a.nace||a.nace.de==='puerta');
    const corre=player&&p.dodge>0&&!lleva&&!p.hurt&&CORRE[hero.id];      // La Abuela esquiva corriendo con los brazos hacia atrás
    const marcha=andando||corre?marchaDe(player?art[1]:art[2],player?atlas[hero.id][1]:enemyRects[a.heavy?3:0]):null,cuadro=corre?corre:marcha?marcha.orden[walk%marcha.orden.length]:0;
    const box=traje?traje.box:marcha?[marcha.W*cuadro,0,marcha.W,marcha.H]:(player?atlas[hero.id]:propio?Jefes.rects:enemyRects)[idx];
    const h=traje?traje.h:(player?177:a.jefe?236:a.paco?212:a.agente?182:a.heavy?169:162)*z;
    const w=traje?traje.w:box[2]*h/box[3];
    ctx.save();ctx.translate(Math.round(a.x),Math.round(a.y));
    /* la sombra encoge con el cuerpo: es la misma mancha vista de mas lejos */
    const tieso=!a.traza&&!player&&Zombis.levanta&&(a.tirado||a.nace?.de==='suelo');      // el dibujo nuevo va centrado en sus pies: su sombra también
    const tendido=a.cuerpo?steps<a.desde?0:REDUCE?1:Math.min(1,(steps-a.desde)/CAIDO.baja)**2:Entradas.tendido(a),som=Entradas.sombra(a),seva=a.cuerpo?capped((CAIDO.baja+CAIDO.queda+CAIDO.va-steps+a.desde)/CAIDO.va,0,1):1;
    ctx.globalAlpha=seva;ctx.fillStyle='#120c1eb0';ctx.beginPath();ctx.ellipse(marcha?marcha.pie*(player?a.face:-a.face)*w/box[2]:(tieso?0:tendido*a.dir*70*z)||0,-3,(60+34*tendido-(player?p.height*.25:0))*z*som,8*z*som,0,0,Math.PI*2);ctx.fill();ctx.globalAlpha=1;
    if(player&&p.recover&&p.hurt&&!REDUCE)ctx.rotate(-p.face*.65*p.hurt/.23);
    if(a===p.grip?.e){
      const t=p.grip.age/throwTime;
      ctx.translate(0,-Math.sin(Math.PI*t)*93*z);
      if(!REDUCE){
        ctx.translate(0,-h/2);ctx.rotate(-p.face*Math.PI*2*t);ctx.translate(0,h/2);
      }
    }
    if(player && p.dodge && !REDUCE){
      ctx.strokeStyle='#89efff';ctx.lineWidth=3;
      for(const x of [-44,-31,31,44]){
        ctx.beginPath();ctx.moveTo(x,-8);ctx.lineTo(x*1.15,p.dodgeFrom-p.y-9);ctx.stroke();
      }
    }
    const zp=hondo(p.y);
    if(!player && !a.cuerpo && !a.nace && a!==p.grip?.e && !(a.horda&&enCelular(a)) && close(p,a) && Math.abs(a.x-p.x)<=moves.kick.range*zp){
      ctx.strokeStyle=Math.abs(a.x-p.x)<=moves.hit.range*zp?'#caff41':'#84d9ff';
      ctx.lineWidth=3;ctx.stroke();
      if(Math.abs(a.x-p.x)<=moves.hit.range*zp){
        ctx.beginPath();ctx.ellipse(0,-3,46*z,5*z,0,0,Math.PI*2);ctx.stroke();
      }
    }
    if(a.heavy && a.guard && !a.nace && !assisted){
      ctx.save();
      ctx.translate(0,-h-26);
      ctx.fillStyle=steps<a.blockUntil?'#eaffff':'#256da4';
      ctx.lineWidth=3;ctx.strokeStyle='#cdffff';
      ctx.beginPath();ctx.moveTo(-15,-11);ctx.lineTo(0,-15);ctx.lineTo(15,-11);
      ctx.lineTo(12,6);ctx.lineTo(0,16);ctx.lineTo(-12,6);ctx.closePath();ctx.fill();ctx.stroke();
      ctx.fillStyle='#091b34';ctx.fillRect(-7,-3,14,5);
      if(steps<a.blockUntil)text('BLOQUEO',0,-22,16,'#99edff','center');
      ctx.restore();
    }
    if(a.paco&&(a.warn||a.rest))text(a.rest?'¡AHORA!':'¡CARGA!',0,-h-10,20,a.rest?'#beff3d':'#ffb952','center');
    if(a.runner&&!a.nace&&!a.wind&&!enCelular(a)&&!(a.baila>0)&&!(a.huye>0)){
      text(a.rest?'¡AHORA!':a.warn?'¡ESQUIVA!':steps<a.slipUntil?'ESQUIVA':a.exposed||assisted?'»':'» PATADA',0,-h-10,17,a.rest?'#beff3d':'#ffb952','center');
    }
    if(a.baila>0)Aliados.nota(ctx,0,-h-14,now,REDUCE);
    if(a.wind)text('!',a.guard&&!assisted?32:0,-h-3,28,'#ffda44','center');
    if(a.nace?.de==='tapa'&&via===Alameda){      // B143: el cuadro del ilustrador trae cuerpo, boca y tapa
      const hoja=art[4+via.assets.indexOf('alcantarilla-01')];if(hoja){ctx.scale(-a.face,1);Laminas.sale(ctx,hoja,a.nace.t,z);ctx.restore();return;}
    }
    const quien=!player&&!a.traza&&Zombis.levanta?a.tirado?'suelo':a.nace&&['suelo','ventana'].includes(a.nace.de)?a.nace.de:null:null;
    if(quien){                                 // B157: tendido, incorporándose o saliendo por la vitrina. Con movimiento reducido solo aparece
      if(a.nace)Entradas.postura(ctx,a,z,h,REDUCE);const n=a.tirado?0:REDUCE&&a.nace.de==='ventana'?3:Entradas.pose(a.nace.de,a.nace.t);
      if(n===3)ctx.scale(-a.face,1);Laminas.levanta(ctx,Zombis.levanta,quien,a.heavy,n,z);ctx.restore();return;}
    if(a.nace)Entradas.postura(ctx,a,z,h,REDUCE);
    ctx.scale(player?a.face:-a.face,1);
    if(steps<a.slipUntil && !REDUCE)ctx.rotate(.22);
    if((a.warn||a.dash)&&!cuerpo)ctx.rotate(a.dash?-.26:-.14);      // en los cuerpos nuevos la inclinacion ya viene dibujada
    if(!player&&a.baila>0&&!REDUCE){const m=Math.sin(a.baila*.165);ctx.transform(1,0,.2*m,1-.03*Math.abs(m),0,0);}      // baila sin querer
    if(tendido&&!a.cuerpo){ctx.translate(0,-15*z*tendido);ctx.scale(1,1-.4*tendido);ctx.rotate(1.5*tendido*(-a.dir*a.face||1));}      // estaba tirado y se levanta
    if(a.cuerpo&&a.arbol!=null)ctx.translate(0,-Poderes.altura(steps-a.arbol,steps-a.desde,REDUCE)*z);
    if(a.cuerpo){                            // vencido: cae de espaldas, queda tendido y se desvanece
      const t=steps-a.desde-CAIDO.baja,rebote=REDUCE||t<0||t>9?0:Math.sin(t/9*Math.PI)*6;
      ctx.translate(0,-rebote-15*z*tendido);ctx.scale(1,1-.4*tendido);ctx.rotate(1.5*tendido*(-a.dir*a.face||1));ctx.globalAlpha=seva;      // aplastado: se ve acostado en la vereda, no dibujado en el aire
    }else if(!player&&steps<a.botado){       // barrido: cae de espaldas, se queda y se levanta
      const q=a.botado-steps,k=Math.min(1,(42-q)/7,q/9);ctx.rotate(1.32*Math.max(0,k)*(-a.haciaDonde*a.face||1));
    }else if(a.hurt&&!REDUCE)ctx.rotate((player?-1:1)*.16*Math.min(1,a.hurt*7));
    if(player&&!enCapa&&parpadea())ctx.globalAlpha=.64;
    if(!player&&a.wind)ctx.translate(7,0);
    if(cuerpo&&!a.cuerpo&&!REDUCE&&!a.dash){const m=Math.sin(fasePaso*Math.PI/2);ctx.translate(0,-2*Math.abs(m));ctx.rotate(.018*m);}      // el paso, tambien mientras hace un gesto caminando
    if(a.jefe&&!cuerpo){                         // se echa atras al avisar y se dobla, sin aire, al quedar expuesto
      if(poseJefe==='aviso'||poseJefe==='aire')ctx.rotate(.07);
      if(poseJefe==='expuesto'||poseJefe==='recupera'){ctx.rotate(-.13);if(!REDUCE)ctx.translate(0,Math.round(Math.sin(now*9)*2));}
    }
    const adjust=traje?traje.adjust:marcha?marcha.dx*w/box[2]:player?offsets[hero.id][idx]:a.attack?-19:0;
    if(marcha?.sube&&!REDUCE)ctx.translate(0,-marcha.sube[walk%6]);
    const wq=marcha?marcha.ref[2]*h/marcha.ref[3]:w;             // el equipo se mide contra el cuerpo quieto, no contra la caja de la marcha
    const son=player?posePoder():-1;
    if(son>=0){Laminas.cuerpo(ctx,lamina.cuerpo,hero.id,son,z);if(hero.id==='tatan')corona(Laminas.CORONILLA[son].map(v=>v*z),z);ctx.restore();return;}      // B143: el cuerpo y lo que lleva van en el mismo dibujo
    if(player && strike && !REDUCE && idx!==5 && !(arma2&&larga)){
      // El arco muestra el límite efectivo aun si la pose es más corta.
      const kick=idx===4, end=moves[p.kind].range;
      ctx.save();ctx.globalAlpha=.85*(1-(p.age-moves[p.kind].wind)/moves[p.kind].active);
      ctx.fillStyle=kick?'#88eaff':'#ffcf52';
      ctx.beginPath();ctx.moveTo(59,kick?-68:-127);
      ctx.quadraticCurveTo(end-9,kick?-82:-140,end,kick?-132:-130);
      ctx.quadraticCurveTo(end-15,kick?-69:-117,59,kick?-68:-127);
      ctx.fill();ctx.restore();
    }
    if(player && !p.grip && !p.moving && !p.attack && !REDUCE)ctx.translate(0,Math.round(Math.sin(now*4)*1.5));
    if(corre){ctx.translate(REDUCE?0:-16,4);if(!REDUCE)ctx.rotate(.26);ctx.scale(1.07,1.07);ctx.translate(0,-4);}      // echada hacia adelante, con el peso sobre su sombra
    else if(player&&marcha&&!p.attack&&!REDUCE){
      // El peso baja justo después del contacto. El eje pasa por la suela
      // (y=4), de modo que el apoyo no patina al transferir el peso.
      const libre=arma2?.35:1;  // Al cargar peso, los brazos estabilizan el tronco.
      const carga=libre*perfil.carga*(1+Math.cos(2*fase-1.1))*.5;
      const hombros=perfil.adelanto+libre*perfil.balance*Math.sin(fase-.5);
      ctx.translate(0,4);
      ctx.transform(1,0,-hombros/177,1-carga/177,0,0);
      ctx.translate(0,-4);
    }
    if(arma2){armado(larga,h,anda?cuadroPaso(walk):-1,anda?fase:0);ctx.restore();return;}
    const porta=lleva?anclaDe(false,idx,0,w,h,box,adjust):null;
    const puños=porta?Cuerpos.manos(hero.id,false,idx,h/box[3]/porta.u,(-w/2+adjust)/porta.u):null;
    if(porta&&puños)conEquipoAtras(porta,puños,larga,idx);
    if(a.jefe==='lucia'&&!cuerpo){              // la sarten, en la mano de cada pose
      const [mx,my]=[[152,250],[622,250],[1030,196]][idx],q=w/box[2];
      ctx.save();ctx.translate((mx-box[0])*q-w/2+adjust,(my-box[1])*q-h+4);ctx.rotate(idx===2?-.35:-.62);ctx.scale(q*.92,q*.92);Jefes.sarten(ctx);ctx.restore();
    }
    if(tira<TIRO.fin){
      if(!REDUCE)ctx.transform(1,0,tira<TIRO.estira?.07*(tira+1)/3:tira<TIRO.suelta?-.05:-.05*(TIRO.fin-tira)/5,1,0,0);      // se echa atras y se va adelante; los pies no se mueven
      const e=h/box[3];if(tira>=1&&tira<TIRO.suelta)enPuño(estira,([x,y])=>[-w/2+adjust+(x-(estira?0:box[0]))*e,-h+4+(y-(estira?0:box[1]))*e],h/177);
    }
    if(player&&idx===0){const n=manoPoder(),e=h/box[3],q=PUNO[hero.id];if(n>=0&&Poderes.es(hero.ability))Poderes.enMano(ctx,hero.ability,n,-w/2+adjust+(q[0]-box[0])*e,-h+4+(q[1]-box[1])*e,h/177,REDUCE);}
    ctx.drawImage(traje?traje.img:marcha?marcha.hoja:player?art[1]:a.blindado?atlasBlindado():propio?Jefes.atlas(propio,art[2]):art[2],...box,cuerpo?cuerpo.x:-w/2+adjust,cuerpo?cuerpo.y:-h+4,w,cuerpo?cuerpo.alto:h);
    if(player)dibujaTocado(!!marcha,idx,cuadro,w,h,box,adjust);
    else if(!a.jefe&&steps<a.lana)Poderes.enredo(ctx,h,a.lana-steps);
    if(!player&&a.blindado&&!a.fase2&&!cuerpo)dibujaEscudo(a,box,w,h,adjust);
    if(porta&&puños)conEquipoDelante(porta,puños,art[1],box,w,h,adjust,larga,idx);
    if(player&&route?.fin)dibujaPanuelo(h/box[3],box,-w/2+adjust,-h+4);
    ctx.restore();
  }
  // El pañuelo de la cueca, en el puño de adelante. Medido en el dibujo quieto de cada luchador, en pixeles de su atlas.
  const TIRO={estira:3,suelta:Equipo.TIPOS.cobre.suelta,fin:12};
  const PUNO={pedrito:[243,84],lamon:[234,92],eltono:[246,106],tatan:[244,110],lamami:[247,109],elboris:[241,92],tiaevelyn:[229,100],falzate:[246,102],soajane:[225,81],papito:[264,100],abuela:[233,121],fiera:[227,85]};
  function dibujaPanuelo(e,box,x0,y0){
    const [u,v]=PUNO[hero.id];
    const t=REDUCE?5:route.fin.t,a=Math.sin(t*.21)*.7+.25,o=Math.cos(t*.21)*9;      // la tela se queda atras del gesto
    ctx.save();ctx.translate(x0+(u-box[0])*e,y0+(v-box[1])*e);ctx.rotate(a);
    ctx.beginPath();ctx.moveTo(-3,3);ctx.bezierCurveTo(-12,-14,-20-o,-26,-17-o,-45);ctx.bezierCurveTo(-8-o,-38,2-o,-54,11-o,-46);
    ctx.bezierCurveTo(18-o,-40,22-o,-44,28-o,-35);ctx.bezierCurveTo(20-o,-24,12,-14,4,3);ctx.closePath();
    ctx.lineJoin='round';ctx.lineWidth=5;ctx.strokeStyle='#120e23';ctx.stroke();ctx.fillStyle='#fffbe9';ctx.fill();
    ctx.lineWidth=2;ctx.strokeStyle='#cfc3a4';ctx.beginPath();ctx.moveTo(-1,-5);ctx.quadraticCurveTo(-7-o*.6,-22,-7-o,-36);ctx.moveTo(1,-6);ctx.quadraticCurveTo(8-o*.6,-20,14-o,-35);ctx.stroke();ctx.restore();
  }
  /* ---------- LAS ARMAS EN EL CUERPO ----------
     Dos casos. `armado`: quieto, golpeando, rociando o lanzando; el torso va sin brazos y las dos manos van a las empuñaduras.
     `conEquipo…`: al caminar, patear o agarrar manda el dibujo, y el arma se acomoda a los puños que trae. */
  const tiempoGolpe=()=>{const m=p.mv;if(!m||p.kind!=='hit')return -1;if(p.attack)return p.age;return p.cool>0?m.wind+m.active+m.recover-p.cool:-1;};
  const desdeTiro=()=>{const n=steps-(p.tiro-10);return n>=0&&n<40?n:Infinity;};
  // La mano sigue a su meta con un resorte corto. Va por PASOS: dibujar dos veces el mismo paso da lo mismo.
  function acerca(clave,q){
    const v=p.brazos,dt=v?steps-v.paso:99;
    if(!v||v.clave!==clave||dt<0||dt>12||REDUCE){p.brazos={clave,paso:steps,q};return q;}
    if(dt){const k=1-.58**dt;for(const c of ['cerca','lejos','lanza'])v.q[c]=v.q[c].map((x,i)=>x+(q[c][i]-x)*k);v.q={...q,cerca:v.q.cerca,lejos:v.q.lejos,lanza:v.q.lanza,a:v.q.a+(q.a-v.q.a)*k,cuerpo:v.q.cuerpo+(q.cuerpo-v.q.cuerpo)*k,px:v.q.px+(q.px-v.q.px)*k,th:v.q.th+(q.th-v.q.th)*k,eje:q.eje.map((x,i)=>v.q.eje[i]+(x-v.q.eje[i])*k)};v.paso=steps;}
    return v.q;
  }
  const cuadroPaso=walk=>{const o=marchaDe(art[1],atlas[hero.id][1]).orden;return o[walk%o.length];};
  // `n`: el cuadro de piernas de la marcha, o -1 si esta plantado.
  function armado(larga,h,n,fase){
    const D=Cuerpos.DATOS[hero.id],u=h/177,g=ctx,box=atlas[hero.id][3],anda=n>=0,e=177/box[3];
    g.save();g.scale(u,u);
    let M,respira=REDUCE||p.attack||anda?0:Math.sin(now*4-.7);
    if(anda){                                     // piernas de la marcha, sin el brazo que traian; encima, el tronco propio, calzado en la cintura
      const m=marchaDe(art[1],atlas[hero.id][1]),k=D.usa[n],em=177/m.H,xm=(-m.W/2+m.dx)*em,[fx,fy]=Cuerpos.MANOS[hero.id].m[k],corte=D.une[1];
      g.save();g.beginPath();g.rect(xm,-173+corte*em,m.W*em,(m.H-corte)*em);g.clip();
      g.beginPath();g.rect(xm-5,-200,m.W*em+10,210);g.moveTo(xm+(fx+20)*em,-173+fy*em);g.arc(xm+fx*em,-173+fy*em,20*em,0,Math.PI*2,true);g.clip('evenodd');
      g.drawImage(m.hoja,m.W*k,0,m.W,m.H,xm,-173,m.W*em,177);g.restore();
      M=Cuerpos.marco(D,xm+D.pie[n]*em-D.une[2]*e,-173+corte*em-D.une[0]*e+(anclas.get(art[1]).marcha[n].cima[1]-anclas.get(art[1]).marcha[0].cima[1])*em*.8,.75);      // sube y baja con el paso
    }else{
      M=Cuerpos.marco(D,-box[2]*e/2+offsets[hero.id][3]/u);
    }
    const {U,pecho}=M,R=q=>[pecho[0]+q[0],pecho[1]+q[1]];
    // Los brazos largos necesitan la trayectoria amplia para que los antebrazos no se crucen.
    const compacto=!!piezas&&D.largo[0]<53;
    let q,t=-1,T=null;
    if(larga){T=armaDe(larga);t=tiempoGolpe();if(anda)t=-1;q=Cuerpos.golpe(larga,t,p.mv||T,compacto);
      // Desliza ambas manos hacia el extremo del asta durante la bajada, sin alterar el contacto.
      if(piezas&&t>0&&t<T.wind&&(larga==='letrero'||larga==='semaforo')){
        const corre=4*Math.sin(Math.PI*t/T.wind)*(1-Cuerpos.suave(q.gira));
        q.c+=corre;q.g=[q.g[0]+q.d[0]*corre,q.g[1]+q.d[1]*corre];
      }
      if(t<0){q.g=[q.g[0]-(anda?1:0),q.g[1]+respira*.6+(REDUCE||!anda?0:Math.cos(fase*2)*1.6)];const b=respira*.03+(REDUCE||!anda?0:Math.sin(fase*2-.8)*.035);q.a+=b;q.d=[Math.cos(q.a)*q.k,Math.sin(q.a)*q.k,q.d[2]];}      // en guardia la punta oscila: el peso se atrasa un poco
      Object.assign(q,Cuerpos.agarre(q));q.eje=[q.a,q.a];if(Cuerpos.LARGAS[larga].una){q.lejos=Cuerpos.LARGAS[larga].libre;q.eje=[q.a,null];}}
    else{q=Cuerpos.equipo(p.eq.tipo,{usa:p.eq.activo&&!anda,n:anda?Infinity:desdeTiro(),t:now,quieto:REDUCE});if(p.eq.tipo==='terremoto')q=acerca('terremoto',q);
      if(anda&&!REDUCE&&p.eq.tipo!=='parrilla'){const y=Math.cos(fase*2-(q.tubo?1.1:0))*(q.tubo?.9:.35);for(const k of ['cerca','lejos','lanza','tubo'])if(q[k])q[k]=[q[k][0],q[k][1]+y];}}
    if(piezas&&q.tubo){
      // Alinea los dos puños con el cañón elevado. El retroceso sigue siendo el de equipo().
      for(const k of ['tubo','lejos','cerca'])q[k][1]-=9;
    }
    if(anda){
      // La cintura acompaña al pie opuesto. El agarre se resuelve después,
      // en el mismo sistema de coordenadas que el arma.
      q.cuerpo=.035+(REDUCE?0:.006*Math.sin(fase-.75));
      q.px=0;
    }
    const px=q.px||0,gira=q.gira||0;
    const batea=piezas&&larga&&!Cuerpos.LARGAS[larga].una;
    if(batea&&!anda){
      // La punta del pie trasero pivota, el delantero aterriza antes de wind.
      const paso=gira>.29?2:t>=0&&t<T.wind?1:0;
      // Centro del cinturón y altura de la suela en el atlas de cada traje.
      const ancla=Cuerpos.APOYO[hero.id][paso];
      // B159 · Quien se va al suelo en la estocada trae el cinturón más abajo: el tronco baja con él. `HUNDE`: [cinturón de cada postura, cuánto baja].
      const H=Cuerpos.HUNDE[hero.id],baja=H&&paso===2?H[1]:0,alto=H?H[0][paso]:hero.id==='tatan'?27:42,cin=M.cintura[1]+baja;
      const v=hero.id==='tatan'?U:(4-cin)/(204-alto);
      g.drawImage(piezas,320*paso,184,320,228,M.cintura[0]+px-ancla*U,cin-alto*v,320*U,228*v);g.translate(0,baja);
    }else if(!anda){                                    // las piernas: los pies clavados y la cadera que se corre con el peso
      const corte=D.une[0],y=-173+corte*e;g.save();g.transform(1,0,px/y,1,0,0);g.drawImage(art[1],box[0],box[1]+corte-1,box[2],box[3]-corte+1,M.x0,y-e,box[2]*e,(box[3]-corte+1)*e);g.restore();
    }
    {                                             // el tronco rota: el hombro de atras viene adelante y el otro se va, hasta quedar los dos de frente al golpe
      const m=(M.lejos[0]-M.cerca[0])/2;if(larga){const x=(21.5-m)*(1-Math.max(0,gira));for(const k of ['g','cerca','lejos'])q[k]=[q[k][0]+x,q[k][1]];}      // la guardia se mide desde el hombro de atras, sea ancho o angosto
      M.cerca=[M.cerca[0]+gira*(m+2),M.cerca[1]+Math.max(0,gira)*1.5];M.lejos=[M.lejos[0]-gira*(m+8),M.lejos[1]];
    }
    g.translate(px,0);
    g.translate(...M.cintura);g.rotate(q.cuerpo);g.translate(-M.cintura[0],-M.cintura[1]);      // el tronco se inclina desde la cintura con el peso de lo que lleva
    const dobla=k=>Cuerpos.dobla(D,U,M[k],R(q[k]),q.eje[k==='cerca'?0:1],larga?Math.max(0,q.k*1.5-.5):1,larga?Cuerpos.mezcla(k==='cerca'?.78:.88,1,Cuerpos.suave(gira*1.4)):1,larga&&k==='lejos'?Cuerpos.mezcla(-.1,.05,Cuerpos.suave((gira-.4)/.4)):.055,batea&&(larga!=='bate'||compacto)&&t>0&&t<T.wind);      // en guardia los brazos van hacia quien mira: se ven mas cortos
    let cerca=dobla('cerca'),lejos=dobla('lejos');
    // si un brazo no alcanza, lo que se mueve es el ARMA hacia el cuerpo: las manos nunca se sueltan de lo que toman
    const pieza=larga?'g':q.lanza?'lanza':q.tubo?'tubo':null;
    if(pieza&&!(larga&&Cuerpos.LARGAS[larga].una)){q={...q,cerca:[...q.cerca],lejos:[...q.lejos],[pieza]:[...q[pieza]]};for(let i=0;i<4;i++)for(const k of ['cerca','lejos']){const H=R(q[k]),B=dobla(k),x=B.H[0]-H[0],y=B.H[1]-H[1];if(Math.hypot(x,y)<.02)continue;for(const c of [pieza,'cerca','lejos'])q[c]=[q[c][0]+x,q[c][1]+y];}cerca=dobla('cerca');lejos=dobla('lejos');}
    const filas=D.une[0]+(anda?4:Math.abs(q.cuerpo)>.02?7:2),tronco=()=>{
      if(piezas){
        const giro=gira>.66?2:anda||!larga||gira>.12?1:0;
        g.drawImage(piezas,giro*192,0,192,180,M.x0+(D.une[2]-93)*U,M.y0-5*U,192*U,180*U);
        // La costura del traje gira con la caja torácica, antes que el brazo.
        if(giro===2){
          g.save();g.translate(M.cintura[0]-25*U,M.cerca[1]);
          g.beginPath();g.ellipse(0,0,29*U,21*U,0,0,7);g.clip();
          g.drawImage(piezas,229,420,60,48,-34*U,-25*U,71*U,50*U);g.restore();
        }
        tocado(anclas.get(art[1]).fijas[3],M.P);return;
      }
      const tx=anda?D.talle:0,f=1-.15*Math.max(0,gira),cx=D.eje;      // al rotar se ve mas angosto; la cabeza no: sigue mirando al frente
      if(f>.995)g.drawImage(torso,tx,0,D.torso[0],filas,M.x0,M.y0,D.torso[0]*U,filas*U);
      else{for(let y=62;y<filas;y+=6){const v=Cuerpos.mezcla(f,1,Cuerpos.suave((y-70)/(D.une[0]-74))),b=Math.min(7,filas-y);g.drawImage(torso,0,y,D.torso[0],b,M.x0+cx*U*(1-v),M.y0+y*U,D.torso[0]*U*v,b*U);}      // en franjas: angosto en los hombros, entero en la cintura
        g.drawImage(torso,0,0,D.torso[0],70,M.x0,M.y0,D.torso[0]*U,70*U);}
      tocado(anclas.get(art[1]).fijas[3],M.P);};
    if(piezas){
      cerca.piezas=lejos.piezas=piezas;
      cerca.agarre=larga?1:q.lanza?3:q.tubo?1:q.pan!=null?6:q.suelta?7:1;
      lejos.agarre=larga?(Cuerpos.LARGAS[larga].una?4:0):q.lanza?2:q.tubo?0:4;
    }
    const mano=(B,c,que)=>Cuerpos.brazo(g,torso,D,U,B,c,que);
    if(larga){
      const L=Cuerpos.LARGAS[larga],pinta=()=>{g.save();g.translate(...R(q.g));g.rotate(q.a);g.scale(q.k,q.ancho);g.translate(-q.c,0);via.dibujaArma?.(g,larga,p.arma?p.arma.usos:0,p.face);g.restore();};
      const [ex]=M.P([D.eje,0]),cabeza=()=>{g.save();g.beginPath();g.ellipse(ex+4,M.y0+15,30,24,0,0,7);g.clip();tronco();g.restore();};      // el arma pasa siempre por DETRAS de la cabeza: el rostro nunca se tapa
      if(!REDUCE){g.save();g.translate(pecho[0]-px,pecho[1]);Cuerpos.estela(g,larga,t,p.mv||T,compacto);g.restore();}
      tronco();pinta();cabeza();
      if(gira>.3){mano(lejos,false);mano(cerca,true);}else{mano(cerca,true);mano(lejos,false);}      // al rotar, el brazo de atras pasa por delante
    }else if(p.eq.tipo==='terremoto'){
      // la mochila va pegada a la espalda, de los hombros a la cintura, y se inclina con el tronco; el liquido llega tarde a cada paso
      const G=[M.cerca[0]-12,M.cerca[1]+16],ola=REDUCE?0:anda?Math.sin(fase*2-1.1)*.1:Math.sin(now*2.2)*.018-q.cuerpo*.8;
      g.save();g.translate(...G);g.rotate(-.05);g.scale(.82,.82);Armas.tanque(g,p.eq.pasos/Equipo.TIPOS.terremoto.pasos,ola,REDUCE?0:now,piezas);g.restore();
      tronco();
      const co=M.P([0,D.une[0]])[1],an=anda?.72:1;Armas.arnes(g,M.cerca[0]+4,M.cerca[1]-8,M.lejos[0]-1,M.lejos[1]-9,co,M.cintura[0]-25*an,M.cintura[0]+25*an);
      {const [ex]=M.P([D.eje,0]);g.save();g.beginPath();g.ellipse(ex+4,M.y0+15,30,24,0,0,7);g.clip();tronco();g.restore();}      // la cara y el pelo, por encima de los tirantes
      const [lx,ly]=R(q.lanza),c=Math.cos(q.a),n=Math.sin(q.a);
      Armas.mangueraBombero(g,[G[0]+9,G[1]+30],R(q.cerca),q.th,[lx+c*Armas.UNION-n*Armas.ALTO,ly+n*Armas.UNION+c*Armas.ALTO],q.a);
      g.save();g.translate(lx,ly);g.rotate(q.a);Armas.lanza(g);g.restore();
      mano(lejos,false);mano(cerca,true);
    }else if(p.eq.tipo==='bazuca'){
      tronco();mano(cerca,true,'brazo');mano(lejos,false,'brazo');
      const n=desdeTiro();g.save();g.translate(...R(q.tubo));g.rotate(q.a);Armas.tubo(g,p.eq.municion>0&&!(p.eq.espera>12));if(n<9)Armas.fogonazo(g,n,REDUCE);g.restore();
      if(piezas){
        // La mejilla queda delante del apoyo, aun durante el retroceso.
        g.save();g.beginPath();g.rect(M.x0+(D.une[2]-30)*U,M.y0-5*U,86*U,87*U);g.clip();tronco();g.restore();
      }
      mano(cerca,true,'mano');mano(lejos,false,'mano');
    }else{
      const z=hondo(p.y),tira=!q.suelta,an=cerca.phi-Math.PI/2+(Math.cos(cerca.phi-Math.PI/2)<0?Math.PI:0);      // la goma de la manilla, atravesada en el puño
      tronco();g.save();g.translate(...M.P([D.une[2]-1,D.une[0]+15]));Armas.delantal(g,p.face,anda?21:26,false,anda?-6+(REDUCE?0:Math.sin(fase*2)*3):respira*1.3-q.cuerpo*60);g.restore();
      if(tira){g.save();g.translate(-72/z,0);Armas.manilla(g,cerca.H[0]+72/z,cerca.H[1],an);g.restore();}
      mano(lejos,false);
      if(q.pan!==null){g.save();g.translate(...cerca.H);g.rotate(cerca.phi+Math.PI/2);g.scale(.86,.86);Armas.choripan(g);g.restore();}
      mano(cerca,true);
    }
    g.restore();
  }
  // El lingote que se lleva en el puño de adelante: asoma por detras de los dedos. `P`: de pixeles del dibujo a la pantalla.
  function enPuño(estira,P,k){
    const m=Cuerpos.MANOS[hero.id].p[3],[x,y]=P(estira?[m[2],m[3]]:PUNO[hero.id]);
    ctx.save();ctx.translate(x+(estira?9:1)*k,y+(estira?-3:-9)*k);ctx.rotate(estira?-.25:-1.2);Armas.lingote(ctx,k);ctx.restore();
  }
  // Vuelve a dibujar solo un circulo: el puño por encima de lo que toma.
  function repinta([x,y],f,r=10){ctx.save();ctx.beginPath();ctx.arc(x,y,r,0,7);ctx.clip();f();ctx.restore();}
  /* Patada, poder y agarre usan los brazos de su dibujo. Lo que va detras del cuerpo y lo que va delante. */
  function conEquipoAtras(porta,puños,larga,idx){
    const {u,cima:[hx,hy],cinta:[cx]}=porta,{atras,adelante}=puños;
    ctx.save();ctx.scale(u,u);
    if(p.eq?.tipo==='terremoto'){              // mochila y piton cruzan por detras del cuerpo: el puño lo sostiene y la cara queda libre
      const f=idx===4?adelante:atras,a=idx===4?-.3:-.1,k=Math.cos(a),n=Math.sin(a),o=[f[0],f[1]+(idx===4?13:0)],E=[(hx*.5+cx*.5)/u-25,hy/u+60],P=[cx/u+2,hy/u+88];
      ctx.save();ctx.translate(...E);ctx.rotate(Cuerpos.tope((hx-cx)/(90*u),-.2,.2)-.05);ctx.scale(.82,.82);Armas.tanque(ctx,p.eq.pasos/Equipo.TIPOS.terremoto.pasos,.05,0,piezas);ctx.restore();
      Armas.mangueraBombero(ctx,[E[0]+9,E[1]+30],P,-.5,[o[0]+k*Armas.UNION-n*Armas.ALTO,o[1]+n*Armas.UNION+k*Armas.ALTO],a);ctx.translate(...o);ctx.rotate(a);Armas.lanza(ctx);
    }
    else if(p.eq?.tipo==='bazuca'){            // el puño sube: el tubo cruza por detras de la espalda y la cara queda libre
      const f=idx===4?adelante:atras,a=-.16,k=idx===4?Armas.PUNOS[1]-1:Armas.PUNOS[0]-1;ctx.translate(f[0]-Math.cos(a)*k,f[1]-Math.sin(a)*k-4);ctx.rotate(a);Armas.tubo(ctx,p.eq.municion>0&&!(p.eq.espera>12));
    }else if(larga&&idx!==4){                  // agarrando o en el poder: lo sostiene la mano de atras, terciado a la espalda
      ctx.translate(...atras);ctx.rotate(-2.15);ctx.translate(-Cuerpos.LARGAS[larga].c-(Cuerpos.LARGAS[larga].s||0)/2,0);via.dibujaArma?.(ctx,larga,p.arma?p.arma.usos:0,p.face);
    }
    ctx.restore();
  }
  function conEquipoDelante(porta,puños,hoja,box,w,h,adjust,larga,idx){
    const {u,cima:[hx,hy],cinta:[cx]}=porta,cuerpo=()=>ctx.drawImage(hoja,...box,(-w/2+adjust)/u,(-h+4)/u,w/u,h/u),{atras,adelante}=puños,puño=q=>repinta(q,cuerpo,10),cabeza=()=>{ctx.save();ctx.beginPath();ctx.rect(hx/u-26,hy/u-6,56,46);ctx.clip();cuerpo();ctx.restore();};
    ctx.save();
    if(p.eq?.tipo==='parrilla'){viste(hoja,box,w,h,adjust,g=>ponDelantal(g,porta,idx===4,0));ctx.scale(u,u);puño(atras);puño(adelante);}
    else if(p.eq?.tipo==='terremoto'){
      viste(hoja,box,w,h,adjust,g=>{g.translate(hx-15*u,hy+49*u);g.scale(u,u);Armas.correa(g);});
      ctx.scale(u,u);puño(idx===4?adelante:atras);
    }else if(p.eq?.tipo==='bazuca'){ctx.scale(u,u);puño(idx===4?adelante:atras);}
    else if(larga&&idx===4){                   // en la patada no se cambian las manos: la de adelante en la base, la de atras arriba y el arma hacia el hombro de atras
      ctx.scale(u,u);const L=Cuerpos.LARGAS[larga],dos=!L.una&&larga!=='bate',f=dos?adelante:atras;
      ctx.save();ctx.translate(...f);ctx.rotate(dos?Math.atan2(atras[1]-adelante[1],atras[0]-adelante[0]):-2.05);ctx.translate(dos?30:-L.c,0);via.dibujaArma?.(ctx,larga,p.arma?p.arma.usos:0,p.face);ctx.restore();
      cabeza();
      if(piezas){
        for(const [q,j] of (dos?[[atras,1],[adelante,0]]:[[atras,1]])){
          ctx.drawImage(piezas,448+64*j,416,64,64,q[0]-19.5,q[1]-15.5,32,32);
        }
      }else{puño(atras);if(dos)puño(adelante);}
    }
    ctx.restore();
  }
  // Recogidas en el piso y espuma: se dibujan ANTES de las franjas de aviso y de los
  // cuerpos, asi nunca tapan un rostro ni el aviso de un ataque.
  /* El boton de tomar lleva el dibujo de lo que se toma, y no la palabra «cambiar». Se pinta una vez por oferta. */
  let ofertaVista='';
  function muestraOferta(it){
    if(ofertaVista===it.tipo)return;
    ofertaVista=it.tipo;rotulo('equip','Tomar '+nombreOferta(it).toLowerCase());
    const c=$('equip').querySelector('canvas'),g=c.getContext('2d');g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,c.width,c.height);
    g.translate(c.width/2,c.height/2);g.scale(c.width/112,c.width/112);
    if(it.urbano){g.rotate(-.7);g.scale(.78,.78);const L=Cuerpos.LARGAS?.[it.tipo];g.translate(L?-L.c*.6:-34,0);via.dibujaArma?.(g,it.tipo,armaDe(it.tipo).usos,1);}
    else{g.translate(0,it.tipo==='terremoto'?26:it.tipo==='cobre'?20:18);g.scale(1.55,1.55);Armas.recogida(g,it.tipo,0,true);}
  }
  function dibujarEquipo(){
    const lista=route?enPiso():null;
    if(lista)for(const it of lista){
      const sx=it.x-route.cam;
      if(sx<-40||sx>1000)continue;
      const z=hondo(it.y),u=enAire(it)&&!REDUCE?(steps-it.desde)/CAE:1,bob=u<1?-4*58*u*(1-u):REDUCE?0:Math.sin(now*4+it.x)*3;
      ctx.save();ctx.translate(sx,it.y);
      ctx.fillStyle='#120c1eb0';ctx.beginPath();ctx.ellipse(0,-2,30*z,7*z,0,0,Math.PI*2);ctx.fill();
      ctx.lineWidth=3;ctx.strokeStyle='#ffe28a';ctx.globalAlpha=REDUCE?.8:.55+.3*Math.sin(now*4+it.x);ctx.beginPath();ctx.ellipse(0,-2,38*z,10*z,0,0,Math.PI*2);ctx.stroke();ctx.globalAlpha=1;
      ctx.translate(0,-18*z+bob);ctx.scale(z,z);
      if(it.vida&&Armas.energia)Armas.comida(ctx,it.tipo);
      else if(it.vida||it.tipo==='corazon'){
        ctx.fillStyle='#e0245a';ctx.beginPath();ctx.moveTo(0,10);ctx.bezierCurveTo(-22,-8,-12,-22,0,-9);ctx.bezierCurveTo(12,-22,22,-8,0,10);ctx.fill();
        ctx.lineWidth=2;ctx.strokeStyle='#ffffffcc';ctx.stroke();
      }else{
        ctx.translate(0,18);Armas.recogida(ctx,it.tipo,now+it.x,REDUCE);
      }
      ctx.restore();
    }
    if(p.eq?.tipo==='parrilla'){            // la parrilla va DETRAS y cambia de lado al girar; sin colision
      const c=Equipo.carro('parrilla',p),z=hondo(c.y);
      ctx.save();ctx.translate(c.x,c.y);ctx.scale(p.face*z,z);
      ctx.fillStyle='#120c1eb0';ctx.beginPath();ctx.ellipse(0,-2,40,7,0,0,Math.PI*2);ctx.fill();
      const anda=p.moving&&!p.grip&&!p.attack,suelta=anda||(!p.attack&&!p.grip&&desdeTiro()>=12),T=Equipo.TIPOS.parrilla;      // tomada: la dibuja el cuerpo, hasta su puño
      Armas.tambor(ctx,p.eq.municion,now,REDUCE,suelta?null:[Cuerpos.MANILLA[0]+4+72/z,-129+Cuerpos.MANILLA[1]],p.eq.coccion/T.coccion);ctx.restore();
    }
    for(const x of expl){                    // estallido: el radio de 88 se ve en el piso
      const f=x.t/16,z=hondo(x.y);
      ctx.save();ctx.translate(x.x,x.y);
      ctx.globalAlpha=(1-f)*.55;ctx.fillStyle='#ffe9a8';ctx.beginPath();ctx.ellipse(0,0,88*z*(.35+.65*f),30*z*(.35+.65*f),0,0,Math.PI*2);ctx.fill();
      ctx.globalAlpha=(1-f);ctx.lineWidth=4;ctx.strokeStyle='#c27a3a';ctx.stroke();
      ctx.restore();
    }
    for(const q of proy){                    // sombra del proyectil: sigue el SUELO
      ctx.fillStyle='#120c1e99';ctx.beginPath();ctx.ellipse(q.x,q.y-2,12*hondo(q.y),4*hondo(q.y),0,0,Math.PI*2);ctx.fill();
      if(q.tipo==='bazuca')continue;
    }
    if(p.eq&&p.eq.activo){
      const T=Equipo.TIPOS[p.eq.tipo],z=hondo(p.y),L=T.cono.alcance*z;
      ctx.save();ctx.translate(p.x+p.face*18,p.y);ctx.scale(p.face,1);
      ctx.beginPath();ctx.moveTo(0,-T.cono.ancho0*z);ctx.lineTo(L,-T.cono.ancho1*z);
      ctx.lineTo(L,T.cono.ancho1*z);ctx.lineTo(0,T.cono.ancho0*z);ctx.closePath();
      ctx.globalAlpha=.2;ctx.fillStyle=T.colores.borde;ctx.fill();
      ctx.globalAlpha=.6;ctx.lineWidth=2;ctx.strokeStyle=T.colores.borde;ctx.stroke();
      ctx.globalAlpha=1;Armas.charco(ctx,L,T.cono.ancho1*z,z,REDUCE?0:now);
      ctx.restore();
    }
  }
  // El chorro va por ENCIMA de los cuerpos: sale del pico de la pistola, cae por gravedad y revienta donde pega.
  function dibujaChorro(){
    if(!p.eq?.activo||!torso)return;
    const T=Equipo.TIPOS[p.eq.tipo],z=hondo(p.y);
    const blanco=foes.filter(e=>e.hp>0&&(e.x-p.x)*p.face>70*z&&(e.x-p.x)*p.face<T.cono.alcance*z&&close(p,e)).sort((u,v)=>(u.x-v.x)*p.face)[0];
    ctx.save();ctx.translate(p.x,p.y);ctx.scale(p.face*z,z);
    Armas.chorro(ctx,...Cuerpos.PICO,T.cono.alcance-6,blanco?(blanco.x-p.x)*p.face/z-14:0,now,REDUCE);
    ctx.restore();
  }
  // E01: el reloj musical. Con el tema sonando (aunque el sonido este silenciado: el bucle sigue
  // corriendo) manda el reloj del audio; sin audio, pasos fijos de simulacion. En pausa la musica
  // sigue y los pasos se detienen, asi que en los dos casos la fase se conserva al volver.
  function relojTema(){
    const dur=A.song?.buffer?.duration;
    if(A.started&&A.live()&&A.song&&A.cue===via.music&&dur>0&&A.ctx){
      const t=A.ctx.currentTime-A.origin;
      return ((t%dur)+dur)%dur;
    }
    return steps/60;
  }
  function draw(){
    ctx.setTransform(scale,0,0,scale,0,0);
    ctx.clearRect(0,0,960,540);
    const M=marcoTren(),mundo=punta(M)||M?.z<1;
    if(M){ctx.scale(M.z,M.z);ctx.translate(-M.izq,-M.arr);}
    const T=!REDUCE&&!M&&Horda.temblor(route?.horda,foes,steps);
    if(T){ctx.translate(480,270);ctx.scale(1.012,1.012);ctx.translate(T[0]-480,T[1]-270);}      // un pelo más grande: al temblar no asoma el borde
    if(route){
      route.reducido=REDUCE;route.paso=steps;route.tema=relojTema();route.saliendo=foes.filter(e=>e.nace?.de==='tapa').map(e=>e.nace.clave);
      if(mundo){Cabina.exterior(ctx,M);ctx.save();ctx.beginPath();ctx.rect(0,0,960,540);ctx.clip();}      // el vagon dibuja contando con el borde del lienzo
      via.back(ctx,route,art);
      Publico.pinta(ctx,route,via,art);
      if(mundo)ctx.restore();
      if(mundo){Cabina.perfil(ctx,M);if(p.x<Cabina.X0-30&&route.tren?.fase!=='intro')Cabina.butaca(ctx);}
      dibujaBajada();dibujaCuerpos();
    }
    if(route?.tren)fondoTren(route.tren);
    if(route?.duelo?.fase==='relevo'){if(relevoPag!==null)Jefes.escena(ctx,relevoPag,art[2]);coach.hidden=true;return;}
    if(route?.stairs>=96){coach.hidden=true;return;}
    if(!REDUCE && p.attack && p.kind==='power' && p.age>=3){
      ctx.globalAlpha=.19*(p.attack/12);ctx.fillStyle=tonoPoder();
      ctx.fillRect(0,0,960,540);ctx.globalAlpha=1;
    }
    dibujarGestos();
    if(held>10){
      ctx.beginPath();ctx.strokeStyle=tonoPoder();ctx.lineWidth=5;
      const zc=hondo(p.y);
      ctx.arc(p.x,p.y-85*zc,92*zc,-Math.PI/2,Math.PI*(held/chargeTime*2-.5));ctx.stroke();
    }
    Aliados.piso(ctx,route?.aliado,1,REDUCE);
    dibujarEquipo();
    for(const e of foes){
      if(!e.warn && !e.dash)continue;
      ctx.save();ctx.translate(e.x,e.y);ctx.scale(e.face,1);
      const reach=(e.warn?240:e.dash*240/18)*hondo(e.y);
      ctx.fillStyle='#ed231e77';ctx.fillRect(0,-24,reach,48);
      ctx.lineWidth=3;ctx.strokeStyle='#ffda65';ctx.strokeRect(0,-24,reach,48);
      for(let x=16;x<reach-16;x+=36){
        ctx.beginPath();ctx.moveTo(x,-12);ctx.lineTo(x+14,0);ctx.lineTo(x,12);ctx.stroke();
      }
      ctx.restore();
    }
    for(const e of foes){      // B141: la franja del zarpazo, corta y sin flechas; se llena hasta que salta
      if(!e.lanza||!(e.wind>0))continue;
      const z=hondo(e.y),u=1-e.wind/(ABALANZA.aviso*dt),L=ABALANZA.desde*z,A2=ABALANZA.ancho;ctx.save();ctx.translate(e.lx,e.y);ctx.scale(e.face,1);
      ctx.fillStyle='#ed231e3d';ctx.fillRect(22,-A2,L-22,2*A2);ctx.fillStyle='#ed231e88';ctx.fillRect(22,-A2,(L-22)*u,2*A2);
      ctx.lineWidth=2.5;ctx.strokeStyle='#ffda65';ctx.strokeRect(22,-A2,L-22,2*A2);ctx.restore();
    }
    if(route?.duelo?.fase==='pelea')dibujaDueloPiso();
    for(const e of foes){      // R16: franja roja QUEBRADA del empujon (forma distinta a la del corredor; sin parpadeo)
      const q=e.esc;if(!q||q.fase==='expuesto')continue;
      const z=hondo(q.y);ctx.save();ctx.translate(e.x,q.y);ctx.scale(q.dir,1);
      ctx.fillStyle=q.fase==='activo'?'#ed231eaa':'#ed231e66';
      for(let x=0;x<138*z;x+=46*z){ctx.beginPath();ctx.moveTo(x,-22*z);ctx.lineTo(x+34*z,-22*z);ctx.lineTo(x+40*z,0);ctx.lineTo(x+34*z,22*z);ctx.lineTo(x,22*z);ctx.lineTo(x+6*z,0);ctx.closePath();ctx.fill();}
      ctx.restore();
    }
    if(hero.ability==='voz'){const i=posePoder();if(i>=0&&i<3&&!cards.some(c=>c.type==='voz'))Laminas.acorde(ctx,lamina.extra,i,p.x,p.y,p.face,hondo(p.y));}      // mientras carga, el acorde apenas asoma
    for(const c of cards){
      if(c.type==='tarot')continue;
      const spec=powers[c.type];
      if(Nuevos.es(c.type)){Nuevos.dibuja(ctx,c,mundoPoder,false,REDUCE);continue;}
      if(c.type==='respiro'){dibujaRespiro(c,spec);continue;}
      if(Poderes.es(c.type)){Poderes.dibuja(ctx,enSuelo(c),spec,hondo(c.y),false,REDUCE);continue;}
      if(c.type==='rayo')continue;      // va en la fila de los cuerpos
      if(c.type==='voz'&&lamina){Laminas.acorde(ctx,lamina.extra,Laminas.pose(c.age+2),c.x,c.y,c.dir,hondo(c.y));continue;}
      ctx.save();ctx.translate(c.x,c.y);ctx.scale(c.dir,1);
      ctx.globalAlpha=Math.max(0,1-c.age/16);ctx.fillStyle=hero.color+'77';ctx.strokeStyle='#fff';ctx.lineWidth=3;
      ctx.beginPath();
      if(spec.rx)ctx.ellipse(0,0,spec.rx,spec.ry,0,0,Math.PI*2);
      else ctx.rect(0,-spec.width,spec.reach,2*spec.width);
      ctx.fill();ctx.stroke();
      ctx.strokeStyle=hero.color;ctx.lineWidth=5;
      for(let j=0;j<3;j++){
        ctx.beginPath();
        if(spec.rx)ctx.ellipse(0,-18*j,spec.rx-12*j,spec.ry-6*j,0,0,Math.PI*2);
        else {const x=spec.reach-j*36;ctx.moveTo(x-22,-90);ctx.lineTo(x,-38);ctx.lineTo(x-22,16);}
        ctx.stroke();
      }
      ctx.restore();
    }
    if(route?.stairs){
      const t=Math.max(0,route.stairs/96-.5)*2;
      ctx.save();
      if(route.doorX==null){ctx.beginPath();ctx.rect(0,0,960,358);ctx.clip();}
      ctx.translate(p.x,p.y+(route.doorX==null?178*t:0));ctx.scale(1-.32*t,1-.32*t);ctx.translate(-p.x,-p.y);
      ctx.globalAlpha=Math.min(1,(96-route.stairs)/21);sprite(p);ctx.restore();
    }else{
      const sube=a=>a===p?0:(route.nivel||0)-(via.altura?.(route.cam+a.x)??(route.nivel||0));      // en la escalera de la combinación cada uno pisa su propio peldaño
      const pisa=a=>{const d=route?sube(a):0;if(!d){sprite(a);return;}ctx.save();ctx.translate(0,d);sprite(a);ctx.restore();};
      for(const q of [...restos.filter(q=>!arriba(q)),...tirados()].sort((a,b)=>a.y-b.y))pisa({...q,x:q.x-piso()});      // los tendidos van debajo de todos los que siguen en pie
      for(const actor of [...caido(),...foes.filter(e=>e.x>-160&&e.x<1120),...(hero.ability==='gallina'&&Nuevos.compa&&!route?.fin?[{y:p.y-.5,gallina:true}]:[]),p,...restos.filter(arriba).map(q=>({...q,x:q.x-piso()})),...arboles(),...rayos(),...Aliados.cuerpos(route?.aliado),...estatuaEnCalle()].sort((a,b)=>a.y-b.y)) actor.gallina?Nuevos.acompana(ctx,mundoPoder,REDUCE):actor.estatua?actor.estatua():actor.aliado?Aliados.dibuja(ctx,actor,hondo(actor.y),now,REDUCE):pisa(actor);
      if(route?.via==='alameda'&&!route.stairs){
        const x=Estatua.LUGAR.x-route.cam,z=hondo(Estatua.LUGAR.y);if(route.estatua.de)Estatua.billete(ctx,art[4+via.assets.indexOf('estatua-03')],route.estatua,route.estatua.de,x,Estatua.LUGAR.y,z);
        if(Estatua.hechiza(route.estatua)&&route.estatua.k<Estatua.MIRAN[0]+66)for(const e of foes)if(e.hp>0&&!Entradas.llega(e)&&e.x>20&&e.x<940)Horda.globo(ctx,e.x,e.y-(e.heavy?196:186)*hondo(e.y),'¡OH!',REDUCE?.8:.8*Math.min(1,.4+(route.estatua.k-Estatua.MIRAN[0])/14));
      }
      if(steps<p.comio&&!route?.stairs)text('¡COLACIÓN!',p.x,p.y-(204+(REDUCE?0:(steps+80-p.comio)*.35))*hondo(p.y),21,'#c5ff48','center');
      if(route?.papelT!=null&&!route.safe.papel&&!route.stairs){const k=steps-route.papelT-CARTA.sale-CARTA.cae;if(k>=0&&k<90)Horda.globo(ctx,p.x+p.face*6,p.y-196*hondo(p.y),'¡!',REDUCE?1:Math.min(1,.5+k/9));}
      if(route?.horda&&!route.stairs&&steps>=p.susto&&!(steps<p.alivio)&&foes.filter(e=>e.horda&&Math.abs(e.x-p.x)<150).length>5)Horda.aqui(ctx,p.x,p.y-(188+(REDUCE?0:4*Math.sin(steps*.16)))*hondo(p.y),hero.color,1);
      if(route?.horda&&!route.stairs){const q=steps<p.susto?'¡¿?!':steps<p.alivio?'…':'';if(q)Horda.globo(ctx,p.x+p.face*6,p.y-196*hondo(p.y),q,REDUCE?1:Math.min(1,.5+(q==='…'?90-p.alivio+steps:80-p.susto+steps)/9));}
    }
    if(route?.duelo?.fase==='pelea')dibujaDueloEncima();
    dibujaChorro();
    // La empanada sale de la boca del tubo; el choripan viaja en la MANO hasta que el brazo lo suelta (Cuerpos.LANZA). Desde ahi cada
    // uno toma su trayectoria en unos pasos. El golpe se mide igual que siempre.
    for(const q of proy){
      if(q.tipo==='cobre'){
        const z=hondo(q.y),n=q.edad-Equipo.TIPOS.cobre.suelta,s=q.fase==='vuela'?1-Cuerpos.suave(Math.max(0,n)/8):0;
        if(n<0&&!p.hurt&&p.eq?.tipo==='cobre')continue;             // todavia va en la mano
        const piso=q.fase==='cae'&&q.alt<=0,b3=atlas[hero.id][3],m3=Cuerpos.MANOS[hero.id].p[3],e3=177/b3[3],puño=[-b3[2]*e3/2+offsets[hero.id][3]+m3[2]*e3+9,176-m3[3]*e3];
        ctx.save();ctx.translate(q.x+q.dir*(puño[0]-Equipo.TIPOS.cobre.mano)*s*z,q.y-(Math.max(piso?7:9,q.alt)+(puño[1]-112)*s)*z);      // sale del puño estirado
        ctx.scale(q.dir*z,z);
        if(q.fase==='cae')ctx.globalAlpha=Math.min(1,(46-q.k)/12);
        else if(!REDUCE&&n>0){ctx.globalAlpha=.55;ctx.strokeStyle='#ffc58a';ctx.lineCap='round';for(const [y,l] of [[-6,30],[1,44],[8,26]]){ctx.lineWidth=y===1?4:2.5;ctx.beginPath();ctx.moveTo(-15,y);ctx.lineTo(-15-l*Math.min(1,n/6),y);ctx.stroke();}ctx.globalAlpha=1;}
        if(q.casco){ctx.scale(q.dir*q.mira,1);ctx.rotate(REDUCE||piso?0:-q.k*.05);Armas.casco(ctx,q.mira,.8);}
        else{ctx.rotate(REDUCE||piso?0:Math.max(0,n)*.42);Armas.lingote(ctx,1.05);}
        ctx.restore();continue;
      }
      const z=hondo(q.y),pan=q.tipo!=='bazuca',n=pan?q.edad-Cuerpos.LANZA:q.edad;
      if(pan&&n<0&&!p.moving&&!p.hurt&&p.eq?.tipo==='parrilla'&&desdeTiro()<Cuerpos.LANZA)continue;
      const s=1-Cuerpos.suave(n/(pan?9:17)),x=q.x+q.dir*(pan?(35-(q.x-q.x0)*q.dir/z)*s:44*s)*z,y=q.y-(q.alt+(pan?10:0)+((pan?121:124)-q.alt-(pan?10:0))*s)*z;
      const gira=REDUCE?0:pan?-.7+Math.max(0,n)*.36:Math.sin(q.edad*.5)*.12;
      ctx.save();ctx.translate(x,y);ctx.scale(q.dir*z,z);
      if(!REDUCE)Armas.rastro(ctx,pan?'pan':'empanada',Math.max(0,n),q.vel?q.vel:q.alc/q.vuelo);
      ctx.rotate(gira);pan?Armas.choripan(ctx):Armas.empanada(ctx,1.1);
      ctx.restore();
    }
    for(const c of cards)if(Poderes.es(c.type)){      // B144: lo que vuela pasa por delante de todos
      const q=enSuelo(c),spec=powers[c.type],z=hondo(c.y);Poderes.dibuja(ctx,q,spec,z,true,REDUCE);
      if(c.X!=null){
        const n=c.age-c.llega,x=c.X-piso(),h=hondo(c.Y);ctx.save();ctx.translate(x,c.Y);ctx.scale(c.dir*h,h);Poderes.reviento(ctx,c,n,REDUCE);ctx.restore();
        if(c.victima&&n>14&&n<Poderes.ARRIBA)Horda.globo(ctx,x+c.dir*34,c.Y-262*h,'¡QUÉ VISTA!',REDUCE?.86:.86*Math.min(1,.5+(n-14)/9));
      }
    }
    for(const c of cards)if(Nuevos.es(c.type)){
      Nuevos.dibuja(ctx,c,mundoPoder,true,REDUCE);
      if(c.type==='gallina'&&c.age<34)Horda.globo(ctx,p.x+p.face*30,p.y-196*hondo(p.y),'¡COCOROCÓ!',REDUCE?.86:.86*Math.min(1,.5+c.age/9));
    }
    {let n=0;for(const e of foes)if(e.hp>0&&steps<e.cosquillas&&n++<3)Horda.globo(ctx,e.x,e.y-(e.heavy?196:186)*hondo(e.y),'¡JA, JA!',REDUCE?.74:.74+.05*Math.sin(steps*.5));}      // las cosquillas de La Abuela
    for(const x of expl){ctx.save();ctx.translate(x.x,x.y-46*hondo(x.y));ctx.scale(hondo(x.y),hondo(x.y));Armas.estallido(ctx,x.t/16,REDUCE);ctx.restore();}
    for(const c of cards){
      if(c.type!=='tarot')continue;
      if(lamina&&hero.id==='pedrito'){const z=hondo(c.y);ctx.save();ctx.translate(c.base,c.y);ctx.scale(c.dir*z,z);Laminas.tarot(ctx,lamina.extra,{edad:c.age,d:(c.x-c.base)*c.dir/z,tope:c.tope/z,mano:c.cara,dir:c.dir},REDUCE);ctx.restore();continue;}
      for(let j=-1;j<=1;j++){
      ctx.save();ctx.translate(c.x-Math.abs(j)*c.dir*17,c.y-99+j*21);
      ctx.rotate(j*.55+now*5);
      ctx.fillStyle='#cc52ff';ctx.fillRect(-12,-16,24,32);
      ctx.fillStyle='#ffd865';ctx.fillRect(-10,-14,20,28);
      ctx.fillStyle='#471279';ctx.fillRect(-8,-12,16,24);
      ctx.fillStyle='#ffdc5f';ctx.fillRect(-4,-4,8,8);
      ctx.restore();
    }
    }
    if(Armas.energia&&!REDUCE)for(const q of tragos){
      if(!ENERGIA[q.tipo])continue;
      const u=q.k/16,z=hondo(p.y),v=u*u*(3-2*u);
      ctx.save();ctx.translate(q.x+(p.x+10*p.face-q.x)*v,q.y-18+(p.y-128*z-q.y+18)*v-40*u*(1-u));ctx.rotate(-.5*v*p.face);ctx.scale(1-.62*v,1-.62*v);Armas.comida(ctx,q.tipo);ctx.restore();
    }
    for(const b of bursts){
      ctx.save();ctx.translate(b.x,b.y);ctx.globalAlpha=b.life/.16;
      if(b.tarot&&lamina&&hero.id==='pedrito'){Laminas.pinta(ctx,lamina.extra,'carta',5,0,0,2.1);ctx.restore();continue;}
      if(b.astilla&&Laminas.golpes){ctx.restore();continue;}      // las astillas ya vienen en el dibujo
      if(b.que){ctx.globalAlpha=1;if(Laminas.golpe(ctx,b.que,1-b.life/.16,b.dir)){ctx.restore();continue;}ctx.globalAlpha=b.life/.16;}
      for(const [color,r] of [[b.color,48],['#fffde2',27]]){
        ctx.fillStyle=color;ctx.beginPath();
        for(let i=0;i<20;i++){
          const size=r*(i%2?.23:1);
          ctx.lineTo(Math.cos(i*.314)*size,Math.sin(i*.314)*size);
        }
        ctx.closePath();ctx.fill();
      }
      ctx.restore();
    }
    if(mundo){if(route.tren?.fase!=='paso'&&!(route.tren?.fase==='intro'&&route.tren.t<12))mandos(route.tren);Cabina.bajos(ctx,M);}
    if(route&&!route.tren)via.front(ctx,route);
    if(conFlecha())Cercos.flecha(ctx,steps-route.libre,REDUCE);
    if(route?.jefa)dibujaFiesta();
    if(M||T)ctx.setTransform(scale,0,0,scale,0,0);      // el marcador no se mueve con la cámara
    if(mode==='ready')return;
    if(route?.tren?.fase==='intro'&&route.tren.t>40){
      ctx.fillStyle='#120e24f5';ctx.fillRect(172,111,616,79);
      ctx.strokeStyle='#caff41';ctx.lineWidth=3;ctx.strokeRect(172,111,616,79);
      ctx.fillStyle=hero.color;ctx.fillRect(181,120,61,61);
      ctx.drawImage(art[3],64,0,200,200,181,120,61,61);
      text('¡EL CONDUCTOR SE CONVIRTIÓ!',255,143,21,'#caff41');
      text(Jefes.tren.limite/60+' SEGUNDOS PARA FRENAR O EL TREN SE ESTRELLA',255,170,17,'#fff');
    }
    if(route?.tren?.fase==='choque'){dibujaChoque(route.tren);coach.hidden=true;return;}
    const frena=enMando()||(!!route?.tren?.tira&&route.tren.fase==='freno');
    panel.classList.toggle('espera',route?.tren?.fase==='llega');
    if(panel.classList.contains('frena')!==frena){panel.classList.toggle('frena',frena);$('hit').classList.toggle('otro',frena);rotulo('hit',frena?'Frenar, tocar muchas veces':'Puño, mantener para especial');}
    guidance();
    const dodge=$('dodge');
    // Deja ver las piernas detrás de la segunda fila sin mover su área táctil.
    const left=panel.classList.contains('lefty');
    for(const [id,x] of MANDOS_X[dedo()?'dedo':'teclado']){
      // Los botones se anclan al borde del escenario. El lienzo de
      // combate mantiene sus 960 unidades centradas en pantallas anchas.
      const margen=(STAGE_W-960)/2;
      const center=left?x-margen:960-x+margen;
      const near=a=>Math.abs((M?(a.x-M.izq)*M.z:a.x)-center)<(id==='grab'?102:84);
      $(id).classList.toggle('overlap',near(p)||foes.some(near));
    }
    const ag=canGrab();$('grab').classList.toggle('available',!!ag&&!(ag.horda&&enCelular(ag)));      // a la horda dormida no se invita a tocarla
    dodge.classList.toggle('recover',!!p.recover);
    const remaining=p.recover?0:p.dodgeCool?Math.ceil(p.dodgeCool/6)/10:0;
    if(dodge.dataset.wait!==String(remaining)||dodge.classList.contains('otro')!==!!p.recover){
      dodge.dataset.wait=remaining;dodge.classList.toggle('otro',!!p.recover);
      rotulo('dodge',p.recover?'Levantarse':'Esquivar');
      dodge.classList.toggle('waiting',!!remaining);
    }
    const q=remaining?Math.round((1-p.dodgeCool/66)*33):33;if(dodge.dataset.q!==String(q)){dodge.dataset.q=q;dodge.style.setProperty('--q',(q/33).toFixed(3));}      // el aro se va llenando
    ctx.fillStyle='#120d20da';ctx.fillRect(14,12,244,65);
    ctx.drawImage(art[3],64,0,200,200,17,14,60,60);
    text(hero.nom.toUpperCase(),80,36,18);
    ctx.fillStyle='#601226';ctx.fillRect(81,44,165,13);
    ctx.fillStyle=p.hp>25?'#ffe05d':'#ff5945';ctx.fillRect(81,44,p.hp*1.65,13);
    text(String(score).padStart(6,'0')+' PTS',80,72,12);
    if(p.colacion&&Armas.energia){                             // la colacion guardada, bajo la barra: ahi no tapa ningun nombre
      const k=.52*(!REDUCE&&p.hp<=55?1+.12*Math.sin(now*9):1);
      ctx.save();ctx.translate(226,67);ctx.scale(k,k);Armas.comida(ctx,p.colacion);ctx.restore();
    }
    if(route){
      const n=route.locked&&!route.cerco?route.safe.index:via.visible(route);
      const sector=via.sectors[n];
      ctx.fillStyle='#110e21dd';ctx.fillRect(294,12,381,61);
      const hecho=via.avance(route,p),jefe=route.duelo?.fase==='pelea'?foes.find(e=>e.jefe):null,paco=foes.find(e=>e.paco);
      if(['freno','llega'].includes(route.tren?.fase)){
        // Arriba, cuánto cede la palanca. Abajo, el tren acercándose al Parque.
        const d=route.tren,q=d.freno?.q||0,ya=d.fase==='llega',u=ya?.62+.38*(1-Cabina.falta(d.t)/Cabina.TRAMO):Math.min(.62,.3+.32*(1-Math.exp(-(d.t)/420)));
        text(ya?'FRENANDO':'FRENO',308,33,15,'#ffedbc');
        ctx.fillStyle='#0c0a18';ctx.fillRect(402,19,262,17);ctx.fillStyle='#3b3354';ctx.fillRect(404,21,258,13);
        ctx.fillStyle=q>=1?'#c5ff48':q>.5?'#ffd84a':'#ff7a45';ctx.fillRect(404,21,258*q,13);
        ctx.fillStyle='#0c0a18';for(let k=1;k<4;k++)ctx.fillRect(403+64.5*k,21,2,13);
        ctx.fillStyle='#ffd100';ctx.fillRect(318,51,330,5);
        for(const x of [318,648]){ctx.fillStyle='#ffd100';ctx.beginPath();ctx.arc(x,53.5,7,0,7);ctx.fill();ctx.fillStyle='#fff';ctx.beginPath();ctx.arc(x,53.5,3.6,0,7);ctx.fill();}
        const tx=318+330*u;ctx.fillStyle='#fff6db';ctx.beginPath();ctx.roundRect(tx-15,46,30,14,[3,8,8,3]);ctx.fill();ctx.fillStyle='#19142b';for(let k=0;k<3;k++)ctx.fillRect(tx-11+k*7,49,5,5);
        ctx.font='700 11px '+LETRA;ctx.fillStyle='#fff';ctx.textAlign='left';ctx.fillText('Toesca',308,70);ctx.textAlign='right';ctx.fillText('Parque O’Higgins',662,70);ctx.textAlign='left';
      }else if(route.tren?.e&&route.tren.e.hp>0){
        const {e,reloj}=route.tren,mc=e.tren==='mc';
        text(mc?'MC ZOMBIE':'CONDUCTOR',484,36,19,'#ffedbc','center');
        ctx.fillStyle='#522235';ctx.fillRect(311,47,346,13);
        ctx.fillStyle=e.exp?'#baff41':'#ec354c';ctx.fillRect(311,47,346*e.hp/Jefes.tren[e.tren],13);
        if(!mc&&route.tren.fase==='conductor')dibujaReloj(reloj);
      }else if(jefe){                                    // la barra del jefe ocupa el sitio del recorrido; la muesca es el relevo
        const E=esLucia()?Jefes.LUCIA:Jefes.EMPERADOR,ab=enExposicion();
        text(E.nombre,484,35,18,'#fff6db','center');
        ctx.fillStyle='#120c1e';ctx.fillRect(308,44,352,19);ctx.fillStyle='#4a2433';ctx.fillRect(311,47,346,13);
        ctx.fillStyle=ab?'#ffdc54':'#cf2446';ctx.fillRect(311,47,346*jefe.hp/E.hp,13);
        ctx.fillStyle='#fff6db';ctx.fillRect(311+346*(E.relevo||E.furia)/E.hp-2,42,4,23);
      }else if(paco){
        text('PACO ZOMBIE',484,35,18,'#fff6db','center');
        ctx.fillStyle='#120c1e';ctx.fillRect(308,44,352,19);ctx.fillStyle='#4a2433';ctx.fillRect(311,47,346,13);
        ctx.fillStyle=paco.guard?'#5fa57e':'#cf2446';ctx.fillRect(311,47,346*Math.max(0,paco.hp)/PACO.hp,13);
        ctx.fillStyle='#fff6db';ctx.fillRect(311+346*PACO.mitad/PACO.hp-2,42,4,23);      // la muesca: ahi pierde el escudo
      }else{
      text(via.gam?.(route.cam+480)?'1–4   /   GAM':via.etapa+'–'+(n+1)+'   /   '+(via.lugar?.(route.cam+480)??sector.name).toUpperCase(),484,36,18,'#fff6db','center');
      ctx.fillStyle='#5a4b69';ctx.fillRect(314,52,340,5);
      ctx.fillStyle='#bdff41';ctx.fillRect(314,52,340*hecho,5);
      for(const s of via.sectors){
        ctx.fillStyle=s.gate<=hecho*via.length?'#bdff41':'#fff6db';
        ctx.fillRect(310+340*s.gate/via.length,49,9,11);
      }
      }
      text('× '+route.safe.lives,758,38,21,'#ffcf61','right');
      if(route.locked&&!route.duelo)text(wave+' / '+Cercos.olas(route,sector).length,758,65,16,'#fff','right');
      else if(route.horda?.fase==='furia')text('QUEDAN '+foes.length,758,65,16,'#ff8062','right');
      if(route.volatile)text('SIN GUARDADO LOCAL',480,96,15,'#ffcf61','center');
    }else text('OLEADA '+wave+'/3',768,40,19,'#ffe679','right');
    if((!route||route.locked||route.horda?.fase==='furia')&&p.chain>=2 && steps-p.lastContact<=72){
      const y=p.eq?168:138;                       // con equipo, debajo de su recuadro
      text((steps<p.finishUntil?'¡REMATE!  ':'')+p.chain+' IMPACTOS',26,y,20,'#ffdc54');
      ctx.fillStyle='#ffdc54';ctx.fillRect(26,y+7,146*(1-(steps-p.lastContact)/72),4);
    }
    if(next)text(route&&Cercos.olas(route,via.sectors[route.safe.index])[wave]?.[0]==='paco'?'¡ALGO PESADO SE ACERCA!':route?'¡REFUERZOS!':wave===1?'¡ESQUIVA LA FRANJA ROJA!':'¡SIGUE!',480,168,27,'#d4ff56','center');
    ctx.fillStyle='#161029de';ctx.fillRect(14,77,244,p.eq?(Equipo.TIPOS[p.eq.tipo].uso==='pulsar'?68:44):29);
    if(!p.arma&&!p.eq){                       // con arma de ocasion no hay carga: su sitio lo ocupan los usos
      ctx.fillStyle='#443351';ctx.fillRect(22,94,224,6);
      ctx.fillStyle=p.magic?'#988ea1':hero.color;
      ctx.fillRect(22,94,224*(p.magic?1-p.magic/recharge:held/chargeTime),6);
    }
    if(p.arma&&!p.eq){
      const T=armaDe(p.arma.id);
      const ult=p.arma.usos===1,col=ult?'#ff9a7a':'#fff6db';
      text(T.nombre+'   '+(ult?'¡ÚLTIMO USO!':p.arma.usos+' USOS'),22,91,12,col);
      const an=(224-(T.usos-1)*4)/T.usos;
      for(let i=0;i<T.usos;i++){ctx.fillStyle=i<p.arma.usos?col:'#443351';ctx.fillRect(22+i*(an+4),95,an,6);}
    }
    if(p.eq){
      const T=Equipo.TIPOS[p.eq.tipo];
      if(p.eq.tipo==='cobre'){ctx.save();ctx.translate(228,104);Armas.casco(ctx,1,.7);ctx.restore();}
      if(p.eq.tipo==='terremoto'){ctx.save();ctx.translate(238,118);ctx.scale(.62,.62);Armas.vaso(ctx);ctx.restore();}
      text(T.nombre+'   '+Math.ceil(p.eq.pasos/60)+' S',22,100,15,T.colores.letra||T.colores.borde);
      ctx.fillStyle='#3a2a44';ctx.fillRect(22,113,200,4);
      ctx.fillStyle=T.colores.letra||T.colores.borde;ctx.fillRect(22,113,200*p.eq.pasos/T.pasos,4);
      if(T.uso==='pulsar'){                                   // la comida que queda, y la que se esta cocinando
        for(let i=0;i<(T.max||T.inicial);i++){
          const hay=i<p.eq.municion,hace=T.coccion&&i===p.eq.municion;
          const paso=T.max>6?27:35;
          ctx.save();ctx.translate((paso<35?36:40)+i*paso,p.eq.tipo==='parrilla'?130:133);ctx.globalAlpha=hay?1:.22;p.eq.tipo==='bazuca'?Armas.empanada(ctx,.8):p.eq.tipo==='cobre'?Armas.lingote(ctx,.8):Armas.choripan(ctx);
          if(hace){ctx.beginPath();ctx.rect(-20,-12,40*p.eq.coccion/T.coccion,26);ctx.clip();ctx.globalAlpha=1;Armas.choripan(ctx);}      // se llena de izquierda a derecha
          ctx.restore();
        }
      }
    }
    $('equip').hidden=!(p.ofrece&&mode==='fight');if(p.ofrece)muestraOferta(p.ofrece);
    if(!p.arma&&!p.eq)text(p.magic?'RECARGA '+(p.magic/60).toFixed(1)+' S':fired?(dedo()?'SUELTA EL PUÑO':'SUELTA A'):held>6?'CARGANDO '+hero.power.toUpperCase():(dedo()?'MANTÉN PUÑO':'MANTÉN A')+' · 1,2 S',22,91,11,hero.color);
  }
  /* ---------- R12 · el esquema de GESTOS (opcional; «Botones» es el predeterminado) ----------
     Dos pulgares sin buscar botones. A la izquierda el movimiento libre de R11; a la derecha el
     clasificador de arriba. Cada intencion se traduce a las MISMAS acciones que los botones y el teclado
     (press/release con una fuente propia), asi que comparten enfriamientos, sonido, danio y animacion.
     Teclado, mano invertida, asistencia y botones siguen intactos; volver a Botones no toca la partida. */
  let esquema='botones';
  gesto={pulgar:crearPulgar(),clas:crearClasificador(),dedos:new Map(),ctx:null,sueltas:[],
    ultimoPulso:-99,cargando:false,etiqueta:'',pistaHasta:0};
  if(prefs.get('esquema')==='gestos')esquema='gestos';      // solo existe si hubo una eleccion explicita
  panel.classList.toggle('gestos',esquema==='gestos');
  const G=()=>esquema==='gestos';
  const ETIQUETAS={levanta:'↓ LEVÁNTATE',esquiva:'↓ ESQUIVA',toma:'↓ TOMA',cambia:'↓ CAMBIA',agarra:'↓ AGARRA'};
  const lienzo=$('fight');
  function etiquetar(t){
    const e=$('gestoEtiqueta');
    if(gesto.etiqueta===t)return;
    gesto.etiqueta=t;e.textContent=t;e.hidden=!t;
  }
  // Orden exclusivo al confirmar el barrido hacia abajo: levantarse, cambiar/tomar equipo, agarrar, esquivar.
  function contextoAbajo(){
    if(p.recover>0)return {k:'levanta'};
    if(Math.abs(dy)>=.5)return {k:'esquiva'};                 // esquiva EXPLICITA: eje vertical >= 0,5
    if(p.ofrece)return {k:(p.eq||p.arma)?'cambia':'toma',ofrece:p.ofrece};
    const t=p.grip?null:canGrab();
    if(t)return {k:'agarra',blanco:t};
    return {k:'esquiva'};
  }
  function sostenerCarga(desde){
    let f=origen.get('hit');if(!f)origen.set('hit',f=new Set());
    f.add('gesto');keys.add('hit');
    held=Math.max(0,Math.min(chargeTime,desde));            // se cuenta desde el apoyo original
    if(p.magic)fired=true;                                   // un contacto iniciado en recarga no lanza poder al vencer esta
    gesto.cargando=!p.magic;
  }
  function toqueAccion(){
    if(!p.eq){press('hit','gesto');release('hit','gesto');return;}
    if(Equipo.TIPOS[p.eq.tipo].uso==='mantener'){
      if(steps-gesto.ultimoPulso<12)return;                  // separacion minima de 12 pasos, sin acumular
      gesto.ultimoPulso=steps;press('hit','gesto');gesto.sueltas.push({n:'hit',en:steps+2});
    }else{press('hit','gesto');release('hit','gesto');}      // parrilla o bazuca: UN lanzamiento
  }
  function ejecutarGesto(ev){
    const k=gesto.ctx;
    if(ev.tipo==='fin-mantener'){release('hit','gesto');gesto.cargando=false;return;}
    if(ev.tipo==='fin'){if(k?.kickSostenida)release('kick','gesto');return;}
    if(ev.tipo==='indeterminado'){if(ev.pista)gesto.pistaHasta=steps+120;return;}      // pista discreta, una vez, hasta 120 pasos
    if(!k||!active())return;
    // el equipo se determina AL APOYAR: si cambio, se agoto o se perdio, hace falta una intencion nueva
    if(p.eq!==k.eq0)return;
    etiquetar('');
    if(ev.tipo==='toque'){toqueAccion();return;}
    if(ev.tipo==='mantener'){
      if(p.arma){press('hit','gesto');release('hit','gesto');}              // con arma de ocasion no hay carga: un golpe
      else if(!p.eq)sostenerCarga(ev.desde);
      else if(Equipo.TIPOS[p.eq.tipo].uso==='mantener')press('hit','gesto');   // chorro continuo hasta soltar
      else{press('hit','gesto');release('hit','gesto');}                       // un solo lanzamiento
      return;
    }
    if(ev.tipo!=='barrido')return;
    if(ev.dir==='izquierda'||ev.dir==='derecha'){
      caraGesto=ev.dir==='izquierda'?-1:1;caraGestoHasta=steps+10;   // la patada va hacia el barrido, aunque se camine al otro lado
      press('kick','gesto');
      if(!assisted)release('kick','gesto');else k.kickSostenida=true;      // con asistencia, mantener repite la patada
      return;
    }
    if(ev.dir==='arriba'){haciaArriba=true;press('dodge','gesto');release('dodge','gesto');haciaArriba=false;return;}
    const c=k.abajo;                                          // contexto fijado al apoyar, revalidado ahora
    let valido=true;
    if(c.k==='levanta')valido=p.recover>0;
    else if(c.k==='toma'||c.k==='cambia')valido=!!p.ofrece&&p.ofrece===c.ofrece;
    else if(c.k==='agarra')valido=!p.grip&&canGrab()===c.blanco;
    if(!valido)return;                                        // nunca agarra a otro ni recoge otro objeto
    if(c.k==='levanta'||c.k==='esquiva'){press('dodge','gesto');release('dodge','gesto');}
    else if(c.k==='agarra'){press('grab','gesto');release('grab','gesto');}
    else press('equip','gesto');
  }
  function gestoTick(){
    if(!G()||!active())return;
    for(const ev of gesto.clas.tick(steps))ejecutarGesto(ev);
    if(gesto.sueltas.length){
      for(const s of gesto.sueltas)if(s.en<=steps)release(s.n,'gesto');
      gesto.sueltas=gesto.sueltas.filter(s=>s.en>steps);
    }
    if(gesto.cargando&&p.magic>0){          // el especial ya salio: se consume el contacto
      release('hit','gesto');gesto.cargando=false;gesto.clas.consumir();
    }
  }
  function gestoReset(){
    for(const ev of gesto.clas.cancelar())ejecutarGesto(ev);
    gesto.pulgar.reset();gesto.dedos.clear();gesto.ctx=null;gesto.sueltas=[];gesto.cargando=false;
    etiquetar('');
  }
  lienzo.addEventListener('pointerdown',e=>{
    if(!G()||!active()||route?.stairs)return;
    if(e.pointerType==='mouse'&&e.button!==0)return;
    const b=lienzo.getBoundingClientRect(),r={left:b.left,top:b.top,right:b.right,bottom:b.bottom};
    const id=e.pointerId;
    if(!gesto.pulgar.begin(id,e.clientX,e.clientY,r,panel.classList.contains('lefty')))return;
    try{lienzo.setPointerCapture(id);}catch{gesto.pulgar.end(id);return;}
    const mov=gesto.pulgar.snapshot.move?.id===id;
    gesto.dedos.set(id,{x:e.clientX,y:e.clientY,mov});
    if(!mov){
      if(!gesto.clas.apoyar(id,e.clientX,e.clientY,steps)){gesto.pulgar.end(id);gesto.dedos.delete(id);return;}
      gesto.ctx={id,eq0:p.eq,abajo:contextoAbajo(),kickSostenida:false};
      etiquetar(ETIQUETAS[gesto.ctx.abajo.k]);
    }
    e.preventDefault();
  });
  document.addEventListener('pointermove',e=>{
    const d=gesto.dedos.get(e.pointerId);
    if(!d)return;
    if(e.pointerType!=='touch'&&!e.buttons){soltarGesto(e,true);return;}      // un final perdido de raton o lapiz
    d.x=e.clientX;d.y=e.clientY;
    if(!gesto.pulgar.move(e.pointerId,e.clientX,e.clientY)){soltarGesto(e,true);return;}   // salio del marco: se cancela esa funcion
    if(d.mov){const v=gesto.pulgar.vector;dx=v.x;dy=v.y;}
    else for(const ev of gesto.clas.mover(e.pointerId,e.clientX,e.clientY,steps))ejecutarGesto(ev);
  },true);
  function soltarGesto(e,cancelar){
    const id=e.pointerId,d=gesto.dedos.get(id);
    if(!d)return;
    gesto.dedos.delete(id);
    if(d.mov){gesto.pulgar.end(id);dx=dy=0;return;}
    const evs=cancelar?gesto.clas.cancelar(id):gesto.clas.soltar(id,e.clientX,e.clientY,steps);
    gesto.pulgar.end(id);
    etiquetar('');
    for(const ev of evs)ejecutarGesto(ev);
  }
  for(const tipo of ['pointerup','pointercancel'])document.addEventListener(tipo,e=>soltarGesto(e,tipo==='pointercancel'),true);
  document.addEventListener('lostpointercapture',e=>soltarGesto(e,true),true);
  for(const tipo of ['touchend','touchcancel'])document.addEventListener(tipo,e=>{
    if(e.touches.length===0)for(const id of [...gesto.dedos.keys()])soltarGesto({pointerId:id,clientX:0,clientY:0},true);
  },true);
  function dibujarGestos(){
    if(!G()||!gesto.dedos.size)return;
    const b=lienzo.getBoundingClientRect(),k=960/b.width;
    ctx.save();ctx.strokeStyle=ctx.fillStyle=hero.color;
    for(const [,d] of gesto.dedos){
      const x=(d.x-b.left)*k,y=(d.y-b.top)*k;
      ctx.globalAlpha=.22;ctx.lineWidth=4;
      if(d.mov){
        const o=gesto.pulgar.snapshot.move;
        if(o){const ox=(o.x-b.left)*k,oy=(o.y-b.top)*k;
          ctx.beginPath();ctx.arc(ox,oy,16,0,Math.PI*2);ctx.fill();
          ctx.beginPath();ctx.moveTo(ox,oy);ctx.lineTo(x,y);ctx.stroke();}
      }else{ctx.beginPath();ctx.arc(x,y,30,0,Math.PI*2);ctx.stroke();}
    }
    ctx.restore();
  }
  // Pausa: «Botones» o «Gestos». La preferencia se guarda SOLO tras una eleccion explicita; si falla la
  // escritura vale durante la sesion. Cambiar de esquema no toca la partida.
  function elegirEsquema(v){
    if(v!=='botones'&&v!=='gestos')return;
    esquema=v;gestoReset();clearInput();
    panel.classList.toggle('gestos',G());
    $('esqBotones').setAttribute('aria-pressed',String(!G()));
    $('esqGestos').setAttribute('aria-pressed',String(G()));
    $('gestoAyuda').hidden=!G();
    prefs.set('esquema',v);
    A.pick();
  }
  $('esqBotones').onclick=()=>elegirEsquema('botones');
  $('esqGestos').onclick=()=>elegirEsquema('gestos');
  $('esqBotones').setAttribute('aria-pressed',String(!G()));
  $('esqGestos').setAttribute('aria-pressed',String(G()));
  $('gestoAyuda').hidden=!G();
  function loop(time){
    if(!active())return;
    /* el medidor de la etapa A se alimenta aqui: es el unico sitio donde
       se sabe cuanto duro un cuadro de verdad */
    if(window.MEDIDA && last) MEDIDA.cuadro(time-last);
    debt+=Math.min(.1,(time-last)/1000);last=time;
    if(debt<dt){frame=requestAnimationFrame(loop);return;}
    let fase='simulación';
    try{
      while(debt>=dt && active()){tick();debt-=dt;}
      fase='dibujo';
      draw();
    }catch(err){falloDeBucle(fase,err);return;}
    if(time-latido>3000)deja();
    if(active())frame=requestAnimationFrame(loop);
  }
  // R08: un fallo de simulacion o de dibujo detiene el UNICO bucle, neutraliza la entrada y el audio
  // y presenta la recuperacion en el DOM, fuera del lienzo. REINTENTAR recarga desde el ultimo control.
  /* EL GESTO «ATRAS» NO SACA DE LA PELEA. La palanca vive junto al borde, y ahi mismo el iPhone y Android leen «volver»:
     un pulgar que entraba desde el canto se llevaba la pagina a la anterior —una pantalla en blanco— y al regresar
     aparecia la portada. Al pelear se deja una entrada propia en el historial: volver la gasta, y eso PAUSA. Desde la
     pausa, volver lleva a la portada; desde la portada, el gesto hace lo de siempre. */
  function guardaAtras(){try{if(!history.state?.pelea)history.pushState({pelea:1},'');}catch{}}
  addEventListener('popstate',()=>{
    if(mode==='off')return;
    if(active()){pause();guardaAtras();}
    else if(mode==='pause'){cierraSecuencia();exit();}
    else guardaAtras();                                          // resultado, escena o carga: se queda donde esta
  });
  // En el canto mismo, y en toda la pantalla, el gesto se le quita al navegador en game/pantalla.js.
  function falloDeBucle(fase,err){
    if(mode==='error'||mode==='off')return;
    cancelAnimationFrame(frame);frame=0;
    clearInput();mode='error';
    try{A.paused=true;A.level();}catch{}
    try{console.warn('18Z: fallo de '+fase,err&&err.message);}catch{}
    message('SE DETUVO EL '+(fase==='dibujo'?'DIBUJO':fase==='simulación'?'JUEGO':fase.toUpperCase()),
      'Recuperamos desde tu último control guardado.\nNo se pierde tu partida.','REINTENTAR');
  }
  $('fight').addEventListener('contextlost',e=>{e.preventDefault();if(active())falloDeBucle('contexto gráfico',e);});
  /* B139 · Una mano en las flechas y la otra en A, S y D. La espaciadora hace lo que haya a mano: leer, tomar o agarrar. J, K, I y E, las teclas de
     antes, siguen respondiendo, pero ya no se anuncian. W no se usa: con A, S y D para pegar, moverse con WASD ya no se puede. */
  const bindings={arrowup:'up',arrowdown:'down',arrowleft:'left',arrowright:'right',a:'hit',s:'kick',d:'dodge',' ':'usar',
    j:'hit',k:'kick',i:'grab',e:'usar'};
  document.addEventListener('keydown',e=>{
    if($('postal').open||mode==='off'||e.defaultPrevented)return;
    if(mode==='lectura'){                     // leer: Enter, espacio o flecha pasan UNA pagina; Escape salta (si se puede)
      if(['Enter',' ','ArrowRight','a','A','j','J'].includes(e.key)){e.preventDefault();if(!e.repeat){wakeAudio();if(e.target.id==='lecExtra'&&(e.key==='Enter'||e.key===' '))Historia.verExtra();else Historia.avanzar();}}
      else if((e.key==='e'||e.key==='E')&&!e.repeat)Historia.verExtra();
      else if(e.key==='Escape'&&!e.repeat)Historia.saltar();
      return;
    }
    if(e.key==='Escape'&&!e.repeat){
      if(active())pause();else if(mode==='pause')resume();else if(mode==='escena')cierraRelevo();else exit();
    }else if(e.key==='Enter' && !e.repeat && !report.hidden && !e.target.closest('button,input')){
      // R07: solo con una accion visible Y habilitada, y nunca durante la carga (ahi retry esta oculto)
      if(!$('retry').hidden&&!$('retry').disabled&&mode!=='loading'&&mode!=='off')$('retry').click();
    }else if(active()&&!e.ctrlKey&&!e.metaKey&&!e.altKey){      // Ctrl+L o Cmd+D son del navegador
      const key=bindings[e.key.toLowerCase()];
      if(key){if(!e.repeat)press(key==='usar'?usar():key);e.preventDefault();}
    }
  });
  // Con Cmd apretado, macOS nunca avisa que se solto la otra tecla: quedaba caminando sola.
  document.addEventListener('keyup',e=>{if(e.key==='Meta')for(const n of [...origen.keys()])release(n,'tecla');else{const k=bindings[e.key.toLowerCase()];release(k==='usar'?'grab':k,'tecla');if(k==='usar'&&active())e.preventDefault();}});
  // Lo que hace la espaciadora aqui y ahora. Leer y tomar van primero; si no hay nada, es el agarre.
  function usar(){
    if(p.ofrece)return 'equip';
    if(lugarLectura()){mirar();return '';}
    return 'grab';
  }
  function move(e){
    if(stick!==e.pointerId)return;
    const r=pad.getBoundingClientRect();
    const x=(e.clientX-r.left-r.width/2)/(.28*r.width);
    const y=(e.clientY-r.top-r.height/2)/(.28*r.height);
    const radius=Math.hypot(x,y);
    const strength=radius>.15?Math.min(1,(radius-.15)/.85)/radius:0;
    dx=x*strength;dy=y*strength;
    pad.firstElementChild.style.transform='translate('+dx*32+'px,'+dy*32+'px)';
  }
  // R06: un dueño por funcion, identificado por el puntero. La reserva se hace DESPUES de confirmar
  // la captura (si lanza, no queda nada reservado) y soltar es idempotente: cualquier final —en el
  // elemento o en el documento— llega a `finalizar`, que solo toca a SU dueño.
  function soltarPad(){stick=null;dx=dy=0;pad.firstElementChild.style.transform='';}
  function finalizar(id){
    if(stick===id)soltarPad();
    for(const [name,pid] of [...controls])if(pid===id){controls.delete(name);release(name,'p'+id);}
  }
  const soltarContactos=()=>{if(stick!=null)soltarPad();for(const [name,pid] of [...controls]){controls.delete(name);release(name,'p'+pid);}};
  pad.onpointerdown=e=>{
    if(!active()||stick!=null)return;
    try{pad.setPointerCapture(e.pointerId);}catch{return;}
    stick=e.pointerId;move(e);
  };
  pad.onpointermove=move;
  pad.onpointercancel=pad.onpointerup=pad.onlostpointercapture=e=>finalizar(e.pointerId);
  for(const tipo of ['pointerup','pointercancel','lostpointercapture'])document.addEventListener(tipo,e=>finalizar(e.pointerId),true);
  // un movimiento de raton o lapiz sin boton activo es un final perdido; el pulgar quieto NO se suelta por tiempo
  document.addEventListener('pointermove',e=>{if(e.pointerType!=='touch'&&!e.buttons)finalizar(e.pointerId);},true);
  // sin dedos en pantalla no puede haber ningun contacto: solo se mira la CUENTA, no los identificadores
  for(const tipo of ['touchend','touchcancel'])document.addEventListener(tipo,e=>{if(e.touches.length===0)soltarContactos();},true);
  window.addEventListener('pagehide',()=>{if(active())pause();else clearInput();});
  for(const name of buttons){
    const el=$(name);
    el.onpointerdown=e=>{
      if(!active())return;
      if(controls.has(name))return;
      try{el.setPointerCapture(e.pointerId);}catch{return;}
      controls.set(name,e.pointerId);press(name,'p'+e.pointerId);
    };
    el.onlostpointercapture=el.onpointercancel=el.onpointerup=e=>finalizar(e.pointerId);
    el.onclick=e=>{if(!e.detail){press(name,'clic');release(name,'clic');}};
  }
  /* EL DEDO NO ES UN PUNTO. Entre un boton y otro quedan unos 15 px que no son de nadie, y un pulgar apurado cae ahi. Un toque
     en el aire se le entrega al mando mas cercano, si esta a menos de medio boton de su borde. La palanca alcanza mas lejos,
     porque se busca sin mirar. Nunca le quita un toque a otro: solo recoge los que no eran de ninguno. */
  const ALCANCE={pad:70,hit:34,kick:34,dodge:34,grab:34};
  function masCercano(x,y){
    const k=stage.getBoundingClientRect().height/540;let mejor=null,d=1e9;
    for(const [id,m] of Object.entries(ALCANCE)){
      const el=$(id);if(el.hidden)continue;
      const r=el.getBoundingClientRect();if(!r.width)continue;
      const q=Math.hypot(x-r.left-r.width/2,y-r.top-r.height/2)-r.width/2;
      if(q<m*k&&q<d){d=q;mejor=id;}
    }
    return mejor;
  }
  panel.addEventListener('pointerdown',e=>{
    if(e.pointerType==='mouse'||!active()||G()||route?.stairs||e.target.closest('button,#pad'))return;
    const id=masCercano(e.clientX,e.clientY);
    if(id)$(id).onpointerdown(e);
  });
  // Las letras A, S, D y ESPACIO solo se muestran a quien esta usando un teclado. En el telefono, puro simbolo.
  const conTeclado=v=>panel.classList.toggle('teclado',v);
  conTeclado(!touch.matches);
  document.addEventListener('keydown',e=>{if(bindings[e.key.toLowerCase()])conTeclado(true);},true);
  document.addEventListener('pointerdown',e=>{if(e.pointerType==='touch')conTeclado(false);},true);
  $('equip').onpointerdown=e=>{if(!active())return;e.preventDefault();press('equip');};
  $('equip').onclick=e=>{if(!e.detail)press('equip');};
  alConfirmar($('pause'),pause);
  window.addEventListener('blur',pause);
  // Ultima red de game/pantalla.js: la pagina quedo ampliada y el telefono no la deja volver sola.
  window.addEventListener('pantalla-ampliada',()=>{pause();if(mode==='pause')$('stats').textContent='LA PANTALLA SE AMPLIÓ\nJunta dos dedos sobre ella para devolverla a su tamaño, y sigue.';});
  window.addEventListener("resize",()=>{if(innerHeight>innerWidth*1.02)pause();});
  document.addEventListener('visibilitychange',()=>{if(document.hidden)pause();});
  $('exit').onclick=()=>{cierraSecuencia();exit();};
  $('change').onclick=()=>{cierraSecuencia();exit(true);};
  $('omitir').onclick=()=>{if(mode==='escena')cierraRelevo();else if(secuencia!==null)finAlterno();};
  $('retry').onclick=()=>{
    if(mode==='loading'||mode==='off'||mode==='fight')return;   // R07: sin accion visible no hay que hacer
    wakeAudio();
    if(mode==='escena'){if(++relevoPag<Jefes.RELEVO.length)paginaRelevo();else cierraRelevo();return;}
    if(secuencia!==null){if(++secuencia<datosAlterno().paginas.length)paginaAlterna();else finAlterno();return;}
    if(mode==='error'){mode='off';open(hero,repite||(route?route.via:false));return;}
    if(mode==='life'&&route?.tren){
      const q=route.reintento;
      const antes=route.antes;reset();route.speed=1;route.vista=null;route.sueltas=null;
      if(q){score=q.score;kills=q.kills;p.hp=100;p.best=q.best;now=q.now;}      // perder con el conductor, por golpes o por tiempo, devuelve la salud entera
      entrarTren(q?'intro':'mc');
      if(q){p.colacion=antes||null;route.antes=antes;suelta('completo',...COMPLETO_MC);}      // el completo que dejo MC Zombie esta SIEMPRE ahi, como al salir de su pelea
      resume();return;
    }
    if(mode==='result'&&route?.final){                          // la campaña termino: otra empieza desde la calle
      if(performance.now()-route.vistoEn<600)return;           // el toque que cerro el ultimo noticiero no puede empezar otra partida
      sueltaFinal();cierraSecuencia();mode='off';open(hero,true);return;
    }
    if(mode==='life'||mode==='result'){
      if(route?.cleared&&via.sigue&&!siguiente()){cierraSecuencia();mode='off';open(hero,true);return;}      // B138: la etapa que sigue esta cerrada; otra campaña, desde la calle
      if(route?.cleared&&via.sigue){
        if(pasando||!confirmado())return;
        traspaso();      // asincrono: carga el arte de destino ANTES de dejar esta escena
        return;
      }
      else if(route)route=via.create(hero.id,mode==='life');
      reset();
    }

    resume();
  };
  // EL TRASPASO. La partida sigue siendo UNA: vidas, puntos y zombies se heredan,
  // que es lo que separa una campaña de dos demos sueltas. Y es TODO o NADA: se
  // carga el arte del destino primero; si falla, la escena actual, su guardado y
  // su boton quedan intactos (sin salto de etapa, sin duplicar, sin pantalla negra).
  async function traspaso(){
    // R08: el intento es DUEÑO de su generacion, de su heroe y de su vía de origen. Salir, cambiar de
    // heroe o abrir otra partida con la misma vía lo invalida: ni su exito ni su fallo comprometen nada.
    const run=serial,dueño=hero,previa=via;
    pasando=run;
    const vigente=()=>run===serial&&hero===dueño&&via===previa&&mode==='result';
    try{
      const sig=VIAS[via.sigue];
      const semilla=semillaDeTraspaso();
      let extra;
      try{extra=await esperar(sig.assets,run,()=>{if(vigente()){$('stats').textContent+='\nSeguimos cargando…';$('cierreNota').textContent=via===Linea2?'Encendiendo las luces de las ramadas…':'El tren viene en camino…';}});}
      catch(e){
        if(e&&e.message==='plazo')retirarVencidas(sig.assets);
        if(!vigente())return;
        message('SIN CONEXIÓN','No se pudo cargar el siguiente tramo.\nTu partida sigue guardada. Vuelve a intentarlo.','REINTENTAR');
        return;
      }
      if(!vigente())return;      // cambio de pantalla, de heroe o de partida mientras cargaba
      await Jefes.trae(via.sigue,load);if(!vigente())return;
      art.splice(4,art.length,...extra);
      via=sig;soloDe(via);
      const cierre=route?.cierre;            // el cierre que esta transicion SALDA (R08 · V5)
      route=via.create(hero.id,false,semilla);
      if(cierre)route.safe.cierre=cierre;    // el destino guarda el vinculo en la MISMA escritura
      checkpoint();   // R01: la semilla se guarda YA; cerrar en la primera pelea no la pierde
      if(cierre){
        if(route.volatile)notice('SOLO POR ESTA SESIÓN   /   NO SE PUDO GUARDAR',170);   // el recibo se queda: es el puente
        else Recibo.borrar(hero.id,cierre);
      }
      if(!route.volatile&&previa.sigue&&previa.conserva)previa.save(hero.id,null);
      A.scene(via.music);ambiente();
      panel.setAttribute('aria-label',via.aria);
      $('fight').setAttribute('aria-label',via.goal);
      try{preparaAtlas();reset();resume();}catch(err){falloDeBucle('arranque',err);}      // el destino ya quedo guardado
    }finally{if(pasando===run)pasando=false;}
  }
  $('share').onclick=()=>{
    // Solo se ofrece donde hay algo que contar (`canShare`): un cierre con victoria, el final alternativo o una derrota. Las dos ultimas, de intento.
    if(mode==='result'&&!$('share').hidden)Postal.open({stage:route?via.etapa:0,hero,score,kills,combo:p.best||0,seconds:Math.ceil(now),assist:p.usedAssist,
      win:p.hp>0&&!route?.alterno,vuelto:!!route?.vueltoOk});
  };
  if($('title').classList.contains('ready')) $('cta').disabled=false;
  return {open,prepare,adelanta,peso,recibo:h=>Recibo.pendiente(h),final:finalDe,get state(){return {sector:route?.safe.index,camera:route?.cam,lives:route?.safe.lives,locked:route?.locked,steps,assisted,attacks:p?.attacks||0,mode,wave,kills,score,height:p?.height,grabbing:!!p?.grip,recover:p?.recover,dodge:p?.dodge,dodgeCool:p?.dodgeCool,hero:hero?.id,attack:p?.kind,charge:held/60,cooldown:(p?.magic||0)/60,hp:p?.hp,x:p?.x,y:p?.y};}};
})();
