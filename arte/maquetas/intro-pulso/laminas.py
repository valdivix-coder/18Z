#!/usr/bin/env python3
"""Las láminas para decidir (sección 4 y 5 del encargo de Codex).  `laminas.py <carpeta> <cuadros nuevos>` escribe:
  rostros.jpg  la presentación anterior y la nueva, como se ven en un teléfono;      ciega.jpg  doce recortes de 60 px, sin nombres y desordenados (la clave, en clave-ciega.txt)
  fiera.jpg    La Fiera: el retrato de hoy, el de la muestra y el nuevo, del mismo porte y con la misma luz;      volantin.mp4, brazo.mp4  antes y ahora, a velocidad normal y a un tercio.
`<cuadros nuevos>`: una carpeta con los cuadros de la intro (`exporta.py cuadros`), nombrados desde 0001."""
import os, random, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont
RAIZ = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + "/../../.."); Z = RAIZ + "/arte/entregas/intro-agua/"; L = lambda n: ImageFont.truetype(RAIZ + "/assets/dmsans-500.ttf", n); T = lambda n: ImageFont.truetype(RAIZ + "/assets/bungee.ttf", n)
FONDO, VERDE, BLANCO, GRIS = "#120a22", "#B5F644", "#FFF6DC", "#B9AFC9"
QUIENES = ["El Boris", "El Papito", "El Toño", "Falsate", "La Abuela", "La Fiera", "La Mami", "La Mon", "La Soa Jané", "La Tía Evelyn", "Pedrito", "Tatán"]; GESTO = ["avisa", "atónito", "aprieta la mandíbula", "mira arriba", "se indigna", "está por hablar", "alarma", "desafía", "llama", "firme", "compasión", "susto"]
OJOS = [(170, 222), (170, 222), (168, 222), (172, 222), (168, 222), (170, 222), (168, 226), (176, 226), (168, 224), (172, 222), (160, 232), (170, 228)]
def saca(video, n, a): subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video, "-vf", f"select=eq(n\\,{n})", "-frames:v", "1", a], check=True); return Image.open(a).convert("RGB")
def rostros(S, N):
    t = tempfile.mkdtemp(); v = [saca(Z + "ritmo/intro-844.mp4", n, f"{t}/{n}.png") for n in (1440, 1590)]; q = [Image.open(f"{N}/{n + 1:04d}.jpg").convert("RGB") for n in (1600, 1750)]; w, h = 844, 356
    o = Image.new("RGB", (w * 2 + 60, h * 2 + 250), FONDO); d = ImageDraw.Draw(o); d.text((20, 14), "LOS DOCE ROSTROS", font=T(34), fill=BLANCO); d.text((20, 66), "Montaje anterior de Codex", font=L(26), fill=GRIS); d.text((w + 40, 66), "Ahora, en la intro", font=L(26), fill=VERDE)
    for k in (0, 1):
        o.paste(v[k].resize((w, h), Image.LANCZOS), (20, 108 + k * (h + 66))); o.paste(q[k].resize((w, h), Image.LANCZOS), (w + 40, 108 + k * (h + 66)))
        for c in range(6): i = k * 6 + c; x = w + 40 + (110 + 212 * c) * w / 1280; y = 108 + k * (h + 66) + h + 6; [d.text((x - 8 - d.textlength(a, font=f) / 2, y + z), a, font=f, fill=c_) for a, f, z, c_ in ((QUIENES[i], L(18), 0, BLANCO), (GESTO[i], L(14), 24, GRIS))]
    o.save(S + "/rostros.jpg", quality=92)
def ciega(S):
    F = Image.open(Z + "pulso/franjas.webp").convert("RGB"); orden = list(range(12)); random.Random(1809).shuffle(orden); C = 250; o = Image.new("RGB", (4 * C, 3 * C + 120), FONDO); d = ImageDraw.Draw(o); d.text((24, 18), "¿QUIÉN ES?", font=T(40), fill=BLANCO); d.text((24, 74), "Tres segundos por cara, sin pistas. Anota el número y a quién reconociste.", font=L(22), fill=GRIS)
    for k, i in enumerate(orden):
        x, y = OJOS[i]; r = 122; y += 16; c = F.crop((i % 6 * 340 + max(0, x - r), i // 6 * 540 + y - r - 6, i % 6 * 340 + x + r, i // 6 * 540 + y + r - 6)).resize((60, 60), Image.LANCZOS)      # 60 px de verdad; se muestra al doble para que en una pantalla grande quede del porte de un teléfono
        X, Y = k % 4 * C, 120 + k // 4 * C; o.paste(c.resize((180, 180), Image.LANCZOS), (X + 35, Y + 4)); d.text((X + 35, Y + 190), str(k + 1), font=T(30), fill=VERDE)
    o.save(S + "/ciega.jpg", quality=93); open(S + "/clave-ciega.txt", "w").write("\n".join(f"{k + 1}. {QUIENES[i]}" for k, i in enumerate(orden)) + "\n")
def fiera(S):
    from PIL import ImageChops
    # los ojos a la misma altura y a la misma distancia, y la misma luz de la escena para las tres
    p = Image.open(RAIZ + "/assets/p-fiera.webp").convert("RGBA"); b = Image.new("RGBA", p.size, "#2a0a3c"); b.alpha_composite(p); A = [(b.convert("RGB"), (300, 92), 40), (Image.open(Z + "ritmo/fiera.png").convert("RGB"), (505, 285), 142), (Image.open(Z + "pulso/fiera.webp").convert("RGB"), (706, 402), 214)]
    W = 520; o = Image.new("RGB", (3 * W + 80, W + 250), FONDO); d = ImageDraw.Draw(o); d.text((20, 14), "LA FIERA · ELIGE UN ROSTRO", font=T(34), fill=BLANCO)
    for k, ((im, (x, y), sep), t, s) in enumerate(zip(A, ("Hoy en el juego", "A · La muestra", "B · La de la intro nueva"), ("Queda igual hasta que elijas", "Tres cuartos, pelo largo", "Casi de frente, ojos más abiertos"))):
        e = 112 / sep; r = W / 2 / e; B = tuple(round(v) for v in (x - r, y - r * .86, x + r, y + r * 1.14)); c = Image.new("RGB", (B[2] - B[0], B[3] - B[1]), im.getpixel((im.width - 3, 3))); c.paste(im, (-B[0], -B[1])); c = c.resize((W, W), Image.LANCZOS)
        if k == 0: c = ImageChops.multiply(c, Image.new("RGB", c.size, (255, 214, 190)))
        X = 20 + k * (W + 20); o.paste(c, (X, 80)); m = c.resize((60, 60), Image.LANCZOS); o.paste(m, (X, W + 96)); d.text((X + 76, W + 92), t, font=L(28), fill=VERDE if k else BLANCO); d.text((X + 76, W + 130), s, font=L(20), fill=GRIS)
    d.text((20, W + 180), "Abajo, cada una a 60 píxeles: el porte con que se ve en la pantalla de selección de un teléfono.", font=L(20), fill=GRIS); o.save(S + "/fiera.jpg", quality=93)
def compara(S, N, nombre, a, b, titulo):
    t = tempfile.mkdtemp(); W, H = 960, 404; k = 0
    for ritmo, rot in ((1, "velocidad normal"), (3, "a un tercio")):
        for f in range(a, b + 1):
            v = Image.open(f"{N}/ref/{f + 1:04d}.jpg").convert("RGB").resize((W, H), Image.LANCZOS); q = Image.open(f"{N}/{f + 1:04d}.jpg").convert("RGB").resize((W, H), Image.LANCZOS); o = Image.new("RGB", (W, H * 2 + 92), FONDO); d = ImageDraw.Draw(o); o.paste(v, (0, 46)); o.paste(q, (0, H + 92))
            d.text((14, 8), f"ANTES · {titulo}", font=L(24), fill=GRIS); d.text((14, H + 54), "AHORA", font=L(24), fill=VERDE); d.text((W - 260, 8), rot, font=L(24), fill=GRIS)
            for _ in range(ritmo): k += 1; o.save(f"{t}/{k:05d}.jpg", quality=93) if _ == 0 else os.link(f"{t}/{k - _:05d}.jpg", f"{t}/{k:05d}.jpg")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "60", "-i", t + "/%05d.jpg", "-c:v", "libx264", "-crf", "20", "-preset", "medium", "-pix_fmt", "yuv420p", "-movflags", "+faststart", f"{S}/{nombre}.mp4"], check=True)
if __name__ == "__main__":
    S, N = sys.argv[1:3]; os.makedirs(S, exist_ok=True); rostros(S, N); ciega(S); fiera(S)
    if os.path.isdir(N + "/ref"): compara(S, N, "volantin", 195, 385, "el volantín"); compara(S, N, "brazo", 655, 700, "la mano a la camisa"); compara(S, N, "foto", 790, 880, "suelta y estira la mano")
