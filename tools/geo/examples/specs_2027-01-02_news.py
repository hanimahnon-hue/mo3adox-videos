"""News specs 2027-01-02. usage: python3 specs_2027-01-01_news.py sents|scene SLUG  (writes work/news_SLUG/)"""
import json, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.join(HERE, "..", "..", "..", "work")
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

# ---------- 1. Rose Bowl postponed for the first time ----------
PAS = (-118.14, 34.16); LA = (-118.24, 34.05); AUS = (-97.74, 30.27); WS = (-80.24, 36.10); MIAG = (-80.24, 25.96)
CAL = lambda t0=0, s="solid", lab=None: S(["California"], "purple", lab, t0, style=s, labelAt=[-119.6, 37.2])
SOCAL = C(-118.2, 34.1, 3.2)
SPECS["rose_bowl_postponed"] = [
 ("Why did the Rose Bowl Game get postponed for the first time ever?", C(-98, 38, 60), C(-117, 35.5, 16), [CAL(0.4, "tint"), TIT("WHY WAS THE ROSE BOWL POSTPONED FOR THE FIRST TIME EVER?", 0.1), CAP("postponed for the *first time* ever?")]),
 ("The game is played in Pasadena, California, next to Los Angeles.", C(-117, 35.5, 16), SOCAL, [CAL(0, "tint", "CALIFORNIA"), P(*PAS, "PASADENA", 0.6), CAP("*Pasadena*, next to *Los Angeles*")]),
 ("Texas and Wake Forest, from North Carolina, were set to play there on New Year's Day.", C(-98, 36, 52), C(-98, 35, 50), [CAL(0, "tint"), S(["Texas"], "orange", "TEXAS", 0.2, style="solid", labelAt=[-99.3, 31.3]), S(["North Carolina"], "red", "N. CAROLINA", 0.6, style="solid", labelAt=[-79.4, 35.5]), P(*PAS, "PASADENA", 0.1), PATH([AUS, PAS], 0.9, 1.0, "orange"), PATH([WS, PAS], 1.2, 1.2, "red"), CAP("*Texas* vs *Wake Forest*")]),
 ("But a powerful storm soaked Southern California.", C(-118.5, 34.5, 7), C(-118.2, 34.2, 4.5), [CAL(0, "tint", None), P(*PAS, "PASADENA", 0.5), NUM("STORM", 0.8, y=1300, size=190, color="white"), CAP("a powerful *storm*")]),
 ("Overnight rain flooded roads around the stadium.", SOCAL, C(-118.15, 34.16, 1.6), [CAL(0, "tint"), P(*PAS, "ROSE BOWL STADIUM", 0.2), NUM("FLOODED ROADS", 0.7, y=1300, size=140, color="white"), CAP("*flooded* roads")]),
 ("With another storm band coming, officials postponed it for the first time ever.", C(-118.15, 34.16, 1.6), SOCAL, [CAL(0, "tint"), P(*PAS, "PASADENA", 0), NUM("FIRST TIME EVER", 0.6, y=1300, size=160), CAP("postponed for the *first time* ever")]),
 ("The Rose Parade moved too, for the first time in its one hundred thirty-eight years.", C(-118.15, 34.16, 2.6), SOCAL, [CAL(0, "tint"), P(*PAS, "ROSE PARADE", 0.2, "pink"), NUM("138 YEARS", 0.6, y=1300, size=190, color="pink"), CAP("the *Rose Parade* moved too")]),
 ("Kickoff is now Saturday at one p.m. Pacific.", SOCAL, C(-117, 35.5, 14), [CAL(0, "tint"), CARD(["SAT, JAN 2", "1 PM PT / 4 PM ET"], 0.3, size=100), CAP("now *Saturday*, *1 p.m.* Pacific")]),
 ("Who are you rooting for? Follow for more maps.", C(-100, 33, 50), C(-98, 33, 52), [CAL(0, "tint"), S(["Texas"], "orange", "TEXAS", 0.2, style="solid", labelAt=[-99.3, 31.3]), S(["North Carolina"], "red", "N. CAROLINA", 0.4, style="solid", labelAt=[-79.4, 35.5]), P(*PAS, "PASADENA", 0), FOLLOW, CAP("who are *you* rooting for?")]),
]

# ---------- 2. CFP: who is left ----------
ARL = (-97.08, 32.75); ATL = (-84.40, 33.76); GLE = (-112.26, 33.53); NOLA = (-90.08, 29.95); LV = (-115.18, 36.09)
CFP = C(-97, 36, 44)
SPECS["cfp_final_four"] = [
 ("Which teams are still alive in the College Football Playoff?", C(-97, 39, 60), CFP, [TIT("WHO IS STILL ALIVE IN THE COLLEGE FOOTBALL PLAYOFF?", 0.1), CAP("who is still *alive*?")]),
 ("In Texas, Notre Dame beat Iowa thirty-four to twenty-one.", C(-92, 34, 30), C(-95, 36, 24), [S(["Texas"], "orange", "TEXAS", 0.1, style="tint", labelAt=[-99.3, 31.3]), S(["Indiana"], "blue", "INDIANA", 0.4, style="solid", labelAt=[-86.3, 39.9]), S(["Iowa"], "yellow", "IOWA", 0.6, style="tint", labelAt=[-93.5, 42.0]), P(*ARL, "COTTON BOWL", 0.2), NUM("NOTRE DAME 34", 1.0, y=1250, size=130, color="blue"), NUM("IOWA 21", 1.5, y=1420, size=120, color="white"), CAP("*Notre Dame* 34, Iowa 21")]),
 ("In Atlanta, Georgia beat BYU thirty-one to fifteen.", C(-95, 36, 24), C(-97, 36, 34), [S(["Georgia"], "red", "GEORGIA", 0.1, style="solid", labelAt=[-83.4, 32.6]), S(["Utah"], "white", None, 0.4, style="tint"), D(-111.66, 40.23, "BYU", 0.5), P(*ATL, "PEACH BOWL", 0.2), NUM("GEORGIA 31", 1.0, y=1250, size=130, color="red"), NUM("BYU 15", 1.5, y=1420, size=120, color="white"), CAP("*Georgia* 31, BYU 15")]),
 ("Utah had already beaten Miami, in Arizona.", C(-97, 36, 34), C(-108, 37, 24), [S(["Utah"], "red", "UTAH", 0.1, style="solid", labelAt=[-111.6, 39.3]), S(["Arizona"], "orange", None, 0.3, style="tint"), P(*GLE, "FIESTA BOWL", 0.4), NUM("UTAH 35 - MIAMI 18", 0.8, y=1300, size=120, color="red"), CAP("*Utah* 35, Miami 18")]),
 ("The last spot goes to Texas or Wake Forest, in Saturday's rain-delayed Rose Bowl.", C(-108, 37, 24), C(-100, 36, 50), [CAL(0.1, "tint"), S(["Texas"], "orange", "TEXAS", 0.3, style="solid", labelAt=[-99.3, 31.3]), S(["North Carolina"], "yellow", "N. CAROLINA", 0.5, style="solid", labelAt=[-79.4, 35.5]), P(*PAS, "ROSE BOWL", 0.2), NUM("SATURDAY", 1.0, y=1300, size=160, color="white"), CAP("*Texas* or *Wake Forest*")]),
 ("Notre Dame plays Utah in New Orleans on January fifteenth.", C(-100, 36, 50), C(-97, 36, 38), [S(["Louisiana"], "yellow", None, 0.1, style="solid"), S(["Indiana"], "blue", None, 0.2, style="solid"), S(["Utah"], "red", None, 0.2, style="solid"), P(*NOLA, "SUGAR BOWL", 0.3), PATH([(-86.25, 41.68), NOLA], 0.6, 1.0, "blue"), PATH([(-111.89, 40.76), NOLA], 0.8, 1.2, "red"), NUM("JAN 15", 1.3, y=1350, size=170), CAP("*Notre Dame* vs *Utah*")]),
 ("Georgia plays the Rose Bowl winner near Miami on January fourteenth.", C(-97, 36, 38), C(-99, 33, 52), [S(["Florida"], "green", None, 0.1, style="solid"), S(["Georgia"], "red", None, 0.2, style="solid"), P(*MIAG, "ORANGE BOWL", 0.3, "green"), P(*PAS, "ROSE BOWL WINNER", 0.5, "white"), PATH([PAS, MIAG], 0.8, 1.4, "white"), NUM("JAN 14", 1.4, y=1350, size=170), CAP("*Georgia* vs the *Rose Bowl* winner")]),
 ("The title game is January twenty-fifth, in Las Vegas.", C(-99, 33, 52), C(-112, 36.5, 16), [S(["Nevada"], "yellow", "NEVADA", 0.1, style="solid", labelAt=[-116.9, 39.3]), P(*LV, "LAS VEGAS", 0.4), NUM("JAN 25", 0.9, y=1350, size=190), CAP("the title game: *Las Vegas*")]),
 ("Who wins it all? Follow for more maps.", C(-112, 36.5, 16), CFP, [S(["Indiana"], "blue", None, 0, style="solid"), S(["Utah"], "red", None, 0, style="solid"), S(["Georgia"], "red", None, 0, style="solid"), S(["Texas"], "orange", None, 0, style="tint"), S(["North Carolina"], "yellow", None, 0, style="tint"), P(*LV, "LAS VEGAS", 0), FOLLOW, CAP("who wins it *all*?")]),
]

# ---------- 3. Catherine Pollard leads the UN ----------
GEO = (-58.16, 6.80); UNHQ = (-73.97, 40.75); LIS = (-9.14, 38.72)
GY = lambda t0=0, s="solid", lab=None: R(["Guyana"], "green", lab, t0, style=s)
SPECS["un_pollard"] = [
 ("Who is running the United Nations right now?", C(-40, 25, 120), C(-66, 24, 60), [P(*UNHQ, "UN HEADQUARTERS", 0.6, "blue"), TIT("WHO IS RUNNING THE UNITED NATIONS RIGHT NOW?", 0.1), CAP("who runs the *UN* right now?")]),
 ("Since January first, it's Catherine Pollard, from Guyana, in South America.", C(-66, 24, 60), C(-59, 6, 14), [GY(0.3, "solid", "GUYANA"), P(*GEO, "GEORGETOWN", 0.8, "green"), CAP("*Catherine Pollard*, from *Guyana*")]),
 ("She's the first woman to lead the UN in its eighty-one-year history.", C(-59, 6, 14), C(-66, 24, 56), [GY(0, "glow"), P(*UNHQ, "UN HEADQUARTERS", 0.2, "blue"), PATH([GEO, UNHQ], 0.4, 1.2, "green"), NUM("FIRST WOMAN", 0.9, y=1250, size=160), NUM("IN 81 YEARS", 1.5, y=1420, size=120, color="white"), CAP("the *first woman* to lead the UN")]),
 ("António Guterres of Portugal stepped down on December thirty-first, after ten years.", C(-66, 24, 56), C(-32, 32, 60), [GY(0, "tint"), R(["Portugal"], "red", "PORTUGAL", 0.2, style="solid", labelAt=[-8.0, 40.0]), P(*LIS, "LISBON", 0.4, "red"), NUM("10 YEARS", 1.0, y=1300, size=180, color="white"), CAP("*Guterres* stepped down")]),
 ("The Security Council couldn't agree on a successor, so she became caretaker.", C(-74, 40.7, 16), C(-73.9, 40.7, 5), [P(*UNHQ, "SECURITY COUNCIL", 0.3, "blue"), NUM("CARETAKER", 0.9, y=1300, size=170), CAP("no successor, so a *caretaker*")]),
 ("The last time the UN had to do that was in 1961.", C(-73.9, 40.7, 4), C(-73.9, 40.7, 6), [P(*UNHQ, "UN HEADQUARTERS", 0, "blue"), NUM("1961", 0.4, y=1300, size=220, color="white"), CAP("the last time: *1961*")]),
 ("All one hundred ninety-three members approved her, without a vote.", C(-10, 20, 200), C(0, 20, 220), [GY(0, "solid"), P(*UNHQ, "GENERAL ASSEMBLY", 0.2, "blue"), NUM("193 MEMBERS", 0.6, y=1300, size=170), CAP("approved by all *193* members")]),
 ("Her caretaker term is set for about two months.", C(0, 20, 220), C(-66, 24, 56), [GY(0, "solid"), P(*UNHQ, "NEW YORK", 0.2, "blue"), NUM("≈2 MONTHS", 0.6, y=1300, size=180), CAP("about *two months*")]),
 ("Did you know this? Follow for more maps.", C(-66, 24, 50), C(-60, 15, 40), [GY(0, "glow", "GUYANA"), P(*GEO, "GEORGETOWN", 0.1, "green"), FOLLOW, CAP("did *you* know?")]),
]

# ---------- 4. China bans hidden door handles ----------
BJ = (116.40, 39.90)
CN = lambda t0=0, s="solid", lab=None: R(["China"], "red", lab, t0, style=s)
CNV = C(104, 35, 50)
SPECS["china_door_handles"] = [
 ("Why is China saying goodbye to hidden car door handles?", C(100, 30, 90), CNV, [CN(0.4, "tint"), TIT("WHY IS CHINA SAYING GOODBYE TO HIDDEN CAR DOOR HANDLES?", 0.1), CAP("goodbye, *hidden* door handles?")]),
 ("Many electric cars, like some Teslas, have handles that pop out electronically.", CNV, C(104, 35, 46), [CN(0, "tint"), CARD(["FLUSH HANDLE", "POPS OUT ELECTRONICALLY"], 0.3, size=90), CAP("handles that *pop out*")]),
 ("Since January first, new cars in China need a mechanical door release.", C(104, 35, 46), C(108, 34, 40), [CN(0, "solid"), NUM("JAN 1, 2027", 0.4, y=1250, size=150), NUM("MECHANICAL RELEASE", 1.2, y=1420, size=110, color="white"), CAP("a *mechanical* release")]),
 ("Every door needs one, except the tailgate.", C(108, 34, 40), C(110, 34, 36), [CN(0, "glow"), CARD(["EVERY DOOR", "NOT THE TAILGATE"], 0.2, size=100), CAP("*every* door, except the tailgate")]),
 ("Regulators worried electronic handles could fail when a car loses power.", C(110, 34, 36), C(108, 34, 30), [CN(0, "solid"), NUM("NO POWER?", 0.4, y=1250, size=160, color="white"), NUM("DOOR MUST OPEN", 1.2, y=1420, size=120), CAP("what if the *power* fails?")]),
 ("The rule comes from China's industry ministry, in Beijing.", C(108, 34, 30), C(116.4, 39.9, 12), [CN(0, "tint"), P(*BJ, "BEIJING", 0.4), NUM("MIIT", 1.0, y=1300, size=190), CAP("China's *industry ministry*")]),
 ("Models already approved have until 2029 to switch.", C(116.4, 39.9, 12), CNV, [CN(0, "solid"), NUM("DEADLINE: 2029", 0.4, y=1300, size=150), CAP("older models: until *2029*")]),
 ("U.S. safety regulators have also investigated Tesla door handles.", C(150, 35, 170), C(182, 38, 178), [CN(0, "solid"), R(["United States of America"], "blue", "USA", 0.5, style="solid", labelAt=[-99, 39]), NUM("NHTSA PROBE", 1.0, y=1300, size=150, color="white"), CAP("the *U.S.* is looking too")]),
 ("Would you miss hidden handles? Follow for more maps.", C(182, 38, 178), CNV, [CN(0, "solid", "CHINA"), FOLLOW, CAP("would *you* miss them?")]),
]

# ---------- 5. Australia gambling ad limits ----------
SYD = (151.21, -33.87); MEL = (144.96, -37.81); PER = (115.86, -31.95); BNE = (153.03, -27.47); CBR = (149.13, -35.28)
AU = lambda t0=0, s="solid", lab=None: R(["Australia"], "green", lab, t0, style=s)
AUV = C(134, -27, 50)
SPECS["australia_gambling_ads"] = [
 ("Which country just cut TV gambling ads to three an hour?", C(130, -10, 100), AUV, [AU(0.5, "tint"), TIT("WHICH COUNTRY JUST CUT TV GAMBLING ADS TO 3 AN HOUR?", 0.1), CAP("*three* gambling ads an hour?")]),
 ("Australia. New rules took effect on January first.", AUV, C(134, -27, 46), [AU(0, "solid", "AUSTRALIA"), P(*CBR, "CANBERRA", 0.6), NUM("JAN 1, 2027", 1.0, y=1350, size=150), CAP("*Australia*, from *January 1*")]),
 ("From five a.m. to eight thirty p.m., free-to-air TV can show no more than three an hour.", C(134, -27, 46), C(140, -30, 34), [AU(0, "solid"), CARD(["5 AM - 8:30 PM", "MAX 3 ADS / HOUR"], 0.3, size=100), CAP("max *3 ads* an hour")]),
 ("In those hours, betting ads are banned during live sport.", C(140, -30, 34), C(145, -35, 18), [AU(0, "solid"), P(*MEL, "MELBOURNE", 0.2), P(*SYD, "SYDNEY", 0.4), NUM("LIVE SPORT: 0", 0.8, y=1300, size=160, color="white"), CAP("none during *live sport*")]),
 ("Gambling companies can no longer sponsor stadiums or team jerseys.", C(145, -35, 18), C(151.2, -33.9, 6), [AU(0, "solid"), D(*SYD, "SYDNEY", 0.1), NUM("NO JERSEY LOGOS", 0.5, y=1300, size=140), CAP("no more *jersey* sponsors")]),
 ("And famous athletes and celebrities can't appear in betting ads.", C(151.2, -33.9, 6), C(145, -30, 30), [AU(0, "glow"), NUM("NO CELEBRITIES", 0.4, y=1300, size=150, color="white"), CAP("no *celebrities* in betting ads")]),
 ("Online, the ads can only go to logged-in users verified as over eighteen, who can opt out.", C(145, -30, 30), AUV, [AU(0, "solid"), CARD(["LOGGED IN", "VERIFIED 18+", "CAN OPT OUT"], 0.3, size=100, gap=140), CAP("online: verified *18+* only")]),
 ("The rules cover the whole country, from Perth to Sydney.", AUV, C(134, -28, 48), [AU(0, "solid", "AUSTRALIA"), P(*PER, "PERTH", 0.1), P(*SYD, "SYDNEY", 0.3), PATH([PER, SYD], 0.5, 1.2), CAP("from *Perth* to *Sydney*")]),
 ("What do you think of these rules? Follow for more maps.", C(134, -28, 48), C(134, -25, 70), [AU(0, "glow", "AUSTRALIA"), FOLLOW, CAP("what do *you* think?")]),
]
if __name__ == "__main__":
    mode, slug = sys.argv[1], sys.argv[2]; spec = SPECS[slug]; d = os.path.abspath(os.path.join(WORK, "news_" + slug)); os.makedirs(d, exist_ok=True)
    if mode == "sents": json.dump([s[0] for s in spec], open(os.path.join(d, "sents.json"), "w"), indent=1)
    else:
        tm = json.load(open(os.path.join(d, "vo.json"))); shots = []
        for i, (txt, a, b, els) in enumerate(spec):
            st = 0 if i == 0 else tm[i]["start"]; en = tm[i + 1]["start"] if i + 1 < len(tm) else tm[i]["end"] + 1.2
            nums = [e for e in els if e["type"] == "number"]
            if len(nums) > 1:
                for e in nums: e["y"] -= 110
            shots.append({"start": round(st, 3), "end": round(en, 3), "elements": els, "cam": {"from": a, "to": b}})
        json.dump({"vo": "vo.wav", "shots": shots}, open(os.path.join(d, "scene.json"), "w"), indent=1)
        print(slug, "dur", shots[-1]["end"])
