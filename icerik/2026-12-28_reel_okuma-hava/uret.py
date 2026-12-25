# Paragraf okuma reeli: ders kitabı sayfası, altı çizili ifadeler (Mehmet onayı 25 Ara 22:40).
# python3 uret.py spec.json klip.MOV cikti.mp4   |  paragrafta **ifade** = altı çizili
import sys,os,json,subprocess,re
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','2026-12-24_carousel_eski-yilbasi'))
from uret import font,sar,BG,INK,LAB,ACC
from PIL import Image,ImageDraw,ImageFilter
s=json.load(open(sys.argv[1],encoding='utf-8')); W,H=1080,1920; X0,X1=60,1020; P=62; b=s.get('punto',54); LH=int(b*1.5)
fn,fb=font(b,480),font(b,700); d0=ImageDraw.Draw(Image.new('RGB',(10,10)))
toks=[]; v=False
for part in re.split(r'(\*\*)',s['paragraf']):
    if part=='**': v=not v; continue
    for w in re.findall(r'\S+|\s+',part): toks.append((w,v))
# boşluksuz komşu parçaları (ifade + noktalama) tek kelime say
kel=[]; cur=[]
for w,v in toks:
    if w.isspace(): 
        if cur: kel.append(cur); cur=[]
    else: cur.append((w,v))
if cur: kel.append(cur)
gen=lambda k: sum(d0.textlength(w,font=fb if v else fn) for w,v in k); bos=d0.textlength(' ',font=fn); mw=X1-X0-2*P
sat=[];c=[];cw=0
for k in kel:
    g=gen(k)
    if c and cw+bos+g>mw: sat.append(c); c=[k]; cw=g
    else: cw+= (bos if c else 0)+g; c.append(k)
sat.append(c)
kh=150+len(sat)*LH+92; ks=s.get('sayfa_y',470)
o=Image.new('RGBA',(W,H),(0,0,0,0))
g=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(g).rounded_rectangle((X0,ks+14,X1,ks+kh+14),14,fill=(0,0,0,150)); o.alpha_composite(g.filter(ImageFilter.GaussianBlur(22)))
fk=font(62,800); L=sar(d0,s['kanca'],fk,s.get('kanca_en',900))
for renk,blur in (((0,0,0,230),10),((255,255,255,255),0)):
    t=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(t); y=ks-60-(len(L)-1)*76
    for l in L: d.text((W//2,y),l,font=fk,fill=renk,anchor='ms'); y+=76
    if blur: t=t.filter(ImageFilter.GaussianBlur(blur)); o.alpha_composite(t)
    o.alpha_composite(t)
d=ImageDraw.Draw(o); d.rounded_rectangle((X0,ks,X1,ks+kh),14,fill=BG+(255,))
d.text((X0+P,ks+68),'READING',font=font(30,800),fill=ACC,anchor='ls'); d.text((X1-P,ks+68),s['seviye'],font=font(30,800),fill=LAB,anchor='rs')
d.line((X0+P,ks+90,X1-P,ks+90),fill=(222,209,190),width=3)
y=ks+90+LH-4
for r in sat:
    x=X0+P; cizgi=None
    for i,k in enumerate(r):
        if i:
            if cizgi is not None and k[0][1]: d.line((x,y+13,x+bos,y+13),fill=ACC,width=5)
            x+=bos
        for w,v in k:
            f=fb if v else fn; tw=d.textlength(w,font=f); d.text((x,y),w,font=f,fill=INK,anchor='ls')
            if v: d.line((x,y+13,x+tw,y+13),fill=ACC,width=5)
            x+=tw
        cizgi=True if k[-1][1] else None
    y+=LH
d.text((X1-P,ks+kh-34),'@gunluk_ingilizce',font=font(26,500),fill=LAB,anchor='rs')
o.save('/tmp/v/sayfa.png'); print('satır',len(sat),'sayfa',ks,ks+kh)
v,t=s['hiz'],s['sure']
subprocess.run(['ffmpeg','-v','error','-y','-ss',str(s['bas']),'-t',str(t*v+.3),'-i',sys.argv[2],'-i','/tmp/v/sayfa.png','-filter_complex',
 f"[0:v]setpts=(PTS-STARTPTS)/{v},fps=30,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,{s['renk']},format=yuv420p[b];[b][1:v]overlay=0:0:format=auto,format=yuv420p[v]",
 '-map','[v]','-t',str(t),'-c:v','libx264','-crf','20','-preset','medium','-movflags','+faststart',sys.argv[3]],check=True)
