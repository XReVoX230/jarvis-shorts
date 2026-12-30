import sys,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
F='/usr/share/fonts/truetype/google-fonts/ofl/'; import glob
src,out,kind=sys.argv[1:4]; im=Image.open(src).convert('RGB').resize((2560,1440),Image.LANCZOS)
im=ImageEnhance.Color(im).enhance(1.35 if kind=='sw' else 1.05); im=ImageEnhance.Contrast(im).enhance(1.08); im=im.convert('RGBA')
if kind=='sw':
    g=np.array(im).astype(np.float32); k=np.clip((np.arange(1440)-985)/455,0,1)[:,None,None]; g[...,:3]=g[...,:3]*(1-.72*k)+np.array([26,22,64])*.72*k; im=Image.fromarray(g.astype(np.uint8),'RGBA')
f=lambda n,s: ImageFont.truetype(glob.glob(F+n+'/*.ttf')[0],s)
def word(t,size,cx,cy,fill,edge,wob,sp=4,ew=16,depth=10):
    global im; ft=f('archivoblack',size); W=[ft.getlength(c) for c in t]; tot=sum(W)+sp*(len(t)-1); x=cx-tot/2; L=[]
    for i,c in enumerate(t):
        if c!=' ':
            g=Image.new('L',(size*2,size*2)); ImageDraw.Draw(g).text((size,size),c,255,font=ft,anchor='mm'); u=wob*[1,-1,.6,-.7,.9,-1,.5,-.8,1,-.6,.8][i%11]; g=g.rotate(u,Image.BICUBIC); L.append((g,int(x+W[i]/2-size),int(cy-size-abs(wob)*1.2*((i%2)*2-1))))
        x+=W[i]+sp
    m=Image.new('L',im.size)
    for g,a,b in L: m.paste(255,(a,b),g)
    big=m.filter(ImageFilter.MaxFilter(3))
    for _ in range(ew//3): big=big.filter(ImageFilter.MaxFilter(7))
    big=big.filter(ImageFilter.GaussianBlur(1.2)); s=Image.new('L',im.size)
    for k in range(depth): s.paste(255,(0,k),big)
    sh=Image.new('RGBA',im.size,(10,4,30,0)); q=s.filter(ImageFilter.GaussianBlur(14)); sh.putalpha(q.point(lambda v:int(v*.55))); im=Image.alpha_composite(im,sh)
    e=Image.new('RGBA',im.size,edge+(255,)); e.putalpha(s); im=Image.alpha_composite(im,e)
    a=np.zeros((im.size[1],im.size[0],4),np.uint8); y=np.clip((np.arange(im.size[1])-(cy-size*.4))/(size*.8),0,1)[:,None]; c0,c1=map(np.array,fill); a[...,:3]=(c0*(1-y)+c1*y)[:,None,:]; a[...,3]=np.array(m); im=Image.alpha_composite(im,Image.fromarray(a))
if kind=='sw':
    word('STRANGEWICK',102,1280,680,((255,244,200),(255,190,70)),(44,18,74),4)
    word('ONE TOWN. STRANGE RULES.',42,1280,816,((255,255,255),(255,236,214)),(44,18,74),0,2,9,4)
else:
    word('ODD',168,1290,640,((255,255,255),(196,240,255)),(34,14,92),3,6); word('POWERS',150,1290,800,((255,255,255),(150,226,255)),(34,14,92),3,5)
im=im.convert('RGB'); im.save(out,quality=94); c=Image.new('RGB',(1546,1000)); c.paste(im.crop((507,508,2053,931)),(0,0)); c.paste(im.resize((1000,562)),(273,430)); c.save('/tmp/on_'+kind+'.png')
