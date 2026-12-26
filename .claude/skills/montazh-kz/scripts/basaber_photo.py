# photo.py кіріс шығыс ескі жаңа размер [жоғарғы_y үлесі]
import sys
from PIL import Image,ImageDraw,ImageFont,ImageOps,ImageFilter,ImageChops
i,o,old,new,sz=sys.argv[1:6];top=float(sys.argv[6]) if len(sys.argv)>6 else .075
F='.claude/skills/montazh-pro/fonts/Montserrat-'
src=Image.open(i);icc=src.info.get('icc_profile');im=ImageOps.exif_transpose(src).convert('RGB')
q=2;k=im.width/1080*q;f=lambda w,s:ImageFont.truetype(F+w+'.ttf',round(s*k))
l=Image.new('RGBA',(im.width*q,im.height*q));d=ImageDraw.Draw(l);c=l.width/2;y=l.height*top
K=(25,25,28,255);W=(255,)*4;R=(226,20,36,255);p=lambda v:round(v*k)
g=f('Bold',46);a='Цена: ';b=old+' тг';wa,wb=d.textlength(a,font=g),d.textlength(b,font=g);x=c-(wa+wb)/2
for t,xx in((a,x),(b,x+wa)):d.text((xx,y),t,font=g,fill=W,anchor='lm',stroke_width=p(5),stroke_fill=K)
d.line((x+wa-p(6),y,x+wa+wb+p(6),y),fill=R,width=p(6))
T=dict(font=f('Black',124),anchor='mm');P=(c,y+p(92));t=new+' тг'
d.text(P,t,fill=K,stroke_width=p(22),stroke_fill=K,**T)
m=Image.new('L',l.size);ImageDraw.Draw(m).text(P,t,fill=255,stroke_width=p(15),stroke_fill=255,**T)
# цифр ішіндегі тесіктерді ақпен толтыру
h=m.resize((l.width//4,l.height//4)).point(lambda v:255 if v>127 else 0)
ImageDraw.floodfill(h,(0,0),128)
h=h.point(lambda v:255 if v==0 else 0).filter(ImageFilter.MaxFilter(5)).resize(l.size)
l.paste(W,(0,0),ImageChops.lighter(m,h))
d.text(P,t,fill=R,**T)
d.text((c,y+p(204)),'Размер '+sz,font=f('ExtraBold',56),fill=W,anchor='mm',stroke_width=p(6),stroke_fill=K)
if o.endswith('.png'):  # видеоға арналған мөлдір қабат (ffmpeg overlay)
    l.resize(im.size,Image.LANCZOS).save(o);sys.exit()
im.paste(l.resize(im.size,Image.LANCZOS),(0,0),l.resize(im.size,Image.LANCZOS))
im.save(o,quality=96,subsampling=0,icc_profile=icc)
