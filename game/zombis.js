// 18Z · QUIÉN ES CADA ZOMBI Y DÓNDE SALE (R18). Módulo de datos y sorteo; `demo.js` lo llama al nacer cada rival.
//
// Un zombi tiene un PAPEL (reglas: caminante, corredor, pesado) y una TRAZA (cómo se ve). Aquí solo se elige la traza:
// vida, velocidad y daño salen del papel, así que un dibujo nuevo no cambia la dificultad.
//
//   sitios  donde vive: ahí es de los que más salen.
//   papel   con qué reglas puede salir.
//   solo    true: NUNCA sale fuera de sus sitios. Es para los trajes típicos: la Gran Fonda es su única casa.
//   alto    unidades en pantalla (un luchador mide 177; el oficinista, 162).
//
// Sin dibujo no pasa nada: quien no está en DATOS no se sortea y sale el oficinista o el obrero de siempre.
// DATOS lo escribe `python3 herramientas/zombi.py integrar <id>`. No editar a mano.
const Zombis=(()=>{
  const TREN=['metro','combinacion','linea2'];
  const LISTA={
    huaso:       {nom:'Huaso',             sitios:['fonda'],  papel:['heavy','walk'], alto:172,solo:true},
    china:       {nom:'China',             sitios:['fonda'],  papel:['walk','runner'],alto:160,solo:true},
    borracho:    {nom:'Curado con garrafa',sitios:['fonda'],  papel:['walk','heavy'], alto:164},
    flaite:      {nom:'Flaite',            sitios:['ramadas'],papel:['runner','walk','heavy'],alto:162},
    flaita:      {nom:'Flaita',            sitios:['ramadas'],papel:['walk','runner'],alto:158},
    escolar:     {nom:'Escolar',           sitios:TREN,       papel:['runner','walk'],alto:158},
    escolara:    {nom:'Escolar (mujer)',   sitios:TREN,       papel:['walk','runner'],alto:156},
    senora:      {nom:'Señora con bolsas', sitios:TREN,       papel:['heavy','walk'], alto:154}
  };
  const DATOS={/*DATOS*/
    huaso:{hoja:'zombi-huaso-01',eje:181.9,r:[[36,54,291,308],[468,51,200,311],[798,55,303,306],[66,426,229,320],[447,424,225,322],[776,461,361,282]]},
  /*FIN*/};
  const VISITAS=2;                                  // cuántos forasteros se cargan por etapa: cada hoja son 3,5 MB en memoria
  let turno=0,toca=false,gente=[];const vueltas={};
  // Los de la casa y dos forasteros. Cada lugar lleva SU cuenta: con una sola para todos, la campaña entera avanzaba
  // justo una vuelta y en cada etapa salían siempre los mismos dos. Parte al azar para que cambie de un día a otro.
  function reparto(sitio,n){
    const hay=Object.keys(DATOS).filter(id=>LISTA[id]),casa=hay.filter(id=>LISTA[id].sitios.includes(sitio));
    const fuera=hay.filter(id=>!LISTA[id].solo&&!casa.includes(id)),v=[];
    for(let i=0;i<Math.min(VISITAS,fuera.length);i++)v.push(fuera[(n+i)%fuera.length]);
    return {casa,visitas:v};
  }
  // Se llama en la carga. Un dibujo que falla o tarda se omite: la pelea nunca espera por un disfraz.
  async function trae(sitio,load){
    const r=reparto(sitio,vueltas[sitio]=(vueltas[sitio]??Math.floor(Math.random()*97))+1);turno=0;toca=false;gente=[];
    const uno=(id,casa)=>load(DATOS[id].hoja).then(img=>({id,casa,img,visto:0})).catch(()=>null);
    const lista=[...r.casa.map(id=>uno(id,true)),...r.visitas.map(id=>uno(id,false))];
    if(!lista.length)return;
    const listos=await Promise.all(lista.map(q=>Promise.race([q,new Promise(s=>setTimeout(s,4000,null))])));
    gente=listos.filter(Boolean);
  }
  // De cada seis: cuatro de la casa, uno de los de siempre y uno de visita. Entre iguales sale el menos visto.
  // Si a la visita no le calza el papel de ese turno, espera al siguiente: si no, en la Fonda solo entraba la señora.
  function elige(rol){
    const k=turno++%6,pueden=casa=>gente.filter(z=>z.casa===casa&&LISTA[z.id].papel.includes(rol));
    if(k===3)return null;
    if(k===4)toca=true;
    const v=toca?pueden(false):[],c=v.length?v:pueden(true);
    if(v.length)toca=false;
    if(!c.length)return null;
    const z=c.reduce((m,q)=>q.visto<m.visto?q:m);z.visto++;return z.id;
  }
  // Qué se dibuja: la imagen, el recorte, su tamaño y su corrimiento. Las seis poses comparten escala.
  function pinta(id,pose,z){
    const g=gente.find(q=>q.id===id);if(!g)return null;
    const D=DATOS[id],b=D.r[pose],e=LISTA[id].alto*z/D.r[0][3];
    return {img:g.img,box:b,w:b[2]*e,h:b[3]*e,adjust:(b[0]+b[2]/2-384*(pose%3)-D.eje)*e};
  }
  return {LISTA,DATOS,reparto,trae,elige,pinta,get gente(){return gente.map(({id,casa,visto})=>({id,casa,visto}));}};
})();
