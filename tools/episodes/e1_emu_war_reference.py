import math, random, sys, json
from PIL import Image, ImageDraw
from engine import *
from cast import *
TS = [x["start"] for x in json.load(open("vo.json"))]
DUR = 140.2
def after(T, t0, k=3): return (T - t0) * k if T > t0 else 0
def at(i, dt=0): return TS[i] + dt

DIRT, DIRT_D, DIRT_L = (196, 120, 70), (160, 92, 56), (220, 150, 90)
def outback(img, T, camx=0, mood="day", gy=176):
    backdrop(img, mood, camx, T); d = ImageDraw.Draw(img)
    d.rectangle([0, gy, W, H], fill=DIRT); d.rectangle([0, gy, W, gy + 2], fill=DIRT_L)
    for i in range(50):
        x = (i * 47 - camx) % (W + 20) - 10; y = gy + 5 + (i * 31) % 34; d.line([x, y, x + 3, y], fill=DIRT_D)
    for i in range(6):
        x = (i * 83 - camx * .6) % (W + 40) - 20; d.line([x, gy, x - 2, gy - 6], fill=(110, 140, 70)); d.line([x, gy, x + 3, gy - 5], fill=(110, 140, 70))
    return d

def field(img, T, camx=0, n=40, eaten=0.0, gy=176):
    d = outback(img, T, camx, gy=gy)
    for i in range(n):
        if (i * 37) % 100 < eaten * 100: continue
        x = (i * 9 - camx) % (W + 10); wheat(d, x, gy + 4 + (i % 3) * 6, 14, int(2 * math.sin(T * 2 + i)))
    return d

def P(img, fn, pose, x, y, s=1, flip=False, rot=0, fr=0, tint=None): put(img, fn, pose, fr, x, y, s=s, flip=flip, rot=rot, tint=tint)

def counter(d, x, y, val, label, col=(255, 214, 70)):
    caption(d, f"{val:,}", 1, y=y, col=col, font=F20)
    tw = d.textlength(label, font=F8); d.text((x - tw / 2, y + 26), label, font=F8, fill=(255, 255, 255))

def news(d, x, y, head, pop, rot=0):
    if pop <= 0.05: return
    p = ease(pop); yy = y + (1 - p) * 12
    d.rectangle([x - 50, yy - 30, x + 50, yy + 30], fill=K); d.rectangle([x - 49, yy - 29, x + 49, yy + 29], fill=(236, 230, 214))
    d.text((x - 44, yy - 27), "DAILY NEWS", font=F8, fill=(60, 60, 60)); d.line([x - 46, yy - 17, x + 46, yy - 17], fill=(80, 80, 80))
    for k, line in enumerate(head.split("\n")):
        tw = d.textlength(line, font=F8); d.text((x - tw / 2, yy - 12 + k * 10), line, font=F8, fill=(20, 20, 20))
    for k in range(3): d.line([x - 44, yy + 14 + k * 4, x + 44, yy + 14 + k * 4], fill=(170, 170, 170))

# ---------------- scenes ----------------
def s_army(img, t, T):
    camx = t * 25; d = outback(img, T, camx)
    for k in range(3): P(img, trooper if k else meredith, "walk", 120 + k * 26, 186, fr=int(T * 5) + k)
    put_prop(img, lambda dd: lewis_gun(dd, 14, 20), 40, 24, 205, 188, ax=14, ay=20)
    d = ImageDraw.Draw(img); caption(d, "1932", after(T, 0.3), y=24, font=F20); tag(d, 192, 70, "THE AUSTRALIAN ARMY", "plain", after(T, 1.2))

def s_enemy(img, t, T):
    d = outback(img, T, 0)
    P(img, emu, "idle", 192, 190, s=3, fr=int(T * 2))
    d = ImageDraw.Draw(img); caption(d, "THEIR ENEMY? BIRDS.", after(T, at(1)), y=16)

def s_title(img, t, T):
    d = outback(img, T, t * 10, mood="dawn")
    for k in range(5): P(img, emu, "idle", 40 + k * 75, 196, s=1, fr=int(T * 2) + k)
    d = ImageDraw.Draw(img)
    caption(d, "THE GREAT EMU WAR", after(T, at(2, .3)), y=40, font=F20)
    tag(d, 192, 100, "SPOILER: THE BIRDS WON", "bad", after(T, at(2, 3.0)))

def aus_map(img, T, wa=0):
    d = ImageDraw.Draw(img); d.rectangle([0, 0, W, H], fill=(60, 40, 30)); d.rectangle([20, 12, W - 20, H - 12], fill=(30, 20, 16)); d.rectangle([22, 14, W - 22, H - 14], fill=(228, 206, 160))
    for i in range(300): r = random.Random(i); d.point((r.uniform(22, W - 22), r.uniform(14, H - 14)), fill=(206, 182, 136))
    aus = [(100, 90), (140, 60), (180, 70), (205, 40), (225, 70), (250, 60), (270, 90), (285, 130), (260, 175), (220, 182), (190, 165), (150, 170), (110, 160), (92, 125)]
    d.polygon(aus, fill=(214, 170, 110), outline=K)
    if wa:
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        od.polygon([(100, 90), (140, 60), (180, 70), (180, 168), (150, 170), (110, 160), (92, 125)], fill=(60, 150, 90, int(140 * ease(wa)))); img.alpha_composite(ov)
    return ImageDraw.Draw(img)

def s_veterans(img, t, T):
    if t < 3.2:
        d = aus_map(img, T, wa=(T - at(3, 1.5)) * 2); tag(d, 140, 120, "WESTERN AUSTRALIA", "done", after(T, at(3, 1.8)))
        caption(d, "AFTER WORLD WAR ONE", after(T, at(3)), y=18)
    else:
        d = outback(img, T, t * 8)
        for k in range(4): P(img, trooper if k % 2 else farmer, "walk", 80 + k * 60, 186, fr=int(T * 5) + k)
        d = ImageDraw.Draw(img); tag(d, 192, 60, "VETERANS -> FARMERS", "done", after(T, at(3, 3.4)))

def s_wheat(img, t, T):
    d = field(img, T, t * 5, n=int(min(42, 6 + t * 18)))
    P(img, farmer, "idle", 300, 186); d = ImageDraw.Draw(img)
    caption(d, "WHEAT.", after(T, at(4, .2)), y=16); caption(d, "LOTS OF WHEAT.", after(T, at(4, 1.2)), y=38, col=(236, 200, 90))

def s_crash(img, t, T):
    d = ImageDraw.Draw(img); d.rectangle([0, 0, W, H], fill=(28, 24, 34))
    d.rectangle([60, 50, 324, 170], fill=(236, 230, 214)); d.rectangle([60, 50, 324, 170], outline=K)
    k = ease((T - at(5, .8)) / 1.6); pts = [(70, 70), (110, 74), (150, 72)]
    for i in range(1, 5): pts.append((150 + i * 40 * k, 72 + i * 22 * k))
    d.line(pts, fill=(200, 40, 40), width=3)
    caption(d, "THE GREAT DEPRESSION", after(T, at(5)), y=12, col=(255, 120, 100)); tag(d, 192, 190, "WHEAT PRICES CRASH", "bad", after(T, at(5, 1.4)))

def s_arrive(img, t, T):
    d = field(img, T, 0, n=36)
    n = int(min(30, max(0, t * 10)))
    for k in range(n):
        x = 400 - (t * 40) % 50 - (k % 10) * 34 + (k // 10) * 8; y = 170 + (k // 10) * 10
        if x > -10: P(img, emu, "run", x, y, fr=int(T * 8) + k)
    d = ImageDraw.Draw(img); v = int(min(20000, max(0, (T - at(6, 1.0)) / 2.2 * 20000)))
    if T > at(6, 1.0): counter(d, 192, 20, v, "EMUS")

def s_facts(img, t, T):
    d = outback(img, T, 0)
    P(img, emu, "idle", 130, 190, s=4, fr=int(T * 2))
    P(img, farmer, "shock", 250, 190, s=2)
    d = ImageDraw.Draw(img)
    d.line([200, 76, 200, 186], fill=(255, 255, 255)); d.line([196, 76, 204, 76], fill=(255, 255, 255)); d.line([196, 186, 204, 186], fill=(255, 255, 255))
    tag(d, 300, 40, "6 FEET TALL", "done", after(T, at(7, 1.6))); tag(d, 300, 62, "30 MPH", "done", after(T, at(7, 2.6))); tag(d, 300, 84, "EATS EVERYTHING", "bad", after(T, at(7, 4.6)))

def s_damage(img, t, T):
    d = field(img, T, 0, n=40, eaten=min(.8, t * .2))
    fence(d, 0, 140, 178, broken=True)
    for k in range(4): P(img, emu, "eat", 180 + k * 45, 190, fr=int(T * 3) + k)
    for k in range(int(min(5, max(0, (T - at(8, 2.6)) * 3)))): put(img, rabbit, "idle", int(T * 6) + k, 20 + k * 22 + (t * 15) % 20, 198)
    d = ImageDraw.Draw(img)
    tag(d, 70, 60, "FENCES: TRAMPLED", "bad", after(T, at(8, .5))); tag(d, 192, 40, "CROPS: EATEN", "bad", after(T, at(8, 1.6))); tag(d, 300, 60, "+ RABBITS", "bad", after(T, at(8, 2.8)))

def s_ask(img, t, T):
    d = field(img, T, 0, n=20, eaten=.7)
    for k in range(3): P(img, farmer, "angry", 130 + k * 60, 190, s=2, fr=k)
    d = ImageDraw.Draw(img); bubble(d, 190, 60, "WE NEED MACHINE GUNS!", after(T, at(9, 2.6)))
    caption(d, "A REASONABLE REQUEST", after(T, at(9, .3)), y=12)

def s_gov(img, t, T):
    d = ImageDraw.Draw(img); d.rectangle([0, 0, W, H], fill=(90, 70, 60))
    for x in range(0, W, 16): d.line([x, 0, x, 150], fill=(80, 62, 54))
    d.rectangle([110, 150, 274, H], fill=(110, 70, 40)); d.rectangle([110, 150, 274, 156], fill=K)
    P(img, meredith, "idle", 192, 150, s=2); d = ImageDraw.Draw(img)
    d.rectangle([150, 160, 234, 176], fill=(240, 236, 214)); d.text((160, 164), "GOVERNMENT", font=F8, fill=(40, 40, 40))
    bubble(d, 192, 70, "...SURE.", after(T, at(10, 1.0)))

def s_team(img, t, T):
    d = outback(img, T, 0)
    P(img, meredith, "salute", 100, 188, s=2); P(img, trooper, "idle", 170, 188, s=2); P(img, trooper, "idle", 230, 188, s=2)
    put_prop(img, lambda dd: lewis_gun(dd, 14, 20), 40, 24, 300, 190, s=2, ax=14, ay=20)
    d = ImageDraw.Draw(img)
    tag(d, 100, 70, "MAJOR MEREDITH", "plain", after(T, at(11, .8))); tag(d, 200, 60, "2 SOLDIERS", "done", after(T, at(11, 3.6)))
    tag(d, 300, 100, "2 LEWIS GUNS", "done", after(T, at(11, 4.9)))
    if T > at(11, 6.5): caption(d, "10,000 BULLETS", after(T, at(11, 6.5)), y=12, font=F20)

def gun_team(img, T, x=90, fire=False, jam=False, y=190):
    put_prop(img, lambda dd: lewis_gun(dd, 14, 20, fire=fire, jam=jam), 40, 24, x + 20, y, ax=14, ay=20)
    P(img, trooper, "aim", x, y); P(img, meredith, "idle", x - 22, y)

def s_firstshot(img, t, T):
    d = outback(img, T, 0)
    fire = T > at(12, 3.6) and int(T * 12) % 2 == 0
    gun_team(img, T, fire=fire)
    for k in range(8): P(img, emu, "idle", 260 + (k % 4) * 26, 180 + (k // 4) * 12, fr=int(T * 2) + k)
    d = ImageDraw.Draw(img); caption(d, "NOVEMBER 2ND", after(T, at(12, .2)), y=12); tag(d, 300, 60, "~50 EMUS", "plain", after(T, at(12, 2.3)))

def s_scatter(img, t, T):
    d = outback(img, T, 0); gun_team(img, T, fire=int(T * 12) % 2 == 0)
    for k in range(10):
        ang = k * 0.62; r = t * 70
        x = 290 + math.cos(ang) * r; y = 184 + abs(math.sin(ang)) * r * .12
        P(img, emu, "run", x, y, flip=math.cos(ang) < 0, fr=int(T * 8) + k)
    d = ImageDraw.Draw(img); caption(d, "EVERY DIRECTION", after(T, at(13, 1.0)), y=12)

def s_dam(img, t, T):
    d = outback(img, T, 0)
    d.ellipse([20, 182, 160, 214], fill=(70, 130, 190)); d.ellipse([30, 186, 150, 208], fill=(90, 160, 220))
    for k in range(18):
        x = 400 - t * 22 - (k % 9) * 20; y = 172 + (k // 9) * 10
        P(img, emu, "idle", x, y, fr=int(T * 3) + k)
    d = ImageDraw.Draw(img)
    for bx in (210, 230): d.ellipse([bx - 14, 168, bx + 14, 192], fill=K); d.ellipse([bx - 13, 169, bx + 13, 191], fill=(90, 130, 60))
    caption(d, "THE PERFECT AMBUSH", after(T, at(14, 1.0)), y=12); tag(d, 300, 60, "1,000 EMUS", "plain", after(T, at(14, 3.6)))

def s_close(img, t, T):
    d = outback(img, T, 0)
    zoom = 2 if t > 1.6 else 1
    gun_team(img, T, x=70, fire=T > at(15, 2.9) and int(T * 14) % 2 == 0)
    for k in range(6): P(img, emu, "idle", 250 - min(t, 2.6) * 30 + (k % 3) * 30, 186 + (k // 3) * 8, s=zoom if k == 0 else 1, fr=int(T * 2) + k)
    d = ImageDraw.Draw(img)
    caption(d, "CLOSE...", after(T, at(15, .3)), y=12); caption(d, "VERY CLOSE.", after(T, at(15, 1.6)), y=34, col=(255, 150, 90))
    if T > at(15, 2.9): caption(d, "FIRE!", after(T, at(15, 2.9)), y=60, col=(255, 90, 80), font=F20)

def s_jam(img, t, T):
    d = outback(img, T, 0)
    jammed = T > at(16, 2.4)
    gun_team(img, T, x=70, fire=(not jammed) and int(T * 14) % 2 == 0, jam=jammed)
    for k in range(12):
        fallen = T > at(16, .3 + k * .12)
        P(img, emu, "idle", 200 + (k % 6) * 28, 186 + (k // 6) * 10, rot=90 if fallen else 0, tint=(.7, (40, 30, 30)) if fallen else None, fr=k)
    d = ImageDraw.Draw(img); tag(d, 280, 60, "~12 DOWN", "plain", after(T, at(16, .5)))
    if jammed: caption(d, "THE GUN JAMMED.", after(T, at(16, 2.4)), y=12, col=(255, 90, 80))

def s_leave(img, t, T):
    d = outback(img, T, 0)
    put_prop(img, lambda dd: lewis_gun(dd, 14, 20, jam=True), 40, 24, 90, 190, ax=14, ay=20); P(img, trooper, "shock", 70, 190); P(img, meredith, "shock", 48, 190)
    for k in range(8): P(img, emu, "smug" if t < 1 else "walk", 210 + (k % 4) * 30 + max(0, t - 1) * 40, 182 + (k // 4) * 10, flip=t < 1, fr=int(T * 4) + k)
    d = ImageDraw.Draw(img); bubble(d, 240, 120, "BYE.", after(T, at(17, .4)))

def s_idea(img, t, T):
    d = outback(img, T, 0)
    truck_x = lerp(-60, 192, ease(t / 1.4)); put_prop(img, lambda dd: truck(dd, 40, 40, int(T * 6)), 80, 44, truck_x, 196, s=2, ax=40, ay=40)
    d = ImageDraw.Draw(img); caption(d, "NEXT IDEA:", after(T, at(18, .1)), y=12); caption(d, "MACHINE GUN + TRUCK", after(T, at(18, 1.6)), y=34, col=(140, 230, 120))

def s_chase(img, t, T):
    camx = t * 120; d = outback(img, T, camx)
    put_prop(img, lambda dd: truck(dd, 40, 40, int(T * 8)), 80, 44, 90 + t * 8, 200, ax=40, ay=40)
    for k in range(5): P(img, emu, "run", 230 + k * 22 + t * 30, 188 + (k % 2) * 8, fr=int(T * 10) + k)
    d = ImageDraw.Draw(img); tag(d, 270, 60, "EMUS: FASTER", "bad", after(T, at(19, 1.2))); caption(d, "PROBLEM #1", after(T, at(19, .1)), y=12)

def s_bumpy(img, t, T):
    camx = t * 100; d = outback(img, T, camx)
    j = int(6 * math.sin(T * 25))
    put_prop(img, lambda dd: truck(dd, 40, 40, int(T * 10)), 80, 44, 150, 196 + j, s=2, ax=40, ay=40)
    d = ImageDraw.Draw(img)
    for k in range(5):
        a = (T * 3 + k) % 1; d.line([190 + a * 190, 120 - k * 18 + j * 3, 196 + a * 190, 118 - k * 18 + j * 3], fill=(255, 220, 120))
    P(img, emu, "run", 330, 188, fr=int(T * 10)); d = ImageDraw.Draw(img)
    caption(d, "PROBLEM #2", after(T, at(20, .1)), y=12); tag(d, 280, 60, "TOO BUMPY TO AIM", "bad", after(T, at(20, 1.5)))

def s_papers(img, t, T):
    d = ImageDraw.Draw(img); d.rectangle([0, 0, W, H], fill=(52, 44, 60))
    v = int(min(2500, max(0, (T - at(21, .3)) / 3 * 2500))); counter(d, 192, 12, v, "BULLETS FIRED")
    news(d, 90, 140, "EMUS WIN\nAGAIN!", after(T, at(21, 3.6))); news(d, 192, 150, "THE EMU\nWAR", after(T, at(21, 4.4))); news(d, 294, 140, "BIRDS 1\nARMY 0", after(T, at(21, 5.2)))

def s_retreat(img, t, T):
    d = outback(img, T, -t * 30, mood="dawn")
    for k in range(3): P(img, trooper if k else meredith, "walk", 160 - k * 26 - t * 20, 188, flip=True, fr=int(T * 5) + k)
    for k in range(4): P(img, emu, "idle", 280 + k * 22, 186, fr=int(T * 2) + k)
    d = ImageDraw.Draw(img); caption(d, "EMUS 1 - ARMY 0", after(T, at(22, 1.2)), y=14, font=F20)

def s_round2(img, t, T):
    d = field(img, T, 0, n=20, eaten=.6)
    P(img, farmer, "beg", 300, 190, s=2, flip=True)
    for k in range(3): P(img, trooper if k else meredith, "walk", -40 + min(t, 3) * 50 + k * 26, 190, fr=int(T * 5) + k)
    d = ImageDraw.Draw(img); bubble(d, 300, 120, "PLEASE COME BACK!", after(T, at(23, .5))); caption(d, "ROUND 2", after(T, at(23, 1.8)), y=12, font=F20)

def s_986(img, t, T):
    d = outback(img, T, 0); gun_team(img, T, x=80, fire=int(T * 12) % 2 == 0)
    d = ImageDraw.Draw(img); caption(d, "BY DECEMBER", after(T, at(24, 2.0)), y=12)
    v = int(min(986, max(0, (T - at(24, 3.2)) / 2 * 986)))
    if T > at(24, 3.2): counter(d, 260, 60, v, "EMUS (REPORTED)", col=(255, 120, 100))

def s_ratio(img, t, T):
    d = ImageDraw.Draw(img); d.rectangle([0, 0, W, H], fill=(36, 30, 44))
    caption(d, "9,860 BULLETS", after(T, at(25, .3)), y=30, font=F20)
    caption(d, "/ 986 BIRDS", after(T, at(25, 1.4)), y=66, col=(255, 255, 255))
    caption(d, "= 10 BULLETS PER BIRD", after(T, at(25, 3.0)), y=120, col=(255, 90, 80), font=F20)

def s_impressed(img, t, T):
    d = outback(img, T, 0)
    P(img, meredith, "idle", 130, 192, s=3); P(img, emu, "smug", 270, 192, s=3, flip=True, fr=int(T * 2))
    d = ImageDraw.Draw(img); bubble(d, 130, 70, "WHAT A FIGHTER!", after(T, at(26, 1.6)))
    tag(d, 192, 16, "HE COULD FACE ANY ARMY", "done", after(T, at(26, 4.0)))

def s_noticed(img, t, T):
    d = field(img, T, 0, n=30)
    for k in range(24): P(img, emu, "eat" if (k + int(T * 2)) % 3 == 0 else "idle", 10 + (k % 12) * 32, 172 + (k // 12) * 14, fr=k)
    d = ImageDraw.Draw(img); caption(d, "BARELY NOTICED", after(T, at(27, .9)), y=12)

def s_fix(img, t, T):
    d = field(img, T, 0, n=40)
    fence(d, 0, W, 186)
    d.ellipse([150, 60, 180, 90], fill=K); d.ellipse([152, 62, 178, 88], fill=(240, 200, 70)); d.text((161, 68), "$", font=F16, fill=(150, 110, 30))
    tag(d, 260, 64, "BOUNTIES", "done", after(T, at(28, 1.0))); tag(d, 260, 90, "BETTER FENCES", "done", after(T, at(28, 2.2)))
    caption(d, "WHAT ACTUALLY WORKED", after(T, at(28, .2)), y=12)

def s_free(img, t, T):
    camx = t * 50; d = outback(img, T, camx, mood="dawn")
    for k in range(7): P(img, emu, "run", 30 + k * 44 + (t * 20) % 20, 186 + (k % 2) * 8, fr=int(T * 8) + k)
    if T > at(29, 2.8):
        p = ease((T - at(29, 2.8)) * 3)
        put_prop(img, lambda dd: coat_of_arms(dd, 20, 38), 40, 40, 192, int(lerp(30, 100, p)), s=2, ax=20, ay=38)
    d = ImageDraw.Draw(img); tag(d, 192, 120, "NATIONAL COAT OF ARMS", "done", after(T, at(29, 3.2)))
    caption(d, "STILL RUNNING FREE", after(T, at(29, .2)), y=12)

def s_moral(img, t, T):
    d = outback(img, T, 0)
    P(img, emu, "smug", 192, 196, s=4, fr=int(T * 2))
    d = ImageDraw.Draw(img); caption(d, "GOING TO WAR WITH A BIRD?", after(T, at(30, .2)), y=12)
    caption(d, "BRING MORE BULLETS.", after(T, at(30, 2.3)), y=36, col=(255, 90, 80), font=F20)

def s_end(img, t, T):
    d = outback(img, T, t * 20, mood="dawn")
    for k in range(5): P(img, emu, "idle", 60 + k * 66, 196, fr=int(T * 2) + k)
    d = ImageDraw.Draw(img); caption(d, "FOLLOW FOR MORE", after(T, at(31, .1)), y=40)
    caption(d, "HISTORY'S DUMBEST MOMENTS", after(T, at(31, .6)), y=66, col=(255, 230, 150))

FN = [s_army, s_enemy, s_title, s_veterans, s_wheat, s_crash, s_arrive, s_facts, s_damage, s_ask, s_gov, s_team, s_firstshot, s_scatter,
      s_dam, s_close, s_jam, s_leave, s_idea, s_chase, s_bumpy, s_papers, s_retreat, s_round2, s_986, s_ratio, s_impressed, s_noticed,
      s_fix, s_free, s_moral, s_end]
SCENES = [(0.0 if i == 0 else TS[i] - .1, f) for i, f in enumerate(FN)]
if __name__ == "__main__": run_video(SCENES, DUR)
