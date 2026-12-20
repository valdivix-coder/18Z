// 18Z · La Gran Fonda Gran: entrada a la etapa 4 (R05). Escenario de INTERIOR.
//
// ASPECTO PROVISIONAL (sin arte final): todo se dibuja con módulos locales. Mismo tipo
// de escenario que la Alameda y las Ramadas —la cámara sigue al jugador— y mismo
// contrato con `demo.js`, que no sabe cuál está jugando.
//
// Lo que ya hace: cuatro grupos de 4, 4, 3 y 3 (con reserva: nunca más de tres activos
// a la vez), un corredor libre de 70 unidades entre las mesas, un CONTROL previo a la
// grieta, un corazón que suma 30 (hasta 100) y una elección de arma antes del duelo.
// Lo que NO hace todavía: no hay jefe. Hasta que lo haya, al llegar a la grieta se
// detiene EXPLÍCITAMENTE como prueba: sin victoria, sin bono y sin postal final.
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
      reservas:[{x:start+260,w:130,y0:381,y1:392},{x:start+1000,w:130,y0:381,y1:392}]};
  });
  const GRIETA=sectors.length*ANCHO;                      // donde empieza el sector de la grieta
  sectors.push({id:'grieta',name:'La grieta',start:GRIETA,width:ANCHO,gate:GRIETA+ANCHO,tile:4,waves:[],
    exit:'clear',floor:[381,467],music:'fonda',reservas:[]});
  const last=sectors.length-1,length=GRIETA+ANCHO,limit=length-960;
  const X_GRIETA=length-300,SALIDA=X_GRIETA-10;
  const get=id=>sectors.find(s=>s.id===id)??null;
  // Espacio de piso que queda libre a lo ancho (en profundidad) en la posicion `x`.
  function corredorLibre(s,x){
    const ocupa=(s.reservas||[]).filter(q=>x>=q.x&&x<=q.x+q.w).reduce((m,q)=>Math.max(m,q.y1-q.y0),0);
    return SUELO-ocupa;
  }
  const key='18z.fonda.v1.';
  const memory=new Map();
  const integer=(x,a,b)=>Number.isInteger(x)&&x>=a&&x<=b;
  const CONSUMOS=['corazon','arma'];
  // Solo consumos conocidos y sin repetir: lo demas se descarta sin tirar la partida.
  const limpiarConsumos=c=>Array.isArray(c)?[...new Set(c.filter(x=>CONSUMOS.includes(x)))]:[];
  function fresh(id){
    return {version:1,id,index:0,hp:100,lives:3,kills:0,score:0,elapsed:0,best:0,assist:false,consumos:[]};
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
    const world=sectors[Math.min(safe.index,last)].start+230;
    const cam=Math.max(0,world-390);
    return {via:'fonda',safe,cam,x:world-cam,locked:false,wait:0,stairs:0,banner:0,
      volatile:false,chain:0,killStep:-9999,tomadas:new Set()};
  }
  function travel(r,player){
    const world=r.cam+player.x;
    const diff=world-r.cam-390;
    const move=Math.sign(diff)*Math.max(0,Math.abs(diff)-40)*(1-Math.exp(-8/60));
    r.cam=Math.min(limit,Math.max(0,r.cam+move));
    player.x=world-r.cam;
    const s=sectors[r.safe.index];
    if(s&&s.waves.length&&world>=s.gate){r.locked=true;return true;}
    // Despejada la pista, la grieta es el FINAL PROVISIONAL de la prueba: no hay jefe todavia.
    if(r.safe.index>=last&&world>=SALIDA)r.stairs=1;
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
    if(r.stairs)return 'LA GRIETA   /   AQUÍ TERMINA LA PRUEBA';
    const c=r.safe.consumos||[];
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
    const c=r.safe.consumos||[],g=sectors[last].start,L=[];
    if(!c.includes('corazon'))L.push({id:'corazon',tipo:'corazon',x:g+380,y:425,consume:'corazon'});
    if(!c.includes('arma'))for(const [t,dx,y] of [['terremoto',560,405],['parrilla',720,445],['bazuca',880,425]])
      L.push({id:'arma-'+t,tipo:t,x:g+dx,y,elige:true,consume:'arma'});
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
  function mesa(ctx,x,y,w){
    ctx.fillStyle='#1d1022';ctx.fillRect(x,y+34,w,8);
    ctx.fillStyle='#7a4a2a';ctx.fillRect(x-6,y+14,w+12,20);
    ctx.fillStyle='#a8683a';ctx.fillRect(x-6,y+14,w+12,5);
    ctx.fillStyle='#fff6db';ctx.fillRect(x+10,y+8,w*.4,8);ctx.fillStyle='#cf2446';ctx.fillRect(x+w*.55,y+6,12,10);
    ctx.fillStyle='#2a1a20';ctx.fillRect(x+6,y+42,6,14);ctx.fillRect(x+w-12,y+42,6,14);
  }
  function back(ctx,r){
    const cam=r.cam;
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
      ctx.fillStyle='#cf2446';ctx.fillRect(ex,196,380,22);
      ctx.fillStyle='#fff6db';ctx.font='700 14px Bungee, sans-serif';ctx.textAlign='center';ctx.fillText('GRAN FONDA GRAN',ex+190,213);
      for(let i=0;i<4;i++){ctx.fillStyle='#050308';ctx.beginPath();ctx.arc(ex+60+i*86,262,15,0,Math.PI*2);ctx.fill();ctx.fillRect(ex+46+i*86,274,28,26);}  // la banda, a contraluz
    }
    // las mesas RESERVADAS (E02: aun sin romper), pegadas al fondo y fuera del corredor
    for(const s of sectors)for(const q of s.reservas||[]){
      const sx=q.x-cam;if(sx>-160&&sx<1040)mesa(ctx,sx,328,q.w);
    }
    // piso de duela
    luz(ctx,0,381,960,159,'#6a3d22','#2e1812');
    ctx.fillStyle='#8a5530';ctx.fillRect(0,381,960,4);
    for(let v=-(Math.round(cam)%80);v<960;v+=80){ctx.fillStyle='#00000040';ctx.fillRect(v,385,2,155);}
    for(let y=420;y<540;y+=34){ctx.fillStyle='#00000024';ctx.fillRect(0,y,960,2);}
    // la grieta: una rotura brillante que atraviesa el piso al final
    const gx=X_GRIETA-cam;
    if(gx>-120&&gx<1080){
      ctx.fillStyle='#050308';ctx.beginPath();ctx.moveTo(gx-10,381);
      for(let i=0;i<=10;i++)ctx.lineTo(gx+(i%2?22:-22)+Math.sin(i)*8,381+i*16);
      for(let i=10;i>=0;i--)ctx.lineTo(gx+(i%2?34:6)+Math.sin(i)*8,381+i*16);
      ctx.closePath();ctx.fill();
      ctx.strokeStyle='#ff8a3a';ctx.lineWidth=3;ctx.stroke();
    }
    if(r.stairs>75){
      ctx.globalAlpha=Math.min(1,(r.stairs-75)/21);
      luz(ctx,0,0,960,540,'#050308','#2a0c08');
      ctx.fillStyle='#ff8a3a';ctx.font='24px Bungee, sans-serif';ctx.textAlign='center';
      ctx.fillText('FIN DE LA PRUEBA',480,270);ctx.globalAlpha=1;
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
    salida:{x:660,y:392},
    // Sin jefe todavia: la prueba termina en la grieta SIN victoria, bono ni postal, y su control se conserva.
    sigue:null,bono:false,conserva:true,
    final:['FIN DE LA PRUEBA','LA GRAN FONDA GRAN AÚN NO TIENE JEFE   /   SIN VICTORIA NI POSTAL','OTRA VEZ']};
})();
