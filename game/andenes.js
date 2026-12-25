// 18Z · Los andenes pintados del Metro. Cada estación es una franja de 990 × 282 que se repite; con el tren detenido, x = 0 calza con la pantalla.
// Las hojas y FILAS las escribe `python3 arte/maquetas/ramadas/armar.py metro <carpeta>`. No editar a mano entre las marcas.
const Andenes=(()=>{
  /*andenes*/const FILAS={"baquedano":2,"ucatolica":358,"slucia":714,"uchile":1070,"moneda":1426,"heroes":1782,"heroes2":2,"toesca":358,"parque":714};/*fin*/
  const ANCHO=990,ALTO=282,ARRIBA=100,PX=1.25;
  const LETRERO=231;                                      // el nombre va en la pared, abajo de cada ventana: arriba lo tapan las correas
  function letrero(c,x,y,nombre,linea){
    const w=148,col=linea===1?'#e22640':'#ffd100';
    c.fillStyle='#0b0d18';c.fillRect(x-w/2-2,y-2,w+4,33);c.fillStyle='#1a1e2e';c.fillRect(x-w/2,y,w,29);c.fillStyle=col;c.fillRect(x-w/2,y+25,w,4);
    c.beginPath();c.arc(x-w/2+14,y+12.5,9.5,0,7);c.fill();c.textAlign='center';c.font='700 14px '+LETRA;c.fillStyle=linea===1?'#fff':'#14141c';c.fillText(linea,x-w/2+14,y+17.5);
    c.font='700 17px '+LETRA;c.textAlign='left';c.fillStyle='#fff';c.fillText(nombre,x-w/2+29,y+18.5,w-35);
  }
  // `off`: dónde cae el inicio de la franja. Se dibuja solo entre `xa` y `xb`, y entre los extremos del andén cuando se ven (medidos desde `off`).
  function pinta(c,hoja,id,off,xa,xb,nombre,linea,ini=-1e9,fin=1e9){
    const fila=FILAS[id];if(!hoja||fila===undefined)return false;
    const a=Math.max(xa,off+ini),b=Math.min(xb,off+fin);if(b<=a)return true;
    c.save();c.beginPath();c.rect(a,ARRIBA-4,b-a,ALTO+4);c.clip();
    if(linea===2){c.fillStyle='#1b1c2c';c.fillRect(a,ARRIBA-4,b-a,5);}
    for(let k=Math.floor((a-off)/ANCHO);off+k*ANCHO<b;k++)c.drawImage(hoja,0,fila,ANCHO*PX+1,ALTO*PX-.5,off+k*ANCHO,ARRIBA,ANCHO+.8,ALTO);
    for(let k=Math.floor((a-off-90)/330);off+k*330-90<b;k++)letrero(c,off+k*330+315,LETRERO,nombre,linea);
    c.restore();return true;
  }
  return {pinta,FILAS,ANCHO};
})();
