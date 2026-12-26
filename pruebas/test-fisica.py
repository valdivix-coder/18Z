"""La simulacion da LO MISMO a 30, 60 y 120 cuadros por segundo.

Lo pide la guia grafica, seccion 06: «A 30, 60 y 120 Hz repetir las mismas
entradas con dt fijo. Registrar paso, id, vida y posicion.»

Por que importa, y por que no basta con mirar el codigo: `loop()` acumula
deuda y llama a `tick()` con un paso fijo de 1/60, asi que EN TEORIA el
mundo no depende de la pantalla. Pero basta una cuenta que avance por
cuadro en vez de por paso —un contador en `draw()`, un `Math.random()` a
mitad del tick, una entrada leida cuando llega el evento y no cuando toca
el paso— para que el mismo golpe alcance en un telefono y falle en otro.
Eso no se ve jugando aqui: se ve cuando alguien reporta que «en mi
telefono no pega» y no hay forma de reproducirlo.

Las entradas se programan por PASO DE SIMULACION y no por cuadro. Si se
programaran por cuadro, a 30 Hz se pulsaria la mitad de veces y las tres
ejecuciones serian distintas por construccion — la prueba pasaria a medir
el guion en vez del motor.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
import json
import ayuda
from ayuda import ok

source = (Path(ayuda.RAIZ) / "demo.js").read_text()

def after(marker, js):
    global source
    assert source.count(marker) == 1, marker
    source = source.replace(marker, marker + "\n" + js)

# el guion se aplica DENTRO del tick, atado al numero de paso
after("function tick(){", "    if(window.guion) window.guion(steps);")
after("window.Arena = (() => {", """
    window.cuadro=(t)=>{ loop(t); cancelAnimationFrame(frame); };
    window.pulsa=(k)=>press(k);
    window.suelta=(k)=>release(k);
    window.mundo=()=>({
      steps, wave, kills, score: Math.round(score),
      p:{x:+p.x.toFixed(4), y:+p.y.toFixed(4), hp:p.hp,
         dodge:p.dodge, face:p.face, attacks:p.attacks||0, best:p.best||0},
      foes: foes.map((e,i)=>({i, x:+e.x.toFixed(4), y:+e.y.toFixed(4),
                              hp:e.hp, face:e.face}))
    });
    window.correr=(msPorCuadro, cuadros)=>{
      // Los tres mundos reciben el MISMO reparto. El sorteo sigue de una partida a la otra, y un escolar en una sola de las tres
      // (mira el celular y no ataca hasta que le pegan) las hacia distintas sin que la fisica tuviera nada que ver.
      let n=0; Zombis.elige=()=>[null,'escolar','flaite',null][n++%4];
      cancelAnimationFrame(frame);
      reset(); resume(); cancelAnimationFrame(frame);
      clearInput(); debt=0; last=0;
      for(let i=1;i<=cuadros;i++){ loop(i*msPorCuadro); cancelAnimationFrame(frame); }
      const fin=window.mundo();
      clearInput();
      return fin;
    };
""")

# Un guion con de todo: andar, parar, girar, pegar, patear y cargar el
# especial. Si solo caminara, un fallo en el combate no se veria.
GUION = """window.guion=(s)=>{
  if(s===5)pulsa('right');
  if(s===40)suelta('right');
  if(s===45){pulsa('hit');suelta('hit');}
  if(s===70)pulsa('down');
  if(s===95)suelta('down');
  if(s===100){pulsa('kick');suelta('kick');}
  if(s===150)pulsa('left');
  if(s===185)suelta('left');
  if(s===190)pulsa('hit');
  if(s===275)suelta('hit');
  if(s===300)pulsa('up');
  if(s===330)suelta('up');
  if(s===342){pulsa('dodge');suelta('dodge');}
};"""

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox"])
    pg = b.new_page(viewport=dict(width=960, height=540))
    pg.route("**/demo.js*", lambda r: r.fulfill(
        content_type="application/javascript", body=source))
    pg.goto(ayuda.servidor())
    pg.click("#casaIr"); pg.click("#skip")
    pg.wait_for_selector("#title.ready")
    pg.evaluate('void Arena.open(SEL.last,false)')
    pg.wait_for_function("Arena.state.mode==='fight'")
    pg.evaluate(GUION)

    # Mismo TIEMPO simulado en los tres, no el mismo numero de cuadros:
    # seis segundos son seis segundos pinte la pantalla a 30 o a 120.
    SEG = 6
    mundos = {}
    for hz in (30, 60, 120):
        mundos[hz] = pg.evaluate("([ms,n])=>correr(ms,n)", [1000 / hz, SEG * hz])

    base = mundos[60]
    ok(0 < base["p"]["dodge"] < 12,
       "la igualdad entre los tres relojes se mide en plena esquiva", [base["p"], base["steps"]])
    ok(base["steps"] > 300, "la simulacion avanzo de verdad", base["steps"])
    ok(base["p"]["attacks"] >= 3, "y el guion llego a pegar", base["p"]["attacks"])
    ok(len(base["foes"]) > 0 or base["kills"] > 0,
       "y habia contra quien pelear", {"foes": len(base["foes"]), "kills": base["kills"]})

    for hz in (30, 120):
        igual = mundos[hz] == base
        if not igual:
            # decir QUE se desvio, no solo que se desvio: un volcado de dos
            # mundos enteros no se lee
            dif = [k for k in base if mundos[hz][k] != base[k]]
            detalle = {k: (base[k], mundos[hz][k]) for k in dif}
        else:
            detalle = None
        ok(igual, f"a {hz} Hz el mundo queda IGUAL que a 60",
           json.dumps(detalle, ensure_ascii=False)[:400] if detalle else "")

    # Y el numero de pasos tiene que ser el mismo: es lo que distingue
    # «el mundo coincide» de «los dos se quedaron parados en el mismo sitio».
    ok(mundos[30]["steps"] == mundos[120]["steps"] == base["steps"],
       "los tres dieron el mismo numero de pasos",
       {hz: mundos[hz]["steps"] for hz in mundos})

    # Un cuadro larguisimo —volver de segundo plano— no puede disparar
    # cientos de pasos de golpe: la deuda esta acotada a 0,1 s.
    salto = pg.evaluate("""(()=>{
      correr(1000/60, 60);
      const a=mundo().steps;
      cuadro(60*1000/60 + 8000);
      return {antes:a, despues:mundo().steps};
    })()""")
    ok(salto["despues"] - salto["antes"] <= 6,
       "un cuadro de ocho segundos no adelanta el mundo de golpe", salto)

    b.close()
ayuda.resumen("test-fisica")
