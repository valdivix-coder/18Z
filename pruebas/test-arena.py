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
 · NADIE ARRANCA NI FRENA EN UN CUADRO. La entrada da aceleracion y el
   roce frena: soltar la palanca tiene que dejar unos centimetros de
   deslizamiento, no clavar al personaje. Es la diferencia entre un
   cuerpo y una ficha arrastrada.
 · EL ALCANCE SE MIDE EN EL SUELO. Con perspectiva, el mismo golpe
   ocupa menos pixeles al fondo — pero tambien tiene que ALCANZAR
   menos, o pegaria mas lejos justo donde se dibuja mas chico.
 · DOS CUERPOS NO OCUPAN EL MISMO SITIO. Antes el jugador se podia
   quedar DENTRO de un zombi y no habia forma de saber a quien se le
   estaba pegando.
 · UN ZOMBI MUERTO SE CAE, no se esfuma. Lo que hace que rematar a uno
   se sienta es verlo caer.
 · EL ESCENARIO SE HORNEA UNA VEZ. Si vuelve a reescalarse el fondo de
   1920x1080 en cada cuadro, nadie lo notaria mirando: se mide.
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

        # ================= LA FISICA DEL MOVIMIENTO =================
        if hay_sonda:
            # --- INERCIA: ni arranca ni frena en un cuadro ---
            # Se mide con pasos de simulacion a mano y no esperando
            # cuadros: asi el resultado no depende de cuando el navegador
            # decida entregar el siguiente.
            inercia = await pg.evaluate("""(()=>{
              const E=ARENA.__pruebas;
              E.colocar(400);                 // el zombi lejos, que no estorbe
              E.palanca(1,0);
              const y0=E.yYo();
              E.pasos(1);  const v1=E.vYo();  // un solo paso con la palanca a fondo
              E.pasos(14); const vTope=E.vYo();
              E.palanca(0,0);
              E.pasos(1);  const vSuelta=E.vYo();
              let n=0; while(E.vYo()>1 && n<120){ E.pasos(1); n++; }
              return {v1, vTope, vSuelta, pasosHastaParar:n, y0};
            })()""")
            ok(0 < inercia["v1"] < inercia["vTope"],
               "un solo cuadro de palanca no pone al personaje a tope",
               inercia)
            ok(inercia["vSuelta"] > 0,
               "y soltar la palanca no lo clava en el sitio", inercia["vSuelta"])
            ok(2 <= inercia["pasosHastaParar"] <= 20,
               "frena en unos pocos cuadros, ni de golpe ni patinando",
               f"{inercia['pasosHastaParar']} pasos")

            # --- PERSPECTIVA: el mismo golpe alcanza MENOS al fondo ---
            # Si el alcance no escalara, la patada llegaria igual de lejos
            # arriba que abajo, y arriba todo se dibuja mas chico: se
            # veria pegar al aire.
            fr = await pg.evaluate("ARENA.__pruebas.franja()")
            escalas = await pg.evaluate("""(()=>{
              const E=ARENA.__pruebas, f=E.franja();
              return {fondo:E.escala(f[0]), frente:E.escala(f[1])};
            })()""")
            ok(escalas["fondo"] < escalas["frente"],
               "quien esta al fondo se dibuja mas chico",
               escalas)
            async def patada_en(y, dist):
                return await pg.evaluate("""async ([y,dist]) => {
                  const E=ARENA.__pruebas;
                  E.colocar(dist); E.ponY(y);
                  const antes=E.vidaZ();
                  document.dispatchEvent(new KeyboardEvent('keydown',{key:'k',bubbles:true}));
                  document.dispatchEvent(new KeyboardEvent('keyup',{key:'k',bubbles:true}));
                  await new Promise(r=>setTimeout(r,260));
                  return {antes, despues:E.vidaZ()};
                }""", [y, dist])
            # 140 px: dentro de la patada al frente (158), fuera al fondo
            # (158 x 0,80 = 126). Los dos numeros salen de la tabla, no de
            # tantear hasta que pase.
            pf = await patada_en(fr[1], 140)
            pz = await patada_en(fr[0], 140)
            ok(pf["despues"] < pf["antes"], "al frente la patada alcanza a 140 px", pf)
            ok(pz["despues"] == pz["antes"],
               "y al fondo, con el mismo golpe, ya no alcanza", pz)

            # --- DOS CUERPOS NO OCUPAN EL MISMO SITIO ---
            choque = await pg.evaluate("""(()=>{
              const E=ARENA.__pruebas;
              E.colocar(0);                    // encima, exactamente
              E.palanca(0,0); E.pasos(12);
              const d1=E.distancia();
              E.colocar(0); E.palanca(1,0);    // y empujando contra el
              E.pasos(40);
              const d2=E.distancia();
              E.palanca(0,0);
              return {d1, d2};
            })()""")
            ok(choque["d1"] > 40,
               "dos cuerpos encima se separan en vez de superponerse", choque["d1"])
            ok(choque["d2"] > 40,
               "y empujando contra uno tampoco se le entra dentro", choque["d2"])

            # --- UN ZOMBI MUERTO SE CAE, no se esfuma ---
            caer = await pg.evaluate("""async () => {
              const E=ARENA.__pruebas;
              E.colocar(90);
              // bajarle la vida a un golpe de distancia y rematarlo
              // `ponX` y no `colocar`: recoloca sin reponer la vida, o el
              // zombi seria inmortal y el bucle no probaria nada.
              for(let i=0;i<14 && E.vidaZ()>0;i++){
                document.dispatchEvent(new KeyboardEvent('keydown',{key:'k',bubbles:true}));
                document.dispatchEvent(new KeyboardEvent('keyup',{key:'k',bubbles:true}));
                await new Promise(r=>setTimeout(r,230));
                if(E.vidaZ()>0) E.ponX(90);
              }
              const justo = {vida:E.vidaZ(), muertos:E.muertos(),
                             zombis:ARENA.estado.zombis};
              E.pasos(50);                       // casi un segundo
              const luego = {muertos:E.muertos(), zombis:ARENA.estado.zombis};
              return {justo, luego};
            }""")
            # `vida` puede venir en None: si el cuerpo se esfumara en el
            # cuadro del golpe —que es justo lo que esto vigila— ya no
            # habria a quien preguntarle. Se acepta como "murio" y el
            # fallo lo canta la comprobacion siguiente, con su mensaje,
            # en vez de reventar aqui sin decir por que.
            murio = caer["justo"]["vida"] is None or caer["justo"]["vida"] <= 0
            ok(murio, "se pudo rematar al zombi", caer["justo"])
            ok(caer["justo"]["muertos"] >= 1,
               "el cuerpo sigue en pantalla el cuadro en que muere", caer["justo"])
            ok(caer["luego"]["muertos"] == 0,
               "y se retira solo cuando termina de caer", caer["luego"])

            # --- LA SACUDIDA MUEVE LA CAMARA, NO A LOS ACTORES ---
            sac = await pg.evaluate("""(()=>{
              const E=ARENA.__pruebas;
              E.colocar(90); E.palanca(0,0);
              const y0=E.yYo();
              document.dispatchEvent(new KeyboardEvent('keydown',{key:'k',bubbles:true}));
              document.dispatchEvent(new KeyboardEvent('keyup',{key:'k',bubbles:true}));
              const t=E.temblor();
              E.pasos(2);
              return {t, y0, y1:E.yYo()};
            })()""")
            ok(sac["t"] > 0, "pegar sacude la camara", sac["t"])
            ok(abs(sac["y1"] - sac["y0"]) < 0.001,
               "pero la profundidad del personaje no se mueve con ella", sac)

            # --- EL ESCENARIO SE HORNEA UNA VEZ ---
            esc = await pg.evaluate("ARENA.__pruebas.escena()")
            ok(esc and esc["w"] > 0 and esc["h"] > 0,
               "el escenario esta compuesto en un lienzo aparte", esc)
            coste = await pg.evaluate("ARENA.__pruebas.costePintar(90)")
            ayuda.nota(f"coste de un cuadro de dibujo: {coste:.2f} ms")
            ok(coste < 16.6,
               "y un cuadro de dibujo cabe en los 60 por segundo",
               f"{coste:.2f} ms")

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

        # volver a entrar, para comprobar que no queda nada pegado
        await pg.wait_for_timeout(1400)
        await ayuda.tocar_casilla(pg, 0)
        await pg.wait_for_timeout(300)
        await ayuda.tocar(pg, "#goBtn")
        await pg.wait_for_timeout(4200)
        e2 = await pg.evaluate("ARENA.estado")
        jug = await ayuda.jugables(pg)
        ok(e2["quien"] in jug, "solo se pelea con quien esta habilitado", e2["quien"])
        ok(e2["vida"] == 100 and e2["oleada"] == 1 and e2["puntos"] == 0,
           "y arranca de cero: no arrastra vida, oleada ni puntos", e2)
        # y si llega un id que NO esta habilitado —una pantalla vieja en
        # cache, un enlace guardado— se cae al primero en vez de arrancar
        # una pelea con alguien que todavia no esta afinado
        caida = await pg.evaluate("""(()=>{
          const otro=ELENCO.map(p=>p.id).find(i=>JUGABLES_IDS.indexOf(i)<0);
          return otro||null;
        })()""")
        if ok(caida is not None, "hay alguien del elenco todavia en PRONTO", caida):
            ok(quien in jug, "la primera pelea tambien fue con quien corresponde", quien)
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
