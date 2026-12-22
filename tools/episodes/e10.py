import sys; from kit import *
E = Ep("../work/ep10_lost_days"); at = E.at; sc = E.scene
brit = P(dict(coat=(90, 110, 160), pants=(70, 60, 50), hair=(110, 80, 50), hat="tricorn", hatc=(50, 44, 40)))
wife = P(dict(coat=(170, 80, 90), pants=(60, 50, 50), hair=(120, 70, 40), dress=True, hat="bonnet", hatc=(236, 226, 196)))
mp = P(dict(coat=(40, 40, 50), pants=(40, 40, 50), hair=(236, 236, 236), hat="tricorn", hatc=(30, 30, 30)))
mp2 = P(dict(coat=(120, 40, 40), pants=(50, 40, 40), hair=(236, 236, 236)))
french = P(dict(coat=(60, 80, 170), pants=(236, 236, 236), hair=(60, 40, 30), hat="bicorne", hatc=(40, 40, 50)))
franklin = P(dict(coat=(140, 100, 60), pants=(90, 70, 50), hair=(200, 200, 200), item="paper"))
taxman = P(dict(coat=(50, 50, 60), pants=(50, 50, 60), hair=(60, 50, 40), hat="bowler", hatc=(30, 30, 30), item="paper"))
gw = P(dict(coat=(40, 60, 130), pants=(236, 226, 196), hair=(236, 236, 236), hat="tricorn", hatc=(30, 30, 30)))
crowd = [P(dict(coat=c, pants=(60, 60, 70), hair=h, hat=ht, hatc=hc, dress=dr)) for c, h, ht, hc, dr in [
    ((200, 90, 60), (120, 70, 40), None, None, True), ((60, 130, 90), (40, 30, 30), "tricorn", (50, 40, 40), False),
    ((220, 180, 70), (200, 160, 90), "bonnet", (236, 226, 196), True), ((120, 80, 150), (90, 60, 40), "tricorn", (40, 40, 40), False),
    ((80, 120, 200), (30, 30, 30), None, None, False)]]
RED, GOLD, CREAM = (196, 40, 44), (240, 200, 70), (240, 236, 214)

def calpage(d, x, y, mon, day, s=1, col=RED, dow=None):  # tear-off calendar page centred at x, bottom y
    w, h = 30 * s, 36 * s
    R(d, x - w // 2, y - h, x + w // 2, y, CREAM); d.rectangle([x - w // 2 + 1, y - h + 1, x + w // 2 - 1, y - h + 9 * s], fill=col)
    f = F8 if s < 2 else F16; fb = F16 if s < 2 else F20
    d.text((x - d.textlength(mon, font=f) / 2, y - h + 1 + (0 if s < 2 else 0)), mon, font=f, fill=(255, 255, 255))
    t = str(day); d.text((x - d.textlength(t, font=fb) / 2, y - h + 11 * s), t, font=fb, fill=(30, 30, 40))
    if dow: d.text((x - d.textlength(dow, font=F8) / 2, y - 10), dow, font=F8, fill=(90, 90, 100))
    for k in range(-w // 2 + 4, w // 2 - 2, 6): d.ellipse([x + k, y - h - 2, x + k + 3, y - h + 1], fill=K)
def bedroom(img, night=True):
    d = room(img, (70, 70, 110) if night else (150, 130, 100), (110, 80, 50)); window(d, 40, 40, 60, 50, night=night)
    return d
def bed(d, x, y):
    R(d, x - 60, y - 22, x + 60, y - 6, (140, 90, 50)); R(d, x - 64, y - 46, x - 56, y, (120, 76, 40)); R(d, x + 56, y - 34, x + 64, y, (120, 76, 40))
    R(d, x - 54, y - 30, x + 54, y - 20, (236, 236, 236)); R(d, x - 54, y - 34, x - 30, y - 26, (250, 250, 250))
def sleeper(d, x, y, awake=False):  # head on pillow + blanket bump
    R(d, x - 28, y - 32, x + 50, y - 22, (90, 110, 160)); R(d, x - 46, y - 40, x - 32, y - 28, SKIN); d.rectangle([x - 46, y - 42, x - 32, y - 40], fill=(110, 80, 50))
    if awake: d.rectangle([x - 43, y - 37, x - 42, y - 35], fill=K); d.rectangle([x - 38, y - 37, x - 37, y - 35], fill=K); d.rectangle([x - 41, y - 32, x - 39, y - 31], fill=K)
    else: d.line([x - 44, y - 35, x - 42, y - 35], fill=K); d.line([x - 39, y - 35, x - 37, y - 35], fill=K)
def zzz(d, x, y, T):
    for k in range(3):
        p = (T * .8 + k / 3) % 1; d.text((x + p * 20, y - p * 30), "z", font=F8 if k else F16, fill=(255, 255, 255))
def clock(d, x, y, r, T, speed=1.0):
    d.ellipse([x - r - 2, y - r - 2, x + r + 2, y + r + 2], fill=K); d.ellipse([x - r, y - r, x + r, y + r], fill=CREAM)
    a = T * speed; d.line([x, y, x + math.sin(a) * r * .8, y - math.cos(a) * r * .8], fill=K, width=2)
    d.line([x, y, x + math.sin(a / 12) * r * .5, y - math.cos(a / 12) * r * .5], fill=K, width=3)
def caesar(d, x, y, pose="idle", frame=0):
    person(d, x, y, pose, frame, coat=(240, 240, 232), pants=(240, 240, 232), hair=(80, 60, 40), dress=True)
    d.line([x - 6, y - 16, x + 5, y - 9], fill=RED, width=2)
    for k in range(-4, 5, 2): d.point((x + k, y - 28), fill=(70, 160, 60)); d.point((x + k + 1, y - 27), fill=(50, 130, 50))
def pope(d, x, y, pose="idle", frame=0):
    person(d, x, y, pose, frame, coat=(240, 240, 236), pants=(240, 240, 236), hair=(200, 200, 200), dress=True)
    d.polygon([(x - 4, y - 27), (x + 4, y - 27), (x + 3, y - 36), (x, y - 39), (x - 3, y - 36)], fill=(240, 236, 220)); d.line([x, y - 37, x, y - 28], fill=GOLD)
    d.line([x + 8, y - 4, x + 8, y - 30], fill=GOLD, width=2); d.line([x + 5, y - 26, x + 11, y - 26], fill=GOLD, width=2)
def sun_season(d, x, y, kind):
    if kind == "sun":
        d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=(255, 210, 60))
        for k in range(8): a = k * math.pi / 4; d.line([x + math.cos(a) * 15, y + math.sin(a) * 15, x + math.cos(a) * 20, y + math.sin(a) * 20], fill=(255, 210, 60), width=2)
    else:
        for k in range(6): a = k * math.pi / 3; d.line([x, y, x + math.cos(a) * 14, y + math.sin(a) * 14], fill=(200, 230, 255), width=2)
def europe_map(d):
    d.rectangle([0, 0, W, H], fill=(50, 110, 190))
    d.polygon([(40, 40), (70, 30), (86, 60), (92, 100), (76, 130), (50, 128), (60, 100), (44, 80)], fill=K)
    d.polygon([(42, 42), (69, 32), (84, 60), (90, 99), (75, 128), (52, 126), (62, 100), (46, 80)], fill=(120, 180, 90))
    d.polygon([(130, 216), (120, 120), (160, 90), (240, 70), (340, 60), (384, 70), (384, 216)], fill=K)
    d.polygon([(132, 216), (122, 121), (161, 92), (240, 72), (340, 62), (384, 72), (384, 216)], fill=(200, 180, 120))
def coat_flag(d, x, y, kind):
    flag(d, x, y, kind) if kind in ("us", "uk") else None
def frame_painting(d, x0, y0, x1, y1):
    R(d, x0 - 6, y0 - 6, x1 + 6, y1 + 6, (180, 140, 50)); d.rectangle([x0, y0, x1, y1], fill=(90, 70, 50))
def placard(d, x, y, text, s=1):
    d.line([x, y, x, y - 40 * s], fill=(110, 80, 50), width=2)
    tw = d.textlength(text, font=F8) + 8; R(d, x - tw / 2, y - 56 * s, x + tw / 2, y - 40 * s, CREAM); d.text((x - tw / 2 + 4, y - 54 * s), text, font=F8, fill=(30, 30, 40))
def baby(d, x, y, pose="idle", frame=0):
    R(d, x - 8, y - 10, x + 8, y, (236, 236, 236)); R(d, x - 5, y - 18, x + 5, y - 9, SKIN); d.point((x - 2, y - 15), fill=K); d.point((x + 2, y - 15), fill=K)
    d.line([x - 1, y - 12, x + 1, y - 12], fill=K)
def cake(d, x, y):
    R(d, x - 26, y - 20, x + 26, y, (240, 200, 210)); R(d, x - 26, y - 24, x + 26, y - 18, (255, 250, 250))
    for k in (-14, 0, 14): d.line([x + k, y - 24, x + k, y - 34], fill=(120, 170, 230), width=2); d.ellipse([x + k - 2, y - 40, x + k + 2, y - 34], fill=(255, 190, 60))

@sc(0)
def s0(img, t, T):
    d = bedroom(img); bed(d, 220, 196); sleeper(d, 220, 196); zzz(d, 180, 140, T)
    calpage(d, 330, 120, "SEPT", 2, 1, dow="WED"); d = ImageDraw.Draw(img)
    caption(d, "1752", after(T, .3), y=14, font=F20); tag(d, 330, 136, "GOOD NIGHT", "night", after(T, 2.2))
@sc(1)
def s1(img, t, T):
    d = bedroom(img, night=False); bed(d, 220, 196); sleeper(d, 220, 196, awake=True)
    calpage(d, 330, 120, "SEPT", 14, 1, dow="THU"); d = ImageDraw.Draw(img); caption(d, "GOOD MORNING?", after(T, at(1, .2)), y=14, font=F20)
@sc(2)
def s2(img, t, T):
    d = dark(img, (40, 44, 70))
    for i, day in enumerate(range(3, 14)):
        x = 30 + i * 33; y = 120 + (min(1, max(0, (T - at(2, .3) - i * .12) * 2)) ** 2) * 160
        calpage(d, x, y, "SEPT", day)
    caption(d, "11 DAYS: GONE", after(T, at(2, 1.6)), y=170, col=(255, 120, 110), font=F20)
@sc(3)
def s3(img, t, T):
    d = city(img, T, t * 10); put(img, brit, "shock", 150, 198, s=3); put(img, wife, "shock", 230, 198, s=3); d = ImageDraw.Draw(img)
    caption(d, "THE YEAR BRITAIN", after(T, at(3, .3)), y=14); caption(d, "DELETED SEPTEMBER", after(T, at(3, 1.4)), y=36, col=(255, 120, 110))
@sc(4)
def s4(img, t, T):
    d = outdoor(img, T, 0, "day", ground=(200, 180, 130))
    for cx in (60, 110, 274, 324): R(d, cx - 6, 90, cx + 6, 176, (236, 230, 214)); R(d, cx - 9, 84, cx + 9, 90, (236, 230, 214))
    put(img, caesar, "point", 192, 198, s=3); d = ImageDraw.Draw(img)
    tag(d, 192, 40, "JULIUS CAESAR", "lock", after(T, at(4, .3)), font=F16); tag(d, 192, 70, "JULIAN CALENDAR", "plain", after(T, at(4, 1.2)))
@sc(5)
def s5(img, t, T):
    d = dark(img, (40, 44, 70)); clock(d, 110, 108, 40, T, 6)
    d = ImageDraw.Draw(img); tag(d, 270, 80, "1 YEAR = TOO LONG", "plain", after(T, at(5, .2)), font=F16); tag(d, 270, 120, "+11 MINUTES", "bad", after(T, at(5, .9)), font=F16)
@sc(6)
def s6(img, t, T):
    d = dark(img, (40, 44, 70)); put(img, caesar, "laugh" if int(T * 3) % 2 else "idle", 192, 190, s=4); d = ImageDraw.Draw(img)
    bubble(d, 192, 70, "IT'S ONLY 11 MINUTES!", after(T, at(6, .2)))
@sc(7)
def s7(img, t, T):
    d = outdoor(img, T, 0, "day"); k = ease((T - at(7, .6)) / 3)
    for i in range(6):
        x = 50 + i * 57; sun_season(d, x + k * 30, 70, "sun" if i % 2 else "snow")
    calpage(d, 192, 168, "JULY?", "??", 2, col=(60, 120, 200))
    d = ImageDraw.Draw(img); tag(d, 192, 24, "CALENDAR DRIFTS OFF THE SEASONS", "bad", after(T, at(7, 2.0)))
@sc(8)
def s8(img, t, T):
    d = room(img, (150, 50, 50), (150, 120, 80)); put(img, pope, "point", 150, 198, s=3); d = ImageDraw.Draw(img)
    paperdoc(d, 270, 150, "CALENDAR"); caption(d, "1582", after(T, at(8, .2)), y=14, font=F20)
    tag(d, 150, 62, "POPE GREGORY XIII", "lock", after(T, at(8, 1.5))); tag(d, 270, 166, "GREGORIAN", "done", after(T, at(8, 3.6)))
@sc(9)
def s9(img, t, T):
    d = ImageDraw.Draw(img); europe_map(d)
    for k, (x, y) in enumerate([(180, 150), (240, 130), (300, 110), (220, 180), (160, 120)]):
        if T > at(9, .2 + k * .3): tag(d, x, y, "SWITCHED", "done", after(T, at(9, .2 + k * .3)))
    tag(d, 66, 80, "BRITAIN", "plain", 1)
@sc(10)
def s10(img, t, T):
    d = dark(img, (40, 44, 70)); put(img, brit, "idle", 192, 198, s=4); d = ImageDraw.Draw(img)
    bubble(d, 192, 70, "NO THANKS.", after(T, at(10, .2))); flag(d, 290, 190, "uk")
@sc(11)
def s11(img, t, T):
    d = dark(img, (40, 44, 70)); n = int(1582 + min(1, max(0, (T - at(11, .2)) / 3)) * 170)
    caption(d, f"{n}", 1, y=60, font=F20); tag(d, 192, 120, "STILL ON THE OLD CALENDAR", "bad", after(T, at(11, .8)), font=F16)
@sc(12)
def s12(img, t, T):
    d = sea(img, T, 0, "day", 150); d.rectangle([0, 140, 90, H], fill=(120, 180, 90)); d.rectangle([294, 140, W, H], fill=(120, 180, 90))
    bx = 90 + ease((T - at(12, .5)) / 2.6) * 200; warship(d, bx, 168, int(T * 4))
    put(img, brit, "idle", 50, 170, s=2); put(img, french, "idle", 340, 170, s=2, flip=True); d = ImageDraw.Draw(img)
    calpage(d, 50, 100, "SEPT", 1); calpage(d, 340, 100, "SEPT", 12, col=(60, 80, 170))
    tag(d, 192, 30, "+10 TO 11 DAYS", "bad", after(T, at(12, 2.4)), font=F16)
@sc(13)
def s13(img, t, T):
    d = outdoor(img, T, 0, "day")
    for k in range(5): tulip(d, 60 + k * 70, 176, (230, 210, 60))
    put(img, crowd[1], "cheer", 150, 198, s=2); put(img, crowd[2], "cheer", 230, 198, s=2); d = ImageDraw.Draw(img)
    calpage(d, 320, 120, "MARCH", 25, 1, col=(60, 150, 70)); caption(d, "HAPPY NEW YEAR!", after(T, at(13, 2.4)), y=14, font=F20)
@sc(14)
def s14(img, t, T):
    d = room(img, (60, 90, 70), (110, 80, 50))
    for k in range(5): put(img, [mp, mp2][k % 2], "cheer" if (int(T * 4) + k) % 2 else "idle", 60 + k * 66, 198, s=2)
    d = ImageDraw.Draw(img); paperdoc(d, 192, 120, "THE ACT"); tag(d, 192, 30, "PARLIAMENT, 1750", "lock", after(T, at(14, .5)), font=F16)
@sc(15)
def s15(img, t, T):
    d = dark(img, (40, 44, 70)); k = ease((T - at(15, .4)) / 2)
    calpage(d, 110, 130, "MARCH", 25, 2, col=(60, 150, 70));
    if T > at(15, 1.6): d.line([80, 60, 140, 140], fill=RED, width=4)
    calpage(d, 280, 130, "JAN", 1, 2, col=(60, 120, 200)); d = ImageDraw.Draw(img)
    tag(d, 280, 160, "NEW YEAR'S DAY", "done", after(T, at(15, 1.8))); tag(d, 192, 190, "1751: ONLY 282 DAYS", "bad", after(T, at(15, 3.6)), font=F16)
@sc(16)
def s16(img, t, T):
    d = dark(img, (40, 44, 70)); calpage(d, 100, 150, "SEPT", 2, 3)
    k = ease((T - at(16, 1.5)) / .8); x2 = lerp(400, 284, k); calpage(d, x2, 150, "SEPT", 14, 3)
    d = ImageDraw.Draw(img); tag(d, 192, 30, "SKIP!", "bad", after(T, at(16, 2.6)), font=F16)
    if T > at(16, 2.4): d.line([150, 110, 230, 110], fill=GOLD, width=3); d.polygon([(230, 104), (240, 110), (230, 116)], fill=GOLD)
@sc(17)
def s17(img, t, T):
    d = outdoor(img, T, 0, "day"); flag(d, 110, 176, "uk"); flag(d, 270, 176, "uk")
    put(img, crowd[4], "idle", 150, 198, s=2); put(img, crowd[3], "idle", 300, 198, s=2)
    d = ImageDraw.Draw(img); tag(d, 110, 40, "BRITAIN", "done", after(T, at(17, .6)), font=F16); tag(d, 270, 40, "AMERICAN COLONIES", "done", after(T, at(17, 1.8)), font=F16)
@sc(18)
def s18(img, t, T):
    d = room(img, (150, 130, 100), (110, 80, 50)); desk(d, 250, 198, 120); put(img, franklin, "point", 120, 198, s=3); d = ImageDraw.Draw(img)
    R(d, 214, 70, 290, 176, CREAM); d.text((222, 74), "SEPTEMBER", font=F8, fill=RED)
    for i, dd in enumerate([1, 2] + list(range(14, 31))):
        d.text((220 + (i % 5) * 14, 88 + (i // 5) * 16), str(dd), font=F8, fill=(30, 30, 40))
    tag(d, 120, 40, "BEN FRANKLIN", "lock", after(T, at(18, .2))); tag(d, 252, 190, "ONLY 19 DAYS", "bad", after(T, at(18, 2.6)), font=F16)
@sc(19)
def s19(img, t, T):
    d = city(img, T, t * 20)
    for k in range(5): put(img, crowd[k], "walk", int(T * 6) + k, 40 + k * 70 + t * 8, 198, s=2)
    d = ImageDraw.Draw(img)
    for k in (1, 3): placard(d, 52 + k * 70 + t * 8, 160, "GIVE US OUR 11 DAYS!")
    tag(d, 192, 20, "LEGEND SAYS...", "night", after(T, at(19, .2)), font=F16)
@sc(20)
def s20(img, t, T):
    d = room(img, (110, 40, 40), (90, 60, 40), stripe=False); frame_painting(d, 70, 30, 314, 160)
    for k in range(4): put(img, crowd[k], "laugh" if (int(T * 3) + k) % 2 else "idle", 110 + k * 50, 156, s=2)
    d = ImageDraw.Draw(img); placard(d, 262, 156, "GIVE US OUR 11 DAYS")
    tag(d, 192, 186, "WILLIAM HOGARTH, 1755", "lock", after(T, at(20, 2.4)), font=F16)
@sc(21)
def s21(img, t, T):
    d = city(img, T); d = ImageDraw.Draw(img)
    for k in range(3): put(img, crowd[k], "idle", 120 + k * 70, 198, s=2)
    tag(d, 192, 40, "RIOTS?", "plain", after(T, at(21, .2)), font=F16); tag(d, 192, 80, "PROBABLY A MYTH", "bad", after(T, at(21, 1.4)), font=F16)
@sc(22)
def s22(img, t, T):
    d = room(img, (120, 120, 130), (90, 90, 100)); desk(d, 230, 198, 140); put(img, taxman, "point", 120, 198, s=3); d = ImageDraw.Draw(img)
    coins(d, 230, 172, 4); tag(d, 192, 30, "UK TAX OFFICE", "lock", after(T, at(22, .4)), font=F16)
    if T > at(22, 3.2): calpage(d, 300, 150, "APRIL", 6, 2, col=(60, 120, 200))
@sc(23)
def s23(img, t, T):
    d = dark(img, (40, 44, 70)); items = [("MARCH 25", .2), ("+ 11 DAYS", 2.4), ("+ 1 DAY (1800)", 4.2)]
    for k, (txt, dt) in enumerate(items): tag(d, 192, 40 + k * 34, txt, "plain", after(T, at(23, dt)), font=F16)
    if T > at(23, 5.4): d.line([120, 140, 264, 140], fill=GOLD, width=2)
    caption(d, "= APRIL 6", after(T, at(23, 5.6)), y=150, font=F20)
@sc(24)
def s24(img, t, T):
    d = room(img, (150, 130, 100), (110, 80, 50)); R(d, 150, 150, 234, 190, (140, 90, 50))
    put(img, baby, "idle", 192, 152, s=3); d = ImageDraw.Draw(img); tag(d, 192, 30, "GEORGE WASHINGTON", "lock", after(T, at(24, .3)), font=F16)
    if T > at(24, 2.2): calpage(d, 320, 130, "FEB", 11, 1, dow="1731")
@sc(25)
def s25(img, t, T):
    d = dark(img, (40, 44, 70)); calpage(d, 110, 150, "FEB", 11, 2); d.text((96, 154), "1731", font=F8, fill=(255, 255, 255))
    if T > at(25, 1.4):
        d.line([80, 80, 140, 150], fill=RED, width=4); calpage(d, 280, 150, "FEB", 22, 2, col=(60, 120, 200)); d.text((266, 154), "1732", font=F8, fill=(255, 255, 255))
    d = ImageDraw.Draw(img); tag(d, 192, 30, "AFTER THE SWITCH", "done", after(T, at(25, 1.4)), font=F16)
@sc(26)
def s26(img, t, T):
    d = room(img, (150, 130, 100), (110, 80, 50)); cake(d, 270, 196); put(img, gw, "cheer" if int(T * 3) % 2 else "idle", 140, 198, s=3)
    d = ImageDraw.Draw(img); caption(d, "SAME BABY.", after(T, at(26, .1)), y=14); caption(d, "NEW BIRTHDAY.", after(T, at(26, .8)), y=36, col=(150, 210, 255))
    caption(d, "DIFFERENT YEAR.", after(T, at(26, 1.5)), y=58, col=(255, 120, 110))
@sc(27)
def s27(img, t, T):
    d = city(img, T); d.rectangle([0, 50, W, 116], fill=(30, 30, 50))
    caption(d, "FOLLOW FOR MORE", after(T, at(27, .1)), y=60); caption(d, "HISTORY'S DUMBEST MOMENTS", after(T, at(27, .6)), y=86, col=(255, 230, 150))
E.pops = [at(i, .4) for i in range(len(E.TS))]; E.thuds = [at(2, .4), at(16, 2.4)]
if __name__ == "__main__": run_video(E.scenes, E.DUR, argv=sys.argv)
