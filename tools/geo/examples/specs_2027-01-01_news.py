"""News specs 2027-01-01. usage: python3 specs_2027-01-01_news.py sents|scene SLUG  (writes work/news_SLUG/)"""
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

# ---------- 1. Ras Al Khaimah record firework shell ----------
RAK = (55.74, 25.69); COLO = (-105.5, 39.0)
UAE = lambda t0=0, s="solid", lab=None: R(["United Arab Emirates"], "orange", lab, t0, style=s)
SPECS["rak_firework_record"] = [
 ("Where did the heaviest firework shell ever launched light up the sky for 2027?", C(45, 25, 60), C(54, 24.5, 30), [UAE(0.4, "tint"), TIT("WHERE DID THE HEAVIEST FIREWORK EVER LIGHT UP THE SKY?", 0.1), CAP("the *heaviest* firework ever?")]),
 ("In Ras Al Khaimah, in the United Arab Emirates.", C(54, 24.5, 30), C(55.6, 25.2, 9), [UAE(0, "solid", "UAE"), P(*RAK, "RAS AL KHAIMAH", 0.4), CAP("*Ras Al Khaimah*, UAE")]),
 ("At midnight, one shell weighing fifteen hundred kilograms, over three thousand pounds, went up.", C(55.6, 25.2, 9), C(55.74, 25.69, 4), [UAE(0), D(*RAK, "MARJAN BEACH", 0.2), NUM("1,500 KG", 0.5, y=1250, size=190), NUM("3,300+ LB", 1.6, y=1430, size=130, color="white"), CAP("one shell: *1,500 kg*")]),
 ("Its ball of light was more than six hundred meters across.", C(55.74, 25.69, 3.5), C(55.74, 25.69, 3), [UAE(0), D(*RAK, "MARJAN BEACH", 0), NUM("600+ METERS", 0.4, y=1300, size=170), CAP("more than *600 meters* wide")]),
 ("It beat the old record: a twelve hundred sixty-eight kilogram shell fired in Colorado, in 2020.", C(-20, 38, 215), C(-25, 38, 205), [UAE(0), S(["Colorado"], "blue", None, 0.6, style="solid"), P(*RAK, "RAS AL KHAIMAH", 0), P(*COLO, "COLORADO", 0.8, "blue"), PATH([RAK, (20, 45), (-50, 50), COLO], 0.5, 1.6), NUM("OLD RECORD: 1,268 KG", 1.6, y=1400, size=110), CAP("old record: *Colorado*, 2020")]),
 ("Four thousand drones also lit up five kilometers of beach.", C(55.6, 25.4, 6), C(55.74, 25.69, 3), [UAE(0), CARD(["4,000 DRONES", "5 KM OF BEACH"], 0.2), CAP("*4,000 drones*")]),
 ("It's the fifteenth world record set at Ras Al Khaimah's New Year's Eve.", C(55.6, 25.2, 9), C(54, 24.5, 20), [UAE(0, "glow", "UAE"), P(*RAK, "RAS AL KHAIMAH", 0), NUM("RECORD #15", 0.5, y=1300, size=180), CAP("world record number *15*")]),
 ("Would you watch a firework that big? Follow for more maps.", C(54, 24.5, 20), C(52, 24, 35), [UAE(0, "solid", "UAE"), P(*RAK, "RAS AL KHAIMAH", 0.1), FOLLOW, CAP("would *you* watch it?")]),
]

# ---------- 2. NHL Winter Classic in Salt Lake City ----------
SLC = (-111.85, 40.76); DEN = (-104.99, 39.74)
UT = lambda t0=0, s="solid", lab=None: S(["Utah"], "blue", lab, t0, style=s, labelAt=[-111.6, 38.6])
SPECS["winter_classic_utah"] = [
 ("Who won hockey's biggest outdoor game with forty-four seconds left?", C(-97, 39, 60), C(-108, 40, 30), [UT(0.4, "tint"), TIT("WHO WON HOCKEY'S BIGGEST OUTDOOR GAME WITH 44 SECONDS LEFT?", 0.1), CAP("*44 seconds* left?")]),
 ("The NHL Winter Classic came to Salt Lake City, Utah, for the first time.", C(-108, 40, 30), C(-111.8, 40.5, 10), [UT(0, "solid", "UTAH"), P(*SLC, "SALT LAKE CITY", 0.5), NUM("1ST IN UTAH", 1.2, y=1350, size=150), CAP("first time in *Utah*")]),
 ("Over fifty thousand fans packed Rice-Eccles Stadium.", C(-111.8, 40.5, 12), C(-111.85, 40.5, 8), [UT(0), D(*SLC, "RICE-ECCLES STADIUM", 0.2), NUM("50,034 FANS", 0.6, y=1300, size=170), CAP("*50,000+* fans")]),
 ("The Utah Mammoth hosted the Colorado Avalanche, from Denver.", C(-111, 40, 14), C(-108, 40, 16), [UT(0, "solid"), S(["Colorado"], "red", "COLORADO", 0.4, style="solid", labelAt=[-105.5, 38.2]), P(*SLC, "SALT LAKE CITY", 0, "blue"), P(*DEN, "DENVER", 0.6, "red"), PATH([DEN, SLC], 0.8, 1.2, "red"), CAP("*Mammoth* vs *Avalanche*")]),
 ("Colorado struck first, on a Gabriel Landeskog power play.", C(-108, 40, 16), C(-109, 40, 14), [UT(0, "tint"), S(["Colorado"], "red", None, 0, style="solid"), P(*DEN, "DENVER", 0, "red"), NUM("AVALANCHE 1-0", 0.4, y=1300, size=150, color="red"), CAP("*Colorado* scores first")]),
 ("Late in the third, MacKenzie Weegar tied it.", C(-109, 40, 14), C(-111.85, 40.3, 9), [UT(0, "solid"), D(*SLC, "RICE-ECCLES STADIUM", 0.1), NUM("1-1", 0.4, y=1300, size=200, color="white"), CAP("*Weegar* ties it")]),
 ("Then Vincent Trocheck tipped in the winner with forty-four seconds left.", C(-111.85, 40.3, 9), C(-111.85, 40.4, 7.5), [UT(0, "glow"), D(*SLC, "RICE-ECCLES STADIUM", 0), NUM("0:44 LEFT", 0.4, y=1300, size=190), CAP("*Trocheck*, with *44 seconds* left")]),
 ("Final score: Utah two, Colorado one.", C(-111.85, 40.4, 7.5), C(-111.85, 40.4, 7.5), [UT(0), CARD(["UTAH 2", "COLORADO 1"], 0.2, size=130), CAP("*Utah 2*, Colorado 1")]),
 ("It was the Mammoth's first Winter Classic win.", C(-108, 40, 16), C(-111, 40, 12), [UT(0, "glow", "UTAH"), P(*SLC, "SALT LAKE CITY", 0.1, "blue"), NUM("FIRST WIN", 0.5, y=1300, size=180), CAP("the Mammoth's *first* Winter Classic win")]),
 ("Would you sit outside for a hockey game? Follow for more maps.", C(-111, 40, 12), C(-105, 40, 30), [UT(0, "solid", "UTAH"), S(["Colorado"], "red", "COLORADO", 0, style="tint", labelAt=[-105.5, 38.6]), FOLLOW, CAP("would *you* sit outside?")]),
]

# ---------- 3. US tariff on Canadian cars ----------
DET = (-83.05, 42.33); OTT = (-75.7, 45.42); DC = (-77.04, 38.9)
CA = lambda t0=0, s="solid", lab=None: R(["Canada"], "red", lab, t0, style=s)
USA = lambda t0=0, s="tint", lab=None: R(["United States of America"], "blue", lab, t0, style=s)
NA = C(-98, 48, 80)
SPECS["canada_auto_tariff"] = [
 ("How big is the new U.S. tariff on cars from Canada?", C(-98, 50, 90), NA, [CA(0.4, "tint"), USA(0.6, "tint"), TIT("HOW BIG IS THE NEW U.S. TARIFF ON CANADIAN CARS?", 0.1), CAP("a *tariff* on Canadian cars?")]),
 ("On New Year's Eve, the White House raised tariffs on Canadian vehicles and auto parts.", NA, C(-85, 44, 40), [CA(0, "solid", "CANADA"), USA(0, "tint"), P(*DC, "WASHINGTON", 0.4, "blue"), CAP("Canadian *vehicles* and *auto parts*")]),
 ("The rate jumps from twenty-five percent to thirty-five percent.", C(-85, 44, 40), C(-85, 45, 36), [CA(0, "solid"), USA(0, "tint"), NUM("25%", 0.3, y=1200, size=150, color="white"), NUM("35%", 1.3, y=1380, size=200), CAP("from *25%* to *35%*")]),
 ("For cars under the USMCA trade deal, it hits their non-U.S. parts.", C(-98, 40, 70), C(-98, 38, 66), [CA(0, "solid"), USA(0, "solid"), R(["Mexico"], "green", "MEXICO", 0.3, style="solid"), NUM("USMCA", 0.8, y=1350, size=150, color="white"), CAP("*USMCA* cars: *non-U.S. parts*")]),
 ("It's lower than the fifty percent first threatened in August.", C(-85, 44, 40), C(-85, 45, 38), [CA(0, "solid"), USA(0, "tint"), NUM("AUGUST: 50%", 0.3, y=1200, size=130, color="white"), NUM("NOW: 35%", 1.2, y=1380, size=150), CAP("lower than the *50%* threatened")]),
 ("Carmakers around Detroit are closely tied to Canada's auto industry.", C(-85, 44, 18), C(-83, 42.6, 6), [CA(0, "solid"), S(["Michigan"], "blue", "MICHIGAN", 0.2, style="solid", labelAt=[-84.6, 44.2]), P(*DET, "DETROIT", 0.6, "blue"), CAP("*Detroit*, Michigan")]),
 ("Canada's Prime Minister Mark Carney called the tariffs entirely unjustified.", C(-80, 44.5, 14), C(-76.5, 45.4, 12), [CA(0, "solid", "CANADA"), P(*OTT, "OTTAWA", 0.3, "red"), NUM("\"ENTIRELY UNJUSTIFIED\"", 0.8, y=1350, size=95, color="white"), CAP("*Carney*: \"entirely *unjustified*\"")]),
 ("He says Canada will take appropriate actions if they're implemented.", C(-76.5, 45.4, 12), C(-85, 50, 40), [CA(0, "glow"), P(*OTT, "OTTAWA", 0, "red"), NUM("\"APPROPRIATE ACTIONS\"", 0.5, y=1350, size=95, color="white"), CAP("Canada promises *appropriate actions*")]),
 ("Do you drive a car built in Canada? Follow for more maps.", C(-85, 50, 40), NA, [CA(0, "solid", "CANADA"), USA(0, "tint"), FOLLOW, CAP("is *your* car from Canada?")]),
]

# ---------- 4. Census: population clock ticks backward ----------
USC = C(-97, 38, 54)
USS = lambda t0=0, s="solid", c="blue": R(["United States of America"], c, None, t0, style=s)
SPECS["census_population_2027"] = [
 ("Why will America's population clock start 2027 ticking backward?", C(-97, 39, 62), USC, [USS(0.3, "tint"), TIT("WHY IS AMERICA'S POPULATION CLOCK TICKING BACKWARD?", 0.1), CAP("a clock going *backward*?")]),
 ("The Census Bureau projects three hundred forty-two and a half million Americans on New Year's Day.", USC, C(-97, 38, 50), [USS(0, "solid"), NUM("342,471,583", 0.5, y=1300, size=150), CAP("about *342.5 million* people")]),
 ("That's up just zero point one percent in a year.", C(-97, 38, 50), C(-97, 38, 48), [USS(0, "solid", "green"), NUM("+371,408", 0.3, y=1250, size=170, color="green"), NUM("+0.1%", 1.3, y=1420, size=130, color="white"), CAP("up just *0.1%*")]),
 ("This month, births and deaths are almost tied.", C(-97, 38, 48), C(-97, 38, 48), [USS(0, "tint"), CARD(["1 BIRTH / 9.1 S", "1 DEATH / 9.2 S"], 0.3, size=95), CAP("births and deaths almost *tied*")]),
 ("But net migration is negative, losing one person about every hundred thirty-four seconds.", C(-100, 35, 110), C(-60, 35, 160), [USS(0, "solid", "purple"), NUM("MIGRATION: -1", 0.5, y=1250, size=130, color="white"), NUM("EVERY 134 S", 1.3, y=1420, size=130), CAP("net migration: *negative*")]),
 ("So the population shrinks by one person about every hundred fifty-four seconds.", C(-97, 38, 54), C(-97, 38, 50), [USS(0, "solid", "red"), NUM("-1 PERSON", 0.3, y=1250, size=160, color="red"), NUM("EVERY 154 S", 1.2, y=1420, size=130), CAP("*-1* every *154 seconds*")]),
 ("The world keeps growing, to eight point two three billion.", C(-30, 25, 200), C(0, 20, 225), [USS(0, "tint", "white"), NUM("8,231,717,996", 0.5, y=1300, size=130), CAP("the world: *8.23 billion*")]),
 ("Did you expect the U.S. to shrink? Follow for more maps.", C(0, 20, 225), USC, [USS(0, "solid"), FOLLOW, CAP("did *you* expect it?")]),
]

# ---------- 5. New UN Security Council members ----------
BISH = (74.6, 42.87); NYC = (-73.97, 40.75)
P5 = ["United States of America", "United Kingdom", "France", "Russia", "China"]
WORLD = C(10, 28, 225)
KG = lambda t0=0, s="glow", lab=None: R(["Kyrgyzstan"], "yellow", lab, t0, style=s)
SPECS["unsc_new_members"] = [
 ("Which country joins the U.N. Security Council today for the very first time?", C(0, 30, 215), WORLD, [P(*NYC, "U.N. HQ, NEW YORK", 0.6, "blue"), TIT("WHICH COUNTRY JOINS THE U.N. SECURITY COUNCIL FOR THE FIRST TIME?", 0.1), CAP("for the *first time* ever?")]),
 ("The Council has fifteen members, and five of them are permanent.", WORLD, C(20, 35, 215), [R(P5, "blue", None, 0.3, style="solid"), NUM("15 MEMBERS", 0.3, y=1250, size=150, color="white"), NUM("5 PERMANENT", 1.2, y=1420, size=130), CAP("*15* members, *5* permanent")]),
 ("The U.S., Britain, France, Russia and China.", C(20, 35, 215), C(20, 35, 215), [R(P5, "blue", None, 0, style="glow"), CARD(["U.S. · U.K. · FRANCE", "RUSSIA · CHINA"], 0.2, size=90), CAP("the *permanent five*")]),
 ("Five new members start two-year terms on January first.", C(20, 35, 215), WORLD, [R(P5, "blue", None, 0, style="tint"), NUM("2-YEAR TERMS", 0.3, y=1250, size=140, color="white"), NUM("5 NEW · JAN 1", 1.2, y=1420, size=140), CAP("*5 new* members from *Jan 1*")]),
 ("From Europe, Austria and Portugal.", C(10, 45, 40), C(2, 45, 36), [R(["Austria"], "orange", "AUSTRIA", 0.2, style="solid"), R(["Portugal"], "orange", "PORTUGAL", 0.8, style="solid"), CAP("*Austria* and *Portugal*")]),
 ("Then Zimbabwe in Africa, and Trinidad and Tobago in the Caribbean.", C(-5, 0, 115), C(-15, -2, 125), [R(["Zimbabwe"], "green", "ZIMBABWE", 0.2, style="solid"), R(["Trinidad and Tobago"], "green", None, 1.2, style="solid"), P(-61.3, 10.5, "TRINIDAD & TOBAGO", 1.2, "green"), CAP("*Zimbabwe*, *Trinidad and Tobago*")]),
 ("And Kyrgyzstan, in Central Asia, for the first time since joining the U.N. in 1992.", C(60, 40, 60), C(74.5, 41.5, 26), [KG(0.3, "glow"), P(*BISH, "KYRGYZSTAN", 0.9), NUM("FIRST TIME EVER", 1.5, y=1350, size=140), CAP("*Kyrgyzstan*: a *first*")]),
 ("It beat the Philippines after four rounds, one hundred forty-two votes to forty-nine.", C(74.5, 41.5, 26), C(100, 25, 75), [KG(0, "solid"), R(["Philippines"], "red", "PHILIPPINES", 0.5, style="tint"), CARD(["KYRGYZSTAN 142", "PHILIPPINES 49"], 1.0, size=110), CAP("*142* to *49*")]),
 ("Which country should join next? Follow for more maps.", C(20, 28, 215), WORLD, [R(["Austria", "Portugal", "Zimbabwe", "Trinidad and Tobago"], "orange", None, 0, style="solid"), KG(0, "glow"), FOLLOW, CAP("who should join *next*?")]),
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
