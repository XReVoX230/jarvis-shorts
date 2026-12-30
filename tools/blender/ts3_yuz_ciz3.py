# yüz gölgesi haritası + ağız ifadeleri + kapalı göz (PIL)
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import sys, os
O=sys.argv[1]; os.makedirs(O,exist_ok=True); hx=lambda h:tuple(int(h[i:i+2],16) for i in (1,3,5))
def bez(p,n=50):
    r=[]
    for i in range(n+1):
        t=i/n; q=list(p)
        while len(q)>1: q=[((1-t)*a[0]+t*b[0],(1-t)*a[1]+t*b[1]) for a,b in zip(q,q[1:])]
        r.append(q[0])
    return r
# --- yüz haritası: x -.34..34, z 0..55 ; 2048x1656
W=2048; H=int(W*.55/.68); X=lambda x:(x+.34)/.68*W; Z=lambda z:(1-z/.55)*H; PT=lambda L:[(X(a),Z(b)) for a,b in L]
def yuz(name,skin,sh,blush):
    im=Image.new('RGB',(W,H),hx(skin))
    def lay(col,poly,op,bl,draw=None):
        m=Image.new('L',(W,H),0); d=ImageDraw.Draw(m)
        (draw(d) if draw else d.polygon(PT(poly),fill=int(255*op))); m=m.filter(ImageFilter.GaussianBlur(bl)); im.paste(Image.new('RGB',(W,H),hx(col)),(0,0),m)
    # kâkül gölgesi: yumuşak + tırtıklı keskin
    lay(sh,[(-.34,.55),(.34,.55),(.34,.36),(-.34,.36)],.5,70)
    zig=[(-.34,.55),(-.34,.24),(-.27,.31),(-.235,.27),(-.2,.345),(-.15,.30),(-.115,.36),(-.06,.285),(-.03,.35),(.02,.27),(.05,.35),(.1,.30),(.14,.355),(.19,.29),(.23,.34),(.275,.26),(.34,.24),(.34,.55)]
    lay(sh,zig,.42,9)
    # elmacık altı ve çene yanı
    for s in (-1,1):
        lay(sh,[(s*.34,.26),(s*.25,.2),(s*.18,.1),(s*.12,.0),(s*.34,.0)],.5,30); lay(blush,None,0,38,lambda d,s=s:d.ellipse([*PT([(s*.165-.05,.165)])[0],*PT([(s*.165+.05,.125)])[0]],fill=105))
        # göz çukuru
        lay(sh,[(s*.05,.285),(s*.085,.30),(s*.075,.22),(s*.045,.2)],.26,20)
    # burun: tek yanlı keskin gölge + sırt ışığı + uç altı
    lay(sh,[(.006,.24),(.012,.2),(.03,.158),(.018,.146),(-.004,.148),(.004,.18)],.5,7); lay('#a8574c',[(-.016,.150),(.0,.143),(.018,.148),(.0,.1465)],.75,3); lay('#fffaf3',[(-.012,.245),(-.004,.245),(-.003,.17),(-.012,.165)],.6,8)
    # dudak altı, çene ışığı
    lay(sh,[(-.03,.072),(.03,.072),(.018,.060),(-.018,.060)],.42,9); lay('#fff4ea',[(-.05,.045),(.05,.045),(.03,.02),(-.03,.02)],.35,20); lay('#fff4ea',[(-.12,.2),(-.06,.19),(-.08,.15),(-.14,.165)],.25,26)
    im.save(f'{O}/{name}.png')
yuz('yuz_acik','#ffdcc6','#b86f73','#f28a86'); yuz('yuz_esmer','#b9805a','#6a3440','#b8574e')
# --- ağızlar 1024
S=1024; K=hx('#4a1a24')+(255,); IC=hx('#5a1220')+(255,); DL=hx('#e0626e')+(255,); DS=(255,255,255,255)
def yeni(): im=Image.new('RGBA',(S,S),hx('#4a1a24')+(0,)); return im,ImageDraw.Draw(im)
def cizgi(d,p,a,b,c=K):   # ucu ince ortası kalın çizgi
    import math; P=bez(p,80)
    for i,q in enumerate(P): t=i/80; r=(a+(b-a)*math.sin(math.pi*t)**.7)/2; d.ellipse((q[0]-r,q[1]-r,q[0]+r,q[1]+r),fill=c)
def acik(d,im,ust,alt,dis=None,dil=None):
    m=Image.new('L',(S,S),0); ImageDraw.Draw(m).polygon(ust+alt,fill=255); ic=Image.new('RGBA',(S,S),IC); q=ImageDraw.Draw(ic); dil and q.ellipse(dil,fill=DL); dis and q.polygon(dis,fill=DS); im.paste(ic,(0,0),m)
    d=ImageDraw.Draw(im); L=ust+alt; [d.line((a,b),fill=K,width=20) for a,b in zip(L,L[1:]+L[:1])]; [d.ellipse((a[0]-10,a[1]-10,a[0]+10,a[1]+10),fill=K) for a in L]
def kay(im,n): im.save(f'{O}/agiz_{n}.png')
im,d=yeni(); cizgi(d,[(330,520),(450,540),(570,535),(690,505)],6,20); kay(im,'notr')
im,d=yeni(); cizgi(d,[(270,560),(430,625),(620,600),(790,420)],8,26); cizgi(d,[(770,392),(805,420),(815,455)],6,16); kay(im,'yan')          # yan sırıtış
im,d=yeni(); cizgi(d,[(320,580),(430,500),(590,500),(700,580)],6,20); kay(im,'uzgun')
im,d=yeni(); acik(d,im,bez([(230,470),(420,520),(640,500),(810,380)]),bez([(810,380),(760,640),(470,740),(230,470)]),dis=bez([(230,470),(420,520),(640,500),(810,380)])+bez([(790,470),(640,590),(420,605),(270,520)]),dil=(400,640,680,800)); kay(im,'dis')          # dişli sırıtış
im,d=yeni(); acik(d,im,bez([(400,470),(430,400),(590,400),(620,470)]),bez([(620,470),(640,680),(380,680),(400,470)]),dil=(420,600,600,720)); kay(im,'saskin')
im,d=yeni(); acik(d,im,bez([(270,400),(420,330),(620,330),(770,400)]),bez([(770,400),(760,820),(280,820),(270,400)]),dis=bez([(270,400),(420,330),(620,330),(770,400)])+bez([(765,455),(620,425),(420,425),(275,455)]),dil=(360,640,680,860)); kay(im,'bagir')
im,d=yeni(); acik(d,im,bez([(340,490),(450,470),(590,470),(690,485)]),bez([(690,485),(630,620),(400,620),(340,490)]),dis=bez([(340,490),(450,470),(590,470),(690,485)])+[(665,520),(365,522)],dil=(420,565,610,660)); kay(im,'kon1')
im,d=yeni(); acik(d,im,bez([(380,500),(460,485),(570,485),(640,500)]),bez([(640,500),(600,560),(430,560),(380,500)])); kay(im,'kon2')
# kapalı göz (ak2 ile aynı kare)
k=1024/1000; im,d=yeni(); cizgi(d,[(140*k,560*k),(300*k,700*k),(660*k,740*k),(900*k,520*k)],10,46,hx('#120b18')+(255,)); [cizgi(d,p,4,22,hx('#120b18')+(255,)) for p in ([(870*k,560*k),(930*k,560*k),(985*k,520*k)],[(840*k,600*k),(900*k,625*k),(955*k,615*k)])]; cizgi(d,[(300*k,560*k),(480*k,600*k),(680*k,600*k),(820*k,520*k)],3,8,(110,60,70,150)); im.save(f'{O}/kapali.png')
