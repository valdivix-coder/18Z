#!/usr/bin/env python3
"""El sonido del encargo 11: `sonido11.py <mezcla.wav> [efectos.wav musica.wav]`. Grabaciones reales de dominio público (carpeta sonidos/, ver sonidos/CREDITOS.md), la canción y la gota de la B165 sin
cambios. El hilo que se corta, la protesta y la señal que se cae ya no son sintéticos: salen de grabaciones. Los tiempos son cuadros de 60 por segundo."""
import os, sys, subprocess, tempfile, importlib.util, numpy as np, pyloudnorm
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, resample_poly, resample, fftconvolve
from scipy.ndimage import minimum_filter1d, gaussian_filter1d
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.abspath(AQUI + "/../../../.."); S = AQUI + "/../sonidos/"; R = 48000; N = 2325; L = N * 800; rng = np.random.default_rng(18); CACHE = {}
def lee(f):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ar", str(R), "-ac", "2", "-f", "f32le", "-"], check=True, capture_output=True).stdout; return np.frombuffer(r, np.float32).reshape(-1, 2).astype(float)
filtro = lambda x, a, b: sosfilt(butter(2, [max(20, a), min(b, 22000)], "band", fs=R, output="sos"), x, axis=0)
def g(n, tono=1., a=20, b=22000, dur=None, desde=0., sale=.02, entra=.002):      # una grabación: afinada, filtrada, recortada, con pico 1. Devuelve también dónde pega
    k = (n, tono, a, b, dur, desde, sale, entra)
    if k not in CACHE:
        if n not in CACHE: CACHE[n] = lee(S + n + ".mp3")
        x = CACHE[n][int(desde * R):]; x = resample(x, int(len(x) / tono)) if tono != 1 else x.copy(); x = x if dur is None else x[:int(dur * R)]; x = filtro(x, a, b) if (a > 20 or b < 22000) else x; f = min(len(x) // 2, int(sale * R)); x[-f:] *= np.linspace(1, 0, f)[:, None]; e = min(len(x) // 2, int(entra * R)); x[:e] *= np.linspace(0, 1, e)[:, None]; x = x / (np.abs(x).max() + 1e-9); CACHE[k] = x, int(np.abs(x).max(1).argmax())
    return CACHE[k]
def pon(P, x, c, v=1., pan=0., pico=True):      # el golpe del sonido cae en el cuadro `c`
    p = 0
    if isinstance(x, tuple): x, p = x
    if x.ndim == 1: x = np.repeat(x[:, None], 2, 1)
    i = int(c * 800) - (p if pico else 0); j = max(0, -i); i = max(0, i); x = x[j:]; n = min(L - i, len(x))
    if n > 0: P[i:i + n] += x[:n] * v * np.array([min(1, 1 - pan), min(1, 1 + pan)])
def fondo(P, n, a, b, nivel, entra=10, sale=10, tono=1., lo=20, hi=22000, curva=None, pan=0.):      # un ambiente parejo entre dos cuadros, dando vueltas a la grabación sin que se note
    x = g(n, tono, lo, hi)[0]; m = int((b - a) * 800); c = int(.25 * R); y = np.zeros((m + c, 2)); i = 0; f = np.sqrt(np.linspace(0, 1, c))[:, None]; q = x.copy(); q[:c] *= f; q[-c:] *= f[::-1]
    while i < m: k = min(len(q), m + c - i); y[i:i + k] += q[:k]; i += len(q) - c
    y = y[:m]; y = y / np.sqrt((y ** 2).mean() + 1e-12) * 10 ** (nivel / 20); t = np.arange(m) / 800; e = np.minimum(1, t / max(entra, .1)) * np.minimum(1, (m / 800 - t) / max(sale, .1)); y *= e[:, None]
    if curva is not None: y *= np.interp(t + a, *np.array(curva).T)[:, None]
    P[int(a * 800):int(a * 800) + m] += y * np.array([min(1, 1 - pan), min(1, 1 + pan)])
def tele(P, c, s, v, des=0.):      # la señal que se cae: la pantalla de verdad (campo magnético de un monitor), el teléfono que se mete en el parlante, nieve y el clic del canal
    n = int(s * R); y = np.zeros((n, 2)); q = lambda x, k: (lambda z: y.__setitem__(slice(0, len(z)), y[:len(z)] + z * k))(x[:n])
    q(g("monitor", 1., 90, 14000, None, .95 + des)[0], .50); q(g("celular", 1., 200, 14000, None, 1.05 + des)[0], .75); q(g("nieve", 1., 500, 16000, None, .5 + des)[0], 1.0)
    t = np.arange(n) / 800; corte = np.ones(n)
    for a in range(0, int(s * 60) + 1): corte[int(a * 800):int((a + 1) * 800)] = (1., .8, 1., .9, .35, 1.)[(a * 7 + int(c)) % 6]
    y *= gaussian_filter1d(corte, 30)[:, None]; e = int(.006 * R); y[:e] *= np.linspace(0, 1, e)[:, None]; y[-e:] *= np.linspace(1, 0, e)[:, None]; pon(P, y / np.abs(y).max(), c, v, 0, False); pon(P, g("canal", 1.), c, v * .8, 0); pon(P, g("canal", .9), c + s * 60, v * .6, 0)
def consigna(P, a, b, v):      # la gente grita a compás: mil voces reales que suben juntas en cada sílaba, tres cortas y una larga por compás de 75 cuadros
    m = int((b - a) * 800); y = np.zeros((m, 2))
    for n, to, d, k, pa in (("abucheo", 1., .2, .95, -.4), ("abucheo", .91, 1.1, .8, .4), ("abucheo", 1.12, 2., .6, 0.), ("hinchas-2", 1., .6, .9, .15), ("hinchas-2", 1.13, 2.4, .6, -.3), ("aplausos", 1., 2., .75, .3), ("hinchas", 1.09, 12., .5, -.2)):
        x = g(n, to, 220, 8000, None, d)[0]; x = np.tile(x, (int(np.ceil(m / len(x))), 1))[:m]; x = x / np.sqrt((x ** 2).mean()); y += x * k * np.array([1 - max(0, pa), 1 + min(0, pa)])
    f = a + np.arange(m) / 800; u = (f % 75); e = np.full(m, .46)
    for c, l in ((0, 9), (12.5, 9), (25, 9), (37.5, 22)): z = (u - c) % 75; e = np.maximum(e, np.where(z < l + 6, np.minimum(1, z / 2.2) * np.where(z < l, 1, 1 - (z - l) / 6 * .66), 0))
    y *= gaussian_filter1d(e, 500)[:, None]; pon(P, y / np.sqrt((y ** 2).mean()) * 10 ** (v / 20), a, 1., 0, False)
def sala(x, s=1.9):      # el eco de la Alameda: los tres golpes grandes (rayo, agua y «18») suenan en el mismo lugar
    r = np.random.default_rng(5); n = int(s * R); t = np.arange(n) / R; h = r.standard_normal((n, 2)) * (np.exp(-t * 3.4) * np.minimum(1, t / .012))[:, None]; h = filtro(h, 140, 4200); h /= np.sqrt((h ** 2).sum(0)); return np.stack([fftconvolve(x[:, k], h[:, k])[:L] for k in (0, 1)], 1)
def efectos():
    E = np.zeros((L, 2)); e = importlib.util.spec_from_file_location("s165", RAIZ + "/arte/maquetas/intro-pulso/sonido.py"); m = importlib.util.module_from_spec(e); e.loader.exec_module(m); w = tempfile.mktemp(".wav"); m.arma(w); V = wavfile.read(w)[1].astype(float); os.remove(w)
    def viejo(de, a, v=1., o=3): x = V[int(de * 800):int(a * 800)].copy(); k = int(o * 800); f = np.linspace(0, 1, k)[:, None]; x[:k] *= f; x[-k:] *= f[::-1]; pon(E, x, de, v)
    # 0 · viento en altura, papel que flamea y el hilo que cruje cada vez más tenso
    fondo(E, "viento", 0, 232, -29, 2, 30, curva=[[0, .8], [60, 1.5], [75, 1.7], [110, 1], [232, .7]]); fondo(E, "papel-2", 0, 76, -31, 2, 2, 1.25, 300, 9000, [[0, .6], [22, 1.1], [30, .7], [48, 1.3], [56, .9], [74, 1.8]])
    for c, v, to in ((12, .10, 1.5), (30, .13, 1.62), (47, .17, 1.8), (62, .22, 2.0)): pon(E, g("crujido-2", to, 300, 9000), c, v, .15)
    for c, v, to in ((38, .10, 2.2), (50, .14, 2.5), (62, .18, 2.9), (70, .22, 3.3)): pon(E, g("crujido-3", to, 400, 9000), c, v, .1)      # la fibra que se estira
    # 75 · se corta: el chasquido seco, la punta que azota y el hilo que queda vibrando flojo
    pon(E, g("chasquido", 1., 700), 75, .62); pon(E, g("latigo", 1.12, 500), 75.6, .52, .15); pon(E, g("flecha", 1.2, 200, 9000, .5, 0.95), 76, .24, -.2); pon(E, g("cuerda-3", 1.5, 80), 75, .80); pon(E, g("cuerda-2", 2.3, 120), 75.4, .44, -.2); pon(E, g("cuerda-1", 1.15, 60, 5000), 79, .26, .2); pon(E, g("tela-3", 1.6, 700), 76, .20, .3); pon(E, g("ala", 1.5), 84, .20, -.3); pon(E, g("ala", 1.25), 97, .15, .3)
    for c, v, to in ((118, .13, 1.), (133, .11, 1.15), (150, .13, .95), (166, .10, 1.1), (182, .13, 1.05)): pon(E, g("papel-3", to, 250), c, v, .3 * np.sin(c))
    # 190 · la cámara cae: el aire sube, pasa y se queda atrás
    pon(E, g("aire-largo", .82), 217, .46); pon(E, g("aire-medio", .72), 224, .30, -.3); pon(E, g("aire-medio", .9), 232, .16, .3)
    # 215 · la protesta: gente, palmas a compás, la olla y un bombo lejano. La voz no dice nada
    N0 = np.zeros((L, 2)); consigna(N0, 206, 452, -15.5); fondo(N0, "fiesta", 206, 452, -25, 1, 1, 1., 180); fondo(N0, "vitoreo", 206, 452, -27, 1, 1, 1., 300)
    for i, c in enumerate(np.arange(212.5, 450, 12.5)):      # el cacerolazo: ollas de verdad, a compás, cada una un poco corrida
        k = i % 6 + 1; pon(N0, g("cacerola-%d" % k, .92 + .05 * (i % 4), 250), c + .9 * np.sin(i * 2.1), (.36 if i % 2 else .20), .7 * np.sin(i * 1.7)); 
        if i % 2: pon(N0, g("bombo", .95), c, .30, -.3)
    for c, n, v, p in ((236, "silbido-2", .22, .6), (252, "pito", .16, -.5), (262, "grito", .30, .3), (279, "silbido", .20, -.6), (300, "pito", .14, .5), (306, "grito", .24, -.4), (318, "silbido-2", .16, .2), (352, "grito", .22, .5), (385, "pito", .12, -.3)): pon(N0, g(n, 1., 250), c, v, p)
    E += N0 * np.interp(np.arange(L) / 800, [206, 222, 236, 300, 326, 345, 400, 446, 451], [0, .25, 1., 1., .72, .62, .46, .40, 0])[:, None]
    fondo(E, "rio", 226, 450, -30, 24, 8, .9, curva=[[226, .3], [270, .6], [322, 1.2], [420, 1.3], [450, 1.2]]); fondo(E, "chorro", 226, 450, -35, 24, 8, .8, curva=[[226, .7], [450, 1]], pan=.4)
    for c, v in ((258, .15), (272, .11), (292, .12), (308, .10)): pon(E, g("papel-3", 1.05, 250), c, v, .2)
    for k in range(9, 18): c = k * 25; pon(E, g("chapoteo-%d" % (1 + k % 2 * 3), .62 + .05 * (k % 3), 120, 6500, .5), c + 1, (.20 if k % 3 == 0 else .12) * (1 if c > 260 else .5), .42)      # el golpe de líquido que cae de la cañería, uno por pulso
    pon(E, g("papel-5", 1.1, 300), 325, .20); pon(E, g("chapoteo-2", 1.15, 500, 9000, .4), 325.5, .24); pon(E, g("chapoteo-1", 1.3, 700), 331, .13, -.15); pon(E, g("chapoteo-4", 1.2), 336, .15, .1)
    pon(E, g("burbujas-1", 1.1, 150, 5000, .9), 408, .20, -.1, False); pon(E, g("burbujas-1", .8, 100, 3500, .9), 428, .16, -.1, False)
    # 450 · la llave
    fondo(E, "chorro", 450, 825, -31, 1, 1, 1.12, 250, 12000, [[450, .8], [524, .9], [525, 1.7], [624, 1.7], [625, 1.1], [700, .7], [749, .4], [750, .7], [825, .6]], .3); fondo(E, "bosque", 450, 825, -41, 1, 1)
    pon(E, g("tela-1", 1.1), 470, .16, -.2); pon(E, g("tela-3", 1.), 497, .14, -.1)
    fondo(E, "burbujas-1", 525, 616, -27, 3, 6, 1.35, 250, 9000); fondo(E, "chorro", 525, 616, -27, 2, 5, 1.5, 700, 14000)
    for i, c in enumerate((560, 582, 603)): pon(E, g(("trago-2", "trago-4", "trago-5")[i], 1. - .03 * i, 90, 6000), c + 4, .40)
    x = g("chorro", .7, 80, 900, 1.2)[0]; pon(E, x, 552, .10, .3, False)
    for c in (606, 620): pon(E, g("latido", 1.), c, .30)
    # 625 · el susto, el ahogo y el contagio
    pon(E, g("susto", 1.05, 150), 626, .46); pon(E, g("tela-1", 1.2), 628, .20); pon(E, g("golpe-hondo", 1.), 625, .30)
    for c, v, to in ((652, .24, 1.), (677, .32, .94), (701, .40, .88)): pon(E, g("aliento-1", to, 120, 6000), c, v); pon(E, g("tela-3", 1.1), c + 2, .13)
    for c, v in ((640, .30), (655, .32), (669, .35), (682, .38), (694, .41), (705, .44), (715, .47), (724, .50), (732, .53), (739, .56)): pon(E, g("latido-1", 1., 20, 600), c, v)
    for i, c in enumerate((660, 668, 675, 683, 690, 697, 703, 709, 715, 720)): pon(E, g("baba-%d" % (i % 4 + 1), .75 + .05 * (i % 3), 120, 7000), c, .10 + .012 * i, .5 * np.sin(c * 1.7))
    pon(E, g("sube-1", .85, 60, 5000), 743, .22); pon(E, g("crujido-3", .8), 722, .30); pon(E, g("crujido-3", .65), 731, .30); pon(E, g("aire-medio", .8), 725, .20)
    pon(E, g("golpe-grande", 1.), 750, .56); pon(E, g("zombi-2", .92, 60, 7000), 757, .52); pon(E, g("zombi-4", .85, 60, 6000), 800, .36)
    # 825 · la selfie
    fondo(E, "trafico", 825, 966, -34, 1, 2); fondo(E, "bosque", 825, 966, -38, 1, 2); pon(E, g("zombi-1", .95), 836, .26, .45); pon(E, g("risa-1", 1., 120, 9000, 1.7), 862, .24, -.35, False); pon(E, g("risa-2", 1.12, 200, 9000, 1.3), 872, .20, .05, False); pon(E, g("zombi-3", .9), 930, .26, .4)
    for c in (837, 862, 887, 912, 937): pon(E, g("paso-1", .8), c, .12, .4)
    pon(E, g("camara-1", 1.), 964, .60, -.2); pon(E, g("obturador", 1.05), 964.5, .36, -.2); pon(E, g("tono-flash", 1.), 958, .06, -.2)
    # 975 · la Alameda suena como estaba; las noticias, con su lugar y su señal
    viejo(975, 1475, .8); fondo(E, "fuego", 975, 1050, -33, 1, 1); fondo(E, "helicoptero", 975, 1050, -36, 1, 1); fondo(E, "fuego", 1150, 1200, -32, 1, 1); fondo(E, "helicoptero", 1150, 1200, -34, 1, 1); fondo(E, "fuego", 1300, 1350, -31, 1, 1); fondo(E, "sirena", 1300, 1350, -39, 1, 1); fondo(E, "fuego", 1450, 1475, -31, 1, 1); fondo(E, "helicoptero", 1450, 1475, -33, 1, 1)
    fondo(E, "trafico", 1050, 1150, -31, 1, 1, 1.1); pon(E, g("taza", 1.), 1064, .10, .2); pon(E, g("tela-1", 1.2), 1060, .13, .3); pon(E, g("zombi-1", .82), 1133, .36, -.1); pon(E, g("susto-2", 1.25, 250), 1123, .28, .35); pon(E, g("taza", 1.2), 1126, .10, .2)
    fondo(E, "multitud", 1200, 1300, -37, 1, 1, .9, 150, 3000)
    for i, c in enumerate((1215, 1240, 1265, 1290)): pon(E, g("pisada", .8), c, .34 + .05 * i, .3); pon(E, g("tela-3", .8), c - 4, .10, .3)
    pon(E, g("zombi-4", .72), 1248, .42, .3); pon(E, g("susto-2", 1.1, 200), 1257, .24, -.5); pon(E, g("obturador", .9), 1228, .14, -.2)
    fondo(E, "multitud", 1350, 1450, -29, 1, 1, 1.08, 200, 7000); fondo(E, "fuego", 1350, 1450, -29, 1, 1); fondo(E, "sirena", 1350, 1450, -37, 1, 1, .94); pon(E, g("grito", 1.05, 250, 6000), 1372, .10, .6); pon(E, g("tela-3", 1.), 1386, .16)
    pon(E, g("golpe-metal", .72), 1418, .62); pon(E, g("golpe-plancha", 1.), 1418, .56); pon(E, g("acople", 1.), 1419, .20, 0, False); pon(E, g("golpe-metal", .9), 1435, .30, .1); pon(E, g("golpe-metal", 1.05), 1440, .10, .15)
    for c, s, v, d in ((1050, .26, .95, .4), (1200, .40, .90, .4), (1350, .28, .90, .4), (1441, .42, .95, .4)): tele(E, c, s, v, d)
    for c0, n in ((200, 12), (451, 7), (826, 7), (977, 7), (1052, 6), (1202, 7), (1352, 7)):
        for k in range(n): pon(E, g("tic", 1.4), c0 + 22 * (1 - (1 - k / n) ** .5), .055)
    # 1500 · doce golpes: el aire que trae la viñeta, el golpe, y el nombre que cae
    for k in range(12):
        c = 1475 + 25 * k; p = -.45 if k % 2 == 0 else .45; f = 1 if k % 3 else 1.25; pon(E, g("aire-corto", .95 + .04 * (k % 3)), c - 1.5, .34, -p); pon(E, g("golpe-duro", .9 + .03 * (k % 4)), c, .50 * f, p * .5); pon(E, g("puno", .92 + .05 * (k % 3)), c + .3, .30, p); pon(E, g("golpe-medio", .82 + .05 * (k % 3)), c + 5, .34, -p * .7); pon(E, g("golpe-madera", 1.), c + 5, .20, -p * .7)
    pon(E, g("tambor-grande", 1.), 1475, .40); pon(E, g("tambor-grande", 1.05), 1625, .36)
    # 1800 · llegan y plantan los pies
    fondo(E, "fuego", 1800, 2026, -31, 2, 3, curva=[[1800, 1], [1950, .9], [2010, .35], [2024, .1]])
    for c, v, p in ((1806, .22, -.2), (1809, .22, .2), (1814, .24, -.3), (1817, .24, .3), (1822, .24, -.5), (1825, .50, .3), (1831, .30, -.2), (1834, .30, .2), (1840, .34, -.5), (1843, .34, .5), (1850, .66, 0)): pon(E, g("pisada", .9 + .1 * abs(p)), c, v, p); pon(E, g("chapoteo-1", .9, 300, 6000), c + 1, v * .16, p)
    pon(E, g("tambor-grande", .95), 1850, .44)
    # 1884 a 1987 · la gota, tal como estaba. Gota (1950), rayo (1987,5) y agua (2025) quedan a la misma distancia: tres golpes parejos, dentro del compás
    viejo(1884, 1987, 1 / .72, 4)
    # 1988 · el rayo pega y el trueno se oye solo más de medio segundo: primero el latigazo, después el cielo entero
    B = np.zeros((L, 2)); T = lee(RAIZ + "/assets/trueno.mp3")[int(.418 * R):]      # el archivo trae un silencio antes de reventar
    fondo(E, "electricidad", 1980, 1988, -30, 6, 1, 1.2, 600); pon(B, T, 1987.6, 1.25, 0, False); pon(B, g("trueno-2", 1.), 1988, .90, -.2, False); pon(B, g("trueno-2", 1.25, 1400), 1988.4, .70, .25, False); pon(B, g("trueno-2", .7, 20, 900), 1996, .85, .2, False); pon(B, g("latigo", .8, 900), 1987.8, .80, .1, False); pon(B, g("golpe-hondo", .8), 1988.5, .60)
    # 1990 a 2024 · el agua queda cargada y se recoge; un respiro de dos cuadros, y revienta
    fondo(E, "electricidad", 1992, 2024, -31, 3, 1, curva=[[1992, 1], [2006, .5], [2024, 1.7]]); pon(E, g("al-reves", 1.), 2023, .46); pon(E, g("sube-1", 1.1), 2023, .20); fondo(E, "burbujas-1", 2006, 2024, -31, 10, 1, 1.3)
    B *= np.interp(np.arange(L) / 800, [0, 1994, 2004, 2013, 2022, 2025, 2036, 2062], [1, .95, .72, .46, .20, .12, .34, .22])[:, None]; E += B
    # 2025 · la explosión de agua: golpe, ola, tapa todo y escurre. `q` pasa del reloj del agua al de la película
    Q = np.arange(2020, 2100, .05); V3 = Q + 3 * (1 - (lambda u: u * u * (3 - 2 * u))(np.clip((Q - 2036) / 54, 0, 1))); q = lambda f: float(np.interp(f, V3, Q)); X = np.zeros((L, 2))
    pon(X, g("golpe-grande", .92), 2025.4, .70); pon(X, g("golpe-hondo", .9), 2025, .60)
    pon(X, g("retumba", 1.), q(2029), .85); pon(X, g("chapoteo-3", .62), 2025, .55, 0, False); pon(X, g("chapoteo-3", .9, 20, 22000, None, .8), 2036, .70, 0, False); pon(X, g("chapoteo-5", .55), q(2031), .62, -.25); pon(X, g("chapoteo-2", .5), q(2034), .60, .25); pon(X, g("chapoteo-1", .5), q(2030), .45); pon(X, g("moco-1", .7), q(2036), .42, -.2); pon(X, g("moco-2", .62), q(2044), .42, .2); pon(X, g("mar", 1.2, 60, 9000, 1.3), 2024, .75, 0, False); fondo(X, "lluvia", 2048, 2120, -27, 8, 40, .9)
    for i in range(7): pon(X, g("baba-%d" % (i % 4 + 1), .62 + .03 * i, 80, 6000), q(2059 + abs(i - 3) * 1.2), .30, (i - 3) / 4)
    pon(X, g("golpe-hondo", 1.05), q(2061), .40); pon(X, g("aire-corto", .8), 2083, .26, -.3); pon(X, g("golpe-medio", .8), 2088, .30, -.25)
    for j in range(16): pon(X, g("chapoteo-1", 1.1 + .6 * rng.random(), 600), 2066 + 34 * rng.random(), .07 + .05 * rng.random(), 1.4 * rng.random() - .7)
    X *= np.interp(np.arange(L) / 800, [0, 2024.4, 2025, 2046, 2064, 2096, 2130], [0, 0, 1, 1, .72, .62, .8])[:, None]; E += X
    # 2100 · el «18»: seco, pesado y a compás
    pon(E, g("aire-medio", 1.1), 2097, .34); pon(E, g("portazo", 1.), 2099.6, .95, 0, False); pon(E, g("golpe-duro", .75), 2100, .60); pon(E, g("golpe-madera", .8), 2100, .55); pon(E, g("golpe-metal", .5), 2100, .22); pon(E, g("chapoteo-2", .8), 2102, .30)
    for j in range(8): pon(E, g("gotea", 1. + .25 * rng.random(), 200, 9000, .25), 2126 + 19 * j + 6 * rng.random(), .07, rng.random() - .5, False)
    fondo(E, "fuego", 2110, 2320, -40, 30, 60); F = np.zeros((L, 2)); pon(F, g("portazo", 1.), 2099.6, .95, 0, False); pon(F, g("golpe-duro", .75), 2100, .5); E += sala(B * .45 + X * .30 + F * .34)
    return E * np.interp(np.arange(L) / 800, [0, 2008, 2016, 2021.5, 2024.6, 2025], [1, 1, .62, .26, .22, 1])[:, None]      # el trueno se va, un respiro, y recién ahí revienta el agua: son dos golpes, no uno
HUNDE = [[0, 19000], [1875, 19000], [1905, 5200], [1950, 420], [1988, 190], [2024.6, 190], [2025.4, 1700], [2045, 3000], [2070, 7500], [2099.5, 15000], [2100, 19000]]      # por dónde se corta la canción, en Hz
NIVEL = [[0, .80], [120, .91], [1885, .91], [1925, .84], [1949.5, .78], [1952, .40], [1984, .36], [1988, .16], [2024.6, .16], [2025.4, 1.0], [2050, 1.05], [2099.5, 1.0], [2100, 1.04], [2172, .92], [2252, .92], [2325, 0]]
def musica():
    """No sube ni baja de golpe: se hunde como si se la tragara el agua (se le van los agudos desde 1875), queda latiendo abajo mientras cae la gota, calla con el rayo (1988), vuelve en 2025 CON la explosión, todavía
    bajo el agua, y se abre a medida que escurre. En 2100, el tiempo más fuerte de la canción, cae el «18» y ya está entera. La canción nunca se corta: siempre va en su lugar, así que el compás calza."""
    M = lee(RAIZ + "/assets/cenizas-44.mp3")[:L]; t = np.arange(L) / 800; fc = np.exp(np.interp(t, [k[0] for k in HUNDE], np.log([k[1] for k in HUNDE]))); a0, a1 = 1870 * 800, 2101 * 800; F = np.array([190, 420, 900, 2000, 4200, 9000, 19000.]); bandas = [M[a0 - 48000:a1] if c > 18000 else sosfilt(butter(4, c, fs=R, output="sos"), M[a0 - 48000:a1], axis=0) for c in F]
    bandas = [b[48000:] for b in bandas]; p = np.interp(np.log(fc[a0:a1]), np.log(F), np.arange(len(F))); Y = np.zeros((a1 - a0, 2))
    for i, b in enumerate(bandas): Y += b * np.clip(1 - np.abs(p - i), 0, 1)[:, None]
    M = M.copy(); M[a0:a1] = Y; m = np.interp(t, *np.array(NIVEL).T)
    for a, b, h in ((226, 322, .52), (322, 440, .30)): m *= 1 - h * np.clip(np.minimum((t - a) / 12, (b - t) / 14), 0, 1)
    for c, h, d in ((75, .38, 10), (750, .30, 12)): m *= 1 - h * np.exp(-np.maximum(0, t - c) / d) * (t >= c)      # la música cede un instante al golpe
    for a, b, h in ((1050, 1060, .62), (1200, 1214, .60), (1350, 1361, .62), (1441, 1458, .72)): m *= 1 - h * np.clip(np.minimum((t - a) / .4, (b - t) / .4), 0, 1)      # y la señal que se pierde se la lleva también a ella
    return M * m[:, None]
if __name__ == "__main__":
    M, E = musica(), efectos() * .72; P = np.max(np.abs(E)); d = M + E; m = pyloudnorm.Meter(R); alto = lambda d: 20 * np.log10(np.abs(resample_poly(d, 4, 1)).max()); G = np.ones(L)
    for _ in range(4): k = 10 ** ((-14 - m.integrated_loudness(d)) / 20); d = d * k; q = np.minimum(1, 10 ** (-1.7 / 20) / np.maximum(1e-9, np.abs(d).max(1))); q = gaussian_filter1d(minimum_filter1d(q, 480), 90); d = d * q[:, None]; G *= k * q
    wavfile.write(sys.argv[1], R, d.astype(np.float32)); print(dict(LUFS=round(float(m.integrated_loudness(d)), 2), dBTP=round(float(alto(d)), 2), segundos=len(d) / R, musica=round(float(m.integrated_loudness(M * G[:, None])), 1), efectos=round(float(m.integrated_loudness(E * G[:, None])), 1)))
    if len(sys.argv) > 2: wavfile.write(sys.argv[2], R, (E * G[:, None]).astype(np.float32)); wavfile.write(sys.argv[3], R, (M * G[:, None]).astype(np.float32))
