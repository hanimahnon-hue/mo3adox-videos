import sys; from kit import *
E = Ep("../work/l01_iceman"); at = E.at; sc = E.scene
# keep content between x=20 and x=364 (the short crops 12 px each side)
iceman = P(dict(coat=(110, 120, 140), pants=(60, 56, 60), hair=(70, 50, 30), hat="cap", hatc=(70, 70, 80)))
mom = P(dict(coat=(150, 90, 110), pants=(60, 50, 50), hair=(110, 70, 40), dress=True))
kid = P(dict(coat=(200, 120, 50), pants=(70, 70, 110), hair=(160, 110, 50), hat="cap", hatc=(120, 60, 50)))
kid2 = P(dict(coat=(80, 140, 90), pants=(60, 60, 90), hair=(50, 34, 24)))
saw_man = P(dict(coat=(140, 50, 40), pants=(60, 60, 70), hair=(70, 50, 30), hat="cap", hatc=(60, 40, 40), beard="full"))
tudor = P(dict(coat=(40, 40, 60), pants=(50, 50, 60), hair=(120, 80, 50), hat="top", hatc=(26, 26, 30)))
ICE, ICE_D, ICE_L = (180, 220, 240), (120, 170, 210), (236, 250, 255)
WOOD, WOOD_D = (140, 96, 56), (100, 66, 40)

def ice(d, x, y, w=20, h=14):  # block standing on y
    R(d, x - w // 2, y - h, x + w // 2, y, ICE); d.rectangle([x - w // 2 + 1, y - h + 1, x - w // 2 + 3, y - 2], fill=ICE_L)
    d.line([x - w // 2 + 4, y - h + 3, x + w // 2 - 3, y - 3], fill=ICE_D)
def lake(img, T, frozen=True):
    img.alpha_composite(SKIES["day"]); d = ImageDraw.Draw(img)
    for yy in range(118, 132): pass
    d.polygon([(0, 132)] + [(x, 118 - 10 * abs(math.sin(x * .02))) for x in range(0, W + 8, 8)] + [(W, 132)], fill=(200, 210, 226))
    for x in range(10, W, 34): d.polygon([(x, 124), (x + 8, 100), (x + 16, 124)], fill=(40, 80, 60)); d.polygon([(x + 4, 110), (x + 8, 100), (x + 12, 110)], fill=(240, 246, 250))
    d.rectangle([0, 130, W, H], fill=(214, 236, 246) if frozen else (60, 120, 190))
    for k in range(14): xx = (k * 53) % W; yy = 140 + (k * 29) % 70; d.line([xx, yy, xx + 18, yy + 2], fill=(190, 216, 232))
    return d
def snow(d, T):
    for k in range(40): r = random.Random(k); x = (r.uniform(0, W) + T * 8) % W; y = (r.uniform(0, H) + T * 30 * r.uniform(.6, 1.2)) % H; d.point((x, y), fill=(255, 255, 255))
def icehouse(d, x, y, open_=True):
    d.rectangle([x - 60, y - 70, x + 60, y], fill=K); d.rectangle([x - 59, y - 69, x + 59, y - 1], fill=WOOD)
    for k in range(x - 56, x + 58, 8): d.line([k, y - 68, k, y - 2], fill=WOOD_D)
    d.polygon([(x - 66, y - 70), (x, y - 100), (x + 66, y - 70)], fill=(80, 60, 50)); d.line([x - 66, y - 70, x, y - 100, x + 66, y - 70], fill=K)
    if open_:
        d.rectangle([x - 40, y - 60, x + 40, y], fill=(40, 30, 24))
        for r_ in range(4):
            for c_ in range(4): ice(d, x - 30 + c_ * 20, y - r_ * 14, 18, 13)
        for k in range(60): r = random.Random(k); d.point((x - 40 + r.random() * 80, y - r.random() * 60), fill=(200, 160, 100))
def horse(d, x, y, frame=0, col=(130, 90, 60)):
    st = frame % 2
    for a, o in ((-12, st), (-8, -st), (8, -st), (12, st)): d.line([x + a, y - 12, x + a + o, y], fill=K, width=3); d.line([x + a, y - 12, x + a + o, y - 1], fill=col, width=1)
    d.ellipse([x - 17, y - 26, x + 17, y - 10], fill=K); d.ellipse([x - 16, y - 25, x + 16, y - 11], fill=col)
    d.polygon([(x + 12, y - 22), (x + 20, y - 36), (x + 27, y - 32), (x + 20, y - 18)], fill=col); d.line([x + 12, y - 22, x + 20, y - 36, x + 27, y - 32], fill=K)
    d.point((x + 22, y - 33), fill=K); d.line([x + 14, y - 26, x + 19, y - 36], fill=(50, 30, 20), width=2); d.line([x - 16, y - 22, x - 21, y - 10], fill=(50, 30, 20), width=2)
def wagon(d, x, y, frame=0, blocks=6):
    R(d, x - 40, y - 36, x + 40, y - 10, (220, 220, 210)); d.rectangle([x - 39, y - 35, x + 39, y - 28], fill=(40, 90, 160))
    d.text((x - d.textlength("ICE", font=F8) / 2, y - 37), "ICE", font=F8, fill=(255, 255, 255))
    for k in range(blocks): ice(d, x - 30 + (k % 3) * 16, y - 12 - (k // 3) * 0, 14, 8) if k < 3 else None
    for wx in (x - 26, x + 26): d.ellipse([wx - 9, y - 16, wx + 9, y + 2], fill=K); d.ellipse([wx - 7, y - 14, wx + 7, y], fill=(150, 100, 50)); d.line([wx - 7, y - 7, wx + 7, y - 7], fill=K) if frame % 2 else d.line([wx, y - 14, wx, y], fill=K)
    d.line([x + 40, y - 14, x + 52, y - 12], fill=K, width=2)
def street(img, T, camx=0):
    d = city(img, T, camx); return d
def icecard(d, x, y, top="50", s=1):
    w = 22 * s; R(d, x - w, y - w, x + w, y + w, (250, 246, 230)); d.rectangle([x - w + 2, y - w + 2, x + w - 2, y + w - 2], outline=(200, 40, 40))
    f = F16 if s > 1 else F8
    for txt, (ox, oy, rot) in ((top, (0, -w + 4, 0)),):
        tw = d.textlength(txt, font=f); d.text((x - tw / 2, y - w + 3), txt, font=f, fill=(200, 40, 40))
    d.text((x - d.textlength("ICE", font=f) / 2, y - (8 if s > 1 else 4)), "ICE", font=f, fill=(40, 60, 140))
def housefront(d, x0=0, x1=W, gy=176, col=(190, 120, 90)):
    d.rectangle([x0, 0, x1, gy], fill=col)
    for yy in range(0, gy, 8):
        for xx in range(x0 - (yy // 8 % 2) * 8, x1, 16): d.rectangle([xx + 1, yy + 1, xx + 14, yy + 6], fill=lt(col, 12))
    d.rectangle([0, gy, W, H], fill=(120, 116, 112)); d.rectangle([0, gy, W, gy + 3], fill=(160, 156, 150))
def icebox(d, x, y, open_=0, block=True):
    R(d, x - 30, y - 90, x + 30, y, WOOD); d.rectangle([x - 26, y - 86, x + 26, y - 56], fill=WOOD_D if open_ else lt(WOOD, 10)); d.rectangle([x - 26, y - 52, x + 26, y - 4], fill=WOOD_D if open_ else lt(WOOD, 10))
    for hy in (y - 70, y - 30): d.rectangle([x + 18, hy - 3, x + 22, hy + 3], fill=(220, 200, 120))
    if open_:
        if block: ice(d, x, y - 58, 40, 24)
        d.rectangle([x - 22, y - 30, x - 6, y - 10], fill=(200, 60, 60)); d.ellipse([x + 2, y - 26, x + 20, y - 8], fill=(240, 240, 230)); d.rectangle([x - 22, y - 44, x + 22, y - 40], fill=(180, 180, 180))
def arrows_down(d, x, y, T, col=(150, 210, 250)):
    for k in range(3):
        p = (T * .8 + k / 3) % 1; yy = y + p * 40
        d.line([x - 10 + k * 10, yy, x - 10 + k * 10, yy + 10], fill=col, width=2); d.polygon([(x - 14 + k * 10, yy + 10), (x - 6 + k * 10, yy + 10), (x - 10 + k * 10, yy + 15)], fill=col)
def ship(d, x, y, T):
    bob = int(math.sin(T * 2) * 2); y += bob
    d.polygon([(x - 46, y - 10), (x + 46, y - 10), (x + 36, y + 2), (x - 40, y + 2)], fill=K); d.polygon([(x - 44, y - 9), (x + 44, y - 9), (x + 35, y + 1), (x - 39, y + 1)], fill=(110, 70, 40))
    for mx in (-14, 16):
        d.line([x + mx, y - 10, x + mx, y - 64], fill=K, width=2)
        for hh in (-56, -36): d.polygon([(x + mx - 13, y + hh), (x + mx + 13, y + hh), (x + mx + 11, y + hh + 16), (x + mx - 11, y + hh + 16)], fill=(240, 234, 216))
    for k in range(4): ice(d, x - 30 + k * 14, y - 10, 12, 8)
def fridge(d, x, y):
    R(d, x - 22, y - 76, x + 22, y, (236, 236, 236)); d.line([x - 22, y - 50, x + 22, y - 50], fill=K); d.rectangle([x + 14, y - 70, x + 17, y - 56], fill=(150, 150, 160)); d.rectangle([x + 14, y - 44, x + 17, y - 20], fill=(150, 150, 160))
    d.ellipse([x - 16, y - 92, x + 16, y - 76], fill=K); d.ellipse([x - 15, y - 91, x + 15, y - 77], fill=(220, 220, 220))
def sweat(d, x, y, T):
    for k in range(3): p = (T * 1.5 + k / 3) % 1; d.ellipse([x + k * 6 - 1, y + p * 14, x + k * 6 + 2, y + p * 14 + 4], fill=(150, 200, 250))
def sun(d, x, y, T):
    r = 18 + int(math.sin(T * 4) * 2); d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 210, 60))
    for a in range(0, 360, 30): ra = math.radians(a + T * 30); d.line([x + math.cos(ra) * (r + 4), y + math.sin(ra) * (r + 4), x + math.cos(ra) * (r + 12), y + math.sin(ra) * (r + 12)], fill=(255, 200, 60), width=2)

@sc(0)
def s0(img, t, T):
    d = room(img, (190, 170, 130), (120, 80, 50)); sun(d, 330, 34, T); desk(d, 120, 176, 110)
    d.ellipse([100, 140, 140, 156], fill=K); d.ellipse([101, 141, 139, 155], fill=(200, 120, 80))
    for k in range(3): p = (T + k / 3) % 1; d.line([108 + k * 12, 138 - p * 20, 110 + k * 12, 132 - p * 20], fill=(120, 150, 70))
    put(img, mom, "shock", 230, 198, s=3); d = ImageDraw.Draw(img); sweat(d, 228, 104, T)
    tag(d, 192, 26, "NO FRIDGE", "bad", after(T, at(0, .8)), font=F16)
@sc(1)
def s1(img, t, T):
    d = lake(img, T); snow(d, T)
    put(img, saw_man, "idle", 150, 190, s=3); d = ImageDraw.Draw(img)
    k = math.sin(T * 10) * 4; d.line([180, 120 + k, 200, 160 + k], fill=(160, 160, 170), width=3)
    d.line([200, 170, 300, 170], fill=(120, 160, 190), width=2); d.line([200, 190, 300, 190], fill=(120, 160, 190), width=2)
    for x in range(200, 310, 25): d.line([x, 170, x, 190], fill=(120, 160, 190), width=2)
    tag(d, 260, 30, "WINTER", "plain", after(T, at(1, .2)), font=F16); tag(d, 250, 64, "FROZEN LAKE", "lock", after(T, at(1, 2.0)))
@sc(2)
def s2(img, t, T):
    d = lake(img, T); icehouse(d, 140, 176)
    k = ease((T - at(2, .2)) / 3); x = int(300 - k * 70)
    put(img, saw_man, "carry", int(T * 6), x, 196, s=2); d = ImageDraw.Draw(img); ice(d, x, 170, 28, 16)
    tag(d, 140, 40, "ICE HOUSE", "lock", after(T, at(2, .5)), font=F16); tag(d, 290, 90, "+ SAWDUST", "plain", after(T, at(2, 2.6)))
@sc(3)
def s3(img, t, T):
    k = ease((T - at(3, 0)) / 3.2); x = int(-40 + k * 230)
    d = street(img, T, 0); sun(d, 330, 34, T)
    wagon(d, x, 196, int(T * 6)); horse(d, x + 76, 196, int(T * 6))
    put(img, iceman, "idle", x - 10, 172, s=2); d = ImageDraw.Draw(img)
    tag(d, 192, 26, "THE ICEMAN", "done", after(T, at(3, 1.6)), font=F16)
@sc(4)
def s4(img, t, T):
    d = ImageDraw.Draw(img); housefront(d); window(d, 120, 40, 140, 100)
    nums = ["25", "50", "75", "100"]; i = min(3, int(max(0, T - at(4, 1.6)) / .7))
    icecard(d, 190, 90, nums[i], s=2)
    put(img, mom, "point", 60, 210, s=3); d = ImageDraw.Draw(img)
    tag(d, 192, 160, "POUNDS", "plain", after(T, at(4, 2.0)), font=F16)
@sc(5)
def s5(img, t, T):
    d = ImageDraw.Draw(img); housefront(d, col=(150, 120, 100)); window(d, 240, 40, 100, 80); icecard(d, 290, 80, "50", s=1)
    k = ease((T - at(5, .4)) / 2.5); x = int(60 + k * 120)
    put(img, iceman, "carry", int(T * 6), x, 206, s=3); d = ImageDraw.Draw(img); ice(d, x, 152, 36, 22)
    d.line([x - 10, 150, x - 14, 160], fill=K, width=2); d.line([x + 10, 150, x + 14, 160], fill=K, width=2)
    tag(d, 190, 26, "50 LBS", "done", after(T, at(5, .6)), font=F16)
@sc(6)
def s6(img, t, T):
    d = street(img, T); wagon(d, 230, 196, 0); horse(d, 306, 196, 0)
    put(img, kid, "cheer", int(T * 4), 120, 200, s=2); put(img, kid2, "laugh", 0, 170, 200, s=2); d = ImageDraw.Draw(img)
    for k in range(5): p = (T * .7 + k / 5) % 1; d.rectangle([150 + k * 8, 120 - p * 30 + p * p * 60, 153 + k * 8, 123 - p * 30 + p * p * 60], fill=ICE_L)
    tag(d, 140, 28, "FREE ICE CHIPS!", "done", after(T, at(6, .9)), font=F16)
    if T > at(6, 3.0):
        window(d, 40, 40, 70, 60); icecard(d, 75, 70, ["25", "100"][int(T * 3) % 2])
        tag(d, 280, 60, "FLIP!", "bad", after(T, at(6, 3.2)))
@sc(7)
def s7(img, t, T):
    d = room(img, (170, 150, 120), (110, 76, 50)); k = ease((T - at(7, 2.2)) / 1.2)
    icebox(d, 192, 176, open_=k > .5)
    d = ImageDraw.Draw(img); arrows_down(d, 192, 100, T) if k > .5 else None
    tag(d, 192, 26, "ICEBOX", "lock", after(T, at(7, .5)), font=F16); tag(d, 300, 100, "COLD SINKS", "plain", after(T, at(7, 2.8)))
@sc(8)
def s8(img, t, T):
    d = sea(img, T, 0); k = ease((T - at(8, 1.5)) / 3.5); ship(d, int(70 + k * 230), 162, T)
    tag(d, 100, 30, "1806", "lock", after(T, at(8, .3)), font=F16); tag(d, 260, 30, "BOSTON -> MARTINIQUE", "plain", after(T, at(8, 2.6)))
@sc(9)
def s9(img, t, T):
    d = dark(img, (60, 50, 40)); news(d, 192, 108, "A SHIP FULL OF ICE\nIS HEADED SOUTH", after(T, at(9, .1)), name="BOSTON GAZETTE")
    caption(d, "\"NO JOKE.\"", after(T, at(9, 1.4)), y=166, font=F20)
@sc(10)
def s10(img, t, T):
    d = sea(img, T, 0); sun(d, 330, 34, T)
    for k in range(4):
        x = 80 + k * 30; m = min(1, max(0, (T - at(10, .3)) / 2)); h = int(12 * (1 - m)) + 4; ice(d, x, 166, 20, h)
    put(img, tudor, "idle", 250, 200, s=3); d = ImageDraw.Draw(img)
    if T > at(10, 2.6):
        d.polygon([(232, 98), (240, 88), (250, 96), (260, 86), (268, 98), (268, 104), (232, 104)], fill=(240, 200, 70)); d.line([232, 104, 268, 104], fill=K)
        tag(d, 250, 30, "THE ICE KING", "done", after(T, at(10, 2.8)), font=F16)
    else: tag(d, 110, 30, "MELTED...", "bad", after(T, at(10, .5)), font=F16)
@sc(11)
def s11(img, t, T):
    d = room(img, (200, 210, 200), (150, 150, 150)); fridge(d, 250, 176)
    k = ease((T - at(11, 1.6)) / 2.4); x = int(140 - k * 180)
    put(img, iceman, "walk", int(T * 6), x, 200, s=3, flip=True); d = ImageDraw.Draw(img)
    tag(d, 250, 30, "ELECTRIC FRIDGE", "done", after(T, at(11, .4)), font=F16)
@sc(12)
def s12(img, t, T):
    d = outdoor(img, T); sun(d, 330, 34, T)
    put(img, kid, "shock", 192, 196, s=4); d = ImageDraw.Draw(img); sweat(d, 188, 70, T)
    caption(d, "COULD YOU?", after(T, at(12, .3)), y=20, font=F20)
@sc(13)
def s13(img, t, T):
    d = dark(img, (40, 30, 24)); icebox(d, 110, 190, open_=True); fridge(d, 280, 190)
    tag(d, 110, 40, "THEN", "lock", 1, font=F16); tag(d, 280, 40, "NOW", "done", 1, font=F16)
E.pops += [at(i, .3) for i in range(len(E.TS))]
