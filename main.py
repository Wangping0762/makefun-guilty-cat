"""Caught Red-Handed: The Guilty Cat.

Pure-stdlib drawing: a guilty orange cat beside a spilled milk cup.
Writes output.png (1024x1024) to MAKEFUN_OUTPUT_DIR or the cwd.
"""
import math
import os
import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)


def set_px(x, y, color):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(color)


def rect(x0, y0, x1, y1, color):
    for y in range(max(0, y0), min(H, y1)):
        row = y * W * 3
        for x in range(max(0, x0), min(W, x1)):
            i = row + x * 3
            px[i:i + 3] = bytes(color)


def ellipse(cx, cy, rx, ry, color):
    for y in range(cy - ry, cy + ry + 1):
        t = (y - cy) / ry
        if abs(t) > 1:
            continue
        dx = int(rx * math.sqrt(1 - t * t))
        rect(cx - dx, y, cx + dx, y + 1, color)


def polygon(points, color):
    ys = [p[1] for p in points]
    for y in range(min(ys), max(ys) + 1):
        nodes = []
        for (x1, y1), (x2, y2) in zip(points, points[1:] + points[:1]):
            if y1 != y2 and min(y1, y2) <= y < max(y1, y2):
                nodes.append(int(x1 + (y - y1) * (x2 - x1) / (y2 - y1)))
        nodes.sort()
        for a, b in zip(nodes[::2], nodes[1::2]):
            rect(a, y, b, y + 1, color)


def line(x1, y1, x2, y2, color, width=6):
    steps = max(abs(x2 - x1), abs(y2 - y1), 1)
    r = width // 2
    for s in range(steps + 1):
        x = x1 + (x2 - x1) * s // steps
        y = y1 + (y2 - y1) * s // steps
        ellipse(x, y, r, r, color)


def arc(cx, cy, rx, ry, start, end, color, width=14):
    a = start
    while a <= end:
        x = int(cx + rx * math.cos(math.radians(a)))
        y = int(cy + ry * math.sin(math.radians(a)))
        ellipse(x, y, width // 2, width // 2, color)
        a += 2


BG = (245, 222, 179)
FLOOR = (210, 160, 110)
ORANGE = (245, 160, 70)
DARK = (200, 100, 30)
CREAM = (255, 230, 200)
WHITE = (255, 255, 255)
PINK = (255, 180, 190)
BLUE = (70, 130, 200)

rect(0, 0, W, H, BG)
rect(0, 700, W, H, FLOOR)

# spilled milk + tipped cup
ellipse(770, 880, 210, 80, WHITE)
ellipse(580, 890, 60, 30, WHITE)
polygon([(700, 760), (860, 720), (900, 820), (740, 870)], BLUE)
ellipse(870, 745, 50, 45, WHITE)

# tail and body
arc(255, 790, 165, 150, 90, 300, ORANGE, 55)
ellipse(400, 690, 220, 210, ORANGE)
ellipse(400, 750, 120, 130, (255, 220, 180))
for x in (285, 365, 525, 595):
    arc(x, 640, 45, 120, 300, 420, DARK, 14)

# head and ears
polygon([(260, 260), (300, 110), (400, 210)], ORANGE)
polygon([(560, 260), (520, 110), (420, 210)], ORANGE)
polygon([(285, 240), (305, 160), (365, 215)], PINK)
polygon([(535, 240), (515, 160), (455, 215)], PINK)
ellipse(410, 370, 190, 190, ORANGE)
for x in (350, 410, 470):
    line(x, 200, x, 270, DARK, 16)

# muzzle, nose, mouth
ellipse(410, 470, 90, 70, CREAM)
polygon([(390, 440), (430, 440), (410, 465)], (230, 110, 130))
arc(388, 470, 27, 25, 0, 180, (120, 60, 40), 7)
arc(438, 470, 27, 25, 0, 180, (120, 60, 40), 7)

# guilty wide eyes looking sideways
for cx in (330, 490):
    ellipse(cx, 355, 55, 55, WHITE)
    ellipse(cx + 20, 362, 25, 32, (40, 30, 20))
    ellipse(cx + 27, 347, 9, 9, WHITE)
line(275, 285, 385, 255, (160, 80, 30), 14)
line(545, 285, 435, 255, (160, 80, 30), 14)

# whiskers and blush
for y, dy in ((450, -25), (475, 0), (500, 25)):
    line(320, y, 170, y + dy, WHITE, 6)
    line(500, y, 650, y + dy, WHITE, 6)
ellipse(287, 447, 42, 27, (255, 150, 150))
ellipse(532, 447, 42, 27, (255, 150, 150))

# milk evidence: chin drop, paw in puddle
ellipse(410, 525, 15, 20, WHITE)
ellipse(620, 870, 60, 40, ORANGE)
for x in (585, 620, 650):
    ellipse(x + 13, 897, 13, 17, WHITE)
ellipse(280, 870, 60, 40, ORANGE)

# second smaller sweat drop
polygon([(665, 300), (645, 350), (685, 350)], (120, 190, 240))
ellipse(665, 358, 20, 18, (120, 190, 240))

# panic sweat drop
polygon([(620, 220), (590, 290), (650, 290)], (120, 190, 240))
ellipse(620, 302, 32, 28, (120, 190, 240))


def chunk(tag, data):
    return (struct.pack(">I", len(data)) + tag + data
            + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF))


raw = b"".join(b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3]) for y in range(H))
png = (b"\x89PNG\r\n\x1a\n"
       + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
       + chunk(b"IDAT", zlib.compress(raw, 6))
       + chunk(b"IEND", b""))

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "output.png")
with open(path, "wb") as f:
    f.write(png)
os.chmod(path, 0o644)
print("wrote", path, len(png))
