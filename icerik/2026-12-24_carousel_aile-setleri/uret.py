# Aile setleri (24 Ara 2026, Mehmet onayı 17:10): krem v2 tasarımı, eski-yilbasi/uret.py fonksiyonları.
import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','2026-12-24_carousel_eski-yilbasi'))
# Mehmet 24 Ara 17:38: her carousel'de reklam olmaz; uygulama kartı yalnız seçilen setlerde (uygulama=True).
from uret import kapak,madde,uygulama,son
SETLER={
'AN01':dict(etiket='Annemin Sözlüğü',kapak=('🏡','Annemin|Sözlüğü','Her evde aynı cümleler. İngilizceleri burada.'),
 maddeler=[('🧥','put on a jacket','kalıp','ceketini giy','Dışarısı on sekiz derece olsa bile kapıda söylenen cümle.','Put on a jacket, it’s cold outside.','Ceketini giy, dışarısı soğuk.'),
 ('🍲','Have you eaten?','kalıp','Yemek yedin mi?','Telefon açılınca “nasılsın”dan önce gelen soru.','Hi Mom! — Have you eaten?','Alo anne! — Yemek yedin mi?'),
 ('📱','text me','fiil','bana mesaj at','Varınca haber ver. Atmazsan on dakika sonra telefon çalar.','Text me when you get there.','Varınca bana mesaj at.'),
 ('🫙','take some with you','kalıp','yanına biraz al','Gelirken eli boş, giderken üç kap yemekle çıkılan ev.','I made dolma. Take some with you.','Dolma yaptım. Yanına biraz al.'),
 ('🚪','don’t be late','kalıp','geç kalma','Saat kaçta gelirsen gel, ışığı yanık bekleyen biri.','Have fun, but don’t be late.','İyi eğlen ama geç kalma.'),
 ('💧','little by little','kalıp','azar azar','Her işe söylediği: damlaya damlaya göl olur. Dil de öyle öğrenilir.','Little by little, you’ll get there.','Azar azar başaracaksın.')],
 son=('Annenin|cümlesi?',[(700,'Annenin en çok söylediği cümle ne? Yorumlara yaz.'),(500,'Aynı cümleleri duyan kardeşine gönder.')])),
'BB01':dict(etiket='Babamın Sözlüğü',kapak=('🧰','Babamın|Sözlüğü','Her babanın aynı cümleleri var. İngilizceleri burada.'),
 maddeler=[('💡','turn off the lights','kalıp','ışıkları kapat','Boş odada yanan her lamba için ayrı bir konuşma.','Who left the lights on? Turn them off!','Işıkları kim açık bıraktı? Kapat onları!'),
 ('🙋','ask your mother','kalıp','annene sor','Her soruya verilen, her kapıyı kapatan cevap.','Can I go out tonight? — Ask your mother.','Bu akşam çıkabilir miyim? — Annene sor.'),
 ('🚗','almost there','kalıp','az kaldı, geldik sayılır','Uzun yolda üçüncü kez söylenen cümle. Önümüzde daha bir saat var.','Are we there yet? — Almost there.','Geldik mi? — Az kaldı.'),
 ('🔧','take a look','kalıp','bir bakmak','Bozulan her şeyin önüne çömelip “dur bir bakayım” demek.','Let me take a look at it.','Dur bir bakayım.'),
 ('🍉','pick','fiil','seçmek','Pazarda karpuzu tıklatıp kulak vererek seçmek.','Dad always picks the best watermelon.','Babam hep en iyi karpuzu seçer.'),
 ('📚','learn something new','kalıp','yeni bir şey öğrenmek','Babamın sofrada sorduğu soru: “Bugün ne öğrendin?”','Learn something new every day.','Her gün yeni bir şey öğren.')],
 son=('Babanın|cümlesi?',[(700,'Babanın en çok söylediği cümle ne? Yorumlara yaz.'),(500,'Aynı cümleleri duyan kardeşine gönder.')])),
'DN01':dict(etiket='Dede-Nine Evi Sözlüğü',kapak=('🧓','Dede-Nine|Evi','Kokusu hâlâ burnumuzda olan evden 6 kelime.'),
 maddeler=[('🫖','teapot','isim','demlik','Sobanın üstünde hiç soğumayan, gelen herkese bir bardak dökülen.','Grandma put the teapot on the stove.','Ninem demliği sobanın üstüne koydu.'),
 ('🧶','knit','fiil','örmek','Her kışa yeni bir kazak; her kazakta biraz uzun kollar.','She knitted me a sweater.','Bana bir kazak ördü.'),
 ('🪙','pocket money','isim','harçlık','Giderken avucuna sıkıştırılan, “annene söyleme” denen para.','Grandpa gave me pocket money.','Dedem bana harçlık verdi.'),
 ('🍬','candy dish','isim','şekerlik','Vitrinde duran, hep dolu, hiç bitmeyen.','The candy dish was always full.','Şekerlik hep doluydu.'),
 ('🤲','kiss someone’s hand','kalıp','el öpmek','Bayram sabahı öpülüp alına götürülen el.','I kissed my grandpa’s hand.','Dedemin elini öptüm.'),
 ('📖','bedtime story','isim','uyku öncesi hikâyesi','Dedenin yorganı düzeltip anlattığı, sonunu hiç duymadan uyuduğun hikâye.','Tell me a bedtime story, Grandpa.','Bana bir masal anlat, dede.')],
 son=('Senin|dede evin?',[(700,'Aklında hangi koku kaldı? Yorumlara yaz.'),(500,'Kuzenine gönder, o da hatırlar.')])),
}
from PIL import Image
for kod,s in SETLER.items():
    os.makedirs(kod,exist_ok=True); APP=s.get('uygulama',False); N=len(s['maddeler'])+(3 if APP else 2); e=s['etiket']
    for f in os.listdir(kod): os.remove(os.path.join(kod,f))
    kapak(f'{kod}/01.png',*s['kapak'])
    for i,r in enumerate(s['maddeler']): madde(f'{kod}/{i+2:02d}.png',e,i+2,N,*r)
    if APP: uygulama(f'{kod}/{N-1:02d}.png',e,N-1,N,'Günde bir hikâye',['Bilmediğin kelimeye dokun, anlamı hemen çıksın.','Seviyene göre yüzlerce hikâye: Daily English.'])
    son(f'{kod}/{N:02d}.png',e,*s['son'])
    sh=Image.new('RGB',(5*432,2*540),'white')
    for i in range(N): sh.paste(Image.open(f'{kod}/{i+1:02d}.png').resize((432,540)),((i%5)*432,(i//5)*540))
    sh.save(f'{kod}_sheet.png'); print(kod,N)
