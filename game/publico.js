// 18Z · El público: la gente que quedó en el Metro. Se acurruca en los asientos, mira desde el andén y de repente sale corriendo.
//
// ES SOLO FONDO. Nadie recibe golpes, nadie estorba, nada de esto suma ni se guarda, y no toca el azar del juego: usa una cuenta propia.
// Va siempre DETRÁS de la franja donde se pelea (381 a 467), más chico y más oscuro que un luchador. Avanza por pasos, así que la pausa lo
// congela; con movimiento reducido está, pero no corre ni tiembla.
//
// Los dibujos y CUADROS los escribe `python3 arte/maquetas/ramadas/armar.py metro <carpeta>`. No editar a mano entre las marcas.
const Publico=(()=>{
  /*gente*/const CUADROS={"huasa.corre2":[0,0,112,223,-44.8,144.8,1.5],"huaso.corre2":[114,0,81,223,-21.5,144.8,1.5],"oficina.corre2":[197,0,77,222,-21.5,144.8,1.5],"polola.corre2":[276,0,77,222,-21.5,144.8,1.5],"huaso.corre1":[355,0,90,222,-25.5,143.5,1.5],"huasa.corre1":[447,0,120,221,-44.8,142.8,1.5],"oficina.corre1":[569,0,90,220,-24.8,142.8,1.5],"polola.corre1":[661,0,90,220,-24.8,142.8,1.5],"huasa.corre4":[753,0,114,216,-47.5,139.5,1.5],"huasa.corre5":[869,0,122,216,-47.5,140.1,1.5],"huaso.corre4":[993,0,79,216,-20.8,139.5,1.5],"oficina.corre4":[1074,0,73,215,-20.1,139.5,1.5],"oficina.corre5":[1149,0,90,215,-26.1,140.1,1.5],"polola.corre4":[1241,0,73,215,-20.1,139.5,1.5],"polola.corre5":[1316,0,90,215,-26.1,140.1,1.5],"huasa.corre3":[1408,0,115,215,-46.1,138.8,1.5],"huaso.corre3":[1525,0,96,215,-32.1,138.8,1.5],"huaso.corre5":[1623,0,90,215,-26.1,139.5,1.5],"huasa.corre0":[1715,0,126,214,-46.1,138.1,1.5],"oficina.corre3":[1843,0,92,213,-30.8,138.8,1.5],"polola.corre3":[1937,0,93,213,-30.8,138.8,1.5],"huaso.corre0":[0,225,112,213,-36.8,137.5,1.5],"oficina.corre0":[114,225,110,212,-35.5,138.1,1.5],"polola.corre0":[226,225,110,212,-35.5,138.1,1.5],"huaso.mira0":[338,225,79,186,-30.8,119.5,1.5],"huaso.mira1":[419,225,79,186,-22.1,119.5,1.5],"joven.corre1":[500,225,85,185,-25.5,118.8,1.5],"joven.corre4":[587,225,90,185,-21.5,118.8,1.5],"joven.corre2":[679,225,90,184,-21.5,118.8,1.5],"joven.corre5":[771,225,86,184,-26.1,118.8,1.5],"oficina.mira1":[859,225,76,181,-20.1,116.8,1.5],"polola.mira1":[937,225,77,181,-20.1,116.8,1.5],"oficina.mira0":[1016,225,76,180,-30.8,116.1,1.5],"jubilado.corre1":[1094,225,81,180,-24.8,118.8,1.5],"jubilado.corre4":[1177,225,90,180,-21.5,118.8,1.5],"polola.mira0":[1269,225,76,180,-30.8,116.1,1.5],"joven.corre0":[1347,225,112,180,-36.1,115.5,1.5],"joven.corre3":[1461,225,120,180,-31.5,115.5,1.5],"joven.mira0":[1583,225,75,179,-30.8,115.5,1.5],"joven.mira1":[1660,225,75,179,-19.5,115.5,1.5],"jubilado.mira0":[1737,225,74,178,-30.1,115.5,1.5],"jubilado.mira1":[1813,225,74,178,-18.8,115.5,1.5],"jubilado.corre2":[1889,225,90,178,-21.5,118.8,1.5],"jubilado.corre5":[0,440,83,178,-26.1,118.8,1.5],"huasa.mira0":[85,440,104,178,-36.1,114.8,1.5],"huasa.mira1":[191,440,104,178,-33.5,114.8,1.5],"jubilado.corre0":[297,440,110,174,-34.8,115.5,1.5],"jubilado.corre3":[409,440,118,174,-30.1,115.5,1.5],"huaso.sienta1":[529,440,75,113,-23.5,71.5,1.5],"huaso.sienta0":[606,440,77,112,-24.8,70.8,1.5],"oficina.sienta1":[685,440,70,109,-21.5,68.8,1.5],"polola.sienta1":[757,440,72,109,-22.1,68.8,1.5],"oficina.sienta0":[831,440,71,108,-21.5,68.1,1.5],"jubilado.sienta1":[904,440,72,108,-22.1,68.1,1.5],"polola.sienta0":[978,440,72,108,-22.1,68.1,1.5],"joven.sienta1":[1052,440,72,108,-22.1,68.1,1.5],"huasa.sienta1":[1126,440,75,108,-24.8,67.5,1.5],"jubilado.sienta0":[1203,440,73,107,-22.1,67.5,1.5],"joven.sienta0":[1278,440,73,107,-22.1,67.5,1.5],"huasa.sienta0":[1353,440,75,107,-24.8,66.8,1.5]};/*fin*/
  const QUIEN=['oficina','jubilado','polola','joven','huasa','huaso'];
  const PUERTAS=[150,480,810],VANOS=[-15,315,645,975];
  const ASIENTOS=[261,369,591,699];                       // el del medio (645) es del pasajero que se levanta
  const PIE={asiento:320,coche:379},TOPE={coche:2,corren:4};
  const LUGARES=[[96,338],[205,344],[292,333],[440,346],[610,334],[676,340],[770,334],[868,344]];      // en el andén, a la vista de una puerta o una ventana

  const azar=(P,n)=>{P.s=P.s*16807%2147483647;return P.s%n;};
  // el que sigue en la ronda; se salta a quien ya esté a la vista, para que nadie aparezca dos veces a la vez
  const quien=P=>{P.q=(P.q+1+azar(P,2))%QUIEN.length;for(let i=0;i<QUIEN.length&&P.l.some(q=>q.quien===QUIEN[P.q]);i++)P.q=(P.q+1)%QUIEN.length;return QUIEN[P.q];};
  function nuevo(r){
    const P={l:[],s:1+((r.safe.score|0)*7+r.safe.kills*131+r.safe.index*977)%2147483000,q:0,est:null,abre:0,prox:0,espera:0};
    for(let i=0;i<5;i++)azar(P,9);
    return r.publico=P;
  }
  const alguien=(P,o)=>{const q={quien:quien(P),t:azar(P,60),f:0,v:4.4+azar(P,14)/10,dir:1,miedo:0,aguante:16+azar(P,34),harto:240+azar(P,420),...o};P.l.push(q);return q;};
  const corre=(q,dir)=>{q.modo='corre';q.dir=dir;q.f=0;};
  const cerca=(x,foes,d)=>foes.reduce((m,e)=>e.hp>0&&Math.abs(e.x-x)<d&&(!m||Math.abs(e.x-x)<Math.abs(m.x-x))?e:m,null);

  function tren(P,r,via,foes,p){
    const parada=via.parada(r),abierto=r.doors===1&&!r.speed,jefes=!!r.tren||!!r.detenido,oscuro=r.apagon?.fase>0&&r.apagon.fase<4;
    // ---- el andén ----
    if(r.anden<.02){if(P.est){P.est=null;P.l=P.l.filter(q=>q.sitio!=='anden');}}
    else if(P.est!==parada.id){
      P.est=parada.id;P.abre=0;P.prox=150+azar(P,90);P.l=P.l.filter(q=>q.sitio!=='anden');
      const k=azar(P,LUGARES.length);
      for(let i=0;i<4;i++){const [x,y]=LUGARES[(k+i*3)%LUGARES.length];alguien(P,{sitio:'anden',modo:'mira',x,y,espera:14+i*26+azar(P,30)});}
    }
    if(abierto){
      P.abre++;
      for(const q of P.l)if(q.modo==='mira'&&P.abre>=q.espera){const e=cerca(q.x,foes,400);corre(q,e?(Math.sign(q.x-e.x)||1):q.x<480?-1:1);}
      if(P.abre>=P.prox&&foes.length&&P.l.filter(q=>q.modo==='corre').length<TOPE.corren){      // la estampida: uno, dos o tres, todos para el mismo lado
        const dir=azar(P,2)?1:-1,n=1+azar(P,3);P.prox=P.abre+170+azar(P,150);
        for(let i=0;i<n;i++)corre(alguien(P,{sitio:'anden',x:(dir>0?-60:1020)-dir*i*(44+azar(P,30)),y:332+azar(P,3)*7}),dir);
      }
    }
    // ---- el vagón ----
    const aca=P.l.filter(q=>q.sitio==='coche');
    if(!jefes&&!oscuro&&aca.length<TOPE.coche&&(r.speed>.9||!P.partio)&&--P.espera<=0){
      const libre=ASIENTOS.filter(x=>!aca.some(q=>q.asiento===x)&&!cerca(x,foes,150)&&Math.abs(p.x-x)>70);
      if(libre.length){
        const asiento=libre[azar(P,libre.length)];
        if(!P.partio)alguien(P,{sitio:'coche',modo:'sienta',x:asiento,y:PIE.asiento,asiento});      // al empezar ya estaban
        else{const dir=asiento<480?1:-1;corre(alguien(P,{sitio:'coche',x:dir>0?-50:1010,y:PIE.coche,asiento}),dir);}      // y en marcha llegan corriendo del coche de al lado
        P.espera=P.partio?210+azar(P,170):0;
      }
    }
    if(r.speed>.5||aca.length>=TOPE.coche)P.partio=true;
    for(const q of aca){
      if(q.modo==='sienta'){
        const e=cerca(q.x,foes,112);
        q.miedo=jefes||oscuro?99:e||(p.attack&&Math.abs(p.x-q.x)<88)?q.miedo+1:Math.max(0,q.miedo-.5);
        if(q.miedo>q.aguante||--q.harto<=0){                  // se le acercaron, o simplemente no aguantó más
          const de=e?e.x:p.x,dir=Math.sign(q.x-de)||(q.x<480?-1:1);corre(q,dir);q.asiento=null;q.salta=9;
          if(abierto){const m=PUERTAS.filter(x=>(x-q.x)*dir>30&&!cerca(x,foes,90)).sort((a,b)=>Math.abs(a-q.x)-Math.abs(b-q.x))[0];if(m)q.puerta=m;}
        }
      }else if(q.asiento&&(q.asiento-q.x)*q.dir<=0){
        if(cerca(q.asiento,foes,112))q.asiento=null;                 // le ganaron el puesto: sigue de largo
        else{q.modo='sienta';q.x=q.asiento;q.y=PIE.asiento;q.miedo=0;}
      }
      if(q.puerta&&(q.puerta-q.x)*q.dir<=0){q.sitio='anden';q.x=q.puerta;q.puerta=null;q.cruza=16;}      // alcanzó la puerta: se baja
    }
  }

  // Los Héroes: abajo, la gente huye escalera arriba. Arriba es al revés: viene corriendo HACIA quien juega, porque atrás viene la horda.
  const PASILLO=[[560,60],[664,20],[846,40],[1690,300],[1842,350],[2330,330],[2452,380],[2660,300]],TREN2=2922;
  function pasillo(P,r,foes,p){
    if(!P.puestos){P.puestos=true;for(const [x,ve] of PASILLO)alguien(P,{sitio:'pasillo',modo:'mira',x,ve,y:378-(x%3)*4});}
    const yo=r.cam+p.x;
    for(const q of P.l)if(q.modo==='mira'){if(q.x>1536){if(r.horda&&r.horda.t>(2700-q.x)/14)corre(q,-1);}else if(r.locked&&++q.miedo>q.ve||yo>q.x-90)corre(q,1);}
  }

  // La Alameda: la gente arranca por detrás de los autos quemados, de a uno, dos o tres. Mientras más cerca de la plaza, más seguido.
  function alameda(P,r){
    if(--P.espera>0)return;
    const k=Calle.cuanto(r.cam+480);P.espera=Math.round((130+azar(P,150))/k);
    if(r.stairs||P.l.length>=TOPE.corren)return;
    const dir=azar(P,3)?-1:1,n=1+azar(P,k>.8?3:2);      // casi todos se arrancan de la plaza
    if(dir<0&&azar(P,3)===0&&!P.l.some(q=>q.vecino)){P.v=!P.v;corre(alguien(P,{sitio:'calle',vecino:P.v?'tele':'carro',x:r.cam+1060,y:374}),-1);return;}      // B157: la señora que salvó la tele y el que salvó el carro. Arrancan hacia el poniente, de a uno
    for(let i=0;i<n;i++)corre(alguien(P,{sitio:'calle',x:r.cam+(dir>0?-70:1030)-dir*i*(46+azar(P,34)),y:377-azar(P,3)*4}),dir);
  }

  // `via.publico` dice si el lugar tiene gente y cómo se mueve: 'tren', 'pasillo' o 'calle'. Donde no está, no pasa nada.
  function paso(r,via,foes,p){
    if(!via.publico)return;
    const P=r.publico||nuevo(r);
    if(r.reducido){                                      // están, quietos; no entra ni sale nadie
      if(via.publico==='tren'){const id=r.anden<.02?null:via.parada(r).id;if(P.est!==id){P.est=id;P.l=P.l.filter(q=>q.sitio!=='anden');if(id)for(const [x,y] of [LUGARES[0],LUGARES[4],LUGARES[7]])alguien(P,{sitio:'anden',modo:'mira',x,y});}
        P.l=P.l.filter(q=>q.sitio!=='coche'||!(r.tren||r.detenido));}
      else if(via.publico==='pasillo'&&!P.puestos)pasillo(P,r,[],{x:-9e9});
      return;
    }
    if(via.publico==='tren')tren(P,r,via,foes,p);else if(via.publico==='calle')alameda(P,r);else pasillo(P,r,foes,p);
    for(const q of P.l){
      q.t++;if(q.modo!=='corre')continue;
      if(q.salta>0){q.salta--;q.y=PIE.coche-(PIE.coche-PIE.asiento)*(q.salta/9)**2;}
      if(q.cruza>0){q.cruza--;q.y=338+(PIE.coche-338)*q.cruza/16;continue;}
      q.x+=q.dir*q.v;q.f+=q.v/18;
    }
    P.l=P.l.filter(q=>q.modo!=='corre'||(q.sitio==='calle'?q.x-r.cam>-190&&q.x-r.cam<1190:q.sitio==='pasillo'?q.dir<0?q.x-r.cam>-120:q.x<TREN2&&q.x-r.cam<1040:q.x>-150&&q.x<1110));
  }

  function figura(c,hoja,q,x,y,k,quieto,calle){
    if(q.vecino){c.fillStyle='#0d081a70';c.beginPath();c.ellipse(x,y-1,34*k,5*k,0,0,7);c.fill();Calle.pieza(c,calle,q.vecino,x,y,k,Math.floor(q.f*.8)%4);return;}
    const cual=q.quien+'.'+(q.modo==='corre'?'corre'+(quieto?0:Math.floor(q.f)%6):q.modo+(quieto?0:Math.floor(q.t/22)%2)),b=CUADROS[cual];if(!b)return;
    const [sx,sy,w,h,x0,y1,e]=b,tirita=quieto||q.modo==='corre'?0:Math.floor(q.t/3)%2*.9;
    c.save();c.translate(x+tirita,y);
    if(q.modo!=='sienta'){c.fillStyle='#0d081a70';c.beginPath();c.ellipse(0,-1,24*k,4*k,0,0,7);c.fill();}
    if(q.dir<0)c.scale(-1,1);
    c.drawImage(hoja,sx,sy,w,h,x0*k,-y1*k,w/e*k,h/e*k);c.restore();
  }
  // Lo que se ve hacia afuera del tren: las ventanas, el vano de las puertas y el vidrio de sus hojas, vayan donde vayan.
  function vidrios(c,r){
    const d=Math.round(73*r.doors);c.beginPath();
    for(const x of VANOS)c.rect(x-74,124,148,137);
    for(const x of PUERTAS){
      if(d)c.rect(x-d,116,2*d,259);
      for(const u of [x-60-d,x+12+d]){const a=Math.max(u,x-73),z=Math.min(u+48,x+73);if(z>a)c.rect(a,133,z-a,133);}
    }
    c.clip();
  }
  function pinta(c,r,via,art){
    const P=r.publico,hoja=via.publico&&art[4+via.assets.indexOf('publico-01')];if(!P||!hoja||!P.l.length)return;
    const quieto=!!r.reducido,L=[...P.l].sort((a,b)=>a.y-b.y);
    if(via.publico==='calle'){
      c.save();c.translate(-Math.round(r.cam),0);c.globalAlpha=.94;for(const q of L)figura(c,hoja,q,q.x,q.y,.82,quieto,art[4+via.assets.indexOf('calle-01')]);c.restore();return;
    }
    if(via.publico==='pasillo'){
      c.save();c.translate(-Math.round(r.cam),Math.round(r.nivel||0));
      for(const q of L)if(q.x-r.cam>-90&&q.x-r.cam<1050){c.globalAlpha=Math.min(1,(TREN2-q.x)/40);figura(c,hoja,q,q.x,q.y-via.altura(q.x),1,quieto);}
      c.restore();return;
    }
    const luz=1-Math.min(1,via.penumbra(r,quieto)*1.5);if(luz<=0)return;
    if(r.anden>0&&P.est){
      const off=via.parada(r).off;c.save();vidrios(c,r);c.globalAlpha=luz*Math.min(1,r.anden);
      for(const q of L)if(q.sitio==='anden')figura(c,hoja,q,q.x+off,q.y,.92,quieto);
      c.restore();
    }
    c.save();c.globalAlpha=luz;for(const q of L)if(q.sitio==='coche')figura(c,hoja,q,q.x,q.y,1,quieto);c.restore();
  }
  return {paso,pinta,QUIEN,get CUADROS(){return CUADROS;}};
})();
