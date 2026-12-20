import sys; from kit import *
E = Ep("e6_marathon"); at = E.at; sc = E.scene
lorz = P(dict(coat=(240, 240, 240), pants=(40, 40, 60), hair=(60, 40, 30)))
carv = P(dict(coat=(230, 226, 210), pants=(200, 196, 180), hat="cap", hatc=(60, 60, 90), beard="mustache", hair=(30, 24, 20)))
hicks = P(dict(coat=(240, 240, 240), pants=(60, 60, 140), hair=(140, 90, 50)))
trainer = P(dict(coat=(120, 90, 60), pants=(60, 50, 40), hat="bowler", hatc=(50, 40, 30), beard="mustache"))
official = P(dict(coat=(40, 40, 50), pants=(40, 40, 50), hat="top", hatc=(30, 30, 30), beard=True, hair=(200, 200, 200)))
runners = [P(dict(coat=c, pants=p, hair=h)) for c, p, h in [((240, 240, 240), (40, 40, 60), (60, 40, 30)), ((200, 60, 60), (240, 240, 240), (30, 20, 20)), ((60, 100, 170), (240, 240, 240), (150, 100, 50)), ((240, 200, 60), (40, 40, 40), (40, 30, 30)), ((80, 150, 80), (240, 240, 240), (90, 60, 40))]]
crowd = [P(dict(coat=c, hat=h, hatc=(40, 40, 40), dress=dr)) for c, h, dr in [((150, 50, 50), "top", False), ((60, 110, 80), "bonnet", True), ((70, 70, 140), "bowler", False), ((170, 140, 60), "straw", False), ((120, 60, 120), "bonnet", True)]]
def road(img, T, camx=0, mood="day", sun=True):
    d = outdoor(img, T, camx, mood, (186, 160, 120), (210, 190, 150))
    if sun: d.ellipse([320, 14, 360, 54], fill=(255, 230, 120)); d.ellipse([326, 20, 354, 48], fill=(255, 245, 180))
    return d
def dust(d, x, y, T, n=5):
    for k in range(n): r = 8 + ((T * 20 + k * 7) % 14); d.ellipse([x - k * 16 - r, y - r, x - k * 16 + r, y + r], fill=(214, 196, 160))
def finish(d, x=300):
    d.line([x - 50, 186, x - 50, 120], fill=K, width=3); d.line([x + 50, 186, x + 50, 120], fill=K, width=3)
    d.rectangle([x - 50, 120, x + 50, 134], fill=(236, 236, 230)); d.text((x - 20, 122), "FINISH", font=F8, fill=(200, 40, 40))
def cheering(img, T, y=150):
    for k in range(5): put(img, crowd[k], "cheer" if (int(T * 4) + k) % 2 else "idle", 30 + k * 30, y)

@sc(0)
def s0(img, t, T):
    d = road(img, T); d.line([60, 196, 330, 196], fill=(250, 250, 250), width=2)
    for k in range(5): put(img, runners[k], "idle", 90 + k * 50, 194, s=2)
    d = ImageDraw.Draw(img); caption(d, "THE WORST RACE EVER RUN", after(T, .3), y=10)
@sc(1)
def s1(img, t, T):
    d = road(img, T, t * 20); dust(d, 300, 186, T, 6); d = ImageDraw.Draw(img)
    caption(d, "ST. LOUIS, 1904", after(T, at(1, .3)), y=10); tag(d, 120, 60, "HOT", "bad", after(T, at(1, 3.0))); tag(d, 120, 82, "DUSTY", "bad", after(T, at(1, 3.6)))
@sc(2)
def s2(img, t, T):
    d = dark(img); n1 = int(min(32, max(0, (T - at(2, .2)) * 25))); caption(d, f"{n1} STARTED", 1, y=50, font=F20)
    if T > at(2, 1.8): caption(d, "14 FINISHED", after(T, at(2, 1.8)), y=100, col=(255, 90, 80), font=F20)
@sc(3)
def s3(img, t, T):
    camx = t * 60; d = road(img, T, camx); put_prop(img, lambda dd: oldcar(dd, 24, 24, int(T * 6)), 48, 28, 260, 196, s=2, ax=24, ay=24)
    d = ImageDraw.Draw(img); dust(d, 200, 180, T, 7)
    for k in range(3): put(img, runners[k + 1], "run", int(T * 8) + k, 60 + k * 30, 198)
    d = ImageDraw.Draw(img); tag(d, 192, 40, "DUST EVERYWHERE", "bad", after(T, at(3, 1.6)))
@sc(4)
def s4(img, t, T):
    d = road(img, T); R(d, 170, 150, 214, 190, (180, 200, 220)); d = ImageDraw.Draw(img)
    if T > at(4, 1.2): d.line([160, 140, 224, 200], fill=(220, 40, 40), width=4); d.line([224, 140, 160, 200], fill=(220, 40, 40), width=4)
    caption(d, "BARELY ANY WATER", after(T, at(4, .4)), y=12)
@sc(5)
def s5(img, t, T):
    d = road(img, T); put(img, lorz, "idle", 192, 198, s=3); d = ImageDraw.Draw(img); tag(d, 192, 30, "FRED LORZ", "plain", after(T, at(5, .4)))
@sc(6)
def s6(img, t, T):
    d = road(img, T); put_prop(img, lambda dd: oldcar(dd, 24, 24), 48, 28, 250, 198, s=2, ax=24, ay=24)
    if t < 1.8: put(img, lorz, "shock", 140, 198, s=2)
    else: put(img, lorz, "cheer", 238, 160, s=2)
    d = ImageDraw.Draw(img); tag(d, 120, 50, "CRAMPS AT MILE 9", "bad", after(T, at(6, .6))); tag(d, 270, 40, "GETS IN A CAR", "plain", after(T, at(6, 2.2)))
@sc(7)
def s7(img, t, T):
    camx = t * 150; d = road(img, T, camx)
    if t < 2.4:
        put_prop(img, lambda dd: oldcar(dd, 24, 24, int(T * 8)), 48, 28, 190, 198, s=2, ax=24, ay=24); put(img, lorz, "cheer", 178, 160, s=2)
        d = ImageDraw.Draw(img); n = int(min(11, max(0, (T - at(7, .3)) * 6))); caption(d, f"{n} MILES BY CAR", 1, y=12, font=F20)
    else:
        put(img, lorz, "run", int(T * 10), 192, 198, s=2); d = ImageDraw.Draw(img); tag(d, 192, 60, "...AND RUNS AGAIN", "plain", after(T, at(7, 2.5)))
@sc(8)
def s8(img, t, T):
    d = road(img, T); finish(d, 260); cheering(img, T, 176); put(img, lorz, "cheer", 260, 198, s=2)
    d = ImageDraw.Draw(img); caption(d, "FIRST!", after(T, at(8, .4)), y=12, col=(140, 230, 120), font=F20)
@sc(9)
def s9(img, t, T):
    d = road(img, T); finish(d, 260); put(img, lorz, "cheer", 230, 198, s=2); put(img, official, "shock" if T > at(9, 2.6) else "idle", 300, 198, s=2, flip=True)
    d = ImageDraw.Draw(img); d.ellipse([280, 130, 296, 146], fill=K); d.ellipse([281, 131, 295, 145], fill=(240, 200, 60)); tag(d, 192, 40, "THE CAR...", "bad", after(T, at(9, 2.8)))
@sc(10)
def s10(img, t, T):
    d = room(img, (90, 80, 70), (90, 60, 40)); put(img, lorz, "laugh", 130, 196, s=2); put(img, official, "idle", 270, 196, s=2, flip=True)
    d = ImageDraw.Draw(img); bubble(d, 130, 110, "IT WAS A JOKE!", after(T, at(10, .3))); caption(d, "BANNED.", after(T, at(10, 2.8)), y=12, col=(255, 90, 80), font=F20)
@sc(11)
def s11(img, t, T):
    d = road(img, T); put(img, carv, "idle", 192, 198, s=3); d = ImageDraw.Draw(img)
    tag(d, 192, 30, "FELIX CARVAJAL", "plain", after(T, at(11, .8))); tag(d, 192, 52, "MAILMAN FROM CUBA", "done", after(T, at(11, 2.0)))
@sc(12)
def s12(img, t, T):
    if t < 2.4:
        d = room(img, (60, 90, 70), (90, 60, 40)); R(d, 150, 160, 240, 170, (40, 100, 60)); put(img, carv, "shock", 120, 196, s=2)
        for k in range(2): d.rectangle([180 + k * 20, 146, 190 + k * 20, 156], fill=(240, 240, 240)); d.point((184 + k * 20, 150), fill=K)
        d = ImageDraw.Draw(img); tag(d, 192, 40, "LOST ALL HIS MONEY", "bad", after(T, at(12, .6)))
    else:
        d = road(img, T, t * 30); put(img, carv, "point", 120, 198, s=2); put_prop(img, lambda dd: oldcar(dd, 24, 24, int(T * 6)), 48, 28, 280 - t * 10, 198, s=2, ax=24, ay=24)
        d = ImageDraw.Draw(img); tag(d, 192, 40, "HITCHHIKED TO ST. LOUIS", "plain", after(T, at(12, 2.6)))
@sc(13)
def s13(img, t, T):
    d = road(img, T); put(img, carv, "idle", 150, 198, s=3); d = ImageDraw.Draw(img)
    if T > at(13, 2.8):
        d.line([200, 150, 220, 165], fill=(160, 160, 170), width=3); d.line([200, 165, 220, 150], fill=(160, 160, 170), width=3); d.ellipse([196, 146, 204, 154], outline=K); d.ellipse([196, 161, 204, 169], outline=K)
    tag(d, 280, 50, "STREET CLOTHES", "bad", after(T, at(13, .6))); tag(d, 280, 72, "-> INSTANT SHORTS", "done", after(T, at(13, 3.4)))
@sc(14)
def s14(img, t, T):
    d = road(img, T); [tree(d, 230 + k * 60, 186, fruit=(200, 40, 40)) for k in range(3)]; put(img, carv, "carry", 200, 198, s=2)
    d = ImageDraw.Draw(img); d.ellipse([214, 162, 222, 170], fill=(200, 40, 40)); tag(d, 120, 50, "SNACK BREAK", "plain", after(T, at(14, 1.4)))
@sc(15)
def s15(img, t, T):
    d = road(img, T); tree(d, 300, 186, fruit=(120, 140, 40)); put(img, carv, "lie" if T > at(15, 2.4) else "shock", 180, 200, s=2)
    d = ImageDraw.Draw(img); tag(d, 120, 40, "ROTTEN APPLES", "bad", after(T, at(15, .4)))
    if T > at(15, 3.0):
        for k in range(3): d.text((200 + k * 10, 140 - k * 10 - (T * 8) % 6), "Z", font=F8, fill=(255, 255, 255))
        caption(d, "NAP TIME", after(T, at(15, 3.2)), y=12)
@sc(16)
def s16(img, t, T):
    d = road(img, T); finish(d, 250); put(img, carv, "cheer", 250, 198, s=2); d = ImageDraw.Draw(img)
    caption(d, "STILL FINISHED 4TH!", after(T, at(16, 1.0)), y=12, col=(140, 230, 120), font=F20)
@sc(17)
def s17(img, t, T):
    d = road(img, T); put(img, hicks, "idle", 192, 198, s=3); d = ImageDraw.Draw(img); tag(d, 192, 30, "THOMAS HICKS", "plain", after(T, at(17, .8))); tag(d, 192, 52, "THE REAL WINNER", "done", after(T, at(17, 1.8)))
@sc(18)
def s18(img, t, T):
    d = road(img, T); put(img, hicks, "run", int(T * 6), 120, 198, s=2); put(img, trainer, "carry", 220, 198, s=2, flip=True)
    d = ImageDraw.Draw(img); tag(d, 300, 30, "NO WATER", "bad", after(T, at(18, .6)))
    for k, (s_, dt) in enumerate([("RAW EGGS", 3.6), ("BRANDY", 4.4), ("STRYCHNINE", 5.4)]): tag(d, 300, 54 + k * 22, s_, "bad", after(T, at(18, dt)))
@sc(19)
def s19(img, t, T):
    d = dark(img, (40, 20, 24)); caption(d, "STRYCHNINE", after(T, at(19, .1)), y=60, font=F20); caption(d, "= RAT POISON", after(T, at(19, 1.0)), y=100, col=(255, 90, 80), font=F20)
@sc(20)
def s20(img, t, T):
    d = road(img, T); finish(d, 300); wob = math.sin(T * 6) * 8
    put(img, trainer, "carry", 150 + t * 20, 198, s=2); put(img, hicks, "shock", 180 + t * 20 + wob, 198, s=2, rot=int(wob)); put(img, trainer, "carry", 210 + t * 20, 198, s=2, flip=True)
    d = ImageDraw.Draw(img); tag(d, 120, 40, "HALLUCINATING", "bad", after(T, at(20, 1.2)))
@sc(21)
def s21(img, t, T):
    d = road(img, T); put(img, hicks, "lie", 192, 200, s=3); d = ImageDraw.Draw(img); d.ellipse([200, 150, 216, 166], fill=K); d.ellipse([201, 151, 215, 165], fill=(240, 200, 60))
    caption(d, "YOUR GOLD MEDALIST.", after(T, at(21, .3)), y=12)
@sc(22)
def s22(img, t, T):
    d = room(img, (60, 70, 90), (90, 60, 40)); desk(d, 192, 196, 160); paperdoc(d, 192, 176, "1908 RULES"); put(img, official, "point", 300, 196, s=2, flip=True)
    d = ImageDraw.Draw(img); tag(d, 192, 40, "FIRST ANTI-DOPING RULES", "done", after(T, at(22, 2.0)))
@sc(23)
def s23(img, t, T):
    d = road(img, T, t * 40, "dawn", sun=False)
    for k in range(3): put(img, [lorz, carv, hicks][k], "run", int(T * 8) + k, 120 + k * 60, 198, s=2)
    d = ImageDraw.Draw(img); caption(d, "FOLLOW FOR MORE", after(T, at(23, .1)), y=40); caption(d, "HISTORY'S DUMBEST MOMENTS", after(T, at(23, .6)), y=66, col=(255, 230, 150))
E.pops = [at(i, .4) for i in range(len(E.TS))]; E.thuds = [at(10, 2.8), at(19, 1.0)]
if __name__ == "__main__": run_video(E.scenes, E.DUR, argv=sys.argv)
