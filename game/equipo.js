// 18Z · Equipo: las recogidas que cambian lo que hace el puño. MODULO COMPARTIDO.
//
// Lo usan el terremoto (D03), la parrilla (D04) y la bazuca (D05): cada una es una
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
  const TIPOS={
    // Terremoto con espuma de granadina: mochila, manguera, espuma de centro marfil
    // y borde rosado. Mantener J rocía un cono: cada 12 pasos, 6 de daño y 7 de
    // empuje a los tres objetivos más próximos dentro del cono.
    terremoto:{
      nombre:'TERREMOTO',pasos:1200,uso:'mantener',pulso:12,dano:6,empuje:7,objetivos:3,
      cono:{alcance:245,ancho0:14,ancho1:48},
      colores:{centro:'#fff6db',borde:'#ff8fb8',mochila:'#f4efe0'}
    }
  };
  const nuevo=tipo=>({tipo,pasos:TIPOS[tipo].pasos,pulso:0,activo:false});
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
  return {TIPOS,nuevo,semiancho,objetivos};
})();
