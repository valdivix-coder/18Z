# 18Z · Instrucciones para continuar

La petición del usuario define el alcance. Si pide una auditoría, un plan o un informe, no avances la campaña. Si pide continuar, sigue este procedimiento desde la raíz del repositorio.

## Antes de editar

1. Ejecuta `git status -sb`, `git log -1 --oneline` y, con acceso al remoto, `git fetch origin main`. Compara con `git rev-list --left-right --count HEAD...origin/main`. Con árbol limpio en main y solo por detrás, usa `git merge --ff-only origin/main`. Conserva trabajo ajeno. Si no hay red, informa qué revisión local verificaste.
2. Ejecuta `python3 herramientas/relevo.py`. Imprime la primera ficha disponible y sus pruebas. Lee esa ficha y [el procedimiento de calidad](plan/CALIDAD.md). Consulta [el plan](PLAN-18Z.md) para las reglas compartidas. Evita cargar el archivo histórico completo.
3. Trabaja en una sola ficha por ciclo. Si el usuario encarga varias, valida cada una antes de empezar la siguiente. Para una ficha concreta usa `python3 herramientas/relevo.py --tarea R06`. Si necesitas dispositivos o material gráfico, avanza la primera ficha de código independiente y deja constancia de lo pendiente.
4. Lee el apartado de la ficha en [estabilidad](plan/ESTABILIDAD.md), [controles](plan/GESTOS.md) o [historia](plan/HISTORIA.md) según corresponda. En B78 la primera prioridad es R06. El relevo determinará la próxima al cerrarla. No declares resuelto un fallo físico por una prueba de emulador.
5. Reproduce el fallo o escribe el caso de aceptación antes del cambio. Ejecuta la prueba y guarda el resultado de partida. Cambia únicamente lo necesario. Conserva los identificadores, los guardados válidos y las entradas anteriores. Sin altas de cuentas, publicidad ni servicios nuevos para resolver tareas de juego.

## Antes de cerrar

- Repite la prueba enfocada. Comprueba un caso negativo y una vuelta de pausa o recarga. En un cambio visual, inspecciona capturas en ambas manos. Un archivo existente o una captura por sí solos no demuestran jugabilidad.
- Si cambió el juego o su arte, sigue la sección de sellado de [CALIDAD](plan/CALIDAD.md). Después ejecuta `python3 pruebas/correr-todo.py` sin filtro. No bajes umbrales, borres comprobaciones ni habilites atajos de prueba en producción.
- Solo al cumplir las condiciones registra la evidencia y actualiza el tablero según el plan. Ejecuta `python3 herramientas/relevo.py --verificar` y `git diff --check`. Una ficha incompleta sigue abierta.
- Entrega en español el cambio verificable, cómo probarlo, resultados y limitaciones, avance con denominador y siguiente ficha. Distingue local, main y producción. Publica solo dentro de la autorización del usuario.

## Qué fuente manda

Para retomar el trabajo, empieza por [el traspaso](plan/TRASPASO.md): qué se hizo, qué trampas se midieron y qué sigue pendiente.

El código y las pruebas describen lo existente. `herramientas/avance.py` contiene el conteo. `plan/FICHAS.md` define lo pendiente y sus dependencias. `GUIA-04-4.md` fija el estilo donde no contradice la petición actual. Los informes numerados y `plan/historico/` son antecedentes. Si el comportamiento contradice una ficha, registra el caso que falla y respeta su resultado esperado.

## Cierre de cada entrega (instrucción permanente de Simón)

1. Actualizar `plan/entrega.json` y generar el informe de UNA página: `python3 herramientas/informe.py <salida>.pdf`. Mirarlo antes de entregarlo y adjuntarlo al final de la respuesta.
2. Dejar siempre el enlace para probar: https://18-z.vercel.app
3. Si la fase cerró bien (regresión en verde, `relevo.py --verificar` coherente y mutaciones que caen), publicarla en `main` y avanzar a la siguiente sin preguntar.
4. Mirar una captura de todo lo que se dibuje. Las pruebas numéricas no ven un dibujo malo.
