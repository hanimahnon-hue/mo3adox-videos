import sys; from kit import *
E = Ep("../work/ep14_mars_orbiter"); at = E.at; sc = E.scene
eng1 = P(dict(coat=(236, 236, 240), pants=(50, 50, 70), hair=(90, 60, 40), item="paper"))
eng1b = P(dict(coat=(236, 236, 240), pants=(50, 50, 70), hair=(90, 60, 40)))
eng2 = P(dict(coat=(60, 90, 150), pants=(40, 40, 50), hair=(40, 30, 26), beard="mustache"))
eng3 = P(dict(coat=(150, 60, 60), pants=(40, 40, 50), hair=(160, 120, 70), dress=True))
boss = P(dict(coat=(40, 40, 50), pants=(40, 40, 50), hair=(150, 150, 150)))
teacher = P(dict(coat=(120, 80, 50), pants=(60, 50, 40), hair=(70, 50, 40), dress=True))
kid1 = P(dict(coat=(200, 80, 60), pants=(40, 60, 120), hair=(50, 40, 30)))
kid2 = P(dict(coat=(70, 150, 90), pants=(60, 60, 60), hair=(200, 160, 80)))
GOLD, RED, MARS, MARS_D = (240, 200, 70), (200, 40, 40), (200, 96, 56), (160, 70, 40)
SR = random.Random(7); SPACE_STARS = [(SR.uniform(0, W), SR.uniform(0, H)) for _ in range(140)]

def starfield(img, T, col=(10, 10, 26)):
    d = ImageDraw.Draw(img); d.rectangle([0, 0, W, H], fill=col)
    for i, (x, y) in enumerate(SPACE_STARS):
        b = 160 + int(90 * abs(math.sin(T * 1.5 + i)))
        d.point((x, y), fill=(b, b, min(255, b + 20)))
    return d
def planet(d, x, y, r, col=MARS, dark=MARS_D, clouds=False):
    d.ellipse([x - r - 1, y - r - 1, x + r + 1, y + r + 1], fill=K); d.ellipse([x - r, y - r, x + r, y + r], fill=col)
    for k in range(7):
        rr = random.Random(k + 3); cx, cy, cr = x + rr.uniform(-.6, .6) * r, y + rr.uniform(-.6, .6) * r, rr.uniform(.06, .16) * r
        d.ellipse([cx - cr, cy - cr, cx + cr, cy + cr], fill=dark)
    d.ellipse([x - r * .35, y - r, x + r * .35, y - r * .82], fill=(240, 236, 230))
    if clouds:
        for k in range(3): yy = y - r * .3 + k * r * .3; d.line([x - r * .5, yy, x + r * .3, yy], fill=(236, 210, 190), width=2)
def earth(d, x, y, r):
    d.ellipse([x - r - 1, y - r - 1, x + r + 1, y + r + 1], fill=K); d.ellipse([x - r, y - r, x + r, y + r], fill=(50, 110, 200))
    d.ellipse([x - r * .5, y - r * .5, x + r * .1, y + r * .3], fill=(80, 160, 70)); d.ellipse([x + r * .1, y, x + r * .6, y + r * .6], fill=(80, 160, 70))
def orbiter(d, x, y, s=1, flame=0, glow=0):
    """spacecraft centred at x,y; s = pixel scale."""
    def r(a, b, c, e, col, o=True): R(d, x + a * s, y + b * s, x + c * s, y + e * s, col, o)
    d.line([x - 6 * s, y, x - 12 * s, y], fill=(150, 150, 160), width=max(1, s))
    r(-34, -7, -12, 7, (50, 70, 150)); [d.line([x + gx * s, y - 7 * s, x + gx * s, y + 7 * s], fill=(110, 140, 220)) for gx in (-29, -23, -17)]
    d.line([x - 34 * s, y, x - 12 * s, y], fill=(110, 140, 220))
    body = mixc(GOLD, (255, 120, 40), glow); r(-6, -8, 8, 8, body)
    d.line([x - 4 * s, y - 4 * s, x + 6 * s, y - 4 * s], fill=dk(body, .8)); d.line([x - 4 * s, y + 3 * s, x + 6 * s, y + 3 * s], fill=dk(body, .8))
    d.ellipse([x + 1 * s, y - 18 * s, x + 11 * s, y - 8 * s], fill=K); d.ellipse([x + 2 * s, y - 17 * s, x + 10 * s, y - 9 * s], fill=(220, 220, 228))
    d.line([x + 6 * s, y - 13 * s, x + 6 * s, y - 8 * s], fill=K)
    r(-2, 8, 4, 11, (90, 90, 100))
    if flame: fl = int(flame * (6 + (int(time_t[0] * 20) % 2) * 3)); d.polygon([(x - 1 * s, y + 11 * s), (x + 3 * s, y + 11 * s), (x + 1 * s, y + (11 + fl) * s)], fill=(255, 170, 60))
time_t = [0]
def dashes(d, pts, col, on=True):
    for i in range(0, len(pts) - 1, 2 if on else 1): d.line([pts[i], pts[i + 1]], fill=col, width=2)
def rocket(d, x, y):
    R(d, x - 6, y - 60, x + 6, y, (236, 236, 236)); d.polygon([(x - 6, y - 60), (x, y - 74), (x + 6, y - 60)], fill=K); d.polygon([(x - 5, y - 60), (x, y - 72), (x + 5, y - 60)], fill=(200, 60, 50))
    d.polygon([(x - 6, y), (x - 13, y + 4), (x - 6, y - 12)], fill=(120, 120, 130)); d.polygon([(x + 6, y), (x + 13, y + 4), (x + 6, y - 12)], fill=(120, 120, 130))
    d.rectangle([x - 5, y - 40, x + 5, y - 36], fill=(60, 100, 170))
def screen(d, x, y, col=(40, 200, 120), text=""):
    R(d, x - 18, y - 30, x + 18, y - 6, (60, 60, 70)); d.rectangle([x - 15, y - 27, x + 15, y - 9], fill=(16, 30, 24))
    if text: d.text((x - d.textlength(text, font=F8) / 2, y - 23), text, font=F8, fill=col)
    d.rectangle([x - 3, y - 6, x + 3, y - 2], fill=(60, 60, 70))
def office(img, wall=(170, 170, 160)):
    d = room(img, wall, (110, 110, 120)); window(d, 280, 40, 70, 50); return d
def sign(d, x, y, text, col):
    R(d, x - 62, y - 40, x + 62, y, col); d.text((x - d.textlength(text, font=F20) / 2, y - 31), text, font=F20, fill=(255, 255, 255))
def mars_limb(img, T):
    d = starfield(img, T); d.ellipse([-200, 140, 584, 760], fill=K); d.ellipse([-199, 141, 583, 759], fill=MARS)
    for k in range(8): rr = random.Random(k); cx = rr.uniform(0, W); cy = rr.uniform(160, 216); d.ellipse([cx - 14, cy - 5, cx + 14, cy + 5], fill=MARS_D)
    d.ellipse([-210, 128, 594, 772], outline=(240, 170, 130))
    return d

@sc(0)
def s0(img, t, T):
    time_t[0] = T; d = starfield(img, T); planet(d, 300, 120, 70)
    orbiter(d, int(40 + t * 22), 70, 2); caption(d, "MARS, 1999", after(T, .3), y=14, font=F20)
    tag(d, 110, 190, "LOST: 1 SPACECRAFT", "bad", after(T, at(0, 3.0)), font=F16)
@sc(1)
def s1(img, t, T):
    time_t[0] = T; d = starfield(img, T); planet(d, 330, 170, 90, clouds=True); orbiter(d, 170, 110 + int(math.sin(T * 2) * 3), 3)
    tag(d, 160, 26, "MARS CLIMATE ORBITER", "lock", after(T, at(1, .6)), font=F16); tag(d, 300, 60, "WEATHER ROBOT", "done", after(T, at(1, 3.0)))
@sc(2)
def s2(img, t, T):
    d = dark(img, (24, 30, 46)); v = int(125_000_000 * ease((T - at(2, .2)) / 1.6))
    counter(d, v, "US DOLLARS", y=50, prefix="$")
    for k in range(5): coins(d, 70 + k * 60, 180, 2 + (k * 2) % 5)
@sc(3)
def s3(img, t, T):
    d = outdoor(img, T, 0, "dawn", ground=(200, 190, 150)); k = ease((T - at(3, .8)) / 2.5); y = int(170 - k * 220)
    d.rectangle([150, 100, 156, 176], fill=(140, 60, 40))
    rocket(d, 192, y)
    if k > 0:
        for i in range(8): rr = random.Random(i + int(T * 10)); d.ellipse([192 - 10 + rr.uniform(-8, 8), y + 4 + i * 6, 192 + 10 + rr.uniform(-8, 8), y + 14 + i * 6], fill=(240, 230, 220))
        d.polygon([(186, y + 4), (198, y + 4), (192, y + 22)], fill=(255, 170, 60))
    tag(d, 100, 40, "FLORIDA, DEC 1998", "lock", after(T, at(3, .3)), font=F16)
@sc(4)
def s4(img, t, T):
    time_t[0] = T; d = starfield(img, T); earth(d, 40, 160, 22); planet(d, 340, 60, 30)
    k = ease((T - at(4, .2)) / 2.6); pts = [(40 + i * 15, 160 - i * 5 - math.sin(i / 20 * math.pi) * 30) for i in range(21)]
    n = int(k * 20); dashes(d, pts[:n + 1], (200, 200, 220))
    x, y = pts[n]; orbiter(d, int(x), int(y), 1); tag(d, 192, 196, "9+ MONTHS IN SPACE", "plain", after(T, at(4, 1.2)), font=F16)
@sc(5)
def s5(img, t, T):
    time_t[0] = T; d = starfield(img, T); orbiter(d, 192, 110, 3)
    for k in range(3):
        ph = (T * 1.2 + k / 3) % 1; px = 192 - 50 - ph * 60; d.ellipse([px - 6 - ph * 8, 140 - 6 - ph * 8, px + 6 + ph * 8, 140 + 6 + ph * 8], outline=(230, 230, 240))
    tag(d, 80, 70, "PUFF!", "plain", after(T, at(5, .8)), font=F16); tag(d, 300, 190, "TINY COURSE FIXES", "done", after(T, at(5, 1.6)))
@sc(6)
def s6(img, t, T):
    d = office(img); desk(d, 150, 198, 120); screen(d, 150, 178, text="DATA"); d = ImageDraw.Draw(img)
    put(img, eng1, "idle", 90, 196, s=3); put(img, eng2, "idle", 220, 196, s=3); d = ImageDraw.Draw(img)
    tag(d, 160, 24, "LOCKHEED MARTIN", "lock", after(T, at(6, .8)), font=F16); tag(d, 160, 50, "COLORADO", "plain", after(T, at(6, 1.8)))
    tag(d, 310, 120, "THRUSTER NUMBERS", "plain", after(T, at(6, 3.0)))
@sc(7)
def s7(img, t, T):
    d = office(img, (150, 160, 180)); desk(d, 192, 198, 200); screen(d, 150, 178, text="NAV"); screen(d, 236, 178, text="MARS")
    put(img, eng3, "idle", 70, 196, s=3); put(img, eng1b, "point", 320, 196, s=3, flip=True); d = ImageDraw.Draw(img)
    tag(d, 192, 24, "NASA NAVIGATION", "lock", after(T, at(7, .5)), font=F16); tag(d, 192, 50, "CALIFORNIA", "plain", after(T, at(7, 1.5)))
@sc(8)
def s8(img, t, T):
    d = dark(img, (30, 26, 38)); caption(d, "JUST ONE", after(T, at(8, .0)), y=70, font=F20)
    caption(d, "TINY PROBLEM...", after(T, at(8, .6)), y=100, col=(255, 140, 120), font=F20)
@sc(9)
def s9(img, t, T):
    d = office(img); put(img, eng2, "point", 120, 196, s=4); d = ImageDraw.Draw(img); sign(d, 250, 150, "POUNDS", (60, 100, 170))
    tag(d, 120, 26, "TEAM COLORADO", "plain", after(T, at(9, .2)), font=F16)
@sc(10)
def s10(img, t, T):
    d = office(img, (150, 160, 180)); put(img, eng3, "point", 260, 196, s=4, flip=True); d = ImageDraw.Draw(img); sign(d, 120, 150, "NEWTONS", (60, 140, 80))
    tag(d, 260, 26, "TEAM CALIFORNIA", "plain", after(T, at(10, .2)), font=F16)
@sc(11)
def s11(img, t, T):
    d = office(img); put(img, eng2, "laugh", 140, 196, s=3); put(img, eng3, "laugh", 240, 196, s=3, flip=True); d = ImageDraw.Draw(img)
    caption(d, "NOBODY NOTICED.", after(T, at(11, .1)), y=24, font=F20)
@sc(12)
def s12(img, t, T):
    d = parch(img); d.text((60, 40), "1 POUND-FORCE SECOND", font=F16, fill=(60, 40, 30)); d.text((60, 70), "= 4.45 NEWTON-SECONDS", font=F16, fill=(60, 40, 30))
    tag(d, 192, 130, "OFF BY 4.45x", "bad", after(T, at(12, 1.6)), font=F16); tag(d, 192, 168, "EVERY SINGLE PUSH", "plain", after(T, at(12, 2.6)))
@sc(13)
def s13(img, t, T):
    time_t[0] = T; d = starfield(img, T); planet(d, 280, 130, 80); fl = 1 if T > at(13, 2.0) else 0
    orbiter(d, 110, 80, 2, flame=fl); tag(d, 110, 190, "SEPT 23, 1999", "lock", after(T, at(13, .6)), font=F16)
    if fl: tag(d, 110, 26, "ENGINE ON!", "done", after(T, at(13, 2.0)))
def limb_path(d, alt, k, col):
    pts = [(int(-10 + i * 20), int(140 - alt - 60 + (i - 10) ** 2 * 0.6)) for i in range(21)]
    n = max(1, int(k * 20)); dashes(d, pts[:n + 1], col); return pts[n]
@sc(14)
def s14(img, t, T):
    time_t[0] = T; d = mars_limb(img, T); x, y = limb_path(d, 40, ease((T - at(14, .2)) / 2.4), (120, 230, 120)); orbiter(d, x, y, 1)
    tag(d, 192, 24, "THE PLAN: ~140 MILES UP", "done", after(T, at(14, .5)), font=F16); tag(d, 192, 50, "(226 KM)", "plain", after(T, at(14, 1.5)))
@sc(15)
def s15(img, t, T):
    time_t[0] = T; d = mars_limb(img, T); limb_path(d, 40, 1, (90, 140, 90)); x, y = limb_path(d, -2, ease((T - at(15, .2)) / 2.4), (255, 90, 80)); orbiter(d, x, y, 1)
    tag(d, 192, 24, "REALITY: ~35 MILES", "bad", after(T, at(15, .5)), font=F16); tag(d, 192, 50, "(57 KM)", "plain", after(T, at(15, 1.5)))
@sc(16)
def s16(img, t, T):
    time_t[0] = T; d = mars_limb(img, T); g = min(1, t / 1.2); orbiter(d, 192 + int(math.sin(T * 30) * 2), 100, 3, glow=g)
    for k in range(6): a = T * 6 + k; d.line([150 + k * 16, 150, 140 + k * 16 + math.sin(a) * 4, 170], fill=(255, 150, 60), width=2)
    caption(d, "WAY, WAY TOO LOW!", after(T, at(16, .1)), y=20, col=(255, 120, 100), font=F20)
@sc(17)
def s17(img, t, T):
    time_t[0] = T; d = starfield(img, T); k = ease((T - at(17, .2)) / 2.0)
    orbiter(d, int(60 + k * 160), 100, 1); planet(d, 260, 110, 70)
    tag(d, 120, 196, "RIGHT ON SCHEDULE...", "done", after(T, at(17, .8)), font=F16)
@sc(18)
def s18(img, t, T):
    d = office(img, (150, 160, 180)); desk(d, 192, 198, 200); screen(d, 192, 178, col=(255, 90, 80), text="NO SIGNAL" if int(T * 2) % 2 else "")
    put(img, eng3, "shock", 90, 196, s=3); put(img, eng1b, "shock", 300, 196, s=3, flip=True); d = ImageDraw.Draw(img)
    bubble(d, 192, 40, "HELLO...?", after(T, at(18, .3)))
@sc(19)
def s19(img, t, T):
    time_t[0] = T; d = starfield(img, T); d.line([192, 0, 192, H], fill=(80, 80, 100), width=2)
    planet(d, 96, 200, 70); orbiter(d, 96, 90, 1, glow=1)
    for k in range(5): d.line([88 + k * 4, 102, 86 + k * 4 + math.sin(T * 9 + k) * 3, 120], fill=(255, 150, 60), width=2)
    d.ellipse([272, 90, 312, 130], fill=(255, 210, 80)); d.ellipse([222, 40, 362, 180], outline=(120, 120, 150))
    a = T * .8; orbiter(d, int(292 + math.cos(a) * 70), int(110 + math.sin(a) * 70), 1)
    tag(d, 96, 24, "BURNED UP?", "bad", after(T, at(19, .6)), font=F16); tag(d, 288, 24, "AROUND THE SUN?", "plain", after(T, at(19, 2.4)), font=F16)
@sc(20)
def s20(img, t, T):
    d = dark(img, (30, 26, 46)); caption(d, "NOBODY KNOWS WHICH", after(T, at(20, .1)), y=60, font=F20)
    for k in range(5):
        if T > at(20, .3 + k * .15): d.text((70 + k * 60, 120 + (k % 2) * 14), "?", font=F20, fill=(255, 214, 70))
@sc(21)
def s21(img, t, T):
    d = city(img, T, t * 8); news(d, 192, 100, "MARS PROBE LOST\nIN METRIC MIX-UP", after(T, at(21, .5)), name="THE DAILY NEWS")
    tag(d, 100, 24, "ONE WEEK LATER", "lock", after(T, at(21, .2)), font=F16); tag(d, 192, 176, "ENGLISH UNITS vs METRIC", "bad", after(T, at(21, 3.0)))
@sc(22)
def s22(img, t, T):
    d = room(img, (40, 50, 90), (60, 60, 80)); put(img, boss, "idle", 192, 196, s=3); d = ImageDraw.Draw(img)
    R(d, 170, 150, 214, 198, (120, 80, 50)); d.ellipse([186, 158, 198, 170], fill=(240, 240, 250))
    tag(d, 90, 30, "NASA SCIENCE BOSS", "lock", after(T, at(22, .3)))
    bubble(d, 300, 40, "PEOPLE MAKE MISTAKES", after(T, at(22, 1.2)))
    if T > at(22, 3.4): tag(d, 300, 120, "NOBODY'S CHECKS", "bad", after(T, at(22, 3.4))); tag(d, 300, 140, "CAUGHT IT", "bad", after(T, at(22, 3.8)))
def classroom(img, board):
    d = room(img, (200, 190, 150), (130, 100, 70), stripe=False); R(d, 60, 24, 324, 110, (40, 80, 60)); d.rectangle([60, 110, 324, 114], fill=(150, 110, 70))
    for k, line in enumerate(board.split("\n")): d.text((192 - d.textlength(line, font=F16) / 2, 40 + k * 26), line, font=F16, fill=(240, 240, 230))
    return d
@sc(23)
def s23(img, t, T):
    d = classroom(img, "ENGINEERING 101\nCASE STUDY: MCO"); put(img, kid1, "idle", 140, 200, s=2); put(img, kid2, "idle", 250, 200, s=2)
    d = ImageDraw.Draw(img); tag(d, 192, 130, "A CLASSIC LESSON", "done", after(T, at(23, .6)), font=F16)
@sc(24)
def s24(img, t, T):
    d = classroom(img, "4.45 ??\nSHOW YOUR UNITS!"); put(img, teacher, "point", 40, 200, s=3); put(img, kid1, "shock", 250, 200, s=3, flip=True)
@sc(25)
def s25(img, t, T):
    time_t[0] = T; d = starfield(img, T); counter(d, 125_000_000, "REASONS TO CHECK YOUR UNITS", y=40, prefix="$")
    orbiter(d, int(40 + t * 30), 150, 2)
@sc(26)
def s26(img, t, T):
    time_t[0] = T; d = starfield(img, T); planet(d, 320, 170, 70); d.rectangle([0, 84, W, 150], fill=(30, 30, 50))
    caption(d, "FOLLOW FOR MORE", after(T, at(26, .1)), y=94); caption(d, "HISTORY'S DUMBEST MOMENTS", after(T, at(26, .6)), y=120, col=(255, 230, 150))
E.pops = [at(i, .4) for i in range(len(E.TS))]; E.thuds = [at(11, .1), at(15, .5), at(18, .3)]
if __name__ == "__main__": run_video(E.scenes, E.DUR, argv=sys.argv)
