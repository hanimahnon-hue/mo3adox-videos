import sys; from kit import *
E = Ep("e4_pig"); at = E.at; sc = E.scene
cutlar = P(dict(coat=(170, 60, 50), pants=(70, 80, 120), hat="straw", hatc=(210, 180, 110), beard=True, hair=(120, 80, 40)))
cutlarR = P(dict(coat=(170, 60, 50), pants=(70, 80, 120), hat="straw", hatc=(210, 180, 110), beard=True, hair=(120, 80, 40), item="rifle"))
griffin = P(dict(coat=(50, 90, 60), pants=(60, 60, 60), hat="top", hatc=(40, 40, 40), beard="mustache"))
us = P(dict(coat=(50, 70, 140), pants=(80, 110, 170), hat="cap", hatc=(40, 50, 100), item="rifle"))
uk = P(dict(coat=(190, 40, 40), pants=(40, 40, 50), hat="shako", hatc=(30, 30, 36), item="rifle"))
pickett = P(dict(coat=(50, 70, 140), pants=(80, 110, 170), hat="cap", hatc=(40, 50, 100), beard="mustache", hair=(150, 100, 50)))
admiral = P(dict(coat=(30, 40, 80), pants=(230, 230, 230), hat="bicorne", hatc=(30, 30, 40), beard=True, hair=(200, 200, 200)))
kaiser = P(dict(coat=(90, 100, 110), pants=(60, 60, 70), hat="shako", hatc=(50, 50, 60), beard=True, hair=(220, 220, 220), item="paper"))
def isl(img, T, camx=0, mood="day"):
    d = sea(img, T, camx, mood, 150); d.ellipse([60, 130, 330, 190], fill=K); d.ellipse([62, 131, 328, 188], fill=(100, 160, 80)); d.ellipse([90, 136, 300, 160], fill=(130, 190, 100)); return d
def farm(img, T): return outdoor(img, T, 0, "day", (100, 170, 70))
def deadpig(img, x, y, s=2):
    c = Image.new("RGBA", (40, 22), (0, 0, 0, 0)); pig(ImageDraw.Draw(c), 18, 20, "dead"); c = c.transpose(Image.FLIP_TOP_BOTTOM).resize((40 * s, 22 * s), Image.NEAREST)
    img.alpha_composite(c, (int(x - 20 * s), int(y - 22 * s + 4 * s)))
def pigx(img, x, y, s=2, pose="idle", fr=0, flip=False, rot=0): put(img, pig, pose, fr, x, y, s=s, flip=flip, rot=rot)

@sc(0)
def s0(img, t, T):
    d = farm(img, T); flag(d, 40, 176, "us"); flag(d, 330, 176, "uk")
    for k in range(3): put(img, us, "idle", 80 + k * 22, 196); put(img, uk, "idle", 300 - k * 22, 196, flip=True)
    d = ImageDraw.Draw(img); caption(d, "1859: USA vs BRITAIN", after(T, .3), y=12)
@sc(1)
def s1(img, t, T):
    d = farm(img, T); pigx(img, 192, 200, s=5, fr=int(T * 2)); d = ImageDraw.Draw(img); caption(d, "OVER A PIG.", after(T, at(1, .1)), y=12, col=(255, 150, 170), font=F20)
@sc(2)
def s2(img, t, T):
    d = parch(img); d.rectangle([22, 14, 362, 202], fill=(150, 190, 210))
    d.polygon([(22, 30), (150, 60), (170, 110), (120, 120), (22, 80)], fill=(200, 180, 130), outline=K)
    d.polygon([(250, 14), (362, 14), (362, 202), (260, 202), (240, 120), (270, 80)], fill=(200, 180, 130), outline=K)
    for (x, y, r) in [(200, 110, 14), (180, 140, 8), (215, 135, 9), (195, 165, 6)]: d.ellipse([x - r, y - r * .7, x + r, y + r * .7], fill=(214, 190, 140), outline=K)
    if T > at(2, 2.5): d.ellipse([180, 92, 220, 128], outline=(220, 40, 40), width=2)
    tag(d, 200, 70, "SAN JUAN ISLANDS", "plain", after(T, at(2, 2.4))); tag(d, 310, 180, "WASHINGTON", "plain", after(T, at(2, 4.0))); tag(d, 80, 140, "VANCOUVER ISLAND", "plain", after(T, at(2, 5.0)))
    caption(d, "WHO OWNS THEM?", after(T, at(2, 1.0)), y=18)
@sc(3)
def s3(img, t, T):
    d = farm(img, T); fence(d, 0, 170, 186); flag(d, 30, 176, "uk")
    for k in range(5): put(img, sheep, "idle", 0, 60 + k * 22, 196 + (k % 2) * 6)
    d = ImageDraw.Draw(img); R(d, 260, 140, 330, 186, (140, 100, 60)); d.polygon([(254, 140), (295, 112), (336, 140)], fill=(110, 70, 40)); flag(d, 350, 186, "us")
    put(img, cutlar, "idle", 230, 196); d = ImageDraw.Draw(img)
    tag(d, 90, 60, "BRITISH SHEEP FARM", "plain", after(T, at(3, 1.0))); tag(d, 290, 60, "AMERICAN SETTLERS", "plain", after(T, at(3, 4.0)))
@sc(4)
def s4(img, t, T):
    d = farm(img, T); put(img, cutlar, "idle", 192, 198, s=3); d = ImageDraw.Draw(img); tag(d, 192, 30, "LYMAN CUTLAR", "plain", after(T, at(4, 1.4)))
def garden(d):
    for r in range(3):
        y = 188 + r * 9; d.rectangle([150, y, 380, y + 4], fill=(120, 80, 50))
        for x in range(160, 380, 18): d.line([x, y, x - 2, y - 5], fill=(60, 140, 60)); d.line([x, y, x + 3, y - 5], fill=(60, 140, 60))
@sc(5)
def s5(img, t, T):
    d = farm(img, T); garden(d); pigx(img, 260, 200, s=2, pose="idle", fr=int(T * 3)); put(img, cutlar, "shock", 80, 198, s=2)
    d = ImageDraw.Draw(img); caption(d, "JUNE 15, 1859", after(T, at(5, .1)), y=12); tag(d, 260, 120, "EATING POTATOES", "bad", after(T, at(5, 3.0)))
@sc(6)
def s6(img, t, T):
    d = farm(img, T); garden(d); shot = T > at(6, 2.6)
    put(img, cutlarR, "fire" if shot else "idle", 80, 198, s=2)
    deadpig(img, 260, 200, 2) if shot else pigx(img, 260, 200, s=2)
    d = ImageDraw.Draw(img)
    if shot and T < at(6, 3.0): d.polygon([(110, 160), (130, 156), (112, 166)], fill=(255, 220, 80))
    if shot: caption(d, "BANG.", after(T, at(6, 2.6)), y=12, col=(255, 90, 80), font=F20)
@sc(7)
def s7(img, t, T):
    d = farm(img, T); deadpig(img, 192, 200, 3); d = ImageDraw.Draw(img)
    tag(d, 192, 40, "PROPERTY OF:", "plain", after(T, at(7, .4))); tag(d, 192, 62, "HUDSON'S BAY COMPANY", "bad", after(T, at(7, 1.4))); flag(d, 300, 186, "uk")
@sc(8)
def s8(img, t, T):
    d = farm(img, T); put(img, cutlar, "carry", 110, 198, s=2); put(img, griffin, "idle", 280, 198, s=2, flip=True); d = ImageDraw.Draw(img)
    coins(d, 128, 168, 2); bubble(d, 110, 110, "I'LL PAY FOR IT.", after(T, at(8, .3))); bubble(d, 280, 110, "NOT ENOUGH.", after(T, at(8, 2.4)))
@sc(9)
def s9(img, t, T):
    d = farm(img, T); put(img, griffin, "point", 290, 198, s=2, flip=True); put(img, cutlar, "idle", 100, 198, s=2)
    for k in range(3): put(img, P(dict(coat=[(90, 70, 50), (60, 80, 60), (110, 60, 40)][k], hat="straw", hatc=(200, 170, 100), item="rifle")), "idle", 40 + k * 22, 198)
    d = ImageDraw.Draw(img); bubble(d, 290, 110, "WE'LL ARREST YOU!", after(T, at(9, .3))); bubble(d, 90, 110, "NO, YOU WON'T.", after(T, at(9, 2.6)))
@sc(10)
def s10(img, t, T):
    d = farm(img, T); flag(d, 30, 176, "us"); put(img, pickett, "point", 70, 198, s=2)
    for k in range(10): put(img, us, "walk", int(T * 5) + k, 120 + k * 24, 198)
    d = ImageDraw.Draw(img); tag(d, 192, 40, "US ARMY", "done", after(T, at(10, .8))); tag(d, 192, 62, "64 MEN", "plain", after(T, at(10, 2.6))); tag(d, 192, 84, "CAPT. GEORGE PICKETT", "plain", after(T, at(10, 3.8)))
@sc(11)
def s11(img, t, T):
    d = sea(img, T, t * 20); put_prop(img, lambda dd: warship(dd, 52, 70), 110, 74, 192 + math.sin(T) * 4, 176, s=2, ax=52, ay=70)
    d = ImageDraw.Draw(img); caption(d, "THE BRITISH: WARSHIPS", after(T, at(11, .3)), y=12, col=(255, 120, 100))
@sc(12)
def s12(img, t, T):
    if t < 2.2:
        d = farm(img, T); [put(img, us, "walk", int(T * 5) + k, 20 + k * 30 + t * 20, 198) for k in range(12)]; d = ImageDraw.Draw(img); tag(d, 192, 40, "MORE SOLDIERS", "plain", after(T, at(12, .2)))
    else:
        d = sea(img, T); [put_prop(img, lambda dd: warship(dd, 52, 70), 110, 74, 70 + k * 120, 176, ax=52, ay=70) for k in range(3)]; d = ImageDraw.Draw(img); tag(d, 192, 40, "MORE SHIPS", "plain", after(T, at(12, 2.2)))
@sc(13)
def s13(img, t, T):
    d = isl(img, T)
    for k in range(3): put_prop(img, lambda dd: warship(dd, 52, 70), 110, 74, 40 + k * 150, 214, ax=52, ay=70)
    for k in range(8): put(img, us, "idle", 120 + k * 10, 160); put(img, uk, "idle", 200 + k * 10, 160, flip=True)
    d = ImageDraw.Draw(img); caption(d, "HUNDREDS OF TROOPS", after(T, at(13, 1.0)), y=12); tag(d, 192, 40, "ONE TINY ISLAND", "bad", after(T, at(13, 4.6)))
@sc(14)
def s14(img, t, T):
    d = dark(img); pigx(img, 192, 180, s=5); d = ImageDraw.Draw(img)
    d.ellipse([168, 56, 216, 66], outline=(255, 230, 100), width=2); caption(d, "ALL BECAUSE OF ONE PIG", after(T, at(14, .2)), y=12)
@sc(15)
def s15(img, t, T):
    d = sea(img, T); put_prop(img, lambda dd: warship(dd, 52, 70), 110, 74, 280, 176, ax=52, ay=70); put(img, admiral, "idle", 120, 198, s=2) if False else None
    d.rectangle([60, 150, 180, 190], fill=(120, 90, 60)); put(img, admiral, "idle", 120, 156, s=2)
    d = ImageDraw.Draw(img); bubble(d, 120, 80, "NO WAR OVER A PIG.", after(T, at(15, 3.0))); tag(d, 280, 30, "COOLER HEADS", "done", after(T, at(15, .5)))
@sc(16)
def s16(img, t, T):
    d = isl(img, T); d.line([192, 128, 192, 190], fill=(255, 255, 255), width=1)
    tent(d, 120, 156); tent(d, 150, 158); flag(d, 96, 160, "us"); tent(d, 236, 156); tent(d, 266, 158); flag(d, 290, 160, "uk")
    d = ImageDraw.Draw(img); tag(d, 120, 40, "AMERICAN CAMP", "plain", after(T, at(16, 3.0))); tag(d, 270, 40, "BRITISH CAMP", "plain", after(T, at(16, 4.6)))
    caption(d, "SHARE IT.", after(T, at(16, .5)), y=90, col=(140, 230, 120))
@sc(17)
def s17(img, t, T):
    d = farm(img, T); flag(d, 30, 176, "us"); flag(d, 340, 176, "uk")
    for k in range(4): put(img, us if k % 2 else uk, "cheer" if int(T * 2 + k) % 2 else "idle", 110 + k * 50, 198, s=2)
    d = ImageDraw.Draw(img); n = int(min(12, max(0, (T - at(17, .6)) * 5))); caption(d, f"{n} YEARS", after(T, at(17, .5)), y=12, font=F20); tag(d, 192, 50, "FRIENDLY NEIGHBORS", "done", after(T, at(17, 3.4)))
@sc(18)
def s18(img, t, T):
    d = room(img, (70, 60, 80), (90, 60, 40)); desk(d, 192, 196, 150); put(img, kaiser, "point", 0, 270, 196, s=2, flip=True)
    paperdoc(d, 170, 176, "1872"); d = ImageDraw.Draw(img); tag(d, 270, 40, "THE GERMAN KAISER", "plain", after(T, at(18, 1.6)))
    if T > at(18, 4.0): flag(d, 120, 186, "us"); tag(d, 120, 100, "ISLANDS -> USA", "done", after(T, at(18, 4.4)))
@sc(19)
def s19(img, t, T):
    d = dark(img); caption(d, "TOTAL CASUALTIES:", after(T, at(19, .2)), y=30)
    if T > at(19, 2.2): pigx(img, 192, 190, s=4, pose="dead"); d = ImageDraw.Draw(img); caption(d, "1 PIG", after(T, at(19, 2.2)), y=60, col=(255, 150, 170), font=F20)
@sc(20)
def s20(img, t, T):
    d = farm(img, T); pigx(img, 192, 200, s=3, fr=int(T * 2)); d = ImageDraw.Draw(img)
    caption(d, "FOLLOW FOR MORE", after(T, at(20, .1)), y=40); caption(d, "HISTORY'S DUMBEST MOMENTS", after(T, at(20, .6)), y=66, col=(255, 230, 150))
E.pops = [at(i, .4) for i in range(len(E.TS))]; E.thuds = [at(6, 2.6), at(19, 2.2)]
if __name__ == "__main__": run_video(E.scenes, E.DUR, argv=sys.argv)
