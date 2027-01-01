"""Fix a black Facebook thumbnail on an existing mp4: show the frame at POSTER_SECONDS for the first 0.1 s (audio untouched).
usage: python3 tools/fix_thumb.py in.mp4 out.mp4 [POSTER_SECONDS=2.0]"""
import sys, subprocess, tempfile, os
src, out = sys.argv[1], sys.argv[2]; t = float(sys.argv[3]) if len(sys.argv) > 3 else 2.0
png = os.path.join(tempfile.mkdtemp(), "poster.png")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", src, "-frames:v", "1", png], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-loop", "1", "-i", png, "-filter_complex",
                "[1:v]scale2ref[p][v];[v][p]overlay=0:0:enable='lt(t,0.1)':shortest=1,format=yuv420p[o]",
                "-map", "[o]", "-map", "0:a?", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-c:a", "copy",
                "-movflags", "+faststart", out], check=True)
print("wrote", out)
