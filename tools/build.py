import sys, importlib, subprocess, os, shutil
mod, folder, out = sys.argv[1], sys.argv[2], sys.argv[3]
m = importlib.import_module(mod); E = m.E
from engine import run_video
if os.path.isdir(f"{folder}/frames"): shutil.rmtree(f"{folder}/frames")
run_video(E.scenes, E.DUR, argv=["x"], out_dir=f"{folder}/frames")
from audio import Track
tr = Track(E.DUR); n = len(E.TS); cut = [0, E.TS[2], E.TS[n // 2], E.TS[n - 3], E.DUR]
loops = [dict(bpm=112, mel=[523, 0, 659, 523, 784, 0, 659, 523], bass=[131, 131, 98, 110], drum=.04),
         dict(bpm=100, mel=[392, 0, 440, 392, 330, 0, 294, 330], bass=[98, 98, 87, 73], drum=.03),
         dict(bpm=132, mel=[659, 0, 659, 784, 880, 0, 784, 659], bass=[165, 165, 147, 131], drum=.05),
         dict(bpm=108, mel=[523, 587, 659, 0, 784, 659, 587, 0], bass=[131, 147, 165, 147], drum=.04)]
for i in range(4): tr.loop(cut[i], cut[i + 1], **loops[i])
for t in E.pops: tr.pop(t)
for t in E.thuds: tr.thud(t)
tr.save(f"{folder}/music.wav")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{folder}/vo.wav", f"{folder}/vo.mp3"], check=True)
from audio import mux
mux(f"{folder}/frames", f"{folder}/vo.mp3", f"{folder}/music.wav", out)
shutil.rmtree(f"{folder}/frames")
