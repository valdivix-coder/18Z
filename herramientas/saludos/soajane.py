"""La Soa Jane. Carga, sube el puño y mira de frente."""
from motor import *

G = centrar(leer('assets/p-soajane.webp'))
S = centrar(leer('assets/selector/saludo-soajane-02.webp'))
T = leer('arte/entregas/soajane/gestos.png')[:, 1024:1536]
MS = 700

# ---- contornos, en el cuadro de 900
CAB_G = [(326, 70), (340, 22), (380, 2), (430, -2), (488, 15), (513, 58), (510, 98), (499, 125), (492, 155), (482, 175), (468, 183), (448, 179), (424, 169), (404, 153), (397, 160), (384, 156), (374, 145), (362, 126), (343, 110), (331, 88)]
CAB_S = [(352, 80), (359, 45), (384, 19), (420, 1), (457, 0), (494, 20), (514, 60), (513, 92), (501, 116), (497, 140), (497, 160), (478, 161), (472, 151), (455, 158), (425, 158), (404, 151), (397, 160), (379, 160), (376, 140), (371, 119), (359, 105)]
MANGA_G = [(292, 184), (274, 190), (260, 225), (246, 253), (232, 283), (222, 315), (221, 346), (238, 374), (262, 388), (284, 392), (275, 372), (272, 345), (280, 322), (300, 308), (330, 308), (335, 282), (339, 250), (335, 222), (323, 203)]
ANTE_G = [(276, 308), (300, 302), (322, 305), (372, 296), (392, 274), (410, 264), (436, 269), (448, 295), (441, 316), (428, 332), (406, 331), (382, 340), (342, 363), (312, 381), (286, 390), (264, 384), (254, 360), (255, 335)]
SOMBRA_G = [(262, 300), (335, 300), (372, 290), (405, 258), (440, 262), (455, 296), (446, 325), (425, 345), (405, 372), (350, 392), (262, 400), (215, 360), (215, 300), (255, 215), (284, 180), (304, 202), (316, 250)]
DER_G = [(495, 168), (502, 149), (525, 133), (551, 135), (564, 150), (584, 190), (602, 235), (620, 262), (623, 290), (612, 322), (586, 347), (554, 346), (531, 336), (532, 318), (533, 298), (535, 275), (527, 262), (526, 245), (534, 234), (549, 242), (549, 214), (535, 205), (515, 192), (500, 180)]
MANGA_S = [(326, 201), (300, 210), (293, 258), (284, 285), (271, 315), (259, 343), (252, 368), (262, 384), (320, 384), (334, 362), (332, 348), (345, 326), (351, 308), (357, 285), (364, 250), (357, 224), (343, 207)]
ANTE_S = [(262, 342), (285, 336), (318, 340), (334, 352), (334, 368), (327, 388), (322, 407), (308, 415), (306, 440), (299, 462), (318, 485), (324, 512), (314, 532), (316, 553), (296, 558), (276, 540), (262, 510), (254, 470), (257, 412), (247, 402), (252, 370)]
MANGA2_S = [(546, 122), (575, 128), (602, 117), (614, 148), (609, 176), (600, 197), (578, 236), (552, 266), (547, 250), (538, 228), (528, 206), (520, 190), (530, 183), (536, 165), (539, 145)]
PUNO_S = [(518, 20), (529, 3), (570, -4), (590, 13), (589, 50), (598, 105), (600, 127), (577, 133), (552, 127), (551, 90), (549, 63), (529, 50), (519, 36)]

# El hueco deja una franja de tela junto al hombro: al girar la manga no se abre una ranura.
HUECO_S = [(308, 196), (294, 210), (287, 258), (278, 285), (265, 315), (250, 343), (246, 372), (262, 392), (322, 390), (338, 362), (336, 348), (345, 330), (346, 308), (343, 285), (340, 250), (330, 222)]
HUECO2_S = [(546, 118), (575, 124), (606, 113), (620, 148), (615, 178), (606, 199), (584, 238), (566, 258), (560, 235), (549, 208), (534, 190), (534, 165), (535, 145)]

# ---- apoyos del cuerpo: guardia y saludo
CG = [(145, 885), (240, 885), (590, 885), (748, 885), (165, 815), (575, 810), (690, 800), (225, 640), (650, 640), (400, 545), (226, 473), (350, 517), (545, 498), (590, 465), (380, 172), (440, 215), (295, 190), (525, 200), (470, 402), (420, 340), (505, 340), (413, 245), (357, 228), (226, 560), (238, 520)]
CS = [(154, 888), (242, 888), (594, 886), (747, 886), (176, 815), (590, 815), (700, 802), (250, 640), (665, 640), (432, 545), (292, 467), (385, 517), (565, 496), (612, 467), (398, 185), (450, 215), (325, 205), (545, 195), (478, 405), (446, 340), (522, 340), (441, 245), (378, 233), (255, 560), (267, 520)]
CG, CS = np.array(CG, float), np.array(CS, float)
CF = CS.copy(); CF[:4] = CG[:4]                      # las suelas no se mueven nunca
SUELTO = np.clip((860 - CG[:, 1]) / 380, 0, 1)        # cuanto acompaña cada punto a la cadera
ALTO = np.clip((520 - CG[:, 1]) / 320, 0, 1)

RG = np.array([(455, 90), (488, 92), (478, 115), (446, 128), (488, 131), (468, 131), (466, 151), (468, 181), (385, 115), (430, 3), (333, 70), (510, 66), (430, 40), (405, 152), (495, 122)], float)
RT = np.array([(265, 280), (385, 290), (345, 355), (305, 420), (370, 423), (340, 405), (345, 445), (340, 505), (118, 310), (290, 2), (30, 210), (487, 250), (265, 135), (150, 440), (420, 350)], float)
RS = np.array([(423, 85), (468, 85), (446, 108), (427, 124), (468, 124), (447, 118), (447, 131), (440, 157), (383, 120), (435, 3), (354, 78), (513, 72), (435, 38), (402, 150), (488, 128)], float)

PIEL = (.30, .50, .82)     # BGR del cuello en sombra


def cuello(pts):
    c = np.zeros((N, N, 4), np.float32); c[...] = (*[v * .82 for v in PIEL], 1)
    return c * contorno(pts)[..., None]

# El saco cambia de dibujo antes que el pantalon: el corte cae en el borde de la tela.
SACO_S = [(300, 120), (600, 120), (625, 300), (556, 350), (574, 400), (620, 470), (565, 502), (537, 455), (520, 418), (437, 418), (386, 524), (284, 480), (338, 390), (348, 330), (295, 300)]


def prepara():
    g = {k: recorta(G, v) for k, v in dict(cabeza=CAB_G, manga=MANGA_G, ante=ANTE_G, der=DER_G).items()}
    s = {k: recorta(S, v) for k, v in dict(cabeza=CAB_S, manga=MANGA_S, ante=ANTE_S, manga2=MANGA2_S, puno=PUNO_S).items()}
    hg = [contorno(v, borde=1.) for v in (CAB_G, SOMBRA_G, DER_G)]
    hs = [contorno(v, borde=1.) for v in (CAB_S, HUECO_S, ANTE_S, HUECO2_S, PUNO_S)]
    bg, bs = quita(G, *hg), quita(S, *hs)
    # Lo que tapaba un brazo se completa con el otro dibujo, llevado a la misma postura.
    fg, fs = malla(bs, CS, CG), malla(bg, CG, CS)
    ng = cuello([(402, 128), (445, 128), (456, 160), (456, 195), (405, 190)])
    ns = cuello([(405, 125), (470, 125), (470, 175), (405, 175)])
    g['cuerpo'] = cuerpo(G, hg, fg, ng)
    s['cuerpo'] = cuerpo(S, hs, fs, ns, aire=[(225, 330), (352, 322), (356, 345), (342, 398), (296, 458), (286, 478), (225, 482)])
    t = sin_fondo(T)
    m = contorno([(-20, -20), (530, -20), (530, 320), (440, 365), (418, 410), (392, 470), (352, 509), (310, 509), (250, 497), (200, 468), (160, 430), (150, 405), (152, 430), (138, 452), (100, 420), (80, 350), (-20, 250)], n=(512, 512))
    t = t * m[..., None]
    g['medio'] = tono_piel(t, G, contorno(CAB_G), .85)
    s['saco'] = recorta(s['cuerpo'], SACO_S)
    return Tono(g, s, (lambda c: (c[..., 2] > .35) & (c[..., 1] < .35 * c[..., 2]) & (c[..., 0] < .4 * c[..., 2]),
                 [(200, 150), (680, 150), (680, 600), (200, 600)], ['cuerpo', 'manga', 'ante', 'der']), (OSCURA, PIERNAS, ['cuerpo'])), s


PZ = None
# Compas propio: cuanto avanza la partitura por cada ms de pantalla.
RELOJ = 0.66
# ---- partitura, en milisegundos
cadera = clave((0, (0, 0)), (105, (-4, 11)), (185, (-3, 7)), (290, (3, 1)), (400, (2, 4)), (520, (0, 2)), (620, (0, 0)))
torso = clave((0, (0, 0)), (115, (-7, 7)), (215, (-2, 3)), (320, (2, 2)), (430, (1, 3)), (560, (0, 0)))
postura = clave((0, 0), (90, .03), (470, .98), (530, 1))
tinte = clave((40, 0), (225, 1))
cara = clave((0, 0), (90, 0), (175, .42), (300, .88), (370, 1))
testa = clave((0, (0, 0)), (110, (-3, 9)), (210, (1, 4)), (330, (1, -3)), (450, (0, 2)), (560, (0, 0)))
ladeo = clave((0, 0), (110, 5), (250, -3), (380, 1), (520, 0))
CAMBIA = dict(medio=150, final=268, saco=232, cuerpo=312, der=185, izq=250)


def cuadro(t):
    global PZ
    aire = respiro(t)
    t = t * RELOJ
    PZ = PZ or prepara()
    g, s = PZ
    g = g(float(tinte(t)))
    o = np.zeros((N, N, 4), np.float32)
    u = postura(t)
    q = CG * (1 - u) + CF * u + SUELTO[:, None] * cadera(t) + ALTO[:, None] * (torso(t) + aire * np.array((0, -4)))
    fin = t >= CAMBIA['cuerpo']
    base = CS if fin else CG
    lleva = lambda p, b: mueve(p, b, q)[0]

    sobre(o, malla((s if fin else g)['cuerpo'], base, q))
    if CAMBIA['saco'] <= t < CAMBIA['cuerpo']:
        o = dentro(o, malla(s['cuerpo'], CS, q))
        sobre(o, malla(s['saco'], CS, q))

    # brazo que baja: del cruce sobre el pecho a colgar junto al cuerpo
    if t < CAMBIA['izq']:
        a = lleva((300, 205), CG)
        M = giro((300, 205), a, clave((0, 0), (110, 4), (250, -3))(t))
        codo = aplica(M, (268, 346))
        F = giro((268, 346), codo, clave((0, 0), (110, -9), (250, 62))(t))
        sobre(o, rigida(g['manga'], M)); sobre(o, rigida(g['ante'], F))
    else:
        a = lleva((330, 215), CS)
        M = giro((330, 215), a, clave((250, 7), (360, -3), (470, 1), (560, 0))(t))
        codo = aplica(M, (292, 352))
        F = giro((292, 352), codo, clave((250, -45), (350, 7), (440, -3.5), (560, 0))(t))
        sobre(o, rigida(s['manga'], M)); sobre(o, rigida(s['ante'], F))

    # cabeza
    w = cara(t)
    r = RG * (1 - w) + RS * w
    cuello_ = lleva((445, 185), CG) * (1 - w) + lleva((440, 170), CS) * w
    de = np.array((445, 185)) * (1 - w) + np.array((440, 170)) * w
    H = giro(de, cuello_ + testa(t), ladeo(t))
    r = (H[:, :2] @ r.T).T + H[:, 2]
    if t < CAMBIA['medio']: c = malla(g['cabeza'], RG, r)
    elif t < CAMBIA['final']: c = malla(g['medio'], RT, r)
    else: c = malla(s['cabeza'], RS, r)
    cab = c

    # puño en alto: carga hacia abajo, sube por fuera de la cara y se clava
    if t < CAMBIA['der']:
        sobre(o, cab)
        a = lleva((560, 300), CG)
        d = clave((0, (0, 0)), (115, (6, 24)), (150, (9, 8)), (195, (13, -28)))(t)
        M = giro((560, 300), a + d, clave((0, 0), (115, -7), (195, 5))(t))
        sobre(o, rigida(g['der'], M))
    else:
        sobre(o, cab)
        a = lleva((552, 245), CS)
        a = a + clave((185, (16, 16)), (250, (5, 5)), (330, (0, 0)))(t)
        k = clave((185, .47), (240, .64), (345, 1.0), (415, .96), (520, 1.0))(t)
        rot = clave((185, 5), (240, 5), (330, -1), (420, 1.5), (520, 0))(t)
        M = giro((552, 245), a, rot, sy=k, eje=14)
        boca = aplica(M, (577, 136))
        hunde = clave((185, 32), (240, 21), (340, 0), (420, 3), (520, 0))(t)
        F = giro((577, 136), boca + np.array((0, hunde)), rot * 1.25)
        sobre(o, rigida(s['puno'], F)); sobre(o, rigida(s['manga2'], M))
    return o
