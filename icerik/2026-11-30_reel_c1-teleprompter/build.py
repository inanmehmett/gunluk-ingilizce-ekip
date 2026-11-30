from PIL import Image, ImageDraw, ImageFont
F='/home/claude/reklam/ad/assets/Literata.ttf'
def font(sz,w):
    f=ImageFont.truetype(F,sz); f.set_variation_by_axes([w if a['name']==b'Weight' else (14 if a['name']==b'Optical size' else a['default']) for a in f.get_variation_axes()]); return f
W,H=1080,1920
txt="In the 1880s, the German psychologist Hermann Ebbinghaus did something few had dared to attempt: he turned himself into a test subject in order to measure forgetting. Day after day, he memorised lists of meaningless syllables and recorded how much he could still recall. The results were unsettling. Much of what he had learned faded within hours unless he returned to it. Only later did he notice something remarkable: every time he reviewed a list, it took him longer to forget it. Today we call this the spacing effect. Forgetting, it turns out, is not the enemy of learning. It is a signal to review."
fp=font(54,430); LH=88; MAXW=900
lines=[];cur=''
for w in txt.split():
    t=(cur+' '+w).strip()
    if fp.getlength(t)<=MAXW: cur=t
    else: lines.append(cur); cur=w
lines.append(cur)
strip=Image.new('RGBA',(W,LH*len(lines)+40),(0,0,0,0)); d=ImageDraw.Draw(strip)
for i,l in enumerate(lines): d.text((90,i*LH+64),l,font=fp,fill=(255,250,240,255),anchor='ls')
strip.save('strip.png'); print(len(lines),'satir', strip.size)
# odak maskesi: üst ve alt koyu, orta bant açık
m=Image.new('RGBA',(W,H)); md=m.load()
C=960; band=150
for y in range(H):
    dist=max(0,abs(y-C)-band); a=int(min(1,dist/520)**1.3*215)
    for x in range(W): md[x,y]=(14,12,10,a)
m.save('mask.png')
# başlık kartı
def card(l1,l2,fn):
    c=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(c)
    f1,f2=font(54,450),font(54,700)
    d.rectangle((110,830,970,1090),fill=(255,255,255,255))
    for i,(l,f) in enumerate([(l1,f1),(l2,f2)]):
        d.text((W/2,920+i*92),l,font=f,fill=(30,26,22,255),anchor='mm')
    c.save(fn)
card('If you understand this,','your English may be C1.','hook.png')
card('Anladıysan','yorumlara yaz.','son.png')
open('n','w').write(str(len(lines)))
