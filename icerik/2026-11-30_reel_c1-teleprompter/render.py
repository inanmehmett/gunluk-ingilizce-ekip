import json, numpy as np, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F='/home/claude/reklam/ad/assets/Literata.ttf'
def font(sz,w):
    f=ImageFont.truetype(F,sz); f.set_variation_by_axes([w if a['name']==b'Weight' else (14 if a['name']==b'Optical size' else a['default']) for a in f.get_variation_axes()]); return f
W,H=1080,1920; GOLD=(247,201,96); CREAM=(255,250,240)
FPS=30; OFF=4.6; HOOKD=0.3
words=json.load(open('words_ref.json')); hook=json.load(open('hookwords.json'))
# hook anchor fix
hs=np.array([hook[0]['s'],hook[3]['e'],hook[4]['s'],hook[-1]['e']]); ht=np.array([0.0,1.39,1.92,3.886])
for x in hook: x['s']=float(np.interp(x['s'],hs,ht)); x['e']=float(np.interp(x['e'],hs,ht))
lines=json.load(open('lines.json'))
END=OFF+words[-1]['e']+1.2; TOT=END+3.0
fp=font(54,430); LH=88; X0=90
# word layout in strip coords
lay=[];wi=0
for li,l in enumerate(lines):
    x=X0
    for tok in l.split():
        assert tok==words[wi]['w'],(tok,words[wi]['w'])
        lay.append((li,x,tok)); x+=fp.getlength(tok+' '); wi+=1
SH=LH*len(lines)+80
def sprite(text,f,color,glow):
    pad=50; w=int(f.getlength(text))+2*pad; h=f.size*2+2*pad
    im=Image.new('RGBA',(w,h),(0,0,0,0)); ImageDraw.Draw(im).text((pad,pad+f.size),text,font=f,fill=color+(255,),anchor='ls')
    if glow:
        g1=im.filter(ImageFilter.GaussianBlur(16)); g2=im.filter(ImageFilter.GaussianBlur(6)); o=Image.new('RGBA',im.size,(0,0,0,0))
        for _ in range(3): o=Image.alpha_composite(o,g1)
        o=Image.alpha_composite(o,g2); im=Image.alpha_composite(o,im)
    return im,pad,pad+f.size
dim=Image.new('RGBA',(W,SH),(0,0,0,0)); d=ImageDraw.Draw(dim)
for li,l in enumerate(lines): d.text((X0,li*LH+64),l,font=fp,fill=CREAM+(105,),anchor='ls')
lit=dim.copy()
spr=[sprite(tok,fp,CREAM,False) for li,x,tok in lay]
gsp=[sprite(tok,fp,GOLD,True) for li,x,tok in lay]
# scroll: line i centered at mid time of its words
lw={}
for i,(li,x,tok) in enumerate(lay): lw.setdefault(li,[]).append(i)
pts=[((words[v[0]]['s']+words[v[-1]]['e'])/2+OFF, 960-(li*LH+46)) for li,v in sorted(lw.items())]
PT=np.array([p[0] for p in pts]); PY=np.array([p[1] for p in pts])
def sy(t): return float(np.interp(t,PT,PY))
# hook layout
hl=[('If you understand this,',font(66,450),860),('your English',font(66,450),966),('may be C1.',font(96,720),1100)]
htoks=[]
for text,f,y in hl:
    x=W/2-f.getlength(text)/2
    for tok in text.split():
        htoks.append((x,y,f,tok)); x+=f.getlength(tok+' ')
hmap=[h['w'] for h in hook]  # If you understand this... your English may be C1.
assert len(htoks)==len(hook),(len(htoks),len(hook))
hdim=[sprite(tok,f,CREAM,False) for x,y,f,tok in htoks]
hgold=[sprite(tok,f,GOLD,True) for x,y,f,tok in htoks]
def paste(canvas,sp,x,y,alpha=1.0):
    im,px,py=sp
    if alpha<1: a=np.array(im); a[...,3]=(a[...,3]*alpha).astype(np.uint8); im=Image.fromarray(a)
    canvas.alpha_composite(im,(int(x-px),int(y-py)))
done=0; NF=int(TOT*FPS)
out=sys.stdout.buffer
for fi in range(NF):
    t=fi/FPS; c=Image.new('RGBA',(W,H),(0,0,0,0))
    if t<OFF:
        ht_=t-HOOKD; fade=min(1,t/0.4)*min(1,max(0,(OFF-t)/0.4))
        for k,(x,y,f,tok) in enumerate(htoks):
            gold= k>=len(htoks)-3
            if ht_>=hook[k]['s']:
                a=min(1,(ht_-hook[k]['s'])/0.12)*fade
                paste(c,(hgold if gold else hdim)[k],x,y,a)
            else:
                paste(c,hdim[k],x,y,0.30*fade)
    elif t<END:
        tt=t-OFF; fade=min(1,(t-OFF)/0.5)*min(1,max(0,(END-t)/0.4))
        while done<len(words) and words[done]['e']<=tt:
            li,x,tok=lay[done]; im,px,py=spr[done]; lit.alpha_composite(im,(int(x-px),int(li*LH+64-py))); done+=1
        Y=sy(t); y0=int(-Y) if Y<0 else 0
        crop=lit.crop((0,max(0,-int(Y)),W,max(0,-int(Y))+H))
        layer=Image.new('RGBA',(W,H),(0,0,0,0)); layer.alpha_composite(crop,(0,max(0,int(Y))))
        # current word gold
        for i in range(max(0,done-2),min(len(words),done+2)):
            s,e=words[i]['s'],words[i]['e']
            if s-0.03<=tt<e+0.12:
                li,x,tok=lay[i]; a=min(1,(tt-s+0.03)/0.08)*min(1,(e+0.12-tt)/0.12)
                paste(layer,gsp[i],x,Y+li*LH+64,max(0,a))
        if fade<1:
            a=np.array(layer); a[...,3]=(a[...,3]*fade).astype(np.uint8); layer=Image.fromarray(a)
        c=layer
    out.write(c.tobytes())
print(TOT,END,file=sys.stderr)
json.dump({'TOT':TOT,'END':END},open('tl.json','w'))
