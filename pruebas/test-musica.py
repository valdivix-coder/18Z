"""
MUSICA — que suene, que tenga pulso, y que se CALLE al pelear.

Esta suite existe porque la musica falla de maneras que no se ven en
ninguna captura de pantalla:

 · un agendador roto no suena y la pantalla se ve idéntica;
 · un bus mal conectado deja la banda sonora sonando dentro del
   combate, que es justo lo que Simon pidio que NO pasara;
 · y un colchon demasiado alto tapa el ritmo, asi que "suena" pero no
   se oye el pulso.

Por eso aqui no se miran banderas: se MIDE la senal con un analizador
colgado del bus de musica. Lo que se comprueba es lo que entra por el
oido, no lo que el codigo cree estar haciendo.
"""
import asyncio
from playwright.async_api import async_playwright
import ayuda
from ayuda import ok

async def rms(pg, bus="mus", ms=1200):
    """Energia media de un bus, muestreada en el navegador."""
    return await pg.evaluate("""async ([bus, ms]) => {
      const an=A.ctx.createAnalyser(); an.fftSize=1024; an.smoothingTimeConstant=0;
      A[bus].connect(an);
      const td=new Float32Array(an.fftSize), v=[];
      const t0=performance.now();
      while(performance.now()-t0 < ms){
        an.getFloatTimeDomainData(td);
        let s=0; for(const x of td) s+=x*x;
        v.push(Math.sqrt(s/td.length));
        await new Promise(r=>setTimeout(r,20));
      }
      A[bus].disconnect(an);
      return v;
    }""", [bus, ms])

async def main():
    async with async_playwright() as pw:
        b, pg, errores, malas = await ayuda.abrir(pw, con_audio=True)
        await ayuda.al_titulo(pg)
        await pg.wait_for_timeout(2600)

        # ---- los buses existen y estan separados ----
        buses = await pg.evaluate("""({mus:!!A.mus, amb:!!A.amb, sfx:!!A.bus,
          vmus:A.mus?+A.mus.gain.value.toFixed(3):null,
          vamb:A.amb?+A.amb.gain.value.toFixed(3):null})""")
        ok(buses["mus"] and buses["amb"] and buses["sfx"],
           "hay tres buses: musica, ambiente y efectos", buses)
        ok(buses["vmus"] > 0.1, "la musica entra con nivel propio", buses["vmus"])

        # ---- suena de verdad en la portada ----
        v = await rms(pg, "mus", 1600)
        pico = max(v)
        ok(pico > 0.01, "la banda sonora suena en la portada", f"RMS maximo {pico:.4f}")
        ok(sum(1 for x in v if x > 0.004) > len(v) * 0.7,
           "y suena de forma continua, no un chasquido suelto",
           f"{sum(1 for x in v if x > 0.004)}/{len(v)} muestras con senal")

        # ---- TIENE PULSO: los golpes sobresalen de la base ----
        # Un colchon sin ritmo tambien da RMS alto. Lo que separa musica
        # de zumbido es que haya transitorios por encima de la base, asi
        # que se resta una media movil y se buscan los picos.
        v = await rms(pg, "mus", 5200)
        n = len(v)
        base = [sum(v[max(0,i-25):min(n,i+26)])/len(v[max(0,i-25):min(n,i+26)]) for i in range(n)]
        exceso = [v[i]-base[i] for i in range(n)]
        tope = max(exceso)
        medio = sum(base)/n
        ok(medio > 0, "hay base sobre la que medir")
        ok(tope/medio > 0.45, "la musica tiene PULSO: los golpes salen de la base",
           f"pico {tope:.4f} sobre base {medio:.4f} = {tope/medio:.2f}")
        picos = []
        for i in range(1, n-1):
            if exceso[i] > exceso[i-1] and exceso[i] >= exceso[i+1] and exceso[i] > tope*0.35:
                if not picos or i - picos[-1] > 8:
                    picos.append(i)
        ok(len(picos) >= 3, "y el pulso se repite", f"{len(picos)} golpes en {n*0.02:.1f} s")

        # El PERIODO se mide por AUTOCORRELACION y no contando picos.
        # Contandolos, cualquier cosa que ensucie la envolvente —bajar el
        # ducking, por ejemplo— inventa picos de mas y la prueba acusaba
        # al reloj de cojear cuando el reloj estaba bien. Una prueba que
        # falla senalando la causa equivocada manda a buscar donde no es.
        # La autocorrelacion encuentra cada cuanto se repite la senal sin
        # necesitar que los picos esten limpios.
        med = sum(exceso)/n
        cen = [x-med for x in exceso]
        def corr(k):
            return sum(cen[i]*cen[i+k] for i in range(n-k))/(n-k)
        c0 = corr(0) or 1e-12
        # el bombo cae en la corchea 1 y la 4 de un compas de 6 x 0,345 s,
        # o sea cada ~1,035 s. Se busca el mejor desfase entre 0,6 y 1,6 s.
        cand = [(corr(k)/c0, k*0.02) for k in range(30, 81)]
        mejor, periodo = max(cand)
        ayuda.nota(f"periodo dominante {periodo:.2f} s (esperado ~1.04), "
                   f"autocorrelacion {mejor:.2f}")
        ok(abs(periodo - 1.035) < 0.16,
           "y es REGULAR: el periodo medido es el del compas escrito",
           f"{periodo:.2f} s contra 1.035 s")

        # ---- EL DUCKING: lo sostenido se agacha en cada golpe ----
        # Es lo que hace que el ritmo se oiga por encima del colchon. Sin
        # el, la musica "suena" igual de fuerte pero el pulso se hunde.
        d = await pg.evaluate("""async () => {
          const v=[]; const t0=performance.now();
          while(performance.now()-t0 < 2600){
            v.push(MUS.__pruebas.colchon());
            await new Promise(r=>setTimeout(r,20));
          }
          return v;
        }""")
        d = [x for x in d if x is not None]
        ok(len(d) > 50, "se puede leer la ganancia del colchon", len(d))
        if d:
            hondo, alto = min(d), max(d)
            bajadas = sum(1 for i in range(1, len(d)) if d[i] < 0.92 <= d[i-1])
            ayuda.nota(f"colchon entre {hondo:.2f} y {alto:.2f}, {bajadas} bajadas en 2,6 s")
            ok(hondo < 0.88, "el colchon SE AGACHA en los golpes", f"minimo {hondo:.2f}")
            ok(alto > 0.97, "y vuelve a subir solo", f"maximo {alto:.2f}")
            ok(bajadas >= 2, "y lo hace una vez por golpe, no una sola", bajadas)

        # ---- la seleccion aprieta el arreglo, sin cortar ----
        await ayuda.a_seleccion(pg)
        await pg.wait_for_timeout(1800)
        e = await pg.evaluate("({sonando:MUS.sonando, nivel:+A.mus.gain.value.toFixed(3)})")
        ok(e["sonando"], "la musica no se corta al entrar a la seleccion", e)
        v = await rms(pg, "mus", 1200)
        ok(max(v) > 0.01, "y se sigue oyendo", f"RMS maximo {max(v):.4f}")

        # ---- EN LA ARENA NO HAY MUSICA ----
        await ayuda.tocar_casilla(pg, 0)
        await pg.wait_for_timeout(300)
        await ayuda.tocar(pg, "#goBtn")
        await pg.wait_for_timeout(4200)
        ok(await pg.evaluate("ARENA.abierta"), "la arena abrio")
        ok(not await pg.evaluate("MUS.sonando"), "la banda sonora se APAGA al pelear")
        v = await rms(pg, "mus", 1200)
        ok(max(v) < 0.004, "y el bus de musica queda en silencio medido",
           f"RMS maximo {max(v):.5f}")
        # ...pero el ambiente SIGUE: el silencio es de musica, no de sonido
        amb = await pg.evaluate("+A.amb.gain.value.toFixed(3)")
        ok(amb > 0.6, "el ambiente sube para ocupar su sitio", amb)
        v = await rms(pg, "amb", 1500)
        ok(max(v) > 0.004, "y se oye: la arena tiene incidentales, no silencio",
           f"RMS maximo {max(v):.4f}")

        # ---- al volver, la musica vuelve ----
        await pg.click("#bSalir")
        await pg.wait_for_timeout(2200)
        ok(await pg.evaluate("MUS.sonando"), "al volver a la portada la musica vuelve")
        v = await rms(pg, "mus", 1200)
        ok(max(v) > 0.008, "y se oye otra vez", f"RMS maximo {max(v):.4f}")

        # ---- silenciar PARA la musica, no solo la baja ----
        await ayuda.tocar(pg, "#sndBtn")
        await pg.wait_for_timeout(700)
        ok(not await pg.evaluate("A.on"), "el boton silencia")
        ok(not await pg.evaluate("MUS.sonando"),
           "y la musica deja de agendar compases, no solo de oirse")

        ok(not errores, "sin errores de JavaScript", errores[:2])
        ok(not malas, "sin recursos que falten", malas[:3])
        await b.close()
    ayuda.resumen("test-musica")

asyncio.run(main())
