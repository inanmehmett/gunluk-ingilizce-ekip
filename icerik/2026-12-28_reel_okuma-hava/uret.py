# Paragraf okuma reeli: ders kitabı sayfası, altı çizili ifadeler (Mehmet onayı 25 Ara 22:40).
# python3 uret.py spec.json klip.MOV cikti.mp4   |  paragrafta **ifade** = altı çizili
import sys,os,json,subprocess,re
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','2026-12-24_carousel_eski-yilbasi'))
from uret import font,sar,BG,INK,LAB,ACC
from PIL import Image,ImageDraw,ImageFilter
s=json.load(open(sys.argv[1],encoding='utf-8')); W,H=1080,1920; X0,X1=95,945; P=44; b=s.get('punto',46); LH=int(b*1.4)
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
kh=74+len(sat)*LH+34; ks=s.get('sayfa_y',560)
o=Image.new('RGBA',(W,H),(0,0,0,0))
g=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(g).rounded_rectangle((X0,ks+14,X1,ks+kh+14),14,fill=(0,0,0,150)); o.alpha_composite(g.filter(ImageFilter.GaussianBlur(22)))
# kanca: kiremit bant üstünde beyaz, satır satır, '|' ile bölünür
fk=font(s.get('kanca_punto',64),900); L=s['kanca'].split('|'); BH=94; d=ImageDraw.Draw(o); y=ks-34-len(L)*BH; ka=0
gl=Image.new('RGBA',(W,H),(0,0,0,0)); dg=ImageDraw.Draw(gl)
kut=[]
for l in L:
    tw=d.textlength(l,font=fk); kut.append((520-tw/2-26,y,520+tw/2+26,y+BH,l)); ka+=(tw+52)*BH; y+=BH
for q in kut: dg.rounded_rectangle((q[0],q[1]+10,q[2],q[3]+10),12,fill=(0,0,0,130))
o.alpha_composite(gl.filter(ImageFilter.GaussianBlur(16))); d=ImageDraw.Draw(o)
for q in kut: d.rounded_rectangle(q[:4],12,fill=ACC+(255,)); d.text((520,(q[1]+q[3])/2-2),q[4],font=fk,fill=(255,255,255,255),anchor='mm')
print('kaplama %%%.1f'%(100*((X1-X0)*kh+ka)/(W*H)),'kanca ustu',int(kut[0][1]))
d=ImageDraw.Draw(o); d.rounded_rectangle((X0,ks,X1,ks+kh),14,fill=BG+(255,))
d.text((X0+P,ks+52),'READING',font=font(30,800),fill=ACC,anchor='ls'); d.text((X1-P,ks+52),s['seviye'],font=font(30,800),fill=LAB,anchor='rs')
d.line((X0+P,ks+70,X1-P,ks+70),fill=(222,209,190),width=3)
y=ks+70+LH-4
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
o.save('/tmp/v/sayfa.png'); print('satır',len(sat),'sayfa',ks,ks+kh)
v,t=s['hiz'],s['sure']
subprocess.run(['ffmpeg','-v','error','-y','-ss',str(s['bas']),'-t',str(t*v+.3),'-i',sys.argv[2],'-i','/tmp/v/sayfa.png','-filter_complex',
 f"[0:v]setpts=(PTS-STARTPTS)/{v},fps=30,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,{s['renk']},format=yuv420p[b];[b][1:v]overlay=0:0:format=auto,format=yuv420p[v]",
 '-map','[v]','-t',str(t),'-c:v','libx264','-crf','20','-preset','medium','-movflags','+faststart',sys.argv[3]],check=True)
