#!/usr/bin/env python3
"""Lee el tablero y las fichas. No modifica el proyecto ni ejecuta el juego."""
import argparse
from dataclasses import dataclass
from pathlib import Path
import re
import sys

if __package__:
    from .avance import PLAN, porcentaje
else:
    from avance import PLAN, porcentaje

RAIZ = Path(__file__).resolve().parents[1]
FICHAS = RAIZ / "plan/FICHAS.md"
CANALES = ("código", "arte", "dispositivo")
BLOQUES = ("BASE", "DEMO", "A", "B", "C", "D", "E", "F")


@dataclass(frozen=True)
class Ficha:
    clave: str
    titulo: str
    canal: str
    requiere: tuple
    pruebas: tuple
    texto: str
    cerrada: bool


def exigir(condicion, mensaje):
    if not condicion:
        raise ValueError(mensaje)


def archivo(ruta):
    p = (RAIZ / ruta).resolve()
    return p.is_relative_to(RAIZ) and p.is_file() and p.stat().st_size > 0


def suites():
    fuente = (RAIZ / "pruebas/correr-todo.py").read_text(encoding="utf-8")
    return set(re.findall(r'^\s*"([\w-]+)\.py",', fuente, re.M))


def leer(texto, plan=PLAN):
    """El orden define prioridad en cada canal. El estado puntuable viene de PLAN."""
    pruebas = suites()
    exigir(tuple(len(ts) for _, ts in plan) == (6, 10, 11, 9, 8, 7, 6, 4),
           "Cambió el alcance de 61 tareas. Revisar denominador, IDs y fichas.")
    tareas = {f"{letra}{n:02d}": tarea
              for letra, (_, ts) in zip(BLOQUES, plan, strict=True)
              for n, tarea in enumerate(ts, 1)}
    for clave, (_, hecha, evidencia) in tareas.items():
        exigir(hecha in (0, 1) and (not hecha or evidencia.strip()),
               f"{clave} requiere estado binario y evidencia de cierre")
    fichas = {}
    for bloque in texto.split("\n## ")[1:]:
        encabezado, datos, cuerpo = bloque.strip().split("\n", 2)
        clave, titulo = encabezado.split(" · ", 1)
        canal, deps, nombres = datos.split(" | ")
        exigir(clave not in fichas, f"{clave} está repetida")
        exigir(canal in CANALES, f"{clave} tiene canal desconocido")
        requiere = () if deps == "-" else tuple(deps.split())
        ensayos = tuple(nombres.split())
        exigir(ensayos and set(ensayos) <= pruebas, f"{clave} pide una suite no registrada")
        exigir(all(archivo(f"pruebas/{s}.py") for s in ensayos), f"{clave} requiere pruebas ausentes")
        exigir("**Archivos.**" in cuerpo and "**Aceptar.**" in cuerpo,
               f"{clave} requiere archivos y criterios de aceptación")
        if re.fullmatch(r"R\d\d", clave):
            marcas = re.findall(r"^Evidencia .*$", cuerpo, re.M)
            cerrada = bool(marcas)
            if cerrada:
                marca = re.fullmatch(r"Evidencia `(pruebas/[\w-]+\.py)` (.+)", marcas[0])
                exigir(len(marcas) == 1 and marca and archivo(marca[1])
                       and Path(marca[1]).stem in pruebas
                       and marca[2] in (RAIZ / marca[1]).read_text(encoding="utf-8"),
                       f"{clave} requiere ruta y texto exacto de una comprobación registrada")
        else:
            exigir(clave in tareas and titulo == tareas[clave][0],
                   f"{clave} no coincide con el título del tablero")
            _, cerrada, evidencia = tareas[clave]
            if cerrada:
                if canal == "dispositivo":
                    exigir(archivo(evidencia) and evidencia != "plan/mediciones.csv",
                           f"{clave} requiere evidencia física, no la plantilla")
                else:
                    exigir(any(s in evidencia.split() for s in ensayos),
                           f"{clave} requiere una suite de su ficha como evidencia")
        fichas[clave] = Ficha(clave, titulo, canal, requiere, ensayos, cuerpo.strip(), bool(cerrada))

    faltan = {k for k, (_, hecha, _) in tareas.items() if not hecha} - fichas.keys()
    exigir(not faltan, f"Pendientes sin ficha: {sorted(faltan)}")
    exigir({f"R{n:02d}" for n in range(1, 6)} <= fichas.keys(), "Falta una ficha de integración")
    # Permitir referencias hacia delante entre canales, pero nunca ciclos.
    revisadas = set()

    def visitar(k, ruta):
        exigir(k in fichas, f"Dependencia desconocida {k}")
        exigir(k not in ruta, f"Ciclo de dependencias en {k}")
        if k in revisadas:
            return
        for anterior in fichas[k].requiere:
            visitar(anterior, ruta | {k})
            exigir(not fichas[k].cerrada or fichas[anterior].cerrada,
                   f"{k} se cerró antes de {anterior}")
        revisadas.add(k)

    for k in fichas:
        visitar(k, set())
    return fichas


def bloqueos(f, fichas):
    return [k for k in f.requiere if not fichas[k].cerrada]


def siguiente(fichas, canal):
    return next((f for f in fichas.values() if not f.cerrada and f.canal == canal
                 and not bloqueos(f, fichas)), None)


def comprobar_documentos():
    """Rechaza referencias rotas y cabeceras desfasadas en los documentos de entrada."""
    for rel in ("AGENTS.md", "CLAUDE.md", "README.md", "PLAN-18Z.md",
                "plan/CALIDAD.md", "plan/FICHAS.md", "plan/CASO-R01.md"):
        ruta = RAIZ / rel
        for destino in re.findall(r"\]\(([^)]+)\)", ruta.read_text(encoding="utf-8")):
            if "://" in destino or destino.startswith("#"):
                continue
            local = ruta.parent / destino.split("#")[0]
            exigir(archivo(local), f"Enlace local roto en {rel}: {destino}")
    portada = (RAIZ / "inicio.html").read_text(encoding="utf-8")
    version = re.search(r"NEURALIA · (B\d+)", portada)      # desde la B140 el número se lee en la pausa: la portada va limpia
    exigir(version, "No se reconoce la versión en la pausa")
    cabecera = (RAIZ / "README.md").read_text(encoding="utf-8").splitlines()[0]
    demo = re.search(r"Demo [0-9.]+", cabecera)
    exigir(demo and demo[0] in PLAN[1][0], "Revisar README y PLAN: no nombran la misma etapa")
    return version[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    opciones = parser.add_mutually_exclusive_group()
    opciones.add_argument("--lista", action="store_true")
    opciones.add_argument("--verificar", action="store_true")
    opciones.add_argument("--tarea", type=str.upper)
    opciones.add_argument("--canal", choices=CANALES, default="código")
    args = parser.parse_args()
    fichas = leer(FICHAS.read_text(encoding="utf-8"))
    version = comprobar_documentos()
    total = sum(len(ts) for _, ts in PLAN)
    hechas = sum(t[1] for _, ts in PLAN for t in ts)
    print(f"18Z · {version} · {hechas}/{total} · {porcentaje(hechas/total)} · {total-hechas} pendientes")
    print("  ".join(f"{b} {sum(t[1] for t in ts)}/{len(ts)}"
                    for b, (_, ts) in zip(BLOQUES, PLAN)))
    print("Las fichas R no puntúan. Las de arte o dispositivo requieren recursos externos.")
    if args.verificar:
        print(f"Coherencia correcta · {len(fichas)} fichas · {len(suites())} suites declaradas.")
        print("Este control no ejecuta las pruebas ni certifica la calidad de las evidencias.")
        return
    if args.lista:
        for f in fichas.values():
            estado = "cerrada" if f.cerrada else " ".join(bloqueos(f, fichas)) or "disponible"
            print(f"{f.clave} · {f.canal} · {f.titulo} · {estado}")
        return
    f = fichas.get(args.tarea) if args.tarea else siguiente(fichas, args.canal)
    if args.tarea and not f:
        parser.error("ID desconocido. Consulta --lista.")
    if not f:
        print(f"No hay fichas disponibles en {args.canal}. Revisa --lista y los demás canales.")
        return
    falta = bloqueos(f, fichas)
    estado = "CERRADA" if f.cerrada else "ESPERA " + ", ".join(falta) if falta else "SIGUIENTE"
    print(f"\n{estado} · {f.clave} · {f.titulo} · {f.canal}\n\n{f.texto}")
    if not f.cerrada and not falta:
        print("\nLeer AGENTS.md y plan/CALIDAD.md. Ejecutar solo esta ficha.")
        if f.clave == "R01":
            print("Reproducción en plan/CASO-R01.md")
        for s in f.pruebas:
            print(f"python3 pruebas/{s}.py")
        print("Antes de cerrar, sellar si corresponde y ejecutar el conjunto completo.")
        print("python3 pruebas/correr-todo.py\npython3 herramientas/relevo.py --verificar")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as error:
        sys.exit(f"Revisar el tablero y plan/FICHAS.md. {error}")
