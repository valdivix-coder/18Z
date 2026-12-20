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
from PIL import Image, ImageDraw, ImageFont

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
   ("La línea de Codex es la que está en main y en el teléfono", 1, "despliegue"),
   ("El arnés corre entero en este entorno", 1, "%d suites" % SUITES),
   ("El mundo es el mismo a 30, 60 y 120 Hz", 1, "test-fisica"),
   ("El juego no cambia de tamaño solo", 1, "test-estable"),
   ("Una versión entera o ninguna (nada de mezclas)", 1, "test-sw"),
   ("El número de versión se ve y se sella solo", 1, "chk-arnes"),
 ]),
 ("Demo 05.1 · Santa Lucía y la Alameda", [
   ("Portada, intro y banda sonora", 1, "test-inicio"),
   ("Selector de ocho, tres jugables", 1, "test-seleccion"),
   ("Combate: puño, patada y especial por carga", 1, "test-combate"),
   ("Campaña de La Moneda a Baquedano", 1, "test-ruta"),
   ("Modo asistido y controles para zurdos", 1, "test-inicio"),
   ("Reparto al día: Falzate con sombrero lima, La Tía Evelyn", 1, "chk-arte"),
   ("Grilla en orden alfabético", 1, "test-reparto"),
   ("Guardia del selector con peso, respiración y retardo", 1, "test-guardia"),
   ("Perspectiva por profundidad en la arena", 1, "test-combate"),
 ]),
 ("Etapa A · Ajustar Santa Lucía y el arranque", [
   ("Palanca y los dos ataques a la vez, sin solaparse", 1, "test-inicio"),
   ("Mantener pulsado tiene contrapartida", 1, "test-combate"),
   ("Instrumentación de reloj, pausa y daño", 1, "test-medicion"),
   ("Animación de guardia que convenza", 1, "test-guardia"),
   ("El teléfono se mide solo: panel de medición", 1, "test-medicion"),
   ("El sonido arranca con el primer gesto, sea cual sea", 1, "test-audio"),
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
   ("Salto", 0, ""), ("Agarre", 0, ""),
   ("Esquiva (doble toque, intocable, con espera)", 1, "test-combate"),
   ("Recuperación temprana del aturdimiento", 1, "test-combate"),
   ("Guardado de partida", 1, "test-ruta"),
   ("Cierre frente a los torniquetes", 1, "test-ruta"),
   ("Omitir diálogo y bono una sola vez", 1, "test-ruta"),
 ]),
 ("Etapa C · Metro", [
   ("La Mami jugable", 0, ""), ("El Boris jugable", 0, ""),
   ("Línea 1 hacia San Pablo", 0, ""), ("Combinación en Los Héroes", 0, ""),
   ("Línea 2 hasta Parque O'Higgins", 0, ""),
   ("Puertas solo con el tren detenido", 0, ""),
   ("Apagón con esquiva y salida libre", 0, ""),
 ]),
 ("Etapa D · Ramadas", [
   ("Tatán jugable", 0, ""), ("La Tía Evelyn jugable", 0, ""),
   ("Terremoto con espuma de granadina", 0, ""),
   ("Parrilla roja", 0, ""), ("Bazuca de seis empanadas", 0, ""),
   ("Las tres armas en los siete cuerpos", 0, ""),
   ("Guardar la carga al cruzar el arco", 0, ""),
 ]),
 ("Etapa E · Gran Fonda Gran", [
   ("Banda de cueca completa", 0, ""), ("Mesas rompibles", 0, ""),
   ("Salida especial del Toño", 0, ""),
   ("Relevo del Emperador al 50 %", 0, ""),
   ("Al omitir el diálogo solo Lucía ataca", 0, ""),
   ("Victoria y final oscuro con registros separados", 0, ""),
 ]),
]

def fuente(nom, tam):
    for r in ("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % nom,):
        if os.path.exists(r):
            return ImageFont.truetype(r, tam)
    return ImageFont.load_default()

def dibuja(destino):
    W, H = 1240, 1240
    im = Image.new("RGB", (W, H), TINTA)
    d = ImageDraw.Draw(im)
    tit = fuente("-Bold", 34); sub = fuente("", 17)
    eti = fuente("-Bold", 19); chi = fuente("", 15); num = fuente("-Bold", 22)

    hechas = sum(t[1] for _, ts in PLAN for t in ts)
    total  = sum(len(ts) for _, ts in PLAN)
    pct    = hechas / total

    d.text((44, 34), "18-Z · AVANCE DEL PLAN", font=tit, fill=HUESO)
    d.text((46, 78), "Tareas derivadas de PLAN-18Z.md. El porcentaje se calcula, no se escribe.",
           font=sub, fill=GRIS)

    # ---- anillo del total ----
    cx, cy, r = W - 150, 108, 66
    d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=PANEL)
    d.pieslice([cx-r, cy-r, cx+r, cy+r], -90, -90 + 360*pct, fill=LIMA)
    d.ellipse([cx-r+17, cy-r+17, cx+r-17, cy+r-17], fill=TINTA)
    txt = "%d%%" % round(pct*100)
    b = d.textbbox((0,0), txt, font=num)
    d.text((cx-(b[2]-b[0])/2, cy-(b[3]-b[1])/2-4), txt, font=num, fill=HUESO)
    t2 = "%d/%d" % (hechas, total)
    b = d.textbbox((0,0), t2, font=chi)
    d.text((cx-(b[2]-b[0])/2, cy+20), t2, font=chi, fill=GRIS)

    y = 150
    for etapa, tareas in PLAN:
        h = sum(t[1] for t in tareas); n = len(tareas); p = h/n
        color = LIMA if p == 1 else (ORO if p > 0 else FRAM)
        d.text((44, y), etapa.upper(), font=eti, fill=HUESO)
        d.text((W-250, y+2), "%d/%d  ·  %d%%" % (h, n, round(p*100)),
               font=chi, fill=color)
        y += 27
        # barra
        bw = W - 88
        d.rounded_rectangle([44, y, 44+bw, y+16], 8, fill=PANEL)
        if p > 0:
            d.rounded_rectangle([44, y, 44+max(16, bw*p), y+16], 8, fill=color)
        y += 24
        # tareas, en dos columnas
        col = (W - 110) // 2
        for i, (nom, hecha, quien) in enumerate(tareas):
            cxx = 56 + (i % 2) * col
            cyy = y + (i // 2) * 20
            marca = "✓" if hecha else "·"
            d.text((cxx, cyy), marca, font=chi, fill=color if hecha else GRIS)
            rot = nom if not quien else "%s  (%s)" % (nom, quien)
            d.text((cxx+16, cyy), rot, font=chi, fill=HUESO if hecha else GRIS)
        y += ((len(tareas)+1)//2) * 20 + 18

    d.text((44, max(y+10, H-30)),
           "Lo que falta de la etapa A no es codigo: son medidas en telefono.",
           font=chi, fill=GRIS)
    im.save(destino)
    return hechas, total, pct

if __name__ == "__main__":
    salida = sys.argv[1] if len(sys.argv) > 1 else "avance.png"
    h, t, p = dibuja(salida)
    print("%s  ·  %d/%d tareas  ·  %d%%" % (salida, h, t, round(p*100)))
    for etapa, ts in PLAN:
        hh = sum(x[1] for x in ts)
        print("  %-46s %2d/%2d  %3d%%" % (etapa, hh, len(ts), round(hh/len(ts)*100)))
