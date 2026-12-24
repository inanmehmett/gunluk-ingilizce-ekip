# Haftaya özgü setler (Mehmet 24 Ara 17:59; 18:08 Noel yerine Yılbaşı, "Noel bizim değil"): 2026 yıl sonu (Pzt 28), film replikleri, yeni yıl kararları.
# Krem v2, uygulama kartı yok (reklam sıklığı kuralı).
import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','2026-12-24_carousel_eski-yilbasi'))
from uret import kapak,madde,son
from PIL import Image
SETLER={
'SB01':dict(etiket='Sabah Sözlüğü',kapak=('🥱','Sabah|Sözlüğü','Her sabah yaşadığımız 6 an, İngilizcesiyle.'),
 maddeler=[('⏰','snooze','fiil','alarmı ertelemek','Beş dakika daha. Sonra beş dakika daha.','I hit snooze three times.','Alarmı üç kez erteledim.'),
 ('😴','oversleep','fiil','uyuyakalmak','Gözünü açınca saatin sana bakıp güldüğü an.','I overslept again!','Yine uyuyakaldım!'),
 ('🏃','running late','kalıp','geç kalıyorum','Ayakkabını giyerken bir yandan yazdığın mesaj.','Sorry, I’m running late!','Kusura bakma, geç kalıyorum!'),
 ('☕','grab a coffee','kalıp','hızlıca bir kahve almak','Oturmaya vakit yok; ayakta, yolda, elde.','Let me grab a coffee first.','Önce bir kahve alayım.'),
 ('🚌','rush hour','isim','trafiğin en yoğun saati','Metrobüste nefes almanın bile zorlaştığı saat.','I hate rush hour.','İş saati kalabalığından nefret ediyorum.'),
 ('🌞','morning person','isim','sabah insanı','Güne şarkıyla başlayan, öbürlerini şaşırtan kişi.','Don’t talk to me yet. I’m not a morning person.','Henüz konuşma benimle. Sabah insanı değilim.')],
 son=('Sen sabah|insanı mısın?',[(700,'Sabahın en zor anı hangisi? Yorumlara yaz.'),(500,'Her sabah geç kalan arkadaşına gönder.')])),
'YB01':dict(etiket='Yılbaşı Sözlüğü',kapak=('🎉','Yılbaşı|Sözlüğü','31 Aralık gecesinin 6 kelimesi.'),
 maddeler=[('🍿','stay in','fiil','evde kalmak','Dışarı çıkmak yerine pijama, film ve bir tabak çerez.','We’re staying in this year.','Bu yıl evde kalıyoruz.'),
 ('🎁','gift exchange','isim','hediyeleşme','Ofiste çekilişle kime hediye alacağını öğrendiğin o hafta.','We do a gift exchange at work.','İşte hediyeleşme yapıyoruz.'),
 ('🦃','turkey','isim','hindi','Yılbaşı sofrasının yıldızı. Evet, ülkemizle aynı kelime.','Mom roasted a turkey for New Year’s Eve.','Annem yılbaşı için fırında hindi yaptı.'),
 ('🔢','bingo','isim','tombala','Torbadan çıkan her sayıda bütün sofranın sustuğu oyun.','Grandma won at bingo again.','Babaannem tombalada yine kazandı.'),
 ('🎆','fireworks','isim','havai fişek','Saat tam on ikide gökyüzünü dolduran ışıklar.','We watched the fireworks from the balcony.','Havai fişekleri balkondan izledik.'),
 ('🥳','Happy New Year!','kalıp','Mutlu yıllar!','Saat on ikiyi vurunca herkese, kapıdaki komşuya bile söylenen.','Happy New Year! All the best in 2027.','Mutlu yıllar! 2027’de her şey gönlünce olsun.')],
 son=('Senin yılbaşı|planın?',[(700,'Bu yılbaşı ne yapıyorsun? Yorumlara yaz.'),(500,'Yılbaşını birlikte geçireceğin kişiye gönder.')])),
'YS01':dict(etiket='2026 Sözlüğü',kapak=('🎆','2026|Sözlüğü','Bir yılı anlatmak için 6 kalıp.'),
 maddeler=[('⏳','it flew by','kalıp','su gibi geçti','Ocak daha dündü. Koca yıl bir haftaya sığmış gibi.','This year flew by.','Bu yıl su gibi geçti.'),
 ('🎢','rollercoaster','isim','inişli çıkışlı','Bir ayı güzel, bir ayı zor; ama hepsi bizimdi.','2026 was a rollercoaster.','2026 inişli çıkışlı bir yıldı.'),
 ('🌟','highlight','isim','en güzel an','Yılı düşününce aklına ilk gelen sahne.','The highlight of my year was our trip.','Yılın en güzel anı o geziydi.'),
 ('📝','lesson learned','kalıp','alınan ders','Bir daha aynı hatayı yapmamak için cebe konan not.','Lesson learned: always charge your phone.','Alınan ders: telefonu hep şarj et.'),
 ('💪','proud of','kalıp','… ile gurur duymak','Kimse alkışlamasa da kendine “iyi iş çıkardın” dediğin şey.','I’m proud of myself this year.','Bu yıl kendimle gurur duyuyorum.'),
 ('🌅','fresh start','isim','yeni bir başlangıç','Takvim değişince içinde açılan beyaz sayfa.','2027 is a fresh start.','2027 yeni bir başlangıç.')],
 son=('Senin 2026’n|tek kelimeyle?',[(700,'2026’yı tek kelimeyle anlat. Yorumlara yaz.'),(500,'Bu yılı birlikte geçirdiğin kişiye gönder.')])),
'FR01':dict(etiket='Film Replikleri',kapak=('🎬','Film|Replikleri','Günlük hayatta da kullanılan 6 film repliği.'),
 maddeler=[('🚪','I’ll be back.','The Terminator','Geri döneceğim.','Markete çıkarken bile söylenir; dönüşü garantili veda.','Don’t eat my fries. I’ll be back.','Patateslerimi yeme. Geri döneceğim.'),
 ('🚀','Houston, we have a problem.','Apollo 13','Houston, bir sorunumuz var.','Bir şeyler ters gidince yarı şaka söylenen cümle.','Houston, we have a problem: the Wi-Fi is down.','Houston, bir sorunumuz var: internet gitti.'),
 ('🐠','Just keep swimming.','Finding Nemo','Yüzmeye devam et.','Pes etmek üzereyken kendine söylediğin küçük cesaret.','Exams are hard, but just keep swimming.','Sınavlar zor ama yüzmeye devam.'),
 ('🍫','Life was like a box of chocolates.','Forrest Gump','Hayat bir kutu çikolata gibiydi.','Devamı: içinden ne çıkacağını asla bilemezsin.','Life is like a box of chocolates, right?','Hayat bir kutu çikolata gibi, değil mi?'),
 ('✨','May the Force be with you.','Star Wars','Güç seninle olsun.','Sınava ya da mülakata giden arkadaşa en havalı “kolay gelsin”.','Big interview today? May the Force be with you!','Bugün büyük mülakat mı? Güç seninle olsun!'),
 ('🃏','Why so serious?','The Dark Knight','Neden bu kadar ciddisin?','Fazla gerilen arkadaşı biraz gevşetmek için.','Smile! Why so serious?','Gülümse! Neden bu kadar ciddisin?')],
 son=('En sevdiğin|replik?',[(700,'Hangi filmin repliğini her gün kullanıyorsun? Yorumlara yaz.'),(500,'Film arkadaşına gönder.')])),
'YK01':dict(etiket='Yeni Yıl Kararları',kapak=('🎯','Yeni Yıl|Kararları','Her ocakta yeniden yazılan listenin İngilizcesi.'),
 maddeler=[('🎯','New Year’s resolution','isim','yeni yıl kararı','Her yıl aynı listeyi yeniden yazmanın resmî adı.','My New Year’s resolution: read more books.','Yeni yıl kararım: daha çok kitap okumak.'),
 ('⏰','starting Monday','kalıp','pazartesiden itibaren','Bütün büyük işlerin başladığı ama bir türlü gelmeyen gün.','I’ll wake up early, starting Monday.','Pazartesiden itibaren erken kalkacağım.'),
 ('📌','stick to','fiil','sadık kalmak, sürdürmek','Ocağın ikinci haftasında zorlaşan şey.','This year, I’ll stick to my plan.','Bu yıl planıma sadık kalacağım.'),
 ('💤','give up','fiil','vazgeçmek','Şubat ortasında sessizce olan şey.','Don’t give up so fast!','Bu kadar çabuk vazgeçme!'),
 ('🔁','this time for sure','kalıp','bu sefer kesin','Geçen yıl da aynen böyle söylemiştin.','This time for sure!','Bu sefer kesin!'),
 ('🐢','one step at a time','kalıp','adım adım','Listeyi küçültüp tek bir şeyle başlamak: tutan kararların sırrı.','One step at a time, one page a day.','Adım adım, günde bir sayfa.')],
 son=('Senin 2027|kararın?',[(700,'Bu yılki kararın ne? Yorumlara yaz, seneye bakarız.'),(500,'Kararını birlikte tutturacağın kişiye gönder.')])),
}
for kod,s in SETLER.items():
    os.makedirs(kod,exist_ok=True); N=len(s['maddeler'])+2; e=s['etiket']
    kapak(f'{kod}/01.png',*s['kapak'])
    for i,r in enumerate(s['maddeler']): madde(f'{kod}/{i+2:02d}.png',e,i+2,N,*r)
    son(f'{kod}/{N:02d}.png',e,*s['son'])
    sh=Image.new('RGB',(5*432,2*540),'white')
    for i in range(N): sh.paste(Image.open(f'{kod}/{i+1:02d}.png').resize((432,540)),((i%5)*432,(i//5)*540))
    sh.save(f'{kod}_sheet.png'); print(kod,N)
