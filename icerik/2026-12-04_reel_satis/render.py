import subprocess, numpy as np, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H,FPS,DUR=1080,1920,30,15.0
BG=(250,243,234); INK=(40,32,28); OR=(236,124,44); PE=(255,227,190); GR=(140,128,118)
F='/home/claude/reklam/ad/assets/Literata.ttf'
def font(sz,w=700):
    f=ImageFont.truetype(F,sz); f.set_variation_by_axes([24,w]); return f
def ease(x): x=max(0,min(1,x)); return 1-(1-x)**3
def clamp(x): return max(0,min(1,x))
# --- screens
ok=Image.open('/home/claude/reklam/ad/assets/okuma.png').convert('RGB')
ks=Image.open('/home/claude/reklam/ad/assets/kesfet.png').convert('RGB')
for s in (ok,ks): ImageDraw.Draw(s).rectangle([0,0,s.width,118],fill=BG)
ImageDraw.Draw(ok).rectangle([370,622,440,636],fill=PE)
# words from OCR, sentence 2.. ; order by line
words=[]
for ln in open('out.tsv').read().splitlines()[1:]:
    p=ln.split('\t')
    if len(p)<12 or not p[11].strip() or float(p[10])<60: continue
    x,y,w,h=map(int,p[6:10])
    if 600<y<1000 and w>20: words.append((x,y,w,h,p[11]))
LINES=[650,752,855,958]  # line tops
def ltop(y): return min(LINES,key=lambda L:abs(L-y))
words=[(x,ltop(y),w,p) for x,y,w,h,p in words]
words.sort(key=lambda a:(a[1],a[0]))
start=[i for i,a in enumerate(words) if a[3]=='His'][0]; words=words[start:]
base=np.asarray(ok).astype(np.float32)
bgv=np.array(BG,np.float32)
def screen_read(k,u):
    """k words fully read, u underline progress on word k"""
    im=ok.copy(); arr=np.asarray(im).astype(np.float32)
    out=arr.copy()
    for i,(x,y,w,p) in enumerate(words[:k+1]):
        nx=[a for a in words if a[1]==y and a[0]>x]
        x0=x-8 if not any(a[1]==y and a[0]<x for a in words[:i]) else x-4
        x1=(min(a[0] for a in nx)-4) if (nx and i<k) else x+w+12
        y0,y1=y-14,y+82
        if i==k and u<1:
            pass
        crop=arr[y0:y1,x0:x1]
        lum=crop.mean(2); a=np.clip((245-lum)/(245-140),0,1)[...,None]
        pe=np.array(PE,np.float32); ink=np.array(INK,np.float32)
        out[y0:y1,x0:x1]=pe*(1-a)+ink*a
    im=Image.fromarray(out.astype(np.uint8)); d=ImageDraw.Draw(im)
    if k<len(words):
        x,y,w,p=words[min(k,len(words)-1)]
        d.rounded_rectangle([x,y+74,x+w*min(1,u*1.0+0.2),y+82],4,fill=(255,140,0))
    return im
# --- phone sprite
PW=600; SW=PW-36; SH=int(ok.height*SW/ok.width); PH=SH+36
mask=Image.new('L',(SW,SH),0); ImageDraw.Draw(mask).rounded_rectangle([0,0,SW,SH],56,fill=255)
body=Image.new('RGBA',(PW,PH),(0,0,0,0)); ImageDraw.Draw(body).rounded_rectangle([0,0,PW,PH],72,fill=(30,26,24,255))
sh=Image.new('L',(PW+200,PH+200),0); ImageDraw.Draw(sh).rounded_rectangle([100,120,PW+100,PH+120],72,fill=90)
sh=sh.filter(ImageFilter.GaussianBlur(36)); shadowRGBA=Image.new('RGBA',sh.size,(110,80,50,0)); shadowRGBA.putalpha(sh)
def phone_sprite(screen):
    sp=body.copy(); s=screen.resize((SW,SH),Image.BILINEAR)
    sp.paste(s,(18,18),mask); ImageDraw.Draw(sp).rounded_rectangle([PW/2-72,36,PW/2+72,70],17,fill=(30,26,24))
    return sp
# --- top video
vid=subprocess.Popen(['ffmpeg','-v','error','-i','/mnt/user-data/uploads/Video-Kurgu/03_Varliklar/_ust_5676.mp4','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
VH=1100
grad=Image.new('L',(W,VH),0); gd=ImageDraw.Draw(grad)
for y in range(VH):
    a=0
    if y<560: a=int(120*(1-y/560))
    gd.line([0,y,W,y],fill=a)
dark=Image.new('RGBA',(W,VH),(20,14,10,0)); dark.putalpha(grad)
fade=Image.new('L',(W,VH),255); fd=ImageDraw.Draw(fade)
for y in range(860,VH): fd.line([0,y,W,y],fill=int(255*(1-(y-860)/(VH-860))))
def shadow_text(im,t,y,f,alpha=1):
    lay=Image.new('RGBA',im.size,(0,0,0,0)); ld=ImageDraw.Draw(lay)
    ld.text((W/2,y+4),t,font=f,fill=(0,0,0,int(140*alpha)),anchor='mt')
    lay=lay.filter(ImageFilter.GaussianBlur(8)); ImageDraw.Draw(lay).text((W/2,y),t,font=f,fill=(255,255,255,int(255*alpha)),anchor='mt')
    im.alpha_composite(lay)
fH=font(92,800); fS=font(56,650)
lastv=None
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','tmp.mp4'],stdin=subprocess.PIPE)
N=int(DUR*FPS); nw=len(words)
endc=None
for fi in range(N):
    t=fi/FPS
    raw=vid.stdout.read(W*VH*3)
    if raw and len(raw)==W*VH*3: lastv=Image.frombytes('RGB',(W,VH),raw)
    im=Image.new('RGBA',(W,H),BG+(255,))
    v=lastv.convert('RGBA'); v.alpha_composite(dark); v.putalpha(fade); im.alpha_composite(v,(0,0))
    # phone screen
    if t<7.0:
        prog=clamp((t-2.0)/5.0)*nw; k=int(prog); scr=screen_read(min(k,nw-1),prog-k) if t>=2.0 else ok
    else:
        z=1+0.08*ease((t-7.3)/4.5); cw,ch=int(ks.width/z),int(ks.height/z)
        kz=ks.crop((0,0,cw,ch)).resize(ks.size,Image.BILINEAR)
        if t<7.35:
            a=clamp((t-7.0)/0.35); prog=nw; scr=Image.blend(screen_read(nw-1,1),kz,a)
        else: scr=kz
    sp=phone_sprite(scr)
    yph=1920+60-(1920+60-720)*ease((t-0.15)/1.0)
    sc=1+0.05*ease((t-10.0)/1.6)
    if sc!=1: sp=sp.resize((int(PW*sc),int(PH*sc)),Image.BILINEAR); shs=shadowRGBA.resize((int(shadowRGBA.width*sc),int(shadowRGBA.height*sc)))
    else: shs=shadowRGBA
    px=int((W-sp.width)/2); py=int(yph-(sp.height-PH)/2)
    im.alpha_composite(shs,(px-int(100*sc),py-int(100*sc))); im.alpha_composite(sp,(px,py))
    # day counter pill 7.3-10
    if 7.2<=t<12.2:
        a=clamp((t-7.2)/0.3)*(1-clamp((t-11.9)/0.3)); n=1+int(30*ease((t-7.4)/2.4))
        lay=Image.new('RGBA',(W,H),(0,0,0,0)); ld=ImageDraw.Draw(lay); f=font(52,800); tt=f"GÜN {n}/31"
        tw=ld.textlength(tt,font=f); cx,cy=px+sp.width-40,py+150
        ld.rounded_rectangle([cx-tw-44,cy-46,cx+10,cy+46],46,fill=OR+(int(255*a),)); ld.text((cx-tw/2-17,cy),tt,font=f,fill=(255,255,255,int(255*a)),anchor='mm')
        im.alpha_composite(lay)
    # captions on video
    def cap(lines,t0,t1):
        a=clamp((t-t0)/0.3)*(1-clamp((t-(t1-0.3))/0.3))
        if a<=0: return
        y=210
        for s,f in lines: shadow_text(im,s,y,f,a); y+=f.size+18
    cap([("Aralık boyunca",fS),("her gün 1 sayfa.",fH)],0.0,7.0)
    cap([("31 gün.",fH),("31 hikâye.",fH)],7.2,10.0)
    cap([("Günde sadece",fS),("10 dakika.",fH)],10.0,12.3)
    # end card
    if t>=12.0:
        if endc is None:
            endc=Image.new('RGBA',(W,H),BG+(255,)); d=ImageDraw.Draw(endc)
            d.text((W/2,760),"Bu sefer",font=font(100,800),fill=INK,anchor='mt')
            d.text((W/2,880),"erteleme.",font=font(150,800),fill=OR,anchor='mt')
            d.text((W/2,1110),"Daily English",font=font(64,700),fill=INK,anchor='mt')
            d.text((W/2,1200),"Link profilde",font=font(48,600),fill=GR,anchor='mt')
        e=endc.copy(); e.putalpha(int(255*clamp((t-12.0)/0.4))); im.alpha_composite(e)
    enc.stdin.write(im.convert('RGB').tobytes())
enc.stdin.close(); enc.wait()
