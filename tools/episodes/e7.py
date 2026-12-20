import sys; from kit import *
E = Ep("e7_tulip"); at = E.at; sc = E.scene
rich = P(dict(coat=(30, 30, 34), pants=(30, 30, 34), hat="top", hatc=(24, 24, 28), beard=True, hair=(150, 110, 60), item="tulip"))
richw = P(dict(coat=(120, 40, 60), hat="bonnet", hatc=(240, 240, 240), dress=True, hair=(170, 120, 60)))
trader = [P(dict(coat=c, pants=(40, 40, 40), hat="top", hatc=(40, 40, 40), beard=b, item="paper")) for c, b in [((90, 60, 40), "mustache"), ((50, 70, 60), True), ((100, 50, 50), None)]]
worker = P(dict(coat=(150, 120, 80), pants=(80, 70, 60), hat="cap", hatc=(90, 80, 60)))
historian = P(dict(coat=(80, 90, 110), pants=(50, 50, 60), hair=(120, 120, 120), item="paper"))
def dutch(img, T, camx=0, mood="day"):
    img.alpha_composite(SKIES[mood]); d = ImageDraw.Draw(img); cols = [(160, 70, 50), (120, 80, 60), (180, 120, 70), (90, 60, 50)]
    for i in range(9):
        x = i * 46 - (camx * .5) % 46 - 20; c = cols[i % 4]
        d.rectangle([x, 80, x + 44, 176], fill=K); d.rectangle([x + 1, 81, x + 43, 176], fill=c)
        for s in range(5): d.rectangle([x + 22 - (5 - s) * 4, 80 - s * 6, x + 22 + (5 - s) * 4, 86 - s * 6], fill=c)
        for wy in (96, 120, 144): d.rectangle([x + 8, wy, x + 18, wy + 14], fill=(230, 230, 220)); d.rectangle([x + 26, wy, x + 36, wy + 14], fill=(230, 230, 220))
    d.rectangle([0, 176, W, 196], fill=(140, 130, 120)); d.rectangle([0, 196, W, H], fill=(60, 100, 150))
    for xx in range(0, W, 14): d.line([(xx + int(T * 8)) % W, 204, (xx + int(T * 8)) % W + 6, 204], fill=(110, 150, 200))
    return d
def tulipfield(img, T, camx=0, mood="day", stripe=False):
    d = outdoor(img, T, camx, mood, (90, 160, 70))
    cols = [(220, 50, 70), (240, 200, 60), (230, 120, 170), (240, 240, 240)]
    for r in range(3):
        for i in range(22): x = (i * 18 + r * 9 - camx) % (W + 18) - 9; tulip(d, x, 186 + r * 9, cols[(i + r) % 4], stripe and i % 3 == 0, 12)
    return d
def tavern(img, night=True):
    d = room(img, (70, 46, 34), (60, 40, 28)); window(d, 40, 30, 60, 50, night=night)
    for lx in (160, 300): d.line([lx, 0, lx, 30], fill=K); R(d, lx - 6, 30, lx + 6, 44, (250, 200, 100))
    R(d, 120, 160, 300, 168, (110, 70, 40)); R(d, 130, 168, 136, 196, (90, 60, 34)); R(d, 284, 168, 290, 196, (90, 60, 34))
    return d
def bigtulip(img, x, y, col, stripe=True, s=4):
    put_prop(img, lambda dd: tulip(dd, 10, 30, col, stripe, 14), 20, 32, x, y, s=s, ax=10, ay=30)
def mug(d, x, y): R(d, x - 4, y - 10, x + 4, y, (200, 160, 90)); d.rectangle([x - 4, y - 10, x + 4, y - 8], fill=(250, 250, 240))
def bulbx(img, x, y, s=4, glow=False):
    if glow: d = ImageDraw.Draw(img); d.ellipse([x - 12 * s, y - 16 * s, x + 12 * s, y + 4 * s], fill=(255, 230, 120))
    put_prop(img, lambda dd: bulb(dd, 8, 15), 16, 16, x, y, s=s, ax=8, ay=15)
def house(d, x, y, w=60, h=70, c=(160, 70, 50)):
    d.rectangle([x - w / 2, y - h, x + w / 2, y], fill=K); d.rectangle([x - w / 2 + 1, y - h + 1, x + w / 2 - 1, y], fill=c)
    for s in range(6): d.rectangle([x - (6 - s) * w / 12, y - h - s * 6, x + (6 - s) * w / 12, y - h + 6 - s * 6], fill=c)
    for wy in range(int(y - h + 10), int(y - 12), 18): d.rectangle([x - w / 2 + 8, wy, x - w / 2 + 18, wy + 12], fill=(230, 230, 220)); d.rectangle([x + w / 2 - 18, wy, x + w / 2 - 8, wy + 12], fill=(230, 230, 220))
    d.rectangle([x - 6, y - 16, x + 6, y], fill=(80, 50, 30))

@sc(0)
def s0(img, t, T):
    d = dutch(img, T); d = dark(img, (40, 50, 70)) if False else d
    d = ImageDraw.Draw(img); d.rectangle([60, 70, 324, 200], fill=(40, 50, 70)); house(d, 130, 190, 70, 90); bigtulip(img, 260, 196, (220, 50, 70)); d = ImageDraw.Draw(img)
    caption(d, "=", after(T, 1.6), y=110, font=F20); caption(d, "1630s HOLLAND", after(T, .2), y=12)
@sc(1)
def s1(img, t, T):
    d = dark(img, (40, 50, 70)); bulbx(img, 192, 180, s=6); d = ImageDraw.Draw(img); caption(d, "A BULB.", after(T, at(1, 1.6)), y=12, font=F20)
@sc(2)
def s2(img, t, T):
    d = tulipfield(img, T, t * 10); put(img, rich, "idle", 150, 196, s=2); put(img, richw, "cheer", 230, 196, s=2, flip=True)
    d = ImageDraw.Draw(img); tag(d, 192, 40, "NEW & FASHIONABLE", "done", after(T, at(2, 1.6))); tag(d, 192, 62, "RICH PEOPLE: OBSESSED", "plain", after(T, at(2, 3.6)))
@sc(3)
def s3(img, t, T):
    d = dark(img, (40, 50, 70))
    for k in range(5): bigtulip(img, 70 + k * 60, 200, [(220, 50, 70), (240, 200, 60), (230, 120, 170), (200, 60, 120), (240, 140, 40)][k], True, 3 + k % 2)
    d = ImageDraw.Draw(img); tag(d, 192, 30, "STRIPES & FLAMES", "done", after(T, at(3, 1.0)))
@sc(4)
def s4(img, t, T):
    d = dark(img, (40, 50, 70)); bigtulip(img, 130, 200, (220, 50, 70)); d = ImageDraw.Draw(img)
    for k in range(6): rr = random.Random(k); x, y = 250 + rr.uniform(-40, 40), 110 + rr.uniform(-40, 40); d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=(120, 200, 90)); d.point((x - 2, y - 2), fill=K); d.point((x + 2, y - 2), fill=K)
    d = ImageDraw.Draw(img); tag(d, 250, 180, "A VIRUS!", "bad", after(T, at(4, 2.6)))
@sc(5)
def s5(img, t, T):
    d = dark(img, (40, 50, 70)); bigtulip(img, 120, 200, (220, 50, 70)); d = ImageDraw.Draw(img)
    n = int(min(8, max(0, (T - at(5, 1.0)) * 4)))
    for k in range(n): coins(d, 240 + (k % 3) * 30, 190 - (k // 3) * 20, 3)
    tag(d, 120, 40, "RARE", "done", after(T, at(5, .6))); tag(d, 270, 40, "EXPENSIVE", "bad", after(T, at(5, 1.6)))
@sc(6)
def s6(img, t, T):
    d = dark(img, (30, 30, 50)); d.ellipse([132, 40, 252, 200], fill=(70, 60, 40)); bigtulip(img, 192, 204, (200, 30, 40), True, 5); d = ImageDraw.Draw(img)
    d = ImageDraw.Draw(img); caption(d, "SEMPER AUGUSTUS", after(T, at(6, 1.0)), y=12, col=(255, 230, 150), font=F20)
@sc(7)
def s7(img, t, T):
    d = outdoor(img, T, 0, "day", (90, 160, 70)); house(d, 110, 186, 110, 110, (150, 60, 50)); put_prop(img, lambda dd: carriage(dd, 26, 34), 52, 38, 210, 192, ax=26, ay=34)
    for k in range(4): tulip(d, 30 + k * 14, 190, (240, 200, 60))
    d = ImageDraw.Draw(img); caption(d, "<", after(T, at(7, 2.0)), y=110, font=F20); bulbx(img, 320, 190, s=4, glow=True)
    d = ImageDraw.Draw(img); tag(d, 192, 30, "LEGEND SAYS...", "plain", after(T, at(7, .3)))
@sc(8)
def s8(img, t, T):
    d = outdoor(img, T, 0, "day", (110, 80, 50), (90, 160, 70), 120)
    for k in range(5): bulb(d, 60 + k * 64, 170, 1)
    d.line([0, 122, W, 122], fill=(90, 160, 70), width=3); paperdoc(d, 192, 100, "CONTRACT")
    d = ImageDraw.Draw(img); tag(d, 192, 200, "STILL IN THE GROUND", "bad", after(T, at(8, 4.2)))
@sc(9)
def s9(img, t, T):
    d = dutch(img, T); put(img, trader[0], "carry", 100, 192, s=2); put(img, trader[1], "point", 280, 192, s=2, flip=True)
    d = ImageDraw.Draw(img); u = (t * .8) % 1; paperdoc(d, 130 + u * 120, 140, "BULB #3", False)
    n = int(100 * (1 + t * 1.2)); caption(d, f"{n} GUILDERS", 1, y=12, font=F20)
@sc(10)
def s10(img, t, T):
    d = tavern(img)
    for k, x in enumerate((140, 210, 280)): put(img, trader[k], "cheer" if (int(T * 2) + k) % 3 == 0 else "idle", x, 158, s=1); mug(d, x + 10, 160)
    d = ImageDraw.Draw(img); tag(d, 210, 90, "DEALS AT NIGHT", "night", after(T, at(10, 1.0)))
@sc(11)
def s11(img, t, T):
    d = tavern(img, False)
    for k in range(5): put(img, trader[k % 3], "idle", 50 + k * 70, 196, s=2, flip=k % 2)
    d = ImageDraw.Draw(img); n = int(min(5, max(0, (T - at(11, .8)) * 2))) 
    if n: paperdoc(d, 50 + n * 70 - 35, 130, "CONTRACT", False)
    caption(d, f"SOLD {n}x", after(T, at(11, .8)), y=12, font=F20); tag(d, 192, 46, "WINTER 1636", "plain", after(T, at(11, .2)))
@sc(12)
def s12(img, t, T):
    d = outdoor(img, T, 0, "day", (90, 160, 70)); put(img, worker, "idle", 80, 196, s=2); d = ImageDraw.Draw(img)
    for k in range(10): coins(d, 130 + (k % 5) * 18, 196 - (k // 5) * 14, 1)
    bulbx(img, 310, 194, s=3, glow=True); d = ImageDraw.Draw(img); caption(d, "<", after(T, at(12, 1.0)), y=150, font=F20)
    tag(d, 160, 40, "10 YEARS OF PAY", "bad", after(T, at(12, 2.8))); tag(d, 310, 70, "1 BULB", "plain", after(T, at(12, 1.4)))
@sc(13)
def s13(img, t, T):
    d = tavern(img); put(img, trader[2], "point" if int(T * 3) % 2 else "idle", 210, 158, s=1)
    for k in range(3): put(img, trader[k % 2], "cheer", 60 + k * 40, 196, s=2)
    d = ImageDraw.Draw(img); house(d, 320, 196, 50, 60); tag(d, 210, 90, "SOLD!", "done", after(T, at(13, 4.0))); caption(d, "TAVERN AUCTION", after(T, at(13, .3)), y=12)
@sc(14)
def s14(img, t, T):
    d = dark(img); caption(d, "FEBRUARY 1637", after(T, at(14, .2)), y=70, font=F20); caption(d, "IT ALL STOPPED.", after(T, at(14, 1.6)), y=110, col=(255, 90, 80))
@sc(15)
def s15(img, t, T):
    d = tavern(img, False); put(img, trader[2], "idle", 210, 158, s=1); d = ImageDraw.Draw(img)
    bubble(d, 210, 110, "...HELLO?", after(T, at(15, 1.6))); tag(d, 120, 190, "NO BUYERS", "bad", after(T, at(15, 2.4)))
@sc(16)
def s16(img, t, T):
    d = dark(img); d.rectangle([60, 40, 324, 170], fill=(236, 230, 214)); k = ease((T - at(16, .2)) / 1.2)
    pts = [(70, 160), (130, 140), (180, 90), (210, 50)] + [(210 + 40 * k, 50 + 105 * k)]; d.line(pts, fill=(200, 40, 40), width=3)
    tag(d, 120, 186, "WORTHLESS", "bad", after(T, at(16, 1.6))); tag(d, 270, 186, "0 BULBS DELIVERED", "bad", after(T, at(16, 3.0)))
@sc(17)
def s17(img, t, T):
    d = parch(img); R(d, 120, 40, 264, 180, (120, 40, 40)); R(d, 126, 46, 258, 174, (150, 56, 50))
    d.text((150, 80), "THE GREAT", font=F16, fill=(250, 220, 130)); d.text((150, 102), "TULIP", font=F16, fill=(250, 220, 130)); d.text((150, 124), "MADNESS", font=F16, fill=(250, 220, 130))
    tag(d, 192, 196, "A WHOLE COUNTRY BROKE?", "plain", after(T, at(17, 2.4)))
@sc(18)
def s18(img, t, T):
    d = room(img, (70, 80, 100), (90, 60, 40)); desk(d, 192, 196, 160); put(img, historian, "point", 0, 120, 196, s=2)
    paperdoc(d, 220, 176, "ARCHIVES"); d = ImageDraw.Draw(img); tag(d, 192, 40, "SMALLER THAN THAT", "done", after(T, at(18, 1.6))); tag(d, 192, 62, "STORIES EXAGGERATED", "plain", after(T, at(18, 3.4)))
@sc(19)
def s19(img, t, T):
    d = dark(img, (40, 50, 70)); house(d, 120, 190, 70, 90); d = ImageDraw.Draw(img); caption(d, "=", 1, y=110, font=F20); bulbx(img, 270, 190, s=5, glow=True)
    d = ImageDraw.Draw(img); tag(d, 192, 30, "BUT THIS IS TRUE", "done", after(T, at(19, .4)))
@sc(20)
def s20(img, t, T):
    d = dark(img, (30, 34, 50))
    for k in range(6):
        x, y = 50 + k * 58, 110 + math.sin(T * 2 + k) * 20; pop = T > at(20, 1.0 + k * .4)
        if not pop: d.ellipse([x - 18, y - 18, x + 18, y + 18], outline=(180, 220, 255), width=2); d.point((x - 8, y - 8), fill=(255, 255, 255))
        else:
            for a in range(8): ang = a * .785; d.line([x + 10 * math.cos(ang), y + 10 * math.sin(ang), x + 18 * math.cos(ang), y + 18 * math.sin(ang)], fill=(180, 220, 255))
    caption(d, "REMEMBER THE TULIPS.", after(T, at(20, 2.8)), y=170, col=(255, 150, 170))
@sc(21)
def s21(img, t, T):
    d = tulipfield(img, T, t * 20, "dawn", stripe=True); d = ImageDraw.Draw(img)
    caption(d, "FOLLOW FOR MORE", after(T, at(21, .1)), y=40); caption(d, "HISTORY'S DUMBEST MOMENTS", after(T, at(21, .6)), y=66, col=(255, 230, 150))
E.pops = [at(i, .4) for i in range(len(E.TS))]; E.thuds = [at(14, 1.6)]
if __name__ == "__main__": run_video(E.scenes, E.DUR, argv=sys.argv)
