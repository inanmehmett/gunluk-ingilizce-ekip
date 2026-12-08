# Okuma hızına göre zamanlama (Mehmet 9 Ara): balon okuyan kelimeye gelmeden AÇILMAZ; geldiği anda ya da hemen sonra açılır.
# kullanım: python3 zamanla.py spec.json [wpm=120]   → spec'e dokunma, bitis, sure yazar.
# Hız kaynağı: yabancı dilde okuyan orta seviye öğrenciler ~100–150 kelime/dk (Shimono 2018 derlemesi,
# Reading in a Foreign Language 30(1)); ana dilde yetişkin ortalaması 238 kelime/dk (Brysbaert 2019).
# Varsayılan 120: öğrenci aralığının alt-ortası. Daha yavaş seçmek balonu geciktirir (önce açılma riski azalır).
import sys, json, re
p=sys.argv[1]; wpm=float(sys.argv[2]) if len(sys.argv)>2 else 120.0
s=json.load(open(p)); L=s['satirlar']
BASLA=0.5                                   # ilk kareyi fark etme
HOOK=len(s['hook'].split())*60/238          # Türkçe hook, ana dil hızı
w=lambda t: len(re.findall(r"[A-Za-z0-9’'%-]+",t))
N=sum(w(l) for l in L); son=BASLA+HOOK+N*60/wpm
s['okuma_hizi']=wpm
k=s.get('kelime')
if k:
    li=k['satir']-1; l=L[li]; once=sum(w(x) for x in L[:li])+w(l[:l.index(k['yazi'])])+1
    t=BASLA+HOOK+once*60/wpm
    k['dokunma']=round(t+0.3,1); k['bitis']=round(k['dokunma']+3.5,1)
    print(f"{k['yazi']}: {once}. kelime → okuyan {t:.1f} sn'de ulaşır, balon {k['dokunma']}–{k['bitis']} sn")
s['sure']=round(max(15.0, son+1.0, (k['bitis']+0.6) if k else 0),1)
print(f"{N} kelime, {wpm:.0f} k/dk: metin {son:.1f} sn'de biter → video {s['sure']} sn")
json.dump(s,open(p,'w'),ensure_ascii=False,indent=1)
