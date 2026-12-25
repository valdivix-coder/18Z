// 18Z · Aliados: quienes bajan a dar una mano y se van. El bailarín (F03, Alameda) y los chinchineros (F04, Ramadas).
//
// Aquí vive su cabeza —cuándo llegan, qué hacen, cuándo se van— y su dibujo. No conoce el motor: recibe un `M` (mundo) con los
// rivales, el azar, los sonidos y `golpea`. Lo que toca al juego (salud, puertas, guardado) vive en `demo.js` y en cada escenario.
//
// Reglas que valen para los dos:
//   · una visita por partida, en un tramo sorteado al empezar y guardado (`safe.visita`): recargar no lo cambia;
//   · nunca golpean a quien juega ni rematan: dejan a cada rival con al menos MINIMO. El último golpe es de quien juega, y por eso
//     no tocan puntaje, racha ni cuenta de zombies. La oleada se gana igual sin ellos;
//   · no tocan a Paco Zombie, a los jefes ni a su gente; no abren puertas;
//   · sin su dibujo no vienen, y la pelea sigue igual. El bailarín no tiene nombre en ninguna parte.
const Aliados=(()=>{
  const hojas={bailarin:null,chinchineros:null},MINIMO=4;
  const REGLA={
    // Se queda entre `minimo` y `dura`: 30 segundos aunque la pelea termine antes, 45 si todavía hay rivales. `talla`: cuánto crece su dibujo.
    bailarin:{archivo:'bailarin-02',dura:2700,minimo:1800,talla:1.14,soga:36,baja:54,aire:540,vel:2.6,velY:1.5,descanso:50,
      cadera:{dano:8,largo:96,alto:34,max:2},poste:{dano:9,largo:172,alto:56,pasos:72,cae:15,alcance:300},salto:{dano:6,radio:74,pasos:36,alto:118},
      mortal:{dano:7,radio:74,pasos:32,alto:92,largo:118},invita:{dano:10,largo:290,alto:86,max:3,pasos:96}},
    chinchineros:{archivo:'chinchineros-01',dura:720,radio:215,vel:2.4,compas:24,cada:168,gira:48,alcance:300,dano:8,paso:64/60}      // la vuelta alcanza a los que se quedaron rondando justo afuera
  };
  const suave=t=>{t=Math.min(1,Math.max(0,t));return t*t*(3-2*t);},tope=(x,a,b)=>Math.min(b,Math.max(a,x));
  const lista=q=>!!hojas[q];
  // El tramo de la visita: uno de los que todavía no se pasan, o 0 si ya no queda ninguno.
  function sortea(plazas,index,azar=Math.random){const l=plazas.filter(n=>n>=index);return l.length?l[Math.min(l.length-1,Math.floor(azar()*l.length))]:0;}
  const valida=(n,plazas)=>n===0||plazas.includes(n);
  const blanco=(e,M)=>e.hp>0&&!e.jefe&&!e.paco&&!e.agente&&!e.tren&&e!==M.agarrado&&e.x>30&&e.x<930;
  const enPie=(e,M)=>blanco(e,M)&&(e.botado||0)<=M.steps;
  const cambia=(a,f)=>{a.fase=f;a.k=0;a.vio=null;};
  function nuevo(quien,M){
    if(quien==='bailarin'){
      // Cae donde hay gente, pero no encima de quien juega.
      const x=tope(M.foes.length?M.foes.reduce((s,e)=>s+e.x,0)/M.foes.length:480,200,760),lejos=Math.abs(x-M.p.x)<90?(M.p.x>480?-150:150):0;
      return {quien,fase:'soga',t:0,k:0,n:0,x:tope(x+lejos,140,820),y:424,face:1,alt:REGLA.bailarin.aire,aviso:170,texto:'¿Y ÉL DE DÓNDE SALIÓ?'};
    }
    const mx=tope(M.p.x>430?M.p.x-200:M.p.x+120,150,700);      // a un lado de quien juega: que se vean los dos
    return {quien,fase:'llega',t:0,k:0,b:0,x:-90,y:404,mx,face:1,alt:0,aviso:200,texto:'¡LOS CHINCHINEROS!   /   QUÉDATE CERCA'};
  }
  /* ---------- el bailarín ---------- */
  // El poste: el de la esquina si está a mano; si no, le cae uno con su disco PARE, que queda clavado hasta que se va. Nunca gira tomado de nada.
  function poste(a,F,M){
    const R=REGLA.bailarin.poste,sirve=x=>!F.length||F.some(e=>Math.abs(e.x-x)<R.largo);
    if(a.eje&&!(sirve(a.eje.x)&&Math.abs(a.eje.x-a.x)<R.alcance&&a.eje.x>150&&a.eje.x<810)){tumba(a);a.eje=null;}      // la pelea se movió: ese se cae y le llega otro
    if(!a.eje){
      const P=(M.postes||[]).find(q=>Math.abs(q.x-a.x)<R.alcance&&sirve(q.x)),b=F[0];
      if(P)a.eje={x:P.x,y:Math.max(396,P.y),k:99};
      else{const l=b?Math.sign(b.x-a.x)||1:a.x<480?1:-1;a.eje={x:tope(b?b.x-l*70:a.x+l*90,170,790),y:tope(b?b.y:a.y,400,446),k:0,propio:true};}
    }
    a.meta={x:a.eje.x-(Math.sign(a.eje.x-a.x)||1)*20,y:a.eje.y};a.luego='poste';cambia(a,'va');return true;
  }
  const tumba=a=>{if(a.eje?.propio)a.ido={...a.eje,seva:0};};
  // El mortal va hacia ATRÁS: se pone de espaldas y cae sobre el que tiene detrás. Si está lejos, encadena dos.
  function mortal(a,b){
    const R=REGLA.bailarin.mortal,l=b?Math.sign(b.x-a.x)||1:a.x>640?-1:a.x<320?1:-a.face;
    a.van??=b&&Math.abs(b.x-a.x)<R.largo*1.2?1:2;
    a.x0=a.x;a.y0=a.y;a.x1=tope(b?a.x+l*Math.min(R.largo,Math.abs(b.x-a.x)):a.x+l*62,60,900);a.y1=b?a.y+tope(b.y-a.y,-34,34):a.y;a.face=-l;cambia(a,'mortal');
  }
  const RONDA=['mortal','cadera','invita','poste','salto','mortal','poste'];
  function elige(a,F,M){
    const R=REGLA.bailarin,cerca=[...F].sort((u,v)=>Math.abs(u.x-a.x)-Math.abs(v.x-a.x)),b=cerca[0],q=RONDA[a.n++%RONDA.length];
    if(!b){if(a.n%2||!poste(a,F,M))mortal(a,null);return;}      // sin nadie en pie, baila para la calle
    if(q==='mortal'&&Math.abs(b.x-a.x)<R.mortal.largo*2.4){mortal(a,b);return;}
    if(q==='invita'&&cerca.some(e=>Math.abs(e.x-a.x)<R.invita.largo)){cambia(a,'invita');return;}
    if(q==='poste'&&poste(a,cerca,M))return;
    if(q==='salto'||Math.abs(b.x-a.x)>300){a.x0=a.x;a.y0=a.y;a.x1=tope(b.x,60,900);a.y1=b.y;a.face=Math.sign(a.x1-a.x)||a.face;cambia(a,'salto');return;}
    a.presa=b;a.luego='cadera';cambia(a,'va');
  }
  function bailarin(a,M){
    const R=REGLA.bailarin,F=M.foes.filter(e=>enPie(e,M));
    a.t++;a.k++;if(a.aviso>0)a.aviso--;
    if(a.eje&&++a.eje.k===R.poste.cae)M.fx('metal',a.eje.x);
    if(a.ido&&++a.ido.seva>40)a.ido=null;
    const termina=a.t>=R.dura||!M.quedan&&a.t>=R.minimo;
    if(a.fase==='soga'){                                   // primero cae la soga, que avisa; después él
      if(a.k===1)M.fx('soga',a.x);
      a.alt=a.k<R.soga?R.aire:R.aire*(1-suave((a.k-R.soga)/R.baja));
      if(a.k>=R.soga+R.baja){a.alt=0;pisa(a,M,F,3);cambia(a,'cae');}
    }else if(a.fase==='cae'){if(a.k>=(a.van?3:16)){if(a.van&&!termina){const c=[...F].sort((u,v)=>Math.abs(u.x-a.x)-Math.abs(v.x-a.x))[0];mortal(a,c&&(c.x-a.x)*a.face<0?c:null);}else cambia(a,'baila');}}
    else if(a.fase==='baila'){
      if(termina){tumba(a);a.eje=null;cambia(a,'pose');}
      else if(a.k>=R.descanso)elige(a,F,M);
    }else if(a.fase==='va'){
      let q=a.meta;
      if(a.luego==='cadera'){const b=a.presa;if(!b||!enPie(b,M)){cambia(a,'baila');return true;}const l=Math.sign(a.x-b.x)||1;q={x:tope(b.x+l*62,30,930),y:b.y,l};}
      const dx=q.x-a.x,dy=q.y-a.y;
      a.x+=tope(dx,-R.vel,R.vel);a.y+=tope(dy,-R.velY,R.velY);if(Math.abs(dx)>3)a.face=Math.sign(dx);
      if(Math.abs(dx)<4&&Math.abs(dy)<4&&!(a.luego==='poste'&&a.eje.k<=R.poste.cae)){if(a.luego==='cadera')a.face=-q.l;else if(a.luego==='poste'){a.x=a.eje.x;a.y=a.eje.y;}cambia(a,a.luego);}
      else if(a.k>150)cambia(a,'baila');
    }else if(a.fase==='cadera'){
      if(a.k===10){
        M.fx('kick',a.x);
        F.filter(e=>(e.x-a.x)*a.face>=-6&&(e.x-a.x)*a.face<=R.cadera.largo&&Math.abs(e.y-a.y)<=R.cadera.alto).sort((u,v)=>Math.abs(u.x-a.x)-Math.abs(v.x-a.x)).slice(0,R.cadera.max).forEach(e=>M.golpea(e,R.cadera.dano,a.face));
      }
      if(a.k>=34)cambia(a,'baila');
    }else if(a.fase==='poste'){
      a.x=a.eje.x;a.y=a.eje.y;a.vio??=new Set();
      if(a.k%24===1)M.fx('swish',a.x);
      if(a.k>=6&&a.k<=R.poste.pasos-4)for(const e of F)if(!a.vio.has(e)&&Math.abs(e.x-a.x)<=R.poste.largo&&Math.abs(e.y-a.y)<=R.poste.alto){a.vio.add(e);M.golpea(e,R.poste.dano,Math.sign(e.x-a.x)||1);}
      if(a.k>=R.poste.pasos){a.x+=a.face*24;cambia(a,'cae');}
    }else if(a.fase==='mortal'){                           // primero se agacha; después sube, gira y cae
      const t=Math.min(1,Math.max(0,a.k-6)/(R.mortal.pasos-6));if(a.k===6)M.fx('jump',a.x);
      a.x=a.x0+(a.x1-a.x0)*t;a.y=a.y0+(a.y1-a.y0)*t;a.alt=4*R.mortal.alto*t*(1-t);
      if(t>=1){a.alt=0;a.van=(a.van||1)-1;if(!a.van)a.van=null;pisa(a,M,F,R.mortal.dano);cambia(a,'cae');}
    }else if(a.fase==='salto'){
      const t=Math.min(1,a.k/R.salto.pasos);if(a.k===1)M.fx('jump',a.x);
      a.x=a.x0+(a.x1-a.x0)*t;a.y=a.y0+(a.y1-a.y0)*t;a.alt=4*R.salto.alto*t*(1-t);
      if(t>=1){a.alt=0;pisa(a,M,F,R.salto.dano);cambia(a,'cae');}
    }else if(a.fase==='invita'){                           // los que están cerca lo imitan... y se caen
      if(a.k===1){a.ronda=[...F].filter(e=>Math.abs(e.x-a.x)<=R.invita.largo&&Math.abs(e.y-a.y)<=R.invita.alto).sort((u,v)=>Math.abs(u.x-a.x)-Math.abs(v.x-a.x)).slice(0,R.invita.max);for(const e of a.ronda)e.baila=R.invita.pasos;}
      const c=a.k%76;if([1,29,57].includes(c))M.fx('bombo',a.x);if([15,43].includes(c))M.fx('caja',a.x);
      if(a.k===R.invita.pasos-1)for(const e of a.ronda)if(e.baila>0&&enPie(e,M))M.golpea(e,R.invita.dano,Math.sign(e.x-a.x)||1);
      if(a.k>=R.invita.pasos+14){a.ronda=null;cambia(a,'baila');}
    }else if(a.fase==='pose'){if(a.k>=54)cambia(a,'sube');}
    else if(a.fase==='sube'){
      if(a.k===1)M.fx('soga',a.x);
      a.alt=a.k<26?0:R.aire*((a.k-26)/54)**1.6;
      return a.k<82;
    }
    return a.x>-260&&a.x<1220;
  }
  function pisa(a,M,F,n){M.fx('boot',a.x);for(const e of F)if(Math.abs(e.x-a.x)<=REGLA.bailarin.salto.radio&&Math.abs(e.y-a.y)<=40)M.golpea(e,n,Math.sign(e.x-a.x)||1);}
  /* ---------- los chinchineros ---------- */
  function chinchineros(a,M){
    const R=REGLA.chinchineros;a.t++;a.k++;a.b++;if(a.aviso>0)a.aviso--;
    const c=a.b%R.compas;if(c===1)M.fx('bombo',a.x);else if(c===13)M.fx('chinchin',a.x);
    if(a.fase==='llega'){a.x=Math.min(a.mx,a.x+R.vel);if(a.x>=a.mx)cambia(a,'toca');}
    else if(a.fase==='toca'){if(!M.quedan||a.t>=R.dura)cambia(a,'seva');else if(a.k>=R.cada)cambia(a,'gira');}
    else if(a.fase==='gira'){
      if(a.k%4===1)M.fx('caja',a.x);
      if(a.k===24)for(const e of M.foes)if(enPie(e,M)&&Math.abs(e.x-a.x)<=R.alcance)M.golpea(e,R.dano,Math.sign(e.x-a.x)||1);
      if(a.k>=R.gira)cambia(a,'toca');
    }else{a.x+=R.vel;return a.x<1080;}
    // Mientras suena, los rivales retroceden y no empiezan golpes. `huye` se gasta solo si dejan de tocar.
    for(const e of M.foes)if(blanco(e,M)&&Math.abs(e.x-a.x)<R.radio){e.huye=2;e.deQuien=a.x;}
    return true;
  }
  const paso=(a,M)=>a.quien==='bailarin'?bailarin(a,M):chinchineros(a,M);
  /* ---------- dibujo ---------- */
  function pinta(g,hoja,cuadro,k=1){
    const q=CUADROS[hoja][cuadro],img=hojas[hoja];if(!q||!img)return;
    const [x,y,w,h,x0,y0]=q;g.drawImage(img,x,y,w,h,x0*k,-y0*k,w/2*k,h/2*k);
  }
  const soga=(g,desde,hasta)=>{g.lineCap='round';for(const [w,c] of [[5,'#120c1e'],[2.6,'#d8c08a']]){g.lineWidth=w;g.strokeStyle=c;g.beginPath();g.moveTo(0,desde);g.lineTo(0,hasta);g.stroke();}};
  // Los cuerpos que hay que ordenar por profundidad con los demás.
  // Al dar la vuelta pasa por detrás del poste y después por delante: el poste se ordena con él.
  const vuelta=a=>(a.k/3|0)%8,detras=a=>a.fase==='poste'&&[1,2,3].includes(vuelta(a));
  const cuerpos=a=>!a?[]:a.quien==='bailarin'?[{aliado:a,y:a.y},...(a.eje?.propio?[{aliado:a,poste:a.eje,y:a.eje.y+(detras(a)?.4:-.4)}]:[]),...(a.ido?[{aliado:a,poste:a.ido,y:a.ido.y-.4}]:[])]:[{aliado:a,y:a.y},{aliado:a,hijo:true,y:a.y+30}];
  function cuadroDe(a,quieto){
    const n=quieto?0:a.k,paso8=(quieto?0:a.t);
    switch(a.fase){
      case 'soga':case 'sube':return a.fase==='sube'&&a.k<26?'pose0':'cuerda'+(quieto?0:(n>>3)%2);
      case 'cae':return 'cae0';
      case 'va':return 'camina'+(paso8/5|0)%6;
      case 'cadera':return 'cadera'+(a.k<10?0:a.k<17?1:a.k<27?2:3);
      case 'poste':return 'poste'+(quieto?0:vuelta(a));
      case 'mortal':return 'mortal'+(quieto?1:a.k<6?0:Math.min(7,1+((a.k-6)/(REGLA.bailarin.mortal.pasos-6)*7|0)));
      case 'salto':return 'bola0';
      case 'pose':return 'pose0';
      case 'invita':return 'baile'+(quieto?(a.k/24|0)*2%8:(a.k/4.75|0)%8);
      default:return 'baile'+(quieto?0:(paso8/6|0)%8);
    }
  }
  function dibuja(g,c,z,t,quieto){
    const a=c.aliado;g.save();
    if(a.quien==='chinchineros'){
      const n=c.hijo?'hijo':'padre',lado=c.hijo?-1:1,f=a.fase==='gira'?'gira'+(quieto?0:((a.k+(c.hijo?6:0))/3|0)%8):'toca'+(quieto?0:((a.b+(c.hijo?12:0))/4|0)%6);
      g.translate(a.x+(c.hijo?84:0),c.y);g.fillStyle='#120c1eb0';g.beginPath();g.ellipse(0,-3,(c.hijo?30:46)*z,7*z,0,0,7);g.fill();
      g.scale(z*(a.fase==='llega'||a.fase==='seva'?1:lado),z);pinta(g,'chinchineros',n+'.'+f);g.restore();return;
    }
    const colgado=a.fase==='soga'||a.fase==='sube',eje=a.fase==='poste',T=REGLA.bailarin.talla;
    if(c.poste){                                           // cae derecho, se clava y tiembla; al final se tumba y se apaga
      const e=c.poste,n=REGLA.bailarin.poste.cae,t=Math.min(1,e.k/n),u=e.k-n,s=e.seva>0?Math.min(1,e.seva/40):0;
      g.translate(e.x,e.y);g.globalAlpha=1-s*s;g.fillStyle='#120c1eb0';g.beginPath();g.ellipse(0,-1,22*z,5*z,0,0,7);g.fill();g.scale(z,z);
      if(!quieto){g.translate(0,-460*(1-t*t));g.rotate((u>0&&u<26?Math.sin(u*.9)*.05*(1-u/26):0)+(eje&&e===a.eje?Math.sin(a.k*.26)*.02:0)+s*s*1.3);}
      pinta(g,'bailarin','fierro',T*.96);g.restore();return;
    }
    g.translate(a.x,a.y);
    g.fillStyle='#120c1eb0';g.beginPath();g.ellipse(0,-3,Math.max(16,(['salto','mortal'].includes(a.fase)?50-a.alt*.18:50))*z,7*z,0,0,7);g.globalAlpha=colgado?Math.max(.25,1-a.alt/540):1;g.fill();g.globalAlpha=1;
    g.scale(z,z);
    if(colgado){                                           // la soga se mece un poco desde arriba; él baja por ella
      const largo=a.y/z,cae=a.fase==='soga'?suave(a.k/26):suave(a.k/20),v=quieto?0:Math.sin(a.t*.09)*.02;
      g.translate(0,-largo);g.rotate(v);soga(g,-20,(largo-8)*cae);g.translate(0,largo-a.alt);
      if(a.fase==='sube'&&a.k<26)g.scale(a.face,1);
      if(a.fase==='soga'&&a.k<REGLA.bailarin.soga){g.restore();return;}
    }else if(a.fase==='salto'){g.translate(0,-a.alt-52);g.rotate(quieto?0:a.face*a.k*.35);g.translate(0,52);g.scale(a.face,1);}
    else if(a.fase==='mortal'){g.translate(0,-a.alt);g.scale(a.face,1);}
    else if(!eje)g.scale(a.face,1);
    pinta(g,'bailarin',cuadroDe(a,quieto),T);g.restore();
  }
  // Lo que va en el suelo, debajo de todos: hasta dónde llega la música.
  function piso(g,a,z,quieto){
    if(!a||a.quien!=='chinchineros'||a.fase==='seva')return;
    const R=REGLA.chinchineros;g.save();g.translate(a.x+30,a.y+16);g.lineCap='round';
    for(let i=0;i<3;i++){
      const f=quieto?(i+1)/3:((a.b/R.compas+i)%3)/3,r=R.radio*(.3+.7*f);
      g.globalAlpha=quieto?.55-.12*i:(1-f)*.8;g.lineWidth=5;g.strokeStyle=a.fase==='gira'?'#fff6db':'#ffdc54';g.beginPath();g.ellipse(0,0,r,r*.3,0,0,7);g.stroke();
    }
    g.globalAlpha=.35;g.setLineDash([14,12]);g.lineWidth=3;g.strokeStyle='#ffdc54';g.beginPath();g.ellipse(0,0,R.radio,R.radio*.3,0,0,7);g.stroke();g.restore();
  }
  // Una corchea: sobre quien baila sin querer.
  function nota(g,x,y,t,quieto){
    g.save();g.translate(x+(quieto?0:Math.sin(t*5+x)*5),y-(quieto?0:(t*20+x)%14));g.fillStyle='#ffdc54';g.strokeStyle='#120c1e';g.lineJoin='round';
    g.beginPath();g.ellipse(-4,8,5.5,4,-.35,0,7);g.moveTo(.4,8);g.lineTo(.4,-12);g.lineTo(9,-8);g.lineTo(9,-3);g.lineTo(3.6,-5.6);g.lineTo(3.6,8);g.closePath();g.lineWidth=4;g.stroke();g.fill();g.restore();
  }
  // Ya se fue de la pelea, pero sigue por ahí: arriba del monumento, bailando solo.
  function monumento(g,x,y,k,t,quieto){if(!hojas.bailarin)return;g.save();g.translate(x,y);pinta(g,'bailarin','baile'+(quieto?0:(t*8|0)%8),k*REGLA.bailarin.talla);g.restore();}
  return {hojas,REGLA,MINIMO,lista,sortea,valida,nuevo,paso,cuerpos,dibuja,piso,nota,monumento,cuadroDe};
})();
