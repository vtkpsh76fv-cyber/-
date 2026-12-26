# photo.py кіріс шығыс ескі жаңа размер [жоғарғы_y үлесі]
import sys
from PIL import Image,ImageDraw,ImageFont,ImageOps
i,o,old,new,sz=sys.argv[1:6];top=float(sys.argv[6]) if len(sys.argv)>6 else .075
F='.claude/skills/montazh-pro/fonts/Montserrat-'
src=Image.open(i);icc=src.info.get('icc_profile');im=ImageOps.exif_transpose(src).convert('RGB')
q=2;k=im.width/1080*q;f=lambda w,s:ImageFont.truetype(F+w+'.ttf',round(s*k))
l=Image.new('RGBA',(im.width*q,im.height*q));d=ImageDraw.Draw(l);c=l.width/2;y=l.height*top
K=(25,25,28,255);W=(255,)*4;R=(226,20,36,255);p=lambda v:round(v*k)
g=f('Bold',46);a='Цена: ';b=old+' тг';wa,wb=d.textlength(a,font=g),d.textlength(b,font=g);x=c-(wa+wb)/2
for t,xx in((a,x),(b,x+wa)):d.text((xx,y),t,font=g,fill=W,anchor='lm',stroke_width=p(5),stroke_fill=K)
d.line((x+wa-p(6),y,x+wa+wb+p(6),y),fill=R,width=p(6))
for s,col,sc in((22,K,K),(15,W,W),(0,R,R)):d.text((c,y+p(92)),new+' тг',font=f('Black',124),fill=col,anchor='mm',stroke_width=p(s),stroke_fill=sc)
d.text((c,y+p(204)),'Размер '+sz,font=f('ExtraBold',56),fill=W,anchor='mm',stroke_width=p(6),stroke_fill=K)
im.paste(l.resize(im.size,Image.LANCZOS),(0,0),l.resize(im.size,Image.LANCZOS))
im.save(o,quality=96,subsampling=0,icc_profile=icc)
