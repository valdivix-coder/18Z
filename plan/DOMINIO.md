# 18Z · ¿Dentro de neuralia.cl?

Evaluación del 24 de diciembre de 2026, pedida por Simón. Solo se consultó: no se cambió ningún dominio.

**Recomendación: `18z.neuralia.cl`, y que `neuralia.cl/18z` redirija ahí.** Se comparte la dirección corta y el juego queda en su propia casa.

| | Subdominio `18z.neuralia.cl` | Subpágina `neuralia.cl/18z` |
|---|---|---|
| Cambios en el juego | Uno: la dirección impresa en la postal | Rutas de instalación, portada y zona de pruebas |
| Partidas y app instalada | Separadas de todo lo demás | Comparten navegador con el resto de neuralia.cl |
| Si algún día vive ahí la app de rutinas | Sin contacto | Su service worker borra las cachés ajenas y responde con la app de rutinas cuando la red tarda. Además, sesiones con datos de salud quedarían en el mismo origen que un juego |
| Puesta en marcha | Agregar el dominio al proyecto `18-z` | Reglas de paso en `neuralia-web`: el tráfico cruza dos proyectos |

**Lo comprobado.** `neuralia.cl` ya está en el equipo de Vercel de Simón, con sus servidores de nombres, y muestra «Sitio en construcción» desde el proyecto `neuralia-web`. El sello del juego ya dice NEURALIA, así que la marca calza.

**Antes de decidir.** El juego es sátira política con zombis y Neuralia también ofrece salud: es una decisión de imagen, no técnica. Las partidas guardadas y las instalaciones no viajan de una dirección a otra, así que conviene hacerlo antes de difundir. `18-z.vercel.app` debe seguir viva para quien ya la tiene.

**Pasos si se aprueba.** Agregar `18z.neuralia.cl` al proyecto `18-z`; comprobar certificado, instalación y postal; agregar la redirección `/18z` en `neuralia-web`; cambiar la dirección en `identidad.js`, `avance.py` e `informe.py`.
