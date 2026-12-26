"""Филиалдар видеосы: sketch | render. Скриншоттан қиылған Instagram атаулары + мекенжай."""
import os, subprocess, sys, wave
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","montazh-kz","scripts"))
import montazh as M
W,H,FPS=1080,1920,30;S=1.5;INK=(12,14,18);DUR=10.5
CUT=[0,2.4,5.3,8.2]
def F(p,w):
    f=ImageFont.truetype(M.FONT,p);f.set_variation_by_axes([w]);return f
def canvas():
    a=np.asarray(Image.open("Бастапқы/filial.jpg").resize((int(W*S),int(1440*S)),Image.LANCZOS)).astype(np.float32)
    Y=int(550*S);p=a[4:168,0:630];p=np.hstack([p,p[:,::-1]]);p=np.vstack([p,p[::-1]])
    t=np.tile(p,(4,3,1))[:Y+60,:int(W*S)];c=np.zeros((int(H*S),int(W*S),3),np.float32);c[:Y+60]=t
    n=len(c)-Y;m=np.clip(np.arange(n)/60,0,1)[:,None,None];c[Y:]=a[:n]*m+c[Y:]*(1-m)
    return c.clip(0,255).astype(np.uint8)
def paste_h(im,path,x,cy,h):
    if "almaty" in path: h=int(h*1.2)  # әріп биіктігі Астанамен бірдей болсын
    p=Image.open(path);p=p.resize((int(p.width*h/p.height),h),Image.LANCZOS);im.paste(p,(x,cy-h//2));return p.width
def shadow(card,r):
    w,h=card.size;P=40;o=Image.new("RGBA",(w+2*P,h+2*P),(0,0,0,0))
    ImageDraw.Draw(o).rounded_rectangle((P,P+10,P+w,P+h+10),r,fill=(0,0,0,150));o=o.filter(ImageFilter.GaussianBlur(16))
    m=Image.new("L",(w*3,h*3),0);ImageDraw.Draw(m).rounded_rectangle((0,0,w*3-1,h*3-1),r*3,fill=255)
    o.paste(card,(P,P),m.resize((w,h),Image.LANCZOS));return o
def logo(im,n,x,y,s):
    p=Image.open(f"Бастапқы/{n}_лого.png").resize((s,s),Image.LANCZOS);im.paste(p,(x,y))
def big(n,city,ad):
    c=Image.new("RGB",(880,420),"white");d=ImageDraw.Draw(c)
    logo(c,n,36,32,150);paste_h(c,f"Бастапқы/{n}_инста.png",206,107,76)
    d.line((40,204,840,204),fill=(225,228,233),width=3)
    d.text((44,300),city,font=F(96,900),fill=INK,anchor="ls");d.text((44,376),ad,font=F(54,600),fill=(70,76,86),anchor="ls")
    return shadow(c,44)
def small(n,t):
    c=Image.new("RGB",(880,170),"white");logo(c,n,20,15,140);paste_h(c,f"Бастапқы/{n}_инста.png",180,56,58)
    ImageDraw.Draw(c).text((184,132),t,font=F(38,600),fill=(70,76,86),anchor="ls");return shadow(c,38)
def title(l1="НАШИ",l2="ФИЛИАЛЫ",p=140):
    o=Image.new("RGBA",(1000,420),(0,0,0,0));d=ImageDraw.Draw(o)
    d.text((500,150),l1,font=F(p,900),fill="white",anchor="ms");d.text((500,290),l2,font=F(p,900),fill="white",anchor="ms")
    d.text((500,375),"Алматы  •  Астана",font=F(56,600),fill="white",anchor="ms");return o
C=canvas();T=title()
A=big("almaty","Алматы","Сейфуллина 498/1");B=big("astana","Астана","Туран 34 Б")
a2=small("almaty","Алматы, Сейфуллина 498/1");b2=small("astana","Астана, Туран 34 Б")
VIEW=[(540,960,1.0,1.06),(742,763,1.6,1.7),(368,1320,1.6,1.7),(540,960,1.08,1.0)]  # ортасы, зум бас/соң
def bg(i,k):
    x,y,z0,z1=VIEW[i];z=z0+(z1-z0)*k;w,h=W/z,H/z
    x=min(max(x,w/2),W-w/2);y=min(max(y,h/2),H-h/2);s=z/S
    return cv2.warpAffine(C,np.float32([[s,0,W/2-x*z],[0,s,H/2-y*z]]),(W,H),flags=cv2.INTER_LINEAR if s>.8 else cv2.INTER_AREA)
def put(fr,im,cy,e,dx=0):
    a=np.asarray(im,np.float32);x=int((W-im.width)/2+dx);y=int(cy-im.height/2)
    x0,x1=max(0,x),min(W,x+im.width)
    if x1<=x0 or e<=0: return
    a=a[:,x0-x:x1-x];m=a[:,:,3:]/255*e;s=fr[y:y+im.height,x0:x1];s[:]=(s*(1-m)+a[:,:,:3]*m).astype(np.uint8)
def frame(t):
    i=max(j for j,c in enumerate(CUT) if t>=c);en=(CUT+[DUR])[i+1];q=t-CUT[i];fr=bg(i,q/(en-CUT[i])).copy()
    if i and q<.3: fr=cv2.addWeighted(fr,q/.3,bg(i-1,1),1-q/.3,0)
    e=M.ease((q-.1)/.45) if i else M.ease((q+.25)/.45)
    if i==0: put(fr,T,390,e)
    elif i==1: put(fr,A,470,e,(1-e)*500)
    elif i==2: put(fr,B,470,e,(e-1)*500)
    else:
        put(fr,a2,325,e,(1-e)*500);e=M.ease((q-.3)/.45);put(fr,b2,505,e,(e-1)*500)
    return fr
if sys.argv[1]=="sketch":
    ts=(1.6,4.4,7.3,9.8);r=Image.new("RGB",(4*540+50,1040),(24,24,24));d=ImageDraw.Draw(r)
    for j,t in enumerate(ts):
        r.paste(Image.fromarray(frame(t)).resize((540,960),Image.LANCZOS),(10+j*550,10));en=(CUT+[DUR])[j+1]
        d.text((16+j*550,1022),f"{j+1}-кадр · {CUT[j]:g}–{en:g} сек",font=F(34,600),fill="white",anchor="ls")
    r.save("Раскадровка/филиал_видео_раскадровка.jpg",quality=90)
elif sys.argv[1]=="cover":
    fr=bg(0,0).copy();put(fr,title("БІЗДІҢ","ФИЛИАЛДАР",128),390,1);Image.fromarray(fr).save("Дайын/филиалдар_обложка.jpg",quality=94)
else:
    os.makedirs(".matin",exist_ok=True);sr=48000;x=np.zeros(int(DUR*sr));g=np.random.default_rng(4)
    for t in CUT[1:]:
        n=int(.5*sr);u=np.linspace(0,1,n);w=np.convolve(g.standard_normal(n),np.ones(30)/30,"same")*np.exp(-(u-.5)**2/.04)*.3
        s=int((t-.1)*sr);x[s:s+n]+=w
    with wave.open(".matin/f.wav","wb") as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((x.clip(-.9,.9)*32767).astype("<i2").tobytes())
    out=M.next_version("филиалдар")
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s","1080x1920","-r","30","-i","-","-i",".matin/f.wav","-c:v","libx264","-preset","fast","-crf","18","-pix_fmt","yuv420p","-c:a","aac","-shortest","-movflags","+faststart",out],stdin=subprocess.PIPE)
    for i in range(int(DUR*FPS)): p.stdin.write(frame(i/FPS).tobytes())
    p.stdin.close();p.wait();print(out)
