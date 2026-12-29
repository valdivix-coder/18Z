// 18Z · Por dónde llega cada zombi (B141). Antes aparecían de golpe, parados en el borde de la pantalla.
//
// Ahora TODOS llegan caminando desde fuera del cuadro y, en la Alameda, algunos salen de la calle misma:
//   suelo   estaba tendido en la vereda, a la vista desde antes, y se levanta.
//   tapa    levanta la tapa de una alcantarilla y sube.
//   ventana sale por la vitrina rota de los volantines y cae de rodillas (B157).
//   techo   se asoma arriba de la micro, salta y cae.
//   puerta  baja por la puerta del vagón, desde el fondo.
//   baile   (Gran Fonda, B146) bailaba cueca en el fondo: da la vuelta, y la vuelta termina en zombi.
//
// Mientras llega NO ataca, no se puede agarrar y no carga; recién empieza a pelear cuando ya está de pie y dentro del cuadro. Se le puede pegar
// en cuanto se ve: el golpe lo termina de levantar. Aquí no hay azar ni reglas de daño. Con movimiento reducido dura lo mismo y solo aparece de a poco.
const Entradas=(()=>{
  const FUERA=80,DENTRO=60,PASO={corre:205,anda:165,pesa:125},SUELE=[36,924],AFUERA=[-90,1050];
  const DURA={suelo:64,tapa:66,techo:72,puerta:24,baile:48,ventana:70},BLANCO={suelo:0,tapa:24,techo:54,puerta:0,baile:24,ventana:46},FONDO=375;
  const SUENA={suelo:[[2,'drag']],tapa:[[3,'fierro']],techo:[[34,'metal'],[55,'boot']],puerta:[],ventana:[[3,'drag'],[46,'boot']],baile:[[4,'boot'],[12,'boot'],[20,'boot']]};
  // La vuelta de cueca, vista de frente: el ancho del cuerpo va de lleno a canto (la persona, hasta GIRA) y de canto a lleno (el zombi).
  const GIRA=14,gira=t=>Math.max(.03,Math.cos(Math.min(1,t/GIRA)*Math.PI/2)),media=t=>t<GIRA?0:Math.max(.03,Math.sin(Math.min(1,(t-GIRA)/10)*Math.PI/2));
  // Los dibujos de quien se levanta y de quien sale por la vitrina: hasta qué paso dura cada uno. El primero del suelo es el tendido.
  const HASTA={suelo:[0,27,46],ventana:[18,34,58]},VITRINA=369;
  const pose=(de,t)=>{const i=HASTA[de].findIndex(h=>t<h);return i<0?3:i;};
  const suave=u=>{u=Math.max(0,Math.min(1,u));return u*u*(3-2*u);};
  const avance=e=>Math.min(1,e.nace.t/DURA[e.nace.de]);
  // Si quien juega está pegado a ese borde, entra por el otro: nadie le nace encima.
  function borde(edge,px){const l=edge===1?px>800?-1:1:px<160?1:-1;return {x:l===1?960+FUERA:-FUERA,face:-l,entra:l===1?960-DENTRO:DENTRO};}
  const llega=e=>!!e.nace||e.entra!=null;
  const topes=e=>llega(e)?AFUERA:SUELE;
  function anda(e,dt){                          // true: todavía está llegando
    if(e.nace){if(++e.nace.t<DURA[e.nace.de])return true;delete e.nace;return false;}
    if(e.entra==null)return false;
    const l=Math.sign(e.entra-e.x),v=PASO[e.runner?'corre':e.heavy?'pesa':'anda'];
    if(l){e.face=l;e.x+=l*v*dt;e.stride+=dt*v/82;}
    if((e.entra-e.x)*l<=0)delete e.entra;
    return true;
  }
  const suena=e=>e.nace?SUENA[e.nace.de].find(s=>s[0]===e.nace.t)?.[1]:undefined;
  const blanco=e=>!e.nace||e.nace.t>=BLANCO[e.nace.de];
  // ---- dibujo: cuánto está tendido, cuánta sombra tiene y cómo se corre el cuerpo ----
  const tendido=e=>e.nace?.de==='suelo'?1-suave((avance(e)-.42)/.58):0;
  const sombra=e=>!e.nace?1:e.nace.de==='ventana'?suave((e.nace.t-34)/12):e.nace.de==='tapa'?suave((avance(e)-.7)/.3):e.nace.de==='techo'?.3+.7*suave((avance(e)-.45)/.3):e.nace.de==='puerta'?suave(avance(e)*1.6):e.nace.de==='baile'?suave((e.nace.t-26)/22):1;
  const ataca=e=>e.nace?.de==='tapa'&&avance(e)<.8||e.nace?.de==='techo'&&e.nace.t>18&&e.nace.t<54;      // con los brazos arriba
  function postura(ctx,e,z,h,quieto){            // el lienzo ya está en los pies de `e`, sin girar
    const n=e.nace,u=avance(e);
    if(quieto){ctx.globalAlpha*=suave(u*1.4);return;}
    if(n.de==='baile'){const k=suave((n.t-26)/22);ctx.translate(0,(FONDO-e.y)*(1-k));ctx.scale((.8+.2*k)*media(n.t),.8+.2*k);return;}      // aparece de canto, donde terminó de girar la persona, y avanza
    if(n.de==='suelo'){if(u<.42)ctx.rotate(Math.sin(n.t*.8)*.035*Math.min(1,n.t/8));return;}
    if(n.de==='puerta'){ctx.globalAlpha*=suave(u*1.7);const k=.84+.16*suave(u);ctx.translate(0,-(e.y-368)*(1-suave(u)));ctx.scale(k,k);return;}
    if(n.de==='tapa'){ctx.beginPath();ctx.rect(-140,-420,280,423);ctx.clip();ctx.translate(Math.sin(n.t*.9)*2*(1-u),h*1.02*(1-suave((u-.32)/.6)));return;}
    if(n.de==='ventana'){                          // asoma detrás del vidrio (hasta 34), salta (hasta 46) y cae de rodillas
      if(n.t<34){ctx.beginPath();ctx.rect(-110,-420,220,420+VITRINA-e.y+3);ctx.clip();ctx.translate(Math.sin(n.t*.9)*1.5,VITRINA-e.y+34*(1-suave(n.t/12)));return;}
      if(n.t<46){const k=(n.t-34)/12;ctx.translate(0,(VITRINA-e.y)*(1-k*k)-34*Math.sin(Math.PI*k));}
      return;
    }
    // techo: se asoma (hasta 18), espera arriba (hasta 34), salta (hasta 54) y se endereza
    const t=n.t,dx=n.x0-e.x,dy=n.y0-e.y;
    if(t<34){ctx.beginPath();ctx.rect(dx-140,dy-420,280,423);ctx.clip();ctx.translate(dx,dy+h*.96*(1-suave(t/18)));ctx.scale(.92,.92);return;}
    if(t<54){const k=(t-34)/20;ctx.translate(dx*(1-k),dy*(1-k*k)-62*Math.sin(Math.PI*k)*(1-k*.4));ctx.rotate(Math.sin(k*Math.PI)*.16*e.face);return;}
    const k=suave((t-54)/18);ctx.scale(1.1-.1*k,.82+.18*k);
  }
  // La tapa de la alcantarilla: cerrada, corriéndose, y otra vez cerrada cuando ya salió. `t` son pasos desde que se abrió (o null).
  function alcantarilla(ctx,x,y,z,t){
    const a=t==null?0:t<20?suave(t/20):t<72?1:1-suave((t-72)/34),tirita=t!=null&&t<20?Math.sin(t*2.1)*2:0;
    ctx.save();ctx.translate(x,y);ctx.scale(z,z);
    ctx.fillStyle='#140d1c';ctx.beginPath();ctx.ellipse(0,0,43,12.5,0,0,7);ctx.fill();
    if(a){ctx.fillStyle='#05030a';ctx.beginPath();ctx.ellipse(0,1,38,10,0,0,7);ctx.fill();ctx.strokeStyle='#7d5f78';ctx.lineWidth=2.5;ctx.beginPath();ctx.ellipse(0,0,40,11,0,Math.PI,0);ctx.stroke();}
    ctx.translate(62*a+tirita,-3*Math.sin(Math.PI*a)-(tirita?2:0));ctx.rotate(.05*a);
    ctx.fillStyle='#140d1c';ctx.beginPath();ctx.ellipse(0,2.5,41,11.5,0,0,7);ctx.fill();
    ctx.fillStyle='#57435a';ctx.beginPath();ctx.ellipse(0,0,37,9.5,0,0,7);ctx.fill();
    ctx.strokeStyle='#2a1c30';ctx.lineWidth=2;for(const [rx,ry] of [[29,7],[17,4]]){ctx.beginPath();ctx.ellipse(0,0,rx,ry,0,0,7);ctx.stroke();}
    ctx.beginPath();for(let i=0;i<8;i++){const g=i*Math.PI/4;ctx.moveTo(Math.cos(g)*17,Math.sin(g)*4);ctx.lineTo(Math.cos(g)*29,Math.sin(g)*7);}ctx.stroke();
    ctx.strokeStyle='#a58a9f';ctx.lineWidth=1.5;ctx.beginPath();ctx.ellipse(0,0,36,9,0,Math.PI*1.08,Math.PI*1.7);ctx.stroke();
    ctx.restore();
  }
  // ---- quién viene en cada oleada (Alameda y Ramadas) ----
  // Una oleada mezcla papeles sueltos, que llegan por los bordes, y SALE(...): quien sale de un lugar del mundo. `x` es del mundo: se ve desde antes.
  const SALE=(role,de,x,y,espera=0,traza)=>({role,de,x,y,espera,...(traza&&{traza})});
  // `i0`: el tramo; en el primero todos vienen del mismo lado. Con asistencia (`facil`) vienen a lo más tres por oleada.
  function oleada(todos,i0,side,steps,facil){
    const fijos=todos.filter(q=>q.de).length;let libres=facil?Math.max(1,3-fijos):9;
    return todos.filter(q=>q.de||libres-->0).map((q,i)=>({role:q.role||q,edge:i%2&&i0?-side:side,
      at:steps+[0,36,82,120,156,190][i]+(q.espera||0),y:q.y||[408,450,390,429,440,400][i],...(q.de?{de:q.de,mx:q.x,clave:i0+'.'+q.x,traza:q.traza}:null)}));
  }
  const salidas=(sectors,cercos=[])=>[...sectors.map((s,i)=>({i,olas:s.waves})),...cercos].flatMap(o=>o.olas.flat().filter(q=>q.de).map(q=>({...q,i:o.i,cerco:o.id,clave:o.i+'.'+q.x})));
  // Los que todavía están tirados: `r.salio` dice quién ya se levantó.
  const tendidos=(todas,r)=>todas.filter(q=>q.de==='suelo'&&q.i>=r.safe.index&&!r.salio?.[q.clave]&&!r.hechos?.has(q.cerco));
  return {pose,VITRINA,SALE,oleada,salidas,tendidos,borde,llega,topes,gira,GIRA,anda,suena,blanco,tendido,sombra,ataca,postura,alcantarilla,DURA,BLANCO,FUERA};
})();
