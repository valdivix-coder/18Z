#!/usr/bin/env python3
"""
EL CORREDOR.

  cd pruebas && python3 correr-todo.py           corre todo
  cd pruebas && python3 correr-todo.py rotulos   corre solo las que calcen

Decide por el CODIGO DE SALIDA de cada suite y por nada mas. Y si una
suite declarada NO ESTA en el disco, esto FALLA en vez de saltarsela:
saltar una suite que falta deja a la regresion diciendo "todo en verde"
con una suite entera de menos, que es la mentira mas cara que puede
decir un arnes.
"""
import os, subprocess, sys, time

AQUI = os.path.dirname(os.path.abspath(__file__))

# El orden es deliberado: primero lo que no necesita navegador (falla en
# un segundo), despues lo lento.
SUITES = [
    "chk-arnes.py",         # el arnes se mira a si mismo, y va primero
    "chk-relevo.py",        # las tareas pendientes tienen ficha y una ruta de ejecución
    "chk-textos.py",        # B148: la palabra es «zombie», en todo lo que se lee
    "chk-arte.py",          # integridad de los dibujos, sin navegador
    "chk-hoja.py",          # el revisor de las hojas de pelea que entrega el canal de arte
    "chk-icono.py",         # el icono, el manifiesto y la instalacion
    "chk-matriz.py",        # la matriz de estabilidad I, N, V y S sigue escrita y la validacion fisica no se simula
    "test-reparto.py",      # la lista unica calza con los archivos
    "test-portada.py",      # composicion de la pantalla de inicio
    "test-seleccion.py",    # grilla, panel y escala compartida
    "test-saludos.py",      # B179: las hojas de paso: una figura por cuadro, suelas quietas, 60 a 8 cuadros por segundo
    "test-rotulos.py",      # ningun nombre rompe su placa
    "test-transiciones.py", # el corte, la cortina y la vuelta
    "test-pulgar.py",       # R11: ancla libre, umbrales y dueños por zona
    "test-gestos.py",       # ningun toque se traga en silencio
    "test-audio.py",        # el ambiente no se corta, el boton no se pega
    "test-demo.py",         # intro y combate de Pedrito
    "test-combate.py",      # golpes, especiales y controles pasivos
    "test-ruta.py",         # Alameda, cámara, controles de progreso y cierre
    "test-metro.py",        # Linea 1: el vagon y el contrato de las puertas
    "test-ramadas.py",      # etapa 3: cuatro puertas, solo el arco paga, practica aislada
    "test-fonda.py",        # etapa 4: la Gran Fonda, el receptor de la carga y la parada explicita
    "test-jefe.py",         # E04: el Emperador y su relevo al 50 %
    "test-lucia.py",        # E05: La Vieja Lucia, el segundo duelo
    "test-final.py",        # E06: la victoria, el final alternativo y sus registros
    "test-marcha.py",       # caminar: seis cuadros por zancada, sin pasar por la guardia
    "test-poderes.py",      # C01 en adelante: el poder de cada luchador nuevo
    "test-cortes.py",       # el gesto «atras», la pagina que muere y la memoria que se devuelve
    "test-medicion.py",     # A02, reloj, respuesta y daño sin telemetría
    "test-fisica.py",       # el mundo es el mismo a 30, 60 y 120 Hz
    "test-estable.py",      # el juego no cambia de tamano solo
    "test-pantalla.py",     # ningun gesto amplia la pagina, y cada defensa alcanza sola
    "test-mandos.py",       # un simbolo por mando y ni una letra, que se vea el escenario, y el toque al mas cercano
    "test-teclado.py",      # B139: flechas, A S D y la espaciadora
    "test-memoria.py",      # el golpe de memoria que cerraba el juego en el telefono, y WebKit si esta
    "test-guardia.py",      # la pose de combate parece un cuerpo, no un pendulo
    "test-sw.py",           # una version entera o ninguna
    "test-actualiza.py",    # B147: la version nueva llega aunque quede una pestaña vieja, en WebKit
    "test-inicio.py",       # primera partida y reingreso táctil
    "test-clasificador.py", # R12: el esquema de gestos, un contacto una intencion
    "test-energia.py",      # B133: los vencidos caen y se van, y los jefes sueltan comida
    "test-sonidos.py",      # B137: cada cosa suena a lo que es: masticar, vidrio, chapa, madera
    "test-casa.py",         # B138: la firma de Neuralia, un toque, la intro a 60 cuadros y el golpe del logo
    "test-intro.py",        # B169: la intro 09 en una sola película: nadie le toca la velocidad, y lo que pasa si algo no llega
    "test-etapas.py",       # B138: las etapas 3 y 4 cerradas mientras se desarrollan, sin perder lo guardado
    "test-entradas.py",     # B141: por donde llegan los zombis, la Alameda mas dura y caotica, y El Toño con el rayo
    "test-estatua.py",      # B142: la estatua viviente, los zombis que la miran, y la calle larga con lugares reales
    "test-laminas.py",      # B143: la primera entrega del ilustrador: alcantarilla, Guitarrazo, interferencia, noticieros y la pista del V-17
    "test-nuevos.py",       # B146: los cuatro poderes que vienen, con cuerpo prestado y solo en PRUEBAS
    "test-medidor.py",      # B146: medir el telefono con un boton
    "test-suelo.py",        # B147: nada pegado a la pantalla, el piso va con la cámara en todas las etapas
    "test-poses.py",        # B153: las poses del ilustrador para cinco poderes, sin cambiar la pelea
    "test-patrio.py",       # B154: la bandera como es, lo chileno en su lugar, y la seleccion bajo el foco
    "test-voces.py",        # B155: quien comenta, con que cara y con que voz; el cambio de canal y la vitrina
    "test-calle.py",        # B157: la Alameda del ilustrador: fachadas, lo botado, quien se levanta, los golpes y los vecinos
    "test-jefes.py",        # B158: los cuerpos propios de Paco, El Emperador, La Vieja Lucía y su gente, y los tres cierres
    "test-luchadores.py",   # B159: los luchadores nuevos, enteros: cuerpo, armas, poder, voz, selección y partida
    "test-lanzados.py",     # B144 y B145: madejas de La Tía Evelyn, el árbol de El Boris y billetes de Tatán: el dibujo dice la verdad y no estorba
    "test-cercos.py",       # B145: formato beat em up: nadie llega al final de una etapa solo caminando
    "test-ritmo.py",        # B145: la percusión sigue a la pelea, cada lugar suena distinto, y el fuego nuevo
    "test-horda.py",        # B137: la horda que no ataca hasta que la tocan, la maquina de bebidas y el choque del tren
    "test-casco.py",        # F02: el casco de minero en los ocho personajes, sus reglas y lo que se guarda
    "test-aliados.py",      # F03 y F04: el que baila en la Alameda y los chinchineros en las Ramadas
    "test-equipo.py",       # D06: las tres armas y las de la calle en los siete cuerpos
    "test-zombis.py",       # R18: que zombi sale en cada lugar, y la herramienta que mete los dibujos
    "test-historia.py",     # la vispera: noticieros, televisor, portadas, papel, decision y cierre
    "test-decorado.py",     # R14: cajas, bolsas y televisores de BCD
    "test-armas.py",        # R15: bate, letrero y semaforo portatiles
    "test-blindado.py",     # N4: Paco Zombie, el jefe de la Alameda (antes R16)
    "test-continuidad.py",  # R17: la Alameda entera, tres heroes, dos esquemas, postal y señal
    "test-publico.py",      # B134: los nueve andenes pintados y la gente que huye, que es solo fondo
    "test-cabina.py",       # C08: retomar en el jefe, dos pulgares y avisos con salida
    "test-auditoria.py",    # la auditoria del 24 dic: lo que estaba roto, el robot al azar y la politica de seguridad
    "test-estabilidad.py",  # R10: 100 secuencias, 30 navegaciones y 20 interrupciones por mano
]

def main():
    filtro = sys.argv[1] if len(sys.argv) > 1 else ""
    elegidas = [s for s in SUITES if filtro in s] if filtro else list(SUITES)
    if filtro and not elegidas:
        print(f"Ninguna suite calza con «{filtro}». Hay: " +
              ", ".join(s[:-3] for s in SUITES))
        sys.exit(2)

    faltan = [s for s in elegidas if not os.path.exists(os.path.join(AQUI, s))]
    if faltan:
        print("FALTAN SUITES EN EL DISCO — no se corre nada:")
        for s in faltan:
            print(f"   ✗ {s}")
        print("\nEsto no se salta. Una suite que desaparece tiene que doler.")
        sys.exit(1)

    print(f"Zombies en el 18 — {len(elegidas)} suites\n" + "─" * 52)
    malas, total, t0 = [], 0, time.time()
    for s in elegidas:
        t = time.time()
        r = subprocess.run([sys.executable, s], cwd=AQUI,
                           capture_output=True, text=True)
        salida = (r.stdout or "") + (r.stderr or "")
        n = 0
        for linea in salida.splitlines():
            if linea.startswith("[OK]") and ":" in linea:
                try: n = int(linea.rsplit(":", 1)[1].strip().split()[0])
                except Exception: pass
        total += n
        seg = time.time() - t
        if r.returncode == 0:
            print(f"  ✓ {s[:-3]:<20} {n:>4} comprobaciones   {seg:5.1f}s")
        else:
            malas.append(s)
            print(f"  ✗ {s[:-3]:<20} FALLA                  {seg:5.1f}s")
            for linea in salida.splitlines():
                if linea.strip().startswith(("✗", "Traceback", "  File", "Error")) or "FALLA]" in linea:
                    print(f"      {linea.rstrip()}")
    print("─" * 52)
    if malas:
        print(f"HAY FALLAS en {len(malas)}: " + ", ".join(m[:-3] for m in malas))
        sys.exit(1)
    print(f"TODO EN VERDE — {total} comprobaciones en {time.time()-t0:.0f}s")
    sys.exit(0)

main()
