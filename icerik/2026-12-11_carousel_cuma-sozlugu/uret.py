# Sözlük maddesi carousel'i ("Cuma Sözlüğü" denemesi, 11 Ara). kullanım: python3 uret.py [cikti_dizini]
# Kart: tema etiketi, büyük İngilizce sözcük + tür, Türkçe esprili tanım, İngilizce örnek cümle + çevirisi.
import os, sys
from PIL import Image, ImageDraw, ImageFont
W,H=1080,1350; BG=(250,243,234); PEACH=(249,215,174); INK=(28,28,28); LAB=(150,135,118); ORANGE=(240,138,36)
FONT=os.environ.get('LITERATA','/home/claude/fonts/dl/Literata.ttf'); OUT=sys.argv[1] if len(sys.argv)>1 else '.'
def font(sz,w):
    f=ImageFont.truetype(FONT,sz); f.set_variation_by_axes([w if a['name']==b'Weight' else (36 if a['name']==b'Optical size' else a['default']) for a in f.get_variation_axes()]); return f
def up(s): return s.replace('i','İ').replace('ı','I').upper()
def sar(d,t,f,maxw):
    out=[];cur=''
    for k in t.split():
        y=(cur+' '+k).strip()
        if d.textlength(y,font=f)<=maxw: cur=y
        else: out.append(cur);cur=k
    out.append(cur); return out
def kart(tema,soz,tur,anlam,tanim,ornek,ornek_tr,no,toplam,yol):
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im); X=96
    d.text((X,150),up(tema),font=font(34,600),fill=ORANGE,anchor='ls')
    d.text((W-X,150),f'{no}/{toplam}',font=font(30,500),fill=LAB,anchor='rs')
    sz=190; f=font(sz,900)
    while d.textlength(soz,font=f)>W-2*X-20: sz-=6; f=font(sz,900)
    tw=d.textlength(soz,font=f); y=440
    d.rectangle((X-18,y-int(sz*0.30),X+tw+18,y+int(sz*0.06)),fill=PEACH)
    d.text((X,y),soz,font=f,fill=INK,anchor='ls')
    # öğreten satır: tür + gerçek anlam
    f1=font(40,500); f2=font(40,700); a=f'({tur})  '
    d.text((X,y+82),a,font=f1,fill=LAB,anchor='ls'); d.text((X+d.textlength(a,font=f1),y+82),anlam,font=f2,fill=INK,anchor='ls')
    d.rectangle((X,y+134,X+90,y+140),fill=ORANGE)
    f=font(54,500); yy=y+236
    for s in sar(d,tanim,f,W-2*X): d.text((X,yy),s,font=f,fill=INK,anchor='ls'); yy+=76
    # örnek cümle kutusu
    f=font(42,700); g=font(36,400); L=sar(d,'“'+ornek+'”',f,W-2*X-80); T=sar(d,ornek_tr,g,W-2*X-80)
    kh=50+len(L)*58+len(T)*50+30; ky=max(yy+40,H-170-kh)
    d.rounded_rectangle((X,ky,W-X,ky+kh),radius=24,fill=(255,255,255)); d.rectangle((X,ky+24,X+8,ky+kh-24),fill=ORANGE)
    yy=ky+50+38
    for s in L: d.text((X+40,yy),s,font=f,fill=INK,anchor='ls'); yy+=58
    for s in T: d.text((X+40,yy+2),s,font=g,fill=LAB,anchor='ls'); yy+=50
    d.text((X,H-80),'@gunluk_ingilizce',font=font(30,500),fill=LAB,anchor='ls')
    im.save(yol)
def kapak(tema,alt,not_,yol):
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im); X=96
    d.text((X,150),up('Günlük İngilizce'),font=font(34,600),fill=ORANGE,anchor='ls')
    y=520
    for s in tema.split('|'):
        f=font(170,900); tw=d.textlength(s,font=f)
        d.rectangle((X-18,y-51,X+tw+18,y+10),fill=PEACH); d.text((X,y),s,font=f,fill=INK,anchor='ls'); y+=190
    d.rectangle((X,y-60,X+90,y-54),fill=ORANGE); y+=40
    f=font(56,500)
    for s in sar(d,alt,f,W-2*X): d.text((X,y),s,font=f,fill=INK,anchor='ls'); y+=78
    d.text((X,H-170),not_,font=font(40,700),fill=INK,anchor='ls')
    d.text((X,H-80),'@gunluk_ingilizce',font=font(30,500),fill=LAB,anchor='ls')
    im.save(yol)
def son(baslik,satirlar,yol):
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im); X=96
    d.text((X,150),up('Cuma Sözlüğü'),font=font(34,600),fill=ORANGE,anchor='ls')
    y=400
    for s in baslik.split('|'):
        f=font(120,900); tw=d.textlength(s,font=f)
        d.rectangle((X-18,y-36,X+tw+18,y+8),fill=PEACH); d.text((X,y),s,font=f,fill=INK,anchor='ls'); y+=140
    d.rectangle((X,y-30,X+90,y-24),fill=ORANGE); y+=70
    for w,s in satirlar:
        f=font(50,w)
        for z in sar(d,s,f,W-2*X): d.text((X,y),z,font=f,fill=INK if w>450 else LAB,anchor='ls'); y+=70
        y+=34
    d.text((X,H-80),'@gunluk_ingilizce',font=font(30,500),fill=LAB,anchor='ls')
    im.save(yol)
SET=[
 ('TGIF','kısaltma','Thank God it’s Friday','“Çok şükür cuma”nın İngilizcesi. Cuma günü saat beşte söylenir.','TGIF! See you on Monday.','Çok şükür cuma! Pazartesi görüşürüz.'),
 ('day off','isim','izin günü','Telefonun sessizde, keyfinin yerinde olduğu gün.','Tomorrow is my day off.','Yarın izin günüm.'),
 ('couch','isim','koltuk, kanepe','Cuma akşamının en sadık arkadaşı.','I’m staying on the couch tonight.','Bu akşam koltuktan kalkmıyorum.'),
 ('cancel','fiil','iptal etmek','Cuma akşamı yapılan planların cumartesi sabahı başına gelen şey.','Sorry, I have to cancel.','Kusura bakma, iptal etmem lazım.'),
 ('snooze','fiil','alarmı ertelemek','“Beş dakika daha”nın tek kelimelik hâli.','I hit snooze three times.','Alarmı üç kez erteledim.'),
 ('lie-in','isim','geç saate kadar yatmak','Cumartesi sabahı yataktan çıkmama sanatı.','I had a lie-in on Saturday.','Cumartesi geç saate kadar yattım.'),
]
if __name__=='__main__':
    N=len(SET)+2
    kapak('Cuma|Sözlüğü','Hafta sonuna girerken lazım olacak 6 İngilizce kelime.','Kaydır →',f'{OUT}/01.png')
    for i,r in enumerate(SET): kart('Cuma Sözlüğü',r[0],r[1],r[2],r[3],r[4],r[5],i+2,N,f'{OUT}/{i+2:02d}.png')
    son('Senin cuma|kelimen ne?',[(700,'Yorumlara yaz 👇'.replace(' 👇','.')),(500,'Cumayı iple çeken arkadaşına gönder.'),(400,'Böyle kelimeler hikâyelerin içinde: Daily English, link profilde.')],f'{OUT}/{N:02d}.png')
    print(N,'kart')
