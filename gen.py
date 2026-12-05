#!/usr/bin/env python3
"""Render the Friday 4 December 2026 world-news page (coral/teal edition)."""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
CREAM = (255, 243, 228)
PAPER = (255, 252, 246)
CORAL = (231, 82, 47)
CORAL_D = (176, 45, 30)
TEAL = (0, 110, 114)
TEAL_D = (0, 58, 68)
TEAL_L = (214, 238, 233)
SAND = (250, 219, 176)
GOLD = (246, 178, 66)
INK = (26, 40, 46)
GREY = (92, 104, 108)
WHITE = (255, 255, 255)

FD = "/usr/share/fonts/truetype/noto/"
def font(name, size):
    return ImageFont.truetype(FD + name, size)

CB = "NotoSans-CondensedBold.ttf"
CR = "NotoSans-Condensed.ttf"
XB = "NotoSans-CondensedExtraBold.ttf"

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img, "RGBA")

def wrap(text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines

def text_block(x, y, text, fnt, fill, width, leading, max_lines=9):
    for line in wrap(text, fnt, width)[:max_lines]:
        d.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y

# ---------- masthead (left) ----------
d.rectangle([0, 0, 650, 134], fill=TEAL_D)
d.text((20, 10), "THE WORLD IN ONE DAY  ·  41 STORIES  ·  EVERY STORY SOURCED",
       font=font(CB, 16), fill=SAND)
d.text((18, 30), "FRIDAY 4 DECEMBER 2026", font=font(XB, 52), fill=WHITE)
d.text((20, 94), "What happened, what was claimed, and what is still only reported",
       font=font(CR, 19), fill=WHITE)
d.rectangle([0, 126, 650, 134], fill=CORAL)

# ---------- map (right) ----------
d.rectangle([650, 0, 1024, 134], fill=CORAL)
land = (255, 196, 148)
blobs = [
    [(668, 34), (712, 20), (748, 30), (740, 56), (714, 66), (690, 58), (672, 50)],
    [(716, 72), (738, 70), (744, 96), (730, 120), (718, 104), (712, 86)],
    [(786, 30), (818, 22), (830, 40), (812, 52), (790, 48)],
    [(792, 58), (826, 56), (838, 84), (820, 116), (800, 104), (788, 78)],
    [(834, 26), (900, 16), (962, 28), (958, 56), (916, 66), (880, 58), (848, 50)],
    [(884, 66), (912, 64), (918, 88), (896, 96), (884, 82)],
    [(934, 92), (976, 88), (990, 108), (958, 118), (936, 108)],
]
for blob in blobs:
    d.polygon(blob, fill=land)
for px, py in [(706, 44), (806, 38), (862, 52), (884, 70), (946, 104), (820, 78), (728, 92), (900, 40)]:
    d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=TEAL_D, outline=WHITE, width=2)
d.text((664, 110), "PINS: PAPUA · HORMUZ · UKRAINE · GAZA · US · INDIA",
       font=font(CB, 14), fill=WHITE)

# ---------- hero scene: Hormuz claim ----------
HY0, HY1 = 134, 320
for i in range(74):
    t = i / 73
    col = tuple(int(TEAL_D[k] + (CORAL[k] - TEAL_D[k]) * t) for k in range(3))
    d.line([(0, HY0 + i), (W, HY0 + i)], fill=col)
d.ellipse([70, 142, 152, 224], fill=GOLD)
d.rectangle([0, HY0 + 74, W, HY1], fill=(0, 84, 94))
for i in range(24):
    y = HY0 + 88 + i * 4
    d.line([(20 + i * 31 % 440, y), (20 + i * 31 % 440 + 74, y)], fill=(120, 205, 198))
d.polygon([(0, 276), (170, 262), (280, 292), (240, 320), (0, 320)], fill=INK)
d.polygon([(520, 286), (430, 268), (380, 300), (420, 320), (520, 320)], fill=INK)
d.text((404, 300), "MUSANDAM", font=font(CB, 14), fill=SAND)
d.text((36, 300), "KHASAB", font=font(CB, 14), fill=WHITE)

def tanker(cx, cy, scale):
    hull = [(cx - 74 * scale, cy), (cx + 74 * scale, cy),
            (cx + 56 * scale, cy + 20 * scale), (cx - 52 * scale, cy + 20 * scale)]
    d.polygon(hull, fill=(24, 34, 40))
    d.rectangle([cx - 58 * scale, cy - 12 * scale, cx + 44 * scale, cy], fill=(64, 84, 92))
    d.rectangle([cx + 44 * scale, cy - 34 * scale, cx + 66 * scale, cy], fill=WHITE)
    d.rectangle([cx + 48 * scale, cy - 30 * scale, cx + 62 * scale, cy - 20 * scale], fill=TEAL)
    for k in range(4):
        x = cx - 46 * scale + k * 24 * scale
        d.ellipse([x, cy - 20 * scale, x + 16 * scale, cy - 8 * scale], fill=SAND)
    for fx, fh, col in [(-30, 46, CORAL), (-8, 64, GOLD), (16, 42, CORAL)]:
        d.polygon([(cx + (fx - 11) * scale, cy - 12 * scale),
                   (cx + fx * scale, cy - (12 + fh) * scale),
                   (cx + (fx + 11) * scale, cy - 12 * scale)], fill=col)
    for k in range(4):
        r = (9 + k * 5) * scale
        sx, sy = cx - 4 * scale + k * 14 * scale, cy - 92 * scale - k * 9 * scale
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(70, 74, 78, 150))

tanker(150, 258, 0.86)
tanker(322, 282, 1.0)
tanker(452, 252, 0.66)
for mx, my in [(96, 310), (238, 312), (392, 310)]:
    d.ellipse([mx - 7, my - 7, mx + 7, my + 7], fill=INK)
    for dx, dy in [(-11, 0), (11, 0), (0, -11), (0, 11)]:
        d.line([(mx, my), (mx + dx, my + dy)], fill=INK, width=3)

d.rounded_rectangle([532, 146, 1010, 246], 10, fill=PAPER)
d.rectangle([532, 146, 544, 246], fill=CORAL)
d.text((556, 152), "5 · IRAN · HORMUZ", font=font(CB, 16), fill=TEAL)
d.text((556, 170), "IRGC CLAIMS 3 TANKERS", font=font(XB, 34), fill=INK)
d.text((556, 204), "HIT MINES & BURNED", font=font(XB, 34), fill=CORAL_D)
d.rectangle([532, 250, 1010, 282], fill=TEAL_D)
d.text((544, 256), "CLAIM — NOT INDEPENDENTLY VERIFIED", font=font(CB, 18), fill=GOLD)
d.rectangle([532, 282, 1010, 316], fill=(0, 58, 68, 225))
text_block(544, 285, "Fri claim: 2 north of Khasab, 1 near Musandam; no ships or casualties named. AP · Arab News",
           font(CR, 15), WHITE, 456, 16, 2)

# ---------- main stories 1-4, 6-13 ----------
MAIN = [
    (1, "INDONESIA · PAPUA", "Unrest toll reaches 64",
     "Police Fri: 62 dead Papua + 2 Kendari, 69 hurt, 11,111 displaced; Wamena 39 dead. Riots 1-2 Dec.",
     "Reuters · AP — OFFICIAL"),
    (2, "RUSSIA · SAROV", "5 dead at weapons-research centre",
     "Thu-night powder blast in non-nuclear ammo unit, revealed Fri; radiation normal, no public threat.",
     "Reuters · AP — OFFICIAL"),
    (3, "UKRAINE · WAR", "Kyiv says it hit explosives plant",
     "Ukraine: Sverdlov plant in Dzerzhinsk struck overnight into Fri; Arsenal-53 targeted; governor: 2 sites damaged.",
     "Reuters · Ukraine General Staff — REPORTED"),
    (4, "GAZA · AID", "Displacement sites 'disaster zones'",
     "Winter Emergency Committee Fri urges camps to move to higher ground. The 22,500-tent count came Thu.",
     "Anadolu · ANTARA — REPORTED"),
    (6, "RUSSIA · UK/FRANCE", "Transcript row escalates",
     "UK envoy Nigel Casey in Moscow Fri calls the Burnham-Macron transcript fake; France summons a senior Russian official.",
     "Reuters · AP — CONFIRMED · alleged call 16 Oct"),
    (7, "UNITED STATES · JOBS", "Payrolls fall 6,000 in November",
     "Released Fri, far below +90,000 expected; jobless rate 4.1% to 4.0% as workforce shrank. Oct revised +144,000.",
     "Reuters · BLS — OFFICIAL"),
    (8, "INDIA · RATES", "RBI hikes repo rate to 6.00%",
     "Fri: +50bp from 5.50%, MPC vote 5-1; October inflation 6.09%, above the 6% cap; 'calibrated tightening' kept.",
     "RBI · Reuters — OFFICIAL"),
    (9, "MARKETS · CRYPTO", "Bitcoin tests $50,000",
     "Fri snapshot ~$51,100, lowest since Aug 2024; US spot Bitcoin ETFs lost $715.6m on Thu. Snapshot, not a close.",
     "CoinDesk · Reuters — TODAY"),
    (10, "TECH · OPENAI", "Revenue flat near $50bn a year",
     "WSJ Fri: annualised revenue to Nov ~$50bn, flat ~2 months, ~20% under Q4 internal target; Nvidia ~-4% early.",
     "WSJ · Investopedia — REPORTED"),
    (11, "SOUTH KOREA · COURTS", "Yoon sentence cut 30 to 23 years",
     "Seoul appeals court Fri in the drone / martial-law-pretext case; Kim Yong-hyun also 23 yrs, Yeo In-hyung 10.",
     "Reuters · Yonhap — CONFIRMED"),
    (12, "NORTH KOREA · SUBMARINE", "Nuclear sub exterior nearing done",
     "S. Korean intel revealed Fri: first nuclear-powered sub, said 8,700t, final construction stage; reactor unclear.",
     "Reuters · Yonhap — REPORTED"),
    (13, "SAUDI ARABIA · HOUTHI", "Missile toward Riyadh intercepted",
     "Saudi air defence Fri downs Houthi missile bound for Riyadh region, 2nd night. Thu debris hurt 4.",
     "Al Jazeera · Gulf News/SPA — REPORTED"),
]

GX, GY, GW, GH, GAP = 10, 326, 331, 93, 6
for idx, (num, kicker, head, body, src) in enumerate(MAIN):
    col, row = idx % 3, idx // 3
    x = GX + col * (GW + GAP)
    y = GY + row * (GH + GAP)
    dark = (row + col) % 2 == 0
    d.rounded_rectangle([x, y, x + GW, y + GH], 8, fill=TEAL_D if dark else PAPER,
                        outline=CORAL if dark else TEAL, width=2)
    d.ellipse([x + 8, y + 8, x + 36, y + 36], fill=CORAL)
    label = str(num)
    tw = d.textlength(label, font=font(CB, 17))
    d.text((x + 22 - tw / 2, y + 11), label, font=font(CB, 17), fill=WHITE)
    d.text((x + 44, y + 6), kicker, font=font(CB, 14), fill=GOLD if dark else TEAL)
    d.text((x + 44, y + 21), head, font=font(CB, 19), fill=WHITE if dark else INK)
    text_block(x + 12, y + 44, body, font(CR, 14), WHITE if dark else INK, GW - 22, 15, 2)
    d.text((x + 12, y + GH - 16), src, font=font(CB, 12), fill=SAND if dark else GREY)

# ---------- ALSO ticker strip 14-41 ----------
ALSO = [
    "OECD lifts world growth: 3.2% in 2026, 3.3% in 2027-28 — OECD · Reuters",
    "5-yr EU duties: China tyres 23.89-24.01%, paper 28.8-70.5% — Reuters · MLex",
    "Mercosur summit in Montevideo; Milei-Lula tension, trade debate — Reuters · CNA",
    "Abby Choi ex-husband + 2 ex-in-laws guilty, life in jail — AP · BBC",
    "Ethiopia amended constitution effective 8 Dec; passed Thu — Abay/Fana · EBC",
    "France+UK lead ~40-nation Paris talks on shadow fleet — Reuters · Le Monde",
    "Estonia FM: would close Baltic to Russia if it attacks EU/NATO — Spiegel · DW",
    "Kyiv mourning day Fri; power sometimes 700MW of 1,600MW needed — Reuters · SRN",
    "4 Syrian officers' bodies reach Damascus Fri; died Thu in Saudi — SANA · MEE",
    "Trump: no Putin at G20 Florida 14-15 Dec; Russia sends senior official — AP · NYP",
    "Bolton sentencing Fri; prosecutors seek 5 yrs + $2.25m, result TBC — Reuters · AP",
    "Japan weighs ¥70tn ($439bn) 5-yr defence plan vs ¥43tn; undecided — Reuters · TU",
    "France backs EU Tesla assisted-driving authorisation; vote 15 Dec — Reuters · CB",
    "6 EU public banks plan €500m+ defence-infra funds, maybe 2027 — Reuters · Euronext",
    "Tesla assisted-driving upgrade to some China models Fri; ready 2-6 wks — Reuters · CNC",
    "Kioxia draft US listing; buyback up to 25% of shares, ¥2.2tn — Reuters · Morningstar",
    "AirAsia carbon surcharge RM2-RM15 on intl flights from 15 Jan — Reuters · AFP",
    "Sensex +0.52% to 83,796.94; Nifty +50.40 to 25,698.90 Fri — BusinessLine · TB",
    "STOXX 600 -0.25% to 654.91 at Fri open, after 6 up sessions — Reuters · Sharecast",
    "Brent ~$93, gold ~$3,735/oz in Fri snapshot; US-Iran tension — Moneycontrol · HBL",
    "Verstappen FP1 fastest 1:26.381; Leclerc +0.254, Hamilton +0.292 — BBC · F1i",
    "Real Madrid extend captain Fede Valverde to 30 Jun 2031 — Real Madrid · Reuters",
    "Andhra 204/5 beat Punjab 203/8 by 5 wkts; first SMAT final — IANS · UniqueScores",
    "KL Rahul replaces Iyer as India ODI vice-captain v Sri Lanka — Reuters · ESPNcricinfo",
    "Amarinder Singh quits BJP, returns to Congress after 5 yrs — HBL · Devdiscourse",
    "Esther Muthoni back in Kenya Fri; 100-lashes verdict overturned 28 Nov — People Daily",
    "M5.3 quake Fri 12:47 UTC, 113km NW of Lata, Solomons, 10km deep — USGS · Alerts",
    "Baroda 167/3 beat Vidarbha 162 by 7 wkts; final v Andhra Sun — Hollywoodbets · TWN",
]

AY = 722
d.rectangle([0, AY, W, AY + 26], fill=CORAL_D)
d.text((14, AY + 3), "ALSO TODAY — 28 MORE STORIES  ·  14-41", font=font(CB, 18), fill=WHITE)
d.text((800, AY + 5), "TICKER STRIP", font=font(CB, 15), fill=GOLD)
cell_w, cell_h = 248, 28
for i, item in enumerate(ALSO):
    col, row = i % 4, i // 4
    x = 8 + col * (cell_w + 5)
    y = AY + 30 + row * (cell_h + 2)
    d.rounded_rectangle([x, y, x + cell_w, y + cell_h], 5,
                        fill=TEAL_D if (row + col) % 2 == 0 else CORAL_D)
    d.text((x + 5, y + 7), str(14 + i), font=font(CB, 13), fill=GOLD)
    text_block(x + 30, y + 2, item, font(CR, 11), WHITE, cell_w - 34, 12, 2)

# ---------- date-check footer ----------
FY = 972
d.rectangle([0, FY, W, H], fill=TEAL_D)
d.text((14, FY + 6), "DATE CHECK", font=font(CB, 18), fill=GOLD)
text_block(128, FY + 6,
           "Not Fri news: Thu 1-tanker Hormuz claim · Gaza tent count · Houthi debris injuries · Kyiv mall attack (all Thu).",
           font(CR, 14), WHITE, 882, 16, 2)
d.text((14, FY + 38), "CLAIM / REPORTED labelled · prices are snapshots",
       font=font(CB, 12), fill=SAND)

img.save("entry.png", optimize=True)
print("entry.png", img.size)
