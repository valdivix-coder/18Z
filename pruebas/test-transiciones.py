"""Portada, selector, cambio de jugador y audio en cada estado."""
import asyncio
from pathlib import Path
from playwright.async_api import async_playwright
import ayuda
from ayuda import ok

async def main():
    async with async_playwright() as pw:
        b,pg,errores,malas=await ayuda.abrir(pw,con_audio=True)
        await ayuda.al_titulo(pg,1500)
        await pg.wait_for_function("!!A.song")
        await pg.evaluate("window.introSong=A.song")
        await pg.click("#cta")
        ok(await pg.evaluate("introSong!==A.song && A.cue==='elenco' && !fx.classList.contains('on') && selFx.classList.contains('on')"),"tema propio, un solo fuego")
        for cid in ['tatan','tiaevelyn','elboris','lamami','pedrito','lamon','eltono','falzate']:
            # por ID y no por posicion: la grilla va alfabetica
            await ayuda.tocar_casilla(pg,await ayuda.indice(pg,cid))
            await pg.keyboard.press("Enter")
            await pg.wait_for_function("Arena.state.mode==='fight'",timeout=4500)
            ok(await pg.evaluate("Arena.state.hero")==cid,"luchador correcto",cid)
            ok(await pg.evaluate("!SEL.abierta && A.cue==='cerro' && A.fighting && !selFx.classList.contains('on')"),"tema de combate sin fuego de menú en arena")
            ok(await pg.evaluate('report.hidden'), 'combate sin segunda confirmación')
            await pg.keyboard.down("j")
            await pg.wait_for_function("Arena.state.cooldown>0",timeout=4500)
            ok(await pg.evaluate("Arena.state.attack==='power' && A.live() && !!A.song"),"especial con música",cid)
            await pg.keyboard.up("j")
            await pg.keyboard.press("Escape")
            ok(await pg.evaluate("Arena.state.mode==='pause' && A.paused"),"atenuación activada")
            await pg.click("#change")
            await pg.wait_for_function("!!A.song")
            ok(await pg.evaluate("SEL.abierta && !!A.song && arena.hidden"),"vuelta al selector")
        await pg.click("#back")
        ok(await pg.evaluate("!SEL.abierta && !replayBtn.hidden && fx.classList.contains('on')"),"volver a portada")
        await pg.evaluate('void Arena.open(SEL.last,false)')
        await pg.wait_for_function("Arena.state.mode==='fight'",timeout=4500)
        ok(await pg.evaluate("Arena.state.hero")==cid,"juego rápido recuerda elección")
        # ---------- R08 · pantalla blanca y retorno de una carga vieja (V1 a V4) ----------
        SRC = (Path(ayuda.RAIZ) / "demo.js").read_text()
        async def nuevo():
            ctx = await b.new_context(viewport={"width": 844, "height": 390}, has_touch=True, is_mobile=True)
            pg2 = await ctx.new_page(); pg2.set_default_timeout(15000)
            fal = []; pg2.on("pageerror", lambda e: fal.append(str(e)))
            async def inyecta(r):
                await r.fulfill(content_type="application/javascript",
                    body=SRC.replace("  return {open,prepare", "window.probe=f=>eval(f); return {open,prepare"))
            await pg2.route("**/demo.js*", inyecta)
            # la portada adelanta los dibujos del ultimo luchador: aqui no, porque se mide que pasa cuando uno se cuelga y tiene que pedirse al abrir la pelea
            await pg2.add_init_script("(()=>{let a;Object.defineProperty(window,'Arena',{configurable:true,get:()=>a,set(v){a=v;v.prepare=()=>{};}});})()")
            await pg2.goto(ayuda.servidor(abiertas=True)); await pg2.tap("#casaIr"); await pg2.tap("#skip"); await pg2.wait_for_selector("#title.ready")
            await pg2.evaluate("localStorage.setItem('18z.hero','pedrito')"); await pg2.reload(); await pg2.wait_for_selector("#title.ready")
            return ctx, pg2, fal
        # V1 · una imagen colgada: aviso a los 3 s, salida visible a los 12 s, y su llegada tardia no compromete nada
        ctx, pg2, fal = await nuevo()
        suelta = asyncio.Event(); pedidas = []
        async def colgada(r):
            pedidas.append(1)
            if len(pedidas) == 1:
                await suelta.wait()
            await r.continue_()
        await pg2.route("**/assets/zombi-01.webp*", colgada)
        await pg2.evaluate("SEL.last=GRILLA.find(h=>h.id==='pedrito')")
        await pg2.evaluate('void Arena.open(SEL.last,false)')
        await pg2.wait_for_function("Arena.state.mode==='loading'")
        await pg2.wait_for_timeout(3600)
        ok("Seguimos cargando" in await pg2.evaluate("stats.textContent"), "V1 a los 3 s visibles avisa «Seguimos cargando»")
        ok(await pg2.evaluate("Arena.state.mode") == "loading", "V1 y sigue esperando (aun no vence)")
        await pg2.wait_for_function("Arena.state.mode==='error'", timeout=12000)
        vis = await pg2.evaluate("({retry:!retry.hidden,exit:!exit.hidden,txt:retry.textContent,fondo:getComputedStyle(arena).backgroundColor})")
        ok(vis["retry"] and vis["exit"] and vis["txt"] == "REINTENTAR", "V1 al vencer hay una salida visible: REINTENTAR y volver a la portada", vis)
        ok(await pg2.evaluate("probe('images.has(\\'zombi-01\\')')") is False, "V1 la promesa vencida se retiro del mapa (el reintento no hereda la espera colgada)")
        suelta.set(); await pg2.wait_for_timeout(900)
        ok(await pg2.evaluate("Arena.state.mode") == "error", "V1 la imagen que llega TARDE no compromete la escena ni arranca la pelea")
        await pg2.tap("#retry")
        await pg2.wait_for_function("Arena.state.mode==='fight'")
        # el primer cuadro sube los dibujos a la pantalla y con la maquina cargada tarda hasta medio segundo: se cuenta desde el siguiente
        await pg2.wait_for_function("Arena.state.steps>0", timeout=5000)
        pasos = await pg2.evaluate("Arena.state.steps"); await pg2.wait_for_timeout(500)
        avance = await pg2.evaluate("Arena.state.steps") - pasos
        ok(0 < avance < 45, "V1 tras el reintento corre UN solo bucle (cerca de 60 pasos por segundo)", avance)
        ok(not fal, "V1 sin errores", fal)
        await ctx.close()
        # V1b · el tiempo con la pagina oculta no consume el plazo
        ctx, pg2, fal = await nuevo()
        suelta = asyncio.Event(); pedidas = []
        await pg2.route("**/assets/zombi-01.webp*", colgada)
        await pg2.evaluate("SEL.last=GRILLA.find(h=>h.id==='pedrito')")
        await pg2.evaluate('void Arena.open(SEL.last,false)'); await pg2.wait_for_function("Arena.state.mode==='loading'")
        await pg2.evaluate("()=>{Object.defineProperty(document,'hidden',{configurable:true,get:()=>true});document.dispatchEvent(new Event('visibilitychange'))}")
        await pg2.wait_for_timeout(4500)
        ok("Seguimos" not in await pg2.evaluate("stats.textContent"), "V1 con la pagina oculta el plazo no corre")
        await pg2.evaluate("()=>{delete document.hidden;document.dispatchEvent(new Event('visibilitychange'))}")
        await pg2.wait_for_timeout(3600)
        ok("Seguimos" in await pg2.evaluate("stats.textContent"), "V1 al volver a verse el plazo sigue contando")
        suelta.set(); await pg2.wait_for_function("Arena.state.mode==='fight'")
        await ctx.close()
        # V2 · un traspaso A que vuelve tarde, con B ya abierta sobre la MISMA via
        for variante in ("exito", "fallo"):
            ctx, pg2, fal = await nuevo()
            suelta = asyncio.Event(); llamadas = []
            async def tarde(r, variante=variante):
                llamadas.append(1)
                if len(llamadas) == 1:
                    await suelta.wait()
                    if variante == "fallo":
                        await r.abort(); return
                await r.fulfill(path=str(Path(ayuda.RAIZ) / "assets" / "f-pedrito.webp"), content_type="image/webp")
            await pg2.route("**/assets/demora-a.webp*", tarde)
            await pg2.evaluate("SEL.last=GRILLA.find(h=>h.id==='pedrito');SEL.entrar(true)"); await pg2.wait_for_timeout(600)
            await pg2.evaluate("Arena.prepare(SEL.last)")
            await pg2.tap("#goBtn"); await pg2.wait_for_function("Arena.state.mode==='fight'")
            listo = "probe('(()=>{cancelAnimationFrame(frame);route.cleared=true;mode=\\'result\\';message(\\'FIN\\',\\'x\\',\\'SIGUE\\',true);Metro.assets.length=0;Metro.assets.push(\\'demora-a\\');})()')"
            await pg2.evaluate(listo)
            await pg2.evaluate("probe('hero.id')")
            await pg2.tap("#retry")                     # A: el traspaso queda esperando su imagen
            await pg2.wait_for_timeout(400)
            await pg2.tap("#exit")                      # se sale y se abre B con la misma via
            await pg2.wait_for_selector("#title.ready")
            await pg2.evaluate("Arena.open(SEL.last,true)")
            await pg2.wait_for_function("Arena.state.mode==='fight'")
            await pg2.evaluate(listo.replace("Metro.assets.length=0;Metro.assets.push(\\'demora-a\\');",""))
            antes = await pg2.evaluate("probe('[via.title,mode,document.getElementById(\\'result\\').textContent]')")
            suelta.set(); await pg2.wait_for_timeout(900)
            despues = await pg2.evaluate("probe('[via.title,mode,document.getElementById(\\'result\\').textContent]')")
            ok(antes == despues and despues[1] == "result" and despues[0] == "ALAMEDA",
               "V2 el "+variante+" de un traspaso viejo no reemplaza ni la vía ni el panel de la partida nueva", [antes, despues])
            ok(not fal, "V2 "+variante+": sin errores", fal)
            await ctx.close()
        # V3 · un error unico de dibujo y la perdida de contexto: panel recuperable en el DOM, un solo bucle
        for causa in ("dibujo", "contexto"):
            ctx, pg2, fal = await nuevo()
            await pg2.evaluate("SEL.last=GRILLA.find(h=>h.id==='pedrito');SEL.entrar(true)"); await pg2.wait_for_timeout(600)
            await pg2.tap("#goBtn"); await pg2.wait_for_function("Arena.state.mode==='fight'")
            if causa == "dibujo":
                await pg2.evaluate("probe('(()=>{const o=Alameda.back;Alameda.back=function(){Alameda.back=o;throw new Error(\\'boom\\')}})()')")
            else:
                await pg2.evaluate("document.getElementById('fight').dispatchEvent(new Event('contextlost',{cancelable:true}))")
            await pg2.wait_for_function("Arena.state.mode==='error'")
            vis = await pg2.evaluate("({h:result.textContent,retry:!retry.hidden,rep:!report.hidden})")
            ok(vis["rep"] and vis["retry"] and "DETUVO" in vis["h"], "V3 "+causa+": panel de recuperación en el DOM con REINTENTAR", vis)
            p0 = await pg2.evaluate("Arena.state.steps"); await pg2.wait_for_timeout(400)
            ok(await pg2.evaluate("Arena.state.steps") == p0, "V3 "+causa+": el bucle se detuvo (cero simulación tras el fallo)")
            await pg2.tap("#retry"); await pg2.wait_for_function("Arena.state.mode==='fight'")
            p0 = await pg2.evaluate("Arena.state.steps"); await pg2.wait_for_timeout(500)
            av = await pg2.evaluate("Arena.state.steps") - p0
            ok(0 < av < 45, "V3 "+causa+": reintentar deja UN bucle corriendo", av)
            ok(not fal, "V3 "+causa+": sin errores sin tratar", fal)
            await ctx.close()
        # V4 · interrupcion con Inicio durante la carga y al primer cuadro
        ctx, pg2, fal = await nuevo()
        suelta = asyncio.Event(); pedidas = []
        await pg2.route("**/assets/zombi-01.webp*", colgada)
        await pg2.evaluate("SEL.last=GRILLA.find(h=>h.id==='pedrito')")
        await pg2.evaluate('void Arena.open(SEL.last,false)'); await pg2.wait_for_function("Arena.state.mode==='loading'")
        await pg2.evaluate("()=>{Object.defineProperty(document,'hidden',{configurable:true,get:()=>true});document.dispatchEvent(new Event('visibilitychange'))}")
        suelta.set(); await pg2.wait_for_function("Arena.state.mode==='pause'")
        ok(await pg2.evaluate("!report.hidden && !retry.hidden"), "V4 si la carga termina con la app oculta queda en pausa con acción visible")
        await pg2.evaluate("()=>{delete document.hidden;document.dispatchEvent(new Event('visibilitychange'))}")
        await pg2.tap("#retry"); await pg2.wait_for_function("Arena.state.mode==='fight'")
        p0 = await pg2.evaluate("Arena.state.steps"); await pg2.wait_for_timeout(500)
        av = await pg2.evaluate("Arena.state.steps") - p0
        ok(0 < av < 45, "V4 una simulación al reanudar", av)
        ok(not fal, "V4 sin errores", fal)
        await ctx.close()
        # ---------- R08 · V5 · recibo de traspaso: cerrar entre el bono y el traspaso ----------
        LLEGAR = {
            "alameda": "route=Alameda.create('pedrito',false);via=Alameda;",
            "linea2": "route=Linea2.create('pedrito',false,{hp:80,lives:2,kills:50,score:8000,best:11});via=Linea2;",
            "ramadas": "route=Ramadas.create('pedrito',false,{hp:80,lives:2,kills:50,score:8000,best:11});via=Ramadas;",
        }
        DESTINO = {"alameda": "metro", "linea2": "ramadas", "ramadas": "fonda"}
        async def cerrar_etapa(pg2, origen):
            await pg2.evaluate("SEL.last=GRILLA.find(h=>h.id==='pedrito');SEL.entrar(true)"); await pg2.wait_for_timeout(500)
            await pg2.tap("#goBtn"); await pg2.wait_for_function("Arena.state.mode==='fight'")
            await pg2.evaluate("probe(`(()=>{cancelAnimationFrame(frame);foes=[];reserve=[];"+LLEGAR[origen]+"reset();mode='fight';p.inv=9999;score=route.safe.score||3210;kills=route.safe.kills||23;"
                               "route.stairs=1;route.entryY=p.y;let n=0;while(n++<400&&mode==='fight')tick();})()`)")
            await pg2.wait_for_function("Arena.state.mode==='result'")
        for origen in ("alameda", "linea2", "ramadas"):
            dest = DESTINO[origen]
            ctx, pg2, fal = await nuevo()
            await cerrar_etapa(pg2, origen)
            r1 = await pg2.evaluate("({t:result.textContent,s:stats.textContent,sc:Math.round(Number(probe('score'))),share:!share.hidden,rec:localStorage.getItem('18z.recibo.v1.pedrito')})")
            ok(r1["rec"] is not None, "V5 "+origen+": al cerrar la etapa queda un recibo persistido", None)
            rec = __import__("json").loads(r1["rec"])
            ok(rec["origen"] == origen and rec["destino"] == dest and rec["v"] == 1 and rec["hero"] == "pedrito", "V5 "+origen+": el recibo nombra origen, destino y heroe", rec)
            ok(await pg2.evaluate("probe('!"+{"alameda":"Alameda","linea2":"Linea2","ramadas":"Ramadas"}[origen]+".load(hero.id)')"), "V5 "+origen+": y entonces la etapa completada se libera (se conserva esa aserción)")
            # ANTES: se cierra la app sin pulsar continuar
            await pg2.reload(); await pg2.wait_for_selector("#title.ready")
            await pg2.evaluate("SEL.last=GRILLA.find(h=>h.id==='pedrito');SEL.entrar(true)"); await pg2.wait_for_timeout(500)
            ok((await pg2.locator("#goBtn").inner_text()).startswith("RETOMAR RESULTADO"), "V5 "+origen+": antes del traspaso, Campaña ofrece RETOMAR RESULTADO", await pg2.locator("#goBtn").inner_text())
            await pg2.tap("#goBtn"); await pg2.wait_for_function("Arena.state.mode==='result'")
            r2 = await pg2.evaluate("({t:result.textContent,s:stats.textContent,sc:Math.round(Number(probe('score'))),share:!share.hidden})")
            ok(r2["t"] == r1["t"] and r2["s"] == r1["s"] and r2["sc"] == r1["sc"] and r2["share"] == r1["share"],
               "V5 "+origen+": el resultado se restaura igual, sin recalcular ni otro bono", [r1, r2])
            await pg2.tap("#retry"); await pg2.wait_for_function("Arena.state.mode==='fight'")
            rz = await pg2.evaluate("probe('[route.via,Math.round(score),route.safe.cierre||null]')")
            ok(rz[0] == dest and rz[1] == r1["sc"] and rz[2] == rec["id"], "V5 "+origen+": retomar y continuar llega al destino con el MISMO puntaje y el cierre vinculado", rz)
            ok(await pg2.evaluate("localStorage.getItem('18z.recibo.v1.pedrito')") is None, "V5 "+origen+": ya con el destino guardado y vinculado, el recibo se retira")
            # DURANTE: el destino quedo vinculado pero el recibo no se alcanzo a retirar
            dsave = await pg2.evaluate("probe('JSON.stringify("+{"metro":"Metro","ramadas":"Ramadas","fonda":"Fonda"}[dest]+".load(hero.id))')")
            await pg2.evaluate("r=>localStorage.setItem('18z.recibo.v1.pedrito',r)", r1["rec"])
            ok(await pg2.evaluate("Arena.recibo('pedrito')") is None, "V5 "+origen+": un recibo ya vinculado al destino se reconoce y no se ofrece", None)
            ok(await pg2.evaluate("localStorage.getItem('18z.recibo.v1.pedrito')") is None, "V5 "+origen+": y se retira sin tocar nada")
            ok(await pg2.evaluate("probe('JSON.stringify("+{"metro":"Metro","ramadas":"Ramadas","fonda":"Fonda"}[dest]+".load(hero.id))')") == dsave, "V5 "+origen+": ni sobrescribe el progreso del destino")
            ok(not fal, "V5 "+origen+": sin errores", fal)
            await ctx.close()
        # recibo corrupto, de otro heroe, doble toque, almacenamiento lleno
        ctx, pg2, fal = await nuevo()
        await pg2.evaluate("localStorage.setItem('18z.recibo.v1.pedrito','{\"v\":1,\"id\":')")
        ok(await pg2.evaluate("Arena.recibo('pedrito')") is None and await pg2.evaluate("localStorage.getItem('18z.recibo.v1.pedrito')") is None, "V5 un recibo corrupto no se ofrece y no estorba")
        await pg2.evaluate("localStorage.setItem('18z.recibo.v1.pedrito',JSON.stringify({v:1,id:'x',hero:'lamon',origen:'alameda',destino:'metro',semilla:{hp:50,lives:3,kills:1,score:1,elapsed:1,best:1,assist:false},resultado:{titulo:'a',cuerpo:'b',share:false}}))")
        ok(await pg2.evaluate("Arena.recibo('pedrito')") is None, "V5 el recibo de OTRO heroe no se le ofrece a este")
        await pg2.evaluate("localStorage.removeItem('18z.recibo.v1.pedrito')")
        await cerrar_etapa(pg2, "alameda")
        sc = await pg2.evaluate("Math.round(Number(probe('score')))")
        await pg2.evaluate("document.getElementById('retry').click();document.getElementById('retry').click()")
        await pg2.wait_for_function("Arena.state.mode==='fight'"); await pg2.wait_for_timeout(300)
        ok(await pg2.evaluate("probe('[route.via,Math.round(score)]')") == ["metro", sc], "V5 doble toque: una sola transicion y nadie cobra dos veces")
        await ctx.close()
        ctx, pg2, fal = await nuevo()
        await pg2.evaluate("()=>{Storage.prototype.setItem=new Proxy(Storage.prototype.setItem,{apply(t,th,a){if(String(a[0]).startsWith('18z.recibo'))throw new Error('lleno');return Reflect.apply(t,th,a)}})}")
        await pg2.evaluate("SEL.last=GRILLA.find(h=>h.id==='pedrito');SEL.entrar(true)"); await pg2.wait_for_timeout(500)
        await pg2.tap("#goBtn"); await pg2.wait_for_function("Arena.state.mode==='fight'")
        await pg2.evaluate("probe('route.safe.index=2;route.safe.kills=7;Alameda.save(hero.id,route.safe)')")
        await pg2.evaluate("probe(`(()=>{cancelAnimationFrame(frame);foes=[];reserve=[];route.stairs=1;route.entryY=p.y;p.inv=9999;let n=0;while(n++<400&&mode==='fight')tick();})()`)")
        await pg2.wait_for_function("Arena.state.mode==='result'")
        ok(await pg2.evaluate("probe('!!Alameda.load(hero.id)')") and await pg2.evaluate("localStorage.getItem('18z.recibo.v1.pedrito')") is None,
           "V5 almacenamiento lleno: sin recibo se CONSERVA el control previo (queda el puente)")
        ok(not fal, "V5 almacenamiento lleno: sin errores", fal)
        await ctx.close()
        ok(not errores,"sin errores",errores)
        ok(not malas,"sin recursos perdidos",malas)
        await b.close()
    ayuda.resumen("test-transiciones")

asyncio.run(main())
