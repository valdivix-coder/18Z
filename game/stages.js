// 18Z · La posición del jugador en el mundo equivale a cámara + x de pantalla.
const Alameda=(()=>{
  // B141: quien no llega caminando por el borde sale de la calle misma (game/entradas.js): el tendido y la tapa se ven desde antes.
  const {SALE}=Entradas;
  const map=[
    ['moneda','La Moneda',1600,570,0,[['walk','walk','walk'],['walk',SALE('walk','suelo',840,446),'walk']]],
    // B142: 1.200 más de calle, con la Casa Central y San Francisco. La pelea del Centro es frente a la Universidad de Chile, donde está la estatua viviente.
    ['kiosco','Centro',2600,650,1,[['walk',SALE('walk','suelo',2620,446),'walk','walk'],['walk','heavy',SALE('walk','tapa',2130,440),'walk']]],
    ['cerro','Santa Lucía',1800,500,-1,[['walk','runner',SALE('walk','techo',4930,430),'walk','walk'],['heavy',SALE('walk','techo',4810,414),'runner','walk','walk']]],
    ['plaza','Plaza Baquedano',2200,1170,2,[['walk','runner',SALE('walk','suelo',7390,446),'walk',SALE('heavy','suelo',6970,410)],['heavy',SALE('walk','tapa',7180,440),'runner','walk','runner'],['runner','walk','heavy','runner','walk','walk']]],
    ['metro','Metro Baquedano',1100,410,3,[['walk','runner',SALE('walk','suelo',8890,448),'heavy','walk','runner'],['paco',SALE('walk','tapa',8530,446,200),SALE('walk','suelo',9010,408,420),'walk']]]
  ];
  // B145 · Entre puerta y puerta, una pantalla más (game/cercos.js). Van donde la calle quedaba vacía, lejos de lo que hay que leer.
  const CERCOS=Cercos.lista([
    [1,1400,['walk',SALE('walk','ventana',1585,428),'runner']],      // B157: uno de los tres sale por la vitrina rota de los volantines
    [2,3060,['walk','runner',SALE('walk','suelo',3390,446)]],
    [2,3890,['heavy','walk','runner','walk']],
    [3,5500,['walk',SALE('walk','tapa',5740,440),'runner','walk']],
    [3,6330,['runner','walk','heavy','walk']],
    [4,7890,['walk','runner','walk','runner']]
  ]);
  // Las bajas que puede traer un control de cada tramo: desde las de antes de la B141, que eran menos, hasta las de ahora.
  const BAJAS=[[0,3,7,13,20,23],map.reduce((v,m,i)=>[...v,v.at(-1)+m[5].flat().length+Cercos.gente(CERCOS,i)],[0])];
  let length=0;
  const sectors=map.map(([id,name,width,gate,tile,waves],i)=>{
    const start=length;
    length+=width;
    return {id,name,start,width,gate:start+gate,tile,waves,exit:map[i+1]?.[0]||'clear',
      floor:[381,467],music:'cerro'};
  });
  const get=id=>sectors.find(s=>s.id===id)??null;
  const BOCA=8738;      // centro de la escalera del Metro en el dibujo
  const last=sectors.length-1,limit=length-960;
  const ASSETS=['alameda-oriente-02','alameda-comercio','alameda-centro-02','calle-01','publico-01','alameda-chile-02','estatua-03','alcantarilla-01','v17-01','alameda-uc-01'];
  const key='18z.run.v1.',MAPA=2,CORRE=1200;      // `mapa` 2: la calle de la B142. Lo que un control viejo dejó tirado más allá de la Biblioteca se corre con ella
  const memory=new Map();
  function fresh(id){
    return {version:1,id,index:0,hp:100,lives:3,kills:0,score:0,elapsed:0,best:0,assist:false,mapa:MAPA};
  }
  function load(id){
    try{
      const s=memory.has(id)?memory.get(id):JSON.parse(localStorage.getItem(key+id));
      const integer=(x,a,b)=>Number.isInteger(x)&&x>=a&&x<=b;
      if(s?.version===1&&s.id===id&&integer(s.index,0,5)&&integer(s.hp,1,100)&&integer(s.lives,1,3)
        &&integer(s.score,0,99000)&&integer(s.best,0,200)&&typeof s.assist==='boolean'
        &&Number.isFinite(s.elapsed)&&s.elapsed>=0&&s.elapsed<86400
        &&integer(s.kills,BAJAS[0][s.index],BAJAS[1][s.index])){
        const r={...s};if(r.mapa!==MAPA){if(Array.isArray(r.deco?.b))r.deco={...r.deco,b:r.deco.b.map(q=>q?.x>=1900?{...q,x:q.x+CORRE}:q)};r.mapa=MAPA;}
        if(!Number.isInteger(r.propina)||r.propina<1||r.propina>4)delete r.propina;      // B142: billetes dejados a la estatua
        if(r.papel!==true)delete r.papel;if(r.comio!==true)delete r.comio;
        if(!Number.isInteger(r.visita)||!Aliados.valida(r.visita,VISITA.plazas))delete r.visita;      // F03: el tramo sorteado; sin el, se sortea de nuevo
        if(r.cobre!==true)delete r.cobre;                       // F02: el casco ya se tomo
        if(r.eq!==undefined){const e=Equipo.sanear(r.eq);if(e?.tipo==='cobre')r.eq=e;else delete r.eq;}      // en la Alameda no hay otro equipo
        return r;
      }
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
  function create(id,resume,semilla){                         // `semilla`: solo el laboratorio de PRUEBAS
    const safe=semilla?{...fresh(id),...semilla}:(resume&&load(id))||fresh(id);
    const world=safe.index?sectors[safe.index-1].gate+15:230;
    const cam=Math.max(0,world-390);
    // `via` dice de qué pata es esta partida. Sin él, el camino de error
    // (`open(hero, route.via)`) reabria la campaña como pelea suelta: la
    // Alameda era la única que no se nombraba, y lo que no se nombra se lee
    // como «no hay campaña».
    // R14: el bloque del decorado es opcional y versionado; si no cuadra se descarta y la partida sigue
    if(safe.arma!==undefined){const a=limpiarArma(safe.arma);if(a)safe.arma=a;else delete safe.arma;}
    safe.visita??=Aliados.sortea(VISITA.plazas,safe.index);
    const deco=limpiarDeco(safe.deco);
    if(!deco.c.length&&!deco.b.length&&!Object.keys(deco.e).length)delete safe.deco;
    return {via:'alameda',safe,cam,x:world-cam,locked:false,wait:0,stairs:0,banner:0,
      volatile:false,chain:0,killStep:-9999,deco,estatua:Estatua.nueva(),propina:safe.propina||0,tomadas:new Set(safe.cobre?[COBRE.id]:[])};
  }
  function travel(r,player){
    const world=r.cam+player.x;
    const diff=world-r.cam-390;
    const move=Math.sign(diff)*Math.max(0,Math.abs(diff)-40)*(1-Math.exp(-8/60));
    r.cam=Math.min(limit,Math.max(0,r.cam+move));
    player.x=world-r.cam;
    const gate=sectors[r.safe.index]?.gate;
    if(Cercos.llega(CERCOS,r,world))return true;
    if(world>=gate){r.locked=true;return true;}
    if(r.respiro>0)r.respiro--;       // tras leer, un momento en la calle: que se vea adónde ir
    else if(r.safe.index>last&&r.safe.papel&&(world>=limit+520||(Math.abs(world-BOCA)<72&&player.y<404)))r.stairs=1;      // sin leer el papel no se baja: nadie sabría adónde ir
    return false;
  }
  // Tramos en coordenadas de mundo. El último acaba en length. El atlas central
  // contiene palacio, biblioteca y cerro. El oriental contiene GAM, plaza y Metro.
  // B157: la Casa Central de la Católica va entre el GAM y la plaza, sin alargar la calle: la plaza empieza después, porque su dibujo es más corto que su tramo.
  // [inicio, nombre del HUD, cruce, índice de arte, y de origen, alto de origen, ancho en pantalla (si no es el del tramo)]
  const views=[
    [0,'La Moneda','',6,2,413],
    [1080,'Galería BCD','Paseo Ahumada',5,2,474],
    [1620,'Universidad de Chile','Arturo Prat',9,0,413],
    [2820,'Biblioteca Nacional','Mac Iver',6,420,423],
    [4500,'Santa Lucía','Santa Lucía',6,849,402],
    [5200,'El Kioskito','José V. Lastarria',5,483,474],
    [5860,'GAM','José R. Gutiérrez',4,2,413,820],
    [6560,'Universidad Católica','Portugal',13,0,413],
    [7110,'Plaza Baquedano','Vicuña Mackenna',4,420,410],
    [8200,'Metro Baquedano','Providencia',4,837,414]
  ];
  function tramo(x){return views.reduce((a,b)=>x>=b[0]?b:a);}
  function gam(center){return tramo(center)[1]==='GAM';}
  function lugar(x){return tramo(x)[1];}
  function visible(r){
    return sectors.findIndex(s=>r.cam+480<s.start+s.width);
  }
  // Las placas están en los postes que separan los fondos. El color de
  // combinación acompaña al número para que la lectura no dependa del color.
  const estaciones=[
    [924,'La Moneda'],[2290,'Universidad de Chile','3','#8d4829'],
    [4370,'Santa Lucía'],[6646,'Universidad Católica'],[9050,'Baquedano','5','#08794d']
  ];
  function poste(ctx,x,calle){
    ctx.save();ctx.translate(x,0);
    ctx.fillStyle='#140f24';ctx.fillRect(-8,0,16,396);
    ctx.fillStyle='#694960';ctx.fillRect(-6,0,3,390);
    ctx.fillStyle='#c28a69';ctx.fillRect(5,0,1,390);
    for(const y of [70,160,208,324,378])pieza(ctx,-11,y,22,7,'#483448','#e2a258','#231930');
    const w=Math.max(140,calle.length*10+36);
    pieza(ctx,-w/2,125,w,44,'#17213a','#f9e4ba','#080b19');
    ctx.textAlign='left';ctx.fillStyle='#ffdb98';ctx.font='bold 10px sans-serif';
    ctx.fillText('ALAMEDA   /   ORIENTE  →',9-w/2,140);
    ctx.font='bold 17px sans-serif';ctx.fillStyle='#fffdf4';
    ctx.fillText(calle.toUpperCase(),9-w/2,160,w-18);
    ctx.restore();
  }
  function estacion(ctx,x,nombre,otra,color){
    ctx.save();ctx.translate(x,0);
    pieza(ctx,-5,220,10,174,'#464152','#e6c6a0','#241932');
    ctx.fillStyle='#fff7df';ctx.beginPath();ctx.ellipse(0,199,36,26,0,0,7);ctx.fill();
    ctx.strokeStyle='#281629';ctx.lineWidth=4;ctx.stroke();
    for(const a of [-16,0,16])poligono(ctx,[[a-9,199],[a,183],[a+9,199],[a,215]],'#cf1733',0);
    const w=nombre.length*8+40+(otra?19:0);
    pieza(ctx,-w/2,224,w,29,'#202236','#ddd2be','#1b1326');
    ctx.fillStyle='#fff';ctx.textAlign='left';ctx.font='bold 14px sans-serif';
    ctx.fillText(nombre,7-w/2,244,nombre.length*8);
    ctx.textAlign='center';
    for(const [n,c,a] of [['1','#da162b',w/2-(otra?33:13)],[otra,color,w/2-13]]){
      if(!n)continue;
      ctx.fillStyle=c;ctx.beginPath();ctx.arc(a,238,9,0,7);ctx.fill();
      ctx.fillStyle='#fff';ctx.fillText(n,a,243);
    }
    ctx.restore();
  }
  /* ---------- R13 · el muro del Kioskito y el letrero de BCD ----------
     Siete portadas FICTICIAS y un comic de homenaje (edicion de 18Z, cabeceras con diseno propio, sin marcas reales): dos grandes
     arriba y cinco abajo, con el texto dibujado en el lienzo (capa editable). El detalle y cualquier imagen
     exportada las rotulan «Edicion ficticia de 18Z». Nada obliga a leerlas. */
  const PORTADAS=[
    {id:'mercurio',cab:'El Mercurios',tit:'Zombies: el Gobierno pide paciencia',papel:'#e8e0cb',banda:'#243a5e'},
    {id:'tercera',cab:'La Terceras',tit:'Chile resiste. El Gobierno evalúa evaluarlo',papel:'#ece6d6',banda:'#1b1b1b'},
    {id:'cuarta',cab:'La Cuartas',tit:'¡Se levantó el finao y pidió otra empaná!',papel:'#f4e47a',banda:'#c1272d'},
    {id:'segunda',cab:'La Segundas',tit:'La Alameda avanza a paso de muerto',papel:'#dfe6d8',banda:'#3c6b4a'},
    {id:'siglo',cab:'El Siglos',tit:'¡Los zombies unidos jamás serán vencidos!',papel:'#f0d8d2',banda:'#9b1c1c'},
    {id:'planb',cab:'Revista Plan B',tit:'¿Zombies en la micro? Cede el asiento',papel:'#cfe3ea',banda:'#1f6f8b'},
    {id:'yahora',cab:'Revista ¿Y ahora?',tit:'¿Es zombie o solo te dejó en visto?',papel:'#f2d3e4',banda:'#a23b78'},
    {id:'zelm',cab:'Cómic Zombies en La Moneda',tit:'Zombies en La Moneda',papel:'#2b1230',banda:'#d9263a'}
  ];
  const MURO={x:5350,w:360,y:183,h:165};
  const BCD={x:1280,w:150,texto:'VIRUS EN SANTIAGO · TODO VA A ESTAR BIEN'};
  function palabras(ctx,txt,ancho){
    const out=[];let linea='';
    for(const w of txt.split(' ')){
      const t=linea?linea+' '+w:w;
      if(ctx.measureText(t).width>ancho&&linea){out.push(linea);linea=w;}else linea=t;
    }
    out.push(linea);
    return out;
  }
  // Componer una vez por atlas. Las dos portadas grandes usan recortes del
  // mismo Santiago que se ve en la calle. El resto tiene su propia cabecera.
  let vitrina=null,fuente=null;
  function muro(ctx,x,art){
    if(vitrina&&fuente===art[4]){ctx.drawImage(vitrina,x,MURO.y,MURO.w,MURO.h);return;}
    const papel=document.createElement('canvas');
    papel.width=MURO.w*2;papel.height=MURO.h*2;
    const g=papel.getContext('2d');g.scale(2,2);
    g.fillStyle='#241623';g.fillRect(0,0,360,165);
    g.fillStyle='#cd9754';g.fillRect(0,0,360,2);g.fillRect(0,85,360,2);
    PORTADAS.forEach((p,i)=>{
      const grande=i<2,w=grande?173:55,h=grande?78:70;
      g.save();g.translate(grande?5+177*i:4+59.4*(i-2),grande?5:91);
      g.fillStyle=p.papel;g.fillRect(0,0,w,h);
      const tinta=i===0?'#192233':'#fffaf0';
      g.fillStyle=i===0?p.papel:p.banda;g.fillRect(0,0,w,grande?20:15);
      g.textAlign='center';g.fillStyle=tinta;
      g.font=['bold 19px Georgia,serif','900 17px sans-serif','italic 900 14px sans-serif',
        'bold 12px Georgia,serif','bold 14px Georgia,serif','900 12px sans-serif','italic bold 12px serif','900 12px sans-serif'][i];
      const cab=p.id==='zelm'?'ZOMBIES':p.cab.replace('Revista ','');
      g.fillText(i===1||i===4?cab.toUpperCase():cab,w/2,grande?16:12,w-4);
      g.fillStyle=p.banda;g.fillRect(2,grande?21:16,w-4,1);
      if(p.id==='zelm'){g.drawImage(art[4],380,60,420,300,2,17,w-4,h-19);g.fillStyle='#7a0f3a88';g.fillRect(2,17,w-4,h-19);g.fillStyle='#ffe94a';g.textAlign='center';g.font='900 9px sans-serif';g.fillText('EN LA',w/2,h-15);g.fillText('MONEDA',w/2,h-5,w-6);g.restore();return;}
      g.fillStyle='#18131b';g.textAlign='left';
      g.font=grande?'bold 10px Georgia,serif':'bold 7px sans-serif';
      const tw=grande?101:w-6,lines=palabras(g,p.tit,tw);
      const step=Math.min(grande?11:8,(grande?48:44)/lines.length);
      lines.forEach((l,k)=>g.fillText(l,3,(grande?32:25)+k*step,tw));
      if(grande)g.drawImage(art[4],i?200:380,i?60:500,480,320,108,25,62,44);
      else{const y=22+step*lines.length,f=h-8-y;g.drawImage(art[4],[0,0,1010,560,60,1180,780][i],[0,0,420,150,380,300,440][i],340,340*f/(w-6),3,y,w-6,f);}   // la foto ocupa lo que deje libre el titular
      g.fillStyle=p.banda;
      for(let j=0;j<3;j++)g.fillRect(3+j*w/3,h-5,w/3-6,1);
      g.restore();
    });
    vitrina=papel;fuente=art[4];ctx.drawImage(papel,x,MURO.y,MURO.w,MURO.h);
  }
  function bcd(ctx,x){
    ctx.save();ctx.translate(x+70,0);
    ctx.fillStyle='#120f1c';ctx.fillRect(-134,273,268,24);
    ctx.textAlign='center';ctx.fillStyle='#ffb75e';ctx.font='bold 12px monospace';
    ctx.fillText(BCD.texto,0,289,258);ctx.restore();
  }
  /* ---------- F03 · quien baja a bailar ----------
     Una visita por partida, en la ultima oleada de la Universidad de Chile (1), el Santa Lucia (2) o la plaza (3). Se guarda el tramo: quien ya
     lo paso no lo vuelve a ver pelear. Despues queda arriba del monumento hasta que se baja al Metro. */
  const VISITA={quien:'bailarin',plazas:[1,2,3],espera:70};
  const yaBailo=r=>r.safe?.visita>0&&!r.aliado&&(r.visitado||r.safe.index>r.safe.visita);
  /* ---------- F02 · el casco de minero ----------
     Uno por partida, en la vereda entre la Biblioteca y el Santa Lucia. Quien lo toma se lo pone y tira lingotes. Perder una vida
     antes del siguiente control lo devuelve; un control despejado anota que ya se tomo. Sin su dibujo no aparece. */
  const COBRE={id:'C01',tipo:'cobre',x:3960,y:440};
  const EN_PISO=[COBRE],NADA=[];                             // siempre el MISMO objeto: el gesto revalida la oferta por identidad
  const recogidas=r=>r.tomadas?.has(COBRE.id)||typeof Armas==='undefined'||!Armas.cobre?NADA:EN_PISO;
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
    {id:'S01',x:4140,y:390,t:'poste',c:2,k:'arma',v:'letrero'},
    {id:'P01',x:6720,y:455,t:'semaforo',c:2,k:'arma',v:'semaforo'},
    {id:'B01',x:8330,y:389,t:'botiquin',c:2,k:'corazon',v:15}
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
        if(o?.dinamico&&t.id!=='plaza'&&t.id!=='metro')return decoVacio();      // plaza: controles antiguos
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
      if(o.k==='pan'||o.k==='corazon')(r.nace??={})[o.id]=22;      // la comida se ve un instante antes de que se la coman
    }
    return [{id:o.id,t:o.t,x:o.x,antes,despues,ultimaTele:despues===2&&o.t==='tele'&&DECO.filter(q=>q.t==='tele').every(q=>estadoDeco(r,q.id)===2)}];
  }
  // Recogida: 38 en x, 24 en y; la comida, 46 y 34, y siempre: con la vida llena tampoco se queda en el suelo (lo resuelve `come`, en demo.js).
  function recoger(r,mundoX,y){
    const out=[];
    if(!r.deco)return out;
    for(const q of [...r.deco.b]){
      const o=DECO_ID[q.id];
      if(o.k==='arma')continue;               // las armas solo se OFRECEN: se toman con E, el boton o el barrido hacia abajo
      if(r.nace?.[q.id]>0){r.nace[q.id]--;continue;}
      const m=o.k==='peso'?0:1;if(Math.abs(q.x-mundoX)>38+8*m||Math.abs(q.y-y)>24+10*m)continue;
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
  // B142: los billetes que quedan para la estatua, del más chico al más grande. Dejarlos no quita lo rescatado.
  const billetes=r=>(r.deco?.c||[]).filter(id=>DECO_ID[id].k==='peso').map(id=>DECO_ID[id].v).sort((a,b)=>a-b).slice(r.propina||0);
  const vuelto=r=>(r.deco?.c||[]).reduce((a,id)=>a+(DECO_ID[id].k==='peso'?DECO_ID[id].v:0),0);
  // Solo el punto de control de un sector DESPEJADO fotografia el decorado: perder una vida, pausar o cambiar
  // la asistencia no guardan cambios parciales. Lo pendiente fuera del tramo alcanzable se abandona.
  function fotografiar(r,completo){
    if(completo&&r.tomadas?.has(COBRE.id))r.safe.cobre=true;
    if(completo&&r.propina)r.safe.propina=r.propina;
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
  // La placa de calle de Santiago: azul, filete blanco, letra blanca, y abajo la flecha con la numeracion. Origen: su centro.
  function placa(ctx,w,h,k=1){
    pieza(ctx,-w/2,-h/2,w,h,'#1b57a0','#5d9be0','#123a70');ctx.strokeStyle='#eef4ff';ctx.lineWidth=2;ctx.strokeRect(-w/2+3.5,-h/2+3.5,w-7,h-7);
    rotulo(ctx,'SANTA LUCÍA',0,2*k,11*k,'#fff',w-14);
    ctx.fillStyle='#fff';ctx.fillRect(0,h*.27,w*.3,2);ctx.beginPath();ctx.moveTo(w*.38,h*.27+1);ctx.lineTo(w*.28,h*.27-3);ctx.lineTo(w*.28,h*.27+5);ctx.fill();rotulo(ctx,'100',-w*.2,h*.27+4,8*k,'#fff',w*.3);      // el cerro queda más adelante
  }
  // El cabezal de tres luces, de pie: rojo arriba, viseras y placa de contraste. Origen: el centro. `on(i)`: si esa luz vive.
  function cabezal(ctx,on){
    poligono(ctx,[[-17,-45],[17,-45],[20,-41],[20,41],[17,45],[-17,45],[-20,41],[-20,-41]],'#f2c230');
    pieza(ctx,-15,-41,30,82,'#23262f','#565c6b','#14161c');
    [['#ff4a3a','#4a1e1e'],['#ffc93a','#4a3c1a'],['#4be07a','#1c4029']].forEach(([viva,off],i)=>{
      const y=-26+i*26,v=on(i);ctx.fillStyle=TINTA;ctx.beginPath();ctx.arc(0,y,11.5,0,7);ctx.fill();
      ctx.fillStyle=v?viva:off;ctx.beginPath();ctx.arc(0,y+1,8.5,0,7);ctx.fill();if(v){ctx.fillStyle='#ffffffb0';ctx.beginPath();ctx.ellipse(-3,y-1,3,2,-.6,0,7);ctx.fill();}
      ctx.fillStyle='#3a3e4a';ctx.beginPath();ctx.arc(0,y,12,Math.PI*1.02,Math.PI*1.98);ctx.quadraticCurveTo(0,y-8,-12,y-1);ctx.fill();     // visera
    });
  }
  /* El arma, con la empuñadura en (0,0) y la punta hacia +x. Letrero y semaforo son el poste ENTERO, arrancado del suelo: se toman
     con las dos manos (`Cuerpos.LARGAS`) y arriba llevan la placa cruzada o el cabezal, como en la calle.
     `usos` apaga las luces del semaforo: la primera al primer impacto y la segunda al ultimo. */
  function dibujaArma(ctx,id,usos=9,lado=1){
    if(id==='bate'){
      poligono(ctx,[[-10,-4],[-6,-5],[-5,-3],[24,-4],[52,-8],[74,-9],[80,-5],[80,5],[74,9],[52,8],[24,4],[-5,3],[-6,5],[-10,4]],'#c98f4e');
      ctx.fillStyle='#efc27e';ctx.fillRect(26,-4,50,3);
      ctx.fillStyle='#8a552a';ctx.fillRect(40,4,36,3);
      ctx.fillStyle='#b8323c';for(let x=-4;x<20;x+=6)ctx.fillRect(x,-3,4,6);
      ctx.fillStyle='#7d1f2a';ctx.fillRect(62,-6,4,6);ctx.fillRect(68,-1,5,4);
    }else if(id==='letrero'){
      poligono(ctx,[[-34,-6],[-44,-9],[-52,-3],[-49,5],[-41,9],[-34,6]],'#a79f94');ctx.fillStyle='#cfc8bb';ctx.fillRect(-46,-5,7,3);      // el pedazo de vereda que salio con el poste
      pieza(ctx,-38,-3.5,160,7,'#8d93a3','#d3d9e4','#565b6b');
      ctx.save();ctx.translate(101,0);ctx.rotate(Math.PI/2);ctx.scale(lado,1);placa(ctx,82,34);ctx.restore();                          // el letrero se lee mirando a los dos lados
      for(const x of [90,112])pieza(ctx,x-2,-5,4,10,'#b9bfcc','#eef2f8','#6d7280');                                                      // abrazaderas
    }else if(id==='semaforo'){
      grieta(ctx,[[-38,-2],[-47,-9],[-55,-6]],'#d08a3a',2.4);grieta(ctx,[[-38,1],[-49,3],[-54,9]],'#4bb0e0',2.4);grieta(ctx,[[-38,3],[-45,10]],'#e0364a',2.4);      // cables cortados
      pieza(ctx,-38,-4.5,108,9,'#6d7280','#b6bccb','#3f4350');pieza(ctx,58,-7,8,14,'#4a4e5b','#7d8394','#2c2f39');
      ctx.save();ctx.translate(110,0);ctx.rotate(Math.PI/2);ctx.scale(lado,1);cabezal(ctx,i=>i===0?usos>=2:i===1?usos>=1:true);ctx.restore();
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
      pieza(ctx,-4,roto?-22:-168,8,roto?22:168,'#6d7280','#aab0bf','#3f4350');pieza(ctx,-11,-8,22,8,'#4a4e5b','#7d8394','#2c2f39');
      if(!roto){
        ctx.save();ctx.translate(0,-150);if(g)ctx.rotate(.16);
        placa(ctx,96,38,1.1);
        if(g)grieta(ctx,[[22,-20],[14,-8],[24,2],[16,14]],'#dbe9ff',2);
        ctx.restore();marca(-182,56);
      }else{poligono(ctx,[[-4,-22],[-2,-31],[1,-24],[4,-29],[4,-22]],'#aab0bf');poligono(ctx,[[-24,0],[-17,-7],[-10,-3],[-13,1]],'#a79f94');poligono(ctx,[[11,0],[15,-5],[24,-3],[26,1]],'#8d867c');}
    }else if(o.t==='semaforo'){
      ctx.save();if(!roto)ctx.rotate(.05);
      pieza(ctx,-5,roto?-20:-96,10,roto?20:96,'#6d7280','#aab0bf','#3f4350');pieza(ctx,-13,-8,26,8,'#4a4e5b','#7d8394','#2c2f39');
      if(!roto){
        ctx.save();ctx.translate(0,-134);cabezal(ctx,i=>i===0||!g);ctx.restore();
        if(g)grieta(ctx,[[-6,-96],[3,-84],[-4,-72],[5,-60]]);
        ctx.restore();ctx.save();marca(-186,26);
      }else{grieta(ctx,[[0,-20],[-8,-32],[-2,-39]],'#d08a3a',2);grieta(ctx,[[2,-20],[9,-31],[5,-40]],'#4bb0e0',2);}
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
    if(o.k==='arma'){ctx.save();const largo=o.v==='letrero'||o.v==='semaforo';ctx.translate(largo?-30:-32,-10);ctx.rotate(-.1);if(largo)ctx.scale(.66,.42);else ctx.scale(.8,.8);dibujaArma(ctx,o.v);ctx.restore();}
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
  const MONUMENTO={x:580,y:210};      // el borde del pedestal, dentro del dibujo de la plaza
  function back(ctx,r,art){
    ctx.save();
    const origin=Math.round(r.cam);
    for(let i=0;i<views.length;i++){
      const [start,,,slot,sy,h,mide]=views[i],end=views[i+1]?.[0]??length;
      const x=start-origin,w=end-start;
      if(x>=960||x+w<=0)continue;
      const img=art[slot];
      // Los locales y la vía se desplazan exactamente igual. Solo los hitos
      // lejanos tienen profundidad, acotada para no cruzar el poste de corte.
      const ancho=mide||Math.min(start===2820?w:1200,w),extra=Math.max(0,w-ancho);
      const offset=extra?Math.round(extra*Math.min(1,Math.max(0,-x/(w-960)))):0;
      ctx.drawImage(img,0,sy,img.width,h,x+offset,0,ancho,394);
      if(start===7110&&yaBailo(r))Aliados.monumento(ctx,x+offset+MONUMENTO.x,MONUMENTO.y,.5,r.tema||0,r.reducido);
    }
    // El pavimento se mueve uno a uno con los pies y une los ocho fondos.
    for(let n=Math.floor(origin/480);n*480<origin+960;n++){
      ctx.save();
      ctx.translate(n*480-origin+(n%2?480:0),0);
      if(n%2)ctx.scale(-1,1);
      ctx.drawImage(art[5],0,1500,480,146,0,394,480,146);
      ctx.restore();
    }
    ctx.fillStyle='#362039';ctx.fillRect(0,392,960,4);
    ctx.fillStyle='#dc906e';ctx.fillRect(0,396,960,2);
    for(const [start,,calle] of views){
      const x=start-origin;
      if(calle&&x>-120&&x<1080)poste(ctx,x,calle);
    }
    for(const [wx,...datos] of estaciones){
      const x=wx-origin;
      if(x>-110&&x<1070)estacion(ctx,x,...datos);
    }
    if(origin+960>BCD.x-64&&origin<BCD.x+204)bcd(ctx,BCD.x-origin);
    if(origin+960>MURO.x&&origin<MURO.x+MURO.w)muro(ctx,MURO.x-origin,art);
    const caos=art[4+ASSETS.indexOf('calle-01')];Calle.fondo(ctx,r,caos);Laminas.letrero(ctx,art[4+ASSETS.indexOf('v17-01')],origin);
    const shade=ctx.createLinearGradient(0,0,0,540);
    shade.addColorStop(0,'#0f082c80');shade.addColorStop(.38,'#13072710');shade.addColorStop(1,'#1508267a');
    ctx.fillStyle=shade;ctx.fillRect(0,0,960,540);
    for(let x=-(origin%158);x<960;x+=158){
      ctx.fillStyle='#1b1424aa';ctx.fillRect(x,492,151,4);
      ctx.fillStyle='#d8916977';ctx.fillRect(x,489,151,3);
      ctx.fillStyle='#e7bb96aa';ctx.fillRect(x+21,506,52,5);
    }
    Calle.suelo(ctx,r);
    const pista=art[4+ASSETS.indexOf('v17-01')],hierro=art[4+ASSETS.indexOf('alcantarilla-01')];Laminas.rastro(ctx,pista,origin);
    for(const q of tapas(r)){const x=q.x-origin;if(x<-110||x>1080)continue;const t=q.desde==null?null:(r.paso||0)-q.desde;
      if(hierro)Laminas.hierro(ctx,hierro,x,q.y,.98,t,r.salioCara?.[q.clave]||-1,r.saliendo?.includes(q.clave));else Entradas.alcantarilla(ctx,x,q.y+3,.98,t);}
    Calle.fuego(ctx,r,caos);
    dibujaDecorado(ctx,r);
    if(r.stairs>75){
      ctx.globalAlpha=Math.min(1,(r.stairs-75)/21);
      ctx.drawImage(art[5],0,960,960,540,0,0,960,540);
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
  const wave=(r,n,side,steps,facil)=>Entradas.oleada(Cercos.olas(r,sectors[r.safe.index])[n-1]||[],r.safe.index,side,steps,facil);
  // Cuántos caben a la vez y cuántos pueden atacar a la vez. Entre dos avisos pasan siempre SEPARA pasos (demo.js): los dos se pueden esquivar.
  const TOPE=[3,4,5,6,5,3],MANOS=[1,2,2,3,2,1];
  // El paso de los que caminan, por tramo, y desde dónde ya no basta con el puño para cortarles el golpe (damage() en demo.js).
  const RITMO=[1,1.2,1.35,1.45,1.4,1];
  const tope=r=>TOPE[r.safe.index]||3,manos=r=>MANOS[r.safe.index]||1,ritmo=r=>RITMO[r.safe.index]||1,firmes=r=>r.safe.index>1,abalanza=r=>r.safe.index>0;
  // Los que todavía están tirados en la vereda y las alcantarillas, con el paso en que se abrió cada una.
  const calle=Entradas.salidas(sectors,CERCOS),tendidos=r=>Entradas.tendidos(calle,r);
  const tapas=r=>calle.filter(q=>q.de==='tapa').map(q=>({x:q.x,y:q.y,clave:q.clave,desde:r.salio?.[q.clave]??null}));
  function pista(r,tactil){
    if(r.stairs)return 'LÍNEA 1   /   DIRECCIÓN SAN PABLO';
    if(r.safe.index===5)return r.safe.papel?'ACÉRCATE A LAS ESCALERAS DEL METRO   ▾':'SE LE CAYÓ UNA CARTA   /   ACÉRCATE A LEERLA';
    // R13: la pista de la ruta tambien existe SIN audio
    if(r.safe.index===2)return 'LA ESTÁTICA SE VUELVE UN PULSO   /   SIGUE AL ORIENTE  ▸';
    if(r.safe.index===3)return 'RE · LA · FA   /   LAS MISMAS TRES NOTAS OTRA VEZ  ▸';
    return tactil?'PALANCA   /   AVANZA A LA DERECHA  ▸':'AVANZA CON LA FLECHA DERECHA  ▸';
  }
  function aviso(r,sector){
    // El Kioskito: 260 pasos, dos mitades, descartable sin inmovilizar. La flecha sigue hacia el oriente.
    if(sector.id==='cerro')return ['VENDEDOR   /   ¡OIGA! EN TODAS LAS RADIOS SUENAN TRES NOTAS  ▸',260,'VENDEDOR   /   SIGA AL ORIENTE. YO CUIDO LOS DIARIOS  ▸'];
    const next=sectors[r.safe.index];
    return [next?'PASO LIBRE   /   '+next.name.toUpperCase()+'  ▸':'CAYÓ PACO ZOMBIE   /   ALGO SE LE SALIÓ DEL BOLSILLO',110];
  }
  const avance=(r,player)=>(r.cam+player.x)/length;
  return {id:'alameda',etapa:1,lumbre:Calle.lumbre,boca:BOCA,sectors,get,length,load,save,create,travel,golpeObjeto,recoger,soltarBaston,recogidas,cobre:COBRE,visita:VISITA,ofertas,billetes,tomarArma,dibujaArma,armas:ARMAS,limpiarArma,vuelto,vueltoCompleto,fotografiar,decorado:DECO,VUELTO_MAX,limpiarDeco,visible,gam,lugar,portadas:PORTADAS,muro:MURO,bcd:BCD,
    back,front,wave,cercos:CERCOS,tope,manos,ritmo,firmes,abalanza,tendidos,tapas,BAJAS,pista,aviso,avance,publico:'calle',
    senal:{cerro:{tipo:'pulso'},plaza:{tipo:'motivo',claridad:0}},
    assets:ASSETS,music:'cerro',title:'ALAMEDA',
    aria:'Campaña de la Alameda',goal:'Avanza hasta el Metro Baquedano',
    salida:{x:398,y:345},sigue:'metro',bono:true,conserva:false,
    final:['STAGE 1 CLEAR','RUMBO AL METRO   /   EL TREN TE ESPERA','LÍNEA 1  ▸']};
})();
