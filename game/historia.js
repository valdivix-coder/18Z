// 18Z · LA VÍSPERA: todo lo que se LEE en la etapa 1 (noticieros, televisor, portadas, papel y decisión).
//
// Aquí viven los TEXTOS y su diagramación; `demo.js` solo decide CUÁNDO se abre cada lectura (función `leer`).
// Regla de la historia: el Parque O'Higgins se nombra UNA vez antes del papel (los fonderos, a las 13:05) y nunca
// como destino. `pruebas/test-historia.py` lo vigila: si agregas un texto que lo mencione, falla.
//
// Cada página es {id, tipo, tele, html}. `tele:true` significa «cambio de canal»: entra con estática.
// El lienzo mide 540 de alto y entre 960 y 1280 de ancho. Lo que va pegado a un borde usa left/right;
// los fondos (assets/vispera/) miden 1280 y se recortan por los lados.
const Historia=(()=>{
  const V='assets/vispera/';
  const fondo=(n,extra='')=>`<div class="h-esc ${extra}" style="background-image:url(${V}${n}.webp)"></div>`;
  // Zombi animado con los dos cuadros de paso del juego. x: desde el centro del lienzo; base: dónde pisa.
  // d: cuánto camina, t: en cuántos segundos. tipo 'o' es el del casco. ataca: usa la pose de ataque, quieto.
  const zombi=(x,base,alto,d=0,t=16,{tipo='p',traza='',ataca=false,filtro='',clase=''}={})=>{
    const e=alto/480,f=tipo==='o'?512:0,cuadro=sx=>`<i style="background-size:${1536*e}px auto;background-position:${-sx*e}px ${-(f+8)*e}px"></i>`;
    return `<div data-traza="${traza}" class="h-z ${ataca?'ataca':''} ${clase}" style="left:calc(50% + ${x}px);top:${base-alto}px;width:${(ataca?536:480)*e}px;height:${alto}px;--d:${d}px;--t:${t}s;${filtro?`filter:${filtro};`:''}"><div${(ataca?x<0:d>0)?' class="vuelta"':''}>${ataca?cuadro(1000):cuadro(0)+cuadro(512)}</div></div>`;
  };
  const cinta=(...t)=>`<div class="h-cinta"><span>${t.join(' &nbsp;•&nbsp; ')} &nbsp;•&nbsp; EMISIÓN FICTICIA DE 18Z</span></div>`;
  const hora=h=>`<div class="h-hora">${h}</div>`;
  const vivo=(t='EN VIVO')=>`<div class="h-vivo">${t}</div>`;
  const gc=(sobre,titulo,bajada)=>`<div class="h-gc">${sobre?`<span class="a">${sobre}</span>`:''}<div class="b">${titulo}</div>${bajada?`<div class="c">${bajada}</div>`:''}</div>`;
  const lineas='<div class="h-lineas"></div>';

  /* ---------- 1 · EL DÍA 17, canal por canal ---------- */
  const chat=[['Caro_dlF','mi jefe llegó verde y nadie le dijo nada',0],['elnico18','eso es caña, no más',1],['TíaRosa','mijito, tómese un caldito',2],
    ['pancho.v','me mordió mi primo jajaja',0],['Caro_dlF','ahora mi jefe quiere abrazarme',3],['elnico18','¿alguien más tiene hambre?',1],['pancho.v','jajaj grrr',0],['pancho.v','grrrhh',0]];
  const intro=()=>[
    {id:'turno',tipo:'tv',tele:true,html:`<div class="h-turno"><div class="h-video">${fondo('calle','h-sube')}${zombi(-330,404,250,190,15)}${zombi(150,408,240,-150,18,{tipo:'o',traza:'escolar'})}${vivo('EN VIVO')}${hora('08:12')}
      <div class="h-gc"><div class="b">¿CAÑA O VIRUS?</div><div class="c">Oficinistas llegan sin pulso. RR. HH. pide licencia</div></div>${lineas}</div>
      <div class="h-ficha"><i class="h-play"></i><div><b>¿Caña o virus? Lo que se sabe hasta ahora</b><small>TURNO AM · 18.418 personas viendo ahora</small></div><span>EMISIÓN FICTICIA DE 18Z</span></div>
      <div class="h-chat"><h4>CHAT EN VIVO</h4>${chat.map(([n,t,c],i)=>`<p style="--i:${i}" class="c${c}"><b>${n}</b> ${t}</p>`).join('')}</div></div>`},
    {id:'fonderos',tipo:'tv',tele:true,html:`<div class="h-t13">${fondo('ramadas','h-lento')}${zombi(-420,372,170,150,20,{tipo:'o',traza:'flaite'})}
      <div class="h-logo">T13 <em>TARDE</em></div>${vivo()}${hora('13:05')}
      ${gc('PARQUE O’HIGGINS','«Con virus o sin virus, abrimos»','Fonderos: «La carne ya está comprada»')}
      ${cinta('AUTORIDAD PIDE NO COMPARTIR EL VASO','TERREMOTO SIGUE EN TRES LUCAS','METRO OPERA NORMAL, SEGÚN METRO','SUSPENDEN LAS CLASES, NO LAS PRUEBAS')}</div>${lineas}`},
    {id:'congreso',tipo:'tv',tele:true,html:`<div class="h-mega">${fondo('congreso','h-lento')}
      <div class="h-tablero"><h4>VOTACIÓN EN SALA</h4><p><span>CATÁSTROFE</span><b>1</b></p><p><span>FERIADO</span><b>71</b></p><p><span>DURMIENDO</span><b>71</b></p><p class="r"><span>MORDIDOS</span><b>12</b></p></div>
      <div class="h-logo"><span>MEGA</span><em>NOTICIAS</em></div>${vivo('SESIÓN ESPECIAL')}${hora('18:40')}
      ${gc('NUEVE HORAS DE SESIÓN','El Congreso vota: ¿catástrofe o feriado?','La comisión pidió más plazo. La mordieron')}
      ${cinta('MINISTROS PIDEN CALMA Y UN CAFÉ','CREAN UNA MESA PARA CREAR OTRA MESA','SENADOR PIDE LA PALABRA Y UN BRAZO')}</div>${lineas}`},
    {id:'anuncio',tipo:'tv',tele:true,html:`<div class="h-24">${fondo('moneda','h-sube h-lento')}${zombi(280,388,172,-330,19,{traza:'senora'})}${zombi(440,392,164,-300,22,{tipo:'o',traza:'escolara'})}${zombi(-230,374,134,-200,24,{filtro:'brightness(.8)'})}
      <div class="h-logo">24 HORAS</div>${vivo()}${hora('20:15')}
      ${gc('ÚLTIMO MINUTO','Presidente se dirigirá al país','A las 22:30. Piden no morder hasta entonces')}
      ${cinta('CORTES DE LUZ EN SEIS COMUNAS','TRES HORAS DE COLA POR MARRAQUETAS','SI GOLPEAN LA PUERTA, MIRE SI RESPIRAN')}</div>${lineas}`},
    {id:'plaza',tipo:'tv',tele:true,html:`<div class="h-chv">${fondo('plaza','h-mano')}${zombi(-330,440,150,130,20,{traza:'flaita',filtro:'brightness(.6)'})}
      <div class="h-ataque"></div>${micro}
      <div class="h-logo">CHV <em>NOTICIAS</em></div>${vivo('EN VIVO · PLAZA BAQUEDANO')}${hora('21:03')}
      ${gc('','«¿Me escuchan en el estudio?»','Periodista pide ayuda en vivo')}
      ${cinta('PIDEN CALMA: LOS ZOMBIS NO CORREN… CASI NINGUNO','CANAL BUSCA PERIODISTA, INICIO INMEDIATO')}</div>${lineas}`},
    {id:'estudio',tipo:'tv',tele:true,html:`<div class="h-t13 noche h-falla">${fondo('estudio')}<div class="h-conductor"><i></i></div><div class="h-mesa"><b>T13</b><u></u></div>
      <div class="h-logo">T13 <em>NOCHE</em></div>${vivo()}${hora('21:50')}
      ${gc('DESDE EL ESTUDIO','Nadie sabe qué va a pasar','El conductor no pestañea hace veinte minutos')}
      ${cinta('SEÑAL INESTABLE','SEÑAL INEST','SEÑAL','SI NOS ESTÁ VIENDO, CIERRE CON LLAVE')}</div><div class="h-nieve suave"></div>${lineas}`},
    {id:'cadena',tipo:'tv',tele:true,html:`<div class="h-cadena">${fondo('moneda','h-sube')}<div class="h-espera">ENLACE PENDIENTE</div>
      <div class="h-faja">CADENA NACIONAL DE RADIO Y TELEVISIÓN</div>${hora('22:30')}
      ${gc('','Esperamos la señal','')}</div><div class="h-nieve suave"></div>${lineas}`},
    {id:'corte',tipo:'corte',tele:true,html:`<div class="h-barras"></div><div class="h-nieve"></div><div class="h-perdida">SEÑAL PERDIDA</div>
      <div class="h-fecha">17 SEP 2027 · SANTIAGO</div><div class="h-solo">La ciudad ya no contesta. Tú sigues en pie.</div>${lineas}`}
  ];
  // El podio vacío frente a La Moneda. Nadie lo nombra: solo queda el mensaje.
  function podio(){
    return `${fondo('podio','h-sube')}${zombi(-470,412,205,150,9)}${zombi(330,416,215,-60,8,{tipo:'o',traza:'borracho'})}${zombi(-262,428,232,0,0,{ataca:true,clase:'sube'})}${zombi(52,432,236,0,0,{ataca:true,tipo:'o',clase:'sube tarde'})}`;
  }
  const micro=`<svg class="h-micro" viewBox="0 0 330 310"><g stroke="#120c14" stroke-width="7" stroke-linejoin="round"><path d="M0 310 40 226 118 268 92 310Z" fill="#273a63"/><path d="M36 232q-6-34 22-50l64-18q26-4 30 14 12 6 6 22 10 10 0 24 4 16-12 22l-54 18z" fill="#d98b57"/><path d="m96 176 46 72" fill="none" stroke-width="5"/><path d="M116 238 206 92l32 20-88 150Z" fill="#23222c"/><circle cx="238" cy="74" r="42" fill="#3b3a48"/><path d="m168 118 66-32 34 58-66 34z" fill="#ff2e88"/><path d="M110 190q22-8 36 4M116 212q22-8 36 2M112 234q20-6 32 2" fill="none" stroke-width="5"/></g><text transform="translate(192 141) rotate(-27)" font-family="Barlow18" font-weight="800" font-size="30" fill="#fff">CHV</text></svg>`;

  /* ---------- 2 · EL TELEVISOR DE LA VITRINA ---------- */
  const contexto=(h,titulo,texto)=>`<div class="h-ctx" style="--c:${h.color}"><img src="assets/f-${h.id}.webp" alt=""><h4>${titulo}</h4><p>${texto}</p></div>`;
  const aparato=(dentro,rotulo)=>`<div class="h-fondo-mesa"></div><div class="h-tv"><div class="h-pantalla">${dentro}${lineas}</div><b>${rotulo}</b><i></i></div>`;
  const tele=h=>[
    {id:'repite',tipo:'tele',tele:true,html:aparato(`<div class="h-cadena mini h-falla">${podio()}<div class="h-faja">CADENA NACIONAL · 22:31</div>${gc('','Todo va a estar bien','')}</div><div class="h-nieve suave"></div>`,'BCD · 48 CUOTAS')+contexto(h,'TELEVISOR · 1 DE 3','¿Y el presidente? Dejaron el micrófono prendido.')},
    {id:'uno',tipo:'tele',tele:true,html:aparato(`<div class="h-turno mini"><div class="h-video">${fondo('estudio')}<div class="h-silla"></div>${vivo('EN VIVO')}<div class="h-gc"><div class="b">VOLVEMOS EN CINCO MINUTOS</div></div></div>
      <div class="h-chat"><h4>TURNO NOCHE</h4><p><b>1 persona viendo ahora</b></p><p class="c0"><b>pancho.v</b> grrhh</p><p class="c1"><b>elnico18</b> grrrr</p><p class="c2"><b>TíaRosa</b> cerebrito, mijito</p></div></div>`,'BCD · 48 CUOTAS')+contexto(h,'TELEVISOR · 2 DE 3','Un espectador. Soy yo. ¿Quién está escribiendo?')},
    {id:'ajuste',tipo:'tele',tele:true,html:aparato('<div class="h-barras alta"></div><div class="h-nieve"></div><div class="h-perdida chica">SIN SEÑAL</div>','BCD · LLÉVELO SIN PIE')+contexto(h,'TELEVISOR · 3 DE 3','Debajo de la estática suenan tres notas. Se repiten. Eso no lo hace una máquina.')}
  ];

  /* ---------- 3 · LAS SIETE PORTADAS ---------- */
  const F='17 DE SEPTIEMBRE DE 2027',E='EDICIÓN FICTICIA DE 18Z';
  const foto=(n,pos,tam,clase='')=>`<div class="h-foto ${clase}" style="background-image:url(assets/${n}.webp);background-position:${pos};background-size:${tam}"></div>`;
  const DIARIOS={
    mercurio:`<header><span>SANTIAGO DE CHILE, VIERNES ${F}</span><span>${E}</span></header><h1>El Mercurio</h1><nav><span>CUERPO A</span><span>El tiempo: humo parcial, 12° / 24°</span><span>$1.200 · Con brazo, $800</span></nav>
      <div class="g"><section><h2>Zombis: el Gobierno pide paciencia</h2><h3>Ministros piden un plazo para fijar otro plazo</h3>
      <div class="dos"><p>El comité se reunió de madrugada y nadie quiso firmar primero. Al cierre de esta edición, tres asesores habían mordido a un cuarto.</p><p>La oposición exigió una comisión investigadora. <b>La comisión fue mordida.</b> Su informe se espera para marzo.</p></div></section>
      <aside>${foto('alameda-centro','-150px -4px','620px auto','gris')}<small>La Moneda, ayer. Las piletas siguen funcionando.</small><h4>Congreso: ¿catástrofe o feriado?</h4><p>Votan mañana si votan hoy</p></aside></div>`,
    tercera:`<header><h1>LA TERCERA</h1><span>Viernes 17 de septiembre de 2027<br>${E}</span></header>
      <div class="hero">${foto('alameda-oriente','0 -372px','836px auto')}<h2>Chile resiste. El Gobierno evalúa evaluarlo</h2></div>
      <div class="g"><section><b>9</b><p>horas de debate en el Congreso</p></section><section><b>3</b><p>comités de crisis, todos en crisis</p></section><section><b>0</b><p>decisiones tomadas</p></section><section><b>1</b><p>ministro que dio una idea. Era zombi</p></section></div>
      <footer><b>Vecinos se organizan</b> Con ollas, turnos y un grupo de WhatsApp que ya se peleó. <i>Pág. 6</i></footer>`,
    cuarta:`<header><h1>La Cuarta</h1><span>VIERNES 17 · SEP 2027<br>${E}</span></header>
      <h2>¡Se levantó el finao y pidió otra <em>empaná!</em></h2>
      <div class="g"><div class="caja"><div class="muerto"></div><b>¡Y CON PEBRE!</b></div><section><h3>El muerto cerró el velorio con cueca</h3><p>«Lo echábamos de menos, pero no tanto», contó la viuda. Los deudos arrancaron por el patio. El finao se comió la de pino y siguió con el primo.</p><h4>ADEMÁS · Sube la olla: ahora sirve para cocinar y para pegarles</h4></section></div>`,
    segunda:`<header><h1>La Segunda</h1><span>VIERNES 17 DE SEPTIEMBRE<br>${E}</span></header>
      <h3>ÚLTIMA HORA</h3><h2>La Alameda avanza a paso de muerto</h2>${foto('alameda-centro','0 -362px','800px auto')}
      <div class="g"><p><b>Transporte.</b> La micro pasa llena, pero nadie baja. Ni respira.</p><p><b>Economía.</b> Dólar sube, pulso baja. Expertos culpan a los dos.</p><p><b>Política.</b> Subsecretario renuncia por razones familiares: se los comió.</p></div>`,
    siglo:`<header><h1>EL SIGLO</h1><span>${F} · ${E}</span></header><div class="puno"></div>
      <h2>¡Los zombis unidos jamás serán vencidos!</h2>
      <div class="g"><section><h3>El pliego de los no muertos</h3><ul><li>Jornada de 40 horas, arrastrando un solo pie</li><li>Fuero desde la primera mordida</li><li>Cerebro digno para todos y todas</li></ul></section><section><h3>Patronal responde</h3><p>«Si no respiran, no hacen horas extras.» El gremio llamó a marchar. Llevan tres días marchando y no hay cómo pararlos.</p></section></div>`,
    planb:`<header><h1>PLAN B</h1><span>LA REVISTA PARA CUANDO FALLA EL A<br>SEPTIEMBRE 2027 · ${E}</span></header>
      <div class="g"><section><h2>¿Zombis en la micro? Cede el asiento</h2><h3>Guía para llegar vivo a la casa</h3></section><ol><li><b>No toques el timbre.</b> El ruido los atrae. Al chofer también.</li><li><b>Que se siente él.</b> Un zombi sentado muerde menos.</li><li><b>Usa la mochila adelante.</b> Por fin sirve de algo.</li><li><b>Bájate por atrás.</b> Hoy nadie te va a retar.</li></ol></div>
      <footer>TEST: ¿Tu grupo del colegio sobrevive o se queda en «vamos viendo»?</footer>`,
    yahora:`<header><h1>¿Y ahora?</h1><span>AMOR, SALUD Y MORDIDAS · N.º 17<br>${E}</span></header>
      <h2>¿Es zombi o solo te dejó en visto?</h2>
      <div class="g"><section><h3>MARCA LO QUE TE SUENE</h3><ul><li class="x">Responde con un solo «grr»</li><li class="x">Llega a cualquier hora y con hambre</li><li>Te mira y no parpadea</li><li class="x">Dice que «no está en su mejor momento»</li></ul></section><section class="res"><p><b>1 a 2:</b> es él, no más.</p><p><b>3:</b> tómale el pulso.</p><p><b>4:</b> corre. Si te sigue, por fin le importas.</p></section></div>`
  };
  const comentarios=[
    'Paciencia tengo. Lo que me falta es pulso.',
    'Llevan tres reuniones para decidir si se juntan.',
    '¡Y yo que le guardé una de queso!',
    'La micro frenó. Los pasajeros siguieron de largo.',
    'Por lo menos ahora marchan todos al mismo ritmo.',
    'Voy a probar suerte en el Metro.',
    'Lo del visto le pasaba antes de la mordida.'
  ];
  const kiosco=(portadas,h)=>portadas.map((p,i)=>({id:p.id,tipo:'diario',html:
    `<div class="h-puesto"></div><article class="h-diario ${p.id}" aria-label="${p.cab}">${DIARIOS[p.id]}</article>
    <div class="h-pinzas"></div>`+contexto(h||{color:'#beff38',id:'pedrito'},'PORTADA '+(i+1)+' DE '+portadas.length,comentarios[i])}));

  /* ---------- 4 · EL PAPEL Y LA DECISIÓN ---------- */
  // Manos provisionales por personaje: piel, manga y puño. El ilustrador las reemplaza (arte/ENCARGO-2.md).
  const MANOS={
    pedrito:['#d99a70','#24222c','#24222c'],lamon:['#eab087','','',1],eltono:['#e7a672','#2350a8','#ffffff'],tatan:['#dfa274','#25232b','#a9d3ff'],
    lamami:['#efb48c','#253a86','#253a86'],elboris:['#dc9f75','#8fcdf6','#a9dcfb'],tiaevelyn:['#ecb088','#a6e02a','#a6e02a'],falzate:['#c98a5a','','']
  };
  const papel=h=>{
    const [piel,manga,puno,tinta]=MANOS[h.id]||MANOS.eltono,mano=e=>`<g transform="${e}">
      <path d="M60 560 150 396q26-40 72-46l78 30v180Z" fill="${piel}"/></g>`,
      dedos=e=>`<g transform="${e}"><path d="M150 396q22-66 88-84 58-20 88-10 20 10 8 28-24 14-54 20-12 34-42 52l-66 28Z" fill="${piel}"/><path d="M302 303q24-3 27 9t-20 16q-14 0-14-10t7-15z" fill="#fff6" stroke-width="4"/><path d="M212 340q16-14 34-16" fill="none" stroke-width="4"/>
      ${manga?`<path d="M20 560 116 404 226 462 170 560Z" fill="${puno}"/><path d="M-20 560 90 424l108 56-48 80Z" fill="${manga}"/>`:`<path d="M20 560 116 404 226 462 170 560Z" fill="${piel}" stroke="none"/><path d="M20 560 116 404M170 560l56-98" fill="none"/>`}
      ${tinta?'<g stroke="none" opacity=".85"><circle cx="120" cy="468" r="17" fill="#a5273a"/><circle cx="120" cy="468" r="7" fill="#e8c35a"/><path d="M96 494q22 8 40-4-4 22-22 22t-18-18zM146 450q18-12 28 2-12 12-28-2z" fill="#2c5c4a"/></g>':''}</g>`;
    const ESP='translate(960 0) scale(-1 1)';
    return [
      {id:'papel',tipo:'papel',html:`<div class="h-metro borroso"></div><svg class="h-papel" viewBox="0 0 960 540" role="img" aria-label="Papel escrito con sangre: Si alguien puede leer esto, vayan al Parque O’Higgins…"><defs>
        <filter id="hRu" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="3" seed="4"/><feDisplacementMap in="SourceGraphic" scale="7"/></filter>
        <filter id="hTi"><feTurbulence type="fractalNoise" baseFrequency=".09" numOctaves="2" seed="9"/><feDisplacementMap in="SourceGraphic" scale="5"/></filter>
        <linearGradient id="hPa" x1="0" x2="1" y2="1"><stop stop-color="#f4e9cd"/><stop offset=".55" stop-color="#e5d4ad"/><stop offset="1" stop-color="#cdb684"/></linearGradient></defs>
        <g stroke="#140c12" stroke-width="7" stroke-linejoin="round">${mano('')}${mano(ESP)}</g>
        <g transform="rotate(-2 480 210)"><path d="M232 22 470 14 734 26 742 214 730 388 480 398 226 386 220 200Z" fill="url(#hPa)" stroke="#3a2a1a" stroke-width="3" filter="url(#hRu)"/><path d="M478 18V394M224 204 740 210" stroke="#9c845380" stroke-width="3"/><path d="M481 18V394M224 207 740 213" stroke="#fff6" stroke-width="2"/>
        <path d="M226 196L736 209M472 23L482 390" stroke="#715632" opacity=".19" stroke-width="3"/>
        <path d="M226 199L736 212M475 23L485 390" stroke="#fff" opacity=".39" stroke-width="2"/>
        <g transform="translate(514 337) rotate(-8)" fill="#523e36" opacity=".65"><rect x="-8" y="-19" width="116" height="28" fill="none" stroke="currentColor" stroke-width="2"/><text font-family="Bungee" font-size="15">17 SEP 2027</text></g>
        <g fill="#8f0d17" filter="url(#hTi)"><g font-family="Sangre18" font-size="58"><text x="262" y="96">Si alguien puede leer</text><text x="272" y="162">esto, vayan al</text></g><text x="256" y="262" font-family="Sangre18" font-size="78" letter-spacing="1">Parque O’Higgins…</text>
        <path d="M394 264q3 34 0 56-4 9-8 0-1-26 2-56zM566 262q2 20 0 34-3 7-6 0z"/><circle cx="664" cy="142" r="21"/><circle cx="694" cy="172" r="8"/><circle cx="634" cy="160" r="5"/><circle cx="290" cy="336" r="9"/><circle cx="312" cy="350" r="4"/></g>
        <g fill="none" stroke="#8f0d17" stroke-width="3.5" opacity=".62"><path d="M640 336q10-26 30-22t22 30M648 346q8-22 22-20t16 26M656 352q6-15 14-14t10 18M634 324q12-30 40-26t28 38"/></g></g>
        <g stroke="#140c12" stroke-width="7" stroke-linejoin="round" stroke-linecap="round">${dedos('')}${dedos(ESP)}</g></svg>`
        +contexto(h,'UN PAPEL EN EL BOLSILLO','Al parecer el carabinero lo escribió con sus últimas fuerzas, antes de convertirse en zombi.')},
      {id:'decision',tipo:'decision',html:`<div class="h-metro"></div><div class="h-halo" style="--c:${h.color}"></div><img class="h-retrato" src="assets/p-${h.id}.webp" alt="${h.nom}">
        <div class="h-dice"><p>«Si queda alguien, está en el Parque O’Higgins.»</p><small>Por la calle no se llega. Pero el Metro todavía tiene luz.</small><div>NUEVO OBJETIVO<b>BAJA AL METRO</b></div></div>`}
    ];
  };

  /* ---------- EL LECTOR: una página a la vez, un toque por página ---------- */
  let caja=null,estado=null;
  const quieto=()=>matchMedia('(prefers-reduced-motion:reduce)').matches;
  function abrir(el,paginas,{alVer,alFin,saltable=true}={}){
    caja=el;estado={paginas,i:-1,alVer,alFin,desde:0};
    caja.querySelector('#lecSalta').hidden=!saltable;
    caja.classList.toggle('quieto',quieto());
    caja.hidden=false;pasa(0);
  }
  function pasa(i){
    const p=estado.paginas[i];
    estado.i=i;estado.desde=performance.now();
    const hoja=caja.querySelector('#lecHoja');
    hoja.className='h-pag '+p.tipo;hoja.dataset.id=p.id;hoja.innerHTML=p.html;
    // Conserva los dos pasos originales hasta que la hoja de visita esté disponible.
    for(const z of hoja.querySelectorAll('.h-z[data-traza]:not([data-traza=""])')){
      const datos=Zombis.DATOS[z.dataset.traza];
      if(!datos||Zombis.LISTA[z.dataset.traza].solo)continue;
      const img=new Image();
      img.onload=()=>{
        if(!hoja.contains(z))return;
        const alto=parseFloat(z.style.height),k=alto/Math.max(datos.r[0][3],datos.r[1][3]);
        z.style.width=384*k+'px';
        z.querySelectorAll('i').forEach((paso,i)=>{
          const [,y,,h]=datos.r[i];
          paso.style.backgroundImage='url('+img.src+')';
          paso.style.backgroundSize=img.naturalWidth*k+'px auto';
          paso.style.backgroundPosition=(-384*i*k)+'px '+(alto-(y+h)*k)+'px';
        });
      };
      img.src='assets/'+datos.hoja+'.webp';
    }
    caja.classList.remove('cambia');
    if(p.tele){void caja.offsetWidth;caja.classList.add('cambia');}       // la estática vuelve a empezar en cada canal
    caja.querySelector('#lecSigue').textContent=i<estado.paginas.length-1?'TOCA PARA SEGUIR  ▸':p.tipo==='decision'?'¡VAMOS!  ▸':'A LA CALLE  ▸';
    estado.alVer?.(p,i);
  }
  // Un toque avanza UNA página: lo que llegue antes de 350 ms es el mismo dedo y no cuenta.
  function avanzar(){
    if(!estado||performance.now()-estado.desde<350)return false;
    if(estado.i<estado.paginas.length-1)pasa(estado.i+1);else termina(false);
    return true;
  }
  function saltar(){if(estado&&!caja.querySelector('#lecSalta').hidden)termina(true);}
  function termina(saltado){const f=estado.alFin;cerrar();f?.(saltado);}
  function cerrar(){if(!caja)return;estado=null;caja.hidden=true;caja.classList.remove('cambia');caja.querySelector('#lecHoja').innerHTML='';}
  // Adelanta los fondos mientras carga la pelea: así ningún canal aparece en negro.
  function precarga(){for(const n of ['calle','ramadas','congreso','moneda','plaza','estudio','podio']){const i=new Image();i.src=V+n+'.webp';}document.fonts?.load?.('800 20px Barlow18').catch(()=>{});}
  return {intro,tele,kiosco,papel,abrir,avanzar,saltar,cerrar,precarga,get abierta(){return !!estado;},get pagina(){return estado?estado.paginas[estado.i].id:null;},get indice(){return estado?estado.i:-1;}};
})();
