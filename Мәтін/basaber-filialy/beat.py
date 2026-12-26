# Свой спокойный бит, 92 BPM, 15 c. python3 beat.py out.wav
import numpy as np,wave,sys
R=48000;D=15;n=R*D;t=np.arange(n)/R;x=np.zeros(n);rs=np.random.RandomState(3);b=60/92
def put(s,at,g):
    i=int(at*R);
    if i<n: s=s[:n-i];x[i:i+len(s)]+=g*s
def lp(s,k):
    return np.convolve(s,np.hanning(k)/np.hanning(k).sum(),'same')
def T(d): return np.arange(int(d*R))/R
u=T(.35);kick=np.sin(2*np.pi*(48*u+9*(1-np.exp(-u*28))))*np.exp(-u*10)
u=T(.18);nz=rs.randn(len(u));sn=(nz-lp(nz,40))*np.exp(-u*26)*.5+np.sin(2*np.pi*190*u)*np.exp(-u*32)*.5
u=T(.05);nz=rs.randn(len(u));hat=(nz-lp(nz,9))*np.exp(-u*90)
def note(f,d,at,g):
    u=T(d);put(sum(np.sin(2*np.pi*f*k*u)*np.exp(-u*(1.6+k))/k**1.7 for k in(1,2,3))*np.minimum(1,u/.006),at,g)
ch=[[57,60,64,67],[53,57,60,64],[60,64,67,71],[55,59,62,65]];hz=lambda m:440*2**((m-69)/12)
for bar in range(6):
    s=bar*4*b;c=ch[bar%4]
    for j,m in enumerate(c): note(hz(m),2.2,s+j*.012,.10);note(hz(m),1.4,s+2.5*b+j*.012,.06)
    u=T(b*1.6);bs=np.sin(2*np.pi*hz(c[0]-24)*u)*np.exp(-u*1.6)*np.minimum(1,u/.01);put(bs,s,.32);put(bs[:R//2],s+2.5*b,.24)
    if bar>=1:
        for q in(0,1.75,2.5): put(kick,s+q*b,.55)
        for q in(1,3): put(sn,s+q*b,.26)
    for q in range(8): put(hat,s+(q*.5+(.06 if q%2 else 0))*b,.05 if q%2 else .08)
for at in(2.8,7.3,11.5): # мягкий воздух на переходах
    u=T(.9);w=lp(rs.randn(len(u)),24)*np.sin(np.pi*u/.9)**2;put(w,at,.35)
x*=np.minimum(1,(D-t)/1.3)*np.minimum(1,t/.03);x=np.tanh(x*1.3);x*=.75/abs(x).max()
w=wave.open(sys.argv[1],'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((x*32767).astype('<i2').tobytes())
