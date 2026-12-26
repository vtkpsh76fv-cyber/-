from PIL import Image, ImageDraw, ImageFont
W,H=1080,1920;K=(22,18,24);R=(230,20,30)
def F(p,w):
    f=ImageFont.truetype(".claude/skills/montazh-kz/fonts/Montserrat.ttf",p);f.set_variation_by_axes([w]);return f
o=[]
for i,cx in ((1,.5),(2,.525)):
    im=Image.open(f"Бастапқы/krossovka{i}.jpg");w=im.height*W/H;a=min(max(im.width*cx-w/2,0),im.width-w)
    im=im.resize((W,H),Image.LANCZOS,box=(a,0,a+w,im.height))
    L=Image.new("RGBA",(W*2,H*2),K+(0,));d=ImageDraw.Draw(L)  # 2x — жиегі тегіс болуы үшін
    f=F(92,750);p,q="Цена: ","13 595 тг";x=W-(f.getlength(p+q))/2;y=2*290
    d.text((x,y),p+q,font=f,fill="white",anchor="ls",stroke_width=11,stroke_fill=K)
    x0=x+f.getlength(p);d.line((x0-8,y-30,x0+f.getlength(q)+8,y-30),fill=R,width=9)
    f=F(236,900);t="9 990 тг"
    for sw,c in ((50,K),(34,(255,255,255)),(0,R)): d.text((W,2*405),t,font=f,fill=c,anchor="ms",stroke_width=sw,stroke_fill=c)
    d.text((W,2*502),"Размеры: 36–41",font=F(104,800),fill="white",anchor="ms",stroke_width=13,stroke_fill=K)
    L=L.resize((W,H),Image.LANCZOS);im.paste(L,(0,0),L)
    im.save(f"Дайын/story{i}_баға.jpg",quality=95);o.append(im.resize((720,1280)))
s=Image.new("RGB",(1450,1280));s.paste(o[0],(0,0));s.paste(o[1],(730,0));s.save("/tmp/story_preview.jpg")
