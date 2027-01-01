"""B154 · Lo chileno, uno solo para todo el juego, y la pantalla donde se elige al personaje.

Los símbolos patrios tienen que ser los de verdad (pedido de Simón), así que se miden:
 · la bandera: azul con su estrella junto al asta, blanco al lado, rojo abajo. En ninguna etapa y en ningún cuadro se dibuja al revés;
 · flamea de verdad —tres cuadros, por pasos— y queda quieta con movimiento reducido;
 · los mástiles, lo servido y lo colgado se quedan en su lugar de la calle, y no tapan un letrero;
 · la comida que se recoge es la del ilustrador, y si su hoja no llega se ve la de siempre: el juego nunca depende de un adorno;
 · en la selección, quien se elige se para dentro del foco, con el icono de SU poder.
"""
import json, re
from pathlib import Path
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
import ayuda
from ayuda import ok

R = Path(ayuda.RAIZ); JS = (R / "game/patrio.js").read_text(encoding="utf-8")
P, C = (json.loads(x) for x in re.search(r"/\*piezas\*/const PIEZAS=(\{.*?\}),COMIDA=(\{.*?\});/\*fin\*/", JS).groups())
H, K = (np.asarray(Image.open(R / f"assets/{n}.webp").convert("RGBA")).astype(int) for n in ("patrio-01", "comida-01"))
corta = lambda h, q: h[q[1]:q[1] + q[3], q[0]:q[0] + q[2]]
ok(len(P) == 28 and len(C) == 8 and all(corta(h, q).shape[:2] == (q[3], q[2]) and (corta(h, q)[..., 3] > 128).mean() > .15 for h, T in ((H, P), (K, C)) for q in T.values()), "las 28 piezas y los 8 platos están en sus hojas", [len(P), len(C)])
ok((R / "assets/patrio-01.webp").stat().st_size < 260_000 and H.shape[0] * H.shape[1] * 4 < 5_000_000, "y la hoja no pesa de más: 0,26 MB para bajar, 5 abierta", H.shape)


def paño(n, x, y):      # el color más común en un pedacito del paño, en fracciones de la pieza
    q = corta(H, P[n]); a, b = int(y * q.shape[0]), int(x * q.shape[1]); m = np.median(q[a - 3:a + 4, b - 3:b + 4, :3].reshape(-1, 3), 0)
    return "azul" if m[2] > m[0] + 60 else "rojo" if m[0] > m[1] + 70 else "blanco" if m.min() > 150 else str(m)


BUENA = ["azul", "blanco", "rojo", "rojo"]
for n in ("extendida", "flamea0", "flamea1", "flamea2", "gastada"):
    ok([paño(n, *p) for p in ((.09, .25), (.6, .28), (.2, .75), (.7, .75))] == BUENA, f"{n}: el azul junto al asta, el blanco al lado y el rojo abajo, de lado a lado", [paño(n, *p) for p in ((.09, .25), (.6, .28), (.2, .75), (.7, .75))])
ok([paño("colgada", *p) for p in ((.12, .08), (.25, .7), (.75, .5))] == ["azul", "blanco", "rojo"], "la que cuelga, con el azul arriba y a la izquierda de quien mira")

SRC = (R / "demo.js").read_text(encoding="utf-8").replace("  return {open,prepare", "window.probe=f=>eval(f); return {open,prepare")
VIAS = [q.split(":")[0].strip() for q in re.search(r"const VIAS=\{([^}]+)\}", SRC).group(1).split(",")]
ABRE = """async v=>{Historia.abierta&&Historia.cerrar(true);if(probe('mode')!=='off')probe('exit()');const V=probe('VIAS')[v];V.save('lamon',null);
  await Arena.open(GRILLA.find(q=>q.id==='lamon'),v);probe('cancelAnimationFrame(frame)');Historia.abierta&&Historia.saltar();probe('cancelAnimationFrame(frame)');probe(`foes=[];reserve=[];restos=[];cards=[];p.x=-900;route.banner=0;mode='fight'`);return probe('via.length');}"""
# lo que sale de las dos hojas en un cuadro: [pieza, x del centro, y del centro, ancho, derecho]
VE = """([cam,paso])=>probe(`(()=>{const o=ctx.drawImage,l=[],n=(T,a)=>Object.keys(T).find(k=>T[k][1]===a[2]&&a[1]>=T[k][0]&&a[1]<T[k][0]+T[k][2]);
  ctx.drawImage=function(...a){const T=a[0]&&a[0]===Patrio.hoja?Patrio.PIEZAS:a[0]&&a[0]===Patrio.platos?Patrio.COMIDA:0;if(T){const m=ctx.getTransform(),X=a[5]+a[7]/2,Y=a[6]+a[8]/2;l.push([n(T,a),+((m.a*X+m.c*Y+m.e)/scale).toFixed(1),+((m.b*X+m.d*Y+m.f)/scale).toFixed(1),Math.round(a[7]),m.a*m.d-m.b*m.c>0&&m.a>0]);}return o.apply(this,a);};
  try{route.cam=${cam};steps=${paso};next=0;draw();}finally{ctx.drawImage=o;}return l;})()`)"""

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=["--no-sandbox"]); fallos = []

    def nueva(ancho=960, alto=540, corta=None, **o):
        pg = b.new_page(viewport={"width": ancho, "height": alto}, **o); pg.set_default_timeout(15000); pg.on("pageerror", lambda e: fallos.append(str(e)))
        pg.route("**/demo.js*", lambda r: r.fulfill(content_type="application/javascript", body=SRC))
        if corta: pg.route(corta, lambda r: r.abort())
        pg.goto(ayuda.servidor(abiertas=True)); pg.evaluate("ended||toTitle(true)"); pg.wait_for_selector("#title.ready"); return pg

    pg = nueva(); vistos = set(); mal = []; BAND = ("extendida", "colgada", "interior0", "interior1", "gastada", "banderines", "flamea0", "flamea1", "flamea2", "vol0")
    for via in VIAS:
        largo = pg.evaluate(ABRE, via); pg.wait_for_function("Patrio.hoja&&Patrio.platos")
        for cam in range(0, max(1, largo - 960), 480):
            l = pg.evaluate(VE, [cam, cam // 7]); vistos |= {q[0] for q in l}; mal += [(via, cam, q) for q in l if q[0] in BAND and not q[4]]
    ok(not mal, "en las seis etapas, de punta a punta, ninguna bandera se dibuja al revés", mal[:3])
    ok(vistos >= {"extendida", "flamea0", "flamea1", "flamea2", "gastada", "banderines", "triangulos", "laurel", "vol0", "vol1", "vol2", "vol3", "volperfil", "volcable", "farol", "copihue", "remolino", "escarapela", "cacho", "espuela", "mote", "chicha", "anticucho", "empanada"}, "y se ven banderas, guirnaldas, volantines, adornos y platos", sorted(vistos))

    for via, cam in (("alameda", 1500), ("ramadas", 2100), ("fonda", 300)):
        pg.evaluate(ABRE, via); a, c = (pg.evaluate(VE, [cam + d, 0]) for d in (0, 40))
        quieta = lambda l, d: {(q[0], round(q[1] + d)) for q in l if q[0] in ("flamea0", "flamea1", "flamea2", "extendida", "copihue", "remolino", "mote", "anticucho", "chicha") and 120 < q[1] < 840}
        x, y = quieta(a, 0), quieta(c, 40); ok(x and all(any(n == m and abs(p - q) <= 1 for m, q in y) for n, p in x), f"{via}: lo que está plantado, servido o colgado se queda en su lugar de la calle", [sorted(x)[:4], sorted(y)[:4]])
    pg.evaluate(ABRE, "alameda"); cuadros = [next(q[0] for q in pg.evaluate(VE, [1500, n]) if q[0].startswith("flamea")) for n in range(0, 66, 3)]
    ok({"flamea0", "flamea1", "flamea2"} == set(cuadros) and sum(p != q for p, q in zip(cuadros, cuadros[1:])) <= 6, "la bandera flamea con sus tres cuadros, sin tiritar", cuadros)
    p3 = nueva(reduced_motion="reduce"); p3.evaluate(ABRE, "alameda"); p3.wait_for_function("Patrio.hoja")
    quietos = {tuple(q[0] for q in p3.evaluate(VE, [1500, n]) if q[0].startswith("flamea")) for n in (0, 11, 22, 33)}; ok(len(quietos) == 1 and len(next(iter(quietos))) > 0, "y con movimiento reducido queda quieta", quietos); p3.close()
    ok(pg.evaluate("[7000,1700].map(x=>x>Patrio.GASTADAS)") == [True, False] and {q[0] for q in pg.evaluate(VE, [6700, 0])} >= {"gastada"} and "gastada" not in {q[0] for q in pg.evaluate(VE, [1500, 0])}, "enteras al partir; pasada la Plaza Baquedano, gastadas")
    # ni un asta delante de un cartel, ni una bandera sobre el nombre de una ramada
    r = pg.evaluate("""()=>{const o=[],m=Patrio.MASTILES,L=Ramadas.lugares,an=n=>L[n][2]/L[n][6]/2;for(const [n,x] of Ramadas.carteles)for(const q of m)if(Math.abs(q-x)<an(n)+3)o.push(n+' '+q);
      for(const [n,x,,c] of Ramadas.puestos)if(c)for(const q of m)if(q+74>x-an(c)&&q<x+an(c)&&386+2-Patrio.ALTO_R+58>386-176-L[c][5])o.push(c+' '+q);return o}""")
    ok(not r, "ningún mástil de las Ramadas tapa un cartel ni el nombre de un puesto", r)

    # ---------- la comida ----------
    DIB = "t=>probe(`(()=>{const o=ctx.drawImage;let n=0;ctx.drawImage=function(...a){if(a[0]===Patrio.platos)n++;return o.apply(this,a)};const s=ctx.stroke;let v=0;ctx.stroke=function(...a){v++;return s.apply(this,a)};try{ctx.save();'${t}'==='completo'||'${t}'==='sopaipilla'?Armas.comida(ctx,'${t}'):Armas.recogida(ctx,'${t}');}finally{ctx.restore();ctx.drawImage=o;ctx.stroke=s;}return [n,v]})()`)"
    ok({t: pg.evaluate(DIB, t) for t in ("terremoto", "parrilla", "bazuca", "completo", "sopaipilla")} == {"terremoto": [1, 0], "parrilla": [3, 0], "bazuca": [1, 0], "completo": [1, 0], "sopaipilla": [1, 0]}, "lo que se recoge es la comida del ilustrador")
    p2 = nueva(corta="**/*-01.webp"); p2.unroute("**/*-01.webp"); p2.route("**/patrio-01.webp", lambda r: r.abort()); p2.route("**/comida-01.webp", lambda r: r.abort()); p2.evaluate(ABRE, "ramadas"); p2.wait_for_timeout(300)
    r = [p2.evaluate(DIB, t) for t in ("terremoto", "bazuca")]; ok(p2.evaluate("!Patrio.hoja&&!Patrio.platos") and all(n == 0 and v > 0 for n, v in r) and p2.evaluate(VE, [1500, 0]) == [], "y si las hojas no llegan se ve la de siempre, y la calle sin adornar", r); p2.close(); pg.close()

    # ---------- la selección ----------
    IC = np.asarray(Image.open(R / "assets/iconos-01.webp").convert("RGBA"))
    for w, h in ((844, 390), (960, 540), (1280, 540), (667, 375)):
        pg = nueva(w, h); pg.evaluate("SEL.entrar(true)"); pg.wait_for_timeout(500)
        r = pg.evaluate("""()=>{const z=stage.getBoundingClientRect().width/STAGE_W,s=stage.getBoundingClientRect(),q=selBg.getBoundingClientRect(),tar=tarima.getBoundingClientRect(),c=p1Box.getBoundingClientRect(),t=p1Name.getBoundingClientRect();
          return {foco:[(tar.left+tar.width/2-s.left)/z,(tar.top+tar.height*136/600-s.top)/z],pies:[((c.left+c.right)/2-s.left)/z,(c.bottom-s.top)/z],llena:[(q.left-s.left)/z,(q.right-s.right)/z,(q.top-s.top)/z],animo:getComputedStyle(selBg).filter}}""")
        ok(abs(r["foco"][0] - r["pies"][0]) < 14 and -16 < r["foco"][1] - r["pies"][1] < 22, f"{w}×{h}: quien se elige se para dentro del foco", r)
        ok(r["llena"][0] <= 0 and r["llena"][1] >= 0 and r["llena"][2] <= 0 and r["animo"] == "none", f"{w}×{h}: el escenario llena la pantalla, y sin desenfoque", r["llena"])
        if w == 844:
            l = pg.evaluate("GRILLA.map((g,i)=>{slots.children[i].click();const [x,y]=p1Icono.style.backgroundPosition.split(' ').map(v=>Math.round(parseFloat(v)*3/100));return [g.id,y*4+x]})"); q = dict(l)
            ok(q == dict(falzate=0, eltono=1, lamon=2, tiaevelyn=3, tatan=4, pedrito=5, elboris=12, lamami=11, soajane=6, papito=7, abuela=8, fiera=9), "cada uno con el icono de su poder: el rayo verde es de Falsate y el morado de El Toño", l)
            med = lambda n: np.median(IC[n // 4 * 96 + 20:n // 4 * 96 + 76, n % 4 * 96 + 20:n % 4 * 96 + 76][IC[n // 4 * 96 + 20:n // 4 * 96 + 76, n % 4 * 96 + 20:n % 4 * 96 + 76][..., 3] > 200][:, :3], 0)
            v, m = med(0), med(1); ok(v[1] > v[0] and v[1] > v[2] and m[2] > m[1] and m[0] > m[1] and all((IC[n // 4 * 96:n // 4 * 96 + 96, n % 4 * 96:n % 4 * 96 + 96, 3] > 128).mean() > .15 for n in range(13)), "y la hoja trae los trece iconos en ese orden", [v.tolist(), m.tolist()])
        pg.close()
    ok(not fallos, "sin errores", fallos[:3]); b.close()
ayuda.resumen("test-patrio")
