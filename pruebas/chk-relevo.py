"""El relevo debe detectar fichas sin pruebas, dependencias imposibles y cierres vacíos."""
from dataclasses import replace
from pathlib import Path
import sys
import ayuda
from ayuda import ok

sys.path.insert(0, str(Path(ayuda.RAIZ) / "herramientas"))
import relevo

ok(relevo.comprobar_documentos().startswith("DEMO "), "versión y enlaces locales vigentes")
texto = relevo.FICHAS.read_text(encoding="utf-8")
fichas = relevo.leer(texto)
pendientes = sum(not tarea[1] for _, grupo in relevo.PLAN for tarea in grupo)
ok(pendientes == sum(not f.cerrada for f in fichas.values() if not f.clave.startswith('R')),
   "cada pendiente del tablero está representado exactamente una vez")
ok(all(relevo.archivo(ruta) for ruta in (
    "AGENTS.md", "CLAUDE.md", "PLAN-18Z.md", "plan/CALIDAD.md",
    "plan/CASO-R01.md", "plan/mediciones.csv", "plan/PROMPT.txt")),
   "el material de entrada y control está disponible")


def rechaza(copia, motivo):
    try:
        relevo.leer(copia)
    except ValueError as error:
        return motivo in str(error)
    return False


ok(rechaza(texto + '\n## ' + texto.split('\n## ')[1], "repetida"),
   "rechaza dos fichas con el mismo ID")
ok(rechaza(texto.replace("código | - |", "código | R02 |", 1), "Ciclo"),
   "detecta un ciclo entre R01 y R02")
ok(rechaza(texto.replace("código | - |", "código | R99 |", 1), "desconocida"),
   "detecta una dependencia huérfana")
ok(rechaza(texto.replace("test-metro ", "test-fantasma ", 1), "no registrada"),
   "una suite inexistente no respalda un encargo")
ok(rechaza(texto.replace("\n## R02", "\nEvidencia `pruebas/ausente.py` listo\n\n## R02", 1),
           "texto exacto"), "una reparación no se cierra con evidencia ficticia")

# Escenario sintético independiente de lo que ya se haya terminado en main.
muestra = {k: replace(fichas[k], cerrada=False) for k in ("R01", "R02")}
ok(relevo.siguiente(muestra, "código").clave == "R01", "prioriza la continuidad")
muestra["R01"] = replace(muestra["R01"], cerrada=True)
ok(relevo.siguiente(muestra, "código").clave == "R02", "avanza al cerrar el requisito")
ok(relevo.siguiente(muestra, "arte") is None, "no inventa encargos en un canal vacío")
ayuda.resumen("chk-relevo")
