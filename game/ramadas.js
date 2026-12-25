// 18Z · Las Ramadas del Parque O’Higgins. Etapa 3 de la campaña.
//
// ASPECTO PROVISIONAL: no hay arte final. Todo se dibuja con módulos locales en el
// lienzo (cielo, rueda, humo, ramadas, banderines, papeles) para poder probar la
// ruta, la cámara y el reparto de oleadas ya. Cuando llegue el arte, solo cambian
// `back` y `front`; el contrato con `demo.js` y los datos no se tocan.
//
// Es el mismo tipo de escenario que la Alameda —la cámara sigue al jugador, la
// posición en el mundo es cámara + x de pantalla— y cumple su mismo contrato, así
// que el motor no sabe cuál está jugando.
const Ramadas=(()=>{
  const ANCHO=1400,PUERTA=750;
  // [id, nombre, grupo inicial]. Dos, tres, tres y tres; solo caminante, pesado y corredor.
  const map=[
    ['salida','Salida del Metro',[['walk','walk']]],
    ['entrada','Entrada al parque',[['walk','walk','runner']]],
    ['feria','Feria de volantines y comida',[['walk','heavy','runner']]],
    ['arco','Arco de la Gran Fonda Gran',[['heavy','runner','walk']]]
  ];
  const sectors=map.map(([id,name,group],i)=>{
    const start=i*ANCHO;
    return {id,name,start,width:ANCHO,gate:start+PUERTA,tile:i,waves:group,
      exit:map[i+1]?.[0]||'clear',floor:[381,467],music:'ramadas',
      // Sitio RESERVADO para tres recogidas (las armas de la etapa D): en el piso,
      // separadas y lejos de la puerta. Todavía no se usan; reservarlas ahora evita
      // tener que mover después la geometría de un combate ya medido.
      ranuras:[{x:start+330,y:405},{x:start+470,y:445},{x:start+610,y:425}]};
  });
  const length=ANCHO*map.length,last=sectors.length-1,limit=length-960;
  // Que hay en cada sitio reservado: D03 terremotos, D04 parrillas, D05 bazucas.
  // Cada sector tiene sus tres ranuras ocupadas.
  const RECOGIDAS=[
    {sector:'entrada',slot:1,tipo:'terremoto'},{sector:'entrada',slot:2,tipo:'parrilla'},
    {sector:'feria',slot:0,tipo:'parrilla'},{sector:'feria',slot:1,tipo:'terremoto'},
    {sector:'arco',slot:0,tipo:'parrilla'},{sector:'arco',slot:2,tipo:'terremoto'},
    {sector:'entrada',slot:0,tipo:'bazuca'},{sector:'feria',slot:2,tipo:'bazuca'},{sector:'arco',slot:1,tipo:'bazuca'}];
  const ARCO=length-300;            // el arco, al final del último sector
  const SALIDA_ARCO=ARCO-10;        // se cruza al llegar a el
  // F04 · los chinchineros: una visita por partida, en la entrada (1), la feria (2) o el arco (3).
  const VISITA={quien:'chinchineros',plazas:[1,2,3],espera:80};
  const get=id=>sectors.find(s=>s.id===id)??null;
  const key='18z.ramadas.v1.';
  const memory=new Map();
  const integer=(x,a,b)=>Number.isInteger(x)&&x>=a&&x<=b;
  function fresh(id){
    return {version:1,id,index:0,hp:100,lives:3,kills:0,score:0,elapsed:0,best:0,assist:false};
  }
  const valido=(s,id)=>s&&s.id===id&&integer(s.index,0,last)&&integer(s.hp,1,100)
    &&integer(s.lives,1,3)&&integer(s.kills,0,999)&&integer(s.score,0,99000)
    &&integer(s.best,0,200)&&typeof s.assist==='boolean'
    &&Number.isFinite(s.elapsed)&&s.elapsed>=0&&s.elapsed<86400;
  // Se persiste el ID del sector, no su posicion (lección de R02).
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
      // La carga se valida APARTE: un eq imposible se descarta sin invalidar la partida.
      s.eq=Equipo.sanear(s.eq);
      if(!Number.isInteger(s.visita)||!Aliados.valida(s.visita,VISITA.plazas))delete s.visita;
      return s;
    }catch{return null;}
  }
  // La memoria es RESPALDO: solo manda si el almacenamiento fallo.
  function save(id,s){
    if(s&&!integer(s.index,0,last)){memory.delete(id);return true;}   // etapa completa: no es un sector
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
    safe.eq=Equipo.sanear(safe.eq);          // sin carga previa: null; con ella, validada
    safe.visita??=Aliados.sortea(VISITA.plazas,safe.index);
    // Se reanuda al INICIO del sector que toca (con su caminata de entrada por
    // delante), no en la cola del anterior: «reanudar en el tercer sector» es eso.
    const world=sectors[Math.min(safe.index,last)].start+230;
    const cam=Math.max(0,world-390);
    return {via:'ramadas',safe,cam,x:world-cam,locked:false,wait:0,stairs:0,banner:0,
      volatile:false,chain:0,killStep:-9999,tomadas:new Set()};
  }
  function travel(r,player){
    const world=r.cam+player.x;
    const diff=world-r.cam-390;
    const move=Math.sign(diff)*Math.max(0,Math.abs(diff)-40)*(1-Math.exp(-8/60));
    r.cam=Math.min(limit,Math.max(0,r.cam+move));
    player.x=world-r.cam;
    const gate=sectors[r.safe.index]?.gate;
    if(gate!==undefined&&world>=gate){r.locked=true;return true;}
    if(r.safe.index>last&&world>=SALIDA_ARCO)r.stairs=1;
    return false;
  }
  // Recogidas todavía en el piso (en coordenadas de MUNDO). Las ya tomadas no vuelven.
  function recogidas(r){
    return RECOGIDAS.map(q=>{
      const s=sectors.find(z=>z.id===q.sector),n=s.ranuras[q.slot];
      return {id:q.sector+'-'+q.slot,tipo:q.tipo,x:n.x,y:n.y};
    }).filter(it=>!r.tomadas?.has(it.id));
  }
  const visible=r=>Math.max(0,Math.min(last,sectors.findIndex(s=>r.cam+480<s.start+s.width)<0?last:sectors.findIndex(s=>r.cam+480<s.start+s.width)));
  const avance=(r,player)=>Math.min(1,(r.cam+player.x)/length);
  function wave(r,n,side,steps){
    const group=sectors[r.safe.index].waves[n-1]||[];
    return group.map((role,i)=>({role,edge:i%2&&r.safe.index?-side:side,
      at:steps+[0,36,94][i],y:[408,450,390][i]}));
  }
  function pista(r,tactil){
    if(r.stairs)return 'GRAN FONDA GRAN   /   LA FIESTA ES AHORA';
    if(r.safe.index>last)return 'AL ARCO DE LA GRAN FONDA GRAN  ▸';
    return tactil?'PALANCA   /   AVANZA A LA DERECHA  ▸':'AVANZA CON D O FLECHA DERECHA  ▸';
  }
  function aviso(r){
    const next=sectors[r.safe.index];
    return next?['PASO LIBRE   /   '+next.name.toUpperCase()+'  ▸',110]
               :['PARQUE DESPEJADO   /   CRUZA EL ARCO  ▸',140];
  }
  /* ---------- aspecto provisional ---------- */
  function luz(ctx,x,y,w,h,a,b){
    const g=ctx.createLinearGradient(0,y,0,y+h);g.addColorStop(0,a);g.addColorStop(1,b);
    ctx.fillStyle=g;ctx.fillRect(x,y,w,h);
  }
  const alea=n=>{const x=Math.sin(n*127.1)*43758.5453;return x-Math.floor(x);};
  function rueda(ctx,cx,cy,rad,t){
    ctx.save();ctx.translate(cx,cy);
    ctx.strokeStyle='#2a2140';ctx.lineWidth=5;
    ctx.beginPath();ctx.arc(0,0,rad,0,Math.PI*2);ctx.stroke();
    ctx.beginPath();ctx.arc(0,0,rad*.55,0,Math.PI*2);ctx.stroke();
    for(let i=0;i<12;i++){const a=i*Math.PI/6+t;ctx.beginPath();ctx.moveTo(0,0);
      ctx.lineTo(Math.cos(a)*rad,Math.sin(a)*rad);ctx.stroke();
      ctx.fillStyle=i%3?'#ffcf61':'#cf2446';
      ctx.fillRect(Math.cos(a)*rad-6,Math.sin(a)*rad-6,12,12);}
    ctx.fillStyle='#2a2140';ctx.fillRect(-6,0,12,rad+40);ctx.restore();
  }
  function humo(ctx,x,base,alt,seed){
    for(let i=0;i<9;i++){
      const y=base-i*(alt/9),w=14+i*5+alea(seed+i)*8;
      ctx.globalAlpha=.34-i*.03;ctx.fillStyle='#8c7f97';
      ctx.beginPath();ctx.ellipse(x+Math.sin(i*.7+seed)*10,y,w,w*.7,0,0,Math.PI*2);ctx.fill();
    }
    ctx.globalAlpha=1;
  }
  function ramada(ctx,x,y,w,col){
    ctx.fillStyle='#1b1228';ctx.fillRect(x,y,w,52);                       // mostrador
    ctx.fillStyle=col;ctx.beginPath();ctx.moveTo(x-8,y);ctx.lineTo(x+w+8,y);
    ctx.lineTo(x+w-6,y-34);ctx.lineTo(x+6,y-34);ctx.closePath();ctx.fill();    // techo
    for(let i=0;i<w;i+=16){ctx.fillStyle=i%32?'#ffffff33':'#00000022';ctx.fillRect(x+i,y-34,8,34);}
    ctx.fillStyle='#ffcf61';ctx.fillRect(x+6,y+6,w-12,4);
  }
  function vendedor(ctx,x,y){                 // asustado: agachado tras el mostrador, FUERA del combate
    ctx.fillStyle='#2b2140';ctx.fillRect(x,y-22,16,22);
    ctx.fillStyle='#d9a67a';ctx.beginPath();ctx.arc(x+8,y-28,7,0,Math.PI*2);ctx.fill();
    ctx.fillStyle='#d9a67a';ctx.fillRect(x-4,y-34,3,10);ctx.fillRect(x+17,y-34,3,10);   // manos arriba
  }
  function volantin(ctx,x,y,col){
    ctx.fillStyle=col;ctx.beginPath();ctx.moveTo(x,y-18);ctx.lineTo(x+14,y);ctx.lineTo(x,y+18);ctx.lineTo(x-14,y);ctx.closePath();ctx.fill();
    ctx.strokeStyle='#ffffff55';ctx.lineWidth=1;ctx.beginPath();ctx.moveTo(x,y+18);
    ctx.quadraticCurveTo(x-10,y+60,x+6,y+110);ctx.stroke();
  }
  function banderines(ctx,y0){                 // guirnaldas: ancho de la pantalla, arriba del HUD
    const cols=['#cf2446','#fff6db','#2a4fb0'];
    for(let seg=0;seg<3;seg++){
      const x0=seg*320,x1=x0+320;
      ctx.strokeStyle='#0d0a18';ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(x0,y0);
      ctx.quadraticCurveTo((x0+x1)/2,y0+26,x1,y0);ctx.stroke();
      for(let i=0;i<=16;i++){const t=i/16,x=x0+(x1-x0)*t,y=y0+26*2*t*(1-t)*.5*2*.5*2;
        ctx.fillStyle=cols[(i+seg)%3];ctx.beginPath();ctx.moveTo(x-8,y);ctx.lineTo(x+8,y);ctx.lineTo(x,y+16);ctx.closePath();ctx.fill();}
    }
  }
  function back(ctx,r){
    const cam=r.cam,tt=cam/700;
    ctx.save();
    luz(ctx,0,0,960,394,'#2b1a4a','#d46a52');                    // atardecer
    ctx.fillStyle='#1d1233';
    ctx.beginPath();ctx.moveTo(0,330);
    for(let x=0;x<=960;x+=40)ctx.lineTo(x,300+Math.sin((x+cam*.2)/90)*14+Math.sin((x+cam*.2)/37)*5);
    ctx.lineTo(960,394);ctx.lineTo(0,394);ctx.closePath();ctx.fill();   // cerros lejanos
    // rueda y humo: DETRAS, con parallax (se mueven mas lento que el piso)
    const rx=((700-cam*.45)%1500+1500)%1500-250;
    rueda(ctx,rx,230,110,tt);
    for(let k=0;k<3;k++){const hx=(((k*520+120)-cam*.7)%1700+1700)%1700-350;humo(ctx,hx,345,170,k*3);}
    // feria: volantines en el cielo (más en el tercer sector)
    for(let k=0;k<14;k++){
      const wx=k*410+200,sx=wx-cam*.85;
      if(sx<-40||sx>1000)continue;
      if(wx<2400&&k%2)continue;
      volantin(ctx,sx,90+alea(k)*120,['#cf2446','#ffcf61','#2a4fb0','#8bd34a'][k%4]);
    }
    // ramadas y vendedores asustados, fuera de la franja de combate (y<381)
    for(let k=0;k<20;k++){
      const wx=k*300+90,sx=wx-cam;
      if(sx<-140||sx>1040)continue;
      ramada(ctx,sx,322,110,['#a8321f','#2a4fb0','#2d7a3c','#c98a18'][k%4]);
      if(k%3!==2)vendedor(ctx,sx+40,374);
    }
    // el arco de la Gran Fonda, al final
    const ax=ARCO-cam;
    if(ax>-200&&ax<1160){
      ctx.fillStyle='#1b1228';ctx.fillRect(ax-120,170,36,214);ctx.fillRect(ax+84,170,36,214);
      luz(ctx,ax-130,150,260,44,'#cf2446','#7a1428');
      ctx.fillStyle='#fff6db';ctx.font='700 16px Bungee, sans-serif';ctx.textAlign='center';
      ctx.fillText('GRAN FONDA GRAN',ax,180);
      ctx.fillStyle='#ffcf61';ctx.fillRect(ax-130,194,260,5);
    }
    // suelo: tierra apisonada con la franja de combate
    luz(ctx,0,381,960,159,'#4a3328','#2c1d1d');
    ctx.fillStyle='#5a4132';ctx.fillRect(0,381,960,4);
    for(let v=-(Math.round(cam)%96);v<960;v+=96){ctx.fillStyle='#3a281f';ctx.fillRect(v,392,52,3);ctx.fillRect(v+30,470,38,3);}
    banderines(ctx,6);                                              // guirnaldas arriba del HUD
    if(r.stairs>75){
      ctx.globalAlpha=Math.min(1,(r.stairs-75)/21);
      luz(ctx,0,0,960,540,'#f0a14a','#7a3b2a');
      ctx.fillStyle='#fff6db';ctx.font='26px Bungee, sans-serif';ctx.textAlign='center';
      ctx.fillText('GRAN FONDA GRAN',480,270);ctx.globalAlpha=1;
    }
    const sombra=ctx.createLinearGradient(0,0,0,540);
    sombra.addColorStop(0,'#0d072230');sombra.addColorStop(.5,'#12072708');sombra.addColorStop(1,'#15082666');
    ctx.fillStyle=sombra;ctx.fillRect(0,0,960,540);
    ctx.restore();
  }
  // Delante: solo papeles sueltos en los BORDES del piso. La zona de combate
  // (centro) queda libre: nada tapa al jugador ni a los rivales.
  function front(ctx,r){
    ctx.save();
    for(let k=0;k<26;k++){
      const side=k%2?1:-1,wx=k*173+30,sx=((wx-r.cam*1.1)%1200+1200)%1200-120;
      const x=side<0?(sx%70)+4:956-((sx%70)+4)-10;
      const y=392+((k*47)%140);
      ctx.fillStyle=['#fff6db','#cf2446','#ffcf61','#2a4fb0'][k%4];
      ctx.save();ctx.translate(x,y);ctx.rotate(alea(k)*3);ctx.fillRect(-5,-3,10,6);ctx.restore();
    }
    ctx.restore();
  }
  return {id:'ramadas',etapa:3,provisional:true,sectors,get,length,load,save,create,travel,visible,
    avance,wave,pista,aviso,recogidas,visita:VISITA,back,front,
    assets:[],music:'ramadas',title:'RAMADAS',aria:'Ramadas del Parque O’Higgins',
    goal:'Cruza las cuatro puertas hasta el arco de la Gran Fonda Gran',
    salida:{x:660,y:392},sigue:'fonda',bono:true,conserva:false,
    senal:{feria:{tipo:'motivo',claridad:1,texto:'LA TRANSMISIÓN SE OYE NÍTIDA   /   VIENE DE LA FONDA  ▸'}},
    final:['STAGE 3 CLEAR','GRAN FONDA GRAN   /   LA FIESTA ES AHORA','GRAN FONDA  ▸']};
})();
