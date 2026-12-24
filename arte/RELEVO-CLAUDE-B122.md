# 18Z · Encargo para Claude · B122

Simón pide continuar desde este corte sin perder el trabajo de ilustración. Repositorio valdivix-coder/18Z, rama arte/maestro. Guarda primero cualquier cambio local ajeno. Lee AGENTS.md, plan/TRASPASO.md, plan/CALIDAD.md y los encargos de arte. No fusiones ni publiques en main. Coordina por separado la estabilidad. No cambies tiempos de ataque, daño, alcance, progreso ni guardados para ajustar el arte. No relajes pruebas.

## Qué conservar

- B121 (50eecc5) ya tiene ocho jugables, Falsate y su rayo, retrato de Pedrito, BCD, quiosco, nota obligatoria, dos jefes del Metro, freno y cierre. Nunca reinicies desde el main antiguo. El identificador de Falsate es falzate.
- B122 añade [ocho capturas en el juego](entregas/nota/capturas.webp). En arte/entregas/nota están las dos hojas PNG originales de 1586 × 992. Cuadrantes de 793 × 496 en orden de lectura. Hoja 1 corresponde a pedrito, lamon, eltono, tatan. Hoja 2 a lamami, elboris, tiaevelyn, falzate. Exportaciones WebP transparentes individuales en assets/vispera/nota-<id>.webp, calidad 91. Cargar solo la del personaje. No usar el antiguo pulgar SVG duplicado. La nota ilustrada y la escritura se mueven juntas. En game/historia.js se mantiene el texto accesible y un fondo por si la imagen falta. historia.css respeta movimiento reducido.
- En demo.js, PASOS regula apoyo, compresión al pisar, avance de hombros y balance individual. Se conservan el ciclo de diez posiciones y las seis poses fuente. La fase continua alimenta armado. El equipo y ambas manos comparten las transformaciones. Los contactos se resuelven en game/cuerpos.js. No regenerar las hojas de personajes para modificar el ritmo.
- Para inspeccionar sin vencer a Paco, abrir /?niveles=1 en localhost o en la vista de rama. Elegir Alameda y personaje, saltar el reportaje, pausar, VER NOTA. Volver a pausa sin obtener el objetivo. Este botón solo existe en el laboratorio. En campaña verificar también la caída de Paco, lectura, decisión y escalera. Las capturas originales se hicieron en Chromium móvil con la página de la nota abierta mediante el arnés.

## Orden de trabajo

1. Verificar git status -sb, git log -3 --oneline, git fetch origin main arte/maestro y python3 herramientas/relevo.py. Revisar el diff desde 50eecc5. La cifra oficial previa es 49/57. El pulido no cierra C08 ni certifica dispositivos.
2. Primero validar este corte. Usar Python con Playwright y Chromium. En el entorno original ejecutar desde la raíz
   ```sh
   export Z18_CHROME=/usr/bin/chromium
   python3 pruebas/test-marcha.py
   python3 pruebas/test-equipo.py
   python3 pruebas/test-historia.py
   python3 pruebas/correr-todo.py
   python3 herramientas/relevo.py --verificar
   git diff --check
   ```
3. Punto sensible de arte. Tatán con terremoto en ambas orientaciones. El desplazamiento máximo entre muestras del codo debe ser menor que 10 px. Se observaron 10,52 y 11,72 en iteraciones anteriores. Revisar GRILLA completa, agarre a menos de 1,6 px, hombros y manguera. La oscilación vertical de la lanza se redujo a 0,35. Si falla, medir los puntos E y H del arnés y corregir la transición de la postura, nunca el umbral. Revisar que la mano no cambie de lado y que no se despegue la parrilla. En teléfono comprobar 640×360 y 844×390, ambas manos, legibilidad de la nota y control de movimiento reducido.
4. Después, solo por encargo de Simón, abordar la estabilidad en otra rama desde este corte. Revisar plan/CABINA.md para C08, reanudación al cerrar, controles táctiles interrumpidos, retorno de segundo plano y reloj de audio en Fonda. La próxima prioridad visual es el contacto de pies y los accesorios de Falsate, que aún usa el cuerpo articulado sin atlas adicional de piezas. Luego Ramadas y Gran Fonda.
5. B122 ya está sellada. Para retoques del mismo corte usar python3 herramientas/sellar.py --solo. Para otra versión usar sellar.py una vez. Repetir pruebas tras cambios. El informe PDF anterior describe B121. Mantener evidencia de fallos y capturas. Entregar a Simón el hash, resultados y enlace comprobado de la rama. No confundir con producción.

## Estado al guardar
Pasaron marcha (101), equipo (290, incluido Tatán tras el ajuste) e historia (76, incluida la vista previa) en Chromium local. Marcha se midió antes del último ajuste de la lanza. Falta correr las 40 suites completas con B122 y validar en teléfonos físicos. No dar por terminada la revisión global. Sello d5f44d62751f.
