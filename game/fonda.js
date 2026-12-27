// 18Z · La Gran Fonda Gran: entrada a la etapa 4 (R05). Escenario de INTERIOR.
//
// El salón y su gente salen de dos hojas que pinta `arte/maquetas/ramadas/armar.py fonda` (B132). Mismo tipo
// de escenario que la Alameda y las Ramadas —la cámara sigue al jugador— y mismo
// contrato con `demo.js`, que no sabe cuál está jugando.
//
// Lo que ya hace: cuatro grupos de 4, 4, 3 y 3 (con reserva: nunca más de tres activos
// a la vez), un corredor libre de 70 unidades entre las mesas, un CONTROL previo a la
// grieta, un corazón que suma 30 (hasta 100), una elección de arma y el duelo con el Emperador
// hasta su relevo al 50 % (E04) y el de La Vieja Lucía (E05); reglas y dibujo en game/jefes.js.
// El cierre (E06): Lucía en cero adjudica la victoria en `demo.js` (`adjudica`) y suena la cuarta nota; la grieta
// se cierra. A la grieta solo entra El Toño, que tiene el final alternativo. Un guardado con `desenlace` es una
// campaña YA terminada cuyo final falta mirar: al mostrarlo se borra y queda en `game/finales.js`.
const Fonda=(()=>{
  const ANCHO=1400,PUERTA=750,CORREDOR=70,SUELO=86;     // 467 − 381
  // B146: 65 en total. Eran 23 y nunca más de tres a la vez: la última etapa era la más fácil del juego. Los jefes y el final no cambian.
  // Aquí los zombis salen de la fiesta: PAR es una pareja de cueca que da la vuelta y termina la vuelta mordida; por el mesón y la tarima saltan otros
  // (la x es donde caen), y algunos curados duermen en el piso desde antes.
  const {SALE}=Entradas,PAR=x=>[SALE('walk','baile',x-31,408,0,'huaso'),SALE('walk','baile',x+31,440,-30,'china')];
  const map=[
    ['puerta','Puerta de la Fonda',[['walk','walk','runner'],[...PAR(900),'heavy','walk']]],
    ['pista','Pista de baile',[['walk','heavy','runner','walk'],['runner',...PAR(2314),'walk','heavy'],[...PAR(2040),'runner','walk','heavy','walk']]],
    ['mesas','Entre las mesas',[['walk',SALE('walk','techo',3400,414),'runner','walk'],['heavy',SALE('walk','techo',3690,430),'walk','runner',SALE('walk','suelo',3960,446)],
      [SALE('runner','techo',3420,404),'heavy','walk','runner','walk','walk']]],
    ['escenario','Frente al escenario',[['heavy','runner','walk','walk','walk'],[SALE('walk','techo',4870,414),'heavy','runner',SALE('walk','techo',5290,430),'walk'],['heavy','runner','walk','heavy','walk','runner']]]
  ];
  const sectors=map.map(([id,name,group],i)=>{
    const start=i*ANCHO;
    return {id,name,start,width:ANCHO,gate:start+PUERTA,tile:i,waves:group,
      exit:map[i+1]?.[0]||'grieta',floor:[381,467],music:'fonda',
      // Mesas rompibles (E02): sitio RESERVADO, pegado a la pared del fondo. Ocupan como
      // mucho 11 de los 86 de piso, y por eso siempre queda un corredor libre de 70.
      reservas:[{id:id+':0',x:start+260,w:130,y0:381,y1:392},{id:id+':1',x:start+1000,w:130,y0:381,y1:392}]};
  });
  // B145 · una pantalla más entre puerta y puerta (game/cercos.js)
  const CERCOS=Cercos.lista([[1,1450,['walk',SALE('walk','suelo',1800,446),'runner','walk']],[2,2850,[...PAR(3280),'runner','walk']],[3,4250,['runner',SALE('walk','suelo',4520,446),'walk','heavy']]]);      // hacia la grieta no: ahí están el corazón y las armas, la pausa antes del jefe
  const GRIETA=sectors.length*ANCHO;                      // donde empieza el sector de la grieta
  sectors.push({id:'grieta',name:'La grieta',start:GRIETA,width:ANCHO,gate:GRIETA+ANCHO,tile:4,waves:[],
    exit:'clear',floor:[381,467],music:'fonda',reservas:[]});
  const last=sectors.length-1,length=GRIETA+ANCHO,limit=length-960;
  const X_GRIETA=length-300,SALIDA=X_GRIETA-10;
  const get=id=>sectors.find(s=>s.id===id)??null;
  // Espacio de piso que queda libre a lo ancho (en profundidad) en la posicion `x`.
  // Una mesa ROTA ya no ocupa nada: con `r` (la ruta) se cuenta su estado; sin ella, todas intactas.
  function corredorLibre(s,x,r){
    const ocupa=(s.reservas||[]).filter(q=>x>=q.x&&x<=q.x+q.w&&!(r&&estadoMesa(r.mesas?.[q.id])===2))
      .reduce((m,q)=>Math.max(m,q.y1-q.y0),0);
    return SUELO-ocupa;
  }
  /* ---------- E02 · mesas rompibles ----------
     36 de daño acumulado por mesa, con los MISMOS impactos del puño y la patada: a 18 pasa de
     intacta a dañada y a 36 a rota (dos puños). Es solo decorado: no bloquea, no suma bajas,
     no entra en la lista de rivales ni mantiene el bloqueo de la oleada, y no daña al publico. */
  const MESA_VIDA=36,MESA_DANADA=18;
  const estadoMesa=d=>!(d>0)?0:d>=MESA_VIDA?2:d>=MESA_DANADA?1:0;
  const IDS_MESA=sectors.flatMap(s=>(s.reservas||[]).map(q=>q.id));
  // Solo mesas conocidas, con un entero de 1 a 36: lo demas se descarta sin tirar la partida.
  const limpiarMesas=m=>{
    const out={};
    if(m&&typeof m==='object'&&!Array.isArray(m))
      for(const id of IDS_MESA){const d=m[id];if(Number.isInteger(d)&&d>=1&&d<=MESA_VIDA)out[id]=d;}
    return out;
  };
  // Los dos finales posibles y su identificador. Cualquier otra cosa se descarta sin tirar la partida.
  const limpiarDesenlace=s=>{
    if(!['victoria','alterno'].includes(s.desenlace)||(s.desenlace==='alterno')!==(s.id===ALTERNO.id)){delete s.desenlace;delete s.finId;}
    else if(typeof s.finId!=='string'||!s.finId||s.finId.length>40)s.finId='previo';
  };
  const key='18z.fonda.v1.';
  const memory=new Map();
  const integer=(x,a,b)=>Number.isInteger(x)&&x>=a&&x<=b;
  const CONSUMOS=['corazon','arma'];
  // Solo consumos conocidos y sin repetir: lo demas se descarta sin tirar la partida.
  const limpiarConsumos=c=>Array.isArray(c)?[...new Set(c.filter(x=>CONSUMOS.includes(x)))]:[];
  function fresh(id){
    return {version:1,id,index:0,hp:100,lives:3,kills:0,score:0,elapsed:0,best:0,assist:false,consumos:[],mesas:{}};
  }
  const valido=(s,id)=>s&&s.id===id&&integer(s.index,0,last)&&integer(s.hp,1,100)
    &&integer(s.lives,1,3)&&integer(s.kills,0,999)&&integer(s.score,0,99000)
    &&integer(s.best,0,200)&&typeof s.assist==='boolean'
    &&Number.isFinite(s.elapsed)&&s.elapsed>=0&&s.elapsed<86400;
  // Se persiste el ID del sector (no su posicion), y el equipo y los consumos se validan APARTE.
  function load(id){
    try{
      if(memory.has(id)){const m=memory.get(id);return m&&valido(m,id)?{...m}:null;}
      const n=JSON.parse(localStorage.getItem(key+id));
      if(!n||n.version!==1)return null;
      const index=sectors.findIndex(s=>s.id===n.sector);
      if(index<0)return null;
      const {sector,...resto}=n;
      const s={...resto,index};
      if(!valido(s,id))return null;
      s.eq=Equipo.sanear(s.eq);
      s.consumos=limpiarConsumos(s.consumos);
      s.mesas=limpiarMesas(s.mesas);
      limpiarDesenlace(s);
      return s;
    }catch{return null;}
  }
  function save(id,s){
    if(s&&!integer(s.index,0,last)){memory.delete(id);return true;}
    try{
      if(s){
        const {index,...resto}=s;
        localStorage.setItem(key+id,JSON.stringify({...resto,version:1,sector:sectors[index].id}));
      }else localStorage.removeItem(key+id);
      memory.delete(id);
      return true;
    }catch{memory.set(id,s?{...s}:null);return false;}
  }
  function create(id,resume,semilla){
    const safe=(resume&&load(id))||Object.assign(fresh(id),semilla||{});
    safe.eq=Equipo.sanear(safe.eq);                 // la carga que llega del arco, validada
    safe.consumos=limpiarConsumos(safe.consumos);
    safe.mesas=limpiarMesas(safe.mesas);
    limpiarDesenlace(safe);
    const world=sectors[Math.min(safe.index,last)].start+230;
    const cam=Math.max(0,world-390);
    return {via:'fonda',safe,mesas:{...safe.mesas},cam,x:world-cam,locked:false,wait:0,stairs:0,banner:0,
      volatile:false,chain:0,killStep:-9999,tomadas:new Set()};
  }
  // Un golpe cuerpo a cuerpo (el mismo del juego) sobre las mesas del sector a la vista. `struck`
  // es el conjunto del ataque en curso: una mesa se golpea UNA vez por ataque, nunca por cuadro.
  function golpeMesa(r,g){
    const out=[];
    for(const s of sectors)for(const q of s.reservas||[]){
      if(estadoMesa(r.mesas[q.id])===2||g.struck.has(q.id))continue;
      const c=q.x+q.w/2,d=(c-g.x)*g.face,borde=d-q.w/2;
      if(d<-q.w/2-15||borde>g.alcance||Math.abs(g.y-(q.y0+q.y1)/2)>=33)continue;
      g.struck.add(q.id);
      const antes=estadoMesa(r.mesas[q.id]);
      r.mesas[q.id]=Math.min(MESA_VIDA,(r.mesas[q.id]||0)+g.dano);
      out.push({id:q.id,x:c,antes,despues:estadoMesa(r.mesas[q.id])});
    }
    return out;
  }
  const fotografiar=r=>{r.safe.mesas=limpiarMesas(r.mesas);};   // el control se lleva el estado de las mesas
  /* ---------- E03 · el duelo depende del luchador ---------- */
  // El ID se evalua ANTES de crear ningun jefe: El Toño no pelea contra nadie, tiene un final
  // alternativo (una derrota narrativa, sin premio de victoria). Desde E04
  // los demas pelean con el Emperador.
  const ALTERNO={id:'eltono',
    paginas:['«Hijo mío, has regresado».','«Sí, maestro».','«Has perdido. El Toño se ha unido al lado oscuro».'],
    titulo:'FINAL ALTERNATIVO',cuerpo:'EL TOÑO SE HA UNIDO AL LADO OSCURO   /   SIN VICTORIA NI BONO'};
  const duelo=id=>id===ALTERNO.id?'alterno':'emperador';
  // E04: el duelo empieza cuando la camara ya llego al fondo (la arena queda quieta) y el jugador se acerca a la grieta.
  const reta=(r,id,player)=>r.safe.index>=last&&!r.duelo&&duelo(id)==='emperador'&&r.cam>=limit-1&&r.cam+player.x>=GRIETA+1000;
  function travel(r,player){
    const world=r.cam+player.x;
    const diff=world-r.cam-390;
    const move=Math.sign(diff)*Math.max(0,Math.abs(diff)-40)*(1-Math.exp(-8/60));
    r.cam=Math.min(limit,Math.max(0,r.cam+move));
    player.x=world-r.cam;
    const s=sectors[r.safe.index];
    if(Cercos.llega(CERCOS,r,world))return true;
    if(s&&s.waves.length&&world>=s.gate){r.locked=true;return true;}
    // A la grieta solo entra El Toño: para los demas el juego termina cuando cae Lucia.
    if(r.safe.index>=last&&world>=SALIDA&&!r.duelo&&duelo(r.safe.id)==='alterno')r.stairs=1;
    return false;
  }
  const visible=r=>{
    const i=sectors.findIndex(s=>r.cam+480<s.start+s.width);
    return Math.max(0,Math.min(last,i<0?last:i));
  };
  const avance=(r,player)=>Math.min(1,(r.cam+player.x)/length);
  const wave=(r,n,side,steps,facil)=>Entradas.oleada(Cercos.olas(r,sectors[r.safe.index])[n-1]||[],r.safe.index,side,steps,facil);
  // Las mismas reglas de la Alameda y las Ramadas. Con los jefes no hay ninguna: `demo.js` vuelve a los tres de siempre.
  const TOPE=[4,4,5,5],MANOS=[2,2,3,3],RITMO=[1.2,1.3,1.4,1.4],MESON=306;      // 306: el alto del mesón y el de la tarima
  const tope=r=>TOPE[r.safe.index]||3,manos=r=>MANOS[r.safe.index]||1,ritmo=r=>RITMO[r.safe.index]||1,firmes=r=>r.safe.index<last,abalanza=firmes;
  const salidas=Entradas.salidas(sectors,CERCOS),tendidos=r=>Entradas.tendidos(salidas,r);
  function pista(r,tactil){
    if(r.stairs)return 'LA GRIETA   /   ALGUIEN TE LLAMA';
    const c=r.safe.consumos||[];
    if(r.duelo?.fase==='hecho')return 'SUENA LA CUARTA NOTA';
    if(r.safe.index>=last){
      if(!c.includes('corazon')||!c.includes('arma'))return 'TOMA EL CORAZÓN Y ELIGE UN ARMA   /   LUEGO, A LA GRIETA  ▸';
      return 'AL FONDO, LA GRIETA  ▸';
    }
    return tactil?'PALANCA   /   AVANZA A LA DERECHA  ▸':'AVANZA CON LA FLECHA DERECHA  ▸';
  }
  function aviso(r){
    const next=sectors[r.safe.index];
    if(next&&next.id==='grieta')return ['PISTA DESPEJADA   /   CONTROL GUARDADO   /   LA GRIETA  ▸',170];
    return next?['PASO LIBRE   /   '+next.name.toUpperCase()+'  ▸',110]:['LA GRIETA  ▸',110];
  }
  // Recogidas de la grieta: un corazon (+30) y una ELECCION entre tres armas. Lo consumido
  // se marca en el control y no vuelve: ni el corazon ni la eleccion se pueden cobrar dos veces.
  function recogidas(r){
    if(r.fin)return [];                               // terminado el juego no queda nada que tomar
    const c=r.safe.consumos||[],g=sectors[last].start,L=[];
    if(!c.includes('corazon'))L.push({id:'corazon',tipo:'corazon',x:g+380,y:425,consume:'corazon'});
    if(!c.includes('arma'))for(const [t,dx,y] of [['terremoto',560,405],['parrilla',720,445],['bazuca',880,425]])
      L.push({id:'arma-'+t,tipo:t,x:g+dx,y,elige:true,consume:'arma'});
    // E04: el corazon del relevo NO escribe el control: si se recarga, se vuelve al control previo entero.
    // B146: camino a la grieta también hay con qué defenderse. No se guardan: al retomar un control vuelven, como en las Ramadas.
    if(r.safe.index<last)L.push(...SALON);
    if(r.duelo?.jefe==='lucia')return r.tomadas?.has('corazon-relevo')?[]:[{id:'corazon-relevo',tipo:'corazon',x:g+800,y:425}];
    return L.filter(it=>!r.tomadas?.has(it.id));
  }
  const SALON=[['pista','terremoto',1700,445],['barra','parrilla',3180,405],['tarima','bazuca',4600,425]].map(([id,tipo,x,y])=>({id:'salon-'+id,tipo,x,y}));
  function consumir(r,it){
    r.safe.consumos=limpiarConsumos([...(r.safe.consumos||[]),it.consume]);
  }
  /* ---------- el salón pintado (B132) ----------
     Dos hojas que pinta `arte/maquetas/ramadas/armar.py fonda`: art[4] es el salón (muro, piso, barra, escenario, mesas) y art[5], la gente por cuadros.
     Tablas: [x, y, ancho, alto] en la hoja; borde izquierdo y altura sobre su apoyo, en unidades; y px por unidad. */
  /*piezas*/const PIEZAS={"muro":[10,0,1249,512,0.0,394.0,1.3],"puerta":[1270,0,429,477,-134.0,292.0,1.6],"barra":[0,514,691,446,-216.0,276.2,1.6],"escenario":[693,514,805,420,-61.6,259.5,1.6],"suelo":[10,962,1249,206,0.0,0.0,1.3],"cartel":[1500,514,454,168,-141.9,107.4,1.6],"farol0":[1701,0,136,143,-45.3,4.0,1.5],"farol1":[1500,684,136,143,-45.3,4.0,1.5],"farol2":[1839,0,136,143,-45.3,4.0,1.5],"farol3":[1701,145,136,143,-45.3,4.0,1.5],"mesa0":[1638,684,243,138,-75.8,80.1,1.6],"mesa1":[1701,290,242,132,-75.8,76.4,1.6],"fardo":[1500,829,178,108,-55.8,65.6,1.6],"mesa2":[1701,424,250,77,-78.9,45.8,1.6],"charco":[1680,829,311,77,-155.0,38.0,1.0],"guirnalda":[1280,962,513,61,0.0,-3.0,1.6],"foco":[1956,514,58,58,-14.5,14.5,2.0]};/*fin*/
  /*gente*/const GENTE={"huaso0.5":[0,0,113,242,-29.4,131.2,1.8],"huaso1.5":[115,0,113,242,-29.4,131.2,1.8],"china0.2":[230,0,112,241,-33.3,131.2,1.8],"china1.2":[344,0,112,241,-33.3,131.2,1.8],"huaso0.0":[458,0,124,239,-29.4,128.9,1.8],"huaso1.0":[584,0,124,239,-29.4,128.9,1.8],"china0.3":[710,0,115,238,-31.6,128.9,1.8],"china1.3":[827,0,115,238,-31.6,128.9,1.8],"huaso0.4":[944,0,115,235,-29.4,127.3,1.8],"huaso1.4":[1061,0,115,235,-29.4,127.3,1.8],"china0.1":[1178,0,114,234,-33.3,127.3,1.8],"china1.1":[1294,0,114,234,-33.3,127.3,1.8],"huaso0.1":[1410,0,121,230,-27.7,124.5,1.8],"huaso1.1":[1533,0,121,230,-27.7,124.5,1.8],"china0.4":[1656,0,125,230,-32.2,124.5,1.8],"china1.4":[1783,0,125,230,-32.2,124.5,1.8],"pandero.2":[1910,0,100,222,-27.7,119.5,1.8],"guitarra.2":[0,244,124,222,-38.3,120.0,1.8],"guitarra.3":[126,244,124,222,-38.3,120.0,1.8],"huaso0.2":[252,244,107,221,-28.3,119.5,1.8],"huaso1.2":[361,244,107,221,-28.3,119.5,1.8],"guitarra.0":[470,244,124,221,-38.3,119.5,1.8],"guitarra.1":[596,244,124,221,-38.3,119.5,1.8],"acordeon.0":[722,244,100,221,-24.9,119.5,1.8],"acordeon.1":[824,244,105,221,-26.1,119.5,1.8],"acordeon.2":[931,244,111,221,-26.6,119.5,1.8],"acordeon.4":[1044,244,124,221,-27.7,119.5,1.8],"huaso0.3":[1170,244,115,220,-29.9,118.4,1.8],"huaso1.3":[1287,244,115,220,-29.9,118.4,1.8],"pandero.0":[1404,244,105,220,-28.3,119.5,1.8],"pandero.1":[1511,244,104,220,-28.3,118.9,1.8],"acordeon.3":[1617,244,117,220,-27.2,118.9,1.8],"china0.0":[1736,244,115,218,-31.6,117.8,1.8],"china1.0":[1853,244,115,218,-31.6,117.8,1.8],"china0.5":[0,468,125,217,-32.2,117.3,1.8],"china1.5":[127,468,125,217,-32.2,117.3,1.8]};/*fin*/
  const {pinta,franja}=Ramadas,BASE=386;
  const PUESTOS=[['puerta',210],['fardo',560],['fardo',1240,1],['fardo',1580],['cartel',2160],['fardo',2640,1],['barra',sectors[2].start+700],['fardo',sectors[3].start+190],['fardo',GRIETA+210,1]];
  const FAROLES=[0,1,2,0,3,1,0,2];
  const alea=n=>{const x=Math.sin(n*127.1)*43758.5453;return x-Math.floor(x);};
  /* ---------- E01 · la banda y las parejas, al compas del RELOJ MUSICAL ----------
     El tema `fonda` es un 6/8 de 1,5 s por compas (partitura.py: «fonda»: 1.5) y 16 compases:
     un bucle de 24 s. La corchea dura 0,25 s; los acentos caen en las corcheas 0 y 3; y el
     motivo re, la, fa, mi suena en los compases 0, 4, 8 y 12, en las corcheas 0, 1, 3 y 5.
     Todo lo que baila sale de UN numero, `r.tema` (segundos dentro del bucle): demo.js lo
     toma del reloj del audio si suena y de pasos fijos si no, y la pausa lo conserva porque
     la musica no se detiene —solo baja— y los pasos no avanzan. */
  const COMPAS=1.5,CORCHEA=.25,BUCLE=24,MOTIVO=[0,1,3,5],MIEMBROS=['pandero','guitarra','acordeon'];
  const ESCENARIO_X=sectors[3].start+640,BASE_ESCENARIO=308;
  const PAREJAS=[310,654,900,1894,2040,2314,3280,3454,3700,4694,4840,5274];      // B146: las que dan la vuelta (PAR) quedaron con el piso libre delante
  function pulso(t){
    t=Number.isFinite(t)?((t%BUCLE)+BUCLE)%BUCLE:0;
    const compas=Math.floor(t/COMPAS),b=(t%COMPAS)/CORCHEA,corchea=Math.min(5,Math.floor(b));
    let motivo=-1;
    if(compas%4===0)for(let j=0;j<4;j++)if(b>=MOTIVO[j])motivo=j;
    return {t,compas,corchea,frac:b-corchea,fase:(t%COMPAS)/COMPAS,
      acento:corchea===0||corchea===3,fuerte:corchea===0,motivo};
  }
  // Tres músicos sobre la tarima. Cada cuadro sale del pulso: el pandero golpea en los acentos, la guitarra rasguea abajo y arriba en cada
  // corchea y el fuelle se abre y se cierra una vez por compás. Quietos, cada uno queda en una pose que deja ver su instrumento.
  function banda(ctx,gente,ex,p,quieto){
    const sube=quieto?0:p.acento?1-p.frac:0,rasga=quieto?1:p.corchea%2?1-p.frac:p.frac,abre=quieto?.5:.5+.5*Math.sin(p.fase*Math.PI*2),y=BASE_ESCENARIO;
    ctx.fillStyle='#1206147a';for(const x of [90,190,290]){ctx.beginPath();ctx.ellipse(ex+x,y+1,34,5,0,0,Math.PI*2);ctx.fill();}
    pinta(ctx,gente,'pandero.'+Math.round(sube*2),ex+90,y+sube*1.5,1,0,GENTE);
    pinta(ctx,gente,'guitarra.'+Math.round(rasga*3),ex+190,y,1,0,GENTE);
    pinta(ctx,gente,'acordeon.'+Math.round(abre*4),ex+290,y,1,0,GENTE);
  }
  // Las cuatro luces del motivo (re, la, fa, mi): cada una se enciende en su corchea.
  function luces(ctx,hoja,ex,p){
    for(let j=0;j<4;j++){ctx.globalAlpha=p.motivo===j?1:.28;pinta(ctx,hoja,'foco',ex+130+j*40,184,p.motivo===j?1.7:1);}
    ctx.globalAlpha=1;
  }
  // Una pareja de cueca, frente a frente. El pañuelo nunca baja.
  // `vuelta`: pasos desde que cada uno empezó su última vuelta, o null si sigue bailando.
  function pareja(ctx,gente,x,k,p,quieto,vuelta=[null,null]){
    if(vuelta.some(t=>t!=null)){                                   // gira en su sitio hasta quedar de canto; de ahí en adelante lo dibuja `demo.js`
      const c=k%2;[['huaso'+c+'.1',-31,0],['china'+(1-c)+'.3',31,1]].forEach(([n,dx,inv],i)=>{
        const t=vuelta[i],f=t==null?1:quieto||t>=Entradas.GIRA?0:Entradas.gira(t);if(!f)return;
        ctx.save();ctx.translate(x+dx,375);ctx.scale(f,1);pinta(ctx,gente,n,0,0,1,inv,GENTE);ctx.restore();});
      return;
    }
    const n=quieto?1:Math.floor(((p.fase+k*.29)%1)*6),salto=quieto||!p.acento?0:-2.5*(1-p.frac),va=quieto?0:Math.sin(p.fase*Math.PI*2+k)*7,c=k%2;
    ctx.fillStyle='#12061466';ctx.beginPath();ctx.ellipse(x,374,62,5,0,0,Math.PI*2);ctx.fill();      // sin pisar el piso de combate (y>=381)
    pinta(ctx,gente,'china'+(1-c)+'.'+(n+2)%6,x+31+va*.5,375+salto,1,1,GENTE);
    pinta(ctx,gente,'huaso'+c+'.'+n,x-31-va*.5,375+salto,1,0,GENTE);
  }
  // Pasos desde que quien baila en `x` empezó su última vuelta; null si sigue bailando. Quien ya se fue a pelear no vuelve a la pista.
  const deBaile=salidas.filter(q=>q.de==='baile');
  function salioEn(r,x){
    const q=deBaile.find(q=>q.x===x);if(!q)return null;
    if(r.safe.index>q.i||r.hechos?.has(q.cerco))return 99;
    const t=r.salio?.[q.clave];return t==null?null:r.paso-t;
  }
  function back(ctx,r,art=[]){
    const cam=r.cam,quieto=!!r.reducido,p=pulso(quieto?0:(typeof r.tema==='number'?r.tema:0)),hoja=art[4],gente=art[5];
    const cerca=(x,m)=>x>-m&&x<960+m;
    ctx.save();
    ctx.fillStyle='#3a1d24';ctx.fillRect(0,0,960,540);
    franja(ctx,hoja,'muro',cam,394,960,PIEZAS);
    franja(ctx,hoja,'suelo',cam,381,960,PIEZAS);
    for(let k=0;k<30;k++){const sx=k*240-cam;if(cerca(sx,220))pinta(ctx,hoja,'charco',sx,408,1.2,0,PIEZAS);}      // la luz de cada poste cae en las tablas
    for(let k=0;k<34;k++){                                                   // faroles de papel, colgados de la viga; pasan por detrás de los letreros
      const sx=k*236+90-cam*1.08;if(!cerca(sx,60))continue;
      const y=54+alea(k)*34;ctx.strokeStyle='#0d0a18';ctx.lineWidth=1.6;ctx.beginPath();ctx.moveTo(sx,0);ctx.lineTo(sx,y);ctx.stroke();
      pinta(ctx,hoja,'farol'+FAROLES[k%8],sx,y,1,0,PIEZAS);
    }
    for(const [n,wx,inv] of PUESTOS){
      const sx=wx-cam;if(!cerca(sx,260))continue;
      if(n!=='cartel'&&n!=='puerta'){ctx.fillStyle='#12061480';ctx.beginPath();ctx.ellipse(sx,BASE+1,PIEZAS[n]?PIEZAS[n][2]/PIEZAS[n][6]*.47:0,6,0,0,Math.PI*2);ctx.fill();}
      pinta(ctx,hoja,n,sx,n==='cartel'?250:BASE,1,inv,PIEZAS);
    }
    const ex=ESCENARIO_X-cam;                                                // el escenario de la banda, frente al cual se pelea en el cuarto sector
    if(ex>-460&&ex<1030){pinta(ctx,hoja,'escenario',ex,BASE,1,0,PIEZAS);luces(ctx,hoja,ex,p);banda(ctx,gente,ex,p,quieto);}
    // las parejas bailan DETRAS de las mesas: se dibujan antes y el mobiliario las tapa en parte
    PAREJAS.forEach((wx,k)=>{const sx=wx-cam;if(cerca(sx,110))pareja(ctx,gente,sx,k,p,quieto,[-31,31].map(d=>salioEn(r,wx+d)));});
    // las mesas RESERVADAS (E02), pegadas al fondo y fuera del corredor
    for(const s of sectors)for(const q of s.reservas||[]){
      const sx=q.x+q.w/2-cam;if(!cerca(sx,110))continue;
      ctx.fillStyle='#12061480';ctx.beginPath();ctx.ellipse(sx,BASE+1,76,5,0,0,Math.PI*2);ctx.fill();
      pinta(ctx,hoja,'mesa'+estadoMesa(r.mesas?.[q.id]),sx,BASE+1,1,0,PIEZAS);
    }
    franja(ctx,hoja,'guirnalda',cam*1.05,2,320,PIEZAS);
    // la grieta: una rotura brillante que atraviesa el piso al final. Al sonar la cuarta nota se cierra.
    const gx=X_GRIETA-cam,abre=!r.fin?1:quieto?+(r.fin.t<24):Math.max(0,1-Math.max(0,r.fin.t-24)/70);
    if(gx>-120&&gx<1080&&abre>0){
      ctx.fillStyle='#050308';ctx.beginPath();ctx.moveTo(gx-10*abre,381);
      for(let i=0;i<=10;i++)ctx.lineTo(gx+((i%2?22:-22)+Math.sin(i)*8)*abre,381+i*16);
      for(let i=10;i>=0;i--)ctx.lineTo(gx+((i%2?34:6)+Math.sin(i)*8)*abre,381+i*16);
      ctx.closePath();ctx.fill();
      ctx.strokeStyle='#ff8a3a';ctx.lineWidth=3;ctx.stroke();
    }
    if(r.stairs>75){
      ctx.globalAlpha=Math.min(1,(r.stairs-75)/21);
      const g=ctx.createLinearGradient(0,0,0,540);g.addColorStop(0,'#050308');g.addColorStop(1,'#2a0c08');ctx.fillStyle=g;ctx.fillRect(0,0,960,540);
      ctx.fillStyle='#ff8a3a';ctx.font='24px Bungee, sans-serif';ctx.textAlign='center';
      ctx.fillText('EL LADO OSCURO',480,270);ctx.globalAlpha=1;
    }
    const sombra=ctx.createLinearGradient(0,0,0,540);
    sombra.addColorStop(0,'#0d072266');sombra.addColorStop(.42,'#12072718');sombra.addColorStop(.7,'#12072722');sombra.addColorStop(1,'#1508267a');
    ctx.fillStyle=sombra;ctx.fillRect(0,0,960,540);
    ctx.restore();
  }
  // Delante: solo serpentinas en los BORDES. La zona de combate (centro) queda libre.
  function front(ctx,r){
    ctx.save();
    for(let k=0;k<22;k++){
      const side=k%2?1:-1,wx=k*191+40,sx=((wx-r.cam*1.1)%1200+1200)%1200-120;
      const x=side<0?(sx%64)+4:956-((sx%64)+4)-10;
      const y=392+((k*53)%140);
      ctx.fillStyle=['#fff6db','#cf2446','#ffcf61','#2a4fb0'][k%4];
      ctx.save();ctx.translate(x,y);ctx.rotate(alea(k+9)*3);ctx.fillRect(-6,-2,12,4);ctx.restore();
    }
    ctx.restore();
  }
  return {id:'fonda',etapa:4,puestos:PUESTOS,piezas:PIEZAS,gente:GENTE,interior:true,corredor:CORREDOR,corredorLibre,
    sectors,get,length,load,save,create,travel,visible,avance,wave,cercos:CERCOS,tope,manos,ritmo,firmes,abalanza,tendidos,techo:()=>MESON,pista,aviso,recogidas,consumir,back,front,
    assets:['fonda-01','fonda-gente','carril-01'],music:'fonda',title:'GRAN FONDA',aria:'La Gran Fonda Gran',
    goal:'Despeja la pista hasta la grieta',
    golpeMesa,fotografiar,estadoMesa,MESA_VIDA,mesasIds:IDS_MESA,
    duelo,reta,alterno:ALTERNO,
    pulso,banda:{x:ESCENARIO_X,base:BASE_ESCENARIO,miembros:MIEMBROS,parejas:PAREJAS,compas:COMPAS,corchea:CORCHEA,bucle:BUCLE,motivo:MOTIVO},
    salida:{x:660,y:392},
    // `bono` es del parte de llegar a un arco. Aqui no hay arco: la victoria se gana en el duelo y la paga `adjudica`.
    sigue:null,bono:false,conserva:true,premio:hp=>1000+5*hp,
    senal:{grieta:{tipo:'corte',texto:'MEDIANOCHE   /   LA BANDA SE CORTA EN LA TERCERA NOTA'}},
    final:['¡SANTIAGO RESISTE!','LA GRAN FONDA GRAN SIGUE ABIERTA','JUGAR DE NUEVO']};
})();
