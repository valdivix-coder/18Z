"""LA GUARDIA DEL SELECTOR TIENE QUE PARECER UN CUERPO, NO UN PENDULO.

Reportado mirandola: «se ve muy fluido pero poco humano». No era falta
de movimiento. Todo —peso, flexion y finta— salia del MISMO seno a la
MISMA frecuencia, y un cuerpo no se mueve asi: se asienta al apoyar,
rebota un poco, respira a su propio ritmo y las manos llegan tarde.

Medir «humano» no se puede. Lo que si se puede medir es que la pose NO
SEA PERIODICA EN SU PROPIO CICLO, que es la consecuencia observable de
que la respiracion vaya a 3,1 s mientras el peso va a 1,92 y de que la
finta cambie de fase en cada vuelta. Si alguien «ordena» los periodos
para que casen, el bucle se vuelve a notar y esto cae.

DOS MEDIDAS QUE SE PROBARON Y NO SIRVEN, anotadas para que nadie las
vuelva a escribir creyendo que prueban algo:

 · «Que no sea un seno», por minimos cuadrados contra el seno base:
   7,3 % de residuo con la version mecanica y 8,1 % con esta. No
   separa. Un traslado con mesetas se parece muchisimo a un seno aunque
   se vea distinto.
 · «Que el peso se apoye», contando muestras de velocidad casi nula:
   19 % contra 22 %. Tampoco separa, porque la flexion ya frenaba el
   centro de masa en la version anterior.

La que si separa: la diferencia de pose a un ciclo exacto de distancia.
0,22 px con la version mecanica, 1,51 px con esta — siete veces.

Se mide sobre el LIENZO renderizado y no sobre las formulas: lo que
importa es lo que se ve, y las formulas viven dentro de un cierre.
"""
import asyncio
from playwright.async_api import async_playwright
import ayuda
from ayuda import ok

MUESTRAS = 64
PASO_MS = 70          # ~14 Hz, para seguir las curvas, sin imponer frecuencia al navegador
CICLO = 1.92


async def main():
    async with async_playwright() as pw:
        b = await ayuda.navegador(pw, args=["--autoplay-policy=no-user-gesture-required"])
        pg = await b.new_page(viewport={"width": 844, "height": 390}, has_touch=True)
        errores = []
        pg.on("pageerror", lambda e: errores.append(str(e)))
        await pg.goto(ayuda.servidor())
        await pg.wait_for_timeout(800)
        await pg.tap("#casaIr"); await pg.tap("#skip")
        await pg.wait_for_selector("#title.ready")
        await pg.tap("#cta")
        await pg.wait_for_timeout(1400)

        quien = await pg.evaluate("GRILLA.find(h=>h.power).id")
        ok(bool(quien), "hay alguien jugable con guardia", quien)
        await pg.evaluate("i=>{const k=GRILLA.findIndex(h=>h.id===i);"
                          "document.querySelectorAll('#slots .slot')[k]"
                          ".dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}));}", quien)
        await pg.wait_for_function("!document.getElementById('guardia').hidden", timeout=8000)

        # El recorrido: centro de masa horizontal del TERCIO DE ARRIBA del
        # lienzo —la cabeza y los punos— cuadro a cuadro.
        serie = await pg.evaluate("""async ([n,ms])=>{
          const cv=document.getElementById('guardia');
          const g=cv.getContext('2d',{willReadFrequently:true});
          const out=[];
          for(let i=0;i<n;i++){
            const alto=Math.floor(cv.height/3);
            const d=g.getImageData(0,0,cv.width,alto).data;
            let sx=0, sy=0, tot=0;
            for(let p=3;p<d.length;p+=4){
              const al=d[p]; if(al<40) continue;
              const px=(p>>2)%cv.width, py=Math.floor((p>>2)/cv.width);
              sx+=px*al; sy+=py*al; tot+=al;
            }
            out.push(tot?[performance.now(), sx/tot, sy/tot]:null);
            await new Promise(r=>setTimeout(r,ms));
          }
          return out;
        }""", [MUESTRAS, PASO_MS])
        serie = [s for s in serie if s]
        ok(len(serie) > MUESTRAS * 0.8, "se pudo seguir la guardia", len(serie))

        n = len(serie)
        t0 = serie[0][0]
        t = [(s[0] - t0) / 1000 for s in serie]
        x = [s[1] for s in serie]
        y = [s[2] for s in serie]

        # 1. QUE SE MUEVA
        rec = max(x) - min(x)
        ayuda.nota(f"recorrido horizontal de la guardia: {rec:.2f} px")
        ok(rec > 1.5, "la guardia se mueve", f"{rec:.2f} px")
        ok((max(y) - min(y)) > 0.6, "y tambien en vertical (respira y flexiona)",
           f"{max(y)-min(y):.2f} px")

        # LO QUE DE VERDAD SEPARA: que no se repita cada ciclo
        # Se comparan pares separados un ciclo exacto. Si la pose fuera
        # periodica en 1,92 s, la diferencia seria ~0.
        pares = []
        for i, ti in enumerate(t):
            objetivo = ti + CICLO
            j = min(range(n), key=lambda k: abs(t[k] - objetivo))
            if abs(t[j] - objetivo) < 0.05:
                pares.append(abs(x[i] - x[j]) + abs(y[i] - y[j]))
        if ok(len(pares) >= 8, "hay pares separados un ciclo exacto", len(pares)):
            medio = sum(pares) / len(pares)
            ayuda.nota(f"diferencia a un ciclo de distancia: {medio:.3f} px")
            # 0,6 px esta elegido entre las DOS medidas, no para que
            # pase: la version mecanica da 0,22 y esta 1,51.
            ok(medio > 0.6,
               "un ciclo despues la pose NO es la misma (la respiracion va a otro ritmo)",
               f"{medio:.3f} px · la version mecanica daba 0,22")

        # Todos deben llegar a la guardia correcta, incluso después de otro retrato.
        for i, personaje in enumerate(await pg.evaluate("GRILLA.map(h=>h.id)")):
            muestra = await pg.evaluate("""async i=>{
              slots.children[i].click();
              await p1Sprite.decode();
              const fotos=[];
              let suelas=null, estables=true;
              for(let j=0;j<4;j++){
                await new Promise(r=>setTimeout(r,95));
                if(!guardia.hidden){
                  fotos.push(guardia.toDataURL());
                  const y=Math.ceil(guardia.height*.87);
                  const d=guardia.getContext('2d').getImageData(0,y,guardia.width,guardia.height-y).data;
                  if(!suelas)suelas=d;
                  else if(d.length!==suelas.length||!d.every((z,k)=>z===suelas[k]))estables=false;
                }
              }
              return [p1Sprite.getAttribute('src'),fotos.length,new Set(fotos).size,estables&&!!suelas&&suelas.some((z,k)=>k%4===3&&z>160)];
            }""", i)
            ok(muestra[0] == f'assets/p-{personaje}.webp' and muestra[1] == 4 and muestra[2] > 1,
               f'{personaje} · figura propia y guardia activa', muestra)

            ok(muestra[3],f"{personaje} · las suelas no se deslizan durante la guardia",muestra)

        ok(not errores, "sin errores de JavaScript", errores[:2])
        await b.close()
    ayuda.resumen("test-guardia")


asyncio.run(main())
