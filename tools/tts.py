"""Free local voice (Kokoro). usage: python3 tts.py VOICE SPEED out.wav sentences.json -> out.wav + out.json (sentence timings)"""
import sys, os, json, soundfile as sf, numpy as np
from kokoro_onnx import Kokoro
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "models")
k = Kokoro(os.path.join(M, "kokoro-v1.0.onnx"), os.path.join(M, "voices-v1.0.bin"))
voice, speed, out, src = sys.argv[1], float(sys.argv[2]), sys.argv[3], sys.argv[4]
chunks, t, timing = [], 0.0, []
for s in json.load(open(src)):
    a, sr = k.create(s, voice=voice, speed=speed, lang="en-us"); gap = np.zeros(int(sr * 0.18), dtype=a.dtype)
    timing.append({"text": s, "start": round(t, 3), "end": round(t + len(a) / sr, 3)}); chunks += [a, gap]; t += (len(a) + len(gap)) / sr
sf.write(out, np.concatenate(chunks), sr); json.dump(timing, open(out.rsplit(".", 1)[0] + ".json", "w"), indent=1); print("dur", round(t, 2))
