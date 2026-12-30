"""News specs 2026-12-30. usage: python3 news_specs.py sents|scene SLUG"""
import json, sys, os
HERE = os.path.abspath("work"); GEO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def C(lon, lat, span): return {"lon": lon, "lat": lat, "span": span}
def R(names, color="orange", label=None, t0=0.1, **kw):
    e = {"type": "region", "names": names, "color": color, "t0": t0}
    if label: e["label"] = label
    e.update(kw); return e
def S(names, color="orange", label=None, t0=0.1, **kw): e = R(names, color, label, t0, **kw); e["set"] = "states"; return e
def P(lon, lat, label, t0=0.3, color="yellow", **kw): e = {"type": "pin", "lon": lon, "lat": lat, "label": label, "color": color, "t0": t0}; e.update(kw); return e
def D(lon, lat, label, t0=0.3, **kw): e = {"type": "dot", "lon": lon, "lat": lat, "label": label, "t0": t0}; e.update(kw); return e
def PATH(pts, t0=0.3, dur=1.5, color="yellow", dashed=True): return {"type": "path", "points": pts, "t0": t0, "dur": dur, "color": color, "dashed": dashed}
def CAP(text, t0=0.1): return {"type": "caption", "text": text, "t0": t0}
def TIT(text, t0=0.3, y=330): return {"type": "title", "text": text, "t0": t0, "y": y}
def NUM(text, t0=0.3, y=1250, size=130, color="yellow"): return {"type": "number", "text": text, "t0": t0, "y": y, "size": size, "color": color}
def CARD(lines, t0=0.2, **kw): e = {"type": "card", "lines": lines, "t0": t0, "y": 600, "gap": 150, "size": 100, "stagger": 0.8}; e.update(kw); return e
FOLLOW = TIT("FOLLOW FOR MORE MAPS", 0.8)
SPECS = {}
FOLLOW = TIT("FOLLOW FOR MORE MAPS", 0.6)
US = C(-96, 38, 56)
ALLX = lambda c, t0=0, s="tint": S([n for n in json.load(open(GEO + "/data/us_states.json")) if n not in ("Alaska", "Hawaii")], c, None, t0, style=s)
def L(label, lon, lat, t0=0.1, **kw): return R([], "white", label, t0, labelAt=[lon, lat], **kw)

GU, NMI, NY, PR, VI, HI, AS, WK = (144.78, 13.45), (145.75, 15.2), (-74, 40.7), (-66.4, 18.2), (-64.8, 18.0), (-157.5, 20.6), (-170.7, -14.3), (166.6, 19.3)
SPECS["newyear_first"] = [
 ("Where in America does 2027 start first?", C(-150, 25, 150), C(-140, 25, 130), [TIT("WHERE IN AMERICA DOES 2027 START FIRST?", 0.05), R(["United States of America"], "blue", None, 0.3, style="tint"), CAP("*2027* starts where first?")]),
 ("It's not New York.", C(-80, 40, 34), C(-75, 41, 20), [S(["New York"], "red", "NEW YORK", 0.05, labelAt=[-75.3, 43.0]), P(*NY, "TIMES SQUARE", 0.3), NUM("NOPE", 0.5, y=1300, size=160, color="red"), CAP("not *New York*")]),
 ("It's Guam, a US island out in the Pacific.", C(170, 20, 120), C(145, 14, 34), [D(*GU, "GUAM (USA)", 0.4, labelDy=70), NUM("GUAM", 1.0, y=1300, size=170), CAP("it's *Guam*, in the Pacific")]),
 ("When midnight hits Guam, it's only nine in the morning in New York, on December 31st.", C(-144, 26, 185), C(-144, 26, 178), [D(*GU, "MIDNIGHT", 0.2, labelDy=70, labelDx=60), D(*NY, "9 AM, DEC 31", 1.6, labelDy=70, labelDx=-60), PATH([(-215.2, 13.45), (-190, 30), (-150, 42), (-110, 45), (-74, 40.7)], 0.8, 1.6), CAP("*15 hours* ahead of New York")]),
 ("The Northern Mariana Islands, right next door, celebrate at the same moment.", C(145.5, 15, 24), C(145.5, 15.5, 14), [D(*GU, "GUAM", 0, labelDy=70), D(*NMI, "SAIPAN", 0.4, labelDy=-60), L("NORTHERN MARIANA ISLANDS", 145.6, 18.0, 0.6), CAP("the *Northern Marianas* too")]),
 ("Tiny Wake Island is even earlier, but nobody lives there permanently.", C(155, 17, 50), C(155.5, 17, 40), [D(*GU, "GUAM", 0, labelDy=70), D(*WK, "WAKE ISLAND", 0.3, labelDy=70), CAP("*Wake Island*: no permanent residents")]),
 ("Then Puerto Rico and the US Virgin Islands, one hour before New York.", C(-72, 26, 40), C(-67.5, 20, 16), [D(*PR, "PUERTO RICO", 0.2, labelDy=-60, labelDx=-60), D(*VI, "US VIRGIN ISLANDS", 1.2, labelDy=75), NUM("1 HOUR BEFORE NYC", 2.2, y=1300, size=110), CAP("then *Puerto Rico* and the *USVI*")]),
 ("Hawaii is the last state, five hours after New York.", C(-120, 32, 90), C(-157.5, 21, 22), [S(["Hawaii"], "orange", None, 0.1), L("HAWAII", -157.5, 23.6, 0.3), NUM("+5 HOURS", 1.2, y=1300, size=150), CAP("last *state*: Hawaii")]),
 ("And American Samoa? Midnight there is six a.m. in New York, on January first.", C(-165, 5, 60), C(-170, -12, 30), [D(*AS, "AMERICAN SAMOA", 0.2, labelDy=70), NUM("6 AM IN NYC", 1.6, y=1300, size=140), CAP("*American Samoa* is last")]),
 ("That's 21 hours after Guam. Where will you be at midnight?", C(-190, 5, 70), C(-190, 3, 80), [D(*GU, "FIRST", 0, labelDy=70, color="green"), D(*AS, "LAST", 0.2, labelDy=70, color="red"), PATH([(-215.2, 13.45), (-195, 6), (-170.7, -14.3)], 0.2, 1.0), NUM("21 HOURS APART", 0.6, y=1300, size=120), FOLLOW, CAP("where will *you* be?")]),
]

EAST = "Maine,New Hampshire,Vermont,Massachusetts,Rhode Island,Connecticut,New York,New Jersey,Pennsylvania,Delaware,Maryland,District of Columbia,Virginia,West Virginia,North Carolina,South Carolina,Georgia,Florida,Alabama,Mississippi,Tennessee,Kentucky,Ohio,Indiana,Michigan,Illinois,Wisconsin,Minnesota,Iowa,Missouri,Arkansas,Louisiana,North Dakota,South Dakota,Nebraska,Kansas,Oklahoma".split(",")
WESTG = "Washington,Oregon,California,Nevada,Idaho,Montana,Wyoming,Utah,Colorado,Arizona,New Mexico".split(",")
GE = lambda t0=0, lab=None, s="solid": S(EAST, "blue", lab, t0, style=s, labelAt=[-84.5, 38.5])
GW = lambda t0=0, lab=None, s="solid": S(WESTG, "green", lab, t0, style=s, labelAt=[-113.5, 41])
TX = lambda t0=0, lab=None, s="solid": S(["Texas"], "orange", lab, t0, style=s, labelAt=[-99, 31.2])
SPECS["texas_grid"] = [
 ("Why does Texas have its own power grid?", C(-98, 36, 50), C(-99, 32, 24), [TX(0.2, None, "glow"), TIT("WHY DOES TEXAS HAVE ITS OWN POWER GRID?", 0.05), CAP("its *own* power grid?")]),
 ("The lower 48 states run on three big grids.", US, C(-96, 38, 54), [ALLX("yellow", 0.1), NUM("3 GRIDS", 0.6, y=1300, size=170), CAP("the lower 48 run on *three grids*")]),
 ("One covers the East, and one covers the West.", C(-96, 38, 54), C(-96, 38, 56), [GE(0.3, "EASTERN GRID"), GW(1.5, "WESTERN GRID"), CAP("one *East*, one *West* (roughly)")]),
 ("The third covers most of Texas, and nothing else.", C(-96, 37, 52), C(-99, 32, 26), [GE(0, None, "tint"), GW(0, None, "tint"), TX(0.2, "TEXAS GRID"), CAP("and one for most of *Texas*")]),
 ("In 1935, a new law let Washington regulate power sold across state lines.", C(-90, 36, 44), C(-88, 36, 40), [TX(0, None, "tint"), P(-77.04, 38.9, "WASHINGTON, D.C.", 0.4), NUM("1935", 0.3, y=1300, size=190), CAP("a *federal law* on electricity")]),
 ("So Texas utilities kept their power inside Texas.", C(-99, 32, 26), C(-99, 31.5, 19), [TX(0, None, "glow"), NUM("STAY IN TEXAS", 0.6, y=1330, size=130), CAP("mostly outside *federal rules*")]),
 ("But not every corner is on it. El Paso, the upper Panhandle and part of East Texas use other grids.", C(-99.5, 31.8, 18), C(-99.5, 31.8, 17), [TX(0), P(-106.45, 31.76, "EL PASO", 1.7, "blue", labelDx=70), P(-101.8, 35.9, "PANHANDLE", 2.6, "blue"), P(-94.4, 31.9, "EAST TEXAS", 3.8, "blue", labelDx=-60), CAP("*not all* of Texas is on it")]),
 ("This week, the power grid is a top search in America.", US, C(-96, 39, 54), [GE(0, None, "tint"), GW(0, None, "tint"), TX(0, None, "tint"), NUM("500K+ SEARCHES", 0.5, y=1300, size=120), CAP("trending on *Google*, Dec 30")]),
 ("Federal orders are keeping six power plants in five states available for winter.", C(-98, 40, 54), C(-98, 41, 52), [S(["Washington", "Colorado", "Minnesota", "Indiana", "Tennessee"], "yellow", None, 0.3), L("WA", -120.5, 47.4, .5), L("CO", -105.5, 39, .6), L("MN", -94.5, 46, .7), L("IN", -86.3, 40, .8), L("TN", -86.5, 35.8, .9), NUM("6 PLANTS", 1.6, y=1300, size=150), CAP("*six plants* kept on standby")]),
 ("Which grid powers your home? Follow for more maps.", US, C(-96, 38, 52), [GE(0, "EAST"), GW(0, "WEST"), TX(0, "TEXAS"), FOLLOW, CAP("which grid is *yours*?")]),
]

CA = lambda t0=0, s="tint", lab=None: S(["California"], "orange", lab, t0, style=s, labelAt=[-119.8, 37.0])
AR1 = [(-158, 20), (-148, 24), (-138, 29), (-130, 33.5), (-122.5, 37.6)]
def RIV(t0=0, d=1.6): return [dict(PATH(AR1, t0, d, "blue", False), width=70), dict(PATH(AR1, t0 + .1, d, "teal", False), width=38), dict(PATH(AR1, t0 + .2, d, "white", True), width=6)]
MIS = [(-95.2, 47.2), (-93.2, 45), (-91.2, 43.5), (-90.2, 41.5), (-91.2, 40), (-90.2, 38.6), (-89.2, 37), (-90, 35.1), (-91.1, 33.4), (-91.4, 31.5), (-90.1, 29.95), (-89.3, 29.1)]
SPECS["sky_river"] = [
 ("Can a river flow through the sky?", C(-140, 28, 60), C(-136, 30, 50), [*RIV(0.3, 2.0), CA(0.2), TIT("CAN A RIVER FLOW THROUGH THE SKY?", 0.05), CAP("a *river* in the *sky*?")]),
 ("This week, one is soaking California.", C(-128, 35, 34), C(-122, 37, 20), [CA(0.1, "solid", "CALIFORNIA"), *RIV(0, 0.6), P(-122.42, 37.77, "SAN FRANCISCO", 0.8, labelDy=-120), CAP("one is over *California* now")]),
 ("It's called an atmospheric river: a long, narrow band of water vapor.", C(-140, 28, 50), C(-138, 29, 46), [CA(0), *RIV(0, 1.6), L("ATMOSPHERIC RIVER", -141, 32.5, 0.6), CAP("a narrow band of *water vapor*")]),
 ("An average one carries about as much water as the Mississippi at its mouth.", C(-92, 38, 34), C(-90.5, 33, 22), [dict(PATH(MIS, 0.1, 1.8, "blue", False), width=22), D(-89.3, 29.1, "MISSISSIPPI MOUTH", 1.8, labelDy=70), NUM("= 1 MISSISSIPPI", 2.2, y=1390, size=100), CAP("as much as the *Mississippi*")]),
 ("The strongest can carry up to fifteen times that.", C(-140, 28, 50), C(-134, 31, 40), [CA(0), *RIV(0, 0.4), NUM("UP TO 15x", 0.7, y=1300, size=190), CAP("the strongest: up to *15x*")]),
 ("Some start near Hawaii. That's the Pineapple Express.", C(-152, 23, 34), C(-150, 24, 40), [S(["Hawaii"], "yellow", None, 0.1), L("HAWAII", -157.2, 18.0, 0.2), *RIV(0.6, 1.8), CAP("the *Pineapple Express*")]),
 ("When it hits the mountains, the air rises, cools, and drops rain and snow.", C(-121, 38, 14), C(-120, 38.3, 10), [CA(0), R([], "white", "SIERRA NEVADA", 0.8, poly=[[-121.6, 40.2], [-120.7, 40.1], [-119.6, 38.7], [-118.2, 36.4], [-118.3, 35.6], [-119.0, 36.0], [-120.0, 37.6], [-121.0, 39.2], [-121.6, 40.2]], labelAt=[-119.7, 37.9]), dict(PATH([(-125.5, 36.4), (-121.0, 38.2)], 0.1, 0.9, "teal", False), width=50), CAP("mountains squeeze out *rain & snow*")]),
 ("Forecasters expect this storm to push into Nevada and Arizona next.", C(-118, 37, 24), C(-114.5, 36, 22), [CA(0), S(["Nevada"], "blue", "NEVADA", 1.6, labelAt=[-116.8, 39.4]), S(["Arizona"], "teal", "ARIZONA", 2.2, labelAt=[-111.7, 34.4]), CAP("next: *Nevada* and *Arizona*")]),
 ("Have you ever been under one? Follow for more maps.", C(-140, 29, 56), C(-137, 30, 48), [CA(0, "solid"), *RIV(0, 0.8), FOLLOW, CAP("ever been *under one*?")]),
]

SPECS["fastest_state"] = [
 ("Which state is growing the fastest right now?", US, C(-96, 38, 52), [ALLX("yellow", 0.3), TIT("WHICH STATE IS GROWING THE FASTEST?", 0.05), CAP("growing the *fastest*?")]),
 ("It's not Texas, and it's not Florida.", C(-92, 31, 34), C(-91, 30.5, 30), [S(["Texas"], "red", "TEXAS", 0.3, labelAt=[-99, 31.2]), S(["Florida"], "red", "FLORIDA", 1.2, labelAt=[-81.8, 28.4]), NUM("NOPE", 1.6, y=1300, size=160, color="red"), CAP("not *Texas*, not *Florida*")]),
 ("It's Idaho, up one point four percent in a year.", C(-112, 43, 30), C(-114.3, 45, 15), [S(["Idaho"], "orange", "IDAHO", 0.1, style="glow", labelAt=[-114.4, 43.6]), NUM("+1.4%", 1.0, y=1330, size=190), CAP("*Idaho*: number one")]),
 ("South Carolina is second, then North Carolina and Utah.", C(-96, 37, 50), C(-95, 37, 48), [S(["Idaho"], "orange", "#1", 0, labelAt=[-114.4, 43.6]), S(["South Carolina"], "green", "#2", 0.3, labelAt=[-80.8, 33.3]), S(["North Carolina"], "teal", "#3", 1.4, labelAt=[-78.8, 36.0]), S(["Utah"], "blue", "#4", 2.2, labelAt=[-111.6, 39.3]), CAP("the *top four*, by percent")]),
 ("Texas still added the most people: about a hundred eighty-eight thousand.", C(-98, 33, 34), C(-99, 31.5, 22), [S(["Texas"], "green", "TEXAS", 0.1, labelAt=[-99, 31.2]), NUM("+188,000", 1.4, y=1310, size=170, color="green"), CAP("*Texas* added the *most people*")]),
 ("But California lost about a hundred twenty-nine thousand.", C(-116, 38, 28), C(-119.5, 37.5, 19), [S(["California"], "red", "CALIFORNIA", 0.1, labelAt=[-119.8, 37.0]), NUM("-129,000", 1.0, y=1320, size=170, color="red"), CAP("*California* lost the most")]),
 ("New York and Illinois shrank too.", C(-82, 41, 28), C(-82, 41, 25), [S(["New York"], "red", "NY -48,000", 0.1, labelAt=[-75.3, 43.0]), S(["Illinois"], "red", "IL -29,000", 0.7, labelAt=[-89.2, 40.0]), CAP("*New York* and *Illinois* too")]),
 ("And the whole country? It grew by less than two tenths of one percent.", US, C(-96, 38, 54), [R(["United States of America"], "blue", None, 0.1, style="tint"), NUM("ABOUT +0.15%", 1.2, y=1300, size=140), CAP("*USA*, July 2025 to July 2026")]),
 ("Is your state growing? Follow for more maps.", US, C(-96, 38, 52), [S(["Idaho", "South Carolina", "North Carolina", "Utah", "Texas"], "green", None, 0), S(["California", "New York", "Illinois"], "red", None, 0), FOLLOW, CAP("is *your state* growing?")]),
]

DIP = [(-112, 61.8), (-104, 61.2), (-97, 59.6), (-90, 58.0), (-88.5, 54.6), (-78, 55.2), (-77, 59.2), (-90, 58.0)]
SPECS["first_meteors"] = [
 ("Where can you see the first shooting stars of 2027?", C(-60, 42, 130), C(-60, 42, 115), [TIT("WHERE CAN YOU SEE THE FIRST SHOOTING STARS OF 2027?", 0.05), *[dict(PATH([(x, y), (x + 9, y - 6)], t, .5, "white", False), width=7) for x, y, t in [(-110, 60, .4), (-80, 45, .8), (-40, 55, 1.2), (-95, 32, 1.6), (-20, 40, 2.0)]], CAP("the *first meteor shower* of 2027")]),
 ("The Quadrantids peak on the night of January third.", US, C(-96, 39, 54), [R(["United States of America"], "blue", None, 0.1, style="tint"), NUM("JAN 3 - 4", 0.6, y=1300, size=180), CAP("the *Quadrantids*")]),
 ("This time, Europe gets the best seats.", C(-20, 48, 80), C(12, 50, 46), [R(["@eu_core"], "green", None, 0.2), NUM("BEST VIEW", 1.0, y=1330, size=150, color="green"), CAP("*Europe* gets the best view")]),
 ("In America, the peak comes at ten twenty-five p.m. Eastern, while the shower is still low in the sky.", C(-88, 41, 40), C(-84, 41, 34), [R(["United States of America"], "orange", None, 0.1, style="tint"), P(*NY, "NEW YORK", 0.6), NUM("10:25 PM ET", 1.4, y=1330, size=150), CAP("still *low* in the sky")]),
 ("So wait until after midnight, and keep watching until dawn.", US, C(-96, 40, 54), [R(["United States of America"], "purple", None, 0.1, style="tint"), NUM("MIDNIGHT TO DAWN", 0.7, y=1300, size=125), CAP("best on *January 4*, before dawn")]),
 ("The farther north you are, the better.", C(-98, 42, 58), C(-98, 45, 54), [ALLX("blue", 0), S(["Washington", "Idaho", "Montana", "North Dakota", "Minnesota", "Wisconsin", "Michigan", "Maine", "Vermont", "New Hampshire", "New York"], "yellow", None, 0.3), CAP("*farther north* is better")]),
 ("Look northeast, near the handle of the Big Dipper.", C(-94, 54, 60), C(-94, 54, 56), [dict(PATH(DIP, 0.2, 1.8, "white", False), width=6), *[D(x, y, "", 0.2 + i * .22) for i, (x, y) in enumerate(DIP[:7])], L("BIG DIPPER", -84, 62.2, 1.4), CAP("near the *Big Dipper*")]),
 ("Twenty-five an hour is typical in a dark sky, but Americans may see fewer this year.", US, C(-96, 39, 52), [R(["United States of America"], "blue", None, 0, style="tint"), NUM("~25 AN HOUR", 0.4, y=1300, size=150), CAP("typical, in a *dark sky*")]),
 ("The moon will be just a thin crescent, so that helps. Will you stay up? Follow for more maps.", C(-96, 42, 70), C(-96, 42, 64), [R(["United States of America"], "purple", None, 0, style="tint"), *[dict(PATH([(x, y), (x + 8, y - 5)], t, .5, "white", False), width=7) for x, y, t in [(-120, 55, .4), (-85, 48, 1.0), (-105, 36, 1.8), (-90, 58, 2.6)]], TIT("FOLLOW FOR MORE MAPS", 2.6), CAP("will you *stay up*?")]),
]

if __name__ == "__main__":
    mode, slug = sys.argv[1], sys.argv[2]; spec = SPECS[slug]; d = os.path.join(HERE, "coif_" + slug); os.makedirs(d, exist_ok=True)
    if mode == "sents": json.dump([s[0] for s in spec], open(os.path.join(d, "sents.json"), "w"), indent=1)
    else:
        tm = json.load(open(os.path.join(d, "vo.json"))); shots = []
        for i, (txt, a, b, els) in enumerate(spec):
            st = 0 if i == 0 else tm[i]["start"]; en = tm[i + 1]["start"] if i + 1 < len(tm) else tm[i]["end"] + 1.2
            sh = {"start": round(st, 3), "end": round(en, 3), "elements": els}
            sh["cam"] = {"from": a, "to": b}
            shots.append(sh)
        json.dump({"vo": "vo.wav", "shots": shots}, open(os.path.join(d, "scene.json"), "w"), indent=1)
        print(slug, "dur", shots[-1]["end"])
