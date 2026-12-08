import sys, subprocess, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel("base.en", compute_type="int8")
for f in sys.argv[1:]:
    raw = subprocess.run(["ffmpeg","-v","error","-i",f,"-f","s16le","-ac","1","-ar","16000","-"],capture_output=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32)/32768
    segs,_ = m.transcribe(a, word_timestamps=True)
    words=[(w.start,w.end,w.word) for s in segs for w in s.words]
    print(f, "|", "".join(w[2] for w in words).strip(), "| first %.2f last %.2f" % (words[0][0], words[-1][1]) if words else "NO SPEECH")
