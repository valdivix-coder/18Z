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
    return {safe,cam,x:world-cam,locked:false,wait:0,stairs:0,banner:0,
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
  function gam(center){
    return Math.min(1,Math.max(0,(center-4470)/300),Math.max(0,(5560-center)/300));
  }
  function visible(r){
    return sectors.findIndex(s=>r.cam+480<s.start+s.width);
  }
  function back(ctx,r,art){
    const center=r.cam+480;
    function paint(i,alpha){
      const s=sectors[i],tile=s.tile;
      const t=Math.max(0,Math.min(1,(center-s.start)/s.width));
      const img=tile<0?art[0]:art[4];
      const sx=tile<0?0:(tile%2)*768+3,sy=tile<0?0:Math.floor(tile/2)*512+3;
      const w=tile<0?img.width:762,h=tile<0?img.height:506;
      const ratio=tile===3 ? .5 : t;
      ctx.globalAlpha=alpha;
      ctx.drawImage(img,sx+w*.22*ratio,sy,w*.78,h,0,0,960,540);
    }
    ctx.save();
    let i=0;
    while(i<last&&center>sectors[i+1].start+215)i++;
    paint(i,1);
    if(i<last&&center>sectors[i+1].start-215)paint(i+1,(center-sectors[i+1].start+215)/430);
    if(gam(center)){
      ctx.globalAlpha=gam(center);
      ctx.drawImage(art[5],(center-4470)*.13,2,1100,621,0,0,960,540);
    }
    ctx.globalAlpha=1;
    const shade=ctx.createLinearGradient(0,0,0,540);
    shade.addColorStop(0,'#0f082c80');shade.addColorStop(.38,'#13072710');shade.addColorStop(1,'#1508267a');
    ctx.fillStyle=shade;ctx.fillRect(0,0,960,540);
    // Referencias de suelo desplazadas a la velocidad del mundo.
    for(let x=-(r.cam%158);x<960;x+=158){
      ctx.fillStyle='#1b1424aa';ctx.fillRect(x,492,151,4);
      ctx.fillStyle='#d8916977';ctx.fillRect(x,489,151,3);
      ctx.fillStyle='#e7bb96aa';ctx.fillRect(x+21,506,52,5);
    }
    for(let x=155-(r.cam*1.17%550);x<1000;x+=550){
      ctx.fillStyle='#110e21';ctx.fillRect(x,481,20,59);ctx.fillRect(x-3,477,26,8);
      ctx.fillStyle='#db9058';ctx.fillRect(x,488,20,4);
    }
    if(r.stairs>75){
      ctx.globalAlpha=Math.min(1,(r.stairs-75)/21);
      ctx.drawImage(art[5],0,art[5].height/2+1,art[5].width,art[5].height/2-2,0,0,960,540);
    }
    ctx.restore();
  }
  return {sectors,get,length,load,save,create,travel,visible,gam,back};
})();
