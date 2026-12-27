// 18Z · Línea 1, dirección San Pablo. Segunda pata de la campaña.
//
// LA DIFERENCIA DE FONDO CON LA ALAMEDA, y es la que decide todo lo demás:
// allí el mundo se desplaza con el jugador —la posición en el mundo es
// cámara + x de pantalla—. Aquí el vagón está QUIETO en pantalla y lo que
// viaja es el tren, así que `travel()` mueve el TÚNEL y no toca `player.x`.
// El jugador recorre el pasillo de pared a pared y no puede dejar atrás
// nada: lo que sube, sube con él.
//
// La franja pisable sigue siendo 381–467, la misma de la arena, y eso NO es
// pereza: `hondo()` vale 1 en 421 y los alcances del plan (121 el puño, 155
// la patada) con su retroceso en serie geométrica están medidos contra esa
// franja. Un pasillo más estrecho habría obligado a recalibrar el combate
// entero para ganar cuatro píxeles de verosimilitud.
// B102 · Un único paisaje se desplaza tras TODAS las ventanillas.
// Las mismas coordenadas de vía gobiernan fluorescentes y reflejos.
// La letra de los letreros: Metro usa Helvetica Neue. El iPhone la trae; a los demás les va un recorte libre y de la misma familia.
const LETRA="'Helvetica Neue',Helvetica,Metro18,Arial,sans-serif";
if(typeof document!=='undefined')document.fonts?.load?.('700 20px Metro18').catch(()=>{});
function tallerMetro(c){
  const b=(x,y,w,h,col)=>{c.fillStyle=col;c.fillRect(x,y,w,h);};
  function grad(x,y,w,h,colors,horizontal=false){
    const g=c.createLinearGradient(x,y,horizontal?x+w:x,horizontal?y:y+h);
    colors.forEach((v,i)=>g.addColorStop(i/(colors.length-1),v));b(x,y,w,h,g);
  }
  function line(x,y,u,v,color,w=2){
    c.strokeStyle=color;c.lineWidth=w;c.beginPath();c.moveTo(x,y);c.lineTo(u,v);c.stroke();
  }
  function label(s,x,y,size,col,max=300){
    c.font='700 '+size+'px '+LETRA;c.textAlign='center';c.fillStyle=col;c.fillText(s,x,y,max);
  }
  function pane(x,y,w,h,r,col){
    c.fillStyle=col;c.beginPath();c.roundRect(x,y,w,h,r);c.fill();
  }
  function pole(x,y,h){grad(x-4,y,9,h,['#242439','#737e90','#f5fbff','#64687b','#242235'],true);}
  function glow(x,y,r,col){
    const g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,col);g.addColorStop(1,'transparent');
    b(x-r,y-r,2*r,2*r,g);
  }
  function badge(x,y,n){
    pane(x-14,y-14,28,28,14,n===1?'#e22640':'#ffd025');
    label(n,x,y+7,20,n===1?'white':'#18132a');
  }
  // Está en el andén, tras los cristales. El aviso roto y las luces de
  // servicio pertenecen al mundo, sin parpadear ni apuntar al jugador.
  function afiche(x,y,fiesta=false){
    if(fiesta){
      b(x-3,y-3,72,95,'#241f37');b(x,y,66,89,'#193457');
      for(let k=0;k<5;k++){
        const u=x+5+12*k;
        line(u,y+8,u+5,y+16,k%2?'#ec5459':'#f5ebc3',6);
      }
      label('FONDAS',x+33,y+35,14,'#ffe2ae');
      label('18',x+33,y+64,32,'#fff3cd');
      b(x+2,y+68,62,18,'#ac253a');label('SEP',x+33,y+82,13,'#ffebc5');
      return;
    }
    b(x-3,y-3,72,95,'#262437');b(x,y,66,89,'#cfba97');
    b(x+2,y+2,62,20,'#9c263d');label('ALERTA',x+33,y+17,14,'#ffefca');
    label('BROTE',x+33,y+39,16,'#282338');
    label('17 SEP',x+33,y+54,12,'#432939');
    for(let j=0;j<4;j++)b(x+7,y+61+j*5,51-(j%3)*8,2,'#7a6660');
    line(x+47,y+89,x+66,y+65,'#413342',6);line(x+41,y+89,x+62,y+64,'#f6e6bc',5);
  }
  function baldosas(x,y,w){
    b(x,y,w,12,'#c48329');b(x,y,w,2,'#ffec8a');
    for(let j=x+2;j<x+w-6;j+=11){
      b(j,y+4,6,6,'#8b5427');b(j,y+3,6,5,'#ffd866');
    }
  }
  function maleta(x,y){
    b(x-34,y-4,72,6,'#130e2366');
    pane(x-13,y-45,27,16,5,'#31283a');b(x-9,y-41,19,7,'#847574');
    pane(x-30,y-34,60,34,6,'#231e32');
    b(x-26,y-31,52,25,'#6c4142');b(x-26,y-31,52,3,'#a16b54');
    for(const d of [-19,14]){b(x+d,y-34,6,32,'#352938');b(x+d,y-23,6,5,'#d59c59');}
    b(x-7,y-24,16,11,'#e3dcc5');b(x-6,y-19,14,5,'#b23541');b(x-6,y-23,5,4,'#243459');
  }
  function ciudad(cam){
    grad(0,65,960,320,['#343567','#bf637e','#ffaf69','#462b51']);
    // Silueta de la cordillera y penachos en el último plano.
    const fondo=(cam*.055)%552;
    for(let i=-1;i<=2;i++){
      const x=i*552-fondo;
      c.fillStyle='#694363';c.beginPath();c.moveTo(x,246);
      for(const [u,v] of [[0,193],[96,145],[139,167],[216,118],[273,153],[320,140],[458,188],[510,175],[552,193]])c.lineTo(x+u,v);
      c.lineTo(x+552,246);c.fill();
      for(let k=0;k<6;k++)pane(x+83-k*9,169-k*13,18+k*6,25,10,'#38284488');
      glow(x+93,180,38,'#ff7139b0');
      line(x+216,120,x+193,135,'#d58b85',3);
    }
    for(let i=0;i<17;i++){
      const id=i+Math.floor(cam*.25/68),x=i*68-(cam*.25%68),h=45+(id*71%90);
      b(x,287-h,60,h,'#38334d');
      b(x,287-h,6,h,'#25283e');b(x+34,277-h,13,10,'#343047');
      for(let j=0;j<4;j++)for(let k=0;k<5&&k*17<h-24;k++)
        b(x+9+j*12,297-h+k*17,6,6,(id*7+j*17+k*13)%5<2?'#fec587':'#25283e');
    }
    b(0,268,960,113,'#24233b');
    line(0,147,960,163,'#221f35');line(0,152,960,168,'#292637');
    for(let j=0;j<26;j++){
      const x=(j*43+cam*1.9)%1100-63;
      b(x,253-(j%4)*7,34,8,'#252235');b(x,254-(j%4)*7,7,3,j%2?'#fa4058':'#ffd488');
    }
    for(let x=-(cam*3%220);x<960;x+=220){
      b(x,253,52,13,'#161728');b(x,256,7,5,'#ffe6a1');b(x+46,256,6,5,'#ef494f');
      b(x,113,6,162,'#242039');b(x,114,46,5,'#242039');b(x+30,119,16,4,'#ffd276');
      glow(x+38,123,42,'#fac35580');
    }
    b(0,275,960,4,'#9993ad');
  }
  // El andén de la Línea 2, del otro lado del tren. `off` es dónde cae el inicio de sus módulos: detenido, cero. Se dibuja solo lo que
  // está entre `xa` y `xb`, y entre los extremos del andén cuando se ven (`ini` y `fin`, medidos desde `off`).
  function anden2(off,xa,xb,nombre,ini=-1e9,fin=1e9){
    const A=Math.max(xa,off+ini),B=Math.min(xb,off+fin);if(B<=A)return;
    c.save();c.beginPath();c.rect(A,60,B-A,322);c.clip();
    grad(A,300,B-A,82,['#5d5870','#b9adA4']);                                   // el piso del andén
    for(let k=Math.floor((A-off)/330);off+k*330<B;k++){
      const x=off+k*330,m=((k%3)+3)%3;
      b(x+12,112,306,196,'#2b3049');b(x+12,112,306,3,'#626a92');for(let j=0;j<3;j++){b(x+18+j*101,118,95,182,'#3d4668');line(x+30+j*101,126,x+80+j*101,292,'#8ea0d014',16);}     // mampara
      if(nombre==='Toesca'){line(x+14,124,x+150,300,'#4d6ea6',14);line(x+136,300,x+290,124,'#6a8cc4',14);}      // sus diagonales azules
      line(x+20,300,x+20,214,'#1d2134',4);line(x+20,232,x+312,232,'#1d2134',4);
      b(x,96,330,18,'#1b1c2c');b(x,96,330,4,'#8b8da5');b(x+96,112,138,6,'#fff3cf');glow(x+165,116,96,'#fff0c040');      // cubierta y luz
      grad(x-9,100,20,236,['#1f2133','#7d8099','#2a2c42'],true);
      // el letrero: fondo oscuro, nombre en blanco, el número en su círculo y la franja del color de la línea
      b(x+34,148,262,44,'#0d0f1a');b(x+36,150,258,36,'#1a1e2e');b(x+36,186,258,5,'#ffd100');
      c.fillStyle='#ffd100';c.beginPath();c.arc(x+58,168,13,0,7);c.fill();label('2',x+58,175,20,'#14141c');
      c.font='700 24px '+LETRA;c.textAlign='left';c.fillStyle='#fff';c.fillText(nombre,x+80,176.5,208);
      if(m===1){b(x+88,206,156,26,'#0d0f1a');b(x+90,208,152,22,'#1a1e2e');label('Hospital El Pino →',x+166,224,15,'#fff',140);}
      else afiche(x+233,204,m===2);
      b(x+66,262,132,5,'#a9a7b5');b(x+66,267,132,7,'#3a3850');b(x+74,274,6,38,'#24233a');b(x+184,274,6,38,'#24233a');if(m===1)maleta(x+262,336);
    }
    baldosas(A,352,B-A);b(A,372,B-A,9,'#e9e2cf');c.restore();
  }
  return {b,grad,line,label,pane,pole,glow,badge,ciudad,afiche,baldosas,maleta,anden2};
}
// En combate, la cámara queda inmóvil hasta despejar el andén. Solo se
// memoriza el fondo, nunca los actores, los avisos ni las zonas de impacto.
// Un lienzo por ruta viva (960 × 540). Se libera al abandonar esa partida.
const fondosMetro=new WeakMap();
function fondoDetenido(pintar){
  return function(ctx,r,art){
    const tren=r.via!=='combinacion',W=ctx.canvas.width,H=ctx.canvas.height;
    if(!r.locked||r.stairs||
       (tren&&(r.speed||r.doors!==1||r.anden!==1||penumbraActiva(r)))){
      pintar(ctx,r,art);return;
    }
    let f=fondosMetro.get(r);
    if(!f||f.c.width!==W||f.c.height!==H){
      const c=document.createElement('canvas');c.width=W;c.height=H;
      const g=c.getContext('2d');
      if(!g){pintar(ctx,r,art);return;}
      g.setTransform(W/960,0,0,H/540,0,0);
      f={c,g};fondosMetro.set(r,f);
      c.addEventListener('contextlost',()=>fondosMetro.delete(r));
    }
    if(f.rodado!==r.rodado||f.cam!==r.cam||f.nivel!==r.nivel||f.lean!==r.lean||f.reducido!==r.reducido){
      pintar(f.g,r,art);
      f.rodado=r.rodado;f.cam=r.cam;f.nivel=r.nivel;f.lean=r.lean;f.reducido=r.reducido;
    }
    ctx.drawImage(f.c,0,0,960,540);
  };
  function penumbraActiva(r){return r.apagon?.fase>0&&r.apagon.fase<4;}
}

const trenDe=cfg=>{
  // [id, rótulo, tramo hasta aquí, oleadas]. El tramo va en unidades de
  // túnel: una por paso a velocidad de crucero, así que 660 ≈ 11 s.
  const map=cfg.map;
  let length=0;
  const sectors=map.map(([id,name,tramo,waves],i)=>{
    length+=tramo;
    return {id,name,start:length,width:tramo,gate:length,waves,
      exit:map[i+1]?.[0]||'clear',floor:[381,467],music:'tunel'};
  });
  const last=sectors.length-1;
  const assets=[...(cfg.id==='linea2'?['rapero-01','parlante-01','ondas-01','conductor-01','caidos-01','andenes-l2','v17-01']:['andenes-l1']),'publico-01'];
  const get=id=>sectors.find(s=>s.id===id)??null;
  // Las tres puertas del costado. De aquí salen los que suben: entrar por
  // el canto de la pantalla sería atravesar el testero del vagón.
  const PUERTAS=[150,480,810];
  const PUERTA=22;          // pasos que tarda una hoja en abrir o cerrar
  const ACEL=1/54;          // y los mismos en frenar: el tren pesa igual
  // R02: lo que se persiste es el ID de la parada, no su posicion en la lista.
  // Con un indice, insertar una estacion (La Moneda) habria movido en silencio
  // el guardado de todo el que estuviera en Los Heroes. v1 guardaba `index`;
  // se sigue LEYENDO, y solo el ultimo tramo cambio de sitio.
  const key=cfg.key, keyV1=cfg.keyV1||null;
  const V1=cfg.V1||[];   // el orden de v1, congelado (solo la Linea 1 tuvo v1)
  const memory=new Map();
  function fresh(id){
    return {version:1,id,index:0,hp:100,lives:3,kills:0,score:0,elapsed:0,best:0,assist:false};
  }
  const integer=(x,a,b)=>Number.isInteger(x)&&x>=a&&x<=b;
  // `s` ya trae `index` numerico (interno); aqui solo se validan los demas campos.
  const valido=(s,id)=>s&&s.id===id&&integer(s.index,0,last)&&integer(s.hp,1,100)
    &&integer(s.lives,1,3)&&integer(s.kills,0,999)&&integer(s.score,0,99000)
    &&integer(s.best,0,200)&&typeof s.assist==='boolean'
    &&Number.isFinite(s.elapsed)&&s.elapsed>=0&&s.elapsed<86400;
  function leer(k){try{return JSON.parse(localStorage.getItem(k));}catch{return null;}}
  function load(id){
    if(memory.has(id)){const m=memory.get(id);return m&&valido(m,id)?{...m}:null;}
    // La Alameda puede exigir que `kills` sea el acumulado de su indice; aqui no:
    // el recuento viene heredado de la pata anterior. Se acotan los rangos.
    const n=leer(key+id);
    if(n&&n.version===2){
      const index=sectors.findIndex(x=>x.id===n.estacion);
      const s=index<0?null:{...n,index};delete s?.estacion;delete s?.version;
      if(s&&!(s.mc===true&&cfg.jefes&&index===last)){delete s.mc;delete s.sinMc;}      // `sinMc` (B138): ya vencio a MC Zombie y le falta el conductor
      if(s&&s.sinMc!==true)delete s.sinMc;      // C08: marca opcional; un guardado anterior no la trae y vale igual
      return s&&valido({...s},id)?{version:1,...s}:null;
    }
    // v2 manda cuando existe: solo si falta se mira v1.
    const v=keyV1?leer(keyV1+id):null;
    if(v&&v.version===1&&v.id===id&&integer(v.index,0,V1.length-1)){
      const index=sectors.findIndex(x=>x.id===V1[v.index]);   // 0..3 igual; el 4 pasa a Los Heroes
      const s={...v,index};
      if(!valido(s,id))return null;
      // v2 se escribe ANTES de retirar v1; si no se pudo escribir, v1 se queda.
      if(save(id,s))try{localStorage.removeItem(keyV1+id);}catch{}
      return {...s};
    }
    return null;
  }
  // La memoria es RESPALDO, no cache: solo manda cuando el almacenamiento fallo
  // (sin permisos, lleno). Si la escritura sale bien, el almacenamiento es la
  // unica verdad y la memoria se suelta.
  function save(id,s){
    // Un indice fuera de rango (viaje completado) no se persiste: no es una estacion.
    if(s&&!integer(s.index,0,last)){memory.delete(id);return true;}
    try{
      if(s){
        const {index,version,...resto}=s;
        localStorage.setItem(key+id,JSON.stringify({...resto,version:2,estacion:sectors[index].id}));
      }else{localStorage.removeItem(key+id);if(keyV1)localStorage.removeItem(keyV1+id);}
      memory.delete(id);
      return true;
    }catch{
      memory.set(id,s?{...s}:null);
      return false;
    }
  }
  // `semilla` es el traspaso desde la Alameda: vidas, puntos y zombies
  // siguen contando, que es lo que hace que sea una campaña y no dos demos.
  function create(id,resume,semilla){
    const safe=(resume&&load(id))||Object.assign(fresh(id),semilla||{});
    // `pasajero`: 0 = el evento del tramo U. Catolica -> Santa Lucia sigue pendiente,
    // 1 = ya salio. Vive en la RUTA y no en el guardado: reanudar desde un control
    // crea una ruta nueva, asi que evento y puntaje (que vuelve al del control)
    // se reinician juntos. Desde el indice 2 en adelante ese tramo ya se corrio.
    // C08: con `mc` se retoma al empezar los jefes, el tren andando y con la luz ya de vuelta: el punto exacto donde entra MC Zombie.
    const c=cfg.apagon,enJefes=!!(cfg.jefes&&safe.mc&&safe.index===last);
    const cam=enJefes?sectors[last-1].start+c.umbral*sectors[last].width+c.senal+c.emerg+c.retorno:sectors[safe.index].start;
    return {via:cfg.id,safe,cam,x:306,ultimoTramo:enJefes,
      pasajero:cfg.pasajero?(safe.index>=cfg.pasajero.tramo?1:0):1,abordo:false,frenaOn:false,sonido:null,
      // C07 · el apagon. fase 0 pendiente, 1 señal, 2 luz de emergencia, 3 retorno, 4 hecho.
      // Vive en la ruta (como el pasajero): reanudar desde un control crea una ruta nueva.
      apagon:cfg.apagon?{fase:safe.index>=cfg.apagon.tramo?4:0,t:0,golpe:false,aviso:false}:null,
      speed:enJefes?1:0,doors:0,lean:0,anden:safe.index&&!enJefes?1:0,
      locked:false,wait:0,stairs:0,banner:0,volatile:false,chain:0,killStep:-9999};
  }
  // Devuelve true cuando las puertas acaban de quedar abiertas en la
  // estación: ese es el momento en que sube una oleada.
  function travel(r,player){
    if(r.safe.index>last){
      // C05: en destino de una linea con `salidaManual` las puertas QUEDAN abiertas y
      // el descenso solo ocurre cuando el jugador llega a la puerta de la derecha:
      // esperar dentro del tren no concede nada. Sin ella (Linea 1) se baja solo.
      if(cfg.salidaManual){
        r.speed=0;r.doors=1;r.anden=1;r.locked=false;
        if(player&&player.x>=cfg.salidaManual&&player.x<=cfg.salidaManual+100&&!r.stairs)r.stairs=1;      // frente a la puerta abierta: desde la cabina hay que caminar
        return false;
      }
      r.stairs=r.stairs||1;return false;
    }
    const meta=sectors[r.safe.index];
    const falta=meta.start-r.cam;
    if(falta<=0){
      r.speed=0;r.lean+=(0-r.lean)*.12;r.anden=1;r.frenaOn=false;
      // EL CONTRATO DE LAS PUERTAS: solo se mueven con el tren detenido, y
      // el tren solo arranca con las puertas cerradas. Las dos mitades
      // viven aquí, una encima de la otra, para que no se puedan separar.
      // R03: con un rival vivo dentro, el tren frena y ESPERA con las puertas
      // cerradas; el grupo del anden solo sube cuando el vagon esta limpio.
      if(r.abordo&&r.doors<=0)return false;
      if(r.doors<1){
        if(!r.doors)r.sonido='abre';
        r.doors=Math.min(1,r.doors+1/PUERTA);
        // Abiertas del todo: suben. `locked` deja al tren esperando hasta
        // que el pasillo quede limpio —el conductor no cierra con zombies
        // dentro—, que es lo mismo que la Alameda hace en cada hito.
        if(r.doors>=1){r.locked=true;r.sonido='timbre';return true;}
      }
      return false;
    }
    if(r.doors>0){if(r.doors===1)r.sonido='cierra';r.doors=Math.max(0,r.doors-1/PUERTA);return false;}
    const frenada=r.speed*r.speed/(2*ACEL);
    const antes=r.speed;
    if(!antes&&!r.frenaOn)r.sonido='arranque';
    if(falta<=frenada&&r.speed>0&&!r.frenaOn){r.frenaOn=true;r.sonido='freno';}   // el aviso de freno suena una vez por parada
    r.speed=falta<=frenada?Math.max(0,r.speed-ACEL):Math.min(1,r.speed+ACEL);
    r.cam=Math.min(meta.start,r.cam+r.speed);
    // La inercia es SOLO visual: las correas y el letrero se van hacia
    // atrás al acelerar. Empujar los cuerpos cambiaría el combate, que está
    // calibrado en demo.js y no es cosa del escenario.
    r.lean+=((antes-r.speed)*620-r.lean)*.18;
    // El andén se funde en los dos sentidos: al frenar aparece y al salir
    // se va. Calculado a secas saltaba de 1 a 0 en el paso en que el tren
    // arranca, que es justo cuando se está mirando por la ventana.
    r.anden+=((falta<=200?1-falta/200:0)-r.anden)*.08;
    if(r.apagon&&r.apagon.fase<4&&r.safe.index===cfg.apagon.tramo)avanzaApagon(r);
    return false;
  }
  // C07 · la falla. Atada a la POSICION (umbral del tramo) y a PASOS (no a reloj):
  // igual a 30, 60 y 120 Hz, y la pausa la congela porque solo corre dentro de
  // `travel`, que se llama una vez por paso. El tren sigue su marcha: la falla y
  // el movimiento son independientes (no abre puertas ni frena por ella).
  function avanzaApagon(r){
    const c=cfg.apagon,a=r.apagon;
    const ini=sectors[c.tramo-1].start,fin=sectors[c.tramo].start;
    if(a.fase===0){
      if((r.cam-ini)/(fin-ini)>=c.umbral){a.fase=1;a.t=0;a.aviso=true;}
      return;
    }
    a.t++;
    if(a.fase===1&&a.t>=c.senal){a.fase=2;a.t=0;a.golpe=true;}
    else if(a.fase===2&&a.t>=c.emerg){a.fase=3;a.t=0;}
    else if(a.fase===3&&a.t>=c.retorno){a.fase=4;a.t=0;}
  }
  // Cuanto se oscurece el FONDO (0 = nada). Sube, se sostiene y vuelve sin
  // parpadear: un solo cambio de sentido en toda la falla, y nunca blanco. Con
  // movimiento reducido es una luz fija. Solo se usa en `back`: suelo, siluetas,
  // sombras, iconos, HUD y la franja de carga se dibujan DESPUES y no se tocan.
  function penumbra(r,reducido){
    const a=r.apagon;
    if(!a||a.fase<1||a.fase>3)return 0;
    const c=cfg.apagon;
    if(reducido)return .4;
    if(a.fase===1)return .3*a.t/c.senal;
    if(a.fase===2)return .3+.35*Math.min(1,a.t/20);
    return .65*(1-a.t/c.retorno);
  }
  // R03 · el pasajero. Un solo evento por viaje, atado a la POSICION del tren y
  // no al reloj (por eso es igual a 30, 60 y 120 Hz). Devuelve una vez el sitio
  // del asiento del que se levanta; con el pasillo lleno (3 rivales) espera sin
  // consumirse. Nunca entra por una puerta: sale de un asiento, dentro del vagon.
  const {tramo:TRAMO_PASAJERO,umbral:UMBRAL_PASAJERO,asiento:ASIENTO}=cfg.pasajero||{};
  // B145 · y en los demás tramos, otros que se levantan: nadie viaja sentado hasta la próxima parada. Mismo contrato: una vez cada uno, atados a la
  // posición, y con el pasillo lleno esperan. El tren no abre hasta que caen (`abordo`).
  function otro(r,vivos){
    const q=(cfg.otros||[]).find((q,k)=>q.tramo===r.safe.index&&!r.otros?.has(k)&&(r.cam-sectors[q.tramo-1].start)/sectors[q.tramo].width>=q.umbral);
    if(!q||r.locked||r.speed<=0||vivos>=3)return null;
    (r.otros??=new Set()).add(cfg.otros.indexOf(q));return {x:q.x,y:392,otro:true};
  }
  function pasajero(r,vivos){return delEvento(r,vivos)||otro(r,vivos);}
  function delEvento(r,vivos){
    if(!cfg.pasajero||r.pasajero||r.safe.index!==TRAMO_PASAJERO||r.locked||r.speed<=0)return null;
    const a=sectors[TRAMO_PASAJERO-1].start,b=sectors[TRAMO_PASAJERO].start;
    if((r.cam-a)/(b-a)<UMBRAL_PASAJERO||r.cam>=b)return null;
    if(vivos>=3)return null;
    r.pasajero=1;
    return {...ASIENTO};
  }
  const visible=r=>Math.min(last,r.safe.index);
  const avance=r=>r.cam/length;
  function wave(r,n,side,steps){
    const group=sectors[visible(r)].waves[n-1]||[];
    return group.map((role,i)=>{
      const puerta=PUERTAS[(i+r.safe.index)%PUERTAS.length];
      return {role,edge:Math.sign(480-puerta)||1,entrada:puerta,
        at:steps+[0,30,78,116][i],y:[404,446,386,425][i]};
    });
  }
  function pista(r,tactil){
    if(r.stairs)return cfg.pistaFin;
    if(r.safe&&r.safe.index>last)return r.detenido?'LA PUERTA ESTÁ ABIERTA   /   BAJA AL ANDÉN':'BAJA POR LA PUERTA DE LA DERECHA  ▸';
    if(r.apagon&&r.apagon.fase===1)return 'FALLA ELÉCTRICA   /   PREPÁRATE';
    if(r.apagon&&(r.apagon.fase===2||r.apagon.fase===3)&&r.speed>.1)
      return tactil?'SAL DEL CARRIL ↕   /   O ESQUIVA':'SAL DEL CARRIL ↕   /   D ESQUIVA';
    if(r.abordo)return r.speed>.1?'EL TREN SIGUE   /   VENCE AL PASAJERO':'PASAJERO A BORDO   /   NO ABREN HASTA VENCERLO';
    if(r.doors>0)return '¡SUBEN POR LAS PUERTAS!';
    if(r.locked)return '';
    return r.speed>.1?'EL TREN NO PARA   /   AGUANTA EL TRAMO':'';
  }
  function aviso(r,sector){
    const next=sectors[r.safe.index];
    // Y aquí se dice en voz alta lo que el contrato garantiza: el tren no
    // arranca hasta que las hojas están cerradas.
    return [next?'PUERTAS CERRADAS   /   PRÓXIMA: '+next.name.toUpperCase()+'  ▸'
                :r.detenido?'LA PUERTA ESTÁ ABIERTA   /   BAJA AL ANDÉN':cfg.avisoFin,cfg.alerta===next?.id?300:130,cfg.alerta===next?.id?cfg.alertaDice:undefined];
  }
  /* EL VAGÓN EN DOS LÁMINAS. En marcha solo cambia lo que pasa por las ventanas; el coche es siempre el mismo dibujo, y rehacerlo
     sesenta veces por segundo hacía del Metro el escenario más pesado del juego, justo cuando más se mira. Las láminas se rehacen
     solo si cambia algo suyo: puertas, estación, inclinación de las correas o tamaño. Van dos porque el reflejo del túnel cae ENTRE
     el piso y los asientos. Viven con la partida y se sueltan con ella. */
  const laminas=new WeakMap();
  const correas=r=>r.reducido?0:Math.round((r.lean||0)*2.4)/100;       // centésimas de radián: medio píxel en la punta
  function lamina(ctx,r,cual,clave,pinta){
    const W=ctx.canvas.width,H=ctx.canvas.height;
    let L=laminas.get(r);if(!L)laminas.set(r,L={});
    let f=L[cual];
    if(!f||f.c.width!==W||f.c.height!==H){
      const c=document.createElement('canvas');c.width=W;c.height=H;const g=c.getContext('2d');
      if(!g){ctx.save();pinta(ctx);ctx.restore();return;}
      g.setTransform(W/960,0,0,H/540,0,0);f=L[cual]={c,g,clave:null};
      c.addEventListener('contextlost',()=>laminas.delete(r));
    }
    if(f.clave!==clave){f.g.clearRect(0,0,960,540);f.g.save();pinta(f.g);f.g.restore();f.clave=clave;}
    ctx.drawImage(f.c,0,0,960,540);
  }
  // Qué andén se ve y dónde cae su inicio en pantalla: el que viene, o el que se dejó atrás mientras queda más cerca.
  function parada(r){
    const k=sectors.findIndex(s=>s.start>=r.cam),i=k<0?last:k;
    const s=r.llega==null&&i>0&&r.cam-sectors[i-1].start<sectors[i].start-r.cam?sectors[i-1]:sectors[i];
    return {id:s.id,nombre:s.name.replace(' · L2',''),off:r.llega??Math.round((s.start-r.cam)*4)};
  }
  const HOJA='andenes-l'+(cfg.id==='linea2'?2:1);
  function back(ctx,r,art=[]){
    ctx.save();
    const {b,grad,line,label,glow,ciudad,afiche,baldosas,maleta,anden2}=tallerMetro(ctx);
    const l2=cfg.id==='linea2',cam=r.cam,hoja=art[4+assets.indexOf(HOJA)],q=parada(r);
    const stop=sectors.findIndex(s=>s.start>=cam);
    const i=stop<0?last:stop;
    const phase=Math.round(cam*(r.reducido?1:5));
    b(0,0,960,540,'#111326');
    if(l2)ciudad(cam+(r.rodado||0));
    else{
      grad(0,100,960,240,['#080b18','#26293a','#090919']);
      for(let x=-(phase%106);x<960;x+=106){
        b(x,100,6,220,'#121125');b(x+6,100,2,220,'#343346');
        b(x+16,219,22,29,'#15192a');b(x+18,220,18,3,'#454759');
      }
      for(const y of [176,193,202,258]){b(0,y,960,6,'#06091a');b(0,y,960,1,'#46455b');}
      for(let x=-(phase%454);x<1140;x+=454){
        glow(x+61,149,174,r.reducido?'#6298ba50':'#84c6f7ba');
        b(x,140,123,16,'#303951');b(x+4,144,114,7,'#cdedff');b(x+5,153,114,2,'#7493b5');
        b(x+7,230,8,3,'#f86a47');
        // Abrazaderas del tendido y nichos que pasan detrás del coche.
        for(const u of [x+5,x+98,x+228,x+388]){
          b(u,171,8,43,'#11111f');b(u+1,173,3,40,'#55536b');
        }
        b(x+263,109,72,172,'#0b0c18');b(x+269,116,59,153,'#171b2c');
        b(x+276,160,45,26,'#614039');label('MT',x+298,179,16,'#eebd82');
        glow(x+292,213,50,'#d5532955');b(x+284,210,16,5,'#fb7f46');
      }
    }
    if(l2&&(r.llega!=null||r.anden>0)){
      // Al llegar frenando, el andén entra por la derecha y se detiene en su lugar; en las otras paradas aparece y se va con el tren.
      const lim=i===last?Cabina.ANDEN:[];
      ctx.save();ctx.globalAlpha=r.llega==null?r.anden:1;
      if(!Andenes.pinta(ctx,hoja,q.id,q.off,0,960,q.nombre,2,...lim))anden2(q.off,0,960,q.nombre,...lim);
      if(q.id==='toesca')Laminas.papel(ctx,art[4+assets.indexOf('v17-01')],q.off+478,214,.6,-.03,['¿Y EL','INFORME?']);      // B143: el mismo papel de Los Héroes, y alguien ya preguntó
      ctx.restore();
    }else if(r.anden>0&&hoja){
      ctx.save();ctx.globalAlpha=r.anden;Andenes.pinta(ctx,hoja,q.id,q.off,0,960,q.nombre,1);ctx.restore();
    }else if(r.anden>0){                                      // sin la hoja pintada, el andén de antes
      ctx.save();ctx.globalAlpha=r.anden;
      grad(0,100,960,242,['#746275','#ead6b6','#84748a']);
      for(let y=118;y<330;y+=27)b(0,y,960,2,'#45304744');
      // La estación anterior sigue visible unos metros tras el cierre.
      const plataforma={name:q.nombre},viaje=q.off;
      const shift=(viaje%330+330)%330;
      for(let x=shift-330;x<960;x+=330){
        for(let j=0;j<6;j++)b(x+j*55,100,1,227,'#47364744');
        b(x,154,330,35,cfg.color);
        label(plataforma.name,x+150,178,20,'#fff',141);
        b(x+38,100,24,235,'#191827');b(x+43,100,4,235,'#535368');
        b(x+64,108,268,12,'#413548');b(x+93,118,161,5,'#ffefb8');
        b(x+62,290,268,12,'#7a3143');
        const modulo=((x-viaje)/330+300)%3;
        if(modulo!==1)afiche(x+234,197,modulo===2);
        b(x+87,234,126,4,'#7e7986');b(x+87,238,126,7,'#332f44');b(x+93,245,6,64,'#312b40');b(x+201,245,6,64,'#312b40');
      }
      grad(0,303,960,78,['#524d66','#c6b5a4']);for(let x=shift-330;x<960;x+=330){
        line(x+63,303,x+50,381,'#332c452f');
        if(((x-viaje)/330+300)%3===1)maleta(x+177,334);
        baldosas(x,350,330);
      }
      ctx.restore();
    }
    lamina(ctx,r,'casco','',casco);
    if(!l2&&!r.reducido){
      ctx.save();ctx.globalAlpha=(1-r.anden)*.42;
      for(let x=-(phase%454);x<1080;x+=454)glow(x+61,392,147,'#84d8ff');
      ctx.restore();
    }
    lamina(ctx,r,'coche',[r.doors,i,correas(r)].join(),g=>coche(g,r,i));
    const pen=penumbra(r,!!r.reducido);
    if(pen>0){
      ctx.fillStyle='rgba(6,3,16,'+pen+')';ctx.fillRect(0,0,960,381);       // pared, ventanas, techo
      ctx.fillStyle='rgba(6,3,16,'+(pen*.4)+')';ctx.fillRect(0,381,960,159); // el suelo se conserva
      // luz de emergencia: ambar fijo en el techo, sin pulso ni blanco
      ctx.globalAlpha=Math.min(1,pen*1.5);ctx.fillStyle=cfg.color;
      for(let x=52;x<960;x+=152)ctx.fillRect(x+3,14,52,4);
      ctx.globalAlpha=1;
    }
    // Al bajar, el vagón se apaga y queda el andén: es la misma idea que
    // la escalera de la Alameda, dicha con la luz en vez de con una lámina.
    if(r.stairs>75){
      ctx.globalAlpha=Math.min(1,(r.stairs-75)/21);
      grad(0,0,960,540,['#2b2436','#120d1f']);
      ctx.fillStyle=cfg.color;ctx.fillRect(0,196,960,46);
      ctx.fillStyle='#fff6db';ctx.font='26px Bungee, sans-serif';ctx.textAlign='center';
      ctx.fillText(cfg.andenFin,480,230);
      ctx.fillStyle='#ffcf61';ctx.fillRect(0,420,960,9);
      ctx.globalAlpha=1;
    }
    const sombra=ctx.createLinearGradient(0,0,0,540);
    sombra.addColorStop(0,'#0d0722aa');sombra.addColorStop(.42,'#12072710');
    sombra.addColorStop(1,'#15082688');
    ctx.fillStyle=sombra;ctx.fillRect(0,0,960,540);
    ctx.restore();
  }
  // Carrocería y piso: lo que va detrás del reflejo del túnel. No cambia nunca.
  function casco(ctx){
    const {b,grad,line,glow}=tallerMetro(ctx);
    grad(0,0,960,119,['#14162a','#71728a','#393951','#d0ccca','#827f90']);
    for(let y=16;y<67;y+=9)b(0,y,960,2,'#22223b');
    for(const x of PUERTAS){
      b(x-145,52,290,18,'#323043');b(x-135,55,270,10,'#fff4cc');
      glow(x,62,120,'#fff1ba52');
    }
    grad(0,381,960,159,['#292439','#605977','#363449','#1d1c30']);
    for(let y=386;y<540;y+=5)b(0,y,960,1,'#bbb4cf20');
    for(let x=0;x<1000;x+=110)line(x,381,x+(x-480)*.21,540,'#14142c70');
    // Reflejo raso de los umbrales. Sus cortes siguen las estrías del suelo.
    for(const x of PUERTAS){
      for(let j=0;j<13;j++){
        const w=42+((j*37+x)%67);
        b(x-w/2,386+j*5,w,2,j<5?'#fee8ba2e':'#e1d9f414');
      }
    }
  }
  // Asientos, puertas, letrero y lo que quedó tirado. La puerta se recoge detrás de la pared.
  function coche(ctx,r,i){
    const {b,grad,line,label,pane,pole,glow,badge}=tallerMetro(ctx);
    const l2=cfg.id==='linea2',n=l2?2:1,name=sectors[i].name.replace(' · L2',''),giro=correas(r);
    for(const x of [315,645,-15,975]){
      for(const d of [-93,77])b(x+d,118,16,263,'#9b99a2');
      grad(x-93,264,186,117,['#c3bdba','#6b667b','#292937']);
      ctx.strokeStyle='#282539';ctx.lineWidth=10;ctx.beginPath();ctx.roundRect(x-79,119,158,147,16);ctx.stroke();
      line(x-61,132,x-10,240,'#b2e4ff20',18);
      b(x-86,312,172,32,'#191526');
      for(let k=-1;k<=1;k++){
        const u=x+k*54;
        pane(u-26,263,52,54,8,'#951e3c');pane(u-24,267,48,42,7,'#d43c47');
        grad(u-26,303,52,24,['#83203a','#fa635d','#ae263d','#56172e']);
        b(u-18,270,30,2,'#ff9884');
      }
      for(const d of [-86,86])pole(x+d,85,296);
      for(let k=-1;k<=1;k++){
        ctx.save();ctx.translate(x+k*51,91);ctx.rotate(-giro);
        b(-3,0,6,29,'#2d2335');line(0,26,-11,49,'#b82036',5);line(0,26,11,49,'#b82036',5);
        b(-12,47,24,5,'#ff4c51');ctx.restore();
      }
    }
    for(const x of PUERTAS){
      ctx.save();ctx.beginPath();ctx.rect(x-73,114,146,267);ctx.clip();
      for(const d of [-1,1]){
        const u=x+(d===-1?-72:0)+d*Math.round(73*r.doors);
        grad(u,115,72,16,['#ccc8c4','#858598']);
        for(const q of [0,61])grad(u+q,130,11,143,['#93939f','#dddcd3','#8b8795'],true);
        grad(u,270,72,113,['#cccac4','#a19fab','#626171']);
        ctx.strokeStyle='#242336';ctx.lineWidth=6;ctx.beginPath();ctx.roundRect(u+9,129,54,141,9);ctx.stroke();
        b(u+(d<0?69:0),115,3,266,'#211c30');b(u+7,280,58,3,cfg.color);
        b(u+7,353,58,15,'#555665');b(u+8,355,56,1,'#b2b0b0');
        for(let y=313;y<341;y+=5){b(u+13,y,46,2,'#535366');b(u+13,y+2,46,1,'#ddd9cd');}
        line(u+15,151,u+53,223,'#c8e5ff22',9);
        line(u+35-4*d,289,u+35+3*d,294,'#353744',3);line(u+35+3*d,294,u+35-4*d,299,'#353744',3);
      }
      ctx.restore();b(x-76,375,152,6,'#1a1a26');b(x-72,377,144,2,'#f1c458');
      if(r.doors){ctx.save();ctx.globalAlpha=.36*r.doors;glow(x,367,123,'#ffe39b');ctx.restore();}
    }
    grad(0,72,960,46,['#696879','#d7d5cc','#bbb7b6','#716f82']);
    b(0,112,960,4,cfg.color);
    // Tres rombos y lamas del altavoz, sin competir con el HUD.
    for(let u=0;u<3;u++){
      const x=270+15*u;
      line(x-6,94,x,84,'#a71a38',5);line(x,84,x+6,94,'#a71a38',5);
      line(x-6,94,x,104,'#a71a38',5);line(x,104,x+6,94,'#a71a38',5);
    }
    for(let y=84;y<=104;y+=4)b(645,y,19,2,'#444053');
    badge(340,94,n);label(l2?'Hospital El Pino →':'San Pablo →',421,100,16,'#141629',120);
    b(515,90,122,5,cfg.color);
    sectors.forEach((s,k)=>pane(512+118*k/last,86,13,13,7,k===i?'#ffeb79':k<i?'#6b6571':'#242738'));
    pane(672,76,268,35,5,'#141422');
    label(r.doors?'AQUÍ':'SIGUE',706,98,13,'#e2c087',53);
    b(735,81,2,24,'#73503a');label(name.toUpperCase(),838,101,19,'#ffce73',188);
    for(const x of PUERTAS)b(x-13,116,26,4,r.doors?'#ffbe38':'#302435');
    // Huellas del brote: papeles bajo el banco, cristal fisurado, luz de falla.
    for(const x of [315,645]){
      b(x-73,346,146,4,'#5f5c6b');
      for(let k=0;k<4;k++)b(x-62+34*k,335,6,3,'#686475');
      for(let k=0;k<(x===315?2:3);k++){
        ctx.save();ctx.translate(x-30+47*k,390+k*24+(x===315?11:0));ctx.rotate(k*.83-.5);
        b(-12,-6,24,14,'#bcb2a7');b(-10,-4,19,3,k===1?'#ab303b':'#484252');
        b(-10,1,14,2,'#77717a');b(-10,4,10,1,'#77717a');ctx.restore();
      }
    }
    for(let j=0;j<7;j++){
      const a=j*1.9,x=687+11*Math.cos(a),y=194+11*Math.sin(a);
      line(687,194,x,y,'#e2edff99',1);line(x,y,x+Math.cos(a+.47)*(19+j*3),y+Math.sin(a+.47)*24,'#e2edff70',1);
    }
  }
  function front(ctx,r){
    ctx.save();
    // Pasamanos verticales del lado de acá. Van al canto para no taparle
    // el pasillo a nadie, y el del centro queda entre dos puertas.
    // Solo los dos de los extremos. Los del centro cruzaban por delante
    // del jugador —medido: el de x=318 pasa por encima de quien empieza en
    // 306— y en un juego de pelea tapar el cuerpo es tapar la jugada.
    for(const px of [16,944]){
      ctx.fillStyle='#110e21';ctx.fillRect(px-5,276,10,264);
      ctx.fillStyle='#6d5f80';ctx.fillRect(px-3,276,4,264);
    }
    // El lado de acá se dice con una barra baja, por debajo de los pies.
    ctx.fillStyle='#120c1f';ctx.fillRect(0,516,960,24);
    ctx.fillStyle='#4a3f5c';ctx.fillRect(0,512,960,6);
    ctx.fillStyle='#6d5f80';ctx.fillRect(0,512,960,2);
    if(r.doors>0){
      ctx.globalAlpha=Math.min(.5,r.doors*.5);
      ctx.fillStyle='#ffcf61';ctx.fillRect(0,536,960,4);
    }
    ctx.restore();
  }
  return {id:cfg.id,etapa:cfg.etapa,sectors,get,length,load,save,create,travel,visible,
    avance,wave,pista,aviso,pasajero,penumbra,parada,publico:'tren',back:fondoDetenido(back),front,
    assets,music:'tunel',title:cfg.title,aria:cfg.aria,goal:cfg.goal,salida:cfg.salida,
    senal:cfg.senal,sigue:cfg.sigue,bono:cfg.bono,conserva:cfg.conserva,final:cfg.final};
};

// ---- Linea 1 (la de siempre, ahora como datos) ----
const Metro=trenDe({
  id:'metro',etapa:2,title:'LÍNEA 1',aria:'Línea 1 hacia San Pablo',goal:'Aguanta el vagón hasta Los Héroes',
  map:[
    ['baquedano','Baquedano',    0,[['walk','walk']]],
    ['ucatolica','U. Católica', 660,[['walk','runner'],['walk','heavy']]],
    ['slucia','Santa Lucía',    900,[['runner','walk','walk'],['heavy','runner']]],
    ['uchile','U. de Chile',    820,[['walk','heavy','runner'],['runner','runner','walk']]],
    // R02: el tramo final de 1040 se parte en 520 + 520, asi que el largo sigue
    // en 3420 y las otras cinco paradas no cambian de sitio ni de dificultad.
    ['moneda','La Moneda',      520,[['walk','walk']]],
    ['heroes','Los Héroes',     520,[['heavy','runner','walk','walk'],['heavy','heavy','runner']]]
  ],
  key:'18z.metro.v2.',keyV1:'18z.metro.v1.',V1:['baquedano','ucatolica','slucia','uchile','heroes'],
  pasajero:{tramo:2,umbral:.35,asiento:{x:645,y:392}},
  otros:[{tramo:1,umbral:.3,x:315},{tramo:1,umbral:.55,x:645},{tramo:2,umbral:.68,x:315},{tramo:3,umbral:.28,x:315},{tramo:3,umbral:.5,x:645},{tramo:4,umbral:.4,x:645},{tramo:5,umbral:.4,x:315}],
  color:'#cf2446',lampa:'#ff6a73',lampOsc:'#3b2030',
  andenFin:'LOS HÉROES',pistaFin:'LOS HÉROES   /   COMBINACIÓN LÍNEA 2',avisoFin:'VAGÓN DESPEJADO   /   BAJA EN LOS HÉROES  ▸',
  salida:{x:810,y:392},
  // C04: Los Héroes es una COMBINACIÓN, no un final. Sin bono ni victoria (la
  // etapa 2 se completa al bajar en Parque O'Higgins), y su guardado se
  // conserva hasta cruzar al pasillo.
  sigue:'combinacion',bono:false,conserva:true,
  senal:{moneda:{tipo:'motivo',claridad:.25,texto:'EN EL ALTAVOZ   /   RE · LA · FA   /   LA SEÑAL SIGUE'}},
  final:['LOS HÉROES','COMBINACIÓN   /   L2 · HOSPITAL EL PINO','COMBINACIÓN  ▸']
});

// ---- Linea 2 (C05): Los Héroes -> Toesca -> Parque O'Higgins, sentido Hospital El Pino ----
// Comparte TODA la física del tren con la Línea 1 y solo cambia de datos: el
// amarillo de la línea, tramos 0 / 840 / 780, dos caminantes al salir, un pesado y
// un corredor en Toesca, y NINGUNA oleada en destino (llegar no puede ser una
// pelea infinita). En Parque O'Higgins las puertas quedan abiertas y se baja por
// la derecha: solo entonces se completa la etapa 2 (bono y postal).
const Linea2=trenDe({
  id:'linea2',etapa:2,title:'LÍNEA 2',aria:'Línea 2 hacia Hospital El Pino',
  goal:'Llega a Parque O’Higgins y baja por la puerta de la derecha',
  map:[
    ['heroes2','Los Héroes · L2',   0,[['walk','walk']]],
    ['toesca','Toesca',           840,[['heavy','runner']]],
    ['parque','Parque O’Higgins', 780,[]]
  ],
  otros:[{tramo:1,umbral:.25,x:645},{tramo:1,umbral:.45,x:315},{tramo:1,umbral:.62,x:645}],
  key:'18z.l2.v1.',
  color:'#ffcf61',lampa:'#ffe9a6',lampOsc:'#4a3a1f',
  andenFin:'PARQUE O’HIGGINS',pistaFin:'PARQUE O’HIGGINS   /   LAS RAMADAS TE ESPERAN',
  avisoFin:'VAGÓN DESPEJADO   /   BAJA POR LA DERECHA  ▸',
  salida:{x:810,y:392},salidaManual:770,
  apagon:{tramo:2,umbral:.4,senal:60,emerg:90,retorno:30},
  jefes:true,      // C08: MC Zombie y el conductor, antes de frenar en el Parque
  alerta:'parque',alertaDice:'CENTRAL: «CONDUCTOR, CONTESTE. HAY UN TREN DETENIDO ADELANTE»',      // B137: desde aquí se sabe que, si nadie frena, choca
  // R04: la etapa 2 paga su victoria al bajar y desde ahi se continua a las Ramadas (etapa 3).
  sigue:'ramadas',bono:true,conserva:false,
  senal:{parque:{tipo:'motivo',claridad:.6,texto:'RE · LA · FA   /   LA SEÑAL CRECE EN PARQUE O’HIGGINS'}},
  final:['STAGE 2 CLEAR','¡DETUVISTE EL TREN!   /   PARQUE O’HIGGINS','RAMADAS  ▸']
});

// 18Z · Combinación de Los Héroes: el pasillo lateral de la Línea 1 a la Línea 2.
//
// Combate en L1, escalera, mezanina y andén de L2. Sin bono intermedio. B137: arriba de la escalera viene la horda de escolares, y antes del tren
// de la Línea 2 hay una máquina de bebidas que se puede romper (las dos, en game/horda.js).
const Combinacion=(()=>{
  const sectors=[{id:'pasillo',name:'Los Héroes · L2',start:0,width:3072,gate:480,
    waves:[['walk','walk','walk'],['walk','runner','heavy']],exit:'clear',floor:[381,467],music:'tunel'}];
  const length=3072,last=0, puerta=2922;
  // B145 · La horda se puede dejar pasar, pero al andén de la Línea 2 nadie llega gratis: ahí espera otro grupo, y hay que vencerlo para subir al tren.
  const CERCOS=Cercos.lista([[1,2560,['walk','runner','walk'],['heavy','walk','runner']]]),pasaron=r=>!r.horda||r.horda.premio||r.horda.fase==='fin';
  const get=id=>sectors.find(s=>s.id===id)??null;
  const key='18z.comb.v1.';
  const memory=new Map();
  const integer=(x,a,b)=>Number.isInteger(x)&&x>=a&&x<=b;
  function fresh(id){
    return {version:1,id,index:0,hp:100,lives:3,kills:0,score:0,elapsed:0,best:0,assist:false};
  }
  const valido=(s,id)=>s&&s.version===1&&s.id===id&&integer(s.index,0,1)&&integer(s.hp,1,100)
    &&integer(s.lives,1,3)&&integer(s.kills,0,999)&&integer(s.score,0,99000)
    &&integer(s.best,0,200)&&typeof s.assist==='boolean'
    &&Number.isFinite(s.elapsed)&&s.elapsed>=0&&s.elapsed<86400;
  function load(id){
    try{
      const s=memory.has(id)?memory.get(id):JSON.parse(localStorage.getItem(key+id));
      return valido(s,id)?{...s}:null;
    }catch{return null;}
  }
  // Memoria como RESPALDO, igual que la Linea 1: solo manda si el almacenamiento fallo.
  function save(id,s){
    try{
      if(s)localStorage.setItem(key+id,JSON.stringify(s));else localStorage.removeItem(key+id);
      memory.delete(id);return true;
    }catch{memory.set(id,s?{...s}:null);return false;}
  }
  function create(id,resume,semilla){
    const safe=(resume&&load(id))||Object.assign(fresh(id),semilla||{});
    return {via:'combinacion',safe,cam:0,x:230,llegado:safe.index>=1,
      locked:false,wait:0,stairs:0,banner:0,volatile:false,chain:0,killStep:-9999,maquina:Maquina.nueva()};
  }
  const furia=r=>r.horda?.fase==='furia';
  const asoma=(r,player)=>r.safe.index>=1&&!r.horda&&r.cam+player.x>=Horda.REGLA.desde;      // arriba de la escalera se los oye venir
  const golpeObjeto=(r,g)=>Maquina.golpe(r.maquina,g,r.paso||0);
  // Antes de la pelea: arranca sola, una vez. Despues: cruzar por la derecha, una vez.
  function travel(r,player){
    if(r.safe.index>=1){
      const mundo=r.cam+player.x;
      // Zona muerta amplia: al limpiar la primera pelea nadie salta de sitio.
      const delta=mundo-(r.anterior??mundo);
      if(furia(r)){r.anterior=mundo;r.nivel=altura(mundo);return false;}      // despertó la horda: de aquí no se sale sin pelear
      if(player.x>490&&(delta>0||player.x>=910))r.cam+=Math.min(7,player.x-490);
      if(delta<0&&player.x<340)r.cam+=Math.max(delta,player.x-340);
      r.cam=Math.max(0,Math.min(length-960,r.cam));
      player.x=mundo-r.cam;r.anterior=mundo;r.nivel=altura(mundo);
      if(pasaron(r)&&Cercos.llega(CERCOS,r,mundo))return true;
      if(mundo>=puerta&&!r.stairs&&!Cercos.falta(CERCOS,r))r.stairs=1;
      return false;
    }
    if(!r.llegado){r.llegado=true;r.locked=true;return true;}
    return false;
  }
  const visible=()=>0;
  const avance=(r,player)=>r.safe.index<1?.1:.5+.5*Math.min(1,Math.max(0,(r.cam+player.x)/puerta));
  function wave(r,n,side,steps){
    const group=Cercos.olas(r,sectors[0])[n-1]||[];
    return group.map((role,i)=>({role,edge:i%2?-side:side,at:steps+[0,40,95][i],y:[408,446,425][i]}));
  }
  function pista(r,tactil){
    if(r.stairs)return 'A BORDO   /   L2 · HOSPITAL EL PINO';
    if(r.lata)return 'TOMA LA LATA   /   ENERGÍA AL MÁXIMO';
    if(!Maquina.rota(r.maquina)&&r.cam>1800&&r.cam<2180)return r.maquina.g?'¡DALE, DALE!   /   '+(Maquina.REGLA.golpes-r.maquina.g)+' MÁS Y SUELTA LA BEBIDA':'¿UNA BEBIDA?   /   PÉGALE A LA MÁQUINA · O SIGUE AL TREN  ▸';
    if(r.cam>1840)return 'ENTRA AL TREN   ▸';
    if(r.cam>980)return 'ANDÉN L2   /   HOSPITAL EL PINO   ▸';
    if(r.cam>230)return 'SUBE A LA MEZANINA   ▸';
    return tactil?'PALANCA   /   SIGUE LA FLECHA AMARILLA  ▸':'AVANZA CON LA FLECHA DERECHA   /   SIGUE LA AMARILLA  ▸';
  }
  const aviso=()=>['PASILLO LIBRE   /   L2 · HOSPITAL EL PINO  ▸',130];
  // La altura de cámara se calcula en el mismo punto que la huella del jugador.
  const altura=x=>Math.max(0,Math.min(216,(x-960)*.375));
  const ASSETS=['publico-01','combina-01','combina-02','maquina-01','v17-01'];
  const maquina=(ctx,r,art)=>{if(r.cam>1500)Maquina.pinta(ctx,art[7],r.maquina,Maquina.REGLA.y-10-altura(Maquina.REGLA.x),r.paso||0,!!r.reducido,r.cam>1780&&r.cam<2200);};
  function back(ctx,r,art=[]){
    const {b,grad,line,label,pane,pole,glow,badge,ciudad,afiche,baldosas,maleta}=tallerMetro(ctx);
    ctx.save();
    b(0,0,960,540,'#101324');
    if(r.cam>1100)ciudad(r.cam);
    ctx.translate(-Math.round(r.cam),Math.round(r.nivel||0));
    function cartel(x,y,n,s){
      for(const u of [x-128,x+128])b(u,y-58,6,58,'#202034');
      b(x-161,y-2,322,55,'#151323');b(x-158,y,316,47,'#27293b');
      b(x-156,y+45,312,4,n===1?'#ee2340':'#ffd33d');
      badge(x-131,y+24,n);label(s,x+19,y+31,21,'#fff8dc',255);
    }
    if(Andenes.combinacion(ctx,[art[5],art[6]],r.cam)){      // pintada; los nombres los escribe el código, colgados debajo del marcador
      for(const [x,y,n,s] of [[367,76,1,'Los Héroes'],[748,76,2,'Combinación  →'],[1822,-140,2,'Hospital El Pino  →'],[2500,-140,2,'Los Héroes'],[2884,-140,2,'Hospital El Pino  →']])if(Math.abs(x-480-r.cam)<650)cartel(x,y,n,s);
      if(r.cam<960)Laminas.papel(ctx,art[8],843,236,.93,.02,['¿ESPUMA?','DA AVISO']);      // B143: la pista que nadie explica
      maquina(ctx,r,art);ctx.restore();sale(ctx,r);return;
    }
    function tren(x,n){
      grad(x,125,636,239,['#595a70','#f2e6d5','#ada9b4','#655c72']);
      b(x,305,636,32,'#ba1933');b(x,338,636,19,'#2b304f');
      for(let j=0;j<4;j++){
        const u=x+10+j*156;
        pane(u,163,142,111,14,'#242333');pane(u+6,171,130,95,11,'#3f4358');
        line(u+22,179,u+58,257,'#727990',7);b(u+6,248,130,13,'#852c4a');
      }
      pane(x+252,132,148,233,8,'#181826');
      grad(x+260,140,132,219,['#b5b1ab','#535569','#29283e']);
      b(x+261,178,130,86,'#19192e');b(x+263,253,126,31,'#a6233e');
      for(const u of [x+265,x+385])pole(u,146,183);
      b(x+275,145,97,6,'#fff4b0');b(x+256,352,140,6,'#ffd75d');
      badge(x+227,291,n);
      for(const d of [12,175,413,545]){
        b(x+d,142,86,4,'#d6d3c9');
        for(let k=0;k<8;k++)b(x+d+k*9,148,5,6,'#514e63');
        b(x+d,342,78,3,'#81808b');
      }
      // Placa del coche, franjas de seguridad y luz sobre el vano.
      b(x+413,279,88,21,'#2b293d');label('NS-16',x+457,295,15,'#e3ddce');
      for(let k=0;k<13;k++)line(x+260+k*10,358,x+266+k*10,352,'#463749',4);
      glow(x+326,145,77,'#ffd66f44');
    }
    if(r.cam<2112){
      grad(0,-216,2112,596,['#19162e','#76687a','#d0ac93','#564a60']);
      for(let x=0;x<2112;x+=74)b(x,-192,2,552,'#3e324355');
      for(let y=-192;y<360;y+=32)b(0,y,2112,2,'#41334a55');
      for(let x=0;x<2112;x+=216){
        const y=43-altura(x);
        b(x,y-231,216,259,'#242135');b(x,y,216,13,'#4b455a');
        b(x+28,y+23,163,7,'#fff3c5');glow(x+108,y+28,131,'#fdd58555');
      }
      b(0,177,960,39,'#b72337');label('Los Héroes',760,204,24,'#fff');
      tren(-96,1);
      for(const x of [552,888,1602,2068]){
        const y=-altura(x);
        grad(x,y+47,52,334,['#181829','#4e4a5e','#191829'],true);
        b(x,y+193,52,22,x<960?'#bd243e':'#ffc728');
      }
      afiche(626,232);afiche(709,232,true);
      maleta(801,355);
      cartel(367,79,1,'Los Héroes');
      cartel(777,71,2,'Combinación  →');
      // Mural geométrico detrás de la escalera.
      for(let j=0;j<6;j++){
        const x=974+102*j,y=184-altura(x);
        for(let k=0;k<4;k++){
          line(x+k*19,y,x+k*19+34,y+67,['#4d3948','#a33940','#6e4a55','#b7614a'][k],15);
          line(x+k*19+34,y+67,x+k*19+5,y+115,'#685862',14);
        }
      }
      cartel(1813,-53,2,'Hospital El Pino  →');
      afiche(1955,14);maleta(1663,140);
      b(1693,4,214,110,'#24263c');b(1698,9,204,100,'#dfd3b7');
      label('RED DE METRO',1800,28,12,'#24263c');
      for(let k=0;k<4;k++){
        const c=['#dc1936','#e9a619','#11775f','#58559c'][k],y=41+k*13;
        line(1710,y,1786,y,c,4);line(1786,y,1816,96-14*k,c,4);line(1816,96-14*k,1884,96-14*k,c,4);
        for(let x=1721;x<1786;x+=18)b(x,y-3,5,6,'#252437');
      }
    }
    if(r.cam>1152){
      b(2112,-216,960,98,'#272439');
      for(let x=2112;x<3072;x+=152){
        b(x,-156,14,329,'#243251');line(x,-81,x+80,-156,'#424b74',11);
        b(x+29,-142,108,6,'#fff6ba');
      }
      ctx.save();ctx.translate(0,-216);tren(2596,2);
      cartel(2343,98,2,'Los Héroes');cartel(2856,73,2,'Hospital El Pino  →');ctx.restore();
    }
    function piso(a,z,h){
      const y=359-h;
      grad(a,y,z-a,404,['#9b8a88','#564e64','#15152c']);
      for(let x=a;x<z;x+=72)b(x,y,2,404,'#231e354f');
      for(let k=0;k<10;k++)b(a,y+42*k,z-a,2,'#211d334f');
      const desde=Math.max(a,a+110*Math.floor((r.cam-a)/110));
      for(let x=desde;x<Math.min(z,r.cam+960);x+=110)baldosas(x,y+5,Math.min(110,z-x));
      for(let x=a+46;x<z;x+=364){
        if(x<r.cam-32||x>r.cam+990)continue;
        ctx.save();ctx.translate(x,y+48+(x%67));ctx.rotate(x*.043);
        b(-14,-8,28,18,'#d4c8ae');b(-12,-6,23,4,'#82263a');
        for(let j=0;j<3;j++)b(-11,j*3,18,1,'#5e5261');
        ctx.restore();
      }
      for(let x=a+82;x<z;x+=218)label('➜',x,y+137,37,'#ffcf53');
    }
    piso(0,960,0);piso(1536,3072,216);
    if(r.cam<1536){
      for(let x=960;x<1536;x+=24){
        const y=359-altura(x);
        b(x,y,24,406,'#62596a');b(x,y,24,8,'#ffc337');b(x,y+8,2,397,'#403c53');
        b(x,y+146,24,5,'#b39974');
        for(let k=0;k<4;k++)b(x+3+k*5,y+12,2,130,'#39354b66');
        b(x,y+150,24,7,'#2e2944');b(x+2,y+12,2,125,'#aca2a555');
        if(x%96===0)pole(x,y-110,110);
      }
      line(960,248,1536,32,'#292738',10);line(960,245,1536,29,'#e3ddd4',3);
    }
    maquina(ctx,r,art);ctx.restore();sale(ctx,r);
  }
  function sale(ctx,r){if(r.stairs>70){ctx.save();ctx.globalAlpha=(r.stairs-70)/26;ctx.fillStyle='#101224';ctx.fillRect(0,0,960,540);ctx.restore();}}
  function front(){}
  return {id:'combinacion',etapa:2,sectors,get,length,load,save,create,travel,visible,
    avance,wave,pista,aviso,publico:'pasillo',altura,asoma,golpeObjeto,back:fondoDetenido(back),front,
    lugar:x=>x<960?'Los Héroes · L1':x<1536?'Combinación':x<2112?'Mezanina':'Los Héroes · L2',
    assets:ASSETS,music:'tunel',title:'COMBINACIÓN',aria:'Combinación en Los Héroes',
    goal:'Cruza el pasillo hasta la Línea 2',salida:{x:810,y:360},
    // C05: la L2 ya existe. El guardado se conserva hasta cruzar a ella.
    sigue:'linea2',bono:false,conserva:true,
    final:['COMBINACIÓN','L2 · HOSPITAL EL PINO','LÍNEA 2  ▸']};
})();
