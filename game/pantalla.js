"use strict";
/* ===================================================================
   LA PANTALLA NO SE AMPLIA

   QUE PASABA. Jugando con dos pulgares, el telefono leia los golpes
   seguidos del boton —abajo a la derecha— como «doble toque: ampliar».
   La pagina se agrandaba sobre ese rincon, el juego se achicaba
   persiguiendo el recorte (`fit()` seguia al area visible) y el
   navegador rehacia todas las capas a varias veces su tamano, hasta
   quedarse sin memoria: pantalla en blanco y cierre.

   La unica defensa era `touch-action`, que cada navegador cumple a su
   manera —hay reportes de Safari ampliando igual sobre botones de
   posicion absoluta, que son los nuestros— y que en la portada ni
   siquiera estaba: ahi dos dedos ampliaban hasta cinco veces.

   AHORA SON CUATRO DEFENSAS, y cada una alcanza sola:
     1. la pagina declara su escala fija (etiqueta `viewport`);
     2. el CSS niega todo gesto del navegador (`touch-action:none`);
     3. este archivo le quita al navegador el gesto ANTES de que lo
        interprete: dos dedos, el gesto propio de Safari, el doble
        toque, la lupa y el menu de pulsacion larga;
     4. y si aun asi quedara ampliada, la devuelve a su tamano. Si el
        telefono no deja, avisa: el juego se pausa y no pelea a ciegas.

   Lo que se deja pasar: el clic normal de los botones de menu, el
   desplazamiento de las ventanas que lo necesitan (`dialog`) y el zoom
   del computador (Ctrl y +), que no toca nada de esto.
   =================================================================== */
const Pantalla=(()=>{
  const vv=window.visualViewport, meta=document.querySelector('meta[name=viewport]');
  const FIJA='width=device-width,initial-scale=1,minimum-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover';      // la misma de inicio.html
  const escala=()=>vv&&vv.scale||1;
  let ajuste=false;
  const ampliada=()=>ajuste||escala()>1.01;
  const activa={capture:true,passive:false};
  const frena=e=>{if(e.cancelable)e.preventDefault();};
  /* Con la pagina ya ampliada los dos dedos se devuelven: son la forma
     que tiene la persona de volverla a su tamano. */
  const dos=e=>{if(!ampliada())frena(e);};

  // El gesto propio de Safari (no existe en otros navegadores).
  for(const t of ['gesturestart','gesturechange','gestureend'])document.addEventListener(t,dos,activa);

  /* Los mandos escuchan el puntero, no el clic: se le puede quitar el
     toque entero al navegador. Un boton de menu si necesita su clic. */
  const MANDO='#pad,#hit,#kick,#dodge,#jump,#grab,#equip,#fight';      // #pause y #mirar no: actuan al soltar y esperan su clic
  const PULSABLE='button,a,input,label,select,textarea,dialog,[role=dialog]';      // una lectura se pasa tocando en cualquier parte: toda ella es boton
  const nodo=t=>t&&t.nodeType===1?t:t&&t.parentElement;
  const libre=t=>{const n=nodo(t);return !n||!!n.closest(MANDO)||!n.closest(PULSABLE);};
  const rueda=t=>{const n=nodo(t);return !!(n&&n.closest('dialog'));};
  const inicio=new Map();
  let anterior=-1e9;
  document.addEventListener('touchstart',e=>{
    for(const q of e.changedTouches)inicio.set(q.identifier,[q.clientX,q.clientY]);
    if(e.touches.length>1)dos(e);
    else if(libre(e.target))frena(e);
  },activa);
  document.addEventListener('touchmove',e=>{
    if(e.touches.length>1||(e.scale&&e.scale!==1))dos(e);
    else if(!rueda(e.target))frena(e);
  },activa);
  /* EL DOBLE TOQUE se corta en el segundo: se le niega al navegador y el
     boton recibe su clic de todas formas, para que tocar rapido un menu
     no pierda pulsaciones. `detail:1` y `pointerType` lo hacen igual al
     clic verdadero: quien ya actuo al apoyar no actua dos veces. */
  document.addEventListener('touchend',e=>{
    const seguido=e.timeStamp-anterior<450, q=e.changedTouches[0], desde=q&&inicio.get(q.identifier);
    anterior=e.timeStamp;
    for(const c of e.changedTouches)inicio.delete(c.identifier);
    if(!e.touches.length)inicio.clear();
    if(!seguido||!e.cancelable)return;
    const intacto=!e.defaultPrevented;
    e.preventDefault();
    if(!intacto||!desde||e.touches.length||libre(e.target))return;
    if(Math.hypot(q.clientX-desde[0],q.clientY-desde[1])>12)return;
    const n=nodo(e.target), b=n.closest('button,input,select,textarea');
    if(b&&b.disabled)return;
    n.dispatchEvent(new PointerEvent('click',{bubbles:true,cancelable:true,composed:true,view:window,detail:1,
      pointerType:'touch',clientX:q.clientX,clientY:q.clientY}));
  },activa);
  document.addEventListener('touchcancel',e=>{for(const c of e.changedTouches)inicio.delete(c.identifier);},{capture:true,passive:true});
  // Pulsacion larga: ni lupa, ni menu, ni seleccion, ni arrastre de imagenes. Con raton el menu sigue siendo suyo.
  const dedo=matchMedia('(pointer:coarse)');
  document.addEventListener('contextmenu',e=>{if(dedo.matches)frena(e);},activa);
  for(const t of ['dblclick','selectstart','dragstart'])document.addEventListener(t,e=>{if(!rueda(e.target))frena(e);},activa);

  /* LA ULTIMA RED. Volver a escribir la misma etiqueta NO devuelve la escala (medido: seguia en 3 y en 5). Lo que la
     devuelve es mover los limites un instante —el navegador tiene que acomodarse a ellos— y dejarlos otra vez en 1.
     Mientras dura cuenta como ampliada, para que nadie tome medidas de una pagina a medio camino. */
  let intentos=0, espera=0;
  function normaliza(){
    if(!meta||ajuste)return;
    ajuste=true;
    meta.content='width=device-width,initial-scale=.99,minimum-scale=.99,maximum-scale=.99';
    const fin=()=>{if(!ajuste)return;meta.content=FIJA;ajuste=false;dispatchEvent(new Event('resize'));setTimeout(vigila,120);};
    requestAnimationFrame(()=>requestAnimationFrame(fin));
    setTimeout(fin,400);      // con la pagina oculta no hay cuadros
  }
  function vigila(){
    if(ajuste||espera||!dedo.matches)return;
    if(!ampliada()){intentos=0;return;}
    espera=setTimeout(()=>{
      espera=0;
      if(!ampliada()){intentos=0;return;}
      if(intentos++<3)normaliza();
      else if(intentos===4)dispatchEvent(new Event('pantalla-ampliada'));
    },90);
  }
  if(vv){vv.addEventListener('resize',vigila);vv.addEventListener('scroll',vigila);}
  addEventListener('pageshow',vigila);
  vigila();
  return {FIJA,get ampliada(){return ampliada();},normaliza,vigila};
})();
