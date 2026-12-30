// 18Z · La apertura, 36,25 segundos (B165). Se maneja como un video: play, pause, currentTime. Encargo de Codex: arte/entregas/intro-agua/pulso/CLAUDE-INTRO.md.
// Cuenta una sola historia y se entiende sin sonido: algo cae al río, el agua llega a la llave, quien la toma se convierte, y el contagio llega a la Alameda.
//
// UN SOLO RELOJ, en segundos, desde la primera muestra de la canción. El cuadro es la parte entera de 60 veces ese tiempo y de él sale TODO: `pinta(g, cuadro, W)` no guarda nada
// de un cuadro para otro. Por eso da lo mismo saltarse cuadros, volver de otra aplicación o ir a 30: el corte cae donde cae la música. De esta misma función sale el video que se
// descarga (`arte/maquetas/intro-pulso/exporta.py`): no hay dos montajes.
//
//      0  el volantín sobre Santiago; se corta en 150        1500  la primera tanda de seis reacciones
//    225  el Mapocho; el papel toca el agua en 300           1650  la segunda
//    450  la llave: el oficinista toma; el verde en 600      1800  todos juntos; la gota se junta arriba y cae en 1913
//    675  le falta el aire y se convierte; completo en 748   1950  golpe chico de agua
//    825  estira la mano, y se abre la foto                  2025  el rayo toca el charco, y del agua sale el título
//    975  la Alameda y sus tres noticias (un clip)           2175  fin
// Coordenadas: un lienzo de 1280 x 540. En pantallas más angostas se corta por los lados, menos lo que va corrido o repartido (`aire`).
const Intro=(()=>{
  /*piezas*/const P={"asta":["santiago",0,0,10,742,47.2,45.2,6.4,494.8],"tejados":["santiago",14,0,2176,445,0.0,278.4,1280.0,261.6],"bandera":["santiago",0,746,467,333,47.24,43.73,311.52,221.76],"volantin":["santiago",471,746,284,286,5.25,4.75,189.5,190.5],"tubo":["santiago",759,746,521,238,738.4,239.2,347.2,158.8],"mojado":["santiago",1284,746,249,136,0.0,20.19,165.75,90.52],"piedras-i":["santiago",1537,746,245,107,0.0,409.2,163.6,71.6],"tarro":["santiago",1786,746,218,94,12.32,35.27,145.14,62.9],"piedras-d":["santiago",0,1083,207,73,1142.0,432.0,138.0,48.8],"estrella":["santiago",211,1083,79,67,0.0,0.0,52.67,44.67],"agua0":["agua",0,0,1280,212,0,328.0,1280,212.0],"agua1":["agua",1284,0,1280,212,0,328.0,1280,212.0],"agua2":["agua",0,216,1280,212,0,328.0,1280,212.0],"agua3":["agua",1284,216,1280,212,0,328.0,1280,212.0],"giro1":["oficinista",0,0,717,782,120.0,33.0,717.0,782.0],"o3-torso":["oficinista",721,0,698,769,87.6,25.2,465.2,512.4],"giro0":["oficinista",1423,0,742,767,111.0,48.0,742.0,767.0],"o2-torso":["oficinista",0,786,742,751,72.8,36.8,494.8,500.8],"alcance":["oficinista",746,786,590,734,0.0,14.0,590.0,734.0],"o1-torso":["oficinista",1340,786,690,566,14.4,160.0,460.0,377.6],"o3-brazo":["oficinista",2034,786,305,407,134.8,255.2,203.2,271.6],"o2-brazo":["oficinista",0,1541,358,385,136.0,255.2,238.4,256.4],"o1-cabeza":["oficinista",362,1541,397,359,360.8,99.6,264.8,239.6],"o1-brazo":["oficinista",763,1541,503,197,134.8,404.8,335.2,131.2],"brazo-verde":["oficinista",1270,1541,503,197,134.8,404.8,335.2,131.2],"mano":["oficinista",1777,1541,219,139,4.0,254.0,219.0,139.0],"ojo-entre":["oficinista",2000,1541,101,116,530.0,185.6,67.2,77.2],"ojo-cerrado":["oficinista",2105,1541,101,116,530.0,185.6,67.2,77.2],"pareja":["pareja",0,0,1243,845,304.8,117.6,621.6,422.4],"quiosco":["pareja",1247,0,384,810,0.0,0.0,256.0,540.0],"guirnalda":["pareja",0,849,1536,206,256.0,0.8,1024.0,137.6],"corona":["gota",0,0,703,375,-354.0,-317.0,703.0,375.0],"cae":["gota",707,0,100,194,-101.0,-386.0,200.0,388.0],"muro":["gota",0,379,1920,154,0.0,125.6,1280.0,102.8],"charco":["gota",0,537,667,127,-373.0,-74.0,741.0,141.0],"toca":["gota",671,537,247,81,-207.0,-81.0,412.0,135.0]};/*fin*/
  /*pistas*/const M={"ciudad":[[0,1.016,0,-5.0,-2.0],[14,1.0194,0,-7.3,-3.7],[28,1.0228,0,-9.6,-5.4],[42,1.0275,0,-12.9,-7.8],[56,1.0361,0,-19.2,-12.8],[70,1.0483,0,-28.3,-20.0],[84,1.0635,0,-39.7,-29.0],[98,1.0812,0,-53.1,-39.7],[112,1.1008,0,-68.0,-51.6],[126,1.1219,0,-84.0,-64.3],[140,1.1438,0,-100.7,-77.6],[154,1.166,0,-117.5,-91.1],[168,1.188,0,-134.3,-104.4],[182,1.2093,0,-150.4,-117.4],[196,1.2293,0,-165.6,-129.4],[210,1.2474,0,-179.3,-140.4],[224,1.2633,0,-191.2,-149.9]],"tejados":[[0,1.11,0,-7.9,-54.4],[14,1.1144,0,-15.3,-56.7],[28,1.1187,0,-22.7,-59.0],[42,1.1253,0,-32.6,-62.6],[56,1.1393,0,-51.0,-70.2],[70,1.16,0,-76.9,-81.3],[84,1.1862,0,-109.2,-95.5],[98,1.2171,0,-146.8,-112.2],[112,1.2515,0,-188.4,-130.8],[126,1.2886,0,-233.1,-148.4],[140,1.3273,0,-279.6,-156.8],[154,1.3666,0,-326.9,-157.0],[168,1.4056,0,-373.6,-151.0],[182,1.4431,0,-418.8,-140.3],[196,1.4782,0,-461.2,-127.1],[210,1.5099,0,-499.9,-112.8],[224,1.537,0,-533.3,-99.7]],"rio":[[225,1.0,0,0.0,0.0],[239,1.0006,0,-0.4,-0.2],[253,1.0026,0,-1.7,-1.0],[267,1.0056,0,-3.8,-2.2],[281,1.0096,0,-6.4,-3.8],[295,1.0141,0,-9.4,-5.6],[309,1.019,0,-12.7,-7.5],[323,1.0242,0,-16.1,-9.6],[337,1.0293,0,-19.5,-11.6],[351,1.0342,0,-22.8,-13.5],[365,1.0387,0,-25.8,-15.3],[379,1.0424,0,-28.3,-16.8],[393,1.0626,0,-49.0,-22.9],[407,1.1336,0,-125.5,-43.4],[421,1.2326,0,-233.2,-71.7],[435,1.3345,0,-344.3,-100.9],[449,1.4146,0,-431.7,-123.7]],"llave":[[450,1.02,0,-18.0,-9.0],[464,1.0222,0,-20.0,-9.8],[478,1.0328,0,-29.5,-13.4],[492,1.0506,0,-45.4,-19.5],[506,1.0739,0,-66.3,-27.5],[520,1.101,0,-90.5,-36.8],[534,1.1204,0,-107.9,-43.5],[548,1.1347,0,-120.7,-48.4],[562,1.1491,0,-133.6,-53.3],[576,1.1634,0,-146.4,-58.2],[590,1.1772,0,-158.7,-62.9],[604,1.1931,0,-173.0,-68.4],[618,1.2138,0,-191.6,-75.5],[632,1.2308,0,-206.8,-81.4],[646,1.2431,0,-217.7,-85.6],[660,1.2493,0,-223.3,-87.7],[674,1.2499,0,-223.9,-87.9],[688,1.3077,0,-233.9,-83.6],[702,1.3302,0,-247.8,-85.5],[716,1.3628,0,-267.4,-87.9],[730,1.4008,0,-288.9,-90.4],[744,1.4392,0,-308.7,-92.3],[758,1.4734,0,-323.2,-92.9],[772,1.4985,0,-328.9,-93.0],[786,1.5098,0,-294.1,-93.0],[800,1.5055,0,-211.9,-92.9]],"foto":[[814,3.3639,0,-2050.9,-753.6],[826,3.1774,0,-1887.0,-691.4],[838,2.9322,0,-1675.3,-612.5],[850,2.6476,0,-1430.9,-520.2],[862,2.3417,0,-1167.9,-421.1],[874,2.0312,0,-900.0,-321.2],[886,1.7345,0,-642.5,-227.0],[898,1.4712,0,-412.6,-144.8],[910,1.2626,0,-229.4,-80.5],[922,1.1307,0,-113.0,-40.2],[934,1.0959,0,-82.5,-29.5],[946,1.0981,0,-84.6,-29.9],[958,1.0982,0,-84.8,-30.0],[970,1.0982,0,-84.8,-30.0]],"torso":[[450,0.9484,-13.99,76.9,52.7],[457,0.9481,-13.93,98.4,52.7],[464,0.9507,-13.44,125.3,54.4],[471,0.9544,-12.21,158.6,58.1],[478,0.9606,-10.53,194.5,63.7],[485,0.9679,-8.47,230.6,71.0],[492,0.9769,-6.25,263.8,79.5],[499,0.9874,-3.98,291.0,88.8],[506,0.9992,-1.81,309.4,98.2],[513,1.0118,0.12,323.7,106.8],[520,1.0243,1.7,334.3,113.6],[527,1.0353,2.56,338.3,117.1],[534,1.0418,2.89,338.4,117.6],[541,1.0488,3.03,336.3,116.7],[548,1.0556,2.98,332.5,115.4],[555,1.0626,3.0,328.9,113.8],[562,1.069,2.99,325.3,112.5],[569,1.0751,3.02,322.1,111.2],[576,1.0812,3.01,318.6,109.9],[583,1.088,3.0,315.1,108.5],[590,1.0942,3.02,311.8,107.1],[597,1.1004,3.02,308.5,105.9],[604,1.109,3.02,303.9,104.0],[611,1.1194,3.02,298.5,101.8],[618,1.129,3.01,293.4,99.7],[625,1.1368,3.04,289.3,97.9],[632,1.144,3.01,285.2,96.6],[639,1.151,3.01,281.7,94.9],[646,1.1553,3.04,279.3,94.0],[653,1.1585,3.03,277.3,93.4],[660,1.1609,2.45,266.8,89.8],[668,1.162,-3.79,166.0,59.3],[671,1.1617,-6.71,119.9,47.1],[674,1.162,-9.34,79.1,37.4]],"cabeza":[[450,0.948,-2.01,116.3,-42.6],[457,0.9471,-1.92,138.3,-42.9],[464,0.9508,-2.01,163.1,-36.6],[471,0.9538,-2.2,192.8,-21.7],[478,0.9608,-4.39,215.0,14.4],[485,0.9679,-8.05,231.9,67.4],[492,0.9758,-12.92,243.5,135.1],[499,0.9866,-18.39,249.1,211.0],[506,0.9977,-23.8,250.4,287.8],[513,1.0116,-28.92,251.2,361.4],[520,1.0247,-33.08,253.6,422.5],[527,1.0351,-35.22,254.0,456.3],[534,1.0411,-35.97,253.0,468.3],[541,1.0473,-35.94,249.6,470.3],[548,1.0545,-36.0,245.5,472.0],[555,1.0616,-36.0,241.1,472.9],[562,1.0688,-35.99,236.6,473.6],[569,1.0756,-36.0,232.5,474.6],[576,1.0821,-35.9,228.3,474.4],[583,1.0875,-35.77,224.7,473.8],[590,1.0953,-36.02,220.4,477.2],[597,1.102,-36.0,216.3,477.9],[604,1.1091,-36.0,211.9,478.7],[611,1.1194,-36.03,205.6,480.4],[618,1.1285,-36.02,199.9,481.4],[625,1.1379,-36.08,194.3,483.1],[632,1.1434,-36.05,190.7,483.5],[639,1.1497,-35.98,186.8,483.5],[646,1.1544,-35.97,183.8,483.9],[653,1.1588,-35.9,181.0,483.8],[660,1.161,-34.88,172.7,465.2],[668,1.162,-22.0,108.8,242.2],[671,1.1609,-15.82,89.2,137.8],[674,1.1623,-10.42,75.1,47.7]],"o2":[[675,1.3987,4.59,103.3,-50.7],[678,1.3987,2.76,95.7,-27.4],[681,1.3984,1.65,91.5,-12.8],[684,1.3984,0.99,89.1,-7.5],[687,1.3985,0.6,87.7,-8.3],[690,1.3985,0.35,86.8,-11.6],[693,1.3988,0.04,85.8,-12.7],[696,1.3986,-0.53,84.4,-7.0],[699,1.3987,-1.28,82.8,1.7],[702,1.3988,-2.17,80.9,11.8],[705,1.3985,-3.12,79.4,22.4],[708,1.3989,-4.06,78.1,32.6]],"giro0":[[709,0.9274,-4.36,66.6,34.3],[712,0.9273,-5.18,66.1,43.5],[715,0.9272,-5.83,66.3,50.6],[718,0.9275,-6.21,67.1,54.5],[721,0.9282,-6.27,67.9,54.6],[724,0.9292,-5.96,68.9,50.3],[727,0.9308,-5.36,70.0,42.7]],"giro1":[[728,0.9315,-5.09,222.3,48.5],[732,0.934,-3.91,224.4,37.5],[736,0.9369,-2.6,226.5,26.0],[740,0.9405,-1.36,228.2,15.8],[744,0.9443,-0.39,229.1,8.8],[747,0.9472,0.02,228.9,6.8]],"o3":[[748,1.431,0.0,235.1,17.1],[752,1.437,-0.0,233.1,20.2],[756,1.4431,0.01,231.4,22.9],[760,1.4492,-0.0,229.8,25.5],[764,1.4554,-0.0,228.1,27.2],[768,1.461,-0.03,226.2,28.6],[772,1.4668,-0.73,221.9,35.9],[776,1.4714,-2.24,216.0,51.1],[780,1.4753,-4.45,209.4,73.0],[784,1.4785,-7.21,203.9,100.6],[788,1.4805,-10.41,200.4,133.2],[792,1.4813,-13.9,199.6,169.3],[796,1.4812,-17.55,201.8,207.6],[800,1.4788,-21.24,207.4,246.8],[804,1.4713,-24.83,217.3,285.0],[808,1.4592,-28.19,230.4,320.4],[812,1.4427,-31.18,245.6,351.2],[816,1.4225,-33.69,261.3,375.9],[820,1.3982,-35.57,276.8,393.2],[824,1.3708,-36.69,291.3,402.0]],"alcance":[[825,1.2539,-0.0,641.9,77.9],[837,1.1591,0.01,659.8,95.5],[849,1.0486,-0.02,680.8,116.1],[861,0.9293,0.0,704.2,137.9],[873,0.8075,-0.0,728.6,159.7],[885,0.6903,0.01,752.5,180.0],[897,0.5858,0.01,774.4,197.5],[909,0.5017,0.01,792.6,211.2],[921,0.4471,0.02,804.9,219.6],[933,0.4304,-0.02,809.3,221.6],[945,0.4312,0.0,809.8,221.0],[957,0.4315,0.0,809.8,221.0],[969,0.4314,0.01,809.9,221.0]],"pareja":[[824,3.08,0,-2420,-424],[830,2.97,0,-2278,-420],[836,2.85,0,-2138,-416],[842,2.71,0,-2002,-406],[850,2.53,0,-1757,-378],[858,2.335,0,-1530,-337],[866,2.1422,0,-1220.4,-308.8],[878,1.8441,0,-839.4,-242.4],[890,1.5661,0,-518.9,-169.8],[902,1.328,0,-277.5,-99.2],[914,1.1503,0,-118.7,-47.3],[926,1.0523,0,-32.2,-18.7],[938,1.0414,0,-22.2,-16.1],[950,1.0423,0,-22.9,-16.6],[962,1.042,0,-22.7,-16.4],[974,1.0426,0,-23.1,-16.7]],"quiosco":[[916,1.0894,0,-80.4,-26.5],[928,1.0059,0,-4.3,-1.7],[940,1.0001,0,1.0,-0.0],[952,1.0001,0,1.0,-0.0],[964,1.0,0,1.0,0.0]]};/*fin*/
  const FPS=60,N=2175,DURA=N/FPS*1000,VERDE='#73D811',CLIP=[975,1500],SUELO=464,LOGO=[704,418.5];
  const V='-03',FONDOS=['ciudad','rio','llave','foto','junta'],HOJAS=['santiago','agua','oficinista','pareja','gota'];
  let im={};      // nombre -> dibujo ya abierto
  /* ---------- lo de siempre ---------- */
  const lim=(v,a=0,b=1)=>v<a?a:v>b?b:v,paso=(f,a,b)=>lim((f-a)/(b-a)),suave=t=>t*t*(3-2*t),mez=(a,b,t)=>a+(b-a)*t,sale=t=>1-(1-t)*(1-t)*(1-t),TAU=6.2832;
  const azar=n=>{const s=Math.sin(n*127.1+311.7)*43758.5453;return s-Math.floor(s);};      // siempre el mismo para el mismo número: el cuadro 400 es igual todas las veces
  // Una pista son claves [cuadro, ...valores]. Entre clave y clave pasa una curva suave; fuera de las puntas se sostiene.
  function pista(K,f){
    let i=0;const n=K.length;if(f<=K[0][0])return K[0].slice(1);if(f>=K[n-1][0])return K[n-1].slice(1);while(K[i+1][0]<f)i++;
    const a=K[i],b=K[i+1],h=b[0]-a[0],t=(f-a[0])/h,p=K[i-1]||a,q=K[i+2]||b,o=[];
    for(let j=1;j<a.length;j++){const d=(b[j]-a[j])/h,m=p===a?d:lado((a[j]-p[j])/(a[0]-p[0]),d),r=q===b?d:lado(d,(q[j]-b[j])/(q[0]-b[0])),u=t*t,w=u*t;o.push((2*w-3*u+1)*a[j]+(w-2*u+t)*h*m+(3*u-2*w)*b[j]+(w-u)*h*r);}
    return o;
  }
  const lado=(a,b)=>a*b<=0?0:2*a*b/(a+b);      // pendiente que nunca se pasa de largo: un objeto quieto no se adelanta ni rebota solo
  const rad=g=>g*Math.PI/180,OJO=(s,x,y,X,Y)=>[s,0,X-x*s,Y-y*s];
  function con(g,[s,r,x,y],a,fn){g.save();if(a<1)g.globalAlpha*=a;g.translate(x,y);if(r)g.rotate(rad(r));g.scale(s,s);fn(g);g.restore();}
  function pieza(g,n){const p=P[n],q=im[p[0]];if(q)g.drawImage(q,p[1],p[2],p[3],p[4],p[5],p[6],p[7],p[8]);}
  const fondo=(g,n)=>{if(im[n])g.drawImage(im[n],0,0,1280,540);};
  const pone=(g,n,T,a=1)=>a>0&&con(g,T,a,()=>pieza(g,n));
  const gira=([s,r,x,y],px,py,d)=>{const a=rad(r),b=rad(r+d);return [s,r+d,x+s*(px*Math.cos(a)-py*Math.sin(a)-px*Math.cos(b)+py*Math.sin(b)),y+s*(px*Math.sin(a)+py*Math.cos(a)-px*Math.sin(b)-py*Math.cos(b))];};      // gira la pieza alrededor de un punto suyo (el codo)
  const punto=([s,r,x,y],px,py)=>{const a=rad(r);return [x+s*(px*Math.cos(a)-py*Math.sin(a)),y+s*(px*Math.sin(a)+py*Math.cos(a))];};
  const ovalo=(g,x,y,rx,ry)=>{g.beginPath();g.ellipse(x,y,Math.max(.1,rx),Math.max(.1,ry),0,0,TAU);};

  /* ---------- 0 · Santiago ---------- */
  // El volantín: [cuadro, x, y, ancho, inclinación]. Hasta el corte del hilo se balancea en el viento; después manda la gravedad, frenada por el papel. En 225 la cámara baja al
  // puente y el papel queda más cerca: cambia de tamaño EN el corte, no después, y llega con la misma inclinación.
  const VUELO=[[0,886.9,134.8,191.6,-2.5],[12,901.6,120.5,193.1,2.4],[30,918.9,109.5,196.2,5.1],[42,930.4,112,197.5,2.6],[54,941.2,122.1,197.5,-2.1],[66,951.8,136.3,196.4,-6.7],[84,968.1,154.5,194,-10],[96,973.2,150,192.5,-8],[108,976,149,191,-3.5],[126,988,137.5,190,4],[138,991.8,122.8,190,5.6],[150,992,117,190,2.8],[158,989,115.5,187,-1.2],[168,975,121,180,-6.5],[180,951,141,162,-12],[192,924,168,138,-14.6],[202,905,192,119,-14.6],[210,890,212,105,-13.6],[218,871,245,95,-11.4],[224,854,279,86,-9]];
  const BAJA=[[225,848,286,130,-9],[234,818,296.5,135,-3],[245,768,306.5,140,4.5],[256,728,315,143,5.5],[270,694,325,144.5,-1],[286,664,333.5,145.5,-3.5],[300,647,339,146,2]];
  function volantin(g,x,y,ancho,r,f,temblor){      // `ancho`: el de la pieza entera, como lo pide el encargo
    g.save();g.translate(x,y);g.rotate(rad(r));const k=ancho/200;g.scale(k*(1+temblor*.012*Math.sin(f*.61)),k*(1-temblor*.014*Math.sin(f*.47+1)));g.transform(1,temblor*.012*Math.sin(f*.38),temblor*.02*Math.sin(f*.33+.6),1,0,0);g.translate(-100,-100);pieza(g,'volantin');g.restore();
  }
  const punta=(x,y,ancho,r)=>[x-Math.sin(rad(r))*ancho*.475,y+Math.cos(rad(r))*ancho*.475];
  function cuerda(g,p,k=1){for(const [w,c] of [[3.6*k,'#1a1423'],[1.7*k,'#fff3a6']]){g.beginPath();g.moveTo(p[0],p[1]);g.bezierCurveTo(p[2],p[3],p[4],p[5],p[6],p[7]);g.lineWidth=w;g.strokeStyle=c;g.lineCap='round';g.stroke();}}
  function santiago(g,f,W){
    const c=pista(M.ciudad,f),t=pista(M.tejados,f),corre=Math.max(0,(1280-W)/2-24);con(g,[c[0],0,c[2],c[3]],1,()=>fondo(g,'ciudad'));
    const [x,y,a,r]=pista(VUELO,f),[px,py]=punta(x,y,a,r),h=Math.max(0,f-150);
    if(h<46){      // el hilo que va a la mano de alguien, abajo: al cortarse se recoge y cae
      const u=h/60,d=1-.5*u,ya=h?117+90+8+1500*u*u*.6:py,xa=h?983-30*u:px;cuerda(g,[xa,ya,xa+6+3*Math.sin(f*.05),ya+110*d,936,ya+190,970-c[2]*0-20,560+ya*.2]);
    }
    pone(g,'tejados',[t[0],0,t[2],t[3]]);
    // la bandera flamea por tiras: la tela se mueve más mientras más lejos del asta, y no se ve doble
    const B=pista([[0,0,0,1],[40,-2,-1,1],[60,-17,-9,1.02],[75,-37,-12,1.03],[100,-72,-20,1.05],[125,-113,-28,1.08],[150,-155,-37,1.11],[175,-197,-46,1.14],[200,-238,-55,1.17],[224,-272,-63,1.19]],f);
    con(g,[B[2],0,B[0]+corre,B[1]],1,()=>{pieza(g,'asta');const p=P.bandera,q=im[p[0]],n=64;if(q)for(let i=0;i<n;i++){const u=i/n,s=Math.sin(f*.115-u*5.2),dy=s*13*u,k=1+.045*u*Math.cos(f*.115-u*5.2);g.drawImage(q,p[1]+p[3]*u,p[2],p[3]/n+2.4,p[4],p[5]+p[7]*u*(.985+.012*Math.sin(f*.08)),p[6]+dy-(k-1)*p[8]/2,p[7]/n+1,p[8]*k);}});
    if(h){const b=pista([[150,0,6],[160,7,17],[172,15,19],[190,20,13],[224,16,8]],f);cuerda(g,[px,py,px+b[0]*.4,py+b[1],px+b[0],py+b[1]*1.4,px+b[0]*1.7+3*Math.sin(f*.21),py+b[1]*1.2-4],a/200);}
    volantin(g,x,y,a,r,f,1);
    if(f>=150&&f<168){const u=(f-150)/18;g.save();g.translate(983,212);g.rotate(rad(-12+26*u));const k=(u<.3?mez(.4,1.35,u/.3):mez(1.35,.3,(u-.3)/.7));g.scale(k,k);g.globalAlpha=1-u*u*u;g.translate(-26,-22);pieza(g,'estrella');g.restore();}
  }

  /* ---------- 225 · El Mapocho ---------- */
  function rio(g,f){
    const c=pista(M.rio,f),t=(f-225)/FPS;
    con(g,[c[0],0,c[2],c[3]],1,()=>{
      fondo(g,'rio');const k=(f-225)/11.2,i=Math.floor(k)%4,q=k%1;pieza(g,'agua'+i);g.globalAlpha=suave(q);pieza(g,'agua'+(i+1)%4);g.globalAlpha=1;
      // el tambor flota y se mece
      g.save();g.translate(414-2*t,352+1.6*Math.sin(t*2.7));g.rotate(rad(Math.sin(t*2.1+4.2)));g.translate(-85,-68);pieza(g,'tarro');g.restore();
      for(const n of ['piedras-i','piedras-d','tubo'])pieza(g,n);
      // el vertido: brillos que recorren la curva del chorro, y las ondas que abre donde cae
      const X=u=>1016-108*u,Y=u=>286+16*u+75*u*u;g.lineCap='round';
      for(let j=0;j<11;j++){const u=((t/.44+azar(j)*7)%1),e=(azar(j+40)-.5)*(13+9*u),l=.05+.05*azar(j+9);g.beginPath();g.moveTo(X(u),Y(u)+e);g.lineTo(X(Math.min(1,u+l)),Y(Math.min(1,u+l))+e);g.lineWidth=2+1.6*azar(j+3);g.strokeStyle=j%3?'#C9FF5C':'#2F9A0A';g.globalAlpha=.75*Math.sin(Math.PI*u);g.stroke();}
      for(let j=0;j<3;j++){const u=(t*.9+j/3)%1;ovalo(g,908-16*u,377+2*u,14+46*u,3+7*u);g.lineWidth=2.4*(1-u)+.5;g.strokeStyle='#C9FF5C';g.globalAlpha=.7*(1-u);g.stroke();}
      for(let j=0;j<7;j++){const u=(t*1.7+azar(j+70))%1,v=24+26*azar(j+80);ovalo(g,908+(azar(j+90)-.6)*46*u,376-v*u*2+v*2.6*u*u,2.2,2.2);g.fillStyle='#9BEB2A';g.globalAlpha=1-u*.6;g.fill();}
      g.globalAlpha=1;
    });
    const mundo=(x,y,F)=>{const a=pista(M.rio,F);return [(x-a[2])/a[0]*c[0]+c[2],(y-a[3])/a[0]*c[0]+c[3]];};      // un punto que se vio en el cuadro F, donde está ahora: las ondas se quedan en el agua
    if(f<300){const [x,y,a,r]=pista(BAJA,f),[px,py]=punta(x,y,a,r),v=pista([[225,16,8],[245,24,-2],[262,14,10],[285,8,16],[300,10,12]],f);
      // sombra verde en el agua a medida que baja
      ovalo(g,x-4,mez(420,408,paso(f,225,300)),a*.34,4+4*paso(f,240,300));g.fillStyle='#0f5c08';g.globalAlpha=.4*paso(f,236,290);g.fill();g.globalAlpha=1;
      cuerda(g,[px,py,px+v[0]*.5,py+v[1]*.7,px+v[0]*1.3,py+v[1],px+v[0]*2.2,py+v[1]*1.05+3*Math.sin(f*.2)],a/200);volantin(g,x,y,a,r,f,1);return;}
    const [cx,cy]=mundo(646,408,300),d=f-300;
    // las ondas nacen donde tocó la punta, y ahí se quedan
    for(let j=0;j<4;j++){const u=paso(d,j*10,j*10+52);if(u>0&&u<1){ovalo(g,cx,cy,8+92*sale(u),2+15*sale(u));g.lineWidth=2.6*(1-u)+.6;g.strokeStyle=j%2?'#C9FF5C':'#0d6e06';g.globalAlpha=.9*(1-u);g.stroke();}}g.globalAlpha=1;
    if(d<82){      // el papel frena, se ladea y se hunde; el agua lo va tapando desde la punta hacia arriba
      const u=d/82,[wx,wy]=mundo(646-34*suave(u)-10*u,408+3*u,300),lad=mez(2,-15,suave(paso(d,0,26)))+3*Math.sin(d*.1)*(1-u),alto=mez(1,.52,suave(paso(d,3,44))),hunde=138*Math.pow(u,.9)*(.55+.45*u),a=146;
      g.save();g.beginPath();g.moveTo(wx-130,wy-190);g.lineTo(wx+130,wy-190);for(let q=0;q<=20;q++){const X=wx+130-13*q;g.lineTo(X,wy+Math.sin(X*.11+d*.16)*1.8+Math.sin(X*.05-d*.09)*1.4);}g.closePath();g.clip();
      const base=wy+hunde*alto;g.translate(wx+4*u,base-a*.475*alto);g.rotate(rad(lad*.7));g.scale(a/200,a/200*alto);g.translate(-100,-100);pieza(g,'volantin');g.restore();
      const w=a*.5*lim(Math.sin(Math.PI*lim(hunde/a+.04))+.12)*(1-paso(d,72,82));
      g.save();g.beginPath();g.rect(wx-90,wy-9,180,15);g.clip();const G=g.createLinearGradient(0,wy-9,0,wy+3);G.addColorStop(0,'rgba(115,216,17,0)');G.addColorStop(1,'rgba(115,216,17,.75)');g.fillStyle=G;ovalo(g,wx,wy-1,w,9);g.fill();g.restore();
      ovalo(g,wx,wy+1.5,w+7,3.4);g.lineWidth=2.4;g.strokeStyle='#C9FF5C';g.stroke();ovalo(g,wx,wy+3.5,w+13,5);g.lineWidth=1.4;g.strokeStyle='#0d6e06';g.globalAlpha=.7;g.stroke();g.globalAlpha=1;
    }
    for(let j=0;j<13;j++){const T=d/FPS-azar(j)*.05,vx=(azar(j+20)-.55)*190,vy=-90-150*azar(j+30),x=cx+vx*T,y=cy+vy*T+420*T*T;if(T>0&&y<cy+3){const R=1.6+2.6*azar(j+50);g.fillStyle='#0d6e06';ovalo(g,x,y,R+1,R+1.4);g.fill();g.fillStyle='#8BE81E';ovalo(g,x,y,R,R+.4);g.fill();}}
    for(let j=0;j<9;j++){const b=84+j*5+7*azar(j),u=paso(d,b,b+17);if(u>0&&u<1){const [x,y]=mundo(603+(azar(j+7)-.5)*34*(1-j/12),408+(azar(j+17)-.5)*7,300),R=(2+3.4*azar(j+27))*sale(u)*(1-j/14);ovalo(g,x,y-R*.4,R,R*.85);g.fillStyle='#A6F03A';g.globalAlpha=u<.86?1:(1-u)/.14;g.fill();g.lineWidth=1.2;g.strokeStyle='#0d6e06';g.stroke();g.globalAlpha=1;}}
  }

  /* ---------- 450 · La llave ---------- */
  // El agua cae sola: cada porción que sale en un instante sigue la misma caída, y su color es el que tenía al salir. Nunca se tuerce hacia la boca.
  const CAE=a=>[936-70*a,275+610*a+4900*a*a],FONDO=.122;
  function chorro(g,f,bebe){
    const t=f/FPS,verde=t-10,R=a=>7.6*Math.sqrt(610/(610+9800*a)),traza=(a0,a1,e=1)=>{g.beginPath();const n=14;for(let i=0;i<=n;i++){const a=mez(a0,a1,i/n),[x,y]=CAE(a),r=R(a)*(bebe&&y>360?.62:1);g.lineTo(x-r*e,y);}for(let i=n;i>=0;i--){const a=mez(a0,a1,i/n),[x,y]=CAE(a);g.lineTo(x+R(a)*e,y);}g.closePath();};
    const corte=lim(verde,0,FONDO),tramo=(a0,a1,c,luz,orilla)=>{if(a1-a0<.001)return;traza(a0,a1,1.24);g.fillStyle=orilla;g.fill();traza(a0,a1);g.fillStyle=c;g.fill();
      g.lineCap='round';for(let j=0;j<6;j++){const a=((t+azar(j)*.4)%(FONDO*1.1)),b=a+.012+.012*azar(j+5);if(a<a0||b>a1)continue;const [x,y]=CAE(a),[X,Y]=CAE(b),e=(azar(j+9)-.4)*1.1;g.beginPath();g.moveTo(x+R(a)*e,y);g.lineTo(X+R(b)*e,Y);g.lineWidth=1.7;g.strokeStyle=luz;g.stroke();}
      g.beginPath();for(let i=0;i<=8;i++){const a=mez(a0,a1,i/8),[x,y]=CAE(a);g.lineTo(x+R(a)*.45,y);}g.lineWidth=1.5;g.strokeStyle=luz;g.globalAlpha=.75;g.stroke();g.globalAlpha=1;};
    tramo(corte,FONDO,'#7FC4E4','#EAFBFF','#173a52');tramo(0,corte,VERDE,'#D8FF7A','#0c5204');
    const sucio=verde>FONDO,claro=sucio?'#B6F23C':'#D3F2FF',[bx,by]=[927.5,422];
    for(let j=0;j<3;j++){const u=(t*2.4+j/3)%1;ovalo(g,bx,by+1,6+22*u,1.6+4.4*u);g.lineWidth=1.6*(1-u)+.3;g.strokeStyle=claro;g.globalAlpha=.8*(1-u);g.stroke();}
    for(let j=0;j<6;j++){const u=(t*3.1+azar(j+60))%1,v=13+13*azar(j+61);ovalo(g,bx+(azar(j+62)-.5)*34*u,by-v*u*2.4+v*2.6*u*u,1.5,1.7);g.fillStyle=claro;g.globalAlpha=1-.5*u;g.fill();}g.globalAlpha=1;
  }
  // El oficinista de perfil: torso, cabeza y antebrazo. El antebrazo gira siempre desde el codo, así que la mano nunca se despega de la muñeca.
  const CODO=[190,455],BRAZO=[[450,10],[471,5.3],[485,-2.3],[499,-12],[513,-24],[527,-33],[541,-36.8],[660,-36.6],[665,-30],[668,-31.5],[671,-41],[674,-53]];
  function perfil(g,f){
    const t=pista(M.torso,f),c=pista(M.cabeza,f),q=pista(BRAZO,f)[0],A=(x,y)=>punto(t,x,y),B=(x,y)=>punto(c,x,y);
    pone(g,'o1-torso',t);
    const n=[A(409,226),B(442,250),B(500,322),A(416,336)];g.beginPath();n.forEach(p=>g.lineTo(p[0],p[1]));g.closePath();g.fillStyle='#F58F40';g.fill();g.lineWidth=3.4*t[0];g.strokeStyle='#160a08';g.lineCap='round';
    g.beginPath();g.moveTo(...n[3]);g.lineTo(...n[2]);g.stroke();
    pone(g,'o1-cabeza',c);const ojo=pista([[505,0],[513,.5],[520,1],[549,1],[640,1],[648,.5],[653,0]],f)[0];if(ojo>.05)pone(g,ojo<.75?'ojo-entre':'ojo-cerrado',c);
    pone(g,'o1-brazo',gira(t,...CODO,q));
  }
  const CODO2=[156,488],SUBE=[[675,-15],[678,-8],[681,-1.5],[684,0],[688,-1.2],[692,0]];
  const CODO3=[158,512];
  function llave(g,f){
    const c=pista(M.llave,f);con(g,[c[0],0,c[2],c[3]],1,()=>fondo(g,'llave'));const agua=()=>con(g,[c[0],0,c[2],c[3]],1,()=>chorro(g,f,f>548&&f<660));
    if(f<675){perfil(g,f);agua();return;}
    agua();persona(g,f);
  }
  function persona(g,f){
    if(f<709){const t=pista(M.o2,f);pone(g,'o2-torso',t);pone(g,'o2-brazo',gira(t,...CODO2,pista(SUBE,f)[0]));}
    else if(f<728)pone(g,'giro0',pista(M.giro0,f));
    else if(f<748)pone(g,'giro1',pista(M.giro1,f));
    else if(f<825){
      const t=tercera(f),al=alcance(f);pone(g,'o3-torso',t);
      if(f>815)pone(g,'alcance',al,suave(paso(f,815,824)));      // solo la camisa: la cabeza es la misma y está en el mismo lugar
      brazo3(g,f,t);if(f>=821)mano(g,f);
    }else{pone(g,'alcance',alcance(f));mano(g,f);}
  }
  // La tercera pose. En la prueba de Codex los ojos daban un salto de 14 px al pasar a la foto (824-825): desde 796 la cabeza se va corriendo de a poco hacia donde la espera el
  // cuadro siguiente, y llega con su misma velocidad y su mismo porte.
  const OJOS3=[396.6,116.9];
  function tercera(f){const t=pista(M.o3,f),u=suave(paso(f,796,825));if(!u)return t;const [x,y]=punto(t,...OJOS3),s=t[0]*(1-.0127*u),a=rad(t[1]),X=x+4*u,Y=y+12*u;return [s,t[1],X-s*(OJOS3[0]*Math.cos(a)-OJOS3[1]*Math.sin(a)),Y-s*(OJOS3[0]*Math.sin(a)+OJOS3[1]*Math.cos(a))];}
  // La misma cabeza en las dos láminas: donde están los ojos en una, van los de la otra.
  const alcance=f=>{if(f>=825)return pista(M.alcance,f);const t=tercera(f),[x,y]=punto(t,349.2,-49.1);return [t[0]*.9302,t[1]+36.94,x,y];};
  // Suelta la camisa (805-816), abre el codo (817-824) y la mano cruza por delante creciendo hasta el gesto de alcanzar (825-839).
  function brazo3(g,f,t){
    if(f<812)pone(g,'o3-brazo',gira(t,...CODO3,pista([[800,0],[805,0],[809,5],[812,11]],f)[0]));
    else if(f<821)pone(g,'brazo-verde',gira([t[0],t[1],...punto(t,CODO3[0]-CODO[0],CODO3[1]-CODO[1])],...CODO,pista([[812,-57],[815,-49],[818,-37],[822,-20]],f)[0]));
  }
  function mano(g,f){const t=alcance(f),q=pista([[821,.66,-22,104],[825,.8,-14,52],[830,.93,-6,14],[835,1.05,0,-5],[839,1.07,2,-6],[848,1,0,0]],f),x=106,y=322;con(g,t,1,()=>{g.translate(x,y+q[2]);g.rotate(rad(q[1]));g.scale(q[0],q[0]);g.translate(-x,-y);pieza(g,'mano');});}

  /* ---------- 796 · La foto ---------- */
  const lejos=(K,f,a,b)=>{const [s,r,x,y]=pista(K,f);if(f>=K[0][0])return [s,r,x,y];const s2=s*mez(1,a,paso(f,K[0][0],K[0][0]-b));const [,A]=K,k=K[0],dx=(k[3]-A[3])/(k[1]-A[1]),dy=(k[4]-A[4])/(k[1]-A[1]);return [s2,r,x+dx*(s2-s),y+dy*(s2-s)];};      // antes de su primera clave sigue por la misma recta
  function foto(g,f,W){
    const F=lejos(M.foto,f,1.03,18),corre=Math.max(0,(1280-W)/2);con(g,[F[0],0,F[2],F[3]],1,()=>fondo(g,'foto'));
    persona(g,f);if(f<825)return;
    const p=lejos(M.pareja,f,1.04,5);pone(g,'pareja',[p[0],0,p[2],p[3]]);
    if(f>896){const q=lejos(M.quiosco,f,1.6,24);con(g,[q[0],0,q[2]+corre*q[0],q[3]],1,()=>{pieza(g,'quiosco');g.translate(-corre,0);if(corre){g.save();g.beginPath();g.rect(corre+250,0,1100,200);g.clip();pieza(g,'guirnalda');g.restore();}else pieza(g,'guirnalda');});}
    const d=f<969?paso(f,964,969):1-paso(f,970,974);if(d>0){g.globalAlpha=.5*d;g.fillStyle='#FFDDA0';g.fillRect(0,0,1280,540);g.globalAlpha=1;}
  }

  /* ---------- 975 · La Alameda y sus noticias ---------- */
  const NOTAS=[1050,1200,1350];
  let calle=null;      // quién da el cuadro del clip: el video en el juego, los cuadros sueltos al exportar
  function alameda(g,f){if(calle&&calle(g,f-CLIP[0]))return;const k=NOTAS.find(n=>f>=n&&f<n+100),q=k&&im['nota'+k];if(q){g.drawImage(q,0,0,1280,540);return;}if(im.portada){const z=1+.62*suave(paso(f,975,1500));con(g,[z,0,640*(1-z),230*(1-z)],1,()=>g.drawImage(im.portada,0,-22,1280,720));}}

  /* ---------- 1500 · Seis reacciones, y seis más ---------- */
  const PENDE=.1435;
  let reflejo=null;
  function hazReflejo(){      // el incendio al pie de los retratos: el último cuadro de la calle, oscuro y ciruela, que se asoma hacia abajo
    if(reflejo||!im.calle)return;const c=reflejo=document.createElement('canvas');c.width=1280;c.height=540;const g=c.getContext('2d');g.drawImage(im.calle,0,0,1280,540);g.fillStyle='rgba(34,10,58,.42)';g.fillRect(0,0,1280,540);
    g.globalCompositeOperation='destination-in';const G=g.createLinearGradient(0,318,0,430);G.addColorStop(0,'rgba(0,0,0,0)');G.addColorStop(1,'rgba(0,0,0,.92)');g.fillStyle=G;g.fillRect(0,0,1280,540);
  }
  function rostros(g,f,W){
    hazReflejo();if(im.calle)g.drawImage(im.calle,0,0,1280,540);g.fillStyle='rgba(30,8,52,.6)';g.fillRect(0,0,1280,540);
    const k=W/1280,m=Math.max(.84,k),X=c=>640+(110+212*c-640)*k,L=212*k,rep=(t0,fila)=>{for(let c=0;c<6;c++){
      const u=paso(f+1,t0+c*4.15,t0+c*4.15+17);if(f<t0+c*4.15)continue;const e=suave(lim(u)),abajo=c%2,y0=abajo?540*(1-e):0,y1=abajo?540:540*e,x=X(c),lx=y=>x-L/2+(270-y)*PENDE;
      g.save();g.beginPath();g.moveTo(lx(y0),y0);g.lineTo(lx(y0)+L+.6,y0);g.lineTo(lx(y1)+L+.6,y1);g.lineTo(lx(y1),y1);g.closePath();g.clip();
      g.fillStyle='#120722';g.fillRect(x-L,0,L*2,540);if(im.rostros)g.drawImage(im.rostros,340*c,540*fila,340,540,x-170*m,225*(1-m),340*m,540*m);if(reflejo)g.drawImage(reflejo,0,0,1280,540);
      if(u<1){g.globalAlpha=.55*(1-e);g.fillStyle='#E08024';g.fillRect(x-L,0,L*2,540);g.globalAlpha=1;}g.restore();
      const y=abajo?y0:y1;g.strokeStyle='#D2A256';g.lineWidth=2.2;g.globalAlpha=.9;g.beginPath();g.moveTo(lx(y0)+L,y0);g.lineTo(lx(y1)+L,y1);g.moveTo(lx(y0),y0);g.lineTo(lx(y1),y1);g.stroke();g.globalAlpha=1;
      if(u<1){g.strokeStyle='#FFE09A';g.lineWidth=4;g.beginPath();g.moveTo(lx(y),y);g.lineTo(lx(y)+L,y);g.stroke();}
    }};
    if(f<1650+42)rep(1500,0);if(f>=1650)rep(1650,1);brasas(g,f);
  }
  function brasas(g,f,a=1){for(let j=0;j<26;j++){const v=.5+.9*azar(j),y=560-((f*v+azar(j+100)*600)%600),x=azar(j+200)*1280+14*Math.sin(f*.02+j);g.fillStyle=j%3?'#FF8A2A':'#FFC76A';g.globalAlpha=a*.5*(.5+.5*Math.sin(f*.09+j*2));ovalo(g,x,y,1+1.1*azar(j+300),1+1.1*azar(j+300));g.fill();}g.globalAlpha=1;}

  /* ---------- 1800 · Todos frente al agua ---------- */
  // [quién, fila, dónde va la cabeza, alto]. En pantallas angostas las doce figuras se reparten en el ancho que haya.
  const FILAS=[['elboris',0,180],['eltono',0,379],['abuela',0,551],['lamami',0,728],['soajane',0,907],['pedrito',0,1104],['papito',1,90],['falzate',1,284],['fiera',1,475],['lamon',1,809],['tiaevelyn',1,993],['tatan',1,1187]];
  const CABEZA={elboris:.5,eltono:.5,abuela:.62,lamami:.55,soajane:.5,pedrito:.5,papito:.5,falzate:.5,fiera:.5,lamon:.5,tiaevelyn:.5,tatan:.5};
  let grupo=null,grupoW=0;
  function hazGrupo(W){
    if(grupo&&grupoW===W)return;const D=im.densidad||1.5,c=grupo=document.createElement('canvas');grupoW=W;c.width=1280*D;c.height=540*D;const g=c.getContext('2d');g.scale(D,D);fondo(g,'junta');pone(g,'muro',[1,0,0,0]);g.fillStyle='rgba(38,8,46,.40)';g.fillRect(0,0,1280,540);
    const k=W/1280,m=Math.max(.86,k),t=document.createElement('canvas'),h=t.getContext('2d');
    const luz=g.createRadialGradient(640,466,10,640,466,300);luz.addColorStop(0,'rgba(150,255,60,.42)');luz.addColorStop(1,'rgba(150,255,60,0)');g.save();g.translate(0,330);g.scale(1,.29);g.translate(0,0);g.fillStyle=luz;g.fillRect(0,0,1280,740);g.restore();
    for(const [id,fila,X] of FILAS){const q=im['p-'+id];if(!q)continue;const H=(fila?q.height*.4935:q.height*.4695)*m,w=H*q.width/q.height,x=640+(X-640)*k-w*CABEZA[id],y=(fila?514:394)-H,o=5;t.width=(w+2*o)*D;t.height=(H+2*o)*D;h.setTransform(D,0,0,D,o*D,o*D);
      // el contraluz del incendio: la misma silueta, corrida hacia arriba y en ámbar, asoma detrás
      h.drawImage(q,0,0,w,H);h.globalCompositeOperation='source-in';h.fillStyle=fila?'#F2A33A':'#E8862E';h.fillRect(-o,-o,w+2*o,H+2*o);for(const [dx,dy] of [[-1.6,-1.2],[1.6,-1.2],[0,-2]])g.drawImage(t,x-o+dx,y-o+dy,w+2*o,H+2*o);
      h.globalCompositeOperation='copy';h.drawImage(q,0,0,w,H);h.globalCompositeOperation='source-atop';h.fillStyle=fila?'rgba(38,12,56,.42)':'rgba(46,14,56,.50)';h.fillRect(-o,id==='tatan'?H*.105:-o,w+2*o,H+2*o);const G=h.createLinearGradient(0,H*.45,0,H);G.addColorStop(0,'rgba(60,190,20,0)');G.addColorStop(1,'rgba(70,200,20,.16)');h.fillStyle=G;h.fillRect(-o,-o,w+2*o,H+2*o);h.globalCompositeOperation='source-over';g.drawImage(t,x-o,y-o,w+2*o,H+2*o);}
    t.width=t.height=0;
  }
  const gota=(g,y,k,al=1)=>{g.save();g.translate(640,y);g.scale(k,k*al);pieza(g,'cae');g.restore();};
  function juntos(g,f,W){
    hazGrupo(W);g.drawImage(grupo,0,0,1280,540);const p=.5+.5*Math.sin(f*.07);g.save();g.translate(640,452);g.scale(1,.2);const G=g.createRadialGradient(0,0,4,0,0,190);G.addColorStop(0,'rgba(190,255,80,'+(.22+.12*p)+')');G.addColorStop(1,'rgba(150,255,60,0)');g.fillStyle=G;g.fillRect(-200,-200,400,400);g.restore();brasas(g,f,.8);
    if(f>=1913){const a=suave(paso(f,1915,1931));if(a>0){g.globalAlpha=a;calma(g);g.globalAlpha=1;}}
    // arriba, el líquido se junta en el eje, engorda y se estira; el cuello se corta justo cuando la gota se suelta
    if(f>=1852&&f<1932){const u=suave(paso(f,1852,1912)),b=mez(-4,88,u),k=mez(.05,.27,u),s=paso(f,1912,1930),w=(20+74*u)*(1-s),h=(6+30*u)*(1-.8*s);
      if(f<1912)gota(g,b,k,1);if(w>1){g.beginPath();g.moveTo(640-w,-3);g.bezierCurveTo(640-w*.45,h*.2,640-w*.13,h*.35,640,h);g.bezierCurveTo(640+w*.13,h*.35,640+w*.45,h*.2,640+w,-3);g.closePath();g.fillStyle='#0c5204';g.fill();g.beginPath();g.moveTo(640-w+4,-3);g.bezierCurveTo(640-w*.42,h*.1,640-w*.1,h*.25,640,h-3);g.bezierCurveTo(640+w*.1,h*.25,640+w*.42,h*.1,640+w-4,-3);g.closePath();g.fillStyle=VERDE;g.fill();g.beginPath();g.moveTo(640-w*.55,0);g.quadraticCurveTo(640-w*.2,h*.12,640-2,h*.5);g.lineWidth=2;g.strokeStyle='#D8FF7A';g.stroke();}
    }
    if(f>=1912){const u=(f-1913)/37;gota(g,f<1913?88:88+376*u*u,.27,1+.16*paso(f,1920,1946));}
  }

  /* ---------- 1950 · El golpe chico, el rayo y el título ---------- */
  function calma(g){if(im.portada)g.drawImage(im.portada,0,-21.6,1280,720);g.fillStyle='rgba(17,6,32,.69)';g.fillRect(0,0,1280,540);}
  const RAYO=[[549,-6],[618,55],[611,66],[669,127],[657,138],[714,266],[669,255],[693,296],[650,350],[657,387],[651,432],[640,464]],RAMAS=[[[669,127],[600,142],[532,132],[460,112],[383,86]],[[708,250],[784,206],[797,176],[808,151],[862,120],[920,82]],[[652,372],[592,326],[560,300],[539,272],[524,240],[508,201]]];
  function linea(g,L,hasta,w,c,a){g.beginPath();g.moveTo(...L[0]);for(let i=1;i<L.length;i++){const [x,y]=L[i],[X,Y]=L[i-1];if(y>hasta&&Y<hasta){const u=(hasta-Y)/(y-Y);g.lineTo(mez(X,x,u),hasta);break;}if(Y>=hasta)break;g.lineTo(x,y);}g.lineWidth=w;g.strokeStyle=c;g.globalAlpha=a;g.lineJoin='round';g.lineCap='round';g.stroke();g.globalAlpha=1;}
  let letras=null;
  function titulo(g,f,L){      // `L`: [centro, abajo, ancho] del logo. El agua descubre ZOMBIES desde el medio hacia los lados; después entra EN EL 18 por debajo
    const q=im.logo;if(!q||f<2040)return;const w=L[2],h=w*LOGO[1]/LOGO[0],golpe=1+.035*Math.sin(Math.PI*paso(f,2046,2062))*(1-paso(f,2046,2062)),D=im.densidad||1.5,x=L[0]-w/2,y=L[1]-h;
    g.save();g.translate(L[0],L[1]);g.scale(golpe,golpe);g.translate(-L[0],-L[1]);
    if(f>=2064){g.drawImage(q,x,y,w,h);g.restore();return;}
    const c=letras||(letras=document.createElement('canvas'));if(c.width!==Math.round(w*D)){c.width=Math.round(w*D);c.height=Math.round(h*D);}const k=c.getContext('2d');k.setTransform(D*w/704,0,0,D*w/704,0,0);k.globalCompositeOperation='source-over';k.globalAlpha=1;k.clearRect(0,0,704,420);k.fillStyle='#000';
    const M2=300,ORILLA=[[-4,304],[62,302],[118,284],[141,262],[150,214],[190,205],[404,192],[418,222],[432,190],[500,182],[622,186],[640,262],[708,262]],zona=arriba=>{k.save();k.beginPath();for(const [X,Y] of ORILLA)k.lineTo(X,Y);k.lineTo(708,arriba?-9:430);k.lineTo(-4,arriba?-9:430);k.closePath();k.clip();};      // la orilla dentada donde termina ZOMBIES y empieza la segunda línea
    zona(true);for(let j=0;j<23;j++){const X=16+j*30.6,d=Math.abs(X-352)/352,u=sale(paso(f,2040+6*d+2*azar(j),2050+5*d)),R=30+16*azar(j+4);if(u<=0)continue;const Y=mez(M2+R,-R,u);k.beginPath();k.arc(X,Y+R,R,0,TAU);k.fill();k.fillRect(X-R,Y+R,R*2,420);}k.restore();zona(false);
    for(let j=0;j<18;j++){const X=20+j*39,d=Math.abs(X-352)/352,u=paso(f,2048+5*d,2055+7*d);if(u<=0)continue;k.globalAlpha=suave(u);k.fillRect(X-20.5,170,41,250);}k.restore();
    k.globalAlpha=1;k.globalCompositeOperation='source-in';k.drawImage(q,0,0,704,418.5);g.drawImage(c,x,y,w,h);g.restore();
  }
  const pon2=(g,n,k,a=1,y=SUELO)=>{if(a<=0)return;g.save();g.globalAlpha=a;g.translate(640,y);g.scale(k,k);pieza(g,n);g.restore();};
  function cierre(g,f,L){
    calma(g);const d=f-1950,e=f-2025;
    // la luz verde del charco crece mientras espera el rayo
    const cg=suave(paso(f,1952,2024))*(1-paso(f,2050,2084));if(cg>0){g.save();g.translate(640,SUELO);g.scale(1,.19);const G=g.createRadialGradient(0,0,6,0,0,430);G.addColorStop(0,'rgba(150,255,50,'+.62*cg+')');G.addColorStop(.5,'rgba(110,230,20,'+.26*cg+')');G.addColorStop(1,'rgba(110,230,20,0)');g.fillStyle=G;g.fillRect(-440,-440,880,880);g.restore();}
    if(d>=0&&f<2040){
      for(let j=0;j<4;j++){const u=paso(d,j*9,j*9+62);if(u<=0)continue;ovalo(g,640,SUELO,14+(300-j*46)*sale(u),3+(47-j*7)*sale(u));g.lineWidth=2.4-.3*j;g.strokeStyle=j%2?'#B6F23C':VERDE;g.globalAlpha=(1-.45*u)*(1-paso(f,2024,2036));g.stroke();}g.globalAlpha=1;
      const n=suave(paso(d,8,60));ovalo(g,640,SUELO,20+112*n,4+17*n);g.fillStyle='rgba(150,255,50,'+.85*suave(paso(d,4,40))*(1-paso(f,2025,2032))+')';g.fill();
      if(d<4)pon2(g,'toca',mez(.14,.24,d/4));else if(d<25)pon2(g,'corona',.13+.075*Math.sin(Math.PI*paso(d,2,26)),1-paso(d,20,25));
      if(d>8&&d<30){const u=Math.sin(Math.PI*paso(d,8,30)),H=54*u;g.beginPath();g.moveTo(626,SUELO);g.quadraticCurveTo(637,SUELO-H*.3,637,SUELO-H);g.arc(640,SUELO-H,3.4,Math.PI,0);g.quadraticCurveTo(643,SUELO-H*.3,654,SUELO);g.closePath();g.fillStyle=VERDE;g.fill();g.lineWidth=1.8;g.strokeStyle='#0c5204';g.stroke();}
      for(let j=0;j<9;j++){const T=(d-1)/FPS,vx=(azar(j+400)-.5)*230,vy=-120-110*azar(j+410),y=SUELO+vy*T+470*T*T;if(T>0&&y<SUELO+2){const R=1.5+1.8*azar(j+420);ovalo(g,640+vx*T,y,R,R*1.2);g.fillStyle='#A6F03A';g.fill();}}
      // la carga: hilos de corriente por el suelo, buscando el centro
      const v=paso(f,2002,2016)*(1-paso(f,2030,2040));if(v>0)for(let j=0;j<8;j++){const a=j/8*TAU+.3,l=(190+250*azar(j+500))*paso(f,2002+j,2018+j);g.beginPath();for(let i=0;i<=9;i++){const u=1-i/9*Math.min(1,l/440),r=l*(1-i/9)+20;g.lineTo(640+Math.cos(a)*r,SUELO+Math.sin(a)*r*.2+(azar(j*31+i*7+Math.floor(f/3)*13)-.5)*13*(i%9?1:0));}g.lineWidth=1.9;g.strokeStyle='#A8FF3C';g.globalAlpha=.85*v;g.stroke();}g.globalAlpha=1;
    }
    // el rayo baja desde 2016 y toca en 2025. El resplandor nace en el agua: ningún cuadro queda en blanco
    const r=f<2016?0:f<2025?.25+.75*paso(f,2016,2024):1-paso(f,2030,2044);
    if(r>0){const G=g.createRadialGradient(640,SUELO-20,20,640,SUELO-20,760);G.addColorStop(0,'rgba(196,255,140,'+.62*r+')');G.addColorStop(.45,'rgba(150,215,110,'+.38*r+')');G.addColorStop(1,'rgba(90,130,90,'+.12*r+')');g.fillStyle=G;g.fillRect(0,0,1280,540);}
    if(f>=2016&&f<2045){const hasta=f<2025?mez(0,470,Math.pow(paso(f,2015,2024),1.4)):999,a=(f<2030?1:1-paso(f,2030,2044))*(f%5===3&&f>2026?.6:1);
      for(const [w,c,al] of [[26,'#9BE86A',.16],[13,'#D9FFC0',.4],[6.5,'#FFFDEB',1]])linea(g,RAYO,hasta,w,c,al*a);for(const m of RAMAS){const s=m[0][1];if(hasta>s)for(const [w,c,al] of [[9,'#9BE86A',.2],[2.7,'#F4FFE2',.95]]){const n=hasta>900?m.length:Math.max(2,Math.ceil(m.length*lim((hasta-s)/110)));linea(g,m.slice(0,n),9999,w,c,al*a);}}}
    if(e>=0){
      const z=paso(f,2027,2036)*(1-paso(f,2040,2054));if(z>0)for(let j=0;j<7;j++){const a=-Math.PI/2+(j-3)*.3+(azar(j+600)-.5)*.1,l=620,an=.035+.03*azar(j+610),G=g.createLinearGradient(640,SUELO,640+Math.cos(a)*l,SUELO+Math.sin(a)*l);G.addColorStop(0,'rgba(255,176,84,'+.5*z+')');G.addColorStop(1,'rgba(255,120,40,0)');g.fillStyle=G;g.beginPath();g.moveTo(640,SUELO);g.lineTo(640+Math.cos(a-an)*l,SUELO+Math.sin(a-an)*l);g.lineTo(640+Math.cos(a+an)*l,SUELO+Math.sin(a+an)*l);g.closePath();g.fill();}
      const ch=paso(f,2041,2047)*(1-suave(paso(f,2074,2096)));pon2(g,'charco',mez(.6,.86,sale(paso(f,2041,2080))),ch);
      if(e<3)pon2(g,'toca',mez(.2,.44,e/3));
      else if(f<2056)pon2(g,'corona',pista([[2028,.26],[2032,.5],[2035,.72],[2038,.94],[2041,1.1],[2045,1.2],[2050,1.19],[2056,1.1]],f)[0],1-paso(f,2047,2055));
      // las gotas grandes salen con la corona y vuelven al piso en arco
      for(let j=0;j<26;j++){const T=(f-2030-3*azar(j+700))/FPS,s=j%2?1:-1,vx=s*(170+520*azar(j+710)),vy=-560-420*azar(j+720),x=640+vx*T,y=SUELO+vy*T+1150*T*T;if(T>0&&y<SUELO+6){const R=(2+5.5*azar(j+730))*(1-.4*T),t=Math.atan2(vy+2300*T,vx);g.save();g.translate(x,y);g.rotate(t);ovalo(g,0,0,R*1.35+1.3,R+1.3);g.fillStyle='#0c5204';g.fill();ovalo(g,0,0,R*1.35,R);g.fillStyle='#8BE81E';g.fill();ovalo(g,R*.35,-R*.3,R*.4,R*.25);g.fillStyle='#E4FF9A';g.fill();g.restore();}}
    }
    titulo(g,f,L);
  }

  // Para las pruebas: dónde va el volantín, y dónde quedan los ojos del oficinista desde que se convierte.
  const mide={sube:f=>pista(SUBE,f)[0],volantin:f=>pista(f<225?VUELO:BAJA,f),ojos:f=>punto(alcance(f),148,112),porte:f=>alcance(f)[0],codo:f=>{const t=pista(M.torso,f),b=gira(t,...CODO,pista(BRAZO,f)[0]);return [punto(t,...CODO),punto(b,...CODO),punto(b,352,498)];},agua:a=>CAE(a)};

  /* ---------- un cuadro cualquiera ---------- */
  // `g` ya viene en unidades, con el (0, 0) del plano de 1280 x 540 en su lugar. `W`: el ancho que se ve. `L`: dónde queda el logo.
  function pinta(g,f,W=1280,L=[640,473,704]){
    f=lim(Math.floor(f),0,N-1);g.globalAlpha=1;
    if(f<225)santiago(g,f,W);
    else if(f<450)rio(g,f);
    else if(f<825&&f<790)llave(g,f);
    else if(f<825){llave(g,f);const a=suave(paso(f,790,824));      // el parque se vuelve la vereda detrás de él, que no cambia
      const F=lejos(M.foto,f,1.03,18);con(g,[F[0],0,F[2],F[3]],a,()=>fondo(g,'foto'));persona(g,f);}
    else if(f<CLIP[0])foto(g,f,W);
    else if(f<CLIP[1])alameda(g,f);
    else if(f<1800)rostros(g,f,W);
    else if(f<1950)juntos(g,f,W);
    else cierre(g,f,L);
  }
  /* ---------- el sonido ---------- */
  // La canción, los efectos (viento, chapoteo, llave, obturador, televisión, franjas, gota: `efectos-01.mp3`) y el trueno, cada uno una sola vez. El mismo mapa sirve para el
  // juego y para el video (allá, con un AudioContext que calcula sin tocar). La música baja a propósito antes de la gota, sin callarse; y mientras cae, cede solo entre 1 y 4 kHz.
  const MUSICA=[[0,.45],[4.9,.91],[31.58,.91],[32.37,.18],[32.89,.18],[33.69,.42],[34.06,.42],[34.85,.86]],FUNDE=[[35.22,.86],[36.25,0]],CEDE=[[32.38,0],[32.42,-7],[32.58,-7],[32.66,0]],TRUENO=[33.32,1.05];
  function nivel(K,t){if(t<=K[0][0])return K[0][1];for(let i=1;i<K.length;i++)if(t<K[i][0])return mez(K[i-1][1],K[i][1],suave((t-K[i-1][0])/(K[i][0]-K[i-1][0])));return K[K.length-1][1];}
  // `B`: {musica, efectos, trueno}, ya descomprimidos. Parte en el segundo `desde` de la intro, en el instante `t0` de `ac`. Devuelve la fuente y la ganancia de la música, y cómo callar el resto.
  function suena(ac,salida,B,desde,t0,cierra=false,plano=null){
    const K=plano||(cierra?MUSICA.concat(FUNDE):MUSICA),traza=(p,L)=>{p.setValueAtTime(nivel(L,desde),t0);let ini=L[0][0];for(const [t,v] of L){for(let i=1;i<=8;i++){const q=mez(ini,t,i/8);if(q>desde+.001)p.linearRampToValueAtTime(nivel(L,q),t0+q-desde);}ini=t;}},extra=[];
    const fuente=(b,cuando,g)=>{const s=ac.createBufferSource(),v=ac.createGain();s.buffer=b;v.gain.value=g;s.connect(v);v.connect(salida);const d=desde-cuando,corre=b.duration>b.largo+.012?.025:0;if(d<b.duration-.05){s.start(t0+Math.max(0,-d),Math.max(0,d)+corre);extra.push([s,v]);}return [s,v];};
    const s=ac.createBufferSource(),g=ac.createGain(),f=ac.createBiquadFilter();s.buffer=B.musica;f.type='peaking';f.frequency.value=2000;f.Q.value=.75;f.gain.value=nivel(CEDE,desde);g.gain.value=nivel(K,desde);traza(f.gain,CEDE);traza(g.gain,K);s.connect(f);f.connect(g);g.connect(salida);s.loop=!cierra;s.start(t0,desde);
    if(B.efectos)fuente(B.efectos,0,1);if(B.trueno)fuente(B.trueno,TRUENO[0],TRUENO[1]);
    return {fuente:s,ganancia:g,calla(tau=.03){for(const [q,v] of extra)try{v.gain.setTargetAtTime(0,ac.currentTime,tau);q.stop(ac.currentTime+tau*6);}catch{}extra.length=0;}};
  }
  /* ---------- el reproductor ---------- */
  // Lo que se dibuja, y entre qué cuadros hace falta. Llega bajado y sin abrir; cada lámina se abre dos segundos antes de verse y se suelta al pasar: todas abiertas serían 130 MB.
  const RU=n=>/^p-/.test(n)?'assets/'+n+'.webp':n==='logo'?'assets/logo.webp':n==='portada'?'assets/portada-03.webp':'assets/intro/'+n+V+'.webp',CINTA='assets/intro/alameda-02.mp4';
  const USO={ciudad:[0,225],santiago:[0,450],rio:[225,450],agua:[225,450],llave:[450,825],oficinista:[450,CLIP[0]],foto:[790,CLIP[0]],pareja:[825,CLIP[0]],portada:[960,N],calle:[1500,1800],rostros:[1500,1800],junta:[1700,1900],gota:[1700,2110],logo:[2010,N]};for(const q of FILAS)USO['p-'+q[0]]=[1700,1900];
  // Primero lo que se ve primero: con mala señal la intro parte igual, y lo demás viene llegando mientras corre.
  const primero=()=>['ciudad','santiago'].map(RU),pronto=()=>['rio','agua','llave','oficinista','foto','pareja'].map(RU),luego=()=>[CINTA,...['portada','calle','rostros','junta','gota','logo'].map(RU),...FILAS.map(q=>RU('p-'+q[0]))],respaldo=()=>NOTAS.map(k=>RU('nota'+k)),archivos=()=>[...primero(),...pronto(),...luego(),...respaldo()];
  const ADELANTO=130,PACIENCIA=1300;
  let el=null,lienzo=null,g0=null,blobs={},llega=null,resto=null,abre={},andando=false,termino=false,base=0,quieto=0,latido=0,cinta=null,ultimo=-1,avisado=0,espera=0,ancho=1280,Kpx=1,parte=false,sinCinta=false;
  const avisa=q=>el.dispatchEvent(new Event(q)),hay=l=>l.every(u=>blobs[u]),baja=l=>Promise.all(l.filter(u=>!blobs[u]).map(u=>fetch(u).then(r=>{if(!r.ok)throw new Error('intro '+r.status);return r.blob();}).then(b=>{blobs[u]=u.endsWith('.mp4')?new Blob([b],{type:'video/mp4'}):b;})));
  const sigue=()=>{if(!resto&&!hay([...pronto(),...luego()]))resto=baja(pronto()).catch(()=>{}).then(()=>baja(luego())).catch(()=>{}).finally(()=>{resto=null;});};
  function trae(){
    if(hay(primero())){sigue();return abrePrimero();}
    if(!llega)llega=baja(primero()).then(()=>{sigue();return abrePrimero();}).catch(e=>{llega=null;throw e;});
    return llega;
  }
  const abrePrimero=()=>Promise.all(['ciudad','santiago'].map(abreUna)).then(()=>{if(!andando&&!quieto&&el)dibuja(0);});
  // `createImageBitmap` abre fuera del hilo que dibuja; donde no exista, una imagen de toda la vida.
  function abreUna(n){
    if(im[n])return Promise.resolve();if(abre[n])return abre[n];const b=blobs[RU(n)];if(!b)return Promise.resolve();
    const lista=q=>{if(abre[n]!==p){q.close?.();return;}delete abre[n];im[n]=q;};
    const p=abre[n]=(self.createImageBitmap?createImageBitmap(b):Promise.reject()).catch(()=>new Promise((si,no)=>{const q=new Image(),u=URL.createObjectURL(b);q.onload=()=>{URL.revokeObjectURL(u);si(q);};q.onerror=no;q.src=u;})).then(lista,()=>{delete abre[n];});
    return p;
  }
  const sueltaUna=n=>{delete abre[n];const q=im[n];if(q){delete im[n];q.close?.();}};
  function prepara(f){      // abre lo que viene y suelta lo que pasó
    for(const n in USO){const [a,b]=USO[n];if(f>=a-ADELANTO&&f<b)abreUna(n);else if(f>=b+3||f<a-ADELANTO-30)sueltaUna(n);}
    if(f>=1953||f<1700){if(grupo){grupo.width=0;grupo=null;grupoW=0;}}else if(!grupo&&FILAS.every(q=>im['p-'+q[0]])&&im.junta&&im.gota)hazGrupo(ancho);      // la reunión se arma una vez, con dos segundos de ventaja
    if(f>1800&&reflejo){reflejo.width=0;reflejo=null;}else if(f>1380&&f<1500)hazReflejo();
  }
  const listo=f=>{for(const n in USO){if(/^p-|portada|logo/.test(n))continue;const [a,b]=USO[n];if(f>=a&&f<b&&!im[n]&&!(f>=CLIP[0]&&f<CLIP[1]))return false;}return f<1800||f>=1950||!!grupo;};
  /* El clip de la Alameda. Nace en el mismo toque que parte la intro: un iPhone ahorrando batería solo deja correr lo que nació de un toque. Sigue al reloj apurándose o frenando un
     poco; solo salta si quedó muy lejos. Si no lo dejan correr, la calle se acerca con la portada y las tres noticias van en lámina. */
  function traeCinta(toque){
    const b=blobs[CINTA];if(!cinta&&b){const c=cinta=document.createElement('video');c.muted=true;c.playsInline=true;c.setAttribute('playsinline','');c.setAttribute('muted','');c.preload='auto';c.disablePictureInPicture=true;c.url=URL.createObjectURL(b);c.src=c.url;
      if(toque)c.play().then(()=>{if(!c.corre){c.pause();c.currentTime=0;}}).catch(()=>{});}
    return cinta;
  }
  function sueltaCinta(){const c=cinta;if(!c)return;cinta=null;c.corre=false;c.pause();c.removeAttribute('src');try{c.load();}catch{}URL.revokeObjectURL(c.url);}
  function sinVideo(){if(sinCinta)return;sinCinta=true;sueltaCinta();baja(respaldo()).then(()=>Promise.all(NOTAS.map(k=>abreUna('nota'+k)))).catch(()=>{});}
  function rueda(t){
    const va=t-CLIP[0]/FPS,f=t*FPS;if(f<CLIP[0]-6||f>=CLIP[1]){if(f>=CLIP[1]&&cinta)sueltaCinta();return;}
    if(sinCinta)return;const c=traeCinta(false);if(!c){if(va>.4)sinVideo();return;}
    if(!c.corre){c.corre=true;const d=Math.max(0,va);if(d>.05||c.currentTime>.05)c.currentTime=d;c.play().catch(e=>{if(e?.name!=='AbortError')sinVideo();});return;}
    if(c.paused||c.ended||va<0||c.seeking)return;const e=va-c.currentTime;
    if(Math.abs(e)>.4&&t-(c.salto||-9)>1.2){c.salto=t;c.currentTime=va+.05;}else c.playbackRate=Math.abs(e)<.02?1:lim(1+e*2.2,.75,1.35);
  }
  calle=g=>{if(cinta?.corre&&cinta.readyState>=2&&!cinta.seeking&&cinta.currentTime>0){g.drawImage(cinta,0,0,1280,540);return true;}if(!sinCinta&&cinta){if(ultimo>=CLIP[0]&&ultimo<CLIP[1])return true;if(im.portada){g.drawImage(im.portada,0,-22,1280,720);return true;}}return false;};
  function medida(){
    const W=el.offsetWidth||960,r=el.getBoundingClientRect(),alto=Math.min(r.height,r.width)||540;ancho=W;Kpx=lim(alto/540*(self.devicePixelRatio||1),1,1.5);if(im.densidad!==Kpx){im.densidad=Kpx;letras=null;}
    const w=Math.round(W*Kpx),h=Math.round(540*Kpx);if(lienzo.width!==w||lienzo.height!==h){lienzo.width=w;lienzo.height=h;ultimo=-1;}
  }
  function dibuja(f){g0.setTransform(Kpx,0,0,Kpx,(ancho-1280)/2*Kpx,0);g0.globalAlpha=1;pinta(g0,f,ancho,api.logo?.());ultimo=f;}
  // La hora: la del sonido, si suena. El reloj del aparato lleva el paso y se corrige de a poco hacia ella; si quedó lejos (volvió de otra aplicación), se pone en hora de una vez.
  function hora(){
    if(!andando)return quieto;const n=performance.now(),s=api.reloj?.();let t=(n-base)/1000;if(s!=null&&s>=0&&s<DURA/1000){const e=s-t;if(Math.abs(e)>.12)base-=e*1000;else base-=e*45;t=(n-base)/1000;}return Math.min(Math.max(t,0),DURA/1000);
  }
  function pulso(){
    if(!andando)return;latido=requestAnimationFrame(pulso);const t=hora(),f=Math.min(N-1,Math.floor(t*FPS));
    if(t>=DURA/1000){fin();return;}
    prepara(f);rueda(t);
    if(listo(f)){espera=0;if(f!==ultimo||f>=CLIP[0]&&f<CLIP[1])dibuja(f);}
    else{      // no alcanzó a llegar: se sostiene el último cuadro un instante, y si sigue sin estar, al título
      const n=performance.now();if(!espera)espera=n;else if(n-espera>PACIENCIA){fin();return;}}
    if(Math.abs(t-avisado)>.12){avisado=t;avisa('timeupdate');}
  }
  function fin(){andando=false;termino=true;quieto=DURA/1000;cancelAnimationFrame(latido);avisa('timeupdate');avisa('ended');}
  const api={
    DURA,FPS,N,P,M,USO,MUSICA,archivos,primero,trae,pinta,suena,nivel,mide,reloj:null,logo:null,
    pone(nodo){el=nodo;lienzo=document.createElement('canvas');g0=lienzo.getContext('2d',{alpha:false});el.append(lienzo);},
    usa(o){Object.assign(im,o.im||{});if(o.P){for(const k in P)delete P[k];Object.assign(P,o.P);}if(o.calle)calle=o.calle;},      // para el exportador: otras láminas y otro clip, la misma intro
    get lista(){return !!(im.ciudad&&im.santiago);},get src(){return im.ciudad||andando?'capas':'';},get cinta(){return cinta;},get cuadro(){return ultimo;},
    get duration(){return DURA/1000;},get paused(){return !andando;},get ended(){return termino;},
    get currentTime(){return hora();},
    set currentTime(s){termino=false;quieto=s;base=performance.now()-s*1000;ultimo=-1;espera=0;sinCinta=false;if(s*FPS<CLIP[0])sueltaCinta();prepara(Math.floor(s*FPS));},
    // Parte en el mismo toque: nada aquí espera permiso del navegador, a diferencia de un video.
    play(){
      if(!api.lista&&quieto<.05)return Promise.reject(new Error('la intro no ha llegado'));
      medida();if(termino){termino=false;quieto=0;}if(!andando){base=performance.now()-quieto*1000;andando=true;espera=0;}
      if(quieto*FPS<CLIP[1]&&!sinCinta)traeCinta(true);if(cinta?.corre)cinta.play().catch(()=>{});
      cancelAnimationFrame(latido);latido=requestAnimationFrame(pulso);return new Promise(r=>requestAnimationFrame(()=>{if(andando)avisa('playing');r();}));
    },
    pause(){if(!andando)return;quieto=hora();andando=false;cancelAnimationFrame(latido);cinta?.pause();},
    // Terminada, se suelta lo abierto. Lo bajado queda en la memoria del navegador para verla otra vez.
    guarda(){api.pause();for(const n in USO)sueltaUna(n);NOTAS.forEach(k=>sueltaUna('nota'+k));sueltaCinta();for(const c of [grupo,reflejo,letras])if(c)c.width=0;grupo=reflejo=letras=null;grupoW=0;lienzo.width=lienzo.height=1;ultimo=-1;quieto=0;},
    ajusta(){if(!lienzo||!andando&&!im.ciudad)return;const W=ancho;medida();if(W!==ancho)grupoW=0;if(ultimo<0&&!andando&&api.lista&&!termino)dibuja(Math.floor(quieto*FPS));},
    addEventListener:(...a)=>el.addEventListener(...a),get classList(){return el.classList;}
  };
  return api;
})();
