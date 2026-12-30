"""Pixel scenes for photo cards. Each fn(img) draws on a 384x216 RGBA canvas with the kit (tools/kit.py).
Keep important things inside x 12..372 (edges are cropped). Add a new function per post."""
from kit import *

def pyramid(d, x, y, steps=6, col=(196, 160, 110)):
    for s in range(steps):
        w = 70 - s * 10; R(d, x - w, y - (s + 1) * 14, x + w, y - s * 14, col if s % 2 else dk(col, .9))
    R(d, x - 10, y - steps * 14 - 16, x + 10, y - steps * 14, (200, 60, 50))
    for s in range(steps): d.rectangle([x - 5, y - (s + 1) * 14 + 2, x + 5, y - s * 14 - 2], fill=(150, 120, 80))

def college(d, x, y, col=(214, 190, 140)):
    R(d, x - 70, y - 70, x + 70, y, col)
    for tx in (x - 64, x + 64):
        R(d, tx - 10, y - 110, tx + 10, y, col); d.polygon([(tx - 12, y - 110), (tx, y - 132), (tx + 12, y - 110)], fill=(90, 90, 110))
    R(d, x - 14, y - 120, x + 14, y - 70, col); d.polygon([(x - 16, y - 120), (x, y - 146), (x + 16, y - 120)], fill=(90, 90, 110))
    for wx in range(x - 50, x + 51, 20):
        d.rectangle([wx - 5, y - 56, wx + 5, y - 30], fill=(70, 80, 120)); d.pieslice([wx - 5, y - 61, wx + 5, y - 51], 180, 360, fill=(70, 80, 120))
    d.rectangle([x - 9, y - 26, x + 9, y], fill=(90, 60, 40)); d.pieslice([x - 9, y - 35, x + 9, y - 17], 180, 360, fill=(90, 60, 40))

def oxford_aztec(img):
    d = outdoor(img, 0, 0, "day", (88, 176, 64)); college(d, 105, 180); pyramid(d, 285, 180)
    put(img, P(dict(coat=(30, 30, 40), pants=(30, 30, 40), hat="bowler", hatc=(20, 20, 26), item="paper")), "idle", 0, 190, 196, s=1)
    d = ImageDraw.Draw(img); tag(d, 105, 20, "OXFORD - TEACHING BY 1096", "done", 1); tag(d, 285, 20, "TENOCHTITLAN - 1325", "plain", 1)

def banana_bunch(d, x, y):
    R(d, x - 4, y - 92, x + 4, y - 60, (110, 90, 50))  # stem
    for i, a in enumerate((-2, -1, 0, 1, 2)):
        bx = x + a * 15
        for k in range(9):  # curved banana made of stacked blocks
            cx = bx + int(a * k * 1.4) + (k * k) // 10 * (1 if a >= 0 else -1)
            cy = y - 62 + k * 7
            R(d, cx - 7, cy, cx + 7, cy + 8, (250, 212, 60) if (k + i) % 3 else (236, 196, 50), o=(k == 0))
        tx = bx + int(a * 8 * 1.4) + (64 // 10) * (1 if a >= 0 else -1)
        d.rectangle([tx - 3, y + 2, tx + 3, y + 6], fill=(70, 50, 30))
    d.line([x - 40, y - 56, x + 40, y - 56], fill=K, width=2)

def big_strawberry(d, x, y):
    d.polygon([(x - 44, y - 70), (x + 44, y - 70), (x + 34, y - 30), (x, y + 8), (x - 34, y - 30)], fill=K)
    d.polygon([(x - 41, y - 68), (x + 41, y - 68), (x + 31, y - 31), (x, y + 3), (x - 31, y - 31)], fill=(220, 40, 50))
    d.polygon([(x - 41, y - 68), (x - 10, y - 68), (x - 20, y - 40)], fill=(240, 80, 80))
    for r in range(5):
        for c in range(-4, 5):
            sx, sy = x + c * 9 + (r % 2) * 4, y - 60 + r * 11
            if abs(sx - x) < 38 - r * 6: d.rectangle([sx - 1, sy - 2, sx + 1, sy + 2], fill=(255, 220, 90))
    for lx in (-30, -15, 0, 15, 30):
        d.polygon([(x + lx - 9, y - 70), (x + lx, y - 84), (x + lx + 9, y - 70)], fill=(60, 150, 60))
    R(d, x - 3, y - 96, x + 3, y - 80, (60, 120, 50))

def banana_strawberry(img):
    d = outdoor(img, 0, 0, "day", (88, 176, 64))
    R(d, 30, 160, 354, 172, (150, 100, 60))  # table top
    for lx in (44, 340): R(d, lx - 5, 172, lx + 5, 206, (120, 80, 46))
    banana_bunch(d, 95, 150); big_strawberry(d, 290, 156)
    put(img, P(dict(coat=(240, 240, 240), pants=(50, 60, 90), hair=(90, 70, 50), item="paper")), "idle", 0, 192, 160, s=1)
    d = ImageDraw.Draw(img); tag(d, 95, 22, "BANANA - BERRY?", "plain", 1); tag(d, 290, 22, "STRAWBERRY - BERRY?", "plain", 1)
    tag(d, 192, 92, "BOTANY TEST", "lock", 1)

def sand_pyramid(d, x, y, w, col=(222, 186, 120)):
    d.polygon([(x - w - 2, y + 1), (x, y - w - 3), (x + w + 2, y + 1)], fill=K)
    d.polygon([(x - w, y), (x, y - w), (x + w, y)], fill=col)
    d.polygon([(x, y - w), (x + w, y), (x, y)], fill=dk(col, .8))

def pyramid_quiz(img):
    d = outdoor(img, 0, 0, "day", (232, 206, 140), hills=False)
    d.ellipse([318, 72, 350, 104], fill=(255, 230, 120))
    for x, w in ((40, 26), (92, 40), (150, 22), (196, 50), (252, 30), (300, 44), (350, 24)):
        sand_pyramid(d, x, 178, w)
    put(img, P(dict(coat=(200, 170, 120), pants=(120, 90, 60), hat="bowler", hatc=(150, 120, 80))), "idle", 0, 132, 190, s=1)
    d = ImageDraw.Draw(img); tag(d, 192, 86, "PYRAMID COUNT - ???", "lock", 1)

def castle(d, x, y, col=(150, 150, 160)):
    R(d, x - 50, y - 50, x + 50, y, col)
    for tx in (x - 50, x + 50):
        R(d, tx - 12, y - 78, tx + 12, y, dk(col, .9))
        for b in range(-12, 12, 8): R(d, tx + b, y - 86, tx + b + 4, y - 78, dk(col, .9))
    for b in range(-38, 40, 10): R(d, x + b, y - 58, x + b + 5, y - 50, col)
    d.rectangle([x - 10, y - 24, x + 10, y], fill=(70, 50, 36)); d.pieslice([x - 10, y - 34, x + 10, y - 14], 180, 360, fill=(70, 50, 36))
    for wx in (x - 30, x + 30, x - 50, x + 50): d.rectangle([wx - 3, y - 40, wx + 3, y - 30], fill=(40, 40, 60))
    d.line([x + 50, y - 86, x + 50, y - 106], fill=K, width=2)
    d.rectangle([x + 51, y - 106, x + 71, y - 94], fill=(0, 94, 184))
    d.line([x + 51, y - 106, x + 71, y - 94], fill=(255, 255, 255), width=2); d.line([x + 51, y - 94, x + 71, y - 106], fill=(255, 255, 255), width=2)

def thistle(d, x, y):
    d.line([x, y, x, y - 14], fill=(60, 120, 60), width=2)
    d.polygon([(x - 4, y - 14), (x + 4, y - 14), (x, y - 8)], fill=(60, 130, 60))
    d.ellipse([x - 4, y - 22, x + 4, y - 14], fill=(150, 80, 170))

def scotland_animal(img):
    d = outdoor(img, 0, 0, "day", (96, 150, 70), hills=False)
    for mx, mw, mc in ((60, 90, (110, 120, 130)), (170, 110, (95, 105, 120)), (300, 100, (110, 120, 130))):
        d.polygon([(mx - mw, 177), (mx, 177 - mw * .8), (mx + mw, 177)], fill=mc)
        d.polygon([(mx - mw * .22, 177 - mw * .62), (mx, 177 - mw * .8), (mx + mw * .22, 177 - mw * .62)], fill=(240, 240, 245))
    d.rectangle([0, 176, 384, 216], fill=(96, 150, 70))
    castle(d, 285, 180)
    for tx in (30, 52, 170, 360): thistle(d, tx, 192)
    for sx in (90, 118): sheep(d, sx, 194)
    put(img, P(dict(coat=(40, 90, 60), pants=(170, 40, 50), hair=(160, 80, 40), beard=(160, 80, 40))), "idle", 0, 200, 192, s=1)
    d = ImageDraw.Draw(img); tag(d, 192, 82, "NATIONAL ANIMAL - ???", "lock", 1)

def crt_tv(d, x, y):
    R(d, x - 46, y - 66, x + 46, y, (70, 66, 74))
    R(d, x - 38, y - 60, x + 30, y - 8, (30, 40, 60))
    for bx, by, c in ((-30, -20, (90, 200, 90)), (-22, -20, (90, 200, 90)), (-14, -20, (90, 200, 90)), (-6, -28, (240, 180, 60)),
                      (2, -20, (90, 200, 90)), (10, -20, (90, 200, 90)), (18, -20, (90, 200, 90)), (-18, -40, (240, 90, 80)), (6, -46, (255, 230, 120))):
        d.rectangle([x + bx, y + by - 8, x + bx + 7, y + by - 1], fill=c)
    for ky in (-52, -40, -28): d.ellipse([x + 34, y + ky, x + 42, y + ky + 8], fill=(180, 180, 190))
    R(d, x - 30, y, x - 24, y + 8, (50, 46, 54)); R(d, x + 24, y, x + 30, y + 8, (50, 46, 54))

def calendar(d, x, y):
    R(d, x - 26, y - 36, x + 26, y + 30, (245, 245, 240)); d.rectangle([x - 25, y - 35, x + 25, y - 22], fill=(200, 50, 60))
    for r in range(4):
        for c in range(5): d.rectangle([x - 21 + c * 9, y - 16 + r * 11, x - 15 + c * 9, y - 10 + r * 11], fill=(190, 190, 200))

def nintendo_year(img):
    d = room(img, wall=(70, 90, 130), floor=(120, 80, 50))
    window(d, 40, 76, 60, 50); calendar(d, 330, 112)
    desk(d, 200, 168, 150); crt_tv(d, 200, 148)
    R(d, 254, 140, 276, 148, (60, 60, 70)); d.rectangle([258, 142, 262, 146], fill=(220, 60, 60)); d.rectangle([268, 142, 272, 146], fill=(220, 60, 60))
    put(img, P(dict(coat=(200, 60, 60), pants=(40, 60, 120), hair=(40, 30, 24))), "idle", 0, 92, 190, s=1)
    d = ImageDraw.Draw(img); tag(d, 192, 70, "FOUNDED - ????", "lock", 1)

def wombat(d, x, y, s=1, col=(128, 104, 84)):
    """Chunky side-view wombat facing right, feet at y."""
    dkc = dk(col, .8)
    for a in (-14, -6, 8, 15): R(d, x + a * s - 3 * s, y - 7 * s, x + a * s + 3 * s, y, dkc)
    d.ellipse([x - 22 * s, y - 26 * s, x + 18 * s, y - 4 * s], fill=K); d.ellipse([x - 21 * s, y - 25 * s, x + 17 * s, y - 5 * s], fill=col)
    d.ellipse([x + 8 * s, y - 24 * s, x + 30 * s, y - 6 * s], fill=K); d.ellipse([x + 9 * s, y - 23 * s, x + 29 * s, y - 7 * s], fill=col)
    d.ellipse([x + 22 * s, y - 18 * s, x + 32 * s, y - 9 * s], fill=(60, 50, 46))
    d.polygon([(x + 10 * s, y - 22 * s), (x + 12 * s, y - 30 * s), (x + 16 * s, y - 23 * s)], fill=dkc)
    d.rectangle([x + 19 * s, y - 19 * s, x + 21 * s, y - 17 * s], fill=K)

def wombat_poop(img):
    d = outdoor(img, 0, 0, "day", (200, 120, 70), hills=False)
    d.ellipse([320, 70, 352, 102], fill=(255, 230, 120))
    for mx, mw in ((70, 70), (300, 90)): d.ellipse([mx - mw, 150, mx + mw, 206], fill=(176, 100, 60))
    d.rectangle([0, 176, 384, 216], fill=(200, 120, 70)); d.rectangle([0, 176, 384, 178], fill=(220, 150, 96))
    for tx in (40, 345): tree(d, tx, 180)
    d.ellipse([250, 160, 300, 186], fill=(120, 70, 40)); d.ellipse([262, 168, 288, 184], fill=(40, 26, 20))
    for bx in (120, 230, 310): d.ellipse([bx - 6, 172, bx + 6, 180], fill=(110, 140, 70))
    wombat(d, 190, 188, 1)
    put(img, P(dict(coat=(190, 170, 120), pants=(110, 90, 60), hat="bowler", hatc=(140, 110, 70))), "idle", 0, 100, 190, s=1)
    d = ImageDraw.Draw(img); tag(d, 192, 82, "WOMBAT POOP SHAPE - ???", "lock", 1)

def octopus(d, x, y, col=(220, 100, 120)):
    """Pixel octopus, mantle top at y, centre x."""
    dkc = dk(col, .8)
    for i in range(8):
        a = -70 + i * 20; ox = x + a // 2
        for s in range(6):
            sx = ox + int(math.sin((s + i) * .9) * 4) + (a * s) // 18; sy = y + 40 + s * 6
            d.ellipse([sx - 5 + s // 2, sy - 4, sx + 5 - s // 2, sy + 4], fill=K)
            d.ellipse([sx - 4 + s // 2, sy - 3, sx + 4 - s // 2, sy + 3], fill=col if s % 2 else dkc)
    d.ellipse([x - 31, y - 1, x + 31, y + 51], fill=K); d.ellipse([x - 30, y, x + 30, y + 50], fill=col)
    d.ellipse([x - 14, y + 8, x - 2, y + 18], fill=lt(col, 30))
    for ex in (-12, 12):
        d.ellipse([x + ex - 7, y + 26, x + ex + 7, y + 40], fill=(250, 250, 245)); d.rectangle([x + ex - 2, y + 30, x + ex + 3, y + 37], fill=K)

def octopus_hearts(img):
    d = ImageDraw.Draw(img)
    for yy in range(216): d.line([(0, yy), (384, yy)], fill=(20, 60 + yy // 4, 120 + yy // 4))
    d.rectangle([0, 178, 384, 216], fill=(196, 176, 120))
    for rx in (40, 330):
        d.ellipse([rx - 30, 160, rx + 30, 196], fill=(110, 100, 96))
        for k in range(4): R(d, rx - 20 + k * 12, 140 - k * 6, rx - 16 + k * 12, 180, (60, 150, 90))
    for bx, by, br in ((150, 90, 4), (158, 76, 3), (246, 100, 5), (254, 84, 3), (300, 70, 4)): d.ellipse([bx - br, by - br, bx + br, by + br], outline=(200, 230, 255))
    octopus(d, 192, 92)
    put(img, P(dict(coat=(40, 40, 50), pants=(40, 40, 50), hat="bowler", hatc=(255, 200, 40))), "idle", 0, 92, 190, s=1)
    d = ImageDraw.Draw(img); tag(d, 192, 72, "OCTOPUS HEARTS - ???", "lock", 1)

def planet(d, x, y, r, col, bands=None):
    d.ellipse([x - r - 1, y - r - 1, x + r + 1, y + r + 1], fill=K); d.ellipse([x - r, y - r, x + r, y + r], fill=col)
    if bands:
        for k, by in enumerate(range(y - r + 6, y + r - 4, 8)):
            hw = int((r * r - (by - y) ** 2) ** .5) - 1
            if hw > 2: d.rectangle([x - hw, by, x + hw, by + 3], fill=bands if k % 2 else dk(col, .85))
    d.ellipse([x - r // 2, y - r // 2 - 2, x - r // 4, y - r // 4 - 2], fill=lt(col, 40))

def venus_day(img):
    d = ImageDraw.Draw(img); d.rectangle([0, 0, 384, 216], fill=(14, 12, 34))
    rr = random.Random(7)
    for _ in range(90): d.point((rr.randrange(384), rr.randrange(216)), fill=(255, 255, 220))
    planet(d, 80, 132, 30, (236, 210, 140))
    planet(d, 192, 134, 22, (210, 90, 60))
    planet(d, 306, 128, 40, (210, 170, 120), bands=(180, 120, 80))
    for px in (80, 192, 306): d.text((px - 3, 180), "?", fill=(255, 214, 70))
    d = ImageDraw.Draw(img); tag(d, 192, 78, "DAY LONGER THAN A YEAR - ???", "lock", 1)

def island(d, x0, x1, y, col=(96, 160, 70)):
    d.ellipse([x0 - 1, y - 21, x1 + 1, y + 13], fill=K); d.ellipse([x0, y - 20, x1, y + 12], fill=col)
    d.ellipse([x0 + 8, y - 10, x1 - 8, y + 12], fill=(210, 190, 130))
    d.rectangle([x0 - 4, y, x1 + 4, y + 16], fill=(40, 110, 170))

def small_plane(d, x, y, col=(240, 240, 235)):
    R(d, x - 30, y - 6, x + 26, y + 6, col); d.polygon([(x + 26, y - 6), (x + 36, y), (x + 26, y + 6)], fill=col)
    R(d, x - 34, y - 18, x - 24, y - 2, (200, 50, 60)); R(d, x - 8, y - 2, x + 6, y + 2, (200, 50, 60))
    R(d, x - 14, y - 22, x + 4, y - 16, col); R(d, x - 14, y + 16, x + 4, y + 22, col)
    d.rectangle([x - 12, y - 16, x + 2, y + 16], fill=dk(col, .8))
    for wx in range(x - 20, x + 20, 8): d.rectangle([wx, y - 3, wx + 4, y], fill=(70, 90, 130))
    d.rectangle([x + 36, y - 10, x + 38, y + 10], fill=(120, 120, 130))

def short_flight(img):
    d = ImageDraw.Draw(img)
    for yy in range(216): d.line([(0, yy), (384, yy)], fill=(120 + yy // 4, 180 + yy // 6, 230))
    d.rectangle([0, 160, 384, 216], fill=(40, 110, 170))
    for wx in range(0, 384, 24): d.rectangle([wx, 168 + (wx // 24) % 3 * 8, wx + 10, 170 + (wx // 24) % 3 * 8], fill=(150, 200, 235))
    island(d, 14, 110, 166); island(d, 280, 370, 166, (110, 170, 80))
    for cx, cy in ((90, 96), (300, 90)):
        d.ellipse([cx - 22, cy - 8, cx + 22, cy + 8], fill=(250, 250, 250)); d.ellipse([cx - 10, cy - 14, cx + 14, cy + 4], fill=(250, 250, 250))
    for k in range(0, 60, 10): d.rectangle([126 + k, 128, 130 + k, 129], fill=(250, 250, 250))
    small_plane(d, 210, 124)
    d = ImageDraw.Draw(img); tag(d, 192, 74, "FLIGHT TIME - ???", "lock", 1)

def gear(d, x, y, r, col):
    for a in range(0, 360, 45):
        ax = x + int(math.cos(math.radians(a)) * r); ay = y + int(math.sin(math.radians(a)) * r)
        d.rectangle([ax - 4, ay - 4, ax + 4, ay + 4], fill=col)
    d.ellipse([x - r + 2, y - r + 2, x + r - 2, y + r - 2], fill=col); d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=(60, 44, 34))

def invented_first(img):
    d = ImageDraw.Draw(img); d.rectangle([0, 0, 384, 216], fill=(92, 66, 50))
    for px in range(0, 384, 32): d.rectangle([px, 0, px + 2, 216], fill=(80, 56, 42))
    R(d, 150, 92, 234, 144, (230, 220, 190)); d.rectangle([156, 98, 228, 138], fill=(70, 110, 150))
    for k in range(3): d.rectangle([162, 104 + k * 11, 222, 108 + k * 11], fill=(200, 210, 230))
    gear(d, 60, 100, 18, (190, 150, 70)); gear(d, 86, 124, 12, (170, 130, 60)); gear(d, 320, 104, 16, (190, 150, 70))
    R(d, 0, 170, 384, 216, (120, 80, 50)); d.rectangle([0, 170, 384, 174], fill=(150, 100, 64))
    for bx, h in ((110, 26), (124, 34), (138, 22)): R(d, bx, 170 - h, bx + 12, 170, (150, 60, 50) if h > 24 else (60, 90, 120))
    R(d, 262, 150, 290, 170, (150, 150, 160)); d.ellipse([268, 138, 284, 152], fill=(255, 220, 120))
    put(img, P(dict(coat=(40, 40, 50), pants=(40, 40, 50), hat="top", hatc=(20, 20, 26))), "idle", 0, 200, 192, s=1)
    d = ImageDraw.Draw(img); tag(d, 192, 76, "INVENTED FIRST - ???", "lock", 1)

def shark(d, x, y, col=(120, 140, 160)):
    """Side-view shark facing right, centre x,y."""
    d.ellipse([x - 45, y - 13, x + 45, y + 13], fill=K); d.ellipse([x - 44, y - 12, x + 44, y + 12], fill=col)
    d.ellipse([x - 30, y, x + 40, y + 12], fill=(225, 230, 235))
    d.polygon([(x - 4, y - 11), (x + 8, y - 30), (x + 14, y - 10)], fill=col)
    d.polygon([(x - 42, y), (x - 64, y - 20), (x - 58, y), (x - 64, y + 16)], fill=col)
    d.polygon([(x + 2, y + 8), (x - 8, y + 22), (x + 12, y + 10)], fill=dk(col, .85))
    d.rectangle([x + 26, y - 5, x + 29, y - 2], fill=K)
    for gx in (14, 18, 22): d.line([(x + gx, y - 3), (x + gx - 2, y + 5)], fill=dk(col, .7))

def sharks_trees(img):
    d = ImageDraw.Draw(img)
    for yy in range(216): d.line([(0, yy), (384, yy)], fill=(150 + yy // 5, 200, 235) if yy < 110 else (20, 70 + yy // 5, 130 + yy // 5))
    d.polygon([(230, 110), (260, 98), (384, 96), (384, 110)], fill=(110, 160, 80))
    tree(d, 330, 100)
    d.rectangle([0, 110, 384, 112], fill=(200, 230, 250))
    for bx, by, br in ((250, 150, 4), (258, 136, 3), (270, 124, 3)): d.ellipse([bx - br, by - br, bx + br, by + br], outline=(200, 230, 255))
    d.rectangle([0, 186, 384, 216], fill=(190, 170, 120))
    for k in range(5): R(d, 40 + k * 70, 170 - (k % 2) * 8, 44 + k * 70, 188, (60, 150, 90))
    shark(d, 170, 150)
    for px in (90, 300): d.text((px, 150), "?", fill=(255, 214, 70))
    d = ImageDraw.Draw(img); tag(d, 192, 76, "WHO CAME FIRST - ???", "lock", 1)

def camel(d, x, y, col=(196, 150, 96)):
    """Side-view one-hump camel facing right, feet at y."""
    dkc = dk(col, .8)
    for a in (-18, -10, 12, 20): R(d, x + a - 2, y - 26, x + a + 2, y, dkc)
    d.ellipse([x - 27, y - 45, x + 27, y - 21], fill=K); d.ellipse([x - 26, y - 44, x + 26, y - 22], fill=col)
    d.ellipse([x - 13, y - 58, x + 13, y - 34], fill=K); d.ellipse([x - 12, y - 57, x + 12, y - 35], fill=col)
    d.polygon([(x + 20, y - 38), (x + 34, y - 64), (x + 40, y - 62), (x + 28, y - 34)], fill=col)
    d.ellipse([x + 30, y - 70, x + 50, y - 58], fill=K); d.ellipse([x + 31, y - 69, x + 49, y - 59], fill=col)
    d.rectangle([x + 38, y - 67, x + 40, y - 65], fill=K)
    d.line([(x - 26, y - 34), (x - 32, y - 20)], fill=dkc, width=2)

def camels_wild(img):
    d = outdoor(img, 0, 0, "day", (220, 160, 90), hills=False)
    d.ellipse([310, 66, 346, 102], fill=(255, 230, 120))
    for mx, mw in ((60, 90), (250, 120)): d.ellipse([mx - mw, 146, mx + mw, 210], fill=(214, 150, 84))
    d.rectangle([0, 178, 384, 216], fill=(226, 170, 100)); d.rectangle([0, 178, 384, 180], fill=(236, 190, 120))
    for bx in (30, 356): d.ellipse([bx - 10, 170, bx + 10, 182], fill=(120, 140, 70))
    camel(d, 110, 190); camel(d, 230, 188, (180, 136, 86)); camel(d, 320, 192, (206, 160, 104))
    d = ImageDraw.Draw(img); tag(d, 192, 76, "MOST WILD CAMELS - ???", "lock", 1)

def rocket(d, x, y, col=(235, 235, 240)):
    """Small upright rocket, base at y."""
    d.polygon([(x - 9, y - 40), (x, y - 56), (x + 9, y - 40)], fill=(210, 60, 60))
    R(d, x - 8, y - 40, x + 8, y - 6, col)
    d.ellipse([x - 4, y - 32, x + 4, y - 24], fill=(70, 130, 200))
    d.polygon([(x - 8, y - 16), (x - 15, y), (x - 8, y - 6)], fill=(210, 60, 60))
    d.polygon([(x + 8, y - 16), (x + 15, y), (x + 8, y - 6)], fill=(210, 60, 60))
    d.polygon([(x - 5, y - 6), (x, y + 6), (x + 5, y - 6)], fill=(255, 190, 60))

def cleopatra_time(img):
    d = ImageDraw.Draw(img)
    for yy in range(216): d.line([(0, yy), (384, yy)], fill=(30 + yy // 6, 30 + yy // 6, 70 + yy // 4))
    for sx, sy in ((40, 74), (120, 70), (200, 80), (260, 68), (330, 90), (360, 72), (90, 96)): d.point((sx, sy), fill=(255, 255, 255))
    d.rectangle([0, 176, 384, 216], fill=(120, 100, 80))
    sand_pyramid(d, 60, 176, 40)
    d.ellipse([300, 74, 340, 114], fill=(220, 220, 210)); d.ellipse([310, 84, 318, 92], fill=(180, 180, 170))
    rocket(d, 320, 174)
    # timeline arrow
    d.rectangle([20, 186, 364, 189], fill=(255, 214, 70)); d.polygon([(364, 181), (374, 187), (364, 194)], fill=(255, 214, 70))
    for tx in (60, 192, 320): R(d, tx - 2, 182, tx + 2, 194, (255, 214, 70))
    put(img, P(dict(coat=(240, 230, 200), pants=(240, 230, 200), hat="bonnet", hatc=(230, 180, 40))), "idle", 0, 192, 182, s=1)
    d = ImageDraw.Draw(img); tag(d, 192, 76, "CLOSER IN TIME - ???", "lock", 1)

def bottle(d, x, y, col, h=26):
    R(d, x - 7, y - h, x + 7, y, col); R(d, x - 3, y - h - 8, x + 3, y - h, col); R(d, x - 4, y - h - 11, x + 4, y - h - 7, (120, 80, 50))
    R(d, x - 6, y - h + 8, x + 6, y - 6, (245, 240, 220)); d.text((x - 3, y - h + 9), "?", fill=K)

def tomato_pills(img):
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, 384, 216], fill=(110, 80, 60))
    for yy in range(0, 216, 12): d.line([(0, yy), (384, yy)], fill=(100, 72, 54))
    for sy in (112, 150):
        R(d, 16, sy, 368, sy + 5, (70, 46, 30))
        for i, bx in enumerate(range(36, 360, 30)): bottle(d, bx, sy, ((60, 120, 90), (70, 100, 170), (150, 70, 60), (170, 130, 60))[i % 4], 22 if i % 2 else 28)
    R(d, 0, 176, 384, 216, (150, 100, 60)); R(d, 0, 176, 384, 180, (180, 130, 80))
    put(img, P(dict(coat=(240, 240, 235), pants=(50, 50, 60), hat="bowler", hatc=(30, 30, 36))), "idle", 0, 192, 190, s=1)
    d = ImageDraw.Draw(img); tag(d, 192, 76, "1830s PHARMACY - ???", "lock", 1)

def mammoth(d, x, y, col=(120, 78, 50)):
    """Woolly mammoth facing left, feet at y."""
    d.ellipse([x - 40, y - 62, x + 38, y - 14], fill=col)
    d.ellipse([x - 56, y - 70, x - 20, y - 34], fill=col); d.ellipse([x - 40, y - 80, x - 10, y - 56], fill=col)
    for lx in (x - 30, x - 12, x + 10, x + 26): R(d, lx - 6, y - 22, lx + 6, y, dk(col, .85))
    R(d, x - 56, y - 44, x - 48, y - 16, col); R(d, x - 62, y - 22, x - 54, y - 14, col)
    d.arc([x - 74, y - 46, x - 40, y - 10], 90, 250, fill=(245, 240, 225), width=4)
    d.rectangle([x - 44, y - 60, x - 40, y - 56], fill=K)
    for hx in range(x - 34, x + 34, 8): d.line([(hx, y - 20), (hx + 2, y - 12)], fill=dk(col, .7))

def mammoth_alive(img):
    d = ImageDraw.Draw(img)
    for yy in range(216): d.line([(0, yy), (384, yy)], fill=(150 + yy // 4, 180 + yy // 6, 215))
    d.polygon([(0, 150), (60, 110), (110, 140), (170, 100), (240, 142), (300, 112), (384, 146), (384, 216), (0, 216)], fill=(210, 220, 235))
    R(d, 0, 168, 384, 216, (236, 240, 246))
    for sx, sy in ((30, 70), (90, 90), (150, 76), (220, 96), (280, 72), (340, 88), (60, 124), (250, 130)): R(d, sx, sy, sx + 2, sy + 2, (255, 255, 255))
    mammoth(d, 140, 184); mammoth(d, 270, 182, (104, 66, 44))
    d = ImageDraw.Draw(img); tag(d, 192, 76, "STILL ALIVE WHEN - ???", "lock", 1)

def candle_dark(img):
    d = ImageDraw.Draw(img)
    for yy in range(216): d.line([(0, yy), (384, yy)], fill=(30 + yy // 10, 24 + yy // 12, 40 + yy // 10))
    d.ellipse([132, 70, 252, 190], fill=(70, 56, 50)); d.ellipse([160, 98, 224, 162], fill=(110, 84, 60))
    R(d, 0, 170, 384, 216, (110, 72, 44)); R(d, 0, 170, 384, 174, (140, 96, 60))
    R(d, 180, 128, 204, 170, (240, 232, 210)); R(d, 191, 120, 193, 128, K)
    d.polygon([(192, 100), (184, 116), (192, 122), (200, 116)], fill=(255, 190, 60)); d.polygon([(192, 108), (188, 116), (192, 120), (196, 116)], fill=(255, 240, 160))
    R(d, 172, 168, 212, 172, (200, 190, 170))
    d = ImageDraw.Draw(img); tag(d, 192, 76, "WHICH CAME FIRST - ???", "lock", 1)

def polar_bear(d, x, y, col=(246, 246, 240)):
    """Polar bear facing right, feet at y (fur only, skin colour not shown)."""
    sh = dk(col, .88)
    d.ellipse([x - 52, y - 58, x + 34, y - 14], fill=col)
    d.ellipse([x + 18, y - 60, x + 52, y - 30], fill=col); d.ellipse([x + 40, y - 52, x + 66, y - 34], fill=col)
    d.ellipse([x + 20, y - 64, x + 30, y - 54], fill=col)
    for lx in (x - 40, x - 22, x + 4, x + 22):
        lc = sh if lx in (x - 22, x + 22) else col
        d.rounded_rectangle([lx - 8, y - 30, lx + 8, y], 5, fill=lc); d.ellipse([lx - 9, y - 6, lx + 10, y + 2], fill=lc)
    d.rectangle([x + 62, y - 47, x + 66, y - 43], fill=K); d.rectangle([x + 42, y - 52, x + 45, y - 49], fill=K)

def polar_skin(img):
    d = ImageDraw.Draw(img)
    for yy in range(216): d.line([(0, yy), (384, yy)], fill=(120 + yy // 4, 170 + yy // 6, 220))
    d.polygon([(0, 140), (50, 118), (90, 136), (150, 112), (210, 134), (270, 110), (330, 132), (384, 120), (384, 216), (0, 216)], fill=(225, 235, 245))
    R(d, 0, 176, 384, 216, (70, 120, 170)); R(d, 0, 176, 384, 180, (100, 150, 200))
    d.polygon([(70, 176), (300, 176), (284, 190), (88, 190)], fill=(236, 242, 250))
    for sx, sy in ((30, 80), (100, 96), (170, 74), (250, 100), (320, 84), (350, 140)): R(d, sx, sy, sx + 2, sy + 2, (255, 255, 255))
    polar_bear(d, 170, 178)
    d = ImageDraw.Draw(img); tag(d, 192, 76, "UNDER THE FUR - ???", "lock", 1)

def ringed(d, x, y, r, col, ring=(230, 210, 160)):
    d.ellipse([x - r * 2 - 2, y - r // 3 - 2, x + r * 2 + 2, y + r // 3 + 2], outline=K, width=4)
    d.ellipse([x - r * 2, y - r // 3, x + r * 2, y + r // 3], outline=ring, width=3)
    planet(d, x, y, r, col)
    d.arc([x - r * 2, y - r // 3, x + r * 2, y + r // 3], 0, 180, fill=ring, width=3)

def saturn_moons(img):
    d = ImageDraw.Draw(img); d.rectangle([0, 0, 384, 216], fill=(12, 12, 32))
    rr = random.Random(11)
    for _ in range(110): d.point((rr.randrange(384), rr.randrange(216)), fill=(255, 255, 220))
    planet(d, 70, 132, 32, (214, 176, 130), bands=(176, 120, 84))
    ringed(d, 192, 134, 22, (226, 200, 140))
    planet(d, 316, 132, 26, (80, 120, 220))
    for px, r in ((70, 32), (192, 44), (316, 26)):
        for k in range(4):
            mx = px - r - 8 + k * ((2 * r + 16) // 3); R(d, mx - 2, 98 - (k % 2) * 4, mx + 2, 102 - (k % 2) * 4, (200, 200, 200))
        d.text((px - 3, 180), "?", fill=(255, 214, 70))
    d = ImageDraw.Draw(img); tag(d, 192, 76, "MOST MOONS - ???", "lock", 1)

def crib(d, x, y, col=(200, 150, 100)):
    R(d, x - 34, y - 30, x + 34, y - 24, col); R(d, x - 34, y - 6, x + 34, y, col)
    for px in range(x - 34, x + 35, 10): R(d, px - 2, y - 30, px + 2, y, col)
    R(d, x - 38, y - 44, x - 32, y + 6, dk(col, .8)); R(d, x + 32, y - 44, x + 38, y + 6, dk(col, .8))
    d.ellipse([x - 14, y - 40, x + 4, y - 22], fill=(244, 200, 170)); R(d, x + 2, y - 34, x + 26, y - 22, (150, 200, 240))
    d.rectangle([x - 9, y - 33, x - 7, y - 31], fill=K); d.rectangle([x - 3, y - 33, x - 1, y - 31], fill=K)

def baby_bones(img):
    d = room(img, (90, 120, 150), (120, 84, 54))
    crib(d, 110, 176)
    put(img, P(dict(coat=(200, 70, 60), pants=(50, 60, 90), hair=(60, 40, 30))), "idle", 0, 290, 176, s=1)
    d = ImageDraw.Draw(img)
    for bx, by in ((150, 110), (162, 98), (236, 100), (250, 112)):
        R(d, bx - 6, by - 1, bx + 6, by + 1, (240, 240, 230)); d.ellipse([bx - 8, by - 3, bx - 3, by + 3], fill=(240, 240, 230)); d.ellipse([bx + 3, by - 3, bx + 8, by + 3], fill=(240, 240, 230))
    tag(d, 192, 76, "WHO HAS MORE BONES - ???", "lock", 1)
