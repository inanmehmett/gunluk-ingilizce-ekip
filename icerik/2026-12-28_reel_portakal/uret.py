# Portakal: "Babam" reelinin krem kutusu, 25 Ara'daki belirgin kanca bandı; gün batımı kutunun altında kalır.
# python3 uret.py spec.json klip.MOV cikti.mp4
import sys,os,json,subprocess
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','2026-12-24_carousel_eski-yilbasi'))
from uret import font,ACC
from PIL import Image,ImageDraw,ImageFilter
s=json.load(open(sys.argv[1],encoding='utf-8')); W,H=1080,1920; CX=530
b=s['punto']; LH=int(b*1.58); fn=font(b,480); fk=font(66,900); BH=98; P=36
o=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(o)
en=max(d.textlength(l,font=fn) for l in s['satirlar'])+2*P; x0=int(CX-en/2); x1=int(CX+en/2)
y=s['ust']; kut=[]; alan=0
for l in s['kanca']:
    t=d.textlength(l,font=fk); kut.append((CX-t/2-28,y,CX+t/2+28,y+BH,l)); alan+=(t+56)*BH; y+=BH
ky=y+30; h=sum(LH if l else LH//2 for l in s['satirlar'])+2*P-14
g=Image.new('RGBA',(W,H),(0,0,0,0)); dg=ImageDraw.Draw(g)
for q in kut: dg.rounded_rectangle((q[0],q[1]+10,q[2],q[3]+10),12,fill=(0,0,0,110))
dg.rounded_rectangle((x0,ky+12,x1,ky+h+12),14,fill=(0,0,0,120)); o.alpha_composite(g.filter(ImageFilter.GaussianBlur(20))); d=ImageDraw.Draw(o)
for q in kut: d.rounded_rectangle(q[:4],12,fill=ACC+(255,)); d.text((CX,(q[1]+q[3])/2-2),q[4],font=fk,fill=(255,255,255,255),anchor='mm')
d.rounded_rectangle((x0,ky,x1,ky+h),14,fill=(251,226,192,255)); yy=ky+P+b-4
for l in s['satirlar']:
    if not l: yy+=LH//2; continue
    d.text((x0+P,yy),l,font=fn,fill=(28,28,28,255),anchor='ls'); yy+=LH
print('kutu',x0,x1,'y',ky,ky+h,'kaplama %%%.1f'%(100*((x1-x0)*h+alan)/(W*H))); assert x0>=65 and x1<=1000
o.save('/tmp/v/portakal.png'); v,t,z=s['hiz'],s['sure'],s['buyut']; sw,sh=int(1080*z)//2*2,int(1920*z)//2*2; cx=int(s['gunes_x']*z-CX)
subprocess.run(['ffmpeg','-v','error','-y','-ss',str(s['bas']),'-i',sys.argv[2],'-i','/tmp/v/portakal.png','-filter_complex',
 f"[0:v]setpts=(PTS-STARTPTS)/{v},fps=30,scale={sw}:{sh}:flags=lanczos,crop=1080:1920:{cx}:0,format=yuv420p[b];[b][1:v]overlay=0:0:format=auto,format=yuv420p[v]",
 '-map','[v]','-an','-t',str(t),'-c:v','libx264','-crf','19','-preset','medium','-movflags','+faststart',sys.argv[3]],check=True)
