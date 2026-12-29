"""R18 · quién es cada zombi y dónde sale.

Pedido de Simón: huaso, china y curado con garrafa en la Gran Fonda; flaites en las ramadas; escolares y señoras con
bolsas en el Metro; se turnan entre escenarios, salvo los trajes típicos, que solo salen en la Gran Fonda.
Los dibujos todavía no existen, así que aquí se prueban DOS mundos: el de hoy, sin dibujos, que no puede cambiar en nada;
y el de mañana, con la hoja de ejemplo puesta en los ocho puestos por el mismo camino que usará el ilustrador.
No dice si un zombi se ve bien: eso es del ojo (`herramientas/mirar.py zombis`).
"""
import io, os, sys, tempfile, shutil
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageOps
from playwright.sync_api import sync_playwright
import ayuda
from ayuda import ok
R = Path(ayuda.RAIZ); sys.path.insert(0, str(R / "herramientas"))
import hoja, zombi

EJ = R / "arte/referencias/zombis/ejemplo-oficinista.png"
INY = (R / "demo.js").read_text().replace("  return {open,prepare", "window.probe=f=>eval(f);return {open,prepare")

# ---------- 1 · la herramienta: acepta lo bueno, rechaza cada error por su motivo, e integra ----------
ok(zombi.revisar(EJ) == [], "la hoja de ejemplo cumple", zombi.revisar(EJ))
with tempfile.TemporaryDirectory() as d:
    d = Path(d); M = (255, 0, 255); base = Image.open(EJ).convert("RGB")
    def cae(nombre, motivo, f):
        im = f(base.copy()); im.save(d / "x.png"); m = zombi.revisar(d / "x.png")
        ok(any(motivo in x for x in m), f"rechaza {nombre}", m)
    def celda(im, i, f):
        c = (512 * (i % 3), 512 * (i // 3)); t = im.crop((*c, c[0] + 512, c[1] + 512)); im.paste(f(t), c); return im
    def corre(t, x, y): n = Image.new("RGB", (512, 512), M); n.paste(t, (x, y)); return n
    cae("otra medida", "mide 1000 x 1000", lambda im: im.resize((1000, 1000)))
    cae("un fondo blanco", "magenta", lambda im: Image.new("RGB", im.size, "white"))
    cae("un ataque a la derecha", "IZQUIERDA", lambda im: celda(im, 5, ImageOps.mirror))
    cae("una celda vacía", "no hay una figura", lambda im: celda(im, 1, lambda t: Image.new("RGB", t.size, M)))
    cae("la cabeza que salta", "temblar", lambda im: celda(im, 1, lambda t: corre(t, 60, 0)))
    cae("los pies en el aire", "misma línea", lambda im: celda(im, 1, lambda t: corre(t, 0, -30)))
    cae("un objeto suelto", "suelto", lambda im: (ImageDraw.Draw(im).rectangle((400, 60, 440, 90), fill=(60, 90, 40)), im)[1])
    cae("una figura cortada", "borde", lambda im: celda(im, 0, lambda t: corre(t, -115, 0)))
    # integrar escribe en una copia: aquí nunca se toca el juego
    (d / "assets").mkdir(); shutil.copy(R / "game/zombis.js", d / "zombis.js"); real = zombi.JS, zombi.RAIZ
    zombi.JS, zombi.RAIZ = str(d / "zombis.js"), str(d)
    sys.stdout, viejo = io.StringIO(), sys.stdout
    try:
        r = [zombi.integrar(c, str(EJ)) for c in (*zombi.fichas(), "huaso", "nadie")]
    finally: sys.stdout = viejo
    ok(r[:-1] == [[]] * 13 and "no está en LISTA" in r[-1][0], "integra a los doce y rechaza un nombre que no existe", r)
    ok((d / "assets/zombi-huaso-02.webp").exists() and zombi.datos()["huaso"].startswith("{hoja:'zombi-huaso-02'"), "una segunda entrega usa un nombre de archivo nuevo, por la caché")
    CON = (d / "zombis.js").read_text(); WEBP = (d / "assets/zombi-huaso-01.webp").read_bytes()
    zombi.JS, zombi.RAIZ = real
usadas = zombi.datos()
for c, t in usadas.items():
    a = t.split("'")[1]; ok((R / "assets" / (a + ".webp")).exists(), f"{c}: su dibujo está en assets/", a)

# ---------- 2 · las reglas del reparto, con los ocho dibujados ----------
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox"]); U = ayuda.servidor(abiertas=True)
    def nueva(js=None, dibujo=None):
        pg = b.new_context(viewport={"width": 844, "height": 390}, is_mobile=True, has_touch=True).new_page(); pg.set_default_timeout(12000)
        pg.fallos, pg.pedidos = [], []
        pg.on("pageerror", lambda e: pg.fallos.append(str(e))); pg.on("request", lambda r: pg.pedidos.append(r.url))
        pg.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript", body=INY))
        if js: pg.route("**/game/zombis.js*", lambda r: r.fulfill(content_type="application/javascript", body=js))
        if dibujo: pg.route("**/assets/zombi-*-0*.webp*", dibujo)
        pg.goto(U); pg.evaluate("ended||toTitle()"); pg.wait_for_selector("#title.ready"); return pg
    VACIO = (R / "game/zombis.js").read_text(); i, j = VACIO.index("/*DATOS*/"), VACIO.index("/*FIN*/"); VACIO = VACIO[:i] + "/*DATOS*/" + VACIO[j:]
    pinta = lambda r: r.fulfill(content_type="image/webp", body=WEBP)
    abre = lambda pg, v, h="tatan": pg.evaluate("async a=>{if(probe('mode')!=='off')probe('exit()');await Arena.open(GRILLA.find(x=>x.id===a[0]),a[1]);probe('cancelAnimationFrame(frame)');}", [h, v])
    run = lambda pg, js: pg.evaluate("s=>probe(s)", "(()=>{cancelAnimationFrame(frame);" + js + "})()")

    pg = nueva()
    lados = pg.evaluate("""async()=>{
      const carga=async nombre=>nombre;
      await Zombis.trae('metro',carga);
      const pares=Array.from({length:6},(_,i)=>[-1,1].map(f=>Zombis.pinta('escolar',i,1,f).img));
      await Zombis.trae('metro',async nombre=>{if(nombre===pares[0][1])throw Error();return nombre;});
      return [pares,!Zombis.pinta('escolar',5,1,1),!!Zombis.pinta('senora',0,1)];
    }""")
    ok(all(a.startswith("zombi-escolar-") and b.startswith("zombi-escolarDer-") and
           (R / "assets" / (b + ".webp")).exists() for a,b in lados[0]),
       "seis poses con vista propia de cada lado para conservar la mano", lados)
    ok(all(lados[1:]),"si falla el segundo ángulo se omite al escolar sin perder a los demás",lados)
    pg.close()
    pg = nueva(CON, pinta)
    L = pg.evaluate("Object.fromEntries(Object.entries(Zombis.LISTA).map(([k,z])=>[k,[z.sitios,!!z.solo]]))")
    TREN = ["metro", "combinacion", "linea2"]
    ok(all(L[z] == [["fonda"], True] for z in ("huaso", "china")) and L["borracho"] == [["fonda"], False], "huaso, china y curado viven en la Gran Fonda; solo los trajes típicos son exclusivos", L)
    ok(all(L[z] == [["ramadas"], False] for z in ("flaite", "flaita")) and all(L[z] == [TREN, False] for z in ("escolar", "escolara", "senora")), "flaites en las ramadas; escolares y señoras en todo el Metro", L)
    # la partida entera, oleada por oleada, con las oleadas de verdad; cuarenta veces para que roten las visitas
    SIM = """async()=>{const V={alameda:Alameda,metro:Metro,combinacion:Combinacion,linea2:Linea2,ramadas:Ramadas,fonda:Fonda},o={},carga=()=>Promise.resolve({});
      for(let n=0;n<40;n++)for(const k in V){await Zombis.trae(k,carga);const g=Zombis.gente,c=o[k]=o[k]||{casa:g.filter(z=>z.casa).map(z=>z.id),max:0,sale:{},falta:[],mal:[]},u={};
        c.max=Math.max(c.max,g.filter(z=>!z.casa).length);
        for(const s of V[k].sectors)for(const w of s.waves)for(const r of w){const rol=r.role||r;if(rol==='paco')continue;const z=r.traza||(['suelo','tapa'].includes(r.de)?null:Zombis.elige(rol))||'siempre';u[z]=c.sale[z]=(c.sale[z]||0)+1;if(z!=='siempre'&&!Zombis.LISTA[z].papel.includes(rol))c.mal.push([z,rol]);}
        c.falta.push(...c.casa.filter(z=>!u[z]));}
      await Zombis.trae('practica',carga);o.practica={sale:Object.fromEntries(Zombis.gente.map(z=>[z.id,1])),casa:[],falta:[],mal:[],max:2};return o;}"""
    o = pg.evaluate(SIM); tipicos = {"huaso", "china"}; SIEMPRE = {"oficinista", "obrero"}
    ok(all(not tipicos & set(o[v]["sale"]) for v in o if v != "fonda") and tipicos <= set(o["fonda"]["sale"]), "en 40 partidas, ningún traje típico sale de la Gran Fonda", {v: list(o[v]["sale"]) for v in o})
    ok(all(not o[v]["falta"] for v in ("alameda", "metro", "linea2", "ramadas", "fonda")), "en cada partida salen TODOS los de la casa", {v: o[v]["falta"][:3] for v in o})
    ok(all(not o[v]["mal"] for v in o), "nadie sale con un papel que no es suyo", {v: o[v]["mal"][:3] for v in o})
    forasteros = {v: set(o[v]["sale"]) - set(o[v]["casa"]) - {"siempre"} for v in ("alameda", "metro", "ramadas", "fonda")}
    ok(forasteros["alameda"] == set(L) - tipicos - {"repartidor", "sopaipillas", *SIEMPRE} and forasteros["ramadas"] == set(L) - tipicos - {"flaite", "flaita", *SIEMPRE} and {"flaite", "flaita", "borracho", "repartidor", "sopaipillas"} == forasteros["metro"] and len(forasteros["fonda"]) == 7 and not any(z in o[v]["sale"] for v in o for z in SIEMPRE), "los demás se turnan: con las partidas, todos visitan los otros lugares", forasteros)
    ok(all(o[v]["sale"].get("siempre", 0) > 0 for v in ("alameda", "metro", "ramadas", "fonda")), "el oficinista y el obrero siguen apareciendo")
    ok(all(o[v]["max"] <= 2 for v in o) and all(len(o[v]["casa"]) + o[v]["max"] <= 5 for v in o), "dos visitas por etapa: nunca más de cinco trajes cargados, aparte de los dos de siempre (memoria)", {v: o[v]["max"] for v in o})
    # B157: en la Alameda viven dos, el repartidor y la de las sopaipillas (Simón, 29 dic). Hasta la B132 cinco de cada seis eran el oficinista o el obrero.
    al = o["alameda"]["sale"]; parte = 1 - al["siempre"] / sum(al.values())
    ok(set(o["alameda"]["casa"]) == {"repartidor", "sopaipillas"} and not o["alameda"]["falta"] and .4 <= parte <= .62, "en la Alameda salen siempre los dos de la casa, y la mitad o algo más no son los de siempre", [round(parte, 2), al])
    distraidos = sum(al.get(z, 0) for z in ("escolar", "escolara")) / sum(al.values())
    ok(0 < distraidos <= 1 / 6, "y los que miran el celular no pasan de uno en seis: la pelea no se ablanda", round(distraidos, 3))
    ok(all(sum(o[v]["sale"].get(z, 0) for z in o[v]["casa"]) > .5 * sum(o[v]["sale"].values()) for v in ("metro", "ramadas", "fonda")), "la mitad o más son de la casa")

    # ---------- 3 · en la pelea de verdad: se dibuja el traje y las reglas no se mueven ----------
    abre(pg, "fonda")
    NACE = "reset();mode='fight';wave=0;foes=[];reserve=[];route.locked=true;for(const role of ['walk','runner','heavy'])reserve.push({role,edge:1,at:0,y:421});reinforce();"
    con = run(pg, NACE + "return foes")
    ok([e["traza"] for e in con].count(None) == 0 and {e["traza"] for e in con} <= {"huaso", "china", "borracho"}, "en la Fonda nacen los de la Fonda", [e["traza"] for e in con])
    VE = """const o=[],q=ctx.drawImage;ctx.drawImage=function(i,...a){if(a.length===8)o.push([i===Zombis.pinta('huaso',0,1).img?'traje':i===Zombis.base.oficinista?'siempre':i===Zombis.base.obrero?'obrero':'otro',Zombis.DATOS.huaso.r.findIndex(b=>b.join()===a.slice(0,4).join()),a[7]]);return q.call(this,i,...a);};
      try{return ["","e.stride=.25","e.stride=.45","e.stride=.65","e.wind=.3","e.warn=9;e.runner=true","e.attack=.1","e.dash=9","e.traza=null","e.traza='fantasma'","e.traza=null;e.attack=.1"].map(s=>{const e={traza:'huaso',x:600,y:421,hp:36,face:-1,cool:9,wind:0,hurt:0,stride:0,attack:0,dash:0,warn:0,rest:0,push:0};(new Function('e',s))(e);o.length=0;sprite(e);return o[o.length-1];});}finally{ctx.drawImage=q}"""
    v = run(pg, VE)
    ok([x[:2] for x in v[:8]] == [["traje", n] for n in (0, 1, 2, 3, 4, 4, 5, 5)], "cuatro pasos, aviso y ataque: cada momento usa su celda", v[:8])
    ok(abs(v[0][2] - 172) < 1 and v[6][2] < v[0][2], "mide lo que dice su ficha, y al agacharse no se estira", [v[0], v[6]])
    ok([x[0] for x in v[8:]] == ["siempre"] * 3 and [x[1] for x in v[8:]] == [0, 0, 5] and abs(v[8][2] - 162) < 1, "sin traje, o con uno que no cargó, sale el oficinista, con sus propias poses", v[8:])
    w = run(pg, VE.replace("huaso',x:600", "fantasma',heavy:true,x:600")); ok(w[0][:2] == ["obrero", 0] and abs(w[0][2] - 169) < 1 and w[4][1] == 4, "y si es de los pesados, el obrero", w[:5])
    w = run(pg, "const b=Zombis.base,g={...b};for(const k in b)delete b[k];try{" + VE + "}finally{Object.assign(b,g)}"); ok(w[8][0] == "otro" and w[10][0] == "otro" and w[8][2] > 150, "si tampoco llegaron esas dos hojas, queda el dibujo de siempre: nadie se vuelve invisible", w[8:])
    ok(not pg.fallos, "sin errores", pg.fallos[:3])
    pasajero = [(abre(pg, "metro"), run(pg, "foes=[];levantarPasajero({x:645,y:392});return foes[0].traza"))[1], (abre(pg, "linea2"), run(pg, "foes=[];embestidaDeApagon();return foes[0].traza"))[1]]
    ok(all(z in ("escolar", "escolara", "senora") for z in pasajero), "el pasajero que se levanta y el del apagón también son del Metro", pasajero)
    # Cada escolar presta atención únicamente después de recibir daño.
    abre(pg, "metro")
    for quien in ("escolar","escolara"):
        r=run(pg,NACE+"""const ruta=route,anterior=via;route=null;via=Alameda;wave=1;reserve=[];assisted=false;p.x=450;p.y=421;
          const [a,b]=foes;foes=[a,b];for(const e of foes)Object.assign(e,{traza:'%s',x:515,y:421,face:-1,cool:0,entra:undefined});      // ya adentro: aqui no se mide la llegada (B141)
          b.y=385;b.x=680;const hp=p.hp;let amenaza=false;
          for(let i=0;i<180;i++){tick();amenaza ||= foes.some(e=>e.wind||e.attack||e.warn||e.dash);}
          const antes=[!amenaza,p.hp===hp,a.x<450,b.y===385];
          // Un último escolar debe volver a pasar al alcance de ambos extremos del suelo.
          foes=[a];let arriba=false,abajo=false;
          for(let i=0;i<1900;i++){
            tick();
            if(Math.abs(a.x-p.x)<60){
              arriba ||= close(a,{y:381});
              abajo ||= close(a,{y:467});
            }
          }
          foes=[a,b];a.y=p.y;
          a.x=p.x+64;damage(a,5,1,'hit');let avisa=false;
          for(let i=0;i<80;i++){tick();avisa ||= a.wind>0;}
          const uno=[avisa,p.hp<hp,!b.alerta];
          b.x=p.x+65;b.y=p.y;damage(b,5,1,'hit');const dos=[b.hp===27,!!b.alerta];
          route=ruta;via=anterior;levantarPasajero({x:645,y:392});embestidaDeApagon();
          return [...antes,arriba,abajo,...uno,...dos,foes.at(-2).traza==="senora",foes.at(-1).traza==="senora",foes.at(-1).warn===52];"""%quien)
        ok(all(r),quien+": sin persecución ni carga hasta el primer impacto, reacción individual y apagón independiente",r)
    pg.context.close()

    # ---------- 4 · hoy, sin dibujos: igual que antes. Y un dibujo roto o eterno no detiene la pelea ----------
    pg = nueva(VACIO); abre(pg, "fonda"); sin = run(pg, NACE + "return foes")
    ok(all(e["traza"] is None for e in sin) and not [u for u in pg.pedidos if "zombi-" in u and "zombi-01" not in u], "sin dibujos no se pide nada ni cambia nadie")
    limpio = lambda es: [{k: x for k, x in e.items() if k != "traza"} for e in es]
    ok(limpio(con) == limpio(sin), "con traje o sin él, el rival tiene exactamente las mismas reglas"); ok(not pg.fallos, "sin errores", pg.fallos[:3]); pg.context.close()
    for nombre, f in (("no existe", lambda r: r.fulfill(status=404, body="")), ("no llega nunca", lambda r: None)):
        pg = nueva(CON, f); abre(pg, "ramadas"); r = run(pg, NACE + "for(let i=0;i<30;i++)tick();draw();return [mode,foes.length,Zombis.gente.length]")
        ok(r == ["fight", 3, 0] and not pg.fallos, f"si el dibujo {nombre}, se pelea con los de siempre", [r, pg.fallos[:2]]); pg.context.close()
    b.close()
ayuda.resumen("test-zombis")
