import json,sys
from faster_whisper import WhisperModel
m=WhisperModel("base.en",device="cpu",compute_type="int8")
import soundfile as sf, numpy as np
a,sr=sf.read(sys.argv[1]); a=np.interp(np.arange(0,len(a),sr/16000),np.arange(len(a)),a).astype(np.float32)
segs,_=m.transcribe(a,word_timestamps=True,beam_size=5)
W=[]
for s in segs:
    for w in s.words: W.append({"w":w.word.strip(),"s":round(w.start,2),"e":round(w.end,2)})
json.dump(W,open(sys.argv[2],"w"),indent=0)
print(" ".join(f"{x['w']}@{x['s']}" for x in W))
