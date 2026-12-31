"""News specs 2026-12-31. usage: python3 specs_2026-12-31_news.py sents|scene SLUG  (writes work/news_SLUG/)"""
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

# ---------- 1. Sydney New Year's Eve fireworks ----------
SYD = (151.21, -33.86); AKL = (174.76, -36.85); NYC = (-74.0, 40.71)
AU = lambda t0=0, s="tint", lab=None: R(["Australia"], "orange", lab, t0, style=s)
SPECS["sydney_fireworks"] = [
 ("Where will about a million people watch nine tonnes of fireworks tonight?", C(140, -28, 70), C(148, -32, 40), [AU(0.4, "tint", "AUSTRALIA"), TIT("WHERE WILL 1 MILLION PEOPLE WATCH 9 TONNES OF FIREWORKS?", 0.1), CAP("*9 tonnes* of fireworks?")]),
 ("In Sydney, Australia, one of the first big cities to reach 2027.", C(148, -32, 40), C(151, -33.8, 14), [AU(0, "solid"), P(*SYD, "SYDNEY", 0.4), NUM("2027", 1.0, y=1350, size=170), CAP("*Sydney*, Australia")]),
 ("Its midnight show packs more than nine tonnes of fireworks.", C(151, -33.8, 10), C(151.2, -33.86, 6), [AU(0), D(*SYD, "SYDNEY HARBOUR", 0.2), NUM("9+ TONNES", 0.6, y=1300, size=170), CAP("more than *9 tonnes*")]),
 ("That's thirteen thousand five hundred shells, and over forty thousand effects.", C(151.2, -33.86, 6), C(151.2, -33.86, 5), [AU(0), CARD(["13,500 SHELLS", "40,000+ EFFECTS"], 0.2)]),
 ("They fire from the Harbour Bridge, the Opera House, and eight barges.", C(151.2, -33.86, 4.5), C(151.2, -33.86, 3.5), [AU(0), P(151.21, -33.85, "BRIDGE + OPERA HOUSE", 0.2), NUM("+ 8 BARGES", 1.6, y=1350, size=120, color="white"), CAP("*bridge*, *Opera House*, *8 barges*")]),
 ("The city says more fireworks than ever will fly from two hundred seventy spots on the bridge.", C(151.21, -33.85, 3.5), C(151.21, -33.85, 3), [AU(0), P(151.21, -33.85, "HARBOUR BRIDGE", 0), NUM("270 SPOTS", 0.6, y=1300, size=170), CAP("*270* firing spots on the bridge")]),
 ("About a million people were expected along the harbour, even in the rain.", C(151.2, -33.86, 4), C(151.2, -33.86, 5), [AU(0), D(*SYD, "SYDNEY HARBOUR", 0.1), NUM("~1 MILLION", 0.5, y=1300, size=170), CAP("about *1 million* people")]),
 ("And Sydney hits midnight sixteen hours before New York.", C(160, 0, 200), C(-170, 5, 230), [AU(0, "solid"), R(["United States of America"], "blue", None, 0.2, style="tint"), P(*SYD, "SYDNEY", 0.1), P(*NYC, "NEW YORK", 0.8, "blue"), PATH([SYD, (180, -10), (-120, 20), NYC], 0.4, 1.6), NUM("16 HOURS AHEAD", 1.2, y=1450, size=110), CAP("*16 hours* before New York")]),
 ("Would you watch it in the rain? Follow for more maps.", C(148, -32, 30), C(151, -33.8, 12), [AU(0, "solid", "AUSTRALIA"), P(*SYD, "SYDNEY", 0.1), FOLLOW, CAP("would you watch it *in the rain*?")]),
]

# ---------- 2. Greece under-15 social media ban ----------
GR = lambda t0=0, s="solid", lab=None: R(["Greece"], "blue", lab, t0, style=s)
EU27 = ["France","Germany","Spain","Portugal","Italy","Poland","Ireland","Netherlands","Belgium","Austria","Czechia","Denmark","Sweden","Finland","Greece","Romania","Hungary","Bulgaria","Croatia","Slovakia","Slovenia","Lithuania","Latvia","Estonia","Luxembourg","Cyprus"]
EUR = C(15, 50, 45); GRC = C(23.5, 38.5, 14)
SPECS["greece_social_ban"] = [
 ("Which European country is about to take kids under fifteen off social media?", EUR, C(18, 46, 38), [R(EU27, "white", None, 0.3, style="tint"), TIT("WHICH COUNTRY IS TAKING KIDS UNDER 15 OFF SOCIAL MEDIA?", 0.1), CAP("kids under *15*, offline?")]),
 ("Starting January first, it's Greece.", C(18, 46, 38), GRC, [R(EU27, "white", None, 0, style="tint"), GR(0.3, "glow", "GREECE"), NUM("JAN 1", 0.9, y=1350, size=170), CAP("from *January 1*: *Greece*")]),
 ("It's the first nationwide ban like this in the European Union.", EUR, C(15, 50, 42), [R(EU27, "white", None, 0, style="tint"), GR(0, "glow"), NUM("1ST IN THE EU", 0.6, y=1350, size=130), CAP("the *first* in the *EU*")]),
 ("Facebook, Instagram and TikTok must check users' ages.", GRC, C(23.5, 38.5, 12), [GR(0, "solid"), CARD(["FACEBOOK", "INSTAGRAM", "TIKTOK"], 0.3), CAP("platforms must *check ages*")]),
 ("A government app called Kids Wallet can confirm someone is old enough.", C(23.5, 38.5, 12), C(23.73, 38.0, 8), [GR(0, "solid"), P(23.73, 37.98, "ATHENS", 0.2), NUM("KIDS WALLET", 0.7, y=1300, size=140), CAP("a government app: *Kids Wallet*")]),
 ("It goes by birth year, so kids turning fifteen during 2027 are allowed.", C(23.73, 38.0, 8), GRC, [GR(0, "tint"), NUM("BORN IN 2012?", 0.3, y=1200, size=130), NUM("YOU'RE IN", 1.1, y=1380, size=130, color="green"), CAP("it goes by *birth year*")]),
 ("Australia went further, banning under-sixteens in December 2025.", C(100, -10, 120), C(134, -26, 50), [GR(0, "tint"), R(["Australia"], "orange", "AUSTRALIA", 0.5, style="solid"), NUM("UNDER 16", 1.2, y=1350, size=150), CAP("*Australia*: under *16*")]),
 ("And Britain plans an under-sixteen ban starting in May.", C(0, 52, 30), C(-2, 54, 18), [R(["United Kingdom"], "red", "UK", 0.2, style="solid"), NUM("UNDER 16 · MAY", 0.9, y=1350, size=120), CAP("*Britain*: under *16*, from May")]),
 ("Should your country do the same? Follow for more maps.", EUR, C(18, 46, 40), [R(EU27, "white", None, 0, style="tint"), GR(0, "glow"), R(["United Kingdom"], "red", None, 0, style="tint"), FOLLOW, CAP("should *your country* do it?")]),
]

# ---------- 3. Utah wins Fiesta Bowl ----------
US = C(-97, 38, 54)
GLN, SLC, MIA, NOLA, ARL, ATL, PAS = (-112.26, 33.53), (-111.89, 40.76), (-80.19, 25.76), (-90.07, 29.95), (-97.09, 32.75), (-84.39, 33.75), (-118.15, 34.16)
SPECS["utah_fiesta_bowl"] = [
 ("Which team just won its first-ever College Football Playoff game?", C(-97, 39, 62), C(-100, 38, 50), [R(["United States of America"], "white", None, 0.3, style="tint"), TIT("WHICH TEAM JUST WON ITS FIRST-EVER PLAYOFF GAME?", 0.1), CAP("its *first-ever* playoff win?")]),
 ("It happened in Glendale, Arizona, at the Fiesta Bowl.", C(-100, 38, 40), C(-112, 34, 12), [S(["Arizona"], "orange", "ARIZONA", 0.2, style="solid"), P(*GLN, "GLENDALE", 0.8), CAP("*Glendale*, Arizona: the *Fiesta Bowl*")]),
 ("Utah faced Miami.", C(-98, 34, 40), C(-96, 33, 42), [S(["Utah"], "red", "UTAH", 0.1, style="solid"), S(["Florida"], "green", "MIAMI", 0.6, style="solid", labelAt=[-81.5, 27.5]), P(*SLC, "SALT LAKE CITY", 0.3, "red"), P(*GLN, "GLENDALE", 0.1), PATH([SLC, GLN], 0.3, 0.9, "red"), PATH([MIA, GLN], 0.8, 1.2, "green"), CAP("*Utah* vs *Miami*")]),
 ("Final score: Utah thirty-five, Miami eighteen.", C(-112, 34, 12), C(-112, 34, 10), [S(["Arizona"], "orange", None, 0, style="tint"), P(*GLN, "GLENDALE", 0), CARD(["UTAH 35", "MIAMI 18"], 0.2, size=130), CAP("*Utah 35*, Miami 18")]),
 ("Running back Wayshawn Parker ran for a hundred fifty-three yards, with an eighty-five yard touchdown.", C(-112, 33, 10), C(-112.2, 32.0, 7), [S(["Arizona"], "orange", None, 0, style="tint"), P(*GLN, "GLENDALE", 0), NUM("153 YARDS", 0.4, y=1250, size=160), NUM("85-YARD TD", 1.4, y=1430, size=120, color="white"), CAP("*153 yards*, an *85-yard* TD")]),
 ("Next: the Sugar Bowl semifinal in New Orleans, January fifteenth.", C(-104, 34, 30), C(-98, 32, 30), [S(["Louisiana"], "purple", "LOUISIANA", 0.2, style="solid"), P(*GLN, "GLENDALE", 0), P(*NOLA, "NEW ORLEANS", 0.4, "purple"), PATH([GLN, NOLA], 0.3, 1.4), NUM("SUGAR BOWL · JAN 15", 1.2, y=1400, size=100), CAP("next: *New Orleans*, Jan 15")]),
 ("Utah will face Notre Dame or Iowa, who play Friday in Arlington, Texas.", C(-94, 33, 22), C(-95, 33, 20), [S(["Louisiana"], "purple", None, 0, style="tint"), S(["Texas"], "orange", "TEXAS", 0.6, style="solid", labelAt=[-99.5, 31.0]), P(*NOLA, "NEW ORLEANS", 0, "purple"), P(*ARL, "ARLINGTON", 0.9), NUM("NOTRE DAME vs IOWA", 1.6, y=1350, size=100, color="white"), CAP("*Notre Dame* or *Iowa*?")]),
 ("Also Friday: Georgia plays BYU in Atlanta, and Texas plays Wake Forest in Pasadena.", C(-98, 29, 50), C(-98, 28, 46), [S(["Georgia"], "red", None, 0.2, style="solid"), S(["California"], "blue", None, 1.4, style="solid"), P(*ATL, "ATLANTA", 0.3, "red"), P(*PAS, "PASADENA", 1.5, "blue"), NUM("GEORGIA vs BYU", 0.8, y=1200, size=100, color="white"), NUM("TEXAS vs WAKE FOREST", 2.0, y=1350, size=90, color="white"), CAP("*Atlanta* and *Pasadena*")]),
 ("Who wins it all? Follow for more maps.", US, C(-97, 38, 50), [S(["Utah"], "red", "UTAH", 0, style="solid"), P(*NOLA, "NEW ORLEANS", 0.2, "purple"), PATH([SLC, NOLA], 0.2, 1.2), FOLLOW, CAP("who wins *it all*?")]),
]

# ---------- 4. Times Square ball ----------
TSQ = (-73.9855, 40.758); HNL = (-157.86, 21.31)
NY = lambda t0=0, s="tint", lab=None: S(["New York"], "blue", lab, t0, style=s)
SPECS["times_square_ball"] = [
 ("How heavy is the ball that drops in Times Square tonight?", C(-96, 39, 60), C(-80, 41, 30), [NY(0.3), TIT("HOW HEAVY IS THE TIMES SQUARE BALL?", 0.1), CAP("how *heavy* is the ball?")]),
 ("At midnight in New York City, the world watches one spot.", C(-80, 41, 30), C(-74, 40.75, 5), [NY(0, "solid", "NEW YORK"), P(*TSQ, "TIMES SQUARE", 0.8), CAP("*Times Square*, New York City")]),
 ("The ball is twelve and a half feet wide.", C(-74, 40.75, 5), C(-73.99, 40.76, 3), [NY(0), P(*TSQ, "TIMES SQUARE", 0), NUM("12.5 FEET", 0.4, y=1300, size=180), CAP("*12.5 feet* wide")]),
 ("It weighs twelve thousand three hundred fifty pounds, more than six tons.", C(-73.99, 40.76, 3), C(-73.99, 40.76, 2.6), [NY(0), P(*TSQ, "TIMES SQUARE", 0), NUM("12,350 LB", 0.4, y=1250, size=180), NUM("6+ TONS", 1.4, y=1440, size=120, color="white"), CAP("*12,350 pounds*")]),
 ("It's covered in five thousand two hundred eighty Waterford crystals.", C(-73.99, 40.76, 2.6), C(-73.99, 40.76, 2.6), [NY(0), CARD(["5,280", "CRYSTALS"], 0.2), CAP("*5,280* crystals")]),
 ("It starts down at eleven fifty-nine, a sixty-second drop to midnight.", C(-73.99, 40.76, 2.6), C(-73.99, 40.76, 2.2), [NY(0), P(*TSQ, "TIMES SQUARE", 0), NUM("11:59 PM", 0.3, y=1250, size=170), NUM("60 SECONDS", 1.3, y=1430, size=120, color="white"), CAP("a *60-second* drop")]),
 ("The first ball, in 1907, weighed about seven hundred pounds.", C(-74, 40.75, 4), C(-74, 40.75, 5), [NY(0), CARD(["1907", "~700 LB"], 0.2), CAP("the first ball: *1907*")]),
 ("More than a billion people watch around the world.", C(-40, 30, 200), C(-20, 25, 230), [R(["United States of America"], "blue", None, 0, style="tint"), P(*TSQ, "NEW YORK", 0), NUM("1 BILLION+", 0.4, y=1350, size=170), CAP("*1 billion+* viewers")]),
 ("And when New York hits midnight, Hawaii still has five hours to go.", C(-108, 30, 85), C(-120, 28, 110), [NY(0, "solid"), S(["Hawaii"], "orange", None, 0.6, style="solid"), P(*TSQ, "NEW YORK", 0), P(*HNL, "HONOLULU, HAWAII", 0.6, "orange"), PATH([TSQ, HNL], 0.4, 1.5), NUM("5 HOURS LATER", 1.4, y=1330, size=120), CAP("Hawaii: *5 hours* later")]),
 ("Where will you watch the ball drop? Follow for more maps.", C(-80, 41, 30), C(-74, 40.75, 8), [NY(0, "solid", "NEW YORK"), P(*TSQ, "TIMES SQUARE", 0.1), FOLLOW, CAP("where will *you* watch it?")]),
]

# ---------- 5. Snap settlement ----------
DC = (-77.04, 38.9)
USA = lambda t0=0, s="tint", c="white": R(["United States of America"], c, None, t0, style=s)
SPECS["snap_settlement"] = [
 ("Why will Snapchat soon limit how long teens can use it?", C(-97, 39, 62), C(-97, 38, 54), [USA(0.3), TIT("WHY WILL SNAPCHAT LIMIT TEENS' TIME ON THE APP?", 0.1), CAP("*limits* for teens?")]),
 ("Its parent company, Snap, settled with thirty-nine attorneys general across the U.S.", US, C(-97, 38, 50), [USA(0, "solid", "blue"), NUM("39", 0.4, y=1250, size=200), NUM("ATTORNEYS GENERAL", 1.0, y=1420, size=100, color="white"), CAP("*39* attorneys general")]),
 ("They claimed the app was designed to hook young users.", C(-97, 38, 50), C(-90, 38, 40), [USA(0, "tint", "blue"), P(*DC, "WASHINGTON, D.C.", 0.3), CAP("designed to *hook* young users?")]),
 ("Snap will pay three hundred fifty million dollars, and up to five hundred million if more states join.", C(-97, 38, 50), C(-97, 38, 48), [USA(0, "solid", "green"), NUM("$350 MILLION", 0.4, y=1250, size=150), NUM("UP TO $500M", 1.6, y=1420, size=120, color="white"), CAP("*$350M*, up to *$500M*")]),
 ("Teens thirteen to seventeen get daily time limits by default.", C(-97, 38, 48), C(-97, 38, 46), [USA(0, "tint", "blue"), NUM("AGES 13-17", 0.3, y=1250, size=150), NUM("DAILY TIME LIMITS", 1.2, y=1420, size=110, color="white"), CAP("default *daily time limits*")]),
 ("Plus limits at night, and fewer notifications during school hours.", C(-97, 38, 46), C(-97, 38, 46), [USA(0, "tint", "purple"), CARD(["NIGHT LIMITS", "QUIETER SCHOOL HOURS"], 0.2, size=90), CAP("*night* limits, quieter *school hours*")]),
 ("Parents get stronger controls too.", C(-97, 38, 46), C(-97, 38, 44), [USA(0, "solid", "blue"), NUM("PARENTAL CONTROLS", 0.4, y=1300, size=110), CAP("stronger *parental controls*")]),
 ("The deal still needs a court's approval.", C(-90, 38, 40), C(-77.04, 38.9, 12), [USA(0, "tint", "white"), P(*DC, "WASHINGTON, D.C.", 0.2), NUM("COURT APPROVAL NEEDED", 0.8, y=1400, size=95), CAP("it still needs a *court's approval*")]),
 ("Should apps limit teens' screen time? Follow for more maps.", C(-97, 39, 60), C(-97, 38, 54), [USA(0, "solid", "blue"), FOLLOW, CAP("should apps *limit* teens?")]),
]

# ---------- 6. Who celebrates New Year first? (owner request 2026-12-31) ----------
KIR, CHA, AKL2, TON, APIA, SUVA, SYD2 = (-157.4, 1.9), (-176.5, -44.0), (174.76, -36.85), (-175.2, -21.14), (-171.76, -13.83), (178.44, -18.14), (151.21, -33.87)
PAGO, NIUE, BAKER, NYC2 = (-170.7, -14.28), (-169.87, -19.05), (-176.5, 0.5), (-74.0, 40.71)
IDL = [(180, 60), (180, 5), (-150, 5), (-150, -10), (-171.2, -10), (-171.2, -16), (-172.5, -17), (-172.5, -50), (180, -52), (180, -70)]
LINE = lambda t0=0, d=0.1: PATH(IDL, t0, d, "white", True)
PAC = C(-175, -15, 60)
SPECS["newyear_first_last"] = [
 ("Who celebrates New Year first, and who is the very last?", C(-160, 5, 110), C(-170, -10, 80), [LINE(0.4, 1.5), TIT("WHO CELEBRATES NEW YEAR FIRST... AND LAST?", 0.1), CAP("who's *first*, who's *last*?")]),
 ("The first to see 2027 were on Kiritimati, in Kiribati.", C(-170, -10, 80), C(-157.4, 1.9, 30), [LINE(0), R(["Kiribati"], "yellow", None, 0.2, style="solid"), P(*KIR, "KIRITIMATI", 0.5), NUM("UTC+14", 1.4, y=1350, size=150), CAP("first: *Kiritimati*, Kiribati")]),
 ("An hour after Kiribati came Auckland, Tonga and Samoa.", C(-176, -30, 40), C(-178, -25, 40), [LINE(0), R(["New Zealand"], "green", None, 0.1, style="solid"), R(["Tonga"], "green", None, 0.6, style="solid"), R(["Samoa"], "green", None, 1.0, style="solid"), P(*AKL2, "AUCKLAND", 0.2, "green"), P(*TON, "TONGA", 0.6, "green"), P(*APIA, "SAMOA", 1.0, "green"), NUM("+1 HOUR", 1.4, y=1120, size=140), CAP("*Auckland*, *Tonga*, *Samoa*")]),
 ("Then Fiji, and then Sydney, Australia.", C(-178, -25, 40), C(-192, -25, 48), [LINE(0), R(["Fiji"], "blue", None, 0.1, style="solid"), R(["Australia"], "blue", None, 0.8, style="solid"), P(*SUVA, "FIJI", 0.2, "blue"), P(*SYD2, "SYDNEY", 0.9, "blue"), CAP("then *Fiji*, then *Sydney*")]),
 ("New York has to wait nineteen hours longer than Kiribati.", C(-150, 15, 150), C(-115, 22, 130), [LINE(0), R(["United States of America"], "blue", None, 0.3, style="tint"), P(*KIR, "KIRITIMATI", 0), P(*NYC2, "NEW YORK", 0.5, "blue"), PATH([KIR, (-120, 25), NYC2], 0.4, 1.4), NUM("+19 HOURS", 1.2, y=1400, size=150), CAP("*New York*: *19 hours* later")]),
 ("But next door, American Samoa and Niue are the last places with people, a full day later.", C(-172, -14, 16), C(-171, -16, 12), [LINE(0), R(["Samoa"], "green", None, 0, style="solid"), R(["American Samoa"], "red", None, 0.4, style="solid"), R(["Niue"], "red", None, 0.8, style="solid"), P(*PAGO, "AMERICAN SAMOA", 0.6, "red"), P(*NIUE, "NIUE", 1.0, "red"), NUM("24 HOURS LATER", 1.5, y=640, size=120), CAP("*American Samoa*: a *full day* later")]),
 ("After that, only two empty U.S. islands remain: Baker and Howland.", C(-171, -16, 12), C(-176.5, 0.5, 14), [LINE(0), D(*BAKER, "BAKER & HOWLAND", 0.4), NUM("UTC-12", 1.0, y=1350, size=150), NUM("NOBODY LIVES HERE", 1.6, y=1500, size=90, color="white"), CAP("*Baker* and *Howland*: empty")]),
 ("From first to last, New Year takes twenty-six hours.", C(-160, 5, 160), C(-160, 5, 200), [LINE(0), P(*KIR, "FIRST", 0.1), D(*BAKER, "LAST", 0.4), NUM("26 HOURS", 0.6, y=1350, size=180), CAP("*26 hours* from first to last")]),
 ("Where will you be at midnight? Follow for more maps.", C(-160, 5, 200), C(-170, -10, 90), [LINE(0), P(*KIR, "FIRST", 0), D(*BAKER, "LAST", 0), FOLLOW, CAP("where will *you* be at midnight?")]),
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
