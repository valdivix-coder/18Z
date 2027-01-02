"""La Abuela. Pasa el abanico por delante de la cara y, al abrirse, ya cambio la mirada.

Es una sola figura, la de la guardia: cara, traje, capa, piernas y abanico no cambian de
dibujo. Del saludo aprobado vienen las dos mangas y la mano en la cadera. El abanico y la
mano que lo toma son UNA pieza: el mango no se puede soltar."""
from motor import *

G = centrar(leer('assets/p-abuela.webp'))
S = centrar(leer('assets/selector/saludo-abuela-01.webp'))
T = leer('arte/entregas/abuela/gestos.png')[:, :512]
B = leer('arte/entregas/abuela/torsos.png')[:, :1024]
MS = 710

ABANICO = [(190, 216), (196, 182), (206, 170), (200, 150), (222, 136), (222, 114), (247, 97), (267, 82), (290, 77), (312, 69), (335, 71), (352, 75), (372, 80), (390, 88), (402, 101), (410, 125), (410, 146), (402, 167), (386, 187), (366, 191), (354, 187), (348, 200), (349, 215), (347, 245), (337, 255), (329, 262), (321, 285), (307, 300), (298, 291), (293, 265), (296, 245), (296, 226), (288, 217), (250, 225), (205, 229)]
MANGA_G = [(298, 242), (284, 262), (266, 283), (254, 308), (262, 332), (282, 354), (300, 361), (320, 353), (338, 336), (360, 312), (364, 292), (350, 276), (334, 279), (324, 280), (308, 301), (299, 292), (293, 262)]
DER_G = [(594, 222), (604, 238), (617, 252), (627, 275), (646, 289), (654, 300), (653, 331), (636, 360), (620, 372), (598, 367), (567, 349), (558, 322), (566, 303), (552, 290), (532, 272), (526, 260), (533, 244), (550, 237), (572, 236)]
ALTO_S = [(314, 265), (332, 244), (362, 241), (392, 262), (404, 298), (412, 332), (424, 360), (416, 400), (392, 413), (368, 407), (343, 385), (324, 345), (311, 310)]
ANTE_S = [(372, 352), (408, 334), (440, 335), (473, 322), (479, 342), (479, 364), (466, 374), (430, 394), (396, 414), (368, 408), (356, 382)]
ALTO2_S = [(570, 238), (590, 245), (620, 269), (650, 289), (673, 318), (681, 340), (673, 362), (644, 374), (616, 366), (603, 350), (598, 341), (575, 331), (560, 322), (560, 285)]
ANTE2_S = [(602, 345), (638, 324), (674, 319), (681, 341), (669, 371), (646, 411), (626, 451), (606, 452), (584, 453), (560, 452), (543, 441), (533, 421), (526, 405), (545, 395), (562, 401), (580, 401), (592, 385), (600, 368)]
CABEZA = [(381, 192), (410, 199), (439, 202), (443, 165), (442, 128), (458, 137), (486, 140), (503, 130), (505, 180), (512, 193), (532, 188), (552, 180), (541, 150), (522, 108), (514, 60), (502, 24), (470, 1), (440, 1), (414, 16), (393, 56), (383, 100), (377, 150)]
HUECO_F = [(182, 220), (190, 140), (230, 85), (310, 60), (385, 76), (418, 105), (418, 150), (405, 176), (388, 192), (360, 196), (352, 215), (350, 250), (336, 276), (365, 286), (370, 312), (340, 345), (300, 370), (250, 340), (246, 300), (285, 245), (280, 232)]
HUECO_D = [(606, 244), (660, 285), (664, 335), (640, 368), (620, 382), (590, 374), (556, 352), (553, 322), (548, 295), (520, 272), (520, 250), (535, 234), (562, 230), (580, 246)]
CAPA = [(338, 205), (400, 192), (440, 200), (474, 203), (474, 222), (430, 232), (392, 248), (334, 282), (330, 274), (343, 240)]

CG = np.array([(175, 880), (250, 880), (625, 885), (740, 885), (210, 800), (620, 800), (690, 800), (240, 660), (640, 640), (455, 525), (312, 485), (609, 473), (500, 500), (461, 366), (378, 350), (552, 350), (472, 199), (345, 205), (600, 185), (160, 550), (162, 650), (200, 722), (235, 450)], float)
COLA = np.zeros(len(CG)); COLA[19:22] = (.8, 1., 1.15); COLA[22] = .4
SUELTO = np.clip((860 - CG[:, 1]) / 380, 0, 1) * (COLA == 0)
ALTO = np.clip((500 - CG[:, 1]) / 300, 0, 1)
TB = [(530, 440), (512, 757), (515, 910), (255, 893), (697, 893), (350, 795), (660, 795), (270, 440), (760, 440), (352, 740), (655, 740), (530, 365), (310, 600), (700, 600)]
GB = [(472, 199), (461, 366), (500, 500), (312, 485), (609, 473), (375, 388), (565, 388), (345, 205), (600, 185), (378, 350), (552, 350), (472, 165), (370, 300), (552, 310)]
TC = [(533, 180), (600, 177), (580, 220), (572, 258), (590, 305), (500, 50), (366, 200), (320, 400), (468, 415), (680, 395), (608, 415), (480, 290)]
GC = [(465, 70), (500, 67), (490, 92), (488, 108), (490, 137), (450, 2), (388, 78), (383, 191), (438, 200), (549, 179), (505, 190), (445, 125)]
TF = [(268, 200), (368, 195), (345, 262), (285, 308), (380, 298), (345, 385), (270, 155), (378, 140), (222, 335), (320, 65), (205, 220), (415, 250)]
GF = [(465, 70), (501, 66), (490, 93), (467, 108), (502, 106), (488, 138), (462, 55), (500, 50), (447, 125), (483, 23), (441, 75), (513, 92)]
CARA_T = [(208, 145), (226, 96), (268, 68), (318, 68), (352, 92), (382, 140), (402, 190), (412, 250), (405, 300), (392, 348), (360, 377), (320, 381), (272, 367), (228, 343), (208, 300), (204, 220)]


def prepara():
    g = {k: recorta(G, v) for k, v in dict(abanico=ABANICO, manga=MANGA_G, der=DER_G).items()}
    # el pelo que asoma entre las plumas del borde se queda en la cabeza
    c = g['abanico'][..., :3] / np.maximum(g['abanico'][..., 3:], 1e-3)
    rubio = (c[..., 1] > .48 * c[..., 2]) & (c[..., 2] > .35) & (np.arange(N)[None, :] > 366)
    rubio = cv2.dilate(cv2.morphologyEx(rubio.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3))), np.ones((5, 5)))
    g['abanico'] = g['abanico'] * (1 - cv2.GaussianBlur(rubio.astype(np.float32), (0, 0), .7))[..., None]
    tela = contorno([(380, 260), (540, 260), (560, 480), (340, 480)])
    SS = nitidez(S, 2.2, 1.3)
    zona = contorno([(330, 260), (390, 270), (400, 400), (350, 380)])
    SS = iguala(SS, zona, G, tela, .6)
    gris = SS[..., :3].mean(-1, keepdims=True); SS[..., :3] = gris + (SS[..., :3] - gris) * .55
    s = {k: recorta(SS, v) for k, v in dict(alto=ALTO_S, ante=ANTE_S, alto2=ALTO2_S).items()}
    mano = contorno([(520, 385), (588, 392), (612, 415), (606, 460), (520, 460)], borde=3)[..., None]
    s['ante2'] = recorta(SS * (1 - mano) + tono_piel(nitidez(S, 2.2, 1.), G, contorno(ABANICO), .8) * mano, ANTE2_S)
    # torso sin brazos, del mismo dibujante: lo que hay detras del abanico y de las mangas
    torso = malla(np.pad(B, ((0, 0), (0, 0), (0, 0))), TB, GB, (1024, 1024))[:N, :N]
    sin_pelo = contorno([(340, 120), (446, 120), (446, 197), (400, 197), (340, 203)], False) + contorno([(503, 120), (600, 120), (600, 160), (556, 192), (503, 192)], False) + contorno([(300, -60), (620, -60), (620, 138), (300, 138)], False)
    torso *= (1 - np.clip(sin_pelo, 0, 1))[..., None]
    pelo = malla(B, TC, GC, (1024, 1024))[:N, :N]
    cab, ab = contorno(CABEZA), contorno(ABANICO, borde=1.)
    limpio = quita(G, cv2.dilate(ab, np.ones((5, 5))))
    cabeza = sobre(pelo * cv2.dilate(ab, np.ones((9, 9)))[..., None], limpio) * cab[..., None]
    rosa, pielc = (.36, .10, .78), (.24, .42, .70)
    base = sobre(sobre(piel_plana([(374, 300), (348, 276), (330, 300), (312, 335), (305, 362), (350, 366)], rosa), piel_plana([(432, 112), (509, 112), (509, 176), (486, 184), (432, 184)], (.10, .16, .30))), piel_plana([(446, 110), (502, 110), (498, 165), (450, 170)], pielc))
    hg = [cv2.dilate(contorno(v, borde=1.), np.ones((3, 3))) for v in (CABEZA, HUECO_F, HUECO_D)]
    g['cuerpo'] = cuerpo(G, hg, torso * (1 - contorno([(100, -50), (336, -50), (336, 284), (366, 300), (372, 345), (340, 420), (100, 420)]))[..., None], base,
                         aire=[(590, 200), (720, 200), (720, 420), (560, 420), (554, 350), (556, 318), (585, 290)])
    g['cuerpo'] = cose(g['cuerpo'], [(392, 188), (446, 188), (446, 206), (392, 206)]); g['cuerpo'] = cose(g['cuerpo'], [(503, 178), (545, 178), (560, 200), (503, 205)])
    g['capa'] = recorta(g['cuerpo'], CAPA)
    cara = malla(T * contorno(CARA_T, n=(512, 512))[..., None], TF, GF)
    s['cabeza'] = sobre(cabeza.copy(), tono_piel(cara, G, cab, .8))
    g['cabeza'] = cabeza
    return g, s


PZ = None
# Compas propio: cuanto avanza la partitura por cada ms de pantalla.
RELOJ = 0.88
cadera = clave((0, (0, 0)), (125, (-5, 9)), (270, (6, 6)), (420, (10, 3)), (560, (7, 1)), (700, (7, 1)))
torso = clave((0, (0, 0)), (125, (-6, 5)), (270, (2, 3)), (420, (-14, 4)), (540, (-9, 0)), (700, (-10, 0)))
cola = clave((0, (0, 0)), (120, (5, 2)), (260, (-9, -6)), (400, (20, 3)), (530, (-9, -2)), (640, (4, 0)), (710, (0, 0)))
testa = clave((0, (0, 0)), (125, (3, 5)), (270, (4, 5)), (420, (-7, 2)), (540, (-4, -1)), (700, (-5, 0)))
ladeo = clave((0, 0), (125, 4), (270, 5), (420, -8), (540, -5), (700, -6))
gira = clave((0, 0), (125, -11), (235, 4), (330, 20), (415, 38), (500, 25), (590, 31), (700, 29))
CAMBIA = dict(cara=300, izq=222, der=255)
HOMBRO, CODO, PUNO = np.array((345., 262)), np.array((386., 390)), np.array((474., 345))
MANGO = np.array((308., 288))


def cuadro(t):
    global PZ
    aire = respiro(t)
    t = t * RELOJ
    PZ = PZ or prepara()
    g, s = PZ
    o = np.zeros((N, N, 4), np.float32)
    q = CG + SUELTO[:, None] * cadera(t) + ALTO[:, None] * (torso(t) + aire * np.array((-2, -4))) + COLA[:, None] * cola(t)
    lleva = lambda p: mueve(p, CG, q)[0]
    sobre(o, malla(g['cuerpo'], CG, q))

    # mano a la cadera
    a = lleva((594, 212))
    if t < CAMBIA['der']:
        M = giro((598, 232), lleva((598, 232)), clave((0, 0), (125, 4), (255, -14))(t))
        sobre(o, rigida(g['der'], M))
    else:
        M = giro((582, 252), a + (0, 6), clave((255, 12), (380, -3), (480, 1), (590, 0))(t))
        F = giro((660, 340), aplica(M, (660, 340)), clave((255, 52), (330, 14), (395, -5), (490, 1.5), (590, 0))(t))
        sobre(o, rigida(s['alto2'], M)); sobre(o, rigida(s['ante2'], F))

    # brazo del abanico: la muñeca manda y el abanico la sigue con atraso
    if t < CAMBIA['izq']:
        d = clave((0, (0, 0)), (125, (-16, -5)), (222, (58, -12)))(t)
        M = giro((285, 335), lleva((345, 230)) - (345, 230) + (285, 335) + d, clave((0, 0), (125, -5), (222, 9))(t))
        muneca = aplica(M, MANGO); manga = [rigida(g['manga'], M)]
    else:
        M = giro(HOMBRO, lleva((352, 245)), clave((222, 14), (360, -3), (470, 1), (600, 0))(t))
        F = giro(CODO, aplica(M, CODO), clave((222, -64), (290, -34), (375, 5), (470, -2.5), (580, 0))(t))
        muneca = aplica(F, PUNO); manga = [rigida(s['alto'], M), rigida(s['ante'], F)]
    for m in manga[:1]: sobre(o, m)
    if t >= CAMBIA['izq']: sobre(o, malla(g['capa'], CG, q))

    pie = lleva((474, 180))
    H = giro((474, 180), pie + testa(t), ladeo(t))
    sobre(o, rigida((s if t >= CAMBIA['cara'] else g)['cabeza'], H))
    for m in manga[1:]: sobre(o, m)
    sobre(o, rigida(g['abanico'], giro(MANGO, muneca, gira(t))))
    return o
