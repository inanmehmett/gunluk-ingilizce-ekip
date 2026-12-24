# Hikâye afişi (EWA'nın tek-içerik afişinden uyarlama, 24 Ara 2026). 1080x1920.
import sys,os,random
sys.path.insert(0,'../2026-12-24_carousel_eski-yilbasi')
from uret import font,up,sar,emoji,BG,PEACH,INK,LAB,ACC,OR,WHITE
from PIL import Image,ImageDraw,ImageFilter
W,H=1080,1920; X=90
APP='/mnt/user-data/uploads/Video-Kurgu/Uygulama görselleri/IMG_6701.PNG'
def ust(im,d,sticker):
    d.rectangle((0,0,W,920),fill=BG)
    # rozet + tür
    d.rounded_rectangle((X,250,X+300,312),radius=31,fill=INK); d.text((X+150,281),'KISA HİKÂYE',font=font(30,800),fill=WHITE,anchor='mm')
    d.rounded_rectangle((X+318,250,X+500,312),radius=31,fill=PEACH); d.text((X+409,281),'🎧 SESLİ'.replace('🎧 ',''),font=font(30,800),fill=INK,anchor='mm')
    f=font(112,900); y=430
    for s in ['“The Happy','Prince”']:
        tw=d.textlength(s,font=f); d.rectangle((X-12,y-34,X+tw+12,y+8),fill=PEACH); d.text((X,y),s,font=f,fill=INK,anchor='ls'); y+=122
    fs=font(50,600)
    for s in sar(d,'Hiç ağlamayan prens bir gece neden ağladı?',fs,W-2*X): d.text((X,y+20),s,font=fs,fill=INK,anchor='ls'); y+=66
    if sticker:
        sx,sy=X,y+50; txt='ŞİMDİ OKU'; ft=font(46,800); tw=d.textlength(txt,font=ft)
        d.rounded_rectangle((sx,sy,sx+tw+150,sy+96),radius=22,fill=WHITE,outline=(225,215,200),width=3)
        d.text((sx+34,sy+48),'🔗'.replace('🔗',''),font=ft,fill=ACC,anchor='lm')
        d.text((sx+40,sy+50),txt,font=ft,fill=ACC,anchor='lm'); emoji(im,'📖',int(sx+tw+95),sy+48,58)
        emoji(im,'👈',int(sx+tw+230),sy+48,96)
def gece(im):
    g=Image.new('RGB',(W,H-900)); gd=ImageDraw.Draw(g)
    for i in range(H-900):
        t=i/(H-900); c=tuple(int(a+(b-a)*t) for a,b in zip((24,34,66),(46,40,74))); gd.line((0,i,W,i),fill=c)
    random.seed(4)
    for _ in range(70):
        x,y=random.randint(0,W),random.randint(0,520); r=random.choice([1,1,2,2,3]); gd.ellipse((x-r,y-r,x+r,y+r),fill=(250,240,210))
    gd.ellipse((800,90,930,220),fill=(250,236,196))
    # çatılar
    pts=[(0,1020),(0,760),(90,760),(90,700),(150,650),(210,700),(210,780),(300,780),(300,720),(360,720),(360,800),(470,800),(470,740),(560,690),(650,740),(650,810),(760,810),(760,730),(830,730),(830,700),(870,700),(870,760),(960,760),(960,680),(1020,640),(1080,680),(1080,1020)]
    gd.polygon(pts,fill=(16,20,38))
    for (wx,wy) in [(120,720),(395,760),(520,770),(590,770),(890,780),(1000,720)]: gd.rectangle((wx,wy,wx+22,wy+30),fill=(240,190,100))
    # sütun + altın heykel ışığı
    glow=Image.new('L',(W,H-900),0); ImageDraw.Draw(glow).ellipse((330,170,750,590),fill=120); glow=glow.filter(ImageFilter.GaussianBlur(60))
    g.paste(Image.new('RGB',g.size,(240,190,90)),(0,0),glow)
    gd=ImageDraw.Draw(g); gd.rectangle((480,520,600,1020),fill=(36,38,60)); gd.rectangle((455,500,625,535),fill=(44,46,70))
    im.paste(g,(0,900))
    emoji(im,'👑',540,900+380,230); emoji(im,'💧',600,900+510,60); emoji(im,'🐦',780,900+330,120)
def app(im):
    d=ImageDraw.Draw(im); d.rectangle((0,900,W,H),fill=(238,226,210))
    ek=Image.open(APP).convert('RGB').crop((0,620,1170,1720)).resize((900,846),Image.LANCZOS)
    m=Image.new('L',ek.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,ek.width,ek.height),radius=40,fill=255)
    im.paste(ek,((W-900)//2,960),m)
def yap(ad,alt,sticker=True):
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im)
    (gece if alt=='gece' else app)(im); d=ImageDraw.Draw(im); ust(im,d,sticker)
    d.text((W-X,170),'@gunluk_ingilizce',font=font(28,600),fill=LAB,anchor='rs')
    im.save(ad)
yap('A_cizim.png','gece'); yap('B_uygulama.png','app')
yap('A_cizim_temiz.png','gece',False); yap('B_uygulama_temiz.png','app',False)
s=Image.new('RGB',(2*540+20,960),'white')
for j,f in enumerate(['A_cizim.png','B_uygulama.png']): s.paste(Image.open(f).resize((540,960)),(j*560,0))
s.save('karsilastirma.png')
