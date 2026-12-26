# basaber_oplata.py кіріс шығыс [қию ортасы 0..1] — төлем тәсілдері, история 9:16
import sys
from PIL import Image,ImageDraw,ImageFont,ImageOps
i,o=sys.argv[1:3];cx=float(sys.argv[3]) if len(sys.argv)>3 else .5
F='.claude/skills/montazh-pro/fonts/Montserrat-'
s=Image.open(i);im=ImageOps.exif_transpose(s).convert('RGB')
w=round(im.height*9/16);x=min(max(0,round(im.width*cx-w/2)),im.width-w)
im=im.crop((x,0,x+w,im.height)).resize((1080,1920),Image.LANCZOS)
q=2;f=lambda n,z:ImageFont.truetype(F+n+'.ttf',z*q)
l=Image.new('RGBA',(1080*q,1920*q));d=ImageDraw.Draw(l)
K=(25,25,28,255);W=(255,)*4;R=(226,20,36,255);G=(0,128,90,255)
d.text((540*q,205*q),'Способ оплаты',font=f('ExtraBold',62),fill=W,anchor='mm',stroke_width=6*q,stroke_fill=K)
for z,c in((21,K),(13,W),(0,R)):
    d.text((540*q,307*q),'Без %',font=f('Black',112),fill=c,anchor='mm',stroke_width=z*q,stroke_fill=c)
g=f('ExtraBold',50);P=[('Red',R,W),('Рассрочка',W,K),('Halyk',G,W)]
ws=[d.textlength(t,font=g)+84*q for t,_,_ in P];gap=22*q
a=540*q-(sum(ws)+gap*2)/2;y,h=1632*q,104*q
for (t,b,c),n in zip(P,ws):
    d.rounded_rectangle((a-5*q,y-5*q,a+n+5*q,y+h+5*q),(h+10*q)/2,fill=K if b==W else W)
    d.rounded_rectangle((a,y,a+n,y+h),h/2,fill=b)
    d.text((a+n/2,y+h/2),t,font=g,fill=c,anchor='mm');a+=n+gap
l=l.resize(im.size,Image.LANCZOS);im.paste(l,(0,0),l)
im.save(o,quality=96,subsampling=0,icc_profile=s.info.get('icc_profile'))
