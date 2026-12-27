// 18Z · B137 y B138 · La horda de escolares y la máquina de bebidas de la combinación de Los Héroes. REGLAS puras y dibujo; `demo.js` las integra.
//
// La horda baja por el pasillo hacia quien juega y mete miedo: llenan la pantalla de lado a lado, tiembla el piso y no paran de llegar (B138: eran 16 y
// parecían un curso; ahora son un colegio). Pero todos van mirando el celular: si nadie los toca, pasan de largo y no hacen NADA. Si se golpea a uno,
// despiertan todos y ahí sí hay que pelear con la horda entera. Son rivales comunes de `foes` (misma vida, mismo daño): lo propio es cómo caminan mientras
// no levantan la vista, y cómo rodean y se turnan cuando atacan. Como son tantos, cada dieciséis que caen uno suelta su colación.
const Horda=(()=>{
  const N=64,DESDE=1400;                                       // cuántos vienen, y desde qué punto del pasillo se los oye
  const CERCA=8,MANOS=3;                                       // cuántos encima y cuántos golpes en preparación a la vez; el resto rodea y espera
  const REGLA={n:N,desde:DESDE,cerca:CERCA,manos:MANOS,hp:36,premio:500,colacion:16};
  const TEXTO={
    viene:'¡UNA HORDA!   /   ¡VIENEN TODOS PARA ACÁ!',duda:'VAN PEGADOS AL CELULAR…   /   NO LOS TOQUES',pasa:'NI TE MIRAN   /   SIGUE CAMINANDO  ▸',
    furia:'¡LOS DESPERTASTE A TODOS!',pelea:'¡AHORA SÍ TE VIERON!   /   DESPEJA EL PASILLO',
    paso:['PASARON DE LARGO   /   +500 PTS POR LA PACIENCIA',150],cayo:['¡CAYÓ LA HORDA ENTERA!   /   PASILLO LIBRE  ▸',150]};
  // Nacen fuera de la vista, por la derecha, en desorden pero siempre igual: la partida no depende del azar.
  function nueva(cam){
    const l=[];
    for(let i=0;i<N;i++)l.push({horda:true,x:1000+i*19+(i*37)%23,y:383+Math.round(i*.618%1*82),face:-1,vel:98+(i*7)%5*5,lado:i%2?1:-1,traza:[0,1,1,0,1,0,0,1][i%8]?'escolara':'escolar',hp:REGLA.hp,
      runner:false,heavy:false,guard:false,cool:.4+(i%5)*.3,wind:0,hurt:0,stride:i*.37,attack:0,dash:0,warn:0,rest:0,push:0,landed:false});
    return {est:{fase:'viene',t:0,cam,avisa:0},l};
  }
  // Un paso de quien no ha levantado la vista: derecho por su carril, sin mirar a nadie.
  function anda(e,dt){e.x-=e.vel*dt;e.face=-1;e.stride+=dt*e.vel/60;}
  // Uno levantó la vista: los demás también, del más cercano al más lejano.
  function despierta(est,l,x){est.fase='furia';est.t=0;for(const e of l)if(e.horda&&!e.alerta&&e.hp>0){e.alerta=true;e.hurt=.16+Math.min(.7,Math.abs(e.x-x)/900);e.push=0;e.face=Math.sign(x-e.x)||1;}}
  // Cuando atacan, CERCA pelean, la mitad por cada lado, y los demás hacen ronda: rodean, pero siempre se ve de dónde viene el golpe.
  function turnos(l,x){
    const v=l.filter(e=>e.horda&&e.alerta&&e.hp>0).sort((a,b)=>Math.abs(a.x-x)-Math.abs(b.x-x)),n={'-1':0,1:0},lado=e=>e.x<x?-1:1;
    const pelea=new Set(v.filter(e=>(e.lado===lado(e)&&(e.espera===0||Math.abs(e.x-x)>74)||v.length<=CERCA)&&++n[lado(e)]<=CERCA/2));      // quien va cruzando al otro lado no pelea: si no, nadie llega a rodear
    if(v.length<=CERCA)for(const e of v)pelea.add(e);
    let i=0;for(const e of v)e.espera=pelea.has(e)?0:118+(i++%7)*34;
  }
  // Uno que espera su turno: va hacia su lugar en la ronda, sin dar la espalda. Si su lado queda fuera de la pantalla, usa el otro.
  function ronda(e,x,dt){
    let a=x+e.lado*e.espera;if(a<44||a>916)a=x-e.lado*e.espera;a=Math.max(44,Math.min(916,a));
    const d=a-e.x;e.face=Math.sign(x-e.x)||e.face;
    if(Math.abs(d)>6){e.x+=Math.sign(d)*Math.min(Math.abs(d),(Math.abs(d)>300||(e.x-x)*e.lado<0?170:84)*dt);e.stride+=dt*1.3;}
  }
  // Muchos pies juntos: el piso tiembla según cuántos hay a la vista. Despiertos, solo el primer susto: la pelea se tiene que poder leer.
  function temblor(est,l,paso){
    if(!est||est.fase==='fin'||est.fase==='furia'&&est.t>150)return null;
    const n=l.reduce((s,e)=>s+(e.horda&&e.x>-40&&e.x<1000?1:0),0),a=Math.min(1,n/36)*2.5*(est.fase==='furia'?1-est.t/150:1);
    return a<.25?null:[Math.sin(paso*.9)*a*.7,Math.abs(Math.sin(paso*.47))*a*2-a];
  }
  function pista(est,l,x){
    if(!est||est.fase==='fin')return '';
    if(est.fase==='furia')return est.t<110?TEXTO.furia:TEXTO.pelea;
    const d=l.reduce((m,e)=>e.horda&&e.x>x-40?Math.min(m,e.x-x):m,1e9);
    return d>1e8?'':d<120||est.toco?TEXTO.pasa:d<470?TEXTO.duda:TEXTO.viene;      // ya pasó el último: vuelve la pista de siempre
  }
  // Entre tanta gente uno se pierde: una flecha con el color de quien juega dice dónde está.
  function aqui(g,x,y,color,k){
    g.save();g.translate(x,y);g.scale(k,k);g.lineJoin='round';g.beginPath();g.moveTo(-19,-24);g.lineTo(19,-24);g.lineTo(0,0);g.closePath();g.lineWidth=9;g.strokeStyle='#120c1e';g.stroke();g.lineWidth=4;g.strokeStyle='#fff6db';g.stroke();
    g.fillStyle=color;g.fill();g.restore();
  }
  // Lo que piensa quien juega: susto al verlos venir, y puntos suspensivos cuando pasa el primero.
  function globo(g,x,y,que,k){
    const w=que==='…'?46:que.length>4?que.length*15+20:62;g.save();g.translate(x,y);g.scale(k,k);g.lineJoin='round';g.beginPath();g.roundRect(-w/2,-34,w,34,12);g.moveTo(-8,-2);g.lineTo(-3,13);g.lineTo(8,-2);
    g.lineWidth=6;g.strokeStyle='#120c1e';g.stroke();g.fillStyle='#fff6db';g.fill();g.fillStyle=que==='…'?'#4a3f63':'#d8132e';g.font='22px Bungee,Impact,sans-serif';g.textAlign='center';g.fillText(que,0,-9);g.restore();
  }
  return {REGLA,TEXTO,nueva,anda,despierta,turnos,ronda,temblor,pista,aqui,globo};
})();

const Maquina=(()=>{
  const REGLA={id:'V01',x:2497,y:392,ancho:50,golpes:10,suelta:'lata'};
  const CELDA=[264,444],DICE=['¡FRÍAS!','NO DA VUELTO','NO DA VUELTO','¡OIGA!','INSERTE MONEDA','¡NO SE ENOJE!','ERROR 18','ERROR 18','YA, YA…','¡UNO MÁS!','¡TOME, TOME!'];
  const nueva=()=>({g:0,t:-999});
  const rota=m=>m.g>=REGLA.golpes;
  // Un golpe de pie: un contacto por ataque. Sirve de frente y también parado delante de ella, mire a donde mire.
  function golpe(m,g,paso){
    if(!m||rota(m)||g.struck.has(REGLA.id))return [];
    const dx=REGLA.x-g.x,d=dx*g.face;
    if(g.y>REGLA.y+50||!(Math.abs(dx)<REGLA.ancho+6||d>0&&d-REGLA.ancho<=g.alcance))return [];
    g.struck.add(REGLA.id);const antes=m.g?1:0;m.g++;m.t=paso;
    return [{id:REGLA.id,t:'maquina',x:REGLA.x,antes,despues:rota(m)?2:1,golpes:m.g,suelta:rota(m)?REGLA.suelta:null}];
  }
  const cual=m=>rota(m)?3:m.g>=6?2:m.g>=1?1:0;
  // En coordenadas del mundo; `pie` es donde se apoya. Tiembla con cada golpe y dice lo suyo en el letrero de arriba.
  function pinta(g,hoja,m,pie,paso,quieto,cerca){
    if(!m)return;
    const k=paso-m.t,s=quieto||k>14||k<0?0:(k%4<2?1:-1)*(14-k)*.5,{x}=REGLA;
    if(hoja)g.drawImage(hoja,CELDA[0]*cual(m),0,...CELDA,x-66+s,pie-208,132,222);
    else{g.fillStyle='#b5202b';g.fillRect(x-47+s,pie-194,94,194);g.fillStyle='#171424';g.fillRect(x-40+s,pie-164,60,112);}
    if(!rota(m)&&hoja){g.globalAlpha=quieto?.12:(m.g>=6&&paso%23<5?.02:.1+.05*Math.sin(paso*.09));g.fillStyle='#cfeaff';g.fillRect(x-42+s,pie-164,62,112);g.globalAlpha=1;}
    if(rota(m)&&!quieto&&paso%37<6){g.strokeStyle='#ffe27a';g.lineWidth=2.5;g.beginPath();g.moveTo(x+26,pie-80);g.lineTo(x+34,pie-92);g.lineTo(x+30,pie-100);g.lineTo(x+42,pie-112);g.stroke();}
    if(!cerca&&k>200)return;
    if(rota(m)&&k>110)return;
    const t=DICE[Math.min(m.g,DICE.length-1)],w=t.length*11.5+28,y=pie-186,a=x+68;      // el globo sale por el costado: arriba van los letreros y delante, quien le pega
    g.lineJoin='round';g.beginPath();g.roundRect(a,y,w,34,9);g.moveTo(a+3,y+10);g.lineTo(a-15,y+20);g.lineTo(a+3,y+25);g.lineWidth=6;g.strokeStyle='#120c1e';g.stroke();g.fillStyle=m.g?'#fff6db':'#dff4ff';g.fill();
    g.textAlign='center';g.font='17px Bungee,Impact,sans-serif';g.fillStyle=m.g?'#d8132e':'#17406a';g.fillText(t,a+w/2,y+23);
    if(m.g&&!rota(m))for(let i=0;i<REGLA.golpes;i++){g.fillStyle='#120c1e';g.fillRect(a+i*14,y+40,13,12);g.fillStyle=i<m.g?'#c5ff48':'#4a3f63';g.fillRect(a+2+i*14,y+42,9,8);}
  }
  return {REGLA,DICE,nueva,golpe,rota,cual,pinta};
})();
