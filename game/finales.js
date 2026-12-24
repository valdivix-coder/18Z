// 18Z · E06: EL HISTORIAL DE FINALES, aparte del guardado de la campaña.
//
// El guardado de un escenario dice DÓNDE va una partida y se borra al terminarla. Esto dice CÓMO terminaron las
// anteriores, por luchador, y no se borra: tres cuentas que nunca se mezclan —victoria, final alternativo y derrota—.
// Cada cierre lleva un identificador. Anotar dos veces el mismo no suma: recargar, volver a mirar el final o tocar
// dos veces deja la cuenta igual. De aquí salen «VER MI FINAL» y la postal, sin volver a pagar el bono.
const Finales=(()=>{
  const key='18z.finales.v1.',TIPOS=['victoria','alterno','derrota'],memoria=new Map();
  const ent=(x,a,b)=>Number.isInteger(x)&&x>=a&&x<=b;
  const txt=(x,n)=>typeof x==='string'&&x.length>0&&x.length<=n;
  // El resumen que se vuelve a mostrar. Los topes son los mismos del guardado de campaña.
  const foto=d=>!!d&&ent(d.score,0,99000)&&ent(d.bono,0,2000)&&ent(d.kills,0,999)&&ent(d.hp,0,100)&&ent(d.best,0,200)
    &&ent(d.etapa,0,9)&&typeof d.assist==='boolean'&&Number.isFinite(d.elapsed)&&d.elapsed>=0&&d.elapsed<86400&&(d.lugar===undefined||txt(d.lugar,40))
    ?{score:d.score,bono:d.bono,kills:d.kills,hp:d.hp,best:d.best,etapa:d.etapa,assist:d.assist,elapsed:d.elapsed,...(d.lugar?{lugar:d.lugar}:{})}:null;
  // Una cuenta dañada se descarta SOLA: no se lleva a las otras dos.
  function sanear(r){
    const out={v:1};
    if(r&&typeof r==='object'&&r.v===1)for(const t of TIPOS){
      const q=r[t],u=q&&foto(q.ult);
      if(u&&ent(q.n,1,9999)&&txt(q.id,40)&&ent(q.mejor,0,99000))out[t]={n:q.n,id:q.id,mejor:q.mejor,ult:u};
    }
    return out;
  }
  function leer(h){
    if(memoria.has(h))return sanear(memoria.get(h));
    try{return sanear(JSON.parse(localStorage.getItem(key+h)));}catch{return {v:1};}
  }
  // Devuelve si el cierre quedó anotado (recién o de antes).
  function anota(h,tipo,id,datos){
    const ult=foto(datos);
    if(!TIPOS.includes(tipo)||!txt(id,40)||!ult)return false;
    const r=leer(h),q=r[tipo];
    if(q?.id===id)return true;
    r[tipo]={n:Math.min(9999,(q?.n||0)+1),id,mejor:Math.max(q?.mejor||0,ult.score),ult};
    try{localStorage.setItem(key+h,JSON.stringify(r));memoria.delete(h);}catch{memoria.set(h,r);}
    return leer(h)[tipo]?.id===id;
  }
  // El final que ese luchador puede volver a mirar: la victoria o, para El Toño, el alternativo.
  const visto=h=>{const r=leer(h);return r.victoria?'victoria':r.alterno?'alterno':null;};
  return {leer,anota,visto,foto,TIPOS};
})();
