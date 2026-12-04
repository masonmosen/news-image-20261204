#!/usr/bin/env python3
"""Build the news image for make.fun 'Sum up 4 December's world news in one image'.

Draws a newspaper front page (1024x1024 PNG) from a fixed list of stories,
all verified against Dec 4 2026 reporting (BBC, Reuters, AP, AFP, SCMP).
Pure PIL, no network, no randomness: the same script always writes the
same bytes. Run: python3 build_image.py  ->  entry.png
"""

import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 48
CONTENT = W - 2 * MARGIN

PAPER = (251, 248, 241)
INK = (26, 26, 26)
GRAY = (96, 94, 88)
RULE = (200, 194, 182)
CRIMSON = (166, 25, 46)
DARK_BAND = (38, 38, 44)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def tracked(draw, cx, y, text, fnt, fill, tracking=4):
    """Draw text centred on cx with letter tracking."""
    widths = [draw.textlength(ch, font=fnt) for ch in text]
    total = sum(widths) + tracking * (len(text) - 1)
    x = cx - total / 2
    for ch, w in zip(text, widths):
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += w + tracking


def wrap(draw, text, fnt, max_width):
    """Greedy word wrap by pixel width; returns a list of lines."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        line = ""
        for word in words:
            trial = (line + " " + word).strip()
            if draw.textlength(trial, font=fnt) <= max_width:
                line = trial
            else:
                if line:
                    lines.append(line)
                line = word
        if line:
            lines.append(line)
    return lines


STORIES = [
    {
        "num": "02",
        "region": "EUROPE",
        "color": (90, 70, 140),
        "headline": "Kremlin touts \u2018fake\u2019 transcript of Macron\u2013Burnham call",
        "deck": "Moscow insists the recording is genuine; London and Paris call it a "
                "fabrication, as Russian strikes kill eight in Kyiv.",
    },
    {
        "num": "03",
        "region": "MIDDLE EAST",
        "color": (176, 118, 28),
        "headline": "Houthi strike on Saudi base kills Syrian navy chief",
        "deck": "Yemen\u2019s Houthis hit a military base in Saudi Arabia, killing "
                "Syria\u2019s navy commander and three officers, AP reports.",
    },
    {
        "num": "04",
        "region": "ASIA-PACIFIC",
        "color": (16, 110, 110),
        "headline": "62 killed as Papua independence unrest turns deadly",
        "deck": "Police say 62 are dead after a dormitory attack amid riots over "
                "independence in Indonesia\u2019s Papua region.",
    },
    {
        "num": "05",
        "region": "UNITED STATES",
        "color": (32, 86, 150),
        "headline": "US sheds 6,000 jobs in November, missing forecasts",
        "deck": "The US economy shed 6,000 jobs in November, missing expectations.",
    },
    {
        "num": "06",
        "region": "ASIA",
        "color": (150, 48, 96),
        "headline": "Myanmar airstrike kills 23 at wedding preparations",
        "deck": "An airstrike in Myanmar kills 23 civilians as they prepare for a wedding.",
    },
]

TICKER = (
    "ALSO:  Kim Jong Un back in Pyongyang after a state visit to China  \u00b7  "
    "Nvidia chief Jensen Huang faces US Senate questions over China chip claims  "
    "\u00b7  DRC rebels advance to within 60 km of Uvira"
)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    masthead = font(SERIF_B, 56)
    date_f = font(SANS_B, 20)
    kicker_f = font(SANS_B, 19)
    lead_head_f = font(SERIF_B, 42)
    lead_deck_f = font(SANS, 21)
    num_f = font(SERIF_B, 30)
    region_f = font(SANS_B, 16)
    head_f = font(SANS_B, 24)
    deck_f = font(SANS, 19)
    tick_f = font(SANS, 17)
    foot_f = font(SANS, 14)

    y = 30
    # Masthead
    d.text((W / 2, y), "THE WORLD IN ONE PAGE",
           font=masthead, fill=INK, anchor="ma")
    y += 72
    d.line([(MARGIN, y), (W - MARGIN, y)], fill=CRIMSON, width=3)
    y += 14
    tracked(d, W / 2, y, "FRIDAY, 4 DECEMBER 2026", date_f, CRIMSON, tracking=5)
    y += 34
    d.line([(MARGIN, y), (W - MARGIN, y)], fill=RULE, width=1)
    y += 20

    # Lead story: Venezuela
    d.text((MARGIN, y), "VENEZUELA  \u00b7  THE LEAD STORY",
           font=kicker_f, fill=CRIMSON)
    y += 28
    lead_head = ("Exiled opposition leader returns home to Venezuela")
    for line in wrap(d, lead_head, lead_head_f, CONTENT):
        d.text((MARGIN, y), line, font=lead_head_f, fill=INK)
        y += 52
    y += 4
    lead_deck = (
        "Edmundo Gonz\u00e1lez lands in Caracas after two years in Spanish exile, "
        "greeted by crowds chanting \u201celections now\u201d \u2014 months after "
        "Maduro\u2019s capture by the US."
    )
    for line in wrap(d, lead_deck, lead_deck_f, CONTENT):
        d.text((MARGIN, y), line, font=lead_deck_f, fill=GRAY)
        y += 27
    y += 12
    d.line([(MARGIN, y), (W - MARGIN, y)], fill=RULE, width=1)
    y += 12

    # Five supporting stories
    for story in STORIES:
        num_w = 64
        d.text((MARGIN, y + 2), story["num"], font=num_f,
               fill=story["color"])
        tx = MARGIN + num_w
        tw = CONTENT - num_w
        d.text((tx, y), story["region"], font=region_f, fill=story["color"])
        y += 22
        for line in wrap(d, story["headline"], head_f, tw):
            d.text((tx, y), line, font=head_f, fill=INK)
            y += 30
        for line in wrap(d, story["deck"], deck_f, tw):
            d.text((tx, y), line, font=deck_f, fill=GRAY)
            y += 25
        y += 4
        d.line([(MARGIN, y), (W - MARGIN, y)], fill=RULE, width=1)
        y += 10

    # Ticker band
    band_h = 62
    d.rectangle([(MARGIN, y), (W - MARGIN, y + band_h)], fill=DARK_BAND)
    ty = y + 10
    for line in wrap(d, TICKER, tick_f, CONTENT - 28):
        d.text((MARGIN + 14, ty), line, font=tick_f, fill=(235, 232, 224))
        ty += 22
    y += band_h + 14

    # Footer
    d.text((W / 2, y), "Sources: BBC  \u00b7  Reuters  \u00b7  AP  \u00b7  AFP  \u00b7  SCMP",
           font=foot_f, fill=GRAY, anchor="ma")

    assert y + 20 <= H, f"layout overflow: y={y}"
    img.save("entry.png", format="PNG")
    print(f"saved entry.png {img.size} y_end={y}")


if __name__ == "__main__":
    main()
