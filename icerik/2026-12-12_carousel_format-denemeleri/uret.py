# Dört yeni carousel biçimi (11 Ara 2026, Mehmet: "formatları deneyelim, hepsinden planla").
# HS = Hep söylediğimiz şeyler · BD = Böyle deme · TV = Türkçede var, İngilizcede yok · AI = Ayrılmaz ikililer
# kullanım: python3 uret.py  → HS01/ BD01/ TV01/ AI01/ klasörlerine 01.png… ve sheet.png
import os
from PIL import Image, ImageDraw, ImageFont
W,H=1080,1350; X=96; BG=(250,243,234); PEACH=(249,215,174); INK=(28,28,28); LAB=(150,135,118); WHITE=(255,255,255)
ORANGE=(240,138,36); RED=(205,70,60); GREEN=(40,130,95); BLUE=(52,101,164)
FONT=os.environ.get('LITERATA','/home/claude/fonts/dl/Literata.ttf')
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
def yeni(): im=Image.new('RGB',(W,H),BG); return im,ImageDraw.Draw(im)
def ust(d,etiket,renk,no=None,top=None):
    f=font(32,600)
    while d.textlength(up(etiket),font=f)>W-2*X-110: f=font(f.size-2,600)
    d.text((X,150),up(etiket),font=f,fill=renk,anchor='ls')
    if no: d.text((W-X,150),f'{no}/{top}',font=font(30,500),fill=LAB,anchor='rs')
def alt(d): d.text((X,H-80),'@gunluk_ingilizce',font=font(30,500),fill=LAB,anchor='ls')
def buyuk(d,t,y,sz,w=900,vurgu=PEACH,maxw=W-2*X,adim=1.12):
    f=font(sz,w); L=sar(d,t,f,maxw)
    while len(L)>3 or max(d.textlength(s,font=f) for s in L)>maxw: sz-=6; f=font(sz,w); L=sar(d,t,f,maxw)
    for s in L:
        if vurgu:
            tw=d.textlength(s,font=f); d.rectangle((X-16,y-int(sz*0.30),X+tw+16,y+int(sz*0.06)),fill=vurgu)
        d.text((X,y),s,font=f,fill=INK,anchor='ls'); y+=int(sz*adim)
    return y
def metin(d,t,y,sz,w,renk,adim=1.38,maxw=W-2*X,x=X):
    f=font(sz,w)
    for s in sar(d,t,f,maxw): d.text((x,y),s,font=f,fill=renk,anchor='ls'); y+=int(sz*adim)
    return y
def kutu(d,satirlar,y,renk,alttan=False,enaz=0):
    # satirlar: [(yazı, punto, kalınlık, renk)]
    P=[]
    for t,sz,w,c in satirlar:
        f=font(sz,w)
        for s in sar(d,t,f,W-2*X-80): P.append((s,f,sz,c))
    kh=44+sum(int(sz*1.36) for _,_,sz,_ in P)+26
    if alttan: y=max(H-150-kh,enaz)
    d.rounded_rectangle((X,y,W-X,y+kh),radius=24,fill=WHITE); d.rectangle((X,y+24,X+8,y+kh-24),fill=renk)
    yy=y+44
    for s,f,sz,c in P: yy+=int(sz*1.0); d.text((X+40,yy),s,font=f,fill=c,anchor='ls'); yy+=int(sz*0.36)
    return y+kh
def carpi(d,x,y,r,renk):
    d.ellipse((x-r,y-r,x+r,y+r),fill=renk); k=r*0.42
    d.line((x-k,y-k,x+k,y+k),fill=WHITE,width=6); d.line((x-k,y+k,x+k,y-k),fill=WHITE,width=6)
def tik(d,x,y,r,renk):
    d.ellipse((x-r,y-r,x+r,y+r),fill=renk)
    d.line((x-r*0.45,y+r*0.02,x-r*0.12,y+r*0.36),fill=WHITE,width=6); d.line((x-r*0.12,y+r*0.36,x+r*0.48,y-r*0.34),fill=WHITE,width=6)
def kapak(yol,etiket,renk,baslik,altyazi):
    im,d=yeni(); ust(d,'Günlük İngilizce',renk)
    sz=132
    while True:
        im,d=yeni(); ust(d,'Günlük İngilizce',renk)
        y=buyuk(d,baslik,430,sz,adim=1.16); d.rectangle((X,y-50,X+90,y-44),fill=renk)
        y=metin(d,altyazi,y+50,50,500,INK)
        if y<H-250 or sz<90: break
        sz-=8
    d.text((X,H-170),'Kaydır →',font=font(40,700),fill=INK,anchor='ls'); alt(d); im.save(yol)
def son(yol,etiket,renk,baslik,satirlar):
    im,d=yeni(); ust(d,etiket,renk)
    y=buyuk(d,baslik,400,112,adim=1.2); d.rectangle((X,y-40,X+90,y-34),fill=renk); y+=50
    for w,s in satirlar: y=metin(d,s,y,48,w,INK if w>450 else LAB)+26
    alt(d); im.save(yol)
# ---------- HS: Hep söylediğimiz şeyler ----------
def hs(yol,etiket,no,top,tr,en,kalip):
    im,d=yeni(); ust(d,etiket,ORANGE,no,top)
    y=buyuk(d,'“'+tr+'”',440,92,w=800,vurgu=None,adim=1.2)
    d.rectangle((X,y-20,X+90,y-14),fill=ORANGE)
    d.text((X,y+70),up('İngilizcesi'),font=font(30,600),fill=ORANGE,anchor='ls')
    y=kutu(d,[(en,54,800,INK)],y+100,ORANGE)
    metin(d,kalip,y+70,40,500,LAB); alt(d); im.save(yol)
# ---------- BD: Böyle deme ----------
def bd(yol,no,top,tr,yanlis,dogru,ornek,ornek_tr):
    im,d=yeni(); ust(d,'Böyle deme',RED,no,top)
    y=buyuk(d,tr,430,112,adim=1.16)
    y+=40; carpi(d,X+26,y-16,26,RED); f=font(50,500)
    L=sar(d,yanlis,f,W-2*X-80); yy=y
    for s in L:
        d.text((X+74,yy),s,font=f,fill=LAB,anchor='ls'); tw=d.textlength(s,font=f); d.line((X+74,yy-16,X+74+tw,yy-16),fill=RED,width=4); yy+=66
    y=yy+30; tik(d,X+26,y-18,26,GREEN)
    y=metin(d,dogru,y,62,800,INK,x=X+74,maxw=W-2*X-74,adim=1.2)
    kutu(d,[('“'+ornek+'”',42,700,INK),(ornek_tr,36,400,LAB)],0,GREEN,alttan=True); alt(d); im.save(yol)
# ---------- TV: Türkçede var, İngilizcede yok ----------
def tv(yol,no,top,tr,durumlar):
    im,d=yeni(); ust(d,'Türkçede var, İngilizcede yok',BLUE,no,top)
    y=buyuk(d,tr,430,112,adim=1.16)
    y=metin(d,'Tek kelimelik karşılığı yok. Duruma göre:',y+20,40,500,LAB)+36
    for durum,en in durumlar:
        d.text((X,y),up(durum),font=font(28,600),fill=BLUE,anchor='ls')
        y=kutu(d,[(en if en.startswith('(') else '“'+en+'”',48,800,INK)],y+22,BLUE)+62
    alt(d); im.save(yol)
# ---------- AI: Ayrılmaz ikililer ----------
def ai(yol,no,top,ikili,yanlis,anlam,espri,ornek,ornek_tr):
    im,d=yeni(); ust(d,'Ayrılmaz ikililer',GREEN,no,top)
    y=buyuk(d,ikili,420,108,adim=1.14)
    d.text((X,y+10),anlam,font=font(44,700),fill=INK,anchor='ls'); y+=90
    carpi(d,X+22,y-14,22,RED); f=font(42,500); d.text((X+62,y),yanlis,font=f,fill=LAB,anchor='ls'); tw=d.textlength(yanlis,font=f); d.line((X+62,y-14,X+62+tw,y-14),fill=RED,width=4)
    d.rectangle((X,y+50,X+90,y+56),fill=GREEN)
    y=metin(d,espri,y+136,50,500,INK)
    kutu(d,[('“'+ornek+'”',42,700,INK),(ornek_tr,36,400,LAB)],0,GREEN,alttan=True,enaz=y-10); alt(d); im.save(yol)
def sheet(k,n):
    c=(n+1)//2; s=Image.new('RGB',(c*540,2*675),'white')
    for i in range(n): s.paste(Image.open(f'{k}/{i+1:02d}.png').resize((540,675)),((i%c)*540,(i//c)*675))
    s.save(f'{k}/sheet.png')
HS=[('Bugün hiçbir şey yapmayacağım.','I’m not doing anything today.','not … anything = hiçbir şey'),
 ('Beş dakikaya çıkıyorum.','I’m leaving in five minutes.','in five minutes = beş dakika içinde'),
 ('Ne yesek?','What should we eat?','should we …? = …sek mi?'),
 ('Fark etmez, sen seç.','I don’t mind. You choose.','I don’t mind = benim için fark etmez'),
 ('Bir bölüm daha, sonra yatıyorum.','One more episode, then I’m going to bed.','one more = bir tane daha'),
 ('Hafta sonu ne çabuk bitti.','The weekend went by so fast.','go by = (zaman) geçmek')]
BD=[('Kafam rahat.','My head is comfortable.','I have peace of mind.','I finished my homework. I have peace of mind.','Ödevimi bitirdim. Kafam rahat.'),
 ('Canım sıkılıyor.','My soul is squeezed.','I’m bored.','I’m bored. Let’s go out.','Canım sıkılıyor. Hadi dışarı çıkalım.'),
 ('Keyfim yerinde.','My pleasure is in its place.','I’m in a good mood.','I’m in a good mood today.','Bugün keyfim yerinde.'),
 ('Canım çekti.','My soul pulled.','I’m craving it.','I’m craving chocolate.','Canım çikolata çekti.'),
 ('Kafayı yedim.','I ate the head.','I’m going crazy.','So much work. I’m going crazy.','Çok iş var. Kafayı yedim.'),
 ('İçim rahatladı.','My inside relaxed.','What a relief!','You’re home. What a relief!','Eve gelmişsin. İçim rahatladı!')]
TV=[('Kolay gelsin.',[('Çalışan birinin yanından ayrılırken','Don’t work too hard!'),('Zor bir işe başlayana','Good luck with that.')]),
 ('Eline sağlık.',[('Yemek yapana','Thank you, this is delicious.'),('Bir iş yapana','Great job, thank you!')]),
 ('Afiyet olsun.',[('Yemek başlarken','Enjoy your meal!'),('“Teşekkürler”e cevap olarak','I’m glad you liked it.')]),
 ('Geçmiş olsun.',[('Hasta olana','Get well soon.'),('Kötü bir şey yaşayana','I’m sorry to hear that.')]),
 ('Güle güle kullan.',[('Yeni bir şey alana','Enjoy your new phone!'),('Daha genel','Nice! Enjoy it.')]),
 ('Sıhhatler olsun.',[('Saçını kestirene','Nice haircut!'),('Duştan çıkana','(Bir şey denmez. Gerçekten.)')])]
AI=[('make a mistake','do a mistake','hata yapmak','Hata yapılır ama “do” ile yapılmaz.','I made a mistake. Sorry!','Hata yaptım. Kusura bakma!'),
 ('take a photo','make a photo','fotoğraf çekmek','Fotoğraf çekilmez, alınır.','Can you take a photo of us?','Bir fotoğrafımızı çeker misin?'),
 ('have breakfast','do breakfast','kahvaltı yapmak','“Make breakfast” başka: kahvaltıyı hazırlayan sen olursun.','I have breakfast at eight.','Sekizde kahvaltı yaparım.'),
 ('do homework','make homework','ödev yapmak','Hata “make”, ödev “do”. Karıştıran yalnız değil.','I’m doing my homework.','Ödevimi yapıyorum.'),
 ('catch a cold','take a cold','üşütmek, nezle olmak','İngilizcede soğuk alınmaz, yakalanır.','I caught a cold last week.','Geçen hafta üşüttüm.'),
 ('heavy rain','strong rain','şiddetli yağmur','Yağmur güçlü olmaz, ağır olur.','There was heavy rain last night.','Dün gece şiddetli yağmur vardı.')]
if __name__=='__main__':
    for k in ('HS01','BD01','TV01','AI01'): os.makedirs(k,exist_ok=True)
    E='Hafta sonu hep söylediğimiz şeyler'
    kapak('HS01/01.png',E,ORANGE,'Hafta sonu hep söylediğimiz şeyler','6 cümle. İngilizcesini biliyor musun?')
    for i,r in enumerate(HS): hs(f'HS01/{i+2:02d}.png',E,i+2,8,*r)
    son('HS01/08.png',E,ORANGE,'Sen hangisini söyledin?',[(700,'Yorumlara yaz.'),(500,'Her hafta sonu aynısını söyleyen arkadaşına gönder.'),(400,'Böyle cümleler hikâyelerin içinde: Daily English, link profilde.')]); sheet('HS01',8)
    kapak('BD01/01.png','Böyle deme',RED,'“My head is comfortable” deme.','Türkçeden kelimesi kelimesine çevrilince olmayan 6 söz ve doğrusu.')
    for i,r in enumerate(BD): bd(f'BD01/{i+2:02d}.png',i+2,8,*r)
    son('BD01/08.png','Böyle deme',RED,'Senin en komik çevirin ne?',[(700,'Yorumlara yaz.'),(500,'“My soul is squeezed” diyebilecek arkadaşına gönder.'),(400,'Doğrusu hikâyelerin içinde: Daily English, link profilde.')]); sheet('BD01',8)
    kapak('TV01/01.png','Türkçede var',BLUE,'Türkçede var, İngilizcede yok.','“Kolay gelsin” nasıl denir? 6 söz ve yerine söylenenler.')
    for i,r in enumerate(TV): tv(f'TV01/{i+2:02d}.png',i+2,8,*r)
    son('TV01/08.png','Türkçede var, İngilizcede yok',BLUE,'Başka hangisi çevrilmiyor?',[(700,'Yorumlara yaz.'),(500,'Her gün “kolay gelsin” diyen arkadaşına gönder.'),(400,'Böyle sözler hikâyelerin içinde: Daily English, link profilde.')]); sheet('TV01',8)
    kapak('AI01/01.png','Ayrılmaz ikililer',GREEN,'İngilizcede ayrılmaz ikililer','Hata “make”, ödev “do”. Yan yana gelen 6 kelime çifti.')
    for i,r in enumerate(AI): ai(f'AI01/{i+2:02d}.png',i+2,8,*r)
    son('AI01/08.png','Ayrılmaz ikililer',GREEN,'Sen hangisini karıştırıyorsun?',[(700,'Yorumlara yaz.'),(500,'“Make a photo” diyen arkadaşına gönder.'),(400,'İkililer hikâyelerin içinde kendiliğinden yerleşir: Daily English, link profilde.')]); sheet('AI01',8)
    print('bitti')
