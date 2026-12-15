import math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F='/usr/share/fonts/truetype/google-fonts/ofl/'
ANTON=F+'anton/Anton-Regular.ttf'
ARCH=F+'archivoblack/ArchivoBlack-Regular.ttf'
OUT='/home/claude/brand/'
S=2  # supersample

def font(p,size): return ImageFont.truetype(p,size)

def radial_bg(w,h,c_in,c_out):
    small=Image.new('RGB',(w//8,h//8))
    px=small.load(); cx,cy=small.width/2,small.height/2; R=math.hypot(cx,cy)
    for y in range(small.height):
        for x in range(small.width):
            t=min(1,math.hypot(x-cx,y-cy)/R)
            px[x,y]=tuple(int(c_in[i]*(1-t)+c_out[i]*t) for i in range(3))
    return small.resize((w,h),Image.BICUBIC)

def glow(img,layer,radius,strength=1):
    g=layer.filter(ImageFilter.GaussianBlur(radius))
    for _ in range(strength): img.alpha_composite(g)
    img.alpha_composite(layer)

def text_center(d,xy,txt,f,fill,anchor='mm',**kw): d.text(xy,txt,font=f,fill=fill,anchor=anchor,**kw)

# ---------- icons (drawn on transparent RGBA, size n) ----------
def icon_lorebyte(n,col):
    L=Image.new('RGBA',(n,n),(0,0,0,0)); d=ImageDraw.Draw(L)
    # pixel-art keyhole inside a pixel frame
    grid=[
"..XXXXXXXX..",
".X........X.",
"X...XXXX...X",
"X..XXXXXX..X",
"X..XXXXXX..X",
"X...XXXX...X",
"X....XX....X",
"X...XXXX...X",
"X...XXXX...X",
"X...XXXX...X",
".X........X.",
"..XXXXXXXX..",]
    c=n/len(grid); 
    for y,row in enumerate(grid):
        for x,ch in enumerate(row):
            if ch=='X': d.rectangle([x*c+c*.06,y*c+c*.06,(x+1)*c-c*.06,(y+1)*c-c*.06],fill=col)
    return L

def icon_football(n,col_line,col_ball=(245,245,245)):
    L=Image.new('RGBA',(n,n),(0,0,0,0)); d=ImageDraw.Draw(L)
    r=n*0.5-2; c=n/2
    d.ellipse([c-r,c-r,c+r,c+r],fill=col_ball+(255,))
    def pent(cx,cy,rr,rot):
        return [(cx+rr*math.cos(rot+i*2*math.pi/5),cy+rr*math.sin(rot+i*2*math.pi/5)) for i in range(5)]
    p=pent(c,c,r*0.33,-math.pi/2); d.polygon(p,fill=col_line)
    for i in range(5):
        a=-math.pi/2+i*2*math.pi/5
        vx,vy=p[i]; ox,oy=c+r*0.78*math.cos(a),c+r*0.78*math.sin(a)
        d.line([vx,vy,ox,oy],fill=col_line,width=int(n*0.03))
        pp=pent(c+r*1.02*math.cos(a),c+r*1.02*math.sin(a),r*0.3,a+math.pi/5*0+math.pi/2)
        d.polygon(pp,fill=col_line)
    # mask to circle
    m=Image.new('L',(n,n),0); ImageDraw.Draw(m).ellipse([c-r,c-r,c+r,c+r],fill=255)
    out=Image.new('RGBA',(n,n),(0,0,0,0)); out.paste(L,(0,0),m)
    ImageDraw.Draw(out).ellipse([c-r,c-r,c+r,c+r],outline=col_line,width=int(n*0.03))
    return out

def icon_basketball(n,col_ball=(255,120,20),col_line=(25,15,10)):
    L=Image.new('RGBA',(n,n),(0,0,0,0)); d=ImageDraw.Draw(L)
    r=n*0.5-2; c=n/2; w=int(n*0.035)
    d.ellipse([c-r,c-r,c+r,c+r],fill=col_ball+(255,),outline=col_line,width=w)
    d.line([c,c-r,c,c+r],fill=col_line,width=w)
    d.line([c-r,c,c+r,c],fill=col_line,width=w)
    R=r*0.95; off=r*1.3
    m=Image.new('L',(n,n),0); ImageDraw.Draw(m).ellipse([c-r,c-r,c+r,c+r],fill=255)
    A=Image.new('RGBA',(n,n),(0,0,0,0)); a=ImageDraw.Draw(A)
    a.ellipse([c-off-R,c-R,c-off+R,c+R],outline=col_line,width=w)
    a.ellipse([c+off-R,c-R,c+off+R,c+R],outline=col_line,width=w)
    L.paste(A,(0,0),Image.composite(A.getchannel('A'),Image.new('L',(n,n),0),m))
    return L

def icon_three(n,col):
    L=Image.new('RGBA',(n,n),(0,0,0,0)); d=ImageDraw.Draw(L)
    c=n/2; r=n*0.46; w=int(n*0.06)
    d.arc([c-r,c-r,c+r,c+r],-60,240,fill=col,width=w)   # stopwatch ring with gap
    d.rounded_rectangle([c-n*0.09,c-r-n*0.13,c+n*0.09,c-r-n*0.04],radius=n*0.02,fill=col)  # crown
    text_center(d,(c,c+n*0.02),'3',font(ANTON,int(n*0.62)),(255,255,255))
    return L

BR={
 'lorebyte':dict(name='LOREBYTE',tag='GAME SECRETS YOU MISSED',acc=(170,110,255),bg1=(48,20,90),bg2=(8,4,18),icon=lambda n:icon_lorebyte(n,(190,140,255,255))),
 'goallore':dict(name='GOAL LORE',tag='CRAZY TRUE FOOTBALL STORIES',acc=(40,230,120),bg1=(10,80,40),bg2=(3,15,8),icon=lambda n:icon_football(n,(10,20,14))),
 'hooplore':dict(name='HOOP LORE',tag='UNREAL BASKETBALL STORIES',acc=(255,140,40),bg1=(95,40,10),bg2=(15,6,2),icon=lambda n:icon_basketball(n)),
 '3secondfan':dict(name='3 SECOND FAN',tag='ONLY REAL FANS GET IT',acc=(40,180,255),bg1=(10,50,100),bg2=(3,8,20),icon=lambda n:icon_three(n,(60,190,255,255))),
}

def pattern(img,acc,kind,seed=1):
    # subtle background texture
    rnd=random.Random(seed); d=ImageDraw.Draw(img)
    w,h=img.size
    if kind in('goallore',):
        for i in range(0,w,int(w/10)):
            d.rectangle([i,0,i+int(w/20),h],fill=acc+(10,))
    elif kind=='hooplore':
        for i in range(-h,w,int(h/6)):
            d.line([i,h,i+h,0],fill=acc+(14,),width=max(2,w//400))
    elif kind=='lorebyte':
        c=max(8,w//60)
        for _ in range(int(w*h/(c*c)/18)):
            x=rnd.randrange(0,w//c)*c; y=rnd.randrange(0,h//c)*c
            d.rectangle([x,y,x+c-2,y+c-2],fill=acc+(rnd.randint(8,30),))
    else:
        for _ in range(60):
            x=rnd.randrange(w); y=rnd.randrange(h); s=rnd.randint(w//60,w//25)
            d.text((x,y),'?',font=font(ANTON,s),fill=acc+(rnd.randint(10,28),),anchor='mm')

def avatar(key,b):
    n=800*S
    img=radial_bg(n,n,b['bg1'],b['bg2']).convert('RGBA')
    tex=Image.new('RGBA',(n,n),(0,0,0,0)); pattern(tex,b['acc'],key); img.alpha_composite(tex)
    ring=Image.new('RGBA',(n,n),(0,0,0,0)); ImageDraw.Draw(ring).ellipse([n*0.12,n*0.12,n*0.88,n*0.88],outline=b['acc']+(255,),width=int(n*0.018))
    glow(img,ring,n*0.02,2)
    ic=b['icon'](int(n*0.5)); lay=Image.new('RGBA',(n,n),(0,0,0,0)); lay.paste(ic,(int(n*0.25),int(n*0.25)),ic)
    sh=Image.new('RGBA',(n,n),(0,0,0,0)); sh.paste(Image.new('RGBA',ic.size,b['acc']+(160,)),(int(n*0.25),int(n*0.25)),ic)
    glow(img,lay,n*0.03,1) if key in('lorebyte','3secondfan') else img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(n*0.03))) or img.alpha_composite(lay)
    if key not in('lorebyte','3secondfan'): img.alpha_composite(lay)
    img=img.convert('RGB').resize((800,800),Image.LANCZOS)
    img.save(OUT+f'{key}_profil.png')

def banner(key,b):
    W,H=2560*S//2,1440*S//2   # draw at 2560x1440 (S/2=1)
    W,H=2560,1440
    img=radial_bg(W,H,b['bg1'],b['bg2']).convert('RGBA')
    tex=Image.new('RGBA',(W,H),(0,0,0,0)); pattern(tex,b['acc'],key,seed=7); img.alpha_composite(tex)
    # safe area 1546x423 centered
    sx0=(W-1546)//2; sy0=(H-423)//2
    ic=b['icon'](360); lay=Image.new('RGBA',(W,H),(0,0,0,0))
    nm=font(ANTON,230); tg=font(ARCH,50)
    d=ImageDraw.Draw(lay)
    tw=d.textlength(b['name'],font=nm); total=360+60+max(tw,d.textlength(b['tag'],font=tg))
    x0=int((W-total)/2); cy=H//2
    lay.paste(ic,(x0,cy-180),ic)
    tx=x0+420
    d.text((tx,cy-30),b['name'],font=nm,fill=(255,255,255),anchor='ls')
    d.text((tx+4,cy+80),b['tag'],font=tg,fill=b['acc']+(255,),anchor='ls')
    d.rectangle([tx+4,cy+5,tx+4+int(tw*0.35),cy+15],fill=b['acc']+(255,))
    g=Image.new('RGBA',(W,H),(0,0,0,0)); g.paste(Image.new('RGBA',(W,H),b['acc']+(120,)),(0,0),lay)
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(28)))
    img.alpha_composite(lay)
    img.convert('RGB').save(OUT+f'{key}_banner.jpg',quality=88)

for k,b in BR.items(): avatar(k,b); banner(k,b)
