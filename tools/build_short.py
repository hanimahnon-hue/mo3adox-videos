"""Vertical 1080x1920 short from a pixel episode (384x216 scenes).
Layout: series header + title on top, the scene x3 in the middle, the spoken sentence as big subtitles below.
usage (from tools/, episodes on PYTHONPATH):
  python3 build_short.py <module> <work folder> <out.mp4> "<TITLE>"            -> mp4
  python3 build_short.py <module> <work folder> stills "<TITLE>" 2 10 30       -> stills.png"""
import sys, importlib, subprocess, os, json, random
from PIL import Image, ImageDraw, ImageFont, ImageOps
import engine
from engine import W, H, FPS

SERIES = "WHAT LIFE WAS LIKE"
FW, FH, S = 1080, 1920, 3
SY = 600                       # top of the scene
ANTON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "geo", "fonts", "Anton-Regular.ttf")
BG, GOLD, CREAM = (24, 18, 14), (255, 206, 80), (246, 236, 214)

def font(n): return ImageFont.truetype(ANTON, n)

def base_layer(title):
    im = Image.new("RGB", (FW, FH), BG); d = ImageDraw.Draw(im)
    rng = random.Random(3)
    for _ in range(2500):  # film grain / old paper speckle
        x, y = rng.randrange(FW), rng.randrange(FH); c = rng.randint(30, 44); d.point((x, y), fill=(c, c - 6, c - 12))
    f1, f2 = font(54), font(118 if len(title) <= 14 else 92)
    for txt, f, y, col in ((SERIES, f1, 250, GOLD), (title, f2, 330, CREAM)):
        tw = d.textlength(txt, font=f); x = (FW - tw) / 2
        for ox, oy in ((-4, 0), (4, 0), (0, -4), (0, 6), (4, 6), (-4, 6)): d.text((x + ox, y + oy), txt, font=f, fill=(0, 0, 0))
        d.text((x, y), txt, font=f, fill=col)
    d.rectangle([60, 318, FW - 60, 322], fill=GOLD)
    # frame around the scene
    d.rectangle([0, SY - 14, FW, SY + H * S + 14], fill=(10, 8, 6)); d.rectangle([0, SY - 10, FW, SY - 6], fill=GOLD); d.rectangle([0, SY + H * S + 6, FW, SY + H * S + 10], fill=GOLD)
    return im

def wrap(d, text, f, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: lines.append(cur); cur = w
    return lines + [cur]

def sub_layer(text):
    im = Image.new("RGBA", (FW, 560), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = font(78)
    lines = wrap(d, text.upper(), f, FW - 140)
    for i, ln in enumerate(lines[:4]):
        tw = d.textlength(ln, font=f); x, y = (FW - tw) / 2, 30 + i * 100
        for ox in range(-5, 6, 5):
            for oy in range(-5, 8, 4): d.text((x + ox, y + oy), ln, font=f, fill=(0, 0, 0, 255))
        d.text((x, y), ln, font=f, fill=CREAM if i % 2 == 0 else GOLD)
    return im

def make(mod, folder, title):
    E = importlib.import_module(mod).E
    sents = json.load(open(f"{folder}/vo.json")); base = base_layer(title)
    subs = [sub_layer(s["text"]) for s in sents]
    SC = E.scenes
    photos = []  # E.photos = [(t0, t1, path, credit)]: real public-domain archive photo shown full-size in the scene area
    for t0, t1, path, credit in getattr(E, "photos", []):
        ph = Image.open(path); ph = ImageOps.exif_transpose(ph).convert("L"); ph = ImageOps.colorize(ph, (30, 22, 14), (246, 232, 200))
        ph = ImageOps.fit(ph, (FW, H * S), Image.LANCZOS); dd = ImageDraw.Draw(ph); f = font(34)
        dd.rectangle([0, H * S - 50, FW, H * S], fill=(0, 0, 0)); dd.text((20, H * S - 46), "REAL PHOTO  |  " + credit, font=f, fill=GOLD)
        photos.append((t0, t1, ph))
    def frame(n):
        T = n / FPS
        idx = max(i for i, (s, _) in enumerate(SC) if T >= s); s0, fn = SC[idx]
        random.seed(n); sc = Image.new("RGBA", (W, H), (0, 0, 0, 255)); fn(sc, T - s0, T)
        sc = sc.convert("RGB").resize((W * S, H * S), Image.NEAREST).crop(((W * S - FW) // 2, 0, (W * S - FW) // 2 + FW, H * S))
        for t0, t1, ph in photos:
            if t0 <= T < t1: sc = ph
        out = base.copy(); out.paste(sc, (0, SY))
        si = max([i for i, s in enumerate(sents) if T >= s["start"] - .05] or [0])
        if T <= sents[si]["end"] + .25: out.paste(subs[si], (0, SY + H * S + 50), subs[si])
        a = 0
        if T < .3: a = 1 - T / .3
        if E.DUR - T < 1.0: a = max(a, 1 - (E.DUR - T) / 1.0)
        if a > 0: out = Image.blend(out, Image.new("RGB", (FW, FH)), min(1, a))
        return out
    return E, frame

if __name__ == "__main__":
    mod, folder, out, title = sys.argv[1:5]
    E, frame = make(mod, folder, title)
    if out == "stills":
        ts = [float(x) for x in sys.argv[5:]]; ims = [frame(int(t * FPS)).resize((270, 480)) for t in ts]
        sheet = Image.new("RGB", (270 * len(ims), 480))
        for i, im in enumerate(ims): sheet.paste(im, (i * 270, 0))
        sheet.save("stills.png"); print("wrote stills.png"); sys.exit()
    from audio import Track
    tr = Track(E.DUR); n = len(E.TS)
    tr.loop(0, E.TS[n // 2], bpm=96, mel=[392, 0, 330, 392, 440, 0, 392, 330], bass=[98, 98, 110, 87], drum=.03)
    tr.loop(E.TS[n // 2], E.DUR, bpm=104, mel=[440, 0, 523, 440, 392, 0, 330, 392], bass=[110, 110, 98, 87], drum=.035)
    for t in E.pops: tr.pop(t)
    for t in E.thuds: tr.thud(t)
    tr.save(f"{folder}/music.wav")
    N = int(E.DUR * FPS)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{FW}x{FH}", "-r", str(FPS), "-i", "-",
                          "-i", f"{folder}/vo.wav", "-i", f"{folder}/music.wav",
                          "-filter_complex", "[2:a]volume=0.45[m];[1:a]volume=1.4[v];[v][m]amix=inputs=2:duration=longest:normalize=0,loudnorm=I=-14:TP=-1.5[a]",
                          "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for k in range(N): p.stdin.write(frame(k).tobytes())
    p.stdin.close(); p.wait(); print("wrote", out, N, "frames")
