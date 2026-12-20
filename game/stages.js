// 18Z · La posición del jugador en el mundo equivale a cámara + x de pantalla.
const Alameda=(()=>{
  const map=[
    ['moneda','La Moneda',1600,570,0,[['walk','walk','walk']]],
    ['kiosco','El Kioskito',1400,610,1,[['walk','walk'],['walk','heavy']]],
    ['cerro','Santa Lucía',1800,800,-1,[['walk','runner','walk'],['heavy','walk','runner']]],
    ['plaza','Plaza Baquedano',2200,1170,2,[['walk','runner','walk'],['heavy','walk','runner','walk']]],
    ['metro','Metro Baquedano',1100,410,3,[['walk','runner','heavy']]]
  ];
  let length=0;
  const sectors=map.map(([id,name,width,gate,tile,waves],i)=>{
    const start=length;
    length+=width;
    return {id,name,start,width,gate:start+gate,tile,waves,exit:map[i+1]?.[0]||'clear',
      floor:[381,467],music:'cerro'};
  });
  const get=id=>sectors.find(s=>s.id===id)??null;
  const last=sectors.length-1,limit=length-960;
  const key='18z.run.v1.';
  const memory=new Map();
  function fresh(id){
    return {version:1,id,index:0,hp:100,lives:3,kills:0,score:0,elapsed:0,best:0,assist:false};
  }
  function load(id){
    try{
      const s=memory.has(id)?memory.get(id):JSON.parse(localStorage.getItem(key+id));
      const integer=(x,a,b)=>Number.isInteger(x)&&x>=a&&x<=b;
      if(s?.version===1&&s.id===id&&integer(s.index,0,5)&&integer(s.hp,1,100)&&integer(s.lives,1,3)
        &&integer(s.score,0,10000)&&integer(s.best,0,200)&&typeof s.assist==='boolean'
        &&Number.isFinite(s.elapsed)&&s.elapsed>=0&&s.elapsed<86400&&s.kills===[0,3,7,13,20,23][s.index])return {...s};
    }catch{}
    return null;
  }
  function save(id,s){
    memory.set(id,s?{...s}:null);
    try{
      if(s)localStorage.setItem(key+id,JSON.stringify(s));
      else localStorage.removeItem(key+id);
      return true;
    }catch{return false;}
  }
  function create(id,resume){
    const safe=(resume&&load(id))||fresh(id);
    const world=safe.index?sectors[safe.index-1].gate+15:230;
    const cam=Math.max(0,world-390);
    // `via` dice de qué pata es esta partida. Sin él, el camino de error
    // (`open(hero, route.via)`) reabria la campaña como pelea suelta: la
    // Alameda era la única que no se nombraba, y lo que no se nombra se lee
    // como «no hay campaña».
    return {via:'alameda',safe,cam,x:world-cam,locked:false,wait:0,stairs:0,banner:0,
      volatile:false,chain:0,killStep:-9999};
  }
  function travel(r,player){
    const world=r.cam+player.x;
    const diff=world-r.cam-390;
    const move=Math.sign(diff)*Math.max(0,Math.abs(diff)-40)*(1-Math.exp(-8/60));
    r.cam=Math.min(limit,Math.max(0,r.cam+move));
    player.x=world-r.cam;
    const gate=sectors[r.safe.index]?.gate;
    if(world>=gate){r.locked=true;return true;}
    if(r.safe.index>last&&world>=limit+520)r.stairs=1;
    return false;
  }
  // Los cortes son del paisaje, independientes de las puertas del combate.
  // Un poste de la Alameda tapa la junta al desplazarse por la ventana.
  const views=[
    [0,0,'LA MONEDA'],[1600,1,'EL KIOSKITO'],[3000,-1,'SANTA LUCÍA'],
    [4550,-2,'GAM'],[5480,2,'PLAZA BAQUEDANO'],[7000,3,'METRO L1']
  ];
  function gam(center){return center>=views[3][0] && center<views[4][0];}
  function visible(r){
    return sectors.findIndex(s=>r.cam+480<s.start+s.width);
  }
  function divider(ctx,x,title){
    ctx.save();
    ctx.translate(x,0);
    ctx.fillStyle='#150f24';
    ctx.fillRect(-12,0,24,390);
    ctx.fillRect(-19,343,38,51);
    ctx.fillStyle='#413147';ctx.fillRect(-8,0,5,343);
    ctx.fillStyle='#a06651';ctx.fillRect(8,0,2,343);
    for(const y of [24,93,214,340,381]){
      ctx.fillStyle='#170e21';ctx.fillRect(-17,y,34,11);
      ctx.fillStyle='#ce8a50';ctx.fillRect(-15,y+1,30,2);
    }
    ctx.fillStyle='#231c34';ctx.fillRect(-28,100,56,108);
    ctx.fillStyle='#293d89';ctx.fillRect(-24,104,48,48);
    ctx.fillStyle='#fff6db';ctx.fillRect(-24,152,48,26);
    ctx.fillStyle='#cf2446';ctx.fillRect(-24,178,48,26);
    ctx.font='30px sans-serif';ctx.textAlign='center';ctx.fillStyle='#fff';ctx.fillText('★',0,139);
    ctx.font='14px Bungee, sans-serif';
    const w=Math.ceil(ctx.measureText(title).width)+57;
    ctx.fillStyle='#110e21';ctx.fillRect(-w/2,232,w,38);
    ctx.strokeStyle='#ffcf8b';ctx.lineWidth=2;ctx.strokeRect(-w/2+3,235,w-6,32);
    ctx.fillStyle='#fff6db';ctx.fillText(title,-12,256);
    ctx.fillStyle='#bdff41';ctx.fillText('>',w/2-19,256);
    ctx.restore();
  }
  function back(ctx,r,art){
    const center=r.cam+480;
    ctx.save();
    // Un plano lejano por hito. El siguiente entra desde la derecha y
    // vuelve a salir por el mismo punto si el jugador retrocede.
    for(let i=0;i<views.length;i++){
      const [start,tile]=views[i],end=views[i+1]?.[0]??length;
      const x=Math.round(480+(start-center)*1.12);
      const right=Math.round(480+(end-center)*1.12);
      if(x>=960||right<=0)continue;
      const img=tile===-2?art[5]:tile===-1?art[0]:art[4];
      const sx=tile<0?0:(tile%2)*768+3,sy=tile<0?0:Math.floor(tile/2)*512+3;
      const w=tile<0?img.width:762,h=tile===-2?621:tile===-1?img.height:506;
      const t=Math.min(1,Math.max(0,(center-start)/(end-start)));
      const ratio=tile===3 ? .5 : t;
      ctx.save();
      ctx.beginPath();ctx.rect(x,0,right-x,540);ctx.clip();
      ctx.drawImage(img,sx+w*.22*ratio,sy,w*.78,h,0,0,960,540);
      ctx.restore();
    }
    // El pavimento se mueve uno a uno con los pies y une los seis fondos.
    const origin=Math.round(r.cam);
    for(let n=Math.floor(origin/480);n*480<origin+960;n++){
      ctx.save();
      ctx.translate(n*480-origin+(n%2?480:0),0);
      if(n%2)ctx.scale(-1,1);
      ctx.drawImage(art[4],38,397,450,112,0,394,480,146);
      ctx.restore();
    }
    ctx.fillStyle='#362039';ctx.fillRect(0,392,960,4);
    ctx.fillStyle='#dc906e';ctx.fillRect(0,396,960,2);
    for(const [start,,title] of views){
      const x=Math.round(480+(start-center)*1.12);
      if(start && x>-120 && x<1080)divider(ctx,x,title);
    }
    const shade=ctx.createLinearGradient(0,0,0,540);
    shade.addColorStop(0,'#0f082c80');shade.addColorStop(.38,'#13072710');shade.addColorStop(1,'#1508267a');
    ctx.fillStyle=shade;ctx.fillRect(0,0,960,540);
    for(let x=-(origin%158);x<960;x+=158){
      ctx.fillStyle='#1b1424aa';ctx.fillRect(x,492,151,4);
      ctx.fillStyle='#d8916977';ctx.fillRect(x,489,151,3);
      ctx.fillStyle='#e7bb96aa';ctx.fillRect(x+21,506,52,5);
    }
    if(r.stairs>75){
      ctx.globalAlpha=Math.min(1,(r.stairs-75)/21);
      ctx.drawImage(art[5],0,art[5].height/2+1,art[5].width,art[5].height/2-2,0,0,960,540);
    }
    ctx.restore();
  }
  function front(ctx,r){
    if(r.stairs>75)return;
    ctx.save();
    for(let x=155-Math.round(r.cam*1.17%550);x<1000;x+=550){
      ctx.fillStyle='#110e21';ctx.fillRect(x,481,20,59);ctx.fillRect(x-3,477,26,8);
      ctx.fillStyle='#db9058';ctx.fillRect(x,488,20,4);
      ctx.fillStyle='#835157';ctx.fillRect(x+3,497,3,43);
    }
    ctx.restore();
  }
  // Como suben las oleadas: por el canto de la pantalla, alternando lado.
  // Vivia en `spawn()`, y ahi no podia ser de otra manera para un vagon.
  function wave(r,n,side,steps){
    const group=sectors[r.safe.index].waves[n-1]||[];
    return group.map((role,i)=>({role,edge:i%2&&r.safe.index? -side:side,
      at:steps+[0,36,94,135][i],y:[408,450,390,429][i]}));
  }
  function pista(r,tactil){
    if(r.stairs)return 'LÍNEA 1   /   DIRECCIÓN SAN PABLO';
    if(r.safe.index===5)return 'ENTRA AL METRO   ▸';
    return tactil?'PALANCA   /   AVANZA A LA DERECHA  ▸':'AVANZA CON D O FLECHA DERECHA  ▸';
  }
  function aviso(r,sector){
    if(sector.id==='kiosco')return ['VENDEDOR   /   ¡AL PARQUE O’HIGGINS! TOMA EL METRO  ▸',260];
    const next=sectors[r.safe.index];
    return [next?'PASO LIBRE   /   '+next.name.toUpperCase()+'  ▸':'BAJA AL METRO  ▸',110];
  }
  const avance=(r,player)=>(r.cam+player.x)/length;
  return {id:'alameda',etapa:1,sectors,get,length,load,save,create,travel,visible,gam,
    back,front,wave,pista,aviso,avance,
    assets:['ruta05','hitos05'],music:'cerro',title:'ALAMEDA',
    aria:'Campaña de la Alameda',goal:'Avanza hasta el Metro Baquedano',
    salida:{x:480,y:345},sigue:'metro',bono:true,conserva:false,
    final:['STAGE 1 CLEAR','RUMBO AL METRO   /   EL TREN TE ESPERA','LÍNEA 1  ▸']};
})();
