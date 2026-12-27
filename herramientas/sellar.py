#!/usr/bin/env python3
"""Sella una version del armazon del juego.

QUE ENTRA EN LA HUELLA: el documento, los tres scripts y el estilo
—o sea lo que decide COMO se comporta el juego— mas el propio `sw.js`,
porque cambiar como se cachea es cambiar de version. Y tambien TODO
`assets/`: el service worker sirve el arte desde la cache por nombre, de
modo que un dibujo repintado con el mismo nombre se quedaria en el
telefono para siempre si nadie sube la version.

POR QUE EXISTE: el service worker sirve los archivos con `?v=` desde la
cache sin preguntar, porque ese numero cambia con el contenido. Eso es lo
que hace imposible que se mezclen dos versiones —el fallo que dejaba el
`inicio.html` nuevo corriendo con el `demo.js` viejo—, pero convierte
«acordarse de subir el numero» en algo de lo que depende el juego. Y una
correspondencia que hay que recordar a mano es una que un dia se rompe
en silencio.

Asi que el numero no se recuerda: se SELLA. Este script calcula la huella
del armazon y la escribe junto al numero de version. `chk-arnes` recalcula
esa huella y falla si no coincide, o sea si alguien toco un archivo del
armazon y no subio la version.

    python3 herramientas/sellar.py          # sube la version y sella
    python3 herramientas/sellar.py --solo   # solo re-sella (sin subir)
"""
import hashlib, os, re, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# `inicio.html` va aparte: su propio `?v=` cambia con el sellado, asi que
# se le quita antes de medirlo o la huella nunca podria cuadrar consigo misma.
ARMAZON = ["demo.css", "historia.css", "identidad.js", "game/pantalla.js", "game/historia.js", "game/zombis.js", "game/entradas.js", "game/cercos.js", "game/fuego.js", "game/calle.js", "game/stages.js", "game/metro.js", "game/equipo.js", "game/armas.js", "game/cuerpos.js", "game/andenes.js", "game/publico.js", "game/ramadas.js", "game/jefes.js", "game/cabina.js", "game/fonda.js", "game/finales.js", "game/cuadros.js", "game/aliados.js", "game/estatua.js", "game/laminas.js", "game/poderes.js", "game/nuevos.js", "game/horda.js", "game/ritmo.js", "demo.js"]
SW = os.path.join(RAIZ, "sw.js")
HTML = os.path.join(RAIZ, "inicio.html")


def cuerpo_html():
    """El HTML sin sus propios numeros de version."""
    s = open(HTML, encoding="utf-8").read()
    s = re.sub(r"\?v=\d+", "?v=", s)
    return re.sub(r"· B\d+", "· B", s)


def cuerpo_sw():
    """El service worker sin su numero ni su sello: entra en la huella
    porque CAMBIAR COMO SE CACHEA es cambiar de version igual que cambiar
    el juego. Sin esto, se podria pasar de red-primero a cache-primero
    sin que ningun telefono se enterara."""
    s = open(SW, encoding="utf-8").read()
    s = re.sub(r'var BUILD = "\d+";', "", s)
    s = re.sub(r'var SELLO = "[0-9a-f]*";', "", s)
    return s


def huella():
    h = hashlib.sha256()
    h.update(cuerpo_html().encode("utf-8"))
    h.update(cuerpo_sw().encode("utf-8"))
    for rel in ARMAZON:
        with open(os.path.join(RAIZ, rel), "rb") as f:
            h.update(f.read())
    # EL ARTE TAMBIEN ENTRA, y no es por prolijidad. El service worker
    # sirve `assets/` desde la cache por NOMBRE, asi que un dibujo
    # repintado con el mismo nombre se quedaria en el telefono para
    # siempre si nadie sube la version. Lo destapo ponerle el sombrero a
    # Falzate: `p-falzate.webp` cambio entero y la huella ni se entero.
    # Al cambiar la version, la cache anterior se borra al activar y el
    # arte nuevo se vuelve a pedir solo.
    arte = os.path.join(RAIZ, "assets")
    for nom in sorted(os.listdir(arte)):
        ruta = os.path.join(arte, nom)
        if not os.path.isfile(ruta):
            continue
        h.update(nom.encode("utf-8"))
        with open(ruta, "rb") as f:
            h.update(f.read())
    return h.hexdigest()[:12]


def version_actual():
    m = re.search(r'var BUILD = "(\d+)";', open(SW, encoding="utf-8").read())
    if not m:
        raise SystemExit("sw.js no declara BUILD")
    return int(m.group(1))


def escribir(build, sello):
    s = open(SW, encoding="utf-8").read()
    s = re.sub(r'var BUILD = "\d+";', 'var BUILD = "%d";' % build, s)
    if re.search(r'var SELLO = "[0-9a-f]*";', s):
        s = re.sub(r'var SELLO = "[0-9a-f]*";', 'var SELLO = "%s";' % sello, s)
    else:
        s = s.replace('var CACHE = "z18-" + BUILD;',
                      'var SELLO = "%s";   /* huella del armazon, ver herramientas/sellar.py */\n'
                      'var CACHE = "z18-" + BUILD;' % sello)
    open(SW, "w", encoding="utf-8").write(s)
    h = open(HTML, encoding="utf-8").read()
    h = re.sub(r"\?v=\d+", "?v=%d" % build, h)
    # El numero tambien se VE en la portada: es la primera comprobacion
    # ante cualquier «me sigue apareciendo la version anterior», y hay
    # que poder hacerla sin entrar a ninguna consola.
    h = re.sub(r"· B\d+", "· B%d" % build, h)
    open(HTML, "w", encoding="utf-8").write(h)


if __name__ == "__main__":
    solo = "--solo" in sys.argv
    build = version_actual() + (0 if solo else 1)
    sello = huella()
    escribir(build, sello)
    print("version %d  ·  sello %s" % (build, sello))
