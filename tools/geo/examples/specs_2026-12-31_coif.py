"""Coiffeur page specs 2026-12-31. usage: python3 <this> sents|scene SLUG   (work/coif_<slug>/)"""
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

DROPS = [(-74, 40.7), (-88.04, 30.69), (-82.94, 41.51), (-111.65, 35.2), (-106.77, 32.31), (-66.98, 44.9), (-78.07, 35.2), (-85.29, 33.74)]
SPECS["nye_drops"] = [
 ("What does your state drop at midnight?", US, C(-96, 38, 60), [ALLX("purple", 0.2), *[D(x, y, "", 0.3 + i * .18) for i, (x, y) in enumerate(DROPS)], TIT("WHAT DOES YOUR STATE DROP AT MIDNIGHT?", 0.05), CAP("New Year's Eve *drops*")]),
 ("New York drops a ball. Other towns get much weirder.", C(-80, 40, 34), C(-75, 41, 20), [S(["New York"], "blue", None, 0.05), P(-74, 40.7, "TIMES SQUARE", 0.2), NUM("A BALL", 0.7, y=1300, size=160), CAP("other towns get *weirder*")]),
 ("Mobile, Alabama lowers a six hundred pound MoonPie.", C(-86, 34, 24), C(-87.5, 32, 13), [S(["Alabama"], "orange", "ALABAMA", 0.1, labelAt=[-86.8, 33.4]), P(-88.04, 30.69, "MOBILE", 0.3), NUM("600 LB MOONPIE", 1.4, y=1330, size=130), CAP("a giant *MoonPie*")]),
 ("Port Clinton, Ohio drops a giant walleye named Wylie.", C(-84, 38, 24), C(-82.9, 40.6, 12), [S(["Ohio"], "teal", "OHIO", 0.1, labelAt=[-82.8, 39.9]), P(-82.94, 41.51, "PORT CLINTON", 0.3, labelDy=-110), NUM("A GIANT FISH", 1.4, y=1330, size=140), CAP("*Wylie* the walleye")]),
 ("Out west, Flagstaff, Arizona has a glowing pinecone, and Las Cruces, New Mexico, a chile pepper.", C(-108, 36, 26), C(-109, 34.3, 16), [S(["Arizona"], "green", None, 0.4), S(["New Mexico"], "red", None, 3.0), P(-111.65, 35.2, "FLAGSTAFF", 0.7), P(-106.77, 32.31, "LAS CRUCES", 3.2), L("PINECONE", -111.9, 33.2, 2.0), L("CHILE PEPPER", -106.2, 34.4, 4.4), CAP("a *pinecone* and a *chile pepper*")]),
 ("Idaho? A giant glowing potato, of course.", C(-112, 43, 28), C(-114.3, 44.8, 16), [S(["Idaho"], "yellow", "IDAHO", 0.1, style="glow", labelAt=[-114.4, 43.6]), NUM("A POTATO", 0.9, y=1330, size=170), CAP("*Idaho*, of course")]),
 ("Eastport, Maine drops a maple leaf at eleven p.m., midnight next door in Canada. Then, a sardine.", C(-69, 45, 16), C(-67.6, 45.3, 8), [R(["Canada"], "red", None, 2.4, style="tint"), S(["Maine"], "blue", "MAINE", 0.1, labelAt=[-69.2, 45.4]), P(-66.98, 44.9, "EASTPORT", 0.3, labelDx=-20), L("CANADA", -66.3, 46.7, 2.6), dict(NUM("11 PM: MAPLE LEAF", 1.2, y=1330, size=115), t1=5.1), NUM("MIDNIGHT: SARDINE", 5.2, y=1330, size=115), CAP("*two drops*, two time zones")]),
 ("Mount Olive, North Carolina can't wait. Its pickle drops at seven p.m.", C(-80, 36, 18), C(-78.6, 35.5, 11), [S(["North Carolina"], "green", "NORTH CAROLINA", 0.1, labelAt=[-79.6, 36.0], labelDy=-30), P(-78.07, 35.2, "MOUNT OLIVE", 0.3), NUM("PICKLE AT 7 PM", 2.0, y=1330, size=130, color="green"), CAP("a *pickle*, five hours early")]),
 ("And Tallapoosa, Georgia lowers a stuffed possum named Spencer.", C(-84, 34, 18), C(-84, 33.2, 11), [S(["Georgia"], "orange", "GEORGIA", 0.1, labelAt=[-83.2, 32.4]), P(-85.29, 33.74, "TALLAPOOSA", 0.3, labelDy=-110, labelDx=70), NUM("A STUFFED POSSUM", 1.6, y=1330, size=120), CAP("his name is *Spencer*")]),
 ("What should your town drop? Follow for more maps.", US, C(-96, 38, 60), [ALLX("purple", 0), *[D(x, y, "", 0) for x, y in DROPS], FOLLOW, CAP("what should *your town* drop?")]),
]

PAS = (-118.14, 34.15)
AR = [(-146, 24), (-138, 26.5), (-130, 29.5), (-124, 32), (-118.6, 34.2)]
def RIV(t0=0, d=1.6): return [dict(PATH(AR, t0, d, "blue", False), width=80), dict(PATH(AR, t0 + .1, d, "teal", False), width=42), dict(PATH(AR, t0 + .2, d, "white", True), width=6)]
CA = lambda t0=0, s="tint", lab=None: S(["California"], "orange", lab, t0, style=s, labelAt=[-119.8, 37.0])
SGM = [[-118.42, 34.38], [-118.1, 34.44], [-117.75, 34.42], [-117.5, 34.3], [-117.48, 34.2], [-117.7, 34.17], [-117.95, 34.18], [-118.15, 34.22], [-118.35, 34.29], [-118.42, 34.38]]
SPECS["rose_parade"] = [
 ("Why did the Rose Parade just get moved?", C(-112, 37, 40), C(-117, 35.5, 18), [CA(0.2), P(*PAS, "PASADENA", 0.4, "red"), TIT("WHY DID THE ROSE PARADE JUST GET MOVED?", 0.05), CAP("the *Rose Parade*")]),
 ("It rolls through Pasadena, California, just outside Los Angeles.", C(-118.5, 35, 10), C(-118.2, 34.1, 2.2), [CA(0), P(*PAS, "PASADENA", 0.5, "red", labelDx=60, labelDy=-110), D(-118.25, 34.05, "LOS ANGELES", 2.0, labelDx=-70), CAP("in *Pasadena*, California")]),
 ("For the first time ever, weather has postponed it.", US, C(-104, 37, 40), [CA(0, "solid"), P(*PAS, "PASADENA", 0.1, "red"), NUM("FIRST TIME EVER", 1.0, y=1300, size=130, color="red"), CAP("postponed by *weather*")]),
 ("A river of moisture from the Pacific is aimed at Southern California.", C(-134, 30, 44), C(-128, 31, 34), [CA(0), *RIV(0.1, 2.0), P(*PAS, "PASADENA", 0.1, "red", labelDy=-110), L("ATMOSPHERIC RIVER", -133, 32.2, 1.2), CAP("an *atmospheric river*")]),
 ("And Pasadena sits right below the San Gabriel Mountains.", C(-118.1, 34.2, 4), C(-118.0, 34.2, 2.0), [CA(0), R([], "teal", "SAN GABRIEL MTNS", 1.4, poly=SGM, labelAt=[-117.93, 34.31]), P(*PAS, "PASADENA", 0.1, "red"), CAP("below the *San Gabriel Mountains*")]),
 ("Forecasters said mountain slopes could get up to twelve inches of rain.", C(-118.0, 34.2, 2.0), C(-118.0, 34.2, 1.7), [CA(0), R([], "teal", None, 0, poly=SGM), P(*PAS, "PASADENA", 0, "red"), NUM("UP TO 12 INCHES", 1.8, y=1330, size=130), CAP("on the *mountain slopes*")]),
 ("As of Thursday morning, the new plan is Saturday, January second.", C(-118.5, 35, 12), C(-118.3, 34.6, 7), [CA(0), P(*PAS, "PASADENA", 0.1, "red"), NUM("SAT, JAN 2", 1.6, y=1330, size=180, color="green"), CAP("the *new plan*, for now")]),
 ("Normally, it only moves when New Year's Day is a Sunday. That rule dates back to 1893.", C(-118.4, 34.6, 7), C(-118.2, 34.3, 4), [CA(0), P(*PAS, "PASADENA", 0, "red"), NUM("NEVER ON SUNDAY", 1.6, y=1330, size=125), CAP("a rule from *1893*")]),
 ("And in 1942, the Rose Bowl game was played in Durham, North Carolina.", US, C(-97, 37, 54), [CA(0), P(*PAS, "PASADENA", 0, "red"), S(["North Carolina"], "blue", None, 2.6), PATH([PAS, (-108, 38.5), (-97, 40), (-87, 39), (-78.9, 36.0)], 1.0, 2.2), P(-78.9, 36.0, "DURHAM", 3.4, labelDx=-10), NUM("1942", 0.4, y=1300, size=180), CAP("the *Rose Bowl* moved in 1942")]),
 ("Have you ever seen it in person? Follow for more maps.", C(-116, 37, 24), C(-117, 36, 20), [CA(0, "solid"), P(*PAS, "PASADENA", 0, "red"), FOLLOW, CAP("ever seen it *in person*?")]),
]

SOUTH = ["South Carolina", "North Carolina", "Georgia", "Alabama", "Mississippi", "Louisiana", "Tennessee", "Arkansas", "Virginia", "Florida", "Texas", "Kentucky"]
SPECS["newyear_food"] = [
 ("What does America eat for New Year's luck?", US, C(-96, 38, 60), [ALLX("yellow", 0.2), TIT("WHAT DOES AMERICA EAT FOR NEW YEAR'S LUCK?", 0.05), CAP("*lucky* New Year foods")]),
 ("In the South, it's black-eyed peas.", C(-90, 34, 40), C(-88, 33, 32), [S(SOUTH, "orange", None, 0.1), L("THE SOUTH", -88, 33.2, 0.3), NUM("BLACK-EYED PEAS", 0.9, y=1330, size=125), CAP("often with *collard greens*")]),
 ("With rice and pork, that's Hoppin' John, a classic from the South Carolina Lowcountry.", C(-83, 34, 18), C(-80.6, 33.3, 9), [S(["South Carolina"], "orange", "SOUTH CAROLINA", 0.1, labelAt=[-81.0, 34.1]), P(-79.93, 32.78, "CHARLESTON", 2.6, labelDx=-60), NUM("HOPPIN' JOHN", 1.0, y=1330, size=150), CAP("peas, *rice* and *pork*")]),
 ("In Pennsylvania and parts of Ohio, it's pork and sauerkraut.", C(-82, 40, 24), C(-80, 40.5, 15), [S(["Pennsylvania"], "green", "PENNSYLVANIA", 0.1, labelAt=[-77.6, 41.0]), S(["Ohio"], "teal", "OHIO", 1.0, labelAt=[-82.8, 40.3]), NUM("PORK & SAUERKRAUT", 2.0, y=1330, size=110), CAP("in *Pennsylvania* and *Ohio*")]),
 ("The Pennsylvania Dutch brought that one from Germany.", C(-33, 46, 124), C(-33, 46, 116), [S(["Pennsylvania"], "green", None, 0.1), R(["Germany"], "yellow", None, 1.2), L("GERMANY", 9.5, 45.5, 1.3, labelDy=40), L("PENNSYLVANIA", -70, 36.5, 0.2, labelDy=30), PATH([(10.4, 51), (-5, 55), (-25, 56), (-50, 51), (-77.6, 41)], 1.3, 1.5), CAP("a *German* tradition")]),
 ("In New Mexico, it can be posole, a stew of hominy and chile.", C(-106, 36, 22), C(-106.1, 34.6, 13), [S(["New Mexico"], "red", "NEW MEXICO", 0.1, style="glow", labelAt=[-106.1, 34.6]), NUM("POSOLE", 1.6, y=1330, size=180), CAP("*hominy* and *chile* stew")]),
 ("In Minnesota, Wisconsin and Iowa, look for pickled herring.", C(-93, 42, 28), C(-92.5, 44, 19), [S(["Minnesota"], "blue", "MINNESOTA", 0.2, labelAt=[-94.6, 46.0]), S(["Wisconsin"], "teal", "WISCONSIN", 0.9, labelAt=[-89.8, 44.4]), S(["Iowa"], "purple", "IOWA", 1.6, labelAt=[-93.5, 42.0]), NUM("PICKLED HERRING", 2.3, y=1350, size=125), CAP("a *Scandinavian* habit")]),
 ("And New Orleans? King cake season starts January sixth.", C(-91, 32, 16), C(-91, 31, 9), [S(["Louisiana"], "purple", "LOUISIANA", 0.1, labelAt=[-92.3, 31.4]), P(-90.07, 29.95, "NEW ORLEANS", 0.3, labelDx=-40), NUM("KING CAKE: JAN 6", 1.4, y=1330, size=125), CAP("*king cake* is next")]),
 ("What's on your plate? Follow for more maps.", US, C(-96, 38, 60), [S(SOUTH, "orange", None, 0), S(["Pennsylvania", "Ohio"], "green", None, 0), S(["New Mexico"], "red", None, 0), S(["Minnesota", "Wisconsin", "Iowa"], "blue", None, 0), FOLLOW, CAP("what's on *your* plate?")]),
]

OC = (-83.61, 32.84); OK_ = (-95.96, 35.62)
GA = lambda t0=0, lab=None, s="solid": S(["Georgia"], "orange", lab, t0, style=s, labelAt=[-82.9, 31.7])
SPECS["newest_park"] = [
 ("Where is America's newest national park?", US, C(-96, 38, 60), [ALLX("green", 0.2), TIT("WHERE IS AMERICA'S NEWEST NATIONAL PARK?", 0.05), CAP("a *brand new* national park")]),
 ("It's in Georgia, and it's the state's very first.", C(-88, 35, 30), C(-83.4, 32.8, 13), [GA(0.1, "GEORGIA", "glow"), NUM("GEORGIA'S FIRST", 1.2, y=1330, size=130), CAP("the *first* in Georgia")]),
 ("Ocmulgee Mounds, in Macon, got the title on December 30th.", C(-83.5, 33, 11), C(-83.6, 32.9, 6), [GA(0, None, "tint"), P(*OC, "OCMULGEE MOUNDS", 0.2, "green"), NUM("DEC 30, 2026", 2.0, y=1330, size=150), CAP("in *Macon*, Georgia")]),
 ("That's about an hour and a half south of Atlanta.", C(-83.8, 33.2, 6), C(-83.9, 33.3, 4.4), [GA(0, None, "tint"), P(*OC, "OCMULGEE MOUNDS", 0, "green"), P(-84.39, 33.75, "ATLANTA", 0.9, labelDy=-110), PATH([(-84.39, 33.75), (-84.2, 33.4), (-83.95, 33.05), OC], 0.8, 1.3), CAP("south of *Atlanta*")]),
 ("It holds more than twelve thousand years of human history.", C(-83.7, 32.9, 5), C(-83.6, 32.85, 3.4), [GA(0, None, "tint"), P(*OC, "OCMULGEE MOUNDS", 0, "green"), NUM("12,000+ YEARS", 0.6, y=1330, size=150), CAP("of *human history*")]),
 ("Its Great Temple Mound rises 55 feet.", C(-83.6, 32.85, 3.4), C(-83.6, 32.85, 2.2), [GA(0, None, "tint"), P(*OC, "GREAT TEMPLE MOUND", 0, "green"), NUM("55 FEET", 1.8, y=1330, size=180), CAP("an *earthen* mound")]),
 ("This is the homeland of the Muscogee people. In the 1830s, they were forced west.", C(-88, 34, 26), C(-89.5, 34.5, 23), [GA(0, None, "tint"), P(*OC, "MUSCOGEE HOMELAND", 0.2, "green", labelDx=-60), PATH([OC, (-87, 34.2), (-91.5, 35.4), OK_], 3.0, 1.8), S(["Oklahoma"], "teal", None, 3.6, style="tint"), CAP("forced west in the *1830s*")]),
 ("Today their capital in Oklahoma has almost the same name. Okmulgee.", C(-93, 35.5, 18), C(-96.8, 35.5, 11), [S(["Oklahoma"], "teal", "OKLAHOMA", 0.1, labelAt=[-98.3, 36.3]), P(*OK_, "OKMULGEE", 2.4, "green", labelDx=-20), CAP("*Okmulgee*, Oklahoma")]),
 ("Have you been to this one? Follow for more maps.", US, C(-92, 36, 40), [ALLX("green", 0), GA(0), P(*OC, "NEW PARK", 0, "green"), FOLLOW, CAP("have *you* been?")]),
]

CL = [(-32.6, 31.5), (-21, 33.9), (-11.0, 35.4), (-5.2, 35.8), (1.0, 35.7), (10.0, 34.7), (17.3, 33.0), (23.4, 30.8), (28.8, 28.2), (33.4, 25.3), (38.0, 22.0), (42.4, 18.4), (46.8, 14.5), (51.7, 10.1), (57.6, 5.2), (65.9, -0.9)]
def band(cl, half=1.15):
    up, dn = [], []
    for i, (x, y) in enumerate(cl):
        a, b = cl[max(0, i - 1)], cl[min(len(cl) - 1, i + 1)]; k = math.cos(math.radians(y))
        dx, dy = (b[0] - a[0]) * k, b[1] - a[1]; n = math.hypot(dx, dy); nx, ny = -dy / n, dx / n
        up.append([x + nx * half / k, y + ny * half]); dn.append([x - nx * half / k, y - ny * half])
    r = up + dn[::-1]; return r + [r[0]]
B = lambda t0=0: R([], "purple", None, t0, poly=band(CL))
SHADOW = lambda pts, t0, d: dict(PATH(pts, t0, d, "yellow", True), width=8)
SPECS["eclipse_2027"] = [
 ("Where will the sun vanish for six minutes?", C(12, 25, 110), C(14, 25, 95), [B(0.4), SHADOW(CL, 0.5, 2.4), TIT("WHERE WILL THE SUN VANISH FOR SIX MINUTES?", 0.05), CAP("the *eclipse* of the century")]),
 ("On August 2nd, 2027, the moon's shadow races from the Atlantic to the Indian Ocean.", C(14, 22, 110), C(16, 20, 112), [B(0.1), SHADOW(CL, 0.6, 3.2), L("ATLANTIC", -18, 28.5, 1.6), L("INDIAN OCEAN", 53, -9, 3.4, labelDx=0), NUM("AUG 2, 2027", 0.5, y=1405, size=125), CAP("the path of *totality*")]),
 ("It crosses southern Spain and northern Morocco. Tangier gets almost five minutes of darkness.", C(-5, 36, 26), C(-5, 35.6, 14), [R(["Spain"], "red", None, 0.8, style="tint"), R(["Morocco"], "green", None, 2.0, style="tint"), B(0), SHADOW(CL, 0.1, 1.0), L("SPAIN", -4.2, 38.6, 0.9), L("MOROCCO", -6.2, 32.8, 2.1), P(-5.81, 35.77, "TANGIER", 3.4), CAP("*Spain* and *Morocco*")]),
 ("Then Algeria, Tunisia and Libya.", C(8, 33, 50), C(11, 32, 38), [R(["Algeria"], "orange", "ALGERIA", 0.3, style="tint", labelAt=[2.6, 30.5]), R(["Tunisia"], "red", "TUNISIA", 1.0, style="tint", labelAt=[9.6, 36.6]), R(["Libya"], "teal", "LIBYA", 1.7, style="tint", labelAt=[17.5, 27.5]), B(0), SHADOW(CL, 0, .5), CAP("across *North Africa*")]),
 ("The longest darkness is near Luxor, Egypt. Six minutes, twenty-three seconds.", C(28, 28, 34), C(32, 26.4, 16), [R(["Egypt"], "yellow", None, 0.3, style="tint"), B(0), SHADOW(CL, 0, .3), P(32.64, 25.69, "LUXOR", 1.4), L("EGYPT", 29.5, 29.4, 0.4), NUM("6 MIN 23 SEC", 2.6, y=1330, size=160), CAP("near *Luxor*, Egypt")]),
 ("On land, no total eclipse will beat that until 2114.", C(32, 26, 40), C(30, 25, 70), [B(0), SHADOW(CL, 0, .3), P(32.64, 25.69, "LUXOR", 0), NUM("UNTIL 2114", 1.2, y=1330, size=170), CAP("the *longest* for 87 years")]),
 ("Next come Saudi Arabia, Yemen and Somalia.", C(42, 20, 50), C(45, 16, 44), [R(["Saudi Arabia"], "green", "SAUDI ARABIA", 0.5, style="tint", labelAt=[45, 24.5]), R(["Yemen"], "orange", "YEMEN", 1.4, style="tint", labelAt=[48.6, 16.6]), R(["Somalia", "Somaliland"], "blue", "SOMALIA", 2.0, style="tint", labelAt=[45.5, 5.5]), B(0), SHADOW(CL, 0, .3), CAP("then *Arabia* and *Somalia*")]),
 ("And the United States? Not this time.", US, C(-96, 38, 60), [ALLX("red", 0.1), NUM("NOT THIS TIME", 0.9, y=1300, size=140, color="red"), CAP("no *totality* in the US")]),
 ("Alaska gets one in 2033. The lower 48 must wait until 2044.", C(-120, 50, 80), C(-122, 50, 84), [S(["Alaska"], "teal", None, 0.1), L("ALASKA 2033", -152, 64.5, 0.3), S(["Montana", "North Dakota"], "orange", None, 2.0), L("MONTANA & N. DAKOTA 2044", -106, 44.0, 2.3), CAP("the *next ones* at home")]),
 ("Would you travel for it? Follow for more maps.", C(14, 24, 100), C(16, 23, 106), [B(0), SHADOW(CL, 0, 1.6), FOLLOW, CAP("would you *travel* for it?")]),
]

if __name__ == "__main__":
    mode, slug = sys.argv[1], sys.argv[2]; spec = SPECS[slug]; d = os.path.join(HERE, "coif_" + slug); os.makedirs(d, exist_ok=True)
    if mode == "sents": json.dump([s[0].replace("Ocmulgee", "Oak-mull-ghee").replace("Okmulgee", "Oak-mull-ghee").replace("Macon", "Mayken").replace("Muscogee", "Muh-scoh-ghee").replace("posole", "poh-so-lay") for s in spec], open(os.path.join(d, "sents.json"), "w"), indent=1)
    else:
        tm = json.load(open(os.path.join(d, "vo.json"))); shots = []
        for i, (txt, a, b, els) in enumerate(spec):
            st = 0 if i == 0 else tm[i]["start"]; en = tm[i + 1]["start"] if i + 1 < len(tm) else tm[i]["end"] + 1.2
            shots.append({"start": round(st, 3), "end": round(en, 3), "elements": els, "cam": {"from": a, "to": b}})
        json.dump({"vo": "vo.wav", "shots": shots}, open(os.path.join(d, "scene.json"), "w"), indent=1)
        print(slug, "dur", shots[-1]["end"])
        json.dump([round(s["start"] + .92 * (s["end"] - s["start"]) - (.4 if i == len(shots) - 1 else 0), 2) for i, s in enumerate(shots)], open(os.path.join(d, "t.json"), "w"))
