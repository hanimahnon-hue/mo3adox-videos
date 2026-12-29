"""Specs for 2026-12-29 geo shorts (5, question hooks). usage: python3 geo_specs.py sents|scene SLUG"""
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
import math
def CIRC(lon, lat, r, n=40, wob=0.0):
    return [[lon + r * (1 + wob * math.sin(5 * i * 2 * math.pi / n)) * math.cos(2 * math.pi * i / n) / math.cos(math.radians(lat)), lat + r * (1 + wob * math.sin(5 * i * 2 * math.pi / n)) * math.sin(2 * math.pi * i / n)] for i in range(n + 1)]

# 1 ---------------- Russia 11 time zones
KAL, MOS, PKC = (20.5, 54.7), (37.6, 55.75), (158.65, 53.0)
RU = lambda t0=0, s="tint", lab=None: R(["Russia"], "red", lab, t0, style=s, labelAt=[95, 63])
TZ = lambda t0=0: [LON(lo, "", t0 + 0.1 * k, "white") for k, lo in enumerate(range(30, 181, 15))]
SPECS["russia_11_time_zones"] = [
 ("Why is it 6 p.m. in one part of Russia, when it's only 8 a.m. in another?", C(60, 58, 200), C(100, 60, 190), [RU(0.1, "solid"), P(*KAL, "8 AM", 0.6), P(*PKC, "6 PM", 1.2), TIT("WHY IS IT 6 PM HERE AND 8 AM THERE?", 0.1), CAP("*6 p.m.* here, *8 a.m.* there?")]),
 ("Russia has eleven time zones.", C(100, 60, 120), C(100, 60, 190), [RU(0.1, "solid", "RUSSIA"), NUM("11 TIME ZONES", 0.6, y=1300), CAP("Russia has *eleven* time zones")]),
 ("Only France has more, and that's thanks to its islands around the world.", C(20, 30, 200), C(20, 30, 190), [RU(0), R(["France"], "blue", "FRANCE", 0.2, labelAt=[2.5, 46.5]), CAP("only *France* has more")]),
 ("In the far west is Kaliningrad, squeezed between Poland and Lithuania.", C(21, 54.8, 8), C(21, 54.8, 6), [RU(0, "solid"), R(["Poland"], "white", "POLAND", 0.3, style="tint", labelAt=[19.5, 52.5]), R(["Lithuania"], "green", "LITHUANIA", 0.6, style="tint", labelAt=[24, 55.6]), P(*KAL, "KALININGRAD", 0.2), CAP("*Kaliningrad*: *Poland* & *Lithuania*")]),
 ("Its clocks run on U T C plus two.", C(21, 54.8, 6), C(21, 54.8, 5), [RU(0, "solid"), P(*KAL, "KALININGRAD", 0), NUM("UTC+2", 0.3, y=1300, size=150), CAP("clocks on *UTC+2*")]),
 ("In the far east is Kamchatka, on the Pacific.", C(158, 56, 22), C(159, 55, 16), [RU(0, "solid"), P(*PKC, "KAMCHATKA", 0.3), CAP("*Kamchatka*, on the Pacific")]),
 ("There, it's U T C plus twelve.", C(159, 55, 16), C(159, 55, 14), [RU(0, "solid"), P(*PKC, "KAMCHATKA", 0), NUM("UTC+12", 0.3, y=1300, size=150), CAP("there it's *UTC+12*")]),
 ("So when it's 8 a.m. in Kaliningrad, it's already 6 p.m. in Kamchatka.", None, None, [CARD(["KALININGRAD", "*8:00 AM*", "", "KAMCHATKA", "*6:00 PM*"], 0.2, stagger=0.9)]),
 ("That's a ten hour gap inside one country.", C(100, 60, 190), C(100, 60, 180), [RU(0), *TZ(0.1), P(*KAL, "", 0), P(*PKC, "", 0), NUM("10 HOURS", 0.5, y=1300), CAP("a *10-hour* gap in one country")]),
 ("Russia stretches nearly halfway around the world.", C(100, 55, 230), C(100, 55, 220), [RU(0, "glow"), PATH([KAL, (60, 57), (100, 60), (140, 60), PKC], 0.2, 1.8), CAP("nearly *halfway* around the world")]),
 ("What time is it where you are? Follow for more maps.", C(100, 60, 190), C(100, 60, 180), [RU(0, "solid", "RUSSIA"), FOLLOW, CAP("what *time* is it where you are?")]),
]

# 2 ---------------- Congo crosses the Equator twice
CONGO = [(28.6, -11.0), (27.3, -8.8), (26.6, -7.0), (26.2, -5.0), (25.9, -3.0), (25.5, -1.0), (25.2, 0.5), (24.3, 1.0), (23.0, 1.6), (21.5, 2.1), (19.9, 1.8), (18.7, 0.9), (18.26, 0.05), (17.5, -1.0), (16.4, -2.2), (15.6, -3.5), (15.3, -4.3), (14.1, -5.0), (13.4, -5.8), (12.4, -6.05)]
CR = lambda t0=0, dur=0.1: PATH(CONGO, t0, dur, "blue", False)
EQ = lambda t0=0: LAT(0, "EQUATOR", t0, "yellow")
DRC = lambda t0=0, s="tint", lab=None: R(["Dem. Rep. Congo"], "orange", lab, t0, style=s, labelAt=[23.5, -3.5])
SPECS["congo_equator_twice"] = [
 ("Which river crosses the Equator twice?", C(20, 0, 70), C(20, -2, 32), [EQ(0.2), CR(0.4, 2.2), TIT("WHICH RIVER CROSSES THE EQUATOR TWICE?", 0.1), CAP("which river crosses it *twice*?")]),
 ("It's the Congo River, in central Africa.", C(21, -3, 32), C(21, -3, 30), [DRC(0), EQ(0), CR(), TIT("THE CONGO RIVER", 0.2), CAP("the *Congo River*")]),
 ("It starts south of the Equator, near Zambia.", C(27, -9, 16), C(27.5, -9.5, 13), [R(["Zambia"], "green", "ZAMBIA", 0.1, labelAt=[28, -13.5]), DRC(0), CR(), D(28.6, -11.0, "START", 0.4), CAP("starts near *Zambia*")]),
 ("Then it flows north through the Democratic Republic of the Congo.", C(25, -4, 22), C(25, -3, 20), [DRC(0.1, "solid", "DR CONGO"), EQ(0), PATH(CONGO[:7], 0.2, 1.8, "blue", False), CAP("north through *DR Congo*")]),
 ("It crosses the Equator once, heading north.", C(25, 0, 10), C(25, 0.3, 8), [DRC(0), EQ(0), CR(), D(25.4, 0.0, "CROSSING #1", 0.3, labelDx=-40), CAP("crossing *#1*, heading north")]),
 ("Then it curves west, and crosses it again heading south.", C(20, 0.5, 14), C(18.5, 0, 10), [DRC(0), EQ(0), CR(), D(25.4, 0.0, "#1", 0, labelDy=-50), D(18.26, 0.05, "CROSSING #2", 0.6, labelDy=60), CAP("crossing *#2*, heading south")]),
 ("It's about twenty nine hundred miles long.", C(21, -3, 32), C(21, -3, 29), [DRC(0), EQ(0), CR(), NUM("≈2,900 MILES", 0.3, y=1300), CAP("about *2,900 miles* long")]),
 ("And it's the deepest river ever measured, over seven hundred feet in places.", C(16, -4, 10), C(15.5, -4.5, 8), [DRC(0), CR(), NUM("720 FT DEEP", 0.4, y=1300), CAP("the *deepest* river: over *700 feet*")]),
 ("Two capitals, Kinshasa and Brazzaville, face each other across it.", C(15.3, -4.3, 2.0), C(15.3, -4.3, 1.5), [DRC(0, "solid"), R(["Congo"], "green", "REP. CONGO", 0.2, labelAt=[15.0, -3.85]), CR(), P(15.31, -4.33, "KINSHASA", 0.3, labelDy=70), P(15.24, -4.27, "BRAZZAVILLE", 0.7, labelDy=-60), CAP("*Kinshasa* and *Brazzaville*")]),
 ("Then it pours into the Atlantic Ocean.", C(13, -6, 6), C(12.8, -6, 5), [DRC(0), R(["Angola"], "purple", "ANGOLA", 0.2, labelAt=[13.8, -7.4]), CR(), D(12.4, -6.05, "ATLANTIC", 0.4, labelDx=-110), CAP("into the *Atlantic*")]),
 ("Did you know that? Follow for more maps.", C(20, -2, 34), C(20, -2, 31), [DRC(0, "solid"), EQ(0), CR(), FOLLOW, CAP("did you *know* that?")]),
]

# 3 ---------------- Lake Chad shrinking
LC = (14.1, 13.2)
OLD = [[13.3,13.9],[13.7,14.35],[14.3,14.2],[14.7,13.8],[15.2,13.4],[15.1,12.9],[14.6,12.6],[14.1,12.7],[13.6,13.0],[13.2,13.4],[13.3,13.9]]
NEW = [[14.2, 13.9], [14.5, 13.7], [14.6, 13.3], [14.5, 13.0], [14.25, 13.0], [14.1, 13.3], [14.0, 13.6], [14.2, 13.9]]
L4 = ["Chad", "Niger", "Nigeria", "Cameroon"]
SPECS["lake_chad_shrinking"] = [
 ("Where did ninety percent of this lake go?", C(15, 10, 70), C(14.2, 13.2, 7), [R([], "blue", None, 0.3, poly=OLD), TIT("WHERE DID 90% OF THIS LAKE GO?", 0.1), NUM("−90%", 1.0, y=1300, size=150), CAP("where did *90%* of it go?")]),
 ("It's Lake Chad, in Africa.", C(14.2, 13.2, 7), C(14.2, 13.2, 6.5), [R([], "blue", None, 0, poly=OLD), TIT("LAKE CHAD", 0.2), CAP("*Lake Chad*, Africa")]),
 ("Four countries share it: Chad, Niger, Nigeria and Cameroon.", C(14.2, 13.2, 7), C(14.2, 13.2, 6.5), [R(["Chad"], "orange", "CHAD", 0.2, labelAt=[16.2, 13.8]), R(["Niger"], "green", "NIGER", 0.7, labelAt=[12.4, 14.9]), R(["Nigeria"], "purple", "NIGERIA", 1.2, labelAt=[12.2, 11.8]), R(["Cameroon"], "red", "CAMEROON", 1.6, labelAt=[14.8, 11.0]), R([], "blue", None, 0, poly=OLD), CAP("*Chad*, *Niger*, *Nigeria*, *Cameroon*")]),
 ("In 1963, it covered about ten thousand square miles.", C(14.2, 13.2, 5), C(14.2, 13.2, 4.5), [R(L4, "orange", None, 0, style="tint"), R([], "blue", None, 0, poly=OLD), NUM("1963", 0.2, y=1200), NUM("≈10,000 SQ MI", 0.6, y=1360, size=110), CAP("*1963*: about *10,000 sq mi*")]),
 ("Today, it's less than six hundred square miles.", C(14.2, 13.2, 4.5), C(14.3, 13.3, 4.0), [R(L4, "orange", None, 0, style="tint"), R([], "white", None, 0, poly=OLD, style="tint"), R([], "blue", None, 0.4, poly=NEW), NUM("< 600 SQ MI", 0.6, y=1360, size=110), CAP("today: under *600 sq mi*")]),
 ("Drought, heavy water use and climate change all drained it.", C(14.3, 13.3, 4.0), C(14.3, 13.3, 3.6), [R(L4, "orange", None, 0, style="tint"), R([], "blue", None, 0, poly=NEW), TIT("DROUGHT · WATER USE · CLIMATE", 0.3), CAP("*drought*, *water use*, *climate change*")]),
 ("Where water once stood, there's now sand and swamp.", C(14.2, 13.2, 4.0), C(14.2, 13.2, 3.6), [R(L4, "orange", None, 0, style="tint"), R([], "yellow", None, 0.2, poly=OLD, style="tint"), R([], "blue", None, 0, poly=NEW), CAP("now *sand* and *swamp*")]),
 ("Yet nearly forty million people depend on its basin.", C(15, 13, 20), C(15, 13, 18), [R(L4, "orange", None, 0.1, style="tint"), R([], "blue", None, 0, poly=NEW), NUM("≈40 MILLION PEOPLE", 0.4, y=1300, size=100), CAP("nearly *40 million* people depend on it")]),
 ("Did you know a lake could vanish like this? Follow for more maps.", C(14.2, 13.2, 7), C(14.2, 13.2, 6), [R([], "white", None, 0, poly=OLD, style="tint"), R([], "blue", None, 0, poly=NEW), FOLLOW, CAP("a lake can *vanish* like this?")]),
]

# 4 ---------------- Andes longest range
ANDES = [(-67.5, 10.4), (-70.5, 9.0), (-72.5, 7.5), (-74.5, 4.5), (-76.5, 1.5), (-78.5, -1.0), (-79.3, -4.5), (-77.8, -8.5), (-75.5, -12.0), (-71.5, -15.5), (-68.8, -17.8), (-67.8, -22.0), (-68.8, -27.0), (-70.0, -32.65), (-70.8, -37.0), (-71.6, -42.0), (-72.8, -47.0), (-73.3, -51.0), (-71.0, -54.0), (-68.5, -55.0)]
AND = lambda t0=0, dur=0.1: PATH(ANDES, t0, dur, "white", False)
A7 = ["Venezuela", "Colombia", "Ecuador", "Peru", "Bolivia", "Chile", "Argentina"]
ACO = (-70.01, -32.65)
SPECS["andes_longest"] = [
 ("Where is the longest mountain range on land?", C(-30, 10, 160), C(-66, -20, 62), [R(["@south_america"], "orange", None, 0.8, style="tint"), AND(1.0, 1.6), TIT("WHERE IS THE LONGEST MOUNTAIN RANGE ON LAND?", 0.1), CAP("the *longest* range on land?")]),
 ("It's the Andes.", C(-66, -20, 62), C(-66, -20, 60), [R(["@south_america"], "orange", None, 0, style="tint"), AND(), TIT("THE ANDES", 0.2), CAP("the *Andes*")]),
 ("It runs more than four thousand miles, from Venezuela to the tip of Chile.", C(-66, -20, 62), C(-66, -20, 58), [R(["Venezuela"], "green", "VENEZUELA", 0.2, labelAt=[-66, 7.5]), R(["Chile"], "red", "CHILE", 0.6, labelAt=[-63, -45]), AND(), NUM("4,000+ MILES", 0.9, y=1300, size=110), CAP("over *4,000 miles* long")]),
 ("It passes through seven countries.", C(-66, -20, 62), C(-66, -20, 60), [R(A7, "orange", None, 0.1, style="tint"), AND(), NUM("7 COUNTRIES", 0.4, y=1300), CAP("through *seven* countries")]),
 ("Venezuela, Colombia, Ecuador and Peru.", C(-74, 0, 28), C(-74, -2, 26), [R(["Venezuela"], "green", "VENEZUELA", 0.1, labelAt=[-66, 7.5]), R(["Colombia"], "yellow", "COLOMBIA", 0.4, labelAt=[-73, 3.5]), R(["Ecuador"], "blue", "ECUADOR", 0.7, labelAt=[-78.2, -1.5]), R(["Peru"], "red", "PERU", 1.0, labelAt=[-74.5, -9.5]), AND(), CAP("*Venezuela*, *Colombia*, *Ecuador*, *Peru*")]),
 ("Then Bolivia, Chile and Argentina.", C(-67, -30, 40), C(-67, -32, 36), [R(["Bolivia"], "green", "BOLIVIA", 0.1, labelAt=[-64.5, -16.5]), R(["Chile"], "red", "CHILE", 0.4, labelAt=[-72.5, -38]), R(["Argentina"], "blue", "ARGENTINA", 0.7, labelAt=[-64.5, -35]), AND(), CAP("*Bolivia*, *Chile*, *Argentina*")]),
 ("Its highest peak is Aconcagua, in Argentina.", C(-70, -32.6, 8), C(-70, -32.65, 5), [R(["Argentina"], "blue", "ARGENTINA", 0, labelAt=[-69.0, -33.6]), R(["Chile"], "red", None, 0, style="tint"), P(*ACO, "ACONCAGUA", 0.3), CAP("highest peak: *Aconcagua*")]),
 ("It's nearly twenty three thousand feet high.", C(-70, -32.65, 5), C(-70, -32.65, 4), [R(["Argentina"], "blue", None, 0), R(["Chile"], "red", None, 0, style="tint"), P(*ACO, "ACONCAGUA", 0), NUM("22,841 FT", 0.3, y=1300), CAP("nearly *23,000 feet*")]),
 ("No mountain outside Asia is taller.", C(-70, -32.65, 6), C(-70, -32.65, 5), [R(["Argentina"], "blue", None, 0), P(*ACO, "ACONCAGUA", 0), TIT("TALLEST OUTSIDE ASIA", 0.3), CAP("tallest *outside Asia*")]),
 ("Have you ever seen the Andes? Follow for more maps.", C(-66, -20, 62), C(-66, -20, 58), [R(A7, "orange", None, 0, style="tint"), AND(), FOLLOW, CAP("have you *seen* the Andes?")]),
]

# 5 ---------------- Amazon discharge
AMZ = [(-73.7, -10.5), (-74.4, -8.4), (-74.6, -6.5), (-73.8, -4.6), (-73.25, -3.75), (-71.5, -4.0), (-69.95, -4.2), (-67.5, -3.4), (-65.0, -3.3), (-62.5, -3.6), (-60.0, -3.2), (-57.5, -2.8), (-54.7, -2.4), (-52.5, -1.6), (-50.5, -0.5), (-49.5, 0.2)]
AR = lambda t0=0, dur=0.1: PATH(AMZ, t0, dur, "blue", False)
SPECS["amazon_discharge"] = [
 ("Which river carries a fifth of all the river water flowing into the oceans?", C(-60, -5, 70), C(-62, -4, 40), [AR(0.3, 2.0), TIT("WHICH RIVER CARRIES 20% OF ALL RIVER WATER?", 0.1), NUM("20%", 0.9, y=1300, size=160), CAP("which river carries *one fifth*?")]),
 ("It's the Amazon.", C(-62, -4, 40), C(-62, -4, 38), [R(["Brazil"], "green", None, 0, style="tint"), AR(), TIT("THE AMAZON", 0.2), CAP("the *Amazon*")]),
 ("It starts high in the Andes of Peru.", C(-74, -8, 16), C(-74, -8, 13), [R(["Peru"], "red", "PERU", 0.1, labelAt=[-76.5, -11]), AR(), D(-73.7, -10.5, "ANDES", 0.4), CAP("starts in the *Andes* of *Peru*")]),
 ("Then it brushes past Colombia and crosses Brazil.", C(-62, -4, 38), C(-62, -4, 35), [R(["Peru"], "red", None, 0, style="tint"), R(["Colombia"], "yellow", "COLOMBIA", 0.1, labelAt=[-73, 3]), R(["Brazil"], "green", "BRAZIL", 0.6, labelAt=[-55, -10]), AR(), CAP("past *Colombia*, across *Brazil*")]),
 ("At its mouth, it pours out over seven million cubic feet of water every second.", C(-50, -0.5, 10), C(-50, -0.3, 8), [R(["Brazil"], "green", None, 0, style="tint"), AR(), D(-49.5, 0.2, "MOUTH", 0.3, labelDx=-110), NUM("7 MILLION FT³/SEC", 0.6, y=1300, size=100), CAP("over *7 million cubic feet* a second")]),
 ("That's more than the next seven biggest rivers combined.", None, None, [CARD(["AMAZON", "*1 RIVER*", "", "IS BIGGER THAN", "*THE NEXT 7*", "*COMBINED*"], 0.2, stagger=0.6, size=95, gap=135)]),
 ("Its fresh water pushes far out into the Atlantic Ocean.", C(-48, 1, 16), C(-47, 1.5, 14), [R(["Brazil"], "green", None, 0, style="tint"), AR(), R([], "teal", None, 0.4, poly=CIRC(-47.5, 2.0, 2.4, 40, 0.1), style="tint"), D(-45.5, 3.5, "ATLANTIC", 0.6), CAP("fresh water far into the *Atlantic*")]),
 ("And not a single bridge crosses its main river.", C(-58, -3, 30), C(-58, -3, 27), [R(["Brazil"], "green", None, 0, style="tint"), AR(), NUM("0 BRIDGES", 0.3, y=1300, size=140, color="red"), CAP("*no bridges* across it")]),
 ("Did you know one river was this powerful? Follow for more maps.", C(-62, -6, 45), C(-62, -6, 42), [R(["Peru", "Colombia", "Brazil"], "green", None, 0, style="tint"), AR(), FOLLOW, CAP("one river *this powerful*?")]),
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
