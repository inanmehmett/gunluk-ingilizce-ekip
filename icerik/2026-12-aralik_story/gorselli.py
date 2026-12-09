from lib import *
import calendar, os
# BUGUN: hikâyenin paylaşılacağı Aralık günü (Mehmet 10 Ara: "31 gün hikâyesinde gün düzeltmesi yap"). Kalan gün bugünü de sayar.
BUGUN=int(os.environ.get('BUGUN','1')); KALAN=31-BUGUN+1
# ---------- 1: takvim ----------
im,d=canvas(0)
c(d,"2026 bitmeden",300,font(76,600),INK)
c(d,f"{KALAN} gün.",400,font(200,800),OR)
bx=[110,690,970,1330]; shadow(im,bx,40); d.rounded_rectangle(bx,40,fill=CARD)
c(d,"ARALIK",730,font(42,700),OR)
hd=["Pt","Sa","Ça","Pe","Cu","Ct","Pz"]; cw=(bx[2]-bx[0]-60)/7; x0=bx[0]+30
for i,h in enumerate(hd): d.text((x0+cw*i+cw/2,810),h,font=font(32,600),fill=GR,anchor='mm')
first=calendar.weekday(2026,12,1); r=0; col=first
for day in range(1,32):
    cx=x0+cw*col+cw/2; cy=880+r*86
    if day==BUGUN:
        d.ellipse([cx-38,cy-38,cx+38,cy+38],fill=OR); d.text((cx,cy),str(day),font=font(38,800),fill=(255,255,255),anchor='mm')
    elif day<BUGUN:
        d.text((cx,cy),str(day),font=font(36,500),fill=DOT,anchor='mm')
    else:
        d.text((cx,cy),str(day),font=font(36,500),fill=INK if day!=31 else OR,anchor='mm')
    if day==31: d.ellipse([cx-38,cy-38,cx+38,cy+38],outline=OR,width=4)
    col+=1
    if col==7: col=0; r+=1
c(d,"Bu sefer erteleme.",1400,font(62,650),INK)
im.save('g1_takvim.png')
# ---------- 2: telefon ----------
im,d=canvas(1)
c(d,"Günde sadece",270,font(76,600),INK)
c(d,"10 dakika.",370,font(170,800),OR)
runs(d,[("Oku",INK),("  •  ",OR),("Dinle",INK),("  •  ",OR),("Kelime öğren",INK)],590,font(50,600))
scr=Image.open(OKUMA).convert('RGB')
pb=phone(im,scr,280,690,520)
d=ImageDraw.Draw(im)
px,py=pb[2]-60,pb[1]+120; f=font(46,800)
t="⏱ 10:00"; t="10:00"; tw=d.textlength(t,font=f)
d.rounded_rectangle([px-tw/2-74,py-44,px+tw/2+34,py+44],44,fill=OR)
d.ellipse([px-tw/2-58,py-20,px-tw/2-18,py+20],outline=(255,255,255),width=5)
d.line([px-tw/2-38,py,px-tw/2-38,py-12],fill=(255,255,255),width=5)
d.text((px+ -tw/2+ (tw)/2 + 2,py),t,font=f,fill=(255,255,255),anchor='mm')
im.save('g2_telefon.png')
# ---------- 3: önce / sonra ----------
TXT="One night a little swallow flew over the roofs. His friends had left for the warm south six weeks before. He had stayed behind, because he loved a reed that grew by the river."
HARD={"swallow","roofs.","friends","warm","south","weeks","stayed","behind,","loved","reed","grew","river."}
HL={"swallow","stayed","behind,","reed"}
def para(im,box,mode):
    d=ImageDraw.Draw(im); f=font(44,450,12); x0,y0,x1=box[0]+50,box[1]+120,box[2]-50
    blur=Image.new('RGBA',im.size,(0,0,0,0)); bd=ImageDraw.Draw(blur)
    x,y=x0,y0; sp=d.textlength(" ",font=f); lh=66
    for w in TXT.split():
        ww=d.textlength(w,font=f)
        if x+ww>x1: x=x0; y+=lh
        if mode=='once' and w in HARD:
            bd.text((x,y),w,font=f,fill=(120,105,95,255))
        else:
            if mode=='sonra' and w in HL: d.rounded_rectangle([x-6,y+4,x+ww+6,y+58],10,fill=PE)
            d.text((x,y),w,font=f,fill=INK if mode=='sonra' else (95,85,78))
        x+=ww+sp
    if mode=='once':
        blur=blur.filter(ImageFilter.GaussianBlur(9)); im.paste(blur,(0,0),blur)
im,d=canvas(2)
c(d,"Aynı sayfa.",250,font(96,800),INK)
c(d,f"{KALAN} gün arayla.",370,font(56,600),OR)
for box,lab,mode in [([90,470,990,950],f"{BUGUN} ARALIK","once"),([90,1000,990,1480],"31 ARALIK","sonra")]:
    shadow(im,box,36); d.rounded_rectangle(box,36,fill=CARD)
    d.text((box[0]+50,box[1]+50),lab,font=font(36,700),fill=GR if mode=='once' else OR)
    para(im,box,mode); d=ImageDraw.Draw(im)
f=font(58,700); t="Yeni yıla bir adım önde gir."; w=d.textlength(t,font=f)
d.rectangle([(W-w)/2-14,1602,(W+w)/2+14,1650],fill=PE); c(d,t,1570,f,INK)
im.save('g3_once_sonra.png')
a=[Image.open(p) for p in ['g1_takvim.png','g2_telefon.png','g3_once_sonra.png']]
s=Image.new('RGB',(1080*3+40,1920),(255,255,255))
for i,x in enumerate(a): s.paste(x,(i*1100,0))
s.resize((s.width//3,640)).save('g_sheet.jpg',quality=90)
