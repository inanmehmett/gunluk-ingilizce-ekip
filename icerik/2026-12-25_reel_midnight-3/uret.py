# The Midnight Message bölümleri: siyah beyaz, kırmızı başlık, ortalı sabit yazı (yayındaki 1. bölümün biçimi).
# python3 uret.py spec.json klip.MOV cikti.mp4
import sys,os,json,subprocess
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','2026-12-24_carousel_eski-yilbasi'))
from uret import font,sar,emoji
from PIL import Image,ImageDraw,ImageFilter
s=json.load(open(sys.argv[1],encoding='utf-8')); W,H=1080,1920
def ciz(d,im,golge):
    k=(0,0,0,255) if golge else None; y=s.get('y',420)
    f=font(34,700); d.text((W//2,y),s['bolum'],font=f,fill=k or (205,205,205,255),anchor='ms'); y+=92
    f=font(60,800)
    for l in sar(d,s["baslik"],f,s.get("ben",860)): d.text((W//2,y),l,font=f,fill=k or (240,52,60,255),anchor='ms'); y+=72
    y+=52
    for p in s['paragraflar']:
        msj=p.startswith('💬'); son=p.startswith('*'); t=p.lstrip('💬* ').strip()
        b=s.get('punto',56); f=font(b,500 if not (msj or son) else 700)
        L=sar(d,t,f,s.get("en",840))
        for i,l in enumerate(L):
            x=W//2
            if msj and i==0:
                x+=32
                if not golge: emoji(im,'💬',int(x-d.textlength(l,font=f)/2-46),y-18,54)
            d.text((x,y),l,font=f,fill=k or (255,255,255,255),anchor='ms'); y+=int(b*1.215)
        y+=30
    return y
g=Image.new('RGBA',(W,H),(0,0,0,0)); ciz(ImageDraw.Draw(g),g,True); g=g.filter(ImageFilter.GaussianBlur(9))
o=Image.new('RGBA',(W,H),(0,0,0,0)); o.alpha_composite(g); o.alpha_composite(g)
son=ciz(ImageDraw.Draw(o),o,False); o.save('/tmp/v/yazi.png'); print('alt sınır',son)
v=s['hiz']; t=s['sure']
subprocess.run(['ffmpeg','-v','error','-y','-ss',str(s['bas']),'-t',str(t*v+.3),'-i',sys.argv[2],'-i','/tmp/v/yazi.png','-filter_complex',
 f"[0:v]setpts=(PTS-STARTPTS)/{v},fps=30,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,format=gray,eq=contrast=1.12:brightness={s.get('isik',-0.20)}:gamma=0.78,vignette=PI/4.5,format=yuv420p[b];[b][1:v]overlay=0:0:format=auto,format=yuv420p[v]",
 '-map','[v]','-t',str(t),'-c:v','libx264','-crf','19','-preset','medium','-movflags','+faststart',sys.argv[3]],check=True)
