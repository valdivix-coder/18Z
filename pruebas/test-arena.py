"""
LA ARENA — los dos golpes, la carga, y que el combate no se trabe.

Lo que vigila, y por que cada cosa:

 · PUÑO Y PATADA TIENEN QUE SER DISTINTOS. Dos botones que hacen lo
   mismo son un boton con dos nombres. Aqui se MIDE la diferencia:
   alcance, dano y empuje. Si alguien los iguala "para simplificar",
   esto cae.
 · EL ESPECIAL SALE AL SOLTAR, no al llegar a la carga. Es lo que lo
   convierte en una decision en vez de un temporizador.
 · Y NO SALE SI NO SE CARGO. Un toque corto es un puno, siempre.
 · EL PARTE NO PUEDE TAPAR LA PELEA. Ya paso: `hidden` no hace nada
   contra un `display:flex` propio, asi que el cartel se quedaba
   encima del combate y el juego parecia colgado.
 · LA SIMULACION VA A PASO FIJO. Si el combate dependiera de los
   cuadros, el alcance de un golpe cambiaria segun el telefono.
"""
import asyncio
from playwright.async_api import async_playwright
import ayuda
from ayuda import ok

async def a_la_arena(pg, casilla=0):
    await ayuda.a_seleccion(pg)
    await pg.wait_for_timeout(1500)
    await ayuda.tocar_casilla(pg, casilla)
    await pg.wait_for_timeout(300)
    await ayuda.tocar(pg, "#goBtn")
    await pg.wait_for_timeout(4200)
    await pg.click("#bSigue")
    await pg.wait_for_timeout(400)

async def tecla(pg, k, tipo):
    await pg.evaluate("([k,t])=>document.dispatchEvent(new KeyboardEvent(t,{key:k,bubbles:true}))",
                      [k, tipo])

async def main():
    async with async_playwright() as pw:
        b, pg, errores, malas = await ayuda.abrir(pw, con_audio=True)
        await ayuda.al_titulo(pg)
        await a_la_arena(pg)

        e = await pg.evaluate("ARENA.estado")
        ok(e["modo"] == "pelea", "la pelea arranco", e)
        ok(e["oleada"] == 1 and e["zombis"] > 0, "hay oleada y hay zombis", e)

        # ---- EL PARTE NO TAPA LA PELEA ----
        tapa = await pg.evaluate("""(()=>{
          const p=document.getElementById('parte');
          return {attr:p.hidden, display:getComputedStyle(p).display};
        })()""")
        ok(tapa["attr"] and tapa["display"] == "none",
           "el parte se quita de verdad al pelear, no solo con el atributo", tapa)

        # ---- PUÑO Y PATADA SON DISTINTOS, medido ----
        # Se coloca un zombi a una distancia a la que SOLO la patada
        # llega. Si los dos tuvieran el mismo alcance, el puno tambien
        # le pegaria y la comprobacion cae.
        async def golpe_a(dist, teclaG):
            return await pg.evaluate("""async ([dist,k]) => {
              const E=ARENA.__pruebas;
              E.colocar(dist);
              const antes=E.vidaZ();
              document.dispatchEvent(new KeyboardEvent('keydown',{key:k,bubbles:true}));
              document.dispatchEvent(new KeyboardEvent('keyup',{key:k,bubbles:true}));
              await new Promise(r=>setTimeout(r,260));
              return {antes, despues:E.vidaZ(), x:E.xZ()};
            }""", [dist, teclaG])

        hay_sonda = await pg.evaluate("!!(window.ARENA && ARENA.__pruebas)")
        ok(hay_sonda, "la arena expone su sonda de pruebas")
        if hay_sonda:
            lejos = 140          # fuera del puno (118), dentro de la patada (158)
            r = await golpe_a(lejos, "j")
            ok(r["despues"] == r["antes"],
               f"a {lejos} px el PUÑO no alcanza", r)
            r = await golpe_a(lejos, "k")
            ok(r["despues"] < r["antes"],
               f"y a {lejos} px la PATADA si alcanza", r)

            # la patada pega mas fuerte y EMPUJA
            cerca = 90
            rp = await golpe_a(cerca, "j")
            rk = await golpe_a(cerca, "k")
            dp = rp["antes"] - rp["despues"]
            dk = rk["antes"] - rk["despues"]
            ok(dk > dp, "la patada hace mas dano que el puno", f"patada {dk} vs puno {dp}")
            emp = await pg.evaluate("""async () => {
              const E=ARENA.__pruebas;
              E.colocar(90); const x0=E.xZ();
              document.dispatchEvent(new KeyboardEvent('keydown',{key:'k',bubbles:true}));
              document.dispatchEvent(new KeyboardEvent('keyup',{key:'k',bubbles:true}));
              await new Promise(r=>setTimeout(r,420));
              return {x0, x1:E.xZ()};
            }""")
            ok(abs(emp["x1"] - emp["x0"]) > 20, "y la patada EMPUJA al zombi", emp)

            # ---- LA CARGA ----
            est = await pg.evaluate("ARENA.estado")
            ok(not est["cargado"], "el puno empieza sin carga")
            await tecla(pg, "j", "keydown")
            await pg.wait_for_timeout(220)
            ok(not await pg.evaluate("ARENA.estado.cargado"),
               "a los 220 ms todavia no esta cargado")
            ok(await pg.evaluate("document.getElementById('bPuno').classList.contains('cargando')"),
               "pero el boton ya esta avisando que carga")
            await pg.wait_for_timeout(600)
            ok(await pg.evaluate("ARENA.estado.cargado"),
               "pasados los 600 ms queda cargado")
            ok(await pg.evaluate("document.getElementById('bPuno').classList.contains('listo')"),
               "y el boton lo dice")
            # el especial sale AL SOLTAR
            ok(await pg.evaluate("ARENA.estado.enfria") == 0,
               "y mientras se sostiene, el especial NO ha salido todavia")
            await tecla(pg, "j", "keyup")
            await pg.wait_for_timeout(200)
            ok(await pg.evaluate("ARENA.estado.enfria") > 0,
               "al soltar sale el especial y entra en enfriamiento")

            # un toque corto NO gasta el especial
            await pg.evaluate("ARENA.__pruebas.enfriarYa()")
            await tecla(pg, "j", "keydown")
            await pg.wait_for_timeout(80)
            await tecla(pg, "j", "keyup")
            await pg.wait_for_timeout(200)
            ok(await pg.evaluate("ARENA.estado.enfria") == 0,
               "un toque corto es un puno normal: no gasta el especial")

        # ---- PASO FIJO: la simulacion no depende de los cuadros ----
        fijo = await pg.evaluate("""(()=>{
          const s=ARENA.__pruebas ? ARENA.__pruebas.PASO : null;
          return s;
        })()""")
        ok(abs((fijo or 0) - 1/60) < 1e-9, "el paso de simulacion es fijo a 60 Hz", fijo)

        # ---- PAUSA ----
        await pg.evaluate("document.getElementById('bPausa').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))")
        await pg.wait_for_timeout(300)
        ok(await pg.evaluate("ARENA.estado.modo") == "pausa", "el boton de pausa pausa")
        ok(not await pg.evaluate("document.getElementById('parte').hidden"),
           "y el parte aparece")
        await pg.click("#bSigue")
        await pg.wait_for_timeout(400)
        ok(await pg.evaluate("ARENA.estado.modo") == "pelea", "y SEGUIR vuelve a la pelea")

        # ---- EL PARTE FINAL y el atajo para cambiar de luchador ----
        ok(await pg.evaluate("document.getElementById('bOtro').hidden"),
           "«OTRO LUCHADOR» no aparece a mitad de pelea: seria una salida accidental")
        await pg.evaluate("ARENA.__pruebas.rendirse()")
        await pg.wait_for_timeout(600)
        ok(await pg.evaluate("ARENA.estado.modo") == "fin", "la pelea termina al caer")
        ok(not await pg.evaluate("document.getElementById('bOtro').hidden"),
           "y ahi si aparece «OTRO LUCHADOR»")
        quien = await pg.evaluate("ARENA.estado.quien")
        await pg.click("#bOtro")
        await pg.wait_for_timeout(2200)
        ok(not await pg.evaluate("ARENA.abierta"), "el atajo cierra la arena")
        ok(await pg.evaluate("SEL.abierta"),
           "y lleva DIRECTO a la seleccion, sin pasar por la portada")

        # volver a entrar con otro, para comprobar que no queda nada pegado
        await pg.wait_for_timeout(1400)
        await ayuda.tocar_casilla(pg, 2)
        await pg.wait_for_timeout(300)
        await ayuda.tocar(pg, "#goBtn")
        await pg.wait_for_timeout(4200)
        e2 = await pg.evaluate("ARENA.estado")
        ok(e2["quien"] != quien, "la segunda pelea es con OTRO personaje", [quien, e2["quien"]])
        ok(e2["vida"] == 100 and e2["oleada"] == 1 and e2["puntos"] == 0,
           "y arranca de cero: no arrastra vida, oleada ni puntos", e2)
        await pg.click("#bSigue")
        await pg.wait_for_timeout(400)

        # ---- SALIR deja todo limpio ----
        await pg.click("#bSalir")
        await pg.wait_for_timeout(1300)
        fin = await pg.evaluate("""({arena:ARENA.abierta,
          oculta:document.getElementById('pg-arena').hidden,
          modo:ARENA.estado.modo})""")
        ok(not fin["arena"] and fin["oculta"] and fin["modo"] == "off",
           "salir cierra la arena del todo", fin)

        ok(not errores, "sin errores de JavaScript", errores[:2])
        ok(not malas, "sin recursos que falten", malas[:3])
        await b.close()
    ayuda.resumen("test-arena")

asyncio.run(main())
