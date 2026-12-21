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
    return {via:cfg.id,safe,cam:sectors[safe.index].start,x:306,
      pasajero:cfg.pasajero?(safe.index>=cfg.pasajero.tramo?1:0):1,abordo:false,frenaOn:false,sonido:null,
      // C07 · el apagon. fase 0 pendiente, 1 señal, 2 luz de emergencia, 3 retorno, 4 hecho.
      // Vive en la ruta (como el pasajero): reanudar desde un control crea una ruta nueva.
      apagon:cfg.apagon?{fase:safe.index>=cfg.apagon.tramo?4:0,t:0,golpe:false,aviso:false}:null,
      speed:0,doors:0,lean:0,anden:safe.index?1:0,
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
        if(player&&player.x>=cfg.salidaManual&&!r.stairs)r.stairs=1;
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
        r.doors=Math.min(1,r.doors+1/PUERTA);
        // Abiertas del todo: suben. `locked` deja al tren esperando hasta
        // que el pasillo quede limpio —el conductor no cierra con zombies
        // dentro—, que es lo mismo que la Alameda hace en cada hito.
        if(r.doors>=1){r.locked=true;r.sonido='timbre';return true;}
      }
      return false;
    }
    if(r.doors>0){r.doors=Math.max(0,r.doors-1/PUERTA);return false;}
    const frenada=r.speed*r.speed/(2*ACEL);
    const antes=r.speed;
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
  function pasajero(r,vivos){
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
    if(r.safe&&r.safe.index>last)return 'BAJA POR LA PUERTA DE LA DERECHA  ▸';
    if(r.apagon&&r.apagon.fase===1)return 'FALLA ELÉCTRICA   /   PREPÁRATE';
    if(r.apagon&&(r.apagon.fase===2||r.apagon.fase===3)&&r.speed>.1)
      return tactil?'SAL DEL CARRIL ↕   /   ESQUIVA O SALTA':'SAL DEL CARRIL ↕   /   ESPACIO ESQUIVA · L SALTA';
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
                :cfg.avisoFin,130];
  }
  /* ---------- el vagón ----------
     Luz de emergencia, no luz de vagón. Un interior blanco de verdad
     —el NS-93 es crema y rojo— habría dejado los cuerpos, que están
     dibujados contra noche, ilegibles sobre su propio fondo. Con la
     emergencia encendida el rojo del techo da el color de la línea y el
     túnel aporta la única luz fría que entra. */
  function luz(ctx,x,y,w,h,a,b){
    const g=ctx.createLinearGradient(0,y,0,y+h);
    g.addColorStop(0,a);g.addColorStop(1,b);
    ctx.fillStyle=g;ctx.fillRect(x,y,w,h);
  }
  // El túnel visto por una ventana. Lo mismo sirve para las del costado y
  // para las de las hojas, y por eso es una función y no dos: una puerta
  // cerrada tiene que enseñar el mismo túnel que la pared de al lado, o se
  // lee como un tablón.
  function tunel(ctx,r,x,y,w,h){
    ctx.save();
    ctx.beginPath();ctx.rect(x,y,w,h);ctx.clip();
    luz(ctx,x,y,w,h,'#120d24','#1b1430');
    if(r.anden>.02){
      ctx.globalAlpha=r.anden;
      luz(ctx,x,y,w,h,'#342b40','#53424c');
      ctx.fillStyle='#ffcf61';ctx.fillRect(x,y+h-26,w,7);
      ctx.globalAlpha=1;
    }
    // Las luces del túnel pasan a la velocidad del tren: es el único sitio
    // donde se ve que el vagón avanza, así que tienen que leerse.
    const paso=(r.cam*2.6)%104;
    for(let i=-1;i*104-paso<w+104;i++){
      const lx=x+i*104-paso;
      ctx.globalAlpha=.1*(1-r.anden);
      ctx.fillStyle='#9ce6f5';ctx.fillRect(lx-26,y,26,h);
      ctx.globalAlpha=.62*(1-r.anden);
      ctx.fillStyle='#bdf2ff';ctx.fillRect(lx,y,6,h);
      ctx.globalAlpha=.2*(1-r.anden);
      ctx.fillStyle='#4d87a0';ctx.fillRect(lx+6,y,40,h);
    }
    ctx.globalAlpha=.14;ctx.fillStyle='#fff6db';ctx.fillRect(x,y+h*.62,w,4);
    ctx.globalAlpha=1;
    ctx.restore();
    ctx.strokeStyle='#372c49';ctx.lineWidth=5;ctx.strokeRect(x+2,y+2,w-4,h-4);
  }
  function ventana(ctx,r,x,w){tunel(ctx,r,x,96,w,118);}
  function puerta(ctx,r,cx){
    const hoja=72, abre=Math.round(hoja*r.doors);
    // El hueco que dejan al apartarse: iluminado cuando da al andén.
    ctx.fillStyle='#120d1f';ctx.fillRect(cx-hoja,64,hoja*2,250);
    if(r.doors>0){
      ctx.save();ctx.globalAlpha=Math.min(1,r.doors*1.6);
      // La puerta abierta tiene que GANARLE en luz a todo lo demás: es por
      // donde suben, y en una pantalla llena de paneles verticales del
      // mismo valor el ojo no encontraba cuál era el hueco.
      luz(ctx,cx-hoja,64,hoja*2,250,'#95798a','#33253b');
      ctx.fillStyle='#ffcf61';ctx.fillRect(cx-hoja,296,hoja*2,7);
      ctx.restore();
      // Y la luz del andén cae al pasillo: eso lo dice sin un solo rótulo.
      ctx.save();ctx.globalAlpha=.13*r.doors;
      ctx.fillStyle='#ffd9a8';
      ctx.beginPath();ctx.moveTo(cx-hoja,386);ctx.lineTo(cx+hoja,386);
      ctx.lineTo(cx+hoja+54,540);ctx.lineTo(cx-hoja-54,540);ctx.closePath();ctx.fill();
      ctx.restore();
    }
    for(const lado of [-1,1]){
      const bx=lado<0?cx-hoja-abre:cx+abre;
      ctx.fillStyle='#2c2440';ctx.fillRect(bx,64,hoja,250);
      ctx.fillStyle='#3a3050';ctx.fillRect(bx+3,67,hoja-6,244);
      tunel(ctx,r,bx+10,98,hoja-20,112);
      // La goma roja va donde las hojas se juntan: es lo que dice de un
      // vistazo si la puerta está abierta o solo mal dibujada.
      // La goma es una junta, no una franja de marca: delgada y oscura,
      // con el rojo de la línea solo a la altura de la mano.
      ctx.fillStyle='#2a1420';ctx.fillRect(lado<0?bx+hoja-4:bx,64,4,250);
      ctx.fillStyle=cfg.color;ctx.fillRect(lado<0?bx+hoja-4:bx,214,4,56);
      ctx.fillStyle='#8d8098';ctx.fillRect(lado<0?bx+hoja-19:bx+14,224,5,30);
    }
    ctx.fillStyle=r.doors>0?'#ffcf61':'#6b5730';
    ctx.fillRect(cx-hoja-4,384,hoja*2+8,5);
  }
  function back(ctx,r){
    ctx.save();
    luz(ctx,0,0,960,394,'#171026','#241a2e');
    // Techo con la luz de emergencia de la línea.
    ctx.fillStyle='#120c1f';ctx.fillRect(0,0,960,58);
    luz(ctx,0,44,960,16,cfg.color+'88',cfg.color+'00');
    for(let x=52;x<960;x+=152){
      ctx.fillStyle=cfg.lampOsc;ctx.fillRect(x,12,58,9);
      ctx.fillStyle=cfg.lampa;ctx.fillRect(x+3,14,52,4);
    }
    // Pared del fondo: ventanas y las tres puertas.
    const puertas=PUERTAS;
    let x=0;
    for(const cx of puertas){
      if(cx-76>x)ventana(ctx,r,x+6,cx-76-x-12);
      x=cx+76;
    }
    if(x<960)ventana(ctx,r,x+6,954-x);
    ctx.fillStyle='#1d1527';ctx.fillRect(0,214,960,26);
    // Asientos corridos bajo las ventanas, entre puerta y puerta.
    let s=0;
    for(const cx of [...puertas,1036]){
      if(cx-76>s+8){
        const w=cx-76-s-16;
        ctx.fillStyle='#232a4d';ctx.fillRect(s+8,240,w,58);
        ctx.fillStyle='#2e3766';ctx.fillRect(s+8,240,w,12);
        ctx.fillStyle='#161a33';ctx.fillRect(s+8,298,w,10);
        for(let q=s+8;q<s+8+w-26;q+=52){ctx.fillStyle='#1b2142';ctx.fillRect(q+24,246,4,46);}
      }
      s=cx+76;
    }
    for(const cx of puertas)puerta(ctx,r,cx);
    // EL LETRERO DEL ANDÉN VA UNA SOLA VEZ, sobre la puerta del centro.
    // Repetido en cada ventana se partía en dos cada vez que una hoja se
    // deslizaba por delante, y un rótulo cortado se lee como un fallo.
    if(r.anden>.25){
      ctx.save();
      ctx.globalAlpha=Math.min(1,(r.anden-.25)/.35);
      ctx.fillStyle='#120d1f';ctx.fillRect(410,100,140,40);
      ctx.fillStyle=cfg.color;ctx.fillRect(414,104,132,32);
      ctx.fillStyle='#fff6db';ctx.font='14px Bungee, sans-serif';ctx.textAlign='center';
      ctx.fillText(sectors[Math.min(last,r.safe.index)].name.toUpperCase(),480,126);
      ctx.restore();
    }
    // Barra y correas: la inercia se lee aquí y en ningún otro sitio.
    ctx.fillStyle='#564a63';ctx.fillRect(0,78,960,7);
    ctx.fillStyle='#766889';ctx.fillRect(0,78,960,3);
    for(let i=0;i<13;i++){
      const bx=42+i*72;
      ctx.save();ctx.translate(bx,85);ctx.rotate(Math.atan(r.lean/1400));
      ctx.fillStyle='#3d3450';ctx.fillRect(-2,0,4,34);
      ctx.strokeStyle='#5d5170';ctx.lineWidth=4;
      ctx.beginPath();ctx.ellipse(0,44,10,12,0,0,Math.PI*2);ctx.stroke();
      ctx.restore();
    }
    // Zócalo: sin él quedaban setenta píxeles de pared vacía entre el
    // asiento y el suelo, justo a la altura de los pies.
    luz(ctx,0,308,960,73,'#211a2d','#17111f');
    ctx.fillStyle=cfg.color+'55';ctx.fillRect(0,312,960,3);
    // Piso del pasillo: la franja pisable, con su veta y su junta.
    luz(ctx,0,381,960,159,'#2e2338','#1a1326');
    ctx.fillStyle='#45354f';ctx.fillRect(0,381,960,4);
    for(let v=-(Math.round(r.cam)%128);v<960;v+=128){
      ctx.fillStyle='#3a2c46';ctx.fillRect(v,391,118,3);
    }
    // Charco de luz bajo cada plafón: ancla el vagón al techo que ya está
    // dibujado y evita que el pasillo se lea como un fondo plano.
    for(let x=81;x<960;x+=152){
      const g=ctx.createRadialGradient(x,381,10,x,381,168);
      g.addColorStop(0,'#ff7a8022');g.addColorStop(1,'#ff7a8000');
      ctx.fillStyle=g;ctx.fillRect(x-168,381,336,159);
    }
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
      luz(ctx,0,0,960,540,'#2b2436','#120d1f');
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
    avance,wave,pista,aviso,pasajero,penumbra,back,front,
    assets:[],music:'tunel',title:cfg.title,aria:cfg.aria,goal:cfg.goal,salida:cfg.salida,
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
  key:'18z.l2.v1.',
  color:'#ffcf61',lampa:'#ffe9a6',lampOsc:'#4a3a1f',
  andenFin:'PARQUE O’HIGGINS',pistaFin:'PARQUE O’HIGGINS   /   LAS RAMADAS TE ESPERAN',
  avisoFin:'VAGÓN DESPEJADO   /   BAJA POR LA DERECHA  ▸',
  salida:{x:810,y:392},salidaManual:770,
  apagon:{tramo:2,umbral:.4,senal:60,emerg:90,retorno:30},
  // R04: la etapa 2 paga su victoria al bajar y desde ahi se continua a las Ramadas (etapa 3).
  sigue:'ramadas',bono:true,conserva:false,
  senal:{parque:{tipo:'motivo',claridad:.6,texto:'RE · LA · FA   /   LA SEÑAL CRECE EN PARQUE O’HIGGINS'}},
  final:['STAGE 2 CLEAR','PARQUE O’HIGGINS   /   LAS RAMADAS TE ESPERAN','RAMADAS  ▸']
});

// 18Z · Combinación de Los Héroes: el pasillo lateral de la Línea 1 a la Línea 2.
//
// Es un escenario de UNA pantalla, con el mismo contrato que la Alameda y la
// Línea 1 (`demo.js` no sabe cuál está jugando). Amarillo en vez de rojo: es el
// color de la L2. Se pelea con tres rivales —dos caminantes y un corredor— y se
// cruza por la escalera de la derecha UNA vez. La Línea 2 todavía no existe, así
// que el final es «Combinación lista · Fin de la prueba»: sin bono, sin postal de
// victoria y sin victoria final (eso es de la etapa 2, al bajar en Parque O'Higgins).
const Combinacion=(()=>{
  const sectors=[{id:'pasillo',name:'Los Héroes · L2',start:0,width:960,gate:480,
    waves:[['walk','walk'],['runner']],exit:'clear',floor:[381,467],music:'tunel'}];
  const length=960,last=0;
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
      locked:false,wait:0,stairs:0,banner:0,volatile:false,chain:0,killStep:-9999};
  }
  // Antes de la pelea: arranca sola, una vez. Despues: cruzar por la derecha, una vez.
  function travel(r,player){
    if(r.safe.index>=1){
      if(player.x>=880&&!r.stairs)r.stairs=1;
      return false;
    }
    if(!r.llegado){r.llegado=true;r.locked=true;return true;}
    return false;
  }
  const visible=()=>0;
  const avance=(r,player)=>r.safe.index<1?.1:.5+.5*Math.min(1,Math.max(0,player.x/880));
  function wave(r,n,side,steps){
    const group=sectors[0].waves[n-1]||[];
    return group.map((role,i)=>({role,edge:i%2?-side:side,at:steps+[0,40][i],y:[408,446][i]}));
  }
  function pista(r,tactil){
    if(r.stairs)return 'BAJANDO A LA LÍNEA 2';
    return tactil?'PALANCA   /   SIGUE LA FLECHA AMARILLA  ▸':'D O FLECHA DERECHA   /   SIGUE LA FLECHA AMARILLA  ▸';
  }
  const aviso=()=>['PASILLO LIBRE   /   L2 · HOSPITAL EL PINO  ▸',130];
  function luz(ctx,x,y,w,h,a,b){
    const g=ctx.createLinearGradient(0,y,0,y+h);g.addColorStop(0,a);g.addColorStop(1,b);
    ctx.fillStyle=g;ctx.fillRect(x,y,w,h);
  }
  function flecha(ctx,x,y,w,color){
    ctx.fillStyle=color;
    ctx.beginPath();ctx.moveTo(x,y-14);ctx.lineTo(x+w-30,y-14);ctx.lineTo(x+w-30,y-30);
    ctx.lineTo(x+w,y);ctx.lineTo(x+w-30,y+30);ctx.lineTo(x+w-30,y+14);ctx.lineTo(x,y+14);
    ctx.closePath();ctx.fill();
  }
  function back(ctx,r){
    ctx.save();
    luz(ctx,0,0,960,394,'#1b1424','#2a2030');
    // techo con luz de emergencia AMARILLA (L2)
    ctx.fillStyle='#120c1f';ctx.fillRect(0,0,960,58);
    luz(ctx,0,44,960,16,'#ffcf6188','#ffcf6100');
    for(let x=52;x<960;x+=152){ctx.fillStyle='#4a3a1f';ctx.fillRect(x,12,58,9);ctx.fillStyle='#ffd978';ctx.fillRect(x+3,14,52,4);}
    // pared de azulejo con la franja amarilla de la linea
    luz(ctx,0,64,960,244,'#2c2434','#1e1727');
    for(let x=0;x<960;x+=64){ctx.fillStyle='#ffffff08';ctx.fillRect(x,64,2,244);}
    ctx.fillStyle='#ffcf61';ctx.fillRect(0,214,960,18);
    ctx.fillStyle='#6b5730';ctx.fillRect(0,232,960,4);
    // rotulo grande: simbolo L2 + destino
    ctx.fillStyle='#120d1f';ctx.fillRect(180,84,600,104);
    ctx.fillStyle='#ffcf61';ctx.fillRect(184,88,592,96);
    ctx.fillStyle='#120d1f';ctx.beginPath();ctx.arc(244,136,34,0,Math.PI*2);ctx.fill();
    ctx.fillStyle='#ffcf61';ctx.font='700 30px Bungee, sans-serif';ctx.textAlign='center';ctx.fillText('L2',244,148);
    ctx.fillStyle='#120d1f';ctx.textAlign='left';ctx.font='700 30px Bungee, sans-serif';
    ctx.fillText('HOSPITAL EL PINO',302,130);
    ctx.font='700 17px Bungee, sans-serif';ctx.fillText('COMBINACIÓN  ·  LOS HÉROES',302,164);
    flecha(ctx,690,136,70,'#120d1f');
    // hueco de la escalera a la derecha
    luz(ctx,800,236,160,72,'#07040f','#120d1f');
    for(let i=0;i<5;i++){ctx.fillStyle=i%2?'#2a2030':'#3a2e40';ctx.fillRect(800+i*8,244+i*12,160-i*8,10);}
    ctx.fillStyle='#ffcf61';ctx.fillRect(792,232,8,76);
    // piso
    luz(ctx,0,308,960,73,'#211a2d','#17111f');
    luz(ctx,0,381,960,159,'#2e2338','#1a1326');
    ctx.fillStyle='#45354f';ctx.fillRect(0,381,960,4);
    // flecha amarilla pintada en el piso, repetida hacia la derecha
    for(let x=120;x<800;x+=170){ctx.globalAlpha=.5;flecha(ctx,x,430,96,'#ffcf61');ctx.globalAlpha=1;}
    // al bajar, la escalera se traga la escena
    if(r.stairs>75){
      ctx.globalAlpha=Math.min(1,(r.stairs-75)/21);
      luz(ctx,0,0,960,540,'#3a2f12','#120d1f');
      ctx.fillStyle='#ffcf61';ctx.fillRect(0,196,960,46);
      ctx.fillStyle='#120d1f';ctx.font='26px Bungee, sans-serif';ctx.textAlign='center';
      ctx.fillText('LÍNEA 2',480,230);
      ctx.globalAlpha=1;
    }
    const sombra=ctx.createLinearGradient(0,0,0,540);
    sombra.addColorStop(0,'#0d0722aa');sombra.addColorStop(.42,'#12072710');sombra.addColorStop(1,'#15082688');
    ctx.fillStyle=sombra;ctx.fillRect(0,0,960,540);
    ctx.restore();
  }
  function front(ctx){
    ctx.save();
    ctx.fillStyle='#120c1f';ctx.fillRect(0,516,960,24);
    ctx.fillStyle='#ffcf6155';ctx.fillRect(0,512,960,4);
    ctx.restore();
  }
  return {id:'combinacion',etapa:2,sectors,get,length,load,save,create,travel,visible,
    avance,wave,pista,aviso,back,front,
    assets:[],music:'tunel',title:'COMBINACIÓN',aria:'Combinación en Los Héroes',
    goal:'Cruza el pasillo hasta la Línea 2',salida:{x:880,y:392},
    // C05: la L2 ya existe. El guardado se conserva hasta cruzar a ella.
    sigue:'linea2',bono:false,conserva:true,
    final:['COMBINACIÓN','L2 · HOSPITAL EL PINO','LÍNEA 2  ▸']};
})();
