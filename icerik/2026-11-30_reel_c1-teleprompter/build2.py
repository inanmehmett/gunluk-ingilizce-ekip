from PIL import Image, ImageDraw, ImageFont, ImageFilter
import json
F='/home/claude/reklam/ad/assets/Literata.ttf'
def font(sz,w):
    f=ImageFont.truetype(F,sz); f.set_variation_by_axes([w if a['name']==b'Weight' else (14 if a['name']==b'Optical size' else a['default']) for a in f.get_variation_axes()]); return f
W,H=1080,1920; GOLD=(247,201,96)
txt=open('build.py').read().split('txt="')[1].split('"\n')[0]
fp=font(54,430); LH=88
lines=[];cur=''
for w in txt.split():
    t=(cur+' '+w).strip()
    if fp.getlength(t)<=900: cur=t
    else: lines.append(cur);cur=w
lines.append(cur)
SH=LH*len(lines)+40
# soluk beyaz şerit
s=Image.new('RGBA',(W,SH),(0,0,0,0)); d=ImageDraw.Draw(s)
for i,l in enumerate(lines): d.text((90,i*LH+64),l,font=fp,fill=(255,250,240,120),anchor='ls')
s.save('strip_dim.png')
# her satır için altın parlak şerit (aynı boyut, sadece o satır)
for i,l in enumerate(lines):
    g=Image.new('RGBA',(W,SH),(0,0,0,0)); gd=ImageDraw.Draw(g)
    gd.text((90,i*LH+64),l,font=fp,fill=GOLD+(255,),anchor='ls')
    glow=g.filter(ImageFilter.GaussianBlur(16)); glow2=g.filter(ImageFilter.GaussianBlur(5))
    out=Image.new('RGBA',(W,SH),(0,0,0,0))
    for _ in range(3): out=Image.alpha_composite(out,glow)
    out=Image.alpha_composite(out,glow2)
    core=Image.new('RGBA',(W,SH),(0,0,0,0)); ImageDraw.Draw(core).text((90,i*LH+64),l,font=fp,fill=GOLD+(255,),anchor='ls')
    out=Image.alpha_composite(out,core)
    # sadece satır bandını kırp, ffmpeg'e küçük görsel ver
    y0=max(0,i*LH); out.crop((0,y0,W,y0+LH+40)).save(f'gl_{i:02d}.png')
def card(parts,fn):
    """parts: list of (text, size, weight, gold)"""
    c=Image.new('RGBA',(W,H),(0,0,0,0))
    y=860
    for t,sz,wt,gold in parts:
        f=font(sz,wt); lay=Image.new('RGBA',(W,H),(0,0,0,0)); ld=ImageDraw.Draw(lay)
        col=GOLD+(255,) if gold else (255,250,240,255)
        ld.text((W/2,y),t,font=f,fill=col,anchor='mm')
        if gold:
            gl=lay.filter(ImageFilter.GaussianBlur(18)); c=Image.alpha_composite(c,gl); c=Image.alpha_composite(c,gl)
            core=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(core).text((W/2,y),t,font=f,fill=GOLD+(255,),anchor='mm'); lay=core
        else:
            sh=lay.filter(ImageFilter.GaussianBlur(10)); c=Image.alpha_composite(c,Image.eval(sh,lambda v:v) )
        c=Image.alpha_composite(c,lay); y+=sz+40
    c.save(fn)
card([('If you understand this,',66,450,False),('your English',66,450,False),('may be C1.',96,720,True)],'hook2.png')
card([('Anladıysan',66,450,False),('yorumlara yaz.',84,720,True)],'son2.png')
json.dump(lines,open('lines.json','w'))
print(len(lines))
