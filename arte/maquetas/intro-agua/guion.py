#!/usr/bin/env python3
"""El guion propuesto para la intro del agua (arte/ENCARGO-9.md) y la lámina de los verdes. `python3 guion.py` escribe las dos en arte/referencias/encargo-9/.
Los cuadros 2 y 3 son bocetos con formas simples: dicen qué se ve y dónde, no cómo se dibuja. El resto se arma con lo que ya está en el juego.
Ojo: `verdes` retrata los charcos ANTES de la B162; desde entonces ya tienen el verde del título (`verde.py`). Rehacerla los mostraría iguales, así que solo sale con `python3 guion.py verdes`."""
import io, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.abspath(AQUI + '/../../..'); sys.path.insert(0, RAIZ + '/pruebas'); SAL = RAIZ + '/arte/referencias/encargo-9/'
import ayuda
from PIL import Image
from playwright.sync_api import sync_playwright
V = ['#107300', '#33af09', '#73d811', '#a0ed19', '#d3fd4b']; TINTA = '#120a1c'
A = '/assets/intro/'; im = lambda f, x=0, y=0, w=1280, h=540, extra='': f'<image href="{A}{f}-01.webp" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="none" {extra}/>'
gota = lambda x, y, k=1: f'<path transform="translate({x} {y}) scale({k})" d="M0-26C9-9 14-2 14 7a14 14 0 0 1-28 0C-14-2-9-9 0-26Z" fill="{V[2]}" stroke="{TINTA}" stroke-width="4"/><ellipse cx="{x-4*k}" cy="{y+5*k}" rx="{3*k}" ry="{6*k}" fill="{V[4]}"/>'
def charco(x, y, w, h=None):
    h = h or w * .2
    return f'<path d="M{x-w} {y}C{x-w*.8} {y-h} {x-w*.3} {y-h*.5} {x} {y-h}S{x+w*.8} {y-h*.8} {x+w} {y}S{x+w*.2} {y+h} {x-w*.2} {y+h*.8}S{x-w*.9} {y+h*.7} {x-w} {y}Z" fill="{V[1]}" stroke="{V[0]}" stroke-width="5"/><path d="M{x-w*.6} {y-h*.1}q{w*.5}-{h*.6} {w*1.1} 0" fill="none" stroke="{V[3]}" stroke-width="{max(4,h*.22)}" stroke-linecap="round"/>'
def gente(x, y, k, txt=None, giro=0):
    c = f'<g transform="translate({x} {y}) scale({k})"><circle cy="-62" r="12" fill="{TINTA}"/><path d="M-18 0Q-20-46 0-48Q20-46 18 0Z" fill="{TINTA}"/>'
    if txt:
        an = 22 + max(map(len, txt)) * 13; al = 16 + 25 * len(txt)
        c += f'<path d="M10-40L14-104" stroke="#8a5a30" stroke-width="7"/><g transform="translate(14 {-104-al/2}) rotate({giro})"><rect x="{-an/2}" y="{-al/2}" width="{an}" height="{al}" fill="#d9ac72" stroke="{TINTA}" stroke-width="5"/>' + ''.join(f'<text y="{-al/2+27+25*i}" text-anchor="middle" font-size="20" fill="#3a1430">{t}</text>' for i, t in enumerate(txt)) + '</g>'
    return c + '</g>'
cometa = lambda x, y, g, k=1: f'<image href="{A}cometa-01.webp" x="{-75*k}" y="{-86*k}" width="{151*k}" height="{172*k}" transform="translate({x} {y}) rotate({g})"/>'
T1 = im('1-fondo') + im('tejados', 0, 278.4, 1280, 261.6)
rio1 = f'<path d="M1290 372C1120 366 1020 392 900 388S690 408 620 420L500 440L470 452C620 452 760 432 900 424S1130 420 1290 424Z" fill="{V[1]}" stroke="{V[0]}" stroke-width="6"/><path d="M1280 392C1110 388 1010 408 890 404S720 418 640 428" fill="none" stroke="{V[3]}" stroke-width="6"/>'
P2 = (im('1-fondo', -200, -120, 1680, 709) + f'<path d="M0 300V214h70v-36h84v60h60v-94h70v110h80v-44h70v66h560v-80h70v-46h76v80h60v-60h80v96h60V320H0Z" fill="#3b2350"/>'
      + f'<path d="M0 540V296L520 300 330 540Z" fill="#6b5a63"/><path d="M1280 540V296L760 300 950 540Z" fill="#574955"/>' + ''.join(f'<path d="M0 {330+45*i}L{500-38*i} {310+42*i}M1280 {330+45*i}L{780+38*i} {310+42*i}" stroke="{TINTA}" stroke-width="3" opacity=".6"/>' for i in range(5))
      + f'<path d="M520 300H760L980 540H300Z" fill="{V[1]}"/>' + ''.join(f'<path d="M{560-30*i} {325+42*i}q{70+20*i} {16+4*i} {150+55*i} 0" fill="none" stroke="{V[3] if i%2 else V[2]}" stroke-width="{6+4*i}" stroke-linecap="round"/>' for i in range(5))
      + f'<path d="M0 262H1280V300H0Z" fill="#241a33" stroke="{TINTA}" stroke-width="6"/><path d="M330 262Q640 130 950 262" fill="none" stroke="#241a33" stroke-width="16"/>' + ''.join(f'<path d="M{x} 262V{262-h}" stroke="#241a33" stroke-width="8"/>' for x, h in ((420, 40), (500, 62), (580, 72), (640, 74), (700, 72), (780, 62), (860, 40)))
      + gente(150, 262, 1.15, ['EL MAPOCHO', 'NO ES BASURERO'], -4) + gente(250, 262, 1) + gente(390, 262, 1.1) + gente(470, 262, 1.15, ['AGUA LIMPIA', '¡AHORA!'], 3) + gente(560, 262, 1) + gente(720, 262, 1.05) + gente(830, 262, 1.15, ['¿QUÉ LE ECHARON', 'AL RÍO?'], -3) + gente(930, 262, 1) + gente(1130, 262, 1.15, ['NI PARA EL MOTE', 'CON HUESILLO'], 4)
      + f'<path d="M1050 372h150v64h-150z" fill="#2c2536" stroke="{TINTA}" stroke-width="6"/><ellipse cx="1050" cy="404" rx="20" ry="34" fill="{V[0]}" stroke="{TINTA}" stroke-width="6"/><path d="M1046 384C960 384 930 440 905 540H985C990 470 1010 434 1050 428Z" fill="{V[2]}" stroke="{V[0]}" stroke-width="5"/>'
      + f'<g transform="translate(520 440) rotate(-14)"><rect x="-66" y="-42" width="132" height="84" rx="12" fill="#b3562a" stroke="{TINTA}" stroke-width="6"/><path d="M-26-42V42M30-42V42" stroke="{TINTA}" stroke-width="4"/><text x="2" y="10" text-anchor="middle" font-size="26" fill="#fff1d2">V-17</text></g>' + cometa(700, 420, 118, .8))
P3 = (im('2-fondo', -120, -60, 1536, 648, 'opacity=".55"') + '<rect width="1280" height="540" fill="#1b0f2c" opacity=".35"/>'
      + f'<path d="M700 540V360H1130V540Z" fill="#6d6470" stroke="{TINTA}" stroke-width="8"/><ellipse cx="915" cy="360" rx="250" ry="42" fill="#8f8592" stroke="{TINTA}" stroke-width="8"/><ellipse cx="915" cy="358" rx="196" ry="26" fill="{V[1]}" stroke="{V[0]}" stroke-width="5"/>'
      + f'<path d="M1010 340V210Q1010 160 950 160H880Q850 160 850 196V214H806V190Q806 116 880 116H960Q1054 116 1054 206V340Z" fill="#c08a3a" stroke="{TINTA}" stroke-width="8"/><path d="M905 116V84H955V116M880 76H980" stroke="{TINTA}" stroke-width="16" stroke-linecap="round"/>'
      + f'<path d="M812 214H846L850 352H806Z" fill="{V[2]}" stroke="{V[0]}" stroke-width="5"/><path d="M822 214H836V262H822Z" fill="#cdeeff"/>' + gota(780, 320, .8) + gota(876, 300, .7)
      + f'<path d="M0 540V330Q90 250 260 262L420 300Q520 330 560 540Z" fill="#e9dccb" stroke="{TINTA}" stroke-width="8"/><path d="M430 330L520 540H452L404 392Z" fill="#c02a2a" stroke="{TINTA}" stroke-width="6"/><path d="M400 300C330 200 400 90 520 96C640 100 690 170 716 236C730 262 722 286 700 292L650 340C600 372 470 380 400 300Z" fill="#e9b48a" stroke="{TINTA}" stroke-width="8"/><path d="M396 300C330 200 380 60 520 66C600 66 650 100 660 140C600 130 540 150 520 190C500 230 470 250 430 300Z" fill="{TINTA}"/><path d="M700 292Q760 296 806 300" stroke="{V[2]}" stroke-width="16" fill="none" stroke-linecap="round"/><path d="M470 356Q520 330 500 290M540 366Q560 330 590 322" stroke="{V[1]}" stroke-width="8" fill="none" stroke-linecap="round"/><path d="M590 214q26-14 48 2" stroke="{TINTA}" stroke-width="8" fill="none" stroke-linecap="round"/>')
P4 = im('2-fondo') + im('oficinista', 825.6, 240.4, 236.4, 299.6) + im('pareja', 304.8, 117.6, 621.6, 422.4) + im('quiosco') + gota(906, 318, .42) + gota(918, 346, .34) + charco(1010, 512, 130, 18)
P5 = f'<image href="/assets/portada-02.webp" x="0" y="-22" width="1280" height="720"/>' + f'<path d="M600 540C640 500 560 486 620 462S700 440 690 424" fill="none" stroke="{V[0]}" stroke-width="26" stroke-linecap="round"/><path d="M600 540C640 500 560 486 620 462S700 440 690 424" fill="none" stroke="{V[2]}" stroke-width="14" stroke-linecap="round"/>' + charco(800, 500, 110, 18)
E = [('elboris', '#a5523f'), ('papito', '#5d9b34'), ('eltono', '#4f9fd0'), ('falzate', '#7a4bc0'), ('lamami', '#3f9fa8')]
P6 = '<rect width="1280" height="540" fill="#0b0615"/>' + ''.join(f'<clipPath id="f{i}"><path d="M{-30+262*i+42} 0h262l-84 540h-262z"/></clipPath><g clip-path="url(#f{i})"><rect x="{-100+262*i}" width="440" height="540" fill="{c}"/><image href="/assets/p-{h}.webp" x="{-40+262*i}" y="50" width="340" height="560" preserveAspectRatio="xMidYMin slice"/></g><path d="M{-30+262*i+42} 0l-84 540" stroke="{TINTA}" stroke-width="7"/>' for i, (h, c) in enumerate(E))
Q = ['papito', 'eltono', 'falzate', 'lamami', 'lamon', 'soajane', 'tiaevelyn', 'pedrito', 'tatan']
P7 = im('4-fondo') + im('muro', 0, 125.6, 1280, 102.8) + charco(260, 470, 250, 34) + charco(820, 500, 330, 36) + charco(1130, 440, 140, 20) + ''.join(f'<image href="/assets/p-{h}.webp" x="{70+122*i}" y="{120 if i%2 else 170}" width="230" height="355" preserveAspectRatio="xMidYMax meet"/>' for i, h in sorted(enumerate(Q), key=lambda q: -(q[0] % 2)))
P8 = f'<image href="/assets/portada-02.webp" x="0" y="-22" width="1280" height="720" opacity=".55"/><image href="/assets/logo.webp" x="365" y="118" width="560" height="333"/>' + gota(455, 330, .9) + gota(612, 246, .7) + gota(640, 78, 1.5) + f'<path d="M600 128q-24-30-54-28M682 128q22-30 54-28M640 130v-14" stroke="{V[2]}" stroke-width="9" fill="none" stroke-linecap="round"/>'
C = [('1 · 17 SEP 2027', '1 compás · se retoca', 'Se corta el volantín. Entre los techos se ve el Mapocho, y ya viene verde.', T1 + rio1 + im('bandera', 27.9, 37, 1044, 264, 'clip-path="url(#b)"') .replace('/>', '/>') + cometa(1110, 120, 24)),
     ('2 · EL MAPOCHO', '2 compases · NUEVO', 'El volantín cae al agua. Arriba, la gente protesta. Nadie dice quién fue.', P2),
     ('3 · LA LLAVE', '1 compás · NUEVO', 'Alguien toma agua en la plaza. El chorro cambia de color y él también.', P3),
     ('4 · LA SELFIE', '1 compás · se retoca', 'Es el mismo oficinista. Todavía le gotea la boca.', P4),
     ('5 · LA ALAMEDA', '4 compases · se queda igual', 'El paneo y sus carteles no se tocan. En la portada, el verde corre por la calle.', P5),
     ('6 · LOS LUCHADORES', '2 compases · se queda igual', 'Lo arma el juego con todos los que se pueden elegir.', P6),
     ('7 · TODOS JUNTOS', '1 compás · se retoca', 'Pelean parados en el mismo líquido.', P7),
     ('8 · EL TÍTULO', 'cierra la música · NUEVO', 'Cae la última gota y de ahí salen las letras.', P8)]
CSS = "@font-face{font-family:Bu;src:url(/assets/bungee.ttf)}@font-face{font-family:Dm;src:url(/assets/dmsans-500.ttf)}*{box-sizing:border-box;margin:0}body{width:1800px;background:#120e23;color:#fff6e3;font:21px/1.35 Dm;padding:44px}h1{font:400 40px/1.1 Bu}h1+p{color:#c9c0da;margin:8px 0 28px}svg{display:block;width:100%;border:3px solid #000;font-family:Bu}h2{font:400 23px/1.2 Bu}"
def guion():
    c = ''.join(f'<div><svg viewBox="0 0 1280 540"><defs><clipPath id="b"><rect x="0" y="0" width="376" height="540"/></clipPath></defs>{d}</svg><h2>{a}</h2><small>{b}</small><p>{t}</p></div>' for a, b, t, d in C)
    return f'<style>{CSS}.g{{display:grid;grid-template-columns:repeat(3,1fr);gap:34px 26px}}h2{{margin-top:12px;color:{V[3]}}}small{{font-size:18px;color:#ffcf61}}.n{{align-self:center;padding:10px 20px;border-left:6px solid {V[2]}}}.n p{{margin:10px 0}}</style><h1>EL MISMO VERDE, DEL RÍO AL TÍTULO</h1><p>Guion propuesto para la intro · 18Z · 12 compases, 22,4 segundos. Los cuadros 2 y 3 son bocetos: dicen qué se ve, no cómo se dibuja.</p><div class="g">{c}<div class="n"><h2>LA IDEA</h2><p>Hoy la intro salta de una foto feliz a la ciudad en llamas y no dice por qué.</p><p>Con esto se entiende sin leer: algo cae al río, el agua llega a la llave, y quien la toma cambia.</p></div></div>'
def verdes():
    col = lambda l: ''.join(f'<i style="background:{q}"><b>{q}</b></i>' for q in l)
    fila = lambda t, s, img, l: f'<section><div class="f">{img}</div><div><h2>{t}</h2><p>{s}</p><div class="c">{col(l)}</div></div></section>'
    foto = lambda f, st: f'<img src="{f}" style="{st}">'
    return f'<style>{CSS}body{{width:1500px}}section{{display:grid;grid-template-columns:430px 1fr;gap:34px;align-items:center;padding:20px 0;border-top:2px solid #3a3052}}.f{{height:180px;display:flex;align-items:center;justify-content:center;overflow:hidden;background:#3a3052}}.c{{display:grid;grid-template-columns:repeat(5,1fr);margin-top:12px}}.c i{{height:76px;font-style:normal;display:flex;align-items:end;justify-content:center;padding-bottom:6px}}.c b{{font:400 15px Bu;background:#120e23;padding:2px 7px}}section p{{color:#c9c0da}}</style><h1>UN SOLO VERDE</h1><p>Los tonos salen medidos de cada dibujo, de la sombra al brillo.</p>' + fila('La palabra ZOMBIES: esta es la pauta', 'Verde limpio. Todo el líquido del juego va con estos cinco tonos.', foto('/assets/logo.webp', 'height:290px;margin-top:80px'), V) + fila('Los charcos de hoy', 'Se van al amarillo.', foto('/assets/v17-01.webp', 'width:1000px;margin:430px 0 0 560px'), ['#214300', '#597f00', '#83a301', '#c4da1d', '#f6fb4f']) + fila('Las alcantarillas de hoy', 'Se van al oliva y se pierden en el asfalto.', foto('/assets/alcantarilla-01.webp', 'width:900px;margin:100px 0 0 420px'), ['#303b03', '#535e16', '#7f9123', '#aebc42', '#e2ed4b'])
if __name__ == '__main__':
    os.makedirs(SAL, exist_ok=True)
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=ayuda.chromium_path(), args=['--no-sandbox']); u = ayuda.servidor()
        for n, h, w in [('verdes', verdes(), 1500)] if 'verdes' in sys.argv else [('guion', guion(), 1800)]:
            p = b.new_page(viewport={'width': w, 'height': 600}); mal = []; p.on('requestfailed', lambda r: mal.append(r.url)); p.on('response', lambda r: r.status > 399 and mal.append(r.url)); p.goto(u.replace('inicio.html','') + 'manifest.json')
            p.evaluate("h=>{document.documentElement.innerHTML='<head><base href=\"/\"></head><body></body>';document.body.innerHTML=h}", h); p.wait_for_load_state('networkidle'); p.evaluate('document.fonts.ready'); p.wait_for_timeout(600)
            Image.open(io.BytesIO(p.screenshot(full_page=True))).convert('RGB').save(SAL + n + '.webp', quality=88); print(n, mal)
        b.close()
