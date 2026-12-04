# Uygulama geçiş testi · tasarım paketi (onaya)

**İş tanımı:** `raporlar/2026-12-04_uygulama_gecis_testi.md` · **Kural:** `ortak/kurallar.md` Katman 1 madde 5 (4 Ara'dan beri testte)
**Kadro:** tam kadro, iki tur (uygulama içeriği): Adam, Sal, Mr. Feast, David, Tomris, Max, Jony, Walter, Daniel, Nate, Charlie
**Durum:** tasarım. Mehmet onaylamadan video ve görsel üretilmez.

**Ana fikir:** Dört çıktının hepsi tek bir uygulama metnine bağlı: **"İki Bardak Çay"** (uygulamada kimlik 916, A1, 3 dk, başlangıç paketinde, canlı). Bir reel ve hikâye "devamı uygulamada" dediğinde izleyici gerçekten aynı hikâyeyi bulur.

**Neden bu metin:**
- tanıdık bir insan ve kendi alışkanlığımız var (H1);
- duygu söylenmiyor, eylemle sezdiriliyor ("Two glasses this time.");
- çay Türk okura yakın;
- izleyene iyi hissettiriyor.

---

## Takvim

| Tarih | İş | Bağlantı (`ct`) |
|---|---|---|
| Pzt 7 Ara | Yeni biyografi ve bio bağlantısı; sabit reel yayına | `bio` |
| 7–13 Ara | Biyografi ölçümü; reel ve hikâye testi yok | `bio` |
| Pzt 14 Ara, 14:00 | Trial reel **A** | bio bağlantısı o gün `reel-cay-a` |
| Sal 15 Ara, 14:00 | Trial reel **B1** | `reel-cay-b1` |
| Çar 16 Ara, 14:00 | Trial reel **B2** | `reel-cay-b2` |
| 14–19 Ara, 12:00 | Hikâye testi: H1 Pzt-Çar-Cum, H2 Sal-Per-Cmt | `story-tek` / `story-dizi` |
| Per 17 Ara | 48 saatlik sonuçlar (Nate) | |
| Cum 18 Ara, 19:30 | Kazanan format ana akışta (takipçi tepkisi) | `reel-cay-kazanan` |
| 21–23 Ara | Fark belirsizse ikinci tur, aynı düzenle: "Her Sabah Aynı Tilki" (kimlik 1083) | |

**Neden Trial Reel:**
- Kuralımız "yeni format önce Trial" diyor.
- Aynı hikâye üç kez yalnız takipçi olmayanlara gösterilir; takipçi aynı reeli üç kez görmez.
- Görüntülemelerin üçte ikisi zaten takipçi olmayanlardan geliyor.

Sınırı aşağıda, İtirazlar bölümünde.

**Bağlantılar** (uygulama ekibi, `2026-12-04_indirme_baglantilari.md`):
- `https://getdailyenglish.com/indir?kaynak=instagram&ct=<ad>`
- Tıklamalar admin paneli Analitik sayfasında gün ve kampanyaya göre sayılıyor (4 Ara'dan beri canlı).

---

## Çıktı 1 · Biyografi ve sabit reel

### Biyografi önerileri
Şimdiki biyografi:

> Her gün kısa İngilizce metinler ve kalıplar 📖
> Daily English'i İndir 🧡

| # | Metin | Harf |
|---|---|---|
| **1 (öneri)** | Her gün kısa İngilizce hikâyeler 📖<br>Uygulamada: seviyene göre hikâyeler, sesli okuma, dokun anlamı çıksın<br>Ücretsiz başla 👇 | 121 |
| 2 | Her gün kısa İngilizce hikâyeler 📖<br>Devamını Daily English'te oku: seviyene göre, sesli · ücretsiz 👇 | 99 |
| 3 | Sözlüğe bakmadan İngilizce okumaya buradan başla 📖<br>Daily English: seviyene göre kısa hikâyeler · ücretsiz 👇 | 107 |

- **Neden 1:** Profile gelenin sorusu "indirirsem ne kazanırım?". 1. öneri üç somut cevap veriyor (Max, Nate).
  - Biyografi karar verilen yer. Katman 1 madde 5'teki özellik testi reel içindir, biyografiyi bağlamaz (Adam).
- **Doğruluk (Charlie, koddan):**
  - Seviyeye göre metin, sesli okuma ve kelimeye dokununca anlam uygulamada var. Uygulama ekibi bunları 4 Ara'da kodda doğruladı.
  - "Ücretsiz başla" doğru: ücretsiz katman var. "Tamamen ücretsiz" yazılmaz.
- **Bağlantı:** `https://getdailyenglish.com/indir?kaynak=instagram&ct=bio`
- Biyografiyi ve bağlantıyı Mehmet değiştirir, Pzt 7 Ara sabah.
- **Ölçüt:** 30 Kas – 6 Ara ile 7–13 Ara arasında profil → bağlantı oranı (Meta Business Suite).
  - Viral günler ayrı yazılır (Babam 2 Ara gibi), oranı aşağı çekiyor.
  - Başarı çizgisi: sıradan günlerin %6,3'ü → **%7 ve üstü**.

### Sabit reel · "Uygulamada bir hikâye" (17 sn)
Profilde en başa sabitlenir. Özellik cümlesi yok; uygulama yalnız görünür (madde 5). Ekranda tek yazı son karttaki çağrı.

| Sn | Görüntü | Ekran yazısı |
|---|---|---|
| 0–2 | Telefon çerçevesi, kitaplıkta "İki Bardak Çay · A1 · 3 dk" kartına parmak dokunur | Sözlüksüz anlayabiliyor musun? |
| 2–8 | Okuma ekranı. İlk iki cümle sırayla vurgulanır (kelime kelime takip, `okuma_kelime_takibi.py`) | – |
| 8–11 | "bucket" kelimesine dokunulur, anlam kutusu açılır | – |
| 11–14 | "Two glasses this time." satırı vurgulu; sayfa yavaşça kayar | – |
| 14–17 | Son kart: uygulama simgesi | Ücretsiz başla · link profilde |

**Notlar:**
- Uygulamanın sesi kullanılmaz; yapay zekâ sesi yok (Katman 1 madde 4). Müziği Mehmet ekler.
- Telefon çerçevesi ekranın %45'i, arkada sakin bir klip. Metin alanı karenin %40'ını geçmez (algoritma kuralı; Jony).
- Görüntüler uygulama ekibinden gelecek: simülatör ekran görüntüleri, uygulama kuyruğu 42. Anlam kutusunda ne yazdığı oradan okunur, uydurulmaz.

**Açıklama:**

```
Bu hikâyenin tamamı uygulamada, ücretsiz 👉 link profilde

"İki Bardak Çay" · A1 · 3 dakika

Türkçesi 👇
Merdivenlerimizi silen adam saat altıda gelir. Ben de çayımı altıda yaparım. Ayakkabıları ıslaktı. Yağmur hâlâ üstündeydi. Çaydanlığa su koydum. Bu sefer iki bardak.

#ingilizce #ingilizceöğren #ingilizceokuma #dailyenglish
```

---

## Çıktı 2 · Reel testi: A, B1, B2

**Ortak her şey (adil karşılaştırma):**
- aynı metin parçası;
- aynı kanca;
- aynı arka plan klibi;
- aynı süre (16 sn);
- aynı müzik (Mehmet üçünde aynı parçayı seçer);
- aynı saat (14:00 Trial);
- aynı açıklama.

Tek fark: uygulamanın ne zaman göründüğü (A ile B), bir de B2'deki tek özellik cümlesi (B1 ile B2).

**Metin parçası** (uygulamadaki metinden cümleler aynen, araları atlanarak; 164 harf, 36 kelime, H5 bandında):

```
The man who cleans our stairs comes at six. I make my tea at six too.
His shoes were wet. The rain was still on them.
I put water in the pot. Two glasses this time.
```

- **Kanca:** "Sözlüksüz anlayabiliyor musun?" (H6 dönüşümlü kanca; üçünde aynı).
- **Okuma süresi:** 164 harf / 12 ≈ 13,7 sn. Video 16 sn.
- **Klip:** üçünde aynı. Jony seçer, IMG_1398'i öneriyor: yağmurda araç içi, kullanılmamış. 3 hafta kuralı nedeniyle IMG_3161 kullanılamıyor (27 Kas'ta kullanıldı). H9 uyarısı geçerli; yağmur metinde var.

### A · önce içerik, sonra uygulama

| Sn | Görüntü | Yazı |
|---|---|---|
| 0–2 | Klip, yazı grubu standart konumda | Sözlüksüz anlayabiliyor musun? |
| 2–12 | Standart paragraf düzeni, satır satır | Metin parçası |
| 12–16 | Paragraf, telefon çerçevesine küçülür; uygulamanın okuma ekranında aynı satırlar görünür, "Two glasses this time." vurgulu | – |

### B1 · ilk saniyede uygulama, özellik anlatılmaz

| Sn | Görüntü | Yazı |
|---|---|---|
| 0–2 | Telefon çerçevesi (karenin %45'i), okuma ekranında ilk cümle vurgulu | Sözlüksüz anlayabiliyor musun? (çerçevenin üstünde) |
| 2–12 | Cümleler okuma ekranında sırayla vurgulanır; 7. sn'de metin parçasındaki "stairs" kelimesine dokunulur, anlam kutusu 1,5 sn açık kalır | – |
| 12–16 | "Two glasses this time." vurgulu, sayfa durur | – |

### B2 · B1 ve tek bir özellik cümlesi

B1 kare kare aynı. Tek fark:

| Sn | Ek |
|---|---|
| 12–16 | Çerçevenin altında tek satır: **"Bilmediğin kelimeye dokun, anlamı çıksın."** |

### Açıklama (üçünde aynı)

```
Bu hikâyenin devamı uygulamada, ücretsiz 👉 link profilde

Türkçesi 👇
Merdivenlerimizi silen adam saat altıda gelir. Ben de çayımı altıda yaparım. Ayakkabıları ıslaktı. Yağmur hâlâ üstündeydi. Çaydanlığa su koydum. Bu sefer iki bardak.

Metindeki kalıplar:
1. clean the stairs = merdivenleri silmek
2. at six = saat altıda
3. still = hâlâ
4. this time = bu sefer

Sen çayını kiminle içiyorsun? Yaz 👇
Sabah çayını paylaşan birine gönder 📩

#ingilizce #ingilizceöğren #ingilizceokuma #günlükingilizce #dailyenglish
```

**Kurallara uygunluk:**
- İlk satır akışta görünen 125 karakterin içinde ve doğrudan çağrı; madde 5'te artık serbest.
- "Bunu kime gönderir?" sorusunun cevabı var: sabah çayını paylaşan biri.

### Karar kuralı (önceden yazıldı)

| Karşılaştırma | Kazanır, eğer | Değilse |
|---|---|---|
| B1 – A | B1'de bio tıklaması %30 ya da daha fazla yüksek; ilk 3 sn kaydırma 5 puandan fazla kötü değil; paylaşım ve kaydetme 1.000 erişimde belirgin düşük değil (%30'dan az fark) | A kalır, ya da 2. tur |
| B2 – B1 | Aynı ölçütler | Özellik cümlesi kuralı geri gelir |
| Fark %30'un altında | Kazanan yok | 21–23 Ara'da "Her Sabah Aynı Tilki" ile 2. tur |

Kazanan, 18 Ara'da ana akışta bir kez daha sınanır: takipçiler de aynı yönde mi?

---

## Çıktı 3 · Hikâye testi: H1 ve H2

- Aynı yayın saati (12:00).
- Her gün farklı bir uygulama metni; çiftler aynı metni kullanır, böylece içerik farkı karışmaz:

| Çift | Günler | Metin |
|---|---|---|
| 1 | Pzt H1 / Sal H2 | Her Sabah Aynı Tilki |
| 2 | Çar H1 / Per H2 | Kapıdaki Kedi |
| 3 | Cum H1 / Cmt H2 | Yağmur ve Bir Şemsiye |

- Reel testindeki "İki Bardak Çay" hikâyede kullanılmaz.
- **Aralık serisi:** "Aralık · Gün n/31" hikâye serisi yayındaysa H1 onun günlük karesidir; yalnız bağlantı `story-tek` olur.

### H1 · tek hikâye, doğrudan bağlantı (Çift 1 örneği)

| Öğe | İçerik |
|---|---|
| Görsel | Uygulamanın okuma ekranı, metnin ilk satırı büyük: *The fox is always at the big rock.* |
| Yazı | Her sabah aynı tilki. Her sabah bir adım daha. · A1 · 2 dk |
| Etiket | Bağlantı etiketi "Oku" → `ct=story-tek` |

### H2 · 4 hikâyelik dizi, bağlantı sonda (Çift 1 örneği)

| # | Amaç | İçerik | Etiket |
|---|---|---|---|
| 1 | Merak | *Forty steps is fine. Thirty-nine is not.* · Küçük: "Kim için 40 adım?" | – |
| 2 | Etkileşim | "*Stand still* ne demek?" | Anket: A) Kıpırdamadan dur · B) Yürümeye devam et |
| 3 | Öğretim | Doğru cevap: A · *stand still* = kıpırdamadan durmak · Emma tilkinin kuralını böyle öğreniyor. | – |
| 4 | Geçiş | Okuma ekranı. "Emma 31 sabah boyunca tilkiye yaklaşıyor. Hikâyenin tamamı uygulamada, 2 dakika." | Bağlantı "Oku" → `ct=story-dizi` |

- **Dil (David):** *stand still* metinde geçiyor ("Stand still, look at the trees"); anlamı doğru.
- **Türkçe (Tomris):** "kıpırdamadan durmak" doğal.

### Ölçülecekler
Instagram hikâye istatistikleri, her kare için:
- erişim;
- ileri ve geri dokunma, çıkış;
- bağlantı tıklaması.

Bunlara ek olarak `/indir` sayacı (`story-tek`, `story-dizi`) ve Android'de hikâye kampanyasıyla gelen hesapların okuma bitirme oranı (admin panel).

**Karşılaştırma ölçüsü:**
- erişilen kişi başına tıklama: H1'de tek karenin erişimi, H2'de 1. karenin erişimi payda;
- dizide 1. kareden 4. kareye kalan oran.

---

## Çıktı 4 · Ölçüm tablosu (boş şablon)
Doldurulacak dosya: `raporlar/2026-12-gecis_testi_olcum.md`. Nate, her yayından 48 saat sonra doldurur.

**Reel:**

| Reel | Tarih | Erişim | Görüntüleme | İlk 3 sn kaydırma | Paylaşım/1000 | Kaydetme/1000 | Profil ziyareti | Takip/1000 | `/indir` tıklaması (ct) | iOS Instagram indirme (gün) | Android `ct` hesabı | Not |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A | 14 Ara | | | | | | | | | | | |
| B1 | 15 Ara | | | | | | | | | | | |
| B2 | 16 Ara | | | | | | | | | | | |
| Kazanan (ana akış) | 18 Ara | | | | | | | | | | | |

**Hikâye:**

| Gün | Tür | Metin | 1. kare erişimi | Son kare erişimi | Kalan % | Bağlantı tıklaması | Tıklama / erişim | `/indir` (ct) | Android `ct` hesabı | Okuma bitiren |
|---|---|---|---|---|---|---|---|---|---|---|
| 14 Ara | H1 | Tilki | | – | – | | | | | |
| 15 Ara | H2 | Tilki | | | | | | | | |
| 16 Ara | H1 | Kedi | | – | – | | | | | |
| 17 Ara | H2 | Kedi | | | | | | | | |
| 18 Ara | H1 | Şemsiye | | – | – | | | | | |
| 19 Ara | H2 | Şemsiye | | | | | | | | |

**Biyografi:**

| Hafta | Profil ziyareti | Bio tıklaması | Oran | Viral gün (ayrı) |
|---|---|---|---|---|
| 30 Kas – 6 Ara (eski) | | | | |
| 7–13 Ara (yeni) | | | | |

---

## İtirazlar ve kararlar (iki tur)

| Kim | İtiraz | Karar |
|---|---|---|
| Jony (1. tur) | Okuma ekranı metin ağırlıklı; tam ekran uygulama kaydı "kitap sayfası" sayılır ve takipçi dışına daha az gösterilir (algoritma kuralı %40) | **Kabul.** B'de uygulama, karenin %45'ini kaplayan telefon çerçevesinde, arkada klip; ekranda en çok 2–3 satır. Bu, B formatının doğal bir maliyeti; ölçülen şeyin parçası. |
| Charlie (1. tur) | Trial Reel yalnız takipçi olmayanlara gidiyor. Raporda tıklayanların çoğu sadık kitle (viral günde oran %1,8). Mutlak tıklama düşük çıkar. | **Kabul.** Trial'da yalnız varyantlar birbirine karşı kıyaslanır; mutlak rakam yorumlanmaz. Kazanan 18 Ara'da ana akışta sınanır. |
| Nate (1. tur) | Her varyantta tek veri noktası var; gürültü büyük | **Kabul.** %30 eşiği ve 2. tur (Tilki) önceden yazıldı. Tek turdan "ders" çıkmaz, "hipotez" yazılır. |
| Nate (2. tur) | Trial istatistiklerinde profil ziyareti görünüyor mu, bilinmiyor | **Kabul.** 14 Ara'da ilk Trial'dan sonra Instagram'da bakılır. Yoksa ölçü `/indir` tıklaması ve bio tıklamasıdır; her Trial günü bio bağlantısı o reelin adını taşır. |
| Walter (1. tur) | A'da uygulama 12. sn'de geliyor; izleyicinin yarısı oraya kadar kalmıyor olabilir | **Kabul, değişmedi.** Test edilen şey tam olarak bu. |
| Mr. Feast (1. tur) | B'de kanca telefon çerçevesinin üstünde küçük kalabilir | **Kabul.** Kanca boyutu A ile aynı (Jony'nin standart yazı grubu), çerçeve onun altında. |
| Daniel (1. tur) | Metin parçası "Two glasses this time." ile bitiyor; duygu söylenmeden sezdiriliyor, gönderme nedeni "sabah çayını paylaştığın kişi" | Onay. |
| Tomris (1. tur) | "put water in the pot": Türkçede "demlik" yanlış olur, su çaydanlığa konur | **Kabul:** "Çaydanlığa su koydum." |
| David (1. tur) | Parçadaki cümleler uygulamadaki metinle birebir mi? | **Doğrulandı.** Altı cümle aynen alındı, aradaki cümleler atlandı. Anlam bozulmuyor. |
| Charlie (2. tur) | B2 cümlesi doğru mu? | **Doğru.** Kelimeye dokununca anlam açılıyor; kodda var, ekran görüntüsünde de görünecek. "Bilmediğin her kelime" gibi bir abartı yok. |
| Sal (2. tur, son kapı) | Takipçi gözüyle B1 reklam gibi mi duruyor? | Hikâye ilk saniyeden okunuyor; reklam hissi kanca ve hikâyeyle dengeleniyor. B2'nin cümlesi hissi artırabilir; zaten test edilen bu. **Geçti.** |

**Turlarda elenenler:**
- 7 günlük hikâye takvimi: test bitmeden çok değişken getiriyordu.
- Biyografide A/B: aynı anda iki biyografi olamaz; önce/sonra karşılaştırması yeterli.
- Uygulama sesini reelde kullanmak: yapay zekâ sesi kuralı (Katman 1 madde 4).

---

## Mehmet'ten istenenler

**Onaylar:**
1. Biyografi önerisi (1 numara ya da başka biri).
2. Test takvimi.
3. A, B1, B2 ve sabit reelin tasarımı.
4. H1 ve H2 taslakları.

**Pzt 7 Ara, onaydan sonra:**
- biyografiyi ve bio bağlantısını değiştirmek;
- sabit reeli paylaşıp profile sabitlemek (müzik seçimi sende).

**14–16 Ara:**
- Trial reelleri paylaşmak;
- her Trial günü bio bağlantısındaki `ct` değerini değiştirmek: `reel-cay-a`, `reel-cay-b1`, `reel-cay-b2`.

**Uygulama ekibinden (Mehmet'e iş yok):** okuma ekranı ve anlam kutusunun simülatör ekran görüntüleri (uygulama kuyruğu 42).
