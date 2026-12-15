"""Deny Everything: a golden retriever in exploded cushion fluff.

Pure-stdlib editorial cartoon drawn shape by shape into a 1024x1024
PNG: teal sofa, burst center cushion, white fluff drifting to the
floor, and the dog planted proudly in the middle of it wearing
half-lidded, sideways-glancing innocence. Fluff on his head and ear
is the evidence he is pretending not to notice.
"""

import math
import os
import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)

INK = (43, 36, 48)
CREAM = (247, 234, 210)
WALL = (250, 240, 219)
FLOOR = (222, 190, 150)
SOFA = (38, 112, 112)
SOFA_DARK = (27, 84, 88)
SOFA_LIGHT = (62, 140, 138)
FLUFF = (255, 253, 247)
FLUFF_SHADE = (232, 226, 214)
GOLD = (232, 170, 74)
GOLD_DARK = (196, 128, 46)
GOLD_LIGHT = (247, 205, 125)
PINK = (226, 140, 140)


def put(x, y, color):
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
    for y in range(int(cy - ry), int(cy + ry) + 1):
        t = (y - cy) / ry
        if abs(t) > 1:
            continue
        half = int(rx * math.sqrt(1 - t * t))
        for x in range(int(cx - half), int(cx + half) + 1):
            put(x, y, color)


def outlined_ellipse(cx, cy, rx, ry, color, width=7):
    ellipse(cx, cy, rx + width, ry + width, INK)
    ellipse(cx, cy, rx, ry, color)


def circle(cx, cy, r, color):
    ellipse(cx, cy, r, r, color)


def outlined_circle(cx, cy, r, color, width=6):
    outlined_ellipse(cx, cy, r, r, color, width)


def polygon(points, color):
    ys = [p[1] for p in points]
    for y in range(min(ys), max(ys) + 1):
        nodes = []
        for i in range(len(points)):
            x1, y1 = points[i]
            x2, y2 = points[(i + 1) % len(points)]
            if (y1 <= y < y2) or (y2 <= y < y1):
                nodes.append(x1 + (y - y1) * (x2 - x1) / (y2 - y1))
        nodes.sort()
        for i in range(0, len(nodes) - 1, 2):
            for x in range(int(nodes[i]), int(nodes[i + 1]) + 1):
                put(x, y, color)


def outlined_polygon(points, color, width=7):
    cx = sum(p[0] for p in points) / len(points)
    cy = sum(p[1] for p in points) / len(points)
    grown = []
    for x, y in points:
        dx, dy = x - cx, y - cy
        d = math.hypot(dx, dy) or 1
        grown.append((int(x + dx / d * width), int(y + dy / d * width)))
    polygon(grown, INK)
    polygon(points, color)


def thick_line(x0, y0, x1, y1, width, color):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for s in range(steps + 1):
        t = s / steps
        circle(int(x0 + (x1 - x0) * t), int(y0 + (y1 - y0) * t),
               width // 2, color)


def rounded_rect(x0, y0, x1, y1, r, color):
    rect(x0 + r, y0, x1 - r, y1, color)
    rect(x0, y0 + r, x1, y1 - r, color)
    for cx, cy in ((x0 + r, y0 + r), (x1 - r, y0 + r),
                   (x0 + r, y1 - r), (x1 - r, y1 - r)):
        circle(cx, cy, r, color)


def outlined_rounded_rect(x0, y0, x1, y1, r, color, width=8):
    rounded_rect(x0 - width, y0 - width, x1 + width, y1 + width,
                 r + width, INK)
    rounded_rect(x0, y0, x1, y1, r, color)


def fluff_puff(cx, cy, r):
    """One irregular cloud of stuffing: scalloped, never a neat ball."""
    bumps = ((-0.55, 0.18, 0.55), (0.0, -0.28, 0.68), (0.58, 0.14, 0.52),
             (-0.18, 0.34, 0.58), (0.34, 0.38, 0.46))
    for dx, dy, s in bumps:
        outlined_circle(int(cx + dx * r), int(cy + dy * r),
                        int(r * s), FLUFF, 5)
    for dx, dy, s in bumps:
        circle(int(cx + dx * r), int(cy + dy * r), int(r * s) - 4, FLUFF)
    ellipse(cx, cy + int(r * 0.42), int(r * 0.62), int(r * 0.3),
            FLUFF_SHADE)
    ellipse(cx - r // 4, cy - r // 4, int(r * 0.42), int(r * 0.26), FLUFF)


# --- room -------------------------------------------------------------
rect(0, 0, W, H, WALL)
rect(0, 800, W, H, FLOOR)
thick_line(0, 800, W, 800, 8, INK)
# a crooked picture frame: even the wall noticed
outlined_rounded_rect(742, 84, 936, 252, 10, CREAM, 7)
ellipse(839, 168, 62, 42, SOFA_LIGHT)
circle(800, 140, 20, GOLD)

# --- sofa -------------------------------------------------------------
outlined_rounded_rect(104, 316, 920, 700, 70, SOFA, 9)
# back cushions: left intact, right slumped
outlined_rounded_rect(150, 352, 452, 610, 46, SOFA_LIGHT, 7)
outlined_rounded_rect(572, 366, 874, 610, 46, SOFA_LIGHT, 7)
# seat base
outlined_rounded_rect(130, 596, 894, 756, 44, SOFA_DARK, 8)
# intact left seat cushion
outlined_rounded_rect(150, 584, 420, 700, 38, SOFA, 7)
# burst center-right cushion: torn shell, jagged seam
torn = [(420, 700), (428, 606), (492, 648), (548, 592), (612, 650),
        (676, 590), (742, 648), (806, 600), (872, 640), (880, 700)]
outlined_polygon(torn, SOFA, 8)
# the rip itself, dark mouth of the cushion
rip = [(452, 676), (520, 622), (590, 668), (664, 618), (736, 666),
       (812, 626), (848, 676)]
outlined_polygon(rip, INK, 5)
# arms over everything
outlined_rounded_rect(84, 470, 216, 760, 56, SOFA, 9)
outlined_rounded_rect(808, 470, 940, 760, 56, SOFA, 9)
# stubby legs
rect(176, 756, 216, 812, INK)
rect(808, 756, 848, 812, INK)

# --- fluff explosion behind the dog -----------------------------------
for cx, cy, r in ((430, 560, 58), (512, 516, 70), (606, 506, 76),
                  (700, 528, 66), (780, 574, 54), (362, 616, 46),
                  (846, 636, 44), (470, 614, 62), (742, 626, 58)):
    fluff_puff(cx, cy, r)

# torn cushion flaps flung open on both sides of where he will sit,
# jagged fabric with dashed stitching along the burst seam
left_flap = [(228, 724), (268, 566), (326, 640), (372, 548),
             (404, 656), (380, 736)]
right_flap = [(796, 724), (756, 566), (698, 640), (652, 548),
              (620, 656), (644, 736)]
outlined_polygon(left_flap, SOFA_LIGHT, 8)
outlined_polygon(right_flap, SOFA_LIGHT, 8)
for sx in range(252, 372, 26):
    thick_line(sx, 696, sx + 12, 696, 6, CREAM)
for sx in range(652, 772, 26):
    thick_line(sx, 690, sx + 12, 690, 6, CREAM)

# --- the retriever, planted in the middle -----------------------------
# tail curling out to the right, wagging through the evidence
thick_line(688, 690, 812, 640, 54, INK)
thick_line(688, 690, 812, 640, 40, GOLD)
thick_line(790, 648, 836, 612, 40, GOLD_LIGHT)
# haunches and body, sitting square
outlined_ellipse(512, 636, 196, 168, GOLD, 9)
outlined_ellipse(512, 668, 128, 128, GOLD_LIGHT, 6)
# front legs straight down, paws planted on fluff
outlined_rounded_rect(408, 648, 472, 806, 30, GOLD, 8)
outlined_rounded_rect(552, 648, 616, 806, 30, GOLD, 8)
outlined_ellipse(440, 812, 52, 30, GOLD_LIGHT, 7)
outlined_ellipse(584, 812, 52, 30, GOLD_LIGHT, 7)
for tx in (422, 444, 566, 588):
    thick_line(tx, 796, tx, 824, 6, INK)
# ears first, head over them
outlined_ellipse(382, 392, 62, 128, GOLD_DARK, 8)
outlined_ellipse(642, 392, 62, 128, GOLD_DARK, 8)
outlined_circle(512, 384, 158, GOLD, 9)
# muzzle
outlined_ellipse(512, 462, 92, 66, GOLD_LIGHT, 7)
outlined_ellipse(512, 428, 38, 27, INK, 4)
ellipse(498, 418, 13, 8, (255, 255, 255))
# flat smirk: the mouth of a dog who saw nothing
thick_line(512, 454, 512, 486, 8, INK)
thick_line(512, 486, 462, 500, 8, INK)
thick_line(512, 486, 566, 494, 8, INK)
# half-lidded eyes glancing sideways, away from the cushion
for ex in (448, 576):
    outlined_ellipse(ex, 366, 30, 34, (255, 255, 255), 6)
    circle(ex - 13, 374, 15, INK)
    circle(ex - 18, 367, 5, (255, 255, 255))
    # heavy lid pressing down: unbothered
    polygon([(ex - 34, 330), (ex + 34, 330), (ex + 34, 356),
             (ex - 34, 364)], GOLD)
    thick_line(ex - 34, 362, ex + 34, 354, 8, INK)
# one brow raised, the other flat: mild offence at the question
thick_line(412, 300, 482, 286, 11, GOLD_DARK)
thick_line(544, 308, 614, 308, 11, GOLD_DARK)
# blush of innocence
ellipse(402, 446, 30, 17, PINK)
ellipse(622, 446, 30, 17, PINK)

# --- evidence he is ignoring ------------------------------------------
fluff_puff(512, 224, 42)          # tuft balanced on his head
fluff_puff(646, 300, 30)          # caught on the ear
fluff_puff(440, 838, 40)          # under the left paw
fluff_puff(596, 846, 46)          # under the right paw
for cx, cy, r in ((238, 856, 48), (352, 904, 56), (700, 900, 60),
                  (828, 852, 46), (512, 936, 52), (150, 930, 40),
                  (892, 934, 44), (300, 772, 34), (742, 768, 36)):
    fluff_puff(cx, cy, r)
# single feathers of fluff still in the air
for cx, cy, r in ((300, 300, 22), (724, 262, 26), (820, 392, 20),
                  (222, 452, 18), (640, 150, 20)):
    fluff_puff(cx, cy, r)

# --- write PNG (stdlib only) ------------------------------------------
raw = bytearray()
for y in range(H):
    raw.append(0)
    raw += px[y * W * 3:(y + 1) * W * 3]


def chunk(tag, data):
    body = tag + data
    return (struct.pack(">I", len(data)) + body
            + struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF))


png = (b"\x89PNG\r\n\x1a\n"
       + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
       + chunk(b"IDAT", zlib.compress(bytes(raw), 9))
       + chunk(b"IEND", b""))

os.makedirs("/output", exist_ok=True)
with open("/output/entry.png", "wb") as fh:
    fh.write(png)
print(f"wrote /output/entry.png ({len(png)} bytes, {W}x{H})")
