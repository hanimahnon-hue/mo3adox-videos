"""Specs for today's 10 geo shorts. usage: python3 geo_specs.py sents|scene SLUG"""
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

# 1 ---------------- Maine closest to Africa
QH, BED, SING, GUER = (-66.95, 44.82), (-9.27, 32.55), (-80.03, 26.78), (-16.95, 21.37)
ME = lambda t0=0: S(["Maine"], "blue", "MAINE", t0)
FL = lambda t0=0: S(["Florida"], "green", "FLORIDA", t0)
MA = lambda t0=0: R(["Morocco"], "orange", "MOROCCO", t0)
SPECS["maine_closest_africa"] = [
 ("Which US state is closest to Africa?", C(-50, 30, 110), C(-40, 30, 95), [R(["@africa"], "orange", None, 0.2, style="tint"), R(["United States of America"], "white", None, 0.2, style="tint"), CAP("which state is *closest* to Africa?")]),
 ("Most people guess Florida.", C(-82, 30, 30), C(-82, 28, 26), [FL(0.1), CAP("most people guess *Florida*")]),
 ("But it's actually Maine.", C(-70, 44, 24), C(-69, 45, 18), [ME(0.1), CAP("but it's actually *Maine*")]),
 ("Quoddy Head, in Maine, is the easternmost point of the United States.", C(-68, 45, 14), C(-67, 44.8, 10), [ME(0), P(*QH, "QUODDY HEAD", 0.3), CAP("*Quoddy Head*: easternmost USA")]),
 ("From there, the coast of Morocco is about three thousand one hundred fifty miles away.", C(-38, 37, 90), C(-38, 37, 80), [ME(0), MA(0.2), P(*QH, "QUODDY HEAD", 0), P(*BED, "EL BEDDOUZA", 0.5, labelDy=-60), PATH([QH, BED], 0.4, 1.8), NUM("≈3,150 MILES", 1.6), CAP("to *Morocco*: about *3,150 miles*")]),
 ("Florida is farther south, but it is also much farther west.", C(-42, 33, 100), C(-42, 33, 96), [ME(0), FL(0.1), MA(0), LON(-67, "MAINE", 0.4), LON(-80, "FLORIDA", 0.9), CAP("Florida is much farther *west*")]),
 ("From Florida, the nearest African coast is about four thousand miles away.", C(-48, 26, 90), C(-48, 25, 82), [FL(0), MA(0), P(*SING, "", 0.2), P(*GUER, "W. AFRICA", 0.5), PATH([SING, GUER], 0.3, 1.8, "red"), NUM("≈4,085 MILES", 1.5, color="red"), CAP("from Florida: about *4,000 miles*")]),
 ("Maine just sticks out much farther into the Atlantic.", C(-40, 38, 95), C(-40, 38, 90), [ME(0), MA(0), PATH([QH, BED], 0, 0.1), CAP("Maine sticks out into the *Atlantic*")]),
 ("Did you guess right? Follow for more maps.", C(-40, 36, 100), C(-40, 36, 95), [ME(0), MA(0), FOLLOW, CAP("did you guess *right*?")]),
]

# 2 ---------------- Africa in all four hemispheres
EQ = ["São Tomé and Principe", "Gabon", "Congo", "Dem. Rep. Congo", "Uganda", "Kenya", "Somalia"]
PM = ["Algeria", "Mali", "Burkina Faso", "Togo", "Ghana"]
AF = lambda s="tint", t0=0: R(["@africa"], "orange", None, t0, style=s)
SPECS["africa_four_hemispheres"] = [
 ("Africa is the only continent in all four hemispheres.", C(0, 15, 160), C(18, 3, 85), [AF("glow", 0.1), TIT("ALL 4 HEMISPHERES", 0.6), CAP("in *all four* hemispheres")]),
 ("The equator cuts it into north and south.", C(18, 3, 85), C(18, 3, 80), [AF(), LAT(0, "EQUATOR", 0.2, "yellow"), CAP("the *equator*: north and south")]),
 ("It crosses seven African countries, from Gabon to Somalia.", C(22, 0, 60), C(24, 0, 55), [AF(), LAT(0, "EQUATOR", 0, "yellow"), R(EQ, "yellow", None, 0.2), NUM("7 COUNTRIES", 1.0, y=1300), CAP("*7 countries*, Gabon to Somalia")]),
 ("Then the prime meridian splits east from west.", C(10, 10, 85), C(8, 10, 80), [AF(), LAT(0, "EQUATOR", 0, "yellow"), LON(0, "PRIME MERIDIAN", 0.2, "white"), CAP("the *prime meridian*: east and west")]),
 ("It runs through Algeria, Mali, Burkina Faso, Togo and Ghana.", C(0, 18, 50), C(0, 18, 46), [AF(), LON(0, "0°", 0), R(PM, "blue", None, 0.2), R(["Algeria"], "blue", "ALGERIA", 0.2), R(["Mali"], "blue", "MALI", 0.6), R(["Burkina Faso"], "blue", "BURKINA FASO", 1.0), R(["Ghana"], "blue", "GHANA", 1.4), CAP("Algeria, Mali, Burkina Faso, *Togo*, Ghana")]),
 ("Where the two lines meet, there is only ocean, in the Gulf of Guinea.", C(3, 4, 30), C(1, 1, 20), [AF(), LAT(0, "", 0, "yellow"), LON(0, "", 0), D(0, 0, "0°, 0°", 0.4), CAP("they meet in the *Gulf of Guinea*")]),
 ("That spot is nicknamed Null Island.", C(1, 1, 20), C(0, 0, 14), [AF(), LAT(0, "", 0, "yellow"), LON(0, "", 0), D(0, 0, "NULL ISLAND", 0.1), CAP("nicknamed *Null Island*")]),
 ("So Africa has land in the north, the south, the east and the west.", C(15, 3, 85), C(15, 3, 80), [AF("glow"), LAT(0, "N / S", 0, "yellow"), LON(0, "E / W", 0), CAP("north, south, *east* and *west*")]),
 ("Did you know that? Follow for more maps.", C(18, 3, 85), C(18, 3, 80), [AF("glow"), FOLLOW, CAP("did you know *that*?")]),
]

# 3 ---------------- Rome north of New York
ROME, NYC, CHI, MAD = (12.50, 41.90), (-74.01, 40.71), (-87.63, 41.88), (-3.70, 40.42)
SPECS["rome_north_of_nyc"] = [
 ("Rome is farther north than New York City.", C(-31, 41, 105), C(-31, 41, 100), [R(["Italy"], "green", None, 0.1), R(["United States of America"], "blue", None, 0.1, style="tint"), P(*ROME, "ROME", 0.3), P(*NYC, "NEW YORK", 0.5), CAP("*Rome* is north of *New York*")]),
 ("Most people picture Italy way down south.", C(12, 40, 30), C(12, 41, 26), [R(["Italy"], "green", "ITALY", 0.1), CAP("we picture Italy *way down south*")]),
 ("New York sits at about forty point seven degrees north.", C(-74, 40.7, 14), C(-74, 40.7, 11), [S(["New York"], "blue", None, 0.1, style="tint"), P(*NYC, "NEW YORK", 0.2), LAT(40.71, "40.7°N", 0.4, "yellow"), CAP("New York: *40.7°N*")]),
 ("Rome sits at almost forty two degrees north.", C(12.5, 42, 14), C(12.5, 41.9, 11), [R(["Italy"], "green", None, 0.1, style="tint"), P(*ROME, "ROME", 0.2), LAT(41.9, "41.9°N", 0.4, "yellow"), CAP("Rome: almost *42°N*")]),
 ("That puts Rome level with Chicago.", C(-37, 42, 118), C(-37, 42, 115), [R(["Italy"], "green", None, 0), P(*ROME, "ROME", 0), P(*CHI, "CHICAGO", 0.3), LAT(41.9, "41.9°N", 0.2, "yellow"), CAP("level with *Chicago*")]),
 ("And Madrid is about as far north as New York.", C(-38, 40, 92), C(-38, 40, 90), [R(["Spain"], "orange", None, 0.1), P(*MAD, "MADRID", 0.3), P(*NYC, "NEW YORK", 0.5), LAT(40.5, "≈40.5°N", 0.6, "yellow"), CAP("*Madrid* ≈ *New York*")]),
 ("So why is southern Europe so much warmer?", C(-20, 45, 110), C(-20, 45, 105), [TIT("SO WHY IS IT WARMER?", 0.2), CAP("so why is it *warmer*?")]),
 ("Warm ocean currents like the Gulf Stream carry heat across the Atlantic.", C(-45, 40, 100), C(-40, 42, 95), [PATH([(-80, 27), (-75, 35), (-60, 41), (-40, 46), (-20, 50), (-8, 52)], 0.2, 2.5, "red", False), CAP("the *Gulf Stream* carries the heat")]),
 ("Did you know Rome was this far north? Follow for more maps.", C(-31, 41, 105), C(-31, 41, 100), [R(["Italy"], "green", None, 0), P(*ROME, "ROME", 0), P(*NYC, "NEW YORK", 0), LAT(41.9, "41.9°N", 0, "yellow"), FOLLOW, CAP("did you know *that*?")]),
]

# 4 ---------------- Landlocked South America
SA = lambda: R(["@south_america"], "white", None, 0, style="tint")
BO = lambda t0=0: R(["Bolivia"], "red", "BOLIVIA", t0)
PY = lambda t0=0: R(["Paraguay"], "blue", "PARAGUAY", t0)
SPECS["landlocked_south_america"] = [
 ("South America has twelve countries.", C(-60, -20, 70), C(-60, -20, 64), [R(["@south_america"], "green", None, 0.1, style="tint"), NUM("12", 0.4, y=1250), CAP("*12* countries")]),
 ("Only two of them have no coastline.", C(-60, -20, 64), C(-60, -21, 58), [SA(), R(["Bolivia", "Paraguay"], "orange", None, 0.2), CAP("only *two* have no coast")]),
 ("The first is Bolivia.", C(-64, -17, 32), C(-64, -17, 28), [SA(), BO(0.1), CAP("number one: *Bolivia*")]),
 ("It lost its coast to Chile in the War of the Pacific, more than a hundred and forty years ago.", C(-68, -21, 28), C(-69, -22, 24), [SA(), BO(0), R(["Chile"], "purple", "CHILE", 0.2), R([], "orange", None, 0, poly=[[-70.4, -21.5], [-68.2, -21.5], [-67.0, -23.0], [-67.4, -24.5], [-70.6, -25.4], [-70.4, -21.5]]), NUM("1879–1884", 1.2, y=1300, size=110), CAP("lost to *Chile*: the War of the Pacific")]),
 ("The second is Paraguay.", C(-58, -23, 28), C(-58, -23, 24), [SA(), BO(0), PY(0.1), CAP("number two: *Paraguay*")]),
 ("It reaches the Atlantic by river, down the Paraguay and Paraná rivers.", C(-58, -28, 34), C(-58, -30, 30), [SA(), PY(0), PATH([(-57.6, -25.3), (-58.6, -27.4), (-60.0, -31.0), (-58.5, -34.0)], 0.3, 2.0, "teal", False), CAP("to the Atlantic *by river*")]),
 ("Every other country touches the Pacific, the Atlantic or the Caribbean.", C(-60, -18, 66), C(-60, -18, 62), [R(["@south_america"], "green", None, 0.1), BO(0), PY(0), CAP("everyone else has a *coast*")]),
 ("Could you name both without a map? Follow for more maps.", C(-60, -20, 62), C(-60, -20, 58), [SA(), BO(0), PY(0), FOLLOW, CAP("could you name *both*?")]),
]

# 5 ---------------- Canberra compromise
SYD, MEL, CBR = (151.21, -33.87), (144.96, -37.81), (149.13, -35.28)
AU = lambda: R(["Australia"], "white", None, 0, style="tint")
SPECS["canberra_compromise"] = [
 ("Australia's capital is not Sydney, and it's not Melbourne.", C(134, -27, 50), C(140, -30, 40), [AU(), P(*SYD, "SYDNEY", 0.3, "red"), P(*MEL, "MELBOURNE", 0.9, "red"), CAP("not *Sydney*, not *Melbourne*")]),
 ("It's Canberra.", C(147, -35, 16), C(149, -35.3, 10), [S(["Australian Capital Territory"], "yellow", None, 0.1, set="provinces"), P(*CBR, "CANBERRA", 0.2), CAP("it's *Canberra*")]),
 ("In 1901, Sydney and Melbourne both wanted to be the capital.", C(147, -35, 18), C(147, -35.5, 16), [S(["New South Wales"], "blue", "NEW SOUTH WALES", 0.1, set="provinces", labelAt=[146, -32]), S(["Victoria"], "red", "VICTORIA", 0.3, set="provinces"), P(*SYD, "SYDNEY", 0.4), P(*MEL, "MELBOURNE", 0.6), NUM("1901", 0.8, y=1300), CAP("both wanted to be the *capital*")]),
 ("So the constitution said the capital must be in New South Wales, but at least one hundred miles from Sydney.", C(149, -34.5, 12), C(149.5, -34.6, 10), [S(["New South Wales"], "blue", None, 0, set="provinces", style="tint"), P(*SYD, "SYDNEY", 0), PATH([SYD, CBR], 1.0, 1.5), P(*CBR, "", 2.0), NUM("100+ MILES", 2.2, y=1300), CAP("in NSW, but *100+ miles* from Sydney")]),
 ("Melbourne would host Parliament until the new capital was ready.", C(145, -37.8, 10), C(145, -37.8, 8), [S(["Victoria"], "red", None, 0, set="provinces", style="tint"), P(*MEL, "MELBOURNE", 0.2), CAP("*Melbourne* hosted Parliament meanwhile")]),
 ("The site was chosen in 1908, and named Canberra in 1913.", C(149, -35.3, 8), C(149.1, -35.3, 6), [S(["Australian Capital Territory"], "yellow", None, 0.1, set="provinces"), P(*CBR, "CANBERRA", 0.2), NUM("1908 → 1913", 0.6, y=1300, size=110), CAP("chosen *1908*, named *1913*")]),
 ("Parliament finally moved there in 1927.", C(149.1, -35.3, 6), C(149.1, -35.3, 5), [S(["Australian Capital Territory"], "yellow", None, 0, set="provinces"), P(*CBR, "CANBERRA", 0), NUM("1927", 0.3, y=1300), CAP("Parliament moved in *1927*")]),
 ("A whole capital city, built as a compromise.", C(147, -35, 18), C(147, -35, 16), [S(["Australian Capital Territory"], "yellow", None, 0, set="provinces"), P(*SYD, "SYDNEY", 0), P(*MEL, "MELBOURNE", 0), P(*CBR, "CANBERRA", 0), CAP("a city built as a *compromise*")]),
 ("Did you know Canberra was the capital? Follow for more maps.", C(134, -28, 48), C(134, -28, 44), [AU(), P(*CBR, "CANBERRA", 0), FOLLOW, CAP("did you know *that*?")]),
]

# 6 ---------------- Egypt along the Nile
NILE = [(31.0, 31.5), (31.2, 30.05), (31.25, 29.0), (30.8, 28.0), (31.2, 27.2), (32.7, 26.0), (32.6, 25.0), (32.9, 24.1), (32.0, 22.0)]
DELTA = [[29.9, 31.2], [31.2, 30.0], [32.4, 31.2], [31.9, 31.6], [30.9, 31.6], [29.9, 31.2]]
VALLEY = [[30.9, 30.1], [31.5, 30.1], [31.4, 28.5], [31.5, 27.0], [33.0, 26.0], [33.1, 24.0], [32.7, 23.9], [32.5, 25.0], [32.4, 26.0], [31.0, 27.1], [30.6, 28.0], [30.9, 29.3], [30.9, 30.1]]
EG = lambda s="tint", t0=0: R(["Egypt"], "orange", None, t0, style=s)
GREEN = lambda t0=0: [R([], "green", None, t0, poly=DELTA), R([], "green", None, t0, poly=VALLEY)]
SPECS["egypt_nile_95"] = [
 ("Egypt covers about one million square kilometers.", C(30, 27, 30), C(30, 27, 26), [R(["Egypt"], "orange", "EGYPT", 0.1), NUM("≈1 MILLION KM²", 0.5, y=1300, size=110), CAP("about *1 million km²*")]),
 ("That's about the size of Texas and New Mexico combined.", C(30, 27, 34), C(30, 27, 32), [EG(), S(["Texas", "New Mexico"], "blue", "TEXAS + NEW MEXICO", 0.1, moveTo=[29.7, 26.8], moveAt=0.3, moveDur=1.2), CAP("about *Texas + New Mexico*")]),
 ("But almost all Egyptians live in one thin green line.", C(31, 27, 20), C(31, 27, 18), [EG(), PATH(NILE, 0.1, 1.6, "teal", False), *GREEN(0.6), CAP("one thin *green line*")]),
 ("About ninety five percent of them live along the Nile.", C(31, 27, 20), C(31, 27, 18), [EG(), *GREEN(0), PATH(NILE, 0, 0.1, "teal", False), NUM("95%", 0.3, y=1300, size=160), CAP("*95%* live along the *Nile*")]),
 ("That's more than a hundred million people.", C(31, 28, 18), C(31, 28.5, 16), [EG(), *GREEN(0), PATH(NILE, 0, 0.1, "teal", False), NUM("100+ MILLION", 0.3, y=1300), CAP("*100 million+* people")]),
 ("The rest of the country is mostly desert.", C(28, 26, 22), C(28, 26, 20), [R(["Egypt"], "yellow", None, 0.1, style="tint"), *GREEN(0), CAP("the rest is mostly *desert*")]),
 ("The Nile valley and delta hold most of Egypt's farmland.", C(31.3, 29.5, 10), C(31.3, 30, 8), [EG(), *GREEN(0.1), PATH(NILE, 0, 0.1, "teal", False), CAP("the valley and *delta* feed Egypt")]),
 ("And Cairo sits right where the valley opens into the delta.", C(31.2, 30.3, 6), C(31.2, 30.1, 4.5), [EG(), *GREEN(0), P(31.24, 30.04, "CAIRO", 0.3), CAP("*Cairo*: where valley meets delta")]),
 ("Did you know that? Follow for more maps.", C(31, 27, 20), C(31, 27, 18), [EG(), *GREEN(0), PATH(NILE, 0, 0.1, "teal", False), FOLLOW, CAP("did you know *that*?")]),
]

# 7 ---------------- Morocco on two seas
MOR = lambda t0=0, s="solid": R(["Morocco"], "red", "MOROCCO", t0, style=s, labelAt=[-7, 31.5])
ATL = [[-6.0, 35.8], [-8.0, 33.4], [-9.8, 31.0], [-9.7, 29.4], [-11.5, 28.1], [-13.2, 27.0], [-15.0, 24.5], [-16.9, 21.4]]
MED = [[-5.9, 35.8], [-5.3, 35.9], [-4.3, 35.2], [-2.9, 35.3], [-2.2, 35.1]]
SPECS["morocco_two_seas"] = [
 ("Only one country in Africa has a coast on both the Atlantic and the Mediterranean.", C(10, 12, 95), C(5, 20, 80), [R(["@africa"], "orange", None, 0.1, style="tint"), CAP("only *one* African country touches *both*")]),
 ("It's Morocco.", C(-8, 29, 30), C(-8, 30, 24), [MOR(0.1), CAP("it's *Morocco*")]),
 ("Its west coast faces the Atlantic Ocean.", C(-10, 28, 26), C(-10, 28, 24), [MOR(0), PATH(ATL, 0.2, 1.6, "blue", False), TIT("ATLANTIC", 0.4, y=900), CAP("west: the *Atlantic*")]),
 ("Its north coast faces the Mediterranean Sea.", C(-4, 35, 12), C(-4, 35.2, 10), [MOR(0), PATH(MED, 0.2, 1.4, "teal", False), TIT("MEDITERRANEAN", 0.4, y=600), CAP("north: the *Mediterranean*")]),
 ("The two meet at the Strait of Gibraltar.", C(-5.6, 35.6, 8), C(-5.6, 35.7, 6), [MOR(0), R(["Spain"], "white", None, 0, style="tint"), D(-5.6, 35.95, "STRAIT OF GIBRALTAR", 0.3, labelDy=-60), CAP("they meet at *Gibraltar*")]),
 ("Algeria, Tunisia, Libya and Egypt only touch the Mediterranean.", C(12, 30, 50), C(12, 30, 46), [MOR(0), R(["Algeria", "Tunisia", "Libya", "Egypt"], "teal", None, 0.1), R(["Algeria"], "teal", "ALGERIA", 0.1), R(["Libya"], "teal", "LIBYA", 0.6), R(["Egypt"], "teal", "EGYPT", 1.0), CAP("no *Atlantic* coast")]),
 ("Mauritania, Senegal and the rest of West Africa only touch the Atlantic.", C(-8, 15, 45), C(-8, 15, 42), [MOR(0), R(["Mauritania", "Senegal", "Gambia", "Guinea-Bissau", "Guinea", "Sierra Leone", "Liberia", "Côte d'Ivoire", "Ghana", "Togo", "Benin", "Nigeria"], "blue", None, 0.1), R(["Mauritania"], "blue", "MAURITANIA", 0.1), R(["Senegal"], "blue", "SENEGAL", 0.6), CAP("no *Mediterranean* coast")]),
 ("Morocco is the only one with both.", C(-8, 30, 30), C(-7, 31, 26), [MOR(0, "glow"), PATH(ATL, 0, 0.1, "blue", False), PATH(MED, 0, 0.1, "teal", False), CAP("Morocco has *both*")]),
 ("Did you know that? Follow for more maps.", C(-8, 30, 28), C(-8, 30, 26), [MOR(0, "glow"), FOLLOW, CAP("did you know *that*?")]),
]

# 8 ---------------- Lake Titicaca
TT = [[-69.95, -15.25], [-69.7, -15.25], [-69.2, -15.6], [-68.75, -16.2], [-68.65, -16.4], [-68.9, -16.45], [-69.1, -16.25], [-69.55, -15.95], [-70.05, -15.75], [-70.0, -15.45], [-69.95, -15.25]]
LAKE = lambda t0=0: R([], "teal", None, t0, poly=TT)
SPECS["titicaca_highest_lake"] = [
 ("This lake is more than two miles above sea level.", C(-69.3, -15.8, 5), C(-69.3, -15.8, 3.6), [LAKE(0.2), NUM("2+ MILES UP", 0.6, y=1300), CAP("*2 miles* above sea level")]),
 ("It's Lake Titicaca, on the border of Peru and Bolivia.", C(-68, -15, 22), C(-68.5, -15.5, 16), [R(["Peru"], "orange", "PERU", 0.1, labelAt=[-73.5, -12]), R(["Bolivia"], "green", "BOLIVIA", 0.3, labelAt=[-65.5, -16.5]), LAKE(0.1), CAP("*Lake Titicaca*: Peru & Bolivia")]),
 ("Its surface sits about twelve thousand five hundred feet high.", C(-69.3, -15.8, 5), C(-69.3, -15.8, 4.5), [LAKE(0), NUM("12,500 FT", 0.3, y=1300, size=150), CAP("about *12,500 feet* high")]),
 ("It's often called the highest navigable lake in the world.", C(-69.3, -15.8, 4.5), C(-69.3, -15.8, 4), [LAKE(0), PATH([(-70.0, -15.83), (-69.6, -15.75), (-69.1, -16.1)], 0.3, 1.8, "white"), TIT("HIGHEST NAVIGABLE LAKE", 0.5), CAP("the highest *navigable* lake")]),
 ("Real ships cross it, not just small boats.", C(-69.3, -15.8, 4), C(-69.3, -15.8, 3.8), [LAKE(0), PATH([(-70.0, -15.83), (-69.6, -15.75), (-69.1, -16.1)], 0, 0.1, "white"), P(-70.02, -15.84, "PUNO", 0.2), CAP("big boats *sail* here")]),
 ("It covers about thirty two hundred square miles.", C(-69.3, -15.8, 5), C(-69.3, -15.8, 4.6), [LAKE(0), NUM("≈3,200 MI²", 0.3, y=1300), CAP("about *3,200 square miles*")]),
 ("That makes it the largest lake in South America.", C(-62, -20, 60), C(-66, -17, 40), [R(["@south_america"], "white", None, 0, style="tint"), LAKE(0), D(-69.3, -15.8, "TITICACA", 0.3), CAP("the *largest lake* in South America")]),
 ("Would you sail twelve thousand feet up? Follow for more maps.", C(-68.5, -15.8, 14), C(-68.8, -15.8, 12), [R(["Peru"], "orange", None, 0, style="tint"), R(["Bolivia"], "green", None, 0, style="tint"), LAKE(0), FOLLOW, CAP("would you *sail* up here?")]),
]

# 9 ---------------- Greenland vs Denmark
GL = lambda t0=0, s="solid": R(["Greenland"], "teal", "GREENLAND", t0, style=s)
DK = lambda t0=0: R(["Denmark"], "red", "DENMARK", t0)
SPECS["greenland_vs_denmark"] = [
 ("Greenland is part of the Kingdom of Denmark.", C(-16, 64, 80), C(-15, 63, 76), [GL(0.1), DK(0.4), CAP("part of *Denmark*'s kingdom")]),
 ("But Greenland is about fifty times bigger than Denmark.", C(-20, 63, 64), C(-25, 68, 60), [GL(0), R(["Denmark"], "red", "DENMARK", 0, moveTo=[-40, 70], moveAt=0.3, moveDur=1.5), NUM("≈50×", 1.6, y=1350, size=170), CAP("about *50 times* bigger")]),
 ("Denmark covers about forty three thousand square kilometers.", C(10, 56, 12), C(10, 56, 10), [DK(0.1), NUM("43,000 KM²", 0.4, y=1300), CAP("Denmark: about *43,000 km²*")]),
 ("Greenland covers more than two point one million.", C(-42, 72, 70), C(-42, 72, 60), [GL(0.1), NUM("2.1 MILLION KM²", 0.4, y=1300, size=110), CAP("Greenland: *2.1 million km²*")]),
 ("It's the largest island in the world.", C(-42, 72, 60), C(-42, 72, 56), [GL(0, "glow"), TIT("WORLD'S LARGEST ISLAND", 0.3), CAP("the *largest island* on Earth")]),
 ("About eighty percent of it is covered by ice.", C(-42, 72, 56), C(-42, 72, 52), [GL(0), R(["Greenland"], "white", None, 0.3, style="tint"), NUM("≈80% ICE", 0.5, y=1300), CAP("about *80%* is ice")]),
 ("Yet fewer than sixty thousand people live there.", C(-45, 66, 40), C(-50, 64.5, 30), [GL(0, "tint"), P(-51.72, 64.18, "NUUK", 0.3), NUM("< 60,000 PEOPLE", 0.6, y=1300, size=110), CAP("fewer than *60,000* people")]),
 ("Did you know Greenland was this big? Follow for more maps.", C(-16, 64, 80), C(-16, 64, 76), [GL(0, "glow"), DK(0), FOLLOW, CAP("did you know *that*?")]),
]

# 10 ---------------- Canada–US border
BORDER_STATES = ["Alaska", "Washington", "Idaho", "Montana", "North Dakota", "Minnesota", "Michigan", "Ohio", "Pennsylvania", "New York", "Vermont", "New Hampshire", "Maine"]
CA = lambda t0=0: R(["Canada"], "red", "CANADA", t0, labelAt=[-100, 58])
US = lambda t0=0: R(["United States of America"], "blue", "USA", t0, labelAt=[-98, 38])
P49 = [(-123.3, 49.0), (-95.15, 49.0)]
SPECS["canada_us_border"] = [
 ("The longest border between two countries is between Canada and the United States.", C(-100, 52, 90), C(-100, 50, 80), [CA(0.1), US(0.4), TIT("WORLD'S LONGEST BORDER", 0.8), CAP("the *longest border* on Earth")]),
 ("It runs about fifty five hundred miles.", C(-100, 52, 80), C(-100, 52, 76), [CA(0), US(0), NUM("≈5,500 MILES", 0.3, y=1350), CAP("about *5,500 miles*")]),
 ("Thirteen US states touch it, from Alaska to Maine.", C(-118, 53, 105), C(-115, 52, 100), [R(["Canada"], "red", None, 0, style="tint"), S(BORDER_STATES, "yellow", None, 0.1), S(["Alaska"], "yellow", "ALASKA", 0.2), S(["Maine"], "yellow", "MAINE", 0.8), NUM("13 STATES", 1.0, y=1350), CAP("*13 states*, Alaska to Maine")]),
 ("A long straight stretch follows the forty ninth parallel.", C(-108, 49, 40), C(-108, 49, 36), [CA(0), US(0), PATH(P49, 0.2, 2.0, "yellow", False), LAT(49, "49°N", 0.5, "yellow"), CAP("a straight line: the *49th parallel*")]),
 ("Through the Great Lakes, the line runs right across the water.", C(-83, 45, 22), C(-82, 44.5, 20), [CA(0), US(0), D(-87.5, 47.5, "LAKE SUPERIOR", 0.3), D(-81.0, 42.3, "LAKE ERIE", 0.7), CAP("right across the *Great Lakes*")]),
 ("And Alaska has its own long border with Canada's Yukon and British Columbia.", C(-138, 62, 40), C(-138, 61, 36), [S(["Alaska"], "blue", "ALASKA", 0.1), S(["Yukon"], "red", "YUKON", 0.4, set="provinces"), S(["British Columbia"], "red", "BRITISH COLUMBIA", 0.7, set="provinces", labelAt=[-124, 54]), LON(-141, "141°W", 0.6, "yellow"), CAP("*Alaska* borders *Yukon* & *B.C.*")]),
 ("It's often called the longest undefended border in the world.", C(-100, 52, 80), C(-100, 52, 76), [CA(0), US(0), TIT("LONGEST UNDEFENDED BORDER", 0.3), CAP("the longest *undefended* border")]),
 ("Can you name all thirteen states? Follow for more maps.", C(-118, 53, 105), C(-115, 52, 100), [R(["Canada"], "red", None, 0, style="tint"), S(BORDER_STATES, "yellow", None, 0), FOLLOW, CAP("can you name *all 13*?")]),
]

if __name__ == "__main__":
    mode, slug = sys.argv[1], sys.argv[2]; spec = SPECS[slug]; d = os.path.join(HERE, slug); os.makedirs(d, exist_ok=True)
    if mode == "sents": json.dump([s[0] for s in spec], open(os.path.join(d, "sents.json"), "w"), indent=1)
    else:
        tm = json.load(open(os.path.join(d, "vo.json"))); shots = []
        for i, (txt, a, b, els) in enumerate(spec):
            st = 0 if i == 0 else tm[i]["start"]; en = tm[i + 1]["start"] if i + 1 < len(tm) else tm[i]["end"] + 1.2
            shots.append({"start": round(st, 3), "end": round(en, 3), "cam": {"from": a, "to": b}, "elements": els})
        json.dump({"vo": "vo.wav", "shots": shots}, open(os.path.join(d, "scene.json"), "w"), indent=1)
        print(slug, "dur", shots[-1]["end"])
