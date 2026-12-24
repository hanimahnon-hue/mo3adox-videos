import sys; from kit import *
E = Ep("../work/ep12_acoustic_kitty"); at = E.at; sc = E.scene
agent = P(dict(coat=(50, 54, 60), pants=(40, 40, 46), hair=(40, 30, 24), hat="bowler", hatc=(30, 30, 34)))
agent2 = P(dict(coat=(80, 76, 66), pants=(50, 48, 44), hair=(110, 80, 50), hat="bowler", hatc=(60, 50, 40)))
vet = P(dict(coat=(236, 236, 240), pants=(90, 110, 140), hair=(150, 150, 150)))
boss = P(dict(coat=(30, 34, 50), pants=(30, 34, 50), hair=(120, 120, 120), beard="mustache"))
sov1 = P(dict(coat=(70, 70, 60), pants=(50, 50, 46), hair=(50, 40, 30), hat="cap", hatc=(60, 60, 54)))
sov2 = P(dict(coat=(90, 60, 50), pants=(50, 46, 44), hair=(160, 140, 100), beard="full"))
ORANGE, ORANGE_D, CREAM, RED, GOLD = (232, 140, 50), (186, 100, 34), (240, 236, 214), (200, 40, 40), (240, 200, 70)

def cat(d, x, y, pose="idle", frame=0):
    c, c2 = ORANGE, ORANGE_D; st = frame % 2
    if pose == "sleep":
        d.ellipse([x - 12, y - 10, x + 8, y], fill=K); d.ellipse([x - 11, y - 9, x + 7, y - 1], fill=c)
        d.line([(x - 11, y - 2), (x - 4, y), (x + 6, y)], fill=c2, width=2)
        hx, hy = x + 6, y - 5; d.ellipse([hx - 6, hy - 6, hx + 6, hy + 5], fill=K); d.ellipse([hx - 5, hy - 5, hx + 5, hy + 4], fill=c)
        d.polygon([(hx - 5, hy - 3), (hx - 4, hy - 9), (hx - 1, hy - 5)], fill=K); d.polygon([(hx + 1, hy - 5), (hx + 4, hy - 9), (hx + 5, hy - 3)], fill=K)
        d.line([hx - 3, hy - 1, hx - 1, hy - 1], fill=K); d.line([hx + 1, hy - 1, hx + 3, hy - 1], fill=K); d.point((hx, hy + 1), fill=(230, 120, 140))
        d.text((hx + 6, hy - 18 - (frame % 2)), "z", font=F8, fill=(255, 255, 255)); return
    sit = pose in ("sit", "eat", "shock")
    tail = [(x - 9, y - 6), (x - 14, y - 12 - st), (x - 13, y - 18 - st)] if not sit else [(x - 6, y - 2), (x - 12, y - 2), (x - 14, y - 6)]
    d.line(tail, fill=K, width=3); d.line(tail, fill=c, width=1)
    if sit:
        R(d, x - 7, y - 12, x + 5, y, c); R(d, x + 1, y - 4, x + 6, y, CREAM)
        hx, hy = x + 1, y - 13
    else:
        R(d, x - 10, y - 10, x + 7, y - 4, c)
        for a, o in ((-8, st), (-4, -st), (2, st), (5, -st)): d.line([x + a, y - 4, x + a + o, y], fill=K, width=2)
        d.line([x - 8, y - 8, x + 4, y - 8], fill=c2); hx, hy = x + 8, y - 9
    R(d, hx - 5, hy - 6, hx + 5, hy + 2, c)
    d.polygon([(hx - 5, hy - 6), (hx - 4, hy - 11), (hx - 1, hy - 6)], fill=K); d.polygon([(hx - 4, hy - 7), (hx - 4, hy - 9), (hx - 2, hy - 7)], fill=c)
    d.polygon([(hx + 1, hy - 6), (hx + 4, hy - 11), (hx + 5, hy - 6)], fill=K); d.polygon([(hx + 2, hy - 7), (hx + 4, hy - 9), (hx + 4, hy - 7)], fill=c)
    if pose == "shock": d.rectangle([hx - 3, hy - 4, hx - 2, hy - 3], fill=K); d.rectangle([hx + 2, hy - 4, hx + 3, hy - 3], fill=K)
    else: d.point((hx - 2, hy - 3), fill=(40, 160, 60)); d.point((hx + 2, hy - 3), fill=(40, 160, 60))
    d.point((hx, hy - 1), fill=(230, 120, 140)); d.line([hx + 5, hy - 1, hx + 8, hy - 2], fill=(250, 250, 250)); d.line([hx - 5, hy - 1, hx - 8, hy - 2], fill=(250, 250, 250))
    if pose == "eat": d.line([hx - 1, hy + 1, hx + 1, hy + 1], fill=K)
def bowl(d, x, y):
    R(d, x - 8, y - 5, x + 8, y, (60, 120, 200)); d.ellipse([x - 5, y - 8, x + 5, y - 4], fill=(170, 110, 60))
def fish(d, x, y):
    d.ellipse([x - 6, y - 3, x + 4, y + 3], fill=(150, 170, 190)); d.polygon([(x + 3, y), (x + 8, y - 4), (x + 8, y + 4)], fill=(150, 170, 190)); d.point((x - 3, y - 1), fill=K)
def mic(d, x, y, s=1):
    R(d, x - 3 * s, y - 6 * s, x + 3 * s, y, (90, 90, 100)); d.line([x, y, x, y + 6 * s], fill=K, width=s)
    for k in range(1, 3): d.line([x - 2 * s, y - 6 * s + k * 2 * s, x + 2 * s, y - 6 * s + k * 2 * s], fill=(160, 160, 170))
def radio_waves(d, x, y, T, col=(120, 220, 255)):
    for k in range(3):
        r = 6 + ((T * 18 + k * 8) % 24); d.arc([x - r, y - r, x + r, y + r], 300, 60, fill=col); d.arc([x - r, y - r, x + r, y + r], 120, 240, fill=col)
def van(d, x, y, col=(200, 200, 190)):
    R(d, x - 40, y - 34, x + 30, y - 6, col); R(d, x + 30, y - 24, x + 44, y - 6, col); R(d, x + 32, y - 22, x + 41, y - 14, (120, 170, 210))
    for wx in (x - 26, x + 30): d.ellipse([wx - 6, y - 12, wx + 6, y], fill=K); d.ellipse([wx - 3, y - 9, wx + 3, y - 3], fill=(140, 140, 140))
    d.text((x - 34, y - 28), "FLOWERS", font=F8, fill=(160, 60, 80))
def taxi(d, x, y):
    R(d, x - 30, y - 16, x + 30, y - 4, (250, 200, 40)); R(d, x - 16, y - 26, x + 14, y - 16, (250, 200, 40)); R(d, x - 13, y - 24, x + 11, y - 18, (120, 170, 210))
    R(d, x - 6, y - 30, x + 4, y - 26, (240, 240, 240)); d.text((x - 5, y - 30), "TAXI", font=F8, fill=K)
    for wx in (x - 18, x + 18): d.ellipse([wx - 6, y - 10, wx + 6, y + 2], fill=K)
def embassy(d, x, y, w=200):
    c = (220, 210, 190); R(d, x - w // 2, y - 80, x + w // 2, y, c); d.polygon([(x - w // 2 - 6, y - 80), (x, y - 104), (x + w // 2 + 6, y - 80)], fill=K)
    d.polygon([(x - w // 2, y - 81), (x, y - 102), (x + w // 2, y - 81)], fill=dk(c, .9))
    for k in range(x - w // 2 + 12, x + w // 2 - 6, 24): R(d, k, y - 70, k + 8, y - 4, (236, 230, 214))
    d.line([x, y - 104, x, y - 124], fill=K); R(d, x, y - 124, x + 18, y - 114, RED); d.point((x + 4, y - 121), fill=GOLD)
def park(img, T, mood="day"):
    d = outdoor(img, T, 0, mood); tree(d, 40, 180); tree(d, 350, 180)
    R(d, 150, 168, 234, 172, (120, 80, 50)); R(d, 156, 172, 160, 180, (90, 60, 40)); R(d, 224, 172, 228, 180, (90, 60, 40))
    return d
def wall(d, y=150):
    for row, yy in enumerate(range(y, y + 30, 8)):
        for xx in range(-(row % 2) * 8, W, 16): R(d, xx, yy, xx + 15, yy + 7, (170, 100, 80))
def car(d, x, y, col=(90, 130, 170)):
    R(d, x - 34, y - 16, x + 34, y - 4, col); R(d, x - 18, y - 28, x + 16, y - 16, col); R(d, x - 15, y - 26, x + 13, y - 18, (160, 200, 236))
    for wx in (x - 20, x + 20): d.ellipse([wx - 6, y - 10, wx + 6, y + 2], fill=K)
def headset(d, x, y):
    d.arc([x - 6, y - 32, x + 6, y - 20], 180, 360, fill=K, width=2); R(d, x - 7, y - 26, x - 4, y - 21, K, False); R(d, x + 4, y - 26, x + 7, y - 21, K, False)

@sc(0)
def s0(img, t, T):
    d = city(img, T, t * 20); caption(d, "WASHINGTON, 1960s", after(T, .3), y=14, font=F20)
@sc(1)
def s1(img, t, T):
    d = dark(img, (40, 30, 40)); flag(d, 80, 120, "us"); R(d, 260, 70, 300, 94, RED); d.point((266, 76), fill=GOLD); d.line([260, 70, 260, 140], fill=K)
    put(img, agent, "point", 130, 190, s=3); put(img, sov1, "idle", 270, 190, s=3, flip=True); d = ImageDraw.Draw(img)
    caption(d, "THE COLD WAR", after(T, at(1, .2)), y=14, font=F20); tag(d, 192, 200, "SECRET TALKS", "lock", after(T, at(1, 3.0)), font=F16)
@sc(2)
def s2(img, t, T):
    d = room(img, (90, 80, 70)); mic(d, 192, 110, 3); d = ImageDraw.Draw(img)
    tag(d, 192, 40, "MICROPHONE", "plain", after(T, at(2, .2)), font=F16); tag(d, 192, 170, "TOO OBVIOUS", "bad", after(T, at(2, 1.0)), font=F16)
@sc(3)
def s3(img, t, T):
    d = city(img, T); put(img, cat, "sit", 192, 196, s=4); d = ImageDraw.Draw(img)
    caption(d, "BUT A CAT?", after(T, at(3, .2)), y=14, font=F20)
@sc(4)
def s4(img, t, T):
    d = city(img, T); wall(d, 150); car(d, 290, 196)
    put(img, cat, "sit", 70, 150, s=3); put(img, cat, "sleep", 290, 168, s=3)
    k = (t * 40) % (W + 60) - 30; put(img, cat, "walk", int(T * 6), int(k), 206, s=2); d = ImageDraw.Draw(img)
    tag(d, 70, 60, "WALLS", "plain", after(T, at(4, .6))); tag(d, 290, 100, "CARS", "plain", after(T, at(4, 1.6))); tag(d, 192, 30, "ANYWHERE", "done", after(T, at(4, 2.6)), font=F16)
@sc(5)
def s5(img, t, T):
    d = room(img, (60, 70, 90), (70, 70, 80))
    put(img, boss, "point" if T > at(5, 1.6) else "idle", 192, 196, s=3); d = ImageDraw.Draw(img); desk(d, 192, 198, 160)
    tag(d, 192, 26, "CIA SCIENCE DIVISION", "lock", after(T, at(5, .2)), font=F16); bubble(d, 230, 80, "I HAVE AN IDEA!", after(T, at(5, 1.6)))
@sc(6)
def s6(img, t, T):
    d = dark(img, (30, 30, 50)); put(img, cat, "sit", 192, 190, s=5); d = ImageDraw.Draw(img)
    caption(d, "AGENT CAT", after(T, at(6, .3)), y=14, font=F20)
    if T > at(6, .8): R(d, 186, 106, 214, 112, K, False); R(d, 188, 107, 197, 111, (40, 40, 50), False); R(d, 202, 107, 211, 111, (40, 40, 50), False)
@sc(7)
def s7(img, t, T):
    d = dark(img, (20, 24, 40)); put(img, cat, "sit", 192, 200, s=4); d = ImageDraw.Draw(img)
    d.rectangle([0, 30, W, 80], fill=(30, 30, 50)); caption(d, "ACOUSTIC KITTY", after(T, at(7, .2)), y=42, col=(255, 180, 90), font=F20)
@sc(8)
def s8(img, t, T):
    d = park(img, T); put(img, sov1, "idle", 220, 200, s=2); put(img, sov2, "point", 262, 200, s=2, flip=True)
    k = ease((T - at(8, .6)) / 2.5); put(img, cat, "sit" if k >= 1 else "walk", int(T * 6), int(30 + k * 140), 204, s=2); d = ImageDraw.Draw(img)
    tag(d, 192, 26, "THE PLAN", "lock", after(T, at(8, .2)), font=F16)
    if k >= 1: radio_waves(d, 172, 178, T); tag(d, 300, 70, "RECORDING...", "done", after(T, at(8, 3.4)))
@sc(9)
def s9(img, t, T):
    d = room(img, (200, 220, 220), (160, 170, 170), stripe=False); R(d, 140, 150, 300, 158, (200, 200, 210)); R(d, 150, 158, 156, 198, (150, 150, 160)); R(d, 284, 158, 290, 198, (150, 150, 160))
    put(img, vet, "point", 100, 198, s=3); put(img, cat, "sleep", 230, 150, s=3); d = ImageDraw.Draw(img)
    mic(d, 252, 112, 1); tag(d, 252, 80, "MIC IN THE EAR", "plain", after(T, at(9, 1.2)), font=F16)
@sc(10)
def s10(img, t, T):
    d = dark(img, (30, 40, 50)); put(img, cat, "sit", 192, 200, s=5); d = ImageDraw.Draw(img)
    R(d, 196, 92, 206, 100, (90, 200, 90)); d.point((199, 95), fill=RED); radio_waves(d, 201, 96, T)
    tag(d, 100, 60, "RADIO", "plain", after(T, at(10, .5)), font=F16); tag(d, 290, 60, "BASE OF SKULL", "lock", after(T, at(10, 1.6)), font=F16)
@sc(11)
def s11(img, t, T):
    d = dark(img, (30, 40, 50)); put(img, cat, "walk", int(T * 4), 192, 200, s=5); d = ImageDraw.Draw(img)
    p = ease((T - at(11, .4)) / 1.2); d.line([140, 160, 140 + int(p * 90), 160 - int(p * 8)], fill=(200, 200, 210))
    tag(d, 192, 40, "ANTENNA IN THE FUR", "plain", after(T, at(11, 1.0)), font=F16)
@sc(12)
def s12(img, t, T):
    d = dark(img, (40, 30, 60)); put(img, cat, "sit", 192, 196, s=4); d = ImageDraw.Draw(img); radio_waves(d, 196, 120, T)
    caption(d, "CONGRATULATIONS", after(T, at(12, .1)), y=14, font=F20); tag(d, 192, 200, "A WALKING RADIO", "done", after(T, at(12, 1.6)), font=F16)
@sc(13)
def s13(img, t, T):
    d = city(img, T); van(d, 192, 196); d = ImageDraw.Draw(img)
    put(img, agent, "idle", 300, 200, s=2); d = ImageDraw.Draw(img); headset(d, 300, 200 - 26)
    tag(d, 192, 40, "AGENTS IN A VAN", "lock", after(T, at(13, .6)), font=F16); radio_waves(d, 192, 140, T)
@sc(14)
def s14(img, t, T):
    d = dark(img, (40, 30, 40)); put(img, boss, "shock", 192, 198, s=4); d = ImageDraw.Draw(img)
    caption(d, "JUST ONE PROBLEM...", after(T, at(14, .2)), y=14, col=(255, 120, 110), font=F20)
@sc(15)
def s15(img, t, T):
    d = dark(img, (30, 30, 50)); put(img, cat, "sit", 192, 190, s=5); d = ImageDraw.Draw(img)
    caption(d, "IT WAS STILL A CAT.", after(T, at(15, .2)), y=14, font=F20)
@sc(16)
def s16(img, t, T):
    d = park(img, T); bf = (int(200 + math.sin(T * 3) * 60), int(90 + math.cos(T * 4) * 20)); d.ellipse([bf[0] - 3, bf[1] - 2, bf[0] + 3, bf[1] + 2], fill=(250, 220, 90))
    if T < at(16, 2.4): put(img, cat, "walk", int(T * 6), int(100 + t * 25), 200, s=3)
    else: put(img, cat, "sleep", int(T * 2), 190, 200, s=3)
    d = ImageDraw.Draw(img); tag(d, 80, 40, "DISTRACTED", "bad", after(T, at(16, .2))); tag(d, 192, 30, "BORED", "bad", after(T, at(16, 1.2))); tag(d, 304, 40, "IGNORED ORDERS", "bad", after(T, at(16, 2.0)))
@sc(17)
def s17(img, t, T):
    d = city(img, T); k = ease((T - at(17, .3)) / 2.0)
    put(img, cat, "eat" if k >= 1 else "walk", int(T * 6), int(100 + k * 160), 200, s=3); d = ImageDraw.Draw(img); bowl(d, 300, 200); fish(d, 300, 186)
    tag(d, 192, 30, "HUNGRY = GONE", "bad", after(T, at(17, 1.0)), font=F16)
@sc(18)
def s18(img, t, T):
    d = room(img, (200, 220, 220), (160, 170, 170), stripe=False); put(img, vet, "shock", 120, 198, s=3); put(img, cat, "eat", 260, 198, s=3)
    d = ImageDraw.Draw(img); bowl(d, 300, 198); tag(d, 192, 30, "OPERATION #2", "lock", after(T, at(18, .6)), font=F16); tag(d, 260, 120, "STILL HUNGRY?", "plain", after(T, at(18, 2.4)))
@sc(19)
def s19(img, t, T):
    d = dark(img, (20, 24, 40)); d.rectangle([0, 60, W, 120], fill=(30, 30, 50))
    caption(d, "MISSION ONE", after(T, at(19, .2)), y=76, col=(255, 180, 90), font=F20)
@sc(20)
def s20(img, t, T):
    d = outdoor(img, T, 0); embassy(d, 192, 176, 220); d = ImageDraw.Draw(img)
    put(img, sov1, "idle", 150, 200, s=2); put(img, sov2, "point", 194, 200, s=2, flip=True); d = ImageDraw.Draw(img)
    tag(d, 192, 30, "TARGET", "bad", after(T, at(20, .2)), font=F16); tag(d, 310, 200, "SOVIET EMBASSY", "lock", after(T, at(20, 1.8)))
@sc(21)
def s21(img, t, T):
    d = city(img, T); van(d, 120, 196); k = ease((T - at(21, .3)) / 1.2)
    put(img, cat, "walk", int(T * 6), int(160 + k * 60), 206, s=2); d = ImageDraw.Draw(img); tag(d, 270, 40, "GO, KITTY!", "done", after(T, at(21, .4)), font=F16)
@sc(22)
def s22(img, t, T):
    d = city(img, T); d.rectangle([0, 186, W, 200], fill=(80, 80, 84))
    k = ease((T - at(22, 1.4)) / 1.3); tx = int(W + 60 - k * (W + 60 - 262))
    if T < at(22, 2.5): put(img, cat, "walk", int(T * 6), 190, 204, s=2)
    else: put(img, cat, "shock", 190, 204, s=2)
    d = ImageDraw.Draw(img); taxi(d, tx, 204)
    tag(d, 192, 26, "LEGEND SAYS...", "plain", after(T, at(22, .1)), font=F16)
    if T > at(22, 2.6): tag(d, 192, 70, "TAXI!", "bad", after(T, at(22, 2.6)), font=F16)
@sc(23)
def s23(img, t, T):
    d = room(img, (60, 70, 90), (70, 70, 80)); put(img, boss, "point", 192, 198, s=3); d = ImageDraw.Draw(img)
    tag(d, 192, 26, "FORMER CIA GADGET CHIEF", "lock", after(T, at(23, .3)), font=F16); bubble(d, 230, 110, "NOPE. NEVER HAPPENED.", after(T, at(23, 1.6)))
@sc(24)
def s24(img, t, T):
    d = outdoor(img, T, 0, "dawn"); R(d, 120, 186, 260, 190, (170, 110, 60))
    put(img, cat, "sleep", int(T * 2), 192, 192, s=4); d = ImageDraw.Draw(img)
    tag(d, 100, 40, "HARD TO TRAIN", "bad", after(T, at(24, 1.0))); tag(d, 192, 70, "GEAR REMOVED", "plain", after(T, at(24, 2.6))); tag(d, 290, 40, "LONG, HAPPY LIFE", "done", after(T, at(24, 4.4)))
@sc(25)
def s25(img, t, T):
    d = dark(img, (30, 30, 50)); van(d, 192, 196); put(img, agent, "idle", 300, 200, s=2); d = ImageDraw.Draw(img); headset(d, 300, 174)
    caption(d, "SECRETS RECORDED: 0", after(T, at(25, .3)), y=40, col=(255, 120, 110), font=F20)
@sc(26)
def s26(img, t, T):
    d = dark(img, (30, 40, 30)); coins(d, 150, 190, 5); coins(d, 240, 190, 5)
    n = int(min(1, max(0, (T - at(26, .6)) / 2.2)) * 20); caption(d, f"~${n} MILLION", after(T, at(26, .4)), y=60, col=(140, 230, 120), font=F20)
    tag(d, 192, 130, "ONE FORMER OFFICER'S CLAIM", "plain", after(T, at(26, 2.8)))
@sc(27)
def s27(img, t, T):
    d = room(img, (60, 70, 90), (70, 70, 80)); put(img, boss, "idle", 192, 196, s=3)
    d = ImageDraw.Draw(img); desk(d, 192, 198, 160); caption(d, "1967", after(T, at(27, .1)), y=14, font=F20); tag(d, 192, 80, "PROJECT CANCELLED", "bad", after(T, at(27, 1.0)), font=F16)
@sc(28)
def s28(img, t, T):
    d = parch(img); d.text((40, 24), "MEMORANDUM", font=F16, fill=(60, 40, 30)); d.text((40, 46), "SUBJECT: VIEWS ON TRAINED CATS", font=F8, fill=(60, 40, 30))
    for k in range(4): R(d, 40, 62 + k * 12, 340 - k * 30, 68 + k * 12, K, False)
    lines = [("\"WOULD NOT LEND ITSELF", 1.6), ("IN A PRACTICAL SENSE", 3.0), ("TO OUR HIGHLY", 4.4), ("SPECIALIZED NEEDS.\"", 5.4)]
    for k, (txt, dt) in enumerate(lines): tag(d, 192, 122 + k * 22, txt, "plain", after(T, at(28, dt)), font=F16)
@sc(29)
def s29(img, t, T):
    d = parch(img); d.text((40, 24), "MEMORANDUM", font=F16, fill=(60, 40, 30))
    tag(d, 192, 80, "\"GREAT CREDIT\"", "done", after(T, at(29, 1.4)), font=F16); put(img, cat, "sit", 192, 196, s=3)
@sc(30)
def s30(img, t, T):
    d = city(img, T); wall(d, 150); put(img, cat, "sleep", int(T * 2), 192, 152, s=4); d = ImageDraw.Draw(img)
    caption(d, "CATS DO WHAT", after(T, at(30, .2)), y=14, font=F20); caption(d, "THEY WANT.", after(T, at(30, 1.0)), y=40, col=(255, 180, 90), font=F20)
@sc(31)
def s31(img, t, T):
    d = city(img, T); d.rectangle([0, 50, W, 116], fill=(30, 30, 50))
    caption(d, "FOLLOW FOR MORE", after(T, at(31, .1)), y=60); caption(d, "HISTORY'S DUMBEST MOMENTS", after(T, at(31, .6)), y=86, col=(255, 230, 150))
    put(img, cat, "walk", int(T * 6), int((t * 50) % (W + 40) - 20), 206, s=2)
E.pops = [at(i, .4) for i in range(len(E.TS))]; E.thuds = [at(22, 2.6), at(27, 1.0)]
if __name__ == "__main__": run_video(E.scenes, E.DUR, argv=sys.argv)
