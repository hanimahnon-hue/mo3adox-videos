"""Fast vertical map-explainer renderer (1080x1920) for geography shorts.
Scene JSON -> MP4. Map drawn with cairo (antialiased vector, per frame), text with PIL, encoded by ffmpeg.

Scene format:
{ "vo": "vo.wav", "music": true,
  "shots": [ {"start": 0, "end": 4.2,
              "cam": {"from": {"lon":-100,"lat":40,"span":60}, "to": {...}},   # span = degrees of longitude across the width
              "flash": false,
              "elements": [ ...see E_* below, each with "t0" seconds after shot start... ] } ] }
Elements:
  {"type":"region","set":"countries|states|provinces","names":[...] (or "poly":[[lon,lat],...] + "labelAt"),"color":"orange","label":"TEXT","labelAt":[lon,lat],"t0":0,"style":"solid|tint|glow"}
  {"type":"pin","lon":..,"lat":..,"label":"Juneau","color":"yellow","t0":..}
  {"type":"dot","lon":..,"lat":..,"label":"..","t0":..}          (pinging dot)
  {"type":"ship","points":[[lon,lat],...],"phase":0,"speed":0.04,"size":1,"t0":..}   (cargo ship with wake sailing a route)
  {"type":"path","points":[[lon,lat],...],"color":"yellow","dur":1.5,"dashed":true,"t0":..}
  {"type":"line","lat":42,"color":"white","label":"42°N","t0":..} (latitude line) ; {"type":"line","lon":-120,...} (meridian)
  {"type":"number","text":"$7.2M","y":1250,"size":130,"color":"yellow","t0":..}
  {"type":"title","text":"...","y":330,"t0":..}
  {"type":"caption","text":"the *keyword* in yellow","t0":..,"t1":..}
  {"type":"card","lines":["A","B"],"t0":..}  (full-screen dark card with big text, for comparisons)
"""
import json, math, sys, os, subprocess, random
import numpy as np, cairocffi as cairo
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, "fonts", "Anton-Regular.ttf")
_G = {}
def geo(set_):
    if set_ not in _G:
        _G[set_] = json.load(open(os.path.join(HERE, "data", {"countries": "countries.json", "states": "us_states.json", "provinces": "provinces.json"}[set_])))
    return _G[set_]
COL = {"orange": (1.0, .54, .12), "red": (.91, .28, .24), "blue": (.2, .52, .95), "green": (.36, .77, .35), "yellow": (1, .82, .25),
       "purple": (.62, .4, .9), "pink": (.95, .45, .7), "teal": (.2, .75, .75), "white": (1, 1, 1)}
def col(c): return COL.get(c, c) if isinstance(c, str) else tuple(c)
def ease(x): x = max(0., min(1., x)); return x * x * (3 - 2 * x)
def lerp(a, b, k): return a + (b - a) * k

# ---------------- projection ----------------
class Cam:
    def __init__(self, lon, lat, span):
        self.lon, self.lat, self.span = lon, lat, span
        self.k = math.cos(math.radians(max(-70, min(70, lat))))
        self.s = W / (span * self.k)            # pixels per degree latitude-ish
    def xy(self, lon, lat):
        dl = ((lon - self.lon + 540) % 360) - 180
        return W / 2 + dl * self.k * self.s, H / 2 - (lat - self.lat) * self.s
def cam_at(sh, t):
    c = sh.get("cam", {}); a = c.get("from") or c.get("to") or {"lon": 0, "lat": 20, "span": 120}; b = c.get("to") or a
    dur = c.get("dur", sh["end"] - sh["start"]); k = ease(t / max(dur, .01))
    return Cam(lerp(a["lon"], b["lon"], k), lerp(a["lat"], b["lat"], k), math.exp(lerp(math.log(a["span"]), math.log(b["span"]), k)))

def ring_path(ctx, cam, ring):
    """Unwrap longitudes so rings crossing the camera's antimeridian don't streak across the screen."""
    pts = []; prev = None
    for lon, lat in ring:
        x, y = cam.xy(lon, lat)
        if prev is not None:
            while x - prev > W * 1.5 and (cam.k * cam.s * 360) > 0 and x - prev > cam.k * cam.s * 180: x -= cam.k * cam.s * 360
            while prev - x > cam.k * cam.s * 180: x += cam.k * cam.s * 360
        pts.append((x, y)); prev = x
    ctx.move_to(*pts[0])
    for p in pts[1:]: ctx.line_to(*p)
    ctx.close_path()

def bbox_visible(cam, polys, margin=200):
    for poly in polys:
        for lon, lat in poly[0][::max(1, len(poly[0]) // 12)]:
            x, y = cam.xy(lon, lat)
            if -margin - W < x < W * 2 + margin and -margin - H < y < H * 2 + margin: return True
    return False

def draw_shape(ctx, cam, polys):
    for poly in polys:
        for ring in poly: ring_path(ctx, cam, ring)

# ---------------- map layer ----------------
OCEAN_T, OCEAN_B = (0.10, 0.30, 0.50), (0.06, 0.20, 0.36)
LAND, LAND_EDGE = (0.86, 0.80, 0.64), (0.55, 0.49, 0.37)
THEME, BRAND = os.environ.get("GEO_THEME", ""), os.environ.get("GEO_BRAND", "@Mo3adox")
if THEME == "night":   # dark earth look (page Coiffeur): deep ocean, green/brown land by latitude, thin US state lines
    OCEAN_T, OCEAN_B = (0.05, 0.19, 0.31), (0.03, 0.12, 0.22)
    LAND, LAND_EDGE = (0.25, 0.34, 0.20), (0.62, 0.72, 0.74)
NIGHT = [(75, (.62, .68, .70)), (62, (.30, .37, .27)), (48, (.24, .33, .18)), (38, (.33, .37, .21)), (28, (.46, .40, .25)), (18, (.40, .39, .24)), (4, (.16, .31, .14)), (-15, (.20, .32, .16)), (-28, (.42, .37, .24)), (-45, (.29, .34, .24))]
def draw_base(ctx, cam):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *OCEAN_T); g.add_color_stop_rgb(1, *OCEAN_B); ctx.set_source(g); ctx.paint()
    ctx.set_source_rgba(1, 1, 1, .05); ctx.set_line_width(2)
    step = 10 if cam.span < 90 else 30
    for la in range(-80, 90, step):
        x0, y = cam.xy(cam.lon, la); ctx.move_to(0, y); ctx.line_to(W, y)
    for lo in range(-180, 180, step):
        x, _ = cam.xy(lo, 0); ctx.move_to(x, 0); ctx.line_to(x, H)
    ctx.stroke()
    C = geo("countries")
    ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    for name, polys in C.items():
        if not bbox_visible(cam, polys): continue
        draw_shape(ctx, cam, polys)
    if THEME == "night":
        y1, y0 = cam.xy(cam.lon, 75)[1], cam.xy(cam.lon, -45)[1]; g = cairo.LinearGradient(0, y1, 0, y0)
        for la, c in NIGHT: g.add_color_stop_rgb((75 - la) / 120, *c)
        ctx.set_source(g)
    else: ctx.set_source_rgb(*LAND)
    ctx.fill_preserve(); ctx.set_source_rgba(*LAND_EDGE, .9); ctx.set_line_width(2.2); ctx.stroke()
    if THEME == "night" and cam.span < 90:
        for name, polys in geo("states").items():
            if bbox_visible(cam, polys): draw_shape(ctx, cam, polys)
        ctx.set_source_rgba(1, 1, 1, .22); ctx.set_line_width(1.6); ctx.stroke()

def find(set_, name):
    G = geo(set_)
    if name in G: return G[name]
    for k in G:
        if k.lower() == name.lower(): return G[k]
    raise KeyError(f"{name} not in {set_}")

GROUPS = {
 "@africa": ["Algeria","Libya","Egypt","Sudan","Chad","Niger","Mali","Mauritania","Morocco","W. Sahara","Tunisia","Nigeria","Ethiopia","Somalia","Somaliland","Kenya","Tanzania","Dem. Rep. Congo","Congo","Central African Rep.","Cameroon","Gabon","Angola","Zambia","Zimbabwe","Mozambique","Namibia","Botswana","South Africa","Madagascar","S. Sudan","Uganda","Ghana","Côte d'Ivoire","Burkina Faso","Guinea","Senegal","Liberia","Sierra Leone","Benin","Togo","Eritrea","Djibouti","Malawi","Rwanda","Burundi","Lesotho","eSwatini","Guinea-Bissau","Gambia","Eq. Guinea"],
 "@south_america": ["Brazil","Argentina","Chile","Peru","Colombia","Venezuela","Bolivia","Ecuador","Paraguay","Uruguay","Guyana","Suriname"],
 "@eu_core": ["France","Germany","Spain","Portugal","Italy","Poland","United Kingdom","Ireland","Netherlands","Belgium","Switzerland","Austria","Czechia","Denmark","Sweden","Norway","Finland","Greece","Romania","Hungary"],
}
def names_of(e):
    out = []
    for n in e.get("names", []): out += GROUPS.get(n, [n])
    if "Morocco" in out and "W. Sahara" not in out: out.append("W. Sahara")
    return out
def shapes_of(e, t=None):
    """Polygons for a region element; with "moveTo" the shape slides to a new centre at TRUE size (equal-area-ish shift)."""
    if "poly" in e: return [[e["poly"]]]          # custom outline [[lon,lat],...] (e.g. unclaimed land)
    G = geo(e.get("set", "countries")); polys = []
    for n in names_of(e):
        try: polys += find(e.get("set", "countries"), n)
        except KeyError: pass
    mv = e.get("moveTo")
    if not mv or t is None: return polys
    k = ease((t - e.get("moveAt", e.get("t0", 0))) / e.get("moveDur", 1.2))
    if k <= 0: return polys
    clon, clat = centroid(e.get("set", "countries"), names_of(e))
    tlon, tlat = lerp(clon, mv[0], k), lerp(clat, mv[1], k)
    out = []
    for poly in polys:
        np_ = []
        for ring in poly:
            r2 = []
            for lon, lat in ring:
                nl = tlat + (lat - clat); dl = ((lon - clon + 540) % 360) - 180
                r2.append([tlon + dl * math.cos(math.radians(lat)) / max(.05, math.cos(math.radians(nl))), nl])
            np_.append(r2)
        out.append(np_)
    return out

def draw_region(ctx, cam, e, a, t=None):
    c = col(e.get("color", "orange")); style = e.get("style", "solid")
    ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    if "Morocco" in names_of(e) and len(names_of(e)) <= 3 and "poly" not in e:
        # Morocco + W. Sahara as ONE shape: cover base-map edges, outline only the outer border (no line between them)
        shp = shapes_of(e, t)
        ctx.push_group()
        draw_shape(ctx, cam, shp); ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_width(8); ctx.stroke_preserve()
        ctx.set_operator(cairo.OPERATOR_CLEAR); ctx.fill(); ctx.set_operator(cairo.OPERATOR_OVER)
        outline = ctx.pop_group()
        draw_shape(ctx, cam, shp); ctx.set_source_rgba(*LAND, a); ctx.fill_preserve()
        ctx.set_source_rgba(*c, {"tint": .42, "glow": .85}.get(style, .92) * a); ctx.fill()
        ctx.set_source(outline); ctx.paint_with_alpha(a)
        return
    draw_shape(ctx, cam, shapes_of(e, t))
    if style == "glow":
        ctx.set_source_rgba(*c, .35 * a); ctx.set_line_width(26); ctx.stroke_preserve(); ctx.set_line_width(14); ctx.stroke_preserve()
        ctx.set_source_rgba(*c, .85 * a); ctx.fill_preserve()
    elif style == "tint": ctx.set_source_rgba(*c, .42 * a); ctx.fill_preserve()
    else: ctx.set_source_rgba(*c, .92 * a); ctx.fill_preserve()
    ctx.set_source_rgba(1, 1, 1, a); ctx.set_line_width(4); ctx.stroke()

def centroid(set_, names):
    xs = ys = n = 0
    for nm in names:
        try: P_ = find(set_, nm)
        except KeyError: continue
        for poly in P_:
            r = poly[0]; area = len(r)
            for lon, lat in r[::max(1, len(r) // 50)]: xs += lon; ys += lat; n += 1
    return xs / n, ys / n

# ---------------- text layer (PIL) ----------------
_F = {}
def F(size):
    if size not in _F: _F[size] = ImageFont.truetype(FONT, size)
    return _F[size]
def text_c(d, x, y, s, size, fill=(255, 255, 255), stroke=6, anchor="mm"):
    d.text((x, y), s, font=F(size), fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=(10, 14, 24))
def pill(d, x, y, s, size=40, bg=(18, 22, 34), fg=(255, 255, 255), a=1.0):
    f = F(size); w = d.textlength(s, font=f); h = size + 18
    d.rounded_rectangle([x - w / 2 - 22, y - h / 2, x + w / 2 + 22, y + h / 2], radius=h // 2, fill=bg + (int(230 * a),))
    d.text((x, y + 2), s, font=f, fill=fg + (int(255 * a),), anchor="mm")
def caption(d, s, a=1.0, y=1540, size=70):
    parts = s.split("*"); f = F(size); total = sum(d.textlength(p, font=f) for p in parts)
    x = W / 2 - total / 2
    for i, p in enumerate(parts):
        c = (255, 214, 60) if i % 2 else (255, 255, 255)
        d.text((x, y), p, font=f, fill=c + (int(255 * a),), anchor="lm", stroke_width=7, stroke_fill=(10, 14, 24, int(255 * a)))
        x += d.textlength(p, font=f)

def wrap(d, s, size, maxw):
    f = F(size); words = s.split(); lines = [""]
    for w_ in words:
        t = (lines[-1] + " " + w_).strip()
        if d.textlength(t, font=f) > maxw and lines[-1]: lines.append(w_)
        else: lines[-1] = t
    return lines

# ---------------- frame ----------------
def frame(scene, T):
    sh = None
    for s in scene["shots"]:
        if s["start"] <= T < s["end"]: sh = s
    if sh is None: sh = scene["shots"][-1]
    t = T - sh["start"]; cam = cam_at(sh, t)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    card = [e for e in sh["elements"] if e["type"] == "card"]
    if card or sh.get("bg") == "dark":
        ctx.set_source_rgb(.07, .09, .15); ctx.paint()
    else:
        draw_base(ctx, cam)
        for e in sh["elements"]:
            if e["type"] == "region" and t >= e.get("t0", 0):
                draw_region(ctx, cam, e, ease((t - e.get("t0", 0)) / .35), t)
        for e in sh["elements"]:
            a = ease((t - e.get("t0", 0)) / .3)
            if t < e.get("t0", 0): continue
            if e["type"] == "path":
                pts = [cam.xy(*p) for p in e["points"]]; k = ease((t - e.get("t0", 0)) / e.get("dur", 1.5))
                segs = len(pts) - 1; upto = k * segs
                ctx.move_to(*pts[0])
                for i in range(1, len(pts)):
                    if i <= upto: ctx.line_to(*pts[i])
                    else:
                        f = upto - (i - 1)
                        if f > 0: ctx.line_to(lerp(pts[i - 1][0], pts[i][0], f), lerp(pts[i - 1][1], pts[i][1], f))
                        break
                ctx.set_source_rgba(*col(e.get("color", "yellow")), 1); ctx.set_line_width(e.get("width", 9))
                if e.get("dashed"): ctx.set_dash([22, 14])
                ctx.stroke(); ctx.set_dash([])
            elif e["type"] == "ship":
                # cargo ship sailing along "points": position = phase + speed*(t-t0) (fraction of route, wraps)
                pts = [cam.xy(*p) for p in e["points"]]
                L = [math.hypot(pts[i+1][0]-pts[i][0], pts[i+1][1]-pts[i][1]) for i in range(len(pts)-1)]; tot = sum(L) or 1
                f = (e.get("phase", 0) + e.get("speed", .04) * (t - e.get("t0", 0))) % 1.0; d_ = f * tot
                for i, l in enumerate(L):
                    if d_ <= l or i == len(L) - 1: break
                    d_ -= l
                k = min(1, d_ / (l or 1)); x = lerp(pts[i][0], pts[i+1][0], k); y = lerp(pts[i][1], pts[i+1][1], k)
                ang = math.atan2(pts[i+1][1]-pts[i][1], pts[i+1][0]-pts[i][0]); sz = e.get("size", 1.0)
                ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(sz, sz)
                g = cairo.LinearGradient(-30, 0, -190, 0); g.add_color_stop_rgba(0, 1, 1, 1, .35 * a); g.add_color_stop_rgba(1, 1, 1, 1, 0)
                ctx.move_to(-30, -10); ctx.line_to(-190, -48); ctx.line_to(-190, 48); ctx.line_to(-30, 10); ctx.close_path(); ctx.set_source(g); ctx.fill()
                ctx.set_source_rgba(1, 1, 1, .55 * a); ctx.set_line_width(2.5)
                ctx.move_to(40, -11); ctx.line_to(-150, -56); ctx.move_to(40, 11); ctx.line_to(-150, 56); ctx.stroke()
                ctx.move_to(-40, -12); ctx.line_to(30, -12); ctx.line_to(48, 0); ctx.line_to(30, 12); ctx.line_to(-40, 12); ctx.close_path()
                ctx.set_source_rgba(.12, .14, .2, a); ctx.fill_preserve(); ctx.set_source_rgba(1, 1, 1, .9 * a); ctx.set_line_width(2.5); ctx.stroke()
                for j, cc in enumerate([(.85, .3, .25), (.25, .5, .85), (.95, .7, .2), (.3, .7, .4), (.85, .3, .25), (.25, .5, .85)]):
                    ctx.rectangle(-30 + j * 9.5, -8, 8, 16); ctx.set_source_rgba(*cc, a); ctx.fill()
                ctx.rectangle(-40, -9, 9, 18); ctx.set_source_rgba(1, 1, 1, a); ctx.fill()
                ctx.restore()
            elif e["type"] == "line":
                ctx.set_source_rgba(*col(e.get("color", "white")), .9 * a); ctx.set_line_width(5); ctx.set_dash([18, 12])
                if "lat" in e: _, y = cam.xy(cam.lon, e["lat"]); ctx.move_to(0, y); ctx.line_to(W, y)
                else: x, _ = cam.xy(e["lon"], cam.lat); ctx.move_to(x, 0); ctx.line_to(x, H)
                ctx.stroke(); ctx.set_dash([])
            elif e["type"] in ("pin", "dot"):
                x, y = cam.xy(e["lon"], e["lat"]); c = col(e.get("color", "yellow"))
                if e["type"] == "dot":
                    r = 18 + ((t * 40) % 40); ctx.arc(x, y, r, 0, 6.3); ctx.set_source_rgba(*c, max(0, .6 - r / 90)); ctx.set_line_width(5); ctx.stroke()
                    ctx.arc(x, y, 14 * a, 0, 6.3); ctx.set_source_rgb(*c); ctx.fill_preserve(); ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(4); ctx.stroke()
                else:
                    yy = y - 60 * a; ctx.move_to(x, y); ctx.line_to(x - 22, yy); ctx.arc(x, yy, 22, math.pi, 0); ctx.line_to(x, y); ctx.close_path()
                    ctx.set_source_rgb(*c); ctx.fill_preserve(); ctx.set_source_rgb(.04, .05, .1); ctx.set_line_width(4); ctx.stroke()
                    ctx.arc(x, yy, 8, 0, 6.3); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    buf = np.ndarray((H, W, 4), np.uint8, surf.get_data()); img = Image.fromarray(buf[:, :, [2, 1, 0, 3]].copy(), "RGBA")
    # vignette-free overlay text
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for e in sh["elements"]:
        t0 = e.get("t0", 0)
        if t < t0 or ("t1" in e and t > e["t1"]): continue
        a = ease((t - t0) / .25)
        if e["type"] == "region" and e.get("label"):
            if e.get("moveTo") and t >= e.get("moveAt", t0) + e.get("moveDur", 1.2): lon, lat = e["moveTo"]
            elif e.get("moveTo") and t >= e.get("moveAt", t0): continue
            else: lon, lat = e.get("labelAt") or centroid(e.get("set", "countries"), names_of(e))
            x, y = cam.xy(lon, lat)
            for k, line in enumerate(e["label"].split("\n")): pill(d, x, y + k * 62 + e.get("labelDy", 0), line, e.get("labelSize", 42), a=a)
        elif e["type"] in ("pin", "dot") and e.get("label"):
            x, y = cam.xy(e["lon"], e["lat"]); pill(d, x + e.get("labelDx", 0), y + e.get("labelDy", 50), e["label"], 38, a=a)
        elif e["type"] == "line" and e.get("label"):
            if "lat" in e: _, y = cam.xy(cam.lon, e["lat"]); pill(d, W - 170, y - 40, e["label"], 38, a=a)
            else: x, _ = cam.xy(e["lon"], cam.lat); pill(d, x, 520, e["label"], 38, a=a)
        elif e["type"] == "number":
            s = 0.6 + 0.4 * ease((t - t0) / .2) + 0.08 * math.sin(min(1, (t - t0) / .3) * math.pi)
            c = {"yellow": (255, 214, 60), "green": (110, 230, 110), "red": (255, 90, 80), "white": (255, 255, 255)}.get(e.get("color", "yellow"), (255, 214, 60))
            text_c(d, W / 2, e.get("y", 1250), e["text"], int(e.get("size", 130) * s), c + (int(255 * a),), 9)
        elif e["type"] == "title":
            for k, line in enumerate(wrap(d, e["text"], e.get("size", 92), W - 120)):
                text_c(d, W / 2, e.get("y", 330) + k * (e.get("size", 92) + 14), line, e.get("size", 92), (255, 255, 255, int(255 * a)), 9)
        elif e["type"] == "caption": caption(d, e["text"], a, e.get("y", 1540), e.get("size", 66))
        elif e["type"] == "card":
            for k, line in enumerate(e["lines"]):
                lt = t0 + k * e.get("stagger", .6)
                if t < lt: continue
                aa = ease((t - lt) / .25); c = (255, 214, 60) if line.startswith("*") else (255, 255, 255)
                text_c(d, W / 2, e.get("y", 700) + k * e.get("gap", 170), line.strip("*"), e.get("size", 110), c + (int(255 * aa),), 9)
    # brand
    d.text((W - 40, 80), BRAND, font=F(34), fill=(255, 255, 255, 120), anchor="rm")
    img.alpha_composite(ov)
    if sh.get("flash") and t < .18: img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(220 * (1 - t / .18)))))
    # no fade-in from black: Facebook uses the first frame as the thumbnail (owner, 2027-01-01)
    end = scene["shots"][-1]["end"]
    if end - T < .6: img = Image.blend(Image.new("RGBA", (W, H), (0, 0, 0, 255)), img, max(0, (end - T) / .6))
    return img.convert("RGB")

def music_bed(dur, out, sfx_times):
    sr = 44100; n = int(sr * dur); t = np.arange(n) / sr; a = np.zeros(n)
    chords = [(220, 277.2, 329.6), (196, 246.9, 293.7), (174.6, 220, 261.6), (196, 246.9, 293.7)]
    beat = 60 / 100
    for i in range(int(dur / (beat * 4)) + 1):
        s = int(i * beat * 4 * sr); e = min(n, s + int(beat * 4 * sr)); tt = t[s:e] - t[s]
        for f in chords[i % 4]: a[s:e] += 0.025 * np.sin(2 * np.pi * f * tt) * np.exp(-tt * 0.6)
        for b in range(4):
            bs = s + int(b * beat * sr); be = min(n, bs + int(.08 * sr))
            if bs < n: k = np.arange(be - bs) / sr; a[bs:be] += 0.05 * np.sin(2 * np.pi * 60 * k) * np.exp(-k * 40)
    for st in sfx_times:
        s = int(st * sr); k = np.arange(int(.12 * sr)) / sr; e = min(n, s + len(k))
        if s < n: a[s:e] += (0.18 * np.sin(2 * np.pi * (900 - 3000 * k) * k) * np.exp(-k * 30))[:e - s]
    fade = np.ones(n); fade[-sr:] = np.linspace(1, 0, sr); a *= fade
    import wave
    with wave.open(out, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(a, -1, 1) * 30000).astype(np.int16).tobytes())

def render(scene_path, out, stills=None):
    scene = json.load(open(scene_path)); base = os.path.dirname(os.path.abspath(scene_path))
    dur = scene["shots"][-1]["end"]
    if stills:
        ims = [frame(scene, x).resize((270, 480)) for x in stills]; cols = 6; rows = (len(ims) + cols - 1) // cols
        sheet = Image.new("RGB", (270 * cols, 480 * rows))
        for i, im in enumerate(ims): sheet.paste(im, ((i % cols) * 270, (i // cols) * 480))
        sheet.save(out); return
    tmp = out + ".video.mp4"
    ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    # poster: the first 3 frames (0.1 s) show the hook shot fully drawn (title + map), so the Facebook thumbnail is never black
    sh0 = scene["shots"][0]; pt = scene.get("poster", min(sh0["end"] - 0.2, 2.0)); poster = frame(scene, pt).tobytes()
    for n in range(int(dur * FPS)): ff.stdin.write(poster if n < 3 else frame(scene, n / FPS).tobytes())
    ff.stdin.close(); ff.wait()
    sfx = [s["start"] + e.get("t0", 0) for s in scene["shots"] for e in s["elements"] if e["type"] in ("region", "pin", "number", "card")]
    music_bed(dur, out + ".music.wav", sfx)
    vo = os.path.join(base, scene.get("vo", "vo.wav"))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", tmp, "-i", vo, "-i", out + ".music.wav", "-filter_complex",
                    "[1:a]volume=1.25,apad[v];[2:a]volume=0.55[m];[v][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", str(dur), out], check=True)
    os.remove(tmp); os.remove(out + ".music.wav")

if __name__ == "__main__":
    if sys.argv[1] == "stills": render(sys.argv[2], sys.argv[3], [float(x) for x in sys.argv[4:]])
    else: render(sys.argv[1], sys.argv[2])
