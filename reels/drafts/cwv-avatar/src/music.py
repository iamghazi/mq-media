import numpy as np, wave
sr=44100; dur=41.24+0.5; n=int(sr*dur); t=np.arange(n)/sr
bpm=84; beat=60/bpm; bar=4*beat
def hz(m): return 440*2**((m-69)/12)
# Am - F - C - G, one bar each, looped
prog=[[57,60,64,69],[53,57,60,65],[48,55,60,64],[55,59,62,67]]
pad=np.zeros(n); pl=np.zeros(n)
rng=np.random.default_rng(7)
nb=int(dur/bar)+1
for b in range(nb):
    ch=prog[b%4]; a=int(b*bar*sr); z=min(n,int((b+1)*bar*sr)+int(0.4*sr))
    tt=np.arange(z-a)/sr; env=np.minimum(1,tt/0.6)*np.exp(-tt/6)*np.minimum(1,(z-a-np.arange(z-a))/(0.4*sr))
    for m in ch:
        f=hz(m); pad[a:z]+=env*(np.sin(2*np.pi*f*tt)+0.3*np.sin(2*np.pi*2*f*tt+0.5)+0.15*np.sin(2*np.pi*f*1.003*tt))/len(ch)
    # bass
    f=hz(ch[0]-12); pad[a:z]+=0.5*env*np.sin(2*np.pi*f*tt)
    # soft pluck arpeggio on 8th notes
    for k in range(8):
        s=a+int(k*beat/2*sr)
        if s>=n: break
        m=ch[[0,2,1,3,2,1,3,2][k]]+12; L=min(int(0.9*sr),n-s); tk=np.arange(L)/sr
        pl[s:s+L]+=0.35*np.exp(-tk*5)*np.sin(2*np.pi*hz(m)*tk)*(0.8 if k%2 else 1)
# simple low-pass on plucks
k=np.ones(8)/8; pl=np.convolve(pl,k,'same')
mix=0.6*pad+0.4*pl
mix*=np.minimum(1,t/1.5)*np.minimum(1,(dur-t)/1.5)
mix/=np.abs(mix).max()*1.2
st=np.stack([mix,mix*0.98],1)
w=wave.open('music.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((st*32767).astype(np.int16).tobytes());w.close()
print('music ok',round(dur,2))
