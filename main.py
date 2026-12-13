import os

RECIPE = """Baccarat Rouge 540 — At-Home Inspired Blend (10 ml parfum, ~20%)

Source materials from a perfumery supplier online; use a 10 ml amber glass bottle.

Concentrate — add to a clean 10 ml glass bottle, base first:
Base: fir balsam 4 drops, cedarwood 5 drops, ambroxan 2 drops, oakmoss absolute 2 drops, sugar-cane absolute 2 drops.
Heart: amberwood accord 6 drops, ambergris tincture 3 drops.
Top: saffron infusion 3 drops, jasmine absolute 4 drops.

Swirl gently, never shake. Top up with perfumer's alcohol to 10 ml (about 8 ml). Roll the bottle between your palms for a minute.

Dilute to wear: use as is for parfum strength. For eau de toilette, mix 1 part concentrate with 1 part perfumer's alcohol.

Macerate: rest 4 weeks in a cool, dark place, swirling once a week. Ready when the sharp alcohol edge fades and the saffron melts into the amberwood.

Wear: 1-2 sprays on pulse points; it blooms warm on skin. Store upright, away from light and heat; use within 12 months.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
