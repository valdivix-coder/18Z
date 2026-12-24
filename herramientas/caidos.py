from PIL import Image, ImageDraw
import numpy as np
R='/home/user/18z/'
def saca(n,i):
    im=Image.open(R+f'assets/{n}-01.webp').convert('RGBA'); c=im.crop((i%3*384,i//3*384,i%3*384+384,i//3*384+384)); a=np.array(c); a[a[...,3]<40]=0; c=Image.fromarray(a); return c.crop(c.getbbox())
OJOS={'conductor':[(90,66,8,(196,188,82)),(108,67,8,(196,188,82))],'rapero':[(142,22,8,(150,176,90)),(160,27,9,(160,186,98))]}
hoja=Image.new('RGBA',(800,220)); x=0
for n,ang in (('conductor',90),('rapero',90)):
    c=saca(n,2); k=3; g=c.resize((c.width*k,c.height*k),Image.LANCZOS); d=ImageDraw.Draw(g)
    for u,v,r,col in OJOS[n]:
        d.ellipse([(u-r)*k,(v-r*.8)*k,(u+r)*k,(v+r*.8)*k],fill=col+(255,)); d.arc([(u-r*.8)*k,(v-r*.7)*k,(u+r*.8)*k,(v+r*.6)*k],10,170,fill=(28,18,26,255),width=7)
    # tendido de espaldas: la cabeza a la izquierda; el piso se ve en escorzo, asi que el alto se achica
    g=g.rotate(ang,expand=True,resample=Image.BICUBIC); w=g.width//k; g=g.resize((w,int(g.height/k*.56)),Image.LANCZOS); g=g.crop(g.getbbox()); print(n,g.size)
    hoja.alpha_composite(g,(x+(400-g.width)//2,200-g.height)); x+=400
hoja.save(R+'assets/caidos-01.webp',quality=92,method=6,exact=False)
b=Image.new('RGBA',(800,220),(60,55,80,255));b.alpha_composite(hoja);b.resize((1600,440)).save('/tmp/claude-0/s/910221120451/scratchpad/cai.png')
