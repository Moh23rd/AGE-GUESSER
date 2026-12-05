"""Draws the app icons: a soft, round 'a' whose bowl and stem melt together, plus a full-stop dot.
White on pure black. Run: python3 tools/make_icons.py   (needs Pillow)"""
from PIL import Image, ImageDraw, ImageFilter
BX,BY,BR,BT=405,512,215,100        # bowl: centre, outer radius, stroke
SX,SW,ST,SB=630,100,307,727        # stem: centre x, width, top, bottom
DX,DY,DR=790,677,50                # full-stop dot
BLUR=17                            # melt amount (1024 units)
def draw(size,scale=1.1):
    S=4;N=size*S;k=N/1024*scale;o=N*(1-scale)/2
    P=lambda x,y:(o+x*k,o+y*k)
    m=Image.new('L',(N,N),0);d=ImageDraw.Draw(m)
    def ell(cx,cy,r,f):
        a=P(cx-r,cy-r);b=P(cx+r,cy+r);d.ellipse([a[0],a[1],b[0],b[1]],fill=f)
    ell(BX,BY,BR,255);ell(BX,BY,BR-BT,0)
    a=P(SX-SW/2,ST);b=P(SX+SW/2,SB);d.rounded_rectangle([a[0],a[1],b[0],b[1]],radius=SW/2*k,fill=255)
    ell(DX,DY,DR,255)
    m=m.filter(ImageFilter.GaussianBlur(BLUR*k)).point(lambda p:max(0,min(255,(p-128)*24+128)))
    im=Image.composite(Image.new('RGB',(N,N),(255,255,255)),Image.new('RGB',(N,N),(0,0,0)),m)
    return im.resize((size,size),Image.LANCZOS)
for n,s in (('icon-192',192),('icon-512',512),('icon-maskable-512',512),('apple-touch-icon',180)):
    draw(s).save('icons/%s.png'%n)
