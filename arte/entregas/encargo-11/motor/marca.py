#!/usr/bin/env python3
"""El micrófono deja de estar en blanco: es de «Noticias Z», un canal inventado para la intro. La marca se imprime sobre el cubo respetando su perspectiva, su luz y su tinta. Escribe la lámina de trabajo; no toca el arte original."""
import os, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
from rig import T, RAIZ
F = lambda n: ImageFont.truetype(RAIZ + "/assets/bungee.ttf", n)
def frente():
    W, H = 940, 730; o = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(o); d.rectangle((0, 0, W, 478), fill=(206, 34, 27, 255)); d.rectangle((0, 478, W, 494), fill=(20, 8, 16, 255))
    # la Z: dos barras y una diagonal, con un corte de señal corrido
    z = Image.new("RGBA", (W, H), (0, 0, 0, 0)); k = ImageDraw.Draw(z); P = [(300, 62), (656, 62), (656, 152), (452, 330), (668, 330), (668, 424), (284, 424), (284, 338), (492, 156), (300, 156)]
    k.polygon([(x + 12, y + 12) for x, y in P], fill=(20, 8, 16, 255)); k.polygon(P, fill=(255, 243, 216, 255)); a = np.array(z); b = a.copy(); b[222:262] = np.roll(a[222:262], 34, 1); o.alpha_composite(Image.fromarray(b)); d = ImageDraw.Draw(o)
    for r, w in ((0, 16),): d.arc((90, 118, 230, 368), 110, 250, fill=(255, 243, 216, 255), width=w); d.arc((140, 168, 250, 318), 110, 250, fill=(255, 243, 216, 255), width=w); d.arc((710, 118, 850, 368), -70, 70, fill=(255, 243, 216, 255), width=w); d.arc((690, 168, 800, 318), -70, 70, fill=(255, 243, 216, 255), width=w)
    d.text((W / 2, 610), "NOTICIAS", font=F(158), fill=(20, 8, 16, 255), anchor="mm"); return np.array(o)
def lado():
    o = Image.new("RGBA", (420, 730), (0, 0, 0, 0)); d = ImageDraw.Draw(o); d.rectangle((0, 0, 420, 478), fill=(206, 34, 27, 255)); d.rectangle((0, 478, 420, 494), fill=(20, 8, 16, 255)); P = [(92, 92), (334, 92), (334, 172), (206, 312), (340, 312), (340, 392), (80, 392), (80, 318), (214, 174), (92, 174)]; d.polygon(P, fill=(255, 243, 216, 255)); d.text((210, 610), "TV", font=F(150), fill=(20, 8, 16, 255), anchor="mm"); return np.array(o)
def pega(im, m, q, luz):
    h, w = m.shape[:2]; q = np.float32([(x / 2 + 640, y / 2 + 150) for x, y in q]); M = cv2.getPerspectiveTransform(np.float32([(0, 0), (w, 0), (w, h), (0, h)]), q); S = 3; M = np.diag([S, S, 1.]) @ M; k = cv2.warpPerspective(np.dstack([m[..., 2::-1], m[..., 3]]).astype(np.float32) * np.dstack([m[..., 3:] / 255.] * 3 + [np.ones_like(m[..., 3:])]), M, (1400 * S, 760 * S), flags=cv2.INTER_AREA); k = cv2.resize(k, (1400, 760), interpolation=cv2.INTER_AREA)
    a = k[..., 3:] / 255; z = im[:760, :1400]; g = z[..., :3].astype(np.float32); s = g / np.array(luz, np.float32); s = np.clip(s, 0, 1.15); tinta = np.clip((g.max(-1, keepdims=True) - 40) / 60, 0, 1); c = k[..., :3] / np.maximum(a, 1e-3); z[..., :3] = np.clip(g * (1 - a * tinta) + c * s * a * tinta, 0, 255).astype(np.uint8)
if __name__ == "__main__":
    b = T + "/noticias-blanco.png"; os.path.exists(b) or cv2.imwrite(b, cv2.imread(T + "/noticias.png", -1)); im = cv2.imread(b, -1)
    pega(im, frente(), [(396, 190), (1003, 360), (777, 792), (163, 604)], (213, 239, 254)); pega(im, lado(), [(1005, 362), (1073, 580), (856, 970), (779, 794)], (168, 200, 232)); cv2.imwrite(T + "/noticias.png", im, [cv2.IMWRITE_PNG_COMPRESSION, 1])
