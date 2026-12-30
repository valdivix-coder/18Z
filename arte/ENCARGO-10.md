# 18Z · Encargo nº 10 · El rostro de La Fiera

Para el modelo ilustrador de **Zombies en el 18**. Encargo de Simón, 30 de diciembre de 2026.

**La Fiera caricaturiza a Pamela Díaz, animadora chilena. Hoy no se le parece.** Hay que rehacer su rostro y ponerlo en todos los lugares donde aparece. El cuerpo, la ropa, las poses y la gallina están aprobados y **no cambian**.

Su nombre real es solo para buscar fotos: **no se escribe en ningún dibujo.** En el juego se llama La Fiera.

![Dónde aparece](referencias/encargo-10/donde.webp)

## Qué le pasa hoy

Es lo que se ve comparando el dibujo con tu propia ficha (`arte/entregas/fiera/referencias.md`) y con el resto del elenco. **Las fotos mandan:** si algo de aquí no calza con ellas, corrígelo.

| Lo que dice tu ficha | Lo que se ve |
|---|---|
| Mirada abierta, ojos oscuros **redondeados**, párpado visible | Ojos rasgados y entrecerrados en `cara` y `retrato`. Solo se abren en el gesto de susto |
| Mentón **corto y redondo** | Mentón largo y mandíbula muy marcada |
| Sonrisa **de lado**, con el pliegue de la mejilla | Boca pareja y neutra |
| | Cara de modelo de catálogo: sirve para cualquiera de pelo negro. **Falta lo que la hace ella** |
| | Frente, tres cuartos y perfil parecen personas distintas |
| | En la grilla es la cabeza más chica de las doce, de frente y seria. Los demás están de tres cuartos y con carácter |

## Cómo llegar al parecido

1. **Junta fotos primero.** De frente, de tres cuartos y de perfil, seria y riéndose, de 2025 y 2026. Las notas de prensa de tu ficha sirven. Anota cuáles usaste en `referencias.md`, con enlace. **No subas las fotos** al repositorio.
2. **Mide antes de dibujar.** Ancho de la cara contra el largo. Separación, forma e inclinación de los ojos. Grosor y curva de las cejas. Largo y punta de la nariz. Ancho de la boca y grosor de los labios. Pómulos y mentón. Dónde nace el pelo.
3. **Elige los tres rasgos que más la distinguen y exagéralos un poco,** como en los otros once. Es caricatura: un retrato correcto pero sin exagerar vuelve a quedar genérico.
4. **Su actitud es parte del parecido:** directa, chispeante, de respuesta rápida. Que parezca a punto de decir algo.
5. **Dibújala de cero en el estilo del juego.** No calques ni pegues ninguna foto.

**Con respeto.** Es una mujer adulta y se ve como tal: ni envejecida para la burla, ni rejuvenecida, ni más sexualizada que ahora. La gracia está en su carácter y en la gallina.

**El pelo.** Negro azabache. En 2026 se la vio con melena corta en Viña y después otra vez larga. En la muestra propón las dos y Simón elige. Que no se confunda con La Mon: ella tiene chasquilla y flor.

## Qué se entrega

Todo en `arte/entregas/fiera-2/`, para no pisar lo que ya está en el juego. PNG sRGB, con las mismas medidas, celdas y márgenes de `arte/entregas/fiera/`.

### Fase 1 · La muestra: va sola y Simón la aprueba

| Archivo | Mide | Qué es |
|---|---|---|
| `muestra` | 2400 × 1600, lleno | 3 × 2 cuadros de 800. **Arriba,** la misma cara de frente, de tres cuartos y de perfil. **Abajo,** tres cuartos riéndose, tres cuartos con la otra melena, y su busto en la grilla, al lado de `f-lamami` y `f-lamon`, a tamaño real |

### Fase 2 · Las 29 cabezas

| Archivo | Cabezas | Mide |
|---|---|---|
| `cara` | 1 | 1316 × 800 |
| `retrato` | 1 | 1024 × 1536 |
| `gestos` | 4 | 2048 × 512, fondo lleno |
| `hoja` | 6 | 1536 × 1024 |
| `caminar` | 6 | 1536 × 1024 |
| `torsos` | 3 | 3072 × 1024 |
| `poder` | 8 | 3072 × 1280 |

- **Solo cambian la cabeza, el pelo y lo que el pelo tapa.** Pies, manos, cinturón, hombros y gallina quedan en el mismo píxel: con eso están medidos los golpes y las seis armas.
- **La cabeza mantiene su tamaño y su lugar** en los cuerpos. La coronilla y el mentón no se mueven más de 6 px.
- **En `cara`, más grande y de tres cuartos:** desde la coronilla hasta el mentón, unos 450 px de los 800, como los demás (hoy mide 330).
- **La luz viene de arriba a la izquierda** y la línea tiene el mismo grosor que en el resto del elenco.
- `brazos`, `agarres`, `bateo-piernas`, `objeto`, `poder-efecto`, `nota` y `gallina` no llevan cara: **no los toques.**

**Su franja de poder** (la que seguía en tu lista) se dibuja después, ya con la cara aprobada.

## Listo cuando

- **Tres personas que conocen la tele chilena dicen quién es** al ver solo la cara, sin nombre, en menos de tres segundos. Simón hace la prueba con la muestra.
- Se reconoce en la grilla del teléfono, donde la cara mide unos 60 px.
- Las 29 cabezas son la misma persona.
- Al poner cada hoja nueva sobre la anterior, solo cambia la cabeza.
- `python3 herramientas/encargo.py 10 revisar` no marca nada por corregir.

## Para quien lo integre

Copiar los siete archivos sobre `arte/entregas/fiera/`, correr `python3 arte/maquetas/encargo7/integra.py luchador fiera` y mirar el casco (`CASCO` en `demo.js`), que se apoya en la coronilla. Subir el número de los nombres de `assets/`. Pruebas: `test-luchadores`, `test-equipo`, `test-casco`, `test-marcha` y `test-poses`. La lámina se rehace con `python3 arte/maquetas/fiera-donde.py`.

## Mensaje para copiar

```text
Hola. Este es el encargo nº 10 de «Zombies en el 18»: el rostro de La Fiera.

La Fiera caricaturiza a Pamela Díaz, animadora chilena, y hoy no se le
parece. Necesito que rehagas su cara y la pongas en todos los lugares
donde aparece. El cuerpo, la ropa, las poses y la gallina quedan igual.

1. Sigue en tu rama arte/encargo-5 y trae lo último:
   git fetch origin && git merge origin/arte/maestro
2. Lee arte/ENCARGO-10.md y mira su lámina con las 29 cabezas.
3. Busca fotos de prensa de 2025 y 2026, de frente, de tres cuartos y de
   perfil. Mide sus rasgos antes de dibujar. No subas las fotos ni las calques.
4. Entrega PRIMERO una sola imagen: arte/entregas/fiera-2/muestra.png,
   de 2400 x 1600. Muéstramela y espera mi visto bueno.
   Después haces las otras siete.

LO QUE MÁS ME IMPORTA:
· Que cualquiera que vea tele en Chile diga quién es al tiro, solo por la cara.
· Que sea caricatura, como los otros once: elige sus tres rasgos más propios
  y exagéralos un poco. Hoy parece una modelo cualquiera de pelo negro.
· Que sea la misma persona de frente, de tres cuartos y de perfil.
· Que tenga su actitud: directa, chispeante, a punto de contestar.
· Con respeto: ni burla con su edad ni más sexualizada que ahora.
· No escribas su nombre real en ningún dibujo.

No muevas pies, manos ni cinturón: con eso están medidos los golpes.
No cambies código y no subas nada a main.
```
