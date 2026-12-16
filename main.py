import os

# Gate: entry.txt must be UTF-8 text of 1-1000 characters.
TEXT = """Kitchen Candle: Mahogany Teakwood-inspired, original blend from public notes only
Makes one 240 ml jar candle (7 cm wide); need scale + thermometer. Weigh soy wax flakes 180 g; candle-safe fragrance oils 18 g total (10% load): rich mahogany 6.5 g, black teakwood 5.5 g, dark oak 3.5 g, frosted lavender 2.5 g. Wick: 1 g pre-tabbed CD-12 cotton wick for 7 cm jar. Total pour 198 g.
1) Stick wick centred in a clean, dry, warmed jar; brace straight with a pencil.
2) Melt wax in a heatproof jug in a water bath to 80°C; never over a direct flame. Remove from heat.
3) At 65°C stir in fragrance oils slowly for 2 minutes, scraping sides so scent binds evenly.
4) Cool to 57°C/135°F, pour slowly to avoid bubbles; tap jar gently, recentre wick.
5) Cool undisturbed 24 hours, trim wick to 5 mm, lid, cure 14 days, then first-burn 2-3 hours until melt pool reaches the edge.
Safety: burn on a heatproof surface away from drafts and curtains, never unattended, and stop when 1 cm of wax remains."""


def targets():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR")
    paths = []
    if out:
        paths.append(os.path.join(out, "entry.txt"))
    paths.append("/output/entry.txt")
    paths.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"))
    return paths


def main():
    for path in targets():
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(TEXT)
            return
        except OSError:
            continue


if __name__ == "__main__":
    main()
