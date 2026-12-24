# Krem tasarım v2 (24 Ara 2026, rubrik sonrası): emoji çizim, ortalanmış blok, örnek sözün altında,
# rozet, köprü madde + uygulama kartı (TurkishDictionary iş birliği kurgusundan).
import os,sys
from PIL import Image, ImageDraw, ImageFont
W,H=1080,1350; X=96
BG=(250,243,234); PEACH=(249,215,174); INK=(28,28,28); LAB=(150,135,118); WHITE=(255,255,255); ACC=(196,86,44); OR=(240,138,36)
FONT=os.environ.get('LITERATA','/home/claude/fonts/dl/Literata.ttf'); EMO='/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf'
APP='/mnt/user-data/uploads/Video-Kurgu/Uygulama görselleri/IMG_6700.PNG'
OUT=sys.argv[1] if len(sys.argv)>1 else '.'
def font(sz,w):
    f=ImageFont.truetype(FONT,sz); f.set_variation_by_axes([w if a['name']==b'Weight' else (36 if a['name']==b'Optical size' else a['default']) for a in f.get_variation_axes()]); return f
def up(s): return s.replace('i','İ').replace('ı','I').upper()
def sar(d,t,f,mw):
    o=[];c=''
    for k in t.split():
        y=(c+' '+k).strip()
        if d.textlength(y,font=f)<=mw: c=y
        else: o.append(c);c=k
    o.append(c);return o
def emoji(im,ch,cx,cy,size):
    f=ImageFont.truetype(EMO,109); t=Image.new('RGBA',(160,160),(0,0,0,0)); ImageDraw.Draw(t).text((80,80),ch,font=f,embedded_color=True,anchor='mm')
    t=t.crop(t.getbbox()).resize((size,size),Image.LANCZOS); im.paste(t,(cx-size//2,cy-size//2),t)
def rozet(d):
    cx,cy,r=W-X-46,H-104,50
    d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=OR); f=font(15,800)
    d.text((cx,cy-10),'DAILY',font=f,fill=WHITE,anchor='mm'); d.text((cx,cy+11),'ENGLISH',font=f,fill=WHITE,anchor='mm')
def cerceve(d,etiket,no,top):
    d.text((X,140),up(etiket),font=font(32,650),fill=ACC,anchor='ls')
    if no: d.text((W-X,140),f'{no}/{top}',font=font(30,500),fill=LAB,anchor='rs')
    d.text((X,H-92),'@gunluk_ingilizce',font=font(30,500),fill=LAB,anchor='ls'); rozet(d)
def vurgulu(d,t,x,y,f,vurgu=PEACH):
    tw=d.textlength(t,font=f); sz=f.size
    d.rectangle((x-14,y-int(sz*0.30),x+tw+14,y+int(sz*0.07)),fill=vurgu); d.text((x,y),t,font=f,fill=INK,anchor='ls')
def kutu(d,y,ust,alt,renk=ACC):
    fa,fb=font(42,700),font(36,400); A=sar(d,ust,fa,W-2*X-80); B=sar(d,alt,fb,W-2*X-80)
    h=42+len(A)*58+len(B)*50+24
    d.rounded_rectangle((X,y,W-X,y+h),radius=24,fill=WHITE); d.rectangle((X,y+24,X+8,y+h-24),fill=renk)
    yy=y+42+38
    for s in A: d.text((X+40,yy),s,font=fa,fill=INK,anchor='ls'); yy+=58
    for s in B: d.text((X+40,yy+2),s,font=fb,fill=LAB,anchor='ls'); yy+=50
    return y+h
def madde(yol,etiket,no,top,emo,soz,tur,anlam,tanim,ornek,ornek_tr):
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im); cerceve(d,etiket,no,top)
    # blok yüksekliğini önce ölç, sonra dikey ortala
    fs=font(150,900)
    while d.textlength(soz,font=fs)>W-2*X-20: fs=font(fs.size-6,900)
    ft=font(54,500); T=sar(d,tanim,ft,W-2*X)
    fa,fb=font(42,700),font(36,400); kh=42+len(sar(d,'“'+ornek+'”',fa,W-2*X-80))*58+len(sar(d,ornek_tr,fb,W-2*X-80))*50+24
    blok=170+fs.size+70+60+len(T)*74+60+kh
    y0=max(250,(H-blok)//2+60)
    emoji(im,emo,X+75,y0+70,140)
    y=y0+170+fs.size*0.78; y=int(y); vurgulu(d,soz,X,y,fs)
    y+=70; f1=font(40,500); d.text((X,y),f'({tur})',font=f1,fill=LAB,anchor='ls'); d.text((X+d.textlength(f'({tur}) ',font=f1),y),anlam,font=font(40,800),fill=INK,anchor='ls')
    y+=48; d.rectangle((X,y,X+80,y+5),fill=ACC); y+=80
    for s in T: d.text((X,y),s,font=ft,fill=INK,anchor='ls'); y+=74
    kutu(d,y-10,'“'+ornek+'”',ornek_tr); im.save(yol)
def kapak(yol,emo,baslik,alt):
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im); cerceve(d,'Günlük İngilizce',None,None)
    emoji(im,emo,X+95,380,190)
    f=font(140,900); y=640
    for s in baslik.split('|'): vurgulu(d,s,X,y,f); y+=158
    d.rectangle((X,y-40,X+90,y-34),fill=ACC); y+=40
    for s in sar(d,alt,font(52,500),W-2*X): d.text((X,y),s,font=font(52,500),fill=INK,anchor='ls'); y+=72
    d.text((X,H-180),'Kaydır →',font=font(40,700),fill=INK,anchor='ls'); im.save(yol)
def uygulama(yol,etiket,no,top,baslik,satir):
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im); cerceve(d,etiket,no,top)
    ek=Image.open(APP).convert('RGB'); ek=ek.crop((0,330,1170,1330)).resize((480,410),Image.LANCZOS)
    m=Image.new('L',ek.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,ek.width,ek.height),radius=28,fill=255)
    sx=W-X-ek.width; sy=190; d.rounded_rectangle((sx-6,sy-6,sx+ek.width+6,sy+ek.height+6),radius=32,fill=(232,220,204)); im.paste(ek,(sx,sy),m)
    y=700; f=font(80,900)
    for s in baslik.split('|'): vurgulu(d,s,X,y,f); y+=108
    y+=20
    for s in satir: 
        for z in sar(d,s,font(42,500),W-2*X-40): d.text((X,y),z,font=font(42,500),fill=INK,anchor='ls'); y+=58
        y+=10
    d.text((X,y+20),'Link profilde →',font=font(44,800),fill=ACC,anchor='ls'); im.save(yol)
def son(yol,etiket,baslik,satirlar):
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im); cerceve(d,etiket,None,None)
    emoji(im,'💬',X+70,360,130)
    f=font(110,900); y=600
    for s in baslik.split('|'): vurgulu(d,s,X,y,f); y+=128
    d.rectangle((X,y-30,X+90,y-24),fill=ACC); y+=60
    for w,s in satirlar:
        for z in sar(d,s,font(50,w),W-2*X): d.text((X,y),z,font=font(50,w),fill=INK if w>450 else LAB,anchor='ls'); y+=70
        y+=24
    im.save(yol)
E='Eski Yılbaşı Sözlüğü'
SET=[('📺','countdown','isim','geri sayım','Bütün ailenin aynı anda saydığı, yılın en uzun on saniyesi.','We did the countdown together.','Geri sayımı hep birlikte yaptık.'),
 ('🍊','tangerine','isim','mandalina','Sobanın üstünde kabuğu kokan, yılbaşı gecesinin kokusu.','Grandma peeled a tangerine for me.','Anneannem bana mandalina soydu.'),
 ('🎟️','lottery ticket','isim','piyango bileti','Babanın her yıl aldığı, her yıl “bu sefer çıkacak” dediği kâğıt.','Dad bought a lottery ticket again.','Babam yine piyango bileti aldı.'),
 ('🌙','stay up late','fiil','geç saate kadar uyumamak','Çocukken yılda bir gece izin verilen büyük macera.','We stayed up late on New Year’s Eve.','Yılbaşı gecesi geç saate kadar uyumadık.'),
 ('💌','greeting card','isim','tebrik kartı','Postacının getirdiği, zarfı bile saklanan kart.','I still have her greeting card.','Onun tebrik kartını hâlâ saklıyorum.'),
 ('🌱','new habit','isim','yeni alışkanlık','Bu yıl kendine verdiğin söz İngilizce olsun.','This year, I’m starting to learn English.','Bu yıl İngilizce öğrenmeye başlıyorum.')]
if __name__=='__main__':
    N=len(SET)+3
    kapak(f'{OUT}/01.png','🎄','Eski Yılbaşı|Sözlüğü','Televizyonun karşısında geri sayım yapanlar için 6 kelime.')
    for i,r in enumerate(SET): madde(f'{OUT}/{i+2:02d}.png',E,i+2,N,*r)
    uygulama(f'{OUT}/{N-1:02d}.png',E,N-1,N,'Yeni yıla|İngilizceyle başla',['Günde bir hikâye. Kelimeye dokun, anlamı çıksın.','Daily English’te seviyene göre yüzlerce hikâye.'])
    son(f'{OUT}/{N:02d}.png',E,'Senin eski|yılbaşın?',[(700,'En çok neyi özlüyorsun? Yorumlara yaz.'),(500,'Aynı geri sayımı yaptığın kişiye gönder.')])
    print(N,'kart')
