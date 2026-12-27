// 18Z · Ritmo y ambiente (B145). Dos cosas que faltaban en el sonido de las etapas:
//  · la MÚSICA responde a la pelea: con zombis encima entra una percusión en el mismo compás del tema, y se retira cuando la calle queda libre;
//  · cada LUGAR suena distinto: fuego que crepita según qué tan cerca está, gotas en el Metro, grillos en el parque, copas en la fonda.
// La percusión se arma aquí, sin descargar nada: dos compases exactos que se repiten. Los temas duran 16 compases justos (herramientas/partitura.py),
// así que ambos vuelven a empezar juntos. No toca el combate: si algo falla, el juego suena como antes.
const Ritmo=(()=>{
  // Segundos por compás de cada tema: los mismos números de `cues` en herramientas/partitura.py. test-ritmo.py vigila que no se separen.
  const COMPAS={cerro:1.8,tunel:1.6,ramadas:1.7,fonda:1.5};
  // Dos compases de seis. [instrumento, en qué sexto, fuerza]. La cueca vive del cruce: tres contra dos.
  const PAUTA={
    cerro:[['bombo',0,1],['bombo',3,.8],['caja',2,.5],['caja',4.5,.42],['caja',5,.62],['bombo',6,1],['bombo',9,.8],['bombo',10.5,.55],['caja',8,.5],['caja',11,.7],['caja',11.5,.42]],
    tunel:[['bombo',0,1],['riel',2,.5],['bombo',3,.75],['riel',5,.6],['bombo',6,1],['bombo',7.5,.5],['riel',8,.5],['bombo',9,.8],['riel',10,.42],['riel',11,.62]],
    ramadas:[['bombo',0,1],['pandero',1,.4],['pandero',2,.62],['bombo',3,.8],['pandero',4,.42],['pandero',5,.66],['palmas',2,.5],['palmas',5,.55],['bombo',6,1],['pandero',7,.4],['pandero',8,.62],['bombo',9,.8],['pandero',10,.55],['pandero',11,.72],['palmas',8,.5],['palmas',10,.5],['palmas',11,.6]],
    fonda:[['bombo',0,1],['pandero',.5,.32],['pandero',1,.5],['palmas',2,.62],['bombo',3,.85],['pandero',4,.5],['palmas',4,.5],['pandero',5,.62],['bombo',6,1],['bombo',7.5,.5],['pandero',7,.5],['palmas',8,.62],['bombo',9,.85],['palmas',10,.55],['pandero',10.5,.4],['palmas',11,.66]]
  };
  const FUERZA=[0,.15,.23,.3];            // 0 calle libre · 1 pelea · 2 pantalla cerrada · 3 jefe
  let azar=7;const r=()=>(azar=azar*16807%2147483647)/1073741823.5-1;
  // Cada golpe se suma a la onda, muestra por muestra. `t`: segundos desde que pega.
  const TOCA={
    bombo:{dura:.42,f(t,s){const f=50+74*Math.exp(-t*26);s.a+=f/s.sr;return Math.sin(6.2832*s.a)*Math.exp(-t*9.5)+r()*.34*Math.exp(-t*85);}},
    caja:{dura:.2,f(t,s){s.y+=.62*(r()-s.y);const n=s.y;s.z+=.09*(n-s.z);return (n-s.z)*1.15*Math.exp(-t*23)+Math.sin(6.2832*196*t)*.4*Math.exp(-t*30);}},
    pandero:{dura:.17,f(t,s){const n=r();s.y+=.55*(n-s.y);const c=Math.sin(6.2832*6240*t)+Math.sin(6.2832*7910*t);return ((n-s.y)*.62+c*.16)*Math.exp(-t*(t<.018?0:27))*.8;}},
    palmas:{dura:.17,f(t,s){const n=r();s.y+=.34*(n-s.y);s.z+=.075*(s.y-s.z);const e=t<.011?Math.exp(-t*170):t<.023?Math.exp(-(t-.011)*170):Math.exp(-(t-.023)*34);return (s.y-s.z)*2*e;}},
    riel:{dura:.34,f(t){return (Math.sin(6.2832*1187*t)*.4+Math.sin(6.2832*1933*t)*.28+Math.sin(6.2832*3121*t)*.16)*Math.exp(-t*15)+r()*.3*Math.exp(-t*120);}}
  };
  function onda(cue,sr){
    const b=COMPAS[cue],n=Math.round(2*b*sr),o=new Float32Array(n);azar=7;
    for(const [q,en,k] of PAUTA[cue]){
      const T=TOCA[q],i0=Math.round(en*b/6*sr),m=Math.round(T.dura*sr),s={a:0,y:0,z:0,sr};
      for(let i=0;i<m;i++)o[(i0+i)%n]+=T.f(i/sr,s)*k*.62*Math.min(1,i/(sr*.0012),(m-i)/(sr*.01));      // lo que pasa del final cae al principio: la vuelta no se corta
    }
    let pico=0;for(const v of o)pico=Math.max(pico,Math.abs(v));for(let i=0;i<n;i++)o[i]*=.9/pico;
    return o;
  }
  const hechas=new Map();
  let voz=null,cancion=null,nivel=0;
  function corta(){if(voz){try{voz.src.stop();}catch{}voz=null;}cancion=null;}
  function fija(){if(voz&&(cancion!==A.song||!COMPAS[A.cue]))corta();if(voz)voz.g.gain.setTargetAtTime(A.paused||A.radio||A.mudo?0:FUERZA[nivel],A.ctx.currentTime,nivel?.09:.5);}
  // Se llama durante la pelea. `n`: cuánta tensión hay (0 a 3).
  function tension(n){
    if(!A.ctx||!A.live()||!A.song||!COMPAS[A.cue]){if(voz)corta();return;}
    if(cancion!==A.song){
      corta();if(!n&&!nivel)return;                                            // sin pelea todavía no hace falta armarla
      const c=A.ctx,b=2*COMPAS[A.cue];let buf=hechas.get(A.cue);
      if(!buf||buf.sampleRate!==c.sampleRate){const o=onda(A.cue,c.sampleRate);buf=c.createBuffer(1,o.length,c.sampleRate);buf.getChannelData(0).set(o);hechas.clear();hechas.set(A.cue,buf);}
      const src=c.createBufferSource(),g=c.createGain();src.buffer=buf;src.loop=true;g.gain.value=0;src.connect(g);g.connect(A.master);
      src.start(A.origin+Math.ceil((c.currentTime+.06-A.origin)/b)*b);          // entra en el próximo compás par del tema
      voz={src,g};cancion=A.song;nivel=-1;
    }
    if(n!==nivel){nivel=n;fija();}
  }
  return {COMPAS,PAUTA,FUERZA,onda,tension,fija,get nivel(){return Math.max(0,nivel);},get suena(){return !!voz;}};
})();
A.alNivel=Ritmo.fija;
