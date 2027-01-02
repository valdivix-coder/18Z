"""Marioneta ligera (B180): un solo cuerpo, el de la guardia, y encima el brazo que actua.

Sirve cuando el saludo aprobado repite la postura de la guardia. El brazo es una pieza entera que se
dobla por el codo y la muñeca; a mitad de camino cambia de dibujo con las articulaciones en el mismo
lugar. La cara cambia por dentro de su contorno: el pelo, el sombrero y el cuello no se cortan."""
from motor import *

SELECTOR = 'assets/selector/'


def guardia_de(i):
    v = SELECTOR + f'p-{i}-01.webp'
    return centrar(leer(v if os.path.exists(os.path.join(RAIZ, v)) else f'assets/p-{i}.webp'))


def saludo_de(i): return centrar(leer(SELECTOR + f'saludo-{i}-01.webp'))


def gesto_de(i, k): return sin_fondo(leer(f'arte/entregas/{i}/gestos.png')[:, 512 * k:512 * k + 512])


def _c(p): return np.array(p, float)[..., 0] + 1j * np.array(p, float)[..., 1]


class Brazo:
    """`pts`: [hombro alto, hombro bajo, codo, ..., mano, punta], emparejados entre los dos dibujos.
    `manga`: indices que cuelgan del hombro; el resto gira alrededor del codo. `muneca`: indice del
    punto sobre el que juega la mano con la curva `ola` (grados)."""
    def __init__(self, G, S, g, s, codo, mano, cambia, manga=(), muneca=None, ola=None, sin_blanco=False, yema=None, franja=13):
        self.poli_g, self.pg = g
        self.poli_s, self.ps = s
        self.codo, self.mano, self.cambia, self.manga, self.muneca, self.ola = codo, mano, cambia, manga, muneca, ola
        self.franja = franja
        self.g, self.s = recorta(G, self.poli_g), recorta(S, self.poli_s)
        if sin_blanco: self.g, self.s = sin_blancos(self.g, sin_blanco), sin_blancos(self.s, sin_blanco)

        if yema:                                       # donde el dedo toca otra cosa dibujada, solo piel y su linea
            x0, y0, x1, y1 = yema
            m = np.ones((N, N), np.float32)
            p = cv2.morphologyEx((piel(self.s) > .5).astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5)))
            m[y0:y1, x0:x1] = cv2.dilate(p.astype(np.float32), np.ones((7, 7)))[y0:y1, x0:x1]
            self.s = self.s * cv2.GaussianBlur(m, (0, 0), .8)[..., None]

    def hueco(self):
        """Lo que hay que borrar del cuerpo. Junto al hombro queda una franja para que no se abra una ranura."""
        m = cv2.dilate(contorno(self.poli_g, borde=1.), np.ones((5, 5)))
        a, b = np.array(self.pg[0], float), np.array(self.pg[1], float)
        yy, xx = np.mgrid[0:N, 0:N]
        u = np.clip(((xx - a[0]) * (b - a)[0] + (yy - a[1]) * (b - a)[1]) / ((b - a) @ (b - a)), 0, 1)
        d = np.hypot(xx - a[0] - u * (b - a)[0], yy - a[1] - u * (b - a)[1])
        return m * np.clip((d - self.franja) / 2, 0, 1).astype(np.float32)

    def puntos(self, t):
        """Donde van las articulaciones. Giran y se acortan: la mano describe un arco, no una recta."""
        g, s = _c(self.pg), _c(self.ps)
        wc, wm = float(self.codo(t)), float(self.mano(t))
        q = g * (1 - wc) + s * wc
        h = q[0]
        gira = lambda a, b, w: a * np.exp(w * (np.log(np.abs(b / a)) + 1j * np.angle(b / a)))
        q[2] = h + gira(g[2] - g[0], s[2] - s[0], wc)
        for k in range(3, len(g)):
            o, w = (0, wc) if k in self.manga else (2, wm)
            q[k] = q[o] + gira(g[k] - g[o], s[k] - s[o], w)
        if self.ola is not None:
            r = np.exp(1j * np.deg2rad(float(self.ola(t))))
            for k in range(self.muneca + 1, len(g)): q[k] = q[self.muneca] + (q[k] - q[self.muneca]) * r
        return np.stack([q.real, q.imag], -1)

    def pinta(self, o, t, lleva):
        q = self.puntos(t)
        mueve_h = lleva(q[0]) - q[0]
        q = q + mueve_h
        sobre(o, malla(self.g, self.pg, q) if t < self.cambia else malla(self.s, self.ps, q))


def sin_blancos(a, caja):
    """Un recorte blanco que quedo entre el brazo y el cuerpo en la ilustracion: se vuelve aire."""
    x0, y0, x1, y1 = caja
    c = a[..., :3].min(-1) > .72
    m = np.zeros((N, N), np.uint8); m[y0:y1, x0:x1] = c[y0:y1, x0:x1]
    return a * (1 - cv2.GaussianBlur(cv2.dilate(m, np.ones((7, 7))).astype(np.float32), (0, 0), .7))[..., None]


class Ligera:
    def __init__(self, i, cuello, rg, rs, cara, caras, brazos, cadera, torso, testa, ladeo, mira, reloj=1.,
                 aire=(0, -4), zonas=(), pelo=(), vuela=None, debajo=(), suelta=None, espejo=None, fuera=None):
        """`caras`: [(ms, origen, rasgos)], origen 'G', 'S' o un cuadro de gestos."""
        self.i, self.cuello, self.reloj, self.aire = i, np.array(cuello, float), reloj, aire
        self.G, self.S = guardia_de(i), saludo_de(i)
        self.rg, self.rs = np.array(rg, float), np.array(rs, float)
        self.poli, self.caras = cara, caras
        self.hacer = brazos
        self.cadera, self.torso, self.testa, self.ladeo, self.mira = cadera, torso, testa, ladeo, mira
        self.zonas, self.debajo = zonas, debajo
        self.pelo, self.vuela = np.array(pelo, float).reshape(-1, 3), vuela
        self.suelta = suelta        # (contorno, pivote, desplazamiento, giro): pieza rigida que va detras
        self.espejo = espejo        # (puntos de un lado, del otro, contorno, lo que no se refleja)
        self.fuera = fuera          # tela de la guardia que en el saludo queda detras del codo
        self.listo = False

    def prepara(self):
        G, S = self.G, self.S
        self.brazos = self.hacer(G, S)
        h = np.max([b.hueco() for b in self.brazos], 0)
        ms = np.max([contorno(b.poli_s, borde=1.) for b in self.brazos], 0)
        limpio = quita(S, cv2.dilate(ms, np.ones((7, 7))))
        base = np.zeros_like(G)
        for pts, color in self.debajo: sobre(base, piel_plana(pts, color))
        b = entera(quita(G, h), 2)
        if self.espejo:
            de, a, pts, no = self.espejo
            e = cose(quita(G, contorno(no)), no)
            sobre(base, malla(cv2.flip(e, 1), [(N - 1 - x, y) for x, y in de], a) * contorno(pts)[..., None])
        f = entera(limpio) * (cv2.dilate(h, np.ones((5, 5))) * (G[..., 3] > .5))[..., None]
        b = sobre(sobre(base, f), b)
        if self.fuera: b = quita(b, contorno(self.fuera))
        b = entera(b, 3)
        for z in self.zonas: b = cose(b, z)
        if self.suelta:
            a = contorno(self.suelta[0], borde=1.)
            self.pieza, b = G * a[..., None], entera(quita(b, a), 3)
        m = contorno(self.poli, borde=1.2)[..., None]
        self.cuerpos = []
        for t, origen, r in self.caras:
            if isinstance(origen, str) and origen == 'G': self.cuerpos.append((t, b)); continue
            src = S if isinstance(origen, str) else origen
            c = malla(src, r, self.rg)
            if not isinstance(origen, str): c = tono_piel(c * m, G, contorno(self.poli), .85)
            self.cuerpos.append((t, sobre(b.copy(), c * (m if isinstance(origen, str) else 1))))
        # apoyos del cuerpo: una red pareja dentro de la figura, sin la cabeza
        y, x = np.mgrid[self.cuello[1] + 25:N - 70:70, 120:800:75]
        p = np.stack([x.ravel(), y.ravel()], -1)
        d = cv2.dilate(b[..., 3], np.ones((41, 41))) > .5
        p = p[d[p[:, 1].astype(int), p[:, 0].astype(int)]]
        pies = np.array([(x, y) for y in (845, 872, 893) for x in range(120, 800, 45) if d[y, x]], float)
        self.p = np.vstack([pies, p, self.pelo[:, :2], self.rg])
        self.k = len(pies), len(pies) + len(p), len(pies) + len(p) + len(self.pelo)
        self.listo = True

    def red(self, t, aire):
        a, b, c = self.k
        q = self.p.copy()
        y = self.p[:, 1]
        baja = np.clip((845 - y) / 360, 0, 1)
        alto = np.clip((520 - y) / 300, 0, 1); alto = alto * alto * (3 - 2 * alto)
        tr = self.torso(t) + aire * np.array(self.aire)
        mov = baja[:, None] * self.cadera(t) + alto[:, None] * tr
        q[a:c] += mov[a:c]
        if self.vuela is not None: q[b:c] += self.pelo[:, 2:] * self.vuela(t)
        w = float(self.mira(t))
        r = self.rg * (1 - w) + self.rs * w
        pie = self.cuello + self.cadera(t) * np.clip((845 - self.cuello[1]) / 360, 0, 1) + tr
        H = giro(self.cuello, pie + self.testa(t), self.ladeo(t))
        q[c:] = (H[:, :2] @ r.T).T + H[:, 2]
        return q

    def cuadro(self, t):
        if not self.listo: self.prepara()
        aire = float(respiro(t))
        t = t * self.reloj
        q = self.red(t, aire)
        fig = [b for c, b in self.cuerpos if t >= c][-1]
        o = malla(fig, self.p, q)
        if self.suelta:
            _, piv, d, r = self.suelta
            o = sobre(rigida(self.pieza, giro(piv, np.array(piv, float) + d(t), r(t))), o)
        lleva = lambda z: mueve(z, self.p, q)[0]
        for b in self.brazos: b.pinta(o, t, lleva)
        return o


def llega(a, prep=.12, pasa=.06, parte=0, suelta=.28):
    """0 en guardia, 1 en el saludo: toma impulso al reves, se pasa apenas y se asienta a los `a` + 170 ms."""
    return clave((0, 0), (parte + 1, 0), (parte + suelta * (a - parte), -prep), (a, 1 + pasa), (a + 85, 1 - pasa * .5), (a + 170, 1))
