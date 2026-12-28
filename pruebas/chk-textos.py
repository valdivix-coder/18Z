"""LA PALABRA ES «ZOMBIE» (B148). Lo pidió Simón: «la palabra zombie siempre debe escribirse así en el juego».

Mira todo lo que el juego puede mostrar: las cadenas de los guiones (sin comentarios, y sin el código: `zombi()` dibuja uno y
`Zombis` es el módulo), el documento y el manifiesto. Los comentarios y los nombres de archivo no se ven y no cuentan.
"""
import glob, os, re, sys
import ayuda
from ayuda import RAIZ, ok

P = re.compile(r"(?<![\w/.\-$])zombis?(?![\w\-(]|\.\w)", re.I)      # la palabra suelta: ni `zombi(…)`, ni `Zombis.x`, ni `zombi-01.webp`; un punto final sí es texto


def visto(t):
    """[(posición, letra)] del guion sin sus comentarios. Entiende comillas y plantillas; lo de adentro de una plantilla cuenta como texto."""
    out = []; i = 0; n = len(t); q = None
    while i < n:
        c = t[i]
        if q:
            out.append((i, c))
            if c == "\\" and i + 1 < n: out.append((i + 1, t[i + 1])); i += 2; continue
            if c == q: q = None
            i += 1; continue
        if c in "\"'`": q = c; out.append((i, c)); i += 1; continue
        if t.startswith("//", i) and t[i - 1:i] != ":": j = t.find("\n", i); i = n if j < 0 else j; continue
        if t.startswith("/*", i): j = t.find("*/", i); out += [(k, "\n") for k in range(i, j) if t[k] == "\n"]; i = j + 2; continue
        out.append((i, c)); i += 1
    return out


def sueltas(ruta):
    t = open(ruta, encoding="utf-8").read()
    if ruta.endswith(".js"): v = visto(t)
    else: v = [(m, c) for m, c in enumerate(re.sub(r"<!--.*?-->|/\*.*?\*/", lambda m: " " * len(m.group(0)), t, flags=re.S))]
    s = "".join(c for _, c in v)
    return t, [(v[m.start()][0], m.group(0), s[max(0, m.start() - 30):m.end() + 25].replace("\n", " ")) for m in P.finditer(s) if not re.search(r"(const|let|function)\s+$", s[:m.start()])]


FUENTES = [os.path.join(RAIZ, f) for f in ("demo.js", "identidad.js", "medidor.js", "sw.js", "inicio.html", "manifest.json")] + sorted(glob.glob(os.path.join(RAIZ, "game", "*.js")))
if sys.argv[1:] == ["arregla"]:
    for f in FUENTES:
        t, l = sueltas(f)
        for i, w, _ in reversed(l):
            n = {"zombi": "zombie", "zombis": "zombies"}[w.lower()]; n = n.upper() if w.isupper() else n.capitalize() if w[0].isupper() else n
            t = t[:i] + n + t[i + len(w):]
        if l: open(f, "w", encoding="utf-8").write(t); print(os.path.relpath(f, RAIZ), len(l))
    sys.exit()
total = 0
for f in FUENTES:
    t, l = sueltas(f); total += len(re.findall(r"zombies?\b", t, re.I))
    ok(not l, f"{os.path.relpath(f, RAIZ)}: siempre «zombie»", [q[2] for q in l][:3])
ok(total > 20, "y la palabra está: la búsqueda no mira en el vacío", total)
# el buscador, probado contra lo que tiene que ver y lo que no
def halla(js): s = "".join(c for _, c in visto(js)); return [m.group(0) for m in P.finditer(s) if not re.search(r"(const|let|function)\s+$", s[:m.start()])]
ok(halla("a='Era un zombi.';b=`¡ZOMBIS sueltos!`;c=\"zombi\"") == ["zombi", "ZOMBIS", "zombi"], "ve la palabra en comillas simples, dobles y plantillas, con punto final o en mayúsculas")
ok(halla("// un zombi\n/* dos zombis */ const zombi=(x)=>Zombis.pinta(x); y=`${zombi(3)}`; u='assets/zombi-01.webp'") == [], "y no se confunde con comentarios, código ni nombres de archivo")
ok(all("zombies en el 18" in open(os.path.join(RAIZ, f), encoding="utf-8").read().lower() for f in ("inicio.html", "manifest.json")), "y el nombre del juego es «Zombies en el 18»")
ayuda.resumen("chk-textos")
