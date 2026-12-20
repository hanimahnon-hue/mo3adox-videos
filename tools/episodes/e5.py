import sys; from kit import *
E = Ep("e5_moon"); at = E.at; sc = E.scene
newsboy = P(dict(coat=(150, 110, 70), pants=(70, 60, 60), hat="cap", hatc=(90, 80, 70), item="paper"))
herschel = P(dict(coat=(50, 50, 70), pants=(60, 60, 70), hat=None, hair=(200, 200, 200), beard=None, item="telescope"))
herschel2 = P(dict(coat=(50, 50, 70), pants=(60, 60, 70), hat=None, hair=(200, 200, 200)))
locke = P(dict(coat=(90, 60, 50), pants=(50, 40, 40), hat=None, hair=(70, 50, 30), beard="mustache"))
clerk = P(dict(coat=(200, 200, 190), pants=(50, 50, 60), hat=None, hair=(40, 30, 30), beard="mustache"))
crowd = [P(dict(coat=c, hat=h, hatc=(40, 40, 40), dress=dr, item=it)) for c, h, dr, it in [((150, 50, 50), "top", False, "paper"), ((60, 110, 80), "bonnet", True, None), ((70, 70, 140), "bowler", False, "paper"), ((170, 140, 60), "cap", False, None), ((120, 60, 120), "bonnet", True, "paper"), ((90, 90, 90), "top", False, None)]]
def nyc(img, T, camx=0, mood="day"): return city(img, T, camx, mood)
def moonland(img, T, camx=0):
    d = ImageDraw.Draw(img); img.alpha_composite(SKIES["night"]); d = ImageDraw.Draw(img)
    for x, y, b in STARS: d.point((x, y), fill=(255, 255, 220))
    d.ellipse([290, 20, 330, 60], fill=(90, 140, 220)); d.ellipse([300, 26, 318, 40], fill=(90, 170, 90))
    d.rectangle([0, 170, W, H], fill=(170, 170, 170)); d.rectangle([0, 170, W, 172], fill=(200, 200, 200))
    for i in range(10): x = (i * 53 - camx) % (W + 30) - 15; d.ellipse([x - 12, 180 + (i % 3) * 10, x + 12, 186 + (i % 3) * 10], fill=(140, 140, 140))
    return d
def crowd_row(img, T, pose_fn=lambda k, T: "idle", n=6, y=198, x0=40, dx=58, s=2):
    for k in range(n): put(img, crowd[k % 6], pose_fn(k, T), x0 + k * dx, y, s=s)

@sc(0)
def s0(img, t, T):
    d = nyc(img, T); put(img, newsboy, "cheer" if int(T * 3) % 2 else "idle", 192, 198, s=3)
    d = ImageDraw.Draw(img); news(d, 300, 80, "LIFE ON\nTHE MOON!", after(T, 1.6), "THE SUN"); caption(d, "1835", after(T, .2), y=10, font=F20)
@sc(1)
def s1(img, t, T):
    d = nyc(img, T); crowd_row(img, T, lambda k, T: "cheer" if (int(T * 3) + k) % 2 else "shock")
    d = ImageDraw.Draw(img); caption(d, "AND PEOPLE BELIEVED IT.", after(T, at(1, .2)), y=12)
@sc(2)
def s2(img, t, T):
    d = dark(img, (50, 40, 36)); news(d, 192, 100, "THE SUN\nNEW YORK", 1, "1 CENT"); d = ImageDraw.Draw(img)
    tag(d, 100, 170, "PENNY PAPER", "plain", after(T, at(2, 1.4))); tag(d, 290, 170, "2 YEARS OLD", "plain", after(T, at(2, 3.4)))
@sc(3)
def s3(img, t, T):
    d = dark(img, (50, 40, 36))
    for k in range(int(min(6, max(0, (T - at(3, 1.0)) * 2.5)))): news(d, 60 + (k % 3) * 132, 60 + (k // 3) * 80, f"PART {k + 1}\nDISCOVERIES!", 1, "THE SUN")
    d = ImageDraw.Draw(img); caption(d, "AUG 25: SIX ARTICLES", after(T, at(3, .3)), y=8, col=(255, 230, 150)); tag(d, 192, 200, "SIR JOHN HERSCHEL", "plain", after(T, at(3, 5.0)))
def telescope(d, x, y):
    d.line([x - 20, y, x, y - 30], fill=K, width=3); d.line([x + 20, y, x, y - 30], fill=K, width=3)
    d.polygon([(x - 10, y - 26), (x + 60, y - 80), (x + 68, y - 70), (x - 2, y - 18)], fill=K); d.polygon([(x - 8, y - 26), (x + 60, y - 78), (x + 66, y - 71), (x - 2, y - 20)], fill=(170, 130, 60))
@sc(4)
def s4(img, t, T):
    d = outdoor(img, T, 0, "night", (90, 110, 70)); telescope(d, 250, 190); put(img, herschel2, "idle", 150, 196, s=2)
    d = ImageDraw.Draw(img); tag(d, 150, 60, "SOUTH AFRICA", "plain", after(T, at(4, 1.6))); tag(d, 150, 82, "REAL TELESCOPE", "done", after(T, at(4, 2.8)))
    tag(d, 270, 30, "NOTHING TO DO WITH IT", "bad", after(T, at(4, 4.4)))
@sc(5)
def s5(img, t, T):
    r = 60 + t * 10; d = space(img, T, r=int(r)); d = ImageDraw.Draw(img); caption(d, "INCREDIBLE DETAIL...", after(T, at(5, .6)), y=180)
@sc(6)
def s6(img, t, T):
    d = moonland(img, T, t * 20); d.rectangle([220, 168, W, 182], fill=(70, 120, 200))
    for k in range(5): tree(d, 30 + k * 36, 176)
    d = ImageDraw.Draw(img); tag(d, 90, 40, "FORESTS", "done", after(T, at(6, .4))); tag(d, 190, 40, "SEAS", "done", after(T, at(6, 1.4))); tag(d, 290, 40, "BEACHES", "done", after(T, at(6, 2.2)))
@sc(7)
def s7(img, t, T):
    d = moonland(img, T, t * 20)
    for k in range(3): put(img, sheep, "idle", 70 + k * 40, 196, s=2, tint=(.45, (90, 60, 40)))
    for k in range(2): put(img, unicorn, "idle", 240 + k * 60, 196, s=2, flip=k)
    d = ImageDraw.Draw(img); tag(d, 110, 50, "BISON", "done", after(T, at(7, .5))); tag(d, 270, 50, "UNICORN GOATS", "done", after(T, at(7, 1.6)))
@sc(8)
def s8(img, t, T):
    d = moonland(img, T)
    for hx in (90, 300): d.polygon([(hx - 24, 180), (hx, 150), (hx + 24, 180)], fill=K); d.polygon([(hx - 22, 179), (hx, 152), (hx + 22, 179)], fill=(150, 110, 70))
    fl = int(T * 8) % 2; d.polygon([(190, 180), (186 + fl, 168), (194, 172), (198 - fl, 166), (200, 180)], fill=(255, 170, 60))
    for k in range(3): put(img, beaver, "idle", 140 + k * 50 + (k == 1) * 10, 196, s=2, flip=k == 2)
    d = ImageDraw.Draw(img); tag(d, 192, 40, "WALKING BEAVERS", "done", after(T, at(8, .6))); tag(d, 192, 62, "WITH FIRE", "bad", after(T, at(8, 3.4)))
@sc(9)
def s9(img, t, T):
    d = dark(img); news(d, 192, 100, "PART FOUR", 1, "THE SUN"); d = ImageDraw.Draw(img); caption(d, "THE BIG ONE", after(T, at(9, 1.2)), y=160, col=(255, 120, 100), font=F20)
@sc(10)
def s10(img, t, T):
    d = moonland(img, T, t * 10)
    for k in range(5): put(img, batman, "idle", int(T * 8) + k, 60 + k * 66 + math.sin(T * 2 + k) * 10, 120 + math.sin(T * 3 + k) * 12 + (k % 2) * 30, s=2)
    d = ImageDraw.Draw(img); caption(d, "BAT-MEN.", after(T, at(10, .2)), y=10, col=(255, 120, 100), font=F20)
@sc(11)
def s11(img, t, T):
    d = nyc(img, T); crowd_row(img, T, lambda k, T: "cheer" if (int(T * 4) + k) % 2 else "carry")
    d = ImageDraw.Draw(img); counter(d, int(min(19000, max(0, (T - at(11, .4)) / 2.5 * 19000))), "COPIES SOLD!", y=10) if False else caption(d, "NEW YORK WENT CRAZY", after(T, at(11, .3)), y=12)
@sc(12)
def s12(img, t, T):
    d = nyc(img, T); d.rectangle([220, 90, 380, 176], fill=K); d.rectangle([222, 92, 380, 176], fill=(200, 180, 150)); d.rectangle([250, 96, 350, 110], fill=(40, 40, 40)); d.text((268, 99), "THE SUN", font=F8, fill=(250, 220, 120))
    for k in range(3): put(img, crowd[k * 2], "walk", int(T * 5) + k, 40 + k * 28 + t * 30, 198, s=2)
    d = ImageDraw.Draw(img); tag(d, 120, 50, "SHOW US THE ORIGINAL!", "plain", after(T, at(12, 2.6)))
@sc(13)
def s13(img, t, T):
    d = room(img, (110, 90, 70), (90, 60, 40)); desk(d, 192, 196, 160); put(img, clerk, "idle", 192, 176, s=2)
    for k in range(3): put(img, crowd[k * 2], "idle", 60 + k * 26, 196, s=2) if k == 0 else put(img, crowd[k * 2], "idle", 300 + k * 20, 196, s=2, flip=True)
    d = ImageDraw.Draw(img); bubble(d, 192, 100, "IT'S... STILL AT THE PRINTERS.", after(T, at(13, .8)))
@sc(14)
def s14(img, t, T):
    d = dark(img); news(d, 192, 90, "LIFE ON\nTHE MOON!", 1, "THE SUN"); d = ImageDraw.Draw(img)
    if T > at(14, 1.6): d.line([140, 60, 244, 120], fill=(220, 40, 40), width=4); d.line([244, 60, 140, 120], fill=(220, 40, 40), width=4)
    caption(d, "ALL MADE UP.", after(T, at(14, 1.8)), y=160, col=(255, 90, 80), font=F20)
@sc(15)
def s15(img, t, T):
    d = room(img, (80, 70, 60), (90, 60, 40)); window(d, 40, 40, 60, 50, night=True); desk(d, 200, 196, 140); put(img, locke, "idle", 200, 180, s=2)
    d = ImageDraw.Draw(img); paperdoc(d, 250, 176, "BAT-MEN", False); tag(d, 200, 40, "RICHARD ADAMS LOCKE", "plain", after(T, at(15, 1.6))); tag(d, 200, 62, "(PROBABLY)", "plain", after(T, at(15, 2.6)))
@sc(16)
def s16(img, t, T):
    d = dark(img, (50, 40, 36)); news(d, 192, 100, "IT WAS\nA HOAX.", after(T, at(16, .8)), "THE SUN"); d = ImageDraw.Draw(img); caption(d, "SEPTEMBER 16", after(T, at(16, .2)), y=14)
@sc(17)
def s17(img, t, T):
    d = nyc(img, T); crowd_row(img, T, lambda k, T: "cheer" if (int(T * 4) + k) % 2 else "laugh")
    d = ImageDraw.Draw(img); tag(d, 120, 50, "NOT EVEN MAD", "done", after(T, at(17, 1.6))); bubble(d, 270, 110, "HA HA HA!", after(T, at(17, 3.0)))
@sc(18)
def s18(img, t, T):
    d = dark(img); d.rectangle([60, 40, 324, 180], fill=(236, 230, 214)); k = ease((T - at(18, .3)) / 2)
    pts = [(70, 170)] + [(70 + i * 40 * k, 170 - i * i * 3.5 * k) for i in range(1, 7)]; d.line(pts, fill=(40, 160, 60), width=3)
    caption(d, "MORE POPULAR THAN EVER", after(T, at(18, .4)), y=186, col=(140, 230, 120))
@sc(19)
def s19(img, t, T):
    d = outdoor(img, T, 0, "night", (90, 110, 70)); telescope(d, 280, 190); put(img, herschel2, "laugh", 140, 196, s=3)
    d = ImageDraw.Draw(img); bubble(d, 140, 80, "A PITY IT ISN'T TRUE!", after(T, at(19, 2.0)))
@sc(20)
def s20(img, t, T):
    d = dark(img, (20, 24, 50)); put(img, batman, "idle", int(T * 6), 192, 170 + math.sin(T * 3) * 6, s=4)
    d = ImageDraw.Draw(img); caption(d, "VIRAL FAKE NEWS", after(T, at(20, .3)), y=12); tag(d, 192, 196, "STARRING: BAT-MEN", "bad", after(T, at(20, 2.4)))
@sc(21)
def s21(img, t, T):
    d = space(img, T); put(img, batman, "idle", int(T * 6), 150 + t * 20, 120, s=2)
    d = ImageDraw.Draw(img); caption(d, "FOLLOW FOR MORE", after(T, at(21, .1)), y=160); caption(d, "HISTORY'S DUMBEST MOMENTS", after(T, at(21, .6)), y=184, col=(255, 230, 150))
E.pops = [at(i, .4) for i in range(len(E.TS))]; E.thuds = [at(10, .2), at(14, 1.8)]
if __name__ == "__main__": run_video(E.scenes, E.DUR, argv=sys.argv)
