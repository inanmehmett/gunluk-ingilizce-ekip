from lib import *
import sys
def gun(n):
    im,d=canvas()
    c(d,"ARALIK · GÜN",420,font(44,700),GR)
    runs(d,[(str(n),OR),(" / 31",INK)],500,font(210,800))
    # 31 nokta: 8x4 ızgara
    r=22; gap=74; cols=8; x0=(W-(cols-1)*gap)/2; y0=900
    for i in range(31):
        cx=x0+(i%cols)*gap; cy=y0+(i//cols)*gap
        if i<n-1: d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=OR)
        elif i==n-1:
            d.ellipse([cx-r-8,cy-r-8,cx+r+8,cy+r+8],outline=OR,width=5); d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=OR)
        else: d.ellipse([cx-r,cy-r,cx+r,cy+r],outline=DOT,width=5)
    c(d,"Bugünün hikâyesi hazır.",1250,font(66,700),INK)
    c(d,"10 dakikan var mı?",1350,font(52,600),GR)
    im.save(f'gun_{n:02d}.png')
for n in range(2,8): gun(n)
