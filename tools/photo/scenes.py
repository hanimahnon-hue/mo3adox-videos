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
