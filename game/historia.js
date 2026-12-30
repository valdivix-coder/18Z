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
  /* B155 · Qué cara pone cada quien en cada página, y qué dice. Un número: la cara, con el comentario de todos. [cara, frase]: además habla con su propia voz.
     `insolito+` es el extra del quiosco para quien vio antes la segunda tele. Lo escribe `integra.py historia`; El Boris todavía no tiene gestos. */
  /*voces*/const VOCES={"lamon":{"turno":1,"plaza":1,"ajuste":1,"mercurio":1,"planb":1,"fonderos":2,"estudio":2,"cuarta":2,"siglo":2,"yahora":2,"insolito":2,"congreso":3,"anuncio":3,"repite":3,"tercera":3,"segunda":3,"zelm":3,"cadena":4,"uno":4,"insolito+":4},
    "tatan":{"turno":1,"fonderos":1,"ajuste":1,"mercurio":1,"planb":1,"estudio":2,"cuarta":2,"siglo":2,"yahora":2,"insolito":2,"congreso":3,"anuncio":3,"plaza":3,"repite":3,"tercera":3,"segunda":3,"zelm":3,"cadena":4,"uno":4,"insolito+":4},
    "tiaevelyn":{"fonderos":1,"plaza":1,"ajuste":1,"mercurio":1,"planb":1,"estudio":2,"cuarta":2,"siglo":2,"yahora":2,"insolito":2,"turno":3,"congreso":3,"anuncio":3,"repite":3,"tercera":3,"segunda":3,"zelm":3,"cadena":4,"uno":4,"insolito+":4},
    "eltono":{"turno":1,"fonderos":1,"plaza":1,"mercurio":1,"planb":1,"estudio":2,"cuarta":2,"siglo":2,"yahora":2,"insolito":2,"congreso":3,"anuncio":3,"repite":3,"ajuste":3,"tercera":3,"segunda":3,"zelm":3,"cadena":4,"uno":4,"insolito+":4},
    "pedrito":{"turno":[1,"Mira a la de rojo. Tiene miedo y le ofrece su café. Eso me da fe."],"fonderos":[2,"Mi abuela hacía una empaná de más. Por si alguien venía sin comer."],"congreso":[3,"En el tarot, cuando cae La Torre, mi primera pregunta es quién quedó adentro."],"anuncio":[1,"Falta harto pa’ las diez y media. ¿Llamamos a tu gente mientras tanto?"],"plaza":[4,"¡Yo te escucho, corazón! ¡Suelta el micrófono y ven pa’ acá!"],"estudio":[3,"¿Habrá alguien ahí con él? Apaguen la cámara un ratito, por favor."],"cadena":[4,"A mí también me dio miedo. Dame la mano. Aquí estoy."],"repite":[3,"Yo tampoco sé si todo va a estar bien. Sí sé que me quedo contigo."],"uno":[4,"¡Chiquillos, miren la puerta! ¿Estará pidiendo ayuda esa señora?"],"ajuste":[1,"Esas tres notas… Las soñé anoche. ¿Y si alguien nos llama? Vamos juntos."],"mercurio":[1,"Pon la mano aquí, en el pecho. Respiremos juntos. Yo te espero."],"tercera":[3,"Mientras se ponen de acuerdo, veamos si la vecina necesita algo."],"cuarta":[2,"¿Otra empaná? Mi abuela le habría dicho «pase, mijito, que están calentitas»."],"segunda":[1,"Al pasito del más lento, mi amor. Que nadie se quede atrás."],"siglo":[3,"Mira cómo se buscan. A lo mejor ellos también tienen miedo."],"planb":[1,"Siéntese aquí, don. Yo le aviso cuando lleguemos a su estación."],"yahora":[3,"Duele que no te contesten, ¿cierto? Cuéntame. Tengo tiempo."],"zelm":[1,"Si te asustó ese dibujo, pasemos la página juntos."],"insolito":[3,"Él ya contó su historia. ¿Alguien le preguntó a ella cómo se siente?"],"insolito+":[3,"Es la señora del agricultor, la de la tele. ¿Cómo se llamará? Quiero escucharla."]},
    "lamami":{"turno":[1,"Gracias por el café, vecina. Yo lo atiendo. ¿Me consigue una silla?"],"fonderos":[1,"¿Y los que llevan todo el día en la parrilla? ¿Ya almorzaron?"],"congreso":[3,"¿Nueve horas de reunión? Ya, yo tampoco puedo alegar mucho."],"anuncio":[1,"De aquí a las diez y media alcanzamos a llamar a todo el pasaje."],"plaza":[4,"¡Te escuchamos! ¡Sal de ahí, el micrófono lo reponemos!"],"estudio":[4,"¡Corten un poquito! ¿Hay alguien en el estudio que lo vea?"],"cadena":[4,"¿Cómo que no hay nadie? A ver, pásenme el micrófono."],"repite":[3,"Una vez que no me toca hablar a mí… ¿y no llegó nadie?"],"uno":[4,"¡Ahí, en la puerta! ¿Alguien fue a ver cómo está esa señora?"],"ajuste":[1,"Bajen la voz un poquito. El volumen, no. ¿Oyen esas tres notas?"],"mercurio":[1,"¿Cuánto lleva esperando, don? Venga, lo acompaño a preguntar."],"tercera":[3,"A ver si entendí. ¿Y quién evalúa a los que están evaluando?"],"cuarta":[2,"Yo también dije «una empaná no más». ¡Y eso que soy médica!"],"segunda":[1,"Vamos al paso de la señora. El que va apurado, que lleve las bolsas."],"siglo":[3,"Mire qué organizados. ¿A qué hora hicieron la asamblea?"],"planb":[1,"Siéntese, vecina. Yo le tengo la bolsa. ¿Dónde se baja?"],"yahora":[2,"¡Uy! Con ese criterio, en mi familia ya me habrían diagnosticado."],"zelm":[1,"Conozco ese patio. Por acá, que hay una salida sin escalones."],"insolito":[3,"¿Y la lechuga ya tiene la culpa? A ver, ¿quién tomó las muestras?"],"insolito+":[1,"Es la señora que vimos en la tele. ¿Se supo si la atendieron?"]},
    "falzate":{"turno":[1,"Fíjense en el de la fila. ¿Ustedes también lo ven verde?"],"fonderos":[1,"Guarden esta imagen. Tengo la tincada de que vamos a volver acá."],"congreso":[3,"¿Y cómo comprobaron que los que figuran durmiendo están vivos?"],"anuncio":[1,"A las diez y media, graben la cadena. Desde unos segundos antes."],"plaza":[4,"¡Sí, te escuchamos! ¡Date vuelta, por favor!"],"estudio":[3,"Hagan la prueba. Mírenlo a los ojos. ¿Quién pestañea primero?"],"cadena":[4,"Les dije que grabaran. Pucha que quería equivocarme."],"repite":[3,"Paremos ahí. Si nadie habló, ¿de quién es esa frase?"],"uno":[3,"¡Ese soy yo! Pero fíjense en la puerta. ¿Quién se asomó ahí?"],"ajuste":[1,"Tres notas. Esperen… ahí van otra vez. Gracias, ya las oí."],"mercurio":[1,"A la gente que llamó esta mañana, gracias. Yo sí les creí."],"tercera":[3,"¿Evaluar lo que van a evaluar? Esto sí que es un bucle temporal."],"cuarta":[2,"¡Años buscando una señal del más allá y era «con pebre»!"],"segunda":[1,"Miren bien hacia dónde van. ¿Qué los estará llamando?"],"siglo":[3,"Todos al mismo paso… ¿Y si están siguiendo un ritmo?"],"planb":[1,"Si uno se sienta al lado suyo y le habla, escúchelo. Yo lo haría."],"yahora":[2,"Con esa teoría me explico hartas cosas de mi vida sentimental."],"zelm":[3,"Ojo con la fecha. ¿Cuándo dibujaron esto?"],"insolito":[1,"Antes de culpar a la lechuga, me gustaría escuchar a la señora."],"insolito+":[4,"¡La señora del agricultor! Es la que se asomó en la puerta."]},
    "soajane":{"turno":[1,"¿Y quién releva a esa enfermera? Nadie aguanta dos turnos seguidos."],"fonderos":[2,"¡Ya, una empaná cortita! Después vemos lo del apocalipsis."],"congreso":[3,"En nueve horas yo hago la fila, el trámite y el almuerzo."],"anuncio":[1,"A las diez y media. Alcanza pa’ poner la tetera y avisarle al pasaje."],"plaza":[4,"¡Suelta el micrófono y corre, mijito! ¡La nota la haces después!"],"estudio":[3,"Esa sonrisa la conozco. Es la del que lleva diez horas sin relevo."],"cadena":[4,"¿Y el que tenía que hablar? ¡No me digan que también se arrancó!"],"repite":[3,"Dejaron el agua servida y el micrófono prendido. Salieron apurados."],"uno":[4,"¡La puerta! ¿Nadie en ese estudio mira pa’ atrás?"],"ajuste":[1,"Shh. Son tres notas, siempre las mismas. Alguien las está tocando."],"mercurio":[1,"Si hay que esperar, esperemos juntos. Yo pongo el termo."],"tercera":[3,"¿Una comisión pa’ ver si hacen otra comisión? Háganme el favor."],"cuarta":[2,"¡Con pebre! Ay, no puedo. Me duele la guata de la risa."],"segunda":[1,"Mira qué parejito marchan. Se nota que ensayaron toda la noche."],"siglo":[3,"¿Se organizaron antes que los vivos? Algo estamos haciendo mal."],"planb":[1,"Le doy mi asiento, vecino. Pero sin mordiscos, ¿ya?"],"yahora":[2,"¿Eso es un síntoma? Entonces medio Chile lleva años contagiado."],"zelm":[3,"Ese dibujo sabe demasiado. ¿Quién lo hizo, y cuándo?"],"insolito":[2,"¿Y todavía le quedó hambre? ¡A ese caballero le falta una siesta!"],"insolito+":[4,"¡Es la señora del agricultor! ¡Si la acabo de ver en la tele!"]},
    "papito":{"turno":[1,"Doce horas de turno y le piden otras doce. Papito, esa cuenta no cuadra."],"fonderos":[2,"¡Ése es un negocio! El mundo se acaba y la fila da la vuelta."],"congreso":[3,"Nueve horas pa’ decidir si deciden. Yo ya habría cambiado el aceite."],"anuncio":[1,"A las diez y media. Tranquilo, papito, alcanza pa’ echar bencina."],"plaza":[4,"¡Suelta el micrófono, papito! ¡Ésa no la cubre ningún seguro!"],"estudio":[3,"¿Sigue leyendo? Le late el ojo al revés. Eso no es cansancio."],"cadena":[4,"¿Y el que hablaba? ¡A mí por lo menos me ven por videollamada!"],"repite":[3,"Lo dijo dos veces y no hay nadie. Cuando repiten tanto, súmele."],"uno":[4,"¡La puerta, papito, la puerta! ¡Que alguien le ponga la cadena!"],"ajuste":[1,"Fiu, fiu, fiu… Ésas son las tres notas. Yo las andaba silbando."],"mercurio":[3,"«Paciencia», dice. Eso no paga el arriendo ni espanta zombies."],"tercera":[3,"Una comisión que estudia comisiones. ¿Y esa boleta quién la paga?"],"cuarta":[2,"¡Con pebre y todo! Se nota que le pusieron precio de amigo."],"segunda":[3,"Marchan mejor que la fila del banco. Alguien ordenó esa cuestión."],"siglo":[2,"¡Hasta los muertos tienen dirigente! Seguro ya pidieron colación."],"planb":[1,"Plan B, papito: ventana abierta, silbidito y paso corto."],"yahora":[2,"¿Dejó el auto en doble fila? Ése no es el virus, viene de antes."],"zelm":[3,"Alguien dibujó esto antes de que pasara. ¿Quién sabía, papito?"],"insolito":[2,"¡Una lechuga con dientes! Y yo reclamando por el precio del tomate."],"insolito+":[4,"¡La señora de la tele! ¡Es la del agricultor, papito, mírele el pañuelo!"]},
    "abuela":{"turno":[1,"Mírenla: agotada y todavía ofrece su café. Ésa es mi nietita."],"fonderos":[2,"¡Fila pa’ la empaná en pleno apocalipsis! Así los crié, nietitos."],"congreso":[3,"Nueve horas discutiendo. A mi edad, eso es un desperdicio de siesta."],"anuncio":[1,"A las diez y media van a hablar. Pónganse la manta, nietitos, que va pa’ largo."],"plaza":[4,"¡Corra, mijito! ¡Los brazos pa’ atrás, que así se corre más rápido!"],"estudio":[3,"Ese caballero no pestañea. Y conste que yo sé aguantar una mirada."],"cadena":[4,"¡Dejaron la silla sola! ¿Y a quién reto yo ahora, nietitos?"],"repite":[3,"Lo repiten y lo repiten. Cuando nadie contesta, la abuela sospecha."],"uno":[4,"¡La puerta, nietito! ¡Atrás suyo! ¡Ay, estos niños nunca miran!"],"ajuste":[1,"Shh. Tres notas. Eso se bailaba antes de que ustedes nacieran."],"mercurio":[3,"¿Paciencia? La mía se acabó en el siglo pasado, mijito."],"tercera":[3,"Una comisión pa’ estudiar otra comisión. ¡Y sin ofrecer ni un tecito!"],"cuarta":[2,"¡Con pebre! Ay, nietitos, se me va a correr la pintura de la risa."],"segunda":[1,"Qué bien marchan. Les falta una pluma en el sombrero, nada más."],"siglo":[2,"¡Unidos y puntuales! Aprendan, nietitos: hasta los finados se organizan."],"planb":[1,"Mi plan B: zapatos cómodos y una puerta abierta."],"yahora":[2,"¿Te dejó en visto? Un zombie por lo menos vuelve, mi niña."],"zelm":[3,"Ese dibujo es más viejo que yo. ¿Y nadie pensó en avisar?"],"insolito":[2,"¡Tanto retarlos pa’ que comieran verdura, y ahora la verdura se los come!"],"insolito+":[4,"¡La señora del pañuelo, nietitos! ¡La misma de la tele, y con hambre!"]},
    "fiera":{"turno":[1,"La de rojo no ha parado y nadie le pasa ni una silla. ¡Ya, pues!"],"fonderos":[2,"Se acaba el mundo y ellos preguntan si la empaná es de pino. ¡Los amo!"],"congreso":[3,"Nueve horas pa’ eso. Mi gallina decide más rápido, y sin asesores."],"anuncio":[1,"A las diez y media, dicen. Yo a esa hora ya le habría dicho todo."],"plaza":[4,"¡Corre, mi amor! ¡Esa nota no te la va a pagar nadie!"],"estudio":[3,"¿Y a éste qué le pasa en la cara? No me digan que es el maquillaje."],"cadena":[4,"¡Se arrancaron todos! Mucha corbata y ni un poquito de cara."],"repite":[3,"Ya, si te escuché la primera vez. Ahora dime la verdad, mi amor."],"uno":[4,"¡La puerta! ¡Oye, la puerta! Ay, si yo estuviera en ese estudio…"],"ajuste":[1,"Tres notas. Shh, gallina, no contestes. Alguien está tocando."],"mercurio":[3,"¿Que tengamos paciencia? A mí no me hablan así, mi amor."],"tercera":[3,"Una comisión pa’ ver la comisión. Yo los siento a todos en una mesa."],"cuarta":[2,"¡Con pebre, dice! No, si el que escribió eso merece un programa."],"segunda":[3,"Míralos, tan ordenaditos. Vivos no se ponían de acuerdo ni pa’ almorzar."],"siglo":[2,"¡Los muertos ya tienen vocera! ¿Y nosotros? Nosotros, una gallina."],"planb":[1,"Plan B: zapatilla blanca, pelo suelto y la gallina adelante."],"yahora":[2,"Si no contesta en tres días, no es zombie. Es un fresco, no más."],"zelm":[3,"A ver. Alguien dibujó esto antes. Que venga y me lo explique a mí."],"insolito":[2,"¡Lo atacó una lechuga! Por eso yo ando con gallina: ella se la come."],"insolito+":[4,"¡Es la señora de la tele! ¡La vi, la vi! ¡Y nadie le dijo nada!"]}};/*fin*/
// `p`: la página, para saber la cara y la frase de quien juega. La cara se pone cuando ya bajó (ver `gesto`): si falta, queda el retrato de siempre.
  const voz=(h,p)=>h===NADIE?null:VOCES[h.id]?.[p];
  const comenta=(h=NADIE,p,texto,rotulo='')=>{const v=voz(h,p),dice=v?.[1]||texto,cara=v?.[0]||v;
    return `<div class="h-ctx fija" style="--c:${h.color}"><img src="assets/f-${h.id}.webp" alt=""${cara?` data-cara="${h.id}-${cara}"`:''}><h4>${[(h.nom||'').toUpperCase(),rotulo].filter(Boolean).join(' · ')||'YO'}</h4><p>${dice}</p></div>`;};
  /* ---------- 1 · EL DÍA 17, canal por canal ---------- */
  // [quién, qué dice, color, cara en `avatares-01`]. Son los mismos en el Semanario, unas horas después: se van poniendo verdes.
  const avatar=n=>`<i class="h-av" style="background-position:${n%4*100/3}% ${(n>>2)*100}%"></i>`;
  const chat=[['Caro_dlF','mi jefe llegó verde y nadie le dijo nada',0,1],['elnico18','eso es caña, no más',1,2],['TíaRosa','mijito, tómese un caldito',2,4],
    ['pancho.v','me mordió mi primo jajaja',0,5],['Caro_dlF','ahora mi jefe quiere abrazarme',3,1],['elnico18','¿alguien más tiene hambre?',1,2],['pancho.v','jajaj grrr',0,6],['pancho.v','grrrhh',0,6]];
  const intro=(h=NADIE)=>[
    {id:'turno',tipo:'tv',tele:true,con:1,html:comenta(h,'turno','Caña, dicen. A mí la caña nunca me mordió de vuelta.')+`<div class="h-turno"><div class="h-video">${fondo('0812-fondo-01','h-sube')}${zombi(-392,372,276,34,15)}${fondo('0812-gente-01','h-sube h-gente')}${vivo('EN VIVO')}${hora('08:12')}
      <div class="h-gc"><div class="b">¿CAÑA O VIRUS?</div><div class="c">Oficinistas llegan sin pulso. RR. HH. pide licencia</div></div>${lineas}</div>
      <div class="h-ficha"><i class="h-play"></i><div><b>¿Caña o virus? Lo que se sabe</b><small>TURNO AM · 18.418 personas viendo ahora</small></div><span>EMISIÓN FICTICIA DE 18Z</span></div>
      <div class="h-chat"><h4>CHAT EN VIVO</h4>${chat.map(([n,t,c,a],i)=>`<p style="--i:${i-4}" class="c${c}">${avatar(a)}<b>${n}</b> ${t}</p>`).join('')}</div></div>`},
    {id:'fonderos',tipo:'tv',tele:true,con:1,html:comenta(h,'fonderos','El anticucho no se perdona ni con apocalipsis.')+`<div class="h-t13">${fondo('1305-fondo-01','h-lento')}${fondo('1305-gente-01','h-fija')}<i class="h-brasas"></i>
      <div class="h-logo">T13 <em>TARDE</em></div>${vivo()}${hora('13:05')}
      ${gc('PARQUE O’HIGGINS','«Con virus o sin virus, abrimos»','Fonderos: «La carne ya está comprada»')}
      ${cinta('AUTORIDAD PIDE NO COMPARTIR EL VASO','TERREMOTO SIGUE EN TRES LUCAS','METRO OPERA NORMAL, SEGÚN METRO','SUSPENDEN LAS CLASES, NO LAS PRUEBAS')}</div>${lineas}`},
    {id:'congreso',tipo:'tv',tele:true,con:1,html:comenta(h,'congreso','Nueve horas para saber si es feriado. Para ellos, van rápido.')+`<div class="h-mega">${fondo('1840-fondo-01','h-lento')}<div class="h-esc h-fija" style="background-image:url(${V}1840-gente-01.webp)"><b class="h-zzz"><i>z</i><i>z</i><i>z</i></b></div>
      <div class="h-tablero"><h4>VOTACIÓN EN SALA</h4><p><span>CATÁSTROFE</span><b>1</b></p><p><span>FERIADO</span><b>71</b></p><p><span>DURMIENDO</span><b>71</b></p><p class="r"><span>MORDIDOS</span><b>12</b></p></div>
      <div class="h-logo"><span>MEGA</span><em>NOTICIAS</em></div>${vivo('SESIÓN ESPECIAL')}${hora('18:40')}
      ${gc('NUEVE HORAS DE SESIÓN','El Congreso vota: ¿catástrofe o feriado?','La comisión pidió más plazo. La mordieron')}
      ${cinta('MINISTROS PIDEN CALMA Y UN CAFÉ','CREAN UNA MESA PARA CREAR OTRA MESA','SENADOR PIDE LA PALABRA Y UN BRAZO')}</div>${lineas}`},
    {id:'anuncio',tipo:'tv',tele:true,con:1,html:comenta(h,'anuncio','Ojalá el virus también espere hasta las 22:30.')+`<div class="h-24">${fondo('2015-fondo-01','h-sube h-lento')}<div class="h-esc h-sube h-fija" style="background-image:url(${V}2015-gente-01.webp)"><i class="h-piloto"></i></div>
      <div class="h-logo">24 HORAS</div>${vivo()}${hora('20:15')}
      ${gc('ÚLTIMO MINUTO','Presidente se dirigirá al país','A las 22:30. Piden no morder hasta entonces')}
      ${cinta('CORTES DE LUZ EN SEIS COMUNAS','TRES HORAS DE COLA POR MARRAQUETAS','SI GOLPEAN LA PUERTA, MIRE SI RESPIRAN')}</div>${lineas}`},
    {id:'plaza',tipo:'tv',tele:true,con:1,html:comenta(h,'plaza','Esa plaza me queda a veinte minutos. Caminando como ellos, a una hora.')+`<div class="h-chv">${fondo('2103-fondo-01','h-mano')}<div class="h-micro"></div>
      <div class="h-logo">SHV <em>NOTICIAS</em></div>${vivo('EN VIVO · PLAZA BAQUEDANO')}${hora('21:03')}
      ${gc('','«¿Me escuchan en el estudio?»','Periodista pide ayuda en vivo')}
      ${cinta('PIDEN CALMA: LOS ZOMBIES NO CORREN… CASI NINGUNO','CANAL BUSCA PERIODISTA, INICIO INMEDIATO')}</div>${lineas}`},
    {id:'estudio',tipo:'tv',tele:true,con:1,html:comenta(h,'estudio','Ese conductor lleva años así. Recién hoy es noticia.')+`<div class="h-t13 noche h-falla">${fondo('2150-fondo-01')}<div class="h-conductor"></div>
      <div class="h-logo">T13 <em>NOCHE</em></div>${vivo()}${hora('21:50')}
      ${gc('DESDE EL ESTUDIO','Nadie sabe qué va a pasar','El conductor no pestañea hace veinte minutos')}
      ${cinta('SEÑAL INESTABLE','SEÑAL INEST','SEÑAL','SI NOS ESTÁ VIENDO, CIERRE CON LLAVE')}</div><div class="h-nieve suave"></div>${lineas}`},
    {id:'cadena',tipo:'tv',tele:true,con:1,html:comenta(h,'cadena','Cadena nacional y nadie habla. Ahora sí me asusté.')+`<div class="h-cadena">${fondo('2230-fondo-01','h-podio')}<div class="h-espera">ENLACE PENDIENTE</div>
      <div class="h-faja">CADENA NACIONAL DE RADIO Y TELEVISIÓN</div>${hora('22:30')}
      ${gc('','Esperamos la señal','')}</div><div class="h-nieve suave"></div>${lineas}`},
    {id:'corte',tipo:'corte',tele:true,html:`<div class="h-carta"></div><div class="h-nieve"></div><div class="h-perdida">SEÑAL PERDIDA</div>
      <div class="h-fecha">17 SEP 2027 · SANTIAGO</div><div class="h-solo">La ciudad ya no contesta. Tú sigues en pie.</div>${lineas}`}
  ];
  /* ---------- 2 · EL TELEVISOR DE LA VITRINA ---------- */
  const contexto=(h,titulo,texto)=>`<div class="h-ctx" style="--c:${h.color}"><img src="assets/f-${h.id}.webp" alt=""><h4>${titulo}</h4><p>${texto}</p></div>`;
// La vitrina de BCD: la transmisión se ve por el hueco del dibujo, con el vidrio trizado por delante.
  const aparato=dentro=>`<div class="h-tv"><div class="h-pantalla">${dentro}${lineas}</div></div><div class="h-esc h-vitrina" role="img" aria-label="Vitrina de la tienda BCD, con el vidrio trizado y un maniquí en el suelo"></div>`;
  /* B148 · Semanario Paranormal es un canal de internet que todavía no empieza: la miniatura, la cuenta regresiva y la gente que espera
     conversando. Es la misma gente del chat de las 08:12, unas horas después: sigue la historia para quien se fijó. Sin marcas reales. */
  const espera=[['lauti_ovni','¡primero!',0,7],['TíaRosa','mi lechuga está de lo más bien',2,4],['Caro_dlF','mi jefe sigue en la puerta',3,1],['lauti_ovni','¿quién es la de atrás?',0,7],['elnico18','grrr',1,3],['TíaRosa','mijito, ¿se tomó el caldito?',2,4],['pancho.v','ceeerebro',0,6],['SEMANARIO','Ya partimos. No coman ensalada.','x',0]];
  const directo=()=>`<div class="h-live"><div class="mini"><div class="toma" role="img" aria-label="De noche, un agricultor muestra una lechuga mordida. Atrás, en la puerta de su casa, se asoma alguien con un pañuelo de lunares."></div>
      <i class="dupla"></i><h2>¿BROTE ZOMBIE <em>EN LA PARCELA?</em></h2><div class="parte"><i></i><p><b>Esperando el directo</b>En vivo en 2 minutos</p><u>RECORDARME</u></div></div>
      <div class="canal"><b>¿Brote zombie en la parcela? Testimonio de un agricultor</b><i></i><p>SEMANARIO PARANORMAL<small>MULTIVERSO MEDIA · FICCIÓN 18Z</small></p><em>1.818 esperando</em><u>SUSCRIBIRSE</u></div>
      <div class="chat"><h4>CHAT EN VIVO</h4><div>${espera.map(([n,m,c,a],k)=>`<p style="--i:${k-4}" class="c${c}">${avatar(a)}<b>${n}</b> ${m}</p>`).join('')}</div><span>Escribe algo…</span></div></div>`;
  const tele=(h=NADIE)=>[
    {id:'repite',tipo:'tele',tele:true,con:1,html:aparato(`<div class="h-cadena mini h-falla">${fondo('2230-fondo-01')}<div class="h-faja">CADENA NACIONAL · 22:31</div>${gc('','Todo va a estar bien','')}</div><div class="h-nieve suave"></div>`)+comenta(h,'repite','¿Y el presidente? Dejaron el micrófono prendido.','TELEVISOR 1 DE 3')},
    {id:'uno',tipo:'tele',tele:true,con:1,html:aparato(directo())+comenta(h,'uno','¿Vieron quién se asomó a la puerta?','TELEVISOR 2 DE 3')},
    {id:'ajuste',tipo:'tele',tele:true,con:1,html:aparato('<div class="h-carta"></div><div class="h-nieve"></div><div class="h-perdida chica">SIN SEÑAL</div>')+comenta(h,'ajuste','Debajo de la estática suenan tres notas. Se repiten. Eso no lo hace una máquina.','TELEVISOR 3 DE 3')}
  ];

  /* ---------- 3 · LAS SIETE PORTADAS Y UN CÓMIC ----------
     Cada hoja mide 860 x 416 y se llena entera: el bloque de la imagen es el que cede o crece (`flex:1`), nunca queda papel
     en blanco al pie. Los primeros 12 son de los ganchos. Letra minima 18: son 12 pixeles en un telefono de 640 x 360. */
  const F='17 DE SEPTIEMBRE DE 2027',E='EDICIÓN FICTICIA DE 18Z';
  const foto=(n,dentro='')=>`<div class="h-foto" style="background-image:url(${V}diario-${n}-01.webp)">${dentro}</div>`;
  const DIARIOS={
    mercurio:()=>`<header><span>SANTIAGO DE CHILE<br>VIERNES 17 SEP 2027</span><h1>El Mercurios</h1><span>${E}<br>$1.200 · Con brazo, $800</span></header><nav><span>CUERPO A</span><span>El tiempo: humo parcial, 12° / 24°</span><span>Hoy: 40 páginas y un mordisco</span></nav>
      <main><section><h2>Zombies: el Gobierno pide paciencia</h2><h3>Ministros piden un plazo para fijar otro plazo</h3>
      <div class="dos"><p>El comité se reunió de madrugada. Nadie quiso firmar. Tres asesores mordieron.</p><p>La oposición pidió una comisión investigadora. <b>La comisión fue mordida.</b></p></div></section>
      <aside>${foto('mercurio')}<small>La Moneda, ayer. Las piletas siguen funcionando.</small><h4>Congreso: ¿catástrofe o feriado?</h4><p>Votan mañana, si es que votan hoy.</p></aside></main>
      <footer><span><b>Obituarios</b> Suspendidos</span><span><b>Deportes</b> El clásico no se corre</span><span><b>Clasificados</b> Busco brazo derecho</span></footer>`,
    tercera:()=>`<header><h1>LA TERCERAS</h1><span>Viernes 17 de septiembre de 2027<br>${E}</span></header>
      <main>${foto('tercera')}<h2>Chile resiste. El Gobierno evalúa evaluarlo</h2></main>
      <div class="g"><p><b>9</b><span>horas de debate en el Congreso</span></p><p><b>3</b><span>comités de crisis, todos en crisis</span></p><p><b>0</b><span>decisiones tomadas</span></p><p><b>1</b><span>ministro dio una idea. Era zombie</span></p></div>
      <footer><b>Vecinos se organizan</b> Con ollas, turnos y un grupo de WhatsApp que ya se peleó. <i>Pág. 6</i></footer>`,
    cuarta:()=>`<header><h1>La Cuartas</h1><span>VIERNES 17 · SEP 2027<br>${E}</span></header>
      <h2>¡Se levantó el finao y pidió otra <em>empaná!</em></h2>
      <main><div class="caja"><b>¡Y CON PEBRE!</b></div><section><h3>El muerto cerró el velorio con cueca</h3><p>«Lo echábamos de menos, pero no tanto», contó la viuda. El finao se comió la de pino y siguió con el primo.</p><div class="dos"><div><b>HORÓSCOPO</b>Virgo: hoy te falta un brazo, pero te sobra actitud.</div><div><b>LA POLLA</b>Salió el 17. Nadie fue a cobrar.</div></div></section></main>
      <footer>SUBE LA OLLA: AHORA SIRVE PARA COCINAR Y PARA PEGARLES</footer>`,
    segunda:()=>`<header><h1>La Segundas</h1><span>VIERNES 17 DE SEPTIEMBRE DE 2027<br>${E}</span></header>
      <main><section><h3>ÚLTIMA HORA</h3><h2>La Alameda avanza a paso de muerto</h2>
      <p><b>Transporte</b> La micro pasa llena, pero nadie baja. Ni respira.</p><p><b>Economía</b> Dólar sube, pulso baja. Expertos culpan a los dos.</p><p><b>Política</b> Subsecretario renuncia por razones familiares: se los comió.</p></section>
      <aside>${foto('segunda','<small>Centro de Santiago, hoy, 8:12. Todos con el pie derecho.</small>')}</aside></main>`,
    siglo:()=>`<header><h1>EL SIGLOS</h1><span>VIERNES ${F}<br>${E}</span></header>
      <main><h2>¡Los zombies unidos jamás serán vencidos!</h2></main>
      <div class="g"><section><h3>El pliego de los no muertos</h3><ul><li>Jornada de 40 horas, arrastrando un solo pie</li><li>Fuero desde la primera mordida</li><li>Cerebro digno para todos y todas</li></ul></section><section><h3>Patronal responde</h3><p>«Si no respiran, no hacen horas extras.» El gremio llamó a marchar. Llevan tres días marchando y no hay cómo pararlos.</p></section></div>`,
    planb:()=>`<main><section><h1>PLAN B</h1><small>LA REVISTA PARA CUANDO FALLA EL A</small><h2>¿Zombies en la micro? Cede el asiento</h2><h3>Guía para llegar vivo a la casa</h3><i class="pareja"></i></section>
      <ol><li><b>No toques el timbre</b>El ruido los atrae. Al chofer también.</li><li><b>Que se siente él</b>Un zombie sentado muerde menos.</li><li><b>Usa la mochila adelante</b>Por fin sirve de algo.</li><li><b>Bájate por atrás</b>Hoy nadie te va a retar.</li></ol></main>
      <footer><b>TEST</b> ¿Tu curso sobrevive a un «vamos viendo»?<span>SEP 2027 · ${E}</span></footer>`,
    yahora:()=>`<header><h1>¿Y ahora?</h1><span>AMOR, SALUD Y MORDIDAS · N.º 17<br>${E}</span></header>
      <main><div class="modelo"><b>ELLA DIJO<br>«GRR»</b></div><div><h2>¿Es zombie o solo te dejó en visto?</h2>
      <div class="g"><section><h3>MARCA LO QUE TE SUENE</h3><ul><li class="x">Responde con un solo «grr»</li><li class="x">Llega a cualquier hora y con hambre</li><li>Te mira y no parpadea</li><li class="x">«No está en su mejor momento»</li></ul></section><section class="res"><p><b>1 a 2</b> Es él, no más.</p><p><b>3</b> Tómale el pulso.</p><p><b>4</b> Corre. Si te sigue, por fin le importas.</p></section></div></div></main>
      <footer>ADEMÁS: LA DIETA DE CEREBRO QUE FUNCIONA · SU SIGNO Y SU MORDIDA</footer>`,
    // Homenaje dibujado aquí: el título es del cómic de Mythica Ediciones; la portada no copia la original.
    zelm:()=>`<div class="tapa"><h2><em>Zombies</em> en La Moneda</h2><span>¡SANTIAGO<br>SIN SALIDA!</span></div>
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
  let surtido=false;      // las láminas del quiosco, pedidas una vez al acercarse
  /* B143 · EL CASO DE LA LECHUGA, en dos tiempos. En la segunda tele un agricultor denuncia y alguien se asoma atrás; en el quiosco, un extra que
     nadie está obligado a abrir muestra quién era. No cuenta como portada ni como pista, y se entiende igual sin haber visto la tele. */
  let vioTele=false;
  const extra=h=>({id:'insolito',tipo:'diario',con:1,extra:true,html:`<div class="h-puesto"></div><article class="h-diario insolito" aria-label="Extra del Semanario de lo Insólito. Un agricultor dice: ¡Lechuga contaminada dejó zombie a mi señora!">
      <header><div><small>SEMANARIO DE LO</small><h1>INSÓLITO</h1></div><h2>¡LECHUGA CONTAMINADA<br>DEJÓ ZOMBIE A MI SEÑORA!</h2></header><main><b>TESTIMONIO DE UN AGRICULTOR</b></main><footer><span>VIERNES ${F}</span><span>${E}</span></footer></article><div class="h-pinzas"></div>`
    +comenta(h,vioTele?'insolito+':'insolito',vioTele?'¡Es la señora del agricultor!':'¡Y todavía le quedó hambre!','EXTRA DEL QUIOSCO')});
  const kiosco=(portadas,h=NADIE)=>{
    if(!surtido){surtido=true;trae(...Object.keys(DIARIOS).map(n=>'diario-'+n+'-01'),'papel-diario-01','papel-revista-01','quiosco-01','insolito-01');}
    return portadas.map((p,i)=>({id:p.id,tipo:'diario',con:1,...(i===portadas.length-1?{ofrece:()=>extra(h)}:null),html:
      `<div class="h-puesto"></div><article class="h-diario ${p.id}" aria-label="${p.cab}">${DIARIOS[p.id]()}</article><div class="h-pinzas"></div>`+comenta(h,p.id,comentarios[i],'PORTADA '+(i+1)+' DE '+portadas.length)}));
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
  // Un solo cuadro que no debería estar ahí, justo antes de que la pantalla se cierre. Los tres músicos son los del final.
  const OCULTO={estudio:'mano',cadena:'silla',corte:'banda'};
  const CORTE={anuncio:'b',plaza:'b',estudio:'c',cadena:'c',corte:'c',repite:'c',uno:'c',ajuste:'c'};
  // Abre el extra que ofrece esta página: queda como la última hoja, y de ahí se sale a la calle como siempre.
  function verExtra(){const p=estado?.paginas[estado.i];if(!p?.ofrece||performance.now()-estado.desde<350)return false;estado.paginas=[...estado.paginas.slice(0,estado.i+1),p.ofrece()];pasa(estado.i+1);return true;}
  // La cara de quien comenta entra ya decodificada, y solo si sigue siendo esta página: nunca se ve la reacción de la noticia anterior.
  function gesto(hoja,id){
    const img=hoja.querySelector('.h-capa:not(.antes) img[data-cara]');if(!img)return;
    const n=new Image();n.src='assets/gestos/'+img.dataset.cara+'-01.webp';
    n.decode().then(()=>{if(estado&&hoja.contains(img)&&estado.paginas[estado.i].id===id){img.src=n.src;img.classList.add('cara');}}).catch(()=>{});
  }
  function pasa(i){
    const p=estado.paginas[i];
    estado.i=i;estado.desde=performance.now();
    const hoja=caja.querySelector('#lecHoja');
    // B155 · En un cambio de canal lo de antes sigue a la vista hasta que la pantalla se cierra en un punto: recién ahí aparece lo nuevo. Es solo imagen:
    // la página ya es la nueva para quien toca, para el lector de pantalla y para las pruebas.
    const antes=p.tele&&i&&!caja.classList.contains('quieto')&&hoja.querySelector('.h-capa:not(.antes)');
    for(const c of [...hoja.children])if(c!==antes)c.remove();
    if(antes){antes.className='h-capa antes '+hoja.className;antes.setAttribute('aria-hidden','true');antes.inert=true;setTimeout(()=>antes.remove(),440);}
    hoja.className='h-pag '+p.tipo+(p.con?' con':'');caja.classList.toggle('con',!!p.con);hoja.dataset.id=p.id;hoja.insertAdjacentHTML('afterbegin','<div class="h-capa">'+p.html+(p.tele?'<div class="h-cristal"></div>':'')+'</div>');
    gesto(hoja,p.id);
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
    caja.dataset.corte=CORTE[p.id]||'a';caja.dataset.oculto=OCULTO[p.id]||'';caja.classList.remove('cambia');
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
const trae=(...l)=>{for(const n of l)new Image().src=V+n+'.webp';};
  function precarga(){if(adelantado)return;adelantado=true;trae('0812-fondo-01','0812-gente-01','avatares-01','rasgado-01','ruido-01','apagon-01','escondidos-01','cristal-01','1305-fondo-01','1305-gente-01','1305-brasas-01','1840-fondo-01','1840-gente-01','2015-fondo-01','2015-gente-01','2015-piloto-01','2103-fondo-01','2103-mano-01','2150-fondo-01','2150-conductor-01','2230-fondo-01','carta-01');for(const f of ['800 20px Barlow18','900 40px Titular18','40px Sangre18'])document.fonts?.load?.(f).catch(()=>{});}
  return {intro,tele,kiosco,papel,final,imagenNota,abrir,avanzar,saltar,verExtra,cerrar,precarga,get abierta(){return !!estado;},get pagina(){return estado?estado.paginas[estado.i].id:null;},get indice(){return estado?estado.i:-1;}};
})();
