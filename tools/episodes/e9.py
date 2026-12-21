import sys; from kit import *
E = Ep("../work/ep09_meat_shower"); at = E.at; sc = E.scene
crouch = P(dict(coat=(170, 70, 80), pants=(60, 50, 50), hair=(110, 70, 40), dress=True, hat="bonnet", hatc=(236, 226, 196)))
husband = P(dict(coat=(90, 110, 160), pants=(70, 60, 50), hair=(80, 60, 40), beard=True, hat="straw", hatc=(220, 190, 110)))
nb1 = P(dict(coat=(110, 140, 80), pants=(70, 60, 50), hair=(50, 40, 30), beard="mustache", hat="bowler", hatc=(60, 50, 40)))
nb2 = P(dict(coat=(150, 110, 70), pants=(60, 60, 70), hair=(150, 110, 60), hat="straw", hatc=(220, 190, 110)))
grocer = P(dict(coat=(236, 236, 230), pants=(60, 60, 70), hair=(90, 70, 50), beard="mustache"))
sci = [P(dict(coat=(240, 240, 240), pants=(60, 60, 70), hair=h, beard=b)) for h, b in [((200, 200, 200), True), ((70, 50, 30), "mustache"), ((40, 30, 30), None)]]
crowd = [P(dict(coat=c, pants=(60, 60, 70), hair=h, hat=ht, hatc=hc, dress=dr)) for c, h, ht, hc, dr in [
    ((200, 90, 60), (120, 70, 40), None, None, True), ((60, 130, 90), (40, 30, 30), "cap", (200, 60, 50), False),
    ((220, 180, 70), (200, 160, 90), None, None, True), ((120, 80, 150), (90, 60, 40), "straw", (220, 190, 110), False),
    ((80, 120, 200), (30, 30, 30), "bowler", (60, 50, 40), False)]]
MEAT, MEAT_D, FAT = (196, 70, 70), (140, 44, 50), (240, 200, 190)

def chunk(d, x, y, s=1, k=0):  # meat chunk centred at x, y
    r = 3 * s; pts = [(x - r, y - r + (k % 2)), (x + r, y - r), (x + r + 1, y + r - 1), (x - r + 1, y + r)]
    d.polygon([(px + (1 if px > x else -1), py + (1 if py > y else -1)) for px, py in pts], fill=K); d.polygon(pts, fill=MEAT)
    d.line([x - r + 1, y, x + r - 1, y - 1], fill=FAT); d.point((x + r - 1, y + r - 2), fill=MEAT_D)
def meat_rain(d, T, t0, n=40, s=1, area=(0, W), gy=176, speed=90):
    if T < t0: return
    for i in range(n):
        r = random.Random(i * 7 + 3); x = r.uniform(*area); ph = r.uniform(0, 3)
        y = ((T - t0) * speed + ph * 80) % (gy + 20) - 20
        if (T - t0) * speed + ph * 80 < gy + 20 or True: chunk(d, x, y, s, i)
def meat_ground(d, n=30, gy=180, s=1, area=(0, W), depth=30):
    for i in range(n):
        r = random.Random(i * 13 + 1); chunk(d, r.uniform(*area), gy + r.uniform(0, depth), s, i)
def vulture(d, x, y, pose="idle", frame=0):  # flying bird, ~34 wide
    f = frame % 2; b = (50, 44, 48); w = (36, 32, 36)
    if pose == "sit":
        d.ellipse([x - 8, y - 18, x + 8, y], fill=K); d.ellipse([x - 7, y - 17, x + 7, y - 1], fill=b)
        R(d, x + 3, y - 24, x + 9, y - 17, (200, 80, 80)); d.point((x + 7, y - 22), fill=K); d.polygon([(x + 9, y - 21), (x + 13, y - 19), (x + 9, y - 18)], fill=(240, 230, 200))
        d.line([x - 3, y, x - 3, y + 2], fill=(200, 80, 80)); d.line([x + 3, y, x + 3, y + 2], fill=(200, 80, 80)); return
    wy = -8 if f else 4
    d.polygon([(x - 3, y - 4), (x - 17, y - 4 + wy), (x - 10, y + 1)], fill=w); d.polygon([(x + 3, y - 4), (x + 17, y - 4 + wy), (x + 10, y + 1)], fill=w)
    d.ellipse([x - 7, y - 6, x + 7, y + 2], fill=K); d.ellipse([x - 6, y - 5, x + 6, y + 1], fill=b)
    R(d, x + 5, y - 7, x + 10, y - 2, (200, 80, 80), False); d.point((x + 8, y - 5), fill=K); d.polygon([(x - 6, y - 3), (x - 11, y - 1), (x - 6, y)], fill=w)
def farmhouse(d, x, y):
    R(d, x - 50, y - 50, x + 50, y, (190, 150, 110))
    for yy in range(y - 46, y, 6): d.line([x - 49, yy, x + 49, yy], fill=(170, 130, 94))
    d.polygon([(x - 58, y - 50), (x, y - 82), (x + 58, y - 50)], fill=K); d.polygon([(x - 54, y - 51), (x, y - 79), (x + 54, y - 51)], fill=(150, 60, 50))
    R(d, x - 8, y - 30, x + 8, y, (110, 70, 40)); window(d, x - 40, y - 40, 22, 18); window(d, x + 18, y - 40, 22, 18)
    R(d, x + 26, y - 90, x + 36, y - 66, (150, 110, 90))
def kettle(d, x, y, steam=0):
    d.line([x - 16, y, x - 10, y - 30], fill=K, width=2); d.line([x + 16, y, x + 10, y - 30], fill=K, width=2); d.line([x - 10, y - 30, x + 10, y - 30], fill=K, width=2)
    d.ellipse([x - 14, y - 22, x + 14, y - 2], fill=K); d.ellipse([x - 13, y - 21, x + 13, y - 3], fill=(60, 60, 66)); d.rectangle([x - 12, y - 18, x + 12, y - 16], fill=(230, 220, 170))
    for k in range(3): d.polygon([(x - 8 + k * 6, y - 2), (x - 5 + k * 6, y + 2 - (k + int(steam * 6)) % 3), (x - 2 + k * 6, y - 2)], fill=(255, 140, 40))
def fence_row(d, gy=180):
    for x in range(0, W, 18): R(d, x, gy - 18, x + 3, gy, (150, 110, 70))
    d.line([0, gy - 14, W, gy - 14], fill=(150, 110, 70), width=2); d.line([0, gy - 7, W, gy - 7], fill=(150, 110, 70), width=2)
def farm(img, T, camx=0, house=True):
    d = outdoor(img, T, camx, "day")
    if house: farmhouse(d, 300 - camx, 176)
    fence_row(d, 178); return d
def jar(d, x, y, s=1):
    w, h = 12 * s, 30 * s
    R(d, x - w, y - h, x + w, y, (200, 230, 220)); d.rectangle([x - w + 2, y - h + 8, x + w - 2, y - 2], fill=(220, 220, 150))
    R(d, x - w - 2, y - h - 6, x + w + 2, y - h, (120, 120, 130)); chunk(d, x, y - h // 2 + 2, s + 1)
    R(d, x - w + 3, y - h // 2 - 16, x + w - 3, y - h // 2 - 8, (240, 236, 214), False)
def cauldron(d, x, y, T):
    d.ellipse([x - 28, y - 30, x + 28, y], fill=K); d.ellipse([x - 27, y - 29, x + 27, y - 1], fill=(70, 70, 76)); d.ellipse([x - 24, y - 32, x + 24, y - 22], fill=(170, 60, 40))
    for k in range(4): d.ellipse([x - 18 + k * 11, y - 30 + math.sin(T * 6 + k) * 2, x - 14 + k * 11, y - 26 + math.sin(T * 6 + k) * 2], fill=(200, 90, 60))
    for k in range(3): d.line([x - 10 + k * 10, y - 36 - (T * 20 + k * 7) % 20, x - 8 + k * 10, y - 42 - (T * 20 + k * 7) % 20], fill=(230, 230, 230))
def microscope(d, x, y):
    R(d, x - 14, y - 4, x + 14, y, (60, 60, 70)); R(d, x - 2, y - 30, x + 4, y - 4, (80, 80, 96)); R(d, x - 6, y - 40, x + 4, y - 28, (80, 80, 96)); R(d, x - 10, y - 16, x + 10, y - 13, (120, 120, 140))
def stink(d, x, y, T):
    for k in range(3):
        for j in range(6): d.point((x - 10 + k * 10 + int(math.sin(T * 5 + j + k) * 3), y - j * 4 - (int(T * 20) % 4)), fill=(140, 190, 70))

@sc(0)
def s0(img, t, T):
    d = farm(img, T, t * 6); d = ImageDraw.Draw(img)
    caption(d, "MARCH 3, 1876", after(T, .2), y=24, font=F20); tag(d, 192, 60, "BATH COUNTY, KENTUCKY", "done", after(T, 2.2))
@sc(1)
def s1(img, t, T):
    d = farm(img, T); kettle(d, 160, 196, T); put(img, crouch, "idle", 100, 198, s=2)
    d = ImageDraw.Draw(img); tag(d, 110, 40, "MRS. CROUCH", "plain", after(T, at(1, .3))); tag(d, 160, 150, "MAKING SOAP", "plain", after(T, at(1, 1.6)))
@sc(2)
def s2(img, t, T):
    d = farm(img, T); kettle(d, 150, 196, T); d = ImageDraw.Draw(img)
    meat_rain(d, T, at(2, 1.6), 30, 1)
    put(img, crouch, "shock" if T > at(2, 1.8) else "idle", 110, 198, s=2)
    d = ImageDraw.Draw(img); caption(d, "...MEAT?!", after(T, at(2, 2.0)), y=20, font=F20, col=(255, 120, 110))
@sc(3)
def s3(img, t, T):
    d = dark(img, (40, 44, 70))
    for k, txt in enumerate(["RAIN", "HAIL"]):
        tag(d, 120 + k * 140, 60, txt, "plain", after(T, at(3, .1 + k * .8)), font=F16)
        if T > at(3, .5 + k * .8): d.line([120 + k * 140 - 30, 61, 120 + k * 140 + 30, 61], fill=(220, 50, 50), width=3)
    if T > at(3, 1.4):
        for k in range(5): chunk(d, 112 + k * 40, 150 - abs(math.sin(T * 4 + k)) * 12, 3, k)
    caption(d, "CHUNKS OF MEAT", after(T, at(3, 1.5)), y=176, col=(255, 120, 110))
@sc(4)
def s4(img, t, T):
    img.alpha_composite(SKIES["day"]); d = ImageDraw.Draw(img); d.rectangle([0, 176, W, H], fill=(88, 176, 64))
    meat_rain(d, T, at(4, 0) - 3, 70, 1, speed=40); put(img, crouch, "shock", 192, 198, s=3); d = ImageDraw.Draw(img)
    bubble(d, 192, 92, "IT'S SNOWING MEAT!", after(T, at(4, .4)))
@sc(5)
def s5(img, t, T):
    d = dark(img, (40, 44, 70))
    if T > at(5, .3): chunk(d, 110, 110, 5); tag(d, 110, 160, "~2 INCHES", "plain", after(T, at(5, .4)), font=F16)
    if T > at(5, 2.4): chunk(d, 270, 100, 10, 1); tag(d, 270, 160, "ONE: 4 INCHES!", "bad", after(T, at(5, 2.5)), font=F16)
@sc(6)
def s6(img, t, T):
    d = outdoor(img, T, 0, "day"); meat_ground(d, 60, 178, 1, (40, 344), 30)
    k = ease((T - at(6, .5)) / 1.5); x1 = 40 + 304 * k
    if T > at(6, .5): d.line([40, 170, x1, 170], fill=(255, 230, 80), width=2); d.line([40, 164, 40, 176], fill=(255, 230, 80), width=2)
    tag(d, 192, 60, "~100 YARDS LONG", "plain", after(T, at(6, 1.2)), font=F16); tag(d, 192, 100, "~50 YARDS WIDE", "plain", after(T, at(6, 2.8)), font=F16)
@sc(7)
def s7(img, t, T):
    d = farm(img, T); meat_ground(d, 20, 180, 1, (0, 260), 26)
    d.polygon([(192, 0), (150, 176), (234, 176)], fill=(255, 240, 170)); put(img, crouch, "cheer", 172, 198, s=2); put(img, husband, "cheer", 214, 198, s=2)
    d = ImageDraw.Draw(img); tag(d, 192, 30, "A SIGN FROM GOD?", "night", after(T, at(7, .8)), font=F16)
@sc(8)
def s8(img, t, T):
    d = farm(img, T); meat_ground(d, 20, 180, 1, (0, 384), 26)
    put(img, nb1, "walk", int(T * 6), 80 + min(t, 2) * 20, 198, s=2); put(img, nb2, "walk", int(T * 6) + 1, 120 + min(t, 2) * 20, 198, s=2)
    d = ImageDraw.Draw(img); bubble(d, 150, 110, "LET'S TASTE IT!", after(T, at(8, 1.4)))
@sc(9)
def s9(img, t, T):
    d = farm(img, T, house=False); meat_ground(d, 14, 182, 1)
    put(img, nb1, "laugh" if int(T * 4) % 2 else "idle", 150, 198, s=3); put(img, nb2, "laugh" if int(T * 4 + 1) % 2 else "idle", 240, 198, s=3, flip=True)
    d = ImageDraw.Draw(img); chunk(d, 170, 128 - (int(T * 4) % 2) * 3, 2); chunk(d, 220, 128 - (int(T * 4 + 1) % 2) * 3, 2, 1)
    caption(d, "NOM.", after(T, at(9, 1.0)), y=24, font=F20)
@sc(10)
def s10(img, t, T):
    d = dark(img, (40, 44, 70)); d = ImageDraw.Draw(img); caption(d, "VERDICT:", after(T, at(10, .1)), y=24, font=F20)
    if T > at(10, 1.0): put(img, sheep, "idle", 120, 170, s=4)
    if T > at(10, 1.9):
        put(img, sheep, "idle", 270, 170, s=4, tint=(0.35, (150, 105, 60))); d = ImageDraw.Draw(img)
        d.line([300, 118, 294, 100], fill=(120, 90, 60), width=3); d.line([310, 118, 316, 100], fill=(120, 90, 60), width=3); d.line([296, 106, 290, 102], fill=(120, 90, 60), width=2); d.line([314, 106, 320, 102], fill=(120, 90, 60), width=2)
    d = ImageDraw.Draw(img); tag(d, 120, 196, "LAMB?", "plain", after(T, at(10, 1.0)), font=F16); tag(d, 270, 196, "DEER?", "plain", after(T, at(10, 1.9)), font=F16)
@sc(11)
def s11(img, t, T):
    d = room(img, (150, 130, 100), (110, 80, 50)); desk(d, 230, 198, 120); chunk(d, 230, 172, 3)
    put(img, grocer, "shock" if T > at(11, 1.4) else "idle", 140, 198, s=3); d = ImageDraw.Draw(img); stink(d, 230, 160, T)
    tag(d, 192, 30, "LOCAL GROCER", "plain", after(T, at(11, .3))); tag(d, 192, 56, "\"OFFENSIVE TO THE EXTREME\"", "bad", after(T, at(11, 2.6)))
@sc(12)
def s12(img, t, T):
    d = dark(img, (40, 44, 70)); news(d, 192, 108, "FLESH DESCENDING\nIN A SHOWER", after(T, at(12, .2)), "THE NEW YORK TIMES")
    tag(d, 192, 180, "MARCH 1876", "plain", after(T, at(12, 2.0)))
@sc(13)
def s13(img, t, T):
    d = room(img, (90, 110, 120), (90, 70, 50)); desk(d, 192, 198, 200); microscope(d, 192, 178)
    for k in range(3): put(img, sci[k], "run", int(T * 8) + k, 90 + k * 100 + math.sin(T * 5 + k) * 6, 198, s=2, flip=k == 2)
    d = ImageDraw.Draw(img); caption(d, "SCIENTISTS!", after(T, at(13, .2)), y=20, font=F20)
@sc(14)
def s14(img, t, T):
    d = outdoor(img, T, t * 30, "day"); put(img, sci[0], "point", 110, 198, s=2)
    for k in range(6): d.ellipse([200 + k * 20 + (t * 40) % 20, 80 + (k % 2) * 16, 208 + k * 20 + (t * 40) % 20, 88 + (k % 2) * 16], fill=(120, 140, 90)); d.point((204 + k * 20 + (t * 40) % 20, 84 + (k % 2) * 16), fill=K)
    for k in range(4): d.line([180, 60 + k * 20, 360, 60 + k * 20 + 6], fill=(220, 230, 240))
    tag(d, 270, 140, "THEORY 1: DRIED FROG SPAWN", "plain", after(T, at(14, .5)))
@sc(15)
def s15(img, t, T):
    d = room(img, (90, 110, 120), (90, 70, 50)); put(img, sci[1], "point", 110, 198, s=2)
    d = ImageDraw.Draw(img); r = 30 + math.sin(T * 3) * 4 + (8 if T > at(15, 2.8) else 0)
    d.ellipse([260 - r - 1, 120 - r * .7 - 1, 260 + r + 1, 120 + r * .7 + 1], fill=K); d.ellipse([260 - r, 120 - r * .7, 260 + r, 120 + r * .7], fill=(90, 150, 90))
    d.ellipse([250, 108, 262, 116], fill=(150, 210, 150)); tag(d, 260, 40, "THEORY 2: NOSTOC", "plain", after(T, at(15, .8))); tag(d, 260, 180, "SWELLS AFTER RAIN", "plain", after(T, at(15, 2.6)))
@sc(16)
def s16(img, t, T):
    d = farm(img, T); d.ellipse([20, 14, 56, 50], fill=(255, 230, 90)); put(img, sci[1], "shock", 160, 198, s=2)
    d = ImageDraw.Draw(img); tag(d, 192, 40, "IT HAD NOT RAINED.", "bad", after(T, at(16, .6)), font=F16)
@sc(17)
def s17(img, t, T):
    d = room(img, (90, 110, 120), (90, 70, 50)); desk(d, 192, 198, 220); microscope(d, 120, 178); put(img, sci[2], "idle", 70, 198, s=2)
    d = ImageDraw.Draw(img)
    for k, txt in enumerate(["LUNG", "MUSCLE", "CARTILAGE"]):
        tag(d, 260, 60 + k * 34, txt, "done", after(T, at(17, 1.6 + k * .7)), font=F16)
@sc(18)
def s18(img, t, T):
    d = farm(img, T); meat_ground(d, 20, 180, 1); put(img, crouch, "idle", 150, 198, s=2); put(img, husband, "idle", 200, 198, s=2, flip=True)
    d = ImageDraw.Draw(img); caption(d, "SO... WHERE FROM?", after(T, at(18, .1)), y=24, font=F20)
@sc(19)
def s19(img, t, T):
    img.alpha_composite(SKIES["day"]); d = ImageDraw.Draw(img)
    k = ease((T - at(19, .2)) / 1.2); put(img, vulture, "fly", int(T * 4), 192, 150 - 40 * k, s=4)
    d = ImageDraw.Draw(img); caption(d, "VULTURES.", after(T, at(19, 1.0)), y=170, font=F20)
@sc(20)
def s20(img, t, T):
    d = outdoor(img, T, 0, "day"); scared = T > at(20, 1.4)
    put(img, vulture, "sit", 150, 196, s=3); put(img, sci[0], "point", 290, 198, s=2, flip=True); d = ImageDraw.Draw(img)
    if scared: tag(d, 150, 60, "THREATENED", "bad", after(T, at(20, 1.4)))
    if T > at(20, 2.6):
        for k in range(6): chunk(d, 186 + k * 6, 146 + ((T - at(20, 2.6)) * 60 + k * 9) % 40, 1, k)
        caption(d, "BLEURGH", after(T, at(20, 2.6)), y=20, font=F20, col=(150, 210, 90))
    tag(d, 192, 100, "LIGHTER = FASTER GETAWAY", "done", after(T, at(20, 4.0)))
@sc(21)
def s21(img, t, T):
    d = farm(img, T); d = ImageDraw.Draw(img)
    for k in range(5): put(img, vulture, "fly", int(T * 4) + k, (40 + k * 70 + t * 18) % (W + 40) - 20, 30 + (k % 2) * 14, s=1)
    d = ImageDraw.Draw(img); meat_rain(d, T, at(21, 1.6), 30, 1); tag(d, 120, 100, "OOPS.", "bad", after(T, at(21, 2.4)), font=F16)
@sc(22)
def s22(img, t, T):
    d = dark(img, (40, 44, 70)); d = ImageDraw.Draw(img)
    caption(d, "THE GREAT KENTUCKY", after(T, at(22, .1)), y=30, font=F20); caption(d, "MEAT SHOWER", after(T, at(22, .6)), y=58, font=F20, col=(255, 120, 110))
    caption(d, "= VULTURE VOMIT", after(T, at(22, 2.4)), y=110, font=F20, col=(150, 210, 90)); put(img, vulture, "sit", 192, 206, s=2)
@sc(23)
def s23(img, t, T):
    d = room(img, (70, 60, 80), (90, 70, 50)); R(d, 130, 150, 254, 198, (120, 80, 50)); jar(d, 192, 150, 2)
    d = ImageDraw.Draw(img); tag(d, 192, 30, "MUSEUM, LEXINGTON KY", "done", after(T, at(23, 1.8))); d.text((180, 104), "1876", font=F8, fill=(40, 40, 40))
@sc(24)
def s24(img, t, T):
    d = outdoor(img, T, 0, "day"); cauldron(d, 192, 192, T)
    for k in range(5): put(img, crowd[k], "cheer" if (int(T * 4) + k) % 2 else "idle", [60, 100, 280, 320, 140][k], 198, s=2, flip=k > 1 and k < 4)
    d = ImageDraw.Draw(img); tag(d, 192, 30, "MEAT SHOWER FESTIVAL", "done", after(T, at(24, .4)), font=F16); tag(d, 192, 70, "MYSTERY MEAT CHILI COOK-OFF", "plain", after(T, at(24, 2.4)))
@sc(25)
def s25(img, t, T):
    img.alpha_composite(SKIES["dawn"]); d = ImageDraw.Draw(img); d.rectangle([0, 176, W, H], fill=(88, 176, 64))
    for k in range(9): d.line([(k * 43 + t * 30) % W, (k * 37 + t * 140) % 176, (k * 43 + t * 30) % W - 3, (k * 37 + t * 140) % 176 + 8], fill=(160, 200, 240), width=2)
    put(img, crowd[3], "idle", 192, 198, s=3); d = ImageDraw.Draw(img)
    d.pieslice([156, 90, 228, 130], 180, 360, fill=(200, 50, 50)); d.line([192, 110, 192, 140], fill=K, width=2)
    caption(d, "BE GLAD IT'S NOT MEAT", after(T, at(25, 2.4)), y=24)
@sc(26)
def s26(img, t, T):
    d = farm(img, T); d.rectangle([0, 50, W, 116], fill=(30, 30, 50))
    caption(d, "FOLLOW FOR MORE", after(T, at(26, .1)), y=60); caption(d, "HISTORY'S DUMBEST MOMENTS", after(T, at(26, .6)), y=86, col=(255, 230, 150))
E.pops = [at(i, .4) for i in range(len(E.TS))]; E.thuds = [at(2, 1.6), at(22, 2.4)]
if __name__ == "__main__": run_video(E.scenes, E.DUR, argv=sys.argv)
