import sys; from kit import *
E = Ep("e3_napoleon"); at = E.at; sc = E.scene
nap = P(dict(coat=(40, 50, 120), pants=(232, 228, 214), hat="bicorne", hatc=(26, 24, 30), hair=(50, 36, 30), item="medal"))
napr = P(dict(coat=(40, 50, 120), pants=(232, 228, 214), hat="bicorne", hatc=(26, 24, 30), hair=(50, 36, 30), item="rifle"))
bert = P(dict(coat=(40, 50, 120), pants=(232, 228, 214), hat="bicorne", hatc=(60, 60, 70), hair=(110, 80, 50), item="paper", beard="mustache"))
offi = [P(dict(coat=c, pants=(232, 228, 214), hat="shako", hatc=(30, 30, 36), item=it)) for c, it in [((150, 40, 40), None), ((40, 110, 70), "stick"), ((150, 40, 40), "stick")]]
tsar = P(dict(coat=(40, 100, 60), pants=(232, 228, 214), hat=None, hair=(200, 170, 100), beard="mustache"))
farmer = P(dict(coat=(150, 110, 70), pants=(90, 70, 50), hat="straw", hatc=(220, 190, 110)))
def rab(img, x, y, fr=0, s=2, flip=False, rot=0): put(img, rabbit, "idle", fr, x, y, s=s, flip=flip, rot=rot)
def meadow(img, T, camx=0, mood="day"):
    d = outdoor(img, T, camx, mood, GRASS_C)
    for i in range(8): x = (i * 71 - camx * .5) % (W + 40) - 20; d.ellipse([x - 3, 180, x + 3, 186], fill=(250, 240, 120))
    return d

@sc(0)
def s0(img, t, T):
    d = parch(img); d.polygon([(60, 60), (200, 40), (330, 60), (330, 170), (220, 190), (70, 170)], fill=(214, 192, 140), outline=K)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov); k = ease((T - .5) / 2.5)
    od.polygon([(110, 100), (110 + 120 * k, 70), (110 + 140 * k, 160), (100, 170)], fill=(40, 60, 160, 150)); img.alpha_composite(ov)
    put(img, nap, "point", 300, 190, s=2); d = ImageDraw.Draw(img); caption(d, "HALF OF EUROPE", after(T, .4), y=16)
@sc(1)
def s1(img, t, T):
    d = meadow(img, T); put(img, nap, "shock", 130, 196, s=3); rab(img, 270, 196, int(T * 4), s=4, flip=True)
    d = ImageDraw.Draw(img); caption(d, "DEFEATED... BY BUNNIES", after(T, at(1, 1.2)), y=12, col=(255, 120, 100))
@sc(2)
def s2(img, t, T):
    d = room(img, (60, 70, 110), (110, 80, 50)); desk(d, 192, 196, 160); paperdoc(d, 192, 176, "TILSIT")
    put(img, nap, "idle", 100, 196, s=2); put(img, tsar, "idle", 284, 196, s=2, flip=True); d = ImageDraw.Draw(img)
    tag(d, 192, 30, "TREATIES OF TILSIT", "done", after(T, at(2, 1.6))); tag(d, 192, 52, "WAR WITH RUSSIA: OVER", "done", after(T, at(2, 3.6))); tag(d, 192, 74, "PEAK OF POWER", "plain", after(T, at(2, 5.6)))
@sc(3)
def s3(img, t, T):
    d = meadow(img, T); put(img, bert, "idle", 192, 196, s=3); d = ImageDraw.Draw(img)
    tag(d, 192, 30, "ALEXANDRE BERTHIER", "plain", after(T, at(3, 1.6))); tag(d, 192, 52, "PLAN: RABBIT HUNT", "done", after(T, at(3, 3.4)))
@sc(4)
def s4(img, t, T):
    d = meadow(img, T); R(d, 110, 160, 280, 166, (240, 236, 230)); R(d, 120, 166, 126, 190, (120, 80, 50)); R(d, 264, 166, 270, 190, (120, 80, 50))
    for k, c in enumerate([(200, 60, 60), (240, 200, 80), (120, 70, 40), (230, 230, 230), (200, 60, 60)]): d.ellipse([130 + k * 30, 152, 146 + k * 30, 162], fill=c)
    put(img, nap, "cheer", 90, 196); put(img, bert, "idle", 300, 196, flip=True)
    for k in range(3): put(img, offi[k % 3], "idle", 150 + k * 40, 196)
    d = ImageDraw.Draw(img); tag(d, 192, 40, "VERY FANCY", "done", after(T, at(4, 1.6)))
@sc(5)
def s5(img, t, T):
    d = meadow(img, T); put(img, bert, "point", 60, 196, s=2)
    n = int(min(18, max(0, (T - at(5, 1.0)) * 4)))
    for k in range(n): put_prop(img, lambda dd: cage(dd, 8, 12), 16, 14, 130 + (k % 6) * 34, 196 - (k // 6) * 16, s=2, ax=8, ay=12)
    d = ImageDraw.Draw(img); caption(d, "A LOT OF RABBITS", after(T, at(5, 4.4)), y=12)
@sc(6)
def s6(img, t, T):
    d = dark(img)
    for k in range(60): rr = random.Random(k); rab(img, rr.uniform(20, 364), rr.uniform(120, 210), k, s=1)
    d = ImageDraw.Draw(img); caption(d, "HUNDREDS?", after(T, at(6, .3)), y=14); caption(d, "UP TO 3,000?", after(T, at(6, 2.0)), y=40, col=(255, 120, 100), font=F20)
@sc(7)
def s7(img, t, T):
    d = meadow(img, T)
    for k in range(10): put_prop(img, lambda dd: cage(dd, 8, 12), 16, 14, 20 + k * 38, 190, s=2, ax=8, ay=12)
    d = ImageDraw.Draw(img); tag(d, 192, 60, "THE FIELD", "plain", after(T, at(7, 1.0)))
@sc(8)
def s8(img, t, T):
    d = meadow(img, T); o = min(1, max(0, (T - at(8, 1.6)) * 2))
    for k in range(5): put_prop(img, lambda dd: cage(dd, 8, 12, o), 16, 14, 200 + k * 36, 194, s=2, ax=8, ay=12)
    put(img, napr, "idle", 80, 196, s=2); d = ImageDraw.Draw(img); tag(d, 80, 100, "READY", "done", after(T, at(8, .3))); caption(d, "OPEN THE CAGES!", after(T, at(8, 1.5)), y=12)
@sc(9)
def s9(img, t, T):
    d = meadow(img, T)
    for k in range(5): put_prop(img, lambda dd: cage(dd, 8, 12, 1), 16, 14, 200 + k * 36, 194, s=2, ax=8, ay=12); rab(img, 200 + k * 36, 200, int(T * 2) + k, s=2)
    put(img, napr, "idle", 80, 196, s=2); d = ImageDraw.Draw(img); caption(d, "THEY DID NOT RUN AWAY.", after(T, at(9, .5)), y=12)
@sc(10)
def s10(img, t, T):
    d = meadow(img, T); put(img, napr, "shock", 70, 196, s=2)
    for k in range(10): rab(img, 360 - t * 90 - (k % 5) * 30 + (k // 5) * 14, 196 + (k // 5) * 8, int(T * 8) + k, flip=True)
    d = ImageDraw.Draw(img); caption(d, "STRAIGHT AT NAPOLEON", after(T, at(10, .3)), y=12, col=(255, 120, 100))
@sc(11)
def s11(img, t, T):
    d = meadow(img, T); put(img, napr, "shock", 192, 196, s=2)
    for k in range(40): rr = random.Random(k); a = rr.uniform(0, 6.28); r = 30 + rr.uniform(0, 160) * max(.2, 1 - t * .25); rab(img, 192 + math.cos(a) * r, 198 + abs(math.sin(a)) * 16, int(T * 8) + k, s=1, flip=math.cos(a) > 0)
    d = ImageDraw.Draw(img); tag(d, 192, 30, "GREATEST GENERAL IN EUROPE", "plain", after(T, at(11, 1.0))); tag(d, 192, 52, "VS. FLUFFY BUNNIES", "bad", after(T, at(11, 2.4)))
@sc(12)
def s12(img, t, T):
    d = meadow(img, T)
    for k in range(3): put(img, offi[k], "cheer", 90 + k * 100, 196, s=2)
    for k in range(6): rab(img, 60 + k * 50, 200, int(T * 6) + k, s=1)
    d = ImageDraw.Draw(img); bubble(d, 190, 110, "HA HA HA!", after(T, at(12, .3)))
@sc(13)
def s13(img, t, T):
    d = meadow(img, T); put(img, napr, "shock", 192, 198, s=3)
    for k in range(6): rab(img, 170 + (k % 3) * 22, 198 - (k // 3) * 22 - min(t, 1.5) * 14, int(T * 8) + k, s=2, flip=k % 2)
    d = ImageDraw.Draw(img); caption(d, "UP HIS LEGS", after(T, at(13, .8)), y=12, col=(255, 120, 100))
@sc(14)
def s14(img, t, T):
    d = meadow(img, T)
    for k in range(2): put(img, offi[k + 1], "fire" if int(T * 4 + k) % 2 else "idle", 110 + k * 140, 196, s=2)
    for k in range(20): rr = random.Random(k); rab(img, (rr.uniform(0, 384) + t * 30) % 384, 196 + rr.uniform(0, 14), int(T * 8) + k, s=1)
    d = ImageDraw.Draw(img); tag(d, 192, 30, "STICKS", "plain", after(T, at(14, 1.4))); tag(d, 192, 52, "RIDING CROPS", "plain", after(T, at(14, 2.4))); tag(d, 192, 74, "DIDN'T WORK", "bad", after(T, at(14, 3.6)))
@sc(15)
def s15(img, t, T):
    d = meadow(img, T); put_prop(img, lambda dd: carriage(dd, 26, 34), 52, 38, 310, 196, s=2, ax=26, ay=34)
    put(img, napr, "run", int(T * 10), 90 + t * 50, 196, s=2)
    for k in range(12): rab(img, 30 + t * 40 - k * 14, 198, int(T * 8) + k, s=1)
    d = ImageDraw.Draw(img); caption(d, "RETREAT!", after(T, at(15, 2.0)), y=12, col=(255, 90, 80), font=F20)
@sc(16)
def s16(img, t, T):
    d = meadow(img, T); put_prop(img, lambda dd: carriage(dd, 26, 34), 52, 38, 192, 196, s=3, ax=26, ay=34)
    for k in range(8): rab(img, 120 + k * 20, 194 - (70 if k % 3 == 0 and T > at(16, 1.8) else 0), int(T * 8) + k, s=2)
    d = ImageDraw.Draw(img); tag(d, 192, 30, "THEY FOLLOWED HIM", "bad", after(T, at(16, .4))); tag(d, 192, 52, "...INTO THE CARRIAGE", "bad", after(T, at(16, 2.2)))
@sc(17)
def s17(img, t, T):
    camx = t * 120; d = meadow(img, T, camx); put_prop(img, lambda dd: carriage(dd, 26, 34), 52, 38, 200, 196, s=2, ax=26, ay=34)
    for k in range(4):
        u = (t * 1.2 + k * .25) % 1; rab(img, 180 - u * 140, 140 - math.sin(u * 3.14) * 60 + u * 50, k, s=2, rot=int(u * 360) % 360 // 90 * 90)
    d = ImageDraw.Draw(img); tag(d, 192, 30, "LEGEND SAYS...", "plain", after(T, at(17, .4)))
@sc(18)
def s18(img, t, T):
    d = dark(img); caption(d, "WHAT WENT WRONG?", after(T, at(18, .1)), y=90, font=F20)
@sc(19)
def s19(img, t, T):
    d = outdoor(img, T, 0, ground=GRASS_C); fence(d, 0, 140, 186)
    put(img, farmer, "idle", 120, 196, s=2); put(img, bert, "carry", 260, 196, s=2, flip=True)
    for k in range(4): rab(img, 160 + k * 20, 198, int(T * 2) + k, s=1)
    d = ImageDraw.Draw(img); tag(d, 120, 40, "WILD RABBITS", "bad", after(T, at(19, .6))); d.line([86, 40, 154, 40], fill=(255, 60, 60), width=2) if T > at(19, 1.5) else None
    tag(d, 260, 40, "TAME FARM RABBITS", "done", after(T, at(19, 2.6)))
@sc(20)
def s20(img, t, T):
    d = meadow(img, T)
    for k in range(6): rab(img, 60 + k * 54, 198, int(T * 3) + k, s=3)
    d = ImageDraw.Draw(img); tag(d, 120, 50, "USED TO PEOPLE", "done", after(T, at(20, 1.0))); tag(d, 270, 50, "HUNGRY", "bad", after(T, at(20, 2.6)))
@sc(21)
def s21(img, t, T):
    d = meadow(img, T); put(img, nap, "shock", 110, 196, s=3); rab(img, 270, 196, int(T * 4), s=4, flip=True)
    d = ImageDraw.Draw(img); bubble(d, 280, 110, "FINALLY! LUNCH!", after(T, at(21, 1.4)))
@sc(22)
def s22(img, t, T):
    d = meadow(img, T, 0, "dawn"); put(img, nap, "idle", 192, 198, s=3, tint=(.8, (60, 40, 80))); rab(img, 192, 112, int(T * 2), s=2)
    d = ImageDraw.Draw(img); caption(d, "BEAT EUROPE'S ARMIES", after(T, at(22, .3)), y=12); caption(d, "LOST TO HUNGRY PETS", after(T, at(22, 2.6)), y=34, col=(255, 120, 100))
@sc(23)
def s23(img, t, T):
    d = meadow(img, T, t * 20, "dawn")
    for k in range(6): rab(img, 40 + k * 60, 198, int(T * 4) + k, s=2)
    d = ImageDraw.Draw(img); caption(d, "FOLLOW FOR MORE", after(T, at(23, .1)), y=40); caption(d, "HISTORY'S DUMBEST MOMENTS", after(T, at(23, .6)), y=66, col=(255, 230, 150))
E.pops = [at(i, .4) for i in range(len(E.TS))]; E.thuds = [at(1, 1.2), at(15, 2.0)]
if __name__ == "__main__": run_video(E.scenes, E.DUR, argv=sys.argv)
