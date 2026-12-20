"""EL JUEGO NO CAMBIA DE TAMANO SOLO.

Reportado jugando: «a veces se agranda la pantalla, como si yo la
ampliara; eso desarma la jugabilidad». No era el telefono. El ancho del
MUNDO salia de la proporcion del area visible (`540*vw/vh`), y en un
telefono esa proporcion cambia sin que nadie toque nada: al desplazar,
la barra del navegador se esconde y el alto crece.

Medido antes del arreglo, a 844 px de ancho —un iPhone en horizontal—:

    alto 390 (barra a la vista)  ->  mundo 1169 px, escala 0,722
    alto 414                     ->  mundo 1101 px, escala 0,767
    alto 430 (barra escondida)   ->  mundo 1060 px, escala 0,796

Un 10 % de zoom y 109 px de mundo por un gesto que el jugador no hizo, y
con el combate corriendo: los botones se mueven bajo el pulgar.

Lo que se fija aqui:
 · el ancho logico NO se mueve en todo el recorrido de la barra;
 · menos todavia mientras se pelea, pase lo que pase;
 · el escalado SI sigue al area visible, porque de lo contrario con
   menos alto el juego se saldria de la pantalla;
 · y una ROTACION si rehace la medida — sin esto, «congelar» seria
   dejar el juego con el tamano equivocado para siempre, y la prueba
   pasaria por el motivo contrario al que se busca.
"""
import asyncio
from playwright.async_api import async_playwright
import ayuda
from ayuda import ok


async def medir(pg):
    return await pg.evaluate("""(()=>{
      const s=document.getElementById('stage');
      const m=/scale\\(([\\d.]+)\\)/.exec(s.style.transform||'');
      return {mundo:STAGE_W, escala:m?parseFloat(m[1]):null,
              cv:document.getElementById('fight').width,
              iw:innerWidth, ih:innerHeight};
    })()""")


async def main():
    async with async_playwright() as pw:
        b = await ayuda.navegador(pw, args=["--autoplay-policy=no-user-gesture-required"])
        pg = await b.new_page(viewport={"width": 844, "height": 390}, has_touch=True)
        errores = []
        pg.on("pageerror", lambda e: errores.append(str(e)))
        await pg.goto(ayuda.servidor())
        await pg.wait_for_timeout(900)
        await pg.tap("#skip")
        await pg.wait_for_selector("#title.ready")
        await pg.tap("#roster")
        await pg.wait_for_function("Arena.state.mode==='fight'")
        await pg.wait_for_timeout(500)

        base = await medir(pg)
        ok(base["mundo"] >= 960, "el mundo tiene un ancho", base)

        # EL RECORRIDO DE LA BARRA DEL NAVEGADOR. En un iPhone en
        # horizontal son unos 40 px de alto; se barre de sobra.
        vistos = []
        for alto in (414, 430, 402, 375, 390, 440):
            await pg.set_viewport_size({"width": 844, "height": alto})
            await pg.wait_for_timeout(220)
            vistos.append((alto, await medir(pg)))
        mundos = sorted({v["mundo"] for _, v in vistos} | {base["mundo"]})
        ok(len(mundos) == 1,
           "el ancho del mundo no se mueve en todo el recorrido de la barra",
           {a: v["mundo"] for a, v in vistos})
        lienzos = {v["cv"] for _, v in vistos} | {base["cv"]}
        ok(len(lienzos) == 1, "ni el lienzo del combate", sorted(lienzos))

        # El escalado SI tiene que responder: con menos alto del que el
        # mundo necesita, el juego se ve mas chico en vez de salirse.
        chico = [v for a, v in vistos if a == 375][0]
        grande = [v for a, v in vistos if a == 440][0]
        ok(chico["escala"] < grande["escala"] or
           abs(chico["escala"] - grande["escala"]) < 1e-9,
           "el escalado nunca CRECE al achicarse la ventana",
           {"375": chico["escala"], "440": grande["escala"]})
        ok(chico["escala"] * 540 <= 375 + 1,
           "y con poco alto el juego cabe entero en la pantalla",
           chico["escala"] * 540)

        # Y que no sea que congelamos todo: una ROTACION rehace la medida.
        await pg.set_viewport_size({"width": 844, "height": 390})
        await pg.wait_for_timeout(200)
        antes = await medir(pg)
        await pg.evaluate("document.getElementById('pause').click()")
        await pg.wait_for_timeout(200)
        await pg.evaluate("document.getElementById('exit').click()")
        await pg.wait_for_timeout(400)
        await pg.set_viewport_size({"width": 1280, "height": 500})
        await pg.wait_for_timeout(300)
        otra = await medir(pg)
        ok(otra["mundo"] != antes["mundo"],
           "una ventana de verdad distinta si vuelve a medir el mundo",
           {"antes": antes["mundo"], "ahora": otra["mundo"]})

        # EL ZOOM CON DOS DEDOS. Aqui hay dos cosas que parecen una y
        # no lo son, y confundirlas rompio una prueba que ya existia:
        #   · el ENCUADRE si tiene que seguir al area visible mientras
        #     se amplia, o los botones quedan fuera de la pantalla
        #     (`test-inicio` lo fija desde antes y no se toca);
        #   · el ANCHO DEL MUNDO no puede moverse, porque entonces
        #     ampliar con los dedos cambiaria la partida.
        # Se comprueba lo segundo: con el zoom puesto, ni siquiera un
        # cambio brusco de ventana mueve el mundo.
        await pg.evaluate("""(()=>{
          const vv=window.visualViewport;
          Object.defineProperty(vv,'scale',{configurable:true,get:()=>2});
        })()""")
        antes_zoom = await medir(pg)
        await pg.set_viewport_size({"width": 1000, "height": 640})
        await pg.wait_for_timeout(260)
        con_zoom = await medir(pg)
        ok(con_zoom["mundo"] == antes_zoom["mundo"],
           "con el dedo ampliando, el ancho del mundo no se mueve",
           {"antes": antes_zoom["mundo"], "con zoom": con_zoom["mundo"]})
        await pg.evaluate("delete window.visualViewport.scale; fit();")
        await pg.wait_for_timeout(200)
        suelto = await medir(pg)
        ok(suelto["mundo"] != con_zoom["mundo"],
           "y al soltar vuelve a medir la ventana de verdad",
           {"con zoom": con_zoom["mundo"], "suelto": suelto["mundo"]})

        ok(not errores, "sin errores de JavaScript", errores[:2])
        await b.close()
    ayuda.resumen("test-estable")


asyncio.run(main())
