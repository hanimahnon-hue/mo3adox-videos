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
def SHIP(pts, phase=0, speed=0.05, t0=0, size=1.0): return {"type": "ship", "points": pts, "phase": phase, "speed": speed, "t0": t0, "size": size}
KW, HAV, MIA, ORL, GTMO, DC = (-81.78, 24.555), (-82.37, 23.13), (-80.19, 25.76), (-81.38, 28.54), (-75.15, 19.9), (-77.04, 38.9)
NEAR = (-81.75, 23.12)
CU = lambda t0=0, s="solid", lab=None: R(["Cuba"], "red", lab, t0, style=s, labelAt=[-79.2, 21.9])
FL = lambda t0=0, s="solid", lab=None: S(["Florida"], "blue", lab, t0, style=s, labelAt=[-81.6, 28.0])
STRAITS = [(-87.5, 24.3), (-84, 24.1), (-81.5, 24.1), (-80.0, 24.9), (-79.6, 26.5), (-79.5, 29)]
STRAITS_B = [(-79.2, 29), (-79.3, 26.5), (-79.8, 24.6), (-81.5, 23.7), (-84.5, 23.8), (-88, 24.0)]
YUCATAN = [(-84.5, 18.0), (-85.6, 21.2), (-86.2, 23.0), (-88.5, 26.5), (-91, 28.5)]
WIND = [(-71, 22.5), (-73.8, 20.4), (-75.5, 19.3), (-78, 18.6)]
SHIPS = lambda: [SHIP(STRAITS, 0.10, 0.035), SHIP(STRAITS, 0.55, 0.035), SHIP(STRAITS_B, 0.30, 0.03), SHIP(YUCATAN, 0.40, 0.03), SHIP(WIND, 0.2, 0.03, size=0.9)]
SPECS["cuba_matters"] = [
 ("Why does Cuba matter so much to the United States?", C(-85, 28, 40), C(-81, 24.5, 16), [CU(0.2), FL(0.5), *SHIPS(), TIT("WHY DOES CUBA MATTER SO MUCH TO THE USA?", 0.1), CAP("why does *Cuba* matter so much?")]),
 ("Look how close it is.", C(-81, 24.5, 16), C(-81.5, 24.2, 11), [CU(0, "solid", "CUBA"), FL(0, "solid", "FLORIDA"), *SHIPS(), CAP("look how *close* it is")]),
 ("Key West, Florida, is only about ninety miles from Cuba.", C(-81.7, 24.0, 8), C(-81.7, 23.9, 6.5), [CU(0, "solid", "CUBA"), FL(0), *SHIPS(), P(*KW, "KEY WEST", 0.2), PATH([KW, NEAR], 0.5, 0.9, "yellow", False), NUM("≈90 MILES", 1.0, y=620, size=140), CAP("Key West to Cuba: about *90 miles*")]),
 ("That's closer than Miami is to Orlando.", C(-81.3, 26.0, 12), C(-81.3, 26.0, 11), [CU(0), FL(0, "tint"), P(*KW, "", 0), PATH([KW, NEAR], 0, 0.1, "yellow", False), P(*MIA, "MIAMI", 0.2), P(*ORL, "ORLANDO", 0.4), PATH([MIA, ORL], 0.5, 0.9, "white", True), NUM("≈200 MILES", 1.0, y=1300, color="white"), CAP("closer than *Miami* to *Orlando*")]),
 ("Cuba is the biggest island in the Caribbean.", C(-79.5, 21.6, 22), C(-79.5, 21.6, 19), [CU(0, "glow", "CUBA"), *SHIPS(), NUM("#1 ISLAND", 0.6, y=1300, size=120), CAP("the *biggest island* in the Caribbean")]),
 ("And it sits right between the Gulf of Mexico and the Atlantic.", C(-82, 24, 30), C(-82, 24, 27), [CU(0), FL(0), D(-89, 25.5, "GULF OF MEXICO", 0.2), D(-74, 26.5, "ATLANTIC", 0.6), *SHIPS(), CAP("between the *Gulf* and the *Atlantic*")]),
 ("Ships between the two sail right past its coast.", C(-82, 23.5, 20), C(-82, 23.5, 17), [CU(0), FL(0, "tint"), *SHIPS(), PATH(STRAITS, 0.1, 1.2, "white", True), PATH(YUCATAN, 0.4, 1.2, "white", True), CAP("ships sail *right past* it")]),
 ("The US even has a naval base on the island, at Guantánamo Bay, since 1903.", C(-75.6, 20.2, 7), C(-75.2, 20.0, 5), [CU(0, "tint"), S(["Florida"], "blue", None, 0), R([], "blue", None, 0.2, poly=[[-75.26, 19.86], [-75.06, 19.86], [-75.06, 20.02], [-75.26, 20.02], [-75.26, 19.86]]), P(*GTMO, "GUANTÁNAMO BAY", 0.3), NUM("SINCE 1903", 0.8, y=1300), CAP("a US naval base: *Guantánamo Bay*")]),
 ("In 1962, Soviet missiles in Cuba brought the world close to nuclear war.", C(-80, 30, 34), C(-80, 30, 30), [CU(0, "glow"), R(["United States of America"], "blue", None, 0.2, style="tint"), PATH([HAV, DC], 0.4, 1.4, "red", True), P(*DC, "WASHINGTON", 0.6), TIT("CUBAN MISSILE CRISIS", 0.2), NUM("1962", 1.0, y=1300, color="red"), CAP("*1962*: close to *nuclear war*")]),
 ("Ninety miles can change everything. Follow for more maps.", C(-81.5, 24.2, 11), C(-81.5, 24.2, 10), [CU(0, "solid", "CUBA"), FL(0, "solid", "FLORIDA"), *SHIPS(), PATH([KW, NEAR], 0, 0.1, "yellow", False), FOLLOW, CAP("*90 miles* change everything")]),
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
