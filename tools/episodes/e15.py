import sys; from kit import *
E = Ep("../work/ep15_pastry_war"); at = E.at; sc = E.scene
chef = P(dict(coat=(240, 240, 240), pants=(60, 60, 70), hair=(60, 40, 30), beard="mustache", hat="bonnet", hatc=(250, 250, 250)))
officer1 = P(dict(coat=(40, 70, 50), pants=(220, 220, 210), hair=(40, 30, 26), beard="mustache", hat="shako", hatc=(30, 30, 36)))
officer2 = P(dict(coat=(40, 70, 50), pants=(220, 220, 210), hair=(60, 40, 30), hat="shako", hatc=(30, 30, 36)))
officer3 = P(dict(coat=(40, 70, 50), pants=(220, 220, 210), hair=(30, 24, 20), beard="full", hat="shako", hatc=(30, 30, 36)))
king = P(dict(coat=(40, 50, 120), pants=(220, 220, 210), hair=(150, 140, 130), beard="full", item="paper"))
frminister = P(dict(coat=(40, 50, 120), pants=(40, 40, 50), hair=(90, 70, 50), item="paper"))
mxpres = P(dict(coat=(40, 40, 46), pants=(40, 40, 46), hair=(40, 30, 26), beard="mustache"))
santa = P(dict(coat=(30, 50, 100), pants=(220, 220, 210), hair=(40, 30, 26), hat="bicorne", hatc=(30, 30, 36), item="medal"))
santa_nohat = P(dict(coat=(30, 50, 100), pants=(220, 220, 210), hair=(40, 30, 26), item="medal"))
brit = P(dict(coat=(180, 40, 40), pants=(230, 230, 230), hair=(160, 120, 70), hat="top", hatc=(30, 30, 36)))
crowd1 = P(dict(coat=(150, 90, 50), pants=(80, 60, 40), hair=(40, 30, 26), hat="straw", hatc=(220, 190, 110)))
crowd2 = P(dict(coat=(200, 200, 190), pants=(90, 80, 60), hair=(30, 24, 20), hat="straw", hatc=(220, 190, 110)))
crowd3 = P(dict(coat=(120, 50, 50), pants=(60, 60, 60), hair=(60, 40, 30), dress=True))
ilsold = P(dict(coat=(50, 70, 130), pants=(120, 140, 180), hair=(150, 110, 60), hat="cap", hatc=(50, 70, 130)))
ilsold2 = P(dict(coat=(50, 70, 130), pants=(120, 140, 180), hair=(70, 50, 30), hat="cap", hatc=(50, 70, 130), beard="full"))
GOLD, RED, CREAM, BROWN = (240, 200, 70), (200, 40, 40), (250, 236, 200), (170, 110, 60)
MXG, MXR, FRB = (0, 120, 70), (200, 30, 40), (30, 60, 160)

def tricolor(d, x, y, cols, w=36, h=24, wave=0):
    d.line([x, y, x, y - h - 30], fill=K, width=2)
    for k, c in enumerate(cols):
        x0 = x + 1 + k * w // 3; d.rectangle([x0, y - h - 30 + wave * (k % 2), x0 + w // 3, y - 30 + wave * (k % 2)], fill=c)
    d.rectangle([x + 1, y - h - 31, x + w + 1, y - h - 30], fill=K)
def mx_flag(d, x, y, w=36, h=24):
    tricolor(d, x, y, (MXG, (240, 240, 240), MXR), w, h); cx = x + 1 + w // 2; d.ellipse([cx - 3, y - 30 - h // 2 - 3, cx + 3, y - 30 - h // 2 + 3], fill=(150, 110, 50))
def fr_flag(d, x, y, w=36, h=24): tricolor(d, x, y, (FRB, (240, 240, 240), RED), w, h)
def pastry(d, x, y, kind=0, s=1):
    if kind == 0:  # croissant
        d.ellipse([x - 9 * s, y - 6 * s, x + 9 * s, y + 1], fill=K); d.ellipse([x - 8 * s, y - 5 * s, x + 8 * s, y], fill=(220, 160, 70))
        for k in (-4, 0, 4): d.line([x + k * s, y - 5 * s, x + (k + 1) * s, y], fill=(170, 110, 40))
    elif kind == 1:  # cake
        R(d, x - 8 * s, y - 10 * s, x + 8 * s, y, CREAM); d.rectangle([x - 8 * s, y - 6 * s, x + 8 * s, y - 5 * s], fill=(230, 120, 150)); d.ellipse([x - 2 * s, y - 14 * s, x + 2 * s, y - 10 * s], fill=RED)
    else:  # tart
        d.ellipse([x - 7 * s, y - 5 * s, x + 7 * s, y + 1], fill=K); d.ellipse([x - 6 * s, y - 4 * s, x + 6 * s, y], fill=(210, 150, 80)); d.ellipse([x - 4 * s, y - 4 * s, x + 4 * s, y - 1], fill=(220, 60, 90))
def bakery(img, T, wrecked=0):
    d = room(img, (236, 214, 170), (150, 100, 60))
    R(d, 20, 30, 140, 40, (180, 60, 60)); d.text((30, 31), "PATISSERIE", font=F8, fill=(255, 240, 200))
    for k in range(3):  # shelves
        R(d, 250, 40 + k * 32, 370, 44 + k * 32, (120, 80, 50))
        for j in range(5):
            if not (wrecked and (j + k) % 2): pastry(d, 262 + j * 24, 40 + k * 32, (j + k) % 3)
    R(d, 30, 150, 230, 170, (140, 90, 50)); d.rectangle([30, 146, 230, 150], fill=(230, 220, 200))
    if not wrecked:
        for j in range(6): pastry(d, 50 + j * 32, 146, j % 3)
    else:
        for j in range(8): r = random.Random(j); pastry(d, int(r.uniform(30, 360)), int(r.uniform(178, 210)), j % 3)
        d.line([250, 72, 300, 66], fill=K, width=2)
    return d
def ship(img, d, x, y, T, s=1, fire=False):
    warship(d, x, y + int(math.sin(T * 2 + x) * 2)); d.rectangle([x + 16, y - 66, x + 22, y - 61], fill=FRB); d.rectangle([x + 22, y - 66, x + 25, y - 61], fill=(240, 240, 240))
    if fire and int(T * 4 + x) % 3 == 0: d.ellipse([x + 44, y - 14, x + 60, y - 2], fill=(250, 250, 240))
def fort(d, x, y, dmg=0):
    R(d, x - 70, y - 50, x + 70, y, (196, 186, 160))
    for k in range(-70, 70, 16): R(d, x + k, y - 58, x + k + 9, y - 50, (196, 186, 160))
    R(d, x - 14, y - 80, x + 14, y - 50, (180, 170, 146)); d.rectangle([x - 4, y - 24, x + 4, y], fill=(60, 50, 40))
    for k in range(int(dmg * 6)): r = random.Random(k); cx, cy = x + r.uniform(-60, 60), y - r.uniform(8, 46); d.ellipse([cx - 5, cy - 4, cx + 5, cy + 4], fill=(90, 80, 70))
def leg(d, x, y, s=1, cork=False):
    c = (190, 150, 100) if cork else SKIN; R(d, x - 4 * s, y - 30 * s, x + 4 * s, y - 6 * s, c); R(d, x - 4 * s, y - 6 * s, x + 10 * s, y, (40, 30, 26) if not cork else (150, 110, 70))
    if not cork: R(d, x - 5 * s, y - 34 * s, x + 5 * s, y - 26 * s, (220, 220, 210))
def coffin(d, x, y, w=60):
    d.polygon([(x - w // 2, y - 14), (x + w // 2, y - 14), (x + w // 2 + 6, y - 7), (x + w // 2, y), (x - w // 2, y), (x - w // 2 - 6, y - 7)], fill=K)
    d.polygon([(x - w // 2 + 1, y - 13), (x + w // 2 - 1, y - 13), (x + w // 2 + 4, y - 7), (x + w // 2 - 1, y - 1), (x - w // 2 + 1, y - 1), (x - w // 2 - 4, y - 7)], fill=(90, 50, 30))
    d.rectangle([x - 2, y - 12, x + 2, y - 2], fill=GOLD); d.rectangle([x - 7, y - 9, x + 7, y - 6], fill=GOLD)
def cannon(d, x, y, flash=0):
    d.ellipse([x - 8, y - 10, x + 8, y + 6], fill=K); d.ellipse([x - 6, y - 8, x + 6, y + 4], fill=(110, 70, 40)); R(d, x - 4, y - 16, x + 26, y - 8, (60, 60, 66))
    if flash: d.ellipse([x + 26, y - 22, x + 46, y - 2], fill=(255, 220, 120))
def hole(d, x, y): d.ellipse([x - 26, y - 6, x + 26, y + 8], fill=K); d.ellipse([x - 24, y - 4, x + 24, y + 6], fill=(70, 46, 28))
def palace(img, T):
    d = outdoor(img, T, 0, "day", ground=(186, 160, 120), hills=False)
    R(d, 90, 70, 294, 176, (230, 214, 186))
    for k in range(6): R(d, 104 + k * 32, 90, 116 + k * 32, 176, (246, 236, 214))
    d.polygon([(84, 70), (192, 38), (300, 70)], fill=(200, 80, 60)); return d
def coast(img, T):
    d = sea(img, T, 0, "day", sy=150); d.rectangle([0, 176, W, H], fill=(232, 206, 140)); return d

@sc(0)
def s0(img, t, T):
    d = dark(img, (40, 30, 40)); fr_flag(d, 60, 190, 60, 40); mx_flag(d, 290, 190, 60, 40)
    caption(d, "FRANCE  VS  MEXICO", after(T, .3), y=14, font=F20)
    p = after(T, at(0, 3.2))
    if p: pastry(d, 192, 150, 0, s=int(1 + min(3, p * 2))); tag(d, 192, 190, "OVER PASTRIES?!", "bad", p, font=F16)
@sc(1)
def s1(img, t, T):
    d = parch(img); d.text((W / 2 - d.textlength("THE PASTRY WAR", font=F20) / 2, 40), "THE PASTRY WAR", font=F20, fill=(90, 50, 30))
    for k in range(3): pastry(d, 130 + k * 62, 120, k, s=2)
    tag(d, 192, 170, "REAL NAME!", "done", after(T, at(1, 1.8)), font=F16)
@sc(2)
def s2(img, t, T):
    d = city(img, T, int(t * 10)); caption(d, "TACUBAYA, 1832", after(T, at(2, .4)), y=20, font=F20)
    tag(d, 192, 60, "NEAR MEXICO CITY", "lock", after(T, at(2, 3.0)), font=F16)
@sc(3)
def s3(img, t, T):
    d = bakery(img, T); put(img, chef, "idle", 140, 196, s=3); d = ImageDraw.Draw(img)
    tag(d, 140, 60, "REMONTEL", "plain", after(T, at(3, 1.6)), font=F16); tag(d, 140, 90, "FRENCH PASTRY CHEF", "lock", after(T, at(3, 2.2)))
@sc(4)
def s4(img, t, T):
    d = bakery(img, T, wrecked=T > at(4, 2.0)); k = ease((T - at(4, .3)) / 1.5)
    for n, fn in enumerate((officer1, officer2, officer3)): put(img, fn, "run" if k < 1 else "cheer", int(T * 8), int(-40 + n * 40 + k * 200), 196, s=3)
    put(img, chef, "shock", 330, 196, s=3); d = ImageDraw.Draw(img); tag(d, 192, 26, "CRASH!", "bad", after(T, at(4, 2.0)), font=F16)
@sc(5)
def s5(img, t, T):
    d = bakery(img, T, wrecked=True); put(img, officer1, "laugh", 120, 196, s=3); put(img, officer2, "idle", 170, 196, s=3); put(img, chef, "point", 280, 196, s=3, flip=True)
    d = ImageDraw.Draw(img); paperdoc(d, 330, 120, "BILL", stamp=False); bubble(d, 120, 100, "PAY? NO.", after(T, at(5, 1.6)))
@sc(6)
def s6(img, t, T):
    d = bakery(img, T, wrecked=True); put(img, chef, "point", 100, 196, s=3); d = ImageDraw.Draw(img)
    v = int(60000 * ease((T - at(6, 1.4)) / 1.6)); counter(d, v, "PESOS (HIS CLAIM)", y=40)
@sc(7)
def s7(img, t, T):
    d = bakery(img, T, wrecked=True); put(img, chef, "laugh", 100, 196, s=3); d = ImageDraw.Draw(img)
    caption(d, "SHOP VALUE:", after(T, at(7, .1)), y=30); caption(d, "UNDER 1,000 PESOS", after(T, at(7, .7)), y=56, col=(255, 140, 110), font=F20)
@sc(8)
def s8(img, t, T):
    d = room(img, (60, 70, 120), (120, 90, 60)); desk(d, 250, 198, 110); put(img, chef, "point", 110, 196, s=3); put(img, frminister, "idle", 270, 196, s=3, flip=True)
    d = ImageDraw.Draw(img); fr_flag(d, 330, 150, 30, 20); tag(d, 192, 26, "COMPLAINT SENT TO FRANCE", "lock", after(T, at(8, 1.2)), font=F16)
@sc(9)
def s9(img, t, T):
    d = room(img, (60, 70, 120), (120, 90, 60)); put(img, frminister, "point", 120, 196, s=3); d = ImageDraw.Draw(img)
    paperdoc(d, 270, 120, "IOU"); tag(d, 270, 150, "MEXICO OWES US", "bad", after(T, at(9, 2.4)), font=F16)
@sc(10)
def s10(img, t, T):
    d = dark(img, (30, 34, 60)); caption(d, "FRANCE'S BILL, 1838", after(T, at(10, .2)), y=20)
    v = int(600000 * ease((T - at(10, 2.4)) / 1.6)); counter(d, v, "PESOS", y=80, col=(255, 120, 110))
@sc(11)
def s11(img, t, T):
    d = dark(img, (30, 34, 60)); R(d, 100, 150, 130, 160, GOLD)
    p = ease((T - at(11, .4)) / 1.2); R(d, 250, int(160 - p * 120), 280, 160, (255, 120, 110))
    tag(d, 115, 176, "BAKER: 60K", "plain", after(T, at(11, .2))); tag(d, 265, 176, "FRANCE: 600K", "bad", after(T, at(11, .8)))
    caption(d, "10x!", after(T, at(11, 1.4)), y=60, font=F20)
@sc(12)
def s12(img, t, T):
    d = palace(img, T); put(img, mxpres, "idle", 192, 196, s=3); d = ImageDraw.Draw(img); mx_flag(d, 300, 170, 30, 20)
    bubble(d, 192, 96, "NO.", after(T, at(12, .3)))
@sc(13)
def s13(img, t, T):
    d = coast(img, T); k = ease((T - at(13, .2)) / 2.4)
    for n in range(3): ship(img, d, int(-60 + n * 110 + k * 120), 160, T)
    tag(d, 192, 26, "FRENCH FLEET -> VERACRUZ", "bad", after(T, at(13, .8)), font=F16)
@sc(14)
def s14(img, t, T):
    d = coast(img, T); fort(d, 300, 176, dmg=min(1, max(0, (T - at(14, 1.0)) / 3))); ship(img, d, 90, 160, T, fire=True); d = ImageDraw.Draw(img)
    tag(d, 300, 70, "SAN JUAN DE ULUA", "lock", after(T, at(14, 2.4))); tag(d, 120, 26, "BLOCKADE!", "bad", after(T, at(14, .6)), font=F16)
@sc(15)
def s15(img, t, T):
    d = outdoor(img, T, 0, "day"); R(d, 260, 120, 350, 176, (230, 214, 186)); d.polygon([(254, 120), (305, 96), (356, 120)], fill=(200, 80, 60))
    k = ease((T - at(15, .3)) / 1.8); put(img, santa, "walk" if k < 1 else "cheer", int(T * 8), int(300 - k * 140), 196, s=3); d = ImageDraw.Draw(img)
    tag(d, 160, 40, "GENERAL SANTA ANNA", "lock", after(T, at(15, 2.0)), font=F16); tag(d, 300, 80, "OUT OF RETIREMENT", "plain", after(T, at(15, 3.0)))
@sc(16)
def s16(img, t, T):
    d = outdoor(img, T, 0, "dawn", ground=(186, 160, 120)); f = T > at(16, 1.2) and T < at(16, 1.6); cannon(d, 60, 186, f)
    put(img, santa, "shock" if T > at(16, 1.8) else "idle", 280, 196, s=3); d = ImageDraw.Draw(img)
    if T > at(16, 1.2) and T < at(16, 1.9): kk = (T - at(16, 1.2)) / .7; d.ellipse([110 + kk * 160 - 3, 170, 110 + kk * 160 + 3, 176], fill=K)
    tag(d, 280, 70, "OUCH!", "bad", after(T, at(16, 1.9)), font=F16)
@sc(17)
def s17(img, t, T):
    d = room(img, (220, 220, 210), (140, 130, 120)); R(d, 120, 150, 300, 162, (240, 240, 240)); put(img, santa_nohat, "lie", 210, 152, s=3)
    put(img, P(dict(coat=(250, 250, 250), pants=(250, 250, 250), hair=(80, 60, 40))), "idle", 330, 196, s=3); d = ImageDraw.Draw(img)
    tag(d, 192, 30, "LEG AMPUTATED", "bad", after(T, at(17, .4)), font=F16)
@sc(18)
def s18(img, t, T):
    d = room(img, (120, 90, 70), (110, 70, 40)); desk(d, 192, 198, 120); put(img, frminister, "idle", 120, 196, s=3); put(img, brit, "idle", 192, 196, s=3); put(img, mxpres, "idle", 264, 196, s=3, flip=True)
    d = ImageDraw.Draw(img); caption(d, "PEACE, MARCH 1839", after(T, at(18, .3)), y=14, font=F20); tag(d, 192, 80, "BRITAIN HELPS", "done", after(T, at(18, 2.4)))
@sc(19)
def s19(img, t, T):
    d = dark(img, (30, 40, 30));
    for k in range(6): coins(d, 70 + k * 50, 170, 2 + (k * 2) % 5)
    counter(d, 600000, "PESOS (AGREED)", y=40)
@sc(20)
def s20(img, t, T):
    d = dark(img, (40, 30, 40)); leg(d, 192, 170, s=3); caption(d, "BUT THE LEG...", after(T, at(20, .8)), y=20, font=F20)
@sc(21)
def s21(img, t, T):
    d = outdoor(img, T, 0, "day"); R(d, 260, 110, 360, 176, (230, 214, 186)); d.polygon([(254, 110), (310, 84), (366, 110)], fill=(200, 80, 60))
    hole(d, 150, 186); put(img, santa, "idle", 90, 196, s=3); d = ImageDraw.Draw(img)
    if T < at(21, 1.2): leg(d, 150, 180, s=1)
    tag(d, 150, 60, "BURIED AT HOME", "plain", after(T, at(21, .8)), font=F16)
@sc(22)
def s22(img, t, T):
    d = city(img, T, int(t * 20)); carriage(d, 192 + int(math.sin(T * 6) * 1), 186, (60, 30, 60)); leg(d, 192, 150, s=1)
    caption(d, "1842: THE LEG PARADE", after(T, at(22, .4)), y=14, font=F20)
    for n, fn in enumerate((crowd1, crowd2, crowd3)): put(img, fn, "cheer", int(T * 4), (50, 110, 330)[n], 200, s=2)
@sc(23)
def s23(img, t, T):
    d = outdoor(img, T, 0, "dawn", ground=(150, 140, 120)); R(d, 170, 80, 214, 176, (200, 200, 196)); d.polygon([(166, 80), (192, 60), (218, 80)], fill=(180, 180, 176))
    coffin(d, 192, 190); cannon(d, 60, 186, int(T * 2) % 2 == 0 and T > at(23, 1.8)); put(img, santa, "idle", 300, 196, s=3); d = ImageDraw.Draw(img)
    tag(d, 192, 26, "STATE FUNERAL", "lock", after(T, at(23, .5)), font=F16); tag(d, 300, 70, "SPEECHES + POEMS", "plain", after(T, at(23, 2.4)))
@sc(24)
def s24(img, t, T):
    d = city(img, T, int(t * 30)); k = (T - at(24, 1.5)) * 50
    leg(d, int(380 - k), 200, s=1)
    for n, fn in enumerate((crowd1, crowd2, crowd3, crowd1)): put(img, fn, "run", int(T * 8), int(420 - k + 30 + n * 26), 200, s=2)
    d = ImageDraw.Draw(img); caption(d, "1844: DUG UP AGAIN", after(T, at(24, .3)), y=14, font=F20)
@sc(25)
def s25(img, t, T):
    d = outdoor(img, T, 0, "day", ground=(170, 150, 100)); carriage(d, 280, 186, (60, 30, 60))
    put(img, ilsold, "cheer", 140, 196, s=3); put(img, ilsold2, "idle", 80, 196, s=3); d = ImageDraw.Draw(img)
    if T > at(25, 2.4): leg(d, 140, 104, s=1, cork=True)
    tag(d, 192, 26, "CORK LEG CAPTURED", "bad", after(T, at(25, 2.4)), font=F16); tag(d, 300, 120, "ILLINOIS, 1847", "lock", after(T, at(25, 4.0)))
@sc(26)
def s26(img, t, T):
    d = room(img, (200, 190, 170), (120, 90, 60)); R(d, 150, 60, 234, 150, (190, 220, 236)); leg(d, 192, 140, s=2, cork=True)
    R(d, 140, 150, 244, 176, (110, 80, 50)); d = ImageDraw.Draw(img)
    tag(d, 192, 30, "SPRINGFIELD, ILLINOIS", "lock", after(T, at(26, 1.2)), font=F16); tag(d, 192, 190, "STILL ON DISPLAY", "done", after(T, at(26, 2.0)))
@sc(27)
def s27(img, t, T):
    d = bakery(img, T); put(img, chef, "laugh", 140, 196, s=3); d = ImageDraw.Draw(img)
    caption(d, "ALL OVER", after(T, at(27, .1)), y=30, font=F20); caption(d, "UNPAID PASTRIES", after(T, at(27, .6)), y=56, col=(255, 180, 90), font=F20)
@sc(28)
def s28(img, t, T):
    d = bakery(img, T); d.rectangle([0, 84, W, 150], fill=(30, 30, 50))
    caption(d, "FOLLOW FOR MORE", after(T, at(28, .1)), y=94); caption(d, "HISTORY'S DUMBEST MOMENTS", after(T, at(28, .6)), y=120, col=(255, 230, 150))
E.pops = [at(i, .4) for i in range(len(E.TS))]; E.thuds = [at(4, 2.0), at(12, .3), at(16, 1.2), at(14, 1.0)]
if __name__ == "__main__": run_video(E.scenes, E.DUR, argv=sys.argv)
