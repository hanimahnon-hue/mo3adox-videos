"""Original pixel cast for 'The Great Emu War'. Signature fn(d, x, y, pose, frame), feet at (x, y), ~28 px tall."""
from PIL import ImageDraw
K = (26, 22, 30)
def R(d, x0, y0, x1, y1, c, o=True):
    if o: d.rectangle([x0 - 1, y0 - 1, x1 + 1, y1 + 1], fill=K)
    d.rectangle([x0, y0, x1, y1], fill=c)
def dk(c, k=.72): return tuple(int(v * k) for v in c)
SKIN = (236, 190, 150); SKIN_D = (200, 150, 116)

def emu(d, x, y, pose="idle", frame=0):
    body, dark, neck = (110, 92, 74), (78, 64, 52), (70, 110, 150)
    st = frame % 2
    if pose == "run":
        legs = [(-3, -6 + 3 * st), (2, 4 - 3 * st)]
    else:
        legs = [(-2, -3), (2, 3)]
    for a, b in legs: d.line([x + a, y - 10, x + b, y], fill=K, width=2); d.point((x + b + 1, y), fill=K)
    d.ellipse([x - 9, y - 20, x + 7, y - 8], fill=K); d.ellipse([x - 8, y - 19, x + 6, y - 9], fill=body)
    for i in range(4): d.point((x - 6 + i * 3, y - 15 + (i % 2)), fill=dark)
    nx = x + 4 + (2 if pose == "run" else 0); peck = 6 if pose == "eat" else 0
    d.line([x + 3, y - 15, nx + 2, y - 26 + peck], fill=K, width=3); d.line([x + 3, y - 15, nx + 2, y - 26 + peck], fill=neck, width=1)
    hx, hy = nx + 2, y - 28 + peck
    d.rectangle([hx - 2, hy - 2, hx + 2, hy + 2], fill=K); d.rectangle([hx - 1, hy - 1, hx + 1, hy + 1], fill=dark)
    d.point((hx, hy - 1), fill=(240, 150, 60)); d.line([hx + 2, hy, hx + 4, hy + 1], fill=(60, 50, 40))
    if pose == "smug": d.line([hx + 2, hy + 1, hx + 4, hy], fill=(60, 50, 40))

def soldier(d, x, y, pose="idle", frame=0, coat=(150, 130, 80), hat=(120, 100, 60), officer=False):
    st = frame % 2 if pose == "walk" else 0
    R(d, x - 4, y - 8, x - 1, y - 1 + (st and -1), dk(coat, .8)); R(d, x + 1, y - 8, x + 4, y - 1 - (st and -1), dk(coat, .8))
    d.rectangle([x - 4, y - 1, x - 1, y], fill=(60, 40, 30)); d.rectangle([x + 1, y - 1, x + 4, y], fill=(60, 40, 30))
    R(d, x - 5, y - 18, x + 5, y - 8, coat); d.line([x - 5, y - 11, x + 5, y - 11], fill=(90, 60, 40))
    if pose == "aim":
        R(d, x + 5, y - 16, x + 12, y - 14, coat)
    elif pose == "salute":
        R(d, x + 5, y - 18, x + 7, y - 16, coat); R(d, x + 5, y - 25, x + 7, y - 19, coat)
    else:
        R(d, x - 7, y - 17, x - 6, y - 10, coat); R(d, x + 6, y - 17, x + 7, y - 10, coat)
    R(d, x - 4, y - 26, x + 4, y - 19, SKIN); d.point((x + 2, y - 23), fill=K); d.point((x - 1, y - 23), fill=K)
    if officer:
        d.line([x - 2, y - 21, x + 3, y - 21], fill=(110, 80, 60))
        R(d, x - 5, y - 30, x + 5, y - 27, (110, 100, 70)); d.rectangle([x - 6, y - 27, x + 6, y - 26], fill=K); d.rectangle([x - 5, y - 30, x + 5, y - 29], fill=(180, 40, 40))
        d.point((x - 3, y - 16), fill=(230, 200, 80)); d.point((x + 3, y - 16), fill=(230, 200, 80))
    else:  # slouch hat, side pinned
        d.rectangle([x - 8, y - 28, x + 8, y - 26], fill=K); d.rectangle([x - 7, y - 27, x + 7, y - 27], fill=hat)
        R(d, x - 4, y - 31, x + 4, y - 28, hat); d.rectangle([x - 7, y - 30, x - 6, y - 27], fill=hat)
        d.line([x - 4, y - 28, x + 4, y - 28], fill=(60, 40, 30))
    if pose == "shock": d.rectangle([x, y - 21, x + 1, y - 20], fill=K)

def meredith(d, x, y, pose="idle", frame=0): soldier(d, x, y, pose, frame, coat=(140, 120, 76), officer=True)
def trooper(d, x, y, pose="idle", frame=0): soldier(d, x, y, pose, frame)

def farmer(d, x, y, pose="idle", frame=0):
    st = frame % 2 if pose == "walk" else 0
    R(d, x - 4, y - 8, x - 1, y - 1, (60, 80, 140)); R(d, x + 1, y - 8, x + 4, y - 1, (60, 80, 140))
    R(d, x - 5, y - 18, x + 5, y - 8, (200, 70, 60)); d.rectangle([x - 3, y - 18, x + 3, y - 8], fill=(60, 80, 140)); d.rectangle([x - 3, y - 18, x - 2, y - 12], fill=(200, 70, 60))
    if pose == "angry": R(d, x - 8, y - 26, x - 6, y - 17, (200, 70, 60)); R(d, x + 6, y - 26, x + 8, y - 17, (200, 70, 60))
    elif pose == "beg": R(d, x + 5, y - 17, x + 10, y - 15, (200, 70, 60))
    else: R(d, x - 7, y - 17, x - 6, y - 10, (200, 70, 60)); R(d, x + 6, y - 17, x + 7, y - 10, (200, 70, 60))
    R(d, x - 4, y - 26, x + 4, y - 19, SKIN); d.point((x + 2, y - 23), fill=K); d.point((x - 1, y - 23), fill=K)
    d.line([x - 2, y - 20, x + 2, y - 20], fill=(150, 100, 70))
    d.rectangle([x - 8, y - 28, x + 8, y - 26], fill=K); d.rectangle([x - 7, y - 27, x + 7, y - 27], fill=(230, 200, 110)); R(d, x - 4, y - 31, x + 4, y - 28, (230, 200, 110))

def lewis_gun(d, x, y, fire=False, jam=False):
    d.line([x - 6, y, x, y - 8], fill=K, width=2); d.line([x + 6, y, x, y - 8], fill=K, width=2)
    R(d, x - 10, y - 11, x + 12, y - 8, (70, 70, 74)); R(d, x - 4, y - 15, x + 4, y - 11, (50, 50, 54))
    d.rectangle([x + 13, y - 10, x + 18, y - 9], fill=K)
    if fire: d.polygon([(x + 19, y - 12), (x + 26, y - 10), (x + 19, y - 7)], fill=(255, 210, 80)); d.point((x + 23, y - 10), fill=(255, 255, 220))
    if jam:
        for i in range(3): d.point((x - 2 + i * 3, y - 18 - i), fill=(200, 200, 200))

def truck(d, x, y, frame=0, gun=True):
    bounce = frame % 2
    by = y - bounce
    R(d, x - 30, by - 16, x + 6, by - 8, (110, 120, 90)); R(d, x + 6, by - 24, x + 22, by - 8, (90, 100, 74))
    R(d, x + 9, by - 22, x + 19, by - 16, (150, 200, 230)); R(d, x + 22, by - 16, x + 30, by - 8, (90, 100, 74))
    for wx in (x - 20, x + 20):
        d.ellipse([wx - 6, y - 12, wx + 6, y], fill=K); d.ellipse([wx - 4, y - 10, wx + 4, y - 2], fill=(60, 60, 60)); d.point((wx, y - 6), fill=(160, 160, 160))
    if gun: lewis_gun(d, x - 12, by - 16)

def rabbit(d, x, y, pose="idle", frame=0):
    hop = (frame % 2) * 3
    d.ellipse([x - 4, y - 6 - hop, x + 4, y - hop], fill=K); d.ellipse([x - 3, y - 5 - hop, x + 3, y - 1 - hop], fill=(170, 150, 130))
    d.line([x + 2, y - 6 - hop, x + 2, y - 11 - hop], fill=K, width=2); d.line([x + 4, y - 6 - hop, x + 5, y - 10 - hop], fill=K, width=2)
    d.point((x + 3, y - 4 - hop), fill=K)

def wheat(d, x, y, h=14, sway=0):
    d.line([x, y, x + sway, y - h], fill=(200, 170, 60)); d.rectangle([x + sway - 1, y - h - 4, x + sway + 1, y - h], fill=(236, 200, 90))

def fence(d, x0, x1, y, broken=False):
    for x in range(x0, x1, 18):
        if broken and (x // 18) % 3 == 1: d.line([x, y, x + 4, y - 6], fill=(100, 70, 40), width=2); continue
        R(d, x, y - 14, x + 2, y, (140, 100, 60))
        if not broken: d.line([x, y - 10, x + 18, y - 10], fill=(110, 80, 50)); d.line([x, y - 5, x + 18, y - 5], fill=(110, 80, 50))

def coat_of_arms(d, x, y):
    R(d, x - 14, y - 22, x + 14, y, (220, 180, 60)); d.rectangle([x - 12, y - 20, x + 12, y - 2], fill=(200, 60, 60)); d.rectangle([x - 12, y - 20, x, y - 11], fill=(60, 90, 180)); d.rectangle([x, y - 11, x + 12, y - 2], fill=(240, 240, 240))
    d.polygon([(x - 6, y - 30), (x, y - 36), (x + 6, y - 30), (x, y - 24)], fill=(230, 200, 70))

if __name__ == "__main__":
    from PIL import Image
    im = Image.new("RGBA", (300, 130), (200, 220, 200, 255)); d = ImageDraw.Draw(im)
    emu(d, 20, 50); emu(d, 45, 50, "run", 1); emu(d, 70, 50, "eat"); trooper(d, 100, 50); trooper(d, 125, 50, "aim"); meredith(d, 150, 50); meredith(d, 175, 50, "salute")
    farmer(d, 200, 50); farmer(d, 225, 50, "angry"); rabbit(d, 250, 50); lewis_gun(d, 30, 110, fire=True); truck(d, 110, 110); fence(d, 160, 240, 110, broken=True); wheat(d, 260, 110); coat_of_arms(d, 280, 110)
    im.resize((900, 390), Image.NEAREST).save("cast_sheet.png")
