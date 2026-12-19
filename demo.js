/* 18Z · primera arena. Las posiciones están en unidades de un escenario de 960 × 540. */
window.Arena = (() => {
  const panel = $('arena'), ctx = $('fight').getContext('2d');
  const pad = $('pad'), report = $('report');
  const keys = new Set();
  const files = ['cerro-01','pedro-01','zombi-01','f-pedrito'];
  const art = [];
  let mode='off', p, foes, cards, bursts, score, kills, wave, next,
      now, last, debt, freeze, stick, dx=0, dy=0, frame, serial=0, cooldownText;
  const dt = 1/60;
  const capped = (x,a,b)=>Math.max(a,Math.min(b,x));
  const close = (a,b)=>Math.abs(a.y-b.y)<33;
  const active = ()=>mode==='fight';
  const clamp = actor=>{
    actor.x=capped(actor.x,50,910);
    actor.y=capped(actor.y,381,467);
  };
  function load(i){
    if(art[i]?.naturalWidth) return Promise.resolve();
    return new Promise((resolve,reject)=>{
      const img=art[i]=new Image();
      img.onload=resolve; img.onerror=reject;
      img.src='assets/'+files[i]+'.webp';
    });
  }
  function sound(type){
    if(!A.live() || !A.on) return;
    const ac=A.ctx, t=ac.currentTime;
    const [from,to,level,length]={
      punch:[180,52,.36,.14], hurt:[116,35,.32,.26],
      tarot:[490,1240,.13,.27], swing:[290,130,.09,.09]
    }[type];
    const o=ac.createOscillator(), g=ac.createGain();
    o.type='triangle';
    o.frequency.setValueAtTime(from,t);
    o.frequency.exponentialRampToValueAtTime(to,t+length);
    g.gain.setValueAtTime(.001,t);
    g.gain.linearRampToValueAtTime(level,t+.008);
    g.gain.exponentialRampToValueAtTime(.0001,t+length);
    o.connect(g); g.connect(A.master);
    o.start(t); o.stop(t+length);
    if(type==='punch'||type==='hurt') A.step(type==='hurt'?4:1);
  }
  function clearInput(){
    keys.clear(); dx=dy=0; stick=null; pad.firstElementChild.style.transform='';
  }
  function message(name,body,action,canShare=false){
    clearInput(); report.hidden=false;
    $('result').textContent=name; $('stats').textContent=body;
    $('pause').disabled=true;
    $('retry').textContent=action||''; $('retry').hidden=!action;
    $('share').hidden=!canShare || !(navigator.share || navigator.clipboard);
    $('share').textContent='COMPARTIR RETO';
  }
  async function open(){
    if(mode!=='off') return;
    const run=++serial;
    mode='loading'; clearClock(); titleOn(false); FX.off(); vid.pause();
    $('studio').hidden=true; stage.classList.add('fighting');
    panel.hidden=false; A.coin();
    message('SANTA LUCÍA','Preparando la pelea…');
    try{await Promise.all(files.map((_,i)=>load(i)));}
    catch(e){
      if(run===serial){mode='error';message('SIN CONEXIÓN','Faltan recursos de la arena.','REINTENTAR');}
      return;
    }
    if(run!==serial) return;
    panel.style.setProperty('--scene','url('+art[0].src+')');
    $('fight').style.backgroundImage='linear-gradient(#12072b22,#14092633),url('+art[0].src+')';
    reset();
  }
  function reset(){
    cancelAnimationFrame(frame); clearInput();
    p={x:306,y:421,face:1,hp:100,cool:0,magic:0,hurt:0,attack:0,combo:0,inv:0,stride:0};
    foes=[]; cards=[]; bursts=[]; score=kills=wave=now=next=freeze=debt=0;
    mode='ready'; spawn(); draw();
    message('CERRO SANTA LUCÍA','PEDRITO   ·   RESISTE 3 OLEADAS\nMueve la palanca o usa WASD y flechas.\nJ  Golpe     /     K  Cartas del tarot     /     Esc  Pausa','PELEAR');
  }
  function resume(){
    $('pause').disabled=false; report.hidden=true; clearInput(); mode='fight'; last=performance.now();
    cancelAnimationFrame(frame); frame=requestAnimationFrame(loop);
  }
  function exit(){
    ++serial; cancelAnimationFrame(frame); clearInput(); mode='off';
    panel.hidden=true; stage.classList.remove('fighting'); $('studio').hidden=false;
    titleOn(true); FX.on(); $('replayBtn').style.display='';
    document.activeElement?.blur();
  }
  function pause(){
    if(!active()) return;
    cancelAnimationFrame(frame); mode='pause';
    message('PAUSA','OLEADA '+wave+' / 3     ·     '+score+' PTS','SEGUIR');
  }
  function spawn(){
    wave++; next=0;
    for(let i=0;i<wave+1;i++){
      const side=(i%2?-1:1)*(p.x>480?-1:1);
      const heavy=wave>1 && i%2;
      foes.push({x:side===1?888+i*55:65-i*65,y:396+(i*31)%65,face:-side,
        heavy,hp:heavy?60:36,cool:.6+i*.3,wind:0,hurt:0,stride:0,attack:0});
    }
  }
  function impact(x,y,color){
    bursts.push({x,y,color,life:.16});
    freeze=.05;
  }
  function damage(e,n,dir){
    if(e.hp<=0) return;
    e.hp-=n; e.hurt=.26; e.wind=e.attack=0; e.cool=.52;
    e.x=capped(e.x+dir*(e.heavy?15:26),36,924);
    impact(e.x-dir*18,e.y-104,n===26?'#f775ff':'#ffb323');
    score+=25;
    if(e.hp<=0){kills++;score+=e.heavy?200:100;}
    sound('punch');
  }
  function attack(magic){
    if(!active()||p.cool>0||p.hurt>0||(magic&&p.magic>0)) return;
    const target=foes.filter(e=>e.hp>0 && close(p,e)).sort((a,b)=>Math.abs(p.x-a.x)-Math.abs(p.x-b.x))[0];
    if(target && Math.abs(target.x-p.x)<(magic?960:124) && Math.abs(dx)<.15 && !keys.has('left') && !keys.has('right')) p.face=Math.sign(target.x-p.x)||p.face;
    p.casting=magic; p.attack=.18;
    if(magic){
      p.cool=.38; p.magic=2.4;
      cards.push({x:p.x+p.face*47,y:p.y,dir:p.face,seen:new Set()});
      sound('tarot');
    }else{
      p.combo=now-p.previous<.7?(p.combo+1)%3:0;
      p.previous=now; p.cool=p.combo===2?.46:.28;
      sound('swing');
      for(const e of foes){
        const d=(e.x-p.x)*p.face;
        if(d>=-15 && d<=121 && close(p,e)) damage(e,p.combo===2?32:18,p.face);
      }
    }
  }
  function tick(){
    if(freeze>0){freeze-=dt;return;}
    now+=dt;
    for(const key of ['cool','attack','hurt','magic','inv']) p[key]=Math.max(0,p[key]-dt);
    let x=dx+Number(keys.has('right'))-Number(keys.has('left'));
    let y=dy+Number(keys.has('down'))-Number(keys.has('up'));
    const norm=Math.max(1,Math.hypot(x,y));
    p.moving=!p.hurt && !p.attack && Math.hypot(x,y)>.12;
    if(p.moving){
      p.x+=x/norm*218*dt; p.y+=y/norm*133*dt;
      if(Math.abs(x)>.15) p.face=Math.sign(x);
      p.stride+=dt; clamp(p);
    }
    if(keys.has('magic')) attack(true);
    if(keys.has('hit')) attack(false);
    for(const card of cards){
      card.x+=card.dir*445*dt;
      for(const e of foes){
        if(!card.seen.has(e) && Math.abs(e.x-card.x)<42 && close(e,card)){
          damage(e,26,card.dir);card.seen.add(e);
        }
      }
    }
    cards=cards.filter(c=>c.x>-30 && c.x<990);
    foes=foes.filter(e=>e.hp>0);
    for(const e of foes){
      e.hurt=Math.max(0,e.hurt-dt);e.cool-=dt;e.attack=Math.max(0,e.attack-dt);
      if(e.hurt||e.attack) continue;
      const gap=p.x-e.x;
      if(e.wind>0){
        e.wind=Math.max(0,e.wind-dt);
        if(!e.wind){
          e.attack=.18; e.cool=1.1;
          if(!p.inv && gap*e.face>=-10 && Math.abs(gap)<106 && close(e,p)){
            p.hp=Math.max(0,p.hp-(e.heavy?16:10));p.inv=.86;p.hurt=.23;p.attack=0;
            p.x+=e.face*18;clamp(p);sound('hurt');impact(p.x,p.y-95,'#ff294f');
          }
        }
      }else{
        e.face=Math.sign(gap)||e.face;
        if(Math.abs(gap)>78 || !close(p,e)){
          if(Math.abs(gap)>78) e.x+=e.face*(e.heavy?44:54+wave*9)*dt;
          e.y+=capped(p.y-e.y,-39*dt,39*dt);e.stride+=dt;
        }else if(e.cool<=0 && !foes.some(o=>o.wind>0)) e.wind=e.heavy?.68:.46;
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
      if(win) A.coin();else A.deny();
      message(win?'¡SANTA LUCÍA RESISTE!':'TE ATRAPARON',kills+' ZOMBIES   ·   '+score+' PTS   ·   '+Math.ceil(now)+' S','OTRA VEZ',true);
    }else if(!foes.length){
      if(!next){next=now+1.3;p.hp=Math.min(100,p.hp+14);}
      if(now>=next)spawn();
    }
  }
  // Regiones de los dos atlas. Anclar los pies y respetar la altura de cada pose.
  const heroRects=[[22,18,443,470],[546,21,432,465],[1079,18,373,470],
    [10,531,484,484],[521,526,499,489],[1064,529,391,478]];
  const enemyRects=[[45,17,403,454],[556,22,328,450],[971,14,560,457],
    [38,526,414,475],[549,528,322,472],[970,525,563,476]];
  function text(str,x,y,size,color='#fff',align='left'){
    ctx.textAlign=align;ctx.font=size+'px Bungee, sans-serif';
    ctx.lineJoin='round';ctx.lineWidth=4;ctx.strokeStyle='#120e23';
    ctx.strokeText(str,x,y);ctx.fillStyle=color;ctx.fillText(str,x,y);
  }
  function sprite(a){
    const hero=a===p;
    const walk=Math.floor(a.stride*7)%4;
    const idx=hero?(p.hurt?5:p.attack?p.casting?4:3:p.moving?[1,2,0,2][walk]:0)
      :(a.heavy?3:0)+(a.attack?2:walk%2);
    const box=(hero?heroRects:enemyRects)[idx];
    const h=hero?177:a.heavy?169:162;
    const w=box[2]*h/box[3];
    ctx.save();ctx.translate(Math.round(a.x),Math.round(a.y));
    ctx.fillStyle='#120c1eb0';ctx.beginPath();ctx.ellipse(0,-3,60,8,0,0,Math.PI*2);ctx.fill();
    if(a.wind)text('!',0,-h-3,28,'#ffda44','center');
    ctx.scale(hero?a.face:-a.face,1);
    if(a.hurt)ctx.rotate((hero?-1:1)*.12);
    if(hero && p.inv>0 && Math.floor(now*14)%2) ctx.globalAlpha=.64;
    if(!hero&&a.wind)ctx.translate(7,0);
    const adjust=hero && a.attack?14:!hero && a.attack?-19:0;
    ctx.drawImage(hero?art[1]:art[2],...box,-w/2+adjust,-h+4,w,h);
    ctx.restore();
  }
  function draw(){
    ctx.setTransform(4/3,0,0,4/3,0,0);
    ctx.clearRect(0,0,960,540);
    for(const actor of [...foes,p].sort((a,b)=>a.y-b.y)) sprite(actor);
    for(const c of cards)for(let j=-1;j<=1;j++){
      ctx.save();ctx.translate(c.x-Math.abs(j)*c.dir*17,c.y-99+j*21);
      ctx.rotate(j*.55+now*5);
      ctx.fillStyle='#cc52ff';ctx.fillRect(-12,-16,24,32);
      ctx.fillStyle='#ffd865';ctx.fillRect(-10,-14,20,28);
      ctx.fillStyle='#471279';ctx.fillRect(-8,-12,16,24);
      ctx.fillStyle='#ffdc5f';ctx.fillRect(-4,-4,8,8);
      ctx.restore();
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
    ctx.fillStyle='#120d20da';ctx.fillRect(14,12,244,65);
    ctx.drawImage(art[3],64,0,200,200,17,14,60,60);
    text('PEDRITO',80,36,18);
    ctx.fillStyle='#601226';ctx.fillRect(81,44,165,13);
    ctx.fillStyle=p.hp>25?'#ffe05d':'#ff5945';ctx.fillRect(81,44,p.hp*1.65,13);
    text(String(score).padStart(6,'0')+' PTS',80,72,12);
    text('OLEADA '+wave+'/3',768,40,19,'#ffe679','right');
    if(next)text('¡SIGUE!',480,168,27,'#d4ff56','center');
    const label=p.magic?String(Math.ceil(p.magic))+' s':'TAROT';
    if(label!==cooldownText){
      $('magic').textContent=cooldownText=label;
      $('magic').classList.toggle('cool',!!p.magic);
    }
  }
  function loop(time){
    if(!active())return;
    debt+=Math.min(.1,(time-last)/1000);last=time;
    while(debt>=dt && active()){tick();debt-=dt;}
    draw();
    if(active())frame=requestAnimationFrame(loop);
  }
  const bindings={w:'up',a:'left',s:'down',d:'right',arrowup:'up',arrowdown:'down',
    arrowleft:'left',arrowright:'right',j:'hit',k:'magic'};
  document.addEventListener('keydown',e=>{
    if(mode==='off')return;
    if(e.key==='Escape'&&!e.repeat){
      if(active())pause();else if(mode==='pause')resume();else exit();
    }else if(e.key==='Enter' && !e.repeat && !report.hidden && !e.target.closest('button')){
      $('retry').click();
    }else if(active()){
      const key=bindings[e.key.toLowerCase()];
      if(key){keys.add(key);e.preventDefault();}
    }
  });
  document.addEventListener('keyup',e=>keys.delete(bindings[e.key.toLowerCase()]));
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
  for(const name of ['hit','magic']){
    const el=$(name);
    el.onpointerdown=e=>{
      el.setPointerCapture(e.pointerId);keys.add(name);attack(name==='magic');
    };
    el.onlostpointercapture=()=>keys.delete(name);
    el.onclick=e=>{if(!e.detail)attack(name==='magic');};
  }
  $('pause').onclick=pause;
  window.addEventListener('blur',pause);
  document.addEventListener('visibilitychange',()=>{if(document.hidden)pause();});
  $('exit').onclick=exit;
  $('retry').onclick=()=>{
    wakeAudio();
    if(mode==='error'){mode='off';open();return;}
    if(mode==='result')reset();
    resume();
  };
  $('share').onclick=async()=>{
    const text='Hice '+score+' puntos con Pedrito en Santa Lucía. ¿Me ganas? 18Z · Neuralia';
    const url=location.origin+location.pathname;
    try{
      if(navigator.share)await navigator.share({text,url});
      else{await navigator.clipboard.writeText(text+' '+url);$('share').textContent='COPIADO';}
    }catch(e){if(e.name!=='AbortError') $('share').textContent='INTENTA DE NUEVO';}
  };
  if($('title').classList.contains('ready')) $('cta').disabled=false;
  return {open,get state(){return {mode,wave,kills,score,hp:p?.hp,x:p?.x,y:p?.y};}};
})();
