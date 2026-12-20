"""Caught Red-Handed: The Guilty Cat.

Draws a funny guilty cat beside a spilled milk cup and writes output.png.
Offline, no network, no API key. Uses Pillow.
"""
from PIL import Image, ImageDraw

W = H = 1024
img = Image.new("RGB", (W, H), (245, 222, 179))
d = ImageDraw.Draw(img, "RGBA")

# floor
d.rectangle([0, 700, W, H], fill=(210, 160, 110))
d.line([0, 700, W, 700], fill=(180, 130, 80), width=6)

# spilled milk puddle
d.ellipse([560, 800, 980, 960], fill=(255, 255, 255))
d.ellipse([640, 840, 900, 940], fill=(250, 250, 252))
d.ellipse([520, 860, 640, 920], fill=(255, 255, 255))

# tipped cup
d.polygon([(700, 760), (860, 720), (900, 820), (740, 870)], fill=(70, 130, 200))
d.ellipse([820, 700, 920, 790], fill=(255, 255, 255), outline=(70, 130, 200), width=8)

# cat body (chubby orange tabby, sitting)
d.ellipse([180, 480, 620, 900], fill=(240, 150, 60))
d.ellipse([280, 620, 520, 880], fill=(255, 220, 180))  # belly
for x in (240, 320, 480, 550):
    d.arc([x, 520, x + 90, 760], start=300, end=60, fill=(200, 100, 30), width=14)

# tail curled around
d.arc([90, 640, 420, 940], start=90, end=300, fill=(240, 150, 60), width=55)
d.arc([90, 640, 420, 940], start=200, end=260, fill=(200, 100, 30), width=55)

# head
d.ellipse([220, 180, 600, 560], fill=(245, 160, 70))
d.polygon([(260, 260), (300, 110), (400, 210)], fill=(245, 160, 70))
d.polygon([(560, 260), (520, 110), (420, 210)], fill=(245, 160, 70))
d.polygon([(285, 240), (305, 160), (365, 215)], fill=(255, 180, 190))
d.polygon([(535, 240), (515, 160), (455, 215)], fill=(255, 180, 190))
for x in (350, 410, 470):
    d.line([x, 200, x, 270], fill=(200, 100, 30), width=16)

# muzzle, nose, guilty wobbly mouth
d.ellipse([320, 400, 500, 540], fill=(255, 230, 200))
d.polygon([(390, 440), (430, 440), (410, 465)], fill=(230, 110, 130))
d.arc([360, 450, 415, 500], start=0, end=180, fill=(120, 60, 40), width=7)
d.arc([410, 450, 465, 500], start=0, end=180, fill=(120, 60, 40), width=7)

# wide guilty eyes looking sideways at the milk
for cx in (330, 490):
    d.ellipse([cx - 55, 300, cx + 55, 410], fill=(255, 255, 255))
    d.ellipse([cx - 5, 330, cx + 45, 395], fill=(40, 30, 20))
    d.ellipse([cx + 8, 338, cx + 26, 356], fill=(255, 255, 255))
d.line([275, 285, 385, 255], fill=(160, 80, 30), width=14)
d.line([545, 285, 435, 255], fill=(160, 80, 30), width=14)

# whiskers
for y, dy in ((450, -25), (475, 0), (500, 25)):
    d.line([320, y, 170, y + dy], fill=(255, 255, 255), width=6)
    d.line([500, y, 650, y + dy], fill=(255, 255, 255), width=6)

# milk evidence on chin and paw
d.ellipse([395, 505, 425, 545], fill=(255, 255, 255))
d.ellipse([560, 830, 680, 910], fill=(245, 160, 70))
for x in (585, 620, 650):
    d.ellipse([x, 880, x + 26, 915], fill=(255, 255, 255))
d.ellipse([220, 830, 340, 910], fill=(245, 160, 70))

# embarrassed blush
d.ellipse([245, 420, 330, 475], fill=(255, 150, 150, 160))
d.ellipse([490, 420, 575, 475], fill=(255, 150, 150, 160))

# sweat drop of panic
d.polygon([(620, 220), (590, 290), (650, 290)], fill=(120, 190, 240))
d.ellipse([588, 275, 652, 330], fill=(120, 190, 240))

img.save("output.png")
print("wrote output.png", img.size)
