import sys; from kit import *
E = Ep("../work/ep13_defenestration"); at = E.at; sc = E.scene
noble1 = P(dict(coat=(150, 40, 40), pants=(60, 40, 40), hair=(90, 60, 40), beard="full"))
noble2 = P(dict(coat=(60, 90, 60), pants=(50, 50, 40), hair=(140, 100, 60), beard="mustache"))
noble3 = P(dict(coat=(90, 70, 120), pants=(40, 40, 50), hair=(50, 40, 30), beard="full"))
martinic = P(dict(coat=(30, 30, 36), pants=(30, 30, 36), hair=(70, 50, 40), beard="full"))
slavata = P(dict(coat=(70, 40, 80), pants=(40, 30, 40), hair=(120, 110, 100), beard="mustache"))
fabri = P(dict(coat=(150, 110, 70), pants=(90, 70, 50), hair=(160, 120, 70), item="paper"))
fabri_free = P(dict(coat=(150, 110, 70), pants=(90, 70, 50), hair=(160, 120, 70)))
fabri_baron = P(dict(coat=(150, 110, 70), pants=(90, 70, 50), hair=(160, 120, 70), item="medal"))
scholar = P(dict(coat=(70, 70, 90), pants=(50, 50, 60), hair=(200, 200, 200), beard="full", item="paper"))
STONE, STONE_D, BROWN, BROWN_D, RED, GOLD = (196, 186, 166), (160, 150, 132), (110, 76, 40), (80, 54, 28), (200, 40, 40), (240, 200, 70)

def angel(d, x, y, pose="idle", frame=0):
    f = frame % 2; w = (250, 250, 255)
    d.polygon([(x - 3, y - 20), (x - 16, y - 30 + f * 6), (x - 10, y - 12)], fill=K); d.polygon([(x - 3, y - 19), (x - 14, y - 28 + f * 6), (x - 9, y - 13)], fill=w)
    d.polygon([(x + 3, y - 20), (x + 16, y - 30 + f * 6), (x + 10, y - 12)], fill=K); d.polygon([(x + 3, y - 19), (x + 14, y - 28 + f * 6), (x + 9, y - 13)], fill=w)
    d.polygon([(x - 5, y - 18), (x + 5, y - 18), (x + 7, y - 2), (x - 7, y - 2)], fill=K); d.polygon([(x - 4, y - 17), (x + 4, y - 17), (x + 6, y - 3), (x - 6, y - 3)], fill=(236, 236, 250))
    R(d, x - 4, y - 26, x + 4, y - 19, SKIN); d.point((x - 1, y - 23), fill=K); d.point((x + 2, y - 23), fill=K); d.rectangle([x - 4, y - 27, x + 4, y - 26], fill=(240, 210, 120))
    d.ellipse([x - 5, y - 33, x + 5, y - 29], outline=(255, 220, 80))
def manure(d, x, y, T, w=90):
    d.ellipse([x - w // 2 - 1, y - 30, x + w // 2 + 1, y + 10], fill=K); d.ellipse([x - w // 2, y - 29, x + w // 2, y + 9], fill=BROWN)
    d.ellipse([x - w // 3, y - 36, x + w // 3, y - 8], fill=K); d.ellipse([x - w // 3 + 1, y - 35, x + w // 3 - 1, y - 9], fill=(126, 88, 46))
    for k in range(14): r = random.Random(k + 50); d.point((x + r.uniform(-.4, .4) * w, y - r.uniform(4, 30)), fill=BROWN_D)
    for k in range(5):
        a = T * 5 + k * 1.3; fx = x + math.cos(a) * (14 + k * 4); fy = y - 44 + math.sin(a * 1.7) * 6; d.point((fx, fy), fill=K); d.point((fx + 1, fy), fill=K)
    for k in range(3):
        sx = x - 20 + k * 20; s = int(T * 10 + k * 3) % 8; d.line([sx, y - 38 - s, sx + 2, y - 44 - s], fill=(140, 150, 90))
def castle(img, T, mood="day", pile=True, open_win=True):
    img.alpha_composite(SKIES[mood]); d = ImageDraw.Draw(img)
    d.rectangle([0, 186, W, H], fill=(96, 120, 60)); d.rectangle([0, 186, W, 188], fill=(130, 150, 80))
    R(d, 110, 20, 330, 190, STONE)
    for yy in range(28, 186, 12): d.line([111, yy, 329, yy], fill=STONE_D)
    d.polygon([(104, 20), (220, -10), (336, 20)], fill=K); d.polygon([(108, 19), (220, -8), (332, 19)], fill=(150, 70, 50))
    for wx in (130, 170, 270, 300):
        for wy in (40, 100): R(d, wx, wy, wx + 14, wy + 24, (60, 70, 90))
    R(d, 214, 40, 236, 70, (30, 26, 30) if open_win else (60, 70, 90)); d.rectangle([212, 70, 238, 73], fill=STONE_D)
    if pile: manure(d, 226, 192, T, 80)
    return d
def throne_room(img, wx=270):
    d = room(img, (120, 90, 70), (100, 70, 44)); R(d, wx, 40, wx + 70, 140, (160, 200, 236)); d.line([wx + 35, 40, wx + 35, 140], fill=K)
    d.rectangle([wx - 4, 140, wx + 74, 144], fill=(90, 60, 40))
    for k in range(3): R(d, 30 + k * 70, 30, 60 + k * 70, 70, (200, 160, 80))
    return d
def fall_pos(k, x0=225, y0=66, x1=226, y1=170): return int(x0 + (x1 - x0) * k), int(y0 + (y1 - y0) * k * k)

@sc(0)
def s0(img, t, T):
    d = city(img, T, t * 10); d.ellipse([60, 60, 330, 220], fill=K); d.ellipse([61, 61, 329, 219], fill=(80, 150, 70))
    R(d, 120, 56, 280, 90, STONE); d.polygon([(116, 56), (200, 40), (284, 56)], fill=(150, 70, 50))
    for sx in (180, 200, 220): d.polygon([(sx - 6, 56), (sx, 18 if sx == 200 else 30), (sx + 6, 56)], fill=(60, 80, 70))
    caption(d, "PRAGUE, 1618", after(T, .3), y=14, font=F20)
@sc(1)
def s1(img, t, T):
    d = castle(img, T, pile=False, open_win=False)
    for i, fn in enumerate((noble1, noble2, noble3, noble1)):
        put(img, fn, "walk", int(T * 6) + i, int(-40 + t * 45 - i * 26), 204, s=2)
    d = ImageDraw.Draw(img); tag(d, 220, 120, "ANGRY PROTESTANT NOBLES", "bad", after(T, at(1, 1.0)), font=F16)
@sc(2)
def s2(img, t, T):
    d = throne_room(img); put(img, martinic, "idle", 130, 196, s=3); put(img, slavata, "idle", 200, 196, s=3); d = ImageDraw.Draw(img)
    tag(d, 165, 26, "ROYAL GOVERNORS", "lock", after(T, at(2, .5)), font=F16); tag(d, 305, 160, "SERVED THE HABSBURGS", "plain", after(T, at(2, 2.4)))
@sc(3)
def s3(img, t, T):
    d = parch(img); caption(d, "THE FIGHT WAS ABOUT...", after(T, at(3, .0)), y=26, col=(255, 230, 150))
    for k, (w, dt) in enumerate((("RELIGION", .6), ("POWER", 1.4), ("WHO RUNS BOHEMIA", 2.2))): tag(d, 192, 90 + k * 30, w, "plain", after(T, at(3, dt)), font=F16)
@sc(4)
def s4(img, t, T):
    d = throne_room(img); put(img, martinic, "idle", 130, 196, s=3); put(img, slavata, "idle", 220, 196, s=3); d = ImageDraw.Draw(img)
    tag(d, 130, 60, "MARTINIC", "plain", after(T, at(4, .8)), font=F16); tag(d, 220, 60, "SLAVATA", "plain", after(T, at(4, 2.0)), font=F16)
@sc(5)
def s5(img, t, T):
    d = throne_room(img); desk(d, 110, 198, 100); put(img, noble1, "point", 90, 196, s=3); put(img, noble2, "idle", 40, 196, s=3)
    put(img, martinic, "shock", 200, 196, s=3, flip=True); put(img, slavata, "shock", 245, 196, s=3, flip=True); d = ImageDraw.Draw(img)
    tag(d, 192, 26, "A VERY QUICK TRIAL", "lock", after(T, at(5, .5)), font=F16)
@sc(6)
def s6(img, t, T):
    d = dark(img, (40, 26, 30)); caption(d, "THE VERDICT?", after(T, at(6, .0)), y=50, font=F20)
    if T > at(6, .8): tag(d, 192, 130, "GUILTY!", "bad", after(T, at(6, .8)), font=F16)
@sc(7)
def s7(img, t, T):
    d = dark(img, (30, 30, 46)); R(d, 152, 60, 232, 180, (160, 200, 236)); d.line([192, 60, 192, 180], fill=K); d.line([152, 120, 232, 120], fill=K)
    caption(d, "THE PUNISHMENT?", after(T, at(7, .0)), y=14, font=F20)
    if T > at(7, 1.0): caption(d, "OUT THE WINDOW.", after(T, at(7, 1.0)), y=186, col=(255, 120, 110), font=F20)
def throw_scene(img, t, T, i, victims):
    d = throne_room(img)
    for n, (fn, t0) in enumerate(victims):
        k = ease((T - at(i, t0)) / 1.3)
        if k < 1:
            x = int(150 + n * 30 + k * (300 - 150 - n * 30)); y = int(196 - k * 60)
            put(img, fn, "shock", x, y, s=3, rot=int(-k * 80) if k > .5 else 0)
            put(img, noble1, "carry", x - 40, 196, s=3); put(img, noble2, "carry", x - 70, 196, s=3)
        else:
            put(img, noble1, "cheer", 240, 196, s=3); put(img, noble2, "cheer", 200, 196, s=3)
    return ImageDraw.Draw(img)
@sc(8)
def s8(img, t, T):
    d = throw_scene(img, t, T, 8, [(martinic, .8), (slavata, 2.2)]); tag(d, 120, 26, "WHOOSH!", "bad", after(T, at(8, 2.0)), font=F16)
@sc(9)
def s9(img, t, T):
    d = throne_room(img); k = ease((T - at(9, 1.6)) / 1.2)
    if k < 1: put(img, fabri, "shock", int(150 + k * 150), int(196 - k * 60), s=3, rot=int(-k * 80) if k > .5 else 0)
    put(img, noble1, "carry" if k < 1 else "laugh", int(110 + k * 120), 196, s=3); d = ImageDraw.Draw(img)
    caption(d, "...AND THE SECRETARY TOO", after(T, at(9, .3)), y=14)
@sc(10)
def s10(img, t, T):
    d = dark(img, (40, 34, 30)); put(img, fabri, "idle", 192, 196, s=5); d = ImageDraw.Draw(img)
    tag(d, 192, 26, "FILIP FABRICIUS", "plain", after(T, at(10, .4)), font=F16); tag(d, 300, 120, "JUST TAKING NOTES", "lock", after(T, at(10, 2.4)))
@sc(11)
def s11(img, t, T):
    d = castle(img, T, pile=False); p = ease((T - at(11, .3)) / 1.6); y = int(76 + p * 106)
    d.line([250, 76, 250, y], fill=(255, 214, 70), width=3)
    if p > .9: d.polygon([(244, 176), (256, 176), (250, 184)], fill=(255, 214, 70))
    put(img, martinic, "shock", 225, 62, s=1); d = ImageDraw.Draw(img)
    tag(d, 70, 100, "~60-70 FEET", "bad", after(T, at(11, 1.4)), font=F16); tag(d, 70, 130, "(ABOUT 17-21 M)", "plain", after(T, at(11, 2.2)))
@sc(12)
def s12(img, t, T):
    d = castle(img, T); put(img, noble1, "shock", 220, 70, s=1); put(img, noble2, "shock", 231, 70, s=1); d = ImageDraw.Draw(img)
    for n in range(3): put(img, (martinic, slavata, fabri_free)[n], "lie", 206 + n * 16, 178, s=1)
    d = ImageDraw.Draw(img); bubble(d, 226, 30, "UH OH...", after(T, at(12, 1.0)))
@sc(13)
def s13(img, t, T):
    d = castle(img, T); up = T > at(13, 1.4)
    for n, fn in enumerate((martinic, slavata, fabri_free)): put(img, fn, "shock" if up else "lie", 200 + n * 26, 178, s=2 if up else 1)
    d = ImageDraw.Draw(img); caption(d, "STILL ALIVE?!", after(T, at(13, 1.6)), y=100, font=F20)
@sc(14)
def s14(img, t, T):
    d = castle(img, T); put(img, slavata, "lie", 200, 180, s=2); put(img, martinic, "idle", 250, 178, s=2); put(img, fabri_free, "idle", 280, 178, s=2); d = ImageDraw.Draw(img)
    tag(d, 70, 60, "SLAVATA: BADLY HURT", "bad", after(T, at(14, .4))); tag(d, 70, 90, "MARTINIC: BRUISED", "done", after(T, at(14, 1.6))); tag(d, 70, 120, "FABRICIUS: BRUISED", "done", after(T, at(14, 2.6)))
@sc(15)
def s15(img, t, T):
    d = castle(img, T); k = ease((T - at(15, .5)) / 2.0)
    put(img, fabri_free, "run", int(T * 8), int(250 + k * 180), 196, s=2); d = ImageDraw.Draw(img)
    tag(d, 90, 60, "SCURRIED AWAY", "done", after(T, at(15, 1.0)), font=F16)
@sc(16)
def s16(img, t, T):
    d = castle(img, T, pile=False); caption(d, "HOW DID THEY SURVIVE?", after(T, at(16, .1)), y=110, font=F20)
@sc(17)
def s17(img, t, T):
    d = castle(img, T, pile=False, mood="dawn"); k = min(1, max(0, (T - at(17, .2)) / 2.4)); x, y = fall_pos(k * .6)
    put(img, slavata, "shock", x, y + 34, s=2)
    put(img, angel, "idle", int(T * 6), x - 30, y + 30, s=2); put(img, angel, "idle", int(T * 6) + 1, x + 30, y + 30, s=2, flip=True); d = ImageDraw.Draw(img)
    tag(d, 70, 40, "CATHOLIC VERSION", "lock", after(T, at(17, .2))); tag(d, 70, 70, "ANGELS!", "done", after(T, at(17, 1.2)), font=F16)
@sc(18)
def s18(img, t, T):
    d = castle(img, T); k = min(1, max(0, (T - at(18, .2)) / 1.0)); x, y = fall_pos(k)
    if k < 1: put(img, slavata, "shock", x, y, s=1, rot=int(k * 300))
    else: put(img, slavata, "lie", 226, 172, s=1)
    d = ImageDraw.Draw(img); tag(d, 70, 40, "PROTESTANT VERSION", "lock", after(T, at(18, .2))); tag(d, 70, 70, "MANURE!", "bad", after(T, at(18, 1.4)), font=F16)
    if k >= 1 and T < at(18, 1.8): tag(d, 226, 140, "SPLAT", "plain", 1, font=F16)
@sc(19)
def s19(img, t, T):
    d = castle(img, T); put(img, scholar, "point", 120, 200, s=3); d = ImageDraw.Draw(img)
    tag(d, 300, 110, "MORE BELIEVABLE", "done", after(T, at(19, 1.6))); tag(d, 120, 60, "HISTORIANS", "plain", after(T, at(19, .3)), font=F16)
@sc(20)
def s20(img, t, T):
    d = dark(img, (30, 30, 46)); put(img, fabri_free, "idle", 192, 196, s=4); d = ImageDraw.Draw(img)
    caption(d, "BUT WAIT...", after(T, at(20, .1)), y=20, font=F20)
@sc(21)
def s21(img, t, T):
    d = throne_room(img); put(img, fabri_baron, "cheer" if T > at(21, .8) else "idle", 192, 196, s=4); d = ImageDraw.Draw(img)
    if T > at(21, .8): R(d, 180, 72, 204, 80, GOLD); [d.polygon([(cx - 3, 72), (cx, 64), (cx + 3, 72)], fill=GOLD) for cx in (183, 192, 201)]
    tag(d, 192, 26, "MADE A NOBLEMAN", "done", after(T, at(21, .8)), font=F16)
@sc(22)
def s22(img, t, T):
    d = parch(img); d.text((40, 24), "BY ROYAL GRACE", font=F16, fill=(60, 40, 30))
    for k in range(3): R(d, 40, 50 + k * 10, 340 - k * 40, 55 + k * 10, K, False)
    tag(d, 192, 120, "BARON VON HOHENFALL", "lock", after(T, at(22, .6)), font=F16); d.ellipse([290, 150, 330, 190], fill=(180, 40, 40)); d.ellipse([296, 156, 324, 184], fill=(150, 30, 30))
@sc(23)
def s23(img, t, T):
    d = castle(img, T, pile=False); put(img, fabri_baron, "cheer", 225, 70, s=1); d = ImageDraw.Draw(img)
    caption(d, "\"BARON OF THE", after(T, at(23, .3)), y=100, font=F20); caption(d, "HIGH FALL\"", after(T, at(23, .9)), y=126, col=(255, 180, 90), font=F20)
@sc(24)
def s24(img, t, T):
    d = dark(img, (30, 40, 30)); put(img, fabri_baron, "cheer", 140, 196, s=4); d = ImageDraw.Draw(img)
    p = ease((T - at(24, .6)) / 1.0); y = int(180 - p * 120); d.line([280, 180, 280, y], fill=(120, 230, 120), width=6)
    d.polygon([(268, y), (292, y), (280, y - 14)], fill=(120, 230, 120)); tag(d, 280, 196, "PROMOTED", "done", after(T, at(24, 1.4)), font=F16)
    tag(d, 140, 30, "FOR BEING THROWN OUT", "plain", after(T, at(24, 2.4)))
@sc(25)
def s25(img, t, T):
    d = dark(img, (40, 34, 40)); d.line([120, 160, 120, 120], fill=K, width=2); R(d, 121, 120, 143, 132, (240, 200, 70)); d.line([260, 160, 260, 120], fill=K, width=2); R(d, 261, 120, 283, 132, RED)
    caption(d, "SADLY, IT GOT WORSE", after(T, at(25, .2)), y=14); tag(d, 192, 186, "THE THIRTY YEARS' WAR", "bad", after(T, at(25, 2.4)), font=F16)
@sc(26)
def s26(img, t, T):
    d = parch(img); d.text((40, 30), "DE-FEN-ES-TRA-TION", font=F20, fill=(60, 40, 30)); d.text((40, 58), "(noun)", font=F8, fill=(100, 70, 50))
    tag(d, 192, 110, "THROWING SOMEONE", "plain", after(T, at(26, 2.2)), font=F16); tag(d, 192, 140, "OUT OF A WINDOW", "plain", after(T, at(26, 3.0)), font=F16)
@sc(27)
def s27(img, t, T):
    d = castle(img, T); caption(d, "PRAGUE'S", after(T, at(27, .3)), y=90, font=F20); caption(d, "SECOND ONE!", after(T, at(27, 1.0)), y=116, col=(255, 180, 90), font=F20)
@sc(28)
def s28(img, t, T):
    d = castle(img, T); d.rectangle([0, 84, W, 150], fill=(30, 30, 50))
    caption(d, "FOLLOW FOR MORE", after(T, at(28, .1)), y=94); caption(d, "HISTORY'S DUMBEST MOMENTS", after(T, at(28, .6)), y=120, col=(255, 230, 150))
E.pops = [at(i, .4) for i in range(len(E.TS))]; E.thuds = [at(6, .8), at(18, 1.2), at(8, 2.1)]
if __name__ == "__main__": run_video(E.scenes, E.DUR, argv=sys.argv)
