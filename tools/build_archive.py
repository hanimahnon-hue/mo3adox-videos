"""Vertical 1080x1920 short cut from REAL public-domain archive film.
Layout: series header + title on top, the film (4:3, 1080x810) in the middle, big subtitles below, source credit line.
usage: python3 build_archive.py <work folder> <out.mp4|stills> "<TITLE>"
<work folder> holds vo.wav + vo.json (from tts.py) and cuts.json:
  {"film": "/path/film.mp4", "credit": "Duck and Cover (1951), U.S. Federal Civil Defense Administration, public domain",
   "clips": [start_seconds_in_film_for_sentence_0, ...]   (one per sentence; a number, or [start, speed])
   "film_volume": 0.12}
Each sentence plays the film from its start for exactly as long as the sentence lasts (until the next one starts)."""
import sys, os, json, subprocess
from PIL import Image, ImageDraw
from build_short import base_layer, sub_layer, font, FW, FH, GOLD

FILM_W, FILM_H, FY = 1080, 810, 520

def layers(folder, title, credit, sents):
    base = base_layer(title)  # draws its own scene frame at y=600: repaint for the film area
    d = ImageDraw.Draw(base); d.rectangle([0, 560, FW, 1400], fill=(24, 18, 14))
    d.rectangle([0, FY - 14, FW, FY + FILM_H + 14], fill=(10, 8, 6)); d.rectangle([0, FY - 10, FW, FY - 6], fill=GOLD); d.rectangle([0, FY + FILM_H + 6, FW, FY + FILM_H + 10], fill=GOLD)
    f = font(30); tw = d.textlength("REAL ARCHIVE FOOTAGE", font=f); d.rectangle([FW - tw - 40, FY + 14, FW - 16, FY + 56], fill=(200, 30, 30))
    d.text((FW - tw - 28, FY + 16), "REAL ARCHIVE FOOTAGE", font=f, fill=(255, 255, 255))
    f2 = font(28); cw = d.textlength(credit, font=f2); d.text(((FW - cw) / 2, FH - 90), credit, font=f2, fill=(150, 140, 120))
    os.makedirs(f"{folder}/layers", exist_ok=True); base.save(f"{folder}/layers/base.png")
    for i, s in enumerate(sents): sub_layer(s["text"]).save(f"{folder}/layers/sub{i}.png")

def main():
    folder, out, title = sys.argv[1:4]
    cuts = json.load(open(f"{folder}/cuts.json")); sents = json.load(open(f"{folder}/vo.json"))
    assert len(cuts["clips"]) == len(sents), "one clip per sentence"
    DUR = sents[-1]["end"] + 1.3
    layers(folder, title, cuts["credit"], sents)
    if out == "stills":
        ts = [float(x) for x in sys.argv[4:]] or [s["start"] + .8 for s in sents]
        ims = []
        for t in ts:
            i = max(k for k, s in enumerate(sents) if t >= s["start"] - .01) if t >= sents[0]["start"] else 0
            c = cuts["clips"][i]; st = c[0] if isinstance(c, list) else c
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(st + t - sents[i]["start"]), "-i", cuts["film"], "-frames:v", "1", "-vf", f"scale={FILM_W}:{FILM_H}", "/tmp/_f.png"], check=True)
            im = Image.open(f"{folder}/layers/base.png").convert("RGB"); im.paste(Image.open("/tmp/_f.png").convert("RGB"), (0, FY))
            sb = Image.open(f"{folder}/layers/sub{i}.png"); im.paste(sb, (0, FY + FILM_H + 40), sb); ims.append(im.resize((270, 480)))
        sheet = Image.new("RGB", (270 * len(ims), 480))
        for k, im in enumerate(ims): sheet.paste(im, (k * 270, 0))
        sheet.save("stills.png"); print("wrote stills.png"); return
    # film segments
    inputs, fc, segs = ["-i", f"{folder}/layers/base.png", "-i", f"{folder}/vo.wav"], [], []
    bounds = [0.0] + [s["start"] for s in sents[1:]] + [DUR]
    for i, c in enumerate(cuts["clips"]):
        st, sp = (c if isinstance(c, list) else [c, 1.0]); L = bounds[i + 1] - bounds[i]
        inputs += ["-ss", f"{st:.3f}", "-t", f"{L * sp + .5:.3f}", "-i", cuts["film"]]
        k = 2 + i
        fc.append(f"[{k}:v]setpts=(PTS-STARTPTS)/{sp},trim=duration={L:.3f},setpts=PTS-STARTPTS,fps=30,scale={FILM_W}:{FILM_H}:flags=lanczos,setsar=1,"
                  f"unsharp=5:5:0.6,eq=contrast=1.08,noise=alls=6:allf=t,format=yuv420p[v{i}]")
        fc.append(f"[{k}:a]atrim=duration={L:.3f},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=mono[fa{i}]")
        segs.append(i)
    n = len(segs)
    fc.append("".join(f"[v{i}][fa{i}]" for i in segs) + f"concat=n={n}:v=1:a=1[film][filma]")
    sub_base = inputs.count("-i")
    for i in range(len(sents)): inputs += ["-loop", "1", "-t", f"{DUR:.2f}", "-i", f"{folder}/layers/sub{i}.png"]
    fc.append(f"[0:v]loop=-1:1,trim=duration={DUR:.2f},fps=30,format=rgba[bg]")
    fc.append(f"[bg][film]overlay=0:{FY}[o0]")
    last = "o0"
    for i, s in enumerate(sents):
        k = sub_base + i; nxt = f"o{i + 1}"
        fc.append(f"[{last}][{k}:v]overlay=0:{FY + FILM_H + 40}:enable='between(t,{max(0, s['start'] - .05):.2f},{s['end'] + .25:.2f})'[{nxt}]"); last = nxt
    fc.append(f"[{last}]fade=t=in:st=0:d=0.3,fade=t=out:st={DUR - 1:.2f}:d=1,format=yuv420p[vout]")
    fv = cuts.get("film_volume", .12)
    fc.append(f"[filma]volume={fv}[fa];[1:a]aresample=48000,volume=1.4[vo];[vo][fa]amix=inputs=2:duration=longest:normalize=0,loudnorm=I=-14:TP=-1.5[aout]")
    cmd = ["ffmpeg", "-v", "error", "-y"] + inputs + ["-filter_complex", ";".join(fc), "-map", "[vout]", "-map", "[aout]", "-t", f"{DUR:.2f}",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", out]
    subprocess.run(cmd, check=True); print("wrote", out)

if __name__ == "__main__": main()
