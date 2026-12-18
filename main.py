import os

RECIPE = """Lavender Table: original inspired-by Libre perfume, one 30.0 g bottle (not the proprietary formula). Weigh fragrance/essential oils on a 0.1 g kitchen scale.
TOP: lavender 0.6 g, mandarin 0.5 g, blackcurrant 0.2 g, petitgrain 0.3 g
HEART: lavender 0.5 g, orange blossom 0.6 g, jasmine 0.4 g
BASE: musk 0.4 g, vanilla 0.3 g, cedar 0.3 g, ambergris accord 0.2 g
Perfumer's alcohol 25.7 g (oils 4.3 g + alcohol 25.7 g = 30.0 g).
1) Tare the empty spray bottle on the scale. 2) Add base, heart, then top oils; swirl. 3) Add alcohol, cap, shake 30 seconds.
4) Macerate 14 days in a dark cupboard, shaking daily for 7 days; rest 2 days before spraying.
Patch test: dab on inner elbow, wait 24 hours; stop if redness, itching or burning appears. Keep from eyes and flames.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(RECIPE)
