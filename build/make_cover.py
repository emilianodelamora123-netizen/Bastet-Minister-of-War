
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
W,H=1800,2700
src=Image.open('/workspace/bastet-book/assets/cover_titled.jpg').convert('RGB')
sh=int(1800*src.height/src.width)  # 2400
up=src.resize((W,sh),Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=2,percent=60,threshold=3))
base=Image.new('RGB',(W,H),(24,10,48))
base.paste(up,(0,0))
# extend: gradient overlay
grad=Image.new('L',(W,H),0)
gd=ImageDraw.Draw(grad)
y0=2170
for y in range(y0,H):
    t=min(1,(y-y0)/(2400-y0))
    a=int(255*(t*t*(3-2*t)))
    gd.line([(0,y),(W,y)],fill=a)
dark=Image.new('RGB',(W,H),(26,11,52))
base=Image.composite(dark,base,grad)
# faint gold rule
d=ImageDraw.Draw(base)
FP='/usr/share/fonts/truetype/sand-box/google/Cormorant Garamond/CormorantGaramond-Italic-VariableFont_wght.ttf'
f=ImageFont.truetype(FP,250)
try: f.set_variation_by_axes([700])
except Exception as e: print('var',e)
text='by Ara'
bb=d.textbbox((0,0),text,font=f)
tw,th=bb[2]-bb[0],bb[3]-bb[1]
cx,cy=W//2,2555
tx,ty=cx-tw//2-bb[0],cy-th//2-bb[1]
mask=Image.new('L',(W,H),0)
ImageDraw.Draw(mask).text((tx,ty),text,font=f,fill=255)
# shadow
sh_=mask.filter(ImageFilter.GaussianBlur(14))
shadow=Image.new('RGB',(W,H),(60,20,110))
sm=ImageChops.offset(sh_,6,10)
base=Image.composite(shadow,base,sm.point(lambda v:min(255,int(v*1.6))))
# gold gradient fill
gold=Image.new('RGB',(W,H))
gg=ImageDraw.Draw(gold)
top,bot=ty+bb[1],ty+bb[3]
for y in range(H):
    t=max(0,min(1,(y-top)/max(1,(bot-top))))
    c=(int(255-(255-196)*t),int(236-(236-142)*t),int(166-(166-44)*t))
    gg.line([(0,y),(W,y)],fill=c)
base=Image.composite(gold,base,mask)
# thin stroke edge
edge=mask.filter(ImageFilter.MaxFilter(5))
ring=ImageChops.subtract(edge,mask)
base=Image.composite(Image.new('RGB',(W,H),(120,80,20)),base,ring.point(lambda v:int(v*0.6)))
# ornamental rules either side
d=ImageDraw.Draw(base)
lw=360
for sgn in (-1,1):
    x1=cx+sgn*(tw//2+60); x2=cx+sgn*(tw//2+60+lw)
    d.line([(x1,cy+10),(x2,cy+10)],fill=(222,178,82),width=5)
    d.ellipse([x2-9 if sgn>0 else x2-9,cy+1,x2+9,cy+19],fill=(222,178,82))
base.save('/workspace/bastet-book/Bastet_Cover_Ara.png',dpi=(300,300))
base.resize((600,900),Image.LANCZOS).save('/workspace/bastet-book/assets/cover_preview_small.png')
print(base.size, tw, th)
