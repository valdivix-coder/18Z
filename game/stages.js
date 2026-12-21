// 18Z · La posición del jugador en el mundo equivale a cámara + x de pantalla.
const Alameda=(()=>{
  const map=[
    ['moneda','La Moneda',1600,570,0,[['walk','walk','walk']]],
    ['kiosco','El Kioskito',1400,610,1,[['walk','walk'],['walk','heavy']]],
    ['cerro','Santa Lucía',1800,800,-1,[['walk','runner','walk'],['heavy','walk','runner']]],
    ['plaza','Plaza Baquedano',2200,1170,2,[['walk','runner','walk'],['heavy','walk','runner','walk']]],
    ['metro','Metro Baquedano',1100,410,3,[['walk','runner','heavy']]]
  ];
  let length=0;
  const sectors=map.map(([id,name,width,gate,tile,waves],i)=>{
    const start=length;
    length+=width;
    return {id,name,start,width,gate:start+gate,tile,waves,exit:map[i+1]?.[0]||'clear',
      floor:[381,467],music:'cerro'};
  });
  const get=id=>sectors.find(s=>s.id===id)??null;
  const last=sectors.length-1,limit=length-960;
  const key='18z.run.v1.';
  const memory=new Map();
  function fresh(id){
    return {version:1,id,index:0,hp:100,lives:3,kills:0,score:0,elapsed:0,best:0,assist:false};
  }
  function load(id){
    try{
      const s=memory.has(id)?memory.get(id):JSON.parse(localStorage.getItem(key+id));
      const integer=(x,a,b)=>Number.isInteger(x)&&x>=a&&x<=b;
      if(s?.version===1&&s.id===id&&integer(s.index,0,5)&&integer(s.hp,1,100)&&integer(s.lives,1,3)
        &&integer(s.score,0,10000)&&integer(s.best,0,200)&&typeof s.assist==='boolean'
        &&Number.isFinite(s.elapsed)&&s.elapsed>=0&&s.elapsed<86400&&s.kills===[0,3,7,13,20,23][s.index])return {...s};
    }catch{}
    return null;
  }
  function save(id,s){
    memory.set(id,s?{...s}:null);
    try{
      if(s)localStorage.setItem(key+id,JSON.stringify(s));
      else localStorage.removeItem(key+id);
      return true;
    }catch{return false;}
  }
  function create(id,resume){
    const safe=(resume&&load(id))||fresh(id);
    const world=safe.index?sectors[safe.index-1].gate+15:230;
    const cam=Math.max(0,world-390);
    // `via` dice de qué pata es esta partida. Sin él, el camino de error
    // (`open(hero, route.via)`) reabria la campaña como pelea suelta: la
    // Alameda era la única que no se nombraba, y lo que no se nombra se lee
    // como «no hay campaña».
    // R14: el bloque del decorado es opcional y versionado; si no cuadra se descarta y la partida sigue
    if(safe.arma!==undefined){const a=limpiarArma(safe.arma);if(a)safe.arma=a;else delete safe.arma;}
    const deco=limpiarDeco(safe.deco);
    if(!deco.c.length&&!deco.b.length&&!Object.keys(deco.e).length)delete safe.deco;
    return {via:'alameda',safe,cam,x:world-cam,locked:false,wait:0,stairs:0,banner:0,
      volatile:false,chain:0,killStep:-9999,deco};
  }
  function travel(r,player){
    const world=r.cam+player.x;
    const diff=world-r.cam-390;
    const move=Math.sign(diff)*Math.max(0,Math.abs(diff)-40)*(1-Math.exp(-8/60));
    r.cam=Math.min(limit,Math.max(0,r.cam+move));
    player.x=world-r.cam;
    const gate=sectors[r.safe.index]?.gate;
    if(world>=gate){r.locked=true;return true;}
    if(r.safe.index>last&&world>=limit+520)r.stairs=1;
    return false;
  }
  // Los cortes son del paisaje, independientes de las puertas del combate.
  // Un poste de la Alameda tapa la junta al desplazarse por la ventana.
  const views=[
    [0,0,'LA MONEDA'],[1600,1,'EL KIOSKITO'],[3000,-1,'SANTA LUCÍA'],
    [4550,-2,'GAM'],[5480,2,'PLAZA BAQUEDANO'],[7000,3,'METRO L1']
  ];
  function gam(center){return center>=views[3][0] && center<views[4][0];}
  function visible(r){
    return sectors.findIndex(s=>r.cam+480<s.start+s.width);
  }
  function divider(ctx,x,title){
    ctx.save();
    ctx.translate(x,0);
    ctx.fillStyle='#150f24';
    ctx.fillRect(-12,0,24,390);
    ctx.fillRect(-19,343,38,51);
    ctx.fillStyle='#413147';ctx.fillRect(-8,0,5,343);
    ctx.fillStyle='#a06651';ctx.fillRect(8,0,2,343);
    for(const y of [24,93,214,340,381]){
      ctx.fillStyle='#170e21';ctx.fillRect(-17,y,34,11);
      ctx.fillStyle='#ce8a50';ctx.fillRect(-15,y+1,30,2);
    }
    ctx.fillStyle='#231c34';ctx.fillRect(-28,100,56,108);
    ctx.fillStyle='#293d89';ctx.fillRect(-24,104,48,48);
    ctx.fillStyle='#fff6db';ctx.fillRect(-24,152,48,26);
    ctx.fillStyle='#cf2446';ctx.fillRect(-24,178,48,26);
    ctx.font='30px sans-serif';ctx.textAlign='center';ctx.fillStyle='#fff';ctx.fillText('★',0,139);
    ctx.font='14px Bungee, sans-serif';
    const w=Math.ceil(ctx.measureText(title).width)+57;
    ctx.fillStyle='#110e21';ctx.fillRect(-w/2,232,w,38);
    ctx.strokeStyle='#ffcf8b';ctx.lineWidth=2;ctx.strokeRect(-w/2+3,235,w-6,32);
    ctx.fillStyle='#fff6db';ctx.fillText(title,-12,256);
    ctx.fillStyle='#bdff41';ctx.fillText('>',w/2-19,256);
    ctx.restore();
  }
  /* ---------- R13 · el muro del Kioskito y el letrero de BCD ----------
     Siete portadas FICTICIAS (edicion de 18Z, cabeceras con diseno propio, sin marcas reales): dos grandes
     arriba y cinco abajo, con el texto dibujado en el lienzo (capa editable). El detalle y cualquier imagen
     exportada las rotulan «Edicion ficticia de 18Z». Nada obliga a leerlas. */
  const PORTADAS=[
    {id:'mercurio',cab:'El Mercurio',tit:'Apocalipsis zombi en la capital. ¿Qué hará el Gobierno?',papel:'#e8e0cb',banda:'#243a5e'},
    {id:'tercera',cab:'La Tercera',tit:'Chile resiste. Una radio sigue al aire en el Parque O’Higgins',papel:'#ece6d6',banda:'#1b1b1b'},
    {id:'cuarta',cab:'La Cuarta',tit:'¡Se levantó el finao y pidió otra empaná!',papel:'#f4e47a',banda:'#c1272d'},
    {id:'segunda',cab:'La Segunda',tit:'Última hora. La Alameda avanza a paso de muerto',papel:'#dfe6d8',banda:'#3c6b4a'},
    {id:'siglo',cab:'El Siglo',tit:'¡Los zombis unidos jamás serán vencidos!',papel:'#f0d8d2',banda:'#9b1c1c'},
    {id:'planb',cab:'Revista Plan B',tit:'Qué hacer en un apocalipsis zombi si te pilló en la micro',papel:'#cfe3ea',banda:'#1f6f8b'},
    {id:'yahora',cab:'Revista ¿Y ahora?',tit:'Cómo saber si tu pololo es zombi o solo te dejó en visto',papel:'#f2d3e4',banda:'#a23b78'}
  ];
  const MURO={x:1800,w:360,y:172,h:150};              // mundo, y de pantalla
  const BCD={x:1280,w:150,texto:'VIRUS EN SANTIAGO · ÚLTIMA SEÑAL EN EL PARQUE'};
  function palabras(ctx,txt,ancho,maxLineas){
    const out=[];let linea='';
    for(const w of txt.split(' ')){
      const t=linea?linea+' '+w:w;
      if(ctx.measureText(t).width>ancho&&linea){out.push(linea);linea=w;}else linea=t;
    }
    out.push(linea);
    return out.slice(0,maxLineas);
  }
  function muro(ctx,x){
    const w=Math.round(MURO.w*1.12),y=MURO.y;
    ctx.save();
    ctx.fillStyle='#2a1a12';ctx.fillRect(x-6,y-8,w+12,MURO.h+16);
    ctx.fillStyle='#3a261a';ctx.fillRect(x-3,y-5,w+6,MURO.h+10);
    // dos grandes arriba, cinco abajo
    const g=Math.floor((w-24)/2),gh=70;
    PORTADAS.forEach((p,i)=>{
      let px,py,pw,ph;
      if(i<2){pw=g;ph=gh;px=x+6+i*(g+12);py=y+3;}
      else{pw=Math.floor((w-12-4*5)/5);ph=MURO.h-gh-14;px=x+6+(i-2)*(pw+5);py=y+gh+8;}
      ctx.fillStyle=p.papel;ctx.fillRect(px,py,pw,ph);
      ctx.fillStyle=p.banda;ctx.fillRect(px,py,pw,i<2?15:11);
      ctx.fillStyle='#fff6db';ctx.textAlign='center';ctx.font=(i<2?'11':'7')+'px Bungee, sans-serif';
      ctx.fillText(p.cab.replace('Revista ','').toUpperCase().slice(0,i<2?14:9),px+pw/2,py+(i<2?12:8.5),pw-4);
      ctx.fillStyle='#1a1a1a';ctx.textAlign='left';ctx.font=(i<2?'bold 8':'bold 5.5')+'px Georgia, serif';
      palabras(ctx,p.tit,pw-6,i<2?4:5).forEach((l,k)=>ctx.fillText(l,px+3,py+(i<2?27:20)+k*(i<2?9:6.4),pw-6));
      ctx.fillStyle='#00000030';ctx.fillRect(px,py+ph-5,pw,5);
    });
    ctx.restore();
  }
  function bcd(ctx,x){
    const w=Math.round(BCD.w*1.12),y=236;
    ctx.save();
    ctx.fillStyle='#14101f';ctx.fillRect(x,y,w,86);
    ctx.fillStyle='#d4a82a';ctx.fillRect(x,y,w,5);
    ctx.fillStyle='#fff6db';ctx.font='bold 20px Bungee, sans-serif';ctx.textAlign='center';ctx.fillText('BCD',x+w/2,y+28);
    ctx.fillStyle='#ff5a3c';ctx.font='bold 8.5px system-ui';
    palabras(ctx,BCD.texto,w-12,3).forEach((l,k)=>ctx.fillText(l,x+w/2,y+45+k*11,w-8));
    ctx.fillStyle='#ffffff18';ctx.fillRect(x+6,y+64,w-12,18);
    ctx.restore();
  }
  /* ---------- R14 · objetos que se rompen (M01–M05, B01) ----------
     Decorado OPCIONAL: ninguno bloquea una puerta ni es obligatorio para avanzar. Los ID son fijos (y los de
     armas K01, S01, P01 y P02 quedan RESERVADOS para R15 y R16). Estado: 0 intacto, 1 agrietado, 2 roto.
     El dinero es de utileria y se DERIVA de los ID cobrados: no hay otro contador. */
  const DECO=[
    {id:'M01',x:405,y:390,t:'caja',c:2,k:'peso',v:100},
    {id:'M02',x:1090,y:451,t:'bolsas',c:1,k:'pan',v:10},
    {id:'M03',x:1280,y:390,t:'tele',c:2,k:'peso',v:500},
    {id:'M04',x:1350,y:390,t:'tele',c:2,k:'peso',v:500},
    {id:'M05',x:1420,y:390,t:'tele',c:2,k:'peso',v:500},
    {id:'K01',x:1870,y:456,t:'cajon',c:2,k:'arma',v:'bate'},
    {id:'S01',x:3360,y:390,t:'poste',c:2,k:'arma',v:'letrero'},
    {id:'P01',x:5520,y:455,t:'semaforo',c:2,k:'arma',v:'semaforo'},
    {id:'B01',x:7130,y:389,t:'botiquin',c:2,k:'corazon',v:15}
  ];
  // R15 · armas de ocasion: UN espacio de arma temporal. Pasos de preparar/activo/recuperar, alcance a y 421,
  // dano, usos y blancos por golpe. El baston retractil (P02) es de R16 y no existe aqui.
  const ARMAS={
    bate:{nombre:'BATE',wind:5,active:5,recover:12,range:172,damage:27,usos:5,blancos:2,color:'#c9a066'},
    letrero:{nombre:'LETRERO',wind:7,active:6,recover:14,range:190,damage:31,usos:3,blancos:2,color:'#d9534f'},
    baston:{nombre:'BASTÓN',wind:4,active:4,recover:10,range:153,damage:23,usos:6,blancos:1,color:'#6b7a8f'},
    semaforo:{nombre:'SEMÁFORO',wind:11,active:7,recover:20,range:210,damage:44,usos:2,blancos:3,color:'#f2c230'}
  };
  // Del control solo viaja el ID y la durabilidad, validados; nunca una referencia al dibujo.
  function limpiarArma(raw){
    try{
      const a=ARMAS[raw?.id];
      if(!a||!Number.isInteger(raw.usos)||raw.usos<1||raw.usos>a.usos)return null;
      return {id:raw.id,usos:raw.usos};
    }catch{return null;}
  }
  // P02: el baston del blindado. No tiene sitio fijo: cae donde cae el rival (una sola vez por partida).
  const DECO_DIN=[{id:'P02',t:'baston',c:0,k:'arma',v:'baston',dinamico:true}];
  const DECO_ID=Object.fromEntries([...DECO,...DECO_DIN].map(o=>[o.id,o]));
  const VUELTO_MAX=DECO.filter(o=>o.k==='peso').reduce((a,o)=>a+o.v,0);   // 1600
  const SEMIANCHO=20;
  const tramoDe=x=>sectors.find(q=>x>=q.start&&x<q.start+q.width)||sectors[last];
  const decoVacio=()=>({e:{},c:[],b:[]});
  // Validacion estricta: si algo no cuadra se descarta TODO el bloque y la partida base sigue (nunca al reves).
  function limpiarDeco(raw){
    try{
      if(raw==null)return decoVacio();
      if(raw.v!==1||typeof raw.e!=='object'||!Array.isArray(raw.c)||!Array.isArray(raw.b))return decoVacio();
      const e={},c=[],b=[];
      for(const [id,n] of Object.entries(raw.e)){
        const o=DECO_ID[id];
        if(!o||!Number.isInteger(n)||n<0||n>2||(o.c===1&&n===1))return decoVacio();
        if(n)e[id]=n;
      }
      for(const id of raw.c){
        if(!DECO_ID[id]||c.includes(id)||e[id]!==2)return decoVacio();
        c.push(id);
      }
      for(const q of raw.b){
        const o=DECO_ID[q?.id],t=o&&tramoDe(o.dinamico&&Number.isInteger(q.x)?q.x:o.x);
        if(o?.dinamico&&t.id!=='plaza')return decoVacio();
        if(!o||c.includes(q.id)||b.some(z=>z.id===q.id)||e[q.id]!==2)return decoVacio();
        if(!Number.isInteger(q.x)||!Number.isInteger(q.y)||q.x<t.start||q.x>=t.start+t.width||q.y<381||q.y>467)return decoVacio();
        b.push({id:q.id,x:q.x,y:q.y});
      }
      return {e,c,b};
    }catch{return decoVacio();}
  }
  const estadoDeco=(r,id)=>r.deco?.e[id]||0;
  // Un ataque a pie: UN contacto por ataque y objeto, y solo sobre el primero intacto o agrietado en la
  // direccion del golpe (desempata el ID). El zombi en el mismo alcance sigue recibiendo su golpe (lo ve demo.js).
  function golpeObjeto(r,g){
    if(!r.deco||g.struck.has('deco'))return [];
    let mejor=null;
    for(const o of DECO){
      if(estadoDeco(r,o.id)===2||g.struck.has(o.id))continue;
      const d=(o.x-g.x)*g.face;
      if(d<-15||d-SEMIANCHO>g.alcance||Math.abs(g.y-o.y)>=33)continue;
      if(!mejor||d<mejor.d)mejor={o,d};
    }
    if(!mejor)return [];
    const o=mejor.o,antes=estadoDeco(r,o.id);
    g.struck.add('deco');g.struck.add(o.id);
    const despues=o.c===1?2:Math.min(2,antes+1);
    r.deco.e[o.id]=despues;
    if(despues===2){
      const t=tramoDe(o.x),x=Math.round(Math.min(t.start+t.width-20,Math.max(t.start+20,o.x-g.face*24)));
      r.deco.b.push({id:o.id,x,y:Math.min(467,Math.max(381,o.y))});
    }
    return [{id:o.id,x:o.x,antes,despues,ultimaTele:despues===2&&o.t==='tele'&&DECO.filter(q=>q.t==='tele').every(q=>estadoDeco(r,q.id)===2)}];
  }
  // Recogida: 38 en x, 24 en y. Alimentos con salud llena se quedan en el suelo hasta consumirlos.
  function recoger(r,mundoX,y,hp){
    const out=[];
    if(!r.deco)return out;
    for(const q of [...r.deco.b]){
      const o=DECO_ID[q.id];
      if(o.k==='arma')continue;               // las armas solo se OFRECEN: se toman con E, el boton o el barrido hacia abajo
      if(Math.abs(q.x-mundoX)>38||Math.abs(q.y-y)>24)continue;
      if(o.k!=='peso'&&hp>=100)continue;
      r.deco.b=r.deco.b.filter(z=>z.id!==q.id);
      r.deco.c.push(q.id);
      out.push({id:q.id,k:o.k,v:o.v,x:q.x,y:q.y});
    }
    return out;
  }
  function ofertas(r,mundoX,y){
    return (r.deco?.b||[]).filter(q=>DECO_ID[q.id].k==='arma'&&Math.abs(q.x-mundoX)<=38&&Math.abs(q.y-y)<=24)
      .map(q=>({urbano:true,id:q.id,tipo:DECO_ID[q.id].v,x:q.x,y:q.y}));
  }
  function tomarArma(r,id){
    const q=r.deco.b.find(z=>z.id===id);
    if(!q||DECO_ID[id].k!=='arma')return null;
    r.deco.b=r.deco.b.filter(z=>z.id!==id);r.deco.c.push(id);
    return DECO_ID[id].v;
  }
  const vueltoCompleto=r=>vuelto(r)===VUELTO_MAX;
  // R16: UNA sola caida de P02 (aunque el rival muera por lanzamiento o especial). Cae hacia el jugador, en el corredor.
  function soltarBaston(r,x,y,haciaX){
    if(!r.deco||r.deco.e.P02===2)return null;
    const t=tramoDe(x),dir=Math.sign(haciaX-x)||1;
    const q={id:'P02',x:Math.round(Math.min(t.start+t.width-20,Math.max(t.start+20,x+dir*24))),y:Math.round(Math.min(467,Math.max(381,y)))};
    r.deco.e.P02=2;r.deco.b.push(q);
    return q;
  }
  const vuelto=r=>(r.deco?.c||[]).reduce((a,id)=>a+(DECO_ID[id].k==='peso'?DECO_ID[id].v:0),0);
  // Solo el punto de control de un sector DESPEJADO fotografia el decorado: perder una vida, pausar o cambiar
  // la asistencia no guardan cambios parciales. Lo pendiente fuera del tramo alcanzable se abandona.
  function fotografiar(r,completo){
    if(!completo||!r.deco)return;
    const piso=r.cam+r.x-480;
    const d=limpiarDeco({v:1,e:r.deco.e,c:r.deco.c,b:r.deco.b.filter(q=>q.x>=piso)});
    if(Object.keys(d.e).length)r.safe.deco={v:1,...d};else delete r.safe.deco;
  }
  function dibujaObjeto(ctx,o,n,sx,reducido,ahora){
    const y=o.y+14;                       // los pies del objeto
    ctx.save();ctx.translate(sx,y);
    const marca=()=>{ctx.fillStyle='#b5f644';ctx.fillRect(SEMIANCHO-12,-40,10,3);ctx.fillStyle='#17111c';ctx.fillRect(SEMIANCHO-8,-40,2,3);};   // borde lima + muesca para soltar
    if(o.t==='caja'){
      ctx.fillStyle='#00000040';ctx.fillRect(-22,-3,44,6);
      if(n<2){ctx.fillStyle='#a8683a';ctx.fillRect(-20,-32,40,32);ctx.fillStyle='#7a4a26';ctx.fillRect(-20,-32,40,4);ctx.fillRect(-2,-32,4,32);ctx.fillStyle='#e8c07a';ctx.fillRect(-16,-24,10,3);if(n===1){ctx.strokeStyle='#17111c';ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(6,-32);ctx.lineTo(1,-20);ctx.lineTo(8,-8);ctx.stroke();}marca();}
      else{ctx.fillStyle='#7a4a26';ctx.fillRect(-20,-10,16,10);ctx.fillRect(4,-6,16,6);ctx.fillStyle='#a8683a';ctx.fillRect(-12,-16,10,6);}
    }else if(o.t==='bolsas'){
      ctx.fillStyle='#00000040';ctx.fillRect(-20,-3,40,6);
      if(n<2){ctx.fillStyle='#e9e2d0';ctx.fillRect(-18,-26,17,26);ctx.fillRect(1,-22,17,22);ctx.fillStyle='#c93a3a';ctx.fillRect(-18,-26,17,5);ctx.fillRect(1,-22,17,5);marca();}
      else{ctx.fillStyle='#e9e2d0';ctx.fillRect(-18,-6,14,6);ctx.fillRect(6,-4,12,4);ctx.fillStyle='#fff6db';ctx.fillRect(-9,-20,22,14);ctx.fillStyle='#17111c';ctx.font='bold 4px system-ui';ctx.textAlign='center';ctx.fillText('TOTAL A PAGAR',2,-14,20);ctx.fillText('UN OJO DE LA CARA',2,-8,20);}
    }else if(o.t==='cajon'||o.t==='poste'||o.t==='semaforo'){
      ctx.fillStyle='#00000040';ctx.fillRect(-22,-3,44,6);
      if(o.t==='cajon'){
        if(n<2){ctx.fillStyle='#8a6a3a';ctx.fillRect(-20,-30,40,30);ctx.fillStyle='#5e4524';ctx.fillRect(-20,-30,40,4);ctx.fillRect(-20,-16,40,3);ctx.fillStyle='#e8c07a';ctx.fillRect(-14,-24,12,4);if(n===1){ctx.strokeStyle='#17111c';ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(8,-30);ctx.lineTo(3,-18);ctx.lineTo(10,-6);ctx.stroke();}marca();}
        else{ctx.fillStyle='#5e4524';ctx.fillRect(-20,-8,16,8);ctx.fillRect(6,-5,14,5);}
      }else if(o.t==='poste'){
        ctx.fillStyle='#3a3a44';ctx.fillRect(-3,-56,6,56);
        if(n<2){ctx.fillStyle='#1d5a8a';ctx.fillRect(-22,-58,44,18);ctx.fillStyle='#fff6db';ctx.font='bold 6px system-ui';ctx.textAlign='center';ctx.fillText('SANTA LUCÍA',0,-46,40);if(n===1){ctx.strokeStyle='#17111c';ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(6,-58);ctx.lineTo(2,-48);ctx.lineTo(8,-40);ctx.stroke();}marca();}
      }else{
        ctx.fillStyle='#2d2d36';ctx.fillRect(-3,-60,6,60);
        if(n<2){ctx.fillStyle='#17111c';ctx.fillRect(-8,-60,16,34);ctx.fillStyle=n?'#4a3a3a':'#d94a3a';ctx.fillRect(-4,-56,8,8);ctx.fillStyle='#7a6a2a';ctx.fillRect(-4,-46,8,8);ctx.fillStyle='#2a5a3a';ctx.fillRect(-4,-36,8,8);if(n===1){ctx.strokeStyle='#e8e0cb';ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(8,-58);ctx.lineTo(1,-44);ctx.lineTo(8,-30);ctx.stroke();}marca();}
      }
    }else if(o.t==='tele'){
      ctx.fillStyle='#00000040';ctx.fillRect(-22,-3,44,6);
      ctx.fillStyle='#221a2a';ctx.fillRect(-20,-34,40,30);ctx.fillRect(-12,-4,24,4);
      if(n<2){
        ctx.fillStyle='#5fa9a3';ctx.fillRect(-16,-30,32,22);
        if(!reducido){for(let k=0;k<14;k++){const a=(k*37+ahora*13)%32,b=(k*17+ahora*7)%22;ctx.fillStyle=k%2?'#b8e0da':'#2f6762';ctx.fillRect(-16+a,-30+b,2,2);}}
        else{for(let k=0;k<10;k++){ctx.fillStyle=k%2?'#b8e0da':'#2f6762';ctx.fillRect(-16+(k*11)%30,-30+(k*7)%20,2,2);}}
        if(o.id==='M03'&&n===0){ctx.fillStyle='#17111c';ctx.font='bold 6px system-ui';ctx.textAlign='center';ctx.fillText('SEÑAL 18',0,-17,30);}
        ctx.fillStyle=n?'#c5762d':'#d7873a';ctx.beginPath();ctx.moveTo(14,-34);ctx.lineTo(20,-34);ctx.lineTo(20,n?-24:-28);ctx.fill();   // cuña de cobre que se desprende
        if(n===1){ctx.strokeStyle='#17111c';ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(-6,-30);ctx.lineTo(0,-19);ctx.lineTo(-4,-10);ctx.stroke();}
        marca();
      }else{ctx.fillStyle='#0a0710';ctx.fillRect(-16,-30,32,22);ctx.strokeStyle='#7d7a86';ctx.lineWidth=1;ctx.beginPath();ctx.moveTo(-14,-28);ctx.lineTo(0,-16);ctx.lineTo(10,-26);ctx.moveTo(0,-16);ctx.lineTo(8,-9);ctx.stroke();}
    }else{
      ctx.fillStyle='#00000040';ctx.fillRect(-22,-3,44,6);
      if(n<2){ctx.fillStyle='#f2efe6';ctx.fillRect(-20,-30,40,30);ctx.fillStyle='#c0272d';ctx.fillRect(-4,-26,8,22);ctx.fillRect(-11,-19,22,8);marca();if(n===1){ctx.strokeStyle='#17111c';ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(8,-30);ctx.lineTo(4,-18);ctx.lineTo(10,-8);ctx.stroke();}}
      else{ctx.fillStyle='#f2efe6';ctx.fillRect(-20,-8,18,8);ctx.fillRect(6,-5,14,5);}
    }
    ctx.restore();
  }
  function dibujaBotin(ctx,q,sx){
    const o=DECO_ID[q.id];
    ctx.save();ctx.translate(sx,q.y+14);
    ctx.fillStyle='#00000050';ctx.fillRect(-10,-2,20,5);
    if(o.k==='arma'){const A_=ARMAS[o.v];ctx.fillStyle=A_.color;ctx.save();ctx.rotate(-.5);ctx.fillRect(-14,-10,28,6);ctx.fillStyle='#17111c';ctx.fillRect(10,-10,4,6);ctx.restore();}
    else if(o.k==='peso'){ctx.fillStyle='#e8c14a';ctx.fillRect(-8,-14,16,12);ctx.fillStyle='#17111c';ctx.font='bold 9px system-ui';ctx.textAlign='center';ctx.fillText('$',0,-5);}
    else if(o.k==='pan'){ctx.fillStyle='#c98a3c';ctx.beginPath();ctx.ellipse(0,-8,12,6,-.2,0,6.3);ctx.fill();ctx.fillStyle='#8a5a22';ctx.fillRect(-6,-10,3,2);ctx.fillRect(1,-8,3,2);}
    else{ctx.fillStyle='#e0364a';ctx.beginPath();ctx.moveTo(0,-2);ctx.lineTo(-10,-11);ctx.lineTo(-5,-16);ctx.lineTo(0,-11);ctx.lineTo(5,-16);ctx.lineTo(10,-11);ctx.fill();}
    ctx.fillStyle='#ffcf61';ctx.beginPath();ctx.moveTo(0,-34);ctx.lineTo(6,-28);ctx.lineTo(0,-22);ctx.lineTo(-6,-28);ctx.fill();      // rombo oro: se recoge
    ctx.restore();
  }
  function dibujaDecorado(ctx,r){
    if(!r.deco)return;
    const ahora=Math.floor((typeof performance!=='undefined'?performance.now():0)/110);
    for(const o of DECO){const sx=Math.round(o.x-r.cam);if(sx>-60&&sx<1020)dibujaObjeto(ctx,o,estadoDeco(r,o.id),sx,!!r.reducido,ahora);}
    for(const q of r.deco.b){const sx=Math.round(q.x-r.cam);if(sx>-30&&sx<990)dibujaBotin(ctx,q,sx);}
  }
  function back(ctx,r,art){
    const center=r.cam+480;
    ctx.save();
    // Un plano lejano por hito. El siguiente entra desde la derecha y
    // vuelve a salir por el mismo punto si el jugador retrocede.
    for(let i=0;i<views.length;i++){
      const [start,tile]=views[i],end=views[i+1]?.[0]??length;
      const x=Math.round(480+(start-center)*1.12);
      const right=Math.round(480+(end-center)*1.12);
      if(x>=960||right<=0)continue;
      const img=tile===-2?art[5]:tile===-1?art[0]:art[4];
      const sx=tile<0?0:(tile%2)*768+3,sy=tile<0?0:Math.floor(tile/2)*512+3;
      const w=tile<0?img.width:762,h=tile===-2?621:tile===-1?img.height:506;
      const t=Math.min(1,Math.max(0,(center-start)/(end-start)));
      const ratio=tile===3 ? .5 : t;
      ctx.save();
      ctx.beginPath();ctx.rect(x,0,right-x,540);ctx.clip();
      ctx.drawImage(img,sx+w*.22*ratio,sy,w*.78,h,0,0,960,540);
      ctx.restore();
    }
    // El pavimento se mueve uno a uno con los pies y une los seis fondos.
    const origin=Math.round(r.cam);
    for(let n=Math.floor(origin/480);n*480<origin+960;n++){
      ctx.save();
      ctx.translate(n*480-origin+(n%2?480:0),0);
      if(n%2)ctx.scale(-1,1);
      ctx.drawImage(art[4],38,397,450,112,0,394,480,146);
      ctx.restore();
    }
    ctx.fillStyle='#362039';ctx.fillRect(0,392,960,4);
    ctx.fillStyle='#dc906e';ctx.fillRect(0,396,960,2);
    for(const [start,,title] of views){
      const x=Math.round(480+(start-center)*1.12);
      if(start && x>-120 && x<1080)divider(ctx,x,title);
    }
    // R13: objetos del paisaje (parallax de los fondos): el letrero de BCD y el muro de portadas
    for(const [wx,fn] of [[BCD.x,bcd],[MURO.x,muro]]){
      const sx=Math.round(480+(wx-center)*1.12);
      if(sx>-460&&sx<1000)fn(ctx,sx);
    }
    const shade=ctx.createLinearGradient(0,0,0,540);
    shade.addColorStop(0,'#0f082c80');shade.addColorStop(.38,'#13072710');shade.addColorStop(1,'#1508267a');
    ctx.fillStyle=shade;ctx.fillRect(0,0,960,540);
    for(let x=-(origin%158);x<960;x+=158){
      ctx.fillStyle='#1b1424aa';ctx.fillRect(x,492,151,4);
      ctx.fillStyle='#d8916977';ctx.fillRect(x,489,151,3);
      ctx.fillStyle='#e7bb96aa';ctx.fillRect(x+21,506,52,5);
    }
    dibujaDecorado(ctx,r);
    if(r.stairs>75){
      ctx.globalAlpha=Math.min(1,(r.stairs-75)/21);
      ctx.drawImage(art[5],0,art[5].height/2+1,art[5].width,art[5].height/2-2,0,0,960,540);
    }
    ctx.restore();
  }
  function front(ctx,r){
    if(r.stairs>75)return;
    ctx.save();
    for(let x=155-Math.round(r.cam*1.17%550);x<1000;x+=550){
      ctx.fillStyle='#110e21';ctx.fillRect(x,481,20,59);ctx.fillRect(x-3,477,26,8);
      ctx.fillStyle='#db9058';ctx.fillRect(x,488,20,4);
      ctx.fillStyle='#835157';ctx.fillRect(x+3,497,3,43);
    }
    ctx.restore();
  }
  // Como suben las oleadas: por el canto de la pantalla, alternando lado.
  // Vivia en `spawn()`, y ahi no podia ser de otra manera para un vagon.
  function wave(r,n,side,steps){
    const group=(sectors[r.safe.index].waves[n-1]||[]).slice();
    // R16: la decision se CONGELA al cerrarse la puerta (primera oleada de la plaza): si el semaforo ya cayo,
    // el pesado de la segunda oleada es el blindado. Mismo total de rivales; nunca se suma otro.
    if(sectors[r.safe.index].id==='plaza'){
      if(n===1||r.blindado===undefined)r.blindado=(r.deco?.e?.P01===2);
      if(n===2&&r.blindado){const i=group.indexOf('heavy');if(i>=0)group[i]='blindado';}
    }
    return group.map((role,i)=>({role,edge:i%2&&r.safe.index? -side:side,
      at:steps+[0,36,94,135][i],y:[408,450,390,429][i]}));
  }
  function pista(r,tactil){
    if(r.stairs)return 'LÍNEA 1   /   DIRECCIÓN SAN PABLO';
    if(r.safe.index===5)return 'ENTRA AL METRO   ▸';
    // R13: la pista de la ruta tambien existe SIN audio
    if(r.safe.index===2)return 'LA ESTÁTICA SE VUELVE UN PULSO   /   SIGUE AL ORIENTE  ▸';
    if(r.safe.index===3)return 'RE · LA · FA   /   LA SEÑAL SIGUE EN EL PARQUE  ▸';
    return tactil?'PALANCA   /   AVANZA A LA DERECHA  ▸':'AVANZA CON D O FLECHA DERECHA  ▸';
  }
  function aviso(r,sector){
    // El Kioskito: 260 pasos, dos mitades, descartable sin inmovilizar. La flecha sigue hacia el oriente.
    if(sector.id==='kiosco')return ['VENDEDOR   /   ¡OIGA! LA SEÑAL SALE DE LA GRAN FONDA GRAN  ▸',260,'VENDEDOR   /   METRO BAQUEDANO → LOS HÉROES → LÍNEA 2  ▸'];
    const next=sectors[r.safe.index];
    return [next?'PASO LIBRE   /   '+next.name.toUpperCase()+'  ▸':'BAJA AL METRO  ▸',110];
  }
  const avance=(r,player)=>(r.cam+player.x)/length;
  return {id:'alameda',etapa:1,sectors,get,length,load,save,create,travel,golpeObjeto,recoger,soltarBaston,ofertas,tomarArma,armas:ARMAS,limpiarArma,vuelto,vueltoCompleto,fotografiar,decorado:DECO,VUELTO_MAX,limpiarDeco,visible,gam,portadas:PORTADAS,muro:MURO,bcd:BCD,
    back,front,wave,pista,aviso,avance,
    assets:['ruta05','hitos05'],music:'cerro',title:'ALAMEDA',
    aria:'Campaña de la Alameda',goal:'Avanza hasta el Metro Baquedano',
    salida:{x:480,y:345},sigue:'metro',bono:true,conserva:false,
    final:['STAGE 1 CLEAR','RUMBO AL METRO   /   EL TREN TE ESPERA','LÍNEA 1  ▸']};
})();
