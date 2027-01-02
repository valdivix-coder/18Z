"""B179 · Los saludos dibujados cuadro a cuadro: la hoja por dentro y como la pasa el telefono.

Primera parte, sin navegador: cada cuadro de la hoja es UNA figura entera, opaca por dentro,
con las suelas clavadas. Segunda parte, en la pagina: parte desde la guardia que se ve, muestra
un cuadro a la vez, llega a tiempo a 60, 30, 15 y 8 por segundo y se deja cortar."""
import asyncio, json, os, re
from PIL import Image, ImageFilter, ImageChops, ImageDraw
from playwright.async_api import async_playwright
import ayuda
from ayuda import ok

RAIZ = ayuda.RAIZ
PASOS = json.loads(re.search(r'const PASOS=(\{.*?\});', open(os.path.join(RAIZ, 'identidad.js'), encoding='utf-8').read()).group(1))
N, COLS, T = PASOS['alto'], PASOS['cols'], PASOS['t']


def manchas(al, minimo=40):
    """Cuantas figuras sueltas hay en un cuadro (pixeles con alfa > 90)."""
    m = al.point(lambda v: 255 if v > 90 else 0)
    w, h = m.size
    n = 0
    while True:
        caja = m.getbbox()
        if not caja: return n
        y = caja[1]
        fila = m.crop((0, y, w, y + 1)).getbbox()
        antes = m.histogram()[255]
        ImageDraw.floodfill(m, (fila[0], y), 0)
        if antes - m.histogram()[255] >= minimo: n += 1


def suelas(al):
    """Cada zapato por separado: punta, talon y altura de la suela."""
    r, m = [], al.width // 2
    for x0, x1 in ((0, m), (m, al.width)):
        pie = al.crop((x0, round(N * .86), x1, N)).point(lambda v: 255 if v > 128 else 0)
        abajo = pie.getbbox()[3]
        caja = pie.crop((0, abajo - 26, pie.width, abajo - 3)).getbbox()
        r += [x0 + caja[0], x0 + caja[2], round(N * .86) + abajo]
    return r


def hojas():
    ok(len(PASOS['figura']) == 12, "los doce tienen su hoja", list(PASOS['figura']))
    ok(len(T) >= 30 and T[0] == 0 and all(b > a for a, b in zip(T, T[1:])), "los tiempos van en orden", T)
    ok(max(b - a for a, b in zip(T, T[1:]) if b <= 600) <= 20, "durante el gesto hay al menos 50 dibujos por segundo", T)
    ok(700 <= T[-1] < 1100, "el ultimo cuadro cabe en la confirmacion", T[-1])
    for i, (x0, w) in PASOS['figura'].items():
        im = Image.open(os.path.join(RAIZ, f'assets/selector/paso-{i}-01.webp')).convert('RGBA')
        ok(im.size == (w * COLS, N * -(-len(T) // COLS)), i + ": la hoja mide lo que dice la tabla", im.size)
        ok(im.width <= 4096 and im.height <= 4096 and im.width * im.height <= 16_000_000, i + ": la hoja cabe en un iPhone", im.size)
        cs = [im.crop((k % COLS * w, k // COLS * N, k % COLS * w + w, k // COLS * N + N)) for k in range(len(T))]
        als = [c.getchannel('A') for c in cs]
        sueltas = [(T[k], manchas(a)) for k, a in enumerate(als)]
        ok(all(n == 1 for _, n in sueltas), i + ": una sola figura por cuadro, sin manos ni mechones sueltos", [q for q in sueltas if q[1] != 1])
        rotos = []
        for k, a in enumerate(als):
            # por dentro de la silueta no puede haber transparencia: seria un fundido o un hueco
            s = a.point(lambda v: 255 if v > 90 else 0)
            dentro = s.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.MinFilter(7))
            debil = ImageChops.multiply(dentro, a.point(lambda v: 255 if v < 235 else 0))
            p = debil.histogram()[255] / max(1, dentro.histogram()[255])
            # los calados del dibujo (entre pliegues y plumas) no pasan del 0,9 %; un fundido pasa del 50 %
            if p > .015: rotos.append((T[k], round(p, 4)))
        ok(not rotos, i + ": opaca por dentro en todos los cuadros", rotos)
        pies = [suelas(a) for a in als]
        corre = max((abs(a - b), T[k], p, pies[0]) for k, p in enumerate(pies) for a, b in zip(p, pies[0]))
        ok(corre[0] <= 3, i + ": las suelas no se deslizan ni se levantan", corre)
        base = [a.getbbox()[3] for a in als]
        ok(max(base) - min(base) <= 2, i + ": el apoyo no sube ni baja", (min(base), max(base)))
        alto = [a.getbbox()[3] - a.getbbox()[1] for a in als]
        ok(min(alto) > N * .955, i + ": la figura no cambia de escala", min(alto))
        if i == 'abuela':
            # El abanico es la mancha rosada de la mitad de arriba: nunca falta ni se duplica.
            def rosado(c):
                d = c.crop((0, 0, w, round(N * .36))).resize((w // 3, round(N * .12)), Image.NEAREST).tobytes()
                return sum(d[q + 3] > 200 and d[q] > 170 and d[q + 1] < 120 and d[q + 2] > 60 for q in range(0, len(d), 4))
            area = [rosado(c) for c in cs]
            ok(min(area) > .72 * area[0] and max(area) < 1.35 * area[0], "abuela: el abanico esta entero en todo el recorrido", (min(area), area[0], max(area)))


PASA = """([ms,hz])=>{
  const raf=window.requestAnimationFrame,q=[];
  window.requestAnimationFrame=f=>q.push(f);
  try{
    goBtn.click();
    const t0=performance.now();
    for(let t=1000/hz;t<=ms;t+=1000/hz)q.splice(0).forEach(f=>f(t0+t));
    return {vivos:q.length,oculto:pasoSaludo.hidden};
  }finally{window.requestAnimationFrame=raf;}
}"""
CUAL = """async id=>{
  // ¿Que cuadro de la hoja esta en pantalla? Compara pixel a pixel con los de la hoja.
  const im=new Image();im.src='assets/selector/paso-'+id+'-01.webp';await im.decode();
  const n=PASOS.alto,[x0,w]=PASOS.figura[id],c=document.createElement('canvas');c.width=c.height=n;
  const g=c.getContext('2d',{willReadFrequently:true}),v=pasoSaludo.getContext('2d').getImageData(0,0,n,n).data;
  let mejor=[1e9,-1];
  for(let k=0;k<PASOS.t.length;k++){
    g.clearRect(0,0,n,n);g.drawImage(im,k%PASOS.cols*w,Math.floor(k/PASOS.cols)*n,w,n,x0,0,w,n);
    const d=g.getImageData(0,0,n,n).data;let s=0;
    for(let i=0;i<d.length;i+=16)s+=Math.abs(d[i]-v[i])+Math.abs(d[i+3]-v[i+3]);
    if(s<mejor[0])mejor=[s,k];
  }
  return [mejor[0],PASOS.t[mejor[1]]];
}"""
FUERA = "document.dispatchEvent(new KeyboardEvent('keydown',{key:'Escape',bubbles:true}))"


async def main():
    hojas()
    async with async_playwright() as pw:
        b, pg, errores, malas = await ayuda.abrir(pw)
        await ayuda.al_titulo(pg, 500)
        await ayuda.a_seleccion(pg, 500)
        await pg.evaluate("window.inicios=[];window.abrirReal=Arena.open;Arena.open=(h,r)=>inicios.push(h.id);window.Pasa0=Firma.pasos;window.usos=[];Firma.pasos=(...a)=>{const r=Pasa0(...a);usos.push(!!r);return r};void 0")
        async def elige(i, sin_red=None):
            await ayuda.tocar_casilla(pg, await ayuda.indice(pg, i))
            await pg.evaluate("saludoRuta.decode()")
            await pg.wait_for_function("!guardia.hidden")
            if i != sin_red: await pg.wait_for_function("SEL.conHoja")
            await pg.wait_for_timeout(700)
        for i in PASOS['figura']:
            await elige(i)
            # parte desde la guardia que se esta viendo, en cualquier punto del balanceo
            for espera in (0, 430, 610):
                await pg.wait_for_timeout(espera)
                d = await pg.evaluate("""()=>{
                  const a=guardia.getContext('2d').getImageData(0,0,guardia.width,guardia.height),W=guardia.width,H=guardia.height;
                  const c=document.createElement('canvas');c.width=W;c.height=H;const g=c.getContext('2d',{willReadFrequently:true});
                  goBtn.click();
                  g.drawImage(pasoSaludo,(W-H)/2,0,H,H);
                  const r=g.getImageData(0,0,W,H).data;let s=0,m=0;
                  for(let i=0;i<r.length;i+=4)if(a.data[i+3]>200){s+=Math.abs(a.data[i]-r[i])+Math.abs(a.data[i+3]-r[i+3]);m++;}
                  return s/m;
                }""")
                ok(d < 9, i + ": el primer cuadro es la guardia visible", d)
                await pg.evaluate(FUERA)
                await pg.wait_for_function("!guardia.hidden")
            ok(await pg.evaluate("usos.length===3&&usos.every(Boolean)"), i + ": usa su hoja, no la malla", await pg.evaluate("usos"))
            await pg.evaluate("usos.length=0")
            for hz in (60, 30, 15, 8):
                r = await pg.evaluate(PASA, [1080, hz])
                e, t = await pg.evaluate(CUAL, i)
                ok(not r['oculto'] and t == [x for x in T if x <= 1080 // (1000 / hz) * (1000 / hz) + .01][-1] and t >= 710 and e == 0, f"{i}: a {hz} cuadros por segundo llega a la pose final", (r, e, t))
                await pg.evaluate(FUERA)
                await pg.wait_for_function("!guardia.hidden")
                await pg.evaluate(PASA, [400, hz])
                e, t = await pg.evaluate(CUAL, i)
                ok(e == 0 and t in T, f"{i}: a {hz} en medio del gesto hay un solo cuadro, sin mezclar", (e, t))
                ok(400 - 2 * 1000 / hz <= t <= 400, f"{i}: a {hz} no se atrasa ni se adelanta", t)
                await pg.evaluate(FUERA)
                await pg.wait_for_function("!guardia.hidden && pasoSaludo.hidden")
            await pg.evaluate("usos.length=0")
        ok(not await pg.evaluate("inicios.length"), "ningun saludo cortado inicia la pelea")
        # cambiar de pestaña a la mitad: se detiene y sigue donde iba
        await elige('soajane')
        await pg.evaluate("goBtn.click();goBtn.click()")
        await pg.wait_for_timeout(250)
        await pg.evaluate("Object.defineProperty(document,'hidden',{configurable:true,value:true});document.dispatchEvent(new Event('visibilitychange'))")
        await pg.wait_for_timeout(60)
        _, t1 = await pg.evaluate(CUAL, 'soajane')
        await pg.wait_for_timeout(900)
        _, t2 = await pg.evaluate(CUAL, 'soajane')
        ok(t1 == t2 and not await pg.evaluate("inicios.length"), "en segundo plano el gesto queda donde iba", (t1, t2))
        await pg.evaluate("delete document.hidden;document.dispatchEvent(new Event('visibilitychange'))")
        await pg.wait_for_function("inicios.length>0", timeout=5000)
        await pg.wait_for_timeout(300)
        ok(await pg.evaluate("inicios.join()") == 'soajane', "al volver termina y entra una sola vez", await pg.evaluate("inicios"))
        # sin hoja descargada tambien se juega: cambia limpio a la pose final
        await pg.evaluate("SEL.entrar(true);usos.length=0")
        await pg.route('**/paso-abuela-01.webp', lambda r: r.abort())
        await elige('abuela', 'abuela')
        await pg.evaluate("goBtn.click()")
        ok(await pg.evaluate("pasoSaludo.hidden&&guardia.hidden&&!saludoRuta.hidden&&getComputedStyle(saludoRuta).opacity==='1'&&document.getElementById('pg-sel').dataset.saludando==='abuela'"), "sin la hoja va directo a la pose, sin malla")
        await pg.evaluate(FUERA)
        await pg.evaluate("Arena.open=abrirReal;Firma.pasos=Pasa0;void 0")
        ok(not [e for e in errores if 'paso-abuela' not in str(e) and 'ERR_FAILED' not in str(e)], "sin errores", errores)
        ok(not [m for m in malas if 'paso-abuela' not in str(m)], "sin recursos perdidos", malas)
        # con movimiento reducido no se baja ninguna hoja
        c = await b.new_context(viewport={'width': 844, 'height': 390}, reduced_motion='reduce')
        q = await c.new_page(); pedidas = []
        q.on('request', lambda r: pedidas.append(r.url) if 'paso-' in r.url else None)
        await q.goto(pg.url)
        await ayuda.al_titulo(q, 500)
        await ayuda.a_seleccion(q, 500)
        await ayuda.tocar_casilla(q, await ayuda.indice(q, 'eltono'))
        await q.wait_for_timeout(500)
        ok(not pedidas, "con movimiento reducido no se descargan hojas", pedidas)
        await b.close()
    ayuda.resumen("test-saludos")

asyncio.run(main())
