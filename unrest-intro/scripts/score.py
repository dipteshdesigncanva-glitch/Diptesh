# Original synthesized score + SFX for the Unrest intro. Deterministic (seeded).
import numpy as np, soundfile as sf
SR=48000; T=65.0; N=int(SR*T)
rng=np.random.default_rng(7)
L=np.zeros(N); R=np.zeros(N)
def add(sig,t,gain=1.0,pan=0.0):
    i=int(t*SR); n=min(len(sig),N-i)
    if n<=0: return
    l=np.cos((pan+1)*np.pi/4); r=np.sin((pan+1)*np.pi/4)
    L[i:i+n]+=sig[:n]*gain*l*1.414; R[i:i+n]+=sig[:n]*gain*r*1.414
def tt(d): return np.arange(int(d*SR))/SR
def env(d,a=0.005,dec=0.2):
    x=tt(d); return np.minimum(x/a,1)*np.exp(-x/dec)
def lp(x,cut):  # one-pole lowpass, cut may be array
    a=np.exp(-2*np.pi*np.asarray(cut)/SR)*np.ones(len(x)); y=np.zeros_like(x); s=0.0
    for i in range(len(x)): s=(1-a[i])*x[i]+a[i]*s; y[i]=s
    return y
def hp(x,cut): return x-lp(x,cut)
def saw(f,d,det=0.0):
    x=tt(d); return 2*((x*f*(1+det))%1)-1
def mtof(m): return 440*2**((m-69)/12)
# ---------- drums
def kick():
    x=tt(0.45); f=48+110*np.exp(-x/0.035); ph=2*np.pi*np.cumsum(f)/SR
    return np.sin(ph)*np.exp(-x/0.16)+0.3*np.tanh(4*np.sin(ph))*np.exp(-x/0.03)
def clap():
    x=tt(0.3); n=rng.standard_normal(len(x)); e=np.exp(-x/0.07)
    for o in (0.0,0.011,0.022): e+=np.where(x>=o,np.exp(-(x-o)/0.008),0)*0.6
    return hp(n,900)*e*0.7
def hat(d=0.06):
    x=tt(d); return hp(rng.standard_normal(len(x)),7000)*np.exp(-x/0.018)
def boom():
    x=tt(2.6); f=32+70*np.exp(-x/0.12); ph=2*np.pi*np.cumsum(f)/SR
    return np.tanh(1.6*np.sin(ph))*np.exp(-x/0.9)+lp(rng.standard_normal(len(x)),400)*np.exp(-x/0.25)*0.5
def whoosh(d=0.7,rev=False):
    x=tt(d); n=rng.standard_normal(len(x)); c=300+5000*(x/d)**2
    e=np.sin(np.pi*x/d)**2
    s=hp(lp(n,c),150)*e
    return s[::-1] if rev else s
def riser(d):
    x=tt(d); n=rng.standard_normal(len(x)); c=200+8000*(x/d)**3
    return lp(n,c)*(x/d)**2
def pop(f=900):
    x=tt(0.12); ph=2*np.pi*np.cumsum(f*(1+1.5*np.exp(-x/0.01)))/SR
    return np.sin(ph)*np.exp(-x/0.035)
def slam():
    return 0.9*kick()[:int(.45*SR)]+np.pad(clap(),(0,int(.15*SR)))*0.8
# ---------- tonal
BPM=120; B=60/BPM; T0=3.4
prog=[(57,[57,60,64,69]),(53,[53,57,60,65]),(48,[52,55,60,64]),(55,[55,59,62,67])]  # Am F C G
def pad(notes,d,cut=1400):
    s=np.zeros(int(d*SR))
    for m in notes:
        for det in (-0.004,0.0,0.005): s+=saw(mtof(m),d,det)
    x=tt(d); e=np.minimum(x/0.25,1)*np.minimum((d-x)/0.3,1)
    return lp(s/len(notes)/3,cut)*e
def bass(m,d):
    x=tt(d); s=np.sin(2*np.pi*mtof(m-12)*x)+0.35*saw(mtof(m-12),d)
    return lp(s,500)*np.minimum(x/0.01,1)*np.exp(-x/0.6)
def pluck(m,d=0.35):
    x=tt(d); return (np.sin(2*np.pi*mtof(m)*x)+0.3*np.sin(4*np.pi*mtof(m)*x))*np.exp(-x/0.12)
# intro (0-3.4)
for t in (0.0,0.6,1.2): add(slam(),t,0.55)
add(riser(1.8),0.0,0.18)
add(pad([45,57,60,64],3.6,900),0.0,0.25)
add(whoosh(0.6),1.6,0.35)
add(boom(),2.48,0.7)
# groove 3.4 -> 54.0 ; build 54.0 -> 58.3 ; gap ; outro
bars=int((54.0-T0)/(4*B))+1
for b in range(bars):
    tb=T0+b*4*B
    root,ch=prog[b%4]
    if tb<54.0: add(pad(ch,4*B,1100 if tb<17.6 else 1600),tb,0.16)
    for k in range(4):
        t=tb+k*B
        if t>=54.0: break
        add(kick(),t,0.5 if t>=7.3 else 0.3)
        add(bass(root,B*0.95),t,0.22)
        add(bass(root,B*0.45),t+B/2,0.14)
        add(hat(),t+B/2,0.12,0.3)
        if t>=17.6:
            add(hat(0.03),t+B/4,0.05,-0.3); add(hat(0.03),t+3*B/4,0.05,-0.3)
            if k in (1,3): add(clap(),t,0.3)
        if t>=22.6:
            arp=[ch[0]+12,ch[2]+12,ch[1]+12,ch[3]+12]
            add(pluck(arp[k%4]),t,0.07,0.4); add(pluck(arp[(k+2)%4]),t+B/2,0.05,-0.4)
# build
nb=16
for i in range(nb*2):
    t=54.0+i*(4.2/(nb*2)); add(clap(),t,0.08+0.25*i/(nb*2))
for k in range(8): add(kick(),54.0+k*B,0.45)
add(pad([45,57,60,64],4.3,2500),54.0,0.13)
add(riser(4.2),54.0,0.25)
add(whoosh(0.5),58.0,0.3)
# drop/outro
add(boom(),58.72,0.85)
add(pad([45,57,60,64,69],6.2,2000),58.72,0.24)
for i,m in enumerate([69,72,76,81,76,72]): add(pluck(m,0.6),60.3+i*0.5,0.06)
add(pad([41,53,57,60,65],3.0,1200),62.0,0.15)
# ---------- SFX
for t in (7.25,17.5,22.55,31.25,37.55,46.65,54.0): add(whoosh(0.6),t,0.32)
for t in (8.16,9.08,9.76): add(pop(1100),t,0.18)
for t in (20.62,):  add(slam(),t,0.45)
for t in (21.5,21.85,22.15): add(pop(1300),t,0.14)
for t in (38.4,39.42,40.74): add(slam(),t,0.42)
for i,t in enumerate((42.6,42.85,43.1,43.35,43.6,43.85)): add(pop(900+120*i),t,0.13)
for t in (51.32,52.14,53.2): add(pop(1200),t,0.15)
for t in (25.1,27.2,29.1): add(pop(800),t,0.12)
for t in (12.2,14.1,16.5): add(pop(700),t,0.1)
music=np.stack([L,R],1)
# ---------- duck under VO and mix
vo,_=sf.read("audio/vo_track.wav")
envv=np.abs(vo); k=int(0.12*SR)
envv=np.convolve(envv,np.ones(k)/k,mode="same")
duck=np.clip(envv/0.03,0,1)
duck=np.convolve(duck,np.ones(int(.25*SR))/int(.25*SR),mode="same")
g=1-0.55*duck
mix=music*g[:,None]+np.stack([vo,vo],1)*1.0
mix=np.tanh(mix*1.1)/np.tanh(1.1)
fade=np.ones(N); fn=int(1.5*SR); fade[-fn:]=np.linspace(1,0,fn)
mix*=fade[:,None]
mix=mix/np.max(np.abs(mix))*0.95
sf.write("audio/music_sfx.wav",music/np.max(np.abs(music))*0.9,SR)
sf.write("audio/final_mix.wav",mix,SR)
print("done")
