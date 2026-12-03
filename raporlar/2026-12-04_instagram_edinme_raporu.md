# Instagram'dan kullanıcı kazanma · son 30 gün performans raporu

**Tarih:** 4 Aralık 2026, gece · **İsteyen:** Mehmet (3 Ara 23:39) · **Hazırlayan:** Nate Gümüş (veri), Sean Büyüt (huni), Steve Sağlam (ölçüm); itiraz Nassim Talip

**Dönem:** Yaklaşık son 30 gün. Kaynakların penceresi birebir aynı değil:

| Kaynak | Dönem |
|---|---|
| Meta Business Suite | 5 Kas – 2 Ara (28 gün) |
| App Store Connect | 2 Kas – 1 Ara (2 Ara verisi gecikmeli) |
| Play Console | 5 Kas – 2 Ara (28 gün) |
| Admin panel ve Firebase | 4 Kas – 4 Ara |
| Metricool | 3 Kas – 2 Ara, önceki dönem 4 Eki – 2 Kas |

**Kural:** Her rakamın yanında kaynağı var. Ölçülen ile tahmin ayrı yazıldı (tahminler *italik* ve "tahmin" etiketli). Aynı kişi birden çok sistemde sayılabilir; toplamlar bu yüzden kaynaklar arasında toplanmadı.

---

## Sonuç (önce bunu oku)

1. **Sorun Instagram'ın erişiminde değil, profil ziyaretinden bağlantıya geçişte.**
   - 343,5 bin erişilen hesabın %2,85'i profile geliyor (9,8 bin ziyaret).
   - Profile gelenlerin yalnız **%4,9'u** bağlantıya dokunuyor (480 tıklama).
   - Erişilen her 1.000 hesaptan 1,4'ü bağlantıya basıyor. Huninin en dar boğazı burası.
2. **Mağazaya gelen Instagram kullanıcısı çok iyi dönüşüyor.**
   - iOS'ta Instagram'dan gelen 453 mağaza gösteriminden **187 indirme** çıktı (%41).
   - Ayın **63 $** iOS gelirinin **46 $**'ı (%73) bu kullanıcılardan geldi.
   - Mağaza sayfası sorun değil: iki mağazada da dönüşüm sektör ortalamasının üstünde.
3. **Viral olmak indirme getirmiyor; uygulamayı açıkça söylemek getiriyor.**
   - **2 Aralık "Babam" reeli:** uygulamadan söz etmiyordu. 1.585 profil ziyareti ve 1.158 takip getirdi ama yalnız 28 bağlantı tıklaması (%1,8).
   - **16 Kasım "Cüzdan" reeli:** açıklamanın ilk satırında "kitap okuma uygulamamız profilde, ücretsiz indir" yazıyordu. Ayın en büyük indirme sıçramasını getirdi: 17 Kasım'da iOS'ta Instagram'dan ~45 indirme, Android'de tüm kaynaklardan ~40 edinme (ikisi de grafikten okundu; Android'in Instagram payı o gün için ayrıca okunmadı).
   - **Diğer reellerde** uygulama yalnız açıklamanın en sonunda ("Link profilde 🧡") geçiyor. Bu reeller erişim alıyor, indirme getirmiyor.
4. **Uygulama içi tutunma vasat, ölümcül değil.**
   - 1. gün dönüş %21,7, 7. gün %7,3 (Firebase).
   - Genel uygulama ortalaması 1. gün ~%25, 7. gün ~%8. Eğitim uygulamalarında 30. gün %2–3.
   - Kayıp en çok tanıtım ekranında (%28) ve metni bitirmede (açanların %37'si bitirmiyor).
5. **Ana sorunun cevabı.** 145 bin takipçi ve 364 bin erişim yalnız ~500 indirme üretiyor, çünkü:
   - içeriklerin neredeyse hepsi uygulamayı göstermiyor ve istemiyor;
   - izleyici reelden profile, profilden bağlantıya geçmeye davet edilmiyor;
   - viral reeller indirmeye en az eğilimli yabancı kitleyi getiriyor.

   Kanal ve ürün çalışıyor; köprü zayıf.

**Ekip kararı (büyüme planı, bölüm 7):** İlk iş, her hafta en az 2 içerikte uygulamayı ilk saniyelerde **göstermek**. Klasik reklam gibi anlatmıyoruz (Mehmet'in reel kuralı). Ölçüt: haftalık bağlantı tıklaması ve Instagram kaynaklı indirme.

---

## 1. Instagram performansı

### 1a. Hesap özeti (Meta Business Suite, Instagram, 5 Kas – 2 Ara, önceki 28 güne göre)

| Metrik | Değer | Değişim |
|---|---|---|
| Görüntüleme (Instagram) | 1.338.737 | (Facebook ile 1,6 Mn) %-25,7 |
| Erişim (tekil hesap) | 343,5 bin | %-36,8 |
| İçerik etkileşimi | 21,4 bin | %-44,1 |
| Profil ziyareti | 9,8 bin | %-29,4 |
| **Bağlantı tıklaması (biyografi)** | **480** | **%+76,5** |
| Takip | 5,2 bin | %-35 |

**Mehmet'in Instagram uygulamasındaki 30 günlük rakamları:**
- 1,7 Mn görüntüleme;
- 364 bin erişim;
- 571 bin takipçi görüntülemesi ve 900 binin üstünde takipçi olmayan görüntülemesi.

Pencere farkı (30 ve 28 gün, Facebook dahil olup olmadığı) farkı açıklıyor. Görüntülemelerin yaklaşık üçte ikisi takipçi olmayanlardan geliyor.

**Metricool** (3 Kas – 2 Ara, önceki 30 günle):

| Metrik | Son 30 gün | Önceki 30 gün |
|---|---|---|
| Kazanılan takipçi | 4.463 | 8.015 |
| Kaybedilen takipçi | 3.374 | 3.242 |
| **Net takipçi** | **+1.089** | +4.773 (15 Eki'deki 817 bin görüntülemeli reel dahil) |
| Takipçi sayısı (son okuma) | ~143,4 bin | |
| Reel | 23 | 28 |
| Gönderi | 10 | 11 |
| Hikâye | 27 | (ölçülmemiş) |
| Reel görüntülemesi | 845 bin | 1,42 Mn |
| Reel kaydetme | 3.237 | 10.194 |
| Reel paylaşımı | 987 | 2.110 |

**Okuma:** Önceki dönemde tek bir dev reel vardı (15 Eki). Onu çıkarınca düşüş daha küçük. Yine de kaydetme ve paylaşım üçte bire indi.

### 1b. Hikâyeler
- 30 günde 27 hikâye. Hikâye başına ortalama erişim ~1.300 (Metricool). Bu, takipçinin %1'i.
- **Hikâye bağlantısı tıklaması ölçülmüyor:** ne Metricool'da ne Meta Business Suite'te var.
- Android'de hikâye bağlantısından 44 hesap geldi (admin panel, `utm_campaign=story`). Bu hesaplar en iyi okuyan grup.
- *Tahmin:* iOS'ta da benzer oranda gelen var, ama Apple kaynağı uygulamaya vermiyor.

### 1c. İçerikler (Metricool, 3 Kas – 3 Ara reelleri)

| Reel (tarih) | Erişim | İzlenme | Paylaşım | Kaydetme | İlk 3 sn kaydırma | Uygulamadan söz |
|---|---|---|---|---|---|---|
| Cüzdan (16 Kas) | **191.004** | 345.311 | 213 | 914 | %50 | **İlk satırda: "kitap okuma uygulamamız profilde, ücretsiz indir"** |
| Babam hava durumu (2 Ara) | 34.930 (büyüyor; Meta'da 2 Ara günlük erişim 148 bin) | 67.884 | 24 | 193 | %43 | Sonda "Link profilde" |
| Komşu sandım (4 Kas) | 30.851 | 68.045 | 108 | 373 | %51 | 2. satırda "bir uygulama yaptım" |
| Kapıyı itmek (14 Kas) | 17.538 | 35.067 | 59 | 145 | %55 | Sonda |
| Şeker diyeti (13 Kas) | 16.575 | 35.044 | 44 | 90 | %56 | Yok |
| 20 kalıp listesi (20 Kas) | 15.865 | 23.772 | 2 | 207 | %68 | Sonda |
| Uygulama duyurusu (7 Kas) | 14.913 | 26.135 | 14 | 405 | %62 | Tamamı tanıtım |
| Medyan diğer 14 reel | ~10 bin | ~20 bin | ~25 | ~70 | %55–62 | Sonda |

- **En çok erişim, profil ziyareti ve takip:** Cüzdan (16–17 Kas) ve Babam (2 Ara). Meta'da bu üç gün 4.094 profil ziyareti ve 2.616 takip getirdi; ayın ziyaretlerinin %42'si.
- **Uygulama tanıtımı içeren içerikler:**
  - açık tanıtım (7 Kas) erişimi düşük, kaydetmesi yüksek;
  - ilk satırda söz eden Cüzdan hem viral oldu hem indirme getirdi;
  - sonda "Link profilde" diyen reellerde indirme sıçraması yok.

### 1d. Bağlantı tıklaması gün gün (Meta)

| Gün türü | Profil ziyareti | Bağlantı tıklaması | Oran |
|---|---|---|---|
| Sıradan günler (25 gün) | günde ~228 | günde ~14 | **%6,3** |
| Cüzdan günleri (16–17 Kas) | 2.509 | 91 | %3,6 |
| Babam günü (2 Ara) | 1.585 | 28 | %1,8 |

**Okuma:** Viral günlerde gelen yabancı kitle takip ediyor ama bağlantıya basmıyor. Sıradan günlerin %6,3'ü daha sadık kitleden. *Hipotez* (3 veri noktası).

---

## 2. Mağazalar

### 2a. App Store (App Store Connect, 2 Kas – 1 Ara)

| Metrik | Değer |
|---|---|
| Gösterim | 7,84 bin |
| Ürün sayfası görüntüleme | 1,17 bin |
| **İlk kez indirme** | **411** |
| Yeniden indirme | 9 |
| Dönüşüm (gösterim → indirme, günlük ort.) | %7,39 |
| Sayfa görüntüleme → indirme | %35 (hesaplandı; eğitim uygulamalarının iOS ortalaması %18,1) |
| Gelir (proceeds) | 63 $ |
| Uygulama içi satın alma | 19 |
| Etkin plan / ücretli plan | 13 / 7 |
| 7. gün indirmeden ödemeye | %1,44 |

**Kaynaklar (ilk kez indirme):**

| Kaynak | İndirme |
|---|---|
| Uygulama yönlendirmesi | **194** (Instagram 187, WhatsApp 5) |
| App Store arama | 185 |
| App Store göz atma | 14 |
| Web | 1 |

**Instagram'dan gelenler:**
- 453 gösterim, **187 indirme**, **46 $ gelir**, 285 oturum (yalnız izin verenler).
- Uygulamanın en değerli kaynağı.

- **Ülke dağılımı:** Bu turda çekilmedi. 30 Kasım raporunda iOS satın almaların hepsi Türkiye'den.
- **Önceki 30 gün:** Karşılaştırma yok, uygulama 31 Ekim'de yayına girdi.
- **Kampanya takibi çalışmıyor:** `/indir` bağlantısı App Store'a `ct=` kampanya etiketini taşıyor. Ama App Store Connect'in Campaigns raporu `pt=` (sağlayıcı kodu) de istiyor; adreste yok (`appsettings.json` → `PublicSite:AppStoreUrl`). Bu yüzden bio, hikâye ve reel ayrımı iOS'ta görünmüyor, hepsi "Instagram" altında toplanıyor.

### 2b. Google Play (Play Console, 5 Kas – 2 Ara, önceki 28 güne göre)

| Metrik | Değer | Değişim |
|---|---|---|
| Cihaz gösterimi | 897 | %+550 |
| **Cihaz edinme** | **179** | %+167 |
| İlk açılış | 98 | %+92 |
| Aylık etkin cihaz | 153 | %+147 |
| 7 gün elde tutulan cihaz | 7 | %-22 |
| Mağaza girişi dönüşümü (90 gün) | %54,09 (eğitim uygulamalarının Play ortalaması %34,4) | |
| Gelir | 0 TL | |
| Ortalama puan | 4,80 | -0,20 |

**Kaynak:**

| Kaynak | Edinme |
|---|---|
| Ücretli ve doğrudan (reklam yok; Instagram bağlantıları buraya düşüyor) | 122 |
| Play keşfetme | 47 |
| İlişkilendirilmemiş | 10 |

- **Ülke** (yüklü kullanıcı tabanı, 1 Ara): Türkiye %90, Azerbaycan %3,6, Türkmenistan %1,8, Kıbrıs %1,2.
- **Kullanıcı kaybı:** 21 Kas – 2 Ara arası 28 kişi, tablo sayfalı olduğu için yalnız bu 12 gün okunabildi. Oran hesaplanmadı.
- **İlk açılış 98, edinme 179:** Play'in kendi tanımları farklı. Admin panelde aynı dönemde 168 Android hesabı var; yani yükleyenlerin çoğu açıyor. Play'in "ilk açılış" sayısı eksik sayıyor (*hipotez*, 30 Kas raporundaki ile aynı).

---

## 3. Uygulama içi davranış (admin panel ve Firebase, 4 Kas – 4 Ara; testçi, geliştirici ve TestFlight hariç)

| Metrik | Değer | Kaynak |
|---|---|---|
| Yeni kurulum | 479 (iOS 297, Android 182) | Firebase |
| Dönemde açılan hesap | 492 | Admin panel |
| Misafir / kayıtlı (tüm zamanlar) | 478 / 69 (%87 misafir) | Admin panel |
| Aktif kullanıcı (30 gün, MAU) | 504 hesap · 630 cihaz | Admin panel · Firebase |
| Son 7 gün aktif (WAU) | 167 | Admin panel |
| Günlük aktif (DAU, son 8 gün) | 41–64, ort. ~49 | Firebase |
| DAU / MAU | ~%10 | Hesaplandı |
| Oturum | 1.508 (aktif cihaz başına 2,4) | Firebase |
| 1. gün dönüş | %21,7 (107/493) | Firebase |
| 7. gün dönüş | %7,3 (28/384) | Firebase |
| 30. gün dönüş | Ölçülemiyor (veri 11 Kasım'da başladı) | |
| Toplam okuma süresi (tüm zamanlar) | 86 sa 16 dk, hesap başına ~9,5 dk | Admin panel |
| Haftalık okuma (son hafta) | 150 hikâye bitirildi, 38.821 kelime okundu | Editör, 3 Ara |

**Huni (kişi, Firebase):**

| Adım | Kişi | İlk açılışa göre |
|---|---|---|
| İlk açılış | 479 | %100 |
| Tanıtımı bitirdi | 347 | %72 |
| Okumaya başladı | 336 | %70 |
| Kelimeye dokundu (çeviri) | 303 | %63 |
| Metni bitirdi | 211 | %44 |
| Ödeme ekranını gördü | 287 | %60 |
| Abone oldu (deneme dahil) | 25 | %5 |

**Kaynağa göre kalite** (admin panel, hesap; Android'de kaynak biliniyor):

| Kaynak | Hesap | 7 günde dönen | Okuma bitiren | Abone (deneme dahil) |
|---|---|---|---|---|
| iOS (kaynak yok) | 312 | %47 | %58 | 16 (%5) |
| Android Instagram bio | 62 | %45 | %48 | 1 |
| **Android Instagram hikâye** | 44 | **%52** | **%61** | 0 |
| Android Play organik | 50 | %34 | %36 | 0 |

**Okuma:** Instagram'dan gelen Android kullanıcısı, Play'de kendiliğinden bulan kullanıcıdan daha çok okuyor ve dönüyor. En kaliteli kanal hikâye bağlantısı (44 hesap, küçük örnek, *hipotez*).

**Çeviri ve ses:**
- Çeviri: kelimeye dokunma, ilk açılışların %63'ü.
- Ses dinleme olayı (`audio_listened`, `sentence_listened`) panelde var. Kişi sayısı bu turda çekilmedi. Eksik.

**"7 günde dönen %47" ile "7. gün dönüş %7,3" farkı:** İlki "ilk 7 gün içinde en az bir kez döndü", ikincisi "tam 7. gün döndü". İkisi de doğru, ölçtükleri farklı.

---

## 4. Premium ve gelir (admin panel ve App Store Connect, 3 Ara)

| Metrik | Değer |
|---|---|
| Ödeyen müşteri | **7**, hepsi iOS: 4 yıllık, 3 aylık |
| Erişimi süren | 16 (7 ücretli, 9 deneme) |
| Son 30 günde başlayan deneme | 15 (kayıt 31–46; 2'si Android) |
| Denemesiz satın alma (30 gün) | 2 iOS aylık (24, 33) · 1 Android (28, bitti) |
| Denemesi biten | 6. Ücrete dönen 3 (31, 32, 35), **%50** (küçük örnek). Dönmeyen 3'ün 2'si yenilemeyi kendisi kapatmıştı; 1'i (37, Android) ödeme alınamadı. |
| Ücretsizden aboneye (deneme dahil) | %5 (25/479 kişi, Firebase) |
| Ücretliye dönüşüm | %1,44 (App Store, 7. gün) |
| Gelir, 30 gün | iOS 63 $ (Instagram'dan gelenler 46 $) · Android 0 |
| Aylık yinelenen gelir | 6 $ (App Store) |
| Kullanıcı edinme maliyeti (CAC) | **0 TL nakit**, reklam yok. Gerçek maliyet Mehmet'in içerik zamanı. Hesaplanamaz. |
| En başarılı dönüşüm kaynağı | Instagram (iOS gelirinin %73'ü) |

---

## 5. Kaynaklar arası ilişkilendirme

| Soru | Cevap |
|---|---|
| Instagram'dan gelen kullanıcı sayısı tespit edilebiliyor mu? | **Evet, iki mağazada ayrı ayrı.** iOS 187 indirme (App Store, uygulama yönlendirmesi). Android 109 hesap (admin panel; bio 62, hikâye 44, gönderi 3). Toplam ~296, yani tüm indirmelerin **~%50'si**. |
| Biyografi bağlantısı mağaza indirmesine bağlanabiliyor mu? | Android'de evet (`utm_campaign=bio`, 62 hesap). iOS'ta hayır: `pt=` eksik, Apple kampanyayı göstermiyor. |
| Kampanya ya da kaynak takibi var mı? | `/indir` yönlendirmesi var, bio bağlantısında `utm_source=instagram` var, hikâyede `story`. **Bağlantı tıklaması sunucuda sayılmıyor** (`HomeController.Download` yalnız yönlendiriyor). |
| Sistemler arası tutarsızlık var mı? | Evet, açıklanabilir olanlar aşağıda. |
| Instagram'dan gelenler farklı davranıyor mu? | Evet, daha iyi. Android'de Instagram'dan gelenlerin okuma bitirme oranı %48–61; organikte %36. iOS'ta Instagram gelirin %73'ü. |
| En kaliteli kanal? | **Instagram hikâye bağlantısı** (Android, küçük örnek), sonra Instagram bio. |

**Tutarsızlıklar:**

| Ne | Değerler | Neden |
|---|---|---|
| Toplam indirme | Mağazalar 411 + 179 = 590 · Firebase 479 kurulum · admin panel 492 hesap | Mağaza indirmeyi, Firebase ilk açılışı, admin panel hesap açılışını sayıyor. Uygulamayı indirip hiç açmayanlar ve pencere farkı aradaki boşluk. |
| iOS | App Store 411, Firebase 297 | Apple'ın izin vermeyen cihazları ve indirilip açılmayanlar (*tahmin*). |
| Android | Play 98 ilk açılış, Firebase 182, admin panel 168 | Play'in ilk açılış sayısı düşük. |
| Görüntüleme | Metricool 1,21 Mn, Meta 1,34 Mn, Instagram uygulaması 1,7 Mn | Pencere (28/30 gün) ve sayım farkı. |
| Arama | App Store'da 185 indirme | Bir kısmı Instagram'da görüp adı arayanlar olabilir (*hipotez*; 17 Kasım'da arama eğrisi de yükseliyor). Instagram'ın gerçek payı %50'nin üstünde olabilir. |

---

## 6. Huni ve teşhis

Huni: Instagram erişimi → profil ziyareti → bağlantı tıklaması → mağaza → indirme → hesap → ilk okuma → aktif → abone.

| Aşama | Sayı | Önceki adıma dönüşüm | Kayıp | Kıyas | Kaynak |
|---|---|---|---|---|---|
| Instagram erişimi | 343.500 | – | – | | Meta, 28 gün |
| Profil ziyareti | 9.800 | %2,85 | %97,1 | Kendi sıradan günlerimiz: ~228/gün | Meta |
| Bağlantı tıklaması (bio) | 480 (+ ölçülmeyen hikâye tıklaması) | **%4,9** | **%95,1** | Sıradan günde %6,3, viral günde %1,8 | Meta |
| Mağaza sayfası (Instagram'dan) | iOS 453 gösterim · Android ölçülmüyor | | | | App Store |
| İndirme (Instagram'dan) | ~296 (iOS 187 + Android 109) | iOS %41 | %59 | Eğitim iOS ortalaması %18 | App Store, admin panel |
| İndirme (tümü) | 590 | | | | Mağazalar |
| İlk açılış | 479 | (%81 *tahmin*) | | | Firebase |
| Tanıtım bitti | 347 | %72 | %28 | | Firebase |
| İlk okuma | 336 | %97 | %3 | | Firebase |
| Metni bitirdi | 211 | %63 | %37 | | Firebase |
| 7. gün aktif | %7,3 | | | Genel medyan ~%8 | Firebase |
| Abone (deneme dahil) | 25 | %5 (ilk açılışa göre) | | | Firebase |
| Ödeyen (yeni, 30 gün) | ~5 | | | | Admin panel |

### En büyük kayıp nerede?
**Instagram içinde, profil ziyaretinden bağlantıya.**
- Erişimden profile %2,85 normal bir reel hesabı için kabul edilebilir; sektör kıyası için güvenilir bir kaynak bulamadık.
- Ama profile gelen 100 kişiden 95'i bağlantıya basmadan çıkıyor.
- Mağazaya ulaşan Instagram kullanıcısının ise %41'i indiriyor.

Yani mağazaya giden kişiyi değil, mağazaya gitmeyi isteten nedeni eksik bırakıyoruz.

**Değerlendirme:**

| Aşama | Teşhis | Gerekçe |
|---|---|---|
| **İçerik stratejisi** | **Asıl sorun** | Reeller İngilizce öğretiyor ve eğlendiriyor, ama uygulamayı göstermiyor. Uygulama yalnız açıklamanın son satırında geçiyor ve izleyicinin çoğu açıklamayı açmıyor. İlk satırda söz eden tek reel (Cüzdan) ayın en büyük indirme günlerini getirdi. 1 güçlü veri noktası, 3–4 destekleyen; *hipotez*, test edilmeli. |
| Uygulamanın tanıtımı | İkinci sorun | Profilde tek bağlantı var ve biyografide "Daily English'i İndir" yazıyor. "Neden indireyim?" sorusunun cevabı (ücretsiz, seviyene göre hikâye, dokun anlamı çıksın) profilde görünmüyor. Öne çıkan "New App" hikâyesi var, içeriği bu turda incelenmedi. |
| Mağaza sayfası | Sorun değil | iOS sayfa görüntülemeden indirmeye %35, Play %54; ikisi de eğitim ortalamasının üstünde. |
| Onboarding | Orta | Açanların %28'i tanıtımı bitirmiyor. Kural: yeni ekran yok; mevcut adımlar sadeleştirilebilir. |
| Elde tutma | Orta | 1. gün %21,7, 7. gün %7,3; genel medyanın biraz altında, eğitim için normal. Metni açanların %37'si bitirmiyor. "Sıradaki metin" kartı hatası (30 Kas) düzeltildi mi, kontrol edilecek. |

---

## 7. Büyüme planı (öncelik sırasıyla)

Hedef: aylık ~590 (mağaza) ya da ~500 (Mehmet'in sayımı) indirmeden **1.000'e**, sonra **2.000'e**.

**Hesap (*tahmin*):**
- 1.000 indirme için Instagram payı ~300'den ~700'e çıkmalı.
- Mağazadaki %41 dönüşüm sabit kalırsa mağazaya ~1.700 Instagram kullanıcısı gelmeli. Bu da bugünkü 480 bio tıklamasının yaklaşık 3,5 katı ya da aynı oranda hikâye tıklaması demek.
- **Erişimi artırmak gerekmiyor; erişilenin bağlantıya gelme oranını %0,14'ten ~%0,5'e çıkarmak yetiyor.**

| # | Öneri | Beklenen etki (*tahmin*) | Zorluk | KPI |
|---|---|---|---|---|
| 1 | **Haftada en az 2 reelde uygulama ekranı ilk 3 saniyede görünsün:** okuma ekranı, dokununca çıkan anlam, seviye. Reklam dili yok; hikâye uygulamanın içinde okunuyor gibi. Açıklamanın ilk satırına tek bir çağrı ("Bu hikâyenin devamı uygulamada, ücretsiz 👉 profil"). | Bağlantı tıklaması 480 → 900+ | Düşük (format değişikliği, iş Instagram ekibinde) | Haftalık bio tıklaması, Instagram kaynaklı indirme (App Store uygulama yönlendirmesi + Android `bio`) |
| 2 | **Her gün 1 hikâye, bağlantı etiketiyle:** o günün reelindeki metnin uygulamadaki hâli. En kaliteli kanal bu (%61 okuma bitirme), ama 30 günde yalnız 27 hikâye var. | Hikâye kaynaklı Android hesabı 44 → 100+; iOS'ta da benzer | Düşük | Android `utm_campaign=story` hesapları, hikâye erişimi |
| 3 | **Ölçümü kapat:** App Store bağlantısına `pt=` ekle (App Store Connect → Campaigns'tan sağlayıcı kodu). Her içerik türüne ayrı `utm_campaign` (bio, story, reel-<ad>) koy. `/indir` tıklamasını sunucuda say. | Doğrudan etki yok; hangi içeriğin indirme getirdiği görünür | Düşük (editör, yarım gün) | Kampanya bazında indirme (iOS Campaigns raporu) |
| 4 | **Viral reele hemen ikinci adım:** bir reel 48. saatte normalin 3 katını geçerse ertesi gün o kitleye uygulamayı gösteren bir devam reeli ve sabitlenmiş yorum ("devamı uygulamada"). Babam reeli bugün bu durumda. | Viral günlerin %1,8'lik tıklama oranını %4–6'ya çıkarma | Düşük | Viral sonrası 3 günün bio tıklaması |
| 5 | **Profil vitrini:** biyografi ikinci satırı "Ücretsiz · seviyene göre kısa hikâyeler · dokun, anlamı çıksın". Sabitlenmiş 3 gönderiden biri uygulamanın 15 saniyelik gösterimi. | Ziyaret → tıklama %4,9 → %7 | Düşük | Ziyaret → tıklama oranı (Meta) |
| 6 | ~~**Tanıtımı kısalt**~~ *(askıda, bkz. Düzeltme)* (yeni ekran eklemeden): bitirmeyen %28'in hangi adımda çıktığını editör bulsun, o adımı sadeleştir. | Tanıtım %72 → %80, okumaya başlayan +40 kişi/ay | Orta (kod) | `onboarding_completed / first_open` |
| 7 | **İlk metni bitirt:** açanların %37'si bitirmiyor. İlk metin ~5 dakika ve sesli; "sıradaki metin" kartı hatasının düzeldiği doğrulanmalı. | Metin bitiren %44 → %55; 7. gün dönüş %7 → %10 | Orta | `reading_completed / first_open`, 7. gün dönüş |
| 8 | **Premium:** deneme bitmeden hatırlatma her denemede gitsin (37'de gitmemişti, kuyruk 29). Ödeme ekranı ilk metin bitmeden açılmasın (*hipotez*; açılış zamanı editörden). | Deneme → ücret %50'yi koru; abone olma %5 → %7 | Orta | Deneme → ücret, ödeme ekranı → satın alma |
| 9 | **2.000 için:** Instagram tek başına yetmeyebilir. Önce 1–3 oturdu mu bakılır. Sonra TikTok'ta aynı formatın uygulama gösterimli hâli (zaten çapraz paylaşım var, uygulama vurgusu yok) ve App Store arama için anahtar kelime çalışması (arama zaten 185 indirme getiriyor). | +500–1.000 | Orta | Kanal bazında indirme |

**Sıra:**
- 1, 2 ve 3 bu hafta (ekip kararı).
- 4 ve 5 gelecek hafta.
- 6 ve 7 editör kuyruğuna.
- 8 sürüyor.
- 9, 1.000'e ulaşınca.

**Nasıl karar vereceğiz:**
- 2 hafta sonra (18 Aralık) haftalık bio ve hikâye tıklamasına ve Instagram kaynaklı indirmeye bakılacak.
- 1 ve 2 tıklamayı en az %50 artırmadıysa format yeniden düşünülecek.

---

---

## Düzeltme (4 Ara 00:55): onboarding bitirme oranı doğrulanmadı

Mehmet'in sorusu üzerine koddan ve veriden yeniden bakıldı. **"Açanların %28'i tanıtımı bitirmiyor" cümlesi doğrulanmış bir ölçüm değil.** Elimizde üç ölçüm var, üçü de farklı şey sayıyor:

| Ölçüm | Sonuç | Ne sayıyor | Sorun |
|---|---|---|---|
| Firebase (admin Analitik) | 347 / 479 = **%72** | 30 günde `first_open` yapan kişi ile `onboarding_completed` yapan kişi, **birbirinden bağımsız** sayılıyor (`FirebaseAnalyticsReports.cs`, olay başına `totalUsers`) | Aynı kişiyi izleyen bir huni değil. Yeniden kurup giriş yapan (onboarding'i görmeyen) de paydada. |
| Veritabanı kohortu (admin İlk Deneyim, 4 Kas – 4 Ara) | 370 / 495 hesap = **%74,7** | Hesap açanlardan kaçında `onboarding_completed` olayı var | Hesap çoğunlukla onboarding'in **sonunda** açılıyor (`_ensureAccountThenPersist`). Yarıda bırakanın çoğu bu kohorta hiç girmiyor. Olayı olmayan 125 hesap: seviye ölçümünü seçip (hesap orada açılıyor) sonra bırakanlar, giriş ekranından gelenler ya da olayı ulaşmayanlar. Ayrımı bilinmiyor. |
| Kimliksiz ekran sayacı (İlk Deneyim) | "commitment" 254 → "plan_summary" 244 = **%96** | Ekran başına açılma; yarıda bırakanlar dahil | Sayaç tutarsız. 1. ekran 214, 14. ekran 254: doğrusal bir akışta sonraki ekran öncekinden kalabalık olamaz. Toplam da hesap sayısının yarısı. Sürüm farkı ya da sayacın gönderilemediği durumlar olabilir. **Güvenilmez.** |

30 Kasım'da GA'dan okunan oran: tanıtıma başlayan 365 → bitiren 288, %79 (19 gün).

**Sonuç:**
- Tanıtımdaki gerçek kayıp bilinmiyor; %4 ile %28 arasında bir yerde.
- Öneri 6 ("tanıtımı kısalt, %72 → %80") **askıya alındı**. Önce ölçüm doğrulanacak (kuyruk 41.5).
- Huninin geri kalanı da Firebase'in bağımsız sayımları. Veritabanı kohortuyla yakın çıkıyor:
  - okumaya başlayan %71,7, Firebase %70;
  - metin bitiren %43, Firebase %44;
  - 1. gün dönüş %25,2 (121/480), Firebase %21,7;
  - 7. gün dönüş %7,1 (27/380), Firebase %7,3.
- Bu adımlar için yön değişmiyor; ama hepsi "bu adımı en az bir kez yapan kişi" sayımı. Sıra zorlanmıyor.

## Turlarda elenenler
- **"Daha çok viral içerik üret":** elendi. Veri, viral günlerin en düşük tıklama oranını verdiğini gösteriyor (%1,8).
- **"Ücretli reklam (Meta Ads)":** şimdilik elendi. Önce organik köprü kurulmalı. Mağaza dönüşümü iyi olduğu için reklam ileride verimli olabilir, ama önce ölçüm (öneri 3) gerekli.
- **"Mağaza sayfasını yeniden tasarla":** elendi. İki mağazada da dönüşüm ortalamanın üstünde.
- **"Onboarding'e kaynak sorusu ekle":** elendi (Mehmet'in kuralı: onboarding'e yeni soru yok).

## İtirazlar
- **Nassim Talip:** "Cüzdan etkisi" tek bir güçlü veri noktası. Viral oluşu ile ilk satırdaki tanıtım birbirinden ayrılamıyor. **Kabul edildi:** öneri 1 test olarak yazıldı, 2 haftalık ölçütü var.
- **Nassim Talip:** Android hikâye grubu 44 hesap, "en kaliteli kanal" demek için az. **Kabul edildi:** *hipotez* etiketiyle bırakıldı.
- **Steve Sağlam:** 7. gün dönüş %7,3, 384 kişiden 28; ±%3 oynayabilir. **Kabul edildi.**

## Eksik veriler
- Hikâye bağlantısı tıklaması (Meta ve Metricool vermiyor).
- iOS'ta içerik türüne göre kaynak (`pt=` eksik).
- iOS ülke dağılımı (bu turda çekilmedi).
- Android kaldırma oranı (yalnız 12 gün okunabildi).
- 30. gün dönüş (veri yetersiz).
- Kullanıcı başına okunan metin sayısı ve ses kullanan kişi sayısı (panelde olay var; kişi sayısı editörden).

## Kaynaklar
- Meta Business Suite, Instagram istatistikleri (5 Kas – 2 Ara)
- Metricool brandId 7277012 (evolution ve reels)
- App Store Connect, Analytics: Overview, Sources, App Referrers (2 Kas – 1 Ara)
- Play Console: Kullanıcı sayısını artırın, İstatistikler (5 Kas – 2 Ara)
- Admin panel: Analitik, Kullanıcılar, Abonelikler (4 Ara 00:00)
- Kod: `Controllers/Web/StoreRedirect.cs`, `HomeController.cs` (Download), `appsettings.json`
- Kıyaslar:
  - Business of Apps, eğitim uygulamaları: iOS mağaza dönüşümü %18,1, Play %34,4, 30. gün %2;
  - UXCam 2026 medyanı: 1. gün %25, 7. gün %8.
