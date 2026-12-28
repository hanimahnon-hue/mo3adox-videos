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


# 1 ---------------- Cape Agulhas
AG, GH, CT = (20.0, -34.83), (18.47, -34.36), (18.42, -33.92)
ZA = lambda t0=0, s="tint": R(["South Africa"], "orange", None, t0, style=s)
WC = lambda t0=0: S(["Western Cape"], "orange", None, t0, set="provinces")
SPECS["cape_agulhas"] = [
 ("Where does Africa really end?", C(20, 0, 95), C(20, -10, 80), [R(["@africa"], "orange", None, 0.1, style="tint"), CAP("where does Africa *really end*?")]),
 ("Most people say the Cape of Good Hope.", C(19, -34.3, 6), C(18.8, -34.4, 4.5), [ZA(0), P(*GH, "CAPE OF GOOD HOPE", 0.3), CAP("most say the *Cape of Good Hope*")]),
 ("But that's not the southern tip.", C(19, -34.4, 5), C(19.2, -34.5, 5), [ZA(0), P(*GH, "CAPE OF GOOD HOPE", 0), LAT(-34.36, "", 0.3, "red"), CAP("but that's *not* the tip")]),
 ("The real tip is Cape Agulhas, in South Africa.", C(19.5, -34.5, 6), C(19.8, -34.7, 4.5), [ZA(0, "solid"), P(*AG, "CAPE AGULHAS", 0.3, labelDy=70), CAP("the real tip: *Cape Agulhas*")]),
 ("It's about thirty four miles farther south.", C(19.3, -34.5, 5), C(19.3, -34.6, 4.6), [ZA(0), P(*GH, "GOOD HOPE", 0), P(*AG, "AGULHAS", 0, labelDy=70), LAT(-34.36, "", 0.1, "white"), LAT(-34.83, "", 0.4, "yellow"), NUM("≈34 MILES", 0.6, y=1300), CAP("about *34 miles* farther south")]),
 ("Its name is Portuguese for Cape of Needles.", C(20, -34.8, 3), C(20, -34.8, 2.2), [ZA(0), P(*AG, "AGULHAS", 0, labelDy=70), TIT("CAPE OF NEEDLES", 0.3), CAP("Portuguese for *Cape of Needles*")]),
 ("Sailors named it around fifteen hundred, when their compass needles pointed to true north here.", C(15, -36, 20), C(18, -35, 14), [ZA(0), P(*AG, "AGULHAS", 0, labelDy=70), PATH([(5, -38), (12, -37), (20, -35.5)], 0.2, 2.0, "white"), NUM("≈1500", 1.0, y=1300), CAP("compass needles pointed *true north*")]),
 ("It's also where the Atlantic officially meets the Indian Ocean.", C(20, -36, 30), C(20, -36, 26), [ZA(0), LON(20, "", 0.2, "yellow"), D(10, -38, "ATLANTIC", 0.5), D(30, -38, "INDIAN OCEAN", 0.9), CAP("the *Atlantic* meets the *Indian Ocean*")]),
 ("Had you heard of it? Follow for more maps.", C(20, -20, 70), C(20, -25, 60), [R(["@africa"], "orange", None, 0, style="tint"), P(*AG, "CAPE AGULHAS", 0, labelDy=70), FOLLOW, CAP("had you *heard* of it?")]),
]

# 2 ---------------- Alaska huge
AK = lambda t0=0, s="solid": S(["Alaska"], "blue", "ALASKA", t0, style=s, labelAt=[-158, 69.5])
SPECS["alaska_huge"] = [
 ("Alaska is way bigger than you think.", C(-120, 50, 90), C(-140, 60, 60), [AK(0.1), R(["United States of America"], "white", None, 0.1, style="tint"), CAP("Alaska is *way bigger* than you think")]),
 ("Take Texas, the second biggest state.", C(-130, 52, 80), C(-145, 60, 58), [AK(0, "tint"), S(["Texas"], "orange", "TEXAS", 0.1, moveTo=[-150, 64], moveAt=0.5, moveDur=1.2), CAP("take *Texas*, the 2nd biggest")]),
 ("Then add California.", C(-130, 52, 85), C(-130, 50, 82), [AK(0, "tint"), S(["Texas"], "orange", "TEXAS", 0, moveTo=[-150, 64], moveAt=-5, moveDur=0.1), S(["California"], "green", "CALIFORNIA", 0.1), CAP("then add *California*")]),
 ("And Montana.", C(-130, 50, 82), C(-130, 50, 80), [AK(0, "tint"), S(["Texas"], "orange", "TEXAS", 0, moveTo=[-150, 64], moveAt=-5, moveDur=0.1), S(["California"], "green", "CALIFORNIA", 0), S(["Montana"], "purple", "MONTANA", 0.1), CAP("and *Montana*")]),
 ("Alaska's land is still bigger than all three combined.", None, None, [CARD(["ALASKA", "*571,951 SQ MI*", "", "TEXAS + CALIFORNIA", "+ MONTANA", "*563,308 SQ MI*"], 0.2, size=90, gap=130)]),
 ("It has more than five hundred seventy thousand square miles of land.", C(-150, 62, 50), C(-150, 62, 46), [AK(0, "glow"), NUM("571,951 SQ MI", 0.3, y=1300, size=110), CAP("over *570,000* square miles of land")]),
 ("That's more than twice the size of Texas.", C(-125, 50, 80), C(-125, 50, 76), [AK(0), S(["Texas"], "orange", "TEXAS", 0.1), NUM("2× TEXAS", 0.5, y=1000), CAP("more than *twice* Texas")]),
 ("Yet fewer than seven hundred fifty thousand people live there.", C(-150, 62, 50), C(-150, 61, 44), [AK(0, "tint"), P(-149.9, 61.2, "ANCHORAGE", 0.3), NUM("< 750,000 PEOPLE", 0.5, y=1300, size=110), CAP("fewer than *750,000* people")]),
 ("Did you know Alaska was this big? Follow for more maps.", C(-140, 58, 70), C(-140, 58, 66), [AK(0, "glow"), FOLLOW, CAP("did you know *that*?")]),
]

# 3 ---------------- Hawaii isolated
HNL, SF, TYO = (-157.86, 21.31), (-122.42, 37.77), (139.7, 35.7)
HI = lambda t0=0: S(["Hawaii"], "orange", None, t0)
SPECS["hawaii_isolated"] = [
 ("Hawaii is one of the most isolated island chains on Earth.", C(-160, 20, 12), C(-160, 22, 70), [HI(0.1), TIT("MIDDLE OF THE PACIFIC", 0.8), CAP("one of the most *isolated* island chains")]),
 ("Honolulu is about twenty four hundred miles from San Francisco.", C(-140, 30, 60), C(-140, 30, 55), [HI(0), S(["California"], "blue", "CALIFORNIA", 0.1), P(*HNL, "HONOLULU", 0.2), P(*SF, "SAN FRANCISCO", 0.4), PATH([HNL, SF], 0.4, 1.6), NUM("≈2,400 MILES", 1.3, y=1300), CAP("about *2,400 miles* to San Francisco")]),
 ("Tokyo is nearly four thousand miles away.", C(170, 30, 110), C(170, 30, 105), [HI(0), R(["Japan"], "red", None, 0.1), P(*HNL, "HONOLULU", 0), P(*TYO, "TOKYO", 0.3), PATH([HNL, TYO], 0.3, 1.6, "red"), NUM("≈3,850 MILES", 1.2, y=1300, color="red"), CAP("Tokyo: nearly *4,000 miles*")]),
 ("The nearest continent is more than eighteen hundred miles away.", C(-150, 25, 90), C(-150, 25, 85), [HI(0), R(["United States of America", "Canada", "Mexico"], "white", None, 0.1, style="tint"), NUM("1,800+ MILES", 0.4, y=1300), CAP("nearest continent: *1,800+ miles*")]),
 ("It's the only US state that isn't part of North America.", C(-130, 35, 90), C(-130, 35, 86), [HI(0), R(["United States of America"], "blue", None, 0.1, style="tint"), CAP("the only state *outside North America*")]),
 ("The islands were built by volcanoes rising from the sea floor.", C(-157, 20.5, 8), C(-156, 20, 6), [HI(0), D(-155.6, 19.5, "VOLCANOES", 0.3), CAP("built by *volcanoes*")]),
 ("And the chain stretches about fifteen hundred miles, out to Kure Atoll.", C(-167, 24, 40), C(-167, 25, 36), [HI(0), P(-178.3, 28.4, "KURE ATOLL", 0.3), PATH([(-155.5, 19.6), (-161.9, 23.1), (-166.2, 23.8), (-171.7, 25.8), (-175.9, 27.8), (-178.3, 28.4)], 0.3, 1.8), NUM("≈1,500 MILES", 1.2, y=1300), CAP("about *1,500 miles* long")]),
 ("Would you live this far from everything? Follow for more maps.", C(-160, 25, 100), C(-160, 25, 95), [HI(0), P(*HNL, "HAWAII", 0), FOLLOW, CAP("would you live *this far* away?")]),
]

# 4 ---------------- Mauna Kea taller than Everest
EV, MK = (86.925, 27.988), (-155.47, 19.82)
SPECS["mauna_kea_taller"] = [
 ("Mount Everest is not the tallest mountain on Earth.", C(86.9, 28, 20), C(86.9, 28, 14), [R(["Nepal"], "orange", "NEPAL", 0.1), P(*EV, "EVEREST", 0.3), CAP("Everest is *not* the tallest")]),
 ("It's the highest, at twenty nine thousand and thirty two feet above sea level.", C(86.9, 28, 14), C(86.9, 28, 11), [R(["Nepal"], "orange", None, 0, style="tint"), P(*EV, "EVEREST", 0), NUM("29,032 FT", 0.4, y=1300), CAP("highest: *29,032 ft* above sea level")]),
 ("But Hawaii has a mountain that's taller.", C(-157, 20.5, 10), C(-156, 20, 8), [S(["Hawaii"], "orange", None, 0.1), CAP("but *Hawaii* has a taller one")]),
 ("Mauna Kea, on the Big Island.", C(-155.6, 19.7, 4), C(-155.5, 19.8, 2.6), [S(["Hawaii"], "orange", None, 0), P(*MK, "MAUNA KEA", 0.2), CAP("*Mauna Kea*, on the Big Island")]),
 ("Above the water, it's only about thirteen thousand eight hundred feet.", C(-155.5, 19.8, 2.6), C(-155.5, 19.8, 2.2), [S(["Hawaii"], "orange", None, 0), P(*MK, "MAUNA KEA", 0), NUM("13,796 FT", 0.4, y=1410, size=110), CAP("above water: only *13,800 ft*")]),
 ("But most of it is hidden underwater.", C(-155.5, 19.8, 6), C(-155.5, 19.8, 9), [S(["Hawaii"], "orange", None, 0, style="tint"), P(*MK, "MAUNA KEA", 0), TIT("HIDDEN UNDERWATER", 0.3), CAP("most of it is *underwater*")]),
 ("From its base on the ocean floor, it's about thirty three thousand five hundred feet tall.", None, None, [CARD(["MAUNA KEA", "*≈33,500 FT*", "", "BASE TO PEAK", "(ABOUT 19,700 FT UNDERWATER)"], 0.2, size=90)]),
 ("That's roughly forty five hundred feet taller than Everest.", None, None, [CARD(["MAUNA KEA", "*33,500 FT*", "EVEREST", "29,032 FT", "", "*+4,500 FT*"], 0.1, size=95, gap=135, stagger=0.5)]),
 ("So which one is really the tallest? Follow for more maps.", C(-155.5, 19.8, 6), C(-155.5, 19.8, 5), [S(["Hawaii"], "orange", None, 0), P(*MK, "MAUNA KEA", 0), FOLLOW, CAP("which one is *really* the tallest?")]),
]

# 5 ---------------- Mariana Trench
CD, GUM = (142.2, 11.35), (144.79, 13.44)
SPECS["mariana_trench"] = [
 ("The deepest place in the ocean is near Guam.", C(140, 20, 60), C(144, 13, 12), [R(["Guam"], "orange", None, 0.1), P(*GUM, "GUAM", 0.4), CAP("the *deepest* place in the ocean")]),
 ("It's called the Challenger Deep, at the bottom of the Mariana Trench.", C(143, 12.5, 10), C(142.5, 12, 8), [R(["Guam"], "orange", None, 0), P(*GUM, "GUAM", 0), PATH([(141.5, 10.5), (142.2, 11.35), (143.5, 11.6), (145.5, 12.4), (146.8, 14), (147.5, 16)], 0.2, 1.4, "red", False), D(*CD, "CHALLENGER DEEP", 0.6), CAP("the *Challenger Deep*, Mariana Trench")]),
 ("It's about thirty six thousand feet deep.", C(142.4, 11.8, 7), C(142.3, 11.5, 5), [R(["Guam"], "orange", None, 0), D(*CD, "CHALLENGER DEEP", 0), NUM("36,070 FT", 0.3, y=1300), CAP("about *36,000 feet* deep")]),
 ("That's almost seven miles straight down.", C(142.3, 11.5, 5), C(142.2, 11.4, 4), [D(*CD, "CHALLENGER DEEP", 0), NUM("≈7 MILES DOWN", 0.3, y=1300), CAP("almost *7 miles* down")]),
 ("If you dropped Mount Everest in, its peak would still be more than a mile underwater.", None, None, [CARD(["CHALLENGER DEEP", "*36,070 FT*", "EVEREST", "29,032 FT", "", "*1+ MILE OF WATER*", "*ABOVE THE PEAK*"], 0.2, size=85, gap=125, stagger=0.6, y=520)]),
 ("The pressure down there is more than a thousand times what we feel at the surface.", C(142.2, 11.4, 5), C(142.2, 11.4, 4.5), [D(*CD, "CHALLENGER DEEP", 0), NUM("1,000× PRESSURE", 0.4, y=1300, size=110), CAP("*1,000 times* the pressure")]),
 ("In 1960, two men reached the bottom in a vessel called the Trieste.", C(142.5, 12, 9), C(142.4, 11.8, 8), [R(["Guam"], "orange", None, 0), D(*CD, "TRIESTE, 1960", 0.3), NUM("1960", 0.5, y=1300), CAP("*1960*: the *Trieste*")]),
 ("Would you go down there? Follow for more maps.", C(140, 15, 30), C(140, 15, 26), [R(["Guam"], "orange", None, 0), D(*CD, "CHALLENGER DEEP", 0), FOLLOW, CAP("would you go *down there*?")]),
]

# 6 ---------------- Danube 10 countries
DAN = [(8.5, 47.95), (10.0, 48.4), (11.4, 48.75), (12.1, 49.0), (13.45, 48.57), (14.3, 48.3), (15.6, 48.4), (16.37, 48.2), (17.1, 48.14), (18.1, 47.75), (18.75, 47.8), (19.05, 47.5), (18.9, 46.8), (18.7, 46.0), (19.0, 45.35), (19.85, 45.25), (20.45, 44.82), (21.4, 44.75), (22.5, 44.6), (22.9, 44.0), (24.0, 43.75), (25.95, 43.85), (27.3, 44.1), (28.0, 44.6), (27.95, 45.27), (28.3, 45.45), (28.8, 45.2), (29.65, 45.15)]
D10 = ["Germany", "Austria", "Slovakia", "Hungary", "Croatia", "Serbia", "Romania", "Bulgaria", "Moldova", "Ukraine"]
RIV = lambda t0=0, dur=0.1: PATH(DAN, t0, dur, "blue", False)
SPECS["danube_ten_countries"] = [
 ("One river flows through or along ten countries.", C(19, 46.5, 34), C(19, 46, 30), [R(D10, "orange", None, 0.1, style="tint"), RIV(0.2, 2.0), NUM("10 COUNTRIES", 0.8, y=1350), CAP("one river, *ten countries*")]),
 ("It's the Danube.", C(19, 46, 30), C(19, 46, 28), [R(D10, "orange", None, 0, style="tint"), RIV(), TIT("THE DANUBE", 0.2), CAP("the *Danube*")]),
 ("It starts in Germany's Black Forest.", C(10, 48.3, 8), C(9.5, 48.2, 6), [R(["Germany"], "orange", "GERMANY", 0.1, labelAt=[11, 49.5]), RIV(), P(8.5, 47.95, "BLACK FOREST", 0.3), CAP("starts in the *Black Forest*")]),
 ("Then it flows through Austria, past Vienna.", C(15, 48.2, 8), C(15.5, 48.2, 7), [R(["Austria"], "red", "AUSTRIA", 0.1, labelAt=[14, 47.3]), RIV(), P(16.37, 48.2, "VIENNA", 0.4), CAP("*Austria*, past *Vienna*")]),
 ("It passes Bratislava in Slovakia, then cuts through Budapest in Hungary.", C(18.2, 47.9, 8), C(18.5, 47.7, 7), [R(["Slovakia"], "blue", "SLOVAKIA", 0.1, labelAt=[19.3, 48.7]), R(["Hungary"], "green", "HUNGARY", 0.5, labelAt=[19.8, 46.9]), RIV(), P(17.1, 48.14, "BRATISLAVA", 0.3), P(19.05, 47.5, "BUDAPEST", 0.9), CAP("*Slovakia* and *Hungary*")]),
 ("Then it runs along Croatia and through Serbia's capital, Belgrade.", C(19.8, 45, 8), C(20, 44.9, 7), [R(["Croatia"], "purple", "CROATIA", 0.1, labelAt=[17.5, 45.4]), R(["Serbia"], "red", "SERBIA", 0.5, labelAt=[21, 43.8]), RIV(), P(20.45, 44.82, "BELGRADE", 0.8), CAP("*Croatia* and *Serbia*")]),
 ("For hundreds of miles, it splits Romania from Bulgaria.", C(25, 44.2, 11), C(25.5, 44.2, 10), [R(["Romania"], "blue", "ROMANIA", 0.1, labelAt=[25, 45.8]), R(["Bulgaria"], "green", "BULGARIA", 0.4, labelAt=[25.3, 42.8]), RIV(), CAP("splits *Romania* from *Bulgaria*")]),
 ("Then it touches Moldova and Ukraine, and ends in the Black Sea.", C(28.5, 45.6, 7), C(28.8, 45.5, 6), [R(["Moldova"], "purple", "MOLDOVA", 0.1, labelAt=[28.6, 46.6]), R(["Ukraine"], "yellow", "UKRAINE", 0.4, labelAt=[30, 46.3]), RIV(), D(29.65, 45.15, "BLACK SEA", 0.8, labelDx=60), CAP("*Moldova*, *Ukraine*, the *Black Sea*")]),
 ("No other river on Earth passes through so many countries.", C(19, 46, 30), C(19, 46, 28), [R(D10, "orange", None, 0, style="tint"), RIV(), NUM("#1", 0.3, y=1350, size=150), CAP("*more countries* than any river")]),
 ("And four capitals sit on its banks.", C(18.5, 46.5, 16), C(18.5, 46.5, 14), [R(D10, "orange", None, 0, style="tint"), RIV(), P(16.37, 48.2, "VIENNA", 0.1, labelDy=-55), P(17.1, 48.14, "BRATISLAVA", 0.4, labelDx=60), P(19.05, 47.5, "BUDAPEST", 0.7), P(20.45, 44.82, "BELGRADE", 1.0), CAP("*four capitals* on its banks")]),
 ("Can you name all ten countries? Follow for more maps.", C(19, 46, 30), C(19, 46, 28), [R(D10, "orange", None, 0, style="tint"), RIV(), FOLLOW, CAP("can you name *all ten*?")]),
]

# 7 ---------------- Netherlands below sea level
NL = lambda t0=0, s="solid": R(["Netherlands"], "orange", "NETHERLANDS", t0, style=s, labelAt=[5.6, 53.3])
LOW = [[3.4, 51.4], [4.0, 51.95], [4.6, 52.45], [4.9, 52.9], [5.2, 53.0], [5.9, 52.7], [5.7, 52.3], [5.2, 52.1], [4.7, 51.75], [4.2, 51.6], [3.4, 51.4]]
SPECS["netherlands_below_sea"] = [
 ("About a quarter of the Netherlands is below sea level.", C(5, 52, 12), C(5.2, 52.2, 6), [NL(0.1, "tint"), R([], "blue", None, 0.5, poly=LOW), NUM("≈1/4 BELOW SEA", 0.8, y=1350, size=110), CAP("*a quarter* is below sea level")]),
 ("And about half of it sits less than three feet above the sea.", C(5.2, 52.2, 6), C(5.2, 52.2, 5.6), [NL(0, "tint"), R([], "blue", None, 0, poly=LOW), NUM("½ < 3 FT HIGH", 0.4, y=1350, size=110), CAP("half is less than *3 feet* up")]),
 ("Without its dikes and dunes, the sea would flood much of the country.", C(5.2, 52.2, 6), C(5, 52.3, 5.4), [NL(0, "tint"), R([], "blue", None, 0.3, poly=LOW, style="glow"), CAP("without *dikes*, the sea floods in")]),
 ("The lowest point is about twenty three feet below sea level, near Rotterdam.", C(4.6, 52, 2.4), C(4.6, 52, 1.8), [NL(0, "tint"), P(4.6, 52.0, "ZUIDPLASPOLDER", 0.3, labelDy=-60, labelDx=90), D(4.48, 51.92, "ROTTERDAM", 0.6, labelDx=-150, labelDy=40), NUM("−23 FT", 0.8, y=1300), CAP("lowest point: *−23 feet*")]),
 ("The Dutch pumped out lakes and turned the sea floor into farmland.", C(5.4, 52.5, 3), C(5.5, 52.5, 2.6), [NL(0, "tint"), S(["Flevoland"], "green", None, 0) if False else D(5.5, 52.5, "FLEVOLAND", 0.3), CAP("sea floor turned into *farmland*")]),
 ("Even Amsterdam's main airport, Schiphol, is about eleven feet below sea level.", C(4.8, 52.3, 1.6), C(4.76, 52.31, 1.2), [NL(0, "tint"), P(4.76, 52.31, "SCHIPHOL", 0.3), P(4.9, 52.37, "AMSTERDAM", 0.6, labelDy=-55), NUM("−11 FT", 0.8, y=1300), CAP("*Schiphol* airport: *−11 feet*")]),
 ("That's why people say God made the world, but the Dutch made the Netherlands.", C(5.2, 52.2, 6), C(5.2, 52.2, 5.5), [NL(0, "glow"), TIT("\"THE DUTCH MADE THE NETHERLANDS\"", 0.4), CAP("the *Dutch* made the Netherlands")]),
 ("Would you live below the sea? Follow for more maps.", C(5.2, 52.2, 8), C(5.2, 52.2, 7), [NL(0), FOLLOW, CAP("would you live *below the sea*?")]),
]

# 8 ---------------- Iceland pulled apart
RIDGE = [(-31, 55), (-28, 58), (-25.5, 61), (-23.5, 62.8), (-22.7, 63.8), (-21.1, 64.25), (-19.5, 64.6), (-17.0, 65.3), (-16.6, 66.2), (-17.5, 67), (-13, 69.5), (-8, 71.5)]
IS = lambda t0=0, s="solid": R(["Iceland"], "teal", "ICELAND", t0, style=s, labelAt=[-18.5, 65.0])
TV = (-21.13, 64.26)
SPECS["iceland_two_plates"] = [
 ("Iceland is being pulled apart.", C(-19, 65, 14), C(-19, 65, 11), [IS(0.1), CAP("Iceland is being *pulled apart*")]),
 ("It sits right on top of the Mid-Atlantic Ridge.", C(-25, 60, 40), C(-22, 62, 30), [IS(0, "tint"), PATH(RIDGE, 0.2, 2.0, "red", False), CAP("right on the *Mid-Atlantic Ridge*")]),
 ("That's where two tectonic plates meet: North America and Eurasia.", C(-20, 63, 50), C(-20, 63, 44), [IS(0, "tint"), PATH(RIDGE, 0, 0.1, "red", False), R(["Greenland", "Canada"], "blue", None, 0.2, style="tint"), R(["Norway", "United Kingdom", "Ireland"], "green", None, 0.6, style="tint"), D(-35, 62, "NORTH AMERICAN", 0.3), D(-5, 62, "EURASIAN", 0.7), CAP("*North America* meets *Eurasia*")]),
 ("They drift apart about three quarters of an inch every year.", C(-19, 64.8, 12), C(-19, 64.8, 11), [IS(0, "tint"), PATH(RIDGE, 0, 0.1, "red", False), PATH([(-19, 63.6), (-23, 63.0)], 0.3, 1.0, "white", False), PATH([(-17, 66.0), (-13, 66.6)], 0.3, 1.0, "white", False), NUM("≈2 CM / YEAR", 0.6, y=1350), CAP("about *¾ inch* a year")]),
 ("At Thingvellir National Park, you can walk in the rift valley between them.", C(-21, 64.3, 4), C(-21.1, 64.26, 2.5), [IS(0, "tint"), PATH(RIDGE, 0, 0.1, "red", False), P(*TV, "THINGVELLIR", 0.3), CAP("walk between plates at *Thingvellir*")]),
 ("At Silfra, divers swim in a crack filled with glacier water.", C(-21.1, 64.26, 2.5), C(-21.1, 64.26, 1.8), [IS(0, "tint"), P(-21.12, 64.255, "SILFRA", 0.3), CAP("dive the *Silfra* fissure")]),
 ("That water is only about thirty six degrees Fahrenheit.", C(-21.1, 64.26, 1.8), C(-21.1, 64.26, 1.6), [IS(0, "tint"), P(-21.12, 64.255, "SILFRA", 0), NUM("≈36°F", 0.3, y=1300, size=150), CAP("only about *36°F*")]),
 ("It's also why Iceland has so many volcanoes.", C(-19, 64.8, 12), C(-19, 64.8, 10), [IS(0), PATH(RIDGE, 0, 0.1, "red", False), D(-19.6, 63.98, "HEKLA", 0.3), D(-22.2, 63.9, "REYKJANES", 0.6), CAP("why it has *so many volcanoes*")]),
 ("Would you swim between two continents? Follow for more maps.", C(-20, 63, 44), C(-20, 63, 40), [IS(0, "glow"), PATH(RIDGE, 0, 0.1, "red", False), FOLLOW, CAP("swim between *two continents*?")]),
]

# 9 ---------------- Angel Falls
AF_ = (-62.536, 5.968)
VE = lambda t0=0, s="tint", lab=None: R(["Venezuela"], "green", lab, t0, style=s, labelAt=[-66, 8.3])
SPECS["angel_falls"] = [
 ("The tallest waterfall on Earth is in Venezuela.", C(-64, 6, 40), C(-64, 7, 20), [VE(0.1, "solid", "VENEZUELA"), CAP("the *tallest waterfall* on Earth")]),
 ("It's called Angel Falls.", C(-63, 6.5, 12), C(-62.6, 6, 6), [VE(0), P(*AF_, "ANGEL FALLS", 0.3), CAP("*Angel Falls*")]),
 ("It drops about thirty two hundred feet in total.", C(-62.6, 6, 6), C(-62.55, 5.97, 4), [VE(0), P(*AF_, "ANGEL FALLS", 0), NUM("3,212 FT", 0.3, y=1300), CAP("about *3,200 feet* in total")]),
 ("Its longest single drop is more than twenty six hundred feet.", C(-62.55, 5.97, 4), C(-62.54, 5.97, 3), [VE(0), P(*AF_, "ANGEL FALLS", 0), NUM("2,648 FT", 0.3, y=1300), CAP("one drop: over *2,600 feet*")]),
 ("That's more than twice the height of the Empire State Building.", None, None, [CARD(["ANGEL FALLS", "*3,212 FT*", "EMPIRE STATE BLDG", "1,454 FT", "", "*MORE THAN 2×*"], 0.2, size=90, gap=135, stagger=0.5)]),
 ("The water pours off a flat-topped mountain called Auyán-tepui.", C(-62.54, 5.97, 3), C(-62.54, 5.9, 2.2), [VE(0), D(-62.5, 5.85, "AUYÁN-TEPUI", 0.3), P(*AF_, "ANGEL FALLS", 0.6, labelDy=-55), CAP("off the *Auyán-tepui* plateau")]),
 ("It's named after Jimmie Angel, an American pilot who flew over it in 1933.", C(-63, 6.5, 10), C(-62.7, 6.2, 8), [VE(0), P(*AF_, "ANGEL FALLS", 0), PATH([(-63.5, 8.1), (-62.9, 6.8), (-62.54, 5.97)], 0.3, 1.6, "white"), NUM("1933", 1.0, y=1300), CAP("named after pilot *Jimmie Angel*")]),
 ("Would you fly over it? Follow for more maps.", C(-64, 7, 20), C(-64, 7, 18), [VE(0, "solid", "VENEZUELA"), P(*AF_, "ANGEL FALLS", 0), FOLLOW, CAP("would you *fly over it*?")]),
]

# 10 ---------------- Ushuaia
USH, PW, ANT = (-68.30, -54.80), (-67.62, -54.93), (-57.0, -63.3)
ARG = lambda t0=0, s="tint": R(["Argentina"], "blue", None, t0, style=s)
CHL = lambda t0=0, s="tint": R(["Chile"], "red", None, t0, style=s)
SPECS["ushuaia_southernmost"] = [
 ("This is the southernmost city in the world.", C(-62, -35, 70), C(-68, -52.5, 12), [ARG(0.1), P(*USH, "USHUAIA", 0.8), CAP("the *southernmost city* on Earth")]),
 ("Ushuaia, in Argentina.", C(-68, -54.5, 8), C(-68.3, -54.8, 5), [ARG(0, "solid"), P(*USH, "USHUAIA", 0.1), CAP("*Ushuaia*, Argentina")]),
 ("It sits on the island of Tierra del Fuego, at the very bottom of South America.", C(-68.5, -54, 8), C(-68.5, -54, 7), [ARG(0), CHL(0.2), D(-68.5, -54.0, "TIERRA DEL FUEGO", 0.3), P(*USH, "USHUAIA", 0), CAP("on *Tierra del Fuego*")]),
 ("Locals call it the End of the World.", C(-68.3, -54.8, 4), C(-68.3, -54.8, 3), [ARG(0), P(*USH, "USHUAIA", 0), TIT("\"THE END OF THE WORLD\"", 0.3), CAP("the *End of the World*")]),
 ("Across the Beagle Channel is Chile.", C(-68, -55, 3), C(-68, -55, 2.6), [ARG(0), CHL(0.2, "solid"), P(*USH, "USHUAIA", 0), CAP("across the *Beagle Channel*: *Chile*")]),
 ("Chile's Puerto Williams is a bit farther south, but only about two thousand people live there.", C(-67.9, -54.9, 2), C(-67.9, -54.9, 1.7), [ARG(0), CHL(0), P(*USH, "USHUAIA", 0, labelDy=-55), P(*PW, "PUERTO WILLIAMS", 0.3), NUM("≈2,000 PEOPLE", 1.0, y=1300), CAP("*Puerto Williams*: only about *2,000*")]),
 ("Antarctica is about six hundred eighty miles away.", C(-62, -59, 30), C(-62, -59, 26), [ARG(0), CHL(0), R(["Antarctica"], "white", None, 0.1, style="tint"), P(*USH, "USHUAIA", 0), PATH([USH, ANT], 0.3, 1.5), NUM("≈680 MILES", 1.0, y=1300), CAP("*Antarctica*: about *680 miles*")]),
 ("That's why it's the main port for trips to Antarctica.", C(-62, -59, 26), C(-62, -59, 24), [ARG(0), R(["Antarctica"], "white", None, 0, style="tint"), P(*USH, "USHUAIA", 0), PATH([USH, ANT], 0, 0.1), CAP("the main port to *Antarctica*")]),
 ("Ushuaia was once a prison town, until 1947.", C(-68.3, -54.8, 3), C(-68.3, -54.8, 2.4), [ARG(0), P(*USH, "USHUAIA", 0), NUM("PRISON UNTIL 1947", 0.3, y=1300, size=100), CAP("a *prison town* until *1947*")]),
 ("Would you visit the end of the world? Follow for more maps.", C(-65, -45, 50), C(-65, -48, 45), [ARG(0, "solid"), P(*USH, "USHUAIA", 0), FOLLOW, CAP("would you visit the *end of the world*?")]),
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
