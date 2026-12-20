"""Facebook quiz card (1080x1350): question on top, pixel scene, A/B/C answer boxes, 'Comment A, B or C' footer.
usage (from tools/):  python3 photo/quiz.py spec.json out.png
spec: {"kicker": "QUICK QUIZ", "question": "Which country has the *most pyramids* in the world?",
       "options": ["Egypt", "Sudan", "Mexico"], "footer": "Comment A, B or C",
       "scene": "fn in photo/scenes.py (384x216 canvas; only y 64..192 is shown)"}"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from card import F, outlined, rich_wrap, scenes, BG, INK, YEL, WHITE, W, H
from PIL import Image, ImageDraw
COLS = [(230, 70, 70), (60, 140, 230), (70, 180, 90), (240, 170, 40)]

def make(spec, out):
    img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 120], fill=(200, 50, 60))
    for x in range(0, W, 24): d.rectangle([x, 110, x + 11, 120], fill=(255, 214, 70))
    k = spec.get("kicker", "QUICK QUIZ"); f = F(70); outlined(d, ((W - d.textlength(k, font=f)) / 2, 14), k, f, WHITE, 6)
    # question
    size = 70
    while True:
        f = F(size); lines = rich_wrap(d, spec["question"], f, W - 100); lh = int(size * 1.2)
        if len(lines) * lh <= 250 or size <= 40: break
        size -= 4
    y = 128 + (262 - len(lines) * lh) // 2
    for ln in lines:
        lw = d.textlength(" ".join(w for w, _ in ln), font=f); x = (W - lw) / 2
        for w, hl in ln: outlined(d, (x, y), w, f, YEL if hl else WHITE, 4); x += d.textlength(w + " ", font=f)
        y += lh
    # scene strip
    c = Image.new("RGBA", (384, 216), (0, 0, 0, 255)); getattr(scenes, spec["scene"])(c)
    c = c.resize((1152, 648), Image.NEAREST).crop((36, 192, 1116, 576)); img.paste(c.convert("RGB"), (0, 400))
    d.rectangle([0, 392, W, 400], fill=INK); d.rectangle([0, 784, W, 792], fill=INK)
    # options
    opts = spec["options"]; n = len(opts); top, bot = 812, 1186; gap = 16; bh = (bot - top - gap * (n - 1)) // n
    fo = F(min(64, int(bh * .55)))
    for i, o in enumerate(opts):
        y0 = top + i * (bh + gap); col = COLS[i]
        d.rounded_rectangle([40, y0, W - 40, y0 + bh], 18, fill=INK)
        d.rounded_rectangle([46, y0 + 6, W - 46, y0 + bh - 6], 14, fill=(245, 245, 240))
        d.rounded_rectangle([46, y0 + 6, 46 + bh - 12, y0 + bh - 6], 14, fill=col)
        L = "ABCD"[i]; lf = F(int(bh * .6)); bb = d.textbbox((0, 0), L, font=lf)
        outlined(d, (46 + (bh - 12 - (bb[2] - bb[0])) / 2 - bb[0], y0 + 6 + (bh - 12 - (bb[3] - bb[1])) / 2 - bb[1]), L, lf, WHITE, 3)
        bb = d.textbbox((0, 0), o, font=fo)
        d.text((46 + bh + 20, y0 + (bh - (bb[3] - bb[1])) / 2 - bb[1]), o, font=fo, fill=INK)
    d.rectangle([0, 1206, W, H], fill=INK)
    ft = spec.get("footer", "Comment A, B or C"); f = F(56); outlined(d, ((W - d.textlength(ft, font=f)) / 2, 1218), ft, f, YEL, 3)
    br = "MO3ADOX"; fb = F(30); d.text(((W - d.textlength(br, font=fb)) / 2, 1298), br, font=fb, fill=(150, 150, 180))
    img.save(out); print("wrote", out)

if __name__ == "__main__": make(json.load(open(sys.argv[1])), sys.argv[2])
