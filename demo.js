/* 18Z · primera arena. Las posiciones están en unidades de un escenario de 960 × 540. */
window.Arena = (() => {
  const panel = $('arena'), ctx = $('fight').getContext('2d');
  const pad = $('pad'), report = $('report');
  const keys = new Set();
  const art = [], images=new Map();
  const chargeTime=1.2;
  let hero, queued, held=0, fired=false, scale, lastImpact=-1;
  const moves={
    hit:{wind:2,active:6,recover:7,range:121,damage:18},
    kick:{wind:6,active:9,recover:13,range:155,damage:29},
    power:{wind:3,active:12,recover:8}
  };
  let mode='off', p, foes, cards, bursts, score, kills, wave, next,
      now, last, debt, freeze, stick, dx=0, dy=0, frame, serial=0;
  const dt = 1/60;
  const capped = (x,a,b)=>Math.max(a,Math.min(b,x));
  const close = (a,b)=>Math.abs(a.y-b.y)<33;
  const active = ()=>mode==='fight';
  const clamp = actor=>{
    actor.x=capped(actor.x,50,910);
    actor.y=capped(actor.y,381,467);
  };
  function load(name){
    if(!images.has(name)){
      const img=new Image();
      images.set(name,new Promise((resolve,reject)=>{
        img.onload=()=>resolve(img);
        img.onerror=()=>{images.delete(name);reject();};
        img.src='assets/'+name+'.webp';
      }));
    }
    return images.get(name);
  }
  function release(name){
    keys.delete(name);
    if(name==='hit'){held=0;fired=false;}
    if(name==='hit'||name==='kick') $(name).classList.remove('pressed');
  }
  function press(name){
    if(!active()||keys.has(name))return;
    keys.add(name);
    if(name==='hit'||name==='kick'){
      $(name).classList.add('pressed');
      queued={name,ttl:10};
    }
  }
  function clearInput(){
    release("hit"); release("kick"); queued=null; keys.clear(); dx=dy=0; stick=null; pad.firstElementChild.style.transform='';
  }
  function message(name,body,action,canShare=false){
    report.classList.toggle('brief',mode==='ready');
    A.paused=mode!=='ready';A.level();
    clearInput(); report.hidden=false;
    for(const id of ['hit','kick','pad']) $(id).hidden=true;
    $('result').textContent=name; $('stats').textContent=body;
    $('pause').disabled=true;
    $('retry').textContent=action||''; $('retry').hidden=!action;
    $('share').hidden=!canShare || !(navigator.share || navigator.clipboard);
    $('share').textContent='COMPARTIR RETO';
  }
  const assetsFor=h=>['cerro-01','arena-'+h.id,'zombi-01','f-'+h.id];
  function prepare(h){Promise.all(assetsFor(h).map(load)).catch(()=>{});}
  async function open(choice=SEL.last){
    if(mode!=='off'||!choice.power) return;
    hero=choice; A.wave=1; A.paused=true; A.scene("cerro");
    const run=++serial;
    mode='loading'; clearClock(); titleOn(false); FX.off(); vid.pause();
    $('studio').hidden=true; stage.classList.add('fighting');
    panel.hidden=false; A.coin();
    message('SANTA LUCÍA','Preparando la pelea…');
    const files=assetsFor(hero);
    try{
      const loaded=await Promise.all(files.map(load));
      if(run!==serial)return;
      art.splice(0,art.length,...loaded);
    }
    catch(e){
      if(run===serial){mode='error';message('SIN CONEXIÓN','Faltan recursos de la arena.','REINTENTAR');}
      return;
    }
    if(run!==serial) return;
    scale=window.innerWidth<1000?1:4/3;
    $('fight').width=960*scale; $('fight').height=540*scale;
    panel.style.setProperty('--scene','url('+art[0].src+')');
    $('fight').style.backgroundImage='linear-gradient(#12072b22,#14092633),url('+art[0].src+')';
    reset();
  }
  function reset(){
    cancelAnimationFrame(frame); clearInput();
    lastImpact=-1;
    p={x:306,y:421,face:1,hp:100,cool:0,magic:0,hurt:0,attack:0,combo:0,inv:0,stride:0};
    foes=[]; cards=[]; bursts=[]; score=kills=wave=now=next=freeze=debt=0;
    mode='ready'; spawn(); draw();
    message('CERRO SANTA LUCÍA',hero.nom.toUpperCase()+'   ·   RESISTE 3 OLEADAS\n'+(matchMedia('(pointer:coarse)').matches?'Palanca para moverte':'WASD o flechas   ·   J puño   ·   K patada')+'\nMantén puño 1,2 s para usar '+hero.power,'PELEAR');
  }
  function resume(){
    for(const id of ['hit','kick','pad']) $(id).hidden=false;
    document.activeElement?.blur();
    A.paused=false;A.level();
    if(mode==='ready')A.voice(11,860,.95,.44);
    $('pause').disabled=false; report.hidden=true; clearInput(); mode='fight'; last=performance.now();
    cancelAnimationFrame(frame); frame=requestAnimationFrame(loop);
  }
  function exit(change=false){
    A.scene(change?"elenco":"cenizas");
    ++serial; cancelAnimationFrame(frame); clearInput(); mode='off';
    panel.hidden=true; stage.classList.remove('fighting'); $('studio').hidden=false;
    if(change){SEL.entrar();return;}
    titleOn(true); FX.on(); $('replayBtn').style.display='';
    document.activeElement?.blur();
  }
  function pause(){
    if(!active()) return;
    cancelAnimationFrame(frame); mode='pause';
    message('PAUSA','OLEADA '+wave+' / 3     ·     '+score+' PTS','SEGUIR');
  }
  function spawn(){
    wave++; next=0; A.wave=wave;A.level();
    if(active())A.voice(11,820,.86+wave*.07,.39);
    for(let i=0;i<wave+1;i++){
      const side=(i%2?-1:1)*(p.x>480?-1:1);
      const heavy=wave>1 && i%2;
      foes.push({x:side===1?888+i*55:65-i*65,y:396+(i*31)%65,face:-side,
        heavy,hp:heavy?60:36,cool:.6+i*.3,wind:0,hurt:0,stride:0,attack:0});
    }
  }
  function impact(x,y,color){
    bursts.push({x,y,color,life:.16});
    freeze=2*dt;
  }
  function damage(e,n,dir,kind){
    if(e.hp<=0) return;
    e.hp-=n; e.hurt=kind==='kick'?.39:.25; e.wind=e.attack=0; e.cool=.55;
    e.push=dir*(kind==='kick'?630:240)*(e.heavy?.65:1);
    impact(e.x-dir*18,e.y-115,kind==='power'?hero.color:kind==='kick'?'#75cfff':'#ffb323');
    score+=25;
    if(e.hp<=0){kills++;score+=e.heavy?200:100;}
    if(now-lastImpact>.06){
      A.fx(kind==='hit'?'punch':'kick',e.x);
      lastImpact=now;
    }
  }
  function attack(kind){
    let nearest=moves[kind].range||960;
    if(Math.abs(dx)<.15&&!keys.has('left')&&!keys.has('right')){
      for(const e of foes){
        const gap=e.x-p.x;
        if(close(p,e)&&Math.abs(gap)<nearest){
          nearest=Math.abs(gap);p.face=Math.sign(gap)||p.face;
        }
      }
    }
    const voice={pedrito:5,lamon:7,eltono:9}[hero.id];
    A.voice(voice+(kind!=='hit'?1:0),p.x,(kind==='power'?.86:1)+Math.random()*.08,.34);
    const m=moves[kind];
    p.struck=new Set();
    p.kind=kind;p.age=0;p.attack=m.wind+m.active;p.cool=p.attack+m.recover;
    if(kind==='hit'){
      p.combo=now-p.previous<.7?(p.combo+1)%3:0;
      p.previous=now; A.fx('swish',p.x);
    }else if(kind==='kick') A.fx('sweep',p.x);
    else{p.magic=2.4; fired=true; held=0;}
  }
  function combat(){
    if(p.cool) p.cool--;
    if(keys.has('hit')&&!fired&&!p.magic){
      held=Math.min(chargeTime,held+dt);
      if(Math.abs(held-.5)<.001)A.fx('charge',p.x);
    }
    if(!p.cool&&!p.hurt){
      if(held>=chargeTime) attack('power');
      else if(queued) attack(queued.name);
      else if(keys.has('kick')) attack('kick');
      queued=null;
    }
    if(queued && --queued.ttl<=0)queued=null;
    if(!p.attack)return;
    p.attack--;p.age++;
    const m=moves[p.kind];
    if(p.age<m.wind || p.age>=m.wind+m.active)return;
    if(p.kind==='power'){
      if(p.age!==m.wind)return;
      cards.push({x:p.x+p.face*56,y:p.y,dir:p.face,seen:new Set()});
      A.fx('power',p.x); return;
    }
    for(const e of foes){
      const d=(e.x-p.x)*p.face;
      if(!p.struck.has(e) && d>=-15 && d<=m.range && close(p,e)){
        p.struck.add(e);
        damage(e,p.kind==='hit'&&p.combo===2?32:m.damage,p.face,p.kind);
      }
    }
  }
  function tick(){
    if(freeze>0){freeze-=dt;return;}
    now+=dt;
    for(const key of ['hurt','magic','inv']) p[key]=Math.max(0,p[key]-dt);
    combat();
    let x=dx+Number(keys.has('right'))-Number(keys.has('left'));
    let y=dy+Number(keys.has('down'))-Number(keys.has('up'));
    const norm=Math.max(1,Math.hypot(x,y));
    p.moving=!p.hurt && !p.attack && Math.hypot(x,y)>.12;
    if(p.moving){
      p.x+=x/norm*218*dt; p.y+=y/norm*133*dt;
      if(Math.abs(x)>.15) p.face=Math.sign(x);
      p.stride+=dt; clamp(p);
      if(Math.floor(p.stride*4)!==Math.floor((p.stride-dt)*4))A.fx("boot",p.x);
    }

    for(const card of cards){
      card.x+=card.dir*445*dt;
      for(const e of foes){
        if(!card.seen.has(e) && Math.abs(e.x-card.x)<42 && close(e,card)){
          damage(e,48,card.dir,"power");card.seen.add(e);
        }
      }
    }
    cards=cards.filter(c=>c.x>-30 && c.x<990);
    foes=foes.filter(e=>e.hp>0);
    for(const e of foes){
      e.hurt=Math.max(0,e.hurt-dt);e.cool-=dt;e.attack=Math.max(0,e.attack-dt);
      if(e.hurt){e.x=capped(e.x+e.push*dt,36,924);e.push*=.86;}
      if(e.hurt||e.attack) continue;
      const gap=p.x-e.x;
      if(e.wind>0){
        e.wind=Math.max(0,e.wind-dt);
        if(!e.wind){
          e.attack=.18; e.cool=1.1;
          if(!p.inv && gap*e.face>=-10 && Math.abs(gap)<106 && close(e,p)){
            p.hp=Math.max(0,p.hp-(e.heavy?16:10));p.inv=.86;p.hurt=.23;p.attack=0;
            p.x+=e.face*18;clamp(p);A.fx('hurt',p.x);impact(p.x,p.y-95,'#ff294f');
          }
        }
      }else{
        e.face=Math.sign(gap)||e.face;
        if(Math.abs(gap)>78 || !close(p,e)){
          if(Math.abs(gap)>78) e.x+=e.face*(e.heavy?44:54+wave*9)*dt;
          e.y+=capped(p.y-e.y,-39*dt,39*dt);e.stride+=dt;
          if(Math.floor(e.stride*1.85)!==Math.floor((e.stride-dt)*1.85))A.fx("drag",e.x);
        }else if(e.cool<=0 && !foes.some(o=>o.wind>0)){
          e.wind=e.heavy?.68:.46;
          A.voice(e.heavy?12:14,e.x,e.heavy?.82:1.06,.38);
        }
        for(const o of foes){
          if(o!==e && Math.abs(o.x-e.x)<51 && Math.abs(o.y-e.y)<32){
            e.y=capped(e.y+(e.y>o.y?1:-1)*dt*45,370,468);
          }
        }
      }
    }
    bursts=bursts.filter(b=>(b.life-=dt)>0);
    if(!p.hp || (!foes.length && wave===3)){
      mode='result';
      const win=!!p.hp;
      if(win)score+=p.hp*5;
      A.fx(win?'power':'hurt');
      message(win?'¡SANTA LUCÍA RESISTE!':'TE ATRAPARON',kills+' ZOMBIES   ·   '+score+' PTS   ·   '+Math.ceil(now)+' S','OTRA VEZ',true);
    }else if(!foes.length){
      if(!next){next=now+1.3;p.hp=Math.min(100,p.hp+14);}
      if(now>=next)spawn();
    }
  }
  // Regiones de los dos atlas. Anclar los pies y respetar la altura de cada pose.
  const atlas={
    pedrito:[[51,11,278,350],[419,12,297,348],[861,11,161,351],[25,396,331,350],[416,393,327,355],[777,396,338,352]],
    lamon:[[55,10,271,352],[421,13,310,347],[862,10,184,352],[56,398,296,350],[402,390,345,358],[804,397,305,351]],
    eltono:[[52,20,274,341],[431,18,281,336],[866,16,165,341],[21,405,317,338],[409,395,325,351],[794,402,324,342]]
  };
  const enemyRects=[[45,17,403,454],[556,22,328,450],[971,14,560,457],
    [38,526,414,475],[549,528,322,472],[970,525,563,476]];
  function text(str,x,y,size,color='#fff',align='left'){
    ctx.textAlign=align;ctx.font=size+'px Bungee, sans-serif';
    ctx.lineJoin='round';ctx.lineWidth=4;ctx.strokeStyle='#120e23';
    ctx.strokeText(str,x,y);ctx.fillStyle=color;ctx.fillText(str,x,y);
  }
  function sprite(a){
    const player=a===p;
    const walk=Math.floor(a.stride*9)%4;
    const strike=p.attack && p.age>=moves[p.kind].wind;
    const idx=player?(strike?({power:5,kick:4,hit:3})[p.kind]:p.moving?[1,2,0,2][walk]:0)
      :(a.heavy?3:0)+(a.attack?2:walk%2);
    const box=(player?atlas[hero.id]:enemyRects)[idx];
    const h=player?177:a.heavy?169:162;
    const w=box[2]*h/box[3];
    ctx.save();ctx.translate(Math.round(a.x),Math.round(a.y));
    ctx.fillStyle='#120c1eb0';ctx.beginPath();ctx.ellipse(0,-3,60,8,0,0,Math.PI*2);ctx.fill();
    if(a.wind)text('!',0,-h-3,28,'#ffda44','center');
    ctx.scale(player?a.face:-a.face,1);
    if(a.hurt)ctx.rotate((player?-1:1)*.12);
    if(player && p.inv>0 && Math.floor(now*14)%2) ctx.globalAlpha=.64;
    if(!player&&a.wind)ctx.translate(7,0);
    let adjust=player?0:a.attack?-19:0;
    if(player && p.attack)adjust=!strike?-6:idx===4?48:22;
    if(player && !p.moving && !p.attack && !REDUCE)ctx.translate(0,Math.round(Math.sin(now*4)*1.5));
    ctx.drawImage(player?art[1]:art[2],...box,-w/2+adjust,-h+4,w,h);
    ctx.restore();
  }
  function draw(){
    ctx.setTransform(scale,0,0,scale,0,0);
    ctx.clearRect(0,0,960,540);
    if(!REDUCE && p.attack && p.kind==='power' && p.age>=3){
      ctx.globalAlpha=.19*(p.attack/12);ctx.fillStyle=hero.color;
      ctx.fillRect(0,0,960,540);ctx.globalAlpha=1;
    }
    if(held>.18){
      ctx.beginPath();ctx.strokeStyle=hero.color;ctx.lineWidth=5;
      ctx.arc(p.x,p.y-85,92,-Math.PI/2,Math.PI*(held/chargeTime*2-.5));ctx.stroke();
    }
    for(const actor of [...foes,p].sort((a,b)=>a.y-b.y)) sprite(actor);
    for(const c of cards){
      if(hero.id!=='pedrito'){
        ctx.save();ctx.translate(c.x,c.y-96);ctx.scale(c.dir,1);
        for(let j=0;j<3;j++){
          ctx.strokeStyle=j===0?'#fff':hero.color;
          ctx.lineWidth=5-j;ctx.beginPath();
          if(hero.id==='lamon') ctx.arc(-j*14,0,52,-1.24,1.24);
          else {ctx.moveTo(-25-j*14,-45);ctx.lineTo(20-j*14,0);ctx.lineTo(-25-j*14,45);}
          ctx.stroke();
        }
        ctx.restore();continue;
      }
      for(let j=-1;j<=1;j++){
      ctx.save();ctx.translate(c.x-Math.abs(j)*c.dir*17,c.y-99+j*21);
      ctx.rotate(j*.55+now*5);
      ctx.fillStyle='#cc52ff';ctx.fillRect(-12,-16,24,32);
      ctx.fillStyle='#ffd865';ctx.fillRect(-10,-14,20,28);
      ctx.fillStyle='#471279';ctx.fillRect(-8,-12,16,24);
      ctx.fillStyle='#ffdc5f';ctx.fillRect(-4,-4,8,8);
      ctx.restore();
    }
    }
    for(const b of bursts){
      ctx.save();ctx.translate(b.x,b.y);ctx.globalAlpha=b.life/.16;
      for(const [color,r] of [[b.color,48],['#fffde2',27]]){
        ctx.fillStyle=color;ctx.beginPath();
        for(let i=0;i<20;i++){
          const size=r*(i%2?.23:1);
          ctx.lineTo(Math.cos(i*.314)*size,Math.sin(i*.314)*size);
        }
        ctx.closePath();ctx.fill();
      }
      ctx.restore();
    }
    if(mode==='ready')return;
    ctx.fillStyle='#120d20da';ctx.fillRect(14,12,244,65);
    ctx.drawImage(art[3],64,0,200,200,17,14,60,60);
    text(hero.nom.toUpperCase(),80,36,18);
    ctx.fillStyle='#601226';ctx.fillRect(81,44,165,13);
    ctx.fillStyle=p.hp>25?'#ffe05d':'#ff5945';ctx.fillRect(81,44,p.hp*1.65,13);
    text(String(score).padStart(6,'0')+' PTS',80,72,12);
    text('OLEADA '+wave+'/3',768,40,19,'#ffe679','right');
    if(next)text('¡SIGUE!',480,168,27,'#d4ff56','center');
    ctx.fillStyle='#161029de';ctx.fillRect(14,77,244,29);
    ctx.fillStyle='#443351';ctx.fillRect(22,94,224,6);
    ctx.fillStyle=p.magic?'#988ea1':hero.color;
    ctx.fillRect(22,94,224*(p.magic?1-p.magic/2.4:held/chargeTime),6);
    text(p.magic?'RECARGA '+p.magic.toFixed(1)+' S':held>.1?'CARGANDO '+hero.power.toUpperCase():'MANTÉN PUÑO · 1,2 S',22,91,11,hero.color);
  }
  function loop(time){
    if(!active())return;
    debt+=Math.min(.1,(time-last)/1000);last=time;
    if(debt<dt){frame=requestAnimationFrame(loop);return;}
    while(debt>=dt && active()){tick();debt-=dt;}
    draw();
    if(active())frame=requestAnimationFrame(loop);
  }
  const bindings={w:'up',a:'left',s:'down',d:'right',arrowup:'up',arrowdown:'down',
    arrowleft:'left',arrowright:'right',j:'hit',k:'kick'};
  document.addEventListener('keydown',e=>{
    if(mode==='off'||e.defaultPrevented)return;
    if(e.key==='Escape'&&!e.repeat){
      if(active())pause();else if(mode==='pause')resume();else exit();
    }else if(e.key==='Enter' && !e.repeat && !report.hidden && !e.target.closest('button')){
      $('retry').click();
    }else if(active()){
      const key=bindings[e.key.toLowerCase()];
      if(key){if(!e.repeat)press(key);e.preventDefault();}
    }
  });
  document.addEventListener('keyup',e=>release(bindings[e.key.toLowerCase()]));
  function move(e){
    if(stick!==e.pointerId)return;
    const r=pad.getBoundingClientRect();
    dx=capped((e.clientX-r.left-r.width/2)/(.28*r.width),-1,1);
    dy=capped((e.clientY-r.top-r.height/2)/(.28*r.height),-1,1);
    pad.firstElementChild.style.transform='translate('+dx*32+'px,'+dy*32+'px)';
  }
  pad.onpointerdown=e=>{if(stick==null){stick=e.pointerId;pad.setPointerCapture(stick);move(e);}};
  pad.onpointermove=move;
  pad.onlostpointercapture=e=>{if(stick===e.pointerId){stick=null;dx=dy=0;pad.firstElementChild.style.transform='';}};
  for(const name of ['hit','kick']){
    const el=$(name);
    el.onpointerdown=e=>{
      if(!active())return;
      el.setPointerCapture(e.pointerId);press(name);
    };
    el.onlostpointercapture=el.onpointercancel=el.onpointerup=()=>release(name);
    el.onclick=e=>{if(!e.detail){press(name);release(name);}};
  }
  $('pause').onclick=pause;
  window.addEventListener('blur',pause);
  window.addEventListener("resize",()=>{if(innerHeight>innerWidth*1.02)pause();});
  document.addEventListener('visibilitychange',()=>{if(document.hidden)pause();});
  $('exit').onclick=()=>exit();
  $('change').onclick=()=>exit(true);
  $('retry').onclick=()=>{
    wakeAudio();
    if(mode==='error'){mode='off';open(hero);return;}
    if(mode==='result')reset();
    resume();
  };
  $('share').onclick=async()=>{
    const text='Hice '+score+' puntos con '+hero.nom+' en Santa Lucía. ¿Me ganas? 18Z · Neuralia';
    const url=location.origin+location.pathname;
    try{
      if(navigator.share)await navigator.share({text,url});
      else{await navigator.clipboard.writeText(text+' '+url);$('share').textContent='COPIADO';}
    }catch(e){if(e.name!=='AbortError') $('share').textContent='INTENTA DE NUEVO';}
  };
  if($('title').classList.contains('ready')) $('cta').disabled=false;
  return {open,prepare,get state(){return {mode,wave,kills,score,hero:hero?.id,attack:p?.kind,charge:held,cooldown:p?.magic,hp:p?.hp,x:p?.x,y:p?.y};}};
})();
