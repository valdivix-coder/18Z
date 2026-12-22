# El Toño · Piloto de retrato

Simón aprobó el retrato antes de crear las hojas.

- Funcionó separar las referencias por función. La foto de tres cuartos fija la cara, La Mami fija el acabado y el retrato anterior de El Toño aporta la guardia y la corbata.
- La cabeza ocupa cerca de un quinto de la figura. Conservar la frente amplia, el peinado bajo con raya lateral, las sienes blancas, los ojos azules bajo los párpados y la curva asimétrica de la sonrisa. Evitar la mandíbula cuadrada y el mechón alto de la versión anterior.
- El tono del pelo aprobado es deliberadamente más cálido arriba que en la foto de diciembre.
- El generador dejó 1347 px de alto de figura. Se escaló el lienzo proporcionalmente a 944 × 1416 y se centró sobre 1024 × 1536 con magenta puro. Se normalizó el fondo sin recortar los zapatos. La figura final mide 1243 px de alto y forma una sola pieza.
- Se comprobaron los puños y zapatos al doble de tamaño y la silueta en una vista de 200 × 300. La prueba de medidas es `python3 herramientas/hoja.py retrato arte/entregas/eltono/retrato.png`.

## Hojas de pelea y marcha

- Para la pelea funcionó dar al generador el retrato aprobado, la guía de poses y la hoja de Pedrito, en ese orden. Se centró la palma abierta dentro de su celda. Las seis figuras miden entre 461 y 469 px. Se compararon con Pedrito a 177 px sobre fondo claro y oscuro.
- Para caminar se partió de la hoja de pelea y la guía de marcha. El primer intento alternó los brazos y repitió el muslo delantero. Se corrigió el solapamiento en los cuadros 4 y 5. En ellos la pierna cercana, iluminada, pasa por delante de la otra y queda extendida hacia atrás. Conviene revisar este detalle aunque el validador diga que cumple.
- En ambas hojas el límite inferior de las figuras queda en 487 y 999. En marcha, el centro del pelo en los primeros 50 px de la silueta queda en x = 256 en cada celda. Las alturas de contacto, apoyo y cruce son 462, 459 y 467 px en ambos pasos. Se revisaron los seis cuadros del GIF que genera el conversor. Queda comprobar la velocidad de desplazamiento al integrar en el juego.
