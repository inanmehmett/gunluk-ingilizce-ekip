# Reel: C1 teleprompter, Ebbinghaus / spacing effect (30 Kas, Mehmet onayı 18:38 "diğerini tamamla")
İlk teleprompter denemesi. 61 sn. 0–3 hook kartı "If you understand this, / your English may be C1." (Mehmet'in açık isteği; seviye-iddiası kuralına istisna, "may be"). 3–58 metin alttan yukarı kayar, 32.5 px/sn (~126 kelime/dk), orta bant parlak, üst-alt maskeyle soluk. 58–61 "Anladıysan / yorumlara yaz."
Arka plan: IMG_6301 (gün batımı göl), 0.31 hız, bulanık, koyu. Render: build.py + ffmpeg (komut bu dosyanın sonunda değil, oturumda; yeniden üretimde build.py + overlay y ifadesi).
Kaynak: Ebbinghaus 1885; Murre & Dros 2015 PLOS ONE. Kesin yüzde yok.
Yayın: Mehmet karar verecek (Türkçe kelimeler 30 Kas 19:30).

Sesli sürüm (20:08, Mehmet onayı): ElevenLabs Michael Dan (British Documentary Narrator), Multilingual v2, hız 0.95, Generation 1. Ses 3. sn'de başlar, 46.7 sn. Teleprompter sesin sessizlik aralıklarına göre parça parça zamanlandı (yexpr.txt). Toplam 53.5 sn. Kural 4 (yapay zekâ sesi yok) için Mehmet'in açık isteğiyle istisna.

Altın sürüm (20:14, Mehmet: 'if you understand yeni tarzda, golden parlama ile metin takibi'): kutusuz büyük başlık, 'may be C1.' altın parlamalı; okunan satır altın + glow, diğerleri soluk beyaz. build2.py + fc.txt + run.sh. Yayınlanacak sürüm bu.

FINAL (20:30, Mehmet: 'if you understand kısmına da ses'): Başlık da Michael Dan sesiyle (hook.mp3, 0.3 sn'de). 'may be C1.' sesle birlikte 3.0 sn'de altın parlayarak belirir. Anlatım 4.6 sn'de başlar. Toplam 55.1 sn. fc3.txt + run3.sh. Yayınlanacak sürüm.

KELİME KELİME sürüm (21:08, Mehmet: 'başlıkta takip yok, satır satır ve senkron değil; kelime kelime'). Hizalama: espeak-ng ile kelime kelime sentez + MFCC DTW (align.py), sonra ses kaydındaki duraklamalara sabitleme (words_ref.json). render.py kare kare çizer (okunan kelime altın parlama, okunmuşlar beyaz, gelecekler soluk; başlık da kelime kelime). Toplam 55 sn. Yayınlanacak sürüm: 2026-11-30_C1_kelime.mp4.
