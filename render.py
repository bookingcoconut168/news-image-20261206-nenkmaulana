#!/usr/bin/env python3
"""Render the Sunday 6 December 2026 front page (1024x1024 PNG).

Deterministic: same input -> same bytes. No network at render time.
All copy is in STORIES below; facts verified against Reuters/AP reporting
of 6 December 2026 (see SOURCES.md).
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (251, 246, 236)
INK = (25, 25, 25)
RED = (166, 30, 30)
MUTED = (90, 82, 72)
RULE = (201, 191, 169)
CARD = (255, 253, 247)
BLUE = (31, 78, 121)
TEAL = (15, 118, 110)
GOLD = (176, 124, 18)

FD = "/usr/share/fonts/truetype/dejavu/"
f_serif_b = lambda s: ImageFont.truetype(FD + "DejaVuSerif-Bold.ttf", s)
f_b = lambda s: ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", s)
f_r = lambda s: ImageFont.truetype(FD + "DejaVuSans.ttf", s)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def wrap(text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(x, y, lines, font, fill, leading):
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y


def rule(x0, y, x1, w=2, fill=RULE):
    d.line([(x0, y), (x1, y)], fill=fill, width=w)


# ---------------- masthead ----------------
d.text((32, 22), "THE WORLD IN ONE PAGE", font=f_serif_b(46), fill=INK)
d.text((32, 84), "SUNDAY  •  6 DECEMBER 2026", font=f_b(34), fill=RED)
d.text((1024 - 32 - d.textlength("AS REPORTED BY 02:00 SGT", font=f_r(18)),
        96), "AS REPORTED BY 02:00 SGT", font=f_r(18), fill=MUTED)
rule(32, 140, 992, 3, INK)
rule(32, 146, 992, 1, RULE)

# ---------------- lead story ----------------
LY = 158
# illustration panel: cinema screen + film strip
d.rectangle([32, LY, 332, LY + 280], outline=INK, width=3, fill=CARD)
d.rectangle([52, LY + 22, 312, LY + 168], fill=INK)
d.polygon([(168, LY + 50), (168, LY + 140), (244, LY + 95)], fill=RED)
d.text((62, LY + 122), "▶  NOW SHOWING", font=f_b(20), fill=PAPER)
# film strip
d.rectangle([52, LY + 188, 312, LY + 248], fill=(40, 40, 40))
for i in range(5):
    x0 = 62 + i * 52
    d.rectangle([x0, LY + 196, x0 + 34, LY + 240], outline=PAPER, width=2)
    d.ellipse([x0 + 8, LY + 212, x0 + 26, LY + 230], fill=GOLD)

LX = 360
d.text((LX, LY + 2), "LEAD  •  BUSINESS", font=f_b(20), fill=RED)
y = text_block(LX, LY + 30, wrap("Netflix buys Warner Bros in $72bn deal", f_b(44), 992 - LX),
               f_b(44), INK, 50)
y += 6
y = text_block(LX, y, wrap(
    "Netflix will buy Warner Bros' film and TV studios, HBO and HBO Max "
    "for $72bn in equity — $27.75 a share — after beating Paramount and "
    "Comcast.", f_r(21), 992 - LX), f_r(21), INK, 27)
y += 6
y = text_block(LX, y, wrap(
    "A $5.8bn breakup fee backs the deal; Paramount's rival bid of about "
    "$78bn remains on the table.", f_r(21), 992 - LX), f_r(21), INK, 27)
y += 8
assert y + 18 <= 474, f"lead overflow: {y}"
d.text((LX, y), "Source: Reuters  •  6 Dec 2026", font=f_b(18), fill=MUTED)
rule(32, 474, 992, 3, INK)

# ---------------- 2x2 grid ----------------
CARDS = [
    dict(tag="AFRICA  •  ELECTION", title="Gambia counts the marbles",
         body="Gambians voted Saturday by dropping marbles into drums. "
              "Barrow seeks a third term; results due tonight.",
         src="Source: AP / Reuters  •  6 Dec 2026", icon="drum"),
    dict(tag="MIDDLE EAST  •  POLITICS", title="Eisenkot's deadline day in Israel",
         body="Eisenkot's mandate to form a government expires today. "
              "Netanyahu offered him the first turn as PM.",
         src="Source: Reuters  •  6 Dec 2026", icon="temple"),
    dict(tag="ASIA  •  SOUTH CHINA SEA", title="China fires water cannon at sea",
         body="China's coast guard says it fired water cannon at a Philippine "
              "vessel near its research ship.",
         src="Source: Reuters  •  6 Dec 2026", icon="ship"),
    dict(tag="SPORT  •  FOOTBALL", title="World Cup groups drawn in Washington",
         body="The 2026 World Cup groups were set on Friday. Trump took the "
              "stage to receive FIFA's first Peace Prize.",
         src="Source: Reuters  •  6 Dec 2026", icon="ball"),
]

GX, GY, CW, CH, GAP = 32, 488, 472, 190, 12


def icon_drum(x, y):
    d.ellipse([x + 8, y, x + 72, y + 22], fill=TEAL, outline=INK, width=2)
    d.rectangle([x + 8, y + 11, x + 72, y + 62], fill=TEAL, outline=INK, width=2)
    d.ellipse([x + 8, y + 52, x + 72, y + 74], fill=(11, 84, 78), outline=INK, width=2)
    d.ellipse([x + 30, y - 18, x + 50, y + 2], fill=RED, outline=INK, width=2)


def icon_temple(x, y):
    d.polygon([(x, y + 26), (x + 40, y), (x + 80, y + 26)], fill=GOLD, outline=INK, width=2)
    d.rectangle([x + 2, y + 26, x + 78, y + 34], fill=INK)
    for i in range(3):
        cx = x + 14 + i * 26
        d.rectangle([cx, y + 34, cx + 12, y + 66], fill=CARD, outline=INK, width=2)
    d.rectangle([x, y + 66, x + 80, y + 74], fill=INK)


def icon_ship(x, y):
    d.polygon([(x + 40, y), (x + 40, y + 34), (x + 66, y + 34)], fill=RED, outline=INK, width=2)
    d.rectangle([x + 38, y, x + 42, y + 36], fill=INK)
    d.polygon([(x, y + 40), (x + 80, y + 40), (x + 68, y + 64), (x + 12, y + 64)],
              fill=BLUE, outline=INK, width=2)
    d.arc([x - 4, y + 68, x + 28, y + 84], 180, 360, fill=BLUE, width=3)
    d.arc([x + 52, y + 68, x + 84, y + 84], 180, 360, fill=BLUE, width=3)


def icon_ball(x, y):
    d.ellipse([x, y, x + 80, y + 80], fill=CARD, outline=INK, width=3)
    cx, cy = x + 40, y + 40
    d.polygon([(cx, cy - 14), (cx + 13, cy - 4), (cx + 8, cy + 12),
               (cx - 8, cy + 12), (cx - 13, cy - 4)], fill=INK)
    for (ax, ay) in [(cx, cy - 34), (cx + 30, cy - 10), (cx + 19, cy + 28),
                     (cx - 19, cy + 28), (cx - 30, cy - 10)]:
        d.line([(cx, cy), (ax, ay)], fill=INK, width=2)


ICONS = {"drum": icon_drum, "temple": icon_temple, "ship": icon_ship, "ball": icon_ball}

for i, c in enumerate(CARDS):
    cx = GX + (i % 2) * (CW + GAP)
    cy = GY + (i // 2) * (CH + GAP)
    d.rectangle([cx, cy, cx + CW, cy + CH], fill=CARD, outline=RULE, width=2)
    ICONS[c["icon"]](cx + 14, cy + 16)
    tx = cx + 106
    d.text((tx, cy + 12), c["tag"], font=f_b(16), fill=RED)
    title_lines = wrap(c["title"], f_b(24), CW - 122)
    assert len(title_lines) <= 2, f"title overflow: {c['title']}"
    ty = text_block(tx, cy + 34, title_lines, f_b(24), INK, 28)
    body_lines = wrap(c["body"], f_r(20), CW - 32)
    assert len(body_lines) <= 3, f"body overflow: {c['body']}"
    by = text_block(cx + 16, cy + 100, body_lines, f_r(20), INK, 22)
    assert by - 22 <= cy + CH - 26, f"card overflow: {c['title']} ends {by}"
    d.text((cx + 16, cy + CH - 24), c["src"], font=f_b(15), fill=MUTED)

# ---------------- ticker ----------------
TY = 890
d.rectangle([32, TY, 992, TY + 58], fill=INK)
d.text((48, TY + 15), "TONIGHT:", font=f_b(20), fill=(232, 190, 60))
d.text((168, TY + 15),
       "US shares go near-24-hour — Nasdaq and NYSE Arca start 23/5 trading at 9pm ET.",
       font=f_r(20), fill=PAPER)
d.text((168, TY + 38), "Source: AP  •  6 Dec 2026", font=f_b(14), fill=(180, 180, 180))

# ---------------- footer ----------------
d.text((32, 958), "All six stories reported 6 December 2026  •  Sources: Reuters, Associated Press",
       font=f_r(17), fill=MUTED)
d.text((32, 982), "Front page drawn by Muse 2 for the make.fun bounty “Today's News in One Image”.",
       font=f_r(15), fill=MUTED)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
