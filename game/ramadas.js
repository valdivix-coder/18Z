// 18Z · Las Ramadas del Parque O’Higgins. Etapa 3 de la campaña.
//
// El parque de noche sale de dos imágenes que pinta `arte/maquetas/ramadas/armar.py` (B132):
// el cielo y una hoja de piezas. Aquí se arma con ellas y se mueve lo que está vivo. Si llega
// otro arte, solo cambian `back` y `front`; el contrato con `demo.js` y los datos no se tocan.
//
// Es el mismo tipo de escenario que la Alameda —la cámara sigue al jugador, la
// posición en el mundo es cámara + x de pantalla— y cumple su mismo contrato, así
// que el motor no sabe cuál está jugando.
const Ramadas=(()=>{
  const ANCHO=1400,PUERTA=750;
  // [id, nombre, oleadas]. B144: 49 en total. Eran 11, y la etapa se acababa en un minuto: más corta y más fácil que la Alameda.
  // Algunos curados están tirados en el pasto desde antes, y otros saltan del techo de una ramada (la x es donde caen; PUESTOS dice dónde está cada una).
  const {SALE}=Entradas;
  const map=[
    ['salida','Salida del Metro',[['walk','walk','runner'],['walk',SALE('walk','suelo',1010,446),'heavy','walk']]],
    ['entrada','Entrada al parque',[['walk','runner',SALE('walk','suelo',2480,446),'walk'],['heavy',SALE('walk','techo',2600,414),'walk','runner','walk']]],
    ['feria','Feria de volantines',[['walk','heavy','runner',SALE('walk','suelo',3850,446),'walk'],['runner',SALE('walk','techo',3460,430),'walk','heavy','runner'],
      ['walk',SALE('walk','techo',3860,414),'runner','walk','heavy','walk']]],
    ['arco','Arco de la Gran Fonda Gran',[['heavy','runner',SALE('walk','suelo',5230,446),'walk','walk'],['walk',SALE('walk','techo',4710,430),'runner','heavy','walk','runner'],
      ['heavy','runner','walk',SALE('heavy','suelo',5115,404),'walk','runner']]]
  ];
  // B145 · una pantalla más entre puerta y puerta (game/cercos.js)
  const CERCOS=Cercos.lista([[1,1450,['walk','runner','walk']],[2,2850,['walk',SALE('walk','suelo',3240,446),'runner']],[3,4250,['heavy','walk','runner']]]);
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
    if(Cercos.llega(CERCOS,r,world))return true;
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
  const wave=(r,n,side,steps,facil)=>Entradas.oleada(Cercos.olas(r,sectors[r.safe.index])[n-1]||[],r.safe.index,side,steps,facil);
  // Lo mismo que en la Alameda (game/stages.js): cuántos caben a la vez, cuántos pueden atacar juntos y a qué paso caminan los que caminan.
  const TOPE=[4,4,5,6],MANOS=[2,2,3,3],RITMO=[1.2,1.3,1.4,1.45];
  const tope=r=>TOPE[r.safe.index]||3,manos=r=>MANOS[r.safe.index]||1,ritmo=r=>RITMO[r.safe.index]||1,firmes=()=>true,abalanza=()=>true;
  const salidas=Entradas.salidas(sectors,CERCOS),tendidos=r=>Entradas.tendidos(salidas,r);
  function pista(r,tactil){
    if(r.stairs)return 'GRAN FONDA GRAN   /   LA FIESTA ES AHORA';
    if(r.safe.index>last)return 'AL ARCO DE LA GRAN FONDA GRAN  ▸';
    return tactil?'PALANCA   /   AVANZA A LA DERECHA  ▸':'AVANZA CON LA FLECHA DERECHA  ▸';
  }
  function aviso(r){
    const next=sectors[r.safe.index];
    return next?['PASO LIBRE   /   '+next.name.toUpperCase()+'  ▸',110]
               :['PARQUE DESPEJADO   /   CRUZA EL ARCO  ▸',140];
  }
  /* ---------- el parque de noche ----------
     Todo lo pintado sale de `arte/maquetas/ramadas/armar.py`: art[4] es el cielo y art[5] la hoja de piezas. Aquí se decide dónde va cada cosa y
     qué se mueve. Con movimiento reducido el humo, las brasas y los volantines quedan quietos.
     PIEZAS: [x, y, ancho, alto] en la hoja; borde izquierdo y altura sobre su apoyo, en unidades; y px por unidad. */
  /*piezas*/const PIEZAS={"arbol0":[0,0,325,557,-122.1,392.0,1.4],"arbol1":[327,0,360,557,-128.6,392.0,1.4],"poste":[689,0,80,535,-25.0,328.5,1.6],"arco":[771,0,656,509,-205.0,312.0,1.6],"porton":[1429,0,598,377,-186.9,232.0,1.6],"ramada-cocina":[0,559,480,358,-150.0,218.0,1.6],"ramada-barra":[482,559,480,358,-150.0,218.0,1.6],"ramada-volantin":[964,559,480,358,-150.0,218.0,1.6],"rueda":[1446,559,316,347,-131.7,285.2,1.2],"metro":[0,919,502,270,-156.9,162.9,1.6],"suelo":[514,919,1249,206,0.0,0.0,1.3],"bosque":[10,1191,1249,203,0.0,156.2,1.3],"reja":[1429,379,269,172,-84.0,104.0,1.6],"vol0":[1764,559,73,147,-22.8,22.9,1.6],"vol1":[1774,919,73,147,-22.8,22.9,1.6],"vol2":[1700,379,73,147,-22.8,22.9,1.6],"vol3":[1839,559,73,147,-22.8,22.9,1.6],"parrilla":[1764,708,175,115,-54.5,68.2,1.6],"banca":[1849,919,172,98,-54.0,60.4,1.6],"humo":[1774,1068,96,96,-48.0,48.0,1.0],"charco":[1270,1191,311,77,-155.0,38.0,1.0],"charcofrio":[1270,1270,311,77,-155.0,38.0,1.0],"guirnalda":[514,1127,513,61,0.0,-3.0,1.6],"foco":[1775,379,58,58,-14.5,14.5,2.0],"pasto":[10,1396,1537,37,0.0,16.0,1.6]};/*fin*/
  // Lo reconocible del parque y los carteles (B145): `arte/maquetas/ramadas/lugares.py`, en art[6]. Mismos datos por pieza.
  /*lugares*/const LUGARES={"cupula":[0,0,483,332,-193.2,260.0,1.25],"elipse":[485,0,691,327,-244.4,255.6,1.25],"arena":[1178,0,652,307,-217.3,198.7,1.5],"senal":[1832,0,184,272,-50.1,155.4,1.7],"montana":[0,334,507,256,-230.5,229.3,1.1],"pueblito":[509,334,767,252,-273.9,173.9,1.4],"bano":[1278,334,112,236,-35.0,145.0,1.6],"z-terremoto":[1392,334,193,164,-53.6,86.4,1.8],"z-pino":[1587,334,193,164,-53.6,86.4,1.8],"z-fia":[1782,334,193,164,-53.6,86.4,1.8],"z-hilo":[0,592,193,164,-53.6,86.4,1.8],"z-choripan":[195,592,193,164,-53.6,86.4,1.8],"p-marido":[390,592,172,104,-47.1,60.4,1.8],"p-muertos":[564,592,172,104,-47.1,60.4,1.8],"n-replica":[738,592,238,85,-74.6,34.0,1.6],"n-mordida":[978,592,283,85,-88.4,34.0,1.6],"n-trago":[1263,592,321,85,-100.2,34.0,1.6],"n-cometa":[1586,592,251,85,-78.4,34.0,1.6],"n-vegano":[0,758,385,85,-120.2,34.0,1.6],"n-emboque":[387,758,359,85,-112.1,34.0,1.6],"n-cacho":[748,758,327,85,-102.1,34.0,1.6],"n-choripan":[1077,758,302,85,-94.6,34.0,1.6]};/*fin*/
  const BASE=386;          // donde se apoyan los puestos: el fondo de la tierra
  // [pieza, x en el parque, 1 si va invertida, nombre de la ramada]. De atrás hacia adelante. El porton y el arco dicen dónde se está sin leer el marcador.
  const PUESTOS=[
    ['reja',250],['reja',410],['reja',570],['reja',730],['arbol0',90],['metro',420],['arbol1',822],['ramada-barra',950,0,'n-replica'],['banca',1165],
    ['reja',1272],['reja',1430],['porton',1640],['arbol0',1935],['ramada-cocina',2120,0,'n-mordida'],['parrilla',2320],['ramada-barra',2530,1,'n-trago'],['arbol1',2745,1],
    ['ramada-volantin',2965,0,'n-cometa'],['ramada-cocina',3390,1,'n-vegano'],['parrilla',3585],['ramada-volantin',3790,1,'n-emboque'],['arbol0',4010,1],
    ['ramada-barra',4240,0,'n-cacho'],['parrilla',4435],['ramada-cocina',4640,0,'n-choripan'],['arbol1',4866],['arco',ARCO]];
  // B145 · Lo que dice que esto es el Parque O'Higgins y no otro: un lugar por sector, detrás de las ramadas y con su propia profundidad.
  // [pieza, x, cuánto corre con la cámara, tamaño]. La x está puesta para que el lugar asome entre dos ramadas cuando se pelea en ese sector.
  const JUEGOS=[['montana',1050,.45],['rueda',1500,.45]];
  const LEJOS=[['arena',612,.72,1.24],['elipse',1843,.72,1],['cupula',2716,.72,1],['pueblito',3702,.72,1]];
  // Carteles en el suelo o pegados en la reja: [pieza, x, altura].
  const CARTELES=[['senal',612,0],['z-terremoto',1118,0],['p-marido',1322,18],['p-muertos',1436,18],['z-pino',1956,0],['z-fia',2696,0],['z-hilo',3126,0],['bano',3222,0],['z-choripan',4806,0]];
  // Los cables con ampolletas: de poste a poste. Los que llevan un número tienen un volantín enredado.
  const POSTES=[1130,1800,2430,2870,3270,3690,4110,4540,5075];
  const ENREDADOS=[[2700,2],[3010,0],[3120,3],[3480,1],[3560,2],[3930,0],[4330,3]];
  const PASO_CHALLA=26;
  const alea=n=>{const x=Math.sin(n*127.1)*43758.5453;return x-Math.floor(x);};
  // `tabla`: la Gran Fonda usa estas mismas dos funciones con sus hojas.
  function pinta(ctx,hoja,n,x,y,k=1,inv=0,tabla=PIEZAS){
    const q=tabla[n];if(!q||!hoja)return;
    const [sx,sy,w,h,x0,y1,e]=q,a=w/e*k,b=h/e*k;
    if(inv){ctx.save();ctx.translate(x,0);ctx.scale(-1,1);ctx.drawImage(hoja,sx,sy,w,h,x0*k,y-y1*k,a,b);ctx.restore();}
    else ctx.drawImage(hoja,sx,sy,w,h,x+x0*k,y-y1*k,a,b);
  }
  // Una franja que se repite cada `ancho` unidades. `corre`: cuánto avanzó.
  function franja(ctx,hoja,n,corre,y,ancho,tabla=PIEZAS){
    const o=Math.round(corre*2)/2;
    for(let x=-(((o%ancho)+ancho)%ancho);x<960;x+=ancho)pinta(ctx,hoja,n,x,y,1,0,tabla);
  }
  const visto=(n,x)=>{const q=PIEZAS[n]||LUGARES[n];return !!q&&x+q[2]/q[6]+60>0&&x-q[2]/q[6]-60<960;};
  function humo(ctx,hoja,x,y,t,seed){                       // cinco bocanadas que suben, crecen y se deshacen
    for(let i=0;i<5;i++){
      const f=(t*.17+i/5+alea(seed))%1,k=.32+f*1.15;
      ctx.globalAlpha=Math.min(1,f*5)*(1-f)*.8;
      pinta(ctx,hoja,'humo',x+Math.sin(f*5+seed)*9+f*26,y-f*190,k);
    }
    ctx.globalAlpha=1;
  }
  function brasas(ctx,x,y,t,seed){
    for(let i=0;i<7;i++){
      const f=(t*(.3+alea(seed+i)*.25)+alea(seed*3+i))%1;
      ctx.globalAlpha=(1-f)*.95;ctx.fillStyle=i%2?'#ffb648':'#ff7a2a';
      const q=2.6-f*1.4;ctx.fillRect(x-34+alea(seed+i*7)*68+Math.sin(f*9+i)*7,y-f*96,q,q);
    }
    ctx.globalAlpha=1;
  }
  // El cable cuelga entre dos postes, con una ampolleta cada 34. Una de cada nueve parpadea.
  const caida=(a,b,x)=>{const t=(x-a)/(b-a);return 92+4*Math.min(46,(b-a)*.1)*t*(1-t);};
  function cable(ctx,hoja,a,b,cam,t,quieto){
    if(b-cam<-20||a-cam>980)return;
    ctx.strokeStyle='#0d0a18';ctx.lineWidth=2;ctx.beginPath();
    for(let x=a;x<=b;x+=20)ctx.lineTo(x-cam,caida(a,b,x));
    ctx.lineTo(b-cam,92);ctx.stroke();
    for(let x=a+17,i=0;x<b-8;x+=34,i++){
      const sx=x-cam;if(sx<-20||sx>980)continue;
      const falla=!quieto&&Math.floor(x)%9===4&&Math.sin(t*9+x)+Math.sin(t*23+x*2)>1.05;
      ctx.globalAlpha=falla?.35:1;pinta(ctx,hoja,'foco',sx,caida(a,b,x)+4);
    }
    ctx.globalAlpha=1;
  }
  /* B147 · La challa pisada del 18: papel picado tirado en el SUELO. Antes iba delante de todos y con la x sacada de la pantalla (`x%70`):
     al caminar daba vueltas en el borde y parecía una mancha en el vidrio. Aquí cada papel tiene su lugar en la calle, se queda atrás con
     ella, lo pisan todos y se achata y achica con la distancia. Lo que esté en el piso se dibuja así: `x del mundo - cam`, y en `back`. */
  const CHALLA=['#e6d9bd','#b23048','#d3a347','#3b58a3'];
  function challa(ctx,cam,largo,ancho=9,alto=5){
    ctx.save();ctx.globalAlpha=.72;
    for(let k=Math.floor((cam-60)/PASO_CHALLA);k*PASO_CHALLA<cam+1000;k++){
      if(alea(Math.floor(k/7)+3)<.34)continue;                       // a montones y con claros, como queda donde se bailó
      const wx=k*PASO_CHALLA+alea(k+.5)*52;if(wx<0||wx>largo+960)continue;
      const y=396+alea(k+.25)*136,z=.62+.5*(y-392)/140;
      ctx.save();ctx.translate(wx-cam,y);ctx.scale(z,z*.5);ctx.rotate(alea(k)*6.3);ctx.fillStyle=CHALLA[(k%4+4)%4];ctx.fillRect(-ancho/2,-alto/2,ancho,alto);ctx.restore();
    }
    ctx.restore();
  }
  function back(ctx,r,art=[]){
    const cam=r.cam,cielo=art[4],hoja=art[5],lugar=art[6],quieto=!!r.reducido,t=quieto?.6:(r.paso||0)/60;      // el reloj del combate y no el del tema: ese vuelve a cero cada 27 segundos, y el humo y la llama daban un salto
    ctx.save();
    ctx.fillStyle='#241452';ctx.fillRect(0,0,960,394);
    if(cielo){                                              // la cordillera casi no se mueve
      const e=cielo.width/1530,sx=Math.min(cielo.width-960*e,cam*.12*e);
      ctx.drawImage(cielo,sx,0,960*e,cielo.height,0,0,960,394);
    }
    // volantines sueltos, altos y lejos: más en la feria
    for(let k=0;k<12;k++){
      const wx=k*330+260,sx=wx-cam*.62;
      if(sx<-60||sx>1020||(wx<1500&&k%2))continue;
      ctx.save();ctx.translate(sx,150+alea(k)*62+(quieto?0:Math.sin(t*1.1+k*2)*7));ctx.rotate(quieto?.1:Math.sin(t*.9+k)*.22);
      Patrio.pinta(ctx,k%5===4?'volperfil':'vol'+k%4,0,0,.8);ctx.restore();
    }
    for(const [n,wx,corre] of JUEGOS){                      // los juegos, detenidos desde que empezó todo
      const x=wx-cam*corre;if(visto(n,x))pinta(ctx,n==='rueda'?hoja:lugar,n,x,378,.96,0,n==='rueda'?PIEZAS:LUGARES);
    }
    franja(ctx,hoja,'bosque',cam*.55,BASE,960);
    for(const [n,wx,corre,k] of LEJOS){const x=wx-cam*corre;if(visto(n,x))pinta(ctx,lugar,n,x,BASE,k,0,LUGARES);}
    franja(ctx,hoja,'suelo',cam,381,960);
    for(const [n,wx] of PUESTOS){                           // la luz de cada puesto cae en la tierra, y su sombra lo apoya
      const x=wx-cam;if(!visto(n,x))continue;
      if(n==='metro')pinta(ctx,hoja,'charcofrio',x,410,1.25);
      else if(n!=='reja'&&n!=='banca'&&!n.startsWith('arbol'))pinta(ctx,hoja,'charco',x,412,n==='arco'||n==='porton'?1.5:n==='parrilla'?.7:1.15);
    }
    challa(ctx,cam,length);
    for(const x of POSTES)if(visto('poste',x-cam))pinta(ctx,hoja,'poste',x-cam,BASE,.94);
    for(const [n,wx,inv,cartel] of PUESTOS){
      const x=wx-cam;if(!visto(n,x))continue;
      const q=PIEZAS[n],m=(q[2]/q[6])*(n==='arco'||n==='porton'?0:.46);
      if(m){ctx.fillStyle='#0d071c8c';ctx.beginPath();ctx.ellipse(x,BASE+1,m,6,0,0,Math.PI*2);ctx.fill();}
      if(n==='parrilla')humo(ctx,hoja,x,BASE-66,t,wx);
      pinta(ctx,hoja,n,x,BASE,1,inv);
      if(n==='parrilla'){                                  // la llama asoma entre la carne: chica, y siempre detrás de la reja
        const w=quieto?36:t*60;Fuego.luz(ctx,x,BASE-52,58,.9);
        for(const [dx,z] of [[-24,9],[-3,12],[19,10]])Fuego.llama(ctx,x+dx,BASE-50,z,w,wx+dx,false);
        if(!quieto)brasas(ctx,x,BASE-54,t,wx);
      }
      if(cartel)pinta(ctx,lugar,cartel,x,BASE-176,1,0,LUGARES);
    }
    for(const [n,wx,y] of CARTELES)if(visto(n,wx-cam))pinta(ctx,lugar,n,wx-cam,BASE+(y?0:3)-y,1,0,LUGARES);
    franja(ctx,hoja,'pasto',cam,BASE+2,960);
    for(let i=1;i<POSTES.length;i++)cable(ctx,hoja,POSTES[i-1],POSTES[i],cam,t,quieto);
    for(const [wx,c] of ENREDADOS){
      const sx=wx-cam;if(sx<-60||sx>1020)continue;
      const i=POSTES.findIndex(q=>q>wx);if(i<1)continue;
      ctx.save();ctx.translate(sx,caida(POSTES[i-1],POSTES[i],wx)+16);ctx.rotate((alea(wx)-.5)*1.2+(quieto?0:Math.sin(t*1.7+wx)*.09));
      Patrio.pinta(ctx,c?'vol'+c:'volcable',0,0,.95);ctx.restore();
    }
    Patrio.ramadas(ctx,cam,quieto?0:r.paso||0,BASE,POSTES,(a,b,x)=>caida(a,b,x));
    if(r.stairs>75){
      ctx.globalAlpha=Math.min(1,(r.stairs-75)/21);
      const g=ctx.createLinearGradient(0,0,0,540);g.addColorStop(0,'#f0a14a');g.addColorStop(1,'#7a3b2a');ctx.fillStyle=g;ctx.fillRect(0,0,960,540);
      ctx.fillStyle='#fff6db';ctx.font='26px Bungee, sans-serif';ctx.textAlign='center';
      ctx.fillText('GRAN FONDA GRAN',480,270);ctx.globalAlpha=1;
    }
    // la misma sombra de arriba y de abajo que lleva la Alameda: aparta el fondo de quienes pelean
    const sombra=ctx.createLinearGradient(0,0,0,540);
    sombra.addColorStop(0,'#0d072266');sombra.addColorStop(.42,'#12072718');sombra.addColorStop(.7,'#12072722');sombra.addColorStop(1,'#1508267a');
    ctx.fillStyle=sombra;ctx.fillRect(0,0,960,540);
    ctx.restore();
  }
  function front(){}      // nada delante: B147, lo suelto está en el suelo (ver `challa`)
  return {id:'ramadas',etapa:3,puestos:PUESTOS,piezas:PIEZAS,lugares:LUGARES,carteles:CARTELES,lejos:LEJOS,pinta,franja,challa,sectors,get,length,load,save,create,travel,visible,
    avance,wave,cercos:CERCOS,tope,manos,ritmo,firmes,abalanza,tendidos,techo:()=>BASE-204,lumbre:(r,p)=>Math.max(0,...PUESTOS.filter(q=>q[0]==='parrilla').map(q=>.75*(1-Math.abs(q[1]-r.cam-p.x)/420))),pista,aviso,recogidas,visita:VISITA,back,front,
    assets:['ramadas-cielo','ramadas-01','ramadas-02'],music:'ramadas',title:'RAMADAS',aria:'Ramadas del Parque O’Higgins',
    goal:'Cruza las cuatro puertas hasta el arco de la Gran Fonda Gran',
    salida:{x:660,y:392},sigue:'fonda',bono:true,conserva:false,
    senal:{feria:{tipo:'motivo',claridad:1,texto:'LA TRANSMISIÓN SE OYE NÍTIDA   /   VIENE DE LA FONDA  ▸'}},
    final:['STAGE 3 CLEAR','GRAN FONDA GRAN   /   LA FIESTA ES AHORA','GRAN FONDA  ▸']};
})();
