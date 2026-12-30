"""News specs 2026-12-30. usage: python3 news_specs.py sents|scene SLUG"""
import json, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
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

# ---------- 1. Sierra blizzard ----------
SIERRA = [[-121.7, 40.5], [-120.7, 40.3], [-119.5, 38.6], [-118.1, 36.7], [-118.0, 35.4], [-118.7, 35.3], [-119.7, 37.1], [-120.7, 38.5], [-121.5, 39.6], [-121.7, 40.5]]
SIE = lambda t0=0, s="glow", lab=None: R([], "white", lab, t0, poly=SIERRA, labelAt=[-119.3, 37.9], style=s)
CA = lambda t0=0, s="tint", lab=None: S(["California"], "blue", lab, t0, style=s, labelAt=[-121.0, 36.3])
AR = [(-157, 21), (-148, 25), (-139, 29.5), (-131, 34), (-125, 37.2), (-121.5, 38.5)]
AR2 = [(-158, 19.5), (-149, 23.5), (-140, 28), (-132, 32.5), (-125.5, 35.8), (-120.5, 37.5)]
I80 = [(-121.49, 38.58), (-121.08, 38.90), (-120.33, 39.32), (-120.18, 39.33), (-119.81, 39.53)]
SAC, SF, LA, TRK = (-121.49, 38.58), (-122.42, 37.77), (-118.24, 34.05), (-120.18, 39.33)
SPECS["sierra_blizzard"] = [
 ("Why could some California mountain towns be cut off for a week?", C(-120, 37.5, 22), C(-120, 38.2, 14), [CA(0.2), SIE(0.6, "solid"), TIT("WHY COULD SOME CALIFORNIA TOWNS BE CUT OFF FOR A WEEK?", 0.1), CAP("cut off for *a week*?")]),
 ("An atmospheric river is hitting California through New Year's.", C(-135, 30, 55), C(-133, 31, 50), [CA(0, "solid", "CALIFORNIA"), PATH(AR, 0.2, 1.6, "teal", False), PATH(AR2, 0.5, 1.6, "blue", False), NUM("THROUGH JAN 1", 1.2, y=1350, size=110), CAP("an *atmospheric river*")]),
 ("It's a narrow band of Pacific moisture.", C(-138, 28, 50), C(-130, 32, 40), [CA(0), PATH(AR, 0, 1.0, "teal", False), PATH(AR2, 0, 1.0, "blue", False), D(-138, 28.5, "PACIFIC OCEAN", 0.4), CAP("moisture from the *Pacific*")]),
 ("Over the Sierra Nevada, it turns to snow.", C(-121, 38, 12), C(-120, 38, 9), [CA(0), SIE(0.2, "glow", "SIERRA NEVADA"), PATH([(-124.5, 37.8), (-121.5, 38.4)], 0.1, 0.8, "teal", False), CAP("over the *Sierra Nevada*: *snow*")]),
 ("The highest peaks could get more than ten feet.", C(-120, 38, 9), C(-119.8, 38.2, 7.5), [SIE(0, "glow"), NUM("10+ FEET", 0.6, y=1300, size=170, color="white"), CAP("more than *10 feet* of snow")]),
 ("Blizzard warnings, with gusts over seventy miles an hour.", C(-120.4, 39.2, 7), C(-120.4, 39.2, 6), [SIE(0, "tint"), R([], "red", "BLIZZARD WARNING", 0.2, poly=[[-121.7, 40.5], [-120.7, 40.3], [-119.9, 39.2], [-119.6, 38.4], [-120.5, 38.3], [-121.4, 39.4], [-121.7, 40.5]], labelAt=[-120.6, 39.75], style="solid"), NUM("70+ MPH", 1.0, y=1350, color="white"), CAP("*blizzard warnings*, gusts over *70 mph*")]),
 ("Interstate 80 is expected to shut down.", C(-120.6, 39.1, 4), C(-120.4, 39.2, 3.2), [SIE(0, "tint"), PATH(I80, 0.2, 1.4, "yellow", False), P(*SAC, "SACRAMENTO", 0.1), P(*TRK, "TRUCKEE", 0.6), P(-119.81, 39.53, "RENO", 0.9), NUM("I-80 CLOSED", 1.3, y=1480, color="red"), CAP("*Interstate 80* expected to shut")]),
 ("So some mountain towns may be unreachable for up to a week.", C(-120.3, 39.2, 3.2), C(-120.2, 39.3, 2.6), [SIE(0, "glow"), PATH(I80, 0, 0.1, "red", True), P(*TRK, "TRUCKEE", 0.1), NUM("UP TO 1 WEEK", 0.6, y=1300, size=140), CAP("unreachable for up to *a week*")]),
 ("In the cities, inches of rain could flood roads.", C(-120, 36.5, 14), C(-120, 36.3, 12), [CA(0, "tint"), SIE(0, "tint"), P(*SF, "SAN FRANCISCO", 0.2, "blue"), P(*SAC, "SACRAMENTO", 0.5, "blue"), P(*LA, "LOS ANGELES", 0.8, "blue"), NUM("3-8 INCHES OF RAIN", 1.2, y=1520, size=100, color="white"), CAP("*inches of rain* in the cities")]),
 ("Would you drive through a Sierra blizzard? Follow for more maps.", C(-120.5, 38, 12), C(-120.5, 38, 11), [CA(0, "tint", "CALIFORNIA"), SIE(0, "glow"), PATH(I80, 0, 0.1, "yellow", False), FOLLOW, CAP("would you drive *through it*?")]),
]

# ---------- 2. Minimum wage 2027 ----------
WEST = ["Washington", "California", "Arizona", "Colorado", "Montana"]
MID = ["Nebraska", "South Dakota", "Minnesota", "Michigan", "Ohio"]
EAST = ["Maine", "Vermont", "Connecticut", "Rhode Island", "New Jersey", "Virginia"]
ALL = WEST + MID + EAST
US = C(-96, 38, 54); USW = C(-112, 41, 30); USM = C(-92, 43, 28); USE = C(-74, 40.5, 22)
G = lambda names, t0=0, s="solid", c="green", lab=None, **kw: S(names, c, lab, t0, style=s, **kw)
SPECS["min_wage_2027"] = [
 ("Which state will have America's highest minimum wage on January first?", C(-96, 39, 66), C(-96, 39, 60), [G(ALL, 0.6, "tint"), TIT("WHICH STATE WILL HAVE THE HIGHEST MINIMUM WAGE ON JAN 1?", 0.1), CAP("the *highest* minimum wage?")]),
 ("On New Year's Day, sixteen states raise it.", US, C(-96, 38, 52), [G(ALL, 0.1), NUM("16 STATES", 0.6, y=1350, size=160), CAP("*16 states* raise their minimum wage")]),
 ("Out West: Washington, California, Arizona, Colorado and Montana.", USW, C(-112, 41, 27), [G(ALL, 0, "tint"), *[G([n], 0.15 + i * 0.35, "solid", "green", n.upper()[:2] if False else None) for i, n in enumerate(WEST)], CAP("out *West*: 5 states")]),
 ("In the middle: Nebraska, South Dakota, Minnesota, Michigan and Ohio.", USM, C(-91, 43, 25), [G(ALL, 0, "tint"), *[G([n], 0.15 + i * 0.35) for i, n in enumerate(MID)], CAP("the *Midwest*: 5 more")]),
 ("In the East: Maine, Vermont, Connecticut, Rhode Island, New Jersey and Virginia.", USE, C(-74, 40.5, 19), [G(ALL, 0, "tint"), *[G([n], 0.15 + i * 0.3) for i, n in enumerate(EAST)], CAP("the *East*: 6 more")]),
 ("The lowest new rate: Montana, eleven twenty an hour.", C(-109.6, 47, 14), C(-109.6, 47, 12), [G(["Montana"], 0, "solid", "orange", "MONTANA"), NUM("$11.20", 0.6, y=1300, size=170), CAP("lowest: *Montana*, $11.20")]),
 ("Connecticut hits seventeen forty-eight.", C(-72.7, 41.6, 4.5), C(-72.7, 41.6, 3.8), [G(["Connecticut"], 0, "solid", "blue", "CONNECTICUT"), NUM("$17.48", 0.6, y=1300, size=170), CAP("*Connecticut*: $17.48")]),
 ("But number one is Washington: seventeen seventy-three.", C(-120.5, 47.3, 10), C(-120.5, 47.3, 8.5), [G(["Washington"], 0, "glow", "yellow", "WASHINGTON"), NUM("$17.73", 0.8, y=1300, size=190), TIT("#1 IN THE USA", 1.4, y=420), CAP("#1: *Washington*, $17.73")]),
 ("The federal minimum? Still seven twenty-five, since 2009.", US, C(-96, 38, 52), [R(["United States of America"], "white", None, 0.1, style="tint"), NUM("$7.25", 0.4, y=1250, size=180, color="white"), NUM("SINCE 2009", 1.0, y=1450, size=100, color="white"), CAP("federal: *$7.25* since 2009")]),
 ("Is your state on the list? Follow for more maps.", C(-96, 39, 60), C(-96, 38, 52), [G(ALL, 0), FOLLOW, CAP("is *your state* on the list?")]),
]

if __name__ == "__main__":
    mode, slug = sys.argv[1], sys.argv[2]; spec = SPECS[slug]; d = os.path.join(HERE, "news_" + slug); os.makedirs(d, exist_ok=True)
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
