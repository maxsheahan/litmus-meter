# contact_lf1.py (2026-12-07, weekly long-form v1): a labeled contact sheet of a stills folder, 4 across at 480x270, each tile captioned
# with its output time and what it shows. usage: contact_lf1.py <stills dir> <out.jpg> <t>=<label> ...
import sys, os
from PIL import Image, ImageDraw, ImageFont
D, OUT = sys.argv[1], sys.argv[2]; items = [a.split("=", 1) for a in sys.argv[3:]]
TW, TH, CAP, COLS = 480, 270, 30, 4
rows = (len(items) + COLS - 1) // COLS
sheet = Image.new("RGB", (COLS * TW, rows * (TH + CAP)), (241, 240, 237)); dr = ImageDraw.Draw(sheet)
try: font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 18)
except OSError: font = ImageFont.load_default()
for k, (t, lab) in enumerate(items):
    im = Image.open(os.path.join(D, "t%s.png" % t)).convert("RGB").resize((TW, TH), Image.LANCZOS)
    x, y = (k % COLS) * TW, (k // COLS) * (TH + CAP); sheet.paste(im, (x, y + CAP))
    dr.text((x + 8, y + 5), "%s s  %s" % (t, lab), fill=(20, 20, 20), font=font)
sheet.save(OUT, quality=90); print("wrote", OUT, sheet.size)
