# Okuma hızına göre balon zamanlaması (Mehmet 9 Ara): balon, okuyan kelimeye gelmeden AÇILMAZ; geldiği anda ya da hemen sonra açılır.
# kullanım: python3 zamanla.py spec.json [wpm=120] [--uzat]
#   Varsayılan: video 15 sn kalır (kazanan reellerin süresi). Balon 15 sn'ye sığmıyorsa hata verir ve sığan en geç kelimeyi söyler.
#   --uzat: video, metnin bu hızla bitişine göre uzatılır (viral riski: Instagram "sonuna kadar izleme"yi ölçüyor; önerilmez).
# Hız kaynağı: yabancı dilde orta seviye okuyucular ~100–150 kelime/dk (Shimono 2018 derlemesi, Reading in a Foreign Language 30(1));
# ana dilde yetişkin ortalaması 238 kelime/dk (Brysbaert 2019). Varsayılan 120: öğrenci aralığının alt-ortası.
import sys, json, re
a=[x for x in sys.argv[1:] if not x.startswith('--')]; uzat='--uzat' in sys.argv
p=a[0]; wpm=float(a[1]) if len(a)>1 else 120.0
s=json.load(open(p)); L=s['satirlar']
BASLA=0.5; HOOK=len(s['hook'].split())*60/238; ACIK=3.5; KAPANIS=0.6
w=lambda t: len(re.findall(r"[A-Za-z0-9’'%-]+",t))
N=sum(w(l) for l in L); son=BASLA+HOOK+N*60/wpm
sure=round(max(15.0, son+1.0),1) if uzat else float(s.get('sure',15) if s.get('sure',15)<=15 else 15)
s['okuma_hizi']=wpm; s['sure']=sure
k=s.get('kelime')
if k:
    li=k['satir']-1; l=L[li]; once=sum(w(x) for x in L[:li])+w(l[:l.index(k['yazi'])])+1
    t=BASLA+HOOK+once*60/wpm; k['dokunma']=round(t+0.3,1); k['bitis']=round(k['dokunma']+ACIK,1)
    enson=int((sure-KAPANIS-ACIK-0.3-BASLA-HOOK)*wpm/60)
    print(f"{k['yazi']}: {once}. kelime → okuyan {t:.1f} sn'de ulaşır, balon {k['dokunma']}–{k['bitis']} sn (video {sure} sn; balon için en geç {enson}. kelime)")
    assert k['bitis']<=sure-KAPANIS+1e-9, f"balon {sure} sn'ye sığmıyor: daha erken bir kelime seç (en geç {enson}. kelime) ya da --uzat"
print(f"{N} kelime, {wpm:.0f} k/dk: öğrenci metni {son:.1f} sn'de bitirir; video {sure} sn (döngüde kalanı okur)")
json.dump(s,open(p,'w'),ensure_ascii=False,indent=1)
