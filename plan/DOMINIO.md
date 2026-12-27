# 18Z · ¿Dentro de neuralia.cl?

**Decidido por Simón y hecho el 27 de diciembre de 2026: `www.neuralia.cl/18z` redirige al juego**, igual que `/pulso` con la agenda.

- Es una regla de ruta del proyecto `neuralia-web` en Vercel («18Z»: `^/18[zZ]/?$` → `https://18-z.vercel.app/`, 307). **No está en ningún repositorio:** se cambia en Vercel, en las reglas de ese proyecto. No depende de volver a publicar el sitio ni el juego.
- Sirve con y sin «www», con minúscula o mayúscula y con barra final. La opción «sin distinguir mayúsculas» de Vercel no funcionó en la prueba; por eso la expresión acepta las dos.
- **El juego sigue viviendo en `18-z.vercel.app`:** al entrar, esa es la dirección que muestra el navegador, y ahí quedan las partidas y la app instalada. No cambió nada para quien ya juega.
- Va con 307 (temporal) para que ningún teléfono la guarde para siempre: si el juego se muda, basta cambiar la regla.

Lo que sigue es la evaluación del 24 de diciembre, por si algún día se quiere que el juego viva dentro de neuralia.cl.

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
