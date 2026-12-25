// 18Z · Equipo: las recogidas que cambian lo que hace el puño. MODULO COMPARTIDO.
//
// Lo usan el terremoto (D03), la parrilla (D04), la bazuca (D05) y el saco de lingotes (F02): cada una es una
// entrada de TIPOS con sus numeros, y `demo.js` solo conoce este contrato. Aquí
// vive la parte pura (numeros, geometría del cono, elección de objetivos) para que
// se pueda probar sin navegador ni dibujo; lo que toca al mundo vive en `demo.js`.
//
// Reglas que valen para todo el equipo:
//   · la primera recogida se toma sola al tocarla; sustituir pide E o el botón
//     contextual (nunca se pisa un equipo sin que la persona lo pida);
//   · J usa el objeto mientras esté puesto; K y la esquiva siguen libres;
//   · el tiempo es de JUEGO: pasos de simulación, así la pausa no lo gasta;
//   · al agotarse vuelve el puño, y hay que soltar y volver a pulsar J (para no
//     cargar el especial sin querer con el dedo que ya estaba abajo).
const Equipo=(()=>{
  // F02: treinta segundos de juego para las cuatro (pedido de Simón, 25 dic). Eran veinte: un guardado viejo sigue valiendo.
  const DURA=1800;
  const TIPOS={
    // Terremoto con espuma de granadina: mochila, manguera, espuma de centro marfil
    // y borde rosado. Mantener J rocía un cono: cada 12 pasos, 6 de daño y 7 de
    // empuje a los tres objetivos más próximos dentro del cono.
    terremoto:{
      nombre:'TERREMOTO',pasos:DURA,uso:'mantener',pulso:12,dano:6,empuje:7,objetivos:3,
      cono:{alcance:245,ancho0:14,ancho1:48},
      colores:{centro:'#fff6db',borde:'#ff8fb8',mochila:'#f4efe0'}
    },
    // Parrilla roja: delantal blanco «I ♥ PARRILLERO» y una parrilla con dos ruedas
    // que va 72 unidades DETRAS, sin colisión. Cada pulsación lanza un choripán
    // (vuelo de 30 pasos, alcance 325, 24 de daño, altura 256·t·(1−t)). Empieza con
    // dos, cocina uno más cada 48 pasos hasta tres. Sin choripanes no se retira:
    // espera la siguiente cocción.
    parrilla:{
      nombre:'PARRILLA',pasos:DURA,uso:'pulsar',inicial:2,max:3,coccion:48,
      vuelo:30,alcance:325,dano:24,alto:256,carro:72,
      colores:{centro:'#e0422c',borde:'#8f1d12',mochila:'#fff6db',letra:'#ff9a7a'}
    },
    // Bazuca de seis empanadas: tubo corto de cobre y empanada con repulgue dorado.
    // Seis lanzamientos separados por 33 pasos como mínimo; vuela a 540 por segundo
    // (9 por paso) y estalla ante el primer blanco o a los 440. El daño del estallido
    // baja con la distancia al centro: round(46 − 22·radio/88) hasta radio 88 inclusive.
    // No se cocina nada: se gasta lo que hay.
    bazuca:{
      nombre:'BAZUCA',pasos:DURA,uso:'pulsar',inicial:6,max:6,coccion:0,espera:33,
      vel:540,alcance:440,dano:46,menos:22,radio:88,
      colores:{centro:'#e6b04a',borde:'#c27a3a',mochila:'#d98f3a',letra:'#ffc06a'}
    },
    // F02 · Saco de lingotes de CODELKO: una mano lo sostiene por abajo y la otra saca y tira. Ocho lingotes, uno cada 30
    // pasos. El brazo lo suelta en el paso `suelta`, a `mano` unidades del cuerpo, y llega hasta 300 en arco corto. Al
    // primero le quita 34 y lo bota; de ahí rebota UNA vez, a uno solo de los que estén cerca, con 17.
    cobre:{
      nombre:'LINGOTES',pasos:DURA,uso:'pulsar',inicial:8,max:8,coccion:0,espera:30,
      vuelo:28,suelta:7,mano:40,alcance:300,dano:34,rebote:17,cerca:150,carril:60,salto:9,bota:.7,
      colores:{centro:'#e27b3a',borde:'#b9551f',mochila:'#f6efdf',letra:'#ffb067'}
    }
  };
  const nuevo=tipo=>{
    const T=TIPOS[tipo],eq={tipo,pasos:T.pasos,pulso:0,activo:false};
    if(T.uso==='pulsar'){eq.municion=T.inicial;eq.coccion=0;eq.pedido=0;eq.espera=0;}
    return eq;
  };
  // Daño del estallido de la bazuca a `radio` unidades del centro (0 fuera de 88).
  const danoBazuca=radio=>{
    const T=TIPOS.bazuca;
    return radio>T.radio?0:Math.round(T.dano-T.menos*radio/T.radio);
  };
  // Dónde va el lingote a `edad` pasos de pulsar: [cuánto avanzó, a qué altura]. Antes de soltarlo viaja en la mano.
  function arco(edad){
    const T=TIPOS.cobre,t=Math.min(1,Math.max(0,(edad-T.suelta)/(T.vuelo-T.suelta)));
    return [T.mano+(T.alcance-T.mano)*t,112*(1-t*t)+26*t*(1-t)];
  }
  // A quién rebota: el más próximo de los vivos, sin contar al que ya recibió. Uno o ninguno.
  function rebota(q,foes,ya){
    const T=TIPOS.cobre;
    return foes.filter(e=>e!==ya&&e.hp>0&&Math.abs(e.x-q.x)<=T.cerca&&Math.abs(e.y-q.y)<=T.carril)
      .sort((a,b)=>Math.hypot(a.x-q.x,a.y-q.y)-Math.hypot(b.x-q.x,b.y-q.y))[0]||null;
  }
  // Un paso de cocción. Con el tope lleno el reloj no corre; al vaciarse arranca de 0.
  // Devuelve true el paso en que se suma un choripán.
  function cocina(eq){
    const T=TIPOS[eq.tipo];
    if(!T.coccion)return false;               // la bazuca no cocina: gasta lo que trae
    if(eq.municion>=T.max){eq.coccion=0;return false;}
    if(++eq.coccion>=T.coccion){eq.coccion=0;eq.municion++;return true;}
    return false;
  }
  // Altura del proyectil a `edad` pasos de su vuelo: 256·t·(1−t), t de 0 a 1 (64 en el paso 15).
  function altura(tipo,edad){
    const T=TIPOS[tipo],t=Math.min(1,Math.max(0,edad/T.vuelo));
    return T.alto*t*(1-t);
  }
  // La parrilla va detrás de quien mira: cambia de lado al girar. Solo es dibujo.
  const carro=(tipo,yo)=>({x:yo.x-yo.face*TIPOS[tipo].carro,y:yo.y});
  // Semiancho LINEAL del cono a `dx` unidades del origen: ancho0 en la boca de la
  // manguera y ancho1 en el alcance máximo, sin salirse de esos límites.
  function semiancho(tipo,dx){
    const c=TIPOS[tipo].cono,t=Math.min(1,Math.max(0,dx/c.alcance));
    return c.ancho0+(c.ancho1-c.ancho0)*t;
  }
  // Los `objetivos` más próximos DENTRO del cono, delante de quien rocía. `z` es la
  // perspectiva de su profundidad: el alcance es el mismo brazo visto de más lejos,
  // igual que los golpes (ver `hondo()` en demo.js). A espaldas o fuera, cero.
  function objetivos(eq,yo,foes,z=1){
    const T=TIPOS[eq.tipo];
    return foes
      .map((e,i)=>({e,i,d:(e.x-yo.x)*yo.face}))
      .filter(o=>o.e.hp>0&&o.d>=0&&o.d<=T.cono.alcance*z
        &&Math.abs(o.e.y-yo.y)<=semiancho(eq.tipo,o.d/z)*z)
      .sort((a,b)=>a.d-b.d||a.i-b.i)
      .slice(0,T.objetivos)
      .map(o=>o.e);
  }
  /* ---------- LA CARGA: lo que se guarda del equipo (D07) ----------
     Solo enteros acotados y un numero de version; ningun objeto de la escena (ni el
     proyectil en vuelo, ni el pedido pendiente, ni el pulso). `guardable` convierte un
     equipo vivo en esa foto; `restaurar` la valida CON DUREZA y devuelve el equipo o
     null: un campo imposible tira la carga, nunca la salud ni el puntaje de la partida. */
  const ent=(x,a,b)=>Math.min(b,Math.max(a,Math.trunc(Number(x)||0)));
  function guardable(eq){
    if(!eq||!TIPOS[eq.tipo])return null;
    const T=TIPOS[eq.tipo],pulsa=T.uso==='pulsar';
    return {v:1,tipo:eq.tipo,
      municion:pulsa?ent(eq.municion,0,T.max||T.inicial):0,
      pasos:ent(eq.pasos,1,T.pasos),
      coccion:T.coccion?ent(eq.coccion,0,T.coccion-1):0,
      espera:T.espera?ent(eq.espera,0,T.espera):0};
  }
  function restaurar(o){
    if(!o||typeof o!=='object'||Array.isArray(o)||o.v!==1||!Object.hasOwn(TIPOS,o.tipo))return null;
    const T=TIPOS[o.tipo];
    for(const c of ['municion','pasos','coccion','espera'])if(!Number.isInteger(o[c]))return null;
    if(o.pasos<1||o.pasos>T.pasos)return null;
    if(T.uso==='mantener'){                          // el terremoto no lleva municion, cocina ni espera
      if(o.municion!==0||o.coccion!==0||o.espera!==0)return null;
    }else{
      const tope=T.max||T.inicial;
      if(o.municion<(T.coccion?0:1)||o.municion>tope)return null;   // la bazuca sin empanadas ya no existe
      if(T.coccion){
        if(o.coccion<0||o.coccion>=T.coccion||o.espera!==0)return null;
        if(o.municion>=T.max&&o.coccion!==0)return null;             // con el tope lleno no se cocina
      }else{
        if(o.coccion!==0||o.espera<0||o.espera>T.espera)return null;
      }
    }
    const eq=nuevo(o.tipo);
    eq.pasos=o.pasos;
    if(T.uso==='pulsar'){eq.municion=o.municion;eq.coccion=o.coccion;eq.espera=o.espera;}
    return eq;
  }
  // Foto limpia o nada: lo que se acepta de un guardado ajeno.
  const sanear=o=>guardable(restaurar(o));
  return {TIPOS,nuevo,semiancho,objetivos,cocina,altura,arco,rebota,carro,danoBazuca,guardable,restaurar,sanear};
})();
