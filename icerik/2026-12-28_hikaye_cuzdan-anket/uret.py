# "Cüzdan" anketli hikâye, 2 gün 5 kare (Mehmet onayı 24 Ara 19:48). 1080x1920; üst 250 ve alt 340 px boş.
import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','2026-12-24_carousel_eski-yilbasi'))
from uret import font,sar,emoji,BG,PEACH,INK,LAB,ACC
from PIL import Image,ImageDraw
W,H,X=1080,1920,100
def yeni():
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im)
    d.text((X,1560),'@gunluk_ingilizce',font=font(30,500),fill=LAB,anchor='ls'); return im,d
def yaz(d,t,y,sz,w=900,renk=INK,ara=1.28,vurgu=False):
    f=font(sz,w)
    for s in sar(d,t,f,W-2*X):
        if vurgu: d.rectangle((X-14,y-int(sz*.3),X+d.textlength(s,font=f)+14,y+int(sz*.08)),fill=PEACH)
        d.text((X,y),s,font=f,fill=renk,anchor='ls'); y+=int(sz*ara)
    return y
im,d=yeni(); emoji(im,'📱',X+75,370,150); y=560
for i,s in enumerate(['My friend never answers my calls.','I called him five times yesterday.','Nothing.','Then I sent him a message.','He called me back in two seconds.']):
    y=yaz(d,s,y,66,800 if i==4 else 600,vurgu=(i==4))+38
im.save('1gun_1_hikaye.png')
im,d=yeni(); emoji(im,'🤔',X+75,400,150); y=yaz(d,'Sence ne yazdım?',620,112,vurgu=True); im.save('1gun_2_anket.png')
im,d=yeni(); emoji(im,'😄',X+75,390,150); yaz(d,'Dünkü mesajın cevabı:',555,48,600,ACC); y=yaz(d,'“I found your wallet.”',680,112,vurgu=True)
yaz(d,'“Cüzdanını buldum.”',y+30,56,500,LAB); im.save('2gun_1_sonuc.png')
im,d=yeni(); emoji(im,'📞',X+75,440,150); y=yaz(d,'call back',660,140,vurgu=True); y=yaz(d,'geri aramak',y-40,60,700)
y=yaz(d,'He called me back.',y+110,64,700); yaz(d,'Beni geri aradı.',y+5,52,450,LAB); im.save('2gun_2_kelime.png')
im,d=yeni(); emoji(im,'📖',X+75,440,150); yaz(d,'Böyle kısa hikâyeler okumak ister misin?',650,100,vurgu=True); im.save('2gun_3_uygulama.png')
fs=['1gun_1_hikaye','1gun_2_anket','2gun_1_sonuc','2gun_2_kelime','2gun_3_uygulama']
s=Image.new('RGB',(5*360+40,640),'gray')
for j,f in enumerate(fs): s.paste(Image.open(f+'.png').resize((360,640)),(j*370,0))
s.save('sheet.png')
