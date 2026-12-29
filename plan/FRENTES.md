# 18Z · Plan de avance por frentes

**Desde el 29 de diciembre de 2026.** Simón: «no avances con nada que tenga que ver con las etapas que están cerradas. Eso déjamelo pendiente. Avanza con todo lo que tenga que ver con intro, con reportajes, video, interferencias, personajes, los poderes, las animaciones, fluidez». **Este orden manda sobre las fases 6 y 7 de [INTEGRACION-7.md](INTEGRACION-7.md).**

Los números salen de [frentes.json](frentes.json) y el gráfico, de `python3 herramientas/frentes.py salida.png`.

## Los cuatro frentes

### 1 · Personajes y poderes
El material de Códex ya está completo: 53 piezas. Es donde más crece el juego, y por eso va primero.

| Tarea | Listo cuando |
|---|---|
| 1.1 La Soa Jané ✓ B159 | Pelea, camina, usa las seis armas, lanza su Guaguazo y comenta las veinte páginas con su cara y su voz |
| 1.2 El Papito ✓ B160 | Lo mismo, con Pañal sucio. Esquiva silbando |
| 1.3 La Abuela | Lo mismo, con Plumita. Su esquiva es la corrida con los brazos hacia atrás |
| 1.4 La Fiera | Lo mismo, con la gallina, que además la espera a su lado |

La receta está en [LUCHADORES.md](LUCHADORES.md): con ella, cada uno sale más rápido que el anterior.

### 2 · Intro y selección

| Tarea | Listo cuando |
|---|---|
| 2.1 Intro en cuatro planos ✓ B154 | Se mueve por capas, a 60 cuadros |
| 2.2 Portada ✓ B154 | Entra entera en teléfono, tableta y computador |
| 2.3 Selección que crece sola ✓ B159 | Nueve fichas hoy y doce después, sin tocar el diseño, y se tocan con el pulgar en el teléfono más chico |
| 2.4 El Boris de espaldas en la intro | Códex entrega `intro/4-frente.png` ([pedido](../arte/PEDIDO-EL-BORIS.md)). **Falta recibirlo** |
| 2.5 Selección de fierro y asfalto, en tres filas de cuatro | Códex entrega las siete piezas del [encargo nº 8](../arte/ENCARGO-8.md) y se integran. **Propuesta lista; falta que Simón la apruebe** |

### 3 · Reportajes, video e interferencias

| Tarea | Listo cuando |
|---|---|
| 3.1 Noticieros de la mañana a la noche ✓ B155 | Cada hora con su lámina |
| 3.2 Cambio de canal ✓ B155 | Nieve, bandas y apagón, sin alargar los 0,42 s |
| 3.3 Semanario Paranormal ✓ B155 | Miniatura, dos conductores y chat |
| 3.4 Diarios del quiosco ✓ B155 | Ocho portadas ilustradas |
| 3.5 Repaso en movimiento | Todo reportaje tiene algo vivo y un sonido propio, y nada se queda quieto más de dos segundos |
| 3.6 Los cuatro gestos de El Boris | Es el único que comenta con una sola cara. **Falta que Simón autorice pedirlos** |

### 4 · Animación y fluidez

| Tarea | Listo cuando |
|---|---|
| 4.1 Zombies con seis poses y golpes en seis cuadros ✓ B157 | |
| 4.2 Jefes con cuerpo propio ✓ B158 | |
| 4.3 Tirones | Ninguna escena abierta pasa de 20 ms en el 95 % de los cuadros del equipo de pruebas; lo que pase, se arregla |
| 4.4 Repaso del elenco | Esquiva, agarre, caída y levantada sin saltos entre un dibujo y otro, en los doce |
| 4.5 Teléfono real | Simón aprieta «Medir este teléfono» en el suyo: tres minutos |

## En qué orden

1. **1.1 La Soa Jané** (hecha) · deja la receta y la selección de doce.
2. **1.2 El Papito, 1.3 La Abuela, 1.4 La Fiera**, uno por entrega.
3. **4.3 y 4.4**, con el elenco completo: así se mide y se corrige una sola vez.
4. **3.5**, el repaso de los reportajes.
5. 2.4, 2.5 y 3.6 entran apenas lleguen sus dibujos.

## Pendiente, por decisión de Simón

Las Ramadas, la Gran Fonda y el final. Sus catorce piezas de arte esperan en `arte/entregas/`. No se tocan hasta que él avise.
