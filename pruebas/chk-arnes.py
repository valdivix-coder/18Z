"""
EL ARNES SE MIRA A SI MISMO.

Existe porque la perdida ya ocurrio en otro proyecto, DOS VECES y en
silencio: las pruebas vivian fuera del repositorio y se fueron enteras
cuando se reciclo el entorno, con la documentacion describiendolas
semanas como si estuvieran ahi. Guardarlo todo en git era la mitad del
arreglo; la otra mitad es que una perdida haga FALLAR algo.

Y vigila la afirmacion mas peligrosa que puede hacer un arnes: «todo
bien» sobre algo que acaba de fallar. Una suite que imprime sus fallas y
sale con codigo 0 se cuenta en verde. Aqui se comprueba de verdad,
ejecutando una suite de mentira que falla a proposito.
"""
import os, re, subprocess, sys
import ayuda
from ayuda import ok

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = ayuda.RAIZ

def leer(p):
    return open(os.path.join(AQUI, p), encoding="utf-8").read()

def main():
    # ---- 1. disco ↔ corredor, en LAS DOS direcciones ----
    corredor = leer("correr-todo.py")
    declaradas = re.findall(r'^\s*"([\w-]+\.py)",', corredor, re.M)
    en_disco = sorted(f for f in os.listdir(AQUI)
                      if re.fullmatch(r"(test|chk)-[\w-]+\.py", f))
    ok(set(declaradas) == set(en_disco),
       "toda suite del disco esta en correr-todo.py y al reves",
       f"solo en disco: {sorted(set(en_disco)-set(declaradas))} | "
       f"solo declaradas: {sorted(set(declaradas)-set(en_disco))}")
    ok(len(en_disco) >= 8, "el arnes no se quedo corto", len(en_disco))

    # ---- 2. cada suite puede fallar: termina en resumen() y comprueba algo ----
    for s in en_disco:
        src = leer(s)
        ok("ayuda.resumen(" in src, f"{s} termina llamando a resumen()")
        n = len(re.findall(r"\bok\(", src))
        ok(n >= 5, f"{s} hace comprobaciones de verdad", f"{n} llamadas a ok()")
        ok("import ayuda" in src, f"{s} usa el ayudante comun")

    # ---- 3. y resumen() SALE con codigo distinto de cero. Probado. ----
    falsa = os.path.join(AQUI, "_arnes_prueba_tmp.py")
    try:
        open(falsa, "w", encoding="utf-8").write(
            "import ayuda\nayuda.ok(False,'falla a proposito')\nayuda.resumen('falsa')\n")
        r = subprocess.run([sys.executable, falsa], cwd=AQUI, capture_output=True, text=True)
        ok(r.returncode != 0, "una suite que falla SALE con codigo distinto de cero",
           f"codigo {r.returncode}")
        ok("FALLA" in r.stdout, "y lo dice por pantalla")
        open(falsa, "w", encoding="utf-8").write(
            "import ayuda\nayuda.ok(True,'pasa')\nayuda.resumen('falsa')\n")
        r = subprocess.run([sys.executable, falsa], cwd=AQUI, capture_output=True, text=True)
        ok(r.returncode == 0, "y una que pasa sale con cero", f"codigo {r.returncode}")
    finally:
        if os.path.exists(falsa):
            os.remove(falsa)

    # ---- 4. el corredor NO se salta una suite que falta ----
    #      Probado de verdad, no leyendo el codigo: se hace una copia del
    #      corredor que declara una suite inexistente y se mira que se
    #      niegue a correr. Un grep sobre el fuente no prueba conducta.
    copia = os.path.join(AQUI, "_arnes_corredor_tmp.py")
    try:
        open(copia, "w", encoding="utf-8").write(
            corredor.replace('SUITES = [', 'SUITES = [\n    "test-que-no-existe.py",', 1))
        r = subprocess.run([sys.executable, copia], cwd=AQUI, capture_output=True, text=True)
        ok(r.returncode != 0, "el corredor FALLA si falta una suite declarada",
           f"codigo {r.returncode}")
        ok("FALTAN SUITES" in r.stdout, "y dice cual falta")
        ok("comprobaciones" not in r.stdout,
           "y no corre NADA: una suite que desaparece no se compensa con las otras")
    finally:
        if os.path.exists(copia):
            os.remove(copia)

    # ---- 5. ninguna COPIA de produccion dentro de pruebas/ ----
    #      Ha pasado: un script de restauracion con el directorio cambiado
    #      deja una copia congelada del juego, con el mismo nombre que la
    #      de verdad. Commiteada, el repo pasa a tener dos juegos.
    intrusos = [f for f in os.listdir(AQUI)
                if f in ("inicio.html", "index.html") or f.endswith((".webp", ".mp4", ".webm"))]
    ok(not intrusos, "no hay copias de produccion dentro de pruebas/", intrusos)
    ok(not os.path.isdir(os.path.join(AQUI, "assets")), "no hay un assets/ dentro de pruebas/")

    # ---- 6. lo que la documentacion nombra, existe ----
    lee = leer("README.md")
    for n in set(re.findall(r"`([\w./-]+\.(?:py|html|json|md))`", lee)):
        base = n.split("/")[-1]
        ok(os.path.exists(os.path.join(AQUI, base)) or os.path.exists(os.path.join(RAIZ, n))
           or os.path.exists(os.path.join(RAIZ, "herramientas", base)),
           f"el README nombra `{n}` y existe")

    # ---- 7. TODO esta en git. Es el punto de todo esto. ----
    r = subprocess.run(["git", "ls-files"], cwd=RAIZ, capture_output=True, text=True)
    if ok(r.returncode == 0, "el proyecto vive en un repositorio git"):
        seguidos = set(r.stdout.split())
        for s in en_disco + ["correr-todo.py", "ayuda.py", "README.md"]:
            ok(f"pruebas/{s}" in seguidos, f"pruebas/{s} esta en git")
        # recorriendo el arbol: las herramientas tienen subcarpeta
        for base, _, files in os.walk(os.path.join(RAIZ, "herramientas")):
            if "__pycache__" in base:
                continue
            for t in sorted(files):
                rel = os.path.relpath(os.path.join(base, t), RAIZ).replace(os.sep, "/")
                ok(rel in seguidos, f"{rel} esta en git")
        ok("inicio.html" in seguidos, "el juego esta en git")
        ok(any(x.startswith("assets/p-") for x in seguidos), "los dibujos estan en git")
        ok("CLAUDE.md" in seguidos, "el contexto para la proxima sesion esta en git")

    # ---- 8. las herramientas de arte siguen ahi y parsean ----
    for t in ("recortar.py", "rostros.py", "sumar-personaje.py", "ajuste.json"):
        r2 = os.path.join(RAIZ, "herramientas", t)
        if ok(os.path.exists(r2), f"existe herramientas/{t}") and t.endswith(".py"):
            try:
                compile(open(r2, encoding="utf-8").read(), t, "exec")
                ok(True, f"herramientas/{t} parsea")
            except SyntaxError as e:
                ok(False, f"herramientas/{t} parsea", str(e))

    # ---- 9. UNA VERSION ENTERA O NINGUNA ----
    # El service worker sirve lo que lleva `?v=` desde la cache sin
    # preguntar, porque ese numero cambia con el contenido. Eso es lo que
    # impide que se mezclen dos versiones —el `inicio.html` nuevo
    # corriendo con el `demo.js` viejo—, pero deja el juego colgando de
    # que alguien se acuerde de subir el numero. Una correspondencia que
    # hay que recordar a mano es una que un dia se rompe en silencio, asi
    # que se comprueba aqui.
    sys.path.insert(0, os.path.join(RAIZ, "herramientas"))
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "sellar", os.path.join(RAIZ, "herramientas", "sellar.py"))
    sellar = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(sellar)

    html = open(os.path.join(RAIZ, "inicio.html"), encoding="utf-8").read()
    sw = open(os.path.join(RAIZ, "sw.js"), encoding="utf-8").read()
    versiones = set(re.findall(r"\?v=(\d+)", html))
    ok(len(versiones) == 1,
       "todos los archivos del armazon piden la MISMA version en inicio.html",
       sorted(versiones))
    mb = re.search(r'var BUILD = "(\d+)";', sw)
    ok(bool(mb), "sw.js declara su BUILD")
    if mb and len(versiones) == 1:
        ok(mb.group(1) == versiones.pop(),
           "y el BUILD del service worker es el mismo que el `?v=` del juego",
           f"sw {mb.group(1)}")
    # El numero a la vista (en la pausa, desde la B140) tiene que ser el mismo: es la
    # primera comprobacion ante cualquier «me sigue apareciendo la
    # version anterior», y un rotulo que miente es peor que ninguno.
    mv = re.search(r'<small id="version">18Z · NEURALIA · B(\d+)</small>', html)
    ok(bool(mv), "la pausa muestra el numero de version")
    if mv and mb:
        ok(mv.group(1) == mb.group(1),
           "y el numero que se ve es el que corre",
           f"pausa B{mv.group(1)} · sw {mb.group(1)}")
    ms = re.search(r'var SELLO = "([0-9a-f]+)";', sw)
    ok(bool(ms), "sw.js lleva el sello del armazon")
    if ms:
        ok(ms.group(1) == sellar.huella(),
           "el sello corresponde al armazon de ahora "
           "(si falla: tocaste el juego y no subiste la version — "
           "corre `python3 herramientas/sellar.py`)",
           f"sellado {ms.group(1)} · ahora {sellar.huella()}")
    # Y que el armazon que el service worker precarga sea el de verdad:
    # un archivo que exista y no este en la lista se quedaria fuera de la
    # descarga atomica, que es justo por donde volveria la mezcla.
    for pieza in ("demo.css", "identidad.js", "game/stages.js", "demo.js"):
        ok(pieza + '?v="' in sw.replace('" + BUILD', '"'),
           f"el service worker precarga {pieza}",
           pieza)

    ayuda.resumen("chk-arnes")

main()
