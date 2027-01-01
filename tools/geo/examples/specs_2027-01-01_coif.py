"""Coiffeur page specs 2027-01-01. usage: python3 <this> sents|scene SLUG   (work/coif_<slug>/)"""
import json, sys, os, math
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
def L(label, lon, lat, t0=0.1, **kw): return R([], "white", label, t0, labelAt=[lon, lat], **kw)
FOLLOW = TIT("FOLLOW FOR MORE MAPS", 0.6)
US = C(-96, 38, 62)
ALLX = lambda c, t0=0, s="tint": S([n for n in json.load(open(GEO + "/data/us_states.json")) if n not in ("Alaska", "Hawaii")], c, None, t0, style=s)
SPECS = {}

LAW = ["Illinois", "Kansas", "Connecticut", "Washington", "California", "Rhode Island", "Oregon"]
CC = ["orange", "yellow", "blue", "green", "red", "purple", "teal"]
DONE = lambda n: [S([LAW[i]], CC[i], None, 0, style="tint") for i in range(n)]
SPECS["new_laws_2027"] = [
 ("What became law in your state at midnight?", US, C(-96, 38, 60), [ALLX("purple", 0), *[S([n], CC[i], None, 0.5 + i * .2) for i, n in enumerate(LAW)], TIT("WHAT BECAME LAW IN YOUR STATE AT MIDNIGHT?", 0), CAP("*new laws*, January 1", 0)]),
 ("In Illinois, judges can now weigh a pet's well-being when unmarried couples fight over the dog.", C(-91, 39.5, 26), C(-89.3, 39.8, 13), [S(["Illinois"], "orange", "ILLINOIS", 0.1, labelAt=[-89.2, 40.0]), NUM("WHO KEEPS THE DOG?", 2.6, y=1330, size=110), CAP("*pet custody* in court")]),
 ("In Kansas, a license plate frame that hides key details can cost you sixty dollars.", C(-96, 38.5, 26), C(-98.4, 38.3, 14), [*DONE(1), S(["Kansas"], "yellow", "KANSAS", 0.1, labelAt=[-98.4, 38.5]), NUM("$60 FINE", 2.8, y=1330, size=170), CAP("check your *plate frame*")]),
 ("In Connecticut, stores must put a weight on every helium balloon they sell.", C(-76, 41, 20), C(-72.7, 41.5, 6), [S(["Connecticut"], "blue", "CONNECTICUT", 0.1, labelAt=[-72.72, 41.6]), NUM("NO LOOSE BALLOONS", 2.0, y=1330, size=115), CAP("a *weight* on each balloon")]),
 ("In Washington State, big hotels can't automatically give you mini plastic shampoo bottles.", C(-116, 46, 26), C(-120.4, 47.0, 13), [S(["Washington"], "green", "WASHINGTON", 0.1, labelAt=[-120.3, 47.4]), NUM("50+ ROOM HOTELS", 2.6, y=1330, size=120, color="green"), CAP("no automatic *mini shampoo*")]),
 ("California just stopped sales of kids' toys with A.I. chatbots inside, for four years.", C(-118, 40, 30), C(-119.4, 37.0, 20), [*DONE(0), S(["Washington"], "green", None, 0, style="tint"), S(["California"], "red", "CALIFORNIA", 0.1, labelAt=[-119.7, 37.2]), NUM("4-YEAR BAN", 3.2, y=1330, size=160, color="red"), CAP("no *AI chatbot* toys")]),
 ("In Rhode Island, grocery stores need one staffed lane for every three self-checkouts in use.", C(-73, 41.6, 10), C(-71.55, 41.55, 3.2), [S(["Connecticut"], "blue", None, 0, style="tint"), S(["Rhode Island"], "purple", "RHODE ISLAND", 0.1, labelAt=[-71.56, 41.68]), NUM("1 HUMAN : 3 MACHINES", 2.6, y=1330, size=105), CAP("from *8 AM to 8 PM*")]),
 ("And in Oregon, stores can't give you those thick plastic bags at checkout anymore.", C(-117, 44, 26), C(-120.5, 43.6, 13), [S(["Washington"], "green", None, 0, style="tint"), S(["California"], "red", None, 0, style="tint"), S(["Oregon"], "teal", "OREGON", 0.1, labelAt=[-120.5, 44.0]), NUM("NO PLASTIC BAGS", 2.2, y=1330, size=125), CAP("at the *checkout*")]),
 ("Which one should your state copy? Follow for more maps.", US, C(-96, 38, 60), [*[S([n], CC[i], None, 0) for i, n in enumerate(LAW)], FOLLOW, CAP("which one would *you* copy?")]),
]

if __name__ == "__main__":
    mode, slug = sys.argv[1], sys.argv[2]; spec = SPECS[slug]; d = os.path.join(HERE, "coif_" + slug); os.makedirs(d, exist_ok=True)
    if mode == "sents": json.dump([s[0] for s in spec], open(os.path.join(d, "sents.json"), "w"), indent=1)
    else:
        tm = json.load(open(os.path.join(d, "vo.json"))); shots = []
        for i, (txt, a, b, els) in enumerate(spec):
            st = 0 if i == 0 else tm[i]["start"]; en = tm[i + 1]["start"] if i + 1 < len(tm) else tm[i]["end"] + 1.2
            shots.append({"start": round(st, 3), "end": round(en, 3), "elements": els, "cam": {"from": a, "to": b}})
        json.dump({"vo": "vo.wav", "shots": shots}, open(os.path.join(d, "scene.json"), "w"), indent=1)
        print(slug, "dur", shots[-1]["end"])
        json.dump([round(s["start"] + .92 * (s["end"] - s["start"]) - (.4 if i == len(shots) - 1 else 0), 2) for i, s in enumerate(shots)], open(os.path.join(d, "t.json"), "w"))
