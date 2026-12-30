import sys; from kit import *
E = Ep("../work/ep18_headless_mike"); at = E.at; sc = E.scene
RED, GOLD, CREAM = (196, 40, 44), (240, 200, 70), (240, 236, 214)
WHITE, GREY, YEL, ORG, COMB = (244, 242, 236), (150, 150, 160), (240, 190, 50), (240, 140, 40), (220, 40, 50)
lloyd = P(dict(coat=(70, 110, 170), pants=(60, 70, 110), hair=(110, 80, 50), hat="straw", hatc=(220, 190, 110)))
clara = P(dict(coat=(190, 80, 90), pants=(60, 50, 50), hair=(120, 70, 40), dress=True))
mil = P(dict(coat=(120, 90, 150), pants=(60, 50, 50), hair=(220, 220, 220), dress=True, hat="bonnet", hatc=(200, 190, 230)))
barker = P(dict(coat=(170, 40, 40), pants=(40, 40, 50), hair=(40, 30, 30), hat="top", hatc=(30, 30, 36), item="cane", beard="mustache"))
crowd = [P(dict(coat=c, pants=(60, 60, 70), hair=h, hat=ht, hatc=hc, dress=dr)) for c, h, ht, hc, dr in [
    ((60, 80, 170), (60, 40, 30), "bowler", (40, 40, 50), False), ((200, 120, 60), (120, 70, 40), None, None, True),
    ((60, 130, 90), (40, 30, 30), "cap", (80, 60, 40), False), ((220, 180, 70), (200, 160, 90), "bonnet", (240, 220, 200), True),
    ((120, 60, 120), (30, 30, 30), "bowler", (30, 30, 30), False)]]

def chicken(d, x, y, pose="idle", frame=0, head=True):
    st = frame % 2; bob = st if pose == "walk" else 0
    lg = [(-2 if st else 1), (1 if st else -2)] if pose == "walk" else [0, 0]
    if pose != "sleep":
        for i, a in enumerate((-3, 2)): d.line([x + a, y - 5, x + a + lg[i], y], fill=ORG, width=1); d.line([x + a + lg[i] - 1, y, x + a + lg[i] + 2, y], fill=ORG)
    yb = y - bob - (0 if pose != "sleep" else -3)
    d.polygon([(x - 8, yb - 10), (x - 14, yb - 20), (x - 12, yb - 9)], fill=K); d.polygon([(x - 9, yb - 10), (x - 13, yb - 18), (x - 11, yb - 9)], fill=(60, 60, 70))
    d.ellipse([x - 10, yb - 15, x + 8, yb - 4], fill=K); d.ellipse([x - 9, yb - 14, x + 7, yb - 5], fill=WHITE)
    for px, py in ((-5, -11), (-2, -8), (1, -11), (-6, -7), (3, -8)): d.point((x + px, yb + py), fill=GREY)
    d.arc([x - 7, yb - 12, x + 3, yb - 6], 20, 160, fill=GREY)
    if pose == "sleep":
        d.ellipse([x + 2, yb - 15, x + 9, yb - 9], fill=K); d.ellipse([x + 3, yb - 14, x + 8, yb - 10], fill=WHITE); return
    R(d, x + 3, yb - 22, x + 7, yb - 12, WHITE)
    if head:
        R(d, x + 2, yb - 28, x + 8, yb - 21, WHITE); d.point((x + 6, yb - 26), fill=K)
        d.polygon([(x + 8, yb - 25), (x + 11, yb - 24), (x + 8, yb - 23)], fill=YEL)
        R(d, x + 3, yb - 31, x + 7, yb - 28, COMB, False); R(d, x + 7, yb - 22, x + 8, yb - 20, COMB, False)
    else:
        d.rectangle([x + 4, yb - 23, x + 6, yb - 22], fill=(236, 170, 170)); d.point((x + 3, yb - 21), fill=(200, 200, 205))
def mike(d, x, y, pose="idle", frame=0): chicken(d, x, y, pose, frame, head=False)
def hen(d, x, y, pose="idle", frame=0): chicken(d, x, y, pose, frame, head=True)
def head_only(d, x, y):
    R(d, x - 3, y - 7, x + 3, y, WHITE); d.point((x + 1, y - 5), fill=K); d.polygon([(x + 3, y - 4), (x + 6, y - 3), (x + 3, y - 2)], fill=YEL)
    R(d, x - 2, y - 10, x + 2, y - 7, COMB, False)
def axe(d, x, y, ang=0, s=1):  # pivot at hand x,y ; ang degrees, 0 = up
    a = math.radians(ang); ux, uy = math.sin(a), -math.cos(a); L = 30 * s
    hx, hy = x + ux * L, y + uy * L; d.line([x, y, hx, hy], fill=(130, 90, 50), width=max(2, int(2 * s)))
    px, py = -uy, ux; w = 9 * s
    d.polygon([(hx, hy), (hx - ux * 7 * s, hy - uy * 7 * s), (hx - ux * 7 * s + px * w, hy - uy * 7 * s + py * w), (hx + px * w, hy + py * w)], fill=(170, 175, 185), outline=K)
def farmhouse(d, x, y):
    R(d, x - 50, y - 44, x + 50, y, (190, 70, 60)); d.polygon([(x - 58, y - 44), (x, y - 76), (x + 58, y - 44)], fill=K); d.polygon([(x - 54, y - 45), (x, y - 73), (x + 54, y - 45)], fill=(90, 70, 60))
    R(d, x - 10, y - 26, x + 10, y, (110, 60, 40)); window(d, x - 38, y - 36, 18, 14); window(d, x + 20, y - 36, 18, 14)
def coop(d, x, y):
    R(d, x - 30, y - 30, x + 30, y, (200, 170, 110)); d.polygon([(x - 36, y - 30), (x, y - 48), (x + 36, y - 30)], fill=(120, 60, 40))
    R(d, x - 8, y - 14, x + 8, y, (50, 30, 20)); d.line([x - 8, y + 4, x + 14, y - 2], fill=(130, 90, 50), width=2)
def farm(img, T, mood="day"):
    d = outdoor(img, T, 0, mood); fence(d, 0, W, 186)
    return d
def dropper(d, x, y, s=1):
    R(d, x - 2 * s, y - 22 * s, x + 2 * s, y - 4 * s, (210, 230, 240)); R(d, x - 3 * s, y - 30 * s, x + 3 * s, y - 22 * s, (200, 60, 60))
    d.polygon([(x - 1 * s, y - 4 * s), (x + 1 * s, y - 4 * s), (x, y)], fill=(210, 230, 240)); R(d, x - 1 * s, y - 14 * s, x + 1 * s, y - 5 * s, WHITE, False)
def mag(d, x, y, name, col, sub):
    R(d, x - 34, y - 90, x + 34, y, CREAM); d.rectangle([x - 33, y - 89, x + 33, y - 70], fill=col)
    d.text((x - d.textlength(name, font=F16) / 2, y - 89), name, font=F16, fill=(255, 255, 255))
    d.text((x - d.textlength(sub, font=F8) / 2, y - 12), sub, font=F8, fill=(40, 40, 50))
def stage(img, T):
    d = room(img, (110, 40, 50), (100, 70, 40), stripe=False)
    for k in range(0, W, 24): d.polygon([(k, 0), (k + 24, 0), (k + 12, 18)], fill=(200, 50, 60) if (k // 24) % 2 else (240, 200, 70))
    R(d, 120, 150, 264, 166, (150, 100, 60))
    for k in range(6):
        lx = 40 + k * 60; on = (int(T * 4) + k) % 2; d.ellipse([lx - 3, 24, lx + 3, 30], fill=(255, 230, 120) if on else (120, 100, 60))
    return ImageDraw.Draw(img)
def bill(d, x, y, money):
    R(d, x - 14, y - 8, x + 14, y, (110, 170, 100)); d.ellipse([x - 4, y - 7, x + 4, y - 1], fill=(80, 140, 80)); d.text((x - 3, y - 9), "$", font=F8, fill=(240, 250, 230))
def book(d, x, y):
    R(d, x - 36, y - 64, x + 36, y, (30, 80, 170)); R(d, x - 36, y - 64, x - 30, y, (20, 50, 120), False)
    for i, t in enumerate(["WORLD", "RECORDS"]): d.text((x - d.textlength(t, font=F8) / 2 + 3, y - 54 + i * 10), t, font=F8, fill=(255, 230, 120))
    d.ellipse([x - 10, y - 30, x + 14, y - 8], fill=GOLD); d.text((x - 1, y - 26), "1", font=F16, fill=(120, 80, 20))
def bigtent(d, x, y, col):
    d.polygon([(x - 62, y), (x, y - 80), (x + 62, y)], fill=K); d.polygon([(x - 59, y - 1), (x, y - 77), (x + 59, y - 1)], fill=col)
    for k in (-36, -12, 12, 36): d.line([x, y - 77, x + k, y - 1], fill=(250, 245, 230), width=3)
    d.polygon([(x - 12, y - 1), (x, y - 30), (x + 12, y - 1)], fill=(50, 30, 30)); d.line([x, y - 77, x, y - 90], fill=K); d.polygon([(x, y - 90), (x + 12, y - 86), (x, y - 82)], fill=RED)
def egg(d, x, y): d.ellipse([x - 6, y - 8, x + 6, y + 8], fill=(250, 246, 230), outline=K)
def bunting(d, T):
    for k in range(0, W, 20):
        c = [(220, 60, 60), (240, 200, 70), (70, 140, 220), (90, 180, 90)][(k // 20) % 4]; d.polygon([(k, 10), (k + 18, 10), (k + 9, 24)], fill=c)
    d.line([0, 10, W, 10], fill=K)

@sc(0)
def s0(img, t, T):
    d = farm(img, T); coop(d, 300, 176)
    x = 60 + min(T, 6) * 30; put(img, mike, "walk", int(T * 6), x, 198, s=4); d = ImageDraw.Draw(img)
    caption(d, "1945", after(T, .3), y=10, font=F20); tag(d, 192, 44, "COLORADO", "lock", after(T, 1.2), font=F16)
    tag(d, 192, 76, "NO HEAD. STILL WALKING.", "bad", after(T, 4.6), font=F16)
@sc(1)
def s1(img, t, T):
    d = dark(img, (40, 44, 70)); put(img, mike, "idle", 192, 190, s=5); d = ImageDraw.Draw(img)
    caption(d, "MIKE", after(T, at(1, .2)), y=14, font=F20); tag(d, 192, 200, "THE HEADLESS CHICKEN", "done", after(T, at(1, 1.0)), font=F16)
@sc(2)
def s2(img, t, T):
    d = farm(img, T); farmhouse(d, 110, 176); coop(d, 300, 176)
    x = lerp(150, 250, ease((T - at(2, 4)) / 4)); put(img, lloyd, "walk" if at(2, 4) < T < at(2, 8) else "idle", int(T * 6), x, 198, s=2)
    d = ImageDraw.Draw(img); caption(d, "SEPT 10, 1945", after(T, at(2, .3)), y=10)
    tag(d, 110, 52, "FRUITA, COLORADO", "lock", after(T, at(2, 2.0))); tag(d, int(x), 140, "LLOYD OLSEN", "plain", after(T, at(2, 3.4)))
    bubble(d, 110, 118, "FETCH A CHICKEN FOR SUPPER!", after(T, at(2, 5.4)))
@sc(3)
def s3(img, t, T):
    d = room(img, (150, 120, 90), (110, 80, 50)); window(d, 170, 50, 50, 40); desk(d, 192, 198, 140)
    put(img, mil, "idle", 110, 198, s=3); put(img, clara, "cheer" if int(T * 3) % 2 else "idle", 280, 198, s=3); d = ImageDraw.Draw(img)
    tag(d, 110, 40, "MOTHER-IN-LAW", "night", after(T, at(3, .1)), font=F16)
@sc(4)
def s4(img, t, T):
    d = farm(img, T); coop(d, 330, 176)
    for k, x in enumerate((60, 120, 260)): put(img, hen, "walk" if (int(T * 3) + k) % 3 == 0 else "idle", int(T * 4), x, 198, s=2, flip=k == 2)
    put(img, hen, "idle", 192, 198, s=4); d = ImageDraw.Draw(img)
    d.polygon([(192, 60 + 3 * math.sin(T * 6)), (184, 48 + 3 * math.sin(T * 6)), (200, 48 + 3 * math.sin(T * 6))], fill=RED)
    tag(d, 192, 24, "5 1/2 MONTHS OLD", "plain", after(T, at(4, 1.0)), font=F16)
@sc(5)
def s5(img, t, T):
    d = farm(img, T); R(d, 200, 170, 260, 186, (150, 110, 70)); d.ellipse([200, 164, 260, 176], fill=(190, 150, 100))
    put(img, lloyd, "idle", 150, 198, s=3); put(img, hen, "idle", 236, 172, s=2)
    k = ease((T - at(5, .6)) / .25); axe(d, 168, 152, lerp(-20, 110, k), 2)
    if T > at(5, .85): d = ImageDraw.Draw(img); caption(d, "CHOP!", after(T, at(5, .85), 6), y=24, font=F20, col=(255, 120, 110))
@sc(6)
def s6(img, t, T):
    d = dark(img, (40, 44, 70)); put(img, mike, "idle", 192, 190, s=5); d = ImageDraw.Draw(img)
    tag(d, 192, 30, "MISSED THE JUGULAR VEIN", "done", after(T, at(6, .2)), font=F16)
@sc(7)
def s7(img, t, T):
    d = dark(img, (40, 44, 70)); put(img, mike, "idle", 150, 190, s=5); d = ImageDraw.Draw(img)
    tag(d, 290, 70, "1 EAR", "done", after(T, at(7, .4)), font=F16); tag(d, 290, 110, "MOST OF THE", "done", after(T, at(7, 1.2)), font=F16)
    tag(d, 290, 140, "BRAIN STEM", "done", after(T, at(7, 1.4)), font=F16); d.line([200, 92, 240, 80], fill=GOLD, width=2)
@sc(8)
def s8(img, t, T):
    d = farm(img, T); put(img, lloyd, "shock", 100, 198, s=3)
    x = lerp(190, 400, ease((T - at(8, .8)) / 2)); put(img, mike, "walk", int(T * 8), x, 198, s=3)
    d = ImageDraw.Draw(img); caption(d, "...AND WALKED AWAY", after(T, at(8, .7)), y=14)
@sc(9)
def s9(img, t, T):
    d = outdoor(img, T, 0, "dawn"); coop(d, 192, 186)
    for k, x in enumerate((110, 160, 230)): put(img, hen, "sleep", 0, x, 198, s=2)
    put(img, mike, "sleep", 0, 280, 198, s=3); d = ImageDraw.Draw(img)
    caption(d, "NEXT MORNING", after(T, at(9, .2)), y=10); bubble(d, 300, 120, "Z z z", after(T, at(9, 1.4)))
    tag(d, 192, 46, "NECK TUCKED UNDER HIS WING", "plain", after(T, at(9, 2.6)))
@sc(10)
def s10(img, t, T):
    d = farm(img, T); put(img, lloyd, "point", 110, 198, s=3); put(img, mike, "idle", 270, 198, s=4); d = ImageDraw.Draw(img)
    tag(d, 192, 30, "TOO STUBBORN TO QUIT", "plain", after(T, at(10, .3)), font=F16)
    if T > at(10, 3.0): tag(d, 270, 80, "MIKE", "done", after(T, at(10, 3.0)), font=F20)
@sc(11)
def s11(img, t, T):
    d = dark(img, (40, 44, 70)); put(img, mike, "idle", 192, 190, s=5); d = ImageDraw.Draw(img)
    caption(d, "NO MOUTH?", after(T, at(11, .1)), y=14, font=F20); caption(d, "?", after(T, at(11, .8)), y=40, font=F20, col=(255, 120, 110))
@sc(12)
def s12(img, t, T):
    d = room(img, (150, 120, 90), (110, 80, 50)); put(img, mike, "idle", 220, 198, s=4)
    k = ease((T - at(12, .3)) / .6); dropper(d, 248, lerp(20, 86, k), 2); d = ImageDraw.Draw(img)
    if T > at(12, 1.2):
        for i in range(3):
            yy = 92 + ((T * 40 + i * 8) % 20); d.ellipse([245, yy, 249, yy + 4], fill=WHITE)
    tag(d, 100, 60, "EYEDROPPER", "done", after(T, at(12, .4)), font=F16); tag(d, 100, 100, "MILK + WATER", "plain", after(T, at(12, 1.4)), font=F16)
@sc(13)
def s13(img, t, T):
    d = room(img, (150, 120, 90), (110, 80, 50)); put(img, mike, "idle", 192, 198, s=4); d = ImageDraw.Draw(img)
    for i in range(6): d.rectangle([130 + i * 10, 186, 133 + i * 10, 189], fill=YEL)
    for i in range(3): d.arc([250 + i * 14, 180, 262 + i * 14, 192], 180, 360, fill=(220, 120, 130), width=2)
    tag(d, 140, 50, "CORN", "plain", after(T, at(13, .2)), font=F16); tag(d, 260, 50, "WORMS", "plain", after(T, at(13, 1.1)), font=F16)
@sc(14)
def s14(img, t, T):
    d = stage(img, T); put(img, mike, "idle", 192, 150, s=4); d = ImageDraw.Draw(img)
    for k in range(6):
        a = T * 2 + k; d.point((int(192 + 70 * math.cos(a)), int(80 + 40 * math.sin(a))), fill=(255, 240, 150))
    caption(d, "A CELEBRITY", after(T, at(14, 1.2)), y=176, font=F20)
@sc(15)
def s15(img, t, T):
    d = dark(img, (40, 44, 70)); k1 = ease((T - at(15, .1)) / .5); k2 = ease((T - at(15, 1.0)) / .5)
    mag(d, int(lerp(-60, 130, k1)), 180, "LIFE", (200, 40, 40), "MIKE")
    mag(d, int(lerp(450, 254, k2)), 180, "TIME", (160, 30, 30), "THE ROOSTER")
    put(img, mike, "idle", int(lerp(-60, 130, k1)), 164, s=2); put(img, mike, "idle", int(lerp(450, 254, k2)), 164, s=2, flip=True)
    d = ImageDraw.Draw(img); caption(d, "FAMOUS!", after(T, at(15, 1.6)), y=14)
@sc(16)
def s16(img, t, T):
    d = outdoor(img, T, 0, "day", ground=(200, 170, 110)); bigtent(d, 290, 178, (220, 70, 70)); bigtent(d, 90, 178, (240, 200, 70))
    ox = lerp(-80, 0, ease((T - at(16, .2)) / 1.2))
    put_prop(img, lambda dd: oldcar(dd, 30, 30, int(T * 6)), 60, 34, int(190 + ox), 200, s=2); d = ImageDraw.Draw(img)
    tag(d, 192, 30, "ON TOUR", "done", after(T, at(16, .3)), font=F16); tag(d, 192, 62, "SIDESHOW", "night", after(T, at(16, 1.0)), font=F16)
@sc(17)
def s17(img, t, T):
    d = stage(img, T); put(img, mike, "idle", 192, 150, s=3); put(img, barker, "point", 80, 198, s=3)
    for k in range(4): put(img, crowd[k], "shock" if (int(T * 2) + k) % 3 == 0 else "idle", 150 + k * 52, 218, s=2)
    d = ImageDraw.Draw(img); bubble(d, 90, 96, "SEE THE CHICKEN WITH NO HEAD!", after(T, at(17, .1)))
    tag(d, 320, 60, "25 CENTS", "bad", after(T, at(17, 1.4)), font=F16)
@sc(18)
def s18(img, t, T):
    d = dark(img, (40, 44, 70)); n = int(4500 * min(1, max(0, (T - at(18, .6)) / 2)))
    for i in range(6):
        yy = (T * 60 + i * 47) % 260 - 30; bill(d, [30, 70, 110, 274, 314, 354][i], int(yy), 1)
    counter(d, n, "PER MONTH, AT HIS PEAK", y=50, prefix="$")
    put(img, mike, "idle", 192, 210, s=2)
@sc(19)
def s19(img, t, T):
    d = dark(img, (40, 44, 70)); n = int(65000 * min(1, max(0, (T - at(19, .4)) / 2)))
    counter(d, n, "A MONTH IN TODAY'S MONEY", y=60, prefix="~$"); d = ImageDraw.Draw(img)
    tag(d, 192, 170, "ABOUT", "plain", after(T, at(19, .2)))
@sc(20)
def s20(img, t, T):
    d = city(img, T)
    for k in range(4): put(img, crowd[k], "shock", 50 + k * 40, 198, s=2)
    put(img, mike, "idle", 290, 198, s=4); coins(d, 330, 196, 5); d = ImageDraw.Draw(img)
    tag(d, 192, 24, "A CHICKEN.", "plain", after(T, at(20, .1)), font=F16); tag(d, 192, 50, "WITH NO HEAD.", "plain", after(T, at(20, .9)), font=F16)
    tag(d, 192, 76, "OUT-EARNING THE TOWN", "bad", after(T, at(20, 1.8)), font=F16)
@sc(21)
def s21(img, t, T):
    d = farm(img, T); put(img, mike, "walk", int(T * 6), 100 + (T - at(21, 0)) * 40, 198, s=3); d = ImageDraw.Draw(img)
    n = int(18 * min(1, max(0, (T - at(21, .3)) / 1.5))); counter(d, n, "MONTHS WITHOUT A HEAD", y=20)
@sc(22)
def s22(img, t, T):
    d = dark(img, (40, 44, 70)); k = ease((T - at(22, .2)) / .6); book(d, 120, int(lerp(260, 170, k)))
    put(img, mike, "idle", 280, 190, s=4); d = ImageDraw.Draw(img)
    tag(d, 192, 24, "GUINNESS WORLD RECORDS", "done", after(T, at(22, .5)), font=F16)
    tag(d, 280, 60, "LONGEST-SURVIVING", "plain", after(T, at(22, 2.0))); tag(d, 280, 76, "HEADLESS CHICKEN", "plain", after(T, at(22, 2.6)))
@sc(23)
def s23(img, t, T):
    d = outdoor(img, T, 0, "day"); bunting(d, T)
    for k in range(5): put(img, crowd[k], "cheer" if (int(T * 3) + k) % 2 else "idle", 40 + k * 70, 198, s=2)
    ph = (T * 1.2) % 1; ex = lerp(90, 300, ph); ey = 120 - 60 * math.sin(ph * math.pi); egg(d, int(ex), int(ey))
    d = ImageDraw.Draw(img); caption(d, "EVERY MAY IN FRUITA", after(T, at(23, .2)), y=30)
    tag(d, 100, 70, "EGG TOSS", "done", after(T, at(23, 1.8))); tag(d, 280, 70, "PIN THE HEAD ON THE CHICKEN", "night", after(T, at(23, 3.4)))
@sc(24)
def s24(img, t, T):
    d = stage(img, T); put(img, mike, "walk" if int(T * 3) % 2 else "idle", int(T * 6), 192, 150, s=4); d = ImageDraw.Draw(img)
    caption(d, "LOST HIS HEAD...", after(T, at(24, .1)), y=160); caption(d, "STILL GOT AHEAD", after(T, at(24, 1.3)), y=184, col=(140, 230, 140))
@sc(25)
def s25(img, t, T):
    d = farm(img, T); put(img, mike, "walk", int(T * 6), (T - at(25, 0)) * 60 + 40, 198, s=2); d.rectangle([0, 50, W, 116], fill=(30, 30, 50))
    caption(d, "FOLLOW FOR MORE", after(T, at(25, .1)), y=60); caption(d, "HISTORY'S DUMBEST MOMENTS", after(T, at(25, .6)), y=86, col=(255, 230, 150))
E.pops = [at(i, .4) for i in range(len(E.TS))]; E.thuds = [at(5, .85), at(8, .8), at(18, 2.6)]
if __name__ == "__main__": run_video(E.scenes, E.DUR, argv=sys.argv)
