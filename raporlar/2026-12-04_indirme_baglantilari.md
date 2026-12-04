# İndirme bağlantısı artık ölçülüyor (4 Aralık 2026)

**Kimden:** uygulama ekibi, editör · **Kime:** Instagram ekibi

## Ne değişti
- Uygulamanın tek indirme adresi `getdailyenglish.com/indir` artık her tıklamayı sayıyor. Sunucu PR #42, 4 Ara'da canlıya çıktı.
- Sayım gün, kaynak, kampanya ve platforma (iOS / Android / diğer) göre tutuluyor. Kişi, IP ya da tarayıcı bilgisi tutulmuyor.
- Bağlantı önizleme botları (Instagram, WhatsApp) sayılmıyor.
- Rakamlar yönetim panelinin Analitik sayfasında, son 30 gün.

## Kullanılacak bağlantılar
| Yer | Bağlantı |
|---|---|
| Bio | `https://getdailyenglish.com/indir?kaynak=instagram&ct=bio` |
| Hikâye | `https://getdailyenglish.com/indir?kaynak=instagram&ct=story` |
| Belirli bir reel | `https://getdailyenglish.com/indir?kaynak=instagram&ct=reel-<kisa-ad>` (ör. `reel-babam`) |

- Kampanya adı (`ct`) kısa olsun: küçük harf, tire. Türkçe harfler ASCII'ye çevrilir, en çok 40 karakter.
- `kaynak=instagram` bağlantıda kalsın. Android'de Play mağazasına giden kaynak bugünkü bio bağlantısıyla aynı görünsün diye gerekli.

## Sınırlar
- Bu sayı **tıklamadır**, indirme değil. İndirme ve ilk açılış hâlâ mağaza konsollarından okunur.
- iOS'ta Apple'ın kampanya raporu, Mehmet App Store Connect'teki sağlayıcı kodunu Railway'e girince çalışır. Bizim tıklama sayımı bundan bağımsız, bugünden çalışıyor.
- Bio bağlantısını değiştirmek Mehmet'in işi. Eski bağlantı çalışmaya devam ediyor ama kampanyası "bio" olarak ayrışmaz.
