# Kelime hikâyesi seti (21–29 Kas şablonu: hikaye_kelime_free.png ölçüleri). Her hikâye TEK kare: soru. Cevap karesi yok (Mehmet 10 Ara 01:25).
# kullanım: LITERATA=/yol/Literata.ttf python3 uret.py [cikti_dizini]
import os, sys
from PIL import Image, ImageDraw, ImageFont
W,H=1080,1920; BG=(250,243,234); PEACH=(249,215,174); INK=(28,28,28); LAB=(150,135,118)
FONT=os.environ.get('LITERATA','/home/claude/fonts/dl/Literata.ttf'); OUT=sys.argv[1] if len(sys.argv)>1 else '.'
def font(sz,w):
    f=ImageFont.truetype(FONT,sz); f.set_variation_by_axes([w if a['name']==b'Weight' else (36 if a['name']==b'Optical size' else a['default']) for a in f.get_variation_axes()]); return f
def up(s): return s.replace('i','İ').replace('ı','I').upper()
def fit(d,t,sz,w,maxw):
    while d.textlength(t,font=font(sz,w))>maxw: sz-=2
    return font(sz,w)
def kare(etiket,kelime,cumle,alt,yol):
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im)
    f=fit(d,up(etiket),36,500,920); d.text((W/2,398),up(etiket),font=f,fill=LAB,anchor='ms')
    f=fit(d,kelime,210,900,860); tw=d.textlength(kelime,font=f)
    d.rectangle((W/2-tw/2-32,629,W/2+tw/2+32,701),fill=PEACH); d.text((W/2,688),kelime,font=f,fill=INK,anchor='ms')
    satirlar=cumle.split('|'); y=822
    for s in satirlar:
        f=fit(d,s,50,400,900); d.text((W/2,y),s,font=f,fill=INK,anchor='ms'); y+=68
    f=fit(d,alt,64,800,900); d.text((W/2,y+78),alt,font=f,fill=INK,anchor='ms')
    im.save(yol)
# Kelimeler kök hâlde yazılır (get on, stranger); cümle reeldeki gibi kalır (Mehmet 11 Ara 19:45).
# (dosya, reel, kelime, İngilizce cümle, Türkçe cümle, anlam, "… değil" notu, test şıkları)
SET=[
 ('01_told','I’m fine, thank you','told','“Then he really told me.”','“Sonra gerçekten anlattı.”','anlattı','“söyledi” değil','söyledi / anlattı'),
 ('02_set','Dört tabak','set','“She set four plates anyway.”','“Yine de dört tabak koydu.”','koydu, dizdi','“ayarladı” değil','ayarladı / koydu'),
 ('03_dishes','Son misafir','dishes','“The dishes could wait.”','“Bulaşıklar bekleyebilirdi.”','bulaşıklar','“yemekler” değil','yemekler / bulaşıklar'),
 ('04_anyway','Babam 2','anyway','“Take a jacket anyway.”','“Yine de mont al.”','yine de','“neyse” değil','neyse / yine de'),
 ('05_one','Mandalina','one','“I still smell school|when I peel one.”','“Hâlâ bir tane soyunca|okul kokusu gelir.”','bir tane (mandalina)','sayı olan “bir” değil','1 sayısı / bir tane'),
 ('06_for-two','Spor salonundan','for two','“Yes, a table for two.”','“Evet, iki kişilik bir masa.”','iki kişilik','“iki için” değil','iki için / iki kişilik'),
 ('07_pointed','Hazırlık yılı','pointed','“I pointed and said, ‘There.’”','“Parmağımla gösterip ‘Orada’ dedim.”','parmakla gösterdim','“puan” ya da “nokta” değil','puan verdim / gösterdim'),
 ('08_right','İlk kar','right','“They were right.”','“Haklılardı.”','haklı','“sağ” değil','sağdaydılar / haklıydılar'),
 ('09_quick','Annemin tek sorusu','quick','“Okay, just one quick question.”','“Tamam, sadece kısa bir soru.”','kısa','“hızlı” değil','hızlı / kısa'),
 ('10_glasses','İki Bardak Çay','glasses','“Two glasses this time.”','“Bu sefer iki bardak.”','bardak','“gözlük” değil','gözlük / bardak'),
 ('11_change','Dolmuş','change','“I gave my money… |My change came back.”','“Paramı verdim… |Para üstüm geri geldi.”','para üstü','“değiştirmek” değil','değiştirmek / para üstü'),
 ('12_get-on','Dolmuş','get on','“I got on the minibus.”','“Dolmuşa bindim.”','binmek','“almak” değil','almak / binmek'),
 ('13_stranger','Dolmuş','stranger','“Four strangers. Zero words.”','“Dört yabancı. Sıfır kelime.”','tanımadığın kişi','“garip kişi” değil','garip kişi / tanımadığın kişi'),
]
if __name__=='__main__':
    for dosya,reel,kel,en,tr,anlam,degil,sik in SET:
        kare('Bugünkü reelden',kel,en,'Ne demek?',f'{OUT}/{dosya}.png')
    print(len(SET),'kare')

# Cevap karesi (yalnız istenince; Mehmet 11 Ara 19:41, "change" için). kullanım: python3 -c "import uret; uret.cevap(...)"
def cevap(kelime,cumle,anlam,tr,degil,yol):
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im)
    d.text((W/2,398),up('Cevap'),font=font(36,500),fill=LAB,anchor='ms')
    f=fit(d,kelime,210,900,860); tw=d.textlength(kelime,font=f)
    d.rectangle((W/2-tw/2-32,629,W/2+tw/2+32,701),fill=PEACH); d.text((W/2,688),kelime,font=f,fill=INK,anchor='ms')
    y=822
    for s in cumle.split('|'):
        f=fit(d,s,50,400,900); d.text((W/2,y),s,font=f,fill=INK,anchor='ms'); y+=68
    f=fit(d,'= '+anlam,72,800,900); d.text((W/2,y+84),'= '+anlam,font=f,fill=INK,anchor='ms'); y+=84+96
    for s in tr.split('|'):
        f=fit(d,s,44,400,900); d.text((W/2,y),s,font=f,fill=LAB,anchor='ms'); y+=60
    f=fit(d,degil,40,500,900); d.text((W/2,y+50),degil,font=f,fill=LAB,anchor='ms')
    im.save(yol)

# Set kapanışı (Mehmet 11 Ara 19:43): cevap karesi yerine, cevapları reele ve uygulamaya yönlendiren son kare. Bağlantı çıkartması altta boş alana.
def kapanis(yol,baslik='Cevaplar?',satirlar='Üçü de bu akşamki reelin|açıklamasında.',vurgu='Böyle 450 metin|Daily English’te',alt='Kelimeye dokun, anlamını gör.|Ücretsiz başla.'):
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im)
    d.text((W/2,398),up('Bugünkü reelden'),font=font(36,500),fill=LAB,anchor='ms')
    f=fit(d,baslik,170,900,860); tw=d.textlength(baslik,font=f)
    d.rectangle((W/2-tw/2-32,629,W/2+tw/2+32,701),fill=PEACH); d.text((W/2,688),baslik,font=f,fill=INK,anchor='ms')
    y=822
    for s in satirlar.split('|'):
        f=fit(d,s,50,400,900); d.text((W/2,y),s,font=f,fill=INK,anchor='ms'); y+=68
    y+=78
    for s in vurgu.split('|'):
        f=fit(d,s,64,800,900); d.text((W/2,y),s,font=f,fill=INK,anchor='ms'); y+=84
    y+=30
    for s in alt.split('|'):
        f=fit(d,s,44,400,900); d.text((W/2,y),s,font=f,fill=LAB,anchor='ms'); y+=60
    im.save(yol)
