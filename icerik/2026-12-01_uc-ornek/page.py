from PIL import Image, ImageDraw, ImageFont, ImageFilter
import random, numpy as np
F='/home/claude/reklam/ad/assets/Literata.ttf'
def font(sz,w,it=False):
    f=ImageFont.truetype(F,sz); f.set_variation_by_axes([w if a['name']==b'Weight' else (14 if a['name']==b'Optical size' else a['default']) for a in f.get_variation_axes()]); return f
W,H=1080,1920
# background: dark warm table
bg=Image.new('RGB',(W,H),(46,36,30)); a=np.array(bg).astype(float)
noise=np.random.normal(0,6,(H,W,1)); a=np.clip(a+noise,0,255); bg=Image.fromarray(a.astype('uint8'))
# page
PW,PH=900,1420; px,py=(W-PW)//2,250
page=Image.new('RGB',(PW,PH),(244,236,218)); pa=np.array(page).astype(float)
pa+=np.random.normal(0,3,(PH,PW,1)); 
yy,xx=np.mgrid[0:PH,0:PW]; vign=1-0.10*((xx/PW-0.5)**2*4+ (yy/PH-0.5)**2*2); pa*=vign[...,None]
page=Image.fromarray(np.clip(pa,0,255).astype('uint8'))
d=ImageDraw.Draw(page)
title='Keep Reading'
ft=font(58,600); d.text((PW/2,110),title,font=ft,fill=(40,32,26),anchor='mm')
d.line((PW/2-40,165,PW/2+40,165),fill=(120,100,80),width=2)
txt=open('metin.txt').read().strip()
hl=set(open('hl.txt').read().split('|'))
fb=font(42,420); LH=68; X0,X1=70,PW-70
words=txt.split(); lines=[];cur=[]
for w in words:
    t=' '.join(cur+[w])
    if fb.getlength(t)<=X1-X0: cur.append(w)
    else: lines.append(cur);cur=[w]
lines.append(cur)
y=270
# highlight phrases: mark word indices
flat=[w for l in lines for w in l]
mark=[False]*len(flat)
clean=lambda w: ''.join(c for c in w.lower() if c.isalpha() or c=="'")
for ph in hl:
    p=ph.lower().split(); n=len(p)
    for i in range(len(flat)-n+1):
        if [clean(x) for x in flat[i:i+n]]==p:
            for j in range(i,i+n): mark[j]=True
k=0
for li,l in enumerate(lines):
    # justify except last
    widths=[fb.getlength(w) for w in l]; space=fb.getlength(' ')
    if li<len(lines)-1 and len(l)>1: space=(X1-X0-sum(widths))/(len(l)-1)
    x=X0
    for w,wd in zip(l,widths):
        if mark[k]:
            d.rectangle((x-3,y-36,x+wd+3,y+8),fill=(246,222,110))
            # extend across space if next also marked
            if k+1<len(flat) and mark[k+1] and w is not l[-1]: d.rectangle((x+wd,y-36,x+wd+space,y+8),fill=(246,222,110))
        d.text((x,y),w,font=fb,fill=(38,30,24),anchor='ls'); x+=wd+space; k+=1
    y+=LH
d.text((PW/2,PH-70),'— 31 —',font=font(28,400),fill=(110,95,80),anchor='mm')
# shadow
sh=Image.new('RGBA',(W,H),(0,0,0,0)); sd=ImageDraw.Draw(sh); sd.rectangle((px+10,py+18,px+PW+10,py+PH+18),fill=(0,0,0,150)); sh=sh.filter(ImageFilter.GaussianBlur(18))
bg=bg.convert('RGBA'); bg.alpha_composite(sh); bg.paste(page,(px,py))
bg.convert('RGB').save('sayfa.png'); print(len(lines),'satır', y)
