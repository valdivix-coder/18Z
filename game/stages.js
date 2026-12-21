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
  /* La multitienda ficticia: fachada de verdad, con la vitrina ya rota y los televisores delante. */
  function bcd(ctx,x){
    const w=258,y=176,h=214;
    ctx.save();ctx.translate(x-52,y);
    ctx.fillStyle='#140d1c';ctx.fillRect(-4,-4,w+8,h+8);
    ctx.fillStyle='#4a3a55';ctx.fillRect(0,0,w,h);ctx.fillStyle='#6c5878';ctx.fillRect(0,0,w,3);ctx.fillStyle='#34283e';ctx.fillRect(w-8,0,8,h);
    ctx.fillStyle='#140d1c';ctx.fillRect(8,8,w-16,46);ctx.fillStyle='#d4a82a';ctx.fillRect(11,11,w-22,40);ctx.fillStyle='#f3d160';ctx.fillRect(11,11,w-22,4);ctx.fillStyle='#9a7418';ctx.fillRect(11,46,w-22,5);
    ctx.textAlign='center';ctx.fillStyle='#17111c';ctx.font='31px Bungee, sans-serif';ctx.fillText('BCD',64,43);
    ctx.font='11px Bungee, sans-serif';ctx.fillText('MULTITIENDA',172,29,124);ctx.font='9px Bungee, sans-serif';ctx.fillText('TODO EN 48 CUOTAS',172,43,124);
    ctx.fillStyle='#0c0710';ctx.fillRect(8,60,w-16,34);ctx.fillStyle='#ff6a48';ctx.font='11px Bungee, sans-serif';
    palabras(ctx,BCD.texto,w-30,2).forEach((l,k)=>ctx.fillText(l,w/2,74+k*14,w-26));
    // interior y repisas; despues los restos de vidrio
    ctx.fillStyle='#140d1c';ctx.fillRect(8,100,w-16,h-108);ctx.fillStyle='#241a35';ctx.fillRect(12,104,w-24,h-116);
    ctx.fillStyle='#3a2b4c';for(const q of [134,164])ctx.fillRect(12,q,w-24,5);
    for(const [a,b,c,d,e] of [[26,116,20,18,'#5b4470'],[60,120,30,14,'#3f5570'],[120,113,16,21,'#70455a'],[176,118,34,16,'#4a4470'],[40,147,34,17,'#70455a'],[104,150,22,14,'#5b4470'],[150,145,18,19,'#3f5570'],[204,149,26,15,'#70455a']]){ctx.fillStyle=e;ctx.fillRect(a,b,c,d);}
    ctx.fillStyle='#a9dcd52e';ctx.fillRect(12,104,w-24,h-116);
    for(const t of [[[12,104],[70,104],[44,122],[30,150],[12,138]],[[w-12,104],[w-76,104],[w-58,128],[w-34,132],[w-12,170]],[[12,h-12],[12,h-46],[28,h-30],[50,h-12]],[[w-12,h-12],[w-12,h-38],[w-34,h-26],[w-58,h-12]]]){
      ctx.beginPath();t.forEach(([a,b],i)=>i?ctx.lineTo(a,b):ctx.moveTo(a,b));ctx.closePath();ctx.fillStyle='#b9e6e24d';ctx.fill();ctx.strokeStyle='#d9f7f4b0';ctx.lineWidth=1.5;ctx.stroke();}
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
  /* Pieza con contorno, luz arriba y sombra abajo: el mismo trazo grueso de los sprites del juego. */
  const TINTA='#140d1c';
  function pieza(ctx,x,y,w,h,base,luz,sombra){
    ctx.fillStyle=TINTA;ctx.fillRect(x-2,y-2,w+4,h+4);
    ctx.fillStyle=base;ctx.fillRect(x,y,w,h);
    if(sombra){ctx.fillStyle=sombra;ctx.fillRect(x,y+h*.72,w,h*.28);ctx.fillRect(x+w-3,y,3,h);}
    if(luz){ctx.fillStyle=luz;ctx.fillRect(x,y,w,3);ctx.fillRect(x,y,2,h*.7);}
  }
  function poligono(ctx,pts,color,borde=2){
    ctx.beginPath();pts.forEach(([x,y],i)=>i?ctx.lineTo(x,y):ctx.moveTo(x,y));ctx.closePath();
    if(borde){ctx.lineJoin='round';ctx.lineWidth=borde*2;ctx.strokeStyle=TINTA;ctx.stroke();}
    ctx.fillStyle=color;ctx.fill();
  }
  function grieta(ctx,pts,color=TINTA,ancho=3){
    ctx.strokeStyle=color;ctx.lineWidth=ancho;ctx.lineJoin='miter';
    ctx.beginPath();pts.forEach(([x,y],i)=>i?ctx.lineTo(x,y):ctx.moveTo(x,y));ctx.stroke();
  }
  function rotulo(ctx,str,x,y,size,color,max){
    ctx.font=size+'px Bungee, sans-serif';ctx.textAlign='center';ctx.fillStyle=color;ctx.fillText(str,x,y,max);
  }
  /* El arma, con la empuñadura en (0,0) y la punta hacia +x. La misma pieza en la mano y en el suelo.
     `usos` apaga las luces del semaforo: la primera al primer impacto y la segunda al ultimo. */
  function dibujaArma(ctx,id,usos=9){
    if(id==='bate'){
      poligono(ctx,[[-10,-4],[-6,-5],[-5,-3],[24,-4],[52,-8],[74,-9],[80,-5],[80,5],[74,9],[52,8],[24,4],[-5,3],[-6,5],[-10,4]],'#c98f4e');
      ctx.fillStyle='#efc27e';ctx.fillRect(26,-4,50,3);
      ctx.fillStyle='#8a552a';ctx.fillRect(40,4,36,3);
      ctx.fillStyle='#b8323c';for(let x=-4;x<20;x+=6)ctx.fillRect(x,-3,4,6);
      ctx.fillStyle='#7d1f2a';ctx.fillRect(62,-6,4,6);ctx.fillRect(68,-1,5,4);
    }else if(id==='letrero'){
      pieza(ctx,-10,-3,56,6,'#8d93a3','#c9d0dc','#565b6b');
      pieza(ctx,42,-15,66,30,'#1b57a0','#5d9be0','#123a70');
      ctx.strokeStyle='#eef4ff';ctx.lineWidth=2;ctx.strokeRect(45,-12,60,24);
      rotulo(ctx,'SANTA',75,-1,10,'#fff',54);rotulo(ctx,'LUCÍA',75,9,10,'#fff',54);
    }else if(id==='semaforo'){
      pieza(ctx,-12,-4,50,8,'#6d7280','#aab0bf','#3f4350');
      pieza(ctx,34,-14,76,28,'#2b2e38','#5a5f70','#1a1c23');
      [['#ff4a3a','#4a1e1e'],['#ffc93a','#4a3c1a'],['#4be07a','#1c4029']].forEach(([on,off],i)=>{
        const viva=i===0?usos>=2:i===1?usos>=1:true;
        ctx.fillStyle=TINTA;ctx.beginPath();ctx.arc(48+i*24,0,11,0,7);ctx.fill();
        ctx.fillStyle=viva?on:off;ctx.beginPath();ctx.arc(48+i*24,0,8,0,7);ctx.fill();
        if(viva){ctx.fillStyle='#ffffffb0';ctx.fillRect(44+i*24,-5,4,3);}
      });
      grieta(ctx,[[-12,-2],[-20,-8]],'#d08a3a',2);grieta(ctx,[[-12,2],[-19,7]],'#4bb0e0',2);
    }else if(id==='baston'){
      pieza(ctx,-10,-4,26,8,'#23262f','#4f5666','#12141a');
      pieza(ctx,16,-3,26,6,'#8a93a5','#d5dcea','#545c6d');
      pieza(ctx,42,-2,26,4,'#aab3c4','#eef3fb','#6a7283');
      ctx.fillStyle=TINTA;ctx.beginPath();ctx.arc(70,0,6,0,7);ctx.fill();
      ctx.fillStyle='#d5dcea';ctx.beginPath();ctx.arc(70,0,4,0,7);ctx.fill();
    }
  }
  function dibujaObjeto(ctx,o,n,sx,reducido,ahora){
    const roto=n===2,g=n===1;
    ctx.save();ctx.translate(sx,o.y+14);                       // los pies del objeto
    ctx.fillStyle='#120c1e90';ctx.beginPath();ctx.ellipse(0,0,o.t==='poste'||o.t==='semaforo'?22:38,6,0,0,7);ctx.fill();
    // borde lima + muesca: se puede soltar
    const marca=(y,w)=>{ctx.strokeStyle='#b5f644';ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(-w,y+9);ctx.lineTo(-w,y);ctx.lineTo(-w+12,y);ctx.moveTo(w-12,y);ctx.lineTo(w,y);ctx.lineTo(w,y+9);ctx.stroke();
      ctx.fillStyle='#b5f644';ctx.beginPath();ctx.moveTo(-6,y-5);ctx.lineTo(6,y-5);ctx.lineTo(0,y+3);ctx.fill();
      if(g){ctx.fillRect(w-3,y+14,6,6);}};
    if(o.t==='caja'||o.t==='cajon'){
      const c=o.t==='caja'?['#b57743','#e0a56a','#7c4a28']:['#8c7144','#c2a36b','#5a4526'];
      if(!roto){
        pieza(ctx,-30,-50,60,50,...c);
        ctx.fillStyle=c[2];ctx.fillRect(-30,-34,60,3);ctx.fillRect(-30,-17,60,3);
        ctx.fillStyle=c[1];ctx.fillRect(-28,-48,7,46);ctx.fillRect(21,-48,7,46);
        ctx.fillStyle=TINTA;for(const y of [-44,-28,-10]){ctx.fillRect(-26,y,3,3);ctx.fillRect(23,y,3,3);}
        if(o.t==='caja'){ctx.fillStyle='#f3e3bd';ctx.fillRect(-17,-40,34,20);rotulo(ctx,'FERIA',0,-26,9,'#7a1f24',30);}
        else{ctx.save();ctx.translate(-20,-54);ctx.rotate(-.12);ctx.scale(.62,.62);dibujaArma(ctx,'bate');ctx.restore();}
        if(g)grieta(ctx,[[10,-50],[2,-36],[12,-24],[4,-8]]);
        marca(-60,37);
      }else{
        ctx.save();ctx.rotate(-.12);pieza(ctx,-34,-10,34,8,...c);ctx.restore();
        ctx.save();ctx.translate(18,-6);ctx.rotate(.35);pieza(ctx,-14,-6,30,8,...c);ctx.restore();
        poligono(ctx,[[-10,-2],[-4,-20],[2,-2]],c[1]);
      }
    }else if(o.t==='bolsas'){
      const bolsa=(x,w,h)=>{poligono(ctx,[[x,0],[x-2,-h*.6],[x+3,-h],[x+w-3,-h],[x+w+2,-h*.6],[x+w,0]],'#ece7dc');
        ctx.fillStyle='#c9c2b4';ctx.fillRect(x+w-7,-h*.8,5,h*.78);ctx.fillStyle='#c8323a';ctx.fillRect(x+4,-h*.62,w-12,11);
        ctx.strokeStyle=TINTA;ctx.lineWidth=3;ctx.beginPath();ctx.arc(x+w/2,-h,7,Math.PI,0);ctx.stroke();};
      if(!roto){
        poligono(ctx,[[-22,-34],[-30,-62],[-24,-64],[-14,-36]],'#d79a4e');poligono(ctx,[[14,-30],[20,-54],[28,-50],[22,-28]],'#5d9a3c');
        bolsa(-32,32,42);bolsa(2,30,36);marca(-72,37);
      }else{
        poligono(ctx,[[-36,0],[-30,-9],[-6,-6],[-2,0]],'#ece7dc');poligono(ctx,[[6,0],[12,-7],[32,-4],[36,0]],'#d8d2c4');
        ctx.save();ctx.translate(2,-10);ctx.rotate(-.05);
        poligono(ctx,[[-32,-42],[32,-42],[32,0],[24,-4],[16,0],[8,-4],[0,0],[-8,-4],[-16,0],[-24,-4],[-32,0]],'#fffdf2');
        rotulo(ctx,'TOTAL A PAGAR',0,-31,8,'#17111c',58);rotulo(ctx,'UN OJO',0,-19,11,'#a81f2b',56);rotulo(ctx,'DE LA CARA',0,-8,8,'#17111c',56);
        ctx.restore();
      }
    }else if(o.t==='poste'){
      pieza(ctx,-4,roto?-118:-168,8,roto?118:168,'#6d7280','#aab0bf','#3f4350');pieza(ctx,-11,-8,22,8,'#4a4e5b','#7d8394','#2c2f39');
      if(!roto){
        ctx.save();ctx.translate(0,-150);if(g)ctx.rotate(.16);
        pieza(ctx,-48,-20,96,34,'#1b57a0','#5d9be0','#123a70');ctx.strokeStyle='#eef4ff';ctx.lineWidth=2;ctx.strokeRect(-44,-16,88,26);
        rotulo(ctx,'SANTA LUCÍA',0,3,12,'#fff',82);
        if(g)grieta(ctx,[[22,-20],[14,-8],[24,2],[16,14]],'#dbe9ff',2);
        ctx.restore();marca(-182,56);
      }else{poligono(ctx,[[-4,-118],[-1,-128],[2,-120],[5,-126],[4,-118]],'#aab0bf');}
    }else if(o.t==='semaforo'){
      ctx.save();if(!roto)ctx.rotate(.05);
      pieza(ctx,-5,roto?-54:-96,10,roto?54:96,'#6d7280','#aab0bf','#3f4350');pieza(ctx,-13,-8,26,8,'#4a4e5b','#7d8394','#2c2f39');
      if(!roto){
        pieza(ctx,-15,-172,30,78,'#2b2e38','#5a5f70','#1a1c23');
        [['#ff4a3a','#4a1e1e'],['#ffc93a','#4a3c1a'],['#4be07a','#1c4029']].forEach(([on,off],i)=>{
          ctx.fillStyle=TINTA;ctx.beginPath();ctx.arc(0,-158+i*25,11,0,7);ctx.fill();
          ctx.fillStyle=i===0||!g?on:off;ctx.beginPath();ctx.arc(0,-158+i*25,8,0,7);ctx.fill();
        });
        if(g)grieta(ctx,[[-6,-96],[3,-84],[-4,-72],[5,-60]]);
        ctx.restore();ctx.save();marca(-186,26);
      }else{grieta(ctx,[[0,-54],[-8,-68],[-2,-74]],'#d08a3a',2);grieta(ctx,[[2,-54],[9,-66],[5,-76]],'#4bb0e0',2);}
      ctx.restore();
    }else if(o.t==='tele'){
      pieza(ctx,-30,-52,60,48,'#3a3143','#63576f','#211a29');ctx.fillStyle=TINTA;ctx.fillRect(-20,-4,8,6);ctx.fillRect(12,-4,8,6);
      if(!roto){
        ctx.fillStyle='#3d8f8a';ctx.fillRect(-25,-47,40,36);
        const f=reducido?0:ahora;
        for(let k=0;k<46;k++){const a=((k*37+f*13)%20)*2,q=((k*17+f*7)%18)*2;ctx.fillStyle=k%3?'#a9dcd5':'#1f5450';ctx.fillRect(-25+a,-47+q,2+(k%2)*2,2);}
        ctx.fillStyle='#d6fff655';ctx.fillRect(-25,-47,40,4);
        ctx.fillStyle='#17111c';ctx.fillRect(19,-45,7,7);ctx.fillRect(19,-34,7,7);ctx.fillStyle='#8d8399';for(let y=-23;y<-10;y+=4)ctx.fillRect(18,y,9,2);
        if(o.id==='M03'){ctx.fillStyle='#0d1f1e';ctx.fillRect(-25,-37,40,15);rotulo(ctx,'SEÑAL 18',-5,-26,8,'#d6fff6',38);}
        ctx.save();if(g){ctx.translate(26,-46);ctx.rotate(.5);ctx.translate(-26,50);}poligono(ctx,[[16,-54],[32,-54],[32,-38]],'#d7873a');ctx.restore();   // cuña de cobre que se desprende
        if(g)grieta(ctx,[[-18,-47],[-8,-34],[-14,-26],[2,-12]],'#0a0710');
        marca(-62,37);
      }else{
        ctx.fillStyle='#0a0710';ctx.fillRect(-25,-47,40,36);
        poligono(ctx,[[-25,-47],[-12,-47],[-20,-32]],'#4d6b6b',0);poligono(ctx,[[15,-11],[2,-11],[15,-24]],'#3a5353',0);
        grieta(ctx,[[-25,-20],[-8,-30],[15,-44]],'#8aa5a5',1.5);grieta(ctx,[[-8,-30],[-2,-11]],'#8aa5a5',1.5);
      }
    }else{                                                     // botiquin
      if(!roto){
        pieza(ctx,-30,-46,60,44,'#eef0ea','#ffffff','#b3b9b4');ctx.strokeStyle=TINTA;ctx.lineWidth=4;ctx.beginPath();ctx.arc(0,-47,10,Math.PI,0);ctx.stroke();
        ctx.fillStyle='#c8232f';ctx.fillRect(-6,-39,12,30);ctx.fillRect(-15,-30,30,12);
        if(g)grieta(ctx,[[18,-46],[10,-32],[20,-20],[12,-4]]);
        marca(-66,37);
      }else{pieza(ctx,-32,-12,34,12,'#eef0ea','#ffffff','#b3b9b4');ctx.save();ctx.translate(18,-8);ctx.rotate(-.5);pieza(ctx,-14,-6,30,10,'#eef0ea','#fff','#b3b9b4');ctx.fillStyle='#c8232f';ctx.fillRect(-3,-5,6,8);ctx.restore();}
    }
    ctx.restore();
  }
  function dibujaBotin(ctx,q,sx){
    const o=DECO_ID[q.id];
    ctx.save();ctx.translate(sx,q.y+14);
    ctx.fillStyle='#120c1e90';ctx.beginPath();ctx.ellipse(0,0,o.k==='arma'?40:18,5,0,0,7);ctx.fill();
    if(o.k==='arma'){ctx.save();ctx.translate(-32,-10);ctx.rotate(-.1);ctx.scale(.8,.8);dibujaArma(ctx,o.v);ctx.restore();}
    else if(o.k==='peso'){
      ctx.save();ctx.rotate(-.08);pieza(ctx,-20,-22,40,18,'#3f9a63','#8fdba5','#27683f');ctx.restore();
      ctx.save();ctx.translate(2,-3);pieza(ctx,-20,-18,40,18,'#4bab6f','#a6ebba','#2e774a');rotulo(ctx,'$'+o.v,0,-4,12,'#0f2417',36);ctx.restore();
    }else if(o.k==='pan'){
      ctx.fillStyle=TINTA;ctx.beginPath();ctx.ellipse(-8,-11,14,11,0,0,7);ctx.ellipse(9,-11,14,11,0,0,7);ctx.fill();
      ctx.fillStyle='#d99a4c';ctx.beginPath();ctx.ellipse(-8,-11,12,9,0,0,7);ctx.fill();ctx.beginPath();ctx.ellipse(9,-11,12,9,0,0,7);ctx.fill();
      ctx.fillStyle='#f4cf8b';ctx.fillRect(-15,-18,10,3);ctx.fillRect(4,-18,10,3);ctx.fillStyle='#9a5f28';ctx.fillRect(0,-19,2,16);ctx.fillRect(-18,-10,36,2);
    }else{
      poligono(ctx,[[0,0],[-18,-17],[-18,-26],[-11,-31],[-4,-30],[0,-25],[4,-30],[11,-31],[18,-26],[18,-17]],'#e0364a');
      ctx.fillStyle='#ff9aa6';ctx.fillRect(-12,-26,7,4);
    }
    poligono(ctx,[[0,-58],[8,-49],[0,-40],[-8,-49]],'#ffcf61');ctx.fillStyle='#fff3c4';ctx.fillRect(-2,-53,3,5);      // rombo oro: se recoge
    ctx.restore();
  }
  function dibujaDecorado(ctx,r){
    if(!r.deco)return;
    const ahora=Math.floor((r.paso||0)/7);        // reloj de JUEGO: en pausa la estatica se detiene
    for(const o of DECO){const sx=Math.round(o.x-r.cam);if(sx>-80&&sx<1040)dibujaObjeto(ctx,o,estadoDeco(r,o.id),sx,!!r.reducido,ahora);}
    for(const q of r.deco.b){const sx=Math.round(q.x-r.cam);if(sx>-60&&sx<1020)dibujaBotin(ctx,q,sx);}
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
    // (BCD va pegada al suelo, uno a uno con los pies: los televisores estan delante de SU vitrina)
    for(const [wx,fn,k] of [[BCD.x,bcd,1],[MURO.x,muro,1.12]]){
      const sx=Math.round(480+(wx-center)*k);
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
  return {id:'alameda',etapa:1,sectors,get,length,load,save,create,travel,golpeObjeto,recoger,soltarBaston,ofertas,tomarArma,dibujaArma,armas:ARMAS,limpiarArma,vuelto,vueltoCompleto,fotografiar,decorado:DECO,VUELTO_MAX,limpiarDeco,visible,gam,portadas:PORTADAS,muro:MURO,bcd:BCD,
    back,front,wave,pista,aviso,avance,
    senal:{cerro:{tipo:'pulso'},plaza:{tipo:'motivo',claridad:0}},
    assets:['ruta05','hitos05'],music:'cerro',title:'ALAMEDA',
    aria:'Campaña de la Alameda',goal:'Avanza hasta el Metro Baquedano',
    salida:{x:480,y:345},sigue:'metro',bono:true,conserva:false,
    final:['STAGE 1 CLEAR','RUMBO AL METRO   /   EL TREN TE ESPERA','LÍNEA 1  ▸']};
})();
