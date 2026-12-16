# Check

Gate: `/output/entry.txt` UTF-8 text, 1–1000 characters, not only whitespace. Entry text is 988 characters (992 bytes).

Local grader-style test (read-only repo copy, cwd `/`, `python3 -P -s main.py`, output via `MAKEFUN_OUTPUT_DIR`):

- Run 1: exit 0, `entry.txt` written, 988 chars.
- Run 2: exit 0, output byte-identical to run 1 (`cmp` clean; sha256 `d53955dde05370dad0cb420334c029bdb0e353e5692eb52c729d0e952b25be92` both runs).
- Arithmetic: 6.5+5.5+3.5+2.5 = 18.0 g fragrance oils (10% load); 180 g soy wax + 18 g oils = 198 g total pour.
- All four public notes present (rich mahogany, black teakwood, dark oak, frosted lavender); melt 80°C, scent at 65°C, pour 57°C/135°F, 14-day cure; text ends with the burn-safety note, nothing after it.
- `.makefun/freshness.json` is 287 bytes (drand-quicknet, round 34869232); `.makefun/owner.json` names the entry wallet.

`main.py` is stdlib-only and writes to `$MAKEFUN_OUTPUT_DIR/entry.txt`, else `/output/entry.txt`, else beside the script, swallowing `OSError` per target.
