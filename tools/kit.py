"""Reusable pixel kit for 'History's Dumbest Moments'."""
import math, random, json
from PIL import Image, ImageDraw
from engine import *
from cast import K, R, dk, SKIN, SKIN_D, rabbit, fence, wheat

def after(T, t0, k=3): return (T - t0) * k if T > t0 else 0
def lt(c, k=40): return tuple(min(255, v + k) for v in c)

# ---------- generic person ----------
def person(d, x, y, pose="idle", frame=0, coat=(60, 80, 140), pants=(50, 50, 60), hat=None, hatc=(40, 40, 46), skin=SKIN,
           hair=(60, 40, 30), beard=None, item=None, dress=False):
    st = frame % 2
    if pose == "lie":
        R(d, x - 14, y - 6, x + 6, y - 1, coat); R(d, x + 6, y - 7, x + 13, y - 1, skin); d.point((x + 10, y - 5), fill=K); return
    run = pose in ("run", "walk")
    if dress: R(d, x - 6, y - 10, x + 6, y - 1, dk(coat, .85))
    else:
        a = (-2 if st else 1) if run else 0
        R(d, x - 4, y - 8, x - 1, y - 1 + a, pants); R(d, x + 1, y - 8, x + 4, y - 1 - a, pants)
        d.rectangle([x - 4, y - 1, x - 1, y], fill=(40, 30, 26)); d.rectangle([x + 1, y - 1, x + 4, y], fill=(40, 30, 26))
    R(d, x - 5, y - 18, x + 5, y - 8, coat)
    if pose in ("point", "fire"): R(d, x + 5, y - 17, x + 11, y - 15, coat); R(d, x - 7, y - 17, x - 6, y - 10, coat)
    elif pose in ("cheer", "shock"): R(d, x - 8, y - 26, x - 6, y - 17, coat); R(d, x + 6, y - 26, x + 8, y - 17, coat)
    elif pose == "carry": R(d, x - 8, y - 16, x + 8, y - 14, coat)
    else: R(d, x - 7, y - 17, x - 6, y - 10, coat); R(d, x + 6, y - 17, x + 7, y - 10, coat)
    R(d, x - 4, y - 26, x + 4, y - 19, skin)
    if pose == "shock": d.rectangle([x - 2, y - 24, x - 1, y - 23], fill=K); d.rectangle([x + 2, y - 24, x + 3, y - 23], fill=K); d.rectangle([x, y - 21, x + 1, y - 20], fill=K)
    else: d.point((x + 2, y - 23), fill=K); d.point((x - 1, y - 23), fill=K)
    if pose in ("cheer", "laugh"): d.line([x - 1, y - 21, x + 2, y - 21], fill=K)
    d.rectangle([x - 4, y - 27, x + 4, y - 26], fill=hair)
    if beard == "mustache": d.line([x - 2, y - 21, x + 3, y - 21], fill=hair)
    elif beard: d.rectangle([x - 4, y - 21, x + 4, y - 19], fill=hair)
    if hat == "top": R(d, x - 6, y - 28, x + 6, y - 27, hatc); R(d, x - 4, y - 36, x + 4, y - 28, hatc)
    elif hat == "bowler": R(d, x - 6, y - 28, x + 6, y - 27, hatc); R(d, x - 4, y - 32, x + 4, y - 28, hatc)
    elif hat == "bicorne": d.polygon([(x - 10, y - 27), (x, y - 33), (x + 10, y - 27)], fill=K); d.polygon([(x - 8, y - 28), (x, y - 32), (x + 8, y - 28)], fill=hatc); d.point((x, y - 30), fill=(200, 40, 40))
    elif hat == "cap": R(d, x - 4, y - 30, x + 4, y - 27, hatc); d.rectangle([x + 4, y - 28, x + 7, y - 27], fill=hatc)
    elif hat == "shako": R(d, x - 4, y - 34, x + 4, y - 27, hatc); d.point((x, y - 33), fill=(240, 200, 60))
    elif hat == "straw": d.rectangle([x - 8, y - 28, x + 8, y - 26], fill=K); d.rectangle([x - 7, y - 27, x + 7, y - 27], fill=hatc); R(d, x - 4, y - 31, x + 4, y - 28, hatc)
    elif hat == "bonnet": R(d, x - 5, y - 30, x + 5, y - 25, hatc)
    elif hat == "tricorn": d.polygon([(x - 8, y - 27), (x, y - 32), (x + 8, y - 27), (x, y - 29)], fill=hatc)
    if item == "rifle": d.line([x + 6, y - 22, x + 8, y - 4], fill=(90, 60, 40), width=2)
    elif item == "cane": d.line([x + 8, y - 12, x + 9, y], fill=K, width=1)
    elif item == "paper": R(d, x + 6, y - 20, x + 12, y - 12, (240, 236, 214))
    elif item == "stick": d.line([x + 7, y - 16, x + 14, y - 26], fill=(110, 80, 50), width=2)
    elif item == "telescope": d.line([x + 5, y - 22, x + 16, y - 30], fill=(150, 120, 60), width=3)
    elif item == "medal": d.point((x, y - 15), fill=(240, 200, 60)); d.point((x, y - 16), fill=(240, 200, 60))
    elif item == "tulip": d.line([x + 7, y - 14, x + 7, y - 22], fill=(60, 140, 60)); R(d, x + 5, y - 27, x + 9, y - 23, (220, 50, 70), False)

def P(fn_kwargs):  # build a sprite fn from person kwargs
    return lambda d, x, y, pose="idle", frame=0: person(d, x, y, pose, frame, **fn_kwargs)

# ---------- animals ----------
def pig(d, x, y, pose="idle", frame=0):
    c = (240, 160, 170); st = frame % 2 if pose == "run" else 0
    for a in (-6, -2, 3, 7): d.line([x + a, y - 4, x + a + (st if a % 2 else -st), y], fill=K, width=2)
    d.ellipse([x - 10, y - 14, x + 9, y - 3], fill=K); d.ellipse([x - 9, y - 13, x + 8, y - 4], fill=c)
    R(d, x + 7, y - 13, x + 13, y - 6, c); R(d, x + 12, y - 11, x + 15, y - 8, dk(c, .85)); d.point((x + 9, y - 11), fill=K)
    d.polygon([(x + 7, y - 13), (x + 9, y - 17), (x + 11, y - 13)], fill=dk(c, .8)); d.arc([x - 14, y - 14, x - 8, y - 8], 0, 270, fill=dk(c, .7))
    if pose == "dead": d.line([x + 8, y - 12, x + 10, y - 10], fill=K); d.line([x + 10, y - 12, x + 8, y - 10], fill=K)
def sheep(d, x, y, pose="idle", frame=0):
    for a in (-5, -1, 3, 6): d.line([x + a, y - 4, x + a, y], fill=K, width=2)
    d.ellipse([x - 9, y - 14, x + 8, y - 3], fill=K); d.ellipse([x - 8, y - 13, x + 7, y - 4], fill=(240, 240, 232)); R(d, x + 6, y - 13, x + 11, y - 7, (60, 56, 56))
def batman(d, x, y, pose="idle", frame=0):
    f = frame % 2; w = (150, 110, 90)
    d.polygon([(x - 2, y - 20), (x - 18, y - 28 + f * 8), (x - 12, y - 14)], fill=w); d.polygon([(x + 2, y - 20), (x + 18, y - 28 + f * 8), (x + 12, y - 14)], fill=w)
    R(d, x - 3, y - 20, x + 3, y - 8, (170, 120, 90)); R(d, x - 3, y - 27, x + 3, y - 21, (210, 160, 120)); d.point((x - 1, y - 25), fill=K); d.point((x + 1, y - 25), fill=K)
    d.line([x - 2, y - 8, x - 2, y - 2], fill=K); d.line([x + 2, y - 8, x + 2, y - 2], fill=K)
def unicorn(d, x, y, pose="idle", frame=0):
    c = (210, 200, 160)
    for a in (-6, -2, 4, 8): d.line([x + a, y - 7, x + a, y], fill=K, width=2)
    R(d, x - 8, y - 13, x + 8, y - 6, c); R(d, x + 7, y - 19, x + 12, y - 12, c); d.line([x + 11, y - 19, x + 14, y - 25], fill=(240, 220, 120), width=2); d.point((x + 10, y - 17), fill=K)
def beaver(d, x, y, pose="idle", frame=0):
    c = (130, 90, 60); R(d, x - 4, y - 16, x + 4, y - 2, c); R(d, x - 3, y - 22, x + 4, y - 16, c); d.point((x + 2, y - 20), fill=K)
    d.rectangle([x + 1, y - 17, x + 2, y - 15], fill=(250, 250, 240)); R(d, x - 9, y - 4, x - 4, y, (90, 60, 40)); d.line([x - 2, y - 2, x - 2, y], fill=K); d.line([x + 2, y - 2, x + 2, y], fill=K)

# ---------- props ----------
def eiffel(d, x, y, h=150, col=(120, 90, 70)):
    for s in (-1, 1):
        d.polygon([(x + s * h * .36, y), (x + s * h * .26, y), (x + s * h * .05, y - h * .62), (x + s * h * .09, y - h * .62)], fill=col)
        d.line([x + s * h * .32, y, x + s * h * .06, y - h * .62], fill=K)
    d.rectangle([x - h * .22, y - h * .32, x + h * .22, y - h * .29], fill=dk(col))
    d.arc([x - h * .2, y - h * .26, x + h * .2, y + h * .1], 180, 360, fill=K, width=2)
    d.rectangle([x - h * .13, y - h * .64, x + h * .13, y - h * .61], fill=dk(col))
    d.polygon([(x - h * .06, y - h * .62), (x + h * .06, y - h * .62), (x + 2, y - h), (x - 2, y - h)], fill=col); d.line([x, y - h, x, y - h - 8], fill=K)
def limo(d, x, y, frame=0, col=(30, 30, 40)):
    R(d, x - 30, y - 14, x + 30, y - 5, col); R(d, x - 14, y - 22, x + 14, y - 14, col); R(d, x - 11, y - 20, x - 1, y - 15, (150, 190, 220)); R(d, x + 2, y - 20, x + 11, y - 15, (150, 190, 220))
    for wx in (x - 18, x + 18): d.ellipse([wx - 6, y - 10, wx + 6, y + 2], fill=K); d.ellipse([wx - 3, y - 7, wx + 3, y - 1], fill=(200, 200, 200))
    d.rectangle([x + 28, y - 12, x + 31, y - 10], fill=(250, 230, 150))
def carriage(d, x, y, col=(30, 60, 50)):
    R(d, x - 24, y - 30, x + 20, y - 8, col); R(d, x - 18, y - 26, x - 4, y - 16, (150, 190, 220)); R(d, x + 2, y - 26, x + 14, y - 16, (150, 190, 220))
    d.rectangle([x - 26, y - 32, x + 22, y - 30], fill=(220, 180, 60))
    for wx in (x - 16, x + 12): d.ellipse([wx - 8, y - 14, wx + 8, y + 2], fill=K); d.ellipse([wx - 6, y - 12, wx + 6, y], fill=(150, 100, 50)); d.line([wx - 6, y - 6, wx + 6, y - 6], fill=K)
def cage(d, x, y, open_=0):
    R(d, x - 8, y - 12, x + 8, y, (160, 120, 70)); [d.line([x + k, y - 12, x + k, y], fill=K) for k in (-4, 0, 4)]
    if open_: d.rectangle([x - 8, y - 12, x + 8, y - 11 + int(10 * (1 - open_))], fill=(160, 120, 70))
def warship(d, x, y, frame=0):
    d.polygon([(x - 50, y - 12), (x + 50, y - 12), (x + 40, y), (x - 44, y)], fill=K); d.polygon([(x - 48, y - 11), (x + 48, y - 11), (x + 39, y - 1), (x - 43, y - 1)], fill=(60, 50, 50))
    d.line([x - 40, y - 7, x + 40, y - 7], fill=(230, 220, 180))
    for k in range(-34, 40, 10): d.rectangle([x + k, y - 6, x + k + 3, y - 4], fill=K)
    for mx in (-20, 15):
        d.line([x + mx, y - 12, x + mx, y - 60], fill=K, width=2)
        for h_ in (-50, -32): d.polygon([(x + mx - 12, y + h_), (x + mx + 12, y + h_), (x + mx + 10, y + h_ + 14), (x + mx - 10, y + h_ + 14)], fill=(236, 230, 214))
    d.rectangle([x + 15, y - 66, x + 25, y - 61], fill=(200, 40, 40))
def flag(d, x, y, kind="us"):
    d.line([x, y, x, y - 40], fill=K, width=2)
    if kind == "us":
        d.rectangle([x + 1, y - 40, x + 22, y - 28], fill=(236, 236, 236))
        for k in range(0, 12, 3): d.line([x + 1, y - 40 + k, x + 22, y - 40 + k], fill=(200, 40, 40))
        d.rectangle([x + 1, y - 40, x + 9, y - 34], fill=(40, 60, 140))
    else:
        d.rectangle([x + 1, y - 40, x + 22, y - 28], fill=(40, 60, 140)); d.line([x + 1, y - 40, x + 22, y - 28], fill=(236, 236, 236), width=2); d.line([x + 1, y - 28, x + 22, y - 40], fill=(236, 236, 236), width=2)
        d.line([x + 11, y - 40, x + 11, y - 28], fill=(200, 40, 40), width=2); d.line([x + 1, y - 34, x + 22, y - 34], fill=(200, 40, 40), width=2)
def tent(d, x, y, col=(236, 226, 196)):
    d.polygon([(x - 17, y), (x, y - 22), (x + 17, y)], fill=K); d.polygon([(x - 15, y - 1), (x, y - 20), (x + 15, y - 1)], fill=col); d.polygon([(x - 3, y - 1), (x, y - 10), (x + 3, y - 1)], fill=(50, 40, 40))
def oldcar(d, x, y, frame=0, col=(140, 40, 40)):
    R(d, x - 22, y - 14, x + 18, y - 7, col); R(d, x - 18, y - 22, x - 2, y - 14, col, False); d.line([x - 18, y - 22, x - 2, y - 22], fill=K)
    for wx in (x - 14, x + 12): d.ellipse([wx - 7, y - 12, wx + 7, y + 2], fill=K); d.ellipse([wx - 5, y - 10, wx + 5, y], fill=(220, 210, 190)); d.line([wx, y - 10, wx, y], fill=K) if frame % 2 else d.line([wx - 5, y - 5, wx + 5, y - 5], fill=K)
def tree(d, x, y, fruit=None):
    R(d, x - 3, y - 20, x + 3, y, (110, 76, 44)); d.ellipse([x - 20, y - 50, x + 20, y - 14], fill=K); d.ellipse([x - 19, y - 49, x + 19, y - 15], fill=(80, 150, 70))
    if fruit:
        for k in range(6):
            r = random.Random(k); fx, fy = x - 14 + r.random() * 26, y - 44 + r.random() * 24; d.ellipse([fx, fy, fx + 3, fy + 3], fill=fruit)
def tulip(d, x, y, col=(220, 50, 70), stripe=False, h=16):
    d.line([x, y, x, y - h], fill=(60, 140, 60)); d.line([x, y - 4, x - 4, y - 9], fill=(60, 140, 60))
    d.polygon([(x - 4, y - h), (x - 4, y - h - 7), (x - 1, y - h - 4), (x, y - h - 8), (x + 1, y - h - 4), (x + 4, y - h - 7), (x + 4, y - h)], fill=col)
    if stripe: d.line([x - 2, y - h - 5, x - 2, y - h], fill=(250, 250, 250)); d.line([x + 2, y - h - 5, x + 2, y - h], fill=(250, 250, 250))
def bulb(d, x, y, s=1):
    d.ellipse([x - 6 * s, y - 10 * s, x + 6 * s, y], fill=K); d.ellipse([x - 5 * s, y - 9 * s, x + 5 * s, y - 1 * s], fill=(200, 160, 110)); d.line([x, y - 10 * s, x, y - 14 * s], fill=(150, 120, 80))
def coins(d, x, y, n=3):
    for k in range(n): d.ellipse([x - 6 + k * 3, y - 4 - k * 3, x + 6 + k * 3, y + 2 - k * 3], fill=K); d.ellipse([x - 5 + k * 3, y - 3 - k * 3, x + 5 + k * 3, y + 1 - k * 3], fill=(240, 200, 70))
def paperdoc(d, x, y, title="OFFICIAL", stamp=True):
    R(d, x - 26, y - 34, x + 26, y, (240, 236, 214)); d.text((x - d.textlength(title, font=F8) / 2, y - 32), title, font=F8, fill=(40, 40, 60))
    for k in range(4): d.line([x - 20, y - 20 + k * 5, x + 20, y - 20 + k * 5], fill=(170, 170, 170))
    if stamp: d.ellipse([x + 8, y - 14, x + 22, y], outline=(200, 40, 40), width=2)
def news(d, x, y, head, pop, name="DAILY NEWS"):
    if pop <= 0.05: return
    p = ease(pop); yy = y + (1 - p) * 12
    d.rectangle([x - 52, yy - 30, x + 52, yy + 30], fill=K); d.rectangle([x - 51, yy - 29, x + 51, yy + 29], fill=(236, 230, 214))
    d.text((x - d.textlength(name, font=F8) / 2, yy - 27), name, font=F8, fill=(60, 60, 60)); d.line([x - 46, yy - 17, x + 46, yy - 17], fill=(80, 80, 80))
    for k, line in enumerate(head.split("\n")):
        tw = d.textlength(line, font=F8); d.text((x - tw / 2, yy - 12 + k * 10), line, font=F8, fill=(20, 20, 20))
    for k in range(2): d.line([x - 44, yy + 18 + k * 4, x + 44, yy + 18 + k * 4], fill=(170, 170, 170))
def counter(d, val, label, y=12, col=(255, 214, 70), prefix="", suffix=""):
    caption(d, f"{prefix}{val:,}{suffix}", 1, y=y, col=col, font=F20)
    tw = d.textlength(label, font=F8); d.text((W / 2 - tw / 2, y + 26), label, font=F8, fill=(255, 255, 255))

# ---------- backgrounds ----------
def outdoor(img, T, camx=0, mood="day", ground=(88, 176, 64), gtop=None, gy=176, hills=True):
    backdrop(img, mood, camx, T) if hills else img.alpha_composite(SKIES[mood])
    d = ImageDraw.Draw(img); g2 = dk(ground, .82)
    d.rectangle([0, gy, W, H], fill=ground); d.rectangle([0, gy, W, gy + 2], fill=gtop or lt(ground, 30))
    for i in range(45): x = (i * 47 - camx) % (W + 20) - 10; yy = gy + 6 + (i * 31) % 32; d.line([x, yy, x + 3, yy], fill=g2)
    return d
GRASS_C, DIRT_C, ROAD_C, SAND_C = (88, 176, 64), (196, 140, 90), (186, 160, 120), (232, 206, 140)
def city(img, T, camx=0, mood="day", gy=176):
    img.alpha_composite(SKIES[mood]); d = ImageDraw.Draw(img)
    cols = [(220, 200, 170), (200, 180, 160), (230, 214, 190), (190, 170, 150)]
    for i in range(10):
        x = i * 60 - (camx * .5) % 60 - 30; h_ = 70 + (i * 37) % 40; c = cols[i % 4]
        d.rectangle([x, gy - h_, x + 56, gy], fill=K); d.rectangle([x + 1, gy - h_ + 1, x + 55, gy], fill=c)
        d.polygon([(x - 2, gy - h_), (x + 28, gy - h_ - 14), (x + 58, gy - h_)], fill=(70, 80, 100))
        for wy in range(gy - h_ + 10, gy - 14, 16):
            for wx in (x + 8, x + 24, x + 40): d.rectangle([wx, wy, wx + 7, wy + 9], fill=(60, 70, 90) if mood != "night" else (250, 220, 130))
    d.rectangle([0, gy, W, H], fill=(120, 116, 112)); d.rectangle([0, gy, W, gy + 3], fill=(160, 156, 150))
    for x in range(0, W, 20): d.line([x - camx % 20, gy + 14, x - camx % 20 + 10, gy + 14], fill=(200, 200, 190))
    return d
def room(img, wall=(120, 70, 60), floor=(110, 70, 40), stripe=True):
    d = ImageDraw.Draw(img); d.rectangle([0, 0, W, H], fill=wall)
    if stripe:
        for x in range(0, W, 16): d.line([x, 0, x, 150], fill=dk(wall, .9))
    d.rectangle([0, 150, W, H], fill=floor); d.rectangle([0, 150, W, 153], fill=K)
    for x in range(0, W, 40): d.line([x, 153, x - 20, H], fill=dk(floor, .85))
    return d
def window(d, x, y, w=60, h=50, night=False):
    R(d, x, y, x + w, y + h, (30, 40, 80) if night else (160, 200, 236)); d.line([x + w / 2, y, x + w / 2, y + h], fill=K); d.line([x, y + h / 2, x + w, y + h / 2], fill=K)
    if night: d.ellipse([x + 8, y + 6, x + 18, y + 16], fill=(240, 236, 200))
def desk(d, x, y, w=120):
    R(d, x - w // 2, y - 20, x + w // 2, y - 14, (120, 80, 50)); R(d, x - w // 2 + 4, y - 14, x - w // 2 + 10, y, (100, 66, 40)); R(d, x + w // 2 - 10, y - 14, x + w // 2 - 4, y, (100, 66, 40))
def parch(img):
    d = ImageDraw.Draw(img); d.rectangle([0, 0, W, H], fill=(60, 40, 30)); d.rectangle([20, 12, W - 20, H - 12], fill=(30, 20, 16)); d.rectangle([22, 14, W - 22, H - 14], fill=(228, 206, 160))
    for i in range(300): r = random.Random(i); d.point((r.uniform(22, W - 22), r.uniform(14, H - 14)), fill=(206, 182, 136))
    return d
def dark(img, col=(30, 26, 38)):
    d = ImageDraw.Draw(img); d.rectangle([0, 0, W, H], fill=col); return d
def space(img, T, moon=(220, 220, 200), mx=192, my=100, r=70):
    d = ImageDraw.Draw(img); img.alpha_composite(SKIES["night"]); d = ImageDraw.Draw(img)
    for x, y, b in STARS: d.point((x, y), fill=(255, 255, 220))
    d.ellipse([mx - r - 1, my - r - 1, mx + r + 1, my + r + 1], fill=K); d.ellipse([mx - r, my - r, mx + r, my + r], fill=moon)
    for k in range(6): rr = random.Random(k); cx, cy, cr = mx + rr.uniform(-.6, .6) * r, my + rr.uniform(-.6, .6) * r, rr.uniform(5, 12); d.ellipse([cx - cr, cy - cr, cx + cr, cy + cr], fill=dk(moon, .85))
    return d
def sea(img, T, camx=0, mood="day", sy=150):
    backdrop(img, mood, camx, T); d = ImageDraw.Draw(img)
    d.rectangle([0, sy, W, H], fill=(50, 110, 190))
    for yy in range(sy + 4, H, 6):
        for xx in range(0, W, 14): d.line([(xx + yy * 3 + int(T * 8)) % (W + 14) - 7, yy, (xx + yy * 3 + int(T * 8)) % (W + 14) - 2, yy], fill=(100, 160, 225))
    return d

# ---------- tiny scene DSL ----------
class Ep:
    def __init__(self, folder):
        self.TS = [x["start"] for x in json.load(open(f"{folder}/vo.json"))]; self.TE = [x["end"] for x in json.load(open(f"{folder}/vo.json"))]
        self.DUR = self.TE[-1] + 1.6; self.scenes = []; self.pops = []; self.thuds = []
    def at(self, i, dt=0): return self.TS[i] + dt
    def scene(self, i):
        def deco(fn): self.scenes.append((0.0 if not self.scenes else self.TS[i] - .1, fn)); return fn
        return deco

import engine as _eng
def put(img, fn, pose, *a, **k):
    """put(img, fn, pose, x, y, ...) or put(img, fn, pose, frame, x, y, ...)."""
    if len(a) == 2: fr = k.pop("fr", 0); x, y = a
    else: fr, x, y = a[:3]; k.pop("fr", None)
    _eng.put(img, fn, pose, fr, x, y, **k)
