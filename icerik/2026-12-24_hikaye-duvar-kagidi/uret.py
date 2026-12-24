# Kilit ekranı İngilizcesi (Headspace "Wallpapers" kurgusundan uyarlama, 24 Ara 2026). 1080x1920.
import sys
sys.path.insert(0,'../2026-12-24_carousel_eski-yilbasi')
from uret import font,sar,emoji,BG,PEACH,INK,LAB,ACC,WHITE
from PIL import Image,ImageDraw
W,H=1080,1920
def giris(ad):
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im)
    emoji(im,'📱',W//2,640,200)
    f=font(84,900); y=900
    for s in ['Kilit ekranına','bir İngilizce','cümle?']:
        d.text((W//2,y),s,font=f,fill=INK,anchor='ms'); y+=100
    y+=40
    for s in sar(d,'Sonraki karelerin ekran görüntüsünü al, birini duvar kâğıdı yap. Her kilit açışında bir kez okursun.',font(46,500),W-220):
        d.text((W//2,y),s,font=font(46,500),fill=INK,anchor='ms'); y+=64
    d.text((W//2,y+80),'Kaydır →',font=font(46,800),fill=ACC,anchor='ms')
    im.save(ad)
def kagit(ad,bg,fg,vurgu,alt_renk,en,tr):
    im=Image.new('RGB',(W,H),bg); d=ImageDraw.Draw(im)
    # saat alanı (üst ~%35) boş
    f=font(108,900); sat=sar(d,en,f,W-200); y=1060-len(sat)*62
    for s in sat:
        tw=d.textlength(s,font=f)
        if vurgu: d.rectangle(((W-tw)/2-14,y-40,(W+tw)/2+14,y+10),fill=vurgu)
        d.text((W//2,y),s,font=f,fill=fg,anchor='ms'); y+=128
    d.rectangle((W//2-45,y+10,W//2+45,y+16),fill=ACC if vurgu else alt_renk)
    d.text((W//2,y+100),tr,font=font(46,500),fill=alt_renk,anchor='ms')
    d.text((W//2,1640),'@gunluk_ingilizce',font=font(28,600),fill=alt_renk,anchor='ms')
    im.save(ad)
giris('01_giris.png')
kagit('02_little_by_little.png',BG,INK,PEACH,LAB,'Little by little.','Azar azar.')
kagit('03_one_page_a_day.png',(30,36,60),(250,236,196),None,(190,180,160),'One page a day.','Günde bir sayfa.')
kagit('04_start_where_you_are.png',PEACH,INK,None,(120,90,60),'Start where you are.','Olduğun yerden başla.')
from PIL import Image as I
s=I.new('RGB',(4*360+30,640),'white')
for j,f in enumerate(['01_giris.png','02_little_by_little.png','03_one_page_a_day.png','04_start_where_you_are.png']): s.paste(I.open(f).resize((360,640)),(j*370,0))
s.save('sheet.png')
