import numpy as np, soundfile as sf, sys
SR=48000; TOTAL=65.0
starts={"01":1.9,"02":3.5,"03":7.6,"04":10.9,"05":17.9,"06":22.9,"07":25.1,"08":31.6,"09":37.9,"10":42.0,"11":47.0,"12":50.7,"13":54.3,"14":58.4,"15":60.3}
out=np.zeros(int(SR*TOTAL))
for k,t in starts.items():
    a,sr=sf.read(f"vo/{k}.wav")
    if a.ndim>1: a=a.mean(1)
    # resample linear to 48k
    n=int(len(a)*SR/sr); a=np.interp(np.linspace(0,len(a)-1,n),np.arange(len(a)),a)
    i=int(t*SR); out[i:i+n]+=a[:len(out)-i]
out=out/np.max(np.abs(out))*0.89
sf.write("audio/vo_track.wav",out,SR)
print("ok",len(out)/SR)
