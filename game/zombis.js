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
//   base    los dos de siempre: no se sortean, son quienes salen cuando no toca nadie en especial. Desde la B157 traen sus seis poses, como los demás.
//
// Sin dibujo no pasa nada: quien no está en DATOS no se sortea y sale el oficinista o el obrero de `zombi-01`, el dibujo de respaldo.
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
    senora:      {nom:'Señora con bolsas', sitios:TREN,       papel:['heavy','walk'], alto:154},
    repartidor:  {nom:'Repartidor',        sitios:['alameda'],papel:['runner','walk'],alto:162},
    sopaipillas: {nom:'La de las sopaipillas',sitios:['alameda'],papel:['heavy','walk'],alto:156},
    oficinista:  {nom:'Oficinista',        sitios:[],         papel:['walk','runner'],alto:162,base:true},
    obrero:      {nom:'Obrero',            sitios:[],         papel:['heavy'],alto:169,base:true}
  };
  const DATOS={/*DATOS*/
    huaso:{hoja:'zombi-huaso-01',eje:181.9,r:[[36,54,291,308],[468,51,200,311],[798,55,303,306],[66,426,229,320],[447,424,225,322],[776,461,361,282]]},
    borracho:{hoja:'zombi-borracho-01',eje:181.0,r:[[32,58,297,309],[449,57,220,310],[808,60,308,307],[61,441,227,310],[458,415,237,336],[784,480,353,271]]},
    china:{hoja:'zombi-china-01',eje:182.4,r:[[35,59,272,308],[462,56,217,311],[808,58,310,309],[63,440,228,311],[457,414,239,337],[778,499,363,252]]},
    flaite:{hoja:'zombi-flaite-01',eje:212.0,r:[[67,58,275,309],[506,56,191,311],[836,58,298,309],[106,440,206,311],[464,414,224,337],[778,478,364,273]]},
    flaita:{hoja:'zombi-flaita-01',eje:168.0,r:[[36,58,251,309],[469,57,158,310],[803,58,292,309],[68,440,195,311],[482,414,189,337],[793,478,335,273]]},
    escolar:{hoja:'zombi-escolar-02',eje:209.8,r:[[77,58,259,309],[502,56,179,311],[830,58,313,308],[117,441,179,309],[475,414,203,336],[796,479,329,272]]},
    escolara:{hoja:'zombi-escolara-01',eje:204.4,r:[[60,58,264,309],[499,56,185,311],[825,59,303,308],[111,440,197,310],[457,414,239,337],[784,478,352,272]]},
    senora:{hoja:'zombi-senora-01',eje:183.0,r:[[30,59,311,308],[437,56,237,311],[783,59,356,308],[65,440,234,310],[417,414,320,337],[778,478,364,273]]},
    oficinista:{hoja:'zombi-oficinista-01',eje:201.8,r:[[70,51,271,314],[496,44,191,321],[786,51,354,314],[102,428,194,321],[424,404,304,346],[782,487,356,262]]},
    obrero:{hoja:'zombi-obrero-01',eje:206.6,r:[[81,51,265,315],[488,44,193,322],[814,51,325,315],[107,428,194,322],[434,408,284,342],[782,462,355,288]]},
    repartidor:{hoja:'zombi-repartidor-01',eje:202.1,r:[[55,53,298,313],[491,47,190,318],[805,53,331,313],[101,431,198,319],[438,411,276,339],[786,476,349,274]]},
    sopaipillas:{hoja:'zombi-sopaipillas-01',eje:170.1,r:[[33,53,262,313],[454,46,188,320],[780,53,351,313],[66,431,198,319],[421,411,309,338],[782,523,356,227]]},
  /*FIN*/};
  // La vista derecha viene preparada para la reflexión del lienzo. Conserva el celular en la diestra.
  const GIRO={escolar:/*GIRO*/{hoja:'zombi-escolarDer-01',eje:186.1,r:[[45,58,276,309],[477,57,164,310],[816,58,327,309],[96,440,158,311],[471,414,212,337],[778,478,364,273]]}/*FIN_GIRO*/};
  const VISITAS=2;                                  // cuántos forasteros se cargan por etapa: cada hoja son 3,5 MB en memoria
  let turno=0,toca=false,gente=[],calle=false,base={},levanta=null;const vueltas={};
  // Los de la casa y dos forasteros. Cada lugar lleva SU cuenta: con una sola para todos, la campaña entera avanzaba
  // justo una vuelta y en cada etapa salían siempre los mismos dos. Parte al azar para que cambie de un día a otro.
  function reparto(sitio,n){
    const hay=Object.keys(DATOS).filter(id=>LISTA[id]&&!LISTA[id].base),casa=hay.filter(id=>LISTA[id].sitios.includes(sitio));
    const fuera=hay.filter(id=>!LISTA[id].solo&&!casa.includes(id)),v=[];
    for(let i=0;i<Math.min(VISITAS,fuera.length);i++)v.push(fuera[(n+i)%fuera.length]);
    return {casa,visitas:v};
  }
  // Se llama en la carga. Un dibujo que falla o tarda se omite: la pelea nunca espera por un disfraz.
  async function trae(sitio,load){
    const r=reparto(sitio,vueltas[sitio]=(vueltas[sitio]??Math.floor(Math.random()*97))+1);turno=0;toca=false;gente=[];calle=sitio==='alameda';
    const fijos=[...['oficinista','obrero'].filter(id=>DATOS[id]).map(id=>load(DATOS[id].hoja).then(img=>{base[id]=img;},()=>{})),load('levanta-01').then(img=>{levanta=img;},()=>{})];      // los de siempre: se cargan una vez y sirven en todas partes
    // Cargar ambos ángulos juntos para no cambiar de brazo a mitad del ataque.
    const uno=async(id,casa)=>{
      const [img,giro]=await Promise.all([load(DATOS[id].hoja).catch(()=>null),
        GIRO[id]?load(GIRO[id].hoja).catch(()=>null):null]);
      return img&&(!GIRO[id]||giro)?{id,casa,img,giro,visto:0}:null;
    };
    const lista=[...r.casa.map(id=>uno(id,true)),...r.visitas.map(id=>uno(id,false))];
    const espera=q=>Promise.race([q,new Promise(s=>setTimeout(s,4000,null))]),[listos]=await Promise.all([Promise.all(lista.map(espera)),Promise.all(fijos.map(espera))]);
    gente=listos.filter(Boolean);
  }
  // De cada seis: cuatro de la casa, uno de los de siempre y uno de visita. Entre iguales sale el menos visto.
  // Si a la visita no le calza el papel de ese turno, espera al siguiente: si no, en la Fonda solo entraba la señora.
  function elige(rol){
    // Por la Alameda pasa todo Santiago (B133): de cada seis, dos de la casa (B157), dos de los de siempre y dos de paso. Los escolares miran el celular y no
    // atacan hasta que les pegan: siguen siendo uno de cada seis como máximo, igual que antes, para no ablandar la pelea.
    const k=turno++%6,pueden=casa=>gente.filter(z=>z.casa===casa&&LISTA[z.id].papel.includes(rol)&&(!calle||k===5||!z.id.startsWith('escolar')));
    if(calle){if(k===2||k===4)return null;toca=k===1||k===5;}
    else if(k===3)return null;
    else if(k===4)toca=true;
    const v=toca?pueden(false):[],c=v.length?v:pueden(true);
    if(v.length)toca=false;
    if(!c.length)return null;
    const z=c.reduce((m,q)=>q.visto<m.visto?q:m);z.visto++;return z.id;
  }
  // Qué se dibuja: la imagen, el recorte, su tamaño y su corrimiento. Las seis poses comparten escala.
  function pinta(id,pose,z,face=-1){
    const g=gente.find(q=>q.id===id)||(base[id]?{id,img:base[id]}:null);if(!g)return null;
    const giro=face>0&&g.giro,D=giro?GIRO[id]:DATOS[id],b=D.r[pose],e=LISTA[id].alto*z/D.r[0][3];
    return {img:giro||g.img,box:b,w:b[2]*e,h:b[3]*e,adjust:(b[0]+b[2]/2-384*(pose%3)-D.eje)*e};
  }
  const siempre=heavy=>base[heavy?'obrero':'oficinista']?heavy?'obrero':'oficinista':null;
  return {LISTA,DATOS,reparto,trae,elige,pinta,siempre,get base(){return base;},get levanta(){return levanta;},get gente(){return gente.map(({id,casa,visto})=>({id,casa,visto}));}};
})();
