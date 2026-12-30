"""Specs for 2026-12-30 geo shorts (5, question hooks). usage: python3 geo_specs.py sents|scene SLUG"""
import json, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))

def C(lon, lat, span): return {"lon": lon, "lat": lat, "span": span}
def R(names, color="orange", label=None, t0=0.1, **kw):
    e = {"type": "region", "names": names, "color": color, "t0": t0}
    if label: e["label"] = label
    e.update(kw); return e
def S(names, color="orange", label=None, t0=0.1, **kw):  # state/province set
    e = R(names, color, label, t0, **kw); e["set"] = kw.pop("set", "states") if "set" not in e else e["set"]; return e
def P(lon, lat, label, t0=0.3, color="yellow", **kw): e = {"type": "pin", "lon": lon, "lat": lat, "label": label, "color": color, "t0": t0}; e.update(kw); return e
def D(lon, lat, label, t0=0.3, **kw): e = {"type": "dot", "lon": lon, "lat": lat, "label": label, "t0": t0}; e.update(kw); return e
def PATH(pts, t0=0.3, dur=1.5, color="yellow", dashed=True): return {"type": "path", "points": pts, "t0": t0, "dur": dur, "color": color, "dashed": dashed}
def LAT(lat, label, t0=0.3, color="white"): return {"type": "line", "lat": lat, "label": label, "t0": t0, "color": color}
def LON(lon, label, t0=0.3, color="white"): return {"type": "line", "lon": lon, "label": label, "t0": t0, "color": color}
def CAP(text, t0=0.1): return {"type": "caption", "text": text, "t0": t0}
def TIT(text, t0=0.3, y=330): return {"type": "title", "text": text, "t0": t0, "y": y}
def NUM(text, t0=0.3, y=1250, size=130, color="yellow"): return {"type": "number", "text": text, "t0": t0, "y": y, "size": size, "color": color}
def CARD(lines, t0=0.2, **kw): e = {"type": "card", "lines": lines, "t0": t0, "y": 600, "gap": 150, "size": 100, "stagger": 0.8}; e.update(kw); return e
FOLLOW = TIT("FOLLOW FOR MORE MAPS", 0.8)
SPECS = {}
def SHIP(pts, phase=0, speed=0.05, t0=0, size=1.0): return {"type": "ship", "points": pts, "phase": phase, "speed": speed, "t0": t0, "size": size}

# 1 ---------------- highest capital: La Paz
LPZ, SUC, QUI, BOG, THI = (-68.15, -16.5), (-65.26, -19.03), (-78.47, -0.18), (-74.07, 4.71), (89.64, 27.47)
BO = lambda t0=0, s="tint", lab=None: R(["Bolivia"], "green", lab, t0, style=s, labelAt=[-64.5, -17.0])
SPECS["highest_capital_q"] = [
 ("Which capital city sits higher than any other on Earth?", C(-30, 10, 200), C(-66, -15, 40), [P(*LPZ, "?", 1.2), TIT("WHICH CAPITAL CITY IS THE HIGHEST ON EARTH?", 0.1), CAP("the *highest* capital on Earth?")]),
 ("It's not in the Himalayas.", C(86, 28, 30), C(86, 28, 26), [R(["Nepal"], "white", "NEPAL", 0.1, style="tint", labelAt=[84, 28.3]), R(["Bhutan"], "white", "BHUTAN", 0.4, style="tint", labelAt=[90.4, 27.4]), NUM("NOPE", 0.5, y=1300, size=150, color="red"), CAP("not in the *Himalayas*")]),
 ("It's in South America, high in the Andes.", C(-62, -18, 60), C(-68, -16, 30), [R(["@south_america"], "orange", None, 0.1, style="tint"), BO(0.6), CAP("*South America*, in the *Andes*")]),
 ("La Paz, Bolivia, sits about eleven thousand nine hundred feet above sea level.", C(-66, -17, 16), C(-68.2, -16.6, 9), [BO(0, "solid", "BOLIVIA"), P(*LPZ, "LA PAZ", 0.3), NUM("11,942 FT", 1.0, y=1300, size=140), CAP("*La Paz*: about *11,900 feet* up")]),
 ("That's more than two miles up in the sky.", C(-68.2, -16.6, 9), C(-68.2, -16.6, 7), [BO(0, "solid"), P(*LPZ, "LA PAZ", 0), NUM("2+ MILES UP", 0.3, y=1300, size=140), CAP("more than *two miles* up")]),
 ("Visitors often feel altitude sickness on their first day.", C(-68.2, -16.6, 7), C(-68.2, -16.6, 6), [BO(0, "solid"), D(*LPZ, "THIN AIR", 0.2), CAP("*altitude sickness* on day one")]),
 ("La Paz is Bolivia's seat of government, while Sucre is its official capital.", C(-66.5, -17.8, 10), C(-66.5, -17.8, 9), [BO(0, "solid", None), P(*LPZ, "LA PAZ · GOVERNMENT", 0.2), P(*SUC, "SUCRE · CAPITAL", 1.2), CAP("*La Paz* governs, *Sucre* is the capital")]),
 ("If you count only official capitals, Quito, Ecuador, takes the crown at about nine thousand three hundred feet.", C(-72, -8, 36), C(-78.5, -0.5, 12), [R(["Ecuador"], "blue", "ECUADOR", 0.3, labelAt=[-77.5, -2.0]), BO(0), P(*QUI, "QUITO", 0.8), NUM("9,350 FT", 1.6, y=1300, size=140), CAP("official capitals: *Quito* at *9,350 ft*")]),
 ("Could you breathe up there? Follow for more maps.", C(-68.2, -16.6, 12), C(-68.2, -16.6, 10), [BO(0, "solid", "BOLIVIA"), P(*LPZ, "LA PAZ", 0), FOLLOW, CAP("could you *breathe* up there?")]),
]

# 2 ---------------- Missouri & Tennessee touch 8 states
MO_N = ["Iowa", "Illinois", "Kentucky", "Tennessee", "Arkansas", "Oklahoma", "Kansas", "Nebraska"]
TN_N = ["Kentucky", "Virginia", "North Carolina", "Georgia", "Alabama", "Mississippi", "Arkansas", "Missouri"]
MO = lambda t0=0, s="solid", lab=None: S(["Missouri"], "red", lab, t0, style=s, labelAt=[-92.5, 38.4])
TN = lambda t0=0, s="solid", lab=None: S(["Tennessee"], "blue", lab, t0, style=s, labelAt=[-86.4, 35.85])
def SEQ(names, t0, dt, color):
    return [S([n], color, None, t0 + i * dt, style="tint") for i, n in enumerate(names)]
SPECS["eight_neighbors_q"] = [
 ("Which US state touches more states than any other?", C(-96, 39, 62), C(-91, 37, 36), [MO(1.0, "glow"), TN(1.2, "glow"), TIT("WHICH US STATE TOUCHES THE MOST STATES?", 0.1), CAP("which state has the *most neighbors*?")]),
 ("There are actually two of them, tied at eight.", C(-91, 37, 30), C(-90, 37, 28), [MO(0, "solid", "?"), TN(0, "solid", "?"), NUM("8 & 8", 0.4, y=1300, size=150), CAP("*two* states, tied at *eight*")]),
 ("The first is Missouri.", C(-93, 38.5, 22), C(-93, 38.5, 20), [MO(0.1, "solid", "MISSOURI"), CAP("number one: *Missouri*")]),
 ("It borders Iowa, Illinois, Kentucky, Tennessee, Arkansas, Oklahoma, Kansas and Nebraska.", C(-93, 38.5, 24), C(-93, 38.5, 22), [*SEQ(MO_N, 0.2, 0.55, "orange"), MO(0, "solid", "MISSOURI"), NUM("8", 4.4, y=1350, size=170), CAP("*8* neighbors")]),
 ("The second is Tennessee.", C(-86, 35.8, 22), C(-86, 35.8, 20), [TN(0.1, "solid", "TENNESSEE"), CAP("number two: *Tennessee*")]),
 ("It touches Kentucky, Virginia, North Carolina, Georgia, Alabama, Mississippi, Arkansas and Missouri.", C(-86, 35.5, 24), C(-86, 35.5, 22), [*SEQ(TN_N, 0.2, 0.55, "green"), TN(0, "solid", "TENNESSEE"), NUM("8", 4.4, y=1350, size=170), CAP("*8* neighbors too")]),
 ("And yes, the two of them border each other.", C(-89.8, 36.8, 16), C(-89.8, 36.6, 13), [MO(0, "solid", "MO"), TN(0, "solid", "TN"), D(-89.6, 36.3, "SHARED BORDER", 0.4, labelDy=-60), CAP("they border *each other*")]),
 ("Between them, they touch twelve other states.", C(-89, 37.5, 34), C(-89, 37.5, 31), [*SEQ(sorted(set(MO_N + TN_N) - {"Missouri", "Tennessee"}), 0.1, 0.12, "yellow"), MO(0), TN(0), NUM("12 STATES", 1.6, y=1350, size=140), CAP("*twelve* other states")]),
 ("Maine is the opposite: it borders just one, New Hampshire.", C(-70, 44.5, 14), C(-70, 45, 10), [S(["Maine"], "purple", "MAINE", 0.1, labelAt=[-69.2, 45.3]), S(["New Hampshire"], "teal", "NH", 0.9, labelAt=[-71.6, 43.7]), NUM("JUST 1", 1.4, y=1350, size=140), CAP("*Maine* borders just *one*")]),
 ("How many states border yours? Follow for more maps.", C(-91, 37, 36), C(-91, 37, 33), [MO(0, "solid", "MO"), TN(0, "solid", "TN"), FOLLOW, CAP("how many border *yours*?")]),
]

# 3 ---------------- Sweden most islands
STO, GOT = (18.07, 59.33), (18.5, 57.45)
SE = lambda t0=0, s="solid", lab=None: R(["Sweden"], "blue", lab, t0, style=s, labelAt=[15.5, 62.5])
import random as _r
_r.seed(7)
ISL = [(_r.uniform(17.2, 19.6) + 0.0, _r.uniform(58.6, 60.4)) for _ in range(14)] + [(_r.uniform(11.0, 12.2), _r.uniform(57.3, 59.0)) for _ in range(6)] + [(_r.uniform(16.5, 21.5), _r.uniform(60.6, 65.6)) for _ in range(8)]
DOTS = lambda t0=0, dt=0.08: [D(lo, la, "", t0 + i * dt) for i, (lo, la) in enumerate(ISL)]
SPECS["sweden_islands_q"] = [
 ("Which country has more islands than any other on Earth?", C(60, 20, 200), C(15, 60, 40), [TIT("WHICH COUNTRY HAS THE MOST ISLANDS?", 0.1), D(18.6, 59.3, "?", 1.4), CAP("the *most islands* on Earth?")]),
 ("It's not Indonesia, and it's not the Philippines.", C(115, 3, 50), C(115, 5, 46), [R(["Indonesia"], "white", "INDONESIA", 0.1, style="tint", labelAt=[114, -4]), R(["Philippines"], "white", "PHILIPPINES", 0.8, style="tint", labelAt=[122, 13]), NUM("NOPE", 1.2, y=1350, size=150, color="red"), CAP("not *Indonesia*, not the *Philippines*")]),
 ("It's Sweden.", C(15, 60, 40), C(16, 61, 26), [SE(0.1, "solid", "SWEDEN"), CAP("it's *Sweden*")]),
 ("Statistics Sweden counted about two hundred sixty seven thousand islands.", C(16, 61, 26), C(16, 61, 24), [SE(0, "solid"), *DOTS(0.2, 0.07), NUM("267,570", 0.8, y=1300, size=150), CAP("about *267,000* islands")]),
 ("Some are barely a hundred square feet.", C(18.6, 59.4, 4), C(18.7, 59.4, 3), [SE(0, "solid"), *DOTS(0, 0), NUM("≈100 SQ FT", 0.4, y=1300, size=130), CAP("some are *tiny*")]),
 ("Most sit along its Baltic coast, in huge archipelagos.", C(18.5, 59.4, 9), C(18.5, 59.4, 7), [SE(0, "solid"), *DOTS(0, 0), D(19.6, 59.2, "BALTIC SEA", 0.3), CAP("huge *archipelagos*")]),
 ("Even Stockholm is built on fourteen islands.", C(18.07, 59.33, 3), C(18.07, 59.33, 2.2), [SE(0, "solid"), P(*STO, "STOCKHOLM", 0.2), NUM("14 ISLANDS", 0.7, y=1300, size=140), CAP("*Stockholm*: built on *14 islands*")]),
 ("The biggest one is Gotland, out in the Baltic Sea.", C(17.5, 58, 9), C(18.4, 57.5, 6), [SE(0, "solid"), P(*GOT, "GOTLAND", 0.4), CAP("the biggest: *Gotland*")]),
 ("Yet fewer than a thousand of them have people living there all year.", C(16, 61, 24), C(16, 61, 22), [SE(0, "tint"), *DOTS(0, 0), NUM("984", 0.4, y=1250, size=170), NUM("WITH YEAR-ROUND RESIDENTS", 0.7, y=1400, size=60, color="white"), CAP("fewer than *1,000* are lived on")]),
 ("Would you live on your own island? Follow for more maps.", C(16, 61, 26), C(16, 61, 24), [SE(0, "solid", "SWEDEN"), *DOTS(0, 0), FOLLOW, CAP("your own *island*?")]),
]

# 4 ---------------- Death Valley hottest
FC, BW, LV = (-116.87, 36.46), (-116.83, 36.23), (-115.14, 36.17)
CA = lambda t0=0, s="tint", lab=None: S(["California"], "orange", lab, t0, style=s, labelAt=[-120, 37.5])
NV = lambda t0=0, s="tint", lab=None: S(["Nevada"], "purple", lab, t0, style=s, labelAt=[-116.5, 39.5])
SPECS["death_valley_hottest_q"] = [
 ("Where was the hottest air temperature ever recorded on Earth?", C(0, 25, 200), C(-60, 30, 160), [TIT("WHERE IS THE HOTTEST PLACE EVER RECORDED?", 0.1), D(-116.87, 36.46, "?", 1.4), CAP("the *hottest* temperature *ever*?")]),
 ("Not in the Sahara, and not in the Middle East.", C(25, 25, 80), C(30, 25, 72), [R(["Algeria", "Libya", "Egypt", "Mali", "Niger", "Chad", "Sudan", "Mauritania"], "white", "SAHARA", 0.1, style="tint", labelAt=[10, 23]), R(["Saudi Arabia", "Iraq", "Iran", "Kuwait", "United Arab Emirates", "Oman", "Yemen"], "white", "MIDDLE EAST", 0.9, style="tint", labelAt=[48, 24]), NUM("NOPE", 1.3, y=1350, size=150, color="red"), CAP("not the *Sahara*, not the *Middle East*")]),
 ("It was right here in the United States.", C(-96, 39, 62), C(-110, 38, 40), [R(["United States of America"], "blue", "USA", 0.1, style="tint", labelAt=[-98, 39]), CAP("right here in the *USA*")]),
 ("In Death Valley, California, near the Nevada border.", C(-118, 37.5, 12), C(-117, 36.5, 7), [CA(0.1, "tint", "CALIFORNIA"), NV(0.6, "tint", "NEVADA"), P(*FC, "DEATH VALLEY", 0.9), CAP("*Death Valley*, *California*")]),
 ("On July tenth, nineteen thirteen, Furnace Creek hit one hundred thirty four degrees Fahrenheit.", C(-116.9, 36.6, 9), C(-116.9, 36.5, 7), [CA(0, "solid"), NV(0, "tint"), P(*FC, "FURNACE CREEK", 0.2), NUM("134°F", 1.2, y=1250, size=190, color="red"), NUM("JULY 10, 1913", 2.0, y=1420, size=70, color="white"), CAP("*134°F* in *1913*")]),
 ("Summer highs there average about one hundred sixteen degrees.", C(-116.9, 36.5, 7), C(-116.9, 36.5, 6), [CA(0, "solid"), P(*FC, "FURNACE CREEK", 0), NUM("≈116°F", 0.4, y=1300, size=170, color="orange"), CAP("July highs: about *116°F*")]),
 ("Part of the valley sits two hundred eighty two feet below sea level.", C(-116.85, 36.3, 6), C(-116.83, 36.23, 4.5), [CA(0, "solid"), P(*BW, "BADWATER BASIN", 0.2), NUM("−282 FT", 0.8, y=1300, size=170), CAP("*282 feet* below sea level")]),
 ("That's the lowest point in North America.", C(-100, 42, 70), C(-105, 40, 60), [R(["United States of America", "Canada", "Mexico"], "white", None, 0, style="tint"), D(*BW, "LOWEST POINT", 0.3), CAP("the *lowest* point in North America")]),
 ("Could you handle that heat? Follow for more maps.", C(-117, 36.5, 8), C(-117, 36.5, 7), [CA(0, "solid", "CALIFORNIA"), NV(0, "tint"), P(*FC, "DEATH VALLEY", 0), FOLLOW, CAP("could you handle that *heat*?")]),
]

# 5 ---------------- Mawsynram wettest
MAW, CHE, BOB = (91.58, 25.30), (91.73, 25.27), (89.8, 20.0)
ML = lambda t0=0, s="solid", lab=None: R(["Meghalaya"], "teal", lab, t0, style=s, set="provinces", labelAt=[91.3, 25.75])
IN = lambda t0=0, s="tint", lab=None: R(["India"], "orange", lab, t0, style=s, labelAt=[79, 22])
BD = lambda t0=0, s="tint", lab=None: R(["Bangladesh"], "green", lab, t0, style=s, labelAt=[90.3, 23.7])
WIND = [(88.5, 18.5), (89.6, 21.0), (90.6, 23.3), (91.4, 25.0)]
WIND2 = [(91.0, 17.8), (91.6, 20.5), (91.8, 23.0), (91.7, 25.0)]
SPECS["wettest_place_q"] = [
 ("Where is the rainiest place on Earth?", C(0, 20, 200), C(85, 22, 70), [TIT("WHERE IS THE RAINIEST PLACE ON EARTH?", 0.1), D(91.58, 25.3, "?", 1.4), CAP("the *rainiest* place on Earth?")]),
 ("It's not the Amazon, and it's not Seattle.", C(-95, 15, 110), C(-95, 15, 100), [R(["Brazil"], "white", "AMAZON", 0.1, style="tint", labelAt=[-60, -5]), P(-122.33, 47.6, "SEATTLE", 0.8), NUM("NOPE", 1.2, y=1350, size=150, color="red"), CAP("not the *Amazon*, not *Seattle*")]),
 ("It's a village called Mawsynram, in northeast India.", C(85, 23, 40), C(91, 25, 14), [IN(0.1, "tint", "INDIA"), P(*MAW, "MAWSYNRAM", 0.8), CAP("*Mawsynram*, India")]),
 ("It sits in the hills of Meghalaya, just north of Bangladesh.", C(91, 24.5, 9), C(91.2, 24.8, 7), [IN(0), ML(0.1, "solid", "MEGHALAYA"), BD(0.7, "tint", "BANGLADESH"), P(*MAW, "MAWSYNRAM", 0), CAP("*Meghalaya*, above *Bangladesh*")]),
 ("It gets about four hundred sixty seven inches of rain a year.", C(91.4, 25.3, 5), C(91.5, 25.3, 4), [ML(0), BD(0), P(*MAW, "MAWSYNRAM", 0), NUM("≈467 INCHES", 0.4, y=1300, size=140, color="blue"), NUM("PER YEAR", 0.8, y=1440, size=70, color="white"), CAP("about *467 inches* a year")]),
 ("That's nearly forty feet of water.", None, None, [CARD(["467 INCHES", "=", "*≈39 FEET*", "OF RAIN"], 0.2, stagger=0.6)]),
 ("Monsoon winds carry wet air from the Bay of Bengal straight into these hills.", C(90.5, 22, 12), C(90.8, 22.8, 10), [IN(0), BD(0), ML(0), D(*BOB, "BAY OF BENGAL", 0.2), PATH(WIND, 0.5, 1.6, "white", True), PATH(WIND2, 0.8, 1.6, "white", True), CAP("*monsoon* winds from the *Bay of Bengal*")]),
 ("The air is forced up, cools, and dumps its rain.", C(91.4, 25.2, 5), C(91.5, 25.3, 4), [ML(0), BD(0), P(*MAW, "MAWSYNRAM", 0), D(91.3, 25.0, "RAIN", 0.4), CAP("forced up, it *dumps its rain*")]),
 ("Cherrapunji, just next door, is almost as wet.", C(91.65, 25.3, 3.0), C(91.65, 25.3, 2.4), [ML(0), P(*MAW, "MAWSYNRAM", 0, labelDy=-60), P(*CHE, "CHERRAPUNJI", 0.4, labelDy=70), CAP("*Cherrapunji*: almost as wet")]),
 ("Could you live with that much rain? Follow for more maps.", C(91, 24.8, 9), C(91, 24.8, 8), [IN(0), ML(0, "solid", "MEGHALAYA"), P(*MAW, "MAWSYNRAM", 0), FOLLOW, CAP("could you live with *that much rain*?")]),
]
if __name__ == "__main__":
    mode, slug = sys.argv[1], sys.argv[2]; spec = SPECS[slug]; d = os.path.join(HERE, slug); os.makedirs(d, exist_ok=True)
    if mode == "sents": json.dump([s[0] for s in spec], open(os.path.join(d, "sents.json"), "w"), indent=1)
    else:
        tm = json.load(open(os.path.join(d, "vo.json"))); shots = []
        for i, (txt, a, b, els) in enumerate(spec):
            st = 0 if i == 0 else tm[i]["start"]; en = tm[i + 1]["start"] if i + 1 < len(tm) else tm[i]["end"] + 1.2
            sh={"start": round(st, 3), "end": round(en, 3), "elements": els}
            if a: sh["cam"]={"from": a, "to": b}
            else: sh["bg"]="dark"
            shots.append(sh)
        json.dump({"vo": "vo.wav", "shots": shots}, open(os.path.join(d, "scene.json"), "w"), indent=1)
        print(slug, "dur", shots[-1]["end"])
