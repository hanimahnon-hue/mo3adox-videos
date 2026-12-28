import sys; from kit import *
E = Ep("../work/ep16_toledo_war"); at = E.at; sc = E.scene
mason = P(dict(coat=(40, 60, 140), pants=(220, 220, 210), hair=(90, 60, 40), hat="top", hatc=(30, 30, 36)))
lucas = P(dict(coat=(60, 50, 40), pants=(60, 60, 66), hair=(170, 170, 170), beard="full", hat="top", hatc=(30, 30, 36)))
mimil = P(dict(coat=(50, 70, 150), pants=(200, 200, 190), hair=(60, 40, 30), hat="cap", hatc=(50, 70, 150), item="rifle"))
mimil2 = P(dict(coat=(50, 70, 150), pants=(200, 200, 190), hair=(30, 24, 20), beard="full", hat="cap", hatc=(50, 70, 150), item="rifle"))
ohmil = P(dict(coat=(160, 50, 50), pants=(200, 200, 190), hair=(60, 40, 30), hat="cap", hatc=(160, 50, 50), item="rifle"))
surv = P(dict(coat=(140, 110, 70), pants=(80, 70, 50), hair=(60, 40, 30), hat="straw", hatc=(220, 190, 110), item="telescope"))
surv2 = P(dict(coat=(120, 100, 70), pants=(80, 70, 50), hair=(40, 30, 26), beard="mustache", hat="straw", hatc=(220, 190, 110), item="stick"))
sheriff = P(dict(coat=(90, 70, 50), pants=(60, 60, 66), hair=(40, 30, 26), beard="mustache", hat="bowler", hatc=(40, 36, 30), item="medal"))
two = P(dict(coat=(60, 120, 70), pants=(80, 70, 60), hair=(150, 100, 50)))
one = P(dict(coat=(120, 60, 120), pants=(80, 70, 60), hair=(150, 100, 50)))
jackson = P(dict(coat=(30, 30, 36), pants=(30, 30, 36), hair=(240, 240, 240), item="paper"))
congress = P(dict(coat=(40, 40, 50), pants=(40, 40, 50), hair=(120, 100, 80), item="paper"))
fan1 = P(dict(coat=(30, 50, 130), pants=(220, 200, 60), hair=(60, 40, 30)))
fan2 = P(dict(coat=(190, 30, 40), pants=(200, 200, 200), hair=(40, 30, 26)))
WATER, MIC, OHC, STRIP, GOLD = (70, 130, 200), (120, 170, 110), (200, 180, 110), (220, 70, 60), (240, 200, 70)
SWAMP = (96, 120, 70)

def ohmap(d, T, wrong=0, strip_pop=0, up=0, owner=None, toledo=True):
    """Simple map: Lake Michigan (left), Michigan mitten, Ohio below, Lake Erie right; strip between."""
    d.rectangle([0, 0, W, H], fill=(60, 40, 30)); d.rectangle([20, 8, W - 20, H - 8], fill=(228, 206, 160))
    d.polygon([(110, 10), (148, 10), (150, 120), (138, 140), (118, 136), (108, 70)], fill=WATER)  # Lake Michigan
    if up: d.polygon([(40, 14), (210, 14), (230, 30), (150, 34), (100, 40), (40, 30)], fill=MIC if up < 2 else (140, 150, 160))
    d.polygon([(152, 30), (190, 18), (230, 40), (248, 80), (250, 126), (152, 126)], fill=MIC)  # mitten
    d.polygon([(150, 140), (262, 140), (270, 200), (150, 200)], fill=OHC)
    d.polygon([(258, 128), (350, 100), (362, 118), (280, 148), (262, 142)], fill=WATER)  # Lake Erie
    sc_ = owner or (STRIP if strip_pop else (228, 206, 160))
    d.rectangle([152, 127, 258, 139], fill=sc_)
    d.text((182, 70), "MICHIGAN", font=F8, fill=(30, 60, 30)); d.text((192, 168), "OHIO", font=F8, fill=(90, 60, 20))
    if toledo: d.ellipse([250, 130, 256, 136], fill=K); d.text((222, 142), "TOLEDO", font=F8, fill=(60, 30, 20)) if strip_pop or owner else None
    if wrong:  # two different border lines
        k = min(1, wrong); d.line([152, 127, 152 + 106 * k, 127], fill=(30, 60, 160), width=2); d.line([152, 139, 152 + 106 * k, 139], fill=(180, 30, 30), width=2)
    return d
def swamp(img, T, camx=0):
    d = outdoor(img, T, camx, "day", ground=SWAMP)
    for k in range(6): x = (k * 70 - camx) % (W + 60) - 30; d.ellipse([x, 186 + (k % 3) * 8, x + 40, 192 + (k % 3) * 8], fill=(70, 110, 120))
    for k in range(14):
        x = (k * 29 - camx) % (W + 20) - 10
        for j in (-2, 0, 2): d.line([x + j, 178, x + j * 2, 166 - (k % 3) * 3], fill=(60, 100, 50))
    return d
def town(d, x0=200):
    for k in range(4):
        x = x0 + k * 44; h_ = 30 + (k % 2) * 10
        R(d, x, 176 - h_, x + 34, 176, (200, 170, 130)); d.polygon([(x - 3, 176 - h_), (x + 17, 160 - h_), (x + 37, 176 - h_)], fill=(140, 60, 50))
        R(d, x + 13, 162, x + 21, 176, (90, 60, 40))
def sign(d, x, y, text):
    d.line([x, y, x, y - 30], fill=(100, 70, 40), width=3); tw = d.textlength(text, font=F8)
    R(d, x - tw / 2 - 4, y - 42, x + tw / 2 + 4, y - 28, (200, 160, 100)); d.text((x - tw / 2, y - 40), text, font=F8, fill=(60, 30, 20))
def pine(d, x, y, snow=False):
    R(d, x - 2, y - 8, x + 2, y, (100, 70, 40))
    for k in range(3):
        w = 14 - k * 4; yy = y - 8 - k * 9
        d.polygon([(x - w, yy), (x, yy - 14), (x + w, yy)], fill=(40, 100, 60))
        if snow: d.polygon([(x - 3, yy - 10), (x, yy - 14), (x + 3, yy - 10)], fill=(250, 250, 250))
def rock(d, x, y, col, s=1):
    d.polygon([(x - 8 * s, y), (x - 5 * s, y - 8 * s), (x + 3 * s, y - 10 * s), (x + 9 * s, y - 3 * s), (x + 7 * s, y)], fill=K)
    d.polygon([(x - 7 * s, y - 1), (x - 4 * s, y - 7 * s), (x + 3 * s, y - 9 * s), (x + 8 * s, y - 3 * s), (x + 6 * s, y - 1)], fill=col)
    d.point((x, y - 5 * s), fill=lt(col, 70))
def football(d, x, y, s=1):
    d.ellipse([x - 9 * s, y - 5 * s, x + 9 * s, y + 5 * s], fill=K); d.ellipse([x - 8 * s, y - 4 * s, x + 8 * s, y + 4 * s], fill=(140, 80, 40))
    d.line([x - 4 * s, y, x + 4 * s, y], fill=(250, 250, 250))
    for k in (-2, 0, 2): d.line([x + k * s, y - 1 * s, x + k * s, y + 1 * s], fill=(250, 250, 250))
def snowfall(d, T):
    for i in range(60): r = random.Random(i); x = (r.uniform(0, W) + T * 6) % W; y = (r.uniform(0, H) + T * 30) % H; d.point((x, y), fill=(250, 250, 255))
def hall(img):
    d = room(img, (170, 150, 120), (110, 80, 50))
    for k in range(5): R(d, 30 + k * 76, 30, 44 + k * 76, 150, (230, 220, 200))
    return d

@sc(0)
def s0(img, t, T):
    d = swamp(img, T, int(t * 6)); put(img, mimil, "idle", 90, 196, s=3); put(img, ohmil, "idle", 300, 196, s=3, flip=True); d = ImageDraw.Draw(img)
    caption(d, "OHIO  VS  MICHIGAN", after(T, .3), y=14, font=F20); tag(d, 192, 70, "OVER A SWAMP?!", "bad", after(T, at(0, 3.6)), font=F16)
@sc(1)
def s1(img, t, T):
    d = parch(img); tw = d.textlength("THE TOLEDO WAR", font=F20); d.text((W / 2 - tw / 2, 50), "THE TOLEDO WAR", font=F20, fill=(90, 50, 30))
    d.text((W / 2 - d.textlength("1835 - 1836", font=F16) / 2, 82), "1835 - 1836", font=F16, fill=(120, 80, 50)); tag(d, 192, 150, "100% REAL", "done", after(T, at(1, 1.4)), font=F16)
@sc(2)
def s2(img, t, T):
    d = ImageDraw.Draw(img); ohmap(d, T, toledo=False)
    tag(d, 300, 60, "BAD MAP", "bad", after(T, at(2, .3)), font=F16)
@sc(3)
def s3(img, t, T):
    d = ImageDraw.Draw(img); ohmap(d, T, toledo=False)
    tag(d, 300, 40, "1787", "lock", after(T, at(3, .2)), font=F16)
    p = ease((T - at(3, 4.0)) / 1.2); yy = int(140 - p * 20); d.line([100, yy, 160, yy], fill=(200, 30, 30), width=2); d.polygon([(150, yy - 4), (160, yy), (150, yy + 4)], fill=(200, 30, 30))
    tag(d, 70, 120, "TOO FAR NORTH", "bad", after(T, at(3, 5.0)))
@sc(4)
def s4(img, t, T):
    d = ImageDraw.Draw(img); ohmap(d, T, wrong=(T - at(4, .6)) / 1.6, toledo=False)
    tag(d, 310, 60, "MICHIGAN'S LINE", "plain", after(T, at(4, 1.4))); tag(d, 310, 170, "OHIO'S LINE", "plain", after(T, at(4, 2.2)))
@sc(5)
def s5(img, t, T):
    d = ImageDraw.Draw(img); blink = int(T * 3) % 2; ohmap(d, T, strip_pop=blink or T > at(5, 4.0), wrong=1)
    tag(d, 90, 150, "468 SQ MILES", "bad", after(T, at(5, 2.0)), font=F16); tag(d, 300, 180, "TOLEDO", "lock", after(T, at(5, 4.6)), font=F16)
@sc(6)
def s6(img, t, T):
    d = hall(img); put(img, mason, "idle", 192, 196, s=4); d = ImageDraw.Draw(img); flag(d, 300, 150)
    tag(d, 192, 30, "STEVENS T. MASON", "plain", after(T, at(6, .8)), font=F16); tag(d, 100, 80, "AGE: 23", "lock", after(T, at(6, 2.0)), font=F16)
    tag(d, 300, 90, "THE BOY GOVERNOR", "done", after(T, at(6, 3.6)))
@sc(7)
def s7(img, t, T):
    d = hall(img); put(img, lucas, "idle", 192, 196, s=4); d = ImageDraw.Draw(img)
    tag(d, 192, 24, "ROBERT LUCAS, OHIO", "plain", after(T, at(7, .3)), font=F16); bubble(d, 262, 100, "A KID? HA.", after(T, at(7, 1.6)))
@sc(8)
def s8(img, t, T):
    d = swamp(img, T); k = ease((T - at(8, 2.0)) / 2)
    for n, fn in enumerate((mimil, mimil2, mimil)): put(img, fn, "walk" if k < 1 else "idle", int(T * 8), int(-30 + n * 36 + k * 90), 196, s=3)
    for n, fn in enumerate((ohmil, ohmil, ohmil)): put(img, fn, "walk" if k < 1 else "idle", int(T * 8), int(414 - n * 36 - k * 90), 196, s=3, flip=True)
    d = ImageDraw.Draw(img); paperdoc(d, 120, 70, "LAW: OURS"); paperdoc(d, 264, 70, "LAW: OURS"); tag(d, 192, 26, "MILITIA CALLED UP", "bad", after(T, at(8, 4.0)), font=F16)
@sc(9)
def s9(img, t, T):
    d = swamp(img, T, int(t * 10)); put(img, surv, "idle", 170, 196, s=3); put(img, surv2, "walk", int(T * 6), 230, 196, s=3); d = ImageDraw.Draw(img)
    for x in (60, 110): d.line([x, 186, x, 170], fill=(240, 240, 240), width=2); d.rectangle([x - 1, 168, x + 1, 172], fill=(220, 40, 40))
    tag(d, 192, 30, "OHIO SURVEYORS", "lock", after(T, at(9, .4)), font=F16)
@sc(10)
def s10(img, t, T):
    d = swamp(img, T); put(img, mimil, "fire", 100, 196, s=3); put(img, mimil2, "fire", 150, 196, s=3); d = ImageDraw.Draw(img)
    if int(T * 4) % 2: [d.line([x + 20, 136, x + 30, 110], fill=(255, 230, 120), width=2) for x in (100, 150)]
    tag(d, 120, 40, "BANG! BANG!", "bad", after(T, at(10, .5)), font=F16); tag(d, 290, 80, "(INTO THE AIR)", "plain", after(T, at(10, 2.4)))
@sc(11)
def s11(img, t, T):
    d = swamp(img, T, int(t * 40)); k = (T - at(11, 0)) * 60
    put(img, surv, "run", int(T * 10), int(220 + k), 196, s=3); put(img, surv2, "run", int(T * 10), int(180 + k), 196, s=3)
    d = ImageDraw.Draw(img); caption(d, "9 ARRESTED", after(T, at(11, 1.8)), y=20, font=F20)
@sc(12)
def s12(img, t, T):
    d = parch(img); t1 = "BATTLE OF"; t2 = "PHILLIPS CORNERS"
    d.text((W / 2 - d.textlength(t1, font=F16) / 2, 40), t1, font=F16, fill=(90, 50, 30)); d.text((W / 2 - d.textlength(t2, font=F20) / 2, 64), t2, font=F20, fill=(90, 50, 30))
    tag(d, 192, 150, "DEATHS: 0", "done", after(T, at(12, 2.2)), font=F16)
@sc(13)
def s13(img, t, T):
    d = city(img, T, 0); k = ease((T - at(13, .3)) / 1.6); put(img, sheriff, "walk" if k < 1 else "point", int(T * 8), int(40 + k * 120), 196, s=3)
    put(img, two, "idle", 280, 196, s=3, flip=True); d = ImageDraw.Draw(img)
    tag(d, 160, 60, "MICHIGAN SHERIFF", "lock", after(T, at(13, 1.0))); tag(d, 280, 90, "TWO STICKNEY", "plain", after(T, at(13, 3.4)), font=F16)
@sc(14)
def s14(img, t, T):
    d = city(img, T, 0); put(img, two, "laugh", 150, 196, s=3); d = ImageDraw.Draw(img)
    caption(d, "HIS NAME: TWO", after(T, at(14, .2)), y=20, font=F20)
    if T > at(14, 1.8): put(img, one, "cheer", 240, 196, s=3); d = ImageDraw.Draw(img); tag(d, 240, 100, "ONE?", "plain", after(T, at(14, 2.0)), font=F16); tag(d, 240, 200, "LEGEND SAYS", "lock", after(T, at(14, 2.4)))
@sc(15)
def s15(img, t, T):
    d = city(img, T, 0); put(img, two, "point", 170, 196, s=3); put(img, sheriff, "shock" if T > at(15, .9) else "idle", 220, 196, s=3, flip=True); d = ImageDraw.Draw(img)
    tag(d, 192, 40, "PENKNIFE!", "bad", after(T, at(15, .9)), font=F16)
@sc(16)
def s16(img, t, T):
    d = room(img, (220, 220, 210), (140, 130, 120)); put(img, sheriff, "idle", 192, 196, s=4); d = ImageDraw.Draw(img)
    R(d, 180, 132, 192, 136, (250, 250, 250)); tag(d, 192, 30, "HE SURVIVED", "done", after(T, at(16, .2)), font=F16)
    tag(d, 192, 200, "ONLY BLOOD OF THE WAR", "bad", after(T, at(16, 1.6)))
@sc(17)
def s17(img, t, T):
    d = swamp(img, T, int(t * 20)); fns = (mimil, mimil2) * 5
    for n, fn in enumerate(fns): put(img, fn, "walk", int(T * 8) + n, int(20 + n * 34 + (T - at(17)) * 8) % (W + 40) - 20, 196 + (n % 2) * 4, s=2)
    d = ImageDraw.Draw(img); counter(d, int(1000 * ease((T - at(17, 1.2)) / 1.6)), "MICHIGAN MILITIA (ABOUT)", y=24, prefix="~")
@sc(18)
def s18(img, t, T):
    d = room(img, (236, 236, 230), (110, 70, 40)); desk(d, 192, 198, 140); put(img, jackson, "point", 150, 196, s=4); d = ImageDraw.Draw(img)
    tag(d, 192, 26, "PRESIDENT ANDREW JACKSON", "plain", after(T, at(18, .4)), font=F16); paperdoc(d, 270, 160, "FIRED")
    tag(d, 270, 90, "MASON: REMOVED", "bad", after(T, at(18, 2.6)))
@sc(19)
def s19(img, t, T):
    d = hall(img); put(img, congress, "idle", 192, 196, s=4); d = ImageDraw.Draw(img); tag(d, 192, 30, "CONGRESS", "lock", after(T, at(19, .2)), font=F16)
    bubble(d, 192, 92, "LET'S MAKE A DEAL", after(T, at(19, .9)))
@sc(20)
def s20(img, t, T):
    d = ImageDraw.Draw(img); ohmap(d, T, owner=OHC if T > at(20, .8) else STRIP, up=1 if T > at(20, 3.6) else 0)
    tag(d, 90, 150, "TOLEDO -> OHIO", "lock", after(T, at(20, .8))); tag(d, 320, 60, "STATEHOOD", "done", after(T, at(20, 2.4))); tag(d, 300, 20, "+ UPPER PENINSULA", "done", after(T, at(20, 3.8)))
@sc(21)
def s21(img, t, T):
    d = outdoor(img, T, 0, "dawn", ground=(236, 240, 246))
    for k in range(9): pine(d, 20 + k * 44, 178, snow=True)
    snowfall(d, T); put(img, mason, "shock", 192, 196, s=3); d = ImageDraw.Draw(img); bubble(d, 192, 100, "NO THANKS!", after(T, at(21, .2)))
@sc(22)
def s22(img, t, T):
    d = hall(img); snowfall(d, T)
    for n in range(5): put(img, P(dict(coat=(70 + n * 20, 60, 90), pants=(60, 60, 66), hair=(60, 40, 30), hat="top", hatc=(30, 30, 36))), "cheer" if T > at(22, 5.2) else "idle", int(T * 3), 70 + n * 60, 196, s=3)
    d = ImageDraw.Draw(img); caption(d, "THE FROSTBITTEN CONVENTION", after(T, at(22, 1.8)), y=14, col=(180, 220, 255)); tag(d, 192, 60, "DEC 1836: YES!", "done", after(T, at(22, 5.2)), font=F16)
@sc(23)
def s23(img, t, T):
    d = parch(img); flag(d, 192, 160); caption(d, "STATE #26", after(T, at(23, .3)), y=26, col=(255, 214, 70), font=F20)
    tag(d, 192, 186, "MICHIGAN, JAN 1837", "done", after(T, at(23, 2.4)), font=F16)
@sc(24)
def s24(img, t, T):
    d = outdoor(img, T, 0, "day", ground=(110, 100, 90))
    for k in range(5): pine(d, 30 + k * 80, 178)
    put(img, surv2, "cheer", 192, 196, s=3); d = ImageDraw.Draw(img)
    if T > at(24, 2.0): rock(d, 120, 190, (200, 110, 60), 2); tag(d, 120, 140, "COPPER", "done", after(T, at(24, 2.0)))
    if T > at(24, 3.0): rock(d, 270, 190, (120, 110, 120), 2); tag(d, 270, 140, "IRON", "done", after(T, at(24, 3.0)))
@sc(25)
def s25(img, t, T):
    d = ImageDraw.Draw(img); ohmap(d, T, owner=OHC, up=1)
    for k in range(int(min(8, (T - at(25, 2.0)) * 4))): r = random.Random(k); coins(d, int(r.uniform(60, 200)), int(r.uniform(22, 36)), 1)
    tag(d, 90, 160, "LOST: TOLEDO", "bad", after(T, at(25, .6))); tag(d, 270, 60, "WON: 9,000 SQ MI", "done", after(T, at(25, 2.4)), font=F16)
@sc(26)
def s26(img, t, T):
    d = outdoor(img, T, 0, "day", ground=(70, 150, 60))
    for x in range(40, W, 60): d.line([x, 176, x - 30, H], fill=(240, 240, 240))
    put(img, fan1, "cheer", int(T * 6), 110, 196, s=3); put(img, fan2, "cheer", int(T * 6) + 1, 274, 196, s=3, flip=True); d = ImageDraw.Draw(img)
    fy = 120 - abs(math.sin((T - at(26)) * 2.5)) * 50; football(d, int(192 + math.cos((T - at(26)) * 2.5) * 50), int(fy), 2)
    caption(d, "STILL FIGHTING...", after(T, at(26, .2)), y=14, font=F20); tag(d, 192, 50, "AT FOOTBALL", "done", after(T, at(26, 2.0)), font=F16)
@sc(27)
def s27(img, t, T):
    d = swamp(img, T); d.rectangle([0, 84, W, 150], fill=(30, 30, 50))
    caption(d, "FOLLOW FOR MORE", after(T, at(27, .1)), y=94); caption(d, "HISTORY'S DUMBEST MOMENTS", after(T, at(27, .6)), y=120, col=(255, 230, 150))
E.pops = [at(i, .4) for i in range(len(E.TS))]; E.thuds = [at(10, .5), at(15, .9), at(18, 2.6), at(11, 1.8)]
if __name__ == "__main__": run_video(E.scenes, E.DUR, argv=sys.argv)
