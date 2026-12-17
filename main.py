import os

TEXT = """Mahogany Teakwood kitchen candle (original inspired-by blend, public notes only).
On a 0.1g scale: 150g container soy flakes + 12.0g oils (8% on wax, 162g total): 4.8g rich mahogany, 4.2g black teakwood, 1.8g dark oak, 1.2g frosted lavender (40/35/15/10).
Fix a CD-12 wick with a wick sticker, centred in a 200ml, 7.5cm jar. Melt wax to 75°C in a double boiler, take off heat, add oils at 65°C and stir 2 minutes, scraping sides and base. Pour slowly at 57°C to ~90% full; reserve a spoonful to top up any sinkhole after ~1 hour. Cool undisturbed 24 hours on a towel away from drafts; lid, label the pour date, cure 14 days.
Cold, the lavender shows first, frosted-cool; once the first burn's melt pool forms, mahogany and teakwood take over, dark oak underneath.
Before each burn, trim the wick to 5mm: a long wick mushrooms, soots and overheats the jar."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
