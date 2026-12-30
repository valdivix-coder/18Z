"""El oficinista por partes (intro de 36,25 s). La prueba de Codex ya lo movía como marioneta en la llave: torso, cabeza y antebrazo de la primera pose. Aquí se separan
también los antebrazos de la segunda y la tercera, y la mano que se estira de `alcance.webp`, para que la mano viaje en vez de saltar. Debajo de cada brazo que se saca, la
camisa se completa con su propio dibujo. Todo en unidades del lienzo de 1280 x 540; `PIEZAS` devuelve {nombre: (imagen, x, y, píxeles por unidad)}."""
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter

def recorta(im, pol, dentro=True, k=1):
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).polygon([(x * k, y * k) for x, y in pol], fill=255)
    a = np.asarray(im).copy(); q = np.asarray(m) > 0; a[..., 3] = np.where(q if dentro else ~q, a[..., 3], 0); return Image.fromarray(a, "RGBA")

def parcha(im, pol, saca):
    """Tapa `pol` con lo que da la función `saca` (otra parte de la misma camisa) y funde la orilla para que no quede costura."""
    a = np.asarray(im).copy(); m = Image.new("L", im.size, 0); ImageDraw.Draw(m).polygon(pol, fill=255); q = np.asarray(m.filter(ImageFilter.GaussianBlur(5))).astype(float)[..., None] / 255
    s = np.asarray(saca(im)).copy(); s[s[..., 3] < 40, :3] = 14; f = a.astype(float); f[..., :3] = f[..., :3] * (1 - q) + s[..., :3] * q; return Image.fromarray(np.where(a[..., 3:] > 0, f, a).astype("uint8"), "RGBA")

def piel(im, pol, lado=25, borde=13):
    """El brazo sin restos de camisa: la piel que hay dentro del contorno, y su línea negra alrededor."""
    q = recorta(im, pol); a = np.asarray(q).copy(); r, g, b = (a[..., i].astype(float) for i in range(3)); m = ((a[..., 3] > 0) & ((r > 95) & (b < .60 * r) & (g > .42 * r) | (g > 1.5 * r) & (g > 110))).astype("uint8")
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((lado, lado))); n, L, S, _ = cv2.connectedComponentsWithStats(m); m = (L == 1 + S[1:, 4].argmax()).astype("uint8") * 255
    m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (borde, borde))); m = cv2.GaussianBlur(m, (0, 0), 1.2); a[..., 3] = np.minimum(np.asarray(im)[..., 3], m); return Image.fromarray(a, "RGBA")

def corrida(dx, dy, espejo=None):
    def f(im):
        a = np.asarray(im); 
        if espejo is not None: a = a[:, ::-1]; dx2 = 2 * espejo - (a.shape[1] - 1)      # x -> 2e - x
        else: dx2 = 0
        M = np.float32([[1, 0, dx + dx2], [0, 1, dy]]); return cv2.warpAffine(a, M, (a.shape[1], a.shape[0]), borderMode=cv2.BORDER_REPLICATE)
    return f

def suma(pol, y): return [(a, b + y) for a, b in pol]

# Contornos, en píxeles de cada celda de 1600 x 1350
BRAZO2 = suma([(612, 607), (660, 560), (682, 520), (684, 440), (722, 385), (790, 392), (870, 345), (905, 348), (922, 380), (918, 402), (930, 420), (930, 455), (905, 470), (914, 520), (902, 568), (860, 604), (800, 632), (764, 676), (700, 742), (640, 812), (560, 890), (470, 950), (400, 972), (352, 962), (344, 920), (372, 850), (400, 780), (440, 730), (520, 690), (580, 640)], 300)
BRAZO3 = suma([(586, 520), (588, 430), (614, 392), (690, 392), (752, 346), (790, 350), (806, 378), (806, 404), (834, 425), (836, 460), (816, 480), (828, 520), (820, 566), (760, 604), (700, 640), (680, 676), (640, 742), (590, 830), (530, 910), (470, 970), (410, 1008), (360, 994), (340, 930), (338, 850), (352, 780), (420, 730), (480, 680), (530, 610), (560, 570)], 300)

def piezas(E):
    P = {}; ofi = Image.open(E + "llave-oficinista.png").convert("RGBA"); c = [ofi.crop((i * 1600, 0, i * 1600 + 1600, 1350)) for i in range(3)]; D = 2.5
    def pon(n, im, d, x=0, y=0):
        b = im.getchannel("A").point(lambda v: 255 if v > 6 else 0).getbbox(); P[n] = (im.crop(b), x + b[0] / d, y + b[1] / d, d)
    CAB = [(352, 60), (640, 60), (640, 350), (540, 350), (480, 328), (452, 322), (436, 296), (432, 262), (408, 236), (366, 222)]; BR = [(176, 416), (216, 408), (250, 428), (330, 472), (384, 440), (440, 428), (478, 480), (478, 512), (400, 512), (345, 540), (290, 536), (138, 502), (142, 470)]
    pon("o1-cabeza", recorta(c[0], CAB, k=D), D)
    pon("o1-torso", recorta(recorta(c[0], CAB, False, D), [(236, 420), (330, 466), (384, 436), (440, 424), (482, 476), (482, 516), (400, 516), (345, 540), (236, 540)], False, D), D)
    # la misma cabeza con los ojos cerrados: sale de la cuarta pose, girada de vuelta
    ac = Image.open(E + "llave-acercamiento.png").convert("RGBA")
    for n, i, r, tx, ty in (("ojo-entre", 4, -36.01, 174.3, 458.7), ("ojo-cerrado", 3, -32.04, 162.4, 403.6)):      # la celda, y cómo está puesta la cabeza en ella
        q = np.radians(r); M = np.float32([[.93 * np.cos(q) / D, -.93 * np.sin(q) / D, tx], [.93 * np.sin(q) / D, .93 * np.cos(q) / D, ty]])
        v = cv2.warpAffine(np.asarray(ac.crop((i % 3 * 800, i // 3 * 540, i % 3 * 800 + 800, i // 3 * 540 + 540))), M, (1600, 1350), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP)
        m = Image.new("L", (1600, 1350), 0); ImageDraw.Draw(m).ellipse([535 * D, 190 * D, 592 * D, 258 * D], fill=255); v = v.copy(); v[..., 3] = np.minimum(v[..., 3], np.asarray(m.filter(ImageFilter.GaussianBlur(6)))); pon(n, Image.fromarray(v, "RGBA"), D)
    t2 = parcha(c[1], [(x + dx, y + dy) for x, y in BRAZO2 for dx, dy in ((0, 0),)], corrida(0, 0, espejo=974)); pon("o2-torso", t2, D); pon("o2-brazo", piel(c[1], BRAZO2), D)
    t3 = parcha(c[2], BRAZO3, corrida(0, 0, espejo=930)); pon("o3-torso", t3, D); pon("o3-brazo", piel(c[2], BRAZO3), D)
    # la mano abierta de la primera pose, ya contagiada: es la que suelta la camisa
    b = piel(c[0], [(x * D, y * D) for x, y in BR]); pon("o1-brazo", b, D); a = np.asarray(b).astype(float); l = a[..., :3].max(2, keepdims=True) / 255; v = np.clip(l * np.array([196, 172, 72]) * 1.02, 0, 255); a[..., :3] = np.where(l > .3, v, a[..., :3]); pon("brazo-verde", Image.fromarray(a.astype("uint8"), "RGBA"), D)
    al = Image.open(E + "pulso/alcance.webp").convert("RGBA"); MANO = [(0, 296), (30, 270), (60, 262), (104, 258), (140, 262), (150, 276), (188, 250), (206, 262), (204, 288), (216, 300), (214, 330), (206, 342), (210, 366), (204, 388), (184, 392), (166, 368), (150, 352), (122, 362), (108, 390), (92, 392), (60, 380), (20, 372), (14, 334), (0, 304)]
    pon("mano", piel(al, MANO, 15, 9), 1); pon("alcance", parcha(parcha(al, MANO, corrida(-282, -78)), [(0, 286), (44, 276), (44, 384), (0, 376)], corrida(-326, -70)), 1)
    return P

if __name__ == "__main__":
    import sys; E = sys.argv[1]; P = piezas(E);
    W = Image.new("RGBA", (1650, 1500), (90, 90, 150, 255)); x = y = h = 0
    for n, (im, *_ ) in P.items():
        im = im.resize((round(im.width * .5), round(im.height * .5)), Image.LANCZOS)
        if x + im.width > W.width: x, y, h = 0, y + h + 6, 0
        W.alpha_composite(im, (x, y)); x += im.width + 6; h = max(h, im.height)
    W.convert("RGB").save(sys.argv[2])
