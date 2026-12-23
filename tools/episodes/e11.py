import sys; from kit import *
E = Ep("../work/ep11_great_stink"); at = E.at; sc = E.scene
londoner = P(dict(coat=(110, 80, 60), pants=(60, 50, 50), hair=(90, 60, 40), hat="top", hatc=(40, 40, 46)))
lady = P(dict(coat=(150, 70, 110), pants=(60, 50, 50), hair=(120, 70, 40), dress=True, hat="bonnet", hatc=(236, 226, 196)))
faraday = P(dict(coat=(50, 50, 60), pants=(50, 50, 60), hair=(200, 200, 200), beard=None))
mp = P(dict(coat=(30, 30, 40), pants=(40, 40, 50), hair=(120, 120, 120), hat="top", hatc=(26, 26, 30)))
mp2 = P(dict(coat=(70, 40, 40), pants=(40, 40, 50), hair=(60, 40, 30), hat="top", hatc=(26, 26, 30)))
dizzy = P(dict(coat=(20, 20, 30), pants=(30, 30, 40), hair=(30, 24, 20), beard="mustache"))
doctor = P(dict(coat=(40, 40, 46), pants=(40, 40, 46), hair=(150, 150, 150), hat="top", hatc=(26, 26, 30), item="cane"))
baz = P(dict(coat=(60, 70, 90), pants=(50, 50, 60), hair=(60, 40, 30), hat="top", hatc=(30, 30, 34), beard="full", item="paper"))
worker = P(dict(coat=(150, 110, 70), pants=(80, 70, 60), hair=(80, 60, 40), hat="cap", hatc=(90, 80, 70)))
MUD, MUD_L, GREEN, GOLD, CREAM = (110, 92, 50), (140, 120, 70), (140, 200, 80), (240, 200, 70), (240, 236, 214)
STINK = (150, 190, 70)

def thames(img, T, sy=150, col=MUD, mood="day"):
    backdrop(img, mood, 0, T); d = ImageDraw.Draw(img); d.rectangle([0, sy, W, H], fill=col)
    for yy in range(sy + 4, H, 6):
        for xx in range(0, W, 16):
            x = (xx + yy * 3 + int(T * 5)) % (W + 16) - 8; d.line([x, yy, x + 4, yy], fill=lt(col, 22))
    d.rectangle([0, sy - 4, W, sy], fill=(150, 146, 140)); d.line([0, sy, W, sy], fill=K)
    return d
def stink(d, x, y, T, n=3, h=40, col=STINK):
    for k in range(n):
        p = (T * .6 + k / n) % 1; yy = y - p * h; xx = x + (k - n / 2) * 8
        for j in range(5): d.point((int(xx + math.sin(yy / 5 + j + T * 3) * 3), int(yy - j * 3)), fill=col)
def parliament(d, x, y, w=220):  # Palace of Westminster with clock tower at right, base at y
    c, c2 = (210, 186, 130), (176, 150, 100)
    R(d, x - w // 2, y - 50, x + w // 2 - 30, y, c)
    for k in range(x - w // 2 + 6, x + w // 2 - 34, 12): R(d, k, y - 58, k + 5, y - 50, c); d.rectangle([k + 1, y - 40, k + 4, y - 30], fill=c2)
    R(d, x - 30, y - 80, x - 14, y - 50, c); d.polygon([(x - 31, y - 80), (x - 22, y - 92), (x - 13, y - 80)], fill=(70, 80, 100))
    tx = x + w // 2 - 22; R(d, tx - 10, y - 120, tx + 10, y, c); d.ellipse([tx - 7, y - 110, tx + 7, y - 96], fill=CREAM)
    d.line([tx, y - 103, tx, y - 108], fill=K); d.line([tx, y - 103, tx + 4, y - 103], fill=K)
    d.polygon([(tx - 11, y - 120), (tx, y - 140), (tx + 11, y - 120)], fill=(70, 80, 100)); d.line([tx, y - 140, tx, y - 146], fill=GOLD)
def toilet(d, x, y):
    R(d, x - 10, y - 30, x + 10, y - 16, (236, 236, 240)); R(d, x - 12, y - 16, x + 12, y - 10, (220, 220, 226)); R(d, x - 6, y - 10, x + 6, y, (220, 220, 226))
def pipe(d, x0, y0, x1, y1):
    d.line([x0, y0, x1, y1], fill=K, width=8); d.line([x0, y0, x1, y1], fill=(120, 120, 130), width=6)
def card(d, x, y, a=255):
    R(d, x - 4, y - 3, x + 4, y + 3, (250, 250, 250))
def thermo(d, x, y, lvl):
    R(d, x - 5, y - 80, x + 5, y, (240, 240, 240)); d.ellipse([x - 9, y - 6, x + 9, y + 10], fill=K); d.ellipse([x - 8, y - 5, x + 8, y + 9], fill=(220, 40, 40))
    d.rectangle([x - 2, y - int(70 * lvl), x + 2, y], fill=(220, 40, 40))
def curtain(d, x, y, w, h, col):
    R(d, x, y, x + w, y + h, col)
    for k in range(x + 4, x + w, 6): d.line([k, y + 1, k, y + h - 1], fill=dk(col, .8))
def bucket(d, x, y):
    R(d, x - 8, y - 12, x + 8, y, (150, 150, 160)); d.rectangle([x - 6, y - 12, x + 6, y - 9], fill=(240, 240, 230))
def hanky(d, x, y): R(d, x - 4, y - 4, x + 4, y + 2, (250, 250, 250))
def bricks(img, col=(150, 80, 60)):
    d = ImageDraw.Draw(img); d.rectangle([0, 0, W, H], fill=dk(col, .7))
    for row, yy in enumerate(range(0, H, 8)):
        for xx in range(-(row % 2) * 8, W, 16): d.rectangle([xx + 1, yy + 1, xx + 14, yy + 6], fill=col)
    return d
def tunnel(d, cx, cy, r, T, flow=True):
    d.ellipse([cx - r - 8, cy - r - 8, cx + r + 8, cy + r + 8], fill=(120, 60, 44)); d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(30, 24, 26))
    for k in range(5): d.ellipse([cx - r + k * r // 5, cy - r + k * r // 5, cx + r - k * r // 5, cy + r - k * r // 5], outline=(70, 40, 34))
    if flow:
        d.chord([cx - r, cy - r, cx + r, cy + r], 20, 160, fill=MUD)
        for k in range(6): xx = cx - r // 2 + ((k * 20 + int(T * 30)) % r); d.line([xx, cy + r * .7, xx + 6, cy + r * .7], fill=MUD_L)
def cholera_germ(d, x, y, T):
    d.ellipse([x - 10, y - 6, x + 10, y + 6], fill=(120, 200, 80)); d.ellipse([x - 9, y - 5, x + 9, y + 5], fill=(150, 220, 100))
    d.line([x + 10, y, x + 18, y + int(math.sin(T * 8) * 4)], fill=(120, 200, 80), width=2)
    d.point((x - 4, y - 1), fill=K); d.point((x + 2, y - 1), fill=K)

@sc(0)
def s0(img, t, T):
    d = thames(img, T, 160); parliament(d, 192, 160); d = ImageDraw.Draw(img)
    caption(d, "LONDON, 1858", after(T, .3), y=14, font=F20)
@sc(1)
def s1(img, t, T):
    d = thames(img, T, 160); parliament(d, 192, 160)
    for x in (60, 140, 230, 320): stink(d, x, 160, T + x, 3, 70)
    d = ImageDraw.Draw(img); caption(d, "IT SMELLED.", after(T, at(1, .1)), y=14, font=F20); caption(d, "REALLY BAD.", after(T, at(1, .9)), y=40, col=STINK, font=F20)
@sc(2)
def s2(img, t, T):
    d = room(img, (130, 120, 100), (110, 80, 50)); toilet(d, 90, 186); pipe(d, 90, 186, 250, 186); pipe(d, 250, 186, 330, 216)
    d.rectangle([300, 196, W, H], fill=MUD); k = (T * 2) % 1
    for j in range(3): d.ellipse([110 + ((k + j / 3) % 1) * 140 - 3, 182, 110 + ((k + j / 3) % 1) * 140 + 3, 188], fill=(110, 80, 40))
    d = ImageDraw.Draw(img); tag(d, 90, 120, "FLUSH", "plain", after(T, at(2, .3)), font=F16); tag(d, 300, 150, "RIVER THAMES", "bad", after(T, at(2, 2.0)), font=F16)
@sc(3)
def s3(img, t, T):
    d = thames(img, T, 170); d.rectangle([0, 150, 160, 170], fill=(150, 140, 120))
    put(img, londoner, "carry", 80, 170, s=3); d = ImageDraw.Draw(img); bucket(d, 80, 148)
    tag(d, 270, 60, "DRINKING WATER", "plain", after(T, at(3, .3)), font=F16); tag(d, 270, 96, "SAME RIVER", "bad", after(T, at(3, 1.4)), font=F16)
@sc(4)
def s4(img, t, T):
    d = thames(img, T, 160); R(d, 60, 120, 170, 160, (120, 90, 60)); d.rectangle([60, 160, 170, 216], fill=(90, 66, 44))
    put(img, faraday, "idle", 120, 120, s=3); d = ImageDraw.Draw(img)
    caption(d, "1855", after(T, at(4, .1)), y=14, font=F20); tag(d, 270, 70, "MICHAEL FARADAY", "lock", after(T, at(4, 1.3)), font=F16)
@sc(5)
def s5(img, t, T):
    d = thames(img, T, 150); R(d, 40, 110, 150, 150, (120, 90, 60)); d.rectangle([40, 150, 150, 216], fill=(90, 66, 44))
    put(img, faraday, "point", 100, 110, s=3); d = ImageDraw.Draw(img)
    for k in range(4):
        p = max(0, min(1, (T - at(5, .4) - k * .4) * 1.2)); x = 170 + k * 34 + p * 10; y = 90 + p * 60
        if p > 0: card(d, x, y)
    tag(d, 280, 40, "WHITE CARDS", "plain", after(T, at(5, .6)), font=F16)
@sc(6)
def s6(img, t, T):
    d = dark(img, (60, 50, 30)); d.rectangle([0, 60, W, H], fill=MUD)
    k = ease((T - at(6, .2)) / 2.2); y = 70 + k * 30
    if k < .95:
        c = mixc((250, 250, 250), MUD, k); R(d, 180, int(y), 204, int(y) + 16, c, o=k < .5)
    d.line([300, 60, 300, 80], fill=(255, 255, 255)); d.text((306, 64), "1 INCH", font=F8, fill=(255, 255, 255))
    caption(d, "GONE.", after(T, at(6, 1.8)), y=14, col=(255, 120, 110), font=F20)
@sc(7)
def s7(img, t, T):
    d = thames(img, T, 160, mood="dawn"); parliament(d, 192, 160)
    d.ellipse([40, 20, 80, 60], fill=(255, 210, 60)); d = ImageDraw.Draw(img); caption(d, "SUMMER 1858", after(T, at(7, .1)), y=180, font=F20)
@sc(8)
def s8(img, t, T):
    d = outdoor(img, T, 0, "day", ground=SAND_C); d.ellipse([290, 20, 350, 80], fill=(255, 210, 60))
    lvl = .3 + .6 * ease((T - at(8, .2)) / 2.5); thermo(d, 80, 160, lvl)
    put(img, londoner, "idle", 190, 198, s=3); put(img, lady, "idle", 250, 198, s=3); d = ImageDraw.Draw(img)
    for x in (182, 198, 244): d.ellipse([x, 130 + int(T * 20) % 20, x + 3, 135 + int(T * 20) % 20], fill=(120, 180, 240))
    tag(d, 80, 60, "30°C", "bad", after(T, at(8, 1.0)), font=F16); tag(d, 230, 50, "FOR WEEKS", "plain", after(T, at(8, 2.6)), font=F16)
@sc(9)
def s9(img, t, T):
    d = thames(img, T, 110, col=(100, 96, 40))
    for k in range(14):
        rr = random.Random(k); x = rr.uniform(10, W - 10); y = rr.uniform(120, 210); p = (T * 1.5 + rr.random()) % 1
        d.ellipse([x - 2 - p * 3, y - 2 - p * 3, x + 2 + p * 3, y + 2 + p * 3], outline=(160, 150, 70))
    for x in range(30, W, 60): stink(d, x, 110, T + x, 3, 60)
    caption(d, "THE RIVER COOKED", after(T, at(9, .2)), y=20, col=STINK, font=F20)
@sc(10)
def s10(img, t, T):
    d = thames(img, T, 160, col=(100, 96, 40)); parliament(d, 192, 160)
    for x in range(20, W, 40): stink(d, x, 170, T + x, 4, 110)
    d = ImageDraw.Draw(img); d.rectangle([0, 30, W, 78], fill=(30, 30, 40))
    caption(d, "THE GREAT STINK", after(T, at(10, .5)), y=42, col=STINK, font=F20)
@sc(11)
def s11(img, t, T):
    d = thames(img, T, 170); parliament(d, 192, 170, 260); d = ImageDraw.Draw(img)
    tag(d, 150, 60, "HOUSES OF PARLIAMENT", "lock", after(T, at(11, 1.2)), font=F16); tag(d, 192, 190, "RIGHT ON THE RIVER", "bad", after(T, at(11, 2.8)))
    stink(d, 100, 200, T, 4, 60); stink(d, 280, 200, T + 3, 4, 60)
@sc(12)
def s12(img, t, T):
    d = room(img, (60, 90, 60), (110, 70, 40)); window(d, 40, 40, 80, 70); window(d, 264, 40, 80, 70)
    for k, x in enumerate((130, 192, 254)): put(img, [mp, mp2, mp][k], "shock" if T > at(12, 1.2) else "idle", x, 198, s=3)
    d = ImageDraw.Draw(img); stink(d, 80, 110, T, 3, 50); stink(d, 304, 110, T + 2, 3, 50)
    tag(d, 192, 26, "FRONT ROW SEATS", "plain", after(T, at(12, 1.6)), font=F16)
@sc(13)
def s13(img, t, T):
    d = dark(img, (40, 44, 70)); put(img, mp, "point", 192, 198, s=4); d = ImageDraw.Draw(img)
    bubble(d, 192, 48, "I HAVE AN IDEA!", after(T, at(13, .1)))
@sc(14)
def s14(img, t, T):
    d = room(img, (60, 90, 60), (110, 70, 40)); curtain(d, 30, 20, 100, 130, (170, 40, 50)); curtain(d, 254, 20, 100, 130, (170, 40, 50))
    put(img, mp2, "carry", 192, 198, s=3); d = ImageDraw.Draw(img); bucket(d, 192, 152)
    for k in range(4): p = (T * 2 + k / 4) % 1; d.point((int(80 + k * 6), int(150 + p * 30)), fill=(240, 240, 200)); d.point((int(300 + k * 6), int(150 + p * 30)), fill=(240, 240, 200))
    tag(d, 192, 100, "CHLORIDE OF LIME", "plain", after(T, at(14, 1.8)), font=F16)
@sc(15)
def s15(img, t, T):
    d = room(img, (60, 90, 60), (110, 70, 40)); curtain(d, 30, 20, 100, 130, (170, 40, 50)); curtain(d, 254, 20, 100, 130, (170, 40, 50))
    put(img, mp2, "shock", 192, 198, s=3); d = ImageDraw.Draw(img)
    for x in range(40, W, 50): stink(d, x, 160, T + x, 3, 120)
    caption(d, "IT DID NOT WORK.", after(T, at(15, .1)), y=20, col=(255, 120, 110), font=F20)
@sc(16)
def s16(img, t, T):
    d = room(img, (60, 90, 60), (110, 70, 40)); desk(d, 120, 198, 120); stink(d, 120, 170, T, 4, 60)
    k = ease((T - at(16, 2.2)) / 3.5); x = int(200 + k * 200)
    put(img, dizzy, "run", int(T * 8), x, 198, s=3); d = ImageDraw.Draw(img); hanky(d, x + 4, 128)
    tag(d, 192, 26, "BENJAMIN DISRAELI", "lock", after(T, at(16, .3)), font=F16)
@sc(17)
def s17(img, t, T):
    d = dark(img, (40, 44, 70)); put(img, dizzy, "point", 50, 198, s=3); d = ImageDraw.Draw(img)
    lines = [("\"A STYGIAN POOL,", .2), ("REEKING WITH INEFFABLE", 1.6), ("AND INTOLERABLE", 3.0), ("HORRORS.\"", 3.8)]
    for k, (txt, dt) in enumerate(lines): tag(d, 222, 40 + k * 32, txt, "plain", after(T, at(17, dt)), font=F16)
    tag(d, 222, 180, "JULY 1858", "lock", after(T, at(17, 4.6)))
@sc(18)
def s18(img, t, T):
    d = room(img, (150, 130, 100), (110, 80, 50)); put(img, doctor, "point", 110, 198, s=3); d = ImageDraw.Draw(img)
    stink(d, 200, 160, T, 3, 50); cholera_germ(d, 280, 110, T)
    tag(d, 192, 26, "BAD SMELL = DISEASE?", "plain", after(T, at(18, .4)), font=F16); tag(d, 280, 140, "CHOLERA", "bad", after(T, at(18, 3.0)), font=F16)
@sc(19)
def s19(img, t, T):
    d = thames(img, T, 160, col=(100, 96, 40)); parliament(d, 192, 160); d = ImageDraw.Draw(img)
    for x in range(20, W, 40): stink(d, x, 170, T + x, 4, 90)
    put(img, mp, "shock", 120, 210, s=3); put(img, mp2, "shock", 260, 210, s=3, flip=True); d = ImageDraw.Draw(img)
    caption(d, "PARLIAMENT: TERRIFIED", after(T, at(19, .6)), y=14, col=(255, 120, 110), font=F20)
@sc(20)
def s20(img, t, T):
    d = city(img, T, t * 140)
    for k, f in enumerate((mp, mp2, dizzy)): put(img, f, "run", int(T * 10) + k, 120 + k * 60, 198, s=3)
    d = ImageDraw.Draw(img); caption(d, "VERY, VERY FAST", after(T, at(20, .8)), y=14, font=F20)
@sc(21)
def s21(img, t, T):
    d = dark(img, (40, 44, 70)); paperdoc(d, 110, 170, "SEWER BILL"); d = ImageDraw.Draw(img)
    n = int(1 + min(1, max(0, (T - at(21, .4)) / 2)) * 17); caption(d, f"{n} DAYS", 1, y=70, font=F20)
    tag(d, 270, 120, "15 JULY -> 2 AUG", "plain", after(T, at(21, .4)), font=F16); tag(d, 110, 186, "LAW!", "done", after(T, at(21, 2.6)), font=F16)
@sc(22)
def s22(img, t, T):
    d = bricks(img); put(img, baz, "idle", 192, 198, s=4); d = ImageDraw.Draw(img)
    tag(d, 192, 36, "JOSEPH BAZALGETTE", "lock", after(T, at(22, .3)), font=F16); tag(d, 192, 66, "ENGINEER", "plain", after(T, at(22, 1.2)))
@sc(23)
def s23(img, t, T):
    d = dark(img, (30, 26, 32)); tunnel(d, 192, 110, 80, T, flow=False)
    put(img, worker, "carry", int(T * 4), 150, 180, s=2); put(img, worker, "idle", 232, 180, s=2, flip=True); d = ImageDraw.Draw(img)
    tag(d, 100, 26, "~82 MILES", "plain", after(T, at(23, .6)), font=F16); tag(d, 280, 26, "~1,100 MILES", "plain", after(T, at(23, 3.0)), font=F16)
    tag(d, 100, 52, "BIG SEWERS", "lock", after(T, at(23, .9))); tag(d, 280, 52, "STREET SEWERS", "lock", after(T, at(23, 3.3)))
@sc(24)
def s24(img, t, T):
    d = dark(img, (30, 26, 32)); tunnel(d, 192, 108, 90, T); d = ImageDraw.Draw(img)
    tag(d, 192, 200, "-> FAR DOWNSTREAM", "done", after(T, at(24, 1.0)), font=F16)
@sc(25)
def s25(img, t, T):
    d = outdoor(img, T, 0, "day"); k = ease((T - at(25, .2)) / 1.5)
    if k < 1: cholera_germ(d, 280, 80 + int(k * 140), T)
    put(img, londoner, "cheer", 120, 198, s=3); d = ImageDraw.Draw(img); bucket(d, 170, 198)
    tag(d, 280, 40, "REAL CAUSE: DIRTY WATER", "bad", after(T, at(25, 2.2)))
@sc(26)
def s26(img, t, T):
    d = thames(img, T, 160, col=(70, 110, 160)); parliament(d, 192, 160)
    put(img, mp, "cheer" if int(T * 3) % 2 else "idle", 110, 210, s=3); d = ImageDraw.Draw(img); hanky(d, 116, 180)
    caption(d, "CLEAN WATER...", after(T, at(26, .2)), y=14); caption(d, "BECAUSE OF A SMELL.", after(T, at(26, 2.0)), y=36, col=STINK)
@sc(27)
def s27(img, t, T):
    d = city(img, T); d.rectangle([0, 50, W, 116], fill=(30, 30, 50))
    caption(d, "FOLLOW FOR MORE", after(T, at(27, .1)), y=60); caption(d, "HISTORY'S DUMBEST MOMENTS", after(T, at(27, .6)), y=86, col=(255, 230, 150))
E.pops = [at(i, .4) for i in range(len(E.TS))]; E.thuds = [at(6, 1.8), at(15, .1)]
if __name__ == "__main__": run_video(E.scenes, E.DUR, argv=sys.argv)
