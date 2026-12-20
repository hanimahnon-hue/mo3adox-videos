import sys; from kit import *
E = Ep("../work/ep08_toilet_paper"); at = E.at; sc = E.scene
host = P(dict(coat=(40, 50, 90), pants=(40, 50, 90), hair=(60, 50, 40)))
cong = P(dict(coat=(70, 70, 80), pants=(50, 50, 60), hair=(90, 70, 50), item="paper"))
shop = [P(dict(coat=c, pants=p, hair=h, dress=dr, hat=ht, hatc=hc)) for c, p, h, dr, ht, hc in [
    ((200, 90, 60), (60, 60, 90), (120, 70, 40), True, None, None), ((60, 130, 90), (80, 70, 60), (40, 30, 30), False, "cap", (200, 60, 50)),
    ((220, 180, 70), (70, 60, 90), (200, 160, 90), True, None, None), ((120, 80, 150), (50, 50, 60), (90, 60, 40), False, None, None),
    ((80, 120, 200), (60, 60, 70), (30, 30, 30), False, "bowler", (60, 50, 40))]]
clerk = P(dict(coat=(230, 230, 230), pants=(60, 60, 70), hair=(70, 50, 30), hat="cap", hatc=(200, 40, 40)))
TPW = (250, 250, 244)

def roll(d, x, y, s=1):  # toilet paper roll (cylinder), feet at (x, y)
    w, h, e = 5 * s, 8 * s, 2 * s
    d.rectangle([x - w - 1, y - h, x + w + 1, y + 1], fill=K); d.ellipse([x - w - 1, y - e - 1, x + w + 1, y + e], fill=K)
    d.rectangle([x - w, y - h, x + w, y], fill=TPW); d.ellipse([x - w, y - e, x + w, y + e - 1], fill=TPW)
    d.line([x + w - max(1, s), y - h, x + w - max(1, s), y], fill=(214, 214, 206))
    d.ellipse([x - w - 1, y - h - e - 1, x + w + 1, y - h + e + 1], fill=K); d.ellipse([x - w, y - h - e, x + w, y - h + e], fill=(240, 240, 232))
    d.ellipse([x - max(1, s * 2), y - h - max(1, s), x + max(1, s * 2), y - h + max(1, s)], fill=(170, 130, 90))
def doc(img, x, y, title="PRESS", s=2):
    put_prop(img, lambda dd: paperdoc(dd, 28, 36, title), 56, 38, x, y, s=s, ax=28, ay=36)
def bigroll(img, x, y, s=5, glow=False):
    if glow: d = ImageDraw.Draw(img); d.ellipse([x - 14 * s, y - 20 * s, x + 14 * s, y + 4 * s], fill=(255, 236, 140))
    put_prop(img, lambda dd: roll(dd, 10, 16), 20, 18, x, y, s=s, ax=10, ay=16)
def shelves(img, fill=1.0, wall=(214, 226, 200)):
    d = ImageDraw.Draw(img); d.rectangle([0, 0, W, H], fill=wall)
    d.rectangle([0, 0, W, 18], fill=(60, 120, 170)); d.text((W / 2 - d.textlength("SUPERMARKET", font=F8) / 2, 5), "SUPERMARKET", font=F8, fill=(255, 255, 255))
    d.rectangle([0, 176, W, H], fill=(190, 186, 176))
    for x in range(0, W, 24): d.line([x, 176, x, H], fill=(170, 166, 156))
    for sy in (70, 110, 150):
        d.rectangle([20, sy, W - 20, sy + 4], fill=K); d.rectangle([20, sy, W - 20, sy + 3], fill=(150, 150, 160))
        n = int(28 * fill)
        for k in range(n): roll(d, 30 + k * 12, sy - 1)
    d.rectangle([16, 30, 20, 176], fill=(120, 120, 130)); d.rectangle([W - 20, 30, W - 16, 176], fill=(120, 120, 130))
    return d
def cart(d, x, y, n=0):
    d.line([x - 22, y - 26, x - 16, y - 26], fill=K, width=2); d.polygon([(x - 18, y - 24), (x + 20, y - 24), (x + 16, y - 8), (x - 14, y - 8)], fill=K)
    d.polygon([(x - 17, y - 23), (x + 19, y - 23), (x + 15, y - 9), (x - 13, y - 9)], fill=(190, 190, 200))
    for k in range(n): roll(d, x - 10 + (k % 4) * 8, y - 14 - (k // 4) * 9)
    d.line([x - 12, y - 8, x + 14, y - 8], fill=K); d.ellipse([x - 12, y - 4, x - 6, y + 2], fill=K); d.ellipse([x + 8, y - 4, x + 14, y + 2], fill=K)
def tv(d, x, y, w=120, h=84, inner=None):
    R(d, x - w // 2, y - h, x + w // 2, y, (110, 74, 44)); R(d, x - w // 2 + 8, y - h + 8, x + w // 2 - 26, y - 8, (40, 60, 60))
    for k in range(2): d.ellipse([x + w // 2 - 20, y - h + 14 + k * 20, x + w // 2 - 10, y - h + 24 + k * 20], fill=(200, 180, 120))
    d.line([x - 10, y - h, x - 26, y - h - 22], fill=K); d.line([x + 10, y - h, x + 26, y - h - 22], fill=K)
    return (x - w // 2 + 8, y - h + 8, x + w // 2 - 26, y - 8)
def stage(img):
    d = ImageDraw.Draw(img); d.rectangle([0, 0, W, H], fill=(30, 40, 90))
    for x in range(0, W, 32): d.rectangle([x, 0, x + 14, 150], fill=(40, 54, 120))
    for k in range(9): d.ellipse([k * 46 - 10, 10, k * 46 + 30, 50], fill=(60, 80, 160))
    d.rectangle([0, 150, W, H], fill=(120, 80, 50)); d.rectangle([0, 150, W, 153], fill=K)
    return d
def pump(d, x, y):
    R(d, x - 12, y - 46, x + 12, y, (220, 60, 50)); R(d, x - 8, y - 40, x + 8, y - 28, (240, 240, 220)); d.text((x - 6, y - 40), "GAS", font=F8, fill=(40, 40, 40))
    d.line([x + 12, y - 30, x + 20, y - 20, x + 20, y - 8], fill=K, width=2)
def car(d, x, y, col):
    R(d, x - 22, y - 12, x + 22, y - 3, col); R(d, x - 12, y - 20, x + 10, y - 12, col); d.rectangle([x - 9, y - 18, x + 7, y - 13], fill=(170, 210, 240))
    for wx in (-13, 13): d.ellipse([x + wx - 5, y - 7, x + wx + 5, y + 3], fill=K)
def capitol(d, x, y):
    R(d, x - 70, y - 30, x + 70, y, (236, 234, 226)); R(d, x - 26, y - 50, x + 26, y - 30, (236, 234, 226))
    d.pieslice([x - 24, y - 80, x + 24, y - 34], 180, 360, fill=(236, 234, 226), outline=K); d.rectangle([x - 2, y - 92, x + 2, y - 80], fill=(236, 234, 226))
    for cx in range(x - 60, x + 64, 12): d.line([cx, y - 26, cx, y - 2], fill=(190, 186, 176), width=2)
def tree2(d, x, y):
    d.rectangle([x - 2, y - 10, x + 2, y], fill=(100, 70, 40)); d.polygon([(x, y - 44), (x - 14, y - 10), (x + 14, y - 10)], fill=K); d.polygon([(x, y - 42), (x - 12, y - 11), (x + 12, y - 11)], fill=(50, 120, 70))

@sc(0)
def s0(img, t, T):
    d = shelves(img, 1.0); d = ImageDraw.Draw(img)
    caption(d, "DECEMBER 1973", after(T, .2), y=24, font=F20); tag(d, 192, 196, "USA: OUT OF TOILET PAPER?", "bad", after(T, 2.4))
@sc(1)
def s1(img, t, T):
    d = dark(img, (40, 44, 70)); bigroll(img, 192, 170, 6); d = ImageDraw.Draw(img)
    caption(d, "...NOPE.", after(T, at(1, .4)), y=20, font=F20, col=(140, 230, 140))
@sc(2)
def s2(img, t, T):
    d = dark(img, (40, 44, 70))
    for k, txt in enumerate(["NO FACTORY FIRE", "NO STRIKE", "NO TOILET PAPER WAR"]):
        tag(d, 192, 60 + k * 44, txt, "plain", after(T, at(2, .2 + k * 1.1)), font=F16)
        tw = d.textlength(txt, font=F16) / 2 + 10
        if T > at(2, .7 + k * 1.1): d.line([192 - tw, 61 + k * 44, 192 + tw, 61 + k * 44], fill=(220, 50, 50), width=3)
@sc(3)
def s3(img, t, T):
    d = dark(img, (40, 44, 70)); doc(img, 110, 170, "PRESS"); d = ImageDraw.Draw(img)
    caption(d, "+", 1, y=110, font=F20); scr = tv(d, 280, 170, 110, 80)
    if T > at(3, 1.0): d.rectangle(scr, fill=(150, 200, 210)); d.text((scr[0] + 8, scr[1] + 26), "HA HA!", font=F16, fill=(30, 30, 60))
@sc(4)
def s4(img, t, T):
    d = city(img, T, t * 6); put(img, shop[3], "shock", 150, 196, s=2); put(img, shop[0], "shock", 230, 196, s=2, flip=True)
    d = ImageDraw.Draw(img); tag(d, 192, 40, "1973: NERVOUS AMERICA", "bad", after(T, at(4, .6)))
@sc(5)
def s5(img, t, T):
    d = outdoor(img, T, 0, "day", (120, 116, 112), hills=False); pump(d, 340, 190)
    for k in range(5): car(d, 290 - k * 56 + (t * 2 if k == 0 else 0) % 1, 192, [(200, 60, 60), (60, 120, 200), (220, 190, 70), (90, 160, 90), (150, 90, 160)][k])
    d = ImageDraw.Draw(img); tag(d, 120, 40, "OIL EMBARGO", "bad", after(T, at(5, .4))); tag(d, 120, 62, "LONG GAS LINES", "plain", after(T, at(5, 1.8)))
    tag(d, 270, 62, "HIGH PRICES", "plain", after(T, at(5, 2.8)))
@sc(6)
def s6(img, t, T):
    d = outdoor(img, T, t * 8, "day", (90, 160, 70))
    for k in range(8): tree2(d, (k * 52 - t * 8) % (W + 40) - 20, 180)
    put(img, cong, "idle", 192, 200, s=3); d = ImageDraw.Draw(img)
    tag(d, 192, 30, "WISCONSIN", "done", after(T, at(6, .3))); tag(d, 192, 52, "REP. HAROLD FROEHLICH", "plain", after(T, at(6, 1.6)))
@sc(7)
def s7(img, t, T):
    d = outdoor(img, T, 0, "day", (90, 160, 70)); capitol(d, 270, 180)
    for k in range(3): tree2(d, 30 + k * 34, 182)
    d = ImageDraw.Draw(img); tag(d, 80, 40, "LOW ON PULP", "bad", after(T, at(7, 1.2)))
    tag(d, 270, 40, "GOV'T CAN'T BUY ENOUGH", "bad", after(T, at(7, 3.6))); bigroll(img, 340, 200, 2)
@sc(8)
def s8(img, t, T):
    d = room(img, (110, 120, 140), (90, 60, 40)); desk(d, 192, 196, 160); put(img, cong, "point", 140, 196, s=2)
    doc(img, 240, 178, "PRESS", 1); d = ImageDraw.Draw(img); tag(d, 192, 30, "NEW PRESS RELEASE!", "done", after(T, at(8, .4)))
@sc(9)
def s9(img, t, T):
    d = parch(img); d.text((W / 2 - d.textlength("PRESS RELEASE", font=F16) / 2, 30), "PRESS RELEASE", font=F16, fill=(60, 40, 30))
    for k, ln in enumerate(["THE U.S. MAY FACE", "A SERIOUS SHORTAGE", "OF TOILET PAPER"]):
        if T > at(9, .4 + k * 1.2): d.text((W / 2 - d.textlength(ln, font=F16) / 2, 70 + k * 26), ln, font=F16, fill=(30, 30, 40))
    tag(d, 192, 186, "WITHIN A FEW MONTHS", "bad", after(T, at(9, 3.6)))
@sc(10)
def s10(img, t, T):
    d = parch(img); d.text((W / 2 - d.textlength("\"A TOILET PAPER SHORTAGE", font=F16) / 2, 70), "\"A TOILET PAPER SHORTAGE", font=F16, fill=(30, 30, 40))
    d.text((W / 2 - d.textlength("IS NO LAUGHING MATTER.\"", font=F16) / 2, 98), "IS NO LAUGHING MATTER.\"", font=F16, fill=(30, 30, 40))
    tag(d, 192, 160, "SPOILER: IT BECAME ONE", "plain", after(T, at(10, 2.6)))
@sc(11)
def s11(img, t, T):
    d = city(img, T, t * 10); put(img, shop[1], "walk", int(T * 6), 120, 196, s=2); put(img, shop[2], "walk", int(T * 6) + 1, 260, 196, s=2, flip=True)
    doc(img, 192, 196, "PRESS", 1); d = ImageDraw.Draw(img); bubble(d, 192, 140, "...", after(T, at(11, .3)))
@sc(12)
def s12(img, t, T):
    d = stage(img); put(img, host, "idle", 192, 196, s=3); d = ImageDraw.Draw(img)
    d.line([212, 150, 212, 196], fill=K, width=2); d.rectangle([209, 144, 215, 152], fill=(60, 60, 60))
    caption(d, "JOHNNY CARSON", after(T, at(12, .4)), y=20, font=F20)
@sc(13)
def s13(img, t, T):
    d = stage(img); put(img, host, "point" if int(T * 3) % 2 else "idle", 192, 196, s=3); d = ImageDraw.Draw(img)
    tag(d, 192, 30, "DEC 19, 1973", "plain", after(T, at(13, .3))); tag(d, 192, 52, "THE TONIGHT SHOW", "night", after(T, at(13, 1.6)))
@sc(14)
def s14(img, t, T):
    d = stage(img); put(img, host, "point", 150, 196, s=3); d = ImageDraw.Draw(img)
    bubble(d, 240, 90, "WE'RE OUT OF TOILET PAPER!", after(T, at(14, .4))); bigroll(img, 300, 196, 3)
@sc(15)
def s15(img, t, T):
    d = dark(img, (30, 30, 50))
    for r in range(3):
        for k in range(9): put(img, shop[(k + r) % 5], "laugh" if (int(T * 5) + k) % 2 else "cheer", 20 + k * 44 + r * 10, 110 + r * 46, s=1)
    d = ImageDraw.Draw(img); caption(d, "HA HA HA!", after(T, at(15, .1)), y=12, font=F20)
@sc(16)
def s16(img, t, T):
    d = dark(img, (30, 30, 50)); n = int(min(20_000_000, max(0, (T - at(16, .2)) * 12_000_000)))
    counter(d, n, "PEOPLE WATCHING", y=30); d = ImageDraw.Draw(img)
    for k in range(5): scr = tv(d, 50 + k * 72, 200, 60, 46); d.rectangle(scr, fill=(150, 200, 210))
@sc(17)
def s17(img, t, T):
    d = city(img, T, t * 4, "dawn")
    for k in range(5): put(img, shop[k], "walk", int(T * 8) + k, (k * 70 + t * 40) % (W + 40) - 20, 196, s=2)
    d = ImageDraw.Draw(img); tag(d, 192, 30, "NEXT MORNING...", "plain", after(T, at(17, .2)))
@sc(18)
def s18(img, t, T):
    k = ease((T - at(18, .6)) / 1.6); d = shelves(img, 1 - k)
    put(img, shop[1], "carry", 110, 200, s=2); put(img, shop[0], "run", int(T * 8), 260, 200, s=2, flip=True)
    d = ImageDraw.Draw(img); cart(d, 160, 204, 8); cart(d, 310, 204, 8)
    tag(d, 192, 196 - 160, "SHELVES: WIPED CLEAN", "bad", after(T, at(18, 1.4)))
@sc(19)
def s19(img, t, T):
    d = city(img, T, 0); d = ImageDraw.Draw(img); tag(d, 192, 30, "SEATTLE STORE", "plain", after(T, at(19, .2)))
    for k in range(21):
        if T > at(19, 1.0 + k * .03): R(d, 20 + (k % 11) * 22, 110 + (k // 11) * 22, 38 + (k % 11) * 22, 126 + (k // 11) * 22, (200, 170, 120))
    caption(d, "ORDERED 21 CASES", after(T, at(19, .8)), y=150)
    if T > at(19, 2.6):
        caption(d, "GOT 3", after(T, at(19, 2.6)), y=176, col=(255, 90, 80))
@sc(20)
def s20(img, t, T):
    d = shelves(img, .15); put(img, clerk, "idle", 100, 200, s=2); d = ImageDraw.Draw(img)
    R(d, 160, 90, 290, 130, (250, 250, 230)); d.text((170, 96), "LIMIT: A FEW", font=F16, fill=(200, 30, 30)); d.text((182, 112), "ROLLS PER CUSTOMER", font=F8, fill=(40, 40, 40))
    put(img, shop[4], "shock", 320, 200, s=2, flip=True)
@sc(21)
def s21(img, t, T):
    d = dark(img, (40, 44, 70)); bigroll(img, 110, 180, 5); d = ImageDraw.Draw(img)
    for txt, y, col, t0 in (("39 CENTS", 50, (140, 230, 140), .6), ("69 CENTS", 100, (255, 90, 80), 2.4)):
        if T > at(21, t0):
            p = ease(after(T, at(21, t0))); d.text((220, y + (1 - p) * 8), txt, font=F20, fill=col)
    if T > at(21, 2.2): d.line([214, 62, 340, 62], fill=(220, 50, 50), width=3)
    tag(d, 275, 160, "PER ROLL", "plain", after(T, at(21, 1.0)))
@sc(22)
def s22(img, t, T):
    d = shelves(img, 0); d = ImageDraw.Draw(img); tag(d, 192, 196 - 100, "EMPTY. FOR REAL.", "bad", after(T, at(22, .4)))
@sc(23)
def s23(img, t, T):
    d = shelves(img, 0)
    for k in range(5): put(img, shop[k], "shock" if int(T * 6 + k) % 2 else "run", int(T * 8), 40 + k * 76 + math.sin(T * 6 + k) * 6, 200, s=2, flip=k % 2)
    d = ImageDraw.Draw(img); caption(d, "PANIC!", after(T, at(23, .2)), y=26, font=F20, col=(255, 90, 80))
@sc(24)
def s24(img, t, T):
    d = dark(img, (40, 44, 70)); d = ImageDraw.Draw(img)
    caption(d, "THE RUMOR", after(T, at(24, .2)), y=50, font=F20); caption(d, "MADE IT TRUE", after(T, at(24, 1.6)), y=84, font=F20, col=(255, 90, 80))
    for k in range(6): roll(d, 70 + k * 50, 190 - abs(math.sin(T * 3 + k)) * 20, 2)
@sc(25)
def s25(img, t, T):
    d = stage(img); put(img, host, "idle", 192, 196, s=3); d = ImageDraw.Draw(img)
    bubble(d, 192, 70, "THERE IS NO SHORTAGE.", after(T, at(25, 1.4))); tag(d, 192, 26, "LATER...", "plain", after(T, at(25, .2)))
@sc(26)
def s26(img, t, T):
    d = stage(img); put(img, host, "shock", 140, 196, s=3); d = ImageDraw.Draw(img)
    R(d, 220, 70, 350, 130, (236, 230, 214)); d.text((230, 78), "THE MAN WHO", font=F8, fill=(40, 40, 40)); d.text((230, 92), "CAUSED THE FAKE", font=F8, fill=(40, 40, 40)); d.text((230, 106), "TOILET PAPER SCARE", font=F8, fill=(200, 30, 30))
    if T > at(26, 2.6): d.line([224, 74, 346, 126], fill=(220, 50, 50), width=3); d.line([346, 74, 224, 126], fill=(220, 50, 50), width=3)
    tag(d, 285, 160, "NO THANKS", "bad", after(T, at(26, 2.8)))
@sc(27)
def s27(img, t, T):
    k = ease((T - at(27, 1.6)) / 2.4)
    if T < at(27, 1.8):
        d = room(img, (150, 150, 160), (110, 110, 110), False)
        for j in range(8): roll(d, ((j * 50 + t * 60) % (W + 40)) - 20, 140, 2)
        d.rectangle([0, 140, W, 146], fill=(60, 60, 70)); tag(d, 192, 40, "FACTORIES: FULL SPEED", "done", after(T, at(27, .2)))
    else:
        d = shelves(img, k); d = ImageDraw.Draw(img); tag(d, 192, 196, "BACK ON THE SHELVES", "done", after(T, at(27, 2.2)))
@sc(28)
def s28(img, t, T):
    d = dark(img, (30, 30, 50)); d = ImageDraw.Draw(img)
    caption(d, "1 JOKE", after(T, at(28, .1)), y=30, font=F20); caption(d, "1 PRESS RELEASE", after(T, at(28, 1.0)), y=62, font=F20)
    caption(d, "= NATIONWIDE PANIC", after(T, at(28, 2.0)), y=100, font=F20, col=(255, 90, 80)); bigroll(img, 192, 204, 3)
@sc(29)
def s29(img, t, T):
    d = shelves(img, 1.0); d.rectangle([0, 50, W, 116], fill=(30, 30, 50))
    caption(d, "FOLLOW FOR MORE", after(T, at(29, .1)), y=60); caption(d, "HISTORY'S DUMBEST MOMENTS", after(T, at(29, .6)), y=86, col=(255, 230, 150))
E.pops = [at(i, .4) for i in range(len(E.TS))]; E.thuds = [at(1, .4), at(22, .4)]
if __name__ == "__main__": run_video(E.scenes, E.DUR, argv=sys.argv)
