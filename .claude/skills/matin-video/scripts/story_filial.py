from PIL import Image, ImageDraw, ImageFont
import numpy as np
W,H=1080,1920;K=(12,12,14);R=(230,20,30);Y=550
def F(p,w):
    f=ImageFont.truetype(".claude/skills/montazh-kz/fonts/Montserrat.ttf",p);f.set_variation_by_axes([w]);return f
ph=Image.open("Бастапқы/filial.jpg").convert("RGB").resize((W,1440),Image.LANCZOS)
a=np.asarray(ph).astype(float)
# жоғарғы бос жер: фотоның өз асфальтын жалғастыру
p=a[2:112,0:420];p=np.hstack([p,p[:,::-1]]);p=np.vstack([p,p[::-1]])
t=np.tile(p,(5,3,1))[:Y+40,:W]
c=np.zeros((H,W,3));c[:Y+40]=t
n=H-Y;m=np.clip(np.arange(n)/40,0,1)[:,None,None]
c[Y:]=a[:n]*m+np.where(m<1,c[Y:],0)*(1-m)
im=Image.fromarray(c.clip(0,255).astype("uint8"))
L=Image.new("RGBA",(W*2,H*2),K+(0,));d=ImageDraw.Draw(L)
def T(x,y,s,px,w,fill="white",o=11):
    d.text((2*x,2*y),s,font=F(px*2,w),fill=fill,anchor="ms",stroke_width=o,stroke_fill=K)
T(540,300,"Наши филиалы",70,800)
for x,city,ad,ig in ((285,"Алматы","Сейфуллина 498/1","@basaber.almaty"),(795,"Астана","Туран 34 Б","@basaber.astana")):
    f=F(172,900)
    for sw,col in ((40,K),(33,K),(26,(255,255,255)),(18,(255,255,255)),(8,(255,255,255)),(0,R)): d.text((2*x,2*412),city,font=f,fill=col,anchor="ms",stroke_width=sw,stroke_fill=col)
    T(x,488,ad,46,800);T(x,542,ig,34,650,o=8)
L=L.resize((W,H),Image.LANCZOS);im.paste(L,(0,0),L);im.save("Дайын/story_филиалдар.jpg",quality=95)
