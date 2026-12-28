Trabaja en valdivix-coder/18Z. Codex dejó el encargo 7 en la rama arte/encargo-5. Trae las referencias de GitHub y lee primero el traspaso desde la raíz, incluso si estás en otra rama.

    git fetch origin
    git show origin/arte/encargo-5:arte/entregas/TRASPASO-CLAUDE-7.md

Lee CLAUDE.md y AGENTS.md. El último commit con dibujos de este corte es c8e5f40. Usa el inventario, las huellas y la planilla en arte/entregas/relevo-7/. Parte del motor vigente de arte/maestro en una rama de integración independiente, conserva avances ajenos y revisa qué ya se integró. Son 152 de 163 piezas verificadas, con cuatro referencias internas y dos montajes condicionales. Hay además tres auxiliares fuera de cuenta.

Implementa el arte disponible por lotes según el traspaso. Empieza con 117 y 118, Tarot de Pedrito. Luego Tatán con los estallidos de 4C y Lanitas. No dupliques efectos ni cambies daño, tiempos, controles o guardados. No dibujes las once piezas pendientes. Comprueba cada lote con capturas antes y después, registra pruebas y pendientes y conserva una ruta de reversión. Distingue versión local, sitio de pruebas y producción. Prepara una entrega revisable y espera mi autorización antes de publicar o fusionar en main.
