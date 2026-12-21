"""LA MATRIZ DE ESTABILIDAD NO SE PUEDE PERDER EN SILENCIO (R10).

Los incidentes I1–I5, N1–N4, V1–V5 y S1–S4 viven como comprobaciones en cuatro suites. Si alguien
borra o renombra una, ninguna prueba falla: simplemente deja de vigilarse. Esta comprobacion lee el
codigo de las suites (sin navegador) y exige que CADA caso siga presente, con su etiqueta, y que las
repeticiones de R10 (100 secuencias, 30 navegaciones y 20 interrupciones, en las dos manos) y el
barrido de 30/60/120 Hz sigan escritos. Tambien guarda la frontera entre el arnes y el telefono: la
validacion fisica (A11) tiene su propia hoja y ninguna modalidad se da por hecha con emulacion.
"""
import csv
import os
import re
import ayuda
from ayuda import ok

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = ayuda.RAIZ

def leer(ruta):
    return open(ruta, encoding="utf-8").read()

MATRIZ = {
    "test-inicio.py": ["I1", "I2", "I3", "I4", "I5"],
    "test-gestos.py": ["N1", "N2", "N3", "N4"],
    "test-transiciones.py": ["V1", "V2", "V3", "V4", "V5"],
    "test-sw.py": ["S1", "S2", "S3", "S4"],
}

def main():
    for suite, casos in MATRIZ.items():
        src = leer(os.path.join(AQUI, suite))
        for caso in casos:
            # una comprobacion real: el caso aparece dentro de una etiqueta de ok(...) en esa suite
            n = len(re.findall(r'ok\([^\n]*["\']' + caso + r' ', src)) + len(re.findall(r'ok\([^\n]*"' + caso + r' ', src))
            n += len(re.findall(r'["\']' + caso + r' [^\n]*["\']\s*,', src))
            ok(n >= 1, f"{caso} sigue vigilado en {suite}", n)

    est = leer(os.path.join(AQUI, "test-estabilidad.py"))
    for nombre, minimo in (("SECUENCIAS", 100), ("NAVEGACIONES", 30), ("INTERRUPCIONES", 20)):
        m = re.search(nombre + r"\b[^=\n]*=\s*(?:\d+,\s*)*(\d+)", est)
        valor = None
        tri = re.search(r"SECUENCIAS, NAVEGACIONES, INTERRUPCIONES = (\d+), (\d+), (\d+)", est)
        if tri:
            valor = int(tri.group({"SECUENCIAS": 1, "NAVEGACIONES": 2, "INTERRUPCIONES": 3}[nombre]))
        ok(valor is not None and valor >= minimo, f"R10 repite al menos {minimo} {nombre.lower()} por mano", valor)
    ok("for lefty in (False, True)" in est, "R10 las repite en las dos manos")
    ok("random.Random(" in est, "las secuencias llevan semilla fija (se pueden reproducir)")

    fis = leer(os.path.join(AQUI, "test-fisica.py"))
    ok(all(str(h) in fis for h in (30, 60, 120)), "el paso fisico se comprueba a 30, 60 y 120 Hz")

    # La frontera entre el arnes y el telefono.
    hoja = os.path.join(RAIZ, "plan", "A11-HARDWARE.md")
    if ok(os.path.exists(hoja), "existe la hoja A11 de validacion fisica separada"):
        t = leer(hoja)
        for modalidad in ("iPhone · Safari", "iPhone · app instalada", "Android medio · Chrome", "Android medio · app instalada"):
            fila = [l for l in t.splitlines() if l.startswith("| " + modalidad)]
            ok(len(fila) == 1, f"A11 lista la modalidad «{modalidad}»", fila)
            if fila:
                hecho = "PENDIENTE" not in fila[0]
                # una modalidad solo puede darse por hecha con aparato, compilacion y evidencia escritos
                celdas = [c.strip() for c in fila[0].strip("|").split("|")]
                con_datos = all(c not in ("", "—") for c in celdas[1:])
                ok(not hecho or con_datos, f"A11 «{modalidad}» no se da por hecha sin aparato, compilacion y evidencia", celdas)
                ok(not re.search(r"emulaci|playwright|chromium|headless", fila[0], re.I), f"A11 «{modalidad}» no se acredita con emulacion", celdas)
    csvp = os.path.join(RAIZ, "plan", "mediciones.csv")
    if os.path.exists(csvp):
        with open(csvp, encoding="utf-8", newline="") as f:
            filas = list(csv.DictReader(f))
        falsas = [r.get("dispositivo") for r in filas if re.search(r"emulaci|playwright|chromium|headless", (r.get("dispositivo") or "") + " " + (r.get("navegador") or ""), re.I)]
        ok(not falsas, "mediciones.csv no registra emulacion como si fuera un aparato", falsas)

main()
ayuda.resumen("chk-matriz")
