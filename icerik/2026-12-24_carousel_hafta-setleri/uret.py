# Haftaya özgü setler (Mehmet 24 Ara 17:59): Noel, 2026 yıl sonu (Pzt 28), film replikleri, yeni yıl kararları.
# Krem v2, uygulama kartı yok (reklam sıklığı kuralı).
import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','2026-12-24_carousel_eski-yilbasi'))
from uret import kapak,madde,son
from PIL import Image
SETLER={
'NL01':dict(etiket='Noel Sözlüğü',kapak=('🎄','Noel|Sözlüğü','Filmlerde hep duyduğun 6 Noel kelimesi.'),
 maddeler=[('🎅','Merry Christmas','kalıp','Mutlu Noeller','Aralıkta izlediğin her İngilizce filmde en az üç kez duyduğun cümle.','Merry Christmas, everyone!','Herkese mutlu Noeller!'),
 ('🎁','Secret Santa','isim','yılbaşı çekilişi','Bizdeki ofis çekilişi: kime düştüğünü kimseye söylemiyorsun.','I got my boss in Secret Santa.','Yılbaşı çekilişinde bana müdürüm çıktı.'),
 ('🧦','stocking','isim','Noel çorabı','Şömineye asılan, sabah içinden hediye çıkan kocaman çorap.','The kids hung their stockings by the fireplace.','Çocuklar çoraplarını şömineye astı.'),
 ('🎶','carol','isim','Noel şarkısı','Kapı kapı dolaşıp hep birlikte söylenen şarkı.','They sang carols in the snow.','Karda Noel şarkıları söylediler.'),
 ('🦌','reindeer','isim','ren geyiği','Noel Baba’nın kızağını çeken hayvan. Çoğulu da “reindeer”.','How many reindeer pull the sleigh?','Kızağı kaç ren geyiği çekiyor?'),
 ('🎉','Happy holidays','kalıp','İyi tatiller / iyi bayramlar','Herkese uyan kutlama: Noel de olur, yılbaşı da.','Happy holidays! See you next year.','İyi tatiller! Seneye görüşürüz.')],
 son=('Hangisini|ilk kez duydun?',[(700,'Hangisi yeniydi? Yorumlara yaz.'),(500,'Ofiste yılbaşı çekilişi yapan arkadaşına gönder.')])),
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
