#!/usr/bin/env python3
"""Tablero de avance del plan, dibujado desde UNA tabla.

Por que vive en el repositorio y no en un mensaje: un informe que se
escribe a mano cada vez se desincroniza del plan en dos entregas. Aqui
las tareas estan escritas una vez, el porcentaje se CALCULA y el grafico
se dibuja de los mismos datos, asi que no pueden contradecirse.

    python3 herramientas/avance.py [salida.png]

Las tareas salen de PLAN-18Z.md (etapas A a E) y de lo que el juego y la
regresion demuestran. Marcar una como hecha exige poder senalar donde:
la columna `prueba` dice que lo sostiene.
"""
import os, sys

TINTA   = (18, 14, 35)
HUESO   = (255, 243, 220)
LIMA    = (202, 255, 65)
ORO     = (255, 194, 51)
FRAM    = (237, 60, 90)
GRIS    = (122, 115, 140)
PANEL   = (28, 23, 52)

# El numero de suites se LEE del corredor: escrito a mano se queda viejo
# en la primera entrega y el informe pasa a mentir.
def _suites():
    import re
    r = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                     "pruebas", "correr-todo.py")
    return len(re.findall(r'^\s*"[\w-]+\.py",', open(r, encoding="utf-8").read(), re.M))
SUITES = _suites()


# (etapa, [(tarea, hecha, quien_lo_sostiene)])
PLAN = [
 ("Base · arnés y publicación", [
   ("Versión en main y disponible para instalar", 1, "despliegue"),
   ("El arnés corre entero en este entorno", 1, "%d suites" % SUITES),
   ("El mundo es el mismo a 30, 60 y 120 Hz", 1, "test-fisica"),
   ("El juego no cambia de tamaño solo", 1, "test-estable"),
   ("Una versión entera o ninguna (nada de mezclas)", 1, "test-sw"),
   ("El número de versión se ve y se sella solo", 1, "chk-arnes"),
 ]),
 ("Demo 05.4 · Santa Lucía, la Alameda y la Línea 1", [
   ("Portada, intro y banda sonora", 1, "test-inicio"),
   ("Selector de ocho, tres jugables", 1, "test-seleccion"),
   ("Combate: puño, patada y especial por carga", 1, "test-combate"),
   ("Campaña de La Moneda a Baquedano", 1, "test-ruta"),
   ("Modo asistido y controles para zurdos", 1, "test-inicio"),
   ("Reparto al día: Falsate con sombrero, La Tía Evelyn", 1, "chk-arte"),
   ("Grilla en orden alfabético", 1, "test-reparto"),
   ("Guardia del selector con peso, respiración y retardo", 1, "test-guardia"),
   ("Perspectiva por profundidad en la arena", 1, "test-combate"),
   ("El sonido arranca con el primer gesto, sea cual sea", 1, "test-audio"),
 ]),
 ("Etapa A · El arranque y el teléfono", [
   ("Palanca y los dos ataques a la vez, sin solaparse", 1, "test-inicio"),
   ("Mantener pulsado tiene contrapartida", 1, "test-combate"),
   ("Instrumentación de reloj, pausa y daño", 1, "test-medicion"),
   ("Animación de guardia que convenza", 1, "test-guardia"),
   ("El teléfono se mide solo: panel de medición", 1, "test-medicion"),
   ("Cinco arranques fríos y cinco calientes en iPhone", 0, "Simón"),
   ("Lo mismo en un Android de gama media", 0, "Simón"),
   ("Póster antes de 1,5 s, medido en aparato", 0, "Simón"),
   ("Pelea en menos de 3 s, medido en aparato", 0, "Simón"),
   ("60 fps en gama media, 30 en modo reducido", 0, "Simón"),
   ("Errores al volver de segundo plano, en aparato", 0, "Simón"),
 ]),
 ("Etapa B · Alameda completa", [
   ("Añadir La Mon y El Toño a la ruta", 1, "test-ruta"),
   ("Encadenar los cinco hitos hasta Baquedano", 1, "test-ruta"),
   ("Salto", 1, "test-combate, test-fisica y test-inicio"), ("Agarre", 1, "test-combate"), ("Esquiva", 1, "test-combate y test-inicio"),
   ("Recuperación", 1, "test-combate"), ("Guardado de partida", 1, "test-ruta"),
   ("Cierre frente a los torniquetes", 1, "test-ruta"),
   ("Omitir diálogo y bono una sola vez", 1, "test-ruta"),
 ]),
 ("Etapa C · Metro", [
   ("La Mami jugable", 1, "test-poderes"), ("El Boris jugable", 1, "test-poderes"),
   ("Línea 1 hacia San Pablo", 1, "test-metro"), ("Combinación en Los Héroes", 1, "test-metro"),
   ("Línea 2 hasta Parque O'Higgins", 1, "test-metro"),
   ("Puertas solo con el tren detenido", 1, "test-metro"),
   ("Apagón con esquiva y salida libre", 1, "test-metro"),
   ("Metro: MC Zombie, conductor y frenada", 1, "test-cabina"),
 ]),
 ("Etapa D · Ramadas", [
   ("Tatán jugable", 1, "test-poderes"), ("La Tía Evelyn jugable", 1, "test-poderes"),
   ("Terremoto con espuma de granadina", 1, "test-ramadas"),
   ("Parrilla roja", 1, "test-ramadas"), ("Bazuca de seis empanadas", 1, "test-ramadas"),
   ("Las tres armas en los siete cuerpos", 1, "test-equipo"),
   ("Guardar la carga al cruzar el arco", 1, "test-ramadas"),
 ]),
 ("Etapa E · Gran Fonda Gran", [
   ("Banda de cueca completa", 1, "test-fonda"), ("Mesas rompibles", 1, "test-fonda"),
   ("Salida especial del Toño", 1, "test-fonda"),
   ("Relevo del Emperador al 50 %", 1, "test-jefe"),
   ("Al omitir el diálogo solo Lucía ataca", 1, "test-lucia"),
   ("Victoria y final oscuro con registros separados", 1, "test-final"),
 ]),
 # Pedidos de Simón del 24 y 25 de diciembre. Diseño en plan/REFUERZOS.md.
 ("Etapa F · Refuerzos", [
   ("Diarios y noticieros que se leen y se comentan", 1, "test-historia"), ("Saco de lingotes de CODELKO", 0, ""),
   ("El bailarín de rojo y azul baja a ayudar", 0, ""), ("Los chinchineros espantan a los zombis", 0, ""),
   ("El Papito jugable", 0, ""), ("La Fiera jugable", 0, ""), ("La Abuela jugable", 0, ""), ("La Camilita jugable", 0, ""),
 ]),
]

def fuente(nom, tam):
    from PIL import ImageFont
    for r in ("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % nom,):
        if os.path.exists(r):
            return ImageFont.truetype(r, tam)
    return ImageFont.load_default()

def porcentaje(p):
    return f"{100*p:.1f}".removesuffix(".0").replace(".", ",") + " %"


def dibuja(destino):
    """Genera una sola lámina 4:5 a partir del alcance comprobado."""
    from pathlib import Path
    from PIL import Image, ImageDraw, ImageFont
    import re
    raiz = Path(__file__).resolve().parents[1]
    version = re.search(r"DEMO [0-9.]+ · B\d+", (raiz / "inicio.html").read_text()).group()
    hechas = sum(t[1] for _, ts in PLAN for t in ts)
    total = sum(len(ts) for _, ts in PLAN)
    pct = hechas / total
    ancho, alto = 1440, 1800
    im = Image.new("RGB", (ancho, alto), TINTA)
    d = ImageDraw.Draw(im)
    claro, pista, celeste = "#bdb9da", "#3c3658", "#7deaff"
    cartel = str(raiz / "assets/bungee.ttf")

    def texto(x, y, valor, tam=32, color=HUESO, estilo="b", ancla="lm"):
        f = ImageFont.truetype(cartel, tam) if estilo == "t" else fuente("-Bold" if estilo == "b" else "", tam)
        d.text((x, y), valor, font=f, fill=color, anchor=ancla)

    def recurso(nombre, x, y, w, h):
        with Image.open(raiz / "assets" / nombre) as src:
            icono = src.convert("RGBA")
            icono.thumbnail((w, h), Image.Resampling.LANCZOS)
            im.paste(icono, (x + (w-icono.width)//2, y + (h-icono.height)//2), icono)

    # Cabecera del juego y corte de la versión.
    d.rectangle((0, 0, ancho, 11), fill=LIMA)
    recurso("logo.webp", 51, 26, 253, 156)
    texto(333, 80, "AVANCE DEL JUEGO", 57, HUESO, "t")
    texto(336, 139, "NEURALIA    /    INFORME DE DESARROLLO", 25, claro)
    texto(1368, 104, version, 30, LIMA, "b", "rm")
    d.line((68, 198, 1372, 198), fill=pista, width=3)

    # El arco y el número comparten el mismo cociente sin redondear.
    d.ellipse((73, 253, 427, 607), outline=pista, width=36)
    d.arc((73, 253, 427, 607), -90, -90+360*pct, fill=LIMA, width=36)
    texto(250, 410, str(hechas), 105, HUESO, "t", "mm")
    texto(250, 484, f"DE {total}", 33, claro, "b", "mm")
    texto(498, 286, "AVANCE GLOBAL", 30, LIMA)
    texto(487, 396, porcentaje(pct), 123, HUESO, "t")
    texto(498, 504, f"{hechas} tareas completas", 38)
    texto(498, 563, f"{total-hechas} pendientes", 38, claro, "r")
    recurso("p-pedrito.webp", 1020, 222, 340, 413)
    por_medir = sum(not t[1] for t in PLAN[2][1])
    texto(498, 612, f"{por_medir} pendientes en móviles", 28, celeste)

    d.rounded_rectangle((48, 661, 1392, 1337), 26, fill=PANEL)
    texto(85, 721, "FASES DEL PLAN", 43, HUESO, "t")
    texto(1130, 721, "TAREAS", 24, claro, "b", "rm")
    texto(1351, 721, "AVANCE", 24, claro, "b", "rm")
    d.line((85, 768, 1351, 768), fill=pista, width=2)
    filas = ["Base técnica", "Demo inicial", "Arranque y móviles", "La Alameda",
             "Metro", "Ramadas", "Gran Fonda Gran", "Alameda ampliada"]
    for i, (nombre, (_, ts)) in enumerate(zip(filas, PLAN, strict=True)):
        h, n = sum(t[1] for t in ts), len(ts)
        p = h/n
        color = LIMA if p == 1 else ORO if h else claro
        y = 815 + i*69
        if i >= 2:
            texto(87, y, "ABCDEF"[i-2], 30, color, "t")
        texto(145, y, nombre, 32)
        x, w = 536, 425
        d.rectangle((x, y-10, x+w, y+10), fill=pista)
        if h:
            d.rectangle((x, y-10, x+round(w*p), y+10), fill=color)
        texto(1130, y, f"{h} / {n}", 32, HUESO, "r", "rm")
        texto(1351, y, porcentaje(p), 34, color, "b", "rm")

    tag = version.split("·")[-1].strip()
    texto(70, 1403, "AHORA  /  " + tag, 34, LIMA, "t")
    texto(737, 1403, "LO QUE FALTA", 34, celeste, "t")
    d.line((694, 1388, 694, 1593), fill=pista, width=3)
    for x, lineas in [(70, ["Diarios y noticieros", "rediseñados y comentados.", "Láminas para tu visto bueno."]),
                      (737, ["Lingotes, bailarín, chinchineros.", "Cuatro luchadores nuevos.", f"{por_medir} mediciones en móviles."])]:
        for j, linea in enumerate(lineas):
            texto(x, 1469+j*50, linea, 34, HUESO, "r")
    d.line((68, 1630, 1372, 1630), fill=pista, width=3)
    texto(70, 1685, f"Se cuentan {total} tareas con el mismo peso. El porcentaje no estima el tiempo restante.", 28, claro, "r")
    texto(70, 1750, "FUENTE   /   PLAN DE 18Z", 25, claro)
    texto(1370, 1750, "18-Z.VERCEL.APP", 26, LIMA, "b", "rm")
    im.save(destino)
    return hechas, total, pct

if __name__ == "__main__":
    salida = sys.argv[1] if len(sys.argv) > 1 else "avance.png"
    h, t, p = dibuja(salida)
    print(f"{salida} · {h}/{t} tareas · {porcentaje(p)}")
    for etapa, ts in PLAN:
        hh = sum(x[1] for x in ts)
        print(f"  {etapa:46s} {hh:2}/{len(ts):2}  {porcentaje(hh/len(ts))}")
