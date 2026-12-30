# anime göz dokuları -> png (512)
from PIL import Image, ImageDraw, ImageFilter
import sys, os
O=sys.argv[1]; S=1024; os.makedirs(O,exist_ok=True)
def bez(p,n=40):
    r=[]
    for i in range(n+1):
        t=i/n; q=list(p)
        while len(q)>1: q=[((1-t)*a[0]+t*b[0],(1-t)*a[1]+t*b[1]) for a,b in zip(q,q[1:])]
        r.append(q[0])
    return r
def save(im,n): im.resize((512,512),Image.LANCZOS).save(f'{O}/{n}.png')
hx=lambda h:tuple(int(h[i:i+2],16) for i in (1,3,5))
top=bez([(170,470),(250,170),(700,130),(880,400)]); bot=bez([(880,400),(860,820),(520,900),(300,800),(190,700),(170,470)])
shape=Image.new('L',(S,S),0); ImageDraw.Draw(shape).polygon(top+bot,fill=255); shape=shape.filter(ImageFilter.GaussianBlur(3))
w=Image.new('RGBA',(S,S),hx('#fdf9ff')+(255,)); sh=Image.new('L',(S,S),0); ImageDraw.Draw(sh).polygon(top+[(880,560),(170,600)],fill=150); sh=sh.filter(ImageFilter.GaussianBlur(26)); w.paste(Image.new('RGBA',(S,S),hx('#8d84c4')+(255,)),(0,0),sh); w.putalpha(shape); save(w,'ak')
def iris(n,dark,mid,light):
    im=Image.new('RGBA',(S,S),(0,0,0,0)); d=ImageDraw.Draw(im); cx,cy,a,b=520,520,235,330; d.ellipse((cx-a,cy-b,cx+a,cy+b),fill=hx(dark)+(255,))
    g=Image.new('RGBA',(S,S)); gd=ImageDraw.Draw(g)
    for y in range(S):
        t=max(0,min(1,(y-(cy-b))/(2*b))); c=[int(x+(z-x)*min(1,t*1.7)) for x,z in zip(hx(dark),hx(mid))] if t<.58 else [int(x+(z-x)*(t-.58)/.42) for x,z in zip(hx(mid),hx(light))]; gd.line((0,y,S,y),fill=tuple(c)+(255,))
    m=Image.new('L',(S,S),0); ImageDraw.Draw(m).ellipse((cx-a+34,cy-b+34,cx+a-34,cy+b-34),fill=255); im.paste(g,(0,0),m.filter(ImageFilter.GaussianBlur(4)))
    d=ImageDraw.Draw(im); d.ellipse((cx-85,cy-120,cx+85,cy+110),fill=hx('#0d0820')+(255,))
    L=Image.new('RGBA',(S,S),(0,0,0,0)); ImageDraw.Draw(L).arc((cx-a+80,cy-b+90,cx+a-80,cy+b-70),35,145,fill=(255,255,255,170),width=30); im=Image.alpha_composite(im,L.filter(ImageFilter.GaussianBlur(9)))
    d=ImageDraw.Draw(im); d.ellipse((cx-175,cy-235,cx-15,cy-55),fill=(255,255,255,255)); d.ellipse((cx+70,cy+95,cx+140,cy+170),fill=(255,255,255,235)); save(im,n)
iris('iris','#2a1206','#c4581a','#ffd56a'); iris('iris_guc','#5a2a00','#ffab1f','#fff3b0'); iris('iris_mor','#1b0d3d','#6a3fd8','#c9b0ff')
l=Image.new('RGBA',(S,S),(0,0,0,0)); d=ImageDraw.Draw(l); K=hx('#160d1c')+(255,)
d.polygon(bez([(130,520),(220,110),(700,60),(950,330)])+[(985,250),(960,420),(1010,400),(930,510)]+bez([(880,470),(700,215),(290,235),(180,520)]),fill=K)
d.line(bez([(300,150),(480,55),(700,50),(840,130)]),fill=K[:3]+(150,),width=14); d.line(bez([(330,850),(560,930),(760,870),(860,700)]),fill=K[:3]+(230,),width=20); save(l,'kirpik')
