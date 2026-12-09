from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1080,1920
BG=(250,243,234); INK=(40,32,28); OR=(236,124,44); GR=(140,128,118); DOT=(225,214,200); PE=(249,215,174); CARD=(255,251,245)
import os
F=os.environ.get('LITERATA','/home/claude/fonts/dl/Literata.ttf')
OKUMA=os.environ.get('OKUMA','/home/claude/reklam/ad/assets/okuma.png')  # Mac: 02_Projeler/_reklam/parcalar/okuma.png
def font(sz,w=600,o=24):
    f=ImageFont.truetype(F,sz); f.set_variation_by_axes([o,w]); return f
def canvas(idx=None,n=3):
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im)
    if idx is not None:
        xs=[W//2-((n-1)*60)//2-20+i*60 for i in range(n)]
        for i,x in enumerate(xs): d.rounded_rectangle([x,150,x+40,158],4,fill=OR if i==idx else DOT)
    return im,d
def c(d,t,y,f,col,anchor='mt'):
    d.text((W/2,y),t,font=f,fill=col,anchor=anchor)
def runs(d,parts,y,f):
    tw=sum(d.textlength(t,font=f) for t,_ in parts); x=(W-tw)/2
    for t,col in parts: d.text((x,y),t,font=f,fill=col); x+=d.textlength(t,font=f)
def shadow(im,box,r,blur=30,off=18,alpha=60):
    sh=Image.new('L',im.size,0); ImageDraw.Draw(sh).rounded_rectangle([box[0],box[1]+off,box[2],box[3]+off],r,fill=alpha)
    sh=sh.filter(ImageFilter.GaussianBlur(blur)); dark=Image.new('RGB',im.size,(120,90,60))
    im.paste(dark,(0,0),sh)
def phone(im,screen,x,y,w):
    """paste screen (PIL) into phone frame at x,y with width w"""
    s=screen.copy()
    # hide status bar recording clock
    sd=ImageDraw.Draw(s); sd.rectangle([0,0,s.width,int(s.height*0.045)],fill=(252,246,238))
    sw=w-36; sh_=int(s.height*sw/s.width); s=s.resize((sw,sh_),Image.LANCZOS)
    h=sh_+36; box=[x,y,x+w,y+h]; shadow(im,box,70)
    d=ImageDraw.Draw(im); d.rounded_rectangle(box,70,fill=(30,26,24))
    m=Image.new('L',(sw,sh_),0); ImageDraw.Draw(m).rounded_rectangle([0,0,sw,sh_],54,fill=255)
    im.paste(s,(x+18,y+18),m)
    d.rounded_rectangle([x+w/2-70,y+34,x+w/2+70,y+66],16,fill=(30,26,24))
    return box
