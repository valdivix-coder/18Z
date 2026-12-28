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
  const zombi=(x,base,alto,d=0,t=16,{tipo='p',traza='',ataca=false,filtro='',clase='',lleva=''}={})=>{
    const e=alto/480,f=tipo==='o'?512:0,cuadro=sx=>`<i style="background-size:${1536*e}px auto;background-position:${-sx*e}px ${-(f+8)*e}px"></i>`;
    return `<div data-traza="${traza}" class="h-z ${ataca?'ataca':''} ${clase}" style="left:calc(50% + ${x}px);top:${base-alto}px;width:${(ataca?536:480)*e}px;height:${alto}px;--d:${d}px;--t:${t}s;${filtro?`filter:${filtro};`:''}"><div${(ataca?x<0:d>0)?' class="vuelta"':''}>${ataca?cuadro(1000):cuadro(0)+cuadro(512)}${lleva}</div></div>`;
  };
  const cinta=(...t)=>`<div class="h-cinta"><span>${t.join(' &nbsp;•&nbsp; ')} &nbsp;•&nbsp; EMISIÓN FICTICIA DE 18Z</span></div>`;
  const hora=h=>`<div class="h-hora">${h}</div>`;
  const vivo=(t='EN VIVO')=>`<div class="h-vivo">${t}</div>`;
  const gc=(sobre,titulo,bajada)=>`<div class="h-gc">${sobre?`<span class="a">${sobre}</span>`:''}<div class="b">${titulo}</div>${bajada?`<div class="c">${bajada}</div>`:''}</div>`;
  const lineas='<div class="h-lineas"></div>';

  /* La ventana de quien juega. Es UNA sola para noticieros, televisor y portadas: abajo, con los botones adentro, y entra
     despues de la imagen para que primero se mire y despues se comente. Dos lineas como maximo (86 letras). */
  const NADIE={id:'pedrito',color:'#beff38',nom:''};
  const comenta=(h=NADIE,texto,rotulo='')=>`<div class="h-ctx fija" style="--c:${h.color}"><img src="assets/${h.nuevo?'nuevo-'+h.nuevo:'f-'+h.id}.webp" alt=""><h4>${[(h.nom||'').toUpperCase(),rotulo].filter(Boolean).join(' · ')||'YO'}</h4><p>${texto}</p></div>`;
  // Una figura recortada de las hojas del juego: `r` es el recuadro del dibujo, `alto` lo que mide en la pagina.
  const OFICINISTA={hoja:'zombi-01',ancho:1536,r:[[45,17,403,454],[556,22,328,450],[971,14,560,457]]},OBRERO={hoja:'zombi-01',ancho:1536,r:[[38,526,414,475],[549,528,322,472],[970,525,563,476]]};
  const figura=(de,i,alto,estilo='',clase='')=>{
    const d=typeof de==='string'?{...Zombis.DATOS[de],ancho:1152}:de,[x,y,w,h]=d.r[i],k=alto/h;
    return `<i class="h-fig ${clase}" style="width:${(w*k).toFixed(1)}px;height:${alto}px;background-image:url(assets/${d.hoja}.webp);background-size:${(d.ancho*k).toFixed(1)}px auto;background-position:${(-x*k).toFixed(1)}px ${(-y*k).toFixed(1)}px;${estilo}"></i>`;
  };

  /* ---------- 1 · EL DÍA 17, canal por canal ---------- */
  const chat=[['Caro_dlF','mi jefe llegó verde y nadie le dijo nada',0],['elnico18','eso es caña, no más',1],['TíaRosa','mijito, tómese un caldito',2],
    ['pancho.v','me mordió mi primo jajaja',0],['Caro_dlF','ahora mi jefe quiere abrazarme',3],['elnico18','¿alguien más tiene hambre?',1],['pancho.v','jajaj grrr',0],['pancho.v','grrrhh',0]];
  const intro=(h=NADIE)=>[
    {id:'turno',tipo:'tv',tele:true,con:1,html:comenta(h,'Caña, dicen. A mí la caña nunca me mordió de vuelta.')+`<div class="h-turno"><div class="h-video">${fondo('0812-fondo-01','h-sube')}${zombi(-392,372,276,34,15)}${fondo('0812-gente-01','h-sube h-gente')}${vivo('EN VIVO')}${hora('08:12')}
      <div class="h-gc"><div class="b">¿CAÑA O VIRUS?</div><div class="c">Oficinistas llegan sin pulso. RR. HH. pide licencia</div></div>${lineas}</div>
      <div class="h-ficha"><i class="h-play"></i><div><b>¿Caña o virus? Lo que se sabe</b><small>TURNO AM · 18.418 personas viendo ahora</small></div><span>EMISIÓN FICTICIA DE 18Z</span></div>
      <div class="h-chat"><h4>CHAT EN VIVO</h4>${chat.map(([n,t,c],i)=>`<p style="--i:${i-4}" class="c${c}"><b>${n}</b> ${t}</p>`).join('')}</div></div>`},
    {id:'fonderos',tipo:'tv',tele:true,con:1,html:comenta(h,'El anticucho no se perdona ni con apocalipsis.')+`<div class="h-t13">${fondo('1305-fondo-01','h-lento')}${fondo('1305-gente-01','h-fija')}<i class="h-brasas"></i>
      <div class="h-logo">T13 <em>TARDE</em></div>${vivo()}${hora('13:05')}
      ${gc('PARQUE O’HIGGINS','«Con virus o sin virus, abrimos»','Fonderos: «La carne ya está comprada»')}
      ${cinta('AUTORIDAD PIDE NO COMPARTIR EL VASO','TERREMOTO SIGUE EN TRES LUCAS','METRO OPERA NORMAL, SEGÚN METRO','SUSPENDEN LAS CLASES, NO LAS PRUEBAS')}</div>${lineas}`},
    {id:'congreso',tipo:'tv',tele:true,con:1,html:comenta(h,'Nueve horas para saber si es feriado. Para ellos, van rápido.')+`<div class="h-mega">${fondo('congreso-02','h-lento')}
      <div class="h-tablero"><h4>VOTACIÓN EN SALA</h4><p><span>CATÁSTROFE</span><b>1</b></p><p><span>FERIADO</span><b>71</b></p><p><span>DURMIENDO</span><b>71</b></p><p class="r"><span>MORDIDOS</span><b>12</b></p></div>
      <div class="h-logo"><span>MEGA</span><em>NOTICIAS</em></div>${vivo('SESIÓN ESPECIAL')}${hora('18:40')}
      ${gc('NUEVE HORAS DE SESIÓN','El Congreso vota: ¿catástrofe o feriado?','La comisión pidió más plazo. La mordieron')}
      ${cinta('MINISTROS PIDEN CALMA Y UN CAFÉ','CREAN UNA MESA PARA CREAR OTRA MESA','SENADOR PIDE LA PALABRA Y UN BRAZO')}</div>${lineas}`},
    {id:'anuncio',tipo:'tv',tele:true,con:1,html:comenta(h,'Ojalá el virus también espere hasta las 22:30.')+`<div class="h-24">${fondo('moneda','h-sube h-lento')}${zombi(300,388,186,-170,19,{traza:'senora'})}${zombi(470,390,172,-190,22,{tipo:'o',traza:'escolara'})}${zombi(110,370,118,90,24,{filtro:'brightness(.8)'})}
      <div class="h-logo">24 HORAS</div>${vivo()}${hora('20:15')}
      ${gc('ÚLTIMO MINUTO','Presidente se dirigirá al país','A las 22:30. Piden no morder hasta entonces')}
      ${cinta('CORTES DE LUZ EN SEIS COMUNAS','TRES HORAS DE COLA POR MARRAQUETAS','SI GOLPEAN LA PUERTA, MIRE SI RESPIRAN')}</div>${lineas}`},
    {id:'plaza',tipo:'tv',tele:true,con:1,html:comenta(h,'Esa plaza me queda a veinte minutos. Caminando como ellos, a una hora.')+`<div class="h-chv">${fondo('plaza','h-mano')}${zombi(470,384,150,-120,20,{traza:'flaita',filtro:'brightness(.6)'})}
      <div class="h-ataque"></div>${micro}
      <div class="h-logo">SHV <em>NOTICIAS</em></div>${vivo('EN VIVO · PLAZA BAQUEDANO')}${hora('21:03')}
      ${gc('','«¿Me escuchan en el estudio?»','Periodista pide ayuda en vivo')}
      ${cinta('PIDEN CALMA: LOS ZOMBIES NO CORREN… CASI NINGUNO','CANAL BUSCA PERIODISTA, INICIO INMEDIATO')}</div>${lineas}`},
    {id:'estudio',tipo:'tv',tele:true,con:1,html:comenta(h,'Ese conductor lleva años así. Recién hoy es noticia.')+`<div class="h-t13 noche h-falla">${fondo('estudio')}<div class="h-conductor"><i></i></div><div class="h-mesa"><b>T13</b><u></u><s></s></div><div class="h-conductor manos"><i></i></div>
      <div class="h-logo">T13 <em>NOCHE</em></div>${vivo()}${hora('21:50')}
      ${gc('DESDE EL ESTUDIO','Nadie sabe qué va a pasar','El conductor no pestañea hace veinte minutos')}
      ${cinta('SEÑAL INESTABLE','SEÑAL INEST','SEÑAL','SI NOS ESTÁ VIENDO, CIERRE CON LLAVE')}</div><div class="h-nieve suave"></div>${lineas}`},
    {id:'cadena',tipo:'tv',tele:true,con:1,html:comenta(h,'Cadena nacional y nadie habla. Ahora sí me asusté.')+`<div class="h-cadena">${fondo('moneda','h-sube')}<div class="h-espera">ENLACE PENDIENTE</div>
      <div class="h-faja">CADENA NACIONAL DE RADIO Y TELEVISIÓN</div>${hora('22:30')}
      ${gc('','Esperamos la señal','')}</div><div class="h-nieve suave"></div>${lineas}`},
    {id:'corte',tipo:'corte',tele:true,html:`<div class="h-barras"></div><div class="h-nieve"></div><div class="h-perdida">SEÑAL PERDIDA</div>
      <div class="h-fecha">17 SEP 2027 · SANTIAGO</div><div class="h-solo">La ciudad ya no contesta. Tú sigues en pie.</div>${lineas}`}
  ];
  // El podio vacío frente a La Moneda. Nadie lo nombra: solo queda el mensaje.
  function podio(){
    return `${fondo('podio','h-sube')}${zombi(-470,412,205,150,9)}${zombi(330,416,215,-60,8,{tipo:'o',traza:'borracho'})}${zombi(-262,428,232,0,0,{ataca:true,clase:'sube'})}${zombi(52,432,236,0,0,{ataca:true,tipo:'o',clase:'sube tarde'})}`;
  }
  const micro='<div class="h-micro"></div>';

  /* ---------- 2 · EL TELEVISOR DE LA VITRINA ---------- */
  const contexto=(h,titulo,texto)=>`<div class="h-ctx" style="--c:${h.color}"><img src="assets/${h.nuevo?'nuevo-'+h.nuevo:'f-'+h.id}.webp" alt=""><h4>${titulo}</h4><p>${texto}</p></div>`;
  const aparato=(dentro,rotulo)=>`<div class="h-fondo-mesa"></div><div class="h-tv"><div class="h-pantalla">${dentro}${lineas}</div><b>${rotulo}</b><i></i></div>`;
  /* B148 · Semanario Paranormal es un canal de internet que todavía no empieza: la miniatura, la cuenta regresiva y la gente que espera
     conversando. Es la misma gente del chat de las 08:12, unas horas después: sigue la historia para quien se fijó. Sin marcas reales. */
  const espera=[['lauti_ovni','¡primero!',0],['TíaRosa','mi lechuga está de lo más bien',2],['Caro_dlF','mi jefe sigue en la puerta',3],['lauti_ovni','¿quién es la de atrás?',0],['elnico18','grrr',1],['TíaRosa','mijito, ¿se tomó el caldito?',2],['pancho.v','ceeerebro',0],['SEMANARIO','Ya partimos. No coman ensalada.','x']];
  const directo=()=>`<div class="h-live"><div class="mini"><div class="toma" role="img" aria-label="De noche, un agricultor muestra una lechuga mordida. Atrás, en la puerta de su casa, se asoma alguien con un pañuelo de lunares."></div>
      <i class="dupla"></i><h2>¿BROTE ZOMBIE <em>EN LA PARCELA?</em></h2><div class="parte"><i></i><p><b>Esperando el directo</b>En vivo en 2 minutos</p><u>RECORDARME</u></div></div>
      <div class="canal"><b>¿Brote zombie en la parcela? Testimonio de un agricultor</b><i></i><p>SEMANARIO PARANORMAL<small>MULTIVERSO MEDIA · FICCIÓN 18Z</small></p><em>1.818 esperando</em><u>SUSCRIBIRSE</u></div>
      <div class="chat"><h4>CHAT EN VIVO</h4><div>${espera.map(([n,m,c],k)=>`<p style="--i:${k-4}" class="c${c}"><b>${n}</b> ${m}</p>`).join('')}</div><span>Escribe algo…</span></div></div>`;
  const tele=(h=NADIE)=>[
    {id:'repite',tipo:'tele',tele:true,con:1,html:aparato(`<div class="h-cadena mini h-falla">${podio()}<div class="h-faja">CADENA NACIONAL · 22:31</div>${gc('','Todo va a estar bien','')}</div><div class="h-nieve suave"></div>`,'BCD · 48 CUOTAS')+comenta(h,'¿Y el presidente? Dejaron el micrófono prendido.','TELEVISOR 1 DE 3')},
    {id:'uno',tipo:'tele',tele:true,con:1,html:aparato(directo(),'BCD · 48 CUOTAS')+comenta(h,h.id==='falzate'?'¡Ese soy yo! ¿Vieron quién se asomó?':'¿Vieron quién se asomó a la puerta?','TELEVISOR 2 DE 3')},
    {id:'ajuste',tipo:'tele',tele:true,con:1,html:aparato('<div class="h-barras alta"></div><div class="h-nieve"></div><div class="h-perdida chica">SIN SEÑAL</div>','BCD · LLÉVELO SIN PIE')+comenta(h,'Debajo de la estática suenan tres notas. Se repiten. Eso no lo hace una máquina.','TELEVISOR 3 DE 3')}
  ];

  /* ---------- 3 · LAS SIETE PORTADAS Y UN CÓMIC ----------
     Cada hoja mide 860 x 416 y se llena entera: el bloque de la imagen es el que cede o crece (`flex:1`), nunca queda papel
     en blanco al pie. Los primeros 12 son de los ganchos. Letra minima 18: son 12 pixeles en un telefono de 640 x 360. */
  const F='17 DE SEPTIEMBRE DE 2027',E='EDICIÓN FICTICIA DE 18Z';
  const foto=(n,pos,tam,clase='',dentro='')=>`<div class="h-foto ${clase}" style="background-image:url(assets/${n}.webp);background-position:${pos};background-size:${tam}">${dentro}</div>`;
  const DIARIOS={
    mercurio:()=>`<header><span>SANTIAGO DE CHILE<br>VIERNES 17 SEP 2027</span><h1>El Mercurios</h1><span>${E}<br>$1.200 · Con brazo, $800</span></header><nav><span>CUERPO A</span><span>El tiempo: humo parcial, 12° / 24°</span><span>Hoy: 40 páginas y un mordisco</span></nav>
      <main><section><h2>Zombies: el Gobierno pide paciencia</h2><h3>Ministros piden un plazo para fijar otro plazo</h3>
      <div class="dos"><p>El comité se reunió de madrugada. Nadie quiso firmar. Tres asesores mordieron.</p><p>La oposición pidió una comisión investigadora. <b>La comisión fue mordida.</b></p></div></section>
      <aside>${foto('vispera/moneda','50% 34%','660px auto','gris',figura(OFICINISTA,0,118,'left:52px;bottom:-14px')+figura('senora',0,104,'right:46px;bottom:-12px'))}<small>La Moneda, ayer. Las piletas siguen funcionando.</small><h4>Congreso: ¿catástrofe o feriado?</h4><p>Votan mañana, si es que votan hoy.</p></aside></main>
      <footer><span><b>Obituarios</b> Suspendidos</span><span><b>Deportes</b> El clásico no se corre</span><span><b>Clasificados</b> Busco brazo derecho</span></footer>`,
    tercera:()=>`<header><h1>LA TERCERAS</h1><span>Viernes 17 de septiembre de 2027<br>${E}</span></header>
      <main>${foto('vispera/plaza','50% 62%','1040px auto','',figura(OBRERO,2,176,'right:22px;bottom:-26px')+figura(OFICINISTA,1,140,'right:236px;bottom:-14px'))}<h2>Chile resiste. El Gobierno evalúa evaluarlo</h2></main>
      <div class="g"><p><b>9</b><span>horas de debate en el Congreso</span></p><p><b>3</b><span>comités de crisis, todos en crisis</span></p><p><b>0</b><span>decisiones tomadas</span></p><p><b>1</b><span>ministro dio una idea. Era zombie</span></p></div>
      <footer><b>Vecinos se organizan</b> Con ollas, turnos y un grupo de WhatsApp que ya se peleó. <i>Pág. 6</i></footer>`,
    cuarta:()=>`<header><h1>La Cuartas</h1><span>VIERNES 17 · SEP 2027<br>${E}</span></header>
      <h2>¡Se levantó el finao y pidió otra <em>empaná!</em></h2>
      <main><div class="caja">${figura(OBRERO,0,206,'left:30px;bottom:-22px','muerto')}<b>¡Y CON PEBRE!</b></div><section><h3>El muerto cerró el velorio con cueca</h3><p>«Lo echábamos de menos, pero no tanto», contó la viuda. El finao se comió la de pino y siguió con el primo.</p><div class="dos"><div><b>HORÓSCOPO</b>Virgo: hoy te falta un brazo, pero te sobra actitud.</div><div><b>LA POLLA</b>Salió el 17. Nadie fue a cobrar.</div></div></section></main>
      <footer>SUBE LA OLLA: AHORA SIRVE PARA COCINAR Y PARA PEGARLES</footer>`,
    segunda:()=>`<header><h1>La Segundas</h1><span>VIERNES 17 DE SEPTIEMBRE DE 2027<br>${E}</span></header>
      <main><section><h3>ÚLTIMA HORA</h3><h2>La Alameda avanza a paso de muerto</h2>
      <p><b>Transporte</b> La micro pasa llena, pero nadie baja. Ni respira.</p><p><b>Economía</b> Dólar sube, pulso baja. Expertos culpan a los dos.</p><p><b>Política</b> Subsecretario renuncia por razones familiares: se los comió.</p></section>
      <aside>${foto('vispera/calle','44% 40%','900px auto','',figura(OBRERO,0,164,'left:20px;bottom:28px')+figura('escolar',1,148,'left:160px;bottom:32px')+figura(OFICINISTA,1,168,'right:20px;bottom:26px')+'<small>Centro de Santiago, hoy, 8:12. Todos con el pie derecho.</small>')}</aside></main>`,
    siglo:()=>`<header><h1>EL SIGLOS</h1><span>VIERNES ${F}<br>${E}</span></header>
      <main><h2>¡Los zombies unidos jamás serán vencidos!</h2><div class="masa">${figura(OFICINISTA,2,206,'right:-14px;bottom:-22px')+figura(OBRERO,2,226,'right:118px;bottom:-34px')}</div></main>
      <div class="g"><section><h3>El pliego de los no muertos</h3><ul><li>Jornada de 40 horas, arrastrando un solo pie</li><li>Fuero desde la primera mordida</li><li>Cerebro digno para todos y todas</li></ul></section><section><h3>Patronal responde</h3><p>«Si no respiran, no hacen horas extras.» El gremio llamó a marchar. Llevan tres días marchando y no hay cómo pararlos.</p></section></div>`,
    planb:()=>`<main><section><h1>PLAN B</h1><small>LA REVISTA PARA CUANDO FALLA EL A</small><h2>¿Zombies en la micro? Cede el asiento</h2><h3>Guía para llegar vivo a la casa</h3>${figura('senora',4,186,'right:-6px;bottom:-22px')}</section>
      <ol><li><b>No toques el timbre</b>El ruido los atrae. Al chofer también.</li><li><b>Que se siente él</b>Un zombie sentado muerde menos.</li><li><b>Usa la mochila adelante</b>Por fin sirve de algo.</li><li><b>Bájate por atrás</b>Hoy nadie te va a retar.</li></ol></main>
      <footer><b>TEST</b> ¿Tu curso sobrevive a un «vamos viendo»?<span>SEP 2027 · ${E}</span></footer>`,
    yahora:()=>`<header><h1>¿Y ahora?</h1><span>AMOR, SALUD Y MORDIDAS · N.º 17<br>${E}</span></header>
      <main><div class="modelo">${figura('flaita',4,268,'left:26px;bottom:-26px')}<b>ELLA DIJO<br>«GRR»</b></div><div><h2>¿Es zombie o solo te dejó en visto?</h2>
      <div class="g"><section><h3>MARCA LO QUE TE SUENE</h3><ul><li class="x">Responde con un solo «grr»</li><li class="x">Llega a cualquier hora y con hambre</li><li>Te mira y no parpadea</li><li class="x">«No está en su mejor momento»</li></ul></section><section class="res"><p><b>1 a 2</b> Es él, no más.</p><p><b>3</b> Tómale el pulso.</p><p><b>4</b> Corre. Si te sigue, por fin le importas.</p></section></div></div></main>
      <footer>ADEMÁS: LA DIETA DE CEREBRO QUE FUNCIONA · SU SIGNO Y SU MORDIDA</footer>`,
    // Homenaje dibujado aquí: el título es del cómic de Mythica Ediciones; la portada no copia la original.
    zelm:()=>`<div class="tapa"><div class="cielo"></div>${figura(OFICINISTA,2,150,'left:-34px;bottom:-26px;transform:scaleX(-1)')+figura('escolara',4,132,'left:98px;bottom:-34px')+figura(OBRERO,2,158,'right:-44px;bottom:-32px')}<h2><em>Zombies</em> en La Moneda</h2><span>¡SANTIAGO<br>SIN SALIDA!</span></div>
      <section><small>DEL CAJÓN DE LOS USADOS</small><h1>Un cómic chileno de antes del virus</h1><p>Tapa gastada, dos páginas pegadas y olor a humedad. Alguien subrayó el mapa del centro.</p><p class="nota">La Moneda, los zombies y nadie a cargo. <b>¿Te suena?</b></p><footer>HOMENAJE DE 18Z AL CÓMIC DE MYTHICA EDICIONES</footer></section>`
  };
  const comentarios=[
    'Paciencia tengo. Lo que me falta es pulso.',
    'Llevan tres reuniones para decidir si se juntan.',
    '¡Y yo que le guardé una de queso!',
    'La micro frenó. Los pasajeros siguieron de largo.',
    'Por lo menos ahora marchan todos al mismo ritmo.',
    'Voy a probar suerte en el Metro.',
    'Lo del visto le pasaba antes de la mordida.',
    'Un clásico de ficción. Ya no parece tanta ficción.'
  ];
  let surtido=false;      // las hojas de zombis que usan las portadas, pedidas una vez al acercarse
  /* B143 · EL CASO DE LA LECHUGA, en dos tiempos. En la segunda tele un agricultor denuncia y alguien se asoma atrás; en el quiosco, un extra que
     nadie está obligado a abrir muestra quién era. No cuenta como portada ni como pista, y se entiende igual sin haber visto la tele. */
  let vioTele=false;
  const extra=h=>({id:'insolito',tipo:'diario',con:1,extra:true,html:`<div class="h-puesto"></div><article class="h-diario insolito" aria-label="Extra del Semanario de lo Insólito. Un agricultor dice: ¡Lechuga contaminada dejó zombie a mi señora!">
      <header><div><small>SEMANARIO DE LO</small><h1>INSÓLITO</h1></div><h2>¡LECHUGA CONTAMINADA<br>DEJÓ ZOMBIE A MI SEÑORA!</h2></header><main><b>TESTIMONIO DE UN AGRICULTOR</b></main><footer><span>VIERNES ${F}</span><span>${E}</span></footer></article><div class="h-pinzas"></div>`
    +comenta(h,vioTele?'¡Es la señora del agricultor!':'¡Y todavía le quedó hambre!','EXTRA DEL QUIOSCO')});
  const kiosco=(portadas,h=NADIE)=>{
    if(!surtido){surtido=true;for(const z of ['senora','escolar','escolara','flaite','flaita'])new Image().src='assets/'+Zombis.DATOS[z].hoja+'.webp';for(const v of ['moneda','plaza','calle','quiosco-01','insolito-01'])new Image().src=V+v+'.webp';}
    return portadas.map((p,i)=>({id:p.id,tipo:'diario',con:1,...(i===portadas.length-1?{ofrece:()=>extra(h)}:null),html:
      `<div class="h-puesto"></div><article class="h-diario ${p.id}" aria-label="${p.cab}">${DIARIOS[p.id]()}</article><div class="h-pinzas"></div>`+comenta(h,comentarios[i],'PORTADA '+(i+1)+' DE '+portadas.length)}));
  };

  /* ---------- 4 · EL PAPEL Y LA DECISIÓN ---------- */
  // Cada ilustración ya contiene los dos agarres y sus sombras. Las letras
  // siguen siendo texto y comparten el movimiento de la hoja.
  const imagenNota=h=>V+'nota-'+h.id+'.webp';
  const papel=h=>{
    return [
      {id:'papel',tipo:'papel',html:`<div class="h-metro borroso"></div><svg class="h-papel" viewBox="0 0 960 540" role="img" aria-label="Papel escrito con sangre: Si alguien puede leer esto, vayan al Parque O’Higgins…"><defs>
        <filter id="hTi"><feTurbulence type="fractalNoise" baseFrequency=".09" numOctaves="2" seed="9"/><feDisplacementMap in="SourceGraphic" scale="5"/></filter>
        </defs>
        <g class="h-pulso">
          <rect x="235" y="40" width="490" height="271" fill="#f4e6c5"/>
          <image href="${imagenNota(h)}" x="64" y="-7" width="832" height="520"/>
          <g transform="rotate(-1 480 174)" fill="#87121b" font-family="Sangre18" filter="url(#hTi)">
            <text x="252" y="96" font-size="57">Si alguien puede leer</text>
            <text x="272" y="158" font-size="56">esto, vayan al</text>
            <text x="480" text-anchor="middle" y="216" font-size="63">Parque O’Higgins…</text>
            <path d="M407 211q3 26 0 42-5 9-7 0l2-42zM554 214q2 19 0 29-3 7-6 0z"/>
            <circle cx="652" cy="135" r="15"/><circle cx="679" cy="156" r="5"/><circle cx="628" cy="154" r="4"/>
          </g>
          <g transform="translate(452 295) rotate(-6)" fill="#523e36" opacity=".72">
            <rect x="-8" y="-19" width="116" height="28" fill="none" stroke="#523e36" stroke-width="2"/>
            <text font-family="Bungee" font-size="15">17 SEP 2027</text>
          </g>
        </g></svg>`
        +contexto(h,'UN PAPEL EN EL BOLSILLO','Al parecer el carabinero lo escribió con sus últimas fuerzas, antes de convertirse en zombie.')},
      {id:'decision',tipo:'decision',html:`<div class="h-metro"></div><div class="h-halo" style="--c:${h.color}"></div><img class="h-retrato" src="assets/p-${h.id}.webp" alt="${h.nom}">
        <div class="h-dice"><p>«Si queda alguien, está en el Parque O’Higgins.»</p><small>Por la calle no se llega. Pero el Metro todavía tiene luz.</small><div>NUEVO OBJETIVO<b>BAJA AL METRO</b></div></div>`}
    ];
  };

  /* ---------- 5 · EL CIERRE (E06) ----------
     Contesta, en orden, lo que dejó abierto la víspera: quién tocaba las tres notas, qué votó el Congreso, qué pasó con
     el podio vacío y si queda alguien en la ciudad. La última página es el reverso de «La ciudad ya no contesta». */
  const panuelo=t=>`<b class="h-panuelo" style="animation-delay:-${t}s"></b>`;
  const final=h=>[
    {id:'senal',tipo:'tv',tele:true,html:`<div class="h-t13">${fondo('ramadas','h-lento')}${zombi(-300,398,232,0,0,{ataca:true,clase:'baila',lleva:panuelo(0)})}${zombi(40,402,236,0,0,{ataca:true,tipo:'o',clase:'baila tarde',lleva:panuelo(.4)})}
      <div class="h-logo">T13 <em>MADRUGADA</em></div>${vivo()}${hora('00:18')}
      ${gc('PARQUE O’HIGGINS','La señal era la banda','Tocó tres notas toda la noche. Faltaba una')}
      ${cinta('ZOMBIES SUELTAN EL BRAZO Y SACAN EL PAÑUELO','FONDEROS CONFIRMAN QUE QUEDA CARNE','TERREMOTO BAJA A DOS LUCAS')}</div>${lineas}`},
    {id:'acuerdo',tipo:'tv',tele:true,html:`<div class="h-mega">${fondo('congreso-02','h-lento')}
      <div class="h-tablero"><h4>VOTACIÓN FINAL</h4><p><span>FERIADO</span><b>84</b></p><p><span>BAILANDO</span><b>71</b></p><p><span>CATÁSTROFE</span><b>0</b></p></div>
      <div class="h-logo"><span>MEGA</span><em>NOTICIAS</em></div>${vivo('SESIÓN ESPECIAL')}${hora('00:40')}
      ${gc('QUINCE HORAS DE SESIÓN','El Congreso ya votó: fue feriado','Los mordidos votaron. Nadie notó la diferencia')}
      ${cinta('LA CATÁSTROFE QUEDA PARA EL LUNES','COMISIÓN CELEBRA HABER TERMINADO','SENADOR RECUPERA EL BRAZO, NO LA PALABRA')}</div>${lineas}`},
    {id:'vacio',tipo:'tv',tele:true,html:`<div class="h-24">${fondo('podio','h-sube h-lento')}${zombi(-330,398,188,170,17,{tipo:'o',traza:'senora'})}
      <div class="h-logo">24 HORAS</div>${vivo('LA MONEDA')}${hora('01:05')}
      ${gc('CADENA NACIONAL','El podio sigue vacío','Nadie lo ha echado de menos')}
      ${cinta('EL MICRÓFONO SIGUE PRENDIDO','SE OFRECE PODIO, POCO USO','VUELVE LA LUZ EN SEIS COMUNAS')}</div>${lineas}`},
    {id:'amanece',tipo:'amanece',tele:true,cierra:'VER MI RESULTADO  ▸',html:`${fondo('moneda','h-sube')}<div class="h-alba"></div><div class="h-halo" style="--c:${h.color}"></div><img class="h-retrato" src="assets/p-${h.id}.webp" alt="${h.nom}">
      <div class="h-dice"><p>La ciudad volvió a contestar.</p><small>Y tú sigues en pie.</small><div>18 SEP 2027<b>SANTIAGO</b></div></div>`}
  ];

  /* ---------- EL LECTOR: una página a la vez, un toque por página ---------- */
  let caja=null,estado=null;
  const quieto=()=>matchMedia('(prefers-reduced-motion:reduce)').matches;
  function abrir(el,paginas,{alVer,alFin,saltable=true}={}){
    caja=el;estado={paginas,i:-1,alVer,alFin,desde:0,saltable};
    caja.classList.toggle('quieto',quieto());
    caja.hidden=false;pasa(0);
  }
  // Cuánto se ensucia el cambio de canal, según la hora a la que se LLEGA: la señal también se está convirtiendo.
  const CORTE={anuncio:'b',plaza:'b',estudio:'c',cadena:'c',corte:'c',repite:'c',uno:'c',ajuste:'c'};
  // Abre el extra que ofrece esta página: queda como la última hoja, y de ahí se sale a la calle como siempre.
  function verExtra(){const p=estado?.paginas[estado.i];if(!p?.ofrece||performance.now()-estado.desde<350)return false;estado.paginas=[...estado.paginas.slice(0,estado.i+1),p.ofrece()];pasa(estado.i+1);return true;}
  function pasa(i){
    const p=estado.paginas[i];
    estado.i=i;estado.desde=performance.now();
    const hoja=caja.querySelector('#lecHoja');
    hoja.className='h-pag '+p.tipo+(p.con?' con':'');caja.classList.toggle('con',!!p.con);hoja.dataset.id=p.id;hoja.innerHTML=p.html;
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
    if(p.id==='uno')vioTele=true;
    caja.querySelector('#lecExtra').hidden=!p.ofrece;caja.querySelector('#lecSalta').hidden=!estado.saltable||!!p.ofrece;      // saltar la última hoja es lo mismo que salir: ahí va el extra
    caja.dataset.corte=CORTE[p.id]||'a';caja.classList.remove('cambia');
    if(p.tele){void caja.offsetWidth;caja.classList.add('cambia');}       // la estática vuelve a empezar en cada canal
    caja.querySelector('#lecSigue').textContent=i<estado.paginas.length-1?'TOCA PARA SEGUIR  ▸':p.cierra||(p.tipo==='decision'?'¡VAMOS!  ▸':'A LA CALLE  ▸');
    estado.alVer?.(p,i);
  }
  // Un toque avanza UNA página: lo que llegue antes de 350 ms es el mismo dedo y no cuenta.
  function avanzar(){
    if(!estado||performance.now()-estado.desde<350)return false;
    if(estado.i<estado.paginas.length-1)pasa(estado.i+1);else termina(false);
    return true;
  }
  function saltar(){if(estado?.saltable)termina(true);}
  function termina(saltado){const f=estado.alFin;cerrar();f?.(saltado);}
  function cerrar(){if(!caja)return;estado=null;caja.hidden=true;caja.classList.remove('cambia');caja.querySelector('#lecHoja').innerHTML='';}
  // Adelanta los fondos mientras carga la pelea: así ningún canal aparece en negro.
  let adelantado=false;
  function precarga(){if(adelantado)return;adelantado=true;for(const n of ['0812-fondo-01','0812-gente-01','rasgado-01','nieve-01','1305-fondo-01','1305-gente-01','1305-brasas-01','congreso-02','moneda','plaza','micro-01','estudio','conductor-01','podio']){const i=new Image();i.src=V+n+'.webp';}for(const f of ['800 20px Barlow18','900 40px Titular18','40px Sangre18'])document.fonts?.load?.(f).catch(()=>{});}
  return {intro,tele,kiosco,papel,final,imagenNota,abrir,avanzar,saltar,verExtra,cerrar,precarga,get abierta(){return !!estado;},get pagina(){return estado?estado.paginas[estado.i].id:null;},get indice(){return estado?estado.i:-1;}};
})();
