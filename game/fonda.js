// 18Z · La Gran Fonda Gran: entrada a la etapa 4 (R05). Escenario de INTERIOR.
//
// ASPECTO PROVISIONAL (sin arte final): todo se dibuja con módulos locales. Mismo tipo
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
  const map=[
    ['puerta','Puerta de la Fonda',[['walk','walk','runner','walk']]],
    ['pista','Pista de baile',[['walk','heavy','walk','runner']]],
    ['mesas','Entre las mesas',[['heavy','runner','walk']]],
    ['escenario','Frente al escenario',[['heavy','runner','heavy']]]
  ];
  const sectors=map.map(([id,name,group],i)=>{
    const start=i*ANCHO;
    return {id,name,start,width:ANCHO,gate:start+PUERTA,tile:i,waves:group,
      exit:map[i+1]?.[0]||'grieta',floor:[381,467],music:'fonda',
      // Mesas rompibles (E02): sitio RESERVADO, pegado a la pared del fondo. Ocupan como
      // mucho 11 de los 86 de piso, y por eso siempre queda un corredor libre de 70.
      reservas:[{id:id+':0',x:start+260,w:130,y0:381,y1:392},{id:id+':1',x:start+1000,w:130,y0:381,y1:392}]};
  });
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
  // Grupos de 4: el cuarto espera en RESERVA hasta que haya sitio (maximo tres activos).
  function wave(r,n,side,steps){
    const group=sectors[r.safe.index].waves[n-1]||[];
    return group.map((role,i)=>({role,edge:i%2&&r.safe.index?-side:side,
      at:steps+[0,36,94,135][i],y:[408,450,390,429][i]}));
  }
  function pista(r,tactil){
    if(r.stairs)return 'LA GRIETA   /   ALGUIEN TE LLAMA';
    const c=r.safe.consumos||[];
    if(r.duelo?.fase==='hecho')return 'SUENA LA CUARTA NOTA';
    if(r.safe.index>=last){
      if(!c.includes('corazon')||!c.includes('arma'))return 'TOMA EL CORAZÓN Y ELIGE UN ARMA   /   LUEGO, A LA GRIETA  ▸';
      return 'AL FONDO, LA GRIETA  ▸';
    }
    return tactil?'PALANCA   /   AVANZA A LA DERECHA  ▸':'AVANZA CON D O FLECHA DERECHA  ▸';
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
    if(r.duelo?.jefe==='lucia')return r.tomadas?.has('corazon-relevo')?[]:[{id:'corazon-relevo',tipo:'corazon',x:g+800,y:425}];
    return L.filter(it=>!r.tomadas?.has(it.id));
  }
  function consumir(r,it){
    r.safe.consumos=limpiarConsumos([...(r.safe.consumos||[]),it.consume]);
  }
  /* ---------- aspecto provisional: un salon de fiesta ---------- */
  function luz(ctx,x,y,w,h,a,b){
    const g=ctx.createLinearGradient(0,y,0,y+h);g.addColorStop(0,a);g.addColorStop(1,b);
    ctx.fillStyle=g;ctx.fillRect(x,y,w,h);
  }
  const alea=n=>{const x=Math.sin(n*127.1)*43758.5453;return x-Math.floor(x);};
  function farol(ctx,x,y,col){
    ctx.strokeStyle='#0d0a18';ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(x,0);ctx.lineTo(x,y);ctx.stroke();
    ctx.fillStyle=col;ctx.beginPath();ctx.ellipse(x,y+10,11,14,0,0,Math.PI*2);ctx.fill();
    ctx.globalAlpha=.16;ctx.beginPath();ctx.arc(x,y+10,38,0,Math.PI*2);ctx.fill();ctx.globalAlpha=1;
  }
  function mesa(ctx,x,y,w,est=0){
    if(est===2){mesaRota(ctx,x,y,w);return;}
    ctx.fillStyle='#1d1022';ctx.fillRect(x,y+34,w,8);
    ctx.fillStyle='#7a4a2a';ctx.fillRect(x-6,y+14,w+12,20);
    ctx.fillStyle='#a8683a';ctx.fillRect(x-6,y+14,w+12,5);
    ctx.fillStyle='#fff6db';ctx.fillRect(x+10,y+8,w*.4,8);ctx.fillStyle='#cf2446';ctx.fillRect(x+w*.55,y+6,12,10);
    ctx.fillStyle='#2a1a20';ctx.fillRect(x+6,y+42,6,14);ctx.fillRect(x+w-12,y+42,6,14);
    if(est===1){                                   // dañada: grieta en el tablero, mantel caido y una pata corrida
      ctx.strokeStyle='#1a0d08';ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(x+w*.45,y+14);ctx.lineTo(x+w*.5,y+22);
      ctx.lineTo(x+w*.42,y+28);ctx.lineTo(x+w*.5,y+34);ctx.stroke();
      ctx.fillStyle='#cf2446';ctx.fillRect(x+w*.55,y+14,12,16);
      ctx.fillStyle='#d9c9a0';ctx.fillRect(x+w*.12,y+8,12,3);
    }
  }
  // Rota: el tablero partido en dos tablones en el suelo, y las astillas quietas (cosmeticas).
  function mesaRota(ctx,x,y,w){
    ctx.fillStyle='#1d1022';ctx.fillRect(x,y+36,w,6);
    ctx.fillStyle='#7a4a2a';
    ctx.save();ctx.translate(x+w*.28,y+30);ctx.rotate(-.22);ctx.fillRect(-w*.26,0,w*.5,12);ctx.restore();
    ctx.save();ctx.translate(x+w*.74,y+32);ctx.rotate(.3);ctx.fillRect(-w*.24,0,w*.46,12);ctx.restore();
    ctx.fillStyle='#a8683a';for(let k=0;k<7;k++)ctx.fillRect(x+6+k*(w-14)/6,y+38+(k%3)*2,6,3);
    ctx.fillStyle='#2a1a20';ctx.fillRect(x+w*.4,y+30,5,10);ctx.fillRect(x+w*.58,y+36,10,4);
  }
  /* ---------- E01 · la banda y las parejas, al compas del RELOJ MUSICAL ----------
     El tema `fonda` es un 6/8 de 1,5 s por compas (partitura.py: «fonda»: 1.5) y 16 compases:
     un bucle de 24 s. La corchea dura 0,25 s; los acentos caen en las corcheas 0 y 3; y el
     motivo re, la, fa, mi suena en los compases 0, 4, 8 y 12, en las corcheas 0, 1, 3 y 5.
     Todo lo que baila sale de UN numero, `r.tema` (segundos dentro del bucle): demo.js lo
     toma del reloj del audio si suena y de pasos fijos si no, y la pausa lo conserva porque
     la musica no se detiene —solo baja— y los pasos no avanzan. */
  const COMPAS=1.5,CORCHEA=.25,BUCLE=24,MOTIVO=[0,1,3,5],MIEMBROS=['pandero','guitarra','acordeon'];
  const ESCENARIO_X=sectors[3].start+640,BASE_ESCENARIO=308;
  const PAREJAS=sectors.slice(0,4).flatMap((s,i)=>[310,640,1060].map((d,j)=>s.start+d+((i*3+j)%2)*14));
  function pulso(t){
    t=Number.isFinite(t)?((t%BUCLE)+BUCLE)%BUCLE:0;
    const compas=Math.floor(t/COMPAS),b=(t%COMPAS)/CORCHEA,corchea=Math.min(5,Math.floor(b));
    let motivo=-1;
    if(compas%4===0)for(let j=0;j<4;j++)if(b>=MOTIVO[j])motivo=j;
    return {t,compas,corchea,frac:b-corchea,fase:(t%COMPAS)/COMPAS,
      acento:corchea===0||corchea===3,fuerte:corchea===0,motivo};
  }
  const NEGRO='#07040c';
  function silueta(ctx,x,y,col){            // cabeza y torso a contraluz, con el filo de la luz
    ctx.fillStyle=NEGRO;ctx.beginPath();ctx.arc(x,y-46,13,0,Math.PI*2);ctx.fill();
    ctx.fillRect(x-17,y-32,34,48);ctx.fillRect(x-14,y+16,10,26);ctx.fillRect(x+4,y+16,10,26);
    ctx.strokeStyle=col;ctx.lineWidth=2;ctx.beginPath();ctx.arc(x,y-46,13,Math.PI*1.1,Math.PI*1.9);ctx.stroke();
  }
  function banda(ctx,ex,p,quieto){
    const y=BASE_ESCENARIO-52;
    const sube=quieto?0:(p.acento?1-p.frac:0);     // el golpe de cada acento, que se apaga en la corchea
    // pandero: brazo arriba y abajo, y los cascabeles destellan en el acento
    let x=ex+90;silueta(ctx,x,y,'#ffcf61');
    const cy=y-4-sube*12;
    ctx.fillStyle='#d9a45a';ctx.beginPath();ctx.arc(x+26,cy,15,0,Math.PI*2);ctx.fill();
    ctx.strokeStyle='#cf2446';ctx.lineWidth=3;ctx.stroke();
    ctx.fillStyle=NEGRO;ctx.beginPath();ctx.arc(x+26,cy,8,0,Math.PI*2);ctx.fill();
    ctx.fillStyle=sube>.3?'#fff6db':'#8f6a3a';
    for(let k=0;k<6;k++){const a=k*Math.PI/3;ctx.fillRect(x+26+Math.cos(a)*15-1.5,cy+Math.sin(a)*15-1.5,3,3);}
    // guitarra: cuerpo de madera y mano que rasguea abajo/arriba en cada corchea
    x=ex+190;silueta(ctx,x,y,'#ffcf61');
    ctx.fillStyle='#b8743a';ctx.beginPath();ctx.ellipse(x+4,y+4,18,14,-.35,0,Math.PI*2);ctx.fill();
    ctx.beginPath();ctx.ellipse(x-10,y-4,11,9,-.35,0,Math.PI*2);ctx.fill();
    ctx.fillStyle=NEGRO;ctx.beginPath();ctx.arc(x+4,y+4,5,0,Math.PI*2);ctx.fill();
    ctx.strokeStyle='#5a361e';ctx.lineWidth=5;ctx.beginPath();ctx.moveTo(x-16,y-8);ctx.lineTo(x-46,y-30);ctx.stroke();
    const rasga=quieto?0:(p.corchea%2?-1:1)*(1-p.frac);
    ctx.strokeStyle=NEGRO;ctx.lineWidth=6;ctx.beginPath();ctx.moveTo(x+14,y-22);ctx.lineTo(x+22,y+4+rasga*9);ctx.stroke();
    // acordeon: el fuelle se abre y se cierra una vez por compas
    x=ex+290;silueta(ctx,x,y,'#ffcf61');
    const abre=quieto?.5:.5+.5*Math.sin(p.fase*Math.PI*2);
    const w=18+abre*22;
    ctx.fillStyle='#cf2446';ctx.fillRect(x-30-w/2,y-12,16,34);ctx.fillRect(x+14+w/2,y-12,16,34);
    ctx.fillStyle='#fff6db';for(let k=0;k<5;k++)ctx.fillRect(x-28-w/2,y-8+k*6,6,3);
    ctx.fillStyle='#e8d3a0';
    for(let k=0;k<4;k++){const fx=x-14-w/2+k*(28+w)/4;ctx.fillRect(fx,y-10+(k%2)*2,3+0,30-(k%2)*4);}
    // las cuatro luces del motivo (re, la, fa, mi): se encienden en su corchea, una por nota
    for(let j=0;j<4;j++){
      ctx.fillStyle=p.motivo===j?'#ffcf61':'#6a4658';
      ctx.beginPath();ctx.arc(ex+130+j*40,186,6,0,Math.PI*2);ctx.fill();
      if(p.motivo===j){ctx.globalAlpha=.25;ctx.beginPath();ctx.arc(ex+130+j*40,186,15,0,Math.PI*2);ctx.fill();ctx.globalAlpha=1;}
    }
  }
  function pareja(ctx,x,k,p,quieto){
    const bal=quieto?0:Math.sin(p.fase*Math.PI*2+k)*6,hop=quieto||!p.acento?0:-3*(1-p.frac);
    const y=378+hop,c1=['#cf2446','#2a4fb0','#8bd34a','#ffcf61'][k%4],c2=['#fff6db','#ffd9a8','#e8d3a0'][k%3];
    ctx.fillStyle='#00000040';ctx.beginPath();ctx.ellipse(x,373,32,4,0,0,Math.PI*2);ctx.fill();   // sin pisar el piso de combate (y>=381)
    for(const [dx,col,falda] of [[-15+bal*.5,c1,0],[15-bal*.5,c2,1]]){
      const cx=x+dx;
      ctx.fillStyle='#2a1a20';ctx.fillRect(cx-6,y-14,5,14);ctx.fillRect(cx+1,y-14,5,14);
      ctx.fillStyle=col;
      if(falda){ctx.beginPath();ctx.moveTo(cx-6,y-40);ctx.lineTo(cx+6,y-40);ctx.lineTo(cx+12+bal,y-12);ctx.lineTo(cx-12+bal,y-12);ctx.fill();}
      else ctx.fillRect(cx-7,y-42,14,30);
      ctx.fillStyle='#e0a878';ctx.beginPath();ctx.arc(cx,y-50,7,0,Math.PI*2);ctx.fill();
      ctx.fillStyle=falda?'#2a1a20':'#8f4a2a';ctx.fillRect(cx-7,y-58,14,5);
    }
    // el panuelo: el gesto de la cueca, siempre arriba y a la vista
    const ang=quieto?-.6:Math.sin(p.fase*Math.PI*4+k)*.7;
    ctx.save();ctx.translate(x+22,y-46);ctx.rotate(ang);ctx.fillStyle='#fff6db';ctx.fillRect(-1,-14,10,10);ctx.restore();
  }
  function back(ctx,r){
    const cam=r.cam,quieto=!!r.reducido,p=pulso(quieto?0:(typeof r.tema==='number'?r.tema:0));
    ctx.save();
    luz(ctx,0,0,960,394,'#2a1430','#5a2a2a');                               // pared de madera, luz calida
    for(let x=-(Math.round(cam*.6)%120);x<960;x+=120){ctx.fillStyle='#00000030';ctx.fillRect(x,40,3,340);}   // tablones
    ctx.fillStyle='#160c1e';ctx.fillRect(0,0,960,40);                       // viga del techo
    for(let k=0;k<40;k++){
      const wx=k*210+60,sx=wx-cam*.9;
      if(sx<-40||sx>1000)continue;
      farol(ctx,sx,46+alea(k)*38,['#ffcf61','#cf2446','#ffd9a8','#8bd34a'][k%4]);
    }
    // banderas de Chile cada tanto, colgadas de la viga
    for(let k=0;k<12;k++){
      const sx=k*640+300-cam*.9;if(sx<-60||sx>1020)continue;
      ctx.fillStyle='#fff6db';ctx.fillRect(sx,70,60,20);ctx.fillStyle='#cf2446';ctx.fillRect(sx,90,60,20);
      ctx.fillStyle='#2a4fb0';ctx.fillRect(sx,70,24,20);
    }
    // el escenario de la banda, frente al cual se pelea en el cuarto sector
    const ex=sectors[3].start+640-cam;
    if(ex>-420&&ex<1000){
      ctx.fillStyle='#120a1a';ctx.fillRect(ex,196,380,100);
      ctx.fillStyle='#8f4a2a';ctx.fillRect(ex-8,290,396,18);
      ctx.fillStyle='#cf2446';ctx.fillRect(ex,150,380,22);                // el letrero, sobre el escenario: la banda no lo tapa
      ctx.fillStyle='#fff6db';ctx.font='700 14px Bungee, sans-serif';ctx.textAlign='center';ctx.fillText('GRAN FONDA GRAN',ex+190,167);
      banda(ctx,ex,p,quieto);          // la banda, a contraluz y al compas
    }
    // las parejas bailan DETRAS de las mesas: se dibujan antes y el mobiliario las tapa en parte
    PAREJAS.forEach((wx,k)=>{const sx=wx-cam;if(sx>-80&&sx<1040)pareja(ctx,sx,k,p,quieto);});
    // las mesas RESERVADAS (E02: aun sin romper), pegadas al fondo y fuera del corredor
    for(const s of sectors)for(const q of s.reservas||[]){
      const sx=q.x-cam;if(sx>-160&&sx<1040)mesa(ctx,sx,328,q.w,estadoMesa(r.mesas?.[q.id]));
    }
    // piso de duela
    luz(ctx,0,381,960,159,'#6a3d22','#2e1812');
    ctx.fillStyle='#8a5530';ctx.fillRect(0,381,960,4);
    for(let v=-(Math.round(cam)%80);v<960;v+=80){ctx.fillStyle='#00000040';ctx.fillRect(v,385,2,155);}
    for(let y=420;y<540;y+=34){ctx.fillStyle='#00000024';ctx.fillRect(0,y,960,2);}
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
      luz(ctx,0,0,960,540,'#050308','#2a0c08');
      ctx.fillStyle='#ff8a3a';ctx.font='24px Bungee, sans-serif';ctx.textAlign='center';
      ctx.fillText('EL LADO OSCURO',480,270);ctx.globalAlpha=1;
    }
    const sombra=ctx.createLinearGradient(0,0,0,540);
    sombra.addColorStop(0,'#0d072244');sombra.addColorStop(.5,'#12072708');sombra.addColorStop(1,'#15082660');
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
  return {id:'fonda',etapa:4,provisional:true,interior:true,corredor:CORREDOR,corredorLibre,
    sectors,get,length,load,save,create,travel,visible,avance,wave,pista,aviso,recogidas,consumir,back,front,
    assets:[],music:'fonda',title:'GRAN FONDA',aria:'La Gran Fonda Gran',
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
