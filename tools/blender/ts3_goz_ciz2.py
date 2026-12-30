# anime göz dokuları v2: kısık, havalı bakış. ak(şekil+gölge), iris, kirpik ayrı; shader birleştirir
from PIL import Image, ImageDraw, ImageFilter
import sys, os
O=sys.argv[1]; S=1536; os.makedirs(O,exist_ok=True); hx=lambda h:tuple(int(h[i:i+2],16) for i in (1,3,5)); k=S/1000
def bez(p,n=60):
    r=[]
    for i in range(n+1):
        t=i/n; q=list(p)
        while len(q)>1: q=[((1-t)*a[0]+t*b[0],(1-t)*a[1]+t*b[1]) for a,b in zip(q,q[1:])]
        r.append((q[0][0]*k,q[0][1]*k))
    return r
def save(im,n): im.resize((768,768),Image.LANCZOS).save(f'{O}/{n}.png')
# iç uç solda (150,560), dış uç sağda (880,430)
top=bez([(150,585),(260,330),(640,235),(885,430)]); bot=bez([(885,430),(840,700),(480,790),(270,690),(150,585)])
sh=Image.new('L',(S,S),0); ImageDraw.Draw(sh).polygon(top+bot,fill=255); sh=sh.filter(ImageFilter.GaussianBlur(2))
w=Image.new('RGBA',(S,S),hx('#f7f3ff')+(255,)); g=Image.new('L',(S,S),0); ImageDraw.Draw(g).polygon(top+[(900*k,560*k),(150*k,640*k)],fill=170); w.paste(Image.new('RGBA',(S,S),hx('#8b84bd')+(255,)),(0,0),g.filter(ImageFilter.GaussianBlur(30))); w.putalpha(sh); save(w,'ak2')
def iris(n,dark,mid,light):
    cx,cy,a,b=535*k,490*k,200*k,215*k; im=Image.new('RGBA',(S,S),hx(dark)+(0,)); d=ImageDraw.Draw(im); d.ellipse((cx-a,cy-b,cx+a,cy+b),fill=hx(dark)+(255,))
    q=Image.new('RGBA',(S,S)); gd=ImageDraw.Draw(q); c0,c1,c2=map(hx,(dark,mid,light))
    for y in range(S):
        t=max(0,min(1,(y-(cy-b))/(2*b))); f=lambda a_,b_,u:tuple(int(x+(z-x)*u) for x,z in zip(a_,b_)); gd.line((0,y,S,y),fill=(f(c0,c1,t/.5) if t<.5 else f(c1,c2,(t-.5)/.5))+(255,))
    m=Image.new('L',(S,S),0); r=22*k; ImageDraw.Draw(m).ellipse((cx-a+r,cy-b+r,cx+a-r,cy+b-r),fill=255); im.paste(q,(0,0),m.filter(ImageFilter.GaussianBlur(5*k)))
    import math; ray=Image.new('RGBA',(S,S),(0,0,0,0)); rd=ImageDraw.Draw(ray)
    for i in range(26): an=math.pi*(i/25); rd.line((cx+90*k*math.cos(an),cy+95*k*math.sin(an),cx+165*k*math.cos(an),cy+178*k*math.sin(an)),fill=hx(light)+(120,),width=int(6*k))
    im=Image.alpha_composite(im,ray.filter(ImageFilter.GaussianBlur(3*k))); d=ImageDraw.Draw(im); d.ellipse((cx-72*k,cy-84*k,cx+72*k,cy+84*k),fill=hx('#0a0618')+(255,))
    d.ellipse((cx-128*k,cy-105*k,cx-38*k,cy-5*k),fill=(255,255,255,255)); d.ellipse((cx+62*k,cy+72*k,cx+104*k,cy+116*k),fill=(255,255,255,220)); save(im,n)
iris('iris2_mor','#24104f','#7c4df0','#d9c2ff'); iris('iris2_guc','#5a3000','#ffb62e','#fff6c8'); iris('iris2_yesil','#0c3a35','#1fa58d','#a8f5dc')
l=Image.new('RGBA',(S,S),(0,0,0,0)); d=ImageDraw.Draw(l); K=hx('#120b18')+(255,)
up=bez([(135,600),(235,285),(660,175),(935,385)]); lo=bez([(905,455),(650,265),(275,350),(150,590)]); d.polygon(up+[(965*k,350*k),(925*k,440*k),(985*k,430*k),(915*k,505*k)]+lo,fill=K)
P=bez([(390,748),(560,790),(760,730),(868,560)]);
for i,(p,q) in enumerate(zip(P,P[1:])): d.line((p,q),fill=K,width=int((3+9*i/60)*k))
c=bez([(300,300),(480,175),(690,170),(860,265)]); [d.line((p,q),fill=(90,50,60,170),width=int(7*k)) for p,q in zip(c,c[1:])]; save(l,'kirpik2')
n=Image.new('RGBA',(S,S),(150,80,70,0)); a=Image.new('L',(S,S),0); ImageDraw.Draw(a).polygon([(500*k,420*k),(560*k,600*k),(430*k,610*k)],fill=150); n.putalpha(a.filter(ImageFilter.GaussianBlur(22*k))); save(n,'burun')
