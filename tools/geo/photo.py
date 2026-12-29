"""Feed photos (1080x1350, 4:5) for the Facebook page, built on the map engine.
usage: python3 photo.py spec.json out.png

Spec kinds:
 {"kind":"fact", "cam":{"lon":..,"lat":..,"span":..}, "elements":[geomap region/pin/dot/path/line elements],
  "kicker":"DID YOU KNOW?", "headline":"Short big claim", "body":"One or two short lines of detail."}
 {"kind":"guess", "set":"countries", "name":"Chile", "kicker":"GUESS THE COUNTRY", "hint":"Hint: ...", "color":"orange"}
 optional "bbox": [lon0, lat0, lon1, lat1] keeps only polygons centred inside it (e.g. New Zealand without Chatham/antimeridian bits)
 {"kind":"onthisday", "date":"DECEMBER 24", "year":"1968", "headline":"...", "body":"...", "pin":{"lon":..,"lat":..,"label":".."},
  "cam":{"lon":..,"lat":..,"span":..}}
"""
import json, sys, math, os
import geomap as G
from PIL import Image, ImageDraw
import cairocffi as cairo, numpy as np

PW, PH = 1080, 1350
MAP_TOP, MAP_BOT = 300, 1060     # map window inside the card

def map_image(cam_spec, elements, w=PW, h=MAP_BOT - MAP_TOP):
    G.W, G.H = w, h
    els = [dict(e, t0=0) for e in elements]
    scene = {"shots": [{"start": 0, "end": 10, "cam": {"from": cam_spec, "to": cam_spec}, "elements": els}]}
    img = G.frame(scene, 5.0)
    G.W, G.H = 1080, 1920
    return img

def text_block(d, y, s, size, fill, maxw=PW - 120, gap=10, stroke=0):
    for line in G.wrap(d, s, size, maxw):
        d.text((PW / 2, y), line, font=G.F(size), fill=fill, anchor="ma", stroke_width=stroke, stroke_fill=(10, 14, 24))
        y += size + gap
    return y

def card(kicker, kicker_col=(255, 214, 60)):
    img = Image.new("RGB", (PW, PH), (14, 20, 34)); d = ImageDraw.Draw(img)
    d.rectangle([0, 0, PW, 12], fill=kicker_col)
    d.rounded_rectangle([PW / 2 - 260, 46, PW / 2 + 260, 116], radius=35, fill=kicker_col)
    d.text((PW / 2, 82), kicker, font=G.F(46), fill=(14, 20, 34), anchor="mm")
    d.text((PW - 36, PH - 40), "@Mo3adox", font=G.F(34), fill=(255, 255, 255, 140), anchor="rm")
    d.text((36, PH - 40), "FOLLOW FOR DAILY MAPS & HISTORY", font=G.F(30), fill=(150, 170, 200), anchor="lm")
    return img, d

def fact(spec):
    img, d = card(spec.get("kicker", "DID YOU KNOW?"))
    text_block(d, 140, spec["headline"].upper(), 64, (255, 255, 255))
    m = map_image(spec["cam"], spec["elements"]); img.paste(m, (0, MAP_TOP))
    d = ImageDraw.Draw(img); d.rectangle([0, MAP_TOP, PW, MAP_TOP + 3], fill=(255, 214, 60)); d.rectangle([0, MAP_BOT - 3, PW, MAP_BOT], fill=(255, 214, 60))
    text_block(d, MAP_BOT + 40, spec.get("body", ""), 46, (220, 228, 240))
    return img

def guess(spec):
    img, d = card(spec.get("kicker", "GUESS THE COUNTRY"), (110, 220, 140))
    polys = G.find(spec.get("set", "countries"), spec["name"])
    if spec.get("bbox"):  # optional [lon0, lat0, lon1, lat1]: keep only polygons whose centre is inside (drops far-off islands)
        b = spec["bbox"]; mid = lambda r: (sum(q[0] for q in r) / len(r), sum(q[1] for q in r) / len(r))
        polys = [pl for pl in polys if b[0] <= mid(pl[0])[0] <= b[2] and b[1] <= mid(pl[0])[1] <= b[3]]
    lons = [p[0] for poly in polys for p in poly[0]]; lats = [p[1] for poly in polys for p in poly[0]]
    clat = (max(lats) + min(lats)) / 2; clon = (max(lons) + min(lons)) / 2
    k = math.cos(math.radians(clat)); wdeg = (max(lons) - min(lons)) * k; hdeg = max(lats) - min(lats)
    boxw, boxh = PW - 200, 800
    G.W, G.H = PW, boxh + 100
    span = max(wdeg / k * PW / boxw, hdeg * PW / (boxh * k) / 1.0)
    cam = G.Cam(clon, clat, span * 1.05)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, PW, boxh + 100); ctx = cairo.Context(surf)
    ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); G.draw_shape(ctx, cam, polys)
    c = G.col(spec.get("color", "orange")); ctx.set_source_rgb(*c); ctx.fill_preserve(); ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(5); ctx.stroke()
    G.W, G.H = 1080, 1920
    buf = np.ndarray((boxh + 100, PW, 4), np.uint8, surf.get_data()); sil = Image.fromarray(buf[:, :, [2, 1, 0, 3]].copy(), "RGBA")
    img.paste(sil, (0, 170), sil); d = ImageDraw.Draw(img)
    text_block(d, 1110, spec.get("hint", ""), 44, (220, 228, 240))
    text_block(d, 1200, "COMMENT YOUR ANSWER", 52, (110, 220, 140))
    return img

def onthisday(spec):
    img, d = card("ON THIS DAY", (255, 140, 80))
    d.text((PW / 2, 150), spec["date"].upper(), font=G.F(54), fill=(255, 255, 255), anchor="ma")
    d.text((PW / 2, 215), spec["year"], font=G.F(70), fill=(255, 140, 80), anchor="ma")
    pin = dict(spec["pin"], type="dot", color="orange")
    m = map_image(spec["cam"], [pin], h=520); img.paste(m, (0, 320))
    d = ImageDraw.Draw(img); y = text_block(d, 870, spec["headline"].upper(), 60, (255, 255, 255))
    text_block(d, y + 20, spec.get("body", ""), 42, (210, 220, 236))
    return img

if __name__ == "__main__":
    spec = json.load(open(sys.argv[1]))
    {"fact": fact, "guess": guess, "onthisday": onthisday}[spec["kind"]](spec).save(sys.argv[2])
