import sys; from kit import *
E = Ep("e2_eiffel"); at = E.at; sc = E.scene
lustig = P(dict(coat=(36, 36, 46), pants=(30, 30, 36), hat="top", hatc=(24, 24, 30), beard="mustache", item="cane", hair=(40, 30, 26)))
poisson = P(dict(coat=(130, 90, 60), pants=(80, 60, 44), hat="bowler", hatc=(70, 50, 36), hair=(90, 60, 40)))
dealer = [P(dict(coat=c, pants=(60, 56, 60), hat="bowler", hatc=(50, 46, 50), beard=b)) for c, b in [((90, 100, 80), None), ((110, 70, 70), "mustache"), ((70, 80, 110), True), ((120, 110, 80), None), ((80, 60, 90), "mustache")]]
cop = P(dict(coat=(40, 50, 100), pants=(30, 34, 60), hat="cap", hatc=(30, 36, 70)))
def paris(img, T, camx=0, mood="day", tower=True, th=150, tx=300):
    d = city(img, T, camx, mood)
    if tower: eiffel(d, tx - camx * .2, 176, th)
    return ImageDraw.Draw(img)

@sc(0)
def s0(img, t, T):
    d = paris(img, T, 0, th=160, tx=192); put(img, lustig, "idle", 0, 120, 196, s=2); d = ImageDraw.Draw(img)
    caption(d, "1925", after(T, 0.2), y=10, font=F20); tag(d, 270, 70, "SOLD!", "done", after(T, 1.8))
@sc(1)
def s1(img, t, T):
    d = paris(img, T, 0, th=160, tx=192); put(img, lustig, "point", 0, 120, 196, s=2); d = ImageDraw.Draw(img)
    caption(d, "THEN HE SOLD IT AGAIN.", after(T, at(1, .2)), y=10, col=(255, 120, 100)); tag(d, 270, 70, "SOLD! x2", "done", after(T, at(1, .6)))
@sc(2)
def s2(img, t, T):
    d = room(img, (60, 40, 50), (90, 50, 40)); put(img, lustig, "idle", 0, 192, 190, s=3); d = ImageDraw.Draw(img)
    tag(d, 192, 30, "VICTOR LUSTIG", "plain", after(T, at(2, .8))); tag(d, 192, 52, "CON MAN", "bad", after(T, at(2, 3.4)))
@sc(3)
def s3(img, t, T):
    d = dark(img); d.rectangle([60, 40, 324, 180], fill=(60, 60, 70))
    for k in range(0, 140, 14): d.line([60, 40 + k, 324, 40 + k], fill=(80, 80, 90))
    put(img, lustig, "idle", 0, 192, 178, s=3); d = ImageDraw.Draw(img)
    n = int(min(40, max(0, (T - at(3, .6)) / 2 * 40))); caption(d, f"{n}+ ARRESTS", after(T, at(3, .5)), y=10, font=F20)
@sc(4)
def s4(img, t, T):
    d = room(img, (110, 80, 60), (90, 60, 40)); window(d, 40, 40, 80, 60); desk(d, 230, 186, 140)
    put(img, lustig, "idle", 0, 280, 186, s=2, flip=True); d = ImageDraw.Draw(img)
    news(d, 190, 90, "EIFFEL TOWER\nRUSTING!", after(T, at(4, 1.6))); tag(d, 190, 150, "REPAIRS: $$$", "bad", after(T, at(4, 4.2)))
@sc(5)
def s5(img, t, T):
    d = paris(img, T, t * 10, th=150, tx=192)
    for k in range(3): put(img, P(dict(coat=[(150, 60, 60), (60, 120, 90), (90, 70, 130)][k], hat=["bowler", "bonnet", "cap"][k], dress=k == 1)), "point", 0, 70 + k * 40, 196, flip=False)
    d = ImageDraw.Draw(img); bubble(d, 110, 150, "SO UGLY!", after(T, at(5, .6)))
@sc(6)
def s6(img, t, T):
    d = room(img, (110, 80, 60), (90, 60, 40)); put(img, lustig, "idle", 0, 192, 190, s=3); d = ImageDraw.Draw(img)
    if T > at(6, .5):
        d.ellipse([214, 40, 234, 60], fill=(255, 230, 100)); d.rectangle([220, 60, 228, 66], fill=(150, 150, 150))
        for k in range(8): a = k * .785; d.line([224 + 14 * math.cos(a), 50 + 14 * math.sin(a), 224 + 18 * math.cos(a), 50 + 18 * math.sin(a)], fill=(255, 230, 100))
    caption(d, "AN IDEA.", after(T, at(6, .4)), y=10)
@sc(7)
def s7(img, t, T):
    if t < 2.4:
        d = room(img, (80, 60, 70), (90, 60, 40)); desk(d, 192, 196, 200); paperdoc(d, 160, 170, "GOVT"); paperdoc(d, 230, 172, "TOP SECRET")
        put(img, lustig, "idle", 0, 300, 196, s=2, flip=True); d = ImageDraw.Draw(img); tag(d, 192, 40, "FORGED PAPERS", "bad", after(T, at(7, .5)))
    else:
        d = city(img, T, 0); d.rectangle([90, 60, 294, 176], fill=K); d.rectangle([92, 62, 292, 176], fill=(236, 226, 200))
        for x in range(104, 290, 30): d.rectangle([x, 80, x + 14, 110], fill=(70, 80, 100)); d.rectangle([x, 130, x + 14, 160], fill=(70, 80, 100))
        d.rectangle([150, 64, 234, 76], fill=(160, 40, 50)); d.text((158, 66), "GRAND HOTEL", font=F8, fill=(250, 230, 160))
        for k in range(6): put(img, dealer[k % 5], "walk", int(T * 5) + k, 40 + k * 22 + t * 8, 196)
        d = ImageDraw.Draw(img); tag(d, 300, 40, "6 SCRAP DEALERS", "plain", after(T, at(7, 2.6)))
@sc(8)
def s8(img, t, T):
    d = room(img, (120, 40, 50), (110, 70, 40)); desk(d, 192, 196, 220)
    put(img, lustig, "point", 0, 80, 194, s=2)
    for k in range(5): put(img, dealer[k], "idle", 160 + k * 40, 196, flip=True)
    d = ImageDraw.Draw(img); bubble(d, 80, 120, "I WORK FOR THE GOVERNMENT.", after(T, at(8, .5)))
    tag(d, 260, 40, "TOWER -> SCRAP", "bad", after(T, at(8, 3.5)))
@sc(9)
def s9(img, t, T):
    d = dark(img); eiffel(d, 192, 200, 170, (150, 110, 80)); d = ImageDraw.Draw(img)
    counter(d, int(min(7000, max(0, (T - at(9, .2)) / 1.6 * 7000))), "TONS OF IRON", y=10)
    tag(d, 300, 140, "TOP SECRET", "lock", after(T, at(9, 2.6))); bubble(d, 100, 150, "SHHH!", after(T, at(9, 3.4)))
@sc(10)
def s10(img, t, T):
    camx = t * 40; d = paris(img, T, camx, tx=330, th=170)
    put_prop(img, lambda dd: limo(dd, 34, 24, int(T * 4)), 70, 28, 120, 200, s=2, ax=34, ay=24)
    d = ImageDraw.Draw(img); tag(d, 120, 110, "RENTED LIMOUSINE", "done", after(T, at(10, 1.4))); tag(d, 300, 40, "VIP TOUR", "done", after(T, at(10, 3.4)))
@sc(11)
def s11(img, t, T):
    d = room(img, (120, 40, 50), (110, 70, 40))
    for k in range(4): put(img, dealer[k], "idle", 40 + k * 30, 194, tint=(.55, (60, 50, 60)))
    put(img, poisson, "idle", 260, 194, s=2) if False else put(img, poisson, "idle", 0, 260, 194, s=2)
    d = ImageDraw.Draw(img); d.ellipse([224, 60, 296, 200], outline=(255, 214, 70), width=2)
    tag(d, 260, 40, "ANDRE POISSON", "plain", after(T, at(11, 3.0))); tag(d, 130, 60, "WANTS TO BE A BIG SHOT", "done", after(T, at(11, 5.8)))
@sc(12)
def s12(img, t, T):
    d = room(img, (80, 60, 70), (90, 60, 40)); put(img, lustig, "idle", 0, 120, 196, s=2); put(img, poisson, "idle", 0, 260, 196, s=2, flip=True)
    d = ImageDraw.Draw(img); bubble(d, 260, 110, "HMM... WHY SO SECRET?", after(T, at(12, .8)))
@sc(13)
def s13(img, t, T):
    d = room(img, (80, 60, 70), (90, 60, 40)); put(img, lustig, "idle", 0, 120, 196, s=2); put(img, poisson, "idle", 0, 260, 196, s=2, flip=True)
    d = ImageDraw.Draw(img); bubble(d, 120, 110, "MY SALARY IS SO SMALL...", after(T, at(13, .6)))
@sc(14)
def s14(img, t, T):
    d = room(img, (80, 60, 70), (90, 60, 40)); put(img, lustig, "point", 0, 120, 196, s=2); put(img, poisson, "shock", 0, 260, 196, s=2, flip=True)
    d = ImageDraw.Draw(img); caption(d, "A BRIBE.", after(T, at(14, .6)), y=12, col=(255, 120, 100), font=F20)
@sc(15)
def s15(img, t, T):
    d = room(img, (80, 60, 70), (90, 60, 40)); put(img, lustig, "idle", 0, 120, 196, s=2); put(img, poisson, "cheer", 0, 260, 196, s=2, flip=True)
    d = ImageDraw.Draw(img); bubble(d, 260, 110, "HE MUST BE REAL!", after(T, at(15, 2.2))); tag(d, 192, 30, "BRIBE = LEGIT??", "bad", after(T, at(15, 3.4)))
@sc(16)
def s16(img, t, T):
    d = room(img, (80, 60, 70), (90, 60, 40)); desk(d, 192, 196, 160); put(img, lustig, "idle", 0, 100, 196, s=2); put(img, poisson, "carry", 0, 280, 196, s=2, flip=True)
    d = ImageDraw.Draw(img); coins(d, 180, 170, 3); coins(d, 205, 170, int(min(4, max(0, (T - at(16, 1.6)) * 3))))
    tag(d, 192, 40, "TOWER: PAID", "done", after(T, at(16, .6))); tag(d, 192, 62, "BRIBE: PAID", "done", after(T, at(16, 1.8)))
@sc(17)
def s17(img, t, T):
    camx = t * 140; d = outdoor(img, T, camx, ground=GRASS_C); put(img, lustig, "run", int(T * 10), 150, 196, s=2)
    d = ImageDraw.Draw(img); coins(d, 172, 160, 2); tag(d, 300, 40, "-> AUSTRIA", "plain", after(T, at(17, .8)))
@sc(18)
def s18(img, t, T):
    d = room(img, (60, 70, 90), (80, 60, 40)); put(img, poisson, "idle", 0, 192, 196, s=3, tint=(.8, (80, 40, 60)))
    d = ImageDraw.Draw(img); d.rectangle([180, 120, 204, 124], fill=(230, 120, 120))
    tag(d, 192, 30, "TOO EMBARRASSED", "bad", after(T, at(18, 1.0))); tag(d, 192, 52, "NO POLICE", "lock", after(T, at(18, 2.4)))
@sc(19)
def s19(img, t, T):
    d = paris(img, T, 0, th=160, tx=300); put(img, lustig, "walk", int(T * 5), 40 + t * 30, 196, s=2)
    d = ImageDraw.Draw(img); caption(d, "6 MONTHS LATER...", after(T, at(19, .2)), y=10); tag(d, 192, 40, "SAME TRICK. AGAIN.", "bad", after(T, at(19, 3.6)))
@sc(20)
def s20(img, t, T):
    d = room(img, (120, 40, 50), (110, 70, 40)); desk(d, 192, 196, 220); put(img, lustig, "point", 0, 80, 194, s=2)
    for k in range(5): put(img, dealer[(k + 2) % 5], "idle", 160 + k * 40, 196, flip=True)
    d = ImageDraw.Draw(img); tag(d, 120, 30, "NEW DEALERS", "plain", after(T, at(20, .2))); tag(d, 192, 52, "SAME STORY", "plain", after(T, at(20, 1.0))); tag(d, 270, 74, "SAME FAKE PAPERS", "plain", after(T, at(20, 1.8)))
@sc(21)
def s21(img, t, T):
    if t < 2.0:
        d = city(img, T, 0); put(img, dealer[3], "point", 0, 150, 196, s=2); put(img, cop, "shock", 0, 250, 196, s=2, flip=True)
        d = ImageDraw.Draw(img); bubble(d, 150, 110, "I'VE BEEN SCAMMED!", after(T, at(21, .4)))
    else:
        d = dark(img); news(d, 120, 110, "EIFFEL TOWER\nSOLD BY CON MAN!", after(T, at(21, 2.0))); news(d, 270, 120, "SCANDAL\nIN PARIS", after(T, at(21, 3.0)), "LE MATIN")
@sc(22)
def s22(img, t, T):
    d = sea(img, T, t * 30); d.polygon([(110, 150), (270, 150), (250, 168), (130, 168)], fill=K); d.polygon([(112, 151), (268, 151), (249, 166), (131, 166)], fill=(200, 60, 50))
    R(d, 150, 120, 230, 150, (236, 230, 214)); d.rectangle([180, 96, 192, 120], fill=(40, 40, 40)); d.rectangle([180, 96, 192, 100], fill=(200, 60, 50))
    put(img, lustig, "cheer", int(T), 160, 150); d = ImageDraw.Draw(img); tag(d, 192, 40, "-> AMERICA", "plain", after(T, at(22, .8)))
@sc(23)
def s23(img, t, T):
    d = paris(img, T, t * 5, mood="dawn", th=180, tx=192)
    for k in range(6): put(img, P(dict(coat=[(200, 80, 60), (60, 120, 180), (240, 200, 70), (90, 160, 90), (180, 90, 160), (230, 230, 230)][k], hat=["cap", None, "straw", None, "bonnet", None][k])), "cheer" if k % 2 else "point", 0, 40 + k * 60, 198)
    d = ImageDraw.Draw(img); tag(d, 192, 30, "STILL STANDING", "done", after(T, at(23, 1.6))); tag(d, 192, 52, "MOST VISITED", "done", after(T, at(23, 4.0)))
@sc(24)
def s24(img, t, T):
    d = paris(img, T, 0, th=170, tx=192); d = ImageDraw.Draw(img)
    caption(d, "SOLD FOR SCRAP.", after(T, at(24, .3)), y=10); caption(d, "TWICE.", after(T, at(24, 2.2)), y=34, col=(255, 90, 80), font=F20)
@sc(25)
def s25(img, t, T):
    d = paris(img, T, t * 20, mood="dawn", th=160, tx=300); put(img, lustig, "idle", 0, 100, 198, s=2)
    d = ImageDraw.Draw(img); caption(d, "FOLLOW FOR MORE", after(T, at(25, .1)), y=40); caption(d, "HISTORY'S DUMBEST MOMENTS", after(T, at(25, .6)), y=66, col=(255, 230, 150))
E.pops = [at(i, .4) for i in range(len(E.TS))]
if __name__ == "__main__":
    if sys.argv[1:2] == ["stills"]: run_video(E.scenes, E.DUR, argv=sys.argv)
    else: run_video(E.scenes, E.DUR, argv=["x"], out_dir="e2_eiffel/frames")
