"""Daily photo post card (1080x1350, 4:5) in the Mo3adox pixel style.
usage (from tools/):  python3 photo/card.py spec.json out.png
spec: {"kicker": "DID YOU KNOW?", "fact": "Oxford University is older than the *Aztec Empire*.",
       "sub": "small line under the fact (optional)", "footer": "Did you know this? YES or NO",
       "scene": "name of a function in photo/scenes.py (draws on a 384x216 kit canvas)"}
Words wrapped in *stars* are drawn yellow."""
import sys, os, json, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from PIL import Image, ImageDraw, ImageFont
import kit, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
scenes = importlib.import_module("scenes")
FONT = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
if not os.path.exists(FONT): FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def F(n): return ImageFont.truetype(FONT, n)
BG, INK, YEL, WHITE, RED = (30, 30, 50), (16, 14, 24), (255, 214, 70), (250, 250, 245), (255, 90, 80)
W, H = 1080, 1350

def outlined(d, xy, text, font, fill, o=5):
    x, y = xy
    for ox in range(-o, o + 1, 2):
        for oy in range(-o, o + 2, 2): d.text((x + ox, y + oy), text, font=font, fill=INK)
    d.text((x, y), text, font=font, fill=fill)

def rich_wrap(d, text, font, maxw):
    toks = [(w.strip("*"), w.startswith("*") or w.endswith("*")) for w in re.findall(r"\*[^*]+\*|\S+", text)]
    words = []
    for t, hl in toks:
        for w in t.split(): words.append((w, hl))
    lines, cur = [], []
    for w, hl in words:
        test = " ".join(x for x, _ in cur + [(w, hl)])
        if cur and d.textlength(test, font=font) > maxw: lines.append(cur); cur = []
        cur.append((w, hl))
    if cur: lines.append(cur)
    return lines

def make(spec, out):
    img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img)
    # scene (384x216 kit canvas -> x3, cropped to 1080 wide)
    c = Image.new("RGBA", (384, 216), (0, 0, 0, 255)); getattr(scenes, spec["scene"])(c)
    c = c.resize((1152, 648), Image.NEAREST).crop((36, 0, 1116, 648)); img.paste(c.convert("RGB"), (0, 150))
    d.rectangle([0, 790, W, 798], fill=INK); d.rectangle([0, 142, W, 150], fill=INK)
    # header band
    d.rectangle([0, 0, W, 142], fill=(60, 120, 170))
    for x in range(0, W, 24): d.rectangle([x, 130, x + 11, 142], fill=(88, 176, 64))
    k = spec.get("kicker", "DID YOU KNOW?"); f = F(78); tw = d.textlength(k, font=f)
    outlined(d, ((W - tw) / 2, 18), k, f, YEL, 6)
    # fact text: shrink until it fits
    size = 76
    while True:
        f = F(size); lines = rich_wrap(d, spec["fact"], f, W - 120); lh = int(size * 1.22)
        sub = spec.get("sub"); fs = F(max(30, int(size * .5)))
        sublines = [" ".join(w for w, _ in l) for l in rich_wrap(d, sub, fs, W - 120)] if sub else []
        total = len(lines) * lh + len(sublines) * int(fs.size * 1.3) + (12 if sub else 0)
        if total <= 380 or size <= 40: break
        size -= 4
    y = 800 + (400 - total) // 2
    for ln in lines:
        lw = d.textlength(" ".join(w for w, _ in ln), font=f); x = (W - lw) / 2
        for w, hl in ln:
            outlined(d, (x, y), w, f, YEL if hl else WHITE, 4); x += d.textlength(w + " ", font=f)
        y += lh
    y += 12
    for sl in sublines:
        sw = d.textlength(sl, font=fs); d.text(((W - sw) / 2, y), sl, font=fs, fill=(190, 200, 230)); y += int(fs.size * 1.3)
    # footer
    d.rectangle([0, 1200, W, H], fill=INK)
    ft = spec.get("footer", "Did you know this? YES or NO"); f = F(48); tw = d.textlength(ft, font=f)
    outlined(d, ((W - tw) / 2, 1222), ft, f, YEL, 3)
    br = "MO3ADOX"; fb = F(30); d.text(((W - d.textlength(br, font=fb)) / 2, 1296), br, font=fb, fill=(150, 150, 180))
    img.save(out); print("wrote", out)

if __name__ == "__main__": make(json.load(open(sys.argv[1])), sys.argv[2])
