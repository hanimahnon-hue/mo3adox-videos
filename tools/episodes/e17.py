import sys; from kit import *
E = Ep("../work/ep17_february_30"); at = E.at; sc = E.scene
SBLUE, SYEL = (0, 96, 160), (250, 200, 30)
RED, GOLD, CREAM = (196, 40, 44), (240, 200, 70), (240, 236, 214)
swede = P(dict(coat=(0, 96, 160), pants=(240, 220, 120), hair=(230, 200, 120), hat="tricorn", hatc=(40, 40, 50)))
swede2 = P(dict(coat=(170, 60, 60), pants=(60, 50, 50), hair=(240, 210, 140), dress=True, hat="bonnet", hatc=(236, 226, 196)))
clerk = P(dict(coat=(50, 50, 60), pants=(50, 50, 60), hair=(236, 236, 236), item="paper"))
king = P(dict(coat=(0, 80, 140), pants=(230, 210, 120), hair=(120, 80, 40), hat="tricorn", hatc=(30, 30, 30), item="stick"))
soldier = P(dict(coat=(0, 96, 160), pants=(240, 220, 120), hair=(200, 170, 100), hat="tricorn", hatc=(30, 30, 30), item="rifle"))
others = [P(dict(coat=c, pants=(60, 60, 70), hair=h, hat=ht, hatc=hc)) for c, h, ht, hc in [
    ((60, 80, 170), (60, 40, 30), "bicorne", (40, 40, 50)), ((200, 60, 50), (120, 70, 40), "tricorn", (50, 40, 40)),
    ((60, 130, 90), (40, 30, 30), None, None), ((220, 180, 70), (200, 160, 90), "tricorn", (60, 50, 40))]]

def calpage(d, x, y, mon, day, s=1, col=RED, dow=None):  # tear-off page, centre x, bottom y
    w, h = int(30 * s), int(36 * s)
    R(d, x - w // 2, y - h, x + w // 2, y, CREAM); d.rectangle([x - w // 2 + 1, y - h + 1, x + w // 2 - 1, y - h + int(9 * s)], fill=col)
    f = F8 if s < 2 else F16; fb = F16 if s < 2 else F20
    d.text((x - d.textlength(mon, font=f) / 2, y - h + 1), mon, font=f, fill=(255, 255, 255))
    t = str(day); d.text((x - d.textlength(t, font=fb) / 2, y - h + int(11 * s)), t, font=fb, fill=(30, 30, 40))
    if dow: d.text((x - d.textlength(dow, font=F8) / 2, y - 10), dow, font=F8, fill=(90, 90, 100))
    for k in range(-w // 2 + 4, w // 2 - 2, 6): d.ellipse([x + k, y - h - 2, x + k + 3, y - h + 1], fill=K)
def sflag(d, x, y):
    d.line([x, y, x, y - 40], fill=K, width=2); d.rectangle([x + 1, y - 40, x + 22, y - 28], fill=SBLUE)
    d.rectangle([x + 7, y - 40, x + 9, y - 28], fill=SYEL); d.rectangle([x + 1, y - 35, x + 22, y - 33], fill=SYEL)
def snowy(img, T):
    d = outdoor(img, T, 0, "day", ground=(236, 240, 248), gtop=(255, 255, 255))
    for k in range(40):
        r = random.Random(k); x = (r.uniform(0, W) + T * 6) % W; y = (r.uniform(0, H) + T * 30 * r.uniform(.6, 1.2)) % H
        d.point((x, y), fill=(255, 255, 255))
    return d
def pine(d, x, y):
    R(d, x - 2, y - 8, x + 2, y, (100, 70, 40))
    for k, w in enumerate((16, 12, 8)): d.polygon([(x - w, y - 8 - k * 10), (x + w, y - 8 - k * 10), (x, y - 26 - k * 10)], fill=(40, 110, 70))
def pope(d, x, y, pose="idle", frame=0):
    person(d, x, y, pose, frame, coat=(240, 240, 236), pants=(240, 240, 236), hair=(200, 200, 200), dress=True)
    d.polygon([(x - 4, y - 27), (x + 4, y - 27), (x + 3, y - 36), (x, y - 39), (x - 3, y - 36)], fill=(240, 236, 220)); d.line([x, y - 37, x, y - 28], fill=GOLD)
def europe_map(d):
    d.rectangle([0, 0, W, H], fill=(50, 110, 190))
    d.polygon([(40, 216), (60, 120), (120, 80), (200, 70), (300, 60), (384, 70), (384, 216)], fill=K)
    d.polygon([(42, 216), (62, 121), (121, 82), (200, 72), (300, 62), (384, 72), (384, 216)], fill=(200, 180, 120))
    d.polygon([(200, 72), (210, 10), (250, 0), (280, 20), (262, 66)], fill=K); d.polygon([(202, 71), (212, 12), (249, 2), (278, 21), (261, 64)], fill=(170, 200, 140))
def otto_tent(d, x, y):
    d.polygon([(x - 50, y), (x, y - 60), (x + 50, y)], fill=K); d.polygon([(x - 48, y - 1), (x, y - 58), (x + 48, y - 1)], fill=(200, 50, 50))
    for k in (-30, -10, 10, 30): d.line([x, y - 58, x + k, y - 1], fill=(240, 200, 70))
    d.polygon([(x - 10, y - 1), (x, y - 24), (x + 10, y - 1)], fill=(60, 30, 30)); d.line([x, y - 58, x, y - 70], fill=K); d.text((x - 3, y - 80), "*", font=F8, fill=GOLD)
def cake(d, x, y):
    R(d, x - 26, y - 20, x + 26, y, (240, 200, 210)); R(d, x - 26, y - 24, x + 26, y - 18, (255, 250, 250))
    d.line([x, y - 24, x, y - 34], fill=(120, 170, 230), width=2); d.ellipse([x - 2, y - 40, x + 2, y - 34], fill=(255, 190, 60))
def xout(d, x0, y0, x1, y1): d.line([x0, y0, x1, y1], fill=RED, width=4); d.line([x0, y1, x1, y0], fill=RED, width=4)

@sc(0)
def s0(img, t, T):
    d = snowy(img, T); pine(d, 40, 178); pine(d, 344, 178); sflag(d, 70, 176)
    calpage(d, 192, 150, "FEB", 30, 3, col=SBLUE); d = ImageDraw.Draw(img)
    caption(d, "1712", after(T, .3), y=12, font=F20); tag(d, 192, 168, "SWEDEN", "lock", after(T, 1.5), font=F16)
    tag(d, 192, 196, "A DATE THAT EXISTED ONCE", "bad", after(T, 4.4))
@sc(1)
def s1(img, t, T):
    d = dark(img, (40, 44, 70)); calpage(d, 192, 150, "FEB", "30?", 3, col=SBLUE); d = ImageDraw.Draw(img)
    caption(d, "THE WEIRDEST DAY", after(T, at(1, .2)), y=14); caption(d, "IN HISTORY", after(T, at(1, 1.0)), y=176, col=(255, 120, 110))
@sc(2)
def s2(img, t, T):
    d = ImageDraw.Draw(img); europe_map(d)
    tag(d, 236, 40, "SWEDEN", "plain", 1); tag(d, 120, 160, "OLD: JULIAN", "lock", after(T, at(2, .3)), font=F16); tag(d, 290, 150, "NEW: GREGORIAN", "done", after(T, at(2, 1.2)), font=F16)
@sc(3)
def s3(img, t, T):
    d = dark(img, (40, 44, 70)); calpage(d, 110, 160, "FEB", 1, 2, col=(120, 100, 80))
    k = ease((T - at(3, 1.4)) / .8); calpage(d, lerp(420, 280, k), 160, "FEB", 11, 2, col=(60, 150, 70))
    d = ImageDraw.Draw(img); tag(d, 110, 34, "JULIAN", "lock", after(T, at(3, .2)), font=F16); tag(d, 280, 34, "GREGORIAN", "done", after(T, at(3, 1.6)), font=F16)
    tag(d, 192, 196, "+10 DAYS AHEAD", "bad", after(T, at(3, 2.8)), font=F16)
@sc(4)
def s4(img, t, T):
    d = room(img, (150, 50, 50), (150, 120, 80)); put(img, pope, "point", 130, 198, s=3); d = ImageDraw.Draw(img)
    calpage(d, 280, 150, "1582", "NEW", 2, col=(60, 150, 70)); caption(d, "1582", after(T, at(4, .2)), y=14, font=F20)
    tag(d, 192, 196, "CATHOLIC COUNTRIES: SWITCHED", "done", after(T, at(4, 1.0)))
@sc(5)
def s5(img, t, T):
    d = room(img, (70, 90, 130), (110, 80, 50)); sflag(d, 60, 150); sflag(d, 320, 150)
    for k in range(3): put(img, [clerk, swede, clerk][k], "cheer" if (int(T * 3) + k) % 2 else "idle", 130 + k * 62, 198, s=3)
    d = ImageDraw.Draw(img); caption(d, "1700", after(T, at(5, .2)), y=14, font=F20); tag(d, 192, 52, "SWEDEN: OUR TURN!", "done", after(T, at(5, 1.6)), font=F16)
@sc(6)
def s6(img, t, T):
    d = room(img, (70, 90, 130), (110, 80, 50)); put(img, clerk, "point", 150, 198, s=4); d = ImageDraw.Draw(img)
    bubble(d, 160, 66, "SKIP 10 DAYS AT ONCE? NO!", after(T, at(6, .1))); tag(d, 290, 120, "A CLEVER PLAN", "night", after(T, at(6, 1.8)), font=F16)
@sc(7)
def s7(img, t, T):
    d = dark(img, (40, 44, 70))
    for i, yr in enumerate([1700, 1704, 1708, 1712, 1716]):
        x = 52 + i * 70; calpage(d, x, 140, "FEB", 29, 1.5, col=SBLUE); d.text((x - 10, 146), str(yr), font=F8, fill=(255, 255, 255))
        if T > at(7, .6 + i * .45): xout(d, x - 20, 90, x + 20, 136)
    d = ImageDraw.Draw(img); tag(d, 192, 40, "DROP ONE LEAP DAY AT A TIME", "plain", after(T, at(7, .2)), font=F16)
    tag(d, 192, 186, "UNTIL WE CATCH UP", "done", after(T, at(7, 2.6)))
@sc(8)
def s8(img, t, T):
    d = snowy(img, T); calpage(d, 110, 150, "FEB", 28, 2, col=SBLUE)
    k = ease((T - at(8, 1.2)) / 1.2); calpage(d, 192, 150 + k * 120, "FEB", 29, 2, col=SBLUE)
    if T > at(8, 2.2): calpage(d, 280, 150, "MAR", 1, 2, col=(60, 150, 70))
    d = ImageDraw.Draw(img); caption(d, "1700: NO FEB 29", after(T, at(8, .2)), y=14)
@sc(9)
def s9(img, t, T):
    d = city(img, T)
    for k in range(4): put(img, others[k], "laugh" if (int(T * 3) + k) % 2 else "idle", 60 + k * 50, 198, s=2)
    put(img, swede, "idle", 320, 198, s=3); d = ImageDraw.Draw(img)
    caption(d, "GREAT START!", after(T, at(9, .1)), y=14); tag(d, 140, 120, "NOBODY ELSE DID THIS", "bad", after(T, at(9, 1.6)), font=F16)
@sc(10)
def s10(img, t, T):
    d = dark(img, (40, 44, 70))
    for x, mon, day, col, lab, kd, dt in [(70, "MAR", 1, (120, 100, 80), "JULIAN", "lock", .2), (192, "MAR", 2, SBLUE, "SWEDEN", "bad", 1.2), (314, "MAR", 12, (60, 150, 70), "GREGORIAN", "done", 2.4)]:
        if T > at(10, dt): calpage(d, x, 150, mon, day, 2, col=col); tag(d, x, 176, lab, kd, after(T, at(10, dt)))
    d = ImageDraw.Draw(img); tag(d, 130, 40, "+1 DAY", "plain", after(T, at(10, 1.4)), font=F16); tag(d, 254, 40, "-10 DAYS", "plain", after(T, at(10, 2.8)), font=F16)
@sc(11)
def s11(img, t, T):
    d = snowy(img, T); sflag(d, 40, 176)
    for k in range(4): put(img, soldier, "walk", int(T * 6) + k, 90 + k * 50 + t * 6, 198, s=2)
    d = ImageDraw.Draw(img); tag(d, 192, 40, "THE GREAT NORTHERN WAR", "bad", after(T, at(11, .2)), font=F16)
    tag(d, 192, 76, "1700 - 1721", "plain", after(T, at(11, 1.2)))
@sc(12)
def s12(img, t, T):
    d = dark(img, (40, 44, 70))
    for i, yr in enumerate([1704, 1708]):
        x = 120 + i * 144; s = 1 + .05 * math.sin(T * 6 + i); calpage(d, x, 150, "FEB", 29, 2, col=SBLUE); d.text((x - 10, 154), str(yr), font=F8, fill=(255, 255, 255))
        tag(d, x, 176, "STILL HERE", "bad", after(T, at(12, 3.4 + i * .8)))
    d = ImageDraw.Draw(img); caption(d, "SUPPOSED TO VANISH...", after(T, at(12, .3)), y=14)
@sc(13)
def s13(img, t, T):
    d = room(img, (70, 90, 130), (110, 80, 50)); put(img, clerk, "shock", 192, 198, s=4); d = ImageDraw.Draw(img)
    caption(d, "OOPS.", after(T, at(13, 0), 6), y=30, font=F20, col=(255, 120, 110))
@sc(14)
def s14(img, t, T):
    d = snowy(img, T); calpage(d, 192, 140, "SWEDEN", "?!", 3, col=SBLUE); sflag(d, 70, 176); d = ImageDraw.Draw(img)
    tag(d, 192, 166, "SWEDISH CALENDAR", "lock", after(T, at(14, .3)), font=F16); tag(d, 192, 196, "MATCHES: NOBODY", "bad", after(T, at(14, 1.6)), font=F16)
@sc(15)
def s15(img, t, T):
    d = outdoor(img, T, 0, "day", ground=(222, 196, 140)); otto_tent(d, 270, 178); put(img, king, "idle", 130, 198, s=3); d = ImageDraw.Draw(img)
    caption(d, "1711", after(T, at(15, .2)), y=10, font=F20); tag(d, 130, 70, "KING CHARLES XII", "lock", after(T, at(15, 1.0)), font=F16)
    tag(d, 270, 100, "OTTOMAN EMPIRE", "plain", after(T, at(15, 2.4))); tag(d, 192, 200, "HAD ENOUGH", "bad", after(T, at(15, 4.4)))
@sc(16)
def s16(img, t, T):
    d = outdoor(img, T, 0, "day", ground=(222, 196, 140)); otto_tent(d, 320, 178); put(img, king, "point", 160, 198, s=4); d = ImageDraw.Draw(img)
    bubble(d, 170, 60, "BACK TO THE OLD CALENDAR!", after(T, at(16, .1)))
@sc(17)
def s17(img, t, T):
    d = dark(img, (40, 44, 70)); k = ease((T - at(17, .5)) / 1.4); calpage(d, 192, lerp(300, 150, k), "FEB", 29, 2, col=SBLUE)
    d = ImageDraw.Draw(img); tag(d, 192, 40, "GIVE BACK THE SKIPPED DAY", "plain", after(T, at(17, .2)), font=F16)
@sc(18)
def s18(img, t, T):
    d = snowy(img, T); calpage(d, 120, 150, "FEB", 29, 2, col=SBLUE)
    k = ease((T - at(18, 1.6)) / .8); calpage(d, lerp(430, 264, k), 150, "FEB", 29, 2, col=SBLUE)
    d = ImageDraw.Draw(img); caption(d, "1712", after(T, at(18, .2)), y=10, font=F20); tag(d, 192, 196, "TWO LEAP DAYS!", "bad", after(T, at(18, 2.4)), font=F16)
@sc(19)
def s19(img, t, T):
    d = dark(img, (40, 44, 70)); calpage(d, 110, 160, "FEB", 29, 2, col=SBLUE)
    if T > at(19, 1.4): calpage(d, 270, 160 - 4 * abs(math.sin(T * 5)), "FEB", 30, 3, col=RED)
    d = ImageDraw.Draw(img); caption(d, "FEBRUARY 30", after(T, at(19, 1.5)), y=10, font=F20)
@sc(20)
def s20(img, t, T):
    d = dark(img, (40, 44, 70)); n = int(365 + min(1, max(0, (T - at(20, .4)) / 1.6)) * 2)
    counter(d, n, "DAYS IN THE YEAR 1712", y=60); tag(d, 192, 150, "SWEDEN ONLY", "bad", after(T, at(20, 2.6)), font=F16)
@sc(21)
def s21(img, t, T):
    d = room(img, (150, 130, 100), (110, 80, 50)); cake(d, 260, 196); calpage(d, 330, 120, "FEB", 30, 1, col=RED)
    put(img, swede2, "cheer" if int(T * 3) % 2 else "idle", 140, 198, s=3); d = ImageDraw.Draw(img)
    caption(d, "HAPPY BIRTHDAY!", after(T, at(21, .1)), y=14); tag(d, 192, 60, "(NEXT ONE: NEVER)", "bad", after(T, at(21, 1.6)), font=F16)
@sc(22)
def s22(img, t, T):
    d = dark(img, (40, 44, 70)); caption(d, "BUT WAIT...", after(T, at(22, 0), 5), y=90, font=F20)
@sc(23)
def s23(img, t, T):
    d = room(img, (70, 90, 130), (110, 80, 50)); sflag(d, 60, 150); put(img, clerk, "point", 150, 198, s=3); d = ImageDraw.Draw(img)
    caption(d, "1753", after(T, at(23, .2)), y=14, font=F20); calpage(d, 280, 150, "NEW", "!", 2, col=(60, 150, 70))
    tag(d, 192, 196, "GREGORIAN, FOR REAL", "done", after(T, at(23, 2.2)), font=F16)
@sc(24)
def s24(img, t, T):
    d = snowy(img, T); calpage(d, 100, 150, "FEB", 17, 3, col=SBLUE)
    k = ease((T - at(24, 3.0)) / .8); calpage(d, lerp(440, 284, k), 150, "MAR", 1, 3, col=(60, 150, 70))
    d = ImageDraw.Draw(img); tag(d, 192, 24, "THE BORING WAY", "plain", after(T, at(24, .4)), font=F16)
    if T > at(24, 3.6): d.line([150, 100, 226, 100], fill=GOLD, width=3); d.polygon([(226, 94), (236, 100), (226, 106)], fill=GOLD)
    tag(d, 192, 190, "11 DAYS: GONE", "bad", after(T, at(24, 4.0)), font=F16)
@sc(25)
def s25(img, t, T):
    d = city(img, T)
    for k in range(4): put(img, others[k], "laugh" if (int(T * 3) + k) % 2 else "idle", 50 + k * 45, 198, s=2)
    put(img, swede, "shock", 300, 198, s=3); d = ImageDraw.Draw(img)
    caption(d, "50 YEARS OF CHAOS", after(T, at(25, .1)), y=14, col=(255, 120, 110)); bubble(d, 120, 110, "TOLD YOU SO", after(T, at(25, 2.0)))
@sc(26)
def s26(img, t, T):
    d = snowy(img, T); pine(d, 40, 178); pine(d, 344, 178); d.rectangle([0, 50, W, 116], fill=(30, 30, 50))
    caption(d, "FOLLOW FOR MORE", after(T, at(26, .1)), y=60); caption(d, "HISTORY'S DUMBEST MOMENTS", after(T, at(26, .6)), y=86, col=(255, 230, 150))
E.pops = [at(i, .4) for i in range(len(E.TS))]; E.thuds = [at(13, 0), at(19, 1.4), at(24, 3.6)]
if __name__ == "__main__": run_video(E.scenes, E.DUR, argv=sys.argv)
